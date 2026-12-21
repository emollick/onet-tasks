# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WDF\_API\_Service\_Report\_2025-12.docx

[Open the file](output/WDF_API_Service_Report_2025-12.docx) · Word document, 193 KB

To: Adaeze Friedman, Director, E-Commerce Operations, Whitmer & Dale Furniture Co.  
From: Gregory Bailey, Manager, Software Quality and Application Support, Seven Mountains Motor Freight, Inc.  
Date: January 6, 2026  
Reference: TSA-2024-0118, Exhibit C

#### 1. Summary

Rate Quote missed all three of its service levels in December, and a credit of \$290.00 is due. The other three Services met every level. In answer to your four questions:

**1. Slow rate quotes.** They started to slow on Wednesday, December 10, at about 2 p.m. It was over for good on Wednesday, December 17, at 9:15 p.m. The worst day was December 12, when 22% of your rate calls were late or failed and the service was down for 40 minutes. The cause was a memory fault in our December 9 software release, fixed on December 17. (Section 4)

**2. Calls over 3 seconds or failed.** 432 of 25,854 rate calls: 263 were answered late and 169 failed. Of the 432, 379 fell on December 11, 12, 14 and 15. (Section 4)

**3. Tracking during your sale.** Yes, it will be inside the service level, provided we complete the archive of old shipment events planned for January 18. Without that work the answer is no. (Section 5)

**4. Credit.** \$290.00, all of it on Rate Quote. (Section 6)

#### 2. Results

[TABLE]

Rate Quote missed all three levels. Service Minutes: 44,400 (44,640 less 240 of Scheduled Maintenance).

#### 3. Downtime and maintenance

| **Service** | **Start**              | **End**                | **Minutes** | **Cause**                                                                      |
|-------------|------------------------|------------------------|-------------|--------------------------------------------------------------------------------|
| All         | Sun Dec 7, 2:00 a.m.   | Sun Dec 7, 4:00 a.m.   | 120         | Scheduled Maintenance: patches                                                 |
| All         | Sun Dec 21, 2:00 a.m.  | Sun Dec 21, 4:00 a.m.  | 120         | Scheduled Maintenance: firmware                                                |
| All         | Sun Dec 21, 4:00 a.m.  | Sun Dec 21, 4:25 a.m.  | 25          | Overran: storage controller reloaded. We will now update one per window.       |
| RATE        | Fri Dec 12, 1:10 p.m.  | Fri Dec 12, 1:50 p.m.  | 40          | Rating software out of memory. Section 4.                                      |
| RATE        | Mon Dec 15, 10:20 a.m. | Mon Dec 15, 10:50 a.m. | 30          | Same fault. Section 4.                                                         |
| PICKUP      | Wed Dec 3, 9:40 a.m.   | Wed Dec 3, 9:55 a.m.   | 15          | Malformed message stopped the dispatch queue. Such messages are now set aside. |
| DOCS        | Fri Dec 19, 2:35 p.m.  | Fri Dec 19, 2:45 p.m.  | 10          | Network port reset dropped the image archive. It now reconnects by itself.     |

Total Downtime, with Scheduled Maintenance excluded: RATE 95 minutes, TRACK 25, PICKUP 40, DOCS 35.

#### 4. Missed levels: Rate Quote

**When.** Quotes began to slow at about 2 p.m. on December 10 and hourly Response Time stayed over 800 ms from 6 p.m. Restarting the service after the December 12 outage cleared the problem for less than a day; it was back by noon on December 13. After the second outage, on December 15, we restarted the service each night until the permanent fix went in at 9:15 p.m. on December 17. From then to December 31 Response Time was 614 ms, the same as before the release.

**Cause.** The rating software we released on the evening of December 9 kept every accessorial rule it read in memory and never released any. Over about three days memory filled, quotes slowed, and then the service stopped. Our load test ran 45 minutes, too short to show this, and our memory alert was set too high to give useful warning.

(picture: Bar chart of daily Rate Quote Response Time in December. December 10 to 15 are over the 800 ms level, peaking at 3,974 ms on December 12.)

| **Day**       | **Rate calls** | **Response Time** | **Error Rate** | **Answered after 3 s** | **Failed** | **Late or failed** | **What happened**         |
|---------------|----------------|-------------------|----------------|------------------------|------------|--------------------|---------------------------|
| Wed Dec 10    | 818            | 873 ms            | 0.371%         | 0                      | 3          | 3                  | Slowing from about 2 p.m. |
| Thu Dec 11    | 808            | 2,933 ms          | 0.124%         | 37                     | 1          | 38                 | Slow all day              |
| Fri Dec 12    | 837            | 3,974 ms          | 8.193%         | 117                    | 68         | 185                | Slow, then down 40 min    |
| Sat Dec 13    | 776            | 1,150 ms          | 0.000%         | 0                      | 0          | 0                  | Slow again from noon      |
| Sun Dec 14    | 876            | 3,150 ms          | 0.000%         | 57                     | 0          | 57                 | Slow all day              |
| Mon Dec 15    | 842            | 3,223 ms          | 5.629%         | 52                     | 47         | 99                 | Slow, then down 30 min    |
| Tue Dec 16    | 890            | 724 ms            | 0.114%         | 0                      | 1          | 1                  | Nightly restart holding   |
| Wed Dec 17    | 811            | 723 ms            | 0.125%         | 0                      | 1          | 1                  | Fixed at 9:15 p.m.        |
| Other 23 days | 19,196         | 587-649 ms        | 0.095%         | 0                      | 48         | 48                 | See below                 |
| **December**  | **25,854**     | **1,477 ms**      | **0.544%**     | **263**                | **169**    | **432**            |                           |

Shaded days were over the 800 ms level. Of the 48 failures on other days, 30 came during Scheduled Maintenance (17 on December 7, 13 on December 21) and 18 were scattered, one or two a day. Error Rate leaves out the 30, as Exhibit C requires.

**For sizing lost orders.** These are counts of calls, not shoppers; one shopper can make several. A call that failed after a long wait is counted once, as failed. We time calls at our gateway, so travel time to your site is not included: another 56 calls took 2.8 to 3.0 seconds and may have passed 3 seconds at your end. We also left out 277 calls refused for a problem in the request. The workbook lists every call with its time.

**So it does not come back:**

