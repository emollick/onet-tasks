# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GRS\_feasibility\_calculations.xlsx

[Open the file](output/GRS_feasibility_calculations.xlsx) · Excel workbook, 219 KB

**Sheet: Start here**

| Grower Receiving System: calculations behind the feasibility determination |   |   |   |
|---|---|---|---|
| June 12, 2026. Supports the report to the Capital Review Committee. Every result below is a live link to the sheet that works it out. |   |   |   |
| Results |   |   |   |
| Question | Result | What it means | Sheet |
| v0.9: seconds added to a load at the satellite stations | 15.141 | Against about 71 seconds in 2025. Fails R-02 | Scale time |
| v0.9: mean extra wait at Rosebud, Oct 10, minutes | 23.9951 | On top of the line that day, each time a truck crosses the scale | Rosebud day |
| v0.9: 2025 loads held up by link outages | 870 | Fails R-09 | Link outages |
| v0.9: Sven Flores, hours needed | 827.645 | Corrected with our own history | Capacity |
| v0.9: Sven Flores, project hours he has | 174.525 | June 22 to Aug 28 | Capacity |
| v0.9: corrected cost | 680078 | Against a \$550,000 ceiling and \$484,000 that can be released | v0.9 cost |
| RFID readers arrive | 2026-09-28 | After opening, inside the freeze | Capacity |
| One station live this harvest: ready on | 2026-09-18 | Best case. The freeze begins Aug 31 | Schedule |
| My Loads: tested by | 2026-08-19 | Live for opening on Sept 8 | Schedule |
| Calls My Loads would answer | 0.5707 | Of all Grower Services calls in October and November 2025 | Calls |
| Extension notice: last day | 2026-06-17 | The day before the Committee meets | Operating money |
| Release 1, June 18 | 63000 | My Loads, bench proof, revised design | Recommended cost |
| Release 2, Nov 19 (estimate) | 291000 | All 18 stations by Aug 27, 2027 | Recommended cost |
| Both, left unreleased | 130000 | Out of \$484,000 | Recommended cost |
| Sheets |   |   |   |
| Sheet |   | What it holds |   |
| Requirements |   | The 46 requirements and what happens to each |   |
| Inputs |   | Every input and assumption, with its source |   |
| Checks |   | Tests of the conclusion and of the copying |   |
| Scale time |   | The 21 calls at each station's own link speed |   |
| Rosebud day |   | The busiest day of 2025 run again with the added seconds |   |
| Link outages |   | 140 outages against receiving hours and tickets |   |
| Ticket facts |   | Counts from the ticket file used elsewhere |   |
| Calls |   | Why growers called |   |
| Call log |   | The log with each note sorted |   |
| Past projects |   | Estimate against hours worked |   |
| Timesheets |   | Project hours a week by person |   |
| Days off |   | Leave, holidays and calibration by person |   |
| Task hours |   | The 45 plan tasks, corrected and assigned to a release |   |
| Capacity |   | Hours needed against hours available |   |
| Schedule |   | My Loads, the one-station test, and 2027 |   |
| Travel |   | Miles and nights |   |
| v0.9 cost |   | The design's cost, then corrected |   |
| Recommended cost |   | Releases 1 and 2 |   |
| Operating money |   | StationTicket notice, fee and budget |   |
| Carlos: the places where I depart from your design are Scale time (round trips by station, and fast capture left out), Past projects (the two factors) and Task hours (what goes where). The yellow cells are the ones to argue with. |   |   |   |

**Sheet: Requirements**

