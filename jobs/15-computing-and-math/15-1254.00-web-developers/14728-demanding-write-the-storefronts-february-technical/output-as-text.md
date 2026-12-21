# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TBR-2026-02\_Storefront\_Baseline.docx

[Open the file](output/TBR-2026-02_Storefront_Baseline.docx) · Word document, 384 KB

COTEAU RANCH & HOME STORES, INC.

Technical Baseline Record: Storefront

| Record              | TBR-2026-02, issued 23 February 2026 under ARB-STD-014 r5, for the ARB meeting of 24 February |
|---------------------|-----------------------------------------------------------------------------------------------|
| Reporting period    | Monday 2 February to Sunday 15 February 2026. Times are Central Time                          |
| Declared event      | Chick Days, first wave, Saturday 7 February 2026                                              |
| Prepared by         | Web development group (T. Washington). Source data: H. Wells, T. Bishop, D. Parker, A. Taylor |
| Supporting workbook | TBR-2026-02_Supporting_Workbook.xlsx. Numbers such as F3.23 refer to its sheet Figures        |

#### 1. Summary

**In normal use the storefront has ample room.** In its busiest normal hour, 20:00 to 21:00, the company’s servers answer 86 requests a second with 20 of 480 workers busy. A worker is a slot that handles one request at a time. About 4 requests in 10,000 fail.

**It failed on 7 February, and not for want of web servers.** From the opening at 08:00 until the allotment sold out at 09:07, 27 percent of all requests timed out, and 94 percent of attempts to reserve timed out or were abandoned. Every reservation must update one shared count of chicks remaining. The measurements indicate that each holds that count for about 0.6 second, most of it spent waiting for a reply from Harvest ERP. Reservations therefore pass one at a time, about 100 a minute, like customers at a single cash register. More servers lengthen the line. They do not move it faster.

| **Decision**                              | **What the measurements show**                                                                                                                                                                                                                                      | **What they support**                                                                                                                                                                                                         |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CR-2291, web tier expansion**           | **They do not support the request as submitted.** When workers were raised by a third at 08:31, reservations fell from 102 to 90 a minute. Errors ended because the chicks sold out. Option A would also need about 811 database connections where 500 are allowed. | **For 14 March: Option C**, the CDN waiting room, starting at 80 visitors a minute. It costs nothing and can be ready by 27 February. **Then Option D**, which removes the cause, released after the freeze ends on 23 March. |
| **Circuit commitment, July renewal**      | Billed use of 647 Mbps comes from the nightly backup copy to Omaha, not from visitors. Without the copy it would be about 24 Mbps.                                                                                                                                  | **Do not commit to 700 Mbps.** Change how the copy runs, confirm the result on one full month’s bill, then commit to about 50 Mbps. Cost falls from \$1,550 to about \$105 a month.                                           |
| **Browser support list, spring redesign** | Tablets are 5.0 percent of sessions, not under 1 percent. In-store kiosks take 12 percent of orders on a 2023 browser.                                                                                                                                              | **Keep a tablet layout.** Give full support to Safari on tablets and to the kiosk browser, Chrome 109. The list is in section 6.                                                                                              |

Two further matters need attention:

- **3,688 of the 6,400 first-wave reservations were recorded without the customer being shown a confirmation.** The confirmation e-mail is sent only after that page, so these customers may not know that they hold a reservation, or may hold two.

- **Software support has lapsed or is about to.** PHP 8.1, which runs the storefront, has had no security support since 31 December 2025. Support for the database version, MySQL 8.0, ends in April 2026.

#### 2. System in service

Table 1. Components and capacity at the issue date

| **Tier**          | **Configuration**                                                                                                                                                                           |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Delivery**      | Commercial CDN in front of all storefront traffic                                                                                                                                           |
| **Load balancer** | HAProxy, one active and one standby. Equal share to each web host. Gives up on a request after 30 seconds                                                                                   |
| **Web**           | Six hosts. web01 to web04: 16 vCPU, 64 GB. web05 and web06: 8 vCPU, 48 GB. 80 PHP workers per host, 480 in total (60 and 360 before 08:31 on 7 February). One worker pool serves every page |
| **Database**      | MySQL, one primary and two replicas, each 16 vCPU and 128 GB. Buffer pool 96 GB. 500 connections at most. Replica 1 serves catalog and search; replica 2 serves backup and reporting        |
| **Cache**         | Redis, one host, 4 vCPU, 32 GB                                                                                                                                                              |
| **Circuit**       | SFD-7714, 1 Gbps port, 300 Mbps commitment, renews 1 July 2026. Serves the storefront racks only                                                                                            |
| **Interfaces**    | ERP-07 availability hold: the reservation service asks Harvest ERP for a hold and waits for the reply, 510 ms on average in January 2026                                                    |
| **Store kiosks**  | 296 touch-screen order kiosks, two in each of 148 stores, owned by Store Systems                                                                                                            |

Source: storefront_environment_register_ENV-0031, rev. 44, 16 February 2026.

Table 2. Vendor support status at 23 February 2026 and to 23 August 2026

| **Component**                       | **Version**                   | **Status now**                         | **To 23 August 2026**                                                                                            |
|-------------------------------------|-------------------------------|----------------------------------------|------------------------------------------------------------------------------------------------------------------|
| PHP (FPM), web01-web06              | 8.1.34                        | **Out of support**                     | Security support for 8.1 ended on 31 December 2025. No further fixes from the PHP project.                       |
| MySQL Community Server, three hosts | 8.0.36                        | Supported; patch level of January 2024 | Support for 8.0 ends in April 2026, inside the window. Later 8.0 patch releases exist and have not been applied. |
| nginx, web01-web06                  | 1.26.3                        | **Out of support**                     | The 1.26 branch was superseded by 1.28 in April 2025 and receives no further fixes.                              |
| Redis, crh-cache01                  | 7.2.7                         | **Near end of support**                | Support for 7.2 is understood to end about 28 February 2026. To be confirmed with the vendor.                    |
| HAProxy, two hosts                  | 2.8.14                        | Supported                              | Long-term branch, supported to 2028.                                                                             |
| Ubuntu Server, all servers          | 22.04.5 LTS                   | Supported                              | Standard support to spring 2027.                                                                                 |
| Kiosk operating system, 296 units   | Windows Embedded 8.1 Industry | **Out of support**                     | Extended support ended on 11 July 2023.                                                                          |
| Kiosk browser, 296 units            | Chrome 109.0.5414.120         | **Out of support**                     | Last version for this operating system. No updates since 2023.                                                   |

Versions: ENV-0031. Vendor dates are from published vendor lifecycles as known to the preparers and should be confirmed before a purchase relies on them. The storefront application, 26.2.1, is maintained in-house. Workbook: Support status.

PHP and nginx should be moved to supported branches, and an upgrade of MySQL from 8.0 planned, as the first maintenance work after the change freeze ends. Card payments pass through these hosts, so the lapse may also bear on the company’s card-security obligations. Infrastructure should confirm the position.

#### 3. Server load

##### 3.1 Normal operation

The normal busy hour is 20:00 to 21:00. The web tier uses 20 of its 480 workers and 21 percent of its processors in that hour. web05 and web06 have half the processors of the others but receive an equal share of requests, so they run at about twice the CPU. Any limit on processor capacity will appear there first.

Table 3. Web hosts in the normal busy hour and in the event hour

| **Measure, mean per host**                               | **web01–web04, normal** | **web05–web06, normal** | **web01–web04, event hour** | **web05–web06, event hour** |
|----------------------------------------------------------|-------------------------|-------------------------|-----------------------------|-----------------------------|
| CPU, percent                                             | 15.9                    | 30.3                    | 23.3                        | 45.5                        |
| Highest 5-minute CPU, percent                            | 19.6                    | 38.4                    | 28.0                        | 55.0                        |
| Load average, 1 minute                                   | 2.95                    | 2.81                    | 4.28                        | 4.17                        |
| Busy workers                                             | 3.4                     | 3.4                     | 67.3                        | 67.2                        |
| Memory used, percent                                     | 35                      | 43                      | 62                          | 72                          |
| Server errors (5xx), all hosts, share of origin requests | 0.04%                   |                         | 27%                         |                             |

Normal: 20:00–21:00, 13 days, 7 February excluded. Event hour: 08:00–09:00, 7 February. Source: web_hosts_5min; 5xx from cdn_edge_5min. Workbook: Hosts; F3.02 to F3.14, F3.35.

Figure 1. Requests reaching the company’s servers, hourly mean, 2 to 15 February 2026

(picture: Line chart of hourly origin requests per second over fourteen days. Normal evenings peak near 85 to 100. On 7 February the rate reaches 191 in the 08:00 hour.)

Source: cdn_edge_5min. Workbook: D_CDN, Hourly.

##### 3.2 The declared event: Chick Days, 7 February

The first wave, 6,400 reservations, opened at 08:00. By 08:02 every worker on all six hosts was busy, and they stayed so for 66 minutes. From 08:00 to 09:07 the load balancer received 777,191 requests, and 209,360 of them timed out. Shoppers who were not reserving were caught as well: 23 percent of all other requests timed out, because every page shares the same workers.

**The workers were waiting, not working.** The comparison below shows the same six hosts under similar traffic. Only the hour in which reservations were open failed.

Table 4. Similar traffic on the same six hosts, with three results

| **Measure**                      | **Black Friday, 28 Nov, 10:00–11:00** | **7 February, 08:00–09:00** | **7 February, 09:15–09:20** |
|----------------------------------|---------------------------------------|-----------------------------|-----------------------------|
| Chick reservations               | None                                  | Open                        | Sold out at 09:07           |
| Origin requests per second       | 214                                   | 191                         | 175                         |
| Busy workers (mean)              | 49 of 360                             | 404; from 08:02, all        | 40 of 480                   |
| Web CPU, mean of six hosts       | 49%                                   | 31%                         | 40%                         |
| Requests ended in a server error | 0.04%                                 | 27%                         | 0.00%                       |

Sources: TBR-2025-11, Appendix A; cdn_edge_5min; web_hosts_5min; launch_event_1min. Workbook: F3.10, F3.12, F3.28 to F3.30, F3.35, F3.36.

Figure 2. The opening minute by minute, 7 February 2026

(picture: Three charts from 07:45 to 09:30. Time-out errors jump at 08:00, dip for a few minutes after workers are raised at 08:31, return, and end after the allotment sells out at 09:07. Busy workers sit at 360 and then 480. Reservations per minute average 102 before 08:31 and 90 after.)