| **Action**                                                  | **Status**                             |
|-------------------------------------------------------------|----------------------------------------|
| Limit the rules kept in memory; clear each after 30 minutes | Done December 17. Memory normal since. |
| Alert on-call staff at 75% of rating memory (was 95%)       | Done December 18                       |
| Run a 48-hour test before every rating release              | In place. First test began January 5   |
| Alert on-call staff when quotes pass 800 ms for 15 minutes  | In progress, due January 16            |

#### 5. Response Time trend

| **Service** | **Level** | **Sep**  | **Oct**  | **Nov**  | **Dec**  | **Jan trend** | **Feb trend** | **Mar trend** |
|-------------|-----------|----------|----------|----------|----------|---------------|---------------|---------------|
| RATE        | 800 ms    | 604 ms   | 619 ms   | 612 ms   | 1,477 ms | 1,481 ms      | 1,742 ms      | 2,003 ms      |
| TRACK       | 600 ms    | 421 ms   | 458 ms   | 499 ms   | 545 ms   | 584 ms        | 625 ms        | 667 ms        |
| PICKUP      | 1,000 ms  | 751 ms   | 738 ms   | 742 ms   | 767 ms   | 763 ms        | 768 ms        | 773 ms        |
| DOCS        | 2,500 ms  | 1,588 ms | 1,642 ms | 1,610 ms | 1,594 ms | 1,605 ms      | 1,604 ms      | 1,602 ms      |

Trend figures are the straight line through September to December that Exhibit C asks for. RATE and TRACK go over their levels on it. RATE does so only because of the December fault; from the fix to December 31 it ran at 614 ms. PICKUP and DOCS are steady.

(picture: Two charts. Left: Response Time as a percent of the service level for all four Services, September to December. Right: tracking rising from 421 ms in September to 545 ms in December, reaching 625 ms in February without the archive and about 410 ms with it.)

**Will tracking be inside 600 ms on February 12-16? Yes, provided the January 18 archive is completed.** Tracking slows as the shipment event table grows, and nothing has been archived since 2023.

- **Without the archive:** tracking reaches about 625 ms in February, over the level.

- **With it:** about 410 ms. The archive removes events older than 24 months, about 41% of the table. On a full copy in our test system on December 18 it cut Response Time by 35%, from 538 ms to 352 ms. A cut of just over 4% would keep February inside the level.

- **What we have not tested:** sale-level traffic on the smaller table. Busy days in December were no slower than quiet ones.

The work is planned for Sunday, January 18, 1:30 to 4:30 a.m. Formal notice is scheduled for January 8. We will send you the measured result by January 23. Archiving will then run monthly to hold the table at 24 months.

#### 6. Credits

| **Service** | **Monthly fee** | **Availability** | **Response Time** | **Error Rate** | **Total** | **Credit**   |
|-------------|-----------------|------------------|-------------------|----------------|-----------|--------------|
| RATE        | \$1,450.00      | 5%               | 10%               | 5%             | 20%       | \$290.00     |
| TRACK       | \$900.00        | None             | None              | None           | None      | \$0.00       |
| PICKUP      | \$600.00        | None             | None              | None           | None      | \$0.00       |
| DOCS        | \$450.00        | None             | None              | None           | None      | \$0.00       |
| **Total**   |                 |                  |                   |                |           | **\$290.00** |

The credit is under the 25% cap and will be on your January invoice.

Questions: apisupport@sevenmtnsfreight.com. The workbook sent with this report shows how each figure was calculated.

## WDF\_API\_Service\_Workbook\_2025-12.xlsx

[Open the file](output/WDF_API_Service_Workbook_2025-12.xlsx) · Excel workbook, 4.1 MB

**Sheet: Summary**

| API Service Report workbook: December 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Whitmer &amp; Dale Furniture Co., TSA-2024-0118 Exhibit C. Every figure here is a formula that reads the sheets behind it. |   |   |   |   |   |   |   |
| Service | Availability | Response Time | Level | Error Rate | Measured Requests | Result | Credit due |
| Rate Quote (RATE) | 0.9979 | 1477 | 800 | 0.0054 | 25542 | Missed 3 of 3 | 290 |
| Shipment Tracking (TRACK) | 0.9994 | 545 | 600 | 0.0009 | 11617 | Met | 0 |
| Pickup Request (PICKUP) | 0.9991 | 767 | 1000 | 0.0008 | 1230 | Met | 0 |
| Document Retrieval (DOCS) | 0.9992 | 1594 | 2500 | 0.0015 | 1304 | Met | 0 |
| Total |   |   |   |   | 39693 |   | 290 |
| Levels: Availability at least 99.90%, Error Rate no more than 0.50%. |   |   |   |   |   |   |   |
| Your questions | Answer |   |   |   |   |   | Sheet |
| 1. Slow quotes: first slow hour | Wed Dec 10, 2:00 PM |   |   |   |   |   | RATE by hour |
| 1. Slow quotes: over for good | Wed Dec 17, 9:15 PM, when the fix went in |   |   |   |   |   | RATE by hour |
| 1. Worst day | Fri Dec 12, Response Time 3,974 ms |   |   |   |   |   | RATE by day |
| 2. Rate calls over 3 s or failed | 432 of 25,854: 263 answered late, 169 failed |   |   |   |   |   | RATE over 3 s |
| 2. On Dec 11, 12, 14 and 15 | 379 of them |   |   |   |   |   | RATE over 3 s |
| 3. Tracking in February | With the January 18 archive: about 409 ms. Without it: 625 ms. Level: 600 ms |   |   |   |   |   | Trend |
| 4. Credit | \$290.00, all Rate Quote |   |   |   |   |   | Credits |

**Sheet: Levels**

| Exhibit C inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Typed in from Exhibit C and the maintenance notices. Shaded cells are inputs; everything else in the workbook is calculated from them and the raw data. |   |   |   |   |   |
| Service | Code | Availability, at least | Response Time, max (ms) | Error Rate, max | Monthly fee |
| Rate Quote | RATE | 0.999 | 800 | 0.005 | 1450 |
| Shipment Tracking | TRACK | 0.999 | 600 | 0.005 | 900 |
| Pickup Request | PICKUP | 0.999 | 1000 | 0.005 | 600 |
| Document Retrieval | DOCS | 0.999 | 2500 | 0.005 | 450 |
| Month | Value |   |   |   |   |
| First day | 2025-12-01 |   |   |   |   |
| First day of next month | 2026-01-01 |   |   |   |   |
| Minutes in the month | 44640 |   |   |   |   |
| Less Scheduled Maintenance | 240 |   |   |   |   |
| Service Minutes | 44400 |   |   |   |   |
| Scheduled Maintenance | Announced start | Announced end | Minutes | Notice sent | Work finished |
| Operating system patches | 2025-12-07 02:00 | 2025-12-07 04:00 | 120 | 2025-11-24 09:15 | 2025-12-07 03:37 |
| Storage firmware | 2025-12-21 02:00 | 2025-12-21 04:00 | 120 | 2025-12-11 10:40 | 2025-12-21 04:23 |
| Both windows meet C-4: Sunday, between 1:00 and 5:00 a.m., more than five business days of notice, and 240 minutes in the month against a limit of 360. The whole announced period is excluded even where work finished early. Time after the announced end on December 21 counts as Downtime. |   |   |   |   |   |
| Other inputs | Value |   |   |   |   |
| Checkout limit (ms) | 3000 |   |   |   |   |
| Credit cap, share of fee | 0.25 |   |   |   |   |
| Percentile | 0.95 |   |   |   |   |