| All 46 requirements (version 1.3) and what happens to each |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Disposition is one of: Met this harvest, Met later, Changed, Dropped. "Met this harvest" means the requirement is satisfied in the 2026 harvest by the present StationTicket system, the new My Loads page, or both. "Changed" means the wording has to change; the new wording is in the reason. Not one … |   |   |   |   |   |   |   |   |   |   |
| No. | Mark | Requirement | Source | Disposition | When met | Would v0.9 do it, if it were in service? | In the 2026 harvest | Why, and what changes | Who must agree | Where shown |
| R-01 | M | Record gross, tare and net weight, contract, truck, field, station, date and time for every load. | Agriculture | Met this harvest | Sept 8, 2026 | Yes, while the link is up | StationTicket records it at all 18 stations, as in 2025. | Every field asked for is in the nightly RECVDLY file. Net weight is gross less tare. The station service takes this over in 2027. |   | Design App. B; task 2.1 |
| R-02 | M | Scale time per load at each station shall be no longer than it was in the 2025 harvest. | Agriculture | Met this harvest | Sept 8, 2026 | No | StationTicket stays, so scale time stays as it was. | The design adds about 15 seconds a load at the five satellite stations and 2 to 3 seconds elsewhere. The 11-second saving set against this cannot be used (see R-03). In 2027 screens run against a computer in the scale house, so no call waits on the link. |   | Scale time; Rosebud day |
| R-03 | M | Weights on tickets are the basis of payment and shall be legal for trade in Montana and Wyoming. | Finance | Met this harvest | Sept 8, 2026 | No | StationTicket and the certified indicators stay. Pre-season calibration is Aug 10 to 14. | The design takes a weight before the indicator reports it steady. The certificate of conformance covers the indicator's own steady reading, so a weight taken earlier should not be used to pay growers. Fast capture (task 3.5) is taken out. |   | Scale time; task 3.5 |
| R-04 | M | Hand the driver a printed ticket at weigh-in and a finished one with net weight at weigh-out, before the truck leaves the scale. | Agriculture | Met this harvest | Sept 8, 2026 | Yes, while the link is up | StationTicket prints at weigh-in and weigh-out. | Interviews at Rosebud and Huntley describe this working today. New printers come with the 2027 installs, one per lane. The design had one per station. |   | Recommended cost |
| R-05 | M | Ticket numbers run in one unbroken sequence for the whole company, in order of weigh-in. The number is printed on the ticket at weigh-in. | Finance | Changed | Sept 8, 2026, in the changed form | No | Each station runs its own unbroken sequence. 2025 shows 18 sequences and no gaps. | CHANGE: one unbroken sequence per station and crop year, with the station number in front. A single company sequence printed at weigh-in cannot be kept when a link is down, so it conflicts with R-09. 981 loads were weighed in while a link was down in 2025; each would have left without a number. | Sara Sanders (Finance) | Link outages; Scale time |
| R-06 | M | A ticket can be voided or corrected only with a reason and a supervisor's sign-off. The first version is kept. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | Voids are made in StationTicket with the reason written on the back of the ticket, as now. | Sign-off and keeping the first version need the new station screens. | Sara Sanders (Finance) to accept the date | Tasks 1.4, 2.3 |
| R-07 | S | An operator can reprint a ticket. The copy is marked as a copy. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | As StationTicket works now. | Comes with the new station screens. |   | Task 2.3 |
| R-08 | M | Work with the scale indicators now installed. No indicators will be bought in 2026. | Finance | Met this harvest | Sept 8, 2026 | Not shown for Weighline 5 | StationTicket works with all 18 indicators now installed. | In 2027 it depends on a driver for the Weighline 5, which has no document and sends no steady mark. Sven examines one before the Nov 19 Committee date. If he finds no steady signal that is fit for trade, the operator reads the display and types the weight (R-13) at Lodge Grass, St. Xavier and … |   | Task 3.4 |
| R-09 | M | When a station's data link is down, for however long, the station goes on receiving with no loss of function. No truck is delayed or turned away. | Agriculture | Met this harvest | Sept 8, 2026 | No | StationTicket runs at the station and does not need the link. Only the nightly file is late. | The design stops a station after 25 tickets or 20 minutes. On the 2025 record that would have stopped a station 32 times and held up 870 loads, 255 of them at Rosebud on Oct 9. |   | Link outages |
| R-10 | M | Work at stations with one scale and at stations with separate in and out scales. | Agriculture | Met this harvest | Sept 8, 2026 | Yes, while the link is up | StationTicket works at both layouts. | Seven stations have two lanes and eleven have one. Both are tested before any 2027 install. |   | Tasks 2.1, 2.2 |
| R-11 | M | Take the weight within two seconds of the truck coming to rest. | Agriculture | Changed | In service by Aug 27, 2027, for the 2027 harvest, in the changed form | Not lawfully | The operator waits six or seven seconds for a steady weight, as now. | CHANGE: take the weight within two seconds of the indicator reporting it steady. Two seconds from the truck coming to rest is faster than the indicators settle and conflicts with R-03. | Jorge Maldonado (Agriculture) | Scale time |
| R-12 | S | Control the traffic light and scoreboard at each lane. | Agriculture | Dropped | Not under AFE-2026-041 | Yes, but the fitting is not in the plan | Trucks are signalled as they are now. | \$56,500 of equipment, with no hours in the plan to fit it, and it would load Sven and Luis, who set the pace of the station work. Nobody interviewed and no caller asked for it. Agriculture can bring it back as a separate request. | Jorge Maldonado (Agriculture) | v0.9 cost; Task hours |
| R-13 | S | Allow a weight to be typed in, with a supervisor, if the indicator's connection fails. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | As StationTicket works now. | Comes with the new station screens. It is also the fallback for the Weighline 5 stations. |   | Task 2.3 |
| R-14 | M | At weigh-in, refuse a load that would take the contract over its daily allotment. Count every load accepted at every station up to that moment. | Agriculture | Changed | In service by Aug 27, 2027, for the 2027 harvest, in the changed form | Only while every link is up | Allotment stays on the station paper sheets. A report each morning lists yesterday's loads by contract at every station. | CHANGE: count this station's loads at once and other stations' loads as last received, normally within minutes. Show the operator how old the figure is. No station can know what another has accepted while a link is down. The exposure is small: a contract used more than one station on 153 of 5,837 … | Jorge Maldonado (Agriculture) | Ticket facts |
| R-15 | M | Show the operator whether a contract is active or on hold. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | As StationTicket and the station sheets work now. | Needs contract and hold data from Grower Accounting (task 1.8). Larry is on the operating system upgrade through Aug 14, then settlement testing. |   | Task 1.8; Capacity |
| R-16 | S | A supervisor can let a load through over the allotment, with a reason. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | Station lead decides from the paper sheet, as now. | Comes with the allotment work. |   | Task 5.3 |
| R-17 | S | Field staff can change an allotment during the day. Stations see it within five minutes. | Agriculture | Changed | In service by Aug 27, 2027, for the 2027 harvest, in the changed form | Only while the link is up | Field staff phone the stations, as now. | CHANGE: stations see it within five minutes while their link is up, and as soon as it returns when it is not. | Jorge Maldonado (Agriculture) | Link outages |
| R-18 | C | Set allotments by type of storage pile. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | Not available. | Marked C. It is inside the 48 hours for allotment rules, and is the first thing to leave out if that task runs over. |   | Task 5.1 |
| R-19 | M | Identify each truck by RFID tag, with the driver in the cab. | Agriculture | Dropped | Not under AFE-2026-041 | Yes, but not before Sept 28 | Operator keys the truck number, as now. | Readers take 14 weeks: ordered June 22 they arrive Sept 28, after opening and inside the freeze. Readers, tags and their labor come to about \$224,000, nearly half of what the Committee can release. The design counts no saving in scale time and the Rosebud lead says the screen answers at once. If … | Jorge Maldonado (Agriculture). It is marked M, so his agreement is needed | Recommended cost; Schedule |
| R-20 | S | Enrol a new truck and tag in under two minutes. | Agriculture | Dropped | Not under AFE-2026-041 | Yes | No tags are issued. | Goes with R-19. | Jorge Maldonado (Agriculture) | Task 4.2 |
| R-21 | C | Photograph the license plate at weigh-in. | Agriculture | Dropped | Not planned | No | None. | Marked C. The design leaves it out too and I agree. No interview or call asks for it. |   | Design section 1 |
| R-22 | M | Each grower can see every load delivered on the grower's contracts by 7 a.m. the next day. | Grower Services | Met this harvest | First loads show the morning of Sept 9, 2026 | Yes, if the stations open on it | My Loads page in GrowerLink, filled each night from the files StationTicket already writes. It covers all 18 stations. | Files are on the share by 2 a.m. On the 2025 outage record no file would have missed 7 a.m. The license lets us use the files without a fee. Limit: about 590 of 633 contracts have a GrowerLink sign-on, so the other 43 or so must be signed up. | Jorge Maldonado to direct the sign-up | Schedule; Calls |
| R-23 | M | Tare and sugar results show with the load when the tare lab releases them. | Grower Services | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes | Results appear with each settlement, as now. | Needs a feed from the tare lab when results are released, and that is Larry's work. He is not free before settlement testing. The feed is priced in Release 2. About one call in ten is about tare or sugar. | Grower Services (through Jorge Maldonado) to accept the date | Task N.4; Calls |
| R-24 | S | Text message to the grower for each load, within five minutes. | Agriculture | Dropped | Not planned | Yes | None. | The growers interviewed do not want it ("30 times a day"). Of 417 calls, one mentions a text, and it asks for notice of a station closing for heat. A contract had 20 or more loads in a day 661 times in 2025. | Jorge Maldonado (Agriculture) | Calls; Ticket facts |
| R-25 | S | GrowerLink as an app for iPhone and Android. | Agriculture | Dropped | Not planned | Yes | My Loads is a web page and is tested on a phone. | Nobody asked for an app. A grower on the panel says GrowerLink already works on his phone. Leaving it out saves 320 hours of contract work, \$40,960 at the quoted rate. | Jorge Maldonado (Agriculture) | Task 7.4 |
| R-26 | C | A grower can give a hauler access to see the loads the hauler brought. | Grower Services | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes | The grower downloads the list (R-27) and sends it to the hauler. | Marked C, but growers do call for lists to pay truckers, so it is kept. |   | Task 7.5; Calls |
| R-27 | S | Growers can download their loads as a spreadsheet file. | Grower Services | Met this harvest | Sept 8, 2026 | Yes, if the stations open on it | Download button on My Loads. | Part of the same page. It answers calls asking for load lists for truckers, landlords and banks. |   | Task 7.1 |
| R-28 | M | All tickets reach Grower Accounting every day without being keyed again. | Finance | Met this harvest | Sept 8, 2026 | Needs Larry in the summer | The nightly files reach the receiving share for Grower Accounting every night without keying, as now. | Limit: Larry loads them for settlement every second Friday. Daily posting comes with the new interface by Aug 27, 2027. Until then the station service writes the same file (task B.4). |   | Tasks 6.1, B.4 |
| R-29 | M | Count and pounds by station are reconciled every day between the stations and Grower Accounting. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | Needs Larry in the summer | A daily report gives count and pounds by station and flags any gap in ticket numbers. It is not matched to Grower Accounting each day. | The daily match needs Larry's side (tasks 6.1 and 6.3). This harvest the report is checked against his load every second Friday. | Sara Sanders (Finance) to accept the date | Task 6.3 |
| R-30 | M | The first settlement, October 23, 2026, is paid on time. | Finance | Met this harvest | Oct 23, 2026 | At risk | Nothing in the settlement path changes before Oct 23. | The design puts 200 hours on Larry before Aug 28, including a change to 41 settlement programs, when he has about 10 project hours a week and is committed elsewhere until Aug 14. |   | Capacity |
| R-31 | S | The ticket number carries the crop year and is ten digits in Grower Accounting. | Finance | Changed | Sept 8, 2026, in the changed form | Needs Larry in the summer | Crop year is already in its own field beside the seven-digit number. | CHANGE: crop year and ticket number together identify a ticket. Keep seven digits. Widening touches 41 settlement programs and gains nothing: the busiest station used 6,749 of 99,999 numbers. | Sara Sanders (Finance) | Task 6.2; Design App. B |
| R-32 | M | Print a sample tag at weigh-in that ties the sample to the ticket. | Tare Lab | Met later | In service by Aug 27, 2027, for the 2027 harvest | No, when the link is down | Samples are tagged with the ticket number as they are now. | The folder does not show whether StationTicket prints the tag itself. In the design a ticket taken with the link down has no number, so the sample could not be tied to it and the grower would get the station average. |   | Task 3.6; Link outages |
| R-33 | S | Take readings from the lab instruments without keying. | Tare Lab | Dropped | Not under AFE-2026-041 | Yes | Two people key the readings, as now. | The lab supervisor says the present way works. It would take about 109 of Sven's hours, and he is needed for the stations. Agriculture can ask for it after the 2027 harvest. | Tare Lab (through Jorge Maldonado) | Task 3.8 |
| R-34 | S | The system picks which loads are sampled, at random. | Tare Lab | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the link is up | Samples are chosen as they are now. | A small rule in the station service, so it works with the link down. Split out of task 3.8. |   | Task N.3 |
| R-35 | S | Live screen of trucks and tons an hour by station, refreshed each minute. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes, while the links are up | Not available. | A station whose link is down will show its last known figures. Second to leave out if hours run over. |   | Task 8.1 |
| R-36 | S | Daily receiving report ready by 6 a.m. | Agriculture | Met this harvest | First report the morning of Sept 9, 2026 | Yes | Daily receiving report built from the nightly files. | Files are on the share by 2 a.m. A station whose link was down overnight is marked as missing and added when its file arrives. |   | Task 8.2, one third |
| R-37 | C | Log piler downtime with cause. | Agriculture | Dropped | Not planned | Yes | Keep a written log at the pilers this harvest. | Marked C. Some waiting is caused by the piler and not the scale, so the facts are worth having, but they do not need software first. | Jorge Maldonado (Agriculture) | Task 8.3; Calls |
| R-38 | C | Log pile temperatures. | Agriculture | Dropped | Not planned | Yes | As now. | Marked C. No interview or call asks for it. | Jorge Maldonado (Agriculture) | Task 8.3 |
| R-39 | M | Each user signs on with their own name. What they can do depends on their role. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes | Growers sign on to My Loads with their own names. Station sign-on is as now. | Station roles come with the new screens. | Sara Sanders (Finance) to accept the date | Task 1.3 |
| R-40 | M | Keep a record of every change for seven years. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes | Nightly files are kept. Station changes are recorded as now. | A full record of changes needs the new ticket service. | Sara Sanders (Finance) to accept the date | Tasks 1.1, 1.4 |
| R-41 | M | A seasonal operator can run the scale house after no more than four hours of training. | Agriculture | Met this harvest | Sept 8, 2026 | Not tested | No change for operators. The Huntley lead teaches StationTicket in a morning. | For 2027, timed training with returning and new operators is part of station acceptance. |   | Task 10.3 |
| R-42 | S | Operator screens in English and Spanish. | Agriculture | Met later | In service by Aug 27, 2027, for the 2027 harvest | Yes | StationTicket screens as now. | Comes with the new station screens. |   | Task 2.5 |
| R-43 | M | 2025 tickets can be looked up in the new system. | Finance | Met this harvest | Sept 8, 2026 | Yes | 2025 tickets are loaded into the same store and can be looked up by growers and Grower Services. | The program that reads the nightly files also reads the 2025 files, so this comes with My Loads. |   | Task 1.7 |
| R-44 | M | All 18 stations are in service on the new system for the opening on September 8, 2026. | Board | Changed | Aug 27, 2027 | No | StationTicket opens all 18 stations under a twelve-month extension. | CHANGE: all 18 stations in service on the new system for the opening of the 2027 harvest. The design needs 36 crew days on site in a 20-day window, and Sven would need about 828 hours against 175. | The Board, told by Jorge Maldonado | Capacity; Schedule |
| R-45 | M | No finished ticket is lost if a station computer fails. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | No, when the link is down | As now: the day's tickets are on one station computer until the nightly file goes. The printed ticket is the backup. | The station service will write each ticket to two machines at the station. In the design, tickets taken with the link down exist only in one browser. | Sara Sanders (Finance) to accept the date | Task B.3 |
| R-46 | S | The system is up 99.9 percent of receiving hours. | Finance | Met later | In service by Aug 27, 2027, for the 2027 harvest | No | Not measured. | The design is up only when the link is. In 2025 links were up 99.1 percent of receiving hours across all stations, and 96.7 percent at Bighorn Flat. A station service can be measured at the scale. | Sara Sanders (Finance) to accept the date | Link outages |
|   |   | Count |   |   |   |   |   |   |   |   |
|   |   | Disposition | All | M | S | C |   |   |   |   |
|   |   | Met this harvest | 14 | 12 | 2 | 0 |   |   |   |   |
|   |   | Met later | 17 | 8 | 7 | 2 |   |   |   |   |
|   |   | Changed | 6 | 4 | 2 | 0 |   |   |   |   |
|   |   | Dropped | 9 | 1 | 5 | 3 |   |   |   |   |
|   |   | Total | 46 | 25 | 16 | 5 |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are inputs. Change one and the rest of the workbook follows. "Assumption" marks my own judgment where the folder is silent. |   |   |   |
| Dates |   |   |   |
| Item | Value | Unit | Where it comes from |
| Work charged to the AFE may begin | 2026-06-22 | date | AFE section 5 |
| Last working day before the change freeze | 2026-08-28 | date | AFE section 6: freeze from Monday, Aug 31 |
| Early dig opens | 2026-09-08 | date | Requirements section 1 |
| Contract developers, first day | 2026-07-13 | date | Rimrock: three weeks after signed order; order signed June 22 at the earliest |
| StationTicket term ends (midnight) | 2026-09-15 | date | Agreement TS-2019-0447, 2.1 |
| Notice before the term ends | 90 | days | Agreement 2.2 |
| Release 2 work starts | 2026-11-23 | date | Assumption: Monday after the Nov 19 Committee date. Campaign normally closes in the second week of November (AFE section 6) |
| Station work to be finished by | 2027-07-30 | date | Assumption: leaves August 2027 for calibration, rehearsal and training |
| Last working day before the 2027 freeze | 2027-08-27 | date | Assumption: the 2027 freeze starts Monday, Aug 30, and early dig opens Tuesday, Sept 7, the same pattern as 2026. AFE closes Aug 31, 2027 |
| Scale time |   |   |   |
| Item | Value | Unit | Where it comes from |
| Service time for each call | 60 | ms | Design section 3, measured |
| Calls in order at weigh-in | 12 | calls | Design section 3 |
| Calls in order at weigh-out | 9 | calls | Design section 3 |
| Saving the design claims for fast weight capture | 11 | s a load | Design section 3. Not accepted, see Scale time |
| Gap between trucks on a one-scale deck | 1 | s | 2025 tickets: the shortest gap at Rosebud and Bighorn Flat when trucks are waiting |
| Time a v0.9 station can work with its link down | 20 | minutes | Design section 2 (or 25 tickets if sooner) |
| People and estimates |   |   |   |
| Item | Value | Unit | Where it comes from |
| Own labor | 86 | \$ an hour | AFE section 3 |
| Contract web or mobile developer | 128 | \$ an hour | Rimrock 26-0512 |
| Hours worked against estimate, web, service and other work | 1.1899 | times | Past projects. Also used for Larry's IBM i work, for which we have no history (assumption) |
| Hours worked against estimate, device and field work | 1.5616 | times | Past projects |
| Money |   |   |   |
| Item | Value | Unit | Where it comes from |
| Authorized amount | 550000 | \$ | AFE section 1 |
| Contingency held by the Chief Financial Officer | 0.12 | of ceiling | AFE section 2: may not be assigned to known work |
| Most the Committee can release for known work | 484000 | \$ | Ceiling less contingency |
| StationTicket twelve-month extension | 41600 | \$ | Agreement 2.2. Operating expense, not AFE |
| Agriculture operating budget not yet committed, each year to Aug 31 | 60000 | \$ | AFE section 3 |
| Hosting | 1900 | \$ a month | Design section 6. Operating expense. Assumed at the full rate from July 2026 although My Loads needs less |
| Mileage | 0.725 | \$ a mile | AFE section 3 |
| Room and meals for one person, one night | 140 | \$ | Assumption. No figure in the folder |
| Stations farther than this are done with a night away | 60 | miles | Assumption, from Luis Carlson's interview ("I stay over") |
| Equipment prices (Beartooth Q-26-1183, May 22, held 60 days, to July 21, 2026) |   |   |   |
| Item | Value | Unit | Where it comes from |
| Edge computer | 1985 | \$ | Line 1, 3 weeks |
| UPS | 340 | \$ | Line 2, from stock |
| Ticket printer | 1120 | \$ | Line 3, 4 weeks |
| Traffic light and scoreboard, per lane | 2260 | \$ | Line 4, 6 weeks |
| RFID reader set, per lane | 5450 | \$ | Line 5, 14 weeks, no expedite |
| RFID tag | 11.4 | \$ | Line 6, 6 weeks |
| RFID lead time | 14 | weeks | Line 5 |
| Price rise allowed for orders placed after July 21 | 0.05 |   | Assumption. The quote will have lapsed by November |
| Lanes | 25 | lanes | Station register: 7 stations with two lanes, 11 with one |
| Stations | 18 | stations | Station register |
| Trucks to tag | 1450 | tags | Design section 6 |
| Days each person is not available, summer 2026 (plan workbook, Calendar 2026) |   |   |   |
| Listed on the sheet Days off |   |   |   |