Source: launch_event_1min; change times from ENV-0031, Change log. Workbook: D_Launch, Event windows; F3.16 to F3.27.

**What they were waiting for.** Each reservation locks the one database row that holds the number of chicks remaining for the season, asks Harvest ERP for a hold, and releases the row when it has the answer. Four measurements agree on this:

- Reservations were recorded at a steady 102 a minute, one every 0.59 second. The ERP reply takes 0.51 second on average.

- At 08:20 the database reported 326 transactions waiting on the table that holds the count. The 27 shown in detail were all waiting for the same row. The transaction holding it was idle, waiting on the application.

- The mean wait for the row was 45 seconds. The load balancer gives up at 30, so most customers had an error page before their turn came.

- The database needs about 6 milliseconds of its own time for a reservation when nobody is waiting.

The reservation pages were released by the web development group on 3 February (CHG-20402). The group that prepared this record is therefore also responsible for the component at fault.

**Why the errors stopped.** Raising the workers at 08:31 cut time-outs from 2,480 to 832 a minute for one minute, while the new workers filled. From 08:37 they averaged 2,856 a minute, more than before. They ended after 09:07, when the allotment sold out and reservations were closed (CHG-20412).

**What customers received.** 13,601 customer sessions tried to reserve. All 6,400 places were recorded, but only 2,712 requests were answered with a confirmation. The other 3,688 reservations completed after the customer had an error or had left. The sources do not show how many are duplicates.

##### 3.3 CR-2291: do the measurements support the request?

**No, not as submitted.** The worker limit was reached, as CR-2291 says, but it was a result of the failure and not its cause. Appendix B checks each statement in the request.

- **More workers did not produce more reservations.** The test was made on the day. With a third more workers the rate fell from 102 to 90 a minute. At those rates 10,200 reservations take 100 to 114 minutes, however many hosts there are, and customers would meet errors throughout.

- **Option A would meet a second limit.** With 480 workers the database reached 491 of its 500 connections. With 800 busy workers it would need about 811. Option A states that no other configuration is altered, so new connections would be refused.

- **Processor capacity can be had without new hosts.** Today web05 and web06 would reach 80 percent CPU at about 235 requests a second across the site. Giving the larger hosts twice the share of requests raises that to about 392. Option A, with equal shares, gives the same figure. If traffic rises in proportion to the allotment, the 14 March peak is about 378.

- **The timing falls inside the change freeze.** The new hosts would enter service on 11 March. From 6 March only vendor-console and configuration changes may be excepted.

##### 3.4 What the measurements support for 14 March

Table 5. The four options in CR-2291 against the measurements

| **Option**                                            | **Effect on reservations**                                                                             | **Earliest use**                                           | **Finding**                                                |
|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------|------------------------------------------------------------|------------------------------------------------------------|
| A. Four web hosts, \$68,400 and \$1,150 a month       | None. The rate fell when workers were added                                                            | 11 March, inside the freeze                                | **Not supported**                                          |
| B. Larger database host, \$41,900                     | None. Database CPU peaked at 64 percent and was not the limit                                          | 8 March, inside the freeze, with 40 minutes of downtime    | **Not supported**                                          |
| C. CDN waiting room, no cost                          | Does not raise the rate. Keeps arrivals below it, so that pages load and confirmations reach customers | 27 February, if approved on 24 February                    | **Supported for 14 March**                                 |
| D. Rework the reservation transaction, internal labor | Removes the cause. The ERP hold is obtained before the count is locked, so the lock lasts milliseconds | Work complete 17 March; release after the freeze, 23 March | **Supported as the lasting remedy; too late for 14 March** |

Source: CR-2291 section 4; launch_event_1min; db_primary_status_5min; ENV-0031, Change log. Workbook: Second wave.

**What to expect with Option C.** Customers will wait in a line instead of receiving errors. At 80 admissions a minute the 10,200 places would sell out at about 10:08; at 100, about 09:42. Both assume that every visitor admitted makes a reservation; if fewer do, it will take longer. If demand rises in proportion, about 21,700 customer sessions will compete for the 10,200 places, so Merchandising should prepare wording for those who will miss out.

Table 6. Actions proposed for the second wave

| **Action**                                                                                                                                  | **Proposed owner**                   | **By**                             |
|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|------------------------------------|
| Approve Option C. Cover the Chick Days pages and the reservation request itself. Start at 80 admissions a minute and do not exceed 100      | ARB; H. Wells                        | 24 February; set up by 27 February |
| Grant the freeze exception that allows the admission rate to be changed on the day                                                          | ARB                                  | 24 February                        |
| Rehearse the waiting room, including on a store kiosk, whose browser is old. Decide whether kiosks should pass through it                   | H. Wells; Store Systems; F. Sandoval | 6 March, 17:00                     |
| Review the emergency setting of 80 workers (CHG-20411). It leaves 9 database connections spare. Return to 60, or raise the connection limit | H. Wells; T. Bishop                  | 6 March, 17:00                     |
| Give web01 to web04 twice the load balancer share of web05 and web06                                                                        | H. Wells                             | 6 March, 17:00                     |
| Reconcile the first-wave reservations that were recorded without a confirmation, and write to those customers                               | F. Sandoval; web development group   | Before 14 March                    |
| Approve Option D, with a load test, for the first release after the freeze                                                                  | ARB; web development group           | After 23 March                     |

Owners and dates are proposals for the Board to confirm.

#### 4. Bandwidth

Table 7. Edge, origin and circuit

| **Measure**                  | **Normal busy hour** | **Event hour, 7 February** | **Highest 5 minutes** |
|------------------------------|----------------------|----------------------------|-----------------------|
| Edge delivery to visitors    | 237 Mbps             | 577 Mbps                   | 894 Mbps              |
| Origin delivery to the CDN   | 22 Mbps              | 35 Mbps                    | 47 Mbps               |
| Cache hit ratio, by requests | 88.8%                | 89.8%                      |                       |

Normal: 20:00–21:00, 13 days. Event hour: 08:00–09:00. Highest 5 minutes: 7 February, 08:00 (edge) and 09:10 (origin). Source: cdn_edge_5min. Workbook: F4.01 to F4.09, F4.30.

The CDN delivered 20.7 TB to visitors in the period and answered 91 percent of it, by volume, from its own cache. Visitor traffic therefore places little on the company’s circuit.

##### 4.1 The circuit and what drives its cost

The carrier bills the 95th percentile of the month. It sorts the five-minute readings, sets aside the highest 5 percent, about 37 hours in a 31-day month, and bills the next. January was billed at **647 Mbps**, outbound. The first half of February stands at 649 Mbps.

Figure 3. Outbound traffic on circuit SFD-7714, 15 to 22 January 2026

(picture: Line chart of outbound megabits per second. Each night traffic rises to about 650 for under three hours and is otherwise under 30. On 19 January, when the copy failed, there is no peak.)

Source: circuit_SFD-7714_5min; ENV-0031, Scheduled jobs and Circuit. Workbook: Circuit, D_Circuit.

The driver is the job full-copy-omaha, which sends a full copy of the database and the media library, up to 852 GB, to the recovery site from 02:10 each night without a speed limit. It runs for 11 percent of the month. That is more than 5 percent, so the copy sets the bill. On 19 January it failed, and the circuit carried no more than 6 Mbps in the same hours. With the copy removed, the billed figure for January would have been **24 Mbps**. The highest reading outside the copy, on 7 February, was 52 Mbps.

Moving the copy to another hour would not help, because the measure takes no account of the time of day. Two changes would:

- **Run the full copy less often**, for example weekly, with only the changes sent on other nights. Up to 11 nights a month would be set aside entirely by the billing rule, provided the changes sent on other nights are small. Their size is not in the sources.

- **Limit its speed** so that it runs through the day. It would add about 79 Mbps to every reading, for a billed figure near 103 Mbps. A copy would then take about a day.

Either affects how recent the copy at Omaha is, which Database Administration must accept first.

Table 8. Monthly cost of the circuit under each course

| **Course**                                               | **Commitment, Mbps** | **Billed use, Mbps** | **Cost per month** |
|----------------------------------------------------------|----------------------|----------------------|--------------------|
| Today (January)                                          | 300                  | 647                  | \$1,550            |
| Copy unchanged, commitment of 700 as TBR-2025-11 advised | 700                  | 647                  | \$1,470            |
| Copy unchanged, lowest-cost commitment                   | 647                  | 647                  | \$1,359            |
| Copy changed, present commitment (to 1 July)             | 300                  | about 24             | \$630              |
| Copy limited in speed, all day                           | 110                  | about 103            | \$231              |
| **Copy weekly, commitment reduced at renewal**           | **50**               | **under 30**         | **\$105**          |

Rates: \$2.10 per Mbps committed, \$2.65 per Mbps above (ENV-0031, Circuit). Use: January 2026. The carrier’s minimum commitment is not in the sources. Workbook: Circuit; F4.10 to F4.29.

**For the July renewal:** do not commit to 700 Mbps. Change the copy in April, after the freeze, and settle the new commitment on the measured May figure. If the copy cannot be changed, a commitment equal to measured use, about 647 Mbps, costs least.

#### 5. Database performance

Table 9. Primary database, crh-db01

| **Measure**                                      | **Normal busy hour**   | **Event hour, 7 February** |
|--------------------------------------------------|------------------------|----------------------------|
| Statements per second                            | 1,902                  | 2,894                      |
| Connections, of 500                              | 31                     | 423 (highest 491)          |
| CPU                                              | 21.6%                  | 54% (highest 64%)          |
| Buffer pool hit ratio (reads served from memory) | 99.94%                 | 99.95%                     |
| Waits for a locked row                           | 5 a minute, 11 ms each | 494 a minute, 45 s each    |
| Replica 1 delay, highest                         | 1 s                    | 0 s                        |
| Replica 2 delay, highest                         | 1 s                    | 0 s                        |

Normal: 20:00–21:00, 13 days. Event hour: 08:00–09:00; the lock figure covers 08:00–09:10. Source: db_primary_status_5min. Workbook: F5.01 to F5.26.

The database is well sized for normal use. Two patterns should be known. Replica 2 falls up to 235 seconds behind each night while the Omaha copy runs; it does not serve shoppers. After the restart of 10 February the hit ratio was 96 percent for half an hour, until memory refilled.

