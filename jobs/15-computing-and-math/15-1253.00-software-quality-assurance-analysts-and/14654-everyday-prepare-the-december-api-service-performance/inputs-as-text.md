# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TSA-2024-0118\_Exhibit\_C.pdf

[Open the file](inputs/TSA-2024-0118_Exhibit_C.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
TSA-2024-0118  Exhibit C  Rev. 1
C-1
EXHIBIT C
API SERVICE LEVELS
to Transportation Services Agreement No. TSA-2024-0118 between Seven Mountains Motor Freight, Inc.,
Milroy, Pennsylvania ("Carrier") and Whitmer & Dale Furniture Co., Hagerstown, Maryland ("Customer").
Effective March 1, 2024. Revision 1, effective July 1, 2025.
C-1. Services and monthly fees
Carrier provides Customer with production access to the following Services through its API gateway. All times
in this Exhibit are Eastern Time. A month is a calendar month.
Code
Service
What it does
Monthly fee
RATE
Rate Quote
Returns a contract freight charge and transit days for a
shipment
$1,450.00
TRACK
Shipment Tracking
Returns status history for a PRO number
$900.00
PICKUP
Pickup Request
Creates or changes a pickup
$600.00
DOCS
Document Retrieval
Returns bill of lading and delivery receipt images
$450.00
C-2. Service levels
Carrier shall meet each level below in each month, for each Service separately.
Service
Availability, at least
Response Time, no more than
Error Rate, no more than
RATE
99.90%
800 ms
0.50%
TRACK
99.90%
600 ms
0.50%
PICKUP
99.90%
1,000 ms
0.50%
DOCS
99.90%
2,500 ms
0.50%
C-3. How the levels are measured
(a) Availability. Carrier checks each Service every five minutes. Downtime begins at the time of the first of
two or more consecutive failed checks and ends at the time of the next successful check. A single failed check
is not Downtime. Availability is (Service Minutes less Downtime) divided by Service Minutes, where Service
Minutes are all minutes in the month less minutes of Scheduled Maintenance. If checks and any other record
differ, the checks control.
(b) Measured Requests. Measured Requests are all production requests from Customer received outside
Scheduled Maintenance, except requests answered with a 4xx status.
(c) Response Time. Response Time is the 95th percentile (nearest-rank method) of elapsed time at the gateway
for Measured Requests answered with a 2xx status, taken over the whole month. Monthly figures are not
averages of daily figures.
(d) Error Rate. Error Rate is the number of Measured Requests answered with a 5xx status divided by the
number of Measured Requests.

--- page 2 of 2 ---
TSA-2024-0118  Exhibit C  Rev. 1
C-2
C-4. Scheduled Maintenance
Scheduled Maintenance is a period announced to Customer in writing at least five business days ahead, falling
between 1:00 a.m. and 5:00 a.m. on a Sunday, and totaling no more than six hours in a month. The whole
announced period is excluded under C-3, whether or not it is all used. Time after the announced end is not
Scheduled Maintenance. Emergency work is not Scheduled Maintenance.
C-5. Monthly service report
Carrier shall deliver a service report by the tenth business day of the following month. The report shall state:
(a) the result for each Service against each level in C-2, with Availability and Error Rate to three decimal
places;
(b) each period of Downtime and of Scheduled Maintenance, with start, end, minutes and cause;
(c) for any level that was missed, the daily figures for that Service, the cause, and the corrective action taken
and planned;
(d) Response Time for each Service for the latest four months, and any Service that would exceed its level
within the next three months on the straight-line trend of those four months; and
(e) any credit due under C-6.
Carrier shall send with the report a workbook showing how each figure was calculated.
C-6. Credits
If a level is missed, Customer receives a credit equal to the percentage below of the monthly fee for the Service
concerned. Percentages for different levels are added. Total credit for a Service in a month shall not exceed
25% of its monthly fee. Credits appear on the next monthly invoice and are Customer's only remedy for a
missed level.
Level
Result for the month
Credit
Availability
Below 99.90% but at least 99.50%
5%
Below 99.50% but at least 99.00%
10%
Below 99.00%
20%
Response Time
Over the level by up to 50% of the level
5%
Over the level by more than 50% of the level
10%
Error Rate
Over 0.50% up to 2.00%
5%
Over 2.00%
10%
C-7. Contacts
Carrier: Manager, Software Quality and Application Support, apisupport@sevenmtnsfreight.com. Customer:
Director, E-Commerce Operations.
```

## WDF\_API\_Service\_Report\_2025-11.docx

[Open the file](inputs/WDF_API_Service_Report_2025-11.docx) · Word document, 77 KB

To: Adaeze Friedman, Director, E-Commerce Operations, Whitmer & Dale Furniture Co.  
From: Gregory Bailey, Manager, Software Quality and Application Support, Seven Mountains Motor Freight, Inc.  
Date: December 10, 2025  
Reference: TSA-2024-0118, Exhibit C

#### 1. Summary

All four Services met every service level in November. No credit is due. Shipment Tracking is still well inside its 600 ms level, but its Response Time has gone up two months in a row and will pass 600 ms in February if it keeps rising at the same rate. We plan to archive old shipment events in January, which should bring it back down.

#### 2. Results

[TABLE]

Service Minutes: 43,140 (43,260 in the month, counting the extra hour on November 2, less 120 of Scheduled Maintenance).

#### 3. Downtime and maintenance

| **Service** | **Start**              | **End**                | **Minutes** | **Cause**                                                         |
|-------------|------------------------|------------------------|-------------|-------------------------------------------------------------------|
| All         | Sun Nov 16, 2:00 a.m.  | Sun Nov 16, 4:00 a.m.  | 120         | Scheduled Maintenance: operating system patches. Excluded.        |
| RATE        | Tue Nov 4, 6:20 a.m.   | Tue Nov 4, 6:30 a.m.   | 10          | Tariff table load locked the rate tables. Load moved to 2:30 a.m. |
| PICKUP      | Thu Nov 13, 3:40 p.m.  | Thu Nov 13, 3:55 p.m.  | 15          | Dispatch system link dropped and was restarted.                   |
| DOCS        | Sat Nov 22, 11:05 a.m. | Sat Nov 22, 11:25 a.m. | 20          | Image archive server ran out of connections. Limit raised.        |

#### 4. Missed levels

None.

#### 5. Response Time trend

| **Service** | **Level** | **September** | **October** | **November** |
|-------------|-----------|---------------|-------------|--------------|
| RATE        | 800 ms    | 604 ms        | 619 ms      | 612 ms       |
| TRACK       | 600 ms    | 421 ms        | 458 ms      | 499 ms       |
| PICKUP      | 1,000 ms  | 751 ms        | 738 ms      | 742 ms       |
| DOCS        | 2,500 ms  | 1,588 ms      | 1,642 ms    | 1,610 ms     |

(picture)

Tracking reads a shipment event table that grew from 212 million to 231 million rows between September 1 and November 30. Nothing has been archived since the table was last trimmed in 2023. The other three Services are steady.

#### 6. Credits

None due for November.

Questions: apisupport@sevenmtnsfreight.com. The workbook sent with this report shows how each figure was calculated.

## change\_incident\_log\_2025-12.xlsx

[Open the file](inputs/change_incident_log_2025-12.xlsx) · Excel workbook, 11 KB

**Sheet: Changes**

| Change | Type | System | Planned start | Planned end | Actual start | Actual end | Customer notice sent | Status | Owner | Description and notes |
|---|---|---|---|---|---|---|---|---|---|---|
| CHG-4402 | Normal | Customer portal | 2025-12-03 18:00 | 2025-12-03 19:00 | 2025-12-03 18:02 | 2025-12-03 18:31 |   | Closed - successful | Ruth Hayes | Portal 25.12.0. Shipment list paging and label text. Web portal only, no API code. |
| CHG-4409 | Standard | Fuel surcharge | 2025-12-01 05:00 | 2025-12-01 05:15 | 2025-12-01 05:00 | 2025-12-01 05:04 |   | Closed - successful | Alexis Salazar | Weekly fuel surcharge table. Repeats every Monday 05:00 (12/8, 12/15, 12/22, 12/29 all ran clean). |
| CHG-4418 | Maintenance | All API services | 2025-12-07 02:00 | 2025-12-07 04:00 | 2025-12-07 02:03 | 2025-12-07 03:37 | 2025-11-24 09:15 | Closed - successful | Noah Hussain | December OS patches, rate01-03, app01-02, db01. All API services down during reboots. |
| CHG-4431 | Normal | Rating service | 2025-12-09 20:00 | 2025-12-09 20:45 | 2025-12-09 20:00 | 2025-12-09 20:38 |   | Closed - successful | Alexis Salazar | Rating 25.12.0 to rate01-03, rolling, no outage. Keeps customer accessorial rules in memory instead of reading them for each quote. Regression and smoke tests passed 12/8. Load test 12/8 ran 45 min, passed. |
| CHG-4435 | Standard | API gateway | 2025-12-10 06:30 | 2025-12-10 06:45 | 2025-12-10 06:30 | 2025-12-10 06:36 |   | Closed - successful | Noah Hussain | Gateway TLS certificate renewal. |
| CHG-4440 | Maintenance | All API services | 2025-12-21 02:00 | 2025-12-21 04:00 | 2025-12-21 02:02 | 2025-12-21 04:23 | 2025-12-11 10:40 | Closed - ran over | Noah Hussain | Storage controller firmware on db01 and image archive. Second controller failed its first firmware check and had to be reloaded and rebooted. Services back 04:23. |
| CHG-4444 | Emergency | Rating service | 2025-12-15 22:00 | 2025-12-15 22:15 | 2025-12-15 22:01 | 2025-12-15 22:10 |   | Closed - successful | Noah Hussain | Nightly rolling restart of rate01-03 at 22:00 until PRB-0318 is fixed. Ran 12/15 and 12/16, no outage. Ended with CHG-4449. |
| CHG-4449 | Emergency | Rating service | 2025-12-17 21:00 | 2025-12-17 21:30 | 2025-12-17 21:00 | 2025-12-17 21:15 |   | Closed - successful | Alexis Salazar | Rating 25.12.1 to rate01-03, rolling, no outage. Accessorial rule store limited to 5,000 entries, entries expire after 30 min. 36-hour soak test in staging 12/16-12/17: heap level at 44-49%. |
| CHG-4452 | Freeze | All | 2025-12-22 | 2026-01-02 23:59 |   |   |   | Closed | Ruth Hayes | Year-end change freeze. Standard changes only. |
| CHG-4463 | Normal | Rating service | 2026-01-13 20:00 | 2026-01-13 20:45 |   |   |   | Approved | Alexis Salazar | Rating 26.01.0. General rate increase tables. 48-hour soak test started 1/5 per PRB-0318. |
| CHG-4471 | Maintenance | Shipment tracking | 2026-01-18 01:30 | 2026-01-18 04:30 |   |   |   | Approved | Thomas Gonzalez | Archive shipment events older than 24 months, about 41% of the table, and rebuild indexes. Customer notice goes out 1/8. Rehearsed on a full copy in staging 12/18: ran 2 h 10 min. Tracking p95 in staging went from 538 ms to 352 ms. |

**Sheet: Incidents**

| Incident | Opened | Restored | Sev | Service | Source | Summary | Work notes | Linked |
|---|---|---|---|---|---|---|---|---|
| INC-20868 | 2025-12-02 08:14 | 2025-12-02 09:02 | 4 | Portal | Customer | Cannot reset portal password | Keystone Millwork. Account unlocked. |   |
| INC-20871 | 2025-12-03 09:41 | 2025-12-03 09:53 | 2 | PICKUP | Monitor | Pickup requests failing for all customers | Message queue to dispatch system stopped after a malformed message. Message removed, queue restarted 09:53. Malformed messages now go to a reject queue. |   |
| INC-20880 | 2025-12-05 14:20 | 2025-12-05 14:20 | 4 | TRACK | Customer | PRO not found | Bowerston Tile. PRO keyed wrong. No fault. |   |
| INC-20893 | 2025-12-09 00:36 | 2025-12-09 00:40 | 4 | TRACK | Monitor | Single failed check | Cleared on next check. Closed, no action. |   |
| INC-20911 | 2025-12-11 15:22 | 2025-12-12 13:48 | 3 | RATE | Customer | Whitmer &amp; Dale report slow freight quotes at checkout | Confirmed slow on all three rating servers. 12/11 16:40 raised to rating team. Merged into INC-20917. | INC-20917 |
| INC-20917 | 2025-12-12 13:11 | 2025-12-12 13:48 | 1 | RATE | Monitor | Rate Quote down for all customers | Rating processes on rate01-03 ran out of memory within a few minutes of each other. Restarted, service back 13:48. Memory alert is set at 95% and fired at 10:40. PRB-0318 opened. | PRB-0318 |
| INC-20926 | 2025-12-15 10:21 | 2025-12-15 10:48 | 1 | RATE | Monitor | Rate Quote down for all customers | Same failure as INC-20917. Restarted, service back 10:48. Nightly restart put in under CHG-4444. | PRB-0318 |
| INC-20938 | 2025-12-18 11:05 | 2025-12-18 11:50 | 4 | EDI | Customer | 214 status file late | Juniata Pump &amp; Valve. Customer mailbox full. |   |
| INC-20941 | 2025-12-19 14:36 | 2025-12-19 14:43 | 3 | DOCS | Monitor | Document images timing out | Image archive share dropped from app01 and app02 during a network switch port reset. Share remounted 14:43. Automatic remount added 12/19. |   |
| INC-20945 | 2025-12-21 04:05 | 2025-12-21 04:23 | 2 | All API | Monitor | API services still down after maintenance | See CHG-4440. Later controller updates will be done one per maintenance window. | CHG-4440 |
| INC-20952 | 2025-12-30 10:26 | 2025-12-30 10:30 | 4 | DOCS | Monitor | Single failed check | Cleared on next check. Closed, no action. |   |

**Sheet: Problems**

| Problem | Opened | Status | Owner | Root cause | Action | Action owner | Due | Action status |
|---|---|---|---|---|---|---|---|---|
| PRB-0318 | 2025-12-12 15:30 | Open - monitoring | Alexis Salazar | Rating 25.12.0 kept every customer accessorial rule set it read in memory and never released any. Memory filled over about three days. Garbage collection slowed every quote as memory ran short, then the process failed. The 45-minute load test was too short to show it. | Limit the rule store and expire entries (rating 25.12.1, CHG-4449) | Alexis Salazar | 2025-12-17 | Done 12/17 |
| PRB-0318 |   |   |   |   | Add a rating memory alert at 75%, paging on-call | Noah Hussain | 2025-12-19 | Done 12/18 |
| PRB-0318 |   |   |   |   | Add a Rate Quote response time alert: p95 over 800 ms for 15 minutes, paging on-call | Noah Hussain | 2026-01-16 | In progress |
| PRB-0318 |   |   |   |   | 48-hour soak test before every rating release | Josiah Papadakis | 2026-01-05 | In place, first used for CHG-4463 |
| PRB-0301 | 2025-11-24 10:00 | Open | Thomas Gonzalez | Tracking slows as the shipment event table grows. 238 million rows on 12/31. | Archive events older than 24 months (CHG-4471) | Thomas Gonzalez | 2026-01-18 | Approved |
| PRB-0301 |   |   |   |   | Archive monthly from February so the table stays at 24 months | Thomas Gonzalez | 2026-02-15 | Approved |

## export\_notes.txt

[Open the file](inputs/export_notes.txt) · text, 1 KB

```
DECEMBER 2025 EXPORTS - WHITMER & DALE (WDF)
Noah Hussain, 5 January 2026

All times are Eastern. Month runs 2025-12-01 00:00 to 2025-12-31 23:59.

wdf_requests_2025-12.csv
  Every request on the WDF production key, from the gateway log. Test key left out.
  req_id      gateway number. Shared by all customers, so WDF numbers skip.
  received    when the gateway got the request
  service     RATE, TRACK, PICKUP, DOCS
  status      HTTP status sent back. 201 = pickup created.
  elapsed_ms  received to last byte sent. The gateway gives up at 10,000 ms
              and sends 504.
  host        server that took it. "-" = none up (maintenance).

synthetic_checks_2025-12.csv
  Five-minute checks, one column per service. 200 = passed. 503 or TMO
  (timed out) = failed.

host_metrics_2025-12.csv
  Hourly. rate01-03 run Rate Quote. app01-02 run the other three. db01 is
  the database.
  cpu_avg_pct, heap_avg_pct, heap_peak_pct   percent of limit
  gc_ms_per_min   garbage collection pause per minute, averaged over the hour
  db_read_ms      average database read time, db01 only
  Hours when servers were down for maintenance have no row.

change_incident_log_2025-12.xlsx
  From the service desk, as of this morning. Covers December, plus January
  changes already approved. Includes tickets for other customers.

Also here: Exhibit C and the November report as sent.
```

## host\_metrics\_2025-12.csv

[Open the file](inputs/host_metrics_2025-12.csv) · CSV table, 176 KB

| hour | host | cpu\_avg\_pct | heap\_avg\_pct | heap\_peak\_pct | gc\_ms\_per\_min | db\_read\_ms |
|---|---|---|---|---|---|---|
| 2025-12-01 00:00 | rate01 | 18.2 | 42.0 | 42.2 | 7 |   |
| 2025-12-01 00:00 | rate02 | 19.0 | 43.0 | 43.2 | 7 |   |
| 2025-12-01 00:00 | rate03 | 17.8 | 42.2 | 42.4 | 7 |   |
| 2025-12-01 00:00 | app01 | 11.9 | 47.9 | 50.3 | 6 |   |
| 2025-12-01 00:00 | app02 | 14.2 | 49.5 | 51.4 | 6 |   |
| 2025-12-01 00:00 | db01 | 24.3 |   |   |   | 6.2 |
| 2025-12-01 01:00 | rate01 | 15.1 | 42.5 | 43.8 | 7 |   |
| 2025-12-01 01:00 | rate02 | 15.6 | 41.9 | 42.6 | 7 |   |
| 2025-12-01 01:00 | rate03 | 17.0 | 41.5 | 41.7 | 7 |   |
| 2025-12-01 01:00 | app01 | 14.2 | 48.8 | 51.9 | 6 |   |
| 2025-12-01 01:00 | app02 | 14.2 | 47.5 | 50.8 | 5 |   |
| 2025-12-01 01:00 | db01 | 22.4 |   |   |   | 6.7 |
| 2025-12-01 02:00 | rate01 | 17.1 | 41.7 | 41.9 | 6 |   |
| 2025-12-01 02:00 | rate02 | 16.9 | 42.3 | 42.5 | 6 |   |
| 2025-12-01 02:00 | rate03 | 18.3 | 42.7 | 43.2 | 6 |   |
| 2025-12-01 02:00 | app01 | 12.9 | 47.5 | 50.3 | 5 |   |
| 2025-12-01 02:00 | app02 | 13.3 | 48.0 | 50.3 | 6 |   |
| 2025-12-01 02:00 | db01 | 20.8 |   |   |   | 6.3 |
| 2025-12-01 03:00 | rate01 | 20.8 | 42.1 | 43.0 | 6 |   |
| 2025-12-01 03:00 | rate02 | 17.9 | 41.4 | 42.8 | 6 |   |
| 2025-12-01 03:00 | rate03 | 13.8 | 42.5 | 42.7 | 6 |   |
| 2025-12-01 03:00 | app01 | 10.7 | 47.9 | 51.5 | 5 |   |
| 2025-12-01 03:00 | app02 | 16.5 | 49.3 | 50.3 | 6 |   |
| 2025-12-01 03:00 | db01 | 21.5 |   |   |   | 6.0 |
| 2025-12-01 04:00 | rate01 | 17.7 | 41.5 | 43.9 | 7 |   |
| 2025-12-01 04:00 | rate02 | 13.8 | 42.2 | 42.4 | 7 |   |
| 2025-12-01 04:00 | rate03 | 20.5 | 43.0 | 43.2 | 7 |   |
| 2025-12-01 04:00 | app01 | 14.6 | 48.1 | 50.7 | 5 |   |
| 2025-12-01 04:00 | app02 | 13.3 | 47.9 | 51.7 | 6 |   |
| 2025-12-01 04:00 | db01 | 22.9 |   |   |   | 6.3 |
| 2025-12-01 05:00 | rate01 | 19.3 | 43.2 | 44.0 | 7 |   |
| 2025-12-01 05:00 | rate02 | 21.9 | 43.6 | 45.1 | 7 |   |
| 2025-12-01 05:00 | rate03 | 17.9 | 43.9 | 44.6 | 7 |   |
| 2025-12-01 05:00 | app01 | 11.9 | 47.9 | 51.8 | 6 |   |
| 2025-12-01 05:00 | app02 | 16.0 | 48.3 | 50.7 | 6 |   |
| 2025-12-01 05:00 | db01 | 24.3 |   |   |   | 6.6 |
| 2025-12-01 06:00 | rate01 | 27.9 | 45.5 | 45.7 | 7 |   |
| 2025-12-01 06:00 | rate02 | 26.5 | 43.7 | 45.2 | 7 |   |
| 2025-12-01 06:00 | rate03 | 21.9 | 45.2 | 46.2 | 7 |   |
| 2025-12-01 06:00 | app01 | 20.2 | 48.6 | 53.9 | 6 |   |
| 2025-12-01 06:00 | app02 | 15.2 | 49.9 | 52.5 | 7 |   |
| 2025-12-01 06:00 | db01 | 29.0 |   |   |   | 6.7 |
| 2025-12-01 07:00 | rate01 | 29.0 | 46.0 | 47.0 | 8 |   |
| 2025-12-01 07:00 | rate02 | 29.3 | 45.9 | 46.1 | 8 |   |
| 2025-12-01 07:00 | rate03 | 28.2 | 45.9 | 48.2 | 8 |   |
| 2025-12-01 07:00 | app01 | 23.8 | 50.0 | 53.5 | 7 |   |
| 2025-12-01 07:00 | app02 | 22.7 | 50.2 | 53.9 | 7 |   |
| 2025-12-01 07:00 | db01 | 33.8 |   |   |   | 6.9 |
| 2025-12-01 08:00 | rate01 | 34.4 | 46.6 | 46.8 | 9 |   |
| 2025-12-01 08:00 | rate02 | 35.3 | 46.7 | 48.6 | 9 |   |
| 2025-12-01 08:00 | rate03 | 34.0 | 46.3 | 47.4 | 9 |   |
| 2025-12-01 08:00 | app01 | 30.4 | 52.8 | 56.0 | 8 |   |
| 2025-12-01 08:00 | app02 | 29.5 | 52.9 | 55.6 | 8 |   |
| 2025-12-01 08:00 | db01 | 37.9 |   |   |   | 7.2 |
| 2025-12-01 09:00 | rate01 | 34.8 | 46.9 | 47.1 | 10 |   |
| 2025-12-01 09:00 | rate02 | 38.0 | 47.0 | 47.5 | 10 |   |
| 2025-12-01 09:00 | rate03 | 38.1 | 46.5 | 46.7 | 10 |   |
| 2025-12-01 09:00 | app01 | 28.9 | 52.6 | 56.2 | 8 |   |
| 2025-12-01 09:00 | app02 | 34.9 | 53.6 | 56.2 | 9 |   |

… (4,375 more rows in the original file)

## synthetic\_checks\_2025-12.csv

[Open the file](inputs/synthetic_checks_2025-12.csv) · CSV table, 288 KB

| check\_time | RATE | TRACK | PICKUP | DOCS |
|---|---|---|---|---|
| 2025-12-01 00:00 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:05 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:10 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:15 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:20 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:25 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:30 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:35 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:40 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:45 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:50 | 200 | 200 | 200 | 200 |
| 2025-12-01 00:55 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:00 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:05 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:10 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:15 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:20 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:25 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:30 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:35 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:40 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:45 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:50 | 200 | 200 | 200 | 200 |
| 2025-12-01 01:55 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:00 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:05 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:10 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:15 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:20 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:25 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:30 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:35 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:40 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:45 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:50 | 200 | 200 | 200 | 200 |
| 2025-12-01 02:55 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:00 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:05 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:10 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:15 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:20 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:25 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:30 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:35 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:40 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:45 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:50 | 200 | 200 | 200 | 200 |
| 2025-12-01 03:55 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:00 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:05 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:10 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:15 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:20 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:25 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:30 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:35 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:40 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:45 | 200 | 200 | 200 | 200 |
| 2025-12-01 04:50 | 200 | 200 | 200 | 200 |

… (8,869 more rows in the original file)

## wdf\_requests\_2025-12.csv

[Open the file](inputs/wdf_requests_2025-12.csv) · CSV table, 1.9 MB

| req\_id | received | service | status | elapsed\_ms | host |
|---|---|---|---|---|---|
| 48210020 | 2025-12-01 00:01:07 | TRACK | 200 | 166 | app02 |
| 48210057 | 2025-12-01 00:01:53 | RATE | 200 | 329 | rate02 |
| 48210093 | 2025-12-01 00:05:44 | TRACK | 200 | 324 | app01 |
| 48210111 | 2025-12-01 00:07:50 | RATE | 200 | 246 | rate02 |
| 48210135 | 2025-12-01 00:10:55 | TRACK | 200 | 163 | app01 |
| 48210143 | 2025-12-01 00:11:07 | RATE | 200 | 205 | rate03 |
| 48210168 | 2025-12-01 00:14:46 | RATE | 200 | 419 | rate02 |
| 48210174 | 2025-12-01 00:14:55 | RATE | 200 | 374 | rate02 |
| 48210213 | 2025-12-01 00:16:17 | TRACK | 200 | 223 | app01 |
| 48210238 | 2025-12-01 00:17:33 | RATE | 200 | 412 | rate03 |
| 48210256 | 2025-12-01 00:18:24 | RATE | 200 | 207 | rate02 |
| 48210259 | 2025-12-01 00:21:47 | TRACK | 200 | 329 | app02 |
| 48210287 | 2025-12-01 00:26:41 | TRACK | 200 | 246 | app01 |
| 48210319 | 2025-12-01 00:28:49 | RATE | 200 | 241 | rate02 |
| 48210322 | 2025-12-01 00:31:23 | RATE | 200 | 318 | rate03 |
| 48210358 | 2025-12-01 00:31:32 | RATE | 200 | 304 | rate02 |
| 48210386 | 2025-12-01 00:32:15 | TRACK | 200 | 247 | app02 |
| 48210390 | 2025-12-01 00:32:39 | RATE | 200 | 232 | rate01 |
| 48210400 | 2025-12-01 00:32:54 | RATE | 200 | 458 | rate01 |
| 48210418 | 2025-12-01 00:36:02 | RATE | 200 | 323 | rate02 |
| 48210422 | 2025-12-01 00:38:50 | TRACK | 200 | 276 | app01 |
| 48210451 | 2025-12-01 00:39:19 | RATE | 200 | 157 | rate02 |
| 48210467 | 2025-12-01 00:39:49 | TRACK | 200 | 181 | app01 |
| 48210497 | 2025-12-01 00:42:51 | RATE | 200 | 556 | rate01 |
| 48210510 | 2025-12-01 00:43:35 | RATE | 200 | 267 | rate02 |
| 48210547 | 2025-12-01 00:43:37 | RATE | 200 | 554 | rate02 |
| 48210557 | 2025-12-01 00:44:31 | TRACK | 200 | 251 | app01 |
| 48210570 | 2025-12-01 00:45:33 | RATE | 200 | 232 | rate02 |
| 48210599 | 2025-12-01 00:47:21 | RATE | 200 | 211 | rate02 |
| 48210606 | 2025-12-01 00:50:59 | TRACK | 200 | 273 | app01 |
| 48210623 | 2025-12-01 00:52:06 | RATE | 200 | 330 | rate03 |
| 48210658 | 2025-12-01 00:52:28 | RATE | 200 | 555 | rate01 |
| 48210682 | 2025-12-01 00:54:13 | TRACK | 200 | 664 | app02 |
| 48210707 | 2025-12-01 00:57:50 | RATE | 200 | 343 | rate01 |
| 48210731 | 2025-12-01 00:57:58 | TRACK | 200 | 462 | app01 |
| 48210767 | 2025-12-01 00:58:06 | RATE | 200 | 325 | rate02 |
| 48210772 | 2025-12-01 00:59:44 | RATE | 200 | 485 | rate03 |
| 48210807 | 2025-12-01 01:00:08 | TRACK | 200 | 455 | app01 |
| 48210846 | 2025-12-01 01:00:37 | RATE | 200 | 369 | rate03 |
| 48210857 | 2025-12-01 01:07:07 | TRACK | 200 | 404 | app01 |
| 48210892 | 2025-12-01 01:08:15 | TRACK | 200 | 270 | app01 |
| 48210917 | 2025-12-01 01:15:08 | RATE | 200 | 475 | rate02 |
| 48210923 | 2025-12-01 01:15:18 | TRACK | 200 | 229 | app01 |
| 48210926 | 2025-12-01 01:18:38 | RATE | 200 | 226 | rate01 |
| 48210937 | 2025-12-01 01:18:45 | RATE | 200 | 256 | rate03 |
| 48210973 | 2025-12-01 01:20:53 | RATE | 200 | 355 | rate02 |
| 48211001 | 2025-12-01 01:20:56 | RATE | 200 | 288 | rate01 |
| 48211017 | 2025-12-01 01:21:42 | RATE | 200 | 326 | rate01 |
| 48211037 | 2025-12-01 01:23:43 | RATE | 200 | 281 | rate03 |
| 48211065 | 2025-12-01 01:25:42 | RATE | 200 | 282 | rate03 |
| 48211098 | 2025-12-01 01:26:19 | TRACK | 200 | 561 | app02 |
| 48211132 | 2025-12-01 01:28:40 | RATE | 200 | 288 | rate02 |
| 48211150 | 2025-12-01 01:32:13 | TRACK | 200 | 278 | app02 |
| 48211186 | 2025-12-01 01:32:35 | TRACK | 200 | 135 | app02 |
| 48211189 | 2025-12-01 01:32:46 | RATE | 200 | 340 | rate03 |
| 48211197 | 2025-12-01 01:35:00 | RATE | 200 | 415 | rate01 |
| 48211221 | 2025-12-01 01:35:05 | RATE | 200 | 290 | rate03 |
| 48211252 | 2025-12-01 01:37:26 | RATE | 200 | 504 | rate02 |
| 48211263 | 2025-12-01 01:40:02 | TRACK | 200 | 263 | app01 |

… (40,378 more rows in the original file)