**Sheet: Checks**

| Does the determination hold if my assumptions are wrong? |   |   |   |   |
|---|---|---|---|---|
| Each test changes the assumption in favor of v0.9, or against the recommendation. |   |   |   |   |
| Test | Value | Limit | Result | What it shows |
| Sven's base hours in v0.9, no history factor, against a full 40-hour week with no support work | 530 | 312 | v0.9 fails | The schedule fails without using timesheets or past projects |
| Seconds added at Hysham, the least affected one-scale satellite station, with the claimed 11 s saving counted in full | 3.742 | 0 | v0.9 fails | R-02 fails even if the fast capture is allowed |
| v0.9 cost on its own figures against what can be released | 527748 | 484000 | v0.9 fails | The money fails without correcting the hours |
| Crew days on site against working days in the window | 36 | 20 | v0.9 fails | Without counting RFID fitting |
| My Loads: how many times the base hours could grow before I run out of time by Aug 21 | 1.9348 | 1.1899 | holds | Our worst web project was 1.20 |
| Both releases with Release 2 labor half as much again | 456699 | 484000 | holds | The recommendation still fits |
| Sven's share of time used in Release 2 if RFID is put back | 0.6101 | 1 | fits | Hours are not what rules RFID out; money and lack of benefit are |
| Calls not sorted | 0 | 0 | ok | Every call has a subject |
| Task hours total against the plan | 2946 | 2946 | ok | Nothing lost in copying |
| v0.9 cost against the design | 527748 | 527748 | ok | Nothing lost in copying |
| Requirements listed | 46 | 46 | ok | All are there |

**Sheet: Scale time**

| Does the design keep scale time at or below 2025? (R-02, R-03, R-11) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design section 3 measured the calls from the Billings office, where a round trip takes 20 ms. Here the same 21 calls are worked out at each station with its own round trip from the station register. The light turns green only when the last call returns, so all of it is scale time. Loads, seconds … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Station | Lanes | Link | Round trip, median ms | Round trip, 95th pct ms | Loads 2025 | Mean seconds in | Mean seconds out | 2025 seconds a load | Added by the calls, s | Added, % | Added at 95th pct, s | After the claimed 11 s saving, s | One scale: loads an hour it can take, 2025 | One scale: loads an hour with v0.9 |
| 01 | Huntley | 2 | Fiber | 19 | 31 | 6124 | 40.6589 | 31.0119 | 71.6708 | 1.659 | 0.0231 | 1.911 | -9.341 | two lanes | two lanes |
| 02 | Ballantine | 2 | Cable | 24 | 48 | 5137 | 38.9424 | 31.3954 | 70.3377 | 1.764 | 0.0251 | 2.268 | -9.236 | two lanes | two lanes |
| 03 | Pompeys Pillar | 1 | LTE cellular | 78 | 164 | 1587 | 39.8639 | 31.2212 | 71.0851 | 2.898 | 0.0408 | 4.704 | -8.102 | 49.2577 | 47.379 |
| 04 | Custer | 1 | LTE cellular | 84 | 190 | 1790 | 39.6475 | 32.6374 | 72.2849 | 3.024 | 0.0418 | 5.25 | -7.976 | 48.4621 | 46.5664 |
| 05 | Hysham | 1 | Satellite | 642 | 811 | 2330 | 40.8541 | 32.2863 | 73.1403 | 14.742 | 0.2016 | 18.291 | 3.742 | 47.9103 | 40.0524 |
| 06 | Forsyth West | 2 | Fixed wireless | 41 | 97 | 3838 | 39.322 | 31.913 | 71.235 | 2.121 | 0.0298 | 3.297 | -8.879 | two lanes | two lanes |
| 07 | Rosebud | 1 | Satellite | 655 | 846 | 6749 | 39.0999 | 32.0178 | 71.1176 | 15.015 | 0.2111 | 19.026 | 4.015 | 49.2357 | 40.8475 |
| 08 | Hardin | 2 | Fiber | 26 | 40 | 5722 | 40.7726 | 31.1748 | 71.9474 | 1.806 | 0.0251 | 2.1 | -9.194 | two lanes | two lanes |
| 09 | Lodge Grass | 1 | Satellite | 648 | 829 | 1475 | 40.0027 | 32.8454 | 72.8481 | 14.868 | 0.2041 | 18.669 | 3.868 | 48.0974 | 40.1266 |
| 10 | St. Xavier | 1 | LTE cellular | 96 | 231 | 1298 | 40.943 | 32.0624 | 73.0054 | 3.276 | 0.0449 | 6.111 | -7.724 | 47.9965 | 45.9879 |
| 11 | Edgar | 1 | LTE cellular | 72 | 149 | 1673 | 40.0885 | 31.746 | 71.8344 | 2.772 | 0.0386 | 4.389 | -8.228 | 48.7577 | 46.9934 |
| 12 | Bighorn Flat | 1 | Satellite | 661 | 868 | 6434 | 39.2429 | 31.5278 | 70.7707 | 15.141 | 0.2139 | 19.488 | 4.141 | 49.4704 | 40.9502 |
| 13 | Bridger | 1 | LTE cellular | 81 | 177 | 2566 | 40.629 | 31.2369 | 71.8659 | 2.961 | 0.0412 | 4.977 | -8.039 | 48.7369 | 46.8586 |
| 14 | Silesia | 1 | Cable | 28 | 52 | 1577 | 39.669 | 32.9594 | 72.6284 | 1.848 | 0.0254 | 2.352 | -9.152 | 48.239 | 47.0733 |
| 15 | Park City | 2 | Cable | 22 | 44 | 3125 | 39.7786 | 32.1002 | 71.8787 | 1.722 | 0.024 | 2.184 | -9.278 | two lanes | two lanes |
| 16 | Frannie | 1 | LTE cellular | 93 | 214 | 1252 | 41.1182 | 32.4265 | 73.5447 | 3.213 | 0.0437 | 5.754 | -7.787 | 47.6539 | 45.7098 |
| 17 | Lovell | 2 | Fiber | 33 | 61 | 4823 | 39.8845 | 31.8028 | 71.6873 | 1.953 | 0.0272 | 2.541 | -9.047 | two lanes | two lanes |
| 18 | Byron Bench | 2 | Satellite | 638 | 802 | 2676 | 39.682 | 31.1629 | 70.8449 | 14.658 | 0.2069 | 18.102 | 3.658 | two lanes | two lanes |
|   | All stations |   |   |   |   | 60176 |   |   | 71.567 | 6.318 |   |   |   |   |   |
|   | Satellite stations |   |   |   |   | 5 |   |   |   |   |   |   |   |   |   |
|   | Least added there, s |   |   |   |   | 14.658 |   |   |   |   |   |   |   |   |   |
|   | Most added there, s |   |   |   |   | 15.141 |   |   |   |   |   |   |   |   |   |
|   | Share of 2025 loads |   |   |   |   | 0.3268 |   |   |   |   |   |   |   |   |   |
|   | Others: least, s |   |   |   |   | 1.659 |   |   |   |   |   |   |   |   |   |
|   | Others: most, s |   |   |   |   | 3.276 |   |   |   |   |   |   |   |   |   |
| Why the 11-second saving is left out. The seven seconds an operator waits is the indicator settling. Sven's notes say the T-90 and the 720 send a print string only when the weight is steady, and the Weighline 5 has no steady mark at all. Fast capture would average raw readings taken before that … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Even with the saving counted in full, the satellite stations come out about 4 seconds a load slower than 2025 (column N), so R-02 fails there either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Busiest hour is trucks weighed in during one clock hour. A one-scale station must also weigh the same trucks out, so its capacity is one load per pair of weighings plus two one-second gaps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rosebud day**