**Lock activity on 7 February.** 34,572 waits were counted between 08:00 and 09:10, with as many as 451 transactions waiting at once. Every wait shown in detail in the status report of 08:20 was for the same row. CPU rose from about 46 to 64 percent after the workers were raised, while reservations fell: the added workers cost the database effort and returned nothing.

**Where database time goes.** Three statements account for 70 percent of it.

Table 10. Statements using the most database time, 10 February 05:05 to the end of 15 February

| **Statement**                          | **Share of time** | **Mean time** | **Rows read / returned** | **Observation**                                          |
|----------------------------------------|-------------------|---------------|--------------------------|----------------------------------------------------------|
| Catalog listing with attribute filters | 38.2%             | 165.8 ms      | 39,759 / 37              | Builds a temporary table on disk every time              |
| Store stock lookup                     | 21.0%             | 13.8 ms       | 1,171 / 11               | Runs on product pages; too many rows read for the answer |
| Product name search                    | 10.8%             | 115.7 ms      | 96,209 / 8               | No index can be used for this search                     |
| Price rule lookup                      | 7.5%              | 1.1 ms        | 74 / 3                   | Short, but run 70 million times                          |
| Product by number                      | 4.4%              | 0.4 ms        | 1 / 1                    | Short, but run 103 million times                         |

Source: db_statement_digest_crh-db01, snapshot_0216. The restart of 10 February cleared the earlier statistics, so 2 to 9 February and the event are not covered. Workbook: Statements; F5.30 to F5.33.

The first three are the places where the spring redesign can most improve page speed: an index suited to the attribute filters, one for stock by product and region, and a search index for product names.

#### 6. Browsers and devices

Shares describe 1,983,121 customer sessions and 34,917 orders. 181,331 automated sessions, 8.4 percent of all those recorded, are excluded. The file is a single total for 2 to 15 February, so 7 February is included.

Table 11. Customer sessions, orders and page speed by device class

| **Device class**   | **Sessions** | **Orders** | **Order value** | **LCP good** | **LCP poor** | **Page views measured** |
|--------------------|--------------|------------|-----------------|--------------|--------------|-------------------------|
| Phone              | 73.8%        | 54.8%      | 45.7%           | 67%          | 12%          | 46%                     |
| Desktop and laptop | 19.0%        | 26.1%      | 29.4%           | 84%          | 5%           | 80%                     |
| Tablet             | 5.0%         | 7.1%       | 8.2%            | 75%          | 8%           | 35%                     |
| Store kiosk        | 2.2%         | 12.0%      | 16.6%           | 68%          | 9%           | 87%                     |

LCP is the time until the main content of a page appears: good up to 2.5 s, poor above 4.0 s. Period: 2–15 February. Source: rum_user_agents. Workbook: Browsers; F6.10 to F6.45.

- **Tablets.** iPads now present themselves as Mac computers. They can be told apart because they report a touch screen and Macs do not. Counted by name alone, tablets would be 0.8 percent, which appears to be why the previous record put them under 1 percent. Counted correctly they are 5.0 percent of sessions and 7.1 percent of orders.

- **Store kiosks.** The kiosks took 4,177 orders worth \$494,985, 17 percent of order value. Their browser is fixed at Chrome 109, of 2023. Modern layout features that arrived later, such as CSS nesting, subgrid and popover, do not work on it. A redesign tested only on current browsers could stop kiosk orders.

- **Operating system versions are not reported here.** Browsers now send a fixed version whatever the device runs.

##### 6.1 Page speed

Figure 4. Page speed by device, 2 to 15 February 2026

(picture: Stacked bars of good, middle and poor page views. Good share: desktop 84 percent, iPhone 80, tablet 75, store kiosk 68, Android phone 60.)

Source: rum_user_agents. Workbook: Browsers; F6.13 to F6.58.

Taken together, 73 percent of measured page views were good. Android phones, 28 percent of sessions, are the slowest at 60 percent, and they are where the redesign has most to gain. The iPhone figure rests on 23 percent of iPhone page views, because Safari reports this measure only from version 26.2.

##### 6.2 Browser support list

Table 12. Support list that follows from ARB-STD-014, section 6

| **Level**         | **Device class**   | **Browser**        | **Sessions** | **Orders** | **Against TBR-2025-11**      |
|-------------------|--------------------|--------------------|--------------|------------|------------------------------|
| **A, full**       | Phone              | Safari             | 32.78%       | 29.2%      | No change                    |
| **A, full**       | Phone              | Chrome             | 22.94%       | 18.3%      | No change                    |
| **A, full**       | Phone              | Facebook in-app    | 12.05%       | 3.5%       | Not listed before            |
| **A, full**       | Phone              | Samsung Internet   | 3.08%        | 2.4%       | No change                    |
| **A, full**       | Desktop and laptop | Chrome             | 10.12%       | 14.1%      | No change                    |
| **A, full**       | Desktop and laptop | Edge               | 5.19%        | 7.3%       | No change                    |
| **A, full**       | Desktop and laptop | Safari             | 2.23%        | 2.8%       | No change                    |
| **A, full**       | Tablet             | Safari             | 4.38%        | 6.5%       | Tablets not assessed before  |
| **A, full**       | Store kiosk        | Chrome 109 (kiosk) | 2.22%        | 12.0%      | Not listed before            |
| **B, functional** | Phone              | Google app         | 1.53%        | 0.9%       | Not listed before            |
| **B, functional** | Phone              | Instagram in-app   | 1.14%        | 0.3%       | Not listed before            |
| **B, functional** | Desktop and laptop | Firefox            | 1.43%        | 1.9%       | No change                    |
| **B, functional** | Tablet             | Chrome             | 0.60%        | 0.6%       | Tablets not assessed before  |
| **C, none**       | Phone              | Firefox            | 0.31%        | 0.2%       | Was B (Firefox, all devices) |

Levels: A at 2 percent of customer sessions or more, B from 0.5 to under 2 percent, C under 0.5 percent. Source: rum_user_agents, 2–15 February. Workbook: Browsers.

**Exception recorded.** Store kiosks stay at Level A on Chrome 109 until Store Systems replaces them, even if their share falls below 2 percent, because the company owns them and customers order on them. No other exception is made.

#### 7. Comparison with TBR-2025-11

Table 13. Principal measures

| **Measure**                                     | **TBR-2025-11** | **TBR-2026-02** | **Movement** |
|-------------------------------------------------|-----------------|-----------------|--------------|
| Origin requests per second, normal busy hour    | 81.0            | 85.9            | +4.9         |
| Web CPU, mean of six hosts, percent             | 19.6            | 20.7            | +1.1         |
| Busy PHP workers                                | 19              | 20              | +1           |
| 5xx, percent of origin requests                 | 0.04            | 0.04            | no change    |
| Edge delivery, Mbps                             | 226             | 237             | +11          |
| Origin delivery, Mbps                           | 20              | 22              | +2           |
| Cache hit ratio, percent                        | 88.6            | 88.8            | +0.2         |
| Statements per second, primary                  | 1,810           | 1,902           | +92          |
| Connections, primary                            | 30              | 31              | +1           |
| Primary CPU, percent                            | 20.6            | 21.6            | +1.0         |
| Buffer pool hit ratio, percent                  | 99.93           | 99.94           | +0.01        |
| Circuit, 95th percentile outbound, Mbps         | 641             | 647             | +6           |
| Event hour: origin requests per second          | 214             | 191             | -23          |
| Event hour: edge delivery, Mbps                 | 742             | 577             | -165         |
| Event hour: web CPU, mean of six hosts, percent | 49.2            | 30.7            | -18.5        |
| Event hour: busy workers                        | 49              | 404             | +355         |

Normal busy hour unless stated. Circuit: November 2025 and January 2026. Event hour: 28 November 10:00 and 7 February 08:00, both hourly means. Workbook: Comparison.

Normal load has risen by about 5 to 6 percent since November, with no loss of performance. **Hour against hour, Chick Days was a smaller load than Black Friday**: 11 percent fewer origin requests and 22 percent less edge traffic. CR-2291 reached the opposite view by comparing a five-minute peak with an hourly mean.

Table 14. Figures in TBR-2025-11 restated or withdrawn

| **Figure**                                                            | **Position now**                   | **Reason**                                                                                                                                                                                                                                                |
|-----------------------------------------------------------------------|------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Black Friday peaks (214 req/s, 742 Mbps, 49.2 percent)                | Relabeled: hourly means            | The figures equal the 10:00 row of Appendix A, which is hourly. Five-minute data for 28 November had expired when the extract was made on 12 January 2026 (CDN 30 days, Zabbix 31 days). The true five-minute peak was higher and cannot be recovered.    |
| Cause of circuit use above the commitment (Growth in visitor traffic) | Restated: nightly copy to Omaha    | Origin delivery in the same record was 20 Mbps in the busy hour and 54 Mbps at the Black Friday peak, far below 641. In January the copy occupied 10.9 percent of samples. November circuit samples were not supplied, so the November cause is inferred. |
| Plan for a commitment of 700 Mbps                                     | Withdrawn                          | Follows from the cause above.                                                                                                                                                                                                                             |
| Tablet share of sessions (0.9 percent)                                | Restated: 5.0 percent              | iPads present themselves as Mac computers and were counted as desktops. They are identified here by touch points. November cannot be recomputed.                                                                                                          |
| Tablet layout may be retired                                          | Withdrawn                          | Follows from the tablet share.                                                                                                                                                                                                                            |

… (the rest is in the original file)

## TBR-2026-02\_Supporting\_Workbook.xlsx

[Open the file](output/TBR-2026-02_Supporting_Workbook.xlsx) · Excel workbook, 3.6 MB

**Sheet: Read me**

| TBR-2026-02 supporting workbook |   |
|---|---|
| Storefront technical baseline, 2 to 15 February 2026 (Central Time) |   |
| To trace a figure | Find it in the sheet Figures by its number (for example F3.23) or by its section. Column D is a live formula. Follow it to a calculation sheet or directly to a source data sheet. |
| Figure numbers | The tables and charts in the record print the figure numbers or the sheet that supports them. |
| Source data sheets | Sheets whose names begin with D\_ carry the supplied extracts unaltered, except that time stamps are stored as dates and D\_Web is sorted by host. Columns with a brown heading are added formulas. |
| Shaded cells | Pale yellow cells are inputs from CR-2291 or the register. Change them to test another case, for example a different admission rate. |
| Times | Central Time unless a column is headed ts\_utc. |
| Calculation sheets | Event windows; Second wave; Circuit; Hourly; Hosts; Statements; Browsers. |
| Reference sheets | Comparison; CR-2291 check; Support status; Assumptions; Sources. |