**Sheet: Downtime**

| Downtime and availability (C-3(a)) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every run of failed five-minute checks in December. Downtime needs two or more in a row; minutes inside Scheduled Maintenance are taken off. |   |   |   |   |   |   |   |
| Service | First failed check | Next successful check | Failed checks | Minutes | In Scheduled Maintenance | Downtime minutes | Cause |
| RATE | 2025-12-04 03:15 | 2025-12-04 03:20 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| RATE | 2025-12-07 02:05 | 2025-12-07 03:40 | 19 | 95 | 95 | 0 | Scheduled Maintenance: operating system patches. Excluded. |
| RATE | 2025-12-11 19:40 | 2025-12-11 19:45 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| RATE | 2025-12-12 11:55 | 2025-12-12 12:00 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| RATE | 2025-12-12 13:10 | 2025-12-12 13:50 | 8 | 40 | 0 | 40 | Rating software ran out of memory. Restarted. |
| RATE | 2025-12-14 21:20 | 2025-12-14 21:25 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| RATE | 2025-12-15 10:20 | 2025-12-15 10:50 | 6 | 30 | 0 | 30 | Same memory fault. Restarted. |
| RATE | 2025-12-21 02:05 | 2025-12-21 04:25 | 28 | 140 | 115 | 25 | Scheduled Maintenance to 4:00 a.m. (excluded), then overrun: a storage controller failed its first firmware check and had to be reloaded. |
| RATE | 2025-12-28 06:05 | 2025-12-28 06:10 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| TRACK | 2025-12-07 02:05 | 2025-12-07 03:40 | 19 | 95 | 95 | 0 | Scheduled Maintenance: operating system patches. Excluded. |
| TRACK | 2025-12-09 00:35 | 2025-12-09 00:40 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| TRACK | 2025-12-21 02:05 | 2025-12-21 04:25 | 28 | 140 | 115 | 25 | Scheduled Maintenance to 4:00 a.m. (excluded), then overrun: a storage controller failed its first firmware check and had to be reloaded. |
| TRACK | 2025-12-23 16:10 | 2025-12-23 16:15 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| PICKUP | 2025-12-03 09:40 | 2025-12-03 09:55 | 3 | 15 | 0 | 15 | Malformed message stopped the queue to the dispatch system. |
| PICKUP | 2025-12-07 02:05 | 2025-12-07 03:40 | 19 | 95 | 95 | 0 | Scheduled Maintenance: operating system patches. Excluded. |
| PICKUP | 2025-12-16 05:50 | 2025-12-16 05:55 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| PICKUP | 2025-12-21 02:05 | 2025-12-21 04:25 | 28 | 140 | 115 | 25 | Scheduled Maintenance to 4:00 a.m. (excluded), then overrun: a storage controller failed its first firmware check and had to be reloaded. |
| DOCS | 2025-12-07 02:05 | 2025-12-07 03:40 | 19 | 95 | 95 | 0 | Scheduled Maintenance: operating system patches. Excluded. |
| DOCS | 2025-12-08 23:05 | 2025-12-08 23:10 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| DOCS | 2025-12-19 14:35 | 2025-12-19 14:45 | 2 | 10 | 0 | 10 | Image archive connection dropped during a network switch port reset. |
| DOCS | 2025-12-21 02:05 | 2025-12-21 04:25 | 28 | 140 | 115 | 25 | Scheduled Maintenance to 4:00 a.m. (excluded), then overrun: a storage controller failed its first firmware check and had to be reloaded. |
| DOCS | 2025-12-30 10:25 | 2025-12-30 10:30 | 1 | 0 | 0 | 0 | Single failed check, passed on the next one. Not Downtime. |
| Service | Downtime minutes | Service Minutes | Availability | Level | Level met? | Failed checks listed | All failed checks in the Checks sheet (must match) |
| RATE | 95 | 44400 | 0.9979 | 0.999 | Missed | 66 | 66 |
| TRACK | 25 | 44400 | 0.9994 | 0.999 | Met | 49 | 49 |
| PICKUP | 40 | 44400 | 0.9991 | 0.999 | Met | 51 | 51 |
| DOCS | 35 | 44400 | 0.9992 | 0.999 | Met | 51 | 51 |
| Service desk tickets give slightly shorter times (for example 1:11 to 1:48 p.m. on December 12 against 1:10 to 1:50 here). Under C-3(a) the checks control, so the checks are used. |   |   |   |   |   |   |   |

**Sheet: Response and errors**

| Response Time and Error Rate (C-3(b) to (d)) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Response Time is the 95th percentile, nearest-rank, over the whole month. |   |   |   |   |   |   |   |   |   |   |
| Service | All requests | In Scheduled Maintenance | Answered 4xx (excluded) | Measured Requests | Answered 2xx | Rank of 95th percentile | Response Time (ms) | Level (ms) | Answered 5xx | Error Rate |
| RATE | 25854 | 35 | 277 | 25542 | 25403 | 24133 | 1477 | 800 | 139 | 0.0054 |
| TRACK | 11969 | 16 | 336 | 11617 | 11607 | 11027 | 545 | 600 | 10 | 0.0009 |
| PICKUP | 1260 | 0 | 30 | 1230 | 1229 | 1168 | 767 | 1000 | 1 | 0.0008 |
| DOCS | 1354 | 0 | 50 | 1304 | 1302 | 1237 | 1594 | 2500 | 2 | 0.0015 |
| All | 40437 | 51 | 693 | 39693 | 39541 |   |   |   | 152 |   |
| All requests = In Scheduled Maintenance + 4xx + Measured Requests. 4xx answers are requests refused for a problem in the request, such as a PRO number that does not exist. |   |   |   |   |   |   |   |   |   |   |
| Nearest-rank: sort the answer times of all measured 2xx requests and take the one at position 95% x count, rounded up. |   |   |   |   |   |   |   |   |   |   |
| Rate Quote before, during and after the fault | From | To | Answered 2xx | Response Time (ms) |   |   |   |   |   |   |
| Before the release | 2025-12-01 | 2025-12-09 20:00 | 8204 | 614 |   |   |   |   |   |   |
| Release to fix | 2025-12-09 20:00 | 2025-12-17 21:15 | 6525 | 2787 |   |   |   |   |   |   |
| After the fix | 2025-12-17 21:15 | 2026-01-01 | 10674 | 614 |   |   |   |   |   |   |