| What 15 more seconds a load does at Rosebud on October 10, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one weighing from scale\_tickets\_2025.csv, in time order. Recorded start is the time the truck went on the deck. With the extra seconds the next truck cannot go on until the one before has cleared, so waits build up. "Extra wait" is the wait on top of the line the truck had already stood … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Ticket | In or out | Recorded start | Recorded seconds | Seconds with v0.9 | New start | Extra wait, minutes |   |   |   |   |   |   |
| 1 | 0703209 | In | 06:00 | 44 | 52.58 | 06:00 | 0 | Result | Value |   |   |   |   |
| 2 | 0703210 | In | 06:06 | 42 | 50.58 | 06:06 | 0 | Round trip at Rosebud, ms | 655 |   |   |   |   |
| 3 | 0703209 | Out | 06:07 | 29 | 35.435 | 06:07 | 0 | Seconds added at weigh-in | 8.58 |   |   |   |   |
| 4 | 0703211 | In | 06:14 | 34 | 42.58 | 06:14 | 0 | Seconds added at weigh-out | 6.435 |   |   |   |   |
| 5 | 0703212 | In | 06:15 | 43 | 51.58 | 06:15 | 0 | Loads that day | 559 |   |   |   |   |
| 6 | 0703210 | Out | 06:19 | 29 | 35.435 | 06:19 | 0 | Mean extra wait each time across the scale, minutes | 23.9951 |   |   |   |   |
| 7 | 0703211 | Out | 06:25 | 30 | 36.435 | 06:25 | 0 | Longest extra wait, minutes | 59.1641 |   |   |   |   |
| 8 | 0703212 | Out | 06:26 | 33 | 39.435 | 06:26 | 0.1072 | Share of weighings held more than 10 minutes | 0.7021 |   |   |   |   |
| 9 | 0703213 | In | 06:34 | 43 | 51.58 | 06:34 | 0 |   |   |   |   |   |   |
| 10 | 0703214 | In | 06:38 | 36 | 44.58 | 06:38 | 0 |   |   |   |   |   |   |
| 11 | 0703215 | In | 06:41 | 33 | 41.58 | 06:41 | 0 | Busy days at the two big one-scale satellite stations | Loads | Mean extra wait, min | Longest, min | Mean, trucks return later | Longest, trucks return later |
| 12 | 0703216 | In | 06:42 | 36 | 44.58 | 06:42 | 0 | Rosebud, Oct 4 | 503 | 4 | 12.6 | 2.9 | 9.1 |
| 13 | 0703217 | In | 06:43 | 43 | 51.58 | 06:43 | 0 | Rosebud, Oct 5 | 473 | 0.9 | 4.7 | 1 | 4.5 |
| 14 | 0703214 | Out | 06:47 | 26 | 32.435 | 06:47 | 0 | Rosebud, Oct 6 | 523 | 4.9 | 15.3 | 4.2 | 12.6 |
| 15 | 0703218 | In | 06:48 | 50 | 58.58 | 06:48 | 0 | Rosebud, Oct 9 | 542 | 15.1 | 30.4 | 10.6 | 23.7 |
| 16 | 0703219 | In | 06:49 | 39 | 47.58 | 06:49 | 0 | Rosebud, Oct 10 | 559 | 24 | 59.2 | 16.9 | 42.7 |
| 17 | 0703213 | Out | 06:50 | 36 | 42.435 | 06:50 | 0 | Rosebud, Oct 11 | 536 | 6.2 | 17.2 | 4.7 | 14 |
| 18 | 0703216 | Out | 06:51 | 28 | 34.435 | 06:51 | 0 | Rosebud, Oct 15 | 471 | 2 | 12.4 | 1.7 | 9.1 |
| 19 | 0703220 | In | 06:52 | 53 | 61.58 | 06:52 | 0 | Rosebud, Oct 16 | 514 | 5.9 | 23.2 | 4.9 | 17.4 |
| 20 | 0703217 | Out | 06:54 | 31 | 37.435 | 06:54 | 0 | Rosebud, Oct 17 | 492 | 2.9 | 10.3 | 2.4 | 8.2 |
| 21 | 0703221 | In | 06:54 | 39 | 47.58 | 06:55 | 0.1072 | Bighorn Flat, Oct 4 | 480 | 3.8 | 17.2 | 2.8 | 11.8 |
| 22 | 0703215 | Out | 06:56 | 36 | 42.435 | 06:56 | 0 | Bighorn Flat, Oct 6 | 502 | 3.6 | 11.8 | 2.9 | 10.2 |
| 23 | 0703218 | Out | 06:59 | 38 | 44.435 | 06:59 | 0 | Bighorn Flat, Oct 9 | 535 | 18.9 | 43.6 | 13.2 | 32 |
| 24 | 0703219 | Out | 07:02 | 30 | 36.435 | 07:02 | 0 | Bighorn Flat, Oct 10 | 513 | 6.5 | 19.9 | 4.8 | 14.8 |
| 25 | 0703222 | In | 07:03 | 38 | 46.58 | 07:03 | 0.1072 | Bighorn Flat, Oct 11 | 488 | 1.8 | 8.2 | 1.7 | 7.1 |
| 26 | 0703220 | Out | 07:05 | 19 | 25.435 | 07:05 | 0 | Bighorn Flat, Oct 16 | 496 | 2.4 | 9 | 2 | 7.8 |
| 27 | 0703223 | In | 07:05 | 38 | 46.58 | 07:05 | 0 | Bighorn Flat, Oct 17 | 478 | 4.9 | 19.7 | 3.7 | 15.6 |
| 28 | 0703224 | In | 07:07 | 35 | 43.58 | 07:07 | 0 |   |   |   |   |   |   |
| 29 | 0703221 | Out | 07:09 | 37 | 43.435 | 07:09 | 0 | The table above holds fixed results from the same method run over every day with 470 loads or more. |   |   |   |   |   |
| 30 | 0703225 | In | 07:10 | 47 | 55.58 | 07:10 | 0 |   |   |   |   |   |   |
| 31 | 0703226 | In | 07:11 | 44 | 52.58 | 07:11 | 0.143 |   |   |   |   |   |   |
| 32 | 0703227 | In | 07:13 | 42 | 50.58 | 07:13 | 0 | The last two columns also let a truck that was held at weigh-in come back for weigh-out that much later. That is nearer to life and gives the lower figure, so the report quotes a range for Oct 10: the two methods. |   |   |   |   |   |
| 33 | 0703228 | In | 07:15 | 44 | 52.58 | 07:15 | 0 |   |   |   |   |   |   |
| 34 | 0703222 | Out | 07:16 | 37 | 43.435 | 07:16 | 0.143 |   |   |   |   |   |   |
| 35 | 0703223 | Out | 07:20 | 34 | 40.435 | 07:20 | 0 | With no added seconds the method gives no extra wait on any day, which checks it against the record. |   |   |   |   |   |
| 36 | 0703229 | In | 07:22 | 44 | 52.58 | 07:22 | 0 |   |   |   |   |   |   |
| 37 | 0703226 | Out | 07:23 | 32 | 38.435 | 07:23 | 0 |   |   |   |   |   |   |
| 38 | 0703224 | Out | 07:24 | 38 | 44.435 | 07:24 | 0 |   |   |   |   |   |   |
| 39 | 0703228 | Out | 07:25 | 36 | 42.435 | 07:25 | 0 |   |   |   |   |   |   |
| 40 | 0703227 | Out | 07:26 | 27 | 33.435 | 07:26 | 0.1072 |   |   |   |   |   |   |
| 41 | 0703225 | Out | 07:27 | 33 | 39.435 | 07:27 | 0 |   |   |   |   |   |   |
| 42 | 0703230 | In | 07:28 | 50 | 58.58 | 07:28 | 0.1072 |   |   |   |   |   |   |
| 43 | 0703231 | In | 07:29 | 34 | 42.58 | 07:29 | 0 |   |   |   |   |   |   |
| 44 | 0703232 | In | 07:31 | 43 | 51.58 | 07:31 | 0 |   |   |   |   |   |   |
| 45 | 0703229 | Out | 07:32 | 30 | 36.435 | 07:32 | 0 |   |   |   |   |   |   |
| 46 | 0703233 | In | 07:33 | 43 | 51.58 | 07:33 | 0 |   |   |   |   |   |   |
| 47 | 0703234 | In | 07:35 | 39 | 47.58 | 07:35 | 0 |   |   |   |   |   |   |
| 48 | 0703235 | In | 07:37 | 43 | 51.58 | 07:37 | 0 |   |   |   |   |   |   |
| 49 | 0703236 | In | 07:38 | 46 | 54.58 | 07:38 | 0.143 |   |   |   |   |   |   |
| 50 | 0703232 | Out | 07:39 | 31 | 37.435 | 07:39 | 0.286 |   |   |   |   |   |   |
| 51 | 0703230 | Out | 07:39 | 26 | 32.435 | 07:40 | 0.1933 |   |   |   |   |   |   |
| 52 | 0703231 | Out | 07:40 | 33 | 39.435 | 07:40 | 0.3005 |   |   |   |   |   |   |
| 53 | 0703237 | In | 07:41 | 33 | 41.58 | 07:41 | 0 |   |   |   |   |   |   |
| 54 | 0703233 | Out | 07:42 | 34 | 40.435 | 07:42 | 0.143 |   |   |   |   |   |   |
| 55 | 0703238 | In | 07:43 | 44 | 52.58 | 07:43 | 0 |   |   |   |   |   |   |
| 56 | 0703236 | Out | 07:45 | 35 | 41.435 | 07:45 | 0 |   |   |   |   |   |   |
| 57 | 0703234 | Out | 07:46 | 34 | 40.435 | 07:46 | 0 |   |   |   |   |   |   |

… (1,061 more rows in the original file)

**Sheet: Link outages**