**Sheet: Figures**

| Register of reported figures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The figures quoted in TBR-2026-02. Tables that list hosts, hours, statements or browsers are in the calculation sheets named under each table. Column D is a live formula on the source data sheets (D\_...). |   |   |   |   |   |   |   |
| Figure | Section | Measure | Value | Unit | Period | Source file (column names in the D\_ sheets) | Method or note |
| F3.01 | 3 | Normal busy hour (clock hour starting) | 20 | hour | 13 normal days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | Clock hour with the highest mean origin request rate, 7 Feb excluded (standard 5.4) |
| F3.02 | 3 | Origin requests per second, normal busy hour | 85.887 | req/s | Normal busy hour, 20:00-21:00, 13 days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | Mean of 156 five-minute samples |
| F3.03 | 3 | Web CPU, mean of six hosts, normal busy hour | 20.6849 | percent | Normal busy hour, 20:00-21:00, 13 days | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | Simple mean of hosts, as in TBR-2025-11 |
| F3.04 | 3 | Web CPU, 16 vCPU hosts, normal busy hour | 15.8965 | percent | Normal busy hour, 20:00-21:00, 13 days | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | web01-web04 |
| F3.05 | 3 | Web CPU, 8 vCPU hosts, normal busy hour | 30.2619 | percent | Normal busy hour, 20:00-21:00, 13 days | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | web05-web06 |
| F3.06 | 3 | Busy workers, all hosts, normal busy hour | 20.3833 | workers | Normal busy hour, 20:00-21:00, 13 days | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | Sum of host means; 480 in service |
| F3.07 | 3 | 5xx responses, share of origin requests, normal busy hour | 0.0414 | percent | Normal busy hour, 20:00-21:00, 13 days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | edge\_5xx / origin\_requests |
| F3.10 | 3 | Origin requests per second, 08:00 hour on 7 February | 191.275 | req/s | 7 Feb, 08:00-09:00 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | Hourly mean |
| F3.11 | 3 | Highest 5-minute origin request rate | 237.06 | req/s | 7 Feb, 08:00-08:05 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.12 | 3 | Web CPU, mean of six hosts, 08:00 hour on 7 February | 30.6944 | percent | 7 Feb, 08:00-09:00 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.13 | 3 | Web CPU, 16 vCPU hosts, 08:00 hour on 7 February | 23.2958 | percent | 7 Feb, 08:00-09:00 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.14 | 3 | Web CPU, 8 vCPU hosts, 08:00 hour on 7 February | 45.4917 | percent | 7 Feb, 08:00-09:00 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.15 | 3 | Highest 5-minute CPU on any web host | 66.7 | percent | 7 Feb, 09:10-09:15 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | web06 |
| F3.16 | 3 | Minutes with every worker busy | 66 | minutes | 7 Feb, 08:02-09:07 | launch\_event\_2026-02-07\_1min.csv | fpm\_active at 355 or more of 360, or of 480 after 08:31 |
| F3.17 | 3 | Requests received, opening to sell-out | 777191 | requests | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.18 | 3 | Requests ended by time-out (504), opening to sell-out | 209360 | requests | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.19 | 3 | Share of requests ended by time-out | 26.938 | percent | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.20 | 3 | Share of other pages (not reservations) ended by time-out | 23.2223 | percent | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv | 504s less reservation 504s, over requests less reservation requests |
| F3.21 | 3 | Share of reservation attempts timed out or abandoned | 93.8756 | percent | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv | (reserve\_504 + reserve\_499) / reserve\_posts |
| F3.22 | 3 | Slowest browse response time, 95th percentile of completed requests | 29.8 | seconds | 7 Feb, 08:02-08:05 | launch\_event\_2026-02-07\_1min.csv | Capped by the 30 s load balancer time-out |
| F3.23 | 3 | Reservations per minute with 360 workers | 102.241 | per minute | 7 Feb, 08:02-08:30 | launch\_event\_2026-02-07\_1min.csv | reservations\_committed |
| F3.24 | 3 | Reservations per minute with 480 workers | 89.5429 | per minute | 7 Feb, 08:32-09:06 | launch\_event\_2026-02-07\_1min.csv | reservations\_committed |
| F3.25 | 3 | 504s per minute before the worker change | 2480.17 | per minute | 7 Feb, 08:25-08:30 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.26 | 3 | 504s in the minute of the change | 832 | per minute | 7 Feb, 08:31 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.27 | 3 | 504s per minute once 480 workers had filled | 2856.47 | per minute | 7 Feb, 08:37-09:06 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.28 | 3 | Requests per second, five minutes after errors ended | 175.413 | req/s | 7 Feb, 09:15-09:19 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.29 | 3 | Busy workers, five minutes after errors ended | 40.4 | workers | 7 Feb, 09:15-09:19 | launch\_event\_2026-02-07\_1min.csv |   |
| F3.30 | 3 | Busy workers, mean of the 08:00 hour on 7 February | 403.542 | workers | 7 Feb, 08:00-09:00 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.31 | 3 | Reservations recorded, first wave | 6400 | reservations | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv | reservations\_committed |
| F3.32 | 3 | Reservation requests answered with success | 2712 | requests | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv | reserve\_2xx |
| F3.33 | 3 | Reservations recorded without a confirmation shown | 3688 | reservations | 7 Feb, 08:00-09:07 | launch\_event\_2026-02-07\_1min.csv | Recorded less answered with success |
| F3.34 | 3 | Customer sessions that tried to reserve | 13601 | sessions | 7 Feb, 07:30-10:29 | launch\_event\_2026-02-07\_1min.csv | reserve\_first\_attempts |
| F3.35 | 3 | 5xx responses, share of origin requests, 08:00 hour | 27.055 | percent | 7 Feb, 08:00-09:00 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |
| F3.36 | 3 | Web CPU, mean of six hosts, after errors ended | 39.6 | percent | 7 Feb, 09:15-09:20 | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | Six host samples stamped 15:15 UTC |
| F3.37 | 3 | 5xx responses, share of origin requests, after errors ended | 0 | percent | 7 Feb, 09:15-09:20 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | One five-minute total |
| F3.40 | 3 | Minutes to sell 10,200 at the 360-worker rate | 99.7639 | minutes | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.41 | 3 | Minutes to sell 10,200 at the 480-worker rate | 113.912 | minutes | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.42 | 3 | Customer sessions expected, second wave | 21676.6 | sessions | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.43 | 3 | Minutes to sell 10,200 at 80 admissions a minute | 127.5 | minutes | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.44 | 3 | Minutes to sell 10,200 at 100 admissions a minute | 102 | minutes | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.45 | 3 | Highest database connections with 480 workers | 491 | connections | 7 Feb | db\_primary\_status\_5min\_2026-02-02\_2026-02-15.csv | See sheet 'Second wave' |
| F3.46 | 3 | Connections needed with 800 workers | 811 | connections | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.47 | 3 | Site request rate at which 8 vCPU hosts reach 80 percent, today | 235.057 | req/s | Projection | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | See sheet 'Second wave' |
| F3.48 | 3 | Same, with weights 2:1 | 391.762 | req/s | Projection | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | See sheet 'Second wave' |
| F3.49 | 3 | Same, Option A with equal weights | 391.762 | req/s | Projection | web\_hosts\_5min\_2026-02-02\_2026-02-15.csv | See sheet 'Second wave' |
| F3.50 | 3 | Second-wave peak if traffic rises in proportion | 377.814 | req/s | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.51 | 3 | Seconds per reservation, 360 workers | 0.5868 | seconds | 7 Feb | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.52 | 3 | Upper limit of reservations per minute set by the ERP call | 117.647 | per minute | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F3.53 | 3 | Database CPU at the projected second-wave peak | 80.3158 | percent | Projection | db\_primary\_status\_5min\_2026-02-02\_2026-02-15.csv | See sheet 'Second wave' |
| F3.54 | 3 | Wait for the 5,000th customer at 80 a minute | 62.5 | minutes | Projection | launch\_event\_2026-02-07\_1min.csv | See sheet 'Second wave' |
| F4.01 | 4 | Edge delivery, normal busy hour | 236.996 | Mbps | Normal busy hour, 20:00-21:00, 13 days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | edge\_bytes x 8 / 300 s |
| F4.02 | 4 | Origin delivery to CDN, normal busy hour | 21.6681 | Mbps | Normal busy hour, 20:00-21:00, 13 days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | origin\_bytes x 8 / 300 s |
| F4.03 | 4 | Cache hit ratio by requests, normal busy hour | 88.8076 | percent | Normal busy hour, 20:00-21:00, 13 days | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |
| F4.04 | 4 | Edge delivery, 08:00 hour on 7 February | 577.467 | Mbps | 7 Feb, 08:00-09:00 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv | Hourly mean |
| F4.05 | 4 | Edge delivery, highest 5 minutes | 894.014 | Mbps | 7 Feb, 08:00-08:05 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |
| F4.06 | 4 | Origin delivery to CDN, 08:00 hour on 7 February | 35.0648 | Mbps | 7 Feb, 08:00-09:00 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |
| F4.07 | 4 | Cache hit ratio by requests, 08:00 hour on 7 February | 89.8072 | percent | 7 Feb, 08:00-09:00 | cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv |   |

… (94 more rows in the original file)

**Sheet: Event windows**