**Sheet: RATE by day**

| Rate Quote by day (C-5(c)) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Daily figures for the Service that missed its levels. The credit is set by the whole-month figures, not these. |   |   |   |   |   |   |   |   |   |   |
| Day | Measured Requests | Answered 2xx | Median (ms) | Response Time (ms) | Over 800 ms? | Answered 5xx | Error Rate | Over 0.50%? | Downtime minutes | Availability |
| 2025-12-01 | 1134 | 1132 | 333 | 587 |   | 2 | 0.0018 |   | 0 | 1 |
| 2025-12-02 | 1069 | 1068 | 328.5 | 598 |   | 1 | 0.0009 |   | 0 | 1 |
| 2025-12-03 | 882 | 882 | 326 | 601 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-04 | 882 | 881 | 338 | 634 |   | 1 | 0.0011 |   | 0 | 1 |
| 2025-12-05 | 879 | 879 | 333 | 605 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-06 | 843 | 841 | 330 | 613 |   | 2 | 0.0024 |   | 0 | 1 |
| 2025-12-07 | 895 | 894 | 329 | 646 |   | 1 | 0.0011 |   | 0 | 1 |
| 2025-12-08 | 961 | 960 | 325.5 | 641 |   | 1 | 0.001 |   | 0 | 1 |
| 2025-12-09 | 829 | 829 | 332 | 614 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-10 | 809 | 806 | 431 | 873 | Over | 3 | 0.0037 |   | 0 | 1 |
| 2025-12-11 | 804 | 803 | 1373 | 2933 | Over | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-12 | 830 | 762 | 550 | 3974 | Over | 68 | 0.0819 | Over | 40 | 0.9722 |
| 2025-12-13 | 767 | 767 | 498 | 1150 | Over | 0 | 0 |   | 0 | 1 |
| 2025-12-14 | 867 | 867 | 1518 | 3150 | Over | 0 | 0 |   | 0 | 1 |
| 2025-12-15 | 835 | 788 | 378 | 3223 | Over | 47 | 0.0563 | Over | 30 | 0.9792 |
| 2025-12-16 | 881 | 880 | 357.5 | 724 |   | 1 | 0.0011 |   | 0 | 1 |
| 2025-12-17 | 801 | 800 | 361.5 | 723 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-18 | 815 | 814 | 341 | 593 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-19 | 822 | 821 | 329 | 600 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-20 | 766 | 766 | 336 | 623 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-21 | 826 | 824 | 332 | 620 |   | 2 | 0.0024 |   | 25 | 0.9811 |
| 2025-12-22 | 920 | 920 | 325 | 602 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-23 | 825 | 825 | 335 | 649 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-24 | 450 | 449 | 337 | 598 |   | 1 | 0.0022 |   | 0 | 1 |
| 2025-12-25 | 293 | 293 | 342 | 621 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-26 | 894 | 892 | 338 | 628 |   | 2 | 0.0022 |   | 0 | 1 |
| 2025-12-27 | 830 | 829 | 313 | 623 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-28 | 862 | 861 | 333 | 595 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-29 | 860 | 859 | 341 | 630 |   | 1 | 0.0012 |   | 0 | 1 |
| 2025-12-30 | 854 | 854 | 330 | 607 |   | 0 | 0 |   | 0 | 1 |
| 2025-12-31 | 557 | 557 | 332 | 611 |   | 0 | 0 |   | 0 | 1 |
| December | 25542 | 25403 | 355 | 1477 | Over | 139 | 0.0054 | Over | 95 | 0.9979 |
| Shaded days are over a level or had Downtime. December 21 Downtime is the maintenance overrun; its two failed calls came in those 25 minutes. Excludes requests in Scheduled Maintenance and 4xx answers. |   |   |   |   |   |   |   |   |   |   |

**Sheet: RATE over 3 s**