| Would a v0.9 station keep receiving when its link is down? (R-09, R-46) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 140 outages in station\_link\_outages\_2025.csv. Receiving hours are 7 to 7 in September (early dig) and 6 to 10 p.m. from Oct 1. "Receiving that day" is 1 if the station has any ticket dated that day. Loads are counted from the ticket file: trucks weighed in while the link was down, and those … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Station | Link down | Link restored | Cause | Receiving on first day | Receiving on second day | Minutes down | Minutes down in receiving hours | Minutes v0.9 stops in receiving hours | Loads weighed in while down | Loads after the limit | Station | Days early dig | Days from Oct 1 | Receiving minutes |
| NET25-0311 | 05 | 2025-09-08 01:34 | 2025-09-08 01:41 | Rain fade | 0 | 0 | 7 | 0 | 0 | 0 | 0 | 01 Huntley | 16 | 19 | 29760 |
| NET25-0312 | 16 | 2025-09-08 05:53 | 2025-09-08 07:08 | Carrier fault | 0 | 0 | 75 | 0 | 0 | 0 | 0 | 02 Ballantine | 16 | 19 | 29760 |
| NET25-0313 | 13 | 2025-09-08 09:08 | 2025-09-08 09:22 | Carrier fault | 1 | 0 | 14 | 14 | 0 | 0 | 0 | 03 Pompeys Pillar | 0 | 19 | 18240 |
| NET25-0314 | 05 | 2025-09-08 13:35 | 2025-09-08 15:11 | Dish obstructed, dust | 0 | 0 | 96 | 0 | 0 | 0 | 0 | 04 Custer | 0 | 19 | 18240 |
| NET25-0315 | 16 | 2025-09-09 03:29 | 2025-09-09 03:58 | Tower power | 0 | 0 | 29 | 0 | 0 | 0 | 0 | 05 Hysham | 0 | 19 | 18240 |
| NET25-0316 | 17 | 2025-09-09 04:51 | 2025-09-09 06:29 | Carrier maintenance | 1 | 0 | 98 | 0 | 0 | 0 | 0 | 06 Forsyth West | 16 | 19 | 29760 |
| NET25-0317 | 09 | 2025-09-10 14:42 | 2025-09-10 15:03 | Carrier fault | 0 | 0 | 21 | 0 | 0 | 0 | 0 | 07 Rosebud | 0 | 19 | 18240 |
| NET25-0318 | 08 | 2025-09-10 22:17 | 2025-09-10 22:26 | Carrier maintenance | 1 | 0 | 9 | 0 | 0 | 0 | 0 | 08 Hardin | 16 | 19 | 29760 |
| NET25-0319 | 12 | 2025-09-11 06:39 | 2025-09-11 06:44 | Rain fade | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 09 Lodge Grass | 0 | 19 | 18240 |
| NET25-0320 | 11 | 2025-09-11 17:22 | 2025-09-11 17:34 | Tower congestion | 0 | 0 | 12 | 0 | 0 | 0 | 0 | 10 St. Xavier | 0 | 19 | 18240 |
| NET25-0321 | 05 | 2025-09-11 18:58 | 2025-09-11 19:40 | Rain fade | 0 | 0 | 42 | 0 | 0 | 0 | 0 | 11 Edgar | 0 | 19 | 18240 |
| NET25-0322 | 11 | 2025-09-11 23:27 | 2025-09-12 00:42 | Carrier fault | 0 | 0 | 75 | 0 | 0 | 0 | 0 | 12 Bighorn Flat | 0 | 19 | 18240 |
| NET25-0323 | 05 | 2025-09-12 04:39 | 2025-09-12 05:37 | Carrier fault | 0 | 0 | 58 | 0 | 0 | 0 | 0 | 13 Bridger | 16 | 19 | 29760 |
| NET25-0324 | 06 | 2025-09-12 18:45 | 2025-09-12 21:08 | Wind, radio alignment | 1 | 0 | 143 | 15 | 0 | 2 | 0 | 14 Silesia | 0 | 19 | 18240 |
| NET25-0325 | 18 | 2025-09-13 00:30 | 2025-09-13 01:14 | Dish obstructed, dust | 0 | 0 | 44 | 0 | 0 | 0 | 0 | 15 Park City | 0 | 19 | 18240 |
| NET25-0326 | 10 | 2025-09-13 08:45 | 2025-09-13 09:20 | Carrier fault | 0 | 0 | 35 | 0 | 0 | 0 | 0 | 16 Frannie | 0 | 19 | 18240 |
| NET25-0327 | 03 | 2025-09-13 23:20 | 2025-09-13 23:32 | Carrier fault | 0 | 0 | 12 | 0 | 0 | 0 | 0 | 17 Lovell | 16 | 19 | 29760 |
| NET25-0328 | 03 | 2025-09-14 07:31 | 2025-09-14 08:14 | Tower congestion | 0 | 0 | 43 | 0 | 0 | 0 | 0 | 18 Byron Bench | 0 | 19 | 18240 |
| NET25-0329 | 10 | 2025-09-14 23:06 | 2025-09-14 23:50 | Carrier fault | 0 | 0 | 44 | 0 | 0 | 0 | 0 | All |   |   | 397440 |
| NET25-0330 | 11 | 2025-09-14 23:41 | 2025-09-15 00:24 | Tower congestion | 0 | 0 | 43 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0331 | 11 | 2025-09-15 05:17 | 2025-09-15 05:28 | Carrier fault | 0 | 0 | 11 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0332 | 12 | 2025-09-15 15:49 | 2025-09-15 15:55 | Rain fade | 0 | 0 | 6 | 0 | 0 | 0 | 0 | Outages in the record |   |   | 140 |
| NET25-0333 | 16 | 2025-09-16 05:12 | 2025-09-16 06:30 | Tower congestion | 0 | 0 | 78 | 0 | 0 | 0 | 0 | Outages that touched receiving hours |   |   | 49 |
| NET25-0334 | 13 | 2025-09-16 07:11 | 2025-09-16 09:33 | Tower power | 0 | 0 | 142 | 0 | 0 | 0 | 0 | Times v0.9 would have stopped a station |   |   | 32 |
| NET25-0335 | 10 | 2025-09-16 23:37 | 2025-09-17 01:57 | Carrier fault | 0 | 0 | 140 | 0 | 0 | 0 | 0 | Hours stopped |   |   | 48.7667 |
| NET25-0336 | 13 | 2025-09-17 10:16 | 2025-09-17 10:31 | Tower power | 0 | 0 | 15 | 0 | 0 | 0 | 0 | Loads weighed in with the link down |   |   | 981 |
| NET25-0337 | 09 | 2025-09-17 13:47 | 2025-09-17 14:16 | Carrier fault | 0 | 0 | 29 | 0 | 0 | 0 | 0 | Loads held up after the limit |   |   | 870 |
| NET25-0338 | 12 | 2025-09-18 08:10 | 2025-09-18 08:51 | Rain fade | 0 | 0 | 41 | 0 | 0 | 0 | 0 | of them at Rosebud and Bighorn Flat |   |   | 564 |
| NET25-0339 | 13 | 2025-09-18 09:02 | 2025-09-18 09:21 | Tower power | 1 | 0 | 19 | 19 | 0 | 1 | 0 | Rosebud, Oct 9: loads held up |   |   | 255 |
| NET25-0340 | 04 | 2025-09-18 16:10 | 2025-09-18 16:54 | Tower congestion | 0 | 0 | 44 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0341 | 03 | 2025-09-18 16:15 | 2025-09-18 18:37 | Tower power | 0 | 0 | 142 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0342 | 10 | 2025-09-18 17:37 | 2025-09-18 17:55 | Tower congestion | 0 | 0 | 18 | 0 | 0 | 0 | 0 | A load weighed in while the link was down gets no number in v0.9, because numbers are given when the tickets are sent. That breaks R-05 (number printed at weigh-in) and R-32 (sample tag tied to the ticket). |   |   |   |
| NET25-0343 | 04 | 2025-09-19 02:55 | 2025-09-19 03:09 | Tower power | 0 | 0 | 14 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0344 | 10 | 2025-09-19 11:43 | 2025-09-19 13:01 | Carrier fault | 0 | 0 | 78 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0345 | 12 | 2025-09-19 21:38 | 2025-09-19 23:58 | Rain fade | 0 | 0 | 140 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0346 | 13 | 2025-09-20 11:10 | 2025-09-20 11:20 | Tower power | 1 | 0 | 10 | 10 | 0 | 0 | 0 | Check of the nightly files for R-22: no 2025 outage ran from the evening of a receiving day past 7 a.m. The longest overnight one (Bighorn Flat, Oct 9 to 10) ended at 5:39 a.m. |   |   |   |
| NET25-0347 | 04 | 2025-09-21 10:49 | 2025-09-21 11:24 | Carrier fault | 0 | 0 | 35 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0348 | 02 | 2025-09-22 01:26 | 2025-09-22 02:08 | Modem reset | 1 | 0 | 42 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0349 | 18 | 2025-09-22 02:44 | 2025-09-22 05:06 | Dish obstructed, dust | 0 | 0 | 142 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0350 | 12 | 2025-09-22 03:10 | 2025-09-22 03:17 | Rain fade | 0 | 0 | 7 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0351 | 07 | 2025-09-22 17:12 | 2025-09-22 17:49 | Rain fade | 0 | 0 | 37 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0352 | 09 | 2025-09-23 01:30 | 2025-09-23 01:50 | Dish obstructed, dust | 0 | 0 | 20 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0353 | 09 | 2025-09-23 10:01 | 2025-09-23 10:11 | Rain fade | 0 | 0 | 10 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0354 | 18 | 2025-09-23 11:05 | 2025-09-23 11:17 | Carrier fault | 0 | 0 | 12 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0355 | 18 | 2025-09-23 12:20 | 2025-09-23 12:29 | Rain fade | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0356 | 05 | 2025-09-24 01:27 | 2025-09-24 01:31 | Rain fade | 0 | 0 | 4 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0357 | 16 | 2025-09-24 18:38 | 2025-09-24 18:47 | Tower power | 0 | 0 | 9 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0358 | 15 | 2025-09-24 18:52 | 2025-09-24 20:31 | Modem reset | 0 | 0 | 99 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0359 | 07 | 2025-09-24 19:41 | 2025-09-24 20:17 | Carrier fault | 0 | 0 | 36 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0360 | 12 | 2025-09-25 06:12 | 2025-09-25 06:30 | Rain fade | 0 | 0 | 18 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0361 | 12 | 2025-09-25 09:37 | 2025-09-25 10:21 | Dish obstructed, dust | 0 | 0 | 44 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0362 | 10 | 2025-09-25 19:54 | 2025-09-25 20:09 | Tower congestion | 0 | 0 | 15 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0363 | 12 | 2025-09-25 19:54 | 2025-09-25 20:09 | Dish obstructed, dust | 0 | 0 | 15 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0364 | 16 | 2025-09-26 07:03 | 2025-09-26 08:03 | Carrier fault | 0 | 0 | 60 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0365 | 07 | 2025-09-26 22:24 | 2025-09-26 22:53 | Rain fade | 0 | 0 | 29 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0366 | 09 | 2025-09-26 23:32 | 2025-09-27 01:54 | Rain fade | 0 | 0 | 142 | 0 | 0 | 0 | 0 |   |   |   |   |
| NET25-0367 | 03 | 2025-09-28 09:53 | 2025-09-28 11:31 | Tower power | 0 | 0 | 98 | 0 | 0 | 0 | 0 |   |   |   |   |

… (83 more rows and more columns in the original file)

**Sheet: Ticket facts**

| Other facts taken from the 2025 tickets |   |   |
|---|---|---|
| Fixed values counted from scale\_tickets\_2025.csv (60,176 tickets). The recipe is beside each so it can be repeated. |   |   |
| Fact | Value | How it was counted |
| Loads | 60176 | Rows in the file. No blanks, no duplicate ticket numbers |
| Net tons | 1618394 | Sum of gross less tare, divided by 2,000. Agrees with the 1.6 million in the requirements |
| Contracts | 633 | Distinct contract numbers |
| Number sequences with a gap | 0 | Per station: highest less lowest number plus one, less the count. All 18 are unbroken and in order of weigh-in |
| Highest number used at one station | 6749 | Rosebud. Five digits are available after the station number |
| Contracts that used more than one station in the season | 84 | Distinct stations by contract, more than one |
| Contract-days | 5837 | Distinct contract and date |
| Contract-days at more than one station | 153 | The days on which a station's own count would miss loads |
| Same, early dig only: contract-days | 1555 | Before Oct 1 |
| Same, early dig only: at more than one station | 4 | Before Oct 1. This is when overruns matter (receiving supervisor) |
| Most loads on one contract in a day | 77 |   |
| Contract-days with 20 loads or more | 661 | Each would send the grower 20 or more text messages under R-24 |
| Share of contract-days at more than one station | 0.0262 |   |

**Sheet: Calls**

| What growers called about, October and November 2025 (R-22 to R-27) |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts from the Call log sheet. "Loads and tickets" are calls a My Loads page would answer: how many loads, what weights, which contract, a lost ticket, a list for the trucker or the bank. |   |   |   |   |   |
| Subject | Calls | Share | Minutes | Share of minutes | What answers it |
| Loads and tickets | 238 | 0.5707 | 1413 | 0.5982 | My Loads page, this harvest |
| Waiting and lines | 33 | 0.0791 | 173 | 0.0732 | Not software. Arrival times, scales and pilers |
| Tare and sugar | 50 | 0.1199 | 249 | 0.1054 | Results feed, 2027 harvest (R-23) |
| GrowerLink sign-on | 21 | 0.0504 | 120 | 0.0508 | Grower Services. Expect more of these when My Loads opens |
| Station open, road, yard | 20 | 0.048 | 110 | 0.0466 | Station notices |
| Payment and contract | 55 | 0.1319 | 297 | 0.1257 | Grower Accounting and Agriculture |
| Not sorted | 0 | 0 | 0 | 0 | Should be zero |
| All calls | 417 | 1 | 2362 | 1 |   |
| Calls that mention a text message | 1 |   |   |   | Asks for a text when a station shuts for heat, not for each load |
| Calls that ask for an app | 0 |   |   |   | Read through all the notes; none |
| Contracts in 2025 | 633 |   |   |   | Ticket file; Grower Services supervisor |
| With a GrowerLink sign-on, about | 590 |   |   |   | Grower Services supervisor |
| To be signed up, about | 43 |   |   |   | R-22 says each grower |