| Chick Days opening, 7 February 2026: time windows |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: D\_Launch (launch\_event\_2026-02-07\_1min.csv). One row per minute, Central Time. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window | From row | To row | Minutes | Requests per min | Requests per s | 504 per min | 504, % of requests | Busy workers (mean) | Queue (mean) | Reservations committed | Committed per min | Reserve POSTs | Reserve 504+499, % of POSTs |
| Opening to sell-out, 08:00-09:07 | 32 | 99 | 68 | 11429.3 | 190.488 | 3078.82 | 26.938 | 419.529 | 639.853 | 6400 | 94.1176 | 44282 | 93.8756 |
| At the 360-worker limit, 08:02-08:30 | 34 | 62 | 29 | 11417.8 | 190.296 | 3488.83 | 30.5562 | 359.414 | 656.448 | 2965 | 102.241 | 16839 | 92.5233 |
| Before the worker change, 08:25-08:30 | 57 | 62 | 6 | 10938.2 | 182.303 | 2480.17 | 22.6744 | 359.5 | 481.5 | 604 | 100.667 | 3034 | 92.2874 |
| The minute of the change, 08:31 | 63 | 63 | 1 | 11100 | 185 | 832 | 7.4955 | 480 | 100 | 86 | 86 | 551 | 94.0109 |
| 480 workers, 08:32-09:06 | 64 | 98 | 35 | 11239.1 | 187.319 | 2715.83 | 24.1641 | 478.943 | 640.629 | 3134 | 89.5429 | 24296 | 94.9498 |
| 480 workers settled, 08:37-09:06 | 69 | 98 | 30 | 11236.5 | 187.276 | 2856.47 | 25.4212 | 478.9 | 680.5 | 2684 | 89.4667 | 21185 | 95.0342 |
| After sell-out, errors draining, 09:08-09:14 | 100 | 106 | 7 | 11437.7 | 190.629 | 182 | 1.5912 | 80.4286 | 39.5714 | 0 | 0 | 962 | 7.3805 |
| First five minutes without a 504, 09:15-09:19 | 107 | 111 | 5 | 10524.8 | 175.413 | 0 | 0 | 40.4 | 0 | 0 | 0 | 199 | 0.5025 |
| Whole file, 07:30-10:29 | 2 | 181 | 180 | 8738.36 | 145.639 | 1170.19 | 13.3914 | 177.367 | 243.261 | 6400 | 35.5556 | 45727 | 91.0665 |

**Sheet: Second wave**

| Second wave, 14 March 2026: what the measurements imply |   |   |   |
|---|---|---|---|
| Shaded cells are inputs taken from CR-2291 or the register. All other values are formulas. |   |   |   |
| Item | 60 workers per host | 80 workers per host | Source or method |
| First-wave allotment, reservations | 6400 |   | CR-2291 section 1; CHG-20410 |
| Second-wave allotment, reservations | 10200 |   | CR-2291 section 1 |
| Growth in demand assumed (ratio) | 1.5938 |   | CR-2291: "demand to rise in about the same proportion" |
| Reservations committed per minute | 102.241 | 89.5429 | Event windows: 08:02-08:30 and 08:32-09:06 |
| Seconds per reservation | 0.5868 | 0.6701 | Reciprocal |
| ERP-07 availability hold, mean seconds | 0.51 |   | ENV-0031, Integrations (January 2026) |
| Highest rate if the ERP call were the only delay, per minute | 117.647 |   | Upper limit for one-at-a-time processing |
| Minutes to sell the second-wave allotment at that rate, all demand present | 99.7639 | 113.912 | No option changes this except D |
| Customer sessions that tried to reserve, first wave | 13601 |   | reserve\_first\_attempts, 07:30-10:29 |
| Customer sessions expected, second wave | 21676.6 |   | Proportional |
| Waiting room (Option C) | At 80 a minute | At 100 a minute |   |
| Admissions per minute | 80 | 100 | Starting rate and ceiling proposed in the record |
| Share of measured reservation rate, percent | 78.2462 | 97.8078 | Against 60-worker rate |
| Minutes to sell 10,200 if every admitted visitor reserves | 127.5 | 102 |   |
| Earliest sell-out, CT | 10:07 | 09:42 | Opening 08:00 |
| Wait for the 5,000th customer in line, minutes | 62.5 | 50 |   |
| Option A: database connections | Value |   |   |
| Workers, six hosts at 80 | 480 |   | Register |
| Highest connections measured with 480 workers busy | 491 |   | D\_DB threads\_connected, 7 February |
| Connections beyond one per worker | 11 |   |   |
| Workers under Option A | 800 |   | CR-2291 |
| Connections needed with all workers busy | 811 |   | Persistent connections are off; each busy worker holds one |
| max\_connections | 500 |   | Register; Option A alters no other configuration |
| Shortfall | 311 |   |   |
| Web processor headroom | Value |   |   |
| CPU points per request/s: 16 vCPU host | 0.9998 |   | Slope, web02-web04, all samples |
| CPU points per request/s: 8 vCPU host | 2.0014 |   | Slope, web05-web06, all samples |
| Intercept: 16 vCPU host | 1.6008 |   |   |
| Intercept: 8 vCPU host | 1.5913 |   |   |
| Requests/s at which web05 and web06 reach 80 percent, today (equal weights, six hosts) | 235.057 |   | Each host takes one sixth |
| Same, with weights 2:1 in favor of the 16 vCPU hosts | 391.762 |   | 16 vCPU hosts take 2/10 each, 8 vCPU hosts 1/10 each |
| Same, under Option A with equal weights | 391.762 |   | Each of ten hosts takes one tenth |
| First-wave peak, origin requests/s (5-minute) | 237.06 |   | 7 February 08:00 |
| Second-wave peak if traffic rises in the same proportion | 377.814 |   | Linear projection; includes retries |
| Database CPU at that rate, percent | 80.3158 |   | Line through 7 February 09:10-23:55; beyond the measured range |
| Working-day count from approval on 24 February | Date |   |   |
| Option C: 3 working days | 2026-02-27 |   | Before the freeze of 6 March 17:00 |
| Option D: 15 working days | 2026-03-17 |   | After 14 March and inside the freeze, which ends 23 March 06:00 |

**Sheet: Circuit**

| Circuit SFD-7714: billed use, driver and cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: D\_Circuit (carrier portal, 5-minute means). Billing rule from ENV-0031, Circuit sheet. |   |   |   |   |   |   |   |   |
| Billed use (95th percentile) | January 2026 | 1-15 February 2026 (part month) |   |   |   | Method |   |   |
| Samples | 8928 | 4320 |   |   |   | 5-minute samples, calendar month, Central Time |   |   |
| Samples discarded (top 5 percent) | 446 | 216 |   |   |   | Register rule: discard the top 5 percent, bill the next highest |   |   |
| Outbound, 95th percentile, Mbps (billed) | 647.28 | 648.62 |   |   |   | Greater of outbound and inbound is billed |   |   |
| Inbound, 95th percentile, Mbps | 10.07 | 10.11 |   |   |   |   |   |   |
| Samples during the Omaha copy | 976 | 492 |   |   |   | Samples above 100 Mbps. All fall between 02:10 and 05:05; no other sample exceeds 52 Mbps |   |   |
| Share of samples during the copy, percent | 10.9319 | 11.3889 |   |   |   | More than 5 percent, so the copy sets the bill |   |   |
| Outbound, 95th percentile, copy removed, Mbps | 23.88 | 25.6 |   |   |   | Copy samples set to 0. On 19 January, when the copy failed, the same hours carried 4 to 7 Mbps, so any low value gives the same result |   |   |
| Highest sample outside the copy, Mbps | 28.7 | 52 |   |   |   | February maximum is 7 February 09:10 |   |   |
| Mean during the copy, Mbps | 646.312 | 647.043 |   |   |   |   |   |   |
| Hours of samples a month may exceed the billed level | 37.1667 |   |   |   |   | 31-day month |   |   |
| Cost per month | Commitment, Mbps | Billed use, Mbps | Commitment charge, \$ | Excess charge, \$ | Total, \$ | Basis | \$/Mbps committed | 2.1 |
| Today | 300 | 647.28 | 630 | 920.292 | 1550.29 | Present commitment, January use | \$/Mbps above | 2.65 |
| Previous recommendation (TBR-2025-11) | 700 | 647.28 | 1470 | 0 | 1470 | Commitment of 700, copy unchanged |   |   |
| Lowest cost if the copy is left as it is | 647 | 647.28 | 1358.7 | 0.742 | 1359.44 | Commitment equal to measured use |   |   |
| Copy changed, present commitment | 300 | 23.88 | 630 | 0 | 630 | What applies from the change until 1 July |   |   |
| Copy changed, previous recommendation | 700 | 23.88 | 1470 | 0 | 1470 | Paying for capacity not used |   |   |
| Copy changed, commitment 50 | 50 | 23.88 | 105 | 0 | 105 | Supported by the measurements |   |   |
| Copy run slowly all day, commitment 110 | 110 | 102.723 | 231 | 0 | 231 | 79 Mbps added to every sample |   |   |
| Largest nightly copy, GB (decimal) | 851.5 |   |   |   |   | Includes about 1 GB of storefront traffic |   |   |
| That volume spread over 24 hours, Mbps | 78.8426 |   |   |   |   |   |   |   |
| Nights a month the copy can run without setting the bill | 11 |   |   |   |   | Shortest month (403 samples) divided by the longest copy (35 samples) |   |   |
| Night of | Copy samples | Mean Mbps | Highest Mbps | GB sent | Hours | Note |   |   |
| 2026-01-01 | 30 | 640.44 | 659.56 | 720.495 | 2.5 |   |   |   |
| 2026-01-02 | 31 | 643.093 | 663.73 | 747.596 | 2.5833 |   |   |   |
| 2026-01-03 | 32 | 646.68 | 668.66 | 776.016 | 2.6667 |   |   |   |
| 2026-01-04 | 34 | 650.266 | 672.28 | 829.09 | 2.8333 |   |   |   |
| 2026-01-05 | 31 | 641.024 | 663.53 | 745.191 | 2.5833 |   |   |   |
| 2026-01-06 | 33 | 659.717 | 671.57 | 816.4 | 2.75 |   |   |   |
| 2026-01-07 | 34 | 657.217 | 673.33 | 837.952 | 2.8333 |   |   |   |
| 2026-01-08 | 33 | 641.466 | 662.02 | 793.815 | 2.75 |   |   |   |
| 2026-01-09 | 34 | 659.864 | 684.53 | 841.326 | 2.8333 |   |   |   |
| 2026-01-10 | 33 | 633.642 | 652.5 | 784.133 | 2.75 |   |   |   |
| 2026-01-11 | 35 | 648.37 | 664.16 | 850.985 | 2.9167 |   |   |   |
| 2026-01-12 | 33 | 651.441 | 663.26 | 806.159 | 2.75 |   |   |   |
| 2026-01-13 | 32 | 651.656 | 674.42 | 781.987 | 2.6667 |   |   |   |
| 2026-01-14 | 30 | 651.505 | 670.85 | 732.943 | 2.5 |   |   |   |
| 2026-01-15 | 30 | 646.799 | 659.18 | 727.649 | 2.5 |   |   |   |
| 2026-01-16 | 35 | 632.856 | 647.53 | 830.623 | 2.9167 |   |   |   |
| 2026-01-17 | 34 | 640.303 | 658.76 | 816.386 | 2.8333 |   |   |   |
| 2026-01-18 | 33 | 651.721 | 667.19 | 806.505 | 2.75 |   |   |   |
| 2026-01-19 | 0 | 0 | 0 | 0 | 0 | Copy failed, not re-run (CHG-20386). The night carried no peak. |   |   |
| 2026-01-20 | 31 | 642.637 | 659.3 | 747.066 | 2.5833 |   |   |   |
| 2026-01-21 | 35 | 647.535 | 662.41 | 849.889 | 2.9167 |   |   |   |
| 2026-01-22 | 31 | 637.143 | 654.45 | 740.678 | 2.5833 |   |   |   |
| 2026-01-23 | 33 | 648.649 | 663.6 | 802.702 | 2.75 |   |   |   |
| 2026-01-24 | 33 | 641.727 | 658.11 | 794.138 | 2.75 |   |   |   |
| 2026-01-25 | 34 | 647.101 | 668.21 | 825.053 | 2.8333 |   |   |   |
| 2026-01-26 | 30 | 643.749 | 662.46 | 724.218 | 2.5 |   |   |   |
| 2026-01-27 | 32 | 650.888 | 667.05 | 781.066 | 2.6667 |   |   |   |
| 2026-01-28 | 33 | 657.562 | 677.42 | 813.733 | 2.75 |   |   |   |
| 2026-01-29 | 33 | 641.412 | 664.33 | 793.747 | 2.75 |   |   |   |
| 2026-01-30 | 33 | 641.628 | 661.52 | 794.014 | 2.75 |   |   |   |
| 2026-01-31 | 31 | 639.534 | 655.38 | 743.459 | 2.5833 |   |   |   |
| 2026-02-01 | 33 | 645.28 | 663.98 | 798.534 | 2.75 |   |   |   |
| 2026-02-02 | 34 | 655.584 | 676.51 | 835.87 | 2.8333 |   |   |   |
| 2026-02-03 | 34 | 646.747 | 661.89 | 824.603 | 2.8333 |   |   |   |
| 2026-02-04 | 31 | 645.81 | 658.97 | 750.755 | 2.5833 |   |   |   |