| Rate calls that ran past 3 seconds or failed, by day |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Counts calls, not shoppers or orders. Each call is counted once. |   |   |   |   |   |   |   |   |   |   |
| Day | Rate calls received | Answered after more than 3 s | Failed, outside Scheduled Maintenance | Failed, in Scheduled Maintenance | All failed | Over 3 s or failed | Share of the day's calls | Of the failed: gave up at 10 s (504) | Refused (400), not counted here | Answered in 2.8 to 3.0 s, not counted here |
| 2025-12-01 | 1146 | 0 | 2 | 0 | 2 | 2 | 0.0017 | 0 | 12 | 0 |
| 2025-12-02 | 1079 | 0 | 1 | 0 | 1 | 1 | 0.0009 | 0 | 10 | 0 |
| 2025-12-03 | 894 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 |
| 2025-12-04 | 894 | 0 | 1 | 0 | 1 | 1 | 0.0011 | 0 | 12 | 0 |
| 2025-12-05 | 893 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 |
| 2025-12-06 | 846 | 0 | 2 | 0 | 2 | 2 | 0.0024 | 0 | 3 | 0 |
| 2025-12-07 | 926 | 0 | 1 | 17 | 18 | 18 | 0.0194 | 0 | 9 | 0 |
| 2025-12-08 | 973 | 0 | 1 | 0 | 1 | 1 | 0.001 | 0 | 12 | 0 |
| 2025-12-09 | 835 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| 2025-12-10 | 818 | 0 | 3 | 0 | 3 | 3 | 0.0037 | 0 | 9 | 0 |
| 2025-12-11 | 808 | 37 | 1 | 0 | 1 | 38 | 0.047 | 0 | 4 | 14 |
| 2025-12-12 | 837 | 117 | 68 | 0 | 68 | 185 | 0.221 | 26 | 7 | 16 |
| 2025-12-13 | 776 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 |
| 2025-12-14 | 876 | 57 | 0 | 0 | 0 | 57 | 0.0651 | 0 | 9 | 20 |
| 2025-12-15 | 842 | 52 | 47 | 0 | 47 | 99 | 0.1176 | 13 | 7 | 6 |
| 2025-12-16 | 890 | 0 | 1 | 0 | 1 | 1 | 0.0011 | 0 | 9 | 0 |
| 2025-12-17 | 811 | 0 | 1 | 0 | 1 | 1 | 0.0012 | 0 | 10 | 0 |
| 2025-12-18 | 829 | 0 | 1 | 0 | 1 | 1 | 0.0012 | 0 | 14 | 0 |
| 2025-12-19 | 835 | 0 | 1 | 0 | 1 | 1 | 0.0012 | 0 | 13 | 0 |
| 2025-12-20 | 768 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| 2025-12-21 | 850 | 0 | 2 | 13 | 15 | 15 | 0.0176 | 0 | 11 | 0 |
| 2025-12-22 | 927 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 |
| 2025-12-23 | 833 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |
| 2025-12-24 | 453 | 0 | 1 | 0 | 1 | 1 | 0.0022 | 0 | 3 | 0 |
| 2025-12-25 | 293 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2025-12-26 | 908 | 0 | 2 | 0 | 2 | 2 | 0.0022 | 0 | 14 | 0 |
| 2025-12-27 | 841 | 0 | 1 | 0 | 1 | 1 | 0.0012 | 0 | 11 | 0 |
| 2025-12-28 | 869 | 0 | 1 | 0 | 1 | 1 | 0.0012 | 0 | 7 | 0 |
| 2025-12-29 | 876 | 0 | 1 | 0 | 1 | 1 | 0.0011 | 0 | 16 | 0 |
| 2025-12-30 | 865 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 |
| 2025-12-31 | 563 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| December | 25854 | 263 | 139 | 30 | 169 | 432 | 0.0167 | 39 | 277 | 56 |
| Dec 11, 12, 14, 15 | 3363 | 263 | 116 | 0 | 116 | 379 | 0.1127 | 39 | 27 | 56 |
| Shaded: 20 or more calls over 3 seconds or failed. |   |   |   |   |   |   |   |   |   |   |
| A call that gave up at 10 seconds is both slow and failed. It is counted once, under failed. |   |   |   |   |   |   |   |   |   |   |
| Time is measured at our gateway, from receiving the call to sending the last byte. Travel time to your site is not in it, so a call answered just under 3 seconds here may have passed 3 seconds at your checkout. Column L counts those close calls. |   |   |   |   |   |   |   |   |   |   |
| Refused calls (400) were turned down for a problem in the request, all in under 3 seconds. They are not slow calls or failures of the service, but if your checkout also drops the freight option on a refusal, add column K. |   |   |   |   |   |   |   |   |   |   |
| A shopper can make more than one rate call, so these counts are not a count of shoppers or orders. The log has no order or cart number; the Requests sheet has the time and gateway number of every call for matching to your own records. |   |   |   |   |   |   |   |   |   |   |

**Sheet: RATE by hour**