**Sheet: Call log**

| Grower Services call log 2025, with each note sorted |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Columns A to F are from grower\_services\_calls\_2025.csv. Subject is found by formula: the first phrase in the table at the right that appears in the note. Change a phrase or its subject and the counts follow. |   |   |   |   |   |   |   |   |
| Call | Date | Contract | How | Minutes | Note | Subject | Phrase in the note | Subject |
| 2201 | 2025-10-02 | 3953 | email | 5 | Lost two tickets out of both tandems, wants the weights. Read back. | Loads and tickets | lost two tickets | Loads and tickets |
| 2202 | 2025-10-02 | 2394 | email | 10 | Needs net weights for Oct 1. Mailed printout. | Loads and tickets | net weights | Loads and tickets |
| 2203 | 2025-10-02 | 1623 | phone | 8 | Load count again, Pompeys Pillar. | Loads and tickets | load count again | Loads and tickets |
| 2204 | 2025-10-02 | 3679 | phone | 5 | Wants count of loads hauled Wednesday. Read them to him off the screen. | Loads and tickets | count of loads | Loads and tickets |
| 2205 | 2025-10-02 | 3032 | phone | 4 | Left message: how many loads in from 10/1. Called back with number. | Loads and tickets | how many loads | Loads and tickets |
| 2206 | 2025-10-02 | 2292 | phone | 10 | Hauler bills by the load and grower has no list. Faxed one. | Loads and tickets | hauler bills by the load | Loads and tickets |
| 2207 | 2025-10-02 | 3104 | phone | 8 | Are we done with his Edgar loads or is one missing. One was on the other contract, moved it. | Loads and tickets | are we done with his | Loads and tickets |
| 2208 | 2025-10-02 | 3543 | phone | 2 | Wants count of loads hauled 10/1. Read them to him off the screen. | Loads and tickets | loads got counted | Loads and tickets |
| 2209 | 2025-10-02 | 2138 | phone | 10 | Left message: how many loads in from Wednesday. Called back with number. | Loads and tickets | know which contract | Loads and tickets |
| 2210 | 2025-10-02 | 3447 | phone | 10 | Checking truck 14 loads got counted at Hardin. All there. | Loads and tickets | illegible | Loads and tickets |
| 2211 | 2025-10-02 | 3785 | phone | 10 | Wants to know which contract the red Pete was weighed on at Custer. | Loads and tickets | every ticket number | Loads and tickets |
| 2212 | 2025-10-02 | 1605 | phone | 3 | Load count again, Rosebud. Second call. | Loads and tickets | threw tickets | Loads and tickets |
| 2213 | 2025-10-02 | 1661 | phone | 8 | Wants count of loads hauled Oct 1. Read them to him off the screen. | Loads and tickets | tons delivered | Loads and tickets |
| 2214 | 2025-10-02 | 2539 | phone | 5 | How many loads are in so far at St. Xavier? Gave count through last night. | Loads and tickets | right contract | Loads and tickets |
| 2215 | 2025-10-02 | 2827 | phone | 6 | Ticket from Oct 1 illegible, rained on. Read him the net. Second call. | Loads and tickets | tons to date | Loads and tickets |
| 2216 | 2025-10-02 | 3201 | phone | 4 | Lost two tickets out of truck 14, wants the weights. Read back. | Loads and tickets | running total | Loads and tickets |
| 2217 | 2025-10-02 | 2275 | phone | 5 | Wants to know which contract the red Pete was weighed on at Rosebud. | Loads and tickets | tons by truck | Loads and tickets |
| 2218 | 2025-10-02 | 3866 | phone | 3 | Wife keeps the books, needs every ticket number for Oct 1. | Loads and tickets | load list | Loads and tickets |
| 2219 | 2025-10-02 | 2683 | phone | 5 | Driver threw tickets away for 10/1. Wants copies. | Loads and tickets | blew out the window | Loads and tickets |
| 2220 | 2025-10-02 | 1976 | phone | 3 | Checking his son's truck loads got counted at Park City. All there. | Loads and tickets | last night's loads | Loads and tickets |
| 2221 | 2025-10-02 | 2402 | phone | 6 | Are we done with his Huntley loads or is one missing. One was on the other contract, moved it. | Loads and tickets | tons by field | Loads and tickets |
| 2222 | 2025-10-02 | 1893 | email | 5 | Bank wants tons delivered. Emailed total. OK now. | Loads and tickets | list of loads | Loads and tickets |
| 2223 | 2025-10-02 | 1430 | email | 2 | Are we done with his Rosebud loads or is one missing. One was on the other contract, moved it. Called back 4 pm. | Loads and tickets | 11 tickets | Loads and tickets |
| 2224 | 2025-10-02 | 1664 | phone | 5 | Wife keeps the books, needs every ticket number for 10/1. | Loads and tickets | shows nothing for | Loads and tickets |
| 2225 | 2025-10-02 | 1437 | phone | 10 | Checking the neighbor's truck loads got counted at Park City. All there. Left voicemail. | Loads and tickets | comparing his book | Loads and tickets |
| 2226 | 2025-10-02 | 2861 | phone | 8 | Complained about the wait at Rosebud on Oct 1. | Waiting and lines | two partners split | Loads and tickets |
| 2227 | 2025-10-02 | 3265 | walk-in | 12 | Piler down at Rosebud, trucks sat an hour. | Waiting and lines | about the wait | Waiting and lines |
| 2228 | 2025-10-02 | 1699 | phone | 3 | Forgot user name. Done. | GrowerLink sign-on | line out to | Waiting and lines |
| 2229 | 2025-10-02 | 1829 | phone | 3 | New phone, GrowerLink code goes to the old one. Fixed. Done. | GrowerLink sign-on | trucks waiting | Waiting and lines |
| 2230 | 2025-10-02 | 2592 | email | 12 | Asks if Bighorn Flat is open Sunday. Yes. | Station open, road, yard | avoid the line | Waiting and lines |
| 2231 | 2025-10-02 | 3680 | walk-in | 4 | Closed for heat? Told him back on tomorrow 6 am. Will call again. | Station open, road, yard | piler down | Waiting and lines |
| 2232 | 2025-10-03 | 1686 | phone | 6 | Left message: how many loads in from Oct 2. Called back with number. | Loads and tickets | sugar results | Tare and sugar |
| 2233 | 2025-10-03 | 1676 | phone | 8 | Are we done with his Rosebud loads or is one missing. One was on the other contract, moved it. | Loads and tickets | sugar tests | Tare and sugar |
| 2234 | 2025-10-03 | 3060 | phone | 8 | Ticket from 10/1 illegible, rained on. Read him the net. | Loads and tickets | dirt tare | Tare and sugar |
| 2235 | 2025-10-03 | 2582 | email | 5 | Driver threw tickets away for Oct 2. Wants copies. | Loads and tickets | tare came back | Tare and sugar |
| 2236 | 2025-10-03 | 1378 | phone | 2 | Bank wants tons delivered. Emailed total. | Loads and tickets | how many samples | Tare and sugar |
| 2237 | 2025-10-03 | 2530 | phone | 2 | Needs net weights for Oct 2. Mailed printout. | Loads and tickets | sugar lower | Tare and sugar |
| 2238 | 2025-10-03 | 2339 | phone | 12 | Tons to date again, calls every few days. | Loads and tickets | forgot user name | GrowerLink sign-on |
| 2239 | 2025-10-03 | 2817 | phone | 10 | Wife keeps the books, needs every ticket number for 10/2. | Loads and tickets | code goes to the old | GrowerLink sign-on |
| 2240 | 2025-10-03 | 2732 | walk-in | 5 | Wife keeps the books, needs every ticket number for Wednesday. | Loads and tickets | locked out | GrowerLink sign-on |
| 2241 | 2025-10-03 | 1439 | phone | 6 | Asked if loads from Oct 1 were all put on the right contract. They were. | Loads and tickets | cannot log in | GrowerLink sign-on |
| 2242 | 2025-10-03 | 1649 | phone | 2 | Are we done with his Pompeys Pillar loads or is one missing. One was on the other contract, moved it. | Loads and tickets | open sunday | Station open, road, yard |
| 2243 | 2025-10-03 | 2763 | phone | 2 | Wants running total so he knows when to stop digging. | Loads and tickets | closed for heat | Station open, road, yard |
| 2244 | 2025-10-03 | 1591 | phone | 5 | Wants to know which contract both tandems was weighed on at Rosebud. | Loads and tickets | gate post | Station open, road, yard |
| 2245 | 2025-10-03 | 1217 | phone | 8 | Checking the neighbor's truck loads got counted at Lovell. All there. | Loads and tickets | mud on highway | Station open, road, yard |
| 2246 | 2025-10-03 | 2725 | phone | 2 | Lost two tickets out of the red Pete, wants the weights. Read back. | Loads and tickets | when the station shuts | Station open, road, yard |
| 2247 | 2025-10-03 | 2538 | phone | 2 | Are we done with his Custer loads or is one missing. One was on the other contract, moved it. | Loads and tickets | settlement check | Payment and contract |
| 2248 | 2025-10-03 | 2645 | phone | 2 | How many loads are in so far at Lovell? Gave count through last night. Called back 4 pm. | Loads and tickets | payment date | Payment and contract |
| 2249 | 2025-10-03 | 2720 | phone | 3 | Asking for tons by truck, his son's truck. | Loads and tickets | 1099 | Payment and contract |
| 2250 | 2025-10-03 | 2274 | phone | 3 | Wife keeps the books, needs every ticket number for Oct 2. | Loads and tickets | direct deposit | Payment and contract |
| 2251 | 2025-10-03 | 3153 | walk-in | 5 | Wants load list for Hysham to pay his truckers. | Loads and tickets | new field | Payment and contract |
| 2252 | 2025-10-03 | 2602 | phone | 6 | Needs net weights for 10/1. Mailed printout. | Loads and tickets | acres on contract | Payment and contract |
| 2253 | 2025-10-03 | 3721 | walk-in | 6 | How many loads are in so far at Edgar? Gave count through last night. | Loads and tickets | share transfer | Payment and contract |
| 2254 | 2025-10-03 | 3829 | email | 2 | Wants to know which contract truck 6 was weighed on at Bighorn Flat. | Loads and tickets | lease out shares | Payment and contract |
| 2255 | 2025-10-03 | 1740 | phone | 5 | Are we done with his Park City loads or is one missing. One was on the other contract, moved it. | Loads and tickets | check amount | Payment and contract |
| 2256 | 2025-10-03 | 3131 | phone | 3 | Wants load list for Rosebud to pay his truckers. | Loads and tickets | hauling rates | Payment and contract |
| 2257 | 2025-10-03 | 1669 | phone | 4 | Lost two tickets out of truck 6, wants the weights. Read back. Left voicemail. | Loads and tickets |   |   |