… (11 more rows in the original file)

**Sheet: Hourly**

| Hourly profile: normal days, the declared event day, and Black Friday |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Normal days exclude 7 February. Black Friday values are copied from TBR-2025-11, Appendix A, and are hourly means. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour from (CT) | Normal: origin req/s | Normal: edge Mbps | Normal: origin Mbps | Normal: cache hit % | Normal: 5xx % of origin | Normal: web CPU % (mean of hosts) | Normal: busy workers | Normal: DB connections | Normal: DB CPU % | 7 Feb: origin req/s | 7 Feb: edge Mbps | 7 Feb: origin Mbps | 7 Feb: cache hit % | 7 Feb: 5xx % of origin | 7 Feb: web CPU % (mean of hosts) |
| 0 | 16.4757 | 45.3271 | 4.142 | 88.8052 | 0.034 | 5.2692 | 5.1333 | 15.7051 | 7.3897 | 18.6733 | 51.1158 | 4.6564 | 88.7536 | 0.0402 | 5.7583 |
| 1 | 9.3922 | 25.907 | 2.3649 | 88.7955 | 0.0412 | 6.0183 | 3.5686 | 14.0897 | 5.9878 | 10.27 | 28.1462 | 2.5594 | 88.8141 | 0.0243 | 6.1514 |
| 2 | 6.3015 | 17.3747 | 1.5881 | 88.8118 | 0.0393 | 2.9983 | 2.9077 | 13.3654 | 5.2353 | 7.1631 | 19.7694 | 1.8028 | 88.8527 | 0.0388 | 3.1917 |
| 3 | 5.4234 | 14.9748 | 1.3645 | 88.8186 | 0.0366 | 2.8037 | 2.684 | 13.1603 | 5.1276 | 6.1003 | 16.8539 | 1.5395 | 88.7987 | 0.0137 | 2.9611 |
| 4 | 7.2803 | 20.0813 | 1.8328 | 88.7921 | 0.0437 | 3.2137 | 3.1308 | 13.5256 | 5.4609 | 8.065 | 21.8573 | 2.0231 | 88.6706 | 0.0276 | 3.3972 |
| 5 | 15.1577 | 41.7669 | 3.812 | 88.7952 | 0.0372 | 4.9738 | 4.825 | 15.2756 | 7.5859 | 17.3172 | 47.6707 | 4.3418 | 88.7183 | 0.061 | 5.4208 |
| 6 | 30.1461 | 83.1985 | 7.5808 | 88.8196 | 0.041 | 8.2834 | 8.1417 | 18.5321 | 10.2609 | 38.3006 | 106.606 | 9.6673 | 88.8921 | 0.0421 | 10.1347 |
| 7 | 44.0045 | 121.497 | 11.0708 | 88.8224 | 0.04 | 11.3753 | 11.1731 | 21.5962 | 13.0038 | 65.6125 | 179.291 | 16.507 | 88.7834 | 0.0178 | 16.2847 |
| 8 | 51.9018 | 143.512 | 13.0868 | 88.8189 | 0.04 | 13.1285 | 12.9224 | 23.4487 | 14.5949 | 191.275 | 577.467 | 35.0648 | 89.8072 | 27.055 | 30.6944 |
| 9 | 55.6705 | 154.105 | 14.0056 | 88.8446 | 0.0413 | 13.9563 | 13.7288 | 24.3013 | 15.516 | 155.199 | 460.435 | 37.1649 | 89.6418 | 4.3557 | 34.6181 |
| 10 | 58.906 | 162.591 | 14.8485 | 88.8073 | 0.0399 | 14.7266 | 14.4346 | 25.0192 | 16.125 | 90.1533 | 260.663 | 22.557 | 89.3307 | 0.0157 | 21.8125 |
| 11 | 62.9225 | 173.507 | 15.8572 | 88.7924 | 0.0389 | 15.5706 | 15.3551 | 25.859 | 16.9872 | 79.9289 | 221.649 | 20.0666 | 88.8882 | 0.0407 | 19.3653 |
| 12 | 68.3426 | 188.988 | 17.2273 | 88.8386 | 0.0391 | 16.7884 | 16.5603 | 27.0513 | 18.0096 | 80.0194 | 218.979 | 20.1362 | 88.7228 | 0.0434 | 19.3847 |
| 13 | 64.1688 | 177.747 | 16.1891 | 88.8261 | 0.0412 | 15.8254 | 15.6122 | 26.1795 | 17.0949 | 72.3333 | 202.047 | 18.2628 | 88.8294 | 0.0338 | 17.575 |
| 14 | 59.7936 | 164.988 | 15.0651 | 88.7942 | 0.0409 | 14.9303 | 14.6463 | 25.1987 | 16.2321 | 68.7131 | 190.098 | 17.1987 | 88.9208 | 0.0461 | 16.8986 |
| 15 | 59.0729 | 162.513 | 14.9089 | 88.7692 | 0.0391 | 14.7747 | 14.5201 | 25.0769 | 16.1699 | 69.1878 | 192.441 | 17.3991 | 88.8907 | 0.0442 | 16.9903 |
| 16 | 62.3147 | 171.64 | 15.723 | 88.8007 | 0.0398 | 15.4771 | 15.1948 | 25.6154 | 16.8673 | 70.4208 | 193.248 | 17.783 | 88.7447 | 0.0426 | 17.3042 |
| 17 | 67.7859 | 186.882 | 17.0772 | 88.7916 | 0.0402 | 16.7383 | 16.4244 | 26.8333 | 17.8314 | 78.3519 | 215.323 | 19.6449 | 88.761 | 0.0323 | 18.975 |
| 18 | 75.0073 | 207.106 | 18.9114 | 88.8195 | 0.041 | 18.2489 | 18.0558 | 28.5128 | 19.3141 | 85.6261 | 236.741 | 21.5119 | 88.851 | 0.0383 | 20.7639 |
| 19 | 84.1885 | 231.753 | 21.2425 | 88.8039 | 0.0384 | 20.3161 | 20.0333 | 30.5385 | 21.2647 | 95.6192 | 258.584 | 23.9764 | 88.6048 | 0.0372 | 22.8528 |
| 20 | 85.887 | 236.996 | 21.6681 | 88.8076 | 0.0414 | 20.6849 | 20.3833 | 31 | 21.609 | 97.4533 | 269.77 | 24.677 | 88.8328 | 0.0368 | 23.4583 |
| 21 | 76.8501 | 210.969 | 19.3417 | 88.7727 | 0.0413 | 18.7219 | 18.3731 | 28.9167 | 19.825 | 89.1136 | 247.7 | 22.331 | 88.9107 | 0.0352 | 21.3681 |
| 22 | 55.4379 | 153.087 | 13.953 | 88.8308 | 0.0412 | 13.9355 | 13.6853 | 24.2308 | 15.3269 | 60.5653 | 166.245 | 15.3742 | 88.6858 | 0.0408 | 15.0417 |
| 23 | 32.6534 | 90.4436 | 8.2096 | 88.8384 | 0.0393 | 8.8598 | 8.691 | 19.109 | 10.6154 | 37.5242 | 104.317 | 9.4498 | 88.8628 | 0.0407 | 9.9625 |

… (more columns in the original file)

**Sheet: Hosts**

