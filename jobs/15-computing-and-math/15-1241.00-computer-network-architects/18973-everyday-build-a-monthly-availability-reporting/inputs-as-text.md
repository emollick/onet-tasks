# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_B\_Service\_Levels.pdf

[Open the file](inputs/Exhibit_B_Service_Levels.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Agreement No. BRTC-BES-2025-031 – Exhibit B
Page B-1
EXHIBIT B
SERVICE LEVELS
to Business Ethernet Service Agreement No. BRTC-BES-2025-031
between Brazos Ridge Telephone Cooperative, Chama, New Mexico (“Provider”)
and Tres Valles Community Health, Española, New Mexico (“Customer”)
Effective July 1, 2025
B.1 Services and point of measurement
This Exhibit applies to each Ethernet service on the service schedule (each a “Service”). Each Service is
measured on its own, at the Provider port that faces the Customer site. Class A is ring-protected fiber, Class
B is single-path fiber and Class C is fixed wireless.
B.2 Measurement Period
The Measurement Period is the calendar month, from 00:00 on the first day to 24:00 on the last day,
Mountain local time, every day and every hour. “Total Minutes” are the minutes that actually elapse in that
period. In March and November the clock change makes the month one hour shorter or longer. For a Service
accepted during the month, Total Minutes run from 00:00 on the acceptance date. For a Service
disconnected during the month, they run to 24:00 on the disconnect date.
B.3 Outage
(a) An “Outage” is a period in which a Service cannot pass traffic, or in which frame loss is above 1
percent for five minutes or more.
(b) An Outage starts at the earlier of the time Provider’s network management system (“NMS”) records the
fault and the time Customer opens a trouble ticket for it, where Provider confirms a fault in the Service.
It ends when the NMS records the Service restored. Where ticket times and NMS times otherwise
differ, NMS time is used.
(c) Interruptions of the same Service that are less than 15 minutes apart are one Outage, from the start of
the first to the end of the last.
(d) An interruption shorter than 60 seconds that is not combined with another under (c) is not an Outage.
(e) The minutes of an Outage that runs past the end of a month are divided between the two months at
24:00. The Outage itself is counted once, in the month it starts.
B.4 Excluded time
The following time is taken out of an Outage. What is left is “Countable Minutes”. Time is excluded only
where a ticket or maintenance notice documents the reason.
(a) Scheduled Maintenance. Time inside the window stated in a maintenance notice, where the notice was
emailed to Customer at least five full business days before the day of the window and the window falls
between 00:00 and 05:00. Time outside the stated window is not excluded. Work without that notice is
not Scheduled Maintenance. Weekends and federal holidays are not business days.
(b) Customer causes. Loss of power at the Customer site, or faults in or work on Customer equipment.
(c) Site access. Time Provider’s technician waits to be let into the Customer site, as logged in the ticket.
(d) Force majeure. Wildfire, flood, or the order of a public authority, where Provider sends Customer
written notice within three business days of the start. Wind, snow, lightning and other ordinary
weather, and damage to Provider’s cable by third parties, are not force majeure.

--- page 2 of 3 ---
Agreement No. BRTC-BES-2025-031 – Exhibit B
Page B-2
B.5 Availability
Availability for a Service is:
Availability (%) = (Total Minutes – Countable Minutes) ÷ Total Minutes × 100
Excluded time is not taken out of Total Minutes. Times are carried to the second. Minutes are shown to one
decimal. Availability is rounded to three decimals, and the rounded figure is the one compared with the
target and the credit table. Availability for all Services together is the same formula applied to the sums of
Total Minutes and Countable Minutes.
Class
Monthly Availability target
A
99.990%
B
99.900%
C
99.500%
B.6 Service credits
If a Service misses its target, Customer is credited a percentage of that Service’s monthly charge for the
same month:
Class A
Credit
Class B
Credit
Class C
Credit
99.990 or more
none
99.900 or more
none
99.500 or more
none
99.900 to 99.989
5%
99.500 to 99.899
10%
99.000 to 99.499
10%
99.500 to 99.899
10%
99.000 to 99.499
20%
below 99.000
25%
below 99.500
25%
below 99.000
35%
Provider applies credits to the next invoice. Customer need not file a claim.
B.7 Chronic Service
A Service is “Chronic” for a month if, in the 90 days ending on the last day of that month, three or more
Outages started that each had more than 30 Countable Minutes. Customer may end a Chronic Service
without early termination charges on 30 days’ notice.
B.8 Monthly report
By the tenth business day of each month Provider shall send Customer a report for the month before,
showing:
(a) for each Service: class, target, Total Minutes, Countable Minutes, Availability, whether the target was
met, and Availability for each of the two months before;
(b) for each Service: the number of Outages that started in the month and had Countable Minutes, and the
mean time to restore, which is the average Countable Minutes of those Outages, each taken whole even
if it ends in the next month;
(c) a list of every Outage with any time in the month, including those wholly excluded, with start, end,
length, excluded time and the reason for it, and the ticket or notice number;
(d) credits due, by Service and in total;
(e) any Chronic Service; and
(f) Availability for all Services together.

--- page 3 of 3 ---
Agreement No. BRTC-BES-2025-031 – Exhibit B
Page B-3
B.9 Written procedure
Provider shall prepare the report by a written procedure accepted by Customer. The procedure shall name
the data sources, the steps, who prepares and who reviews the report, how excluded time is decided and
recorded, how a report is corrected, and how records are kept. Customer may question a report within 15
business days of receiving it. Provider shall answer within 10 business days and, if a figure changes, issue a
corrected report with a revision number. Provider shall keep each report and the data behind it for 24
months.
```

## NOC\_export\_notes.docx

[Open the file](inputs/NOC_export_notes.docx) · Word document, 38 KB

**Notes on the TVCH exports**

To: Samir Hawkins  
From: Pedro Taylor, NOC supervisor  
Date: June 2, 2026

Samir, here are the pulls for the Tres Valles report. They cover March 1 through May 31 so you have the two earlier months and the 90 days. Some things to know about each one.

**NMS events (csv)**

- Saved search “TVCH service ports”. Event times are UTC. Everything else we keep is Mountain local.

- LINK_DOWN and LINK_UP are the port losing and regaining carrier (or the radio losing the link). LOSS_ALARM and LOSS_CLEAR are frame loss above 1% for five minutes or more. The alarm comes in after five minutes, but the time shown is when the loss began. DYING_GASP is for information only and has no clear.

- Every down or alarm in this file has its matching clear. I ran it to midnight UTC at the end of June 1 so nothing is left hanging over month end.

- The NMS keeps events for 120 days, then they are gone.

**Tickets (csv)**

- One row per service. Times are Mountain local, to the minute. A parent ticket ties together services hit by the same fault.

- NMS-AUTO tickets open once a port has been down two minutes or a loss alarm comes in. They are held back while a maintenance window is open, so planned work normally has no ticket.

- hold_start and hold_end are used when the tech cannot go on with the repair. The reason is in the next column.

- restored_mt is typed in by the tech.

**Cause codes**

| Code     | Meaning                                                |
|----------|--------------------------------------------------------|
| FIB-CUT  | Fiber cut or damage, any party                         |
| EQP-FAIL | Our equipment or power plant failed, including the NID |
| EQP-OPT  | Optic failed or dirty                                  |
| RAD-RF   | Radio path, alignment, interference, radio lockup      |
| CFG-ERR  | Our configuration mistake                              |
| PLN-MNT  | Planned work                                           |
| CUS-PWR  | Power at customer site                                 |
| CUS-EQP  | Customer equipment or customer work                    |
| FM-FIRE  | Wildfire                                               |
| UNK      | Service fault, cause not found                         |
| NTF      | No trouble found on our service                        |
| DUP      | Duplicate, see parent                                  |
| ADM      | Order, billing or account request, no fault            |

**Maintenance notices (xlsx) and service inventory (xlsx)**

- The notice log is for all business customers, so it has services in it that are not TVCH.

- The inventory comes from the billing system. The annex radio at El Rito came out at the end of March and Vallecitos went in on May 11.

**Who does what from here**

- Emma Tucker will run the report each month. She works day shift in the NOC, knows Excel and has logins to the NMS, the ticket system and the notice log. She does not write scripts.

- You review it before it goes out. If you are away, I do.

- Igor Warren in billing enters credits. He closes the invoice run on the 20th.

- Reports and exports can live on the NOC share under Reports\TVCH, one folder per month. It is backed up nightly and nothing there is deleted automatically.

Pedro

## TVCH\_service\_inventory.xlsx

[Open the file](inputs/TVCH_service_inventory.xlsx) · Excel workbook, 7 KB

**Sheet: Services**

| Service inventory - Tres Valles Community Health (account 10-3382) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Brazos Ridge Telephone Cooperative. Exhibit B service schedule, as of 2026-06-02. Dates are acceptance and disconnect dates. |   |   |   |   |   |   |   |   |   |   |   |
| Service ID | Site | Town | Class | Access | Bandwidth | Monthly charge | Node | Port | In service | Disconnected | Status |
| BR-20411 | Española Admin Office &amp; Data Room | Española | A | Ring-protected fiber | 2 Gbps | 2350 | esp-agg-01 | ge-0/0/11 | 2025-07-01 |   | Active |
| BR-20412 | Chama Health Center | Chama | A | Ring-protected fiber | 1 Gbps | 1420 | cha-agg-01 | ge-0/0/6 | 2025-07-01 |   | Active |
| BR-20413 | Tierra Amarilla Health Center | Tierra Amarilla | A | Ring-protected fiber | 1 Gbps | 1420 | tam-agg-01 | ge-0/0/3 | 2025-07-01 |   | Active |
| BR-20414 | Abiquiú Clinic | Abiquiú | B | Fiber, single path | 500 Mbps | 860 | abi-acc-01 | ge-0/0/2 | 2025-07-01 |   | Active |
| BR-20415 | El Rito Clinic | El Rito | B | Fiber, single path | 500 Mbps | 860 | elr-acc-01 | ge-0/0/4 | 2025-07-01 |   | Active |
| BR-20416 | Coyote Clinic | Coyote | B | Fiber, single path | 500 Mbps | 860 | coy-acc-01 | ge-0/0/1 | 2025-07-01 |   | Active |
| BR-20417 | Canjilon Clinic | Canjilon | B | Fiber, single path | 200 Mbps | 690 | can-acc-01 | ge-0/0/1 | 2025-07-01 |   | Active |
| BR-20418 | Cebolla Clinic | Cebolla | B | Fiber, single path | 200 Mbps | 690 | ceb-acc-01 | ge-0/0/5 | 2025-07-01 |   | Active |
| BR-20419 | Ojo Caliente Clinic | Ojo Caliente | B | Fiber, single path | 500 Mbps | 860 | ojo-acc-01 | ge-0/0/2 | 2025-07-01 |   | Active |
| BR-20420 | Los Ojos Dental | Los Ojos | B | Fiber, single path | 200 Mbps | 690 | los-acc-01 | ge-0/0/7 | 2025-07-01 |   | Active |
| BR-20421 | Lumberton Clinic | Lumberton | B | Fiber, single path | 200 Mbps | 690 | lum-acc-01 | ge-0/0/2 | 2025-09-15 |   | Active |
| BR-20422 | Gallina Clinic | Gallina | C | Fixed wireless | 100 Mbps | 575 | gal-rad-02 | eth1 | 2025-07-01 |   | Active |
| BR-20423 | Tres Piedras Clinic | Tres Piedras | C | Fixed wireless | 100 Mbps | 575 | trp-rad-01 | eth1 | 2025-07-01 |   | Active |
| BR-20424 | La Madera Clinic | La Madera | C | Fixed wireless | 100 Mbps | 575 | lam-rad-01 | eth1 | 2025-07-01 |   | Active |
| BR-20425 | El Rito Dental Annex | El Rito | C | Fixed wireless | 50 Mbps | 450 | elr-rad-03 | eth1 | 2025-07-01 | 2026-03-31 | Disconnected |
| BR-20463 | Vallecitos Telehealth Room | Vallecitos | C | Fixed wireless | 50 Mbps | 450 | val-rad-01 | eth1 | 2026-05-11 |   | Active |

## maintenance\_notices\_2026.xlsx

[Open the file](inputs/maintenance_notices_2026.xlsx) · Excel workbook, 7 KB

**Sheet: 2026**

| Planned maintenance notices 2026 - all business customers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All times Mountain local. "Notice sent" is when the email went to every listed customer. |   |   |   |   |   |   |   |   |   |
| Notice no. | Notice sent | Window start | Window end | Work | Services affected | Status | Actual start | Actual end | Remarks |
| MW-2026-001 | 2026-01-05 10:20 | 2026-01-14 | 2026-01-14 03:00 | Splice case repair, Chama north | BR-20188, BR-20190 | Completed | 2026-01-14 00:15 | 2026-01-14 02:20 |   |
| MW-2026-002 | 2026-01-12 14:05 | 2026-01-21 01:00 | 2026-01-21 04:00 | Battery replacement, Cebolla hut | BR-20418, BR-20233 | Completed | 2026-01-21 01:10 | 2026-01-21 02:45 | No service drop |
| MW-2026-003 | 2026-01-28 09:40 | 2026-02-06 | 2026-02-06 02:00 | Switch code upgrade, Dulce hut | BR-20301, BR-20302, BR-20307 | Completed | 2026-02-06 00:05 | 2026-02-06 01:10 |   |
| MW-2026-004 | 2026-02-04 11:15 | 2026-02-13 | 2026-02-13 03:00 | Pole transfer, NM 554 | BR-20415 | Cancelled |   |   | Utility not ready |
| MW-2026-005 | 2026-02-11 15:30 | 2026-02-20 01:00 | 2026-02-20 03:00 | Optic upgrade, Espanola hub | BR-20144, BR-20145, BR-20146 | Completed | 2026-02-20 01:00 | 2026-02-20 02:05 |   |
| MW-2026-006 | 2026-02-18 10:10 | 2026-03-04 01:00 | 2026-03-04 04:00 | Switch code upgrade, Canjilon and Cebolla huts | BR-20417, BR-20418, BR-20233 | Completed | 2026-03-04 01:30 | 2026-03-04 03:20 |   |
| MW-2026-007 | 2026-02-27 13:45 | 2026-03-11 | 2026-03-11 02:00 | Rectifier swap, Dulce hut | BR-20301, BR-20302 | Completed | 2026-03-11 00:10 | 2026-03-11 01:05 | No service drop |
| MW-2026-008 | 2026-03-09 09:05 | 2026-03-18 | 2026-03-18 04:00 | Core router memory, Espanola | BR-20144, BR-20146, BR-20150 | Completed | 2026-03-18 00:20 | 2026-03-18 02:40 |   |
| MW-2026-009 | 2026-03-16 16:20 | 2026-03-25 01:00 | 2026-03-25 03:00 | Tower climb, antenna swap | BR-20377 | Completed | 2026-03-25 01:00 | 2026-03-25 02:35 |   |
| MW-2026-010 | 2026-03-25 11:00 | 2026-04-08 | 2026-04-08 03:00 | Cable relocation, US 84 MP 211 | BR-20414, BR-20415, BR-20416 | Completed | 2026-04-08 00:35 | 2026-04-08 01:15 |   |
| MW-2026-011 | 2026-04-06 10:30 | 2026-04-15 | 2026-04-15 03:00 | Splice case repair, NM 17 | BR-20188, BR-20190 | Completed | 2026-04-15 00:10 | 2026-04-15 02:00 |   |
| MW-2026-012 | 2026-04-13 14:50 | 2026-04-22 | 2026-04-22 02:00 | Switch code upgrade, Parkview hut | BR-20215, BR-20216 | Completed | 2026-04-22 00:05 | 2026-04-22 00:50 |   |
| MW-2026-013 | 2026-04-20 09:25 | 2026-04-29 01:00 | 2026-04-29 04:00 | Generator transfer test, Chama CO | BR-20101, BR-20102, BR-20188 | Completed | 2026-04-29 01:00 | 2026-04-29 02:10 | No service drop |
| MW-2026-014 | 2026-04-29 10:40 | 2026-05-13 | 2026-05-13 04:00 | Ring node software upgrade, Espanola, Chama, TA | BR-20411, BR-20412, BR-20413, BR-20102, BR-20146 | Completed | 2026-05-13 00:25 | 2026-05-13 02:50 | One node at a time |
| MW-2026-015 | 2026-05-05 13:10 | 2026-05-15 01:00 | 2026-05-15 04:00 | Dish mount inspection, Gallina tower | BR-20422, BR-20381 | Cancelled |   |   | Crew on fiber repair. To be reissued |
| MW-2026-016 | 2026-05-08 09:50 | 2026-05-20 01:00 | 2026-05-20 03:00 | Line card replacement, TA hut | BR-20413 | Completed | 2026-05-20 01:10 | 2026-05-20 03:45 | Ran over. Bad card out of box |
| MW-2026-017 | 2026-05-12 11:35 | 2026-05-22 | 2026-05-22 02:00 | Optic upgrade, Dulce hut | BR-20301, BR-20307 | Completed | 2026-05-22 00:05 | 2026-05-22 01:00 |   |
| MW-2026-018 | 2026-05-21 15:20 | 2026-05-28 01:00 | 2026-05-28 03:00 | Radio replacement, La Madera tower | BR-20424 | Completed | 2026-05-28 01:00 | 2026-05-28 02:10 | Radio throwing errors, did not want to wait |
| MW-2026-019 | 2026-05-27 10:15 | 2026-06-10 | 2026-06-10 03:00 | Splice case repair, Parkview | BR-20215, BR-20216 | Scheduled |   |   |   |
| MW-2026-020 | 2026-06-01 14:30 | 2026-06-17 01:00 | 2026-06-17 04:00 | Dish mount replacement, Gallina tower | BR-20422, BR-20381 | Scheduled |   |   | Replaces MW-2026-015 |

## nms\_events\_TVCH\_20260301-20260602.csv

[Open the file](inputs/nms_events_TVCH_20260301-20260602.csv) · CSV table, 22 KB

| event\_id | event\_time\_utc | severity | node | interface | service\_id | event | detail |
|---|---|---|---|---|---|---|---|
| 4472232 | 2026-03-02T00:24:40Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4473025 | 2026-03-02T00:24:50Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4473171 | 2026-03-02T15:52:56Z | MAJOR | trp-rad-01 | eth1 | BR-20423 | LINK\_DOWN | RF link lost |
| 4473555 | 2026-03-02T15:53:19Z | CLEAR | trp-rad-01 | eth1 | BR-20423 | LINK\_UP | RF link restored |
| 4473759 | 2026-03-02T22:22:37Z | MAJOR | lam-rad-01 | eth1 | BR-20424 | LINK\_DOWN | RF link lost |
| 4473965 | 2026-03-02T23:08:02Z | CLEAR | lam-rad-01 | eth1 | BR-20424 | LINK\_UP | RF link restored |
| 4474834 | 2026-03-03T13:43:07Z | MAJOR | ojo-acc-01 | ge-0/0/2 | BR-20419 | LINK\_DOWN | carrier lost |
| 4475444 | 2026-03-03T13:43:24Z | CLEAR | ojo-acc-01 | ge-0/0/2 | BR-20419 | LINK\_UP | carrier restored |
| 4476305 | 2026-03-03T21:13:51Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4477123 | 2026-03-03T21:14:29Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4477760 | 2026-03-04T09:20:11Z | MAJOR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_DOWN | carrier lost |
| 4478598 | 2026-03-04T09:20:14Z | MAJOR | ceb-acc-01 | ge-0/0/5 | BR-20418 | LINK\_DOWN | carrier lost |
| 4479321 | 2026-03-04T09:54:40Z | CLEAR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_UP | carrier restored |
| 4479499 | 2026-03-04T09:55:21Z | CLEAR | ceb-acc-01 | ge-0/0/5 | BR-20418 | LINK\_UP | carrier restored |
| 4480158 | 2026-03-04T17:02:23Z | MAJOR | trp-rad-01 | eth1 | BR-20423 | LINK\_DOWN | RF link lost |
| 4480791 | 2026-03-04T17:02:58Z | CLEAR | trp-rad-01 | eth1 | BR-20423 | LINK\_UP | RF link restored |
| 4480856 | 2026-03-06T09:24:48Z | MAJOR | lum-acc-01 | ge-0/0/2 | BR-20421 | LINK\_DOWN | carrier lost |
| 4481339 | 2026-03-06T09:25:04Z | CLEAR | lum-acc-01 | ge-0/0/2 | BR-20421 | LINK\_UP | carrier restored |
| 4481577 | 2026-03-06T19:38:15Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4481660 | 2026-03-06T19:38:27Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4482179 | 2026-03-07T10:06:21Z | MAJOR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_DOWN | carrier lost |
| 4482971 | 2026-03-07T10:06:32Z | CLEAR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_UP | carrier restored |
| 4483746 | 2026-03-07T15:52:57Z | MAJOR | lam-rad-01 | eth1 | BR-20424 | LINK\_DOWN | RF link lost |
| 4484461 | 2026-03-07T15:53:26Z | CLEAR | lam-rad-01 | eth1 | BR-20424 | LINK\_UP | RF link restored |
| 4484951 | 2026-03-08T05:50:04Z | MAJOR | trp-rad-01 | eth1 | BR-20423 | LINK\_DOWN | RF link lost |
| 4485582 | 2026-03-08T05:50:14Z | CLEAR | trp-rad-01 | eth1 | BR-20423 | LINK\_UP | RF link restored |
| 4486196 | 2026-03-09T09:55:10Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4486529 | 2026-03-09T09:55:15Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4486741 | 2026-03-12T15:04:18Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4486958 | 2026-03-12T17:15:40Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4487724 | 2026-03-13T21:20:50Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4488621 | 2026-03-13T21:21:30Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4489456 | 2026-03-16T09:22:47Z | MAJOR | lam-rad-01 | eth1 | BR-20424 | LINK\_DOWN | RF link lost |
| 4490356 | 2026-03-16T09:22:58Z | CLEAR | lam-rad-01 | eth1 | BR-20424 | LINK\_UP | RF link restored |
| 4490737 | 2026-03-17T06:55:47Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4491211 | 2026-03-17T06:56:32Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4492048 | 2026-03-17T19:41:05Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4492380 | 2026-03-17T20:43:22Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4492720 | 2026-03-19T10:26:19Z | MAJOR | lum-acc-01 | ge-0/0/2 | BR-20421 | LINK\_DOWN | carrier lost |
| 4493507 | 2026-03-19T10:26:56Z | CLEAR | lum-acc-01 | ge-0/0/2 | BR-20421 | LINK\_UP | carrier restored |
| 4493614 | 2026-03-19T20:32:22Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4494147 | 2026-03-19T20:32:45Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4494902 | 2026-03-21T10:26:01Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4495486 | 2026-03-21T10:26:09Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4496324 | 2026-03-21T10:27:16Z | MAJOR | lam-rad-01 | eth1 | BR-20424 | LINK\_DOWN | RF link lost |
| 4496484 | 2026-03-21T10:27:54Z | CLEAR | lam-rad-01 | eth1 | BR-20424 | LINK\_UP | RF link restored |
| 4496841 | 2026-03-23T14:47:55Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |
| 4497328 | 2026-03-23T14:48:22Z | CLEAR | gal-rad-02 | eth1 | BR-20422 | LINK\_UP | RF link restored |
| 4497896 | 2026-03-23T19:02:14Z | MAJOR | ojo-acc-01 | ge-0/0/2 | BR-20419 | LINK\_DOWN | carrier lost |
| 4498415 | 2026-03-23T19:02:21Z | CLEAR | ojo-acc-01 | ge-0/0/2 | BR-20419 | LINK\_UP | carrier restored |
| 4498879 | 2026-03-24T09:12:40Z | MAJOR | esp-agg-01 | ge-0/0/11 | BR-20411 | LINK\_DOWN | carrier lost |
| 4499125 | 2026-03-24T09:15:46Z | CLEAR | esp-agg-01 | ge-0/0/11 | BR-20411 | LINK\_UP | carrier restored |
| 4499637 | 2026-03-25T15:28:22Z | MAJOR | elr-rad-03 | eth1 | BR-20425 | LINK\_DOWN | RF link lost |
| 4500046 | 2026-03-25T15:28:55Z | CLEAR | elr-rad-03 | eth1 | BR-20425 | LINK\_UP | RF link restored |
| 4500420 | 2026-03-27T05:35:45Z | MAJOR | trp-rad-01 | eth1 | BR-20423 | LINK\_DOWN | RF link lost |
| 4501023 | 2026-03-27T05:36:15Z | CLEAR | trp-rad-01 | eth1 | BR-20423 | LINK\_UP | RF link restored |
| 4501079 | 2026-03-29T15:57:50Z | MAJOR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_DOWN | carrier lost |
| 4501675 | 2026-03-29T15:58:16Z | CLEAR | can-acc-01 | ge-0/0/1 | BR-20417 | LINK\_UP | carrier restored |
| 4502551 | 2026-03-30T12:47:57Z | MAJOR | gal-rad-02 | eth1 | BR-20422 | LINK\_DOWN | RF link lost |

… (200 more rows in the original file)

## tickets\_TVCH\_20260301-20260531.csv

[Open the file](inputs/tickets_TVCH_20260301-20260531.csv) · CSV table, 6 KB

| ticket\_no | parent\_ticket | service\_id | site | opened\_mt | opened\_by | priority | cause\_code | hold\_start\_mt | hold\_end\_mt | hold\_reason | restored\_mt | closed\_mt | resolution |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT-260358 |   | BR-20424 | La Madera Clinic | 2026-03-02 15:24 | NMS-AUTO | P2 | RAD-RF |   |   |   | 2026-03-02 16:08 | 2026-03-03 09:10 | Radio locked up after firmware fault. Remote power cycle did not take, tech cycled PoE at tower. |
| TT-260392 |   | BR-20422 | Gallina Clinic | 2026-03-05 10:12 | Customer | P4 | NTF |   |   |   |   | 2026-03-05 14:40 | Customer reports slow EHR. Circuit clean, 22% peak use. Traced by customer to workstation updates. |
| TT-260411 |   | BR-20411 | Española Admin Office &amp; Data Room | 2026-03-09 09:30 | Customer | P4 | ADM |   |   |   |   | 2026-03-11 16:05 | Asked for copy of February invoice. Passed to billing. |
| TT-260433 |   | BR-20425 | El Rito Dental Annex | 2026-03-12 09:06 | NMS-AUTO | P2 | EQP-FAIL |   |   |   | 2026-03-12 11:16 | 2026-03-12 15:20 | Radio power injector failed. Replaced from truck stock. |
| TT-260444 |   | BR-20422 | Gallina Clinic | 2026-03-17 13:43 | NMS-AUTO | P2 | RAD-RF |   |   |   | 2026-03-17 14:43 | 2026-03-18 08:55 | High wind, dish off path. Signal came back as wind dropped. Realignment to be scheduled. |
| TT-260497 |   | BR-20411 | Española Admin Office &amp; Data Room | 2026-03-24 03:14 | NMS-AUTO | P1 | EQP-FAIL |   |   |   | 2026-03-24 03:16 | 2026-03-24 10:30 | Line card reset on esp-agg-01. Vendor case opened, log attached. No repeat. |
| TT-260533 |   | BR-20425 | El Rito Dental Annex | 2026-03-26 11:02 | Customer | P4 | ADM |   |   |   |   | 2026-03-31 17:15 | Disconnect order DO-1187. Annex closing, remove radio. Service off end of day 3/31. |
| TT-260580 |   | BR-20412 | Chama Health Center | 2026-04-02 08:47 | Customer | P3 | NTF |   |   |   |   | 2026-04-02 10:20 | Phones dropping at front desk. No errors on our port. Customer found bad patch cord. |
| TT-260606 |   | BR-20422 | Gallina Clinic | 2026-04-11 16:10 | NMS-AUTO | P2 | RAD-RF |   |   |   | 2026-04-11 16:55 | 2026-04-13 09:05 | Frame loss in wind, dish moving on mount. Cleared as wind dropped. |
| TT-260623 |   | BR-20421 | Lumberton Clinic | 2026-04-14 07:36 | NMS-AUTO | P2 | CUS-PWR |   |   |   | 2026-04-14 09:54 | 2026-04-14 11:30 | Dying gasp. Building power off for panel work by clinic electrician, confirmed with site. |
| TT-260632 |   | BR-20417 | Canjilon Clinic | 2026-04-16 12:04 | NMS-AUTO | P2 | CUS-EQP |   |   |   | 2026-04-16 12:15 | 2026-04-16 13:10 | Clinic IT swapped firewall, cable out of our port during the swap. Confirmed by TVCH help desk. |
| TT-260692 |   | BR-20424 | La Madera Clinic | 2026-04-19 19:28 | NMS-AUTO | P2 | EQP-FAIL |   |   |   | 2026-04-19 20:17 | 2026-04-20 10:45 | Tower switch port failed. Moved radio to spare port. |
| TT-260748 |   | BR-20419 | Ojo Caliente Clinic | 2026-04-22 10:10 | NMS-AUTO | P2 | CFG-ERR |   |   |   | 2026-04-22 11:05 | 2026-04-22 13:30 | VLAN removed in error during another customer change. Restored. |
| TT-260759 |   | BR-20420 | Los Ojos Dental | 2026-04-27 06:53 | NMS-AUTO | P2 | EQP-OPT |   |   |   | 2026-04-27 07:25 | 2026-04-27 16:00 | Link dropped, came back after optic reseat. Low receive light noted. |
| TT-260816 |   | BR-20421 | Lumberton Clinic | 2026-04-30 23:23 | NMS-AUTO | P2 | EQP-FAIL |   |   |   | 2026-05-01 00:31 | 2026-05-01 09:40 | Access switch hung at Lumberton hut. Tech power cycled. Code upgrade planned. |
| TT-260849 |   | BR-20422 | Gallina Clinic | 2026-05-03 14:20 | NMS-AUTO | P2 | RAD-RF |   |   |   | 2026-05-03 15:32 | 2026-05-04 09:15 | High wind, dish off path. Tech realigned and tightened mount. |
| TT-260898 |   | BR-20414 | Abiquiú Clinic | 2026-05-06 10:19 | NMS-AUTO | P1 | FIB-CUT |   |   |   | 2026-05-06 16:48 | 2026-05-07 11:20 | PARENT. 96-ct cut by road contractor, US 84 MP 209. Locates were marked. Spliced by order of tube. |
| TT-260933 | TT-260898 | BR-20415 | El Rito Clinic | 2026-05-06 10:19 | NMS-AUTO | P1 | FIB-CUT |   |   |   | 2026-05-06 16:52 | 2026-05-07 11:20 | See parent. Last tube spliced. |
| TT-260949 | TT-260898 | BR-20416 | Coyote Clinic | 2026-05-06 10:20 | NMS-AUTO | P1 | FIB-CUT |   |   |   | 2026-05-06 13:27 | 2026-05-07 11:20 | See parent. Moved to spare fiber pair in undamaged cable. |
| TT-261001 | TT-260898 | BR-20414 | Abiquiú Clinic | 2026-05-06 10:31 | Customer | P1 | DUP |   |   |   |   | 2026-05-06 10:40 | Clinic manager called, no internet or phones. Told of fiber cut. Closed to parent. |
| TT-261024 |   | BR-20463 | Vallecitos Telehealth Room | 2026-05-07 13:00 | Customer | P4 | ADM |   |   |   |   | 2026-05-11 09:25 | Install order IO-2294. Radio up and tested, customer accepted 5/11. |
| TT-261046 |   | BR-20418 | Cebolla Clinic | 2026-05-11 05:53 | NMS-AUTO | P2 | CUS-PWR |   |   |   | 2026-05-11 11:33 | 2026-05-11 14:00 | Dying gasp. Main breaker tripped at clinic, our hut and fiber fine. Site manager reset after electrician visit. |
| TT-261074 |   | BR-20419 | Ojo Caliente Clinic | 2026-05-14 12:41 | Customer | P2 | EQP-FAIL | 2026-05-14 14:00 | 2026-05-14 14:35 | Site access, tech on site, waiting for key to comm closet | 2026-05-14 15:39 | 2026-05-15 10:05 | Video visits freezing and calls dropping since lunch. Loss confirmed on our side, bad port on clinic NID. NID swapped. |
| TT-261091 |   | BR-20420 | Los Ojos Dental | 2026-05-18 07:58 | NMS-AUTO | P2 | EQP-OPT |   |   |   | 2026-05-18 09:26 | 2026-05-18 15:45 | Link bouncing. Optic at hut failing, same one as 4/27. Replaced both ends. |
| TT-261133 |   | BR-20412 | Chama Health Center | 2026-05-19 11:08 | NMS-AUTO | P1 | CFG-ERR |   |   |   | 2026-05-19 11:13 | 2026-05-19 16:30 | Ring did not switch during card test at TA hut. Protection setting missing after 5/13 upgrade. Corrected on all ring nodes. |
| TT-261163 |   | BR-20413 | Tierra Amarilla Health Center | 2026-05-20 03:00 | NMS-AUTO | P1 | PLN-MNT |   |   |   | 2026-05-20 03:41 | 2026-05-20 09:00 | Still down at end of window MW-2026-016. First replacement card dead on arrival, second card from Chama. |
| TT-261186 |   | BR-20412 | Chama Health Center | 2026-05-20 14:25 | Customer | P4 | ADM |   |   |   |   | 2026-05-21 09:10 | Asked for read-only portal login for new IT hire. Done. |
| TT-261197 |   | BR-20414 | Abiquiú Clinic | 2026-05-21 16:22 | NMS-AUTO | P2 | EQP-FAIL |   |   |   | 2026-05-21 17:32 | 2026-05-22 10:15 | Rectifier failed at Abiquiu hut, batteries ran down. Spare rectifier fitted. |
| TT-261208 |   | BR-20417 | Canjilon Clinic | 2026-05-22 02:16 | NMS-AUTO | P2 | UNK |   |   |   | 2026-05-22 02:39 | 2026-05-26 08:50 | Came back before dispatch. Logs clean both ends, clinic power was on. No cause found. |
| TT-261237 |   | BR-20422 | Gallina Clinic | 2026-05-24 17:05 | NMS-AUTO | P2 | RAD-RF |   |   |   | 2026-05-24 17:43 | 2026-05-26 09:20 | Frame loss in wind again. Mount to be replaced, parts ordered. |
| TT-261292 |   | BR-20423 | Tres Piedras Clinic | 2026-05-27 14:22 | NMS-AUTO | P2 | FM-FIRE |   |   |   | 2026-05-28 19:05 | 2026-05-29 11:00 | Tower site power shut off under county evacuation order, Cerro Aire Fire. Force majeure notice FM-2026-01 emailed to C. Patel 5/28. |
| TT-261311 |   | BR-20419 | Ojo Caliente Clinic | 2026-05-29 09:15 | Customer | P4 | NTF |   |   |   |   | 2026-05-29 11:40 | Wi-Fi weak in exam rooms. Our circuit clean. Referred back to TVCH IT. |