… (360 more rows in the original file)

**Sheet: Past projects**

| How our estimates have compared with hours worked |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the Finished projects sheet. AD-23-09 includes 260 hours added by approved change after the estimate, so those are taken out before comparing. |   |   |   |   |   |   |   |
| Project | Title | Kind | Estimated | Worked | Added later by change | Ratio | Used as |
| AD-21-07 | GrowerLink portal, first release | Web pages and services | 620 | 738 | 0 | 1.1903 | Web |
| AD-22-03 | Payroll time-clock interface, factory | Clock terminals, serial | 340 | 537 | 0 | 1.5794 | Device |
| AD-22-11 | Contract renewal forms | Web pages and services | 410 | 484 | 0 | 1.1805 | Web |
| AD-23-02 | Tare lab balance and polarimeter capture | Lab instruments, serial | 280 | 437 | 0 | 1.5607 | Device |
| AD-23-09 | Agronomy field map | Web pages and services | 540 | 906 | 260 | 1.1963 | Web |
| AD-24-04 | Rail pulp scale capture | Scale indicator, field install | 460 | 722 | 0 | 1.5696 | Device |
| AD-24-08 | Warehouse tote labels | Printers and scanners | 300 | 459 | 0 | 1.53 | Device |
| AD-25-05 | AP approval routing | Web pages and services | 220 | 262 | 0 | 1.1909 | Web |
|   | Kind |   | Estimated | Worked | Factor | Projects |   |
| Web | Web pages and services |   | 1790 | 2130 | 1.1899 | 4 |   |
| Device | Device, instrument and field |   | 1380 | 2155 | 1.5616 | 4 |   |
| The ratios are close together within each kind (web 1.18 to 1.20, device 1.53 to 1.58), so one factor for each is fair. The v0.9 hours are made the same way ("most likely case, taken on the department's usual sheet"), so the same factors apply. Field installation is treated as device work because … |   |   |   |   |   |   |   |

**Sheet: Timesheets**

| Hours each person really has for projects |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks ending Jan 9 to May 29, 2026. The plan counts 40 hours a week (20 for Larry). The records show that support and meetings take a large part of the week. |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Name | Category | Hours | Name | Project | Production support | Meetings and admin | Leave and holiday | Weeks | Weeks with no leave | Project hours a week, no leave | Project hours a week, all weeks |
| 2026-01-09 | Alejandra Bradley | Project | 26.5 | Alejandra Bradley | 540 | 131 | 121 | 48 | 21 | 19 | 27.2632 | 25.7143 |
| 2026-01-09 | Alejandra Bradley | Production support | 2.5 | Carlos Yang | 515 | 117.5 | 119.5 | 88 | 21 | 18 | 27.3333 | 24.5238 |
| 2026-01-09 | Alejandra Bradley | Meetings and administration | 11 | Sven Flores | 427 | 222 | 119 | 72 | 21 | 16 | 22.375 | 20.3333 |
| 2026-01-09 | Carlos Yang | Project | 27.5 | Larry Ferguson | 190.5 | 462 | 99.5 | 88 | 21 | 18 | 9.9167 | 9.0714 |
| 2026-01-09 | Carlos Yang | Production support | 1 | Michelle Martinez | 429.5 | 183.5 | 155 | 72 | 21 | 16 | 22.0625 | 20.4524 |
| 2026-01-09 | Carlos Yang | Meetings and administration | 11.5 | Luis Carlson | 359.5 | 308 | 100.5 | 72 | 21 | 16 | 18.4062 | 17.119 |
| 2026-01-09 | Sven Flores | Project | 11.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Sven Flores | Production support | 11 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Sven Flores | Meetings and administration | 9.5 | "No leave" weeks are used for summer 2026, where leave is taken off by date. "All weeks" is used for November 2026 to August 2027, where leave dates are not known yet. |   |   |   |   |   |   |   |   |
| 2026-01-09 | Sven Flores | Leave and holiday | 8 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Larry Ferguson | Project | 10 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Larry Ferguson | Production support | 25.5 | Assumption: all other project work stops and support stays at its January to May level. Summer may be quieter or busier; there is no summer record in the folder. |   |   |   |   |   |   |   |   |
| 2026-01-09 | Larry Ferguson | Meetings and administration | 4.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Michelle Martinez | Project | 22 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Michelle Martinez | Production support | 13 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Michelle Martinez | Meetings and administration | 5 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Luis Carlson | Project | 21 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Luis Carlson | Production support | 17 |   |   |   |   |   |   |   |   |   |
| 2026-01-09 | Luis Carlson | Meetings and administration | 2 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Alejandra Bradley | Project | 31.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Alejandra Bradley | Production support | 5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Alejandra Bradley | Meetings and administration | 3.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Carlos Yang | Project | 28.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Carlos Yang | Production support | 4.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Carlos Yang | Meetings and administration | 7 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Sven Flores | Project | 23 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Sven Flores | Production support | 12 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Sven Flores | Meetings and administration | 5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Larry Ferguson | Project | 9.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Larry Ferguson | Production support | 27.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Larry Ferguson | Meetings and administration | 3 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Michelle Martinez | Project | 23.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Michelle Martinez | Production support | 8.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Michelle Martinez | Meetings and administration | 8 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Luis Carlson | Project | 14.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Luis Carlson | Production support | 16 |   |   |   |   |   |   |   |   |   |
| 2026-01-16 | Luis Carlson | Meetings and administration | 9.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Alejandra Bradley | Project | 31.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Alejandra Bradley | Production support | 5.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Alejandra Bradley | Meetings and administration | 3 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Carlos Yang | Leave and holiday | 40 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Sven Flores | Project | 25 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Sven Flores | Production support | 10.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Sven Flores | Meetings and administration | 4.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Larry Ferguson | Project | 10 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Larry Ferguson | Production support | 27 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Larry Ferguson | Meetings and administration | 3 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Michelle Martinez | Project | 16.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Michelle Martinez | Production support | 11 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Michelle Martinez | Meetings and administration | 4.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Michelle Martinez | Leave and holiday | 8 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Luis Carlson | Project | 14 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Luis Carlson | Production support | 11.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Luis Carlson | Meetings and administration | 6.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-23 | Luis Carlson | Leave and holiday | 8 |   |   |   |   |   |   |   |   |   |
| 2026-01-30 | Alejandra Bradley | Project | 28.5 |   |   |   |   |   |   |   |   |   |
| 2026-01-30 | Alejandra Bradley | Production support | 4.5 |   |   |   |   |   |   |   |   |   |

… (320 more rows in the original file)

… (8 more sheets in the original file: Days off, Task hours, Capacity, Schedule, Travel, v0.9 cost, Recommended cost, Operating money)

## GRS\_feasibility\_determination.docx

[Open the file](output/GRS_feasibility_determination.docx) · Word document, 176 KB

**To:** Capital Review Committee: Sara Sanders (chair), Jorge Maldonado, Jeanette Knight  
**From:** Alejandra Bradley, Senior Developer **Date:** June 12, 2026 **For decision:** June 18, 2026

#### Determination

**No. The system in design version 0.9 cannot open on September 8, does not meet the requirements, and does not fit the money.** With the links we have, it would slow the scales at five stations and stop a station whose data link is down for more than 20 minutes. The plan needs 828 hours from Sven Flores, who has about 175. It costs \$527,748 as proposed, and the Committee can release no more than \$484,000 for known work.

**I recommend this instead.** Keep StationTicket at all 18 stations for the 2026 harvest. On opening day, give growers a My Loads page in GrowerLink that shows each load by 7 the next morning, from every station. Calls about loads and tickets were 57 percent of what Grower Services handled last fall. Put the new station system in all 18 stations by August 27, 2027, on a changed design that keeps working when the link does not. That date depends most on Sven's time being protected and on the first two stations passing their tests by April 30, 2027. The cost is \$63,000 now and about \$291,000 from November, \$354,000 in all, plus \$41,600 of operating money to extend StationTicket.

**One step comes before the meeting.** Without the extension, StationTicket stops printing tickets at midnight on September 15, one week into early dig. Our right to extend it ends on Wednesday, June 17, the day before the Committee meets.

##### What must be done

| **By**                                                            | **Who**                                      | **What**                                                                                                                                                                                                                                      |
|-------------------------------------------------------------------|----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon., June 15.** Last moment: Wed., June 17, 4 p.m. in Billings | Jorge Maldonado (Sara Sanders if he is away) | Sign and email the notice to Tallgrass extending StationTicket for twelve months, \$41,600. The wording is on the last page. A Director may not sign for this amount. Payment is due 30 days after the notice: July 15 if it goes on June 15. |
| **Thu., June 18**                                                 | The Committee                                | Release **\$63,000** for My Loads, a bench proof of the new station system, and a revised design. Hold the rest. Place no orders for RFID, traffic lights or contract developers.                                                             |
| **Thu., June 18**                                                 | Jorge Maldonado and Sara Sanders             | Agree to the requirement changes in section 5.                                                                                                                                                                                                |
| **Fri., June 26**                                                 | Jorge Maldonado                              | Tell the Board chair that the 18 stations move from September 2026 to the 2027 harvest. That date is the Board's own requirement, so ask the Board to confirm the change on September 24.                                                     |
| **Fri., Aug. 28**                                                 | Jorge Maldonado                              | See that Grower Services has signed up the 43 or so contracts that have no GrowerLink sign-on.                                                                                                                                                |
| **Thu., Nov. 19**                                                 | The Committee                                | Meet to decide the second release, about **\$291,000**, on the bench results and the revised design. Jeanette Knight brings a price from Tallgrass for cover after September 15, 2027.                                                        |

#### 1. Why version 0.9 is not feasible

I tested the design three ways: whether it does what is required, whether it can be ready, and whether it can be paid for. It fails each one separately, so fixing one would not save it.

##### It would lengthen the lines

In this design the station asks the Billings data center 21 questions for each load, one after another, and the truck waits on the scale for the answers. Carlos timed this from our Billings office and got 1.7 seconds. That is right for Billings. At the five satellite stations each answer takes about nine times as long, and the same 21 add about 15 seconds to a load that took 71 seconds in 2025. Those stations took a third of last year's loads, and their links cannot be changed before 2027.

(picture: Figure 1. Time version 0.9 adds to each load, by station. R-02 allows none.)

Figure 1. Time version 0.9 adds to each load, by station. R-02 allows none.

It matters most at Rosebud, where every truck crosses the one scale twice. In its busiest hour last year Rosebud weighed in 49 loads, which is about all the scale can do. With 15 more seconds a load it could do 41. I ran October 10, 2025 again with the added time. Each truck would have waited a further 17 to 24 minutes, on average, each time it came to the scale, and the longest waits would have been 43 to 59 minutes. That was already one of the two days when trucks stood past the county road.

The design counts on saving 11 seconds by taking the weight before the indicator reports it steady. I do not count it. The indicators are certified for the steady weight they report, and growers are paid on that weight (R-03). Even with the saving, the satellite stations would be about 4 seconds slower than last year.

##### It would stop stations when the link is down

R-09 says a station goes on receiving however long its link is down, and Mr. Maldonado has said the one thing he cannot have is a station that cannot take beets. Version 0.9 stops after 25 tickets or 20 minutes. On last year's record that would have stopped a station 32 times and held up 870 loads. The worst case was October 9, when Rosebud's link was down from 12:52 to 7:30 p.m. on the season's second-busiest day there: 255 loads. StationTicket does not need the link to weigh, so last year the station kept working.