| Rate Quote by hour, December 9 to 18 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Shows when quotes slowed and recovered, with rating server memory and garbage collection from the server log. |   |   |   |   |   |   |   |   |
| Hour starting | Rate calls answered 2xx | Median (ms) | Response Time (ms) | Over 800 ms? | Over 3 s or failed | Server memory used (%) | Garbage collection (ms per minute) | Event |
| 2025-12-09 12:00 | 46 | 315.5 | 521 |   | 0 | 46.8 | 9 |   |
| 2025-12-09 13:00 | 45 | 344 | 519 |   | 0 | 46.7 | 9 |   |
| 2025-12-09 14:00 | 56 | 333.5 | 671 |   | 0 | 47.2 | 9 |   |
| 2025-12-09 15:00 | 39 | 336 | 670 |   | 0 | 45.9 | 9 |   |
| 2025-12-09 16:00 | 45 | 370 | 626 |   | 0 | 45.5 | 9 |   |
| 2025-12-09 17:00 | 64 | 350.5 | 708 |   | 0 | 45.6 | 8 |   |
| 2025-12-09 18:00 | 40 | 299 | 661 |   | 0 | 44.2 | 8 |   |
| 2025-12-09 19:00 | 50 | 290 | 536 |   | 0 | 45.3 | 8 |   |
| 2025-12-09 20:00 | 46 | 323.5 | 576 |   | 0 | 43.8 | 8 | Release 25.12.0, 8:00 to 8:38 p.m. |
| 2025-12-09 21:00 | 44 | 317.5 | 565 |   | 0 | 44.2 | 8 |   |
| 2025-12-09 22:00 | 43 | 314 | 615 |   | 0 | 43.7 | 8 |   |
| 2025-12-09 23:00 | 29 | 292 | 612 |   | 0 | 44.7 | 7 |   |
| 2025-12-10 | 13 | 412 | 766 |   | 0 | 44.7 | 7 |   |
| 2025-12-10 01:00 | 9 | 454 | 715 |   | 0 | 44.7 | 7 |   |
| 2025-12-10 02:00 | 11 | 252 | 450 |   | 0 | 45.4 | 6 |   |
| 2025-12-10 03:00 | 6 | 398 | 548 |   | 0 | 45.6 | 6 |   |
| 2025-12-10 04:00 | 5 | 315 | 489 |   | 0 | 45.4 | 7 |   |
| 2025-12-10 05:00 | 10 | 341 | 571 |   | 0 | 46.5 | 7 |   |
| 2025-12-10 06:00 | 14 | 336.5 | 500 |   | 0 | 46.6 | 7 |   |
| 2025-12-10 07:00 | 26 | 292 | 632 |   | 0 | 47.9 | 8 |   |
| 2025-12-10 08:00 | 37 | 352 | 544 |   | 0 | 49.7 | 9 |   |
| 2025-12-10 09:00 | 30 | 352 | 760 |   | 0 | 50.6 | 10 |   |
| 2025-12-10 10:00 | 37 | 381 | 644 |   | 0 | 52 | 10 |   |
| 2025-12-10 11:00 | 47 | 289 | 558 |   | 0 | 53.6 | 10 |   |
| 2025-12-10 12:00 | 66 | 328 | 620 |   | 0 | 54.9 | 9 |   |
| 2025-12-10 13:00 | 40 | 333 | 666 |   | 0 | 56.5 | 9 |   |
| 2025-12-10 14:00 | 36 | 385 | 810 | Over | 1 | 57.9 | 10 | First hour over 800 ms |
| 2025-12-10 15:00 | 44 | 448 | 807 | Over | 1 | 59.1 | 16 |   |
| 2025-12-10 16:00 | 47 | 418 | 782 |   | 0 | 60.1 | 28 |   |
| 2025-12-10 17:00 | 30 | 469 | 727 |   | 0 | 60.8 | 48 |   |
| 2025-12-10 18:00 | 54 | 495.5 | 1026 | Over | 0 | 62.3 | 66 | Over 800 ms every hour from here |
| 2025-12-10 19:00 | 43 | 488 | 873 | Over | 1 | 63.4 | 91 |   |
| 2025-12-10 20:00 | 53 | 574 | 1038 | Over | 0 | 64 | 129 |   |
| 2025-12-10 21:00 | 65 | 598 | 1166 | Over | 0 | 64.6 | 159 |   |
| 2025-12-10 22:00 | 46 | 588 | 1096 | Over | 0 | 65.7 | 189 |   |
| 2025-12-10 23:00 | 37 | 665 | 1116 | Over | 0 | 66 | 190 |   |
| 2025-12-11 | 19 | 714 | 1704 | Over | 0 | 65.4 | 208 |   |
| 2025-12-11 01:00 | 13 | 812 | 1392 | Over | 0 | 66.3 | 214 |   |
| 2025-12-11 02:00 | 6 | 843 | 1166 | Over | 0 | 66.9 | 223 |   |
| 2025-12-11 03:00 | 3 | 721 | 893 | Over | 0 | 66.6 | 247 |   |
| 2025-12-11 04:00 | 5 | 1132 | 2028 | Over | 0 | 66.6 | 276 |   |
| 2025-12-11 05:00 | 5 | 670 | 1249 | Over | 0 | 67.5 | 273 |   |
| 2025-12-11 06:00 | 17 | 738 | 1861 | Over | 0 | 68 | 338 |   |
| 2025-12-11 07:00 | 22 | 678 | 1439 | Over | 0 | 69 | 399 |   |
| 2025-12-11 08:00 | 42 | 847.5 | 1280 | Over | 0 | 70.2 | 504 |   |
| 2025-12-11 09:00 | 45 | 948 | 1921 | Over | 0 | 71.8 | 688 |   |
| 2025-12-11 10:00 | 46 | 1049 | 2047 | Over | 1 | 73 | 801 |   |
| 2025-12-11 11:00 | 54 | 1133 | 1852 | Over | 0 | 74.7 | 1047 |   |
| 2025-12-11 12:00 | 40 | 1233.5 | 2247 | Over | 0 | 75.9 | 1165 |   |
| 2025-12-11 13:00 | 40 | 1315 | 1970 | Over | 1 | 77.1 | 1340 |   |
| 2025-12-11 14:00 | 41 | 1281 | 2232 | Over | 0 | 79.3 | 1600 |   |
| 2025-12-11 15:00 | 34 | 1482 | 2326 | Over | 0 | 80.1 | 1831 | Whitmer &amp; Dale report it, 3:22 p.m. |
| 2025-12-11 16:00 | 44 | 1810 | 3124 | Over | 3 | 81.9 | 2098 |   |
| 2025-12-11 17:00 | 41 | 1728 | 2821 | Over | 2 | 82.5 | 2240 |   |
| 2025-12-11 18:00 | 44 | 1709 | 2808 | Over | 1 | 83.6 | 2346 |   |
| 2025-12-11 19:00 | 52 | 1974 | 3218 | Over | 3 | 84.7 | 2647 |   |
| 2025-12-11 20:00 | 65 | 1912 | 4282 | Over | 9 | 84.1 | 2583 |   |

… (173 more rows in the original file)

**Sheet: Trend**

| Response Time trend and tracking forecast (C-5(d)) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| September to November are from the November report. December is calculated in this workbook. |   |   |   |   |   |   |   |   |   |
| Service | Level (ms) | Sep | Oct | Nov | Dec | Jan (trend) | Feb (trend) | Mar (trend) | Over level within three months? |
| Rate Quote (RATE) | 800 | 604 | 619 | 612 | 1477 | 1481 | 1742.2 | 2003.4 | Yes |
| Shipment Tracking (TRACK) | 600 | 421 | 458 | 499 | 545 | 584 | 625.3 | 666.6 | Yes |
| Pickup Request (PICKUP) | 1000 | 751 | 738 | 742 | 767 | 762.5 | 767.7 | 772.9 | No |
| Document Retrieval (DOCS) | 2500 | 1588 | 1642 | 1610 | 1594 | 1605 | 1603.6 | 1602.2 | No |
| Month number |   | 1 | 2 | 3 | 4 | 5 | 6 | 7 |   |
| Trend months are the least-squares straight line through the four months, as C-5(d) asks. |   |   |   |   |   |   |   |   |   |
| Rate Quote is over on the straight line only because December's fault is one of the four points. From the fix on December 17 to December 31 its Response Time was back at its pre-release figure (see the Response and errors sheet). |   |   |   |   |   |   |   |   |   |
| Will tracking be inside 600 ms in February? | Value |   |   |   |   |   |   |   |   |
| Tracking level (ms) | 600 |   |   |   |   |   |   |   |   |
| February on the straight line, no archive (ms) | 625.3 |   |   |   |   |   |   |   |   |
| Staging test Dec 18: before archive (ms) | 538 |   |   |   |   |   |   |   |   |
| Staging test Dec 18: after archive (ms) | 352 |   |   |   |   |   |   |   |   |
| Cut measured in staging | 0.3457 |   |   |   |   |   |   |   |   |
| February with the same cut (ms) | 409.118 |   |   |   |   |   |   |   |   |
| Cut needed to stay at 600 ms in February | 0.0405 |   |   |   |   |   |   |   |   |
| Shipment event table (million rows) | Value |   |   |   |   |   |   |   |   |
| September 1 | 212 |   |   |   |   |   |   |   |   |
| November 30 | 231 |   |   |   |   |   |   |   |   |
| December 31 | 238 |   |   |   |   |   |   |   |   |
| After archive, about 41% removed | 140.42 |   |   |   |   |   |   |   |   |
| The archive removes shipment events older than 24 months and rebuilds the indexes. It is planned for Sunday, January 18, 1:30 to 4:30 a.m. After it the table would be well below its September 1 size. Staging is a full copy of the data but does not carry live sale traffic. |   |   |   |   |   |   |   |   |   |