| Web hosts: normal busy hour, event hour and processor cost per request |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: D\_Web (Zabbix). Normal busy hour 20:00-21:00, 13 days. Event hour 08:00-09:00, 7 February. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Host | vCPU | Normal busy hour: CPU % | Normal: highest 5-min CPU % | Normal: load (1-min) | Normal: load per vCPU | Normal: busy workers | Normal: memory % | Normal: requests/s accepted | Event hour: CPU % | Event hour: highest CPU % | Event hour: load | Event hour: busy workers | Event hour: memory % | CPU points per request/s (slope) | CPU at rest (intercept) |
| web01 | 16 | 15.9199 | 19.2 | 2.9558 | 0.1847 | 3.3949 | 35.4263 | 14.3295 | 23.425 | 28 | 4.3742 | 67.2333 | 61.9167 | 0.8169 | 3.6824 |
| web02 | 16 | 15.841 | 19.6 | 2.9428 | 0.1839 | 3.4109 | 35.5173 | 14.2917 | 23.0083 | 25.9 | 4.2092 | 67.275 | 62.3083 | 0.9997 | 1.6019 |
| web03 | 16 | 15.8987 | 19.6 | 2.9383 | 0.1836 | 3.4006 | 35.4885 | 14.3122 | 23.225 | 27.1 | 4.2642 | 67.275 | 62.2583 | 1.0018 | 1.5886 |
| web04 | 16 | 15.9263 | 19.4 | 2.9714 | 0.1857 | 3.3987 | 35.3679 | 14.3532 | 23.525 | 27.1 | 4.2583 | 67.325 | 62.3333 | 0.998 | 1.6118 |
| web05 | 8 | 30.2199 | 38.4 | 2.7897 | 0.3487 | 3.3923 | 42.5808 | 14.3071 | 45.3 | 54.6 | 4.1717 | 67.4333 | 71.8417 | 2.0005 | 1.5966 |
| web06 | 8 | 30.3038 | 38.3 | 2.8236 | 0.3529 | 3.3859 | 42.5474 | 14.3167 | 45.6833 | 55 | 4.1592 | 67 | 71.625 | 2.0024 | 1.5859 |
| All / mean | 80 | 20.6849 | 25.75 | 2.9036 | 0.2399 | 3.3972 | 37.8214 | 14.3184 | 30.6944 | 36.2833 | 4.2394 | 67.2569 | 65.3806 | 1.3032 | 1.9445 |
| web03: the monitoring agent was stopped on 5 February, 14:20 to 17:55 CT (CHG-20405). 43 five-minute samples are missing. The host stayed in rotation. None falls in the normal busy hour or on 7 February. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| web01 also runs the thumbnail job from 01:00 to about 01:40, which raises its CPU to about 24 percent at a quiet hour and weakens its slope estimate. The slope of web02 to web04 is used for the 16 vCPU hosts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Statements**

