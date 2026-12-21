# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Change\_calendar\_Feb-Mar\_2026.xlsx

[Open the file](inputs/Change_calendar_Feb-Mar_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Feb 2026**

| Change | Title | Service | Category | Client notice sent | Window start | Window end | Actual start | Actual end | Status | Owner | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG-2604 | Monthly workstation patches, office | Office PCs | Standard | n/a - no client service |   |   | 2026-02-03 18:30 | 2026-02-03 20:10 | Completed | R. Jenkins |   |
| CHG-2605 | Spring SKU attribute fields added to item master | WMS | Normal | No downtime | 2026-02-04 21:30 | 2026-02-04 22:30 | 2026-02-04 21:34 | 2026-02-04 22:02 | Completed | D. Lucas |   |
| CHG-2607 | Order Gateway operating system upgrade and TLS settings | Order Gateway | Normal | 2026-01-29 | 2026-02-08 01:00 | 2026-02-08 04:00 | 2026-02-08 01:06 | 2026-02-08 04:38 | Completed - overran | R. Jenkins | Trading partner certificates had to be re-imported by hand. Back up 04:38. |
| CHG-2609 | Map carrier codes for new retail routing guide | Order Gateway | Standard | No downtime | 2026-02-10 18:00 | 2026-02-10 19:00 | 2026-02-10 18:05 | 2026-02-10 18:31 | Completed | G. Stephens |   |
| CHG-2611 | Client Portal release 4.8 (saved reports, date filters) | Client Portal | Normal | 2026-02-09 | 2026-02-11 20:00 | 2026-02-11 21:00 | 2026-02-11 20:05 | 2026-02-11 20:41 | Completed | D. Lucas | Moved up two weeks at the request of PHH planning |
| CHG-2612 | Emergency: replace expired gateway certificate | Order Gateway | Emergency | None | 2026-02-12 14:35 | 2026-02-12 15:00 | 2026-02-12 14:38 | 2026-02-12 14:57 | Completed | G. Stephens | Under P1 incident |
| CHG-2614 | Rotate database service account passwords | WMS | Normal | 2026-02-05 | 2026-02-15 21:00 | 2026-02-15 23:00 | 2026-02-15 21:12 | 2026-02-15 21:54 | Completed | R. Jenkins | Log backup job credential missed. See review of 02/17. |
| CHG-2615 | Emergency: add temporary log volume, WMS database | WMS | Emergency | None | 2026-02-17 11:40 | 2026-02-17 12:45 | 2026-02-17 11:52 | 2026-02-17 12:31 | Completed | R. Jenkins | Under P1 incident |
| CHG-2616 | 945 ship notice job: run every 10 minutes instead of 30 | Order Gateway | Normal | 2026-02-11 | 2026-02-20 19:00 | 2026-02-20 19:30 | 2026-02-20 19:02 | 2026-02-20 19:08 | Completed | G. Stephens | Action 26-01 |
| CHG-2617 | Self-service password reset on Client Portal | Client Portal | Normal | No downtime | 2026-02-19 20:00 | 2026-02-19 21:00 | 2026-02-19 20:10 | 2026-02-19 20:35 | Completed | D. Lucas | Action 26-04 |
| CHG-2619 | Monthly server patching | WMS, Order Gateway, Client Portal | Standard | 2026-02-12 | 2026-02-22 01:00 | 2026-02-22 05:00 | 2026-02-22 01:02 | 2026-02-22 04:21 | Completed | R. Jenkins |   |
| CHG-2620 | Disk and job-failure alerts sent to on-call phone | Monitoring | Normal | No downtime | 2026-02-20 10:00 | 2026-02-20 12:00 | 2026-02-20 10:15 | 2026-02-20 11:05 | Completed | R. Jenkins | Review of 02/17 |
| CHG-2622 | Emergency: database vendor patch for lock timeout, restart | WMS, Client Portal | Emergency | 2026-02-24 | 2026-02-24 19:30 | 2026-02-24 20:30 | 2026-02-24 19:40 | 2026-02-24 19:54 | Completed | R. Jenkins | Same-day call to PHH operations. Fix for 02/19. |
| CHG-2623 | Wireless channel change, aisles 18-26 | Warehouse wireless | Normal | No downtime | 2026-02-25 21:30 | 2026-02-25 23:00 |   |   | Moved to March | S. Ross | See CHG-2631 |
| CHG-2624 | Add second memory pool for portal web server | Client Portal | Normal | No downtime | 2026-02-27 20:00 | 2026-02-27 21:00 |   |   | Moved to March | D. Lucas | See CHG-2629 |

**Sheet: Mar 2026 planned**

| Change | Title | Service | Category | Client notice sent | Window start | Window end | Downtime expected | Owner | Notes |
|---|---|---|---|---|---|---|---|---|---|
| CHG-2626 | Daylight saving time change: watch overnight jobs | WMS, Order Gateway | Standard | No downtime | 2026-03-08 01:00 | 2026-03-08 06:00 | No | R. Jenkins |   |
| CHG-2627 | Alert when any ship notice is unsent after 40 minutes | Order Gateway | Normal | No downtime | 2026-03-10 18:00 | 2026-03-10 19:00 | No | G. Stephens |   |
| CHG-2629 | Portal web server memory increase | Client Portal | Normal | 2026-03-02 | 2026-03-11 20:00 | 2026-03-11 21:00 | Yes, about 20 min | D. Lucas | Fix for 503 errors |
| CHG-2630 | Permanent storage for WMS database and logs | WMS, Client Portal | Normal | 2026-03-02 | 2026-03-15 01:00 | 2026-03-15 05:00 | Yes, up to 4 hrs | R. Jenkins | Action 26-03 |
| CHG-2631 | Wireless channel change, aisles 18-26 | Warehouse wireless | Normal | No downtime | 2026-03-18 21:30 | 2026-03-18 23:00 | No | S. Ross |   |
| CHG-2632 | Separate 945 queue for retail orders of 150 lines or more | Order Gateway | Normal | Due 03/11 | 2026-03-20 19:00 | 2026-03-20 19:30 | Yes, about 10 min | G. Stephens |   |
| CHG-2633 | Monthly server patching | WMS, Order Gateway, Client Portal | Standard | Due 03/12 | 2026-03-22 01:00 | 2026-03-22 05:00 | Yes, up to 4 hrs | R. Jenkins |   |

## FSA-2025-031\_Schedule\_C\_Service\_Levels.pdf

[Open the file](inputs/FSA-2025-031_Schedule_C_Service_Levels.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
FSA-2025-031  |  Schedule C
Page 1
SCHEDULE C
SYSTEMS SERVICE LEVELS AND REPORTING
To the Fulfillment Services Agreement No. FSA-2025-031, effective August 1, 2025, between Rubidoux
Distribution Services, Inc., Riverside, California ("RDS") and Pell & Harbor Home, Inc., Costa Mesa,
California ("Client").
C.1 Services covered
WMS: the warehouse management system used to receive, pick, pack and ship Client goods. Order
Gateway: the connection through which orders, acknowledgements, ship notices and inventory files pass
between Client and RDS. Client Portal: the website where Client staff view orders, inventory and shipments.
C.2 Hours
All times are Pacific. WMS Service Hours are 5:00 a.m. to 9:00 p.m., Monday through Saturday. The Order
Gateway and Client Portal are measured 24 hours a day, every day. Desk Hours are 7:00 a.m. to 6:00 p.m.,
Monday through Friday; one desk day is 11 Desk Hours. New Year's Day, Memorial Day, Independence Day,
Labor Day, Thanksgiving and Christmas Day are excluded from WMS Service Hours and Desk Hours.
C.3 Service levels
No.
Measure
Target
SL-1
WMS availability, in WMS Service Hours
99.50%
SL-2
Order Gateway availability
99.70%
SL-3
Client Portal availability
99.00%
SL-4
Ship notices (945) sent within 60 minutes of ship confirmation
98.0%
SL-5
Order acknowledgements (997) sent within 30 minutes of order receipt
99.0%
SL-6
Incidents answered within the response time in C.5
95.0%
SL-7
Incidents resolved within the resolution time in C.5
90.0%
Each level is measured by calendar month. A result is compared with its target before rounding. Availability is
reported to two decimals and the others to one.
C.4 How availability and messages are measured
(a) Availability is total minutes in the measured hours, less Downtime, divided by total minutes in the
measured hours.
(b) Downtime is any period of two minutes or more in which RDS monitoring shows the service as down.
Slow or degraded operation is reported but is not Downtime.
(c) Scheduled Maintenance is not Downtime. Maintenance is Scheduled only if RDS gave Client written
notice at least five business days before the window opens, and only for the part that falls inside the window.
Time past the end of the window is Downtime. Total minutes are not reduced for Scheduled Maintenance.
(d) A 945 is timed from ship confirmation to the time sent, and a 997 from order receipt to the time sent. For a
message that was rejected and sent again, the time of the successful send is used. Voided messages are left out.

--- page 2 of 2 ---
FSA-2025-031  |  Schedule C
Page 2
C.5 Incidents
Priority
Meaning
Response
Resolution
P1
WMS or Order Gateway down for 10 minutes or more
other than under an approved change, or Client shipping
stopped
15 minutes, clock
time
4 hours, clock time
P2
Major function impaired, or Client Portal down
1 Desk Hour
8 Desk Hours
P3
Single user, station or order affected
4 Desk Hours
3 desk days
P4
Minor or cosmetic
1 desk day
10 desk days
SL-6 covers incidents opened in the month. SL-7 covers incidents resolved in the month, whenever opened.
Time spent waiting on Client is deducted from resolution time. Service requests and duplicate tickets are not
counted in either. Incidents still open at month end are listed separately with their age.
C.6 Service credits
The monthly Systems Fee is $9,400.00. Credits are a percentage of the Systems Fee for the month measured,
are added together, may not exceed 15% in any month, and are applied to the next invoice.
Level
Result
Credit
SL-1, SL-2
Below target, but 99.00% or higher
3%
SL-1, SL-2
Below 99.00%
5%
SL-4
Below target, but 96.0% or higher
2%
SL-4
Below 96.0%
4%
SL-3, SL-5, SL-6, SL-7
Any
None
C.7 Monthly service report
RDS will give Client a written report by the fifth business day of the following month. It will contain:
1. a summary of the month;
2. the result for each service level against target, with the three prior months;
3. each period of Downtime counted, with its cause, and each period of Scheduled Maintenance;
4. each P1 incident, with its cause, effect on Client and corrective action;
5. message and ticket volumes, and incidents open at month end;
6. changes made in the month and maintenance planned for the next;
7. database backup results;
8. service credits due; and
9. open actions, each with an owner and a date.
If a service level is missed in two consecutive months, the report will also include a corrective action plan for
it, stating the cause, the steps, who is responsible, the completion dates, and the result by which both parties
will know it has worked.
Initialed: RDS  K.E.      Client  L.D.
```

## Monthly\_Systems\_Service\_Report\_2026-01.docx

[Open the file](inputs/Monthly_Systems_Service_Report_2026-01.docx) · Word document, 38 KB

January 2026  
Prepared for Pell & Harbor Home, Inc. by Rubidoux Distribution Services, Inc.  
Agreement FSA-2025-031, Schedule C  
Keoni Evans, IT Manager, February 6, 2026

#### 1. Summary

Six of seven service levels were met in January. Ship notices were on time 97.1% of the time against a target of 98.0%. The spring set brought more large retail orders than usual, and the ship notice job, which runs every 30 minutes, fell behind in the late afternoon. We will run the job more often, starting by February 13. A credit of \$188.00 is due. There were three P1 incidents, all answered and resolved in time.

#### 2. Service levels

| **Service level**               | **Target** | **Oct 2025** | **Nov 2025** | **Dec 2025** | **Jan 2026** | **Jan status** |
|---------------------------------|------------|--------------|--------------|--------------|--------------|----------------|
| SL-1 WMS availability           | 99.50%     | 99.83%       | 99.68%       | 99.55%       | 99.71%       | Met            |
| SL-2 Order Gateway availability | 99.70%     | 99.94%       | 99.91%       | 99.82%       | 99.86%       | Met            |
| SL-3 Client Portal availability | 99.00%     | 99.80%       | 99.74%       | 99.61%       | 99.52%       | Met            |
| SL-4 Ship notices on time       | 98.0%      | 98.9%        | 98.6%        | 98.1%        | 97.1%        | Missed         |
| SL-5 Acknowledgements on time   | 99.0%      | 99.7%        | 99.6%        | 99.2%        | 99.4%        | Met            |
| SL-6 Incident response          | 95.0%      | 98.0%        | 97.0%        | 95.3%        | 96.6%        | Met            |
| SL-7 Incident resolution        | 90.0%      | 93.8%        | 94.1%        | 91.2%        | 93.0%        | Met            |

#### 3. Downtime

| **Date**               | **Service**   | **Minutes counted** | **Cause**                                |
|------------------------|---------------|---------------------|------------------------------------------|
| Jan 8, 10:20 to 11:08  | WMS           | 48                  | Application server ran out of disk space |
| Jan 14, 2:10 to 3:12   | Order Gateway | 62                  | Internet circuit failure, carrier repair |
| Jan 21, 16:31 to 16:55 | WMS           | 24                  | Network switch restart                   |
| Jan 27, 8:05 to 11:39  | Client Portal | 214                 | Web server failed, rebuilt from backup   |

Scheduled Maintenance: January 25, 1:00 to 4:10, monthly patching (WMS, Order Gateway, Client Portal). Not counted.

The two WMS outages and the Order Gateway outage were P1 incidents. The January 8 outage held up morning picking, and all orders still shipped that day. The disk was cleared and a daily cleanup was added on January 9. The gateway was back on January 14 before the first order of the day, and the carrier has replaced the failed line card. The January 21 switch restart delayed one retail pickup by half an hour, and the switch was replaced on January 23. The Client Portal failure on January 27 was a P2.

#### 4. Volumes

| **Measure**                            | **Dec 2025** | **Jan 2026** |
|----------------------------------------|--------------|--------------|
| Orders received and acknowledged (997) | 2,016        | 1,742        |
| Ship notices sent (945)                | 2,047        | 1,688        |
| Ship notices late                      | 39           | 49           |
| Incidents opened                       | 64           | 58           |
| Incidents resolved                     | 66           | 57           |
| Incidents open at month end            | 4            | 5            |
| Service requests opened                | 41           | 33           |
| Service requests open at month end     | 3            | 2            |

Label printers at pack stations 12 to 15 were the largest single source of incidents, with 9 of 58.

#### 5. Backups

All 31 nightly full backups of the WMS database completed. A test restore on January 18 succeeded.

#### 6. Service credit

SL-4 at 97.1%: 2% of the \$9,400.00 Systems Fee, or \$188.00, applied to the February invoice.

#### 7. Open actions

| **No.** | **Action**                                                        | **Owner**       | **Due** |
|---------|-------------------------------------------------------------------|-----------------|---------|
| 26-01   | Run the ship notice job every 10 minutes instead of every 30      | Gary Stephens   | Feb 13  |
| 26-02   | Replace label printers at pack stations 12 to 15                  | Sergio Ross     | Feb 27  |
| 26-03   | Add permanent storage for the WMS database and logs, now 81% full | Russell Jenkins | Mar 27  |
| 26-04   | Self-service password reset on the Client Portal                  | Dylan Lucas     | Feb 20  |

## PHH\_ticket\_export\_2026-02.xlsx

[Open the file](inputs/PHH_ticket_export_2026-02.xlsx) · Excel workbook, 15 KB

**Sheet: Tickets**

| Ticket | Type | Priority | Category | Summary | Requested by | Assigned to | Opened | First response | Resolved | Pending client (desk hrs) | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SD-40924 | Incident | P4 | Client Portal | Order export to CSV cuts item description at 30 characters | PHH customer service | D. Lucas | 2026-01-21 13:20 | 2026-01-21 16:25 | 2026-02-06 12:20 | 0 | Resolved |
| SD-40930 | Incident | P3 | Client Portal | Ship date on order detail page shows next day for evening shipments | PHH customer service | D. Lucas | 2026-01-22 10:05 | 2026-01-22 11:41 |   | 0 | Open |
| SD-40932 | Service Request |   | Service request | Add two pack stations to label print group | RDS pack line | S. Ross | 2026-01-27 11:15 | 2026-01-27 12:17 |   | 0 | Open |
| SD-40939 | Incident | P3 | Inventory | 846 file shows negative on-hand for 3 SKUs after cycle count | PHH planning | G. Stephens | 2026-01-28 09:48 | 2026-01-28 10:58 | 2026-02-02 12:18 | 6 | Resolved |
| SD-40947 | Incident | P3 | Label printing | Pack station 14 printer skipping every other label | RDS pack line | S. Ross | 2026-01-29 14:31 | 2026-01-29 15:23 | 2026-02-02 11:43 | 0 | Resolved |
| SD-40952 | Service Request |   | Service request | Monthly SKU velocity report, January | PHH planning | D. Lucas | 2026-01-30 09:20 | 2026-01-30 11:20 | 2026-02-02 12:20 | 0 | Resolved |
| SD-40960 | Incident | P2 | RF / handheld | 4 handhelds in aisle 20s will not join wireless after battery swap | RDS shipping | S. Ross | 2026-01-30 16:10 | 2026-01-30 16:31 | 2026-02-02 10:16 | 0 | Resolved |
| SD-40970 | Incident | P3 | Label printing | Pack station 12 printer faded barcode, carrier rejecting labels | RDS pack line | S. Ross | 2026-02-02 07:42 | 2026-02-02 08:20 | 2026-02-02 17:06 | 0 | Resolved |
| SD-40977 | Service Request |   | Service request | Portal login for new customer service rep | PHH customer service | S. Ross | 2026-02-02 09:10 | 2026-02-02 10:20 | 2026-02-02 15:10 | 0 | Resolved |
| SD-40988 | Incident | P3 | EDI / orders | PO 7714 came in with ship-to store number not on file | PHH retail accounts | G. Stephens | 2026-02-02 10:15 | 2026-02-02 11:19 | 2026-02-03 10:15 | 8.5 | Resolved |
| SD-40999 | Incident | P4 | WMS | Spelling error on packing slip footer | PHH customer service | D. Lucas | 2026-02-02 13:55 | 2026-02-02 17:55 | 2026-02-06 07:55 | 0 | Resolved |
| SD-41009 | Service Request |   | Service request | Load 14 new spring SKUs, bedding | PHH planning | D. Lucas | 2026-02-02 15:30 | 2026-02-02 17:05 | 2026-02-04 14:30 | 0 | Resolved |
| SD-41015 | Incident | P2 | Client Portal | Portal not loading, error 503 | PHH customer service | D. Lucas | 2026-02-03 09:15 | 2026-02-03 09:24 | 2026-02-03 10:39 | 0 | Resolved |
| SD-41021 | Incident | P2 | Client Portal | Cannot log in to portal - 503 page | PHH planning | D. Lucas | 2026-02-03 09:22 | 2026-02-03 09:36 | 2026-02-03 09:42 | 0 | Closed - Duplicate |
| SD-41032 | Service Request |   | Service request | Resend 846 for 02/02 | PHH planning | G. Stephens | 2026-02-03 11:05 | 2026-02-03 11:40 | 2026-02-03 12:35 | 0 | Resolved |
| SD-41038 | Incident | P3 | Label printing | Pack station 13 printer offline after ribbon change | RDS pack line | S. Ross | 2026-02-03 14:08 | 2026-02-03 14:53 | 2026-02-03 16:44 | 0 | Resolved |
| SD-41048 | Incident | P3 | WMS | Wave 2 released without two rush DTC orders | RDS pack line | D. Lucas | 2026-02-04 08:31 | 2026-02-04 09:11 | 2026-02-04 13:43 | 0 | Resolved |
| SD-41051 | Service Request |   | Service request | Remove portal access, departed planner | PHH planning | S. Ross | 2026-02-04 10:22 | 2026-02-04 10:40 | 2026-02-04 11:34 | 0 | Resolved |
| SD-41057 | Service Request |   | Service request | Add ship-to: 6 new store locations | PHH retail accounts | G. Stephens | 2026-02-04 13:40 | 2026-02-04 15:30 | 2026-02-06 08:40 | 0 | Resolved |
| SD-41066 | Incident | P2 | WMS | Screens taking 10+ seconds to confirm a pick | RDS shipping | R. Jenkins | 2026-02-04 15:10 | 2026-02-04 15:27 | 2026-02-04 17:22 | 0 | Resolved |
| SD-41077 | Service Request |   | Service request | Change low-stock alert recipients | PHH planning | D. Lucas | 2026-02-05 08:45 | 2026-02-05 11:05 | 2026-02-05 17:45 | 0 | Resolved |
| SD-41087 | Incident | P3 | Label printing | Pack station 12 printer jam, third time this week | RDS pack line | S. Ross | 2026-02-05 09:04 | 2026-02-05 09:37 | 2026-02-05 12:58 | 0 | Resolved |
| SD-41091 | Incident | P3 | EDI / orders | 997 not seen for batch sent 10:50, please confirm receipt | PHH planning | G. Stephens | 2026-02-05 11:47 | 2026-02-05 12:16 | 2026-02-05 13:53 | 0 | Resolved |
| SD-41100 | Incident | P4 | Client Portal | Request date filter resets when page is refreshed | PHH customer service | D. Lucas | 2026-02-05 16:22 | 2026-02-06 08:47 | 2026-02-11 16:22 | 0 | Resolved |
| SD-41104 | Service Request |   | Service request | Extra handheld for returns area | RDS receiving | S. Ross | 2026-02-06 09:55 | 2026-02-06 13:15 | 2026-02-10 17:55 | 0 | Resolved |
| SD-41109 | Incident | P3 | RF / handheld | Handheld 31 scan trigger sticking | RDS shipping | S. Ross | 2026-02-06 10:36 | 2026-02-06 12:04 | 2026-02-09 15:06 | 0 | Resolved |
| SD-41114 | Incident | P3 | Inventory | SKU BD-2240 shows two units of measure in receiving | RDS receiving | D. Lucas | 2026-02-06 14:12 | 2026-02-06 16:12 | 2026-02-10 11:12 | 4 | Resolved |
| SD-41122 | Incident | P1 | Order Gateway | Gateway still down at end of change window CHG-2607 | Monitoring (auto) | R. Jenkins | 2026-02-08 04:00 | 2026-02-08 04:00 | 2026-02-08 04:38 | 0 | Resolved |
| SD-41126 | Incident | P3 | EDI / orders | Retail orders from Friday afternoon missing cancel-after date | PHH retail accounts | G. Stephens | 2026-02-09 07:18 | 2026-02-09 08:05 | 2026-02-09 15:06 | 0 | Resolved |
| SD-41134 | Incident | P2 | EDI / orders | 6 retail orders held, carrier code not mapped after gateway upgrade | PHH planning | G. Stephens | 2026-02-09 08:40 | 2026-02-09 08:52 | 2026-02-09 12:10 | 0 | Resolved |
| SD-41144 | Service Request |   | Service request | Portal login x2, seasonal staff | PHH customer service | S. Ross | 2026-02-09 10:12 | 2026-02-09 11:18 | 2026-02-09 15:12 | 0 | Resolved |
| SD-41153 | Incident | P3 | Label printing | Pack station 15 prints blank label between good ones | RDS pack line | S. Ross | 2026-02-09 13:25 | 2026-02-09 14:26 | 2026-02-10 09:07 | 0 | Resolved |
| SD-41164 | Service Request |   | Service request | Copy of Q4 shipment history by carrier | RDS shipping | D. Lucas | 2026-02-09 14:50 | 2026-02-09 17:25 | 2026-02-11 17:50 | 0 | Resolved |
| SD-41167 | Incident | P3 | Accounts / access | New PHH planner login locked after first sign-in | PHH planning | S. Ross | 2026-02-10 07:55 | 2026-02-10 08:10 | 2026-02-10 08:37 | 0 | Resolved |
| SD-41172 | Service Request |   | Service request | Load 9 new SKUs, bath | PHH planning | D. Lucas | 2026-02-10 09:17 | 2026-02-10 10:37 | 2026-02-11 14:17 | 0 | Resolved |
| SD-41183 | Incident | P3 | Label printing | Pack station 12 printer will not feed, moved packer to 16 | RDS pack line | S. Ross | 2026-02-10 10:20 | 2026-02-10 11:16 | 2026-02-16 13:20 | 0 | Resolved |
| SD-41189 | Service Request |   | Service request | Update retail routing guide, carrier codes | PHH retail accounts | G. Stephens | 2026-02-10 14:26 | 2026-02-10 16:36 | 2026-02-13 09:26 | 0 | Resolved |
| SD-41199 | Incident | P3 | WMS | Kit component short not shown on pick ticket | RDS pack line | D. Lucas | 2026-02-10 15:44 | 2026-02-10 17:58 | 2026-02-12 16:14 | 0 | Resolved |
| SD-41206 | Incident | P4 | Client Portal | Logo stretched on mobile view | PHH customer service | D. Lucas | 2026-02-11 09:30 | 2026-02-11 14:40 | 2026-02-18 15:30 | 0 | Resolved |
| SD-41216 | Service Request |   | Service request | Reset portal password | PHH customer service | S. Ross | 2026-02-11 11:33 | 2026-02-11 11:45 | 2026-02-11 11:57 | 0 | Resolved |
| SD-41225 | Incident | P3 | EDI / orders | Ship notice for PO 7758 reached store after the truck | PHH retail accounts | G. Stephens | 2026-02-11 13:02 | 2026-02-11 14:14 | 2026-02-12 14:26 | 0 | Resolved |
| SD-41228 | Service Request |   | Service request | Reprint bills of lading for 02/09 | RDS shipping | S. Ross | 2026-02-11 15:08 | 2026-02-11 15:33 | 2026-02-11 16:08 | 0 | Resolved |
| SD-41237 | Incident | P3 | Client Portal | Saved report missing after last night's release | PHH planning | D. Lucas | 2026-02-12 07:35 | 2026-02-12 08:33 | 2026-02-12 13:41 | 0 | Resolved |
| SD-41241 | Service Request |   | Service request | Add packing slip insert message for spring promo | PHH customer service | D. Lucas | 2026-02-12 10:40 | 2026-02-12 13:30 | 2026-02-17 10:40 | 0 | Resolved |
| SD-41250 | Incident | P1 | Order Gateway | Gateway refusing connections, orders and ship notices not moving | Monitoring (auto) | G. Stephens | 2026-02-12 14:24 | 2026-02-12 14:29 | 2026-02-12 15:05 | 0 | Resolved |
| SD-41254 | Incident | P2 | EDI / orders | Our file transfer to RDS is failing with certificate error | PHH planning | G. Stephens | 2026-02-12 14:31 | 2026-02-12 14:37 | 2026-02-12 14:43 | 0 | Closed - Duplicate |
| SD-41263 | Incident | P3 | Label printing | Pack station 14 printer offline | RDS pack line | S. Ross | 2026-02-12 16:05 | 2026-02-12 16:32 | 2026-02-12 17:53 | 0 | Resolved |
| SD-41266 | Service Request |   | Service request | Reset portal password | PHH customer service | S. Ross | 2026-02-13 08:20 | 2026-02-13 08:30 | 2026-02-13 08:38 | 0 | Resolved |
| SD-41271 | Incident | P2 | Label printing | No pack station can print, all jobs stuck in queue | RDS pack line | S. Ross | 2026-02-13 10:25 | 2026-02-13 10:30 | 2026-02-13 10:55 | 0 | Resolved |
| SD-41274 | Incident | P3 | EDI / orders | Late ship notices on evening retail orders again, 2 POs | PHH retail accounts | G. Stephens | 2026-02-13 11:50 | 2026-02-13 12:34 | 2026-02-17 15:50 | 0 | Resolved |
| SD-41284 | Service Request |   | Service request | Add ship-to: 2 new store locations | PHH retail accounts | G. Stephens | 2026-02-13 13:15 | 2026-02-13 14:30 | 2026-02-16 13:15 | 0 | Resolved |
| SD-41291 | Incident | P4 | WMS | Reprint button greyed out for closed cartons | RDS pack line | D. Lucas | 2026-02-13 14:37 | 2026-02-13 17:47 | 2026-02-20 11:37 | 0 | Resolved |
| SD-41296 | Incident | P3 | RF / handheld | Two handhelds will not charge in cradle B | RDS shipping | S. Ross | 2026-02-14 09:12 | 2026-02-16 07:36 | 2026-02-16 15:12 | 0 | Resolved |
| SD-41304 | Incident | P3 | Label printing | Pack station 13 printer cutting label short | RDS pack line | S. Ross | 2026-02-16 08:06 | 2026-02-16 08:56 | 2026-02-16 12:30 | 0 | Resolved |
| SD-41315 | Service Request |   | Service request | Portal login for retail accounts coordinator | PHH retail accounts | S. Ross | 2026-02-16 09:33 | 2026-02-16 10:21 | 2026-02-16 13:33 | 0 | Resolved |
| SD-41325 | Incident | P3 | Inventory | Lot number missing on 2 receipts for ASN 30618 | RDS receiving | D. Lucas | 2026-02-16 10:48 | 2026-02-16 12:11 | 2026-02-17 16:06 | 7 | Resolved |
| SD-41335 | Service Request |   | Service request | Change packing slip return address | PHH customer service | D. Lucas | 2026-02-16 13:42 | 2026-02-16 15:47 | 2026-02-18 13:42 | 0 | Resolved |
| SD-41337 | Incident | P2 | EDI / orders | Duplicate 940 for PO 7781, both copies waved | PHH planning | G. Stephens | 2026-02-16 15:20 | 2026-02-16 15:44 | 2026-02-17 10:44 | 0 | Resolved |
| SD-41341 | Incident | P1 | WMS | WMS down, no picks or ship confirms can be entered | Monitoring (auto) | R. Jenkins | 2026-02-17 10:46 | 2026-02-17 10:51 | 2026-02-17 12:45 | 0 | Resolved |

… (47 more rows in the original file)

**Sheet: Export info**

| Report | Tickets open at any time in period |
|---|---|
| Client | PHH - Pell &amp; Harbor Home |
| Period | 02/01/2026 - 02/28/2026 |
| As of | 02/28/2026 23:59 PT |
| Run by | S. Ross |
| Pending client | Desk hours the clock was stopped waiting on the client |
| Closed - Duplicate | Merged into the first ticket for the same fault |

## Post-incident\_review\_WMS\_2026-02-17.docx

[Open the file](inputs/Post-incident_review_WMS_2026-02-17.docx) · Word document, 38 KB

WMS outage, Tuesday, February 17, 2026  
Review held February 20, 2026. Present: Keoni Evans, Russell Jenkins, Gary Stephens, Sergio Ross, Dylan Lucas, Doris Cruz  
Written by Russell Jenkins. Internal.

#### What happened

The volume that holds the WMS database transaction logs filled up at 10:42 and the database stopped accepting writes. Nothing could be picked, packed or ship confirmed until we added a temporary volume and brought the database back at 12:31.

#### Timeline (Pacific)

| **Time**       | **Event**                                                                                                              |
|----------------|------------------------------------------------------------------------------------------------------------------------|
| Sun 2/15 21:12 | Service account passwords rotated under CHG-2614. WMS restarted and back at 21:54.                                     |
| Sun 2/15 22:00 | First hourly log backup fails on login. The job still had the old password. Every log backup after this one fails too. |
| Tue 2/17 06:20 | Disk alert at 90% sent by email to the old infrastructure mailbox. Nobody reads that mailbox now.                      |
| 10:42          | Log volume full. WMS down.                                                                                             |
| 10:44          | Client Portal down (reads the same database).                                                                          |
| 10:46          | P1 ticket opened by monitoring.                                                                                        |
| 10:51          | Russell responding.                                                                                                    |
| 11:20          | Cause confirmed. Log backup job found failing.                                                                         |
| 11:52          | Temporary 400 GB volume being attached (CHG-2615).                                                                     |
| 12:15          | Password corrected in backup job. Log backups running again.                                                           |
| 12:31          | WMS back. Portal back at 12:33.                                                                                        |
| 12:45          | Receiving, picking and packing checked with floor leads. P1 closed.                                                    |
| 14:16          | Ship notices start going out. The queue had backed up behind a stuck job, which Gary restarted.                        |
| 14:50          | Ship notice queue clear.                                                                                               |

#### Root cause

The log backup job was not on the list of places the service account password is used, so the rotation broke it. Without log backups the logs are not cleared, and the volume filled in about 37 hours.

Two things let it get that far. A failed log backup did not raise an alarm, and the disk alert went to an unread mailbox. The volume was also small for the spring order load. We had storage expansion on the plan for March 27 (action 26-03).

#### Effect on the client

Shipping for Pell & Harbor stopped for 1 hour 49 minutes. The parcel pickup was held to 18:30 and all DTC orders due that day went out. 9 retail orders did not close in time for the LTL pickup and shipped Wednesday, February 18. Ship notices confirmed just after the restart went out late. No data was lost. From 22:00 Sunday to 12:15 Tuesday the database could only have been restored to the last nightly full backup.

#### Actions

| **Action**                                                                                               | **Owner**       | **Due** | **Status 2/20** |
|----------------------------------------------------------------------------------------------------------|-----------------|---------|-----------------|
| Send disk and job-failure alerts to the on-call phone (CHG-2620)                                         | Russell Jenkins | Feb 20  | Done            |
| Permanent storage, moved up from March 27 (CHG-2630)                                                     | Russell Jenkins | Mar 15  | Scheduled       |
| List every job and service that uses each service account, and check the list in every password rotation | Russell Jenkins | Mar 13  | Open            |
| Restart the ship notice job as a step in the WMS recovery checklist                                      | Gary Stephens   | Feb 27  | Open            |

## Team\_notes\_for\_February\_report.eml

[Open the file](inputs/Team_notes_for_February_report.eml) · email, 4 KB

```
From: Sergio Ross <sross@rubidouxdistribution.com>
To: Keoni Evans <kevans@rubidouxdistribution.com>
Cc: Russell Jenkins <rjenkins@rubidouxdistribution.com>, Gary Stephens <gstephens@rubidouxdistribution.com>, Dylan Lucas <dlucas@rubidouxdistribution.com>
Date: Mon, 02 Mar 2026 10:37:12 -0800
Subject: Pell & Harbor February report - notes from the team

Keoni,

Everything for the February Pell & Harbor report is in the folder: ticket export (as of 2/28), gateway transaction log, monitoring events, and the change calendar with March on the second tab. The 2/17 review is there too. I went round the team for the rest.

ACTIONS FROM THE JANUARY REPORT
26-01 ship notice job every 10 min: done 2/20 at 19:08, a week late. Gary needed extra time to test it with the retail partners' maps.
26-02 label printers, stations 12-15: not done. The four new printers are back-ordered. Vendor has confirmed delivery Wednesday 3/11. I will install them on 3/13. Station 12 has been closed since 2/25 and its packer moved to 16.
26-03 permanent storage: moved up to Sunday 3/15 after the outage. Parts are here.
26-04 password reset: done 2/19.
From the 2/17 review: Gary finished the recovery checklist step on 2/26. Russell's service account list is about half done, still on for 3/13.

CAUSES BEHIND THE EVENTS
2/3 and 2/27 portal: same fault both times, the web server runs out of memory when several people run large exports together. Dylan is adding memory on 3/11.
2/6 WMS, 3 minutes: application service restarted itself. Once only, no cause found, we are watching it.
2/8 gateway: upgrade ran past its window because partner certificates had to be loaded again by hand. No orders were due in at that hour and none were lost. Russell has added certificates to the upgrade checklist.
2/12 gateway: our security certificate expired. The renewal reminder was going to someone who left last year. Orders and ship notices waited and all went through after 14:57. Gary has put all certificates on a shared calendar with 30-day warnings, done 2/18.
2/19 WMS: an overnight stock sync job locked the database and the early shift could not log in. Day's shipping went out on time. The first page to the on-call phone did not go through and Dylan picked up the second one at 04:55. I changed the paging setup on 2/20 so that it calls both on-call people at once. The vendor patch on 2/24 fixes the lock itself. Lori's team took a same-day call about the 2/24 restart.
2/26 gateway, 6 minutes: main internet circuit dropped and we moved to the backup circuit. Nothing in transit.

SHIP NOTICES (from Gary)
Before the change, the job picked up everything every 30 min. Big retail orders take several minutes each and the job leaves them until last, so when the late afternoon retail wave landed they did not all fit in one run and rolled into the next one, or the one after. Running every 10 min stops the pile-up at today's volumes. He does not want to rely on that alone for the summer set, so two more steps are booked: an alert on anything unsent after 40 min (3/10) and a separate queue for retail orders of 150 lines or more (3/20). The few marked RESENT were rejected by the trading partner the first time and went out again by hand.

BACKUPS (from Russell)
Nightly fulls of the WMS database: 28 of 28. Log backups failed from 22:00 on 2/15 to 12:15 on 2/17, see the review, and have been clean since. Test restore on 2/21 was good.

OLD TICKETS
The portal ship date one from 1/22 is waiting on a fix from the portal vendor. They have promised it in their 3/18 release. The oversize box one from 2/18 is a settings change, and Dylan will have it done by 3/6.

Sergio
```

## edi\_transactions\_PHH\_2026-02.csv

[Open the file](inputs/edi_transactions_PHH_2026-02.csv) · CSV table, 222 KB

| txn\_id | doc\_type | reference | channel | lines | trigger\_pt | sent\_pt | status |
|---|---|---|---|---|---|---|---|
| 9120420 | 997 | PHH418719 | DTC | 2 | 2026-02-01 05:36 | 2026-02-01 05:37 | SENT |
| 9120422 | 997 | PHH418722 | DTC | 3 | 2026-02-01 06:40 | 2026-02-01 06:43 | SENT |
| 9120426 | 997 | PHH418723 | DTC | 1 | 2026-02-01 07:00 | 2026-02-01 07:02 | SENT |
| 9120438 | 997 | PHH418726 | DTC | 3 | 2026-02-01 07:01 | 2026-02-01 07:07 | SENT |
| 9120446 | 997 | PHH418729 | DTC | 1 | 2026-02-01 07:06 | 2026-02-01 07:17 | SENT |
| 9120456 | 997 | PHH418732 | DTC | 1 | 2026-02-01 07:26 | 2026-02-01 07:34 | SENT |
| 9120462 | 997 | PHH418735 | DTC | 1 | 2026-02-01 07:28 | 2026-02-01 07:30 | SENT |
| 9120471 | 997 | PHH418738 | DTC | 2 | 2026-02-01 07:55 | 2026-02-01 07:59 | SENT |
| 9120480 | 997 | PHH418740 | DTC | 4 | 2026-02-01 08:02 | 2026-02-01 08:04 | SENT |
| 9120490 | 997 | PHH418742 | DTC | 5 | 2026-02-01 08:53 | 2026-02-01 08:58 | SENT |
| 9120501 | 997 | PHH418744 | DTC | 4 | 2026-02-01 09:48 | 2026-02-01 09:52 | SENT |
| 9120506 | 997 | PHH418747 | DTC | 4 | 2026-02-01 11:54 | 2026-02-01 11:57 | SENT |
| 9120520 | 997 | PHH418750 | DTC | 3 | 2026-02-01 12:58 | 2026-02-01 13:04 | SENT |
| 9120531 | 997 | PHH418753 | DTC | 2 | 2026-02-01 13:30 | 2026-02-01 13:38 | SENT |
| 9120536 | 997 | PHH418755 | DTC | 1 | 2026-02-01 14:56 | 2026-02-01 15:00 | SENT |
| 9120538 | 997 | PHH418758 | DTC | 3 | 2026-02-01 15:15 | 2026-02-01 15:18 | SENT |
| 9120539 | 997 | PHH418760 | DTC | 5 | 2026-02-01 15:40 | 2026-02-01 15:43 | SENT |
| 9120540 | 997 | PHH418763 | DTC | 1 | 2026-02-01 16:48 | 2026-02-01 16:49 | SENT |
| 9120553 | 997 | PHH418764 | DTC | 1 | 2026-02-01 18:14 | 2026-02-01 18:16 | SENT |
| 9120554 | 997 | PHH418766 | DTC | 2 | 2026-02-01 18:18 | 2026-02-01 18:22 | SENT |
| 9120562 | 997 | PHH418768 | DTC | 3 | 2026-02-01 18:37 | 2026-02-01 18:39 | SENT |
| 9120573 | 997 | PHH418769 | DTC | 5 | 2026-02-01 20:25 | 2026-02-01 20:29 | SENT |
| 9120586 | 997 | PHH418772 | DTC | 3 | 2026-02-01 20:56 | 2026-02-01 20:57 | SENT |
| 9120594 | 997 | PHH418773 | DTC | 1 | 2026-02-01 21:43 | 2026-02-01 21:44 | SENT |
| 9120598 | 846 | INV0201 |   | 641 | 2026-02-01 22:30 | 2026-02-01 22:32 | SENT |
| 9120599 | 997 | PHH418776 | DTC | 4 | 2026-02-02 05:27 | 2026-02-02 05:29 | SENT |
| 9120605 | 997 | PHH418777 | DTC | 1 | 2026-02-02 05:35 | 2026-02-02 05:37 | SENT |
| 9120619 | 997 | PHH418778 | DTC | 2 | 2026-02-02 05:50 | 2026-02-02 05:52 | SENT |
| 9120624 | 945 | PHH418665 | DTC | 4 | 2026-02-02 06:12 | 2026-02-02 06:44 | SENT |
| 9120632 | 945 | PHH418713 | DTC | 3 | 2026-02-02 06:39 | 2026-02-02 07:14 | SENT |
| 9120635 | 997 | PHH418780 | DTC | 2 | 2026-02-02 06:45 | 2026-02-02 06:47 | SENT |
| 9120638 | 945 | PHH418401 | Retail | 67 | 2026-02-02 06:50 | 2026-02-02 06:57 | SENT |
| 9120641 | 945 | PHH418716 | DTC | 5 | 2026-02-02 06:54 | 2026-02-02 07:05 | SENT |
| 9120650 | 997 | PHH418782 | DTC | 2 | 2026-02-02 07:05 | 2026-02-02 07:08 | SENT |
| 9120662 | 945 | PHH418766 | DTC | 2 | 2026-02-02 07:09 | 2026-02-02 07:21 | SENT |
| 9120670 | 945 | PHH418666 | DTC | 5 | 2026-02-02 07:16 | 2026-02-02 07:46 | SENT |
| 9120678 | 945 | PHH418677 | DTC | 2 | 2026-02-02 07:23 | 2026-02-02 07:42 | SENT |
| 9120681 | 945 | PHH418669 | DTC | 1 | 2026-02-02 07:26 | 2026-02-02 07:36 | SENT |
| 9120695 | 945 | PHH418755 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 08:13 | SENT |
| 9120698 | 997 | PHH418784 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 07:46 | SENT |
| 9120708 | 997 | PHH418786 | DTC | 1 | 2026-02-02 07:44 | 2026-02-02 07:49 | SENT |
| 9120712 | 945 | PHH418704 | DTC | 1 | 2026-02-02 07:46 | 2026-02-02 08:09 | SENT |
| 9120717 | 997 | PHH418787 | Retail | 32 | 2026-02-02 07:53 | 2026-02-02 07:57 | SENT |
| 9120728 | 945 | PHH418707 | DTC | 1 | 2026-02-02 07:55 | 2026-02-02 08:22 | SENT |
| 9120736 | 945 | PHH418726 | DTC | 3 | 2026-02-02 07:56 | 2026-02-02 08:29 | SENT |
| 9120744 | 944 | ASN30605 |   | 27 | 2026-02-02 08:17 | 2026-02-02 08:55 | SENT |
| 9120749 | 945 | PHH418685 | DTC | 2 | 2026-02-02 08:23 | 2026-02-02 08:35 | SENT |
| 9120751 | 997 | PHH418790 | DTC | 1 | 2026-02-02 08:24 | 2026-02-02 08:25 | SENT |
| 9120756 | 997 | PHH418793 | Retail | 34 | 2026-02-02 08:25 | 2026-02-02 08:31 | SENT |
| 9120761 | 945 | PHH418672 | DTC | 2 | 2026-02-02 08:33 | 2026-02-02 08:41 | SENT |
| 9120773 | 945 | PHH418615 | Retail | 42 | 2026-02-02 08:39 | 2026-02-02 08:52 | SENT |
| 9120778 | 997 | PHH418796 | DTC | 2 | 2026-02-02 08:43 | 2026-02-02 08:47 | SENT |
| 9120788 | 945 | PHH418688 | DTC | 2 | 2026-02-02 08:52 | 2026-02-02 09:13 | SENT |
| 9120799 | 945 | PHH418732 | DTC | 1 | 2026-02-02 08:54 | 2026-02-02 09:21 | SENT |
| 9120812 | 945 | PHH418462 | Retail | 87 | 2026-02-02 09:01 | 2026-02-02 09:23 | SENT |
| 9120819 | 997 | PHH418799 | DTC | 5 | 2026-02-02 09:02 | 2026-02-02 09:13 | SENT |
| 9120826 | 945 | PHH418668 | DTC | 3 | 2026-02-02 09:04 | 2026-02-02 09:28 | SENT |
| 9120836 | 997 | PHH418801 | Retail | 77 | 2026-02-02 09:05 | 2026-02-02 09:08 | SENT |
| 9120844 | 945 | PHH418578 | Retail | 95 | 2026-02-02 09:10 | 2026-02-02 09:40 | SENT |

… (3,232 more rows in the original file)

## monitor\_events\_2026-02.csv

[Open the file](inputs/monitor_events_2026-02.csv) · CSV table, 2 KB

| event\_id | service | state | start\_pt | end\_pt | duration\_min | note |
|---|---|---|---|---|---|---|
| 88217 | RDS Intranet | DOWN | 2026-02-02 06:40 | 2026-02-02 06:52 | 12 | Restarted |
| 88219 | Client Portal | DOWN | 2026-02-03 09:12 | 2026-02-03 10:14 | 62 | Web app pool out of memory |
| 88227 | WMS | DEGRADED | 2026-02-04 15:05 | 2026-02-04 15:31 | 26 | Slow response &gt; 5 s |
| 88233 | WMS | DOWN | 2026-02-05 22:31 | 2026-02-05 22:38 | 7 | App service recycle |
| 88237 | WMS | DOWN | 2026-02-06 11:17 | 2026-02-06 11:20 | 3 | App service recycle |
| 88241 | Order Gateway | DOWN | 2026-02-08 01:06 | 2026-02-08 04:38 | 212 | CHG-2607 |
| 88249 | VPN | DOWN | 2026-02-09 07:58 | 2026-02-09 08:11 | 13 | Concentrator failover |
| 88257 | WMS | DOWN | 2026-02-10 13:44 | 2026-02-10 13:45 | 1 | Single probe |
| 88260 | Client Portal | DOWN | 2026-02-11 20:05 | 2026-02-11 20:41 | 36 | CHG-2611 |
| 88268 | Order Gateway | DOWN | 2026-02-12 14:20 | 2026-02-12 14:57 | 37 | TLS handshake failure |
| 88273 | Label Print Server | DOWN | 2026-02-13 10:22 | 2026-02-13 10:37 | 15 | Spooler hung |
| 88281 | Client Portal | DOWN | 2026-02-14 02:30 | 2026-02-14 02:31 | 1 | Single probe |
| 88286 | WMS | DOWN | 2026-02-15 21:12 | 2026-02-15 21:54 | 42 | CHG-2614 |
| 88290 | WMS | DOWN | 2026-02-17 10:42 | 2026-02-17 12:31 | 109 | DB not accepting writes |
| 88295 | Client Portal | DOWN | 2026-02-17 10:44 | 2026-02-17 12:33 | 109 | No DB connection |
| 88297 | Order Gateway | DEGRADED | 2026-02-17 10:45 | 2026-02-17 14:50 | 245 | Outbound queue depth &gt; 50 |
| 88303 | WMS | DOWN | 2026-02-19 04:31 | 2026-02-19 05:12 | 41 | DB lock timeout |
| 88312 | Client Portal | DEGRADED | 2026-02-19 04:33 | 2026-02-19 05:12 | 39 | Slow response &gt; 5 s |
| 88315 | Order Gateway | DOWN | 2026-02-20 19:02 | 2026-02-20 19:08 | 6 | CHG-2616 |
| 88319 | WMS | DOWN | 2026-02-22 01:02 | 2026-02-22 04:21 | 199 | CHG-2619 |
| 88322 | Order Gateway | DOWN | 2026-02-22 01:02 | 2026-02-22 01:19 | 17 | CHG-2619 |
| 88326 | Client Portal | DOWN | 2026-02-22 01:04 | 2026-02-22 03:10 | 126 | CHG-2619 |
| 88330 | RDS Intranet | DOWN | 2026-02-22 03:15 | 2026-02-22 03:49 | 34 | Patching |
| 88336 | WMS | DOWN | 2026-02-24 19:40 | 2026-02-24 19:54 | 14 | CHG-2622 |
| 88345 | Client Portal | DOWN | 2026-02-24 19:41 | 2026-02-24 19:54 | 13 | CHG-2622 |
| 88349 | Order Gateway | DOWN | 2026-02-26 03:14 | 2026-02-26 03:20 | 6 | Primary circuit drop, failed over |
| 88357 | WMS | DEGRADED | 2026-02-26 16:48 | 2026-02-26 17:02 | 14 | Slow response &gt; 5 s |
| 88361 | Client Portal | DOWN | 2026-02-27 13:20 | 2026-02-27 13:41 | 21 | Web app pool out of memory |