**Sheet: Credits**

| Credits (C-6) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Percent of the monthly fee for each level missed, added together, capped at 25% of the fee. |   |   |   |   |   |   |   |   |
| Service | Monthly fee | Availability credit | Response Time credit | Error Rate credit | Added | After 25% cap | Level missed | Credit due |
| Rate Quote (RATE) | 1450 | 0.05 | 0.1 | 0.05 | 0.2 | 0.2 | 3 of 3 | 290 |
| Shipment Tracking (TRACK) | 900 | 0 | 0 | 0 | 0 | 0 | 0 of 3 | 0 |
| Pickup Request (PICKUP) | 600 | 0 | 0 | 0 | 0 | 0 | 0 of 3 | 0 |
| Document Retrieval (DOCS) | 450 | 0 | 0 | 0 | 0 | 0 | 0 of 3 | 0 |
| Total | 3400 |   |   |   |   |   |   | 290 |
| Rate Quote, level by level | Result | Credit band in C-6 | Percent | Amount |   |   |   |   |
| Availability | 0.9979 | Below 99.90% but at least 99.50% | 0.05 | 72.5 |   |   |   |   |
| Response Time | 1477 | Over the level by more than 50% | 0.1 | 145 |   |   |   |   |
| Error Rate | 0.0054 | Over 0.50% up to 2.00% | 0.05 | 72.5 |   |   |   |   |
| Total |   |   | 0.2 | 290 |   |   |   |   |
| 50% over the 800 ms level is 1,200 ms. The credit goes on the next monthly invoice (January). |   |   |   |   |   |   |   |   |

**Sheet: Notes**

| Sources, rules and judgments |   |
|---|---|
| Item | Detail |
| Requests | Every request on the Whitmer &amp; Dale production key, from the gateway log, December 1 00:00 to December 31 23:59 Eastern. Test key left out. |
| Checks | Five-minute checks of each Service. 8,928 checks per Service, none missing. |
| Server memory | Hourly server log for the three rating servers. |
| September to November | Response Time as stated in the November 2025 report. |
| Times | All times are Eastern. |
| Downtime | Starts at the first of two or more failed checks in a row and ends at the next successful check. A single failed check is not Downtime. |
| Maintenance overrun | On December 21 checks failed from the maintenance window through to 4:25 a.m. Downtime is counted from the announced end, 4:00 a.m., so 25 minutes for each Service. |
| Failed requests during the overrun | Requests that failed from 4:00 a.m. on December 21 are Measured Requests and count in the Error Rate (two Rate Quote, two Shipment Tracking). |
| Two counts of failed rate calls | The Error Rate uses the 139 failed calls outside Scheduled Maintenance, as C-3(b) says. The answer to question 2 uses all 169, because a checkout call that failed during maintenance still failed. |
| Identical entries | Two Rate Quote requests on December 27 at 8:07:49 a.m. have the same time and duration but different gateway numbers. Both are kept. Dropping one would not change any level, credit or late or failed count. |
| Start of the slowdown | Taken as the first hour whose Response Time passed 800 ms after the December 9 release. Two later hours that afternoon were back under 800 ms; from 6:00 p.m. it stayed over. |
| End of the slowdown | Taken as the moment the fix finished. Nightly restarts had already kept December 16 and 17 under 800 ms for the day, but the fault was still there and evening hours still passed 800 ms. |

**Sheet: Requests**