Tickets taken while the link is down would also have no number until it came back. The sample in the sack could not be matched to its load, and the grower would be given the station average.

##### It cannot be ready

The plan adds up everyone's hours and finds 3,000 available for 2,946 needed. Three things are wrong with that.

- **People do not have 40 project hours a week.** Our time records since January show 27 for Carlos and me, 22 for Sven and 10 for Larry Ferguson. The rest is support, meetings and administration. Leave and the August calibration week are not taken out of the plan either.

- **Our estimates run short by a steady amount.** On eight finished projects, web work took 1.19 times the estimate and device work 1.56 times. The spread around those figures is small.

- **The work cannot be shared out.** Only Sven has worked with scale indicators. The plan gives him 530 hours, or 828 with our usual overrun. He has about 175. Even if he did no support at all, he would have 312.

(picture: Figure 2. Hours needed and hours available before the freeze. Contract developers are not shown.)

Figure 2. Hours needed and hours available before the freeze. Contract developers are not shown.

Station work has the same problem. Eighteen stations at two days each is 36 days for our one crew, and the plan allows 20. RFID readers ordered on June 22 arrive on September 28, after opening and inside the change freeze, and the supplier will not expedite them. A contract developer could not help Sven in time: the first is free on August 3, and he has not worked on truck scales.

##### It costs more than can be released

The ceiling is \$550,000, but 12 percent is contingency that may not be given to known work. That leaves \$484,000. The design is \$43,748 over that on its own figures. With our usual overrun, travel, a second printer at the two-lane stations and the time of Luis Carlson's helper, I estimate \$680,000 (\$615,000 without the helper). Anything over the ceiling needs a Board vote, and the next one possible is September 24.

#### 2. What we can commit to for this harvest

**All 18 stations open on StationTicket on September 8 and October 1 as they did last year.** Scale time, printed tickets, work through link outages and the October 23 settlement do not change, because nothing that affects them changes. New StationTicket keys go on the station computers before the freeze.

**My Loads opens in GrowerLink on September 8.** A grower sees every load on his or her contracts: date, station, truck, field, weights and ticket number. The 2025 tickets are there too, and the list can be downloaded as a spreadsheet. Loads from opening day show on the morning of September 9.

This is what growers have been asking for. I sorted all 417 calls Grower Services logged last October and November:

| **What the call was about**                                                                     | **Calls** | **Share** | **What answers it**                   |
|-------------------------------------------------------------------------------------------------|-----------|-----------|---------------------------------------|
| Loads and tickets: how many, what weight, which contract, a lost ticket, a list for the trucker | 238       | 57%       | My Loads, this harvest                |
| Payment and contract                                                                            | 55        | 13%       | No change                             |
| Tare and sugar                                                                                  | 50        | 12%       | 2027 harvest (R-23)                   |
| Waiting and lines                                                                               | 33        | 8%        | Not software, see below               |
| GrowerLink sign-on                                                                              | 21        | 5%        | Grower Services; expect more at first |
| Station open or closed, road, yard                                                              | 20        | 5%        | No change                             |

It can be done in the time because it does not touch the stations. StationTicket already sends each station's tickets to our file share every night, and all are there by 2 a.m. When a link is down the file comes late, but no outage in 2025 would have held one past 7 a.m. The license lets us use these files without a fee. The same files give Agriculture a receiving report by 6 a.m., with loads by contract across all stations. My figures show the page tested by August 19, with seven working days in hand.

**What it will not do.** The chief complaint at the annual meeting was waiting at the scale, and My Loads does not shorten a line. Nor would version 0.9 have. At Rosebud and Bighorn Flat the scale itself is full in the afternoon peak. What would help there is spreading the custom haulers' arrivals or a second scale, and both are outside this project.

**I also looked at putting the new system in one station this harvest.** At best it would be ready on September 18. The freeze begins August 31, so the answer is no. Using the original estimates without our usual overrun, it is still September 8.

#### 3. What waits, and until when

The new station system goes into all 18 stations by **August 27, 2027**, before the 2027 freeze. It should be built on the station service that Carlos describes in Appendix A of his design. A small computer in each scale house holds the rules and the tickets, and sends them to Billings in the background. A truck never waits for the link, and a station works as long as it has power.

Carlos set it aside for two reasons. It adds equipment, which I price at about \$49,000 with spares. And a station would not know at once what others had accepted on the same contract. Last year a contract used more than one station on 153 of 5,837 contract-days, and on only 4 in early dig, when overruns matter most. I think both are worth accepting for a station that does not stop.

| **Date**          | **What is finished**                                                                                                                                                                                  |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Oct. 30, 2026     | Bench proof: the station service with a Tricor indicator, replaying Rosebud's busiest day with the link unplugged. A written finding on the Weighline 5 indicator. Revised design, estimate and plan. |
| Nov. 19, 2026     | Committee decides the second release. Work starts November 23 and equipment is ordered that week.                                                                                                     |
| Jan. to Apr. 2027 | Computers mounted and wired. Software built and tested on all three kinds of indicator.                                                                                                               |
| Apr. 30, 2027     | First two stations, Huntley and Ballantine, accepted with test weights. **If this date is missed, the Committee is told at once and we buy StationTicket cover for the fall.**                        |
| July 30, 2027     | All 18 stations connected and proved.                                                                                                                                                                 |
| Aug. 27, 2027     | In service: rehearsed, calibrated and operators' training under way. The authorization closes August 31.                                                                                              |

**This depends on** five things:

- The Committee deciding in November. A later start uses up margin that is thin: about a week, and then August.

- Sven being kept on this work. When a factory or rail scale fails, he goes. His 2027 load is under half of his project time, but only because RFID, lights and the lab link are left out.

- A lawful steady weight from the Weighline 5 at Lodge Grass, St. Xavier and Frannie. It has no document and gives no sign when it is steady. If Sven finds none, operators there read the display and type the weight.

- About 190 hours from Larry between November and April, agreed with his manager. If he is late, the new system writes the same nightly file he loads today.

- Written agreement from the Montana and Wyoming weights-and-measures offices to how the new system takes the weight.

**The main risk in 2027.** The StationTicket extension can be used once, and it ends September 15, 2027, two weeks before main harvest opens. After that there is nothing to fall back on at the stations. Tallgrass may sell us more time but does not have to, which is why I ask for a price by November and set the April 30 test.

#### 4. What it costs

| **Charged to the AFE**             | **Amount**    | **What it buys**                                                                                                  |
|------------------------------------|---------------|-------------------------------------------------------------------------------------------------------------------|
| First release, June 18             | \$63,000      | My Loads \$32,700. Bench proof and revised design \$25,600. One computer, printer and travel \$3,800. Rounded up. |
| Second release, Nov. 19 (estimate) | \$291,000     | Labor \$205,400. Station computers and printers \$77,000. Travel \$8,100. Rounded up.                             |
| **Both**                           | **\$354,000** |                                                                                                                   |
| Most that can be released          | \$484,000     | \$550,000 less 12 percent contingency                                                                             |
| Left unreleased                    | \$130,000     | Stays with the Committee. It is not a target, and lapses August 31, 2027.                                         |

Labor is at our usual overrun, not at the first estimate, and contingency is not used. If the second release took half as many hours again, the total would be about \$457,000 and would still fit.

**Operating money, from Agriculture's budget.** In the year to August 31, 2026 the extension (\$41,600) and two months of hosting (\$3,800) leave \$14,600 of the \$60,000. In the next year hosting takes \$22,800 and leaves \$37,200. A second year of StationTicket at the same price would be \$4,400 more than that.

#### 5. Requirement changes to agree on June 18

Of the 46 requirements, 14 are met this harvest, 17 are met for the 2027 harvest, 6 need different wording, and 9 are dropped from this authorization. The workbook lists every one with its reason. No design could meet R-05 and R-14 as written together with R-09. A single company-wide sequence and a live allotment need every link to be up, and R-09 says stations must work when links are down.

| **No.** | **New wording**                                                                                                                                                   | **Who agrees**  |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| R-05    | Ticket numbers run unbroken **at each station**, with the station number in front. (This is how StationTicket numbered all 60,176 tickets in 2025, with no gaps.) | Sara Sanders    |
| R-31    | Crop year and the seven-digit number **together** identify a ticket. Do not widen the number; that would change 41 settlement programs for no gain.               | Sara Sanders    |
| R-11    | Take the weight within two seconds of **the indicator reporting it steady**, not of the truck stopping.                                                           | Jorge Maldonado |
| R-14    | Count this station's loads at once, and other stations' loads **as last received**, normally within minutes.                                                      | Jorge Maldonado |
| R-17    | Stations see a changed allotment within five minutes **while their link is up**, and as soon as it returns if it is not.                                          | Jorge Maldonado |
| R-44    | All 18 stations are in service on the new system for the opening of the **2027** harvest.                                                                         | The Board       |

| **Dropped**                                            | **Why**                                                                                                                                                                                                                                            |
|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-19, R-20 RFID. Marked M, so Mr. Maldonado must agree | It would take about \$224,000, nearly half of what can be released. The design claims no time saved, and the Rosebud lead says the screen answers at once when the truck number is keyed. If Agriculture wants it, try one lane and time it first. |
| R-24 text for each load; R-25 phone app                | Growers on the panel did not want 30 messages a day, and no one asked for an app. One call in 417 mentions a text, and it was about stations closing for heat. My Loads works in a phone's browser.                                                |
| R-12 traffic lights                                    | \$56,500, with no time in the plan to fit them. Nobody interviewed asked for them.                                                                                                                                                                 |
| R-33 lab instruments                                   | The lab says keying works. It needs Sven, who is needed for the stations.                                                                                                                                                                          |
| R-21 plate photographs; R-37, R-38 piler and pile logs | Marked C. No software is needed to start a written piler log this harvest.                                                                                                                                                                         |

Eight requirements marked M wait for the 2027 harvest: R-06, R-15, R-23, R-29, R-32, R-39, R-40 and R-45. For this harvest they stand as they do today. Five of them come from Finance (R-06 voids, R-29 daily matching, R-39 sign-on, R-40 record of changes, R-45 lost tickets), so Ms. Sanders should agree to the later date.

#### 6. What I assumed

- All other project work stops for the people named, and support stays at its January to May level. We have no summer records.

- My reading of the indicator certificates is right. If the states disagree, R-02 still fails at the satellite stations.

- The plan's hours were made the way our past estimates were, as its note says. We have no history for IBM i work, so I used the web figure.

- The 2027 harvest opens on September 7 and the freeze starts August 30, the same pattern as this year.

- New printers are bought for every lane. Equipment ordered in November costs 5 percent more, because the quote lapses July 21. A night away costs \$140 a person.

- Reading the nightly files is not a change to a receiving or settlement system, so the freeze does not stop a repair to My Loads.

I did not write the design, but the Committee should know that its plan gives me 416 hours of the work, and the recommendation gives me about 470 on the same basis.

#### Notice to Tallgrass, ready to sign

[TABLE]

Send it by email before 4 p.m. Billings time (5 p.m. Central) so that it counts as received that day. Keep the confirmation. New keys should be on all 18 station computers by August 28, before the freeze.