| Database statements by time used, 10 February 05:05 to 16 February 00:00 CT |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: D\_Digest\_0216. The counters were cleared by the restart of 10 February 05:05, so the two snapshots may not be subtracted. |   |   |   |   |   |   |   |   |   |
| Rank | Statement | Executions | Total time, s | Share, % | Mean time, ms | Rows read per execution | Rows returned per execution | Temporary disk tables per execution | No index used, % |
| 1 | SELECT \`p\` . \`id\` , \`p\` . \`sku\` , \`p\` . \`name\` , \`pr\` . \`price\` , COUNT ( \* ) OVER ( ) FROM \`product\` \`p\` JOIN \`product\_attribute\` \`pa\` ON \`pa\` . \`product\_id\` = \`p\` . \`id\` JOIN \`price\` \`pr\` ON \`pr\` . \`product\_id\` = \`p\` . \`id\` WHERE \`pa\` . \`attribute\_id\` IN (...) AND \`pa\` . \`value\_id\` IN (...) GROUP … | 2313507 | 383590 | 38.1585 | 165.804 | 39758.9 | 37.2958 | 1 | 0 |
| 2 | SELECT \`s\` . \`store\_id\` , \`s\` . \`on\_hand\` - \`s\` . \`reserved\` AS \`avail\` FROM \`store\_stock\` \`s\` JOIN \`store\` \`st\` ON \`st\` . \`id\` = \`s\` . \`store\_id\` WHERE \`s\` . \`product\_id\` = ? AND \`st\` . \`region\_id\` = ? | 15351748 | 211258 | 21.0154 | 13.7612 | 1170.89 | 11.2151 | 0 | 0 |
| 3 | SELECT \`id\` , \`name\` , \`url\_key\` FROM \`product\` WHERE \`name\` LIKE ? ORDER BY \`search\_weight\` DESC LIMIT ? | 940816 | 108818 | 10.8249 | 115.663 | 96208.7 | 8.0872 | 0 | 100 |
| 4 | SELECT \* FROM \`price\_rule\` WHERE \`active\` = ? AND \`starts\_at\` &lt;= NOW ( ) AND \`ends\_at\` &gt;= NOW ( ) AND \`product\_group\_id\` = ? | 70280391 | 75583.9 | 7.5189 | 1.0755 | 74.2783 | 3.0198 | 0 | 0 |
| 5 | SELECT \* FROM \`product\` WHERE \`id\` = ? | 102806348 | 44024.1 | 4.3794 | 0.4282 | 0.9672 | 0.9654 | 0 | 0 |
| 6 | SELECT \`ci\` . \* , \`p\` . \`name\` , \`p\` . \`weight\` FROM \`cart\_item\` \`ci\` JOIN \`product\` \`p\` ON \`p\` . \`id\` = \`ci\` . \`product\_id\` WHERE \`ci\` . \`cart\_id\` = ? | 31276188 | 26042.8 | 2.5907 | 0.8327 | 6.0867 | 3.0126 | 0 | 0 |
| 7 | UPDATE \`customer\_session\` SET \`last\_seen\_at\` = NOW ( ) , \`payload\` = ? WHERE \`token\` = ? | 11727137 | 23962.6 | 2.3837 | 2.0433 | 1.0194 | 0 | 0 | 0 |
| 8 | SELECT \* FROM \`customer\_session\` WHERE \`token\` = ? LIMIT ? | 25375207 | 23592.8 | 2.3469 | 0.9298 | 0.9916 | 1.0049 | 0 | 0 |
| 9 | SELECT \`c\` . \`id\` , \`c\` . \`name\` , \`c\` . \`url\_key\` , \`c\` . \`parent\_id\` FROM \`category\` \`c\` WHERE \`c\` . \`visible\` = ? ORDER BY \`c\` . \`position\` | 9025542 | 17577.1 | 1.7485 | 1.9475 | 414.257 | 385.824 | 0 | 0 |
| 10 | SELECT \* FROM \`media\_asset\` WHERE \`product\_id\` = ? ORDER BY \`position\` | 44864416 | 16964.6 | 1.6876 | 0.3781 | 4.8175 | 4.9895 | 0 | 0 |
|   | All 39 statements | 533676530 | 1,005,253.60 | 100 |   |   |   |   |   |
|   | Reservation statements when no one is waiting (mean ms): lock read + insert + count update + commit. Insert from D\_Digest\_0202; others from D\_Digest\_0216 |   |   |   | 6.1637 |   |   |   |   |

**Sheet: Browsers**

| Customer sessions by device class and browser; support level under ARB-STD-014 section 6 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: D\_RUM, classified by the formulas in D\_RUM columns L to O. Period total including 7 February. |   |   |   |   |   |   |   |   |   |   |   |
| Device class |   | Sessions | Share of sessions, % | Orders | Share of orders, % | Order value, \$ | Share of value, % | Page views with LCP, % | LCP good, % | LCP poor, % | Orders per 100 sessions |
| Phone |   | 1464412 | 73.8438 | 19137 | 54.8071 | 1,361,121.68 | 45.7175 | 45.7654 | 66.5875 | 12.1074 | 1.3068 |
| Desktop and laptop |   | 376085 | 18.9643 | 9121 | 26.1219 | 876489 | 29.4396 | 79.758 | 84.1484 | 5.1634 | 2.4252 |
| Tablet |   | 98648 | 4.9744 | 2482 | 7.1083 | 244649 | 8.2173 | 34.7961 | 74.9451 | 8.3812 | 2.516 |
| Store kiosk |   | 43976 | 2.2175 | 4177 | 11.9627 | 494985 | 16.6256 | 87.4487 | 68.3708 | 9.4891 | 9.4984 |
| All customers |   | 1983121 | 100 | 34917 | 100 | 2,977,244.82 | 100 | 54.5733 | 73.1076 | 9.4066 | 1.7607 |
| Device class | Browser | Sessions | Share of sessions, % | Orders | Share of orders, % | Level |   |   |   |   |   |
| Phone | Safari | 650008 | 32.777 | 10187 | 29.1749 | A |   |   |   |   |   |
| Phone | Chrome | 455026 | 22.9449 | 6395 | 18.3149 | A |   |   |   |   |   |
| Phone | Facebook in-app | 238888 | 12.0461 | 1237 | 3.5427 | A |   |   |   |   |   |
| Phone | Samsung Internet | 61153 | 3.0837 | 837 | 2.3971 | A |   |   |   |   |   |
| Phone | Google app | 30436 | 1.5348 | 313 | 0.8964 | B |   |   |   |   |   |
| Phone | Instagram in-app | 22690 | 1.1442 | 91 | 0.2606 | B |   |   |   |   |   |
| Phone | Firefox | 6211 | 0.3132 | 77 | 0.2205 | C |   |   |   |   |   |
| Desktop and laptop | Chrome | 200607 | 10.1157 | 4927 | 14.1106 | A |   |   |   |   |   |
| Desktop and laptop | Edge | 103021 | 5.1949 | 2547 | 7.2944 | A |   |   |   |   |   |
| Desktop and laptop | Safari | 44149 | 2.2262 | 992 | 2.841 | A |   |   |   |   |   |
| Desktop and laptop | Firefox | 28308 | 1.4274 | 655 | 1.8759 | B |   |   |   |   |   |
| Tablet | Safari | 86829 | 4.3784 | 2284 | 6.5412 | A |   |   |   |   |   |
| Tablet | Chrome | 11819 | 0.596 | 198 | 0.5671 | B |   |   |   |   |   |
| Store kiosk | Chrome 109 (kiosk) | 43976 | 2.2175 | 4177 | 11.9627 | A |   |   |   |   |   |
| Check | Sum of rows less all customers | 0 |   | 0 |   |   |   |   |   |   |   |
| Device class | Platform | Sessions | Share of sessions, % | Page views with LCP, % | LCP good, % | LCP poor, % |   |   |   |   |   |
| Phone | iOS | 913804 | 46.0791 | 23.4088 | 79.5586 | 5.7601 |   |   |   |   |   |
| Phone | Android | 550608 | 27.7647 | 83.0877 | 60.4867 | 15.0928 |   |   |   |   |   |
| Desktop and laptop | Windows | 296906 | 14.9717 | 85.4347 | 83.9842 | 5.2422 |   |   |   |   |   |
| Desktop and laptop | macOS | 65708 | 3.3134 | 52.1003 | 87.2556 | 3.825 |   |   |   |   |   |
| Desktop and laptop | ChromeOS | 11468 | 0.5783 | 85.4937 | 75.774 | 8.4818 |   |   |   |   |   |
| Desktop and laptop | Linux | 2003 | 0.101 | 79.3165 | 88.6488 | 3.4147 |   |   |   |   |   |
| Tablet | iPadOS | 86829 | 4.3784 | 30.2511 | 79.3285 | 6.2021 |   |   |   |   |   |
| Tablet | Android | 11819 | 0.596 | 83.1427 | 57.9796 | 16.8151 |   |   |   |   |   |
| Store kiosk | Windows | 43976 | 2.2175 | 87.4487 | 68.3708 | 9.4891 |   |   |   |   |   |
| Automated traffic excluded |   | Sessions | Share of all recorded sessions, % | Page views | Share of page views, % |   |   |   |   |   |   |
| Googlebot, bingbot and Applebot | declared crawlers | 115218 | 5.3232 | 115464 | 1.1707 |   |   |   |   |   |   |
| Headless Chrome | declares automation | 25822 | 1.193 | 28739 | 0.2914 |   |   |   |   |   |   |
| Company synthetic check | job synthetic-check | 7890 | 0.3645 | 23393 | 0.2372 |   |   |   |   |   |   |
| Chrome 121 on Linux x86\_64, 800-pixel window | not declared; one page a session, no order, no LCP sample: treated as automated | 32401 | 1.497 | 31997 | 0.3244 |   |   |   |   |   |   |
| Total excluded |   | 181331 | 8.3777 | 199593 | 2.0237 |   |   |   |   |   |   |
| Check | Rows less total | 0 |   | 0 |   |   |   |   |   |   |   |
| Tests of the user-agent method used in TBR-2025-11 |   | Sessions | Share of customer sessions, % | Comment |   |   |   |   |   |   |   |
| Tablets by user agent alone | iPad, or Android without "Mobile" | 16271 | 0.8205 | Misses iPads that present themselves as a Mac |   |   |   |   |   |   |   |
| iPads presenting as a Mac | "Macintosh" with 5 touch points | 82377 | 4.1539 | A Mac reports 0 touch points |   |   |   |   |   |   |   |
| Kiosks on earlier shell 3.1 | CRHKiosk/3.1 | 3102 | 0.1564 |   |   |   |   |   |   |   |   |
| LCP good, browsers other than Apple WebKit, % | same basis as before Safari 26.2 | 71.0293 |   |   |   |   |   |   |   |   |   |
| Safari page views on versions that report LCP | versions with any LCP sample: 26.2 only | 9 |   | 9 |   |   |   |   |   |   |   |

**Sheet: Comparison**

| Movement since TBR-2025-11, and figures restated or withdrawn |   |   |   |   |
|---|---|---|---|---|
| Measure | TBR-2025-11 | TBR-2026-02 | Change | Note |
| Origin requests per second, normal busy hour | 81 | 85.887 | 4.887 | Same basis |
| Web CPU, mean of six hosts, percent | 19.6 | 20.6849 | 1.0849 | Same basis |
| Busy PHP workers | 19 | 20.3833 | 1.3833 | Of 360 then, 480 now |
| 5xx, percent of origin requests | 0.04 | 0.0414 | 0.0014 | Same basis |
| Edge delivery, Mbps | 226 | 236.996 | 10.9962 | Same basis |
| Origin delivery, Mbps | 20 | 21.6681 | 1.6681 | Same basis |
| Cache hit ratio, percent | 88.6 | 88.8076 | 0.2076 | Same basis |
| Statements per second, primary | 1810 | 1902.49 | 92.4948 | Same basis |
| Connections, primary | 30 | 31 | 1 | Same basis |
| Primary CPU, percent | 20.6 | 21.609 | 1.009 | Same basis |
| Buffer pool hit ratio, percent | 99.93 | 99.9436 | 0.0136 | Pool raised from 80 GB to 96 GB on 29 January |
| Circuit, 95th percentile outbound, Mbps | 641 | 647.28 | 6.28 | November against January |
| Event hour: origin requests per second | 214 | 191.275 | -22.7253 | Black Friday 10:00 hour against 7 February 08:00 hour, both hourly means |
| Event hour: edge delivery, Mbps | 742 | 577.467 | -164.533 | Same |
| Event hour: web CPU, mean of six hosts, percent | 49.2 | 30.6944 | -18.5056 | Same |
| Event hour: busy workers | 49 | 403.542 | 354.542 | Same |
| Figure restated or withdrawn | As printed | Now | Status | Reason |
| Black Friday peaks (214 req/s, 742 Mbps, 49.2 percent) | "Peak load on the day" | Hourly means | Relabeled | The figures equal the 10:00 row of Appendix A, which is hourly. Five-minute data for 28 November had expired when the extract was made on 12 January 2026 (CDN 30 days, Zabbix 31 days). The true five-minute peak was higher and cannot be recovered. |
| Cause of circuit use above the commitment | Growth in visitor traffic | Nightly copy to Omaha | Restated | Origin delivery in the same record was 20 Mbps in the busy hour and 54 Mbps at the Black Friday peak, far below 641. In January the copy occupied 10.9 percent of samples. November circuit samples were not supplied, so the November cause is inferred. |
| Plan for a commitment of 700 Mbps | 700 Mbps | Withdrawn | Withdrawn | Follows from the cause above. |
| Tablet share of sessions | 0.9 percent | 5.0 percent | Restated | iPads present themselves as Mac computers and were counted as desktops. They are identified here by touch points. November cannot be recomputed. |
| Tablet layout may be retired | May be retired | Withdrawn | Withdrawn | Follows from the tablet share. |
| "No Windows 11", "macOS Catalina", "Android 10", "iOS 18" | Shares by version | Withdrawn | Withdrawn | Browsers now send a fixed operating system version. The text does not show the true one. |
| Good LCP on 73 percent of page views | 73 percent | By device class | Qualified | Safari reports LCP only from version 26.2, released in December 2025, so the November figure is understood to contain no iPhone or iPad page views. The like-for-like figure now is 71 percent. |
| Web CPU as a mean of six hosts | 49.2 percent | By host type | Qualified | The mean hides the 8 vCPU hosts, which run at about twice the CPU of the others. |
| Support level for Firefox | B on every device | B on desktop, C on phone | Restated | The standard keeps the list by browser and device class. |

**Sheet: CR-2291 check**

| Statements in CR-2291 compared with the measurements |   |   |   |
|---|---|---|---|
| Statement in CR-2291 | What the measurements show | Finding | Figures |
| All six web hosts reached their worker limit at 08:02 | All workers were busy from 08:02 to 09:07, 66 minutes. | Confirmed | F3.16 |
| The event was the heaviest load the storefront has carried: 894 Mbps against 742, and 237 requests per second against 214 | 894 and 237 are five-minute peaks. 742 and 214 are hourly means. Hour against hour, 7 February carried 577 Mbps and 191 requests per second, which is 22 and 11 percent less than Black Friday. | Not supported | F3.10, F3.11, F4.04, F4.05 |
| 504 errors dropped sharply at once when workers were raised at 08:31 | 504s fell from 2,480 to 832 a minute for one minute, while the new workers filled. From 08:37 to 09:06 they averaged 2,856 a minute, more than before the change. | True for one minute only | F3.25 to F3.27 |
| The increase in workers restored service | Service returned when the allotment sold out at 09:07 (CHG-20412) and reservations stopped. Reservations per minute were lower after the change, 90 against 102. | Not supported | F3.23, F3.24 |
| The tier is too small | At 09:15 the same six hosts answered 175 requests per second with 40 workers busy and no 504. On Black Friday they carried 214 with 49 busy. | Not supported | F3.28, F3.29 |
| With two-thirds more workers the site is sufficient for 10,200 reservations | Reservations pass one at a time. More workers add to the line, not to the rate. 800 workers would need about 811 database connections; the limit is 500 and Option A does not change it. | Not supported | F3.40, F3.45, F3.46 |
| Option B is second choice because primary CPU reached only 64 percent | 64 percent is correct. It also shows that the processor was not the limit, so a larger database host would not raise the reservation rate. | Figure confirmed; option not supported | F5.13 |
| Option C makes customers wait | Correct. Without it they also wait, and most receive an error. | Confirmed; not a reason against | F3.19, F3.21 |
| Option D was not assessed | It is the only option that removes the cause. 15 working days from 24 February ends on 17 March, after the second wave and inside the change freeze. | Assessed in section 3.4 | 'Second wave'!B46 |

**Sheet: Support status**

| Vendor support status at 23 February 2026 and to 23 August 2026 |   |   |   |   |
|---|---|---|---|---|
| Versions from ENV-0031 rev. 44. Vendor dates are from published vendor lifecycles as known to the preparers; they could not be looked up again when the record was written and should be confirmed before they are relied on for a purchase. |   |   |   |   |
| Component | Version in service | Status at 23 February 2026 | Position to 23 August 2026 | Register source |
| PHP (FPM), web01-web06 | 8.1.34 | Out of support | Security support for 8.1 ended on 31 December 2025. No further fixes from the PHP project. | ENV-0031, Software and Hosts sheets |
| MySQL Community Server, three hosts | 8.0.36 | Supported; patch level of January 2024 | Support for 8.0 ends in April 2026, inside the window. Later 8.0 patch releases exist and have not been applied. | ENV-0031, Software and Hosts sheets |
| nginx, web01-web06 | 1.26.3 | Out of support | The 1.26 branch was superseded by 1.28 in April 2025 and receives no further fixes. | ENV-0031, Software and Hosts sheets |
| Redis, crh-cache01 | 7.2.7 | Near end of support | Support for 7.2 is understood to end about 28 February 2026. To be confirmed with the vendor. | ENV-0031, Software and Hosts sheets |
| HAProxy, two hosts | 2.8.14 | Supported | Long-term branch, supported to 2028. | ENV-0031, Software and Hosts sheets |
| Ubuntu Server, all servers | 22.04.5 LTS | Supported | Standard support to spring 2027. | ENV-0031, Software and Hosts sheets |
| Kiosk operating system, 296 units | Windows Embedded 8.1 Industry | Out of support | Extended support ended on 11 July 2023. | ENV-0031, Software and Hosts sheets |
| Kiosk browser, 296 units | Chrome 109.0.5414.120 | Out of support | Last version for this operating system. No updates since 2023. | ENV-0031, Software and Hosts sheets |
| Storefront application | 26.2.1 | In-house | Maintained by the web development group. | ENV-0031, Software and Hosts sheets |

… (11 more sheets in the original file: Assumptions, Sources, D\_CDN, D\_Web, D\_DB, D\_Circuit, D\_Launch, D\_RUM, D\_Digest\_0202, D\_Digest\_0216, D\_InnoDB)