| All requests on the Whitmer &amp; Dale production key, December 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Gateway log, sorted by service then time. Columns A to E are the log; F to K are formulas. |   |   |   |   |   |   |   |   |   |   |
| req\_id | received | service | status | elapsed\_ms | day | in Scheduled Maintenance | Measured Request | Response Time ms (2xx only) | over 3 s (2xx) | failed (5xx) |
| 48210057 | 2025-12-01 00:01 | RATE | 200 | 329 | 2025-12-01 | 0 | 1 | 329 | 0 | 0 |
| 48210111 | 2025-12-01 00:07 | RATE | 200 | 246 | 2025-12-01 | 0 | 1 | 246 | 0 | 0 |
| 48210143 | 2025-12-01 00:11 | RATE | 200 | 205 | 2025-12-01 | 0 | 1 | 205 | 0 | 0 |
| 48210168 | 2025-12-01 00:14 | RATE | 200 | 419 | 2025-12-01 | 0 | 1 | 419 | 0 | 0 |
| 48210174 | 2025-12-01 00:14 | RATE | 200 | 374 | 2025-12-01 | 0 | 1 | 374 | 0 | 0 |
| 48210238 | 2025-12-01 00:17 | RATE | 200 | 412 | 2025-12-01 | 0 | 1 | 412 | 0 | 0 |
| 48210256 | 2025-12-01 00:18 | RATE | 200 | 207 | 2025-12-01 | 0 | 1 | 207 | 0 | 0 |
| 48210319 | 2025-12-01 00:28 | RATE | 200 | 241 | 2025-12-01 | 0 | 1 | 241 | 0 | 0 |
| 48210322 | 2025-12-01 00:31 | RATE | 200 | 318 | 2025-12-01 | 0 | 1 | 318 | 0 | 0 |
| 48210358 | 2025-12-01 00:31 | RATE | 200 | 304 | 2025-12-01 | 0 | 1 | 304 | 0 | 0 |
| 48210390 | 2025-12-01 00:32 | RATE | 200 | 232 | 2025-12-01 | 0 | 1 | 232 | 0 | 0 |
| 48210400 | 2025-12-01 00:32 | RATE | 200 | 458 | 2025-12-01 | 0 | 1 | 458 | 0 | 0 |
| 48210418 | 2025-12-01 00:36 | RATE | 200 | 323 | 2025-12-01 | 0 | 1 | 323 | 0 | 0 |
| 48210451 | 2025-12-01 00:39 | RATE | 200 | 157 | 2025-12-01 | 0 | 1 | 157 | 0 | 0 |
| 48210497 | 2025-12-01 00:42 | RATE | 200 | 556 | 2025-12-01 | 0 | 1 | 556 | 0 | 0 |
| 48210510 | 2025-12-01 00:43 | RATE | 200 | 267 | 2025-12-01 | 0 | 1 | 267 | 0 | 0 |
| 48210547 | 2025-12-01 00:43 | RATE | 200 | 554 | 2025-12-01 | 0 | 1 | 554 | 0 | 0 |
| 48210570 | 2025-12-01 00:45 | RATE | 200 | 232 | 2025-12-01 | 0 | 1 | 232 | 0 | 0 |
| 48210599 | 2025-12-01 00:47 | RATE | 200 | 211 | 2025-12-01 | 0 | 1 | 211 | 0 | 0 |
| 48210623 | 2025-12-01 00:52 | RATE | 200 | 330 | 2025-12-01 | 0 | 1 | 330 | 0 | 0 |
| 48210658 | 2025-12-01 00:52 | RATE | 200 | 555 | 2025-12-01 | 0 | 1 | 555 | 0 | 0 |
| 48210707 | 2025-12-01 00:57 | RATE | 200 | 343 | 2025-12-01 | 0 | 1 | 343 | 0 | 0 |
| 48210767 | 2025-12-01 00:58 | RATE | 200 | 325 | 2025-12-01 | 0 | 1 | 325 | 0 | 0 |
| 48210772 | 2025-12-01 00:59 | RATE | 200 | 485 | 2025-12-01 | 0 | 1 | 485 | 0 | 0 |
| 48210846 | 2025-12-01 01:00 | RATE | 200 | 369 | 2025-12-01 | 0 | 1 | 369 | 0 | 0 |
| 48210917 | 2025-12-01 01:15 | RATE | 200 | 475 | 2025-12-01 | 0 | 1 | 475 | 0 | 0 |
| 48210926 | 2025-12-01 01:18 | RATE | 200 | 226 | 2025-12-01 | 0 | 1 | 226 | 0 | 0 |
| 48210937 | 2025-12-01 01:18 | RATE | 200 | 256 | 2025-12-01 | 0 | 1 | 256 | 0 | 0 |
| 48210973 | 2025-12-01 01:20 | RATE | 200 | 355 | 2025-12-01 | 0 | 1 | 355 | 0 | 0 |
| 48211001 | 2025-12-01 01:20 | RATE | 200 | 288 | 2025-12-01 | 0 | 1 | 288 | 0 | 0 |
| 48211017 | 2025-12-01 01:21 | RATE | 200 | 326 | 2025-12-01 | 0 | 1 | 326 | 0 | 0 |
| 48211037 | 2025-12-01 01:23 | RATE | 200 | 281 | 2025-12-01 | 0 | 1 | 281 | 0 | 0 |
| 48211065 | 2025-12-01 01:25 | RATE | 200 | 282 | 2025-12-01 | 0 | 1 | 282 | 0 | 0 |
| 48211132 | 2025-12-01 01:28 | RATE | 200 | 288 | 2025-12-01 | 0 | 1 | 288 | 0 | 0 |
| 48211189 | 2025-12-01 01:32 | RATE | 200 | 340 | 2025-12-01 | 0 | 1 | 340 | 0 | 0 |
| 48211197 | 2025-12-01 01:35 | RATE | 200 | 415 | 2025-12-01 | 0 | 1 | 415 | 0 | 0 |
| 48211221 | 2025-12-01 01:35 | RATE | 200 | 290 | 2025-12-01 | 0 | 1 | 290 | 0 | 0 |
| 48211252 | 2025-12-01 01:37 | RATE | 200 | 504 | 2025-12-01 | 0 | 1 | 504 | 0 | 0 |
| 48211313 | 2025-12-01 01:45 | RATE | 200 | 625 | 2025-12-01 | 0 | 1 | 625 | 0 | 0 |
| 48211357 | 2025-12-01 01:54 | RATE | 200 | 383 | 2025-12-01 | 0 | 1 | 383 | 0 | 0 |
| 48211426 | 2025-12-01 02:00 | RATE | 200 | 483 | 2025-12-01 | 0 | 1 | 483 | 0 | 0 |
| 48211431 | 2025-12-01 02:05 | RATE | 200 | 217 | 2025-12-01 | 0 | 1 | 217 | 0 | 0 |
| 48211468 | 2025-12-01 02:12 | RATE | 200 | 524 | 2025-12-01 | 0 | 1 | 524 | 0 | 0 |
| 48211492 | 2025-12-01 02:16 | RATE | 200 | 517 | 2025-12-01 | 0 | 1 | 517 | 0 | 0 |
| 48211621 | 2025-12-01 02:23 | RATE | 200 | 329 | 2025-12-01 | 0 | 1 | 329 | 0 | 0 |
| 48211664 | 2025-12-01 02:32 | RATE | 200 | 355 | 2025-12-01 | 0 | 1 | 355 | 0 | 0 |
| 48211669 | 2025-12-01 02:36 | RATE | 200 | 371 | 2025-12-01 | 0 | 1 | 371 | 0 | 0 |
| 48211689 | 2025-12-01 02:38 | RATE | 200 | 497 | 2025-12-01 | 0 | 1 | 497 | 0 | 0 |
| 48211722 | 2025-12-01 02:46 | RATE | 200 | 209 | 2025-12-01 | 0 | 1 | 209 | 0 | 0 |
| 48211759 | 2025-12-01 02:52 | RATE | 200 | 317 | 2025-12-01 | 0 | 1 | 317 | 0 | 0 |
| 48211798 | 2025-12-01 02:57 | RATE | 200 | 261 | 2025-12-01 | 0 | 1 | 261 | 0 | 0 |
| 48211950 | 2025-12-01 03:13 | RATE | 200 | 371 | 2025-12-01 | 0 | 1 | 371 | 0 | 0 |
| 48211963 | 2025-12-01 03:16 | RATE | 200 | 487 | 2025-12-01 | 0 | 1 | 487 | 0 | 0 |
| 48212046 | 2025-12-01 03:29 | RATE | 200 | 479 | 2025-12-01 | 0 | 1 | 479 | 0 | 0 |
| 48212076 | 2025-12-01 03:32 | RATE | 200 | 214 | 2025-12-01 | 0 | 1 | 214 | 0 | 0 |
| 48212141 | 2025-12-01 03:40 | RATE | 200 | 330 | 2025-12-01 | 0 | 1 | 330 | 0 | 0 |
| 48212167 | 2025-12-01 03:45 | RATE | 200 | 594 | 2025-12-01 | 0 | 1 | 594 | 0 | 0 |

… (40,380 more rows in the original file)

**Sheet: Checks**

| Five-minute service checks, December 2025 |   |   |   |   |
|---|---|---|---|---|
| 200 = passed. 503 or TMO (timed out) = failed. |   |   |   |   |
| check\_time | RATE | TRACK | PICKUP | DOCS |
| 2025-12-01 | 200 | 200 | 200 | 200 |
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

… (8,871 more rows in the original file)
