# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_D\_Service\_Levels.pdf

[Open the file](inputs/Exhibit_D_Service_Levels.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
EXHIBIT D
SERVICE LEVELS AND REPORTING
Program Document Management System (the "Vault")
Agreement No. 2024-117-PS between Lower Delaware Water Reclamation Authority (the "Authority") 
and Lindley Harrowgate Group, Inc. ("LHG"), Frankford Creek Tunnel Program. As revised by 
Amendment No. 2, effective July 1, 2025.
D-1  Definitions
1.1
Business Hours: 7:00 a.m. to 6:00 p.m. Eastern Time, Monday through Friday, except Authority 
holidays. Authority holidays in 2026 are January 1, January 19, February 16, May 25, June 19, 
July 3, September 7, November 26, November 27 and December 25.
1.2
Service Month: a calendar month. An event belongs to the month in which it starts.
1.3
Named User: a person with a Vault account. System and test accounts are not Named Users.
D-2  Service Levels
Level
Measure
Target
SL-1
Availability of the Vault, all hours
99.5% of Scheduled Minutes
SL-2
Search: time to first page of results
90% within 3.0 seconds
SL-3
File open: time until file is ready to send, files up to 50 
MB
95% within 5.0 seconds
SL-4
Package release: receipt to distribution
95% within 4 Business Hours
SL-5
Help desk: ticket opened to first response
90% within 2 Business Hours
D-3  Measurement
3.1
Availability. The external monitor is the record. Scheduled Minutes are all minutes in the Service 
Month less the planned period of each maintenance event for which LHG gave at least 5 calendar 
days' written notice. Each failed check outside those planned periods counts as 5 minutes of 
downtime. Maintenance that runs past its planned end, and maintenance on shorter notice, counts 
as downtime. A single failed check with a successful check on either side does not count.
3.2
Search and file open. Measured at the server from the Vault activity log, for requests made by 
Named Users during Business Hours. Time on the user's own network is not included. A request 
that times out counts as not meeting the target.
3.3
Package release. Measured in Business Hours from receipt. A package received outside Business 
Hours is treated as received at the next opening. Packages returned to the sender for correction 
are not measured; the corrected package is measured from its own receipt.
3.4
Help desk. Measured in Business Hours from the time the ticket is opened, all priorities.
3.5
Percentages are rounded to one decimal place for reporting, except availability, which is rounded 
to two.
Agreement No. 2024-117-PS, Exhibit D (Amendment No. 2)

--- page 2 of 2 ---
D-4  Service Credits
4.1
For each Service Level missed in a Service Month, the Authority is credited 3% of the monthly 
hosting fee. If the same Service Level is missed in consecutive months, the credit for that level is 
5% in the second and each later month.
4.2
Credits are taken against the next monthly invoice and may not exceed 15% of the monthly 
hosting fee.
D-5  Storage
5.1
The hosting fee includes 14 TB of storage (1 TB = 1,000 GB). When use reaches 85% of the 
storage in place, LHG shall give the Authority written notice. When storage is full, new uploads 
are refused.
5.2
Additional storage is ordered in blocks of 2 TB at $450 per block per month. LHG places a block 
in service within 60 calendar days of the Authority's written order. Billing starts with the month 
the block is placed in service.
D-6  Network Connections
6.1
LHG is responsible for the Vault servers and their connection to the internet. The Authority, the 
Designer and each Contractor provide and maintain the connections at their own offices and site 
trailers.
D-7  Monthly Report
7.1
Within 10 business days after each Service Month, LHG shall issue a report giving the result and 
target for each Service Level, the results for earlier months of the calendar year, the cause of any 
missed level with the corrective action and its date, any credit due, and storage in use with a 
forecast.
7.2
LHG shall provide the supporting figures on request.
Agreement No. 2024-117-PS, Exhibit D (Amendment No. 2)
```

## Watson\_May\_exports.eml

[Open the file](inputs/Watson_May_exports.eml) · email, 1 KB

```
From: Dwight Watson <dwatson@lindleyharrowgate.com>
To: Otis Park <opark@lindleyharrowgate.com>
Date: Mon, 08 Jun 2026 16:58:21 -0400
Subject: May Vault exports

Otis,

May exports are in the folder. All times are Eastern.

monitor_checks_2026-05.csv
  Outside check of the Vault home page every 5 minutes.

vault_activity_2026-05.csv
  Every search and file open in May.
  server_ms = request reaching our servers until the first page of results, or the file, is ready to send.
  total_ms = same start, until the user's browser has all of it. The difference is network time.
  TIMEOUT = gave up at 30 seconds.
  svc_monitor is our own test account.
  Orgs: LDWRA, LHG, TTC (tunnel contractor: Shaft 1 and Shaft 3), BMC (outfall contractor), PWC (designer).

package_queue_2026-05.xlsx
  Packages received in May. Resubmittals have -R1 on the number and their own received time.

helpdesk_tickets_2026-05.csv
  Tickets opened in May.

change_incident_log_2026.xlsx
  April to date, plus what is scheduled.

vault_trend_and_storage.xlsx
  January to April results as we issued them, and month-end storage.

Exhibit D is in there too. Monthly hosting fee is still $38,400, no change since Amendment 2.

I am on a migration all week, so slow to answer.

Dwight

Dwight Watson
Systems Lead, Document Management Services
Lindley Harrowgate Group
```

## change\_incident\_log\_2026.xlsx

[Open the file](inputs/change_incident_log_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Log**

| Ref | Type | Description | Notice sent | Planned start | Planned end | Actual start | Actual end | Requested by | Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| CHG-0588 | Maintenance | Monthly patches, web and index servers | 2026-03-27 | 2026-04-04 20:00 | 2026-04-05 | 2026-04-04 20:00 | 2026-04-04 23:10 | LHG Systems | Complete |   |
| CHG-0591 | Configuration | Added Outfall contract folders and distribution lists |   | 2026-04-08 09:00 | 2026-04-08 12:00 | 2026-04-08 09:00 | 2026-04-08 11:20 | LHG Document Control | Complete | No effect on users |
| INC-0211 | Incident | Viewer service stopped; drawings would not open |   |   |   | 2026-04-16 09:32 | 2026-04-16 10:14 | Help desk | Closed | Service restarted |
| CHG-0597 | Configuration | Daily report form: added weather and shift fields |   | 2026-04-21 17:00 | 2026-04-21 18:00 | 2026-04-21 17:00 | 2026-04-21 17:30 | TTC | Complete | No effect on users |
| CHG-0600 | Maintenance | Database maintenance | 2026-04-17 | 2026-04-25 20:00 | 2026-04-25 23:00 | 2026-04-25 20:00 | 2026-04-25 22:25 | LHG Systems | Complete |   |
| CHG-0604 | Maintenance | Monthly patches; index server software upgrade | 2026-05-01 | 2026-05-09 20:00 | 2026-05-10 | 2026-05-09 20:00 | 2026-05-10 00:33 | LHG Systems | Complete | Index service slow to restart, ran past planned end |
| CHG-0606 | Configuration | Second full-text crawl added, weekdays at 11:00, so packages released in the morning can be found by content the same afternoon. Nightly 01:00 crawl unchanged. | 2026-05-01 | 2026-05-09 20:00 | 2026-05-10 | 2026-05-09 22:15 | 2026-05-09 22:40 | LHG Document Control | Complete | First run Mon 5/11. Each run takes about 2.5 hours |
| INC-0219 | Incident | Vault unavailable. Temporary disk on database server filled up |   |   |   | 2026-05-14 14:08 | 2026-05-14 15:24 | Help desk | Closed | Space cleared, service restarted. See CHG-0609 |
| CHG-0609 | Configuration | Database server temporary disk enlarged from 200 GB to 500 GB, alert set at 70% full | 2026-05-15 | 2026-05-15 18:30 | 2026-05-15 19:30 | 2026-05-15 18:30 | 2026-05-15 18:55 | LHG Systems | Complete | Done live, no outage |
| CHG-0611 | Emergency | Vendor security patch, web servers | 2026-05-20 | 2026-05-20 18:30 | 2026-05-20 19:30 | 2026-05-20 18:30 | 2026-05-20 19:14 | LHG Systems | Complete | Notice emailed 11:15 same day |
| INC-0222 | Incident | Transmittal emails delayed up to 40 minutes |   |   |   | 2026-05-21 08:35 | 2026-05-21 10:50 | Help desk | Closed | Mail relay queue. Vault itself was up |
| CHG-0612 | Maintenance | Database maintenance | 2026-05-15 | 2026-05-23 20:00 | 2026-05-23 23:00 | 2026-05-23 20:00 | 2026-05-23 22:38 | LHG Systems | Complete |   |
| CHG-0614 | Configuration | As-built title block template, new metadata fields |   | 2026-05-27 17:30 | 2026-05-27 18:30 | 2026-05-27 17:30 | 2026-05-27 18:05 | PWC | Complete | No effect on users |
| CHG-0617 | Maintenance | Monthly patches, web and index servers | 2026-05-29 | 2026-06-06 20:00 | 2026-06-07 | 2026-06-06 20:00 | 2026-06-06 23:05 | LHG Systems | Complete |   |
| CHG-0618 | Configuration | Move weekday 11:00 full-text crawl to 18:15. Nightly 01:00 crawl unchanged. | 2026-06-05 | 2026-06-13 20:00 | 2026-06-13 21:00 |   |   | LHG Systems | Approved, scheduled | First run at new time Mon 6/15. 11:00 crawl stays on until then |

## helpdesk\_tickets\_2026-05.csv

[Open the file](inputs/helpdesk_tickets_2026-05.csv) · CSV table, 9 KB

| ticket | opened | user\_id | site | category | priority | subject | first\_response | resolved | agent | note |
|---|---|---|---|---|---|---|---|---|---|---|
| HD-8413 | 2026-05-01 08:12 | U0131 | LDWRA HQ | Login | P3 | Password expired, locked out | 2026-05-01 08:26 | 2026-05-01 08:32 | A. Pierce | Reset |
| HD-8416 | 2026-05-01 10:44 | U0298 | Designer Office | Upload | P3 | Upload stops at 2 GB model file | 2026-05-01 11:49 | 2026-05-01 17:24 | D. James | Sent large-file uploader link |
| HD-8417 | 2026-05-01 15:20 | U0265 | Shaft 3 Site | Account | P3 | New user setup, 2 field engineers | 2026-05-01 16:08 | 2026-05-04 07:20 | D. James | Accounts created |
| HD-8419 | 2026-05-04 07:35 | U0222 | Shaft 1 Site | Login | P3 | Phone app code not arriving | 2026-05-04 07:57 | 2026-05-04 08:35 | A. Pierce | Re-enrolled phone |
| HD-8420 | 2026-05-04 09:50 | U0164 | LHG Program Office | Workflow | P3 | Submittal review stuck on reviewer who left | 2026-05-04 10:30 | 2026-05-04 11:25 | D. James | Reassigned |
| HD-8422 | 2026-05-04 14:05 | U0137 | LDWRA HQ | Permissions | P3 | Cannot see permit correspondence folder | 2026-05-04 15:20 | 2026-05-05 08:05 | A. Pierce | Added to group after Crystal Peters approved |
| HD-8425 | 2026-05-05 08:58 | U0288 | Outfall Site | Viewer | P3 | Markups do not print with drawing | 2026-05-05 09:53 | 2026-05-05 12:28 | A. Pierce | Print setting, sent steps |
| HD-8427 | 2026-05-05 11:30 | U0314 | Designer Office | Upload | P3 | DWG references missing after upload | 2026-05-05 13:10 | 2026-05-06 12:30 | A. Pierce | Xrefs must be bound before upload |
| HD-8429 | 2026-05-05 16:40 | U0258 | Shaft 3 Site | Notifications | P3 | Getting two emails for each transmittal | 2026-05-05 17:40 | 2026-05-06 09:40 | D. James | Was in two distribution groups |
| HD-8430 | 2026-05-06 09:15 | U0135 | LDWRA HQ | Report | P3 | Need list of open RFIs for Shaft 1 | 2026-05-06 09:50 | 2026-05-06 11:05 | D. James | Sent saved search |
| HD-8432 | 2026-05-06 13:25 | U0184 | LHG Program Office | Login | P3 | Locked out | 2026-05-06 13:37 | 2026-05-06 13:40 | A. Pierce | Unlocked |
| HD-8435 | 2026-05-07 07:48 | U0233 | Shaft 1 Site | Viewer | P3 | Drawing opens blank in Firefox | 2026-05-07 08:38 | 2026-05-07 13:18 | D. James | Browser out of date |
| HD-8437 | 2026-05-07 10:42 | U0284 | Outfall Site | Login | P2 | Could not reach Vault for a minute | 2026-05-07 11:02 | 2026-05-07 11:22 | A. Pierce | OK on retry |
| HD-8439 | 2026-05-08 09:05 | U0316 | Designer Office | Permissions | P3 | Revision C showing, should be D | 2026-05-08 09:35 | 2026-05-08 10:30 | D. James | D was still in review, explained |
| HD-8441 | 2026-05-08 14:30 | U0245 | Shaft 3 Site | Account | P3 | Remove leaver from distribution | 2026-05-08 16:20 | 2026-05-08 17:10 | D. James | Done |
| HD-8443 | 2026-05-11 08:20 | U0104 | LDWRA HQ | Login | P3 | Password expired | 2026-05-11 08:38 | 2026-05-11 08:45 | D. James | Reset |
| HD-8444 | 2026-05-11 11:40 | U0155 | LDWRA HQ | Performance | P3 | Search spinning, 6-7 seconds | 2026-05-11 12:25 | 2026-05-11 13:10 | A. Pierce | Fine when tried again at 2 pm. Closed |
| HD-8445 | 2026-05-11 12:25 | U0185 | LHG Program Office | Performance | P3 | Search slow over lunch | 2026-05-11 13:20 | 2026-05-11 14:35 | A. Pierce | No fault found on servers, user will watch it |
| HD-8448 | 2026-05-12 10:15 | U0257 | Shaft 3 Site | Performance | P2 | Drawings take forever to open this morning | 2026-05-12 10:40 | 2026-05-12 13:35 | D. James | Same drawing opens in 3 sec from program office |
| HD-8449 | 2026-05-12 11:50 | U0241 | Shaft 1 Site | Performance | P3 | Search slow | 2026-05-12 13:00 | 2026-05-12 14:30 | D. James | Better by mid afternoon |
| HD-8451 | 2026-05-12 14:10 | U0248 | Shaft 3 Site | Performance | P2 | Still slow opening shop drawings | 2026-05-12 14:40 | 2026-05-12 17:50 | A. Pierce | Speed test from trailer 3.9 Mb/s down. Told site to check their internet |
| HD-8452 | 2026-05-13 08:40 | U0323 | Designer Office | Workflow | P3 | Response went to wrong RFI | 2026-05-13 09:22 | 2026-05-13 11:50 | D. James | Moved, history noted |
| HD-8453 | 2026-05-13 11:25 | U0248 | Shaft 3 Site | Performance | P2 | Search and drawings both crawling | 2026-05-13 12:15 | 2026-05-13 16:05 | A. Pierce | Told user it is the trailer connection. T. Lewis not happy with answer |
| HD-8456 | 2026-05-13 15:00 | U0146 | LDWRA HQ | Report | P3 | Export of April transmittals to Excel | 2026-05-13 16:35 | 2026-05-14 08:20 | D. James | Sent |
| HD-8457 | 2026-05-14 14:12 | U0200 | LHG Program Office | Outage | P1 | Vault down | 2026-05-14 14:16 | 2026-05-14 15:32 | A. Pierce | INC-0219 |
| HD-8459 | 2026-05-14 14:15 | U0154 | LDWRA HQ | Outage | P1 | Cannot open Vault, error page | 2026-05-14 14:21 | 2026-05-14 15:33 | D. James | INC-0219 |
| HD-8460 | 2026-05-14 14:19 | U0315 | Designer Office | Outage | P1 | Vault not loading | 2026-05-14 14:28 | 2026-05-14 15:34 | A. Pierce | INC-0219 |
| HD-8463 | 2026-05-14 14:31 | U0225 | Shaft 1 Site | Outage | P1 | Is Vault down? | 2026-05-14 16:49 | 2026-05-14 16:56 | A. Pierce | INC-0219. Missed in the rush, answered after restart |
| HD-8466 | 2026-05-14 14:40 | U0280 | Outfall Site | Outage | P1 | Upload failed then error page | 2026-05-14 16:51 | 2026-05-14 17:00 | D. James | INC-0219. Same |
| HD-8469 | 2026-05-14 16:05 | U0270 | Shaft 3 Site | Upload | P3 | Did my 1:20 pm package go through? | 2026-05-14 17:35 | 2026-05-15 07:15 | A. Pierce | Yes, in queue |
| HD-8470 | 2026-05-15 09:10 | U0101 | LDWRA HQ | Performance | P3 | Search slow again around noon yesterday | 2026-05-15 09:50 | 2026-05-15 11:40 | D. James | Linked to outage, closed |
| HD-8473 | 2026-05-15 10:20 | U0248 | Shaft 3 Site | Performance | P2 | 40 MB drawing took over a minute | 2026-05-15 10:55 | 2026-05-15 14:20 | A. Pierce | Test from trailer 3.4 Mb/s. Their router shows cellular backup, not the cable line |
| HD-8476 | 2026-05-15 13:55 | U0198 | LHG Program Office | Permissions | P3 | Contractor can see draft cost log | 2026-05-15 14:10 | 2026-05-15 14:45 | A. Pierce | Folder rights corrected |
| HD-8479 | 2026-05-18 08:30 | U0248 | Shaft 3 Site | Performance | P2 | Drawings still slow, any news? | 2026-05-18 08:58 | 2026-05-18 10:00 | D. James | TTC IT says cable line to trailer damaged 5/12, on cellular backup. Their carrier has the repair, no date |
| HD-8481 | 2026-05-18 11:35 | U0317 | Designer Office | Performance | P3 | Full text search timing out on spec sections | 2026-05-18 12:35 | 2026-05-18 14:25 | A. Pierce | Not a time-out, took 11 sec. Fine at 3 pm |
| HD-8483 | 2026-05-18 15:25 | U0103 | LDWRA HQ | Login | P3 | New phone, need code reset | 2026-05-18 15:45 | 2026-05-18 16:00 | A. Pierce | Done |
| HD-8485 | 2026-05-19 09:40 | U0297 | Outfall Site | Upload | P3 | Transmittal number already used | 2026-05-19 10:32 | 2026-05-19 12:00 | D. James | Next number issued |
| HD-8487 | 2026-05-19 12:10 | U0144 | LDWRA HQ | Performance | P3 | Search slow at lunchtime every day | 2026-05-19 13:30 | 2026-05-19 16:30 | A. Pierce | Passed to D. Watson |
| HD-8489 | 2026-05-19 16:45 | U0231 | Shaft 1 Site | Viewer | P3 | Cannot rotate scanned sheet | 2026-05-20 08:10 | 2026-05-20 10:55 | D. James | Sent steps |
| HD-8490 | 2026-05-20 08:15 | U0273 | Shaft 3 Site | Account | P3 | 3 new TTC users for Shaft 3 | 2026-05-20 09:00 | 2026-05-20 11:05 | D. James | Accounts created |
| HD-8491 | 2026-05-20 11:55 | U0213 | LHG Program Office | Performance | P3 | Search slow | 2026-05-20 12:30 | 2026-05-20 12:55 | D. James | Known, with D. Watson |
| HD-8494 | 2026-05-20 18:50 | U0345 | Remote/VPN | Outage | P2 | Site unavailable | 2026-05-21 07:15 | 2026-05-21 07:30 | A. Pierce | Security patch CHG-0611, back 7:14 pm |
| HD-8497 | 2026-05-21 09:30 | U0134 | LDWRA HQ | Notifications | P3 | Transmittal emails arriving late | 2026-05-21 09:55 | 2026-05-21 11:30 | D. James | INC-0222 |
| HD-8500 | 2026-05-21 10:05 | U0321 | Designer Office | Notifications | P3 | No email for PKG released at 8:50 | 2026-05-21 10:35 | 2026-05-21 11:40 | D. James | INC-0222 |
| HD-8503 | 2026-05-21 12:30 | U0231 | Shaft 1 Site | Performance | P3 | Search taking 5+ sec | 2026-05-21 13:28 | 2026-05-21 13:45 | D. James | Known, with D. Watson |
| HD-8506 | 2026-05-22 08:05 | U0117 | LDWRA HQ | Report | P3 | Count of drawings by revision for audit | 2026-05-22 09:11 | 2026-05-22 15:05 | A. Pierce | Sent |
| HD-8507 | 2026-05-22 13:15 | U0248 | Shaft 3 Site | Performance | P2 | Model will not finish loading | 2026-05-22 13:55 | 2026-05-22 15:55 | D. James | 210 MB over cellular link. Copied model to USB drive for pickup |
| HD-8508 | 2026-05-26 07:20 | U0223 | Shaft 1 Site | Login | P3 | Locked out after long weekend | 2026-05-26 07:36 | 2026-05-26 07:40 | D. James | Reset |
| HD-8509 | 2026-05-26 07:32 | U0204 | LHG Program Office | Login | P3 | Locked out | 2026-05-26 07:50 | 2026-05-26 07:54 | A. Pierce | Reset |
| HD-8512 | 2026-05-26 07:55 | U0296 | Outfall Site | Login | P3 | Password expired | 2026-05-26 08:26 | 2026-05-26 08:31 | A. Pierce | Reset |
| HD-8514 | 2026-05-26 11:45 | U0132 | LDWRA HQ | Performance | P3 | Search slow again | 2026-05-26 12:29 | 2026-05-26 12:40 | D. James | Known, with D. Watson |
| HD-8516 | 2026-05-26 14:50 | U0303 | Designer Office | Workflow | P3 | Add second reviewer to submittal 03-118 | 2026-05-26 16:00 | 2026-05-26 16:55 | A. Pierce | Added |
| HD-8519 | 2026-05-27 09:25 | U0249 | Shaft 3 Site | Viewer | P3 | Compare tool shows every line changed | 2026-05-27 10:53 | 2026-05-27 15:15 | A. Pierce | Two sheets plotted at different scale |
| HD-8521 | 2026-05-27 13:00 | U0170 | LHG Program Office | Permissions | P3 | Need edit rights to as-built folder | 2026-05-27 13:42 | 2026-05-27 16:20 | D. James | Approved and added |
| HD-8522 | 2026-05-28 10:35 | U0252 | Shaft 3 Site | Performance | P2 | Any date for faster connection? | 2026-05-28 11:11 | 2026-05-28 12:15 | A. Pierce | Site link is TTC side. No date from carrier yet |
| HD-8523 | 2026-05-28 12:20 | U0308 | Designer Office | Performance | P3 | Search slow at noon | 2026-05-28 12:58 | 2026-05-28 13:10 | A. Pierce | Known, with D. Watson |
| HD-8524 | 2026-05-28 15:35 | U0101 | LDWRA HQ | Account | P3 | Contract intern account, summer | 2026-05-28 17:40 | 2026-05-29 08:05 | A. Pierce | Created |
| HD-8527 | 2026-05-29 08:45 | U0281 | Outfall Site | Upload | P3 | Photo zip rejected | 2026-05-29 09:32 | 2026-05-29 11:15 | A. Pierce | File name over 120 characters |
| HD-8528 | 2026-05-29 14:20 | U0172 | LHG Program Office | Report | P3 | Month end package count | 2026-05-29 14:53 | 2026-05-29 15:50 | D. James | Sent |

## monitor\_checks\_2026-05.csv

[Open the file](inputs/monitor_checks_2026-05.csv) · CSV table, 331 KB

| check\_time | probe | status | http\_code | response\_ms |
|---|---|---|---|---|
| 2026-05-01 00:00 | PHL-EXT-1 | UP | 200 | 242 |
| 2026-05-01 00:05 | PHL-EXT-1 | UP | 200 | 337 |
| 2026-05-01 00:10 | PHL-EXT-1 | UP | 200 | 414 |
| 2026-05-01 00:15 | PHL-EXT-1 | UP | 200 | 320 |
| 2026-05-01 00:20 | PHL-EXT-1 | UP | 200 | 234 |
| 2026-05-01 00:25 | PHL-EXT-1 | UP | 200 | 310 |
| 2026-05-01 00:30 | PHL-EXT-1 | UP | 200 | 280 |
| 2026-05-01 00:35 | PHL-EXT-1 | UP | 200 | 375 |
| 2026-05-01 00:40 | PHL-EXT-1 | UP | 200 | 288 |
| 2026-05-01 00:45 | PHL-EXT-1 | UP | 200 | 282 |
| 2026-05-01 00:50 | PHL-EXT-1 | UP | 200 | 276 |
| 2026-05-01 00:55 | PHL-EXT-1 | UP | 200 | 244 |
| 2026-05-01 01:00 | PHL-EXT-1 | UP | 200 | 361 |
| 2026-05-01 01:05 | PHL-EXT-1 | UP | 200 | 378 |
| 2026-05-01 01:10 | PHL-EXT-1 | UP | 200 | 271 |
| 2026-05-01 01:15 | PHL-EXT-1 | UP | 200 | 473 |
| 2026-05-01 01:20 | PHL-EXT-1 | UP | 200 | 473 |
| 2026-05-01 01:25 | PHL-EXT-1 | UP | 200 | 395 |
| 2026-05-01 01:30 | PHL-EXT-1 | UP | 200 | 376 |
| 2026-05-01 01:35 | PHL-EXT-1 | UP | 200 | 418 |
| 2026-05-01 01:40 | PHL-EXT-1 | UP | 200 | 378 |
| 2026-05-01 01:45 | PHL-EXT-1 | UP | 200 | 226 |
| 2026-05-01 01:50 | PHL-EXT-1 | UP | 200 | 296 |
| 2026-05-01 01:55 | PHL-EXT-1 | UP | 200 | 273 |
| 2026-05-01 02:00 | PHL-EXT-1 | UP | 200 | 313 |
| 2026-05-01 02:05 | PHL-EXT-1 | UP | 200 | 393 |
| 2026-05-01 02:10 | PHL-EXT-1 | UP | 200 | 381 |
| 2026-05-01 02:15 | PHL-EXT-1 | UP | 200 | 451 |
| 2026-05-01 02:20 | PHL-EXT-1 | UP | 200 | 371 |
| 2026-05-01 02:25 | PHL-EXT-1 | UP | 200 | 338 |
| 2026-05-01 02:30 | PHL-EXT-1 | UP | 200 | 292 |
| 2026-05-01 02:35 | PHL-EXT-1 | UP | 200 | 287 |
| 2026-05-01 02:40 | PHL-EXT-1 | UP | 200 | 264 |
| 2026-05-01 02:45 | PHL-EXT-1 | UP | 200 | 331 |
| 2026-05-01 02:50 | PHL-EXT-1 | UP | 200 | 330 |
| 2026-05-01 02:55 | PHL-EXT-1 | UP | 200 | 401 |
| 2026-05-01 03:00 | PHL-EXT-1 | UP | 200 | 336 |
| 2026-05-01 03:05 | PHL-EXT-1 | UP | 200 | 222 |
| 2026-05-01 03:10 | PHL-EXT-1 | UP | 200 | 278 |
| 2026-05-01 03:15 | PHL-EXT-1 | UP | 200 | 324 |
| 2026-05-01 03:20 | PHL-EXT-1 | UP | 200 | 301 |
| 2026-05-01 03:25 | PHL-EXT-1 | UP | 200 | 317 |
| 2026-05-01 03:30 | PHL-EXT-1 | UP | 200 | 306 |
| 2026-05-01 03:35 | PHL-EXT-1 | UP | 200 | 290 |
| 2026-05-01 03:40 | PHL-EXT-1 | UP | 200 | 337 |
| 2026-05-01 03:45 | PHL-EXT-1 | UP | 200 | 394 |
| 2026-05-01 03:50 | PHL-EXT-1 | UP | 200 | 373 |
| 2026-05-01 03:55 | PHL-EXT-1 | UP | 200 | 364 |
| 2026-05-01 04:00 | PHL-EXT-1 | UP | 200 | 450 |
| 2026-05-01 04:05 | PHL-EXT-1 | UP | 200 | 274 |
| 2026-05-01 04:10 | PHL-EXT-1 | UP | 200 | 362 |
| 2026-05-01 04:15 | PHL-EXT-1 | UP | 200 | 360 |
| 2026-05-01 04:20 | PHL-EXT-1 | UP | 200 | 426 |
| 2026-05-01 04:25 | PHL-EXT-1 | UP | 200 | 386 |
| 2026-05-01 04:30 | PHL-EXT-1 | UP | 200 | 225 |
| 2026-05-01 04:35 | PHL-EXT-1 | UP | 200 | 370 |
| 2026-05-01 04:40 | PHL-EXT-1 | UP | 200 | 350 |
| 2026-05-01 04:45 | PHL-EXT-1 | UP | 200 | 252 |
| 2026-05-01 04:50 | PHL-EXT-1 | UP | 200 | 395 |

… (8,869 more rows in the original file)

## package\_queue\_2026-05.xlsx

[Open the file](inputs/package_queue_2026-05.xlsx) · Excel workbook, 24 KB

**Sheet: May 2026 packages**

| Package | Sender | Type | Docs | Received | Outcome | Released / returned | Handled by | Note |
|---|---|---|---|---|---|---|---|---|
| PKG-02872 | TTC - Tacony Tunnel Constructors JV | Submittal | 4 | 2026-05-01 07:16 | Released | 2026-05-01 08:33 | A. Pierce |   |
| PKG-02873 | LHG - Construction Management | Photo set | 19 | 2026-05-01 07:41 | Released | 2026-05-01 09:14 | D. James |   |
| PKG-02874 | PWC - Pennypack Water Consultants | RFI response | 4 | 2026-05-01 08:29 | Released | 2026-05-01 09:23 | A. Pierce |   |
| PKG-02875 | PWC - Pennypack Water Consultants | RFI response | 5 | 2026-05-01 09:33 | Released | 2026-05-01 10:12 | D. James |   |
| PKG-02876 | BMC - Bridesburg Marine Contracting | Shop drawing | 34 | 2026-05-01 10:00 | Released | 2026-05-01 11:43 | D. James |   |
| PKG-02877 | LHG - Construction Management | Inspection report | 1 | 2026-05-01 10:49 | Released | 2026-05-01 11:50 | D. James |   |
| PKG-02878 | TTC - Tacony Tunnel Constructors JV | Shop drawing | 17 | 2026-05-01 10:57 | Released | 2026-05-01 13:28 | D. James |   |
| PKG-02879 | TTC - Tacony Tunnel Constructors JV | Daily report | 3 | 2026-05-01 11:34 | Released | 2026-05-01 12:15 | A. Pierce |   |
| PKG-02880 | LDWRA - Engineering | Review comments | 2 | 2026-05-01 11:49 | Released | 2026-05-01 13:20 | D. James |   |
| PKG-02881 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-01 13:02 | Released | 2026-05-01 14:19 | D. James |   |
| PKG-02882 | PWC - Pennypack Water Consultants | Submittal review | 5 | 2026-05-01 13:27 | Released | 2026-05-01 14:35 | D. James |   |
| PKG-02883 | LDWRA - Engineering | Review comments | 6 | 2026-05-01 13:43 | Released | 2026-05-01 15:05 | D. James |   |
| PKG-02884 | PWC - Pennypack Water Consultants | Drawing issue | 77 | 2026-05-01 14:55 | Released | 2026-05-01 17:47 | A. Pierce |   |
| PKG-02885 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-01 14:57 | Released | 2026-05-01 16:59 | D. James |   |
| PKG-02886 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-01 15:10 | Released | 2026-05-01 16:49 | D. James |   |
| PKG-02887 | LDWRA - Engineering | Review comments | 2 | 2026-05-01 16:42 | Released | 2026-05-04 07:07 | A. Pierce |   |
| PKG-02888 | LDWRA - Engineering | Review comments | 2 | 2026-05-01 17:39 | Released | 2026-05-04 07:35 | D. James |   |
| PKG-02889 | TTC - Tacony Tunnel Constructors JV | Shop drawing | 36 | 2026-05-02 14:21 | Released | 2026-05-04 08:44 | D. James |   |
| PKG-02890 | PWC - Pennypack Water Consultants | Submittal review | 8 | 2026-05-02 20:51 | Released | 2026-05-04 07:56 | D. James |   |
| PKG-02891 | LHG - Construction Management | Inspection report | 1 | 2026-05-03 11:09 | Released | 2026-05-04 09:03 | D. James |   |
| PKG-02892 | BMC - Bridesburg Marine Contracting | Daily report | 2 | 2026-05-03 16:59 | Released | 2026-05-04 08:08 | A. Pierce |   |
| PKG-02893 | LHG - Construction Management | Photo set | 35 | 2026-05-04 07:38 | Released | 2026-05-04 09:26 | D. James |   |
| PKG-02894 | TTC - Tacony Tunnel Constructors JV | Daily report | 3 | 2026-05-04 07:52 | Released | 2026-05-04 09:01 | D. James |   |
| PKG-02895 | PWC - Pennypack Water Consultants | RFI response | 2 | 2026-05-04 07:53 | Released | 2026-05-04 08:58 | A. Pierce |   |
| PKG-02896 | PWC - Pennypack Water Consultants | Drawing issue | 35 | 2026-05-04 08:21 | Released | 2026-05-04 09:43 | A. Pierce |   |
| PKG-02897 | PWC - Pennypack Water Consultants | Drawing issue | 28 | 2026-05-04 08:37 | Returned | 2026-05-04 09:40 | D. James | Drawing revision on sheet does not match title block |
| PKG-02898 | LHG - Construction Management | Inspection report | 1 | 2026-05-04 08:47 | Released | 2026-05-04 11:38 | A. Pierce |   |
| PKG-02899 | TTC - Tacony Tunnel Constructors JV | RFI | 3 | 2026-05-04 09:46 | Released | 2026-05-04 11:03 | A. Pierce |   |
| PKG-02900 | TTC - Tacony Tunnel Constructors JV | Shop drawing | 8 | 2026-05-04 10:09 | Released | 2026-05-04 11:55 | D. James |   |
| PKG-02901 | TTC - Tacony Tunnel Constructors JV | Submittal | 33 | 2026-05-04 10:59 | Released | 2026-05-04 12:46 | A. Pierce |   |
| PKG-02902 | TTC - Tacony Tunnel Constructors JV | RFI | 4 | 2026-05-04 11:18 | Released | 2026-05-04 14:22 | A. Pierce |   |
| PKG-02903 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-04 11:22 | Released | 2026-05-04 12:04 | A. Pierce |   |
| PKG-02904 | LHG - Construction Management | Photo set | 17 | 2026-05-04 11:25 | Released | 2026-05-04 11:47 | D. James |   |
| PKG-02905 | TTC - Tacony Tunnel Constructors JV | RFI | 1 | 2026-05-04 11:47 | Released | 2026-05-04 15:35 | D. James |   |
| PKG-02906 | LHG - Construction Management | Inspection report | 3 | 2026-05-04 12:53 | Released | 2026-05-04 15:48 | D. James |   |
| PKG-02907 | TTC - Tacony Tunnel Constructors JV | RFI | 1 | 2026-05-04 13:08 | Released | 2026-05-04 15:32 | D. James |   |
| PKG-02908 | BMC - Bridesburg Marine Contracting | Daily report | 1 | 2026-05-04 13:23 | Returned | 2026-05-04 15:13 | D. James | File will not open |
| PKG-02909 | LHG - Construction Management | Inspection report | 3 | 2026-05-04 14:18 | Released | 2026-05-04 16:45 | A. Pierce |   |
| PKG-02910 | LHG - Construction Management | Photo set | 72 | 2026-05-04 14:40 | Released | 2026-05-04 15:35 | A. Pierce |   |
| PKG-02911 | BMC - Bridesburg Marine Contracting | Daily report | 1 | 2026-05-04 15:06 | Released | 2026-05-05 07:32 | D. James |   |
| PKG-02912 | LHG - Construction Management | Submittal review | 4 | 2026-05-04 15:34 | Released | 2026-05-04 16:10 | A. Pierce |   |
| PKG-02913 | LHG - Construction Management | Inspection report | 1 | 2026-05-05 09:03 | Returned | 2026-05-05 10:05 | A. Pierce | Transmittal sheet missing |
| PKG-02914 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-05 09:05 | Released | 2026-05-05 14:20 | A. Pierce | Scans not searchable, sent through OCR again |
| PKG-02915 | TTC - Tacony Tunnel Constructors JV | As-built markup | 52 | 2026-05-05 09:31 | Released | 2026-05-05 10:23 | A. Pierce |   |
| PKG-02908-R1 | BMC - Bridesburg Marine Contracting | Daily report | 1 | 2026-05-05 09:36 | Released | 2026-05-05 10:53 | D. James | Resubmitted |
| PKG-02916 | LHG - Construction Management | Inspection report | 1 | 2026-05-05 10:05 | Released | 2026-05-05 12:58 | D. James |   |
| PKG-02917 | TTC - Tacony Tunnel Constructors JV | Daily report | 1 | 2026-05-05 10:30 | Released | 2026-05-05 11:57 | D. James |   |
| PKG-02918 | BMC - Bridesburg Marine Contracting | RFI | 3 | 2026-05-05 12:03 | Released | 2026-05-05 13:11 | D. James |   |
| PKG-02897-R1 | PWC - Pennypack Water Consultants | Drawing issue | 28 | 2026-05-05 12:16 | Released | 2026-05-05 12:46 | D. James | Resubmitted |
| PKG-02919 | PWC - Pennypack Water Consultants | RFI response | 1 | 2026-05-05 12:39 | Released | 2026-05-05 13:47 | D. James |   |
| PKG-02920 | TTC - Tacony Tunnel Constructors JV | RFI | 2 | 2026-05-05 13:09 | Released | 2026-05-05 13:42 | D. James |   |
| PKG-02921 | PWC - Pennypack Water Consultants | RFI response | 3 | 2026-05-05 13:13 | Released | 2026-05-05 15:04 | A. Pierce |   |
| PKG-02922 | TTC - Tacony Tunnel Constructors JV | Shop drawing | 12 | 2026-05-05 13:22 | Released | 2026-05-05 14:40 | A. Pierce |   |
| PKG-02923 | PWC - Pennypack Water Consultants | Submittal review | 12 | 2026-05-05 13:27 | Returned | 2026-05-05 14:47 | A. Pierce | Spec section left blank |
| PKG-02924 | LHG - Construction Management | Photo set | 29 | 2026-05-05 15:13 | Released | 2026-05-06 07:30 | A. Pierce |   |
| PKG-02925 | BMC - Bridesburg Marine Contracting | Shop drawing | 64 | 2026-05-05 16:00 | Released | 2026-05-06 11:31 | A. Pierce | Large set, sheets indexed by hand |
| PKG-02926 | TTC - Tacony Tunnel Constructors JV | Submittal | 16 | 2026-05-05 17:11 | Released | 2026-05-06 08:11 | D. James |   |
| PKG-02927 | PWC - Pennypack Water Consultants | Drawing issue | 64 | 2026-05-06 07:51 | Released | 2026-05-06 08:35 | D. James |   |
| PKG-02928 | TTC - Tacony Tunnel Constructors JV | Submittal | 16 | 2026-05-06 08:04 | Released | 2026-05-06 08:39 | A. Pierce |   |

… (340 more rows in the original file)

## vault\_activity\_2026-05.csv

[Open the file](inputs/vault_activity_2026-05.csv) · CSV table, 989 KB

| timestamp | user\_id | org | site | action | doc\_no | file\_ext | size\_mb | server\_ms | total\_ms | result |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-01 00:02:43 | svc\_monitor | LHG | Server | SEARCH |   |   |   | 587 | 590 | OK |
| 2026-05-01 02:02:48 | svc\_monitor | LHG | Server | SEARCH |   |   |   | 485 | 488 | OK |
| 2026-05-01 04:02:10 | svc\_monitor | LHG | Server | SEARCH |   |   |   | 863 | 866 | OK |
| 2026-05-01 06:02:48 | svc\_monitor | LHG | Server | SEARCH |   |   |   | 570 | 573 | OK |
| 2026-05-01 06:22:33 | U0300 | PWC | Designer Office | SEARCH |   |   |   | 508 | 751 | OK |
| 2026-05-01 06:23:27 | U0159 | LHG | LHG Program Office | SEARCH |   |   |   | 1002 | 1221 | OK |
| 2026-05-01 06:28:53 | U0304 | PWC | Designer Office | OPEN | FCT-TN-DWG-01390 | pdf | 5.7 | 785 | 1631 | OK |
| 2026-05-01 07:04:39 | U0313 | PWC | Designer Office | OPEN | FCT-S1-DWG-08591 | dwg | 15.52 | 1071 | 3761 | OK |
| 2026-05-01 07:06:59 | U0126 | LDWRA | LDWRA HQ | OPEN | FCT-S3-RFI-07072 | pdf | 0.7 | 1471 | 1725 | OK |
| 2026-05-01 07:07:01 | U0310 | PWC | Designer Office | SEARCH |   |   |   | 1117 | 1321 | OK |
| 2026-05-01 07:07:57 | U0330 | LHG | Remote/VPN | OPEN | FCT-OF-DWG-02002 | pdf | 10.83 | 3165 | 6494 | OK |
| 2026-05-01 07:09:16 | U0247 | TTC | Shaft 3 Site | SEARCH |   |   |   | 1418 | 1567 | OK |
| 2026-05-01 07:09:31 | U0156 | LHG | LHG Program Office | OPEN | FCT-GN-SUB-07633 | pdf | 9.19 | 1483 | 2506 | OK |
| 2026-05-01 07:14:22 | U0286 | BMC | Outfall Site | OPEN | FCT-TN-SUB-09339 | pdf | 6.66 | 3226 | 5505 | OK |
| 2026-05-01 07:14:49 | U0301 | PWC | Designer Office | OPEN | FCT-S1-DPR-09671 | docx | 1.11 | 885 | 1082 | OK |
| 2026-05-01 07:21:23 | U0170 | LHG | LHG Program Office | OPEN | FCT-S3-DWG-03298 | pdf | 11.25 | 1786 | 3457 | OK |
| 2026-05-01 07:21:29 | U0299 | PWC | Designer Office | SEARCH |   |   |   | 720 | 978 | OK |
| 2026-05-01 07:23:55 | U0113 | LDWRA | LDWRA HQ | SEARCH |   |   |   | 700 | 938 | OK |
| 2026-05-01 07:24:22 | U0166 | LHG | LHG Program Office | OPEN | FCT-OF-DWG-06026 | pdf | 4.95 | 1474 | 2049 | OK |
| 2026-05-01 07:27:28 | U0244 | TTC | Shaft 3 Site | SEARCH |   |   |   | 1380 | 1566 | OK |
| 2026-05-01 07:27:40 | U0312 | PWC | Designer Office | SEARCH |   |   |   | 739 | 1020 | OK |
| 2026-05-01 07:33:14 | U0272 | TTC | Shaft 3 Site | OPEN | FCT-TN-MOD-00136 | nwd | 162.76 | 10420 | 30399 | OK |
| 2026-05-01 07:35:50 | U0278 | BMC | Outfall Site | SEARCH |   |   |   | 2183 | 2509 | OK |
| 2026-05-01 07:43:32 | U0245 | TTC | Shaft 3 Site | OPEN | FCT-S3-DWG-04866 | pdf | 14.36 | 5656 | 8272 | OK |
| 2026-05-01 07:47:18 | U0201 | LHG | LHG Program Office | OPEN | FCT-OF-CAL-06841 | xlsx | 3.96 | 1629 | 2384 | OK |
| 2026-05-01 07:48:38 | U0305 | PWC | Designer Office | OPEN | FCT-GN-DWG-08929 | pdf | 16.37 | 1657 | 4949 | OK |
| 2026-05-01 07:50:33 | U0109 | LDWRA | LDWRA HQ | SEARCH |   |   |   | 704 | 881 | OK |
| 2026-05-01 07:57:08 | U0186 | LHG | LHG Program Office | SEARCH |   |   |   | 866 | 1111 | OK |
| 2026-05-01 07:57:20 | U0304 | PWC | Designer Office | OPEN | FCT-OF-DWG-02915 | pdf | 7.22 | 678 | 1763 | OK |
| 2026-05-01 08:00:11 | U0203 | LHG | LHG Program Office | SEARCH |   |   |   | 2934 | 3177 | OK |
| 2026-05-01 08:02:30 | svc\_monitor | LHG | Server | SEARCH |   |   |   | 504 | 507 | OK |
| 2026-05-01 08:04:40 | U0255 | TTC | Shaft 3 Site | SEARCH |   |   |   | 916 | 1107 | OK |
| 2026-05-01 08:08:53 | U0285 | BMC | Outfall Site | SEARCH |   |   |   | 1154 | 1354 | OK |
| 2026-05-01 08:12:42 | U0175 | LHG | LHG Program Office | SEARCH |   |   |   | 751 | 919 | OK |
| 2026-05-01 08:14:40 | U0257 | TTC | Shaft 3 Site | OPEN | FCT-TN-SPC-01299 | docx | 2.75 | 381 | 1195 | OK |
| 2026-05-01 08:16:03 | U0129 | LDWRA | LDWRA HQ | OPEN | FCT-S1-RFI-00305 | pdf | 1.22 | 2528 | 2769 | OK |
| 2026-05-01 08:17:02 | U0189 | LHG | LHG Program Office | OPEN | FCT-S1-RFI-02328 | pdf | 5.43 | 1882 | 2512 | OK |
| 2026-05-01 08:18:04 | U0322 | PWC | Designer Office | OPEN | FCT-OF-SUB-06415 | pdf | 5.71 | 3373 | 4115 | OK |
| 2026-05-01 08:18:39 | U0159 | LHG | LHG Program Office | SEARCH |   |   |   | 854 | 1061 | OK |
| 2026-05-01 08:19:17 | U0250 | TTC | Shaft 3 Site | OPEN | FCT-S1-DWG-06781 | pdf | 20.82 | 3058 | 5617 | OK |
| 2026-05-01 08:22:36 | U0345 | PWC | Remote/VPN | SEARCH |   |   |   | 541 | 763 | OK |
| 2026-05-01 08:23:52 | U0180 | LHG | LHG Program Office | OPEN | FCT-TN-CAL-06974 | pdf | 1.42 | 982 | 1313 | OK |
| 2026-05-01 08:26:07 | U0270 | TTC | Shaft 3 Site | OPEN | FCT-OF-DWG-08920 | pdf | 5.89 | 2570 | 4190 | OK |
| 2026-05-01 08:26:23 | U0112 | LDWRA | LDWRA HQ | OPEN | FCT-S1-CAL-05696 | pdf | 2.49 | 863 | 1464 | OK |
| 2026-05-01 08:28:48 | U0299 | PWC | Designer Office | OPEN | FCT-S3-DWG-08862 | pdf | 45.0 | 3000 | 6898 | OK |
| 2026-05-01 08:28:52 | U0306 | PWC | Designer Office | OPEN | FCT-TN-DPR-09193 | docx | 1.02 | 1431 | 1786 | OK |
| 2026-05-01 08:29:04 | U0331 | LDWRA | Remote/VPN | SEARCH |   |   |   | 720 | 1030 | OK |
| 2026-05-01 08:29:55 | U0106 | LDWRA | LDWRA HQ | OPEN | FCT-S3-SUB-00772 | pdf | 32.03 | 3520 | 6474 | OK |
| 2026-05-01 08:32:02 | U0101 | LDWRA | LDWRA HQ | SEARCH |   |   |   | 616 | 807 | OK |
| 2026-05-01 08:32:03 | U0268 | TTC | Shaft 3 Site | OPEN | FCT-S3-DPR-06860 | docx | 2.54 | 3367 | 3997 | OK |
| 2026-05-01 08:33:14 | U0287 | BMC | Outfall Site | SEARCH |   |   |   | 424 | 563 | OK |
| 2026-05-01 08:33:32 | U0257 | TTC | Shaft 3 Site | OPEN | FCT-S1-SPC-08072 | docx | 1.58 | 1194 | 1658 | OK |
| 2026-05-01 08:33:49 | U0187 | LHG | LHG Program Office | OPEN | FCT-OF-SUB-06455 | pdf | 3.78 | 1545 | 2059 | OK |
| 2026-05-01 08:34:37 | U0181 | LHG | LHG Program Office | SEARCH |   |   |   | 360 | 584 | OK |
| 2026-05-01 08:34:50 | U0277 | TTC | Shaft 3 Site | OPEN | FCT-GN-DWG-06407 | dwg | 2.21 | 726 | 1668 | OK |
| 2026-05-01 08:35:01 | U0278 | BMC | Outfall Site | SEARCH |   |   |   | 593 | 841 | OK |
| 2026-05-01 08:36:58 | U0231 | TTC | Shaft 1 Site | SEARCH |   |   |   | 554 | 709 | OK |
| 2026-05-01 08:37:36 | U0362 | LHG | Remote/VPN | SEARCH |   |   |   | 1169 | 1480 | OK |
| 2026-05-01 08:38:37 | U0275 | TTC | Shaft 3 Site | SEARCH |   |   |   | 840 | 1103 | OK |

… (13,126 more rows in the original file)

## vault\_trend\_and\_storage.xlsx

[Open the file](inputs/vault_trend_and_storage.xlsx) · Excel workbook, 9 KB

**Sheet: Service levels as reported**

| Month | Level | Measure | Target | Met | Measured | Result | Report issued |
|---|---|---|---|---|---|---|---|
| Jan 2026 | SL-1 | Availability (minutes) | 0.995 | 44180 | 44220 | 0.9991 | 2026-02-11 |
| Jan 2026 | SL-2 | Search time | 0.9 | 5603 | 5904 | 0.949 | 2026-02-11 |
| Jan 2026 | SL-3 | File open time | 0.95 | 5188 | 5299 | 0.9791 | 2026-02-11 |
| Jan 2026 | SL-4 | Package release | 0.95 | 322 | 330 | 0.9758 | 2026-02-11 |
| Jan 2026 | SL-5 | Help desk first response | 0.9 | 44 | 46 | 0.9565 | 2026-02-11 |
| Feb 2026 | SL-1 | Availability (minutes) | 0.995 | 39850 | 39900 | 0.9987 | 2026-03-11 |
| Feb 2026 | SL-2 | Search time | 0.9 | 5561 | 5879 | 0.9459 | 2026-03-11 |
| Feb 2026 | SL-3 | File open time | 0.95 | 5102 | 5227 | 0.9761 | 2026-03-11 |
| Feb 2026 | SL-4 | Package release | 0.95 | 309 | 315 | 0.981 | 2026-03-11 |
| Feb 2026 | SL-5 | Help desk first response | 0.9 | 49 | 52 | 0.9423 | 2026-03-11 |
| Mar 2026 | SL-1 | Availability (minutes) | 0.995 | 44095 | 44220 | 0.9972 | 2026-04-10 |
| Mar 2026 | SL-2 | Search time | 0.9 | 6120 | 6497 | 0.942 | 2026-04-10 |
| Mar 2026 | SL-3 | File open time | 0.95 | 5689 | 5841 | 0.974 | 2026-04-10 |
| Mar 2026 | SL-4 | Package release | 0.95 | 356 | 367 | 0.97 | 2026-04-10 |
| Mar 2026 | SL-5 | Help desk first response | 0.9 | 49 | 51 | 0.9608 | 2026-04-10 |
| Apr 2026 | SL-1 | Availability (minutes) | 0.995 | 42735 | 42780 | 0.9989 | 2026-05-12 |
| Apr 2026 | SL-2 | Search time | 0.9 | 6034 | 6419 | 0.94 | 2026-05-12 |
| Apr 2026 | SL-3 | File open time | 0.95 | 5643 | 5806 | 0.9719 | 2026-05-12 |
| Apr 2026 | SL-4 | Package release | 0.95 | 362 | 372 | 0.9731 | 2026-05-12 |
| Apr 2026 | SL-5 | Help desk first response | 0.9 | 46 | 49 | 0.9388 | 2026-05-12 |

**Sheet: Storage month end**

| Month end | Drawings and models (GB) | Documents and scans (GB) | Site photos and video (GB) | Other (GB) | Total (GB) |
|---|---|---|---|---|---|
| 2025-10-31 | 3310 | 2745 | 1860 | 205 | 8120 |
| 2025-11-30 | 3372 | 2793 | 2022 | 208 | 8395 |
| 2025-12-31 | 3415 | 2829 | 2155 | 211 | 8610 |
| 2026-01-31 | 3489 | 2884 | 2372 | 215 | 8960 |
| 2026-02-28 | 3566 | 2947 | 2638 | 219 | 9370 |
| 2026-03-31 | 3658 | 3021 | 3002 | 224 | 9905 |
| 2026-04-30 | 3749 | 3098 | 3404 | 229 | 10480 |
| 2026-05-31 | 3846 | 3174 | 3831 | 234 | 11085 |
