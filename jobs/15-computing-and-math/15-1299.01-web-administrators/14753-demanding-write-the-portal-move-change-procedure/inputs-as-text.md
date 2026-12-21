# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048213\_change\_request.pdf

[Open the file](inputs/CHG0048213_change_request.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Solomon Valley Freight Lines, Inc.   Change record CHG0048213   printed 2026-04-13 15:02
Page 1
Change request CHG0048213
Title
Move customer portal and shipper API from Salina to Northgate
Requester
Harold Cole, Director, Digital Platforms
Change manager
Theresa Brooks
Type / risk
Normal / High
State
Approved in principle 2 April 2026. Final approval on sight of the change procedure, Board meeting
Thursday 16 April 2026, 14:00
Window
Saturday 25 April 2026 22:00 to Sunday 26 April 2026 04:00 CDT
Services
my.solomonvalleyfreight.com (customer portal), api.solomonvalleyfreight.com (shipper API), portal
database
Users affected
About 21,400 active portal users, 34 API customers, 96 terminals
1. Reason
The four portal servers and two edge servers in the Salina machine room are seven years old and out of support on
30 September 2026. Northgate Hosting was chosen in November 2025 (contract NG-2025-118). Release 2026.04.2
of the portal is already loaded at Northgate with a live copy of the database.
2. Scope
Item
What is to be done
2.1
Run portal and API from Northgate, with pgnew01 as the live database in place of pgsal01.
2.2
Change public DNS so that my and api both point at Northgate.
2.3
Switch on the redirects in url_map.csv so that old /webship addresses reach the new pages. Permanent redirects.
2.4
Change the internal name portal-db to pgnew01 so that the scheduled jobs follow the move.
2.5
Power down edge01 and edge02 at the end of the window. Facilities collect them on Monday 27 April, ticket
FAC-20877.
Not in scope: www and careers, EDI and SFTP, changes to the API itself. API paths, keys and message formats
stay as they are.
3. Conditions set by the Board
No.
Condition
Raised by
C1
All work, including any back-out, is finished inside the window.
Change Manager
C2
Bookings (pickups, BOLs, quotes, claims) closed to customers for no more than 60 minutes.
Up to 90 minutes if the change is backed out.
Dispatch Operations
C3
Tracking stays available to customers throughout.
Dispatch Operations
C4
Saturday cut-off for Sunday pickups and the Prairie Harvest batch are not disturbed.
Dispatch Operations
C5
The Sunday rate and fuel load (J01) is not missed. The new fuel surcharge applies to every
bill cut from Sunday 26 April.
Pricing
C6
Both copies of the database are compared in full, row count and checksum, before
customers can write to the new one.
Internal Audit
C7
Every check on the cutover list passes before opening.
Digital Platforms
C8
Customers have at least five days' notice.
Customer Integration

--- page 2 of 2 ---
Solomon Valley Freight Lines, Inc.   Change record CHG0048213   printed 2026-04-13 15:02
Page 2
4. Back-out
Service can be returned to Salina at any point in the window. The back-out was planned at 30 minutes when this
request was raised. The rehearsal will confirm it.
5. Impact if not done
Extended support for the Salina servers from 1 October 2026 is quoted at $148,200 a year.
6. Activity log
Date
Who
Entry
2026-03-24
H. Cole
Request raised.
2026-03-31
F. Alvarez
Private link to Northgate in service. Certificate covering my and api to be issued by
Northgate, due 2 April.
2026-04-02
T. Brooks
Board: approved in principle. Conditions C1 to C8 recorded. Change procedure to
WEB-STD-014 required for final approval.
2026-04-06
S. Gray
Initial copy to pgnew01 finished 03:40. Took 9 h 10 min. Replication running.
2026-04-09
T. Brooks
Dispatch requirements received by e-mail and filed.
2026-04-13
P. Kaplan
Rehearsal of 11 April complete, capture filed. Back-out took 28 minutes.
```

## WEB-STD-014\_change\_procedures.docx

[Open the file](inputs/WEB-STD-014_change_procedures.docx) · Word document, 38 KB

#### WEB-STD-014 Change procedures for web and application services

##### 1. Purpose

A change procedure is the document a bridge works from. It is written by one person and run by another, usually at night. The person running it should be able to do so without the author and without opening another document to find a command, a name or a number.

##### 2. When one is required

For every change rated Medium or High, and for any change that closes a customer service for more than ten minutes.

##### 3. Contents

| Section          | What it holds                                                                                                                                                                                  |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Front page       | Change number, title, window, version, author, bridge lead, decision maker, bridge number.                                                                                                     |
| Summary          | What is changing and what customers will see. Half a page at most.                                                                                                                             |
| Departures       | Any difference between this procedure and the approved change request: what was approved, what is proposed instead, why, and what the Board is asked to agree. Write "None" if there are none. |
| Timing           | The plan for the night with clock times. How the times were worked out. The latest time the service-affecting part can start and the latest time back-out can be called.                       |
| Preparation      | Everything that has to be done before the window, with owner and due date and time.                                                                                                            |
| Steps            | See section 4.                                                                                                                                                                                 |
| Back-out         | See section 6.                                                                                                                                                                                 |
| After the change | Checks, what to watch and for how long, what is left to be done later, and who owns it.                                                                                                        |

##### 4. Steps

- Number every step. One action to a step.

- Give each step its planned start, who does it, the exact command or action on the production system, the result expected, and what to do if that is not the result.

- Mark hold points, where the bridge lead must confirm before anyone goes on.

- Commands are ones already run in rehearsal or in routine production use. A platform or system setting that has changed since the rehearsal is tested in the rehearsal space first and the result is put on the change record by 12:00 on the last business day before the window.

- The order of steps may differ from the rehearsal. Where it does, say why.

##### 5. Times

- Use Central time, 24-hour clock. Give the date where a window crosses midnight.

- Use durations measured at rehearsal. Where the amount of work will be different in production, scale the duration and show the working. Round up to the minute.

- Allow five minutes for a go / no-go call.

##### 6. Back-out

- Written in the same form as the steps.

- State the point up to which it can be used as written, and what is to be done after that point.

- State who can call it.

##### 7. Run sheet

An Excel sheet that goes with the procedure and is used live on the bridge. It carries the same step numbers, times and owners as the procedure, with blank columns for actual start, actual finish, result and initials. It should print legibly on letter paper. Commands may be left in the procedure.

##### 8. Customer notice

- One page. Sent by Customer Integration at least five days before the change.

- Plain language. Say what will happen, when, what the customer has to do, and whom to call. Times in Central and Mountain.

- Do not describe internal systems. Do not name other customers.

##### 9. Records

The Change Manager files the procedure, the completed run sheet and the notice on the change record. Versions before Board approval are 0.x. The approved version is 1.0.

##### Revision history

| Rev | Date        | Change                                                              |
|-----|-------------|---------------------------------------------------------------------|
| 6   | 15 Sep 2025 | Section 5: durations scaled for production volume. Section 7 added. |
| 5   | 3 Feb 2025  | Departures section made mandatory.                                  |
| 4   | 11 Jun 2024 | Customer notice moved here from WEB-STD-009.                        |

## api\_clients.xlsx

[Open the file](inputs/api_clients.xlsx) · Excel workbook, 12 KB

**Sheet: Clients**

| Shipper API clients |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Customer Integration (D. Schmidt). Last reviewed February 2026. TLS column is what the customer told us at sign-up or last review. |   |   |   |   |   |   |   |   |   |   |
| Client | Customer | Location | Uses | When they send | How they reach us | TLS (customer stated) | If we answer 503 | Technical contact | Since | Notes |
| C-1001 | Abilene Flour &amp; Feed | Abilene, KS | BOL, tracking | Weekdays, hourly 07:00-18:00 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT desk 785-555-0171 | 2021 |   |
| C-1002 | Arkansas River Pump | Great Bend, KS | BOL, pickups, rates | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | Systems 620-555-0114 | 2020 |   |
| C-1003 | Big Blue Fasteners | Beatrice, NE | BOL, pickups | Nightly 01:05 CT and on release | DNS name | 1.2 | Retries every 15 min until accepted | EDI coordinator 402-555-0138 | 2014 | Two sites. Second site added 2023 |
| C-1004 | Bluestem Cabinet Works | Newton, KS | BOL, tracking | Weekdays 15:30 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Office 316-555-0122 | 2022 |   |
| C-1005 | Chisholm Trail Outdoor | Wichita, KS | Rates, tracking | On demand | DNS name | 1.3 | Read only, shows an error to the user | Web team 316-555-0187 | 2023 |   |
| C-1006 | Cimarron Valley Feeders | Lamar, CO | BOL | Every night 00:15 MT | DNS name | 1.2 | No retry. Job logs the error and marks the file sent | Feed office 719-555-0146 | 2018 | Small volume. Loads go out 05:00 MT |
| C-1007 | Prairie Harvest Foods | Hutchinson, KS | BOL, pickups, rates, tracking | Nightly from 00:02 CT, one batch | Fixed address. Their firewall allows 198.51.100.20 only | 1.2 | One retry after 2 min, then the batch is rejected and must be released by hand at their plant | Integration lead 620-555-0103 | 2016 | Firewall changes take them 15 business days from written request |
| C-1008 | Dakota Plains Tire | Mitchell, SD | BOL, rates | Nightly 02:40 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT 605-555-0129 | 2019 |   |
| C-1009 | Elkhorn Irrigation Supply | Norfolk, NE | BOL, tracking | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | Systems 402-555-0155 | 2021 |   |
| C-1010 | Flint Hills Paper | Emporia, KS | BOL, pickups | Nightly 23:20 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Shipping systems 620-555-0162 | 2017 |   |
| C-1011 | Great Bend Bearing | Great Bend, KS | BOL | Weekdays 16:45 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Office 620-555-0177 | 2020 |   |
| C-1012 | Harvey County Millwork | Halstead, KS | Tracking | Weekdays, every 30 min | DNS name | 1.2 | Read only, shows an error to the user | Office 316-555-0109 | 2022 |   |
| C-1013 | High Plains Seed Co-op | Colby, KS | BOL, rates | Weekdays 17:15 CT, more in April and May | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Data services 785-555-0133 | 2015 | Season peak now through mid May |
| C-1014 | Iowa Lakes Door | Spencer, IA | BOL, pickups | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | IT 712-555-0118 | 2022 |   |
| C-1015 | Jayhawk Lab Supply | Lawrence, KS | Rates, tracking | On demand | DNS name | 1.3 | Read only, shows an error to the user | Web team 785-555-0191 | 2024 |   |
| C-1016 | Kaw Valley Implement | Manhattan, KS | BOL, pickups, tracking | Weekdays on release, parts depot | DNS name | 1.2 | No retry. Clerk re-keys | Parts systems 785-555-0126 | 2012 | Contact changed 2024, no reply to last two notices |
| C-1017 | Lyon County Plastics | Emporia, KS | BOL | Weekdays 14:00 and 17:00 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Office 620-555-0140 | 2021 |   |
| C-1018 | McPherson Glass | McPherson, KS | BOL, claims | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | IT 620-555-0198 | 2020 |   |
| C-1019 | Missouri Bluffs Pet Food | St. Joseph, MO | BOL, pickups, rates | Weekdays, hourly | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | EDI 816-555-0151 | 2019 |   |
| C-1020 | Nebraska Sandhills Beef | Alliance, NE | BOL, tracking | Daily 18:00 MT | DNS name | 1.2 | Retries every 15 min until accepted | Logistics IT 308-555-0167 | 2018 |   |
| C-1021 | Ninnescah Steel | Kingman, KS | BOL, pickups | Daily 22:30 CT | Fixed address. Plant network allows 198.51.100.20 only | 1.2 | Retries every 15 min until accepted | Plant IT 620-555-0115 | 2017 | Change window at the plant is the last Friday of each month |
| C-1022 | Northern Prairie Window | Aberdeen, SD | BOL, rates | Weekdays 16:00 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT 605-555-0174 | 2021 |   |
| C-1023 | Osage Cuestas Produce | Ottawa, KS | BOL, pickups | Nightly 03:10 CT | DNS name | 1.1 | Retries every 15 min until accepted | Office 785-555-0160 | 2016 |   |
| C-1024 | Ozark Gateway Furniture | Joplin, MO | BOL, tracking | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | Systems 417-555-0182 | 2022 |   |
| C-1025 | Platte River Nursery | Kearney, NE | BOL, rates | Daily 17:00 CT, Feb to June | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Office 308-555-0136 | 2020 |   |
| C-1026 | Republican River Milling | Concordia, KS | BOL, pickups, rates | Weekdays 13:00 and 18:30 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Midrange support 785-555-0148 | 2013 | ERP upgrade planned for autumn 2026 |
| C-1027 | Salt Fork Packaging | Ponca City, OK | BOL | Nightly 01:30 CT | DNS name | 1.2 | Retries every 10 min for 6 hours | IT 580-555-0119 | 2019 |   |
| C-1028 | Santa Fe Trail Books | Council Grove, KS | Rates, tracking | On demand | DNS name | 1.3 | Read only, shows an error to the user | Web team 620-555-0185 | 2024 |   |
| C-1029 | Siouxland Dairy Equipment | Sioux City, IA | BOL | Weekdays 15:00 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT 712-555-0194 | 2021 |   |
| C-1030 | Smoky Valley Candle | Lindsborg, KS | BOL, tracking | Weekdays on release | DNS name | 1.2 | Queues and resends until accepted | Office 785-555-0157 | 2023 |   |
| C-1031 | Tri-Rivers Electric Motor | Salina, KS | BOL, pickups | Weekdays 16:30 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Systems 785-555-0122 | 2020 |   |
| C-1032 | Verdigris Tool | Independence, KS | BOL | Weekdays 17:30 CT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT 620-555-0170 | 2019 |   |
| C-1033 | Western Slope Orchard Supply | Grand Junction, CO | BOL, rates | Daily 16:00 MT | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | Office 970-555-0143 | 2021 |   |
| C-1034 | Wheatland Uniform | Hays, KS | BOL, tracking, claims | Weekdays, every 2 hours | DNS name | 1.2 | Retries every 5 min for 1 hour, then alerts | IT 785-555-0110 | 2022 |   |

**Sheet: Saturday night sends**

| BOLs posted to the API overnight, last four Saturday nights |   |   |   |   |   |
|---|---|---|---|---|---|
| From the edge log. Dates and times are UTC, so a Saturday night shows as Sunday. |   |   |   |   |   |
| Date (UTC) | Client | Customer | First request (UTC) | Last request (UTC) | BOLs |
| 2026-03-22 | C-1021 | Ninnescah Steel | 03:30 | 03:31 | 14 |
| 2026-03-22 | C-1010 | Flint Hills Paper | 04:20 | 04:24 | 88 |
| 2026-03-22 | C-1007 | Prairie Harvest Foods | 05:02 | 05:38 | 637 |
| 2026-03-22 | C-1003 | Big Blue Fasteners | 06:05 | 06:07 | 31 |
| 2026-03-22 | C-1006 | Cimarron Valley Feeders | 06:15 | 06:16 | 22 |
| 2026-03-22 | C-1027 | Salt Fork Packaging | 06:30 | 06:33 | 52 |
| 2026-03-22 | C-1008 | Dakota Plains Tire | 07:40 | 07:45 | 96 |
| 2026-03-22 | C-1023 | Osage Cuestas Produce | 08:10 | 08:12 | 28 |
| 2026-03-29 | C-1021 | Ninnescah Steel | 03:30 | 03:31 | 11 |
| 2026-03-29 | C-1010 | Flint Hills Paper | 04:20 | 04:23 | 71 |
| 2026-03-29 | C-1007 | Prairie Harvest Foods | 05:02 | 05:43 | 648 |
| 2026-03-29 | C-1003 | Big Blue Fasteners | 06:05 | 06:06 | 26 |
| 2026-03-29 | C-1006 | Cimarron Valley Feeders | 06:15 | 06:16 | 19 |
| 2026-03-29 | C-1027 | Salt Fork Packaging | 06:30 | 06:33 | 47 |
| 2026-03-29 | C-1008 | Dakota Plains Tire | 07:40 | 07:44 | 90 |
| 2026-03-29 | C-1023 | Osage Cuestas Produce | 08:10 | 08:12 | 33 |
| 2026-04-05 | C-1021 | Ninnescah Steel | 03:30 | 03:31 | 16 |
| 2026-04-05 | C-1010 | Flint Hills Paper | 04:20 | 04:25 | 94 |
| 2026-04-05 | C-1007 | Prairie Harvest Foods | 05:02 | 05:36 | 629 |
| 2026-04-05 | C-1003 | Big Blue Fasteners | 06:05 | 06:07 | 35 |
| 2026-04-05 | C-1006 | Cimarron Valley Feeders | 06:15 | 06:16 | 24 |
| 2026-04-05 | C-1027 | Salt Fork Packaging | 06:30 | 06:32 | 44 |
| 2026-04-05 | C-1008 | Dakota Plains Tire | 07:40 | 07:46 | 103 |
| 2026-04-05 | C-1023 | Osage Cuestas Produce | 08:10 | 08:11 | 25 |
| 2026-04-12 | C-1021 | Ninnescah Steel | 03:30 | 03:31 | 12 |
| 2026-04-12 | C-1010 | Flint Hills Paper | 04:20 | 04:24 | 83 |
| 2026-04-12 | C-1007 | Prairie Harvest Foods | 05:02 | 05:41 | 644 |
| 2026-04-12 | C-1003 | Big Blue Fasteners | 06:05 | 06:07 | 29 |
| 2026-04-12 | C-1006 | Cimarron Valley Feeders | 06:15 | 06:16 | 21 |
| 2026-04-12 | C-1027 | Salt Fork Packaging | 06:30 | 06:33 | 55 |
| 2026-04-12 | C-1008 | Dakota Plains Tire | 07:40 | 07:45 | 91 |
| 2026-04-12 | C-1023 | Osage Cuestas Produce | 08:10 | 08:12 | 30 |

**Sheet: Traffic by hour**

| Busiest single minute in each hour, requests per minute, all customers together |   |   |   |   |
|---|---|---|---|---|
| Edge log, 30 days to 12 April 2026. Hours are CDT. The two edge nodes each carry about half. |   |   |   |   |
| Hour | api, Monday to Friday | api, Sunday | my, Monday to Friday | my, Sunday |
| 00:00 | 190 | 640 | 220 | 180 |
| 01:00 | 120 | 140 | 150 | 130 |
| 02:00 | 96 | 120 | 130 | 110 |
| 03:00 | 104 | 96 | 140 | 104 |
| 04:00 | 130 | 60 | 260 | 96 |
| 05:00 | 310 | 55 | 610 | 120 |
| 06:00 | 880 | 64 | 1980 | 190 |
| 07:00 | 1690 | 88 | 4120 | 310 |
| 08:00 | 2710 | 110 | 6240 | 420 |
| 09:00 | 3140 | 131 | 6900 | 510 |
| 10:00 | 2980 | 140 | 6610 | 540 |
| 11:00 | 2260 | 138 | 5580 | 530 |
| 12:00 | 1980 | 122 | 4970 | 500 |
| 13:00 | 2640 | 118 | 5860 | 480 |
| 14:00 | 2870 | 126 | 6020 | 470 |
| 15:00 | 2310 | 140 | 5410 | 490 |
| 16:00 | 2150 | 171 | 4480 | 520 |
| 17:00 | 1720 | 188 | 3110 | 505 |
| 18:00 | 940 | 160 | 1640 | 460 |
| 19:00 | 520 | 141 | 980 | 410 |
| 20:00 | 410 | 128 | 760 | 380 |
| 21:00 | 360 | 120 | 610 | 330 |
| 22:00 | 330 | 160 | 480 | 270 |
| 23:00 | 290 | 170 | 330 | 210 |

## dns\_zones\_export.txt

[Open the file](inputs/dns_zones_export.txt) · text, 3 KB

```
; DNS export for CHG0048213, taken 2026-04-13 10:42 CDT by f.alvarez
; Publishing: Monday to Thursday at 17:30 CDT. No publish on Friday, Saturday or Sunday
; except by Network on an approved change bridge (dnsctl ... --publish).
; Entries must be in by 16:30 to make that day's publish.

; =====================================================================
; EXTERNAL  solomonvalleyfreight.com   (4 name servers)
; =====================================================================
$ORIGIN solomonvalleyfreight.com.
$TTL 14400
@                 86400  IN SOA   ns1.solomonvalleyfreight.com. hostmaster.solomonvalleyfreight.com. (
                                  2026040902 7200 900 1209600 3600 )
@                 86400  IN NS    ns1.solomonvalleyfreight.com.
@                 86400  IN NS    ns2.solomonvalleyfreight.com.
@                 86400  IN NS    ns3.solomonvalleyfreight.com.
@                 86400  IN NS    ns4.solomonvalleyfreight.com.
ns1               86400  IN A     198.51.100.5
ns2               86400  IN A     198.51.100.6
ns3               86400  IN A     192.0.2.5
ns4               86400  IN A     192.0.2.6
@                 14400  IN A     198.51.100.40
@                 14400  IN MX 10 mx1.solomonvalleyfreight.com.
@                 14400  IN MX 20 mx2.solomonvalleyfreight.com.
mx1               14400  IN A     198.51.100.50
mx2               14400  IN A     192.0.2.50
www               14400  IN A     198.51.100.40
my                14400  IN CNAME edge-sal.solomonvalleyfreight.com.
edge-sal           3600  IN A     198.51.100.20
api               86400  IN A     198.51.100.20   ; long TTL at shipper request, CI-1874
my-reh               60  IN CNAME edge-reh.solomonvalleyfreight.com.
api-reh              60  IN A     198.51.100.30
edge-reh             60  IN A     198.51.100.30
careers           14400  IN CNAME svf.talentgate.example.
edi               14400  IN A     198.51.100.61
sftp              14400  IN A     198.51.100.62
vpn                3600  IN A     198.51.100.70
fuel              14400  IN CNAME www.solomonvalleyfreight.com.

; =====================================================================
; INTERNAL  svf.internal   (3 name servers)   extract: portal hosts only
; =====================================================================
$ORIGIN svf.internal.
$TTL 3600
portal01          3600   IN A     10.20.4.11
portal02          3600   IN A     10.20.4.12
portal03          3600   IN A     10.20.4.13
portal04          3600   IN A     10.20.4.14
pgsal01           3600   IN A     10.20.4.31
pgsal02           3600   IN A     10.20.4.32       ; standby of pgsal01
pgnew01           3600   IN A     10.64.8.20       ; Northgate, over private link
portal-db         3600   IN CNAME pgsal01.svf.internal.
sched01           3600   IN A     10.20.5.14
mf-gateway        3600   IN A     10.20.2.8
dispatch-mq       3600   IN A     10.20.5.40
ops2              3600   IN A     10.20.1.52
portal-db-reh       60   IN CNAME pgsal-reh.svf.internal.
```

## edge\_api\_client\_stats\_30d.csv

[Open the file](inputs/edge_api_client_stats_30d.csv) · CSV table, 4 KB

| client | source\_address | host | user\_agent | tls\_protocol | server\_name\_sent | requests\_30d | write\_requests\_30d | peak\_requests\_per\_min | last\_seen\_utc |
|---|---|---|---|---|---|---|---|---|---|
| C-1002 | 192.0.2.172 | api | Apache-HttpClient/4.5.14 (Java/17.0.9) | TLSv1.2 | yes | 823876 | 7270 | 100 | 2026-04-10T14:15Z |
| C-1018 | 192.0.2.188 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.2 | yes | 280264 | 5286 | 72 | 2026-04-10T15:47Z |
| C-1025 | 192.0.2.195 | api | Apache-HttpClient/5.2.1 (Java/17.0.6) | TLSv1.2 | yes | 477618 | 8619 | 156 | 2026-04-12T19:25Z |
| C-1009 | 192.0.2.179 | api | Microsoft .NET/6.0 HttpClient | TLSv1.3 | yes | 756937 | 13808 | 163 | 2026-04-10T18:19Z |
| C-1003 | 192.0.2.103 | api | Mozilla/4.0 (compatible; MSIE 6.0; MS Web Services Client Protocol 2.0.50727) | TLSv1 | none | 196041 | 6133 | 40 | 2026-04-12T21:27Z |
| C-1026 | 192.0.2.151 | api | HTTPAPI/1.24 (IBM i 7.1) | TLSv1 | none | 418756 | 12066 | 71 | 2026-04-10T19:06Z |
| C-1008 | 192.0.2.178 | api | curl/8.4.0 | TLSv1.2 | yes | 187703 | 2874 | 124 | 2026-04-12T20:43Z |
| C-1005 | 192.0.2.175 | api | Apache-HttpClient/5.2.1 (Java/17.0.6) | TLSv1.3 | yes | 789636 | 0 | 82 | 2026-04-12T15:34Z |
| C-1003 | 192.0.2.104 | api | Microsoft .NET/6.0 HttpClient | TLSv1.3 | yes | 81200 | 2240 | 22 | 2026-04-12T22:07Z |
| C-1031 | 192.0.2.201 | api | python-requests/2.31.0 | TLSv1.2 | yes | 681477 | 18179 | 170 | 2026-04-10T20:30Z |
| C-1034 | 192.0.2.204 | api | Apache-HttpClient/4.5.14 (Java/17.0.9) | TLSv1.3 | yes | 771941 | 22793 | 155 | 2026-04-10T17:33Z |
| C-1004 | 192.0.2.174 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.2 | yes | 352600 | 7297 | 95 | 2026-04-10T16:02Z |
| C-1013 | 192.0.2.131 | api | Python-urllib/2.7.5 | TLSv1.2 | none | 334801 | 11952 | 96 | 2026-04-10T21:36Z |
| C-1001 | 192.0.2.171 | api | Apache-HttpClient/5.2.1 (Java/17.0.6) | TLSv1.3 | yes | 484458 | 10813 | 54 | 2026-04-10T14:23Z |
| C-1029 | 192.0.2.199 | api | curl/8.4.0 | TLSv1.2 | yes | 258260 | 7457 | 123 | 2026-04-10T14:55Z |
| C-1011 | 192.0.2.181 | api | GuzzleHttp/7 | TLSv1.3 | yes | 510201 | 10916 | 54 | 2026-04-10T21:26Z |
| C-1015 | 192.0.2.185 | api | Apache-HttpClient/4.5.13 (Java/11.0.21) | TLSv1.3 | yes | 182671 | 0 | 105 | 2026-04-12T13:46Z |
| C-1027 | 192.0.2.197 | api | Microsoft .NET/6.0 HttpClient | TLSv1.2 | yes | 6040 | 1507 | 31 | 2026-04-12T15:07Z |
| C-1032 | 192.0.2.202 | api | python-requests/2.31.0 | TLSv1.2 | yes | 468754 | 4803 | 88 | 2026-04-10T20:53Z |
| C-1021 | 192.0.2.118 | api | Apache-HttpClient/4.5.13 (Java/11.0.21) | TLSv1.2 | yes | 182406 | 812 | 44 | 2026-04-12T18:43Z |
| C-1012 | 192.0.2.182 | api | node-fetch/3.3.2 | TLSv1.2 | yes | 276217 | 0 | 164 | 2026-04-10T19:02Z |
| C-1028 | 192.0.2.198 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.3 | yes | 505711 | 0 | 51 | 2026-04-12T13:36Z |
| C-1006 | 192.0.2.176 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.3 | yes | 1312 | 648 | 23 | 2026-04-12T14:37Z |
| C-1019 | 192.0.2.189 | api | Microsoft .NET/6.0 HttpClient | TLSv1.3 | yes | 384551 | 10832 | 108 | 2026-04-10T15:28Z |
| C-1007 | 192.0.2.107 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.2 | yes | 2143809 | 20110 | 610 | 2026-04-12T16:23Z |
| C-1020 | 192.0.2.190 | api | curl/8.4.0 | TLSv1.3 | yes | 586446 | 16088 | 149 | 2026-04-12T21:17Z |
| C-1033 | 192.0.2.203 | api | curl/8.4.0 | TLSv1.2 | yes | 271608 | 3399 | 166 | 2026-04-12T18:09Z |
| C-1016 | 192.0.2.143 | api | Java/1.6.0\_45 | TLSv1 | none | 269104 | 7320 | 38 | 2026-04-10T22:43Z |
| C-1024 | 192.0.2.194 | api | Apache-HttpClient/4.5.13 (Java/11.0.21) | TLSv1.2 | yes | 404385 | 4531 | 113 | 2026-04-10T22:36Z |
| C-1030 | 192.0.2.200 | api | SAP NetWeaver Application Server (1.0;753) | TLSv1.3 | yes | 332565 | 3747 | 77 | 2026-04-10T22:23Z |
| C-1017 | 192.0.2.187 | api | Apache-HttpClient/4.5.13 (Java/11.0.21) | TLSv1.3 | yes | 644110 | 17722 | 89 | 2026-04-10T20:22Z |
| C-1014 | 192.0.2.184 | api | node-fetch/3.3.2 | TLSv1.3 | yes | 471237 | 9931 | 119 | 2026-04-10T14:53Z |
| C-1022 | 192.0.2.192 | api | okhttp/4.12.0 | TLSv1.2 | yes | 558653 | 5489 | 64 | 2026-04-10T16:00Z |
| C-1010 | 192.0.2.180 | api | Apache-HttpClient/5.2.1 (Java/17.0.6) | TLSv1.2 | yes | 385618 | 2611 | 83 | 2026-04-12T20:56Z |
| C-1023 | 192.0.2.160 | api | GuzzleHttp/6.2.1 curl/7.29.0 PHP/5.4.16 | TLSv1.1 | yes | 98707 | 1204 | 19 | 2026-04-12T22:11Z |

## edge\_salina\_nginx.conf

[Open the file](inputs/edge_salina_nginx.conf) · CONF file, 5 KB

```
# /etc/nginx/nginx.conf (http section) and /etc/nginx/cutover/*   edge01, edge02
# Production. Exported 2026-04-13 by a.cooper. Same file on both nodes.
#
#   VIP     198.51.100.20   edge-sal
#   edge01  198.51.100.21
#   edge02  198.51.100.22
#   Outbound connections leave from the node address, not the VIP.
#
# State is changed with:  edgectl state normal|freeze|passthrough --nodes all
# edgectl moves the symlink /etc/nginx/cutover/state.conf and reloads nginx on each node.

http {
    include       mime.types;
    server_tokens off;
    keepalive_timeout 65;
    client_max_body_size 25m;

    log_format edge '$remote_addr $host $ssl_protocol sni="$ssl_server_name" '
                    '"$request" $status $body_bytes_sent $request_time "$http_user_agent"';
    access_log /var/log/nginx/edge.log edge;

    upstream portal_salina {
        least_conn;
        server 10.20.4.11:8443 max_fails=2 fail_timeout=15s;   # portal01
        server 10.20.4.12:8443 max_fails=2 fail_timeout=15s;   # portal02
        server 10.20.4.13:8443 max_fails=2 fail_timeout=15s;   # portal03
        server 10.20.4.14:8443 max_fails=2 fail_timeout=15s;   # portal04
        keepalive 64;
    }

    include /etc/nginx/cutover/state.conf;

    # ---------- api ----------
    # Default server, so a client that names no host in the handshake lands here.
    # TLSv1 and TLSv1.1 left on for older shipper systems, ref CI-2291 (2021), reviewed 2025-02, still in use.
    server {
        listen 198.51.100.20:443 ssl default_server;
        server_name api.solomonvalleyfreight.com;

        ssl_certificate     /etc/nginx/tls/svf-wildcard.crt;
        ssl_certificate_key /etc/nginx/tls/svf-wildcard.key;
        ssl_protocols       TLSv1 TLSv1.1 TLSv1.2 TLSv1.3;
        ssl_ciphers         HIGH:!aNULL:!MD5:@SECLEVEL=0;

        location / {
            error_page 418 = @frozen;
            if ($svf_block_write) { return 418; }
            proxy_pass $svf_upstream;
            proxy_http_version 1.1;
            proxy_ssl_server_name on;
            proxy_ssl_name        $host;
            proxy_set_header Host              $host;
            proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto https;
            proxy_read_timeout 120s;
        }
        location @frozen {
            default_type application/json;
            add_header Retry-After 1800 always;
            return 503 '{"error":"bookings_closed","retry_after":1800}';
        }
    }

    # ---------- my ----------
    server {
        listen 198.51.100.20:443 ssl;
        server_name my.solomonvalleyfreight.com;

        ssl_certificate     /etc/nginx/tls/svf-wildcard.crt;
        ssl_certificate_key /etc/nginx/tls/svf-wildcard.key;
        ssl_protocols       TLSv1.2 TLSv1.3;

        location / {
            error_page 418 = @frozen;
            if ($svf_block_write) { return 418; }
            proxy_pass $svf_upstream;
            proxy_http_version 1.1;
            proxy_ssl_server_name on;
            proxy_ssl_name        $host;
            proxy_set_header Host              $host;
            proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto https;
            proxy_read_timeout 120s;
        }
        location @frozen {
            root /etc/nginx/cutover/pages;
            add_header Retry-After 1800 always;
            return 503 /bookings-closed.html;
        }
    }
}

# =====================================================================
# /etc/nginx/cutover/normal.conf
# ---------------------------------------------------------------------
#   map $host $svf_upstream     { default https://portal_salina; }
#   map $host $svf_block_write  { default 0; }

# =====================================================================
# /etc/nginx/cutover/freeze.conf
# ---------------------------------------------------------------------
#   map $host $svf_upstream     { default https://portal_salina; }
#   map "$request_method:$uri" $svf_block_write {
#       default                          0;
#       "POST:/webship/login.do"         0;    # sign in stays up
#       "POST:/webship/track.do"         0;    # tracking stays up
#       ~^(POST|PUT|PATCH|DELETE):       1;
#   }

# =====================================================================
# /etc/nginx/cutover/passthrough.conf
# ---------------------------------------------------------------------
#   resolver 10.20.1.5 10.20.1.6 valid=60s;
#   map $host $svf_upstream     { default https://svf-prod.lb.northgatehosting.net; }
#   map $host $svf_block_write  { default 0; }
```

## email\_dispatch\_requirements\_2026-04-09.eml

[Open the file](inputs/email_dispatch_requirements_2026-04-09.eml) · email, 2 KB

```
From: Janet Williamson <janet.williamson@solomonvalleyfreight.com>
To: Theresa Brooks <theresa.brooks@solomonvalleyfreight.com>
Cc: Harold Cole <harold.cole@solomonvalleyfreight.com>
Date: Thu, 09 Apr 2026 16:12:00 -0500
Subject: Portal move 25 April - what Dispatch can live with

Theresa,

You asked for Dispatch's position in writing.

1. Sunday pickups. The western terminals take Sunday pickup requests until 10 p.m. Mountain on Saturday, and most of those come in through the portal in the last hour. Bookings have to be open until that cut-off has passed.

2. Prairie Harvest. Their whole Sunday and Monday load plan reaches us as one batch just after midnight on Saturday night. It is over 600 bills. If it is turned away their plant has to release it by hand and nobody is there until Monday. It has to go through as normal, please, whichever system is live.

3. How long bookings are closed. I have two people on the night desk. They can write bookings on paper and key them in afterwards for about an hour. That is the 60 minutes in the change request and I would not want to go past it. If the move has to be undone I could stretch to 90, since we would be putting things back.

4. Tracking should stay up throughout. It does not matter to us if the last scan is an hour old at that time of night.

The night desk number customers can use while bookings are closed is 785-555-0150. It is fine to publish it.

Once we are open again I cannot have bookings go missing. A pickup that a customer has a confirmation number for has to be on the dispatcher's screen.

Janet Williamson
Director, Dispatch Operations
Solomon Valley Freight Lines, Inc.
```

## email\_rehearsal\_summary\_2026-04-13.eml

[Open the file](inputs/email_rehearsal_summary_2026-04-13.eml) · email, 2 KB

```
From: Priya Kaplan <priya.kaplan@solomonvalleyfreight.com>
To: Harold Cole <harold.cole@solomonvalleyfreight.com>
Cc: Theresa Brooks <theresa.brooks@solomonvalleyfreight.com>, Andrew Cooper <andrew.cooper@solomonvalleyfreight.com>, Sophia Gray <sophia.gray@solomonvalleyfreight.com>, Folake Alvarez <folake.alvarez@solomonvalleyfreight.com>
Date: Mon, 13 Apr 2026 09:36:00 -0500
Subject: CHG0048213 - rehearsal on Saturday

Harold,

The rehearsal on Saturday was a success. All 26 checks passed and the back-out was run from start to finish in 28 minutes. The full console capture is in the change folder.

Closing bookings to opening them again took 102 minutes. About 13 of those went on the booking check, which failed the first time. Sophia corrected the numbering on the pickup table and it passed straight away.

Some things for whoever writes this up:

- Signed-in sessions do not carry over. Everyone who is signed in to the portal when we open on Northgate has to sign in again, and anything typed into a form and not saved is lost. Saved quotes, templates and address books are all in the database and come across.
- Once the Salina edge is switched to passthrough it hands all traffic for both names to Northgate, whichever address the customer's computer has for us. Andrew timed it and it adds about 35 milliseconds a request. I do not see a problem with that for a few minutes while DNS catches up.
- Scheduled jobs were not part of the rehearsal. The rehearsal space has no scheduler.
- Northgate production is loaded and sitting in preview. Replication from pgsal01 has been running since 6 April and lag is normally nil.
- I can make and test a platform settings change in the rehearsal space in about an hour on any weekday, if anything else is wanted before the 25th.

Regards,
Priya

Priya Kaplan
Application Engineering Lead, Digital Platforms
785-555-0119
```

## northgate\_svf-prod\_config.json

[Open the file](inputs/northgate_svf-prod_config.json) · JSON data, 3 KB

```
{
  "_export": {
    "space": "svf-prod",
    "exported_at": "2026-04-13T16:20:08Z",
    "exported_by": "p.kaplan",
    "revision": 41,
    "tool": "ngctl config export"
  },
  "release": {
    "current": "2026.04.2",
    "mode": "preview",
    "modes_available": [
      "preview",
      "live"
    ],
    "instances": 12,
    "strategy": "rolling",
    "batch": 4
  },
  "load_balancer": {
    "name": "svf-prod.lb.northgatehosting.net",
    "ipv4": [
      "203.0.113.40",
      "203.0.113.41"
    ],
    "ipv6": [],
    "dns_ttl": 60
  },
  "hosts": [
    {
      "name": "my.solomonvalleyfreight.com",
      "app": "portal-web",
      "certificate": "crt-20931"
    },
    {
      "name": "api.solomonvalleyfreight.com",
      "app": "shipper-api",
      "certificate": "crt-20931"
    }
  ],
  "certificates": [
    {
      "id": "crt-20931",
      "subject": "my.solomonvalleyfreight.com",
      "san": [
        "my.solomonvalleyfreight.com",
        "api.solomonvalleyfreight.com"
      ],
      "issued": "2026-04-02",
      "expires": "2026-10-18",
      "auto_renew": true
    }
  ],
  "tls": {
    "minimum_version": "1.2",
    "maximum_version": "1.3",
    "sni": {
      "mode": "strict",
      "on_missing": "close_connection",
      "on_unknown": "close_connection"
    }
  },
  "client_address": {
    "source": "connection",
    "forwarded_header": "X-Forwarded-For",
    "trusted_proxies": [],
    "note": "header is honoured only when the connection comes from an address in trusted_proxies"
  },
  "rate_limits": [
    {
      "id": "rl-api",
      "host": "api.solomonvalleyfreight.com",
      "key": "client_address",
      "limit": 1200,
      "per_seconds": 60,
      "action": "reject",
      "status": 429
    },
    {
      "id": "rl-my",
      "host": "my.solomonvalleyfreight.com",
      "key": "client_address",
      "limit": 600,
      "per_seconds": 60,
      "action": "reject",
      "status": 429
    }
  ],
  "redirects": {
    "source": "url_map.csv",
    "rules": 0,
    "status_allowed": [
      301,
      302,
      307,
      308
    ],
    "query_string": "preserve",
    "last_import": null
  },
  "response_headers": {
    "my.solomonvalleyfreight.com": {
      "Strict-Transport-Security": "max-age=31536000",
      "X-Content-Type-Options": "nosniff",
      "Referrer-Policy": "strict-origin-when-cross-origin"
    },
    "api.solomonvalleyfreight.com": {
      "Strict-Transport-Security": "max-age=31536000",
      "Cache-Control": "no-store"
    }
  },
  "cache": {
    "static_paths": [
      "/app/assets/*"
    ],
    "static_ttl_seconds": 86400,
    "html_ttl_seconds": 0
  },
  "database": {
    "host": "pgnew01.svf.internal",
    "port": 5432,
    "name": "portal",
    "pool_per_instance": 10,
    "mode_follows_release": true
  },
  "logging": {
    "access_log_days": 30,
    "fields": [
      "time",
      "client",
      "host",
      "request",
      "status",
      "ms",
      "request_id"
    ]
  },
  "change_control": {
    "config_apply": "ngctl --space svf-prod config apply <file>",
    "effect": "takes effect in under one minute, no restart",
    "rollback": "ngctl --space svf-prod config rollback --to <revision>"
  }
}
```

## portal\_reference.xlsx

[Open the file](inputs/portal_reference.xlsx) · Excel workbook, 14 KB

**Sheet: Jobs**

| Scheduled jobs that use the portal database |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Export from scheduler and mainframe calendar, 13 April 2026. Times are CDT. |   |   |   |   |   |   |   |   |   |
| Job | Name | Runs on | Schedule | Typical run | Database use | Connects to | If the database refuses it | Owner | How it is held |
| J01 | Rate and fuel surcharge load | Mainframe, profile SVFPORT1 | Sunday 02:15 | 50 min | Writes rate\_table | pgsal01.svf.internal:5432 | Load is lost. Next run is the following Sunday | Pricing / Mainframe Services 785-555-0130 | Cannot be held, moved or re-run at a weekend. Profile changes by written request, 2 business days |
| J02 | Shipment status feed | sched01, from dispatch queue | Every 5 min | under 1 min | Writes shipment\_event | portal-db.svf.internal:5432 | Messages wait in the queue | Web Operations | jobctl |
| J03 | Invoice image sync | sched01 | Hourly at :20 | 4 min | Writes invoice\_image | portal-db.svf.internal:5432 | Picks up on next run | Web Operations | jobctl |
| J04 | BOL export to dispatch | sched01 | Daily 00:30 | 8 min | Reads bol, bol\_line | portal-db.svf.internal:5432 | Fails, can be re-run | Web Operations | jobctl |
| J05 | Claim attachment sweep | sched01 | Daily 03:30 | 6 min | Writes claim | 10.20.4.31:5432 | Skipped without an alert. Tries again the next night | Web Operations | jobctl |
| J06 | Customer e-mail notices | sched01 | Every 10 min | 2 min | Reads shipment\_event, user\_account | portal-db.svf.internal:5432 | Picks up on next run | Web Operations | jobctl |
| J07 | Month-end partition close | sched01 | 2nd of month 04:00 | 35 min | Sets closed months read only | portal-db.svf.internal:5432 | Re-run by DBA | Database | jobctl. Last run 2 April 2026, March closed |
| J08 | Usage rollup | sched01 | Daily 04:15 | 12 min | Reads shipment\_event | portal-db.svf.internal:5432 | Re-run next day | Web Operations | jobctl |

**Sheet: Tables**

| Portal database, tables |   |   |   |   |
|---|---|---|---|---|
| PostgreSQL 15. Replication portal\_to\_northgate carries all 10 tables from pgsal01 to pgnew01. Counts for 25 April are projected. |   |   |   |   |
| Table | Rows, months to 31 March 2026 (closed) | Rows, April 2026 and unpartitioned, at 25 April | Lowest id in table | Notes |
| shipment\_event | 168812440 | 43871205 | (uuid key) |   |
| bol\_line | 61204118 | 16322907 | 88140322 |   |
| bol | 14598730 | 3897411 | 41200118 | pro\_number index is not unique. Numbers below 375000000 are in the archive |
| quote | 17911062 | 4610230 | 52771904 | Purged after 36 months |
| pickup\_request | 8296515 | 2204118 | 1 | Never purged |
| shipment\_note | 9088204 | 2517640 | 19204411 |   |
| invoice\_image | 4601377 | 1198202 | (keyed by PRO) |   |
| claim | 487554 | 101330 | 2210087 |   |
| user\_account | 0 | 96410 | 1004 | Not partitioned |
| rate\_table | 0 | 180547 | (tariff + lane key) | loaded\_at is stamped by J01. About 180,000 rows replaced each run |
| Total | 285000000 | 75000000 |   |   |

**Sheet: Sequences**

| Portal database, sequences |   |   |   |   |
|---|---|---|---|---|
| pgsal01, values read 13 April 2026 15:20 CDT |   |   |   |   |
| Sequence | Feeds | Start value | Last value | Notes |
| pickup\_request\_id\_seq | pickup\_request.id | 1 | 15732846 |   |
| bol\_id\_seq | bol.id | 1 | 69418205 |   |
| bol\_line\_id\_seq | bol\_line.id | 1 | 174902388 |   |
| quote\_id\_seq | quote.id | 1 | 81330976 |   |
| shipment\_note\_id\_seq | shipment\_note.id | 1 | 33517702 |   |
| claim\_id\_seq | claim.id | 1 | 2994113 |   |
| user\_account\_id\_seq | user\_account.id | 1000 | 104877 |   |
| pro\_number\_seq | function assign\_pro() | 300000001 | 387412906 | Free-standing. Gives the PRO (freight bill) number printed on every BOL |

**Sheet: Checks**

| Cutover checks |   |   |   |
|---|---|---|---|
| svfcheck script set v3. Run from ops2 against an address with --target, or from outside with --outside. |   |   |   |
| No. | Check | Needs | Expected |
| 1 | Home page and sign-in page load on my | Read | HTTP 200, page version 2026.04.2 |
| 2 | Sign in as test shipper SVTEST01 | Read | Lands on home page, account SVTEST01 |
| 3 | Track by PRO, delivered shipment | Read | Delivered date and consignee shown |
| 4 | Track by PRO, shipment in transit | Read | Last scan shown |
| 5 | Track by customer reference | Read | Same shipment as check 03 |
| 6 | Open BOL PDF | Read | PDF opens, 1 page |
| 7 | Open invoice image | Read | Image opens |
| 8 | Shipment history, 12 months, export CSV | Read | CSV downloads, header plus rows |
| 9 | Rate lookup, dry van LTL, 3 lanes | Read | Three rates returned |
| 10 | Terminal and service-area lookup | Read | Terminal 014 Salina shown for 67401 |
| 11 | API GET /v2/shipments/{pro} | Read | 200, JSON matches check 03 |
| 12 | API GET /v2/rates | Read | 200, JSON with total |
| 13 | API GET /v2/pickups/{id} | Read | 200, JSON |
| 14 | Old bookmark /webship/home.do reaches new home page | Read | Redirect then 200 |
| 15 | Sign in, change and restore e-mail preference | Write | Saved, then restored |
| 16 | Password reset message sent | Write | Message logged |
| 17 | Book pickup in portal | Write | Confirmation number shown |
| 18 | Create quote in portal, convert to BOL draft | Write | BOL draft opens |
| 19 | Create BOL in portal, PRO assigned | Write | PRO shown on confirmation |
| 20 | Print labels from new BOL | Write | Label PDF opens |
| 21 | API POST /v2/bols (single) | Write | 201 with id and PRO |
| 22 | API POST /v2/bols (batch of 50) | Write | 50 accepted |
| 23 | API POST /v2/pickups | Write | 201 with id |
| 24 | File claim with attachment | Write | Claim number shown |
| 25 | Add shipment note | Write | Note listed on shipment |
| 26 | Void all test records | Write | All test records void |

**Sheet: Commands**

| Production commands |   |   |
|---|---|---|
| Web Operations tool card, March 2026 |   |   |
| Command | Run from | What it does |
| edgectl state normal\|freeze\|passthrough --nodes all | edge01 | Edge routing state. edgectl state show reports it |
| portalctl inflight --wait 0 | ops2 | Waits until Salina portal servers have no writes in progress |
| portalctl restart portal0N --drain | ops2 | Restart one Salina portal server, N = 1 to 4 |
| jobctl hold\|release\|show &lt;job&gt; \[&lt;job&gt; ...\] | sched01 | Scheduler jobs J02 to J08 |
| jobctl set &lt;job&gt; --db &lt;host:port&gt; | sched01 | Change the database a job connects to. Takes effect at next run |
| dnsctl show &lt;name&gt; / dnsctl set &lt;name&gt; &lt;type&gt; &lt;value&gt; --ttl &lt;s&gt; \[--publish\] | ops2 | Without --publish the change goes in the next scheduled publish |
| ngctl --space svf-prod release activate 2026.04.2 --mode preview\|live | ops2 | Preview reads the database only. Live reads and writes |
| ngctl --space svf-prod redirects import &lt;file&gt; | ops2 | Replaces the whole redirect set |
| ngctl --space svf-prod purge --all | ops2 | Clears Northgate cache |
| ngctl --space svf-prod config apply &lt;file&gt; | ops2 | Applies platform settings |
| ngctl --space svf-prod access-log --tail &lt;n&gt; | ops2 | Latest requests as Northgate sees them |
| repctl status \| wait --lag 0 --stable 120 \| detach portal\_to\_northgate | pgsal01 (status, wait), pgnew01 (detach) | Database replication |
| pgcompare --left pgsal01 --right pgnew01 --db portal --all\|--closed\|--open | pgsal01 | Row count and checksum on both sides |
| pgsessions recycle --db portal --keep-replication | pgsal01 | Closes open sessions so a new setting takes hold |
| psql -d portal -c "&lt;statement&gt;" | pgsal01 or pgnew01 | SQL |
| svfcheck run --target &lt;address&gt; --checks &lt;range&gt; | ops2 | Salina address is 198.51.100.20 (add --legacy). Northgate is 203.0.113.40 |

**Sheet: Bridge roster**

| Bridge roster, 25-26 April 2026 |   |   |   |   |
|---|---|---|---|---|
| Bridge 785-555-0199, code 48213# |   |   |   |   |
| Name | Role | Phone | On bridge (CDT) | Covers |
| Harold Cole | Director, Digital Platforms | 785-555-0101 | 22:00-04:00 by phone | Go / no-go decision |
| Theresa Brooks | Change Manager | 785-555-0104 | 22:00-04:00 | Keeps the change record. Decides if Harold Cole cannot be reached |
| Frances Harper | Senior Web Administrator | 785-555-0112 | 22:00-04:00 | Runs the bridge |
| Andrew Cooper | Web Administrator | 785-555-0116 | 22:00-04:00 | Edge, Salina portal servers, sched01, checks. Relief bridge lead |
| Priya Kaplan | Application Engineering Lead | 785-555-0119 | 22:00-04:00 | Northgate |
| Sophia Gray | Database Administrator | 785-555-0123 | 22:00-04:00 | pgsal01, pgnew01 |
| Folake Alvarez | Network Engineer | 785-555-0127 | 22:00-04:00 | DNS, private link |
| Diane Schmidt | Manager, Customer Integration | 785-555-0135 | On call by phone | API customers |
| Janet Williamson | Director, Dispatch Operations | 785-555-0139 | On call by phone | Night desk 785-555-0150 |

## rehearsal\_console\_2026-04-11.log

[Open the file](inputs/rehearsal_console_2026-04-11.log) · log, 16 KB

```
# ---------------------------------------------------------------
# SVF bridge console capture - CHG0048213 rehearsal
# Saturday 11 April 2026   all stamps UTC (Z)
# env: rehearsal (pgsal-reh, portal-reh01..04, edge-reh01/02, Northgate space svf-reh)
# on bridge: P Kaplan, S Gray, F Alvarez, A Cooper
# job scheduler sched01 and mainframe not attached to rehearsal env
# ---------------------------------------------------------------
14:00:00Z == bridge open ==
14:01:00Z acooper@edge-reh01$ edgectl state show
14:01:01Z     edge-reh01 state=normal  since=2026-04-09T15:11Z
14:01:02Z     edge-reh02 state=normal  since=2026-04-09T15:11Z
14:01:22Z sgray@pgsal-reh$ repctl status
14:01:23Z     subscription   portal_to_northgate
14:01:24Z     publisher      pgsal-reh
14:01:25Z     subscriber     pgnew-reh
14:01:26Z     tables         10 of 10 streaming
14:01:27Z     lag            0 bytes / 00:00:00
14:01:52Z pkaplan@ops2$ ngctl --space svf-reh release list
14:01:53Z     2026.04.2   built 2026-04-10T21:37Z   state=staged
14:01:54Z     2026.04.1   built 2026-04-03T19:02Z   state=superseded
14:02:24Z falvarez@ops2$ dnsctl show my-reh.solomonvalleyfreight.com portal-db-reh.svf.internal
14:02:25Z     my-reh.solomonvalleyfreight.com.   60  IN CNAME edge-reh.solomonvalleyfreight.com.
14:02:26Z     portal-db-reh.svf.internal.        60  IN CNAME pgsal-reh.svf.internal.
14:10:00Z pkaplan@ops2$ ngctl --space svf-reh release activate 2026.04.2 --mode preview
14:10:08Z     rolling 6 instances ...
14:11:18Z     instances 2/6 ready
14:12:32Z     instances 4/6 ready
14:13:43Z     instances 6/6 ready
14:13:49Z     mode=preview  db=pgnew-reh (read only)  OK
14:14:00Z pkaplan@ops2$ ngctl --space svf-reh redirects import url_map.csv
14:14:05Z     62 rules read, 62 loaded, 0 rejected
14:14:05Z     status: 301 x 62
14:14:25Z pkaplan@ops2$ ngctl --space svf-reh purge --all
14:14:31Z     purged
14:15:00Z acooper@ops2$ svfcheck run --target 203.0.113.60 --checks 1-14
14:16:36Z     check 01  PASS  Home page and sign-in page load on my
14:18:21Z     check 02  PASS  Sign in as test shipper SVTEST01
14:19:38Z     check 03  PASS  Track by PRO, delivered shipment
14:20:43Z     check 04  PASS  Track by PRO, shipment in transit
14:21:35Z     check 05  PASS  Track by customer reference
14:22:48Z     check 06  PASS  Open BOL PDF
14:24:09Z     check 07  PASS  Open invoice image
14:25:12Z     check 08  PASS  Shipment history, 12 months, export CSV
14:26:15Z     check 09  PASS  Rate lookup, dry van LTL, 3 lanes
14:27:25Z     check 10  PASS  Terminal and service-area lookup
14:28:32Z     check 11  PASS  API GET /v2/shipments/{pro}
14:29:58Z     check 12  PASS  API GET /v2/rates
14:31:01Z     check 13  PASS  API GET /v2/pickups/{id}
14:32:00Z     check 14  PASS  Old bookmark /webship/home.do reaches new home page
14:39:00Z == ready to freeze. P Kaplan running, A Cooper on edge, S Gray on database ==
14:41:00Z acooper@edge-reh01$ edgectl state freeze --nodes all
14:41:03Z     edge-reh01 -> freeze  nginx reloaded
14:41:06Z     edge-reh02 -> freeze  nginx reloaded
14:41:15Z acooper@edge-reh01$ curl -s -D - -o /dev/null -X POST --resolve api-reh.solomonvalleyfreight.com:443:198.51.100.30 https://api-reh.solomonvalleyfreight.com/v2/pickups | egrep -i 'HTTP|retry'
14:41:16Z     HTTP/1.1 503 Service Unavailable
14:41:16Z     Retry-After: 1800
14:41:24Z acooper@ops2$ portalctl inflight --wait 0
14:41:25Z     portal-reh01 in-flight writes 3
14:41:55Z     portal-reh03 in-flight writes 1
14:43:30Z     all nodes in-flight writes 0
14:43:42Z sgray@pgsal-reh$ psql -d portal -c "ALTER SYSTEM SET default_transaction_read_only = on" -c "SELECT pg_reload_conf()"
14:43:43Z     ALTER SYSTEM
14:43:44Z      t
14:43:59Z sgray@pgsal-reh$ pgsessions recycle --db portal --keep-replication
14:44:59Z     84 sessions recycled, 0 left writable
14:46:00Z sgray@pgsal-reh$ repctl wait --lag 0 --stable 120
14:46:04Z     lag 41.8 MB
14:47:04Z     lag 17.2 MB
14:48:09Z     lag 2.1 MB
14:49:07Z     lag 0 bytes
14:51:07Z     lag 0 bytes for 120 s  OK
14:51:17Z     final LSN 9C/71A0E5B8 recorded
14:52:00Z sgray@pgsal-reh$ pgcompare --left pgsal-reh --right pgnew-reh --db portal --all
15:05:28Z     shipment_event    141,789,097 rows   checksum match
15:10:22Z     bol_line           51,684,683 rows   checksum match
15:11:33Z     bol                12,330,761 rows   checksum match
15:12:58Z     quote              15,014,195 rows   checksum match
15:13:38Z     pickup_request      7,000,422 rows   checksum match
15:14:22Z     shipment_note       7,737,229 rows   checksum match
15:14:44Z     invoice_image       3,866,386 rows   checksum match
15:14:46Z     claim                 392,589 rows   checksum match
15:14:47Z     user_account           64,273 rows   checksum match
15:14:48Z     rate_table            120,365 rows   checksum match
15:15:52Z     10 tables, 240,000,000 rows, 0 differences
15:16:00Z sgray@pgnew-reh$ repctl detach portal_to_northgate
15:16:12Z     subscription disabled
15:16:52Z     slot dropped on publisher
15:17:27Z     subscriber writable
15:18:00Z pkaplan@ops2$ ngctl --space svf-reh release activate 2026.04.2 --mode live
15:18:10Z     rolling 6 instances ...
15:20:55Z     instances 2/6 ready
15:23:45Z     instances 4/6 ready
15:26:33Z     instances 6/6 ready
15:26:45Z     mode=live  db=pgnew-reh (read/write)  OK
15:27:00Z acooper@ops2$ svfcheck run --target 203.0.113.60 --checks 1-26
15:28:36Z     check 01  PASS  Home page and sign-in page load on my
15:30:21Z     check 02  PASS  Sign in as test shipper SVTEST01
15:31:38Z     check 03  PASS  Track by PRO, delivered shipment
15:32:43Z     check 04  PASS  Track by PRO, shipment in transit
15:33:35Z     check 05  PASS  Track by customer reference
15:34:48Z     check 06  PASS  Open BOL PDF
15:36:09Z     check 07  PASS  Open invoice image
15:37:12Z     check 08  PASS  Shipment history, 12 months, export CSV
15:38:15Z     check 09  PASS  Rate lookup, dry van LTL, 3 lanes
15:39:25Z     check 10  PASS  Terminal and service-area lookup
15:40:32Z     check 11  PASS  API GET /v2/shipments/{pro}
15:41:58Z     check 12  PASS  API GET /v2/rates
15:43:01Z     check 13  PASS  API GET /v2/pickups/{id}
15:44:00Z     check 14  PASS  Old bookmark /webship/home.do reaches new home page
15:45:20Z     check 15  PASS  Sign in, change and restore e-mail preference
15:46:30Z     check 16  PASS  Password reset message sent
15:47:00Z     check 17  FAIL  Book pickup in portal
15:47:00Z                    HTTP 500 from /app/pickups/new   request-id 8f1c-20e7
15:47:01Z     run stopped at check 17
15:48:16Z pkaplan@ops2$ ngctl --space svf-reh logs --request 8f1c-20e7
15:48:17Z     ERROR: duplicate key value violates unique constraint "pickup_request_pkey"
15:48:17Z     DETAIL: Key (id)=(1) already exists.
15:48:17Z pkaplan: trying again, might be the test account
15:48:37Z acooper@ops2$ svfcheck run --target 203.0.113.60 --checks 17
15:49:12Z     check 17  FAIL  Book pickup in portal
15:49:42Z pkaplan@ops2$ ngctl --space svf-reh logs --tail 20 | grep ERROR
15:49:43Z     ERROR: duplicate key value violates unique constraint "pickup_request_pkey"
15:49:43Z     DETAIL: Key (id)=(2) already exists.
15:49:43Z sgray: looking
15:52:53Z sgray@pgnew-reh$ psql -d portal -c "SELECT last_value FROM pickup_request_id_seq"
15:52:54Z      last_value
15:52:54Z               2
15:53:14Z sgray@pgnew-reh$ psql -d portal -c "SELECT max(id) FROM pickup_request"
15:53:16Z           max
15:53:16Z      10488201
15:53:16Z sgray: fixing
15:59:20Z sgray@pgnew-reh$ psql -d portal -c "SELECT setval('pickup_request_id_seq', 10488201 + 1000)"
15:59:21Z       setval
15:59:21Z      10489201
16:00:00Z acooper@ops2$ svfcheck run --target 203.0.113.60 --checks 17-26
16:01:32Z     check 17  PASS  Book pickup in portal
16:01:32Z                pickup id=10489202
16:02:58Z     check 18  PASS  Create quote in portal, convert to BOL draft
16:02:58Z                quote id=1
16:03:48Z     check 19  PASS  Create BOL in portal, PRO assigned
16:03:48Z                bol id=1  PRO 300000001
16:04:59Z     check 20  PASS  Print labels from new BOL
16:06:23Z     check 21  PASS  API POST /v2/bols (single)
16:06:23Z                bol id=2  PRO 300000002
16:07:24Z     check 22  PASS  API POST /v2/bols (batch of 50)
16:07:24Z                50 of 50 accepted  bol id=3..52  PRO 300000003..300000052
16:08:16Z     check 23  PASS  API POST /v2/pickups
16:08:16Z                pickup id=10489203
16:09:20Z     check 24  PASS  File claim with attachment
16:09:20Z                claim id=1
16:10:50Z     check 25  PASS  Add shipment note
16:10:50Z                note id=1
16:12:19Z     check 26  PASS  Void all test records
16:12:19Z                2 pickups, 1 quote, 52 BOLs, 1 claim, 1 note voided
16:12:21Z 26 of 26 passed
16:12:40Z == go / no-go call ==
16:16:50Z acooper: checks clean. sgray: database clean. falvarez: ready. pkaplan: go
16:17:00Z acooper@edge-reh01$ edgectl state passthrough --nodes all
16:17:04Z     edge-reh01 -> passthrough  nginx reloaded
16:17:08Z     edge-reh02 -> passthrough  nginx reloaded
16:17:33Z acooper@ops2$ curl -sI --resolve my-reh.solomonvalleyfreight.com:443:198.51.100.30 https://my-reh.solomonvalleyfreight.com/app/home | egrep -i 'HTTP|x-ng'
16:17:34Z     HTTP/1.1 200 OK
16:17:34Z     x-ng-space: svf-reh
16:17:54Z falvarez@ops2$ dnsctl set my-reh.solomonvalleyfreight.com CNAME svf-reh.lb.northgatehosting.net --ttl 60 --publish
16:17:56Z     queued
16:20:51Z     published to 4 external name servers, serial 2026041103
16:20:59Z falvarez@ops2$ dnsctl set portal-db-reh.svf.internal CNAME pgnew-reh.svf.internal --ttl 60 --publish
16:22:34Z     published to 3 internal name servers, serial 2026041102
16:23:00Z == open ==
16:25:00Z acooper@laptop-lte$ svfcheck run --outside --checks 1-14
16:25:38Z     check 01  PASS  Home page and sign-in page load on my
16:26:22Z     check 02  PASS  Sign in as test shipper SVTEST01
16:27:23Z     check 03  PASS  Track by PRO, delivered shipment
16:28:04Z     check 04  PASS  Track by PRO, shipment in transit
16:29:00Z     check 05  PASS  Track by customer reference
16:29:50Z     check 06  PASS  Open BOL PDF
16:30:32Z     check 07  PASS  Open invoice image
16:31:37Z     check 08  PASS  Shipment history, 12 months, export CSV
16:32:09Z     check 09  PASS  Rate lookup, dry van LTL, 3 lanes
16:33:08Z     check 10  PASS  Terminal and service-area lookup
16:33:41Z     check 11  PASS  API GET /v2/shipments/{pro}
16:34:14Z     check 12  PASS  API GET /v2/rates
16:35:03Z     check 13  PASS  API GET /v2/pickups/{id}
16:35:59Z     check 14  PASS  Old bookmark /webship/home.do reaches new home page
16:36:19Z acooper@laptop-lte$ dig +noall +answer my-reh.solomonvalleyfreight.com
16:36:20Z     my-reh.solomonvalleyfreight.com.  60 IN CNAME svf-reh.lb.northgatehosting.net.
16:36:20Z     svf-reh.lb.northgatehosting.net.  60 IN A 203.0.113.60
16:37:20Z pkaplan@ops2$ ngctl --space svf-reh access-log --tail 14
16:37:20Z     client=198.51.100.31  host=api-reh "GET /v2/shipments/774118402" 200 61ms
16:37:20Z     client=198.51.100.32  host=api-reh "GET /v2/rates?o=67401&d=64116" 200 88ms
16:37:20Z     client=198.51.100.31  host=api-reh "GET /v2/pickups/10489202" 200 57ms
16:37:20Z     client=192.0.2.77     host=my-reh  "GET /app/home" 200 23ms
16:37:20Z     client=192.0.2.77     host=my-reh  "GET /app/track?pro=774118402" 200 29ms
16:37:20Z     client=198.51.100.32  host=api-reh "GET /v2/shipments/774118519" 200 63ms
16:37:20Z     client=198.51.100.31  host=my-reh  "GET /app/home" 200 60ms
16:37:20Z     client=192.0.2.77     host=my-reh  "GET /webship/home.do" 301 4ms
16:37:20Z     client=192.0.2.77     host=my-reh  "GET /app/home" 200 22ms
16:37:20Z     client=198.51.100.31  host=api-reh "GET /v2/rates?o=67401&d=80216" 200 84ms
16:37:20Z     client=192.0.2.77     host=my-reh  "GET /app/documents/bol/774118402.pdf" 200 140ms
16:37:20Z     client=198.51.100.32  host=api-reh "GET /v2/shipments/774118402" 200 59ms

… (the rest is in the original file)
```

## url\_map.csv

[Open the file](inputs/url_map.csv) · CSV table, 4 KB

| legacy\_path | new\_path | status | get\_30d | post\_30d | post\_from\_other\_sites\_30d | source\_note |
|---|---|---|---|---|---|---|
| /webship/home.do | /app/home | 301 | 188204 | 0 | 0 |   |
| /webship/index.jsp | /app/home | 301 | 9127 | 0 | 0 |   |
| /webship/login.do | /app/sign-in | 301 | 240118 | 231904 | 2208 | customers' intranet sign-in boxes |
| /webship/logout.do | /app/sign-out | 301 | 101377 | 0 | 0 |   |
| /webship/track.do | /app/track | 301 | 612840 | 74216 | 41872 | tracking box on customers' own sites |
| /webship/trackmulti.do | /app/track/multiple | 301 | 38112 | 20459 | 0 |   |
| /webship/trackref.do | /app/track/reference | 301 | 51904 | 0 | 0 |   |
| /webship/trackmap.do | /app/track/map | 301 | 7718 | 0 | 0 |   |
| /webship/trackprint.jsp | /app/track/print | 301 | 2204 | 0 | 0 |   |
| /webship/quote/start.do | /app/quotes/new | 301 | 61733 | 0 | 0 |   |
| /webship/quote/quick.do | /app/quotes/quick | 301 | 18206 | 15990 | 3310 | broker sites |
| /webship/quote/save.do | /app/quotes/new | 301 | 412 | 38811 | 0 |   |
| /webship/quote/list.do | /app/quotes | 301 | 44190 | 0 | 0 |   |
| /webship/quote/view.do | /app/quotes/view | 301 | 39005 | 0 | 0 |   |
| /webship/quote/print.jsp | /app/quotes/print | 301 | 8841 | 0 | 0 |   |
| /webship/pickup/request.do | /app/pickups/new | 301 | 52880 | 41207 | 1946 | two 3PL sites |
| /webship/pickup/list.do | /app/pickups | 301 | 36119 | 0 | 0 |   |
| /webship/pickup/view.do | /app/pickups/view | 301 | 21874 | 0 | 0 |   |
| /webship/pickup/cancel.do | /app/pickups/cancel | 301 | 390 | 2917 | 0 |   |
| /webship/bol/new.do | /app/bols/new | 301 | 88120 | 0 | 0 |   |
| /webship/bol/save.do | /app/bols/new | 301 | 207 | 96044 | 0 |   |
| /webship/bol/list.do | /app/bols | 301 | 73316 | 0 | 0 |   |
| /webship/bol/view.do | /app/bols/view | 301 | 69021 | 0 | 0 |   |
| /webship/bol/pdf.do | /app/documents/bol | 301 | 142870 | 0 | 0 | links in e-mailed notices |
| /webship/bol/template.do | /app/bols/templates | 301 | 14402 | 5118 | 0 |   |
| /webship/bol/copy.do | /app/bols/copy | 301 | 11975 | 0 | 0 |   |
| /webship/label/print.do | /app/labels/print | 301 | 57710 | 0 | 0 |   |
| /webship/label/setup.jsp | /app/labels/settings | 301 | 3316 | 0 | 0 |   |
| /webship/label/zebra.do | /app/labels/thermal | 301 | 12209 | 0 | 0 |   |
| /webship/rates/lookup.do | /app/rates | 301 | 97420 | 33108 | 0 |   |
| /webship/rates/fuel.jsp | /app/rates/fuel | 301 | 15833 | 0 | 0 |   |
| /webship/rates/tariff.jsp | /app/rates/tariffs | 301 | 4470 | 0 | 0 |   |
| /webship/rates/accessorial.jsp | /app/rates/accessorials | 301 | 3904 | 0 | 0 |   |
| /webship/invoice/list.do | /app/invoices | 301 | 58226 | 0 | 0 |   |
| /webship/invoice/view.do | /app/invoices/view | 301 | 49130 | 0 | 0 |   |
| /webship/invoice/image.do | /app/documents/invoice | 301 | 83015 | 0 | 0 | links in e-mailed notices |
| /webship/invoice/dispute.do | /app/invoices/dispute | 301 | 2716 | 1188 | 0 |   |
| /webship/docs/pod.do | /app/documents/pod | 301 | 91480 | 0 | 0 | links in e-mailed notices |
| /webship/docs/wr.do | /app/documents/weight | 301 | 6127 | 0 | 0 |   |
| /webship/docs/search.do | /app/documents | 301 | 12540 | 0 | 0 |   |
| /webship/claims/new.do | /app/claims/new | 301 | 3861 | 2240 | 0 |   |
| /webship/claims/list.do | /app/claims | 301 | 5107 | 0 | 0 |   |
| /webship/claims/view.do | /app/claims/view | 301 | 4416 | 0 | 0 |   |
| /webship/claims/attach.do | /app/claims/attachments | 301 | 188 | 1904 | 0 |   |
| /webship/reports/history.do | /app/reports/history | 301 | 28804 | 0 | 0 |   |
| /webship/reports/spend.do | /app/reports/spend | 301 | 7215 | 0 | 0 |   |
| /webship/reports/export.do | /app/reports/export | 301 | 16330 | 0 | 0 |   |
| /webship/reports/schedule.do | /app/reports/scheduled | 301 | 1206 | 0 | 0 |   |
| /webship/terminals/find.do | /app/terminals | 301 | 34781 | 0 | 0 |   |
| /webship/terminals/list.jsp | /app/terminals/all | 301 | 9916 | 0 | 0 |   |
| /webship/terminals/holiday.jsp | /app/terminals/holidays | 301 | 2087 | 0 | 0 |   |
| /webship/terminals/transit.do | /app/terminals/transit-times | 301 | 18344 | 0 | 0 |   |
| /webship/account/profile.do | /app/account | 301 | 12018 | 0 | 0 |   |
| /webship/account/users.do | /app/account/users | 301 | 5550 | 0 | 0 |   |
| /webship/account/address.do | /app/account/addresses | 301 | 9072 | 0 | 0 |   |
| /webship/account/notify.do | /app/account/notifications | 301 | 4328 | 0 | 0 |   |
| /webship/account/password.do | /app/account/password | 301 | 6711 | 0 | 0 |   |
| /webship/account/forgot.do | /app/account/recover | 301 | 19204 | 0 | 0 |   |
| /webship/help/index.jsp | /app/help | 301 | 8140 | 0 | 0 |   |

… (3 more rows in the original file)
