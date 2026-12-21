# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STR-2026-04\_site-technical-record.docx

[Open the file](output/STR-2026-04_site-technical-record.docx) · Word document, 165 KB

Halloran & Stern Philatelic Auctions, www.halloranstern.com  
Record STR-2026-04. Prepared by \[name\], Web Development, 4 May 2026. Filed in the operations binder.

#### April in brief

The bid page slowed almost to a stop from 13:45 to 15:30 on 14 April, the first day of Sale 212. The database server was overloaded: every open bid page made it read the whole bids table every 5 seconds. The index that cures this went in on 22 April. Sale 213 then ran without trouble, but with only 186 bidders on the bid page at once. Sale 214 expects 540, so the cure is not yet proved at that size (section 8).

**For decision Friday 8 May: Sale 214, 19 and 20 May.** Extra cost for May is about \$77, of which the first two lines, \$32, need approval.

- **Buy: larger web servers for the sale week, \$22.** At 540 bidders the present ones would reach about 1.1 per vCPU, over our act limit. This is the one that protects the sale.

- **Buy: 50 GB more disk on each web server, \$10 a month.** Zoom viewer files are filling them. They pass our act limit of 90% on about 13 May.

- **Expect: \$45 more from the CDN for May.** Traffic was 95% of the allowance in April and is likely to go over it in May.

- **Do not buy: anything more for the database.** It was doubled on 14 April (\$168 a month, was \$84) and should have enough room. Its connection limit must be raised before the sale, which is free.

Table 1. Key figures against last month and our limits

| **Measure**                                | **March**      | **April**      | **Watch**   | **Act**     | **Status** |
|--------------------------------------------|----------------|----------------|-------------|-------------|------------|
| Visits                                     | 62,481         | 72,036         |             |             |            |
| Busiest web server, peak load per vCPU     | 0.56           | 0.73           | 0.70        | 1.00        | Watch      |
| db-01, peak load per vCPU                  | 0.71           | 4.73           | 0.70        | 1.00        | Act        |
| Highest memory use, any host               | 77.4%          | 79.9%          | 80%         | 90%         | OK         |
| Fullest disk at month end (web-01)         | 58.0%          | 82.9%          | 80%         | 90%         | Watch      |
| Slowest 15 minutes, p95 response           | 542 ms         | 9,760 ms       | 1,000 ms    | 3,000 ms    | Act        |
| Requests ending in a 5xx error             | 0.04%          | 0.09%          | 0.50%       | 1.00%       | OK         |
| CDN traffic, share of 2,000 GB allowance   | 1,104 GB (55%) | 1,897 GB (95%) | 80%         | 100%        | Watch      |
| Peak database connections, of 151          | 89 (59%)       | 151 (100%)     | 75%         | 90%         | Act        |
| Buffer pool hit rate                       | 99.4%          | 99.5%          | below 99.0% | below 98.0% | OK         |
| Visits on browsers below our support floor | 5.8%           | 5.8%           |             |             |            |

#### 1. Environment

Table 2. Servers and services at 30 April

| **Item**       | **Set-up**                                                                                                                              | **Monthly cost** | **Next step up**                                                                                                                              |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| web-01, web-02 | 2 vCPU, 4 GB RAM, 160 GB disk each. nginx, PHP 8.3. Each holds a full copy of the zoom tiles since 7 April                              | \$48 each        | 4 vCPU, 8 GB: \$96 each. Billed by the day, so it can be for a sale week only. One restart per server, done in turn. Disk size stays the same |
| db-01          | 4 vCPU, 16 GB RAM, 200 GB disk. MySQL 8.0, buffer pool 11 GB, max_connections 151. Resized 14 April from 2 vCPU, 8 GB, buffer pool 5 GB | \$168 (was \$84) | No price on file                                                                                                                              |
| lb-01          | Load balancer, shares requests evenly between web-01 and web-02                                                                         | \$12             | None needed                                                                                                                                   |
| Extra disk     | None in use                                                                                                                             |                  | \$0.10 per GB a month, added to any server without a restart                                                                                  |
| CDN            | All public traffic passes through it. 2,000 GB a month included                                                                         | \$150            | \$45 for each 500 GB block, or part of one, above the allowance                                                                               |

The fixed cost is now \$426 a month, up from \$342. All servers are at Northmoor Hosting, Newark. Jin Weaver looks after the servers and the database under contract.

Table 3. Browser support floor (oldest versions we test and fix)

| **Browser**                  | **Oldest version supported** |
|------------------------------|------------------------------|
| Chrome, desktop and Android  | 120                          |
| Edge                         | 120                          |
| Firefox                      | 115                          |
| Safari, Mac, iPhone and iPad | 16.4                         |
| Chrome on iPhone             | Any, on iOS 16.4 or later    |
| Samsung Internet             | 23                           |

#### 2. Server load

Table 4. Load by server, April

| **Server** | **Mean CPU** | **Peak CPU** | **Mean load** | **Peak load** | **Peak load per vCPU** | **When**      | **Peak memory** | **Disk, month end** |
|------------|--------------|--------------|---------------|---------------|------------------------|---------------|-----------------|---------------------|
| web-01     | 8.6%         | 68.3%        | 0.16          | 1.45          | 0.73                   | 14 Apr, 15:00 | 79.4%           | 82.9%               |
| web-02     | 8.2%         | 69.5%        | 0.16          | 1.43          | 0.72                   | 14 Apr, 14:15 | 79.9%           | 82.3%               |
| db-01      | 8.9%         | 99.5%        | 0.25          | 9.46          | 4.73                   | 14 Apr, 14:30 | 79.3%           | 50.9%               |

Figure 1. Highest load per vCPU each day

(picture: Line chart of the highest load per vCPU each day in April for db-01, web-01 and web-02. db-01 reached 4.73 on 14 April, which is off the top of the chart. All three peaked on sale days.)

On an ordinary day the web servers stayed under 0.25. db-01 stayed under 0.55 up to the resize on the evening of 14 April and under 0.27 after it, its peak being the 04:15 backup. That fall is only arithmetic: the same load is now divided by 4 vCPUs instead of 2.

The 0.51 on 24 April is the backup on top of a crawler. One hosting network paged through lot search from 01:15 until it was blocked at 08:45, about 5,500 requests every 15 minutes at a time of night when a few hundred is usual. Responses slowed a little, to 783 ms at worst, inside our watch limit.

Table 5. April sales, with Sale 211 for comparison

[TABLE]

Every open bid page asks the server for the latest bids every 5 seconds, and those requests cannot be cached. On day 2 of Sale 212 the web servers reached 0.69 with 342 bidders, against a watch limit of 0.70. They are the next thing to run out (section 7).

#### 3. Traffic and bandwidth

Table 6. Traffic, April

| **Measure**                 | **March** | **April**  |
|-----------------------------|-----------|------------|
| CDN traffic to visitors     | 1,104 GB  | 1,897 GB   |
| Fetched from our servers    | 113 GB    | 258 GB     |
| Cache hit rate, by bytes    | 89.7%     | 86.4%      |
| Cache hit rate, by requests | 62.1%     | 58.0%      |
| Requests at the CDN         | 6,232,262 | 11,239,155 |
| Requests reaching lb-01     | 2,405,467 | 4,944,905  |
| Median p95 response time    | 261 ms    | 268 ms     |
| 5xx responses               | 904       | 4,595      |

Table 7. CDN traffic by type of file

| **Type**                       | **GB** | **Share** |
|--------------------------------|--------|-----------|
| Lot and page images            | 957    | 50%       |
| Zoom tiles (new, from 8 April) | 570    | 30%       |
| PDF catalogues                 | 215    | 11%       |
| Scripts, styles, fonts         | 83     | 4%        |
| Pages and bid updates          | 56     | 3%        |
| Other                          | 15     | 1%        |

Figure 2. CDN traffic per day

(picture: Bar chart of CDN traffic per day in April, split between served from cache and fetched from our servers. The sale days, 14, 15 and 29 April, are the three highest.)

The three busiest days were the sale days: 14 April (142 GB), 15 April (132 GB) and 29 April (101 GB). The Sale 213 catalogue email on 17 April came next (93 GB).

The zoom viewer accounts for 570 GB of the 793 GB rise since March. It ran for 23 days, at about 25 GB a day. It also lowered the cache hit rate by bytes, from 90.4% in the first week to 85.6% since 8 April, because each tile has to be fetched from us the first time it is viewed. The hit rate by requests fell because there were three sale days instead of one, and bid updates always go to our servers.

#### 4. Database

db-01 answered 59.3 million queries, about 1,977,000 a day. The slow query log holds 2,070 statements that took one second or longer. 1,231 of them are from 14 April and 248 are the crawler’s lot searches on 24 April.

Table 8. Five slowest queries by total time

| **Query**                                                                                   | **Count** | **Total, s** | **Mean, s** | **Longest, s** | **Mean rows read** |
|---------------------------------------------------------------------------------------------|-----------|--------------|-------------|----------------|--------------------|
| Bid history on the bid page (SELECT from bids WHERE lot_id, status ORDER BY created_at)     | 1,091     | 4,671        | 4.3         | 14.6           | 413,018            |
| Lot search (SELECT from lots WHERE title, description or scott_no LIKE '%term%')            | 593       | 1,128        | 1.9         | 10.0           | 286,242            |
| Nightly consignor report (INSERT INTO report_consignor_daily ... SELECT from lots and bids) | 30        | 444          | 14.8        | 18.7           | 2,352,277          |
| Prices realised by category (SELECT from lots, categories, bids GROUP BY category)          | 103       | 274          | 2.7         | 9.8            | 933,518            |
| Single lot by number (SELECT from lots WHERE id)                                            | 74        | 182          | 2.5         | 9.7            | 1                  |

1,053 of the bid history entries are from 14 April and 38 from 15 April. There are none after the index went in on 22 April. The single lot lookup reads one row and is normally instant. All 74 entries are from the slowdown on 14 April, when it was waiting for the processor.

Without the crawler, lot search would show 345 entries and 653 seconds. It still reads the whole lots table each time, as it did in March. The larger buffer pool raised the hit rate from 99.1% (1 to 14 April) to 99.8% (from 15 April).

#### 5. Browsers and devices

Table 9. Device type

| **Device** | **Visits** | **Share** | **Share on sale days** | **Bidder logins** |
|------------|------------|-----------|------------------------|-------------------|
| Desktop    | 45,814     | 63.6%     | 74.3%                  | 7,677             |
| Phone      | 18,222     | 25.3%     | 14.6%                  | 1,282             |
| Tablet     | 8,000      | 11.1%     | 11.0%                  | 1,593             |

Table 10. Browser

| **Browser**      | **Visits** | **Share** |
|------------------|------------|-----------|
| Safari           | 29,743     | 41.3%     |
| Chrome           | 26,513     | 36.8%     |
| Edge             | 9,700      | 13.5%     |
| Firefox          | 4,125      | 5.7%      |
| Samsung Internet | 1,028      | 1.4%      |
| Other            | 927        | 1.3%      |

Table 11. Operating system

| **System** | **Visits** | **Share** |
|------------|------------|-----------|
| Windows    | 29,975     | 41.6%     |
| macOS      | 14,732     | 20.5%     |
| iOS        | 13,044     | 18.1%     |
| iPadOS     | 7,337      | 10.2%     |
| Android    | 5,841      | 8.1%      |
| Other      | 1,107      | 1.5%      |

The commonest screen sizes were 1920x1080 (23% of visits), 1536x864 (11%) and 2560x1440 (8%).

4,211 visits (5.8%) came from browsers below the support floor, along with 738 of the 10,552 bidder logins (7.0%). Both shares are the same as in March. The largest group is again old iPads (1,507 visits), 1,345 of them stuck on iPadOS 15 or 12. Next is Chrome 109 on Windows 7 and 8.1 (1,243), then Safari on older Macs (769). Anything new on the bid page still has to be tried on an old iPad.

#### 6. Changes and events

| **Date**                 | **What happened**                                                                                                                  |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| 2 April, 10:00           | Sale 212 PDF catalogue announced by email, 18,400 recipients                                                                       |
| 7 April, 22:00           | Release 2026.04.1: zoom viewer on lot pages. Tiles for Sales 209 to 213 made overnight, finished about 05:00 on 8 April (WEB-0441) |
| 8 April, 09:00           | Studio starts loading Sale 214 scans. Zoom tiles made daily as they come in, last scans due 15 May                                 |
| 13 April, 16:00          | Sale 212 reminder email, 18,350 recipients                                                                                         |
| 14 April, 10:00 to 17:00 | Sale 212, day 1, 590 lots. Bid page slowdown 13:45 to 15:30 (INC-0061, section 8)                                                  |
| 14 April, 15:20          | Bid page refresh changed from every 5 seconds to every 15 (INC-0061)                                                               |
| 14 April, 21:30          | db-01 resized to 4 vCPU, 16 GB, buffer pool 11 GB. Database offline about 6 minutes (WEB-0452)                                     |
| 15 April, 09:00          | Bid page refresh put back to every 5 seconds (INC-0061)                                                                            |
| 15 April, 10:00 to 16:30 | Sale 212, day 2, 550 lots                                                                                                          |
| 17 April, 10:00          | Sale 213 PDF catalogue announced by email, 11,900 recipients                                                                       |
| 19 April, 02:00 to 03:15 | Monitoring agent updated. Site stayed up. No host metrics for this time (WEB-0455)                                                 |
| 22 April, 22:00          | Release 2026.04.2: index on bids (lot_id, status, created_at), invoice PDF footer corrected (WEB-0453)                             |
| 24 April, 01:15 to 08:45 | One hosting network paged through lot search. Blocked at the CDN (WEB-0461)                                                        |
| 28 April, 10:00          | Sale 213 reminder email, 11,850 recipients                                                                                         |
| 29 April, 11:00 to 16:30 | Sale 213, one day, 385 lots                                                                                                        |

#### 7. Watch items

1.  Sale 214, 19 and 20 May. 830 registered bidders are expected and 540 on the bid page at once, against 398 at the worst of Sale 212. Table 12 scales April’s figures to 540 and Table 13 lists the work. Owners: Web Development and Jin Weaver.

Table 12. What April’s numbers mean for Sale 214

| **What**                        | **April figure**                       | **At Sale 214, as set up now**                       | **Watch / act**        | **What to do**                                                 | **Cost**       |
|---------------------------------|----------------------------------------|------------------------------------------------------|------------------------|----------------------------------------------------------------|----------------|
| Web servers, peak load per vCPU | 0.69 with 342 bidders (Sale 212 day 2) | About 1.1                                            | 0.70 / 1.00            | Go to 4 vCPU, 8 GB on both, 16 to 22 May. Load then about 0.55 | \$22           |
| Disk, web-01                    | 82.9%, rising 0.55 points a day        | 90% on about 13 May, 91% by the last scans on 15 May | 80% / 90%              | Add 50 GB to each web server by 12 May. Then about 70%         | \$10 a month   |
| db-01, peak load per vCPU       | 0.19 with 186 bidders (Sale 213)       | About 0.55                                           | 0.70 / 1.00            | Nothing to buy                                                 | \$0            |
| Database connections            | 96 with 342 bidders, 58 with 186       | About 150 to 170, against a limit of 151             | 75% / 90%              | Raise max_connections to 300                                   | \$0            |
| CDN traffic, May                | 1,897 GB, with zoom on for 23 days     | About 2,100 GB                                       | 80% / 100% of 2,000 GB | Nothing. One 500 GB block will be billed                       | \$45           |
| **Total for May**               |                                        |                                                      |                        |                                                                | **About \$77** |

Web servers: the enlargement costs \$48 a month more for each server, so seven days for two is \$21.68. This assumes the daily rate is the monthly price divided by 31. Left in for the whole month it would be \$96. Scaling by requests or from Sale 213 instead gives 0.9 to 1.2. All of these are well over the watch limit, so the answer is the same.

Disk: a larger web server keeps the same disk, so the two purchases do not replace each other. Deleting zoom tiles for finished sales would also free space at no cost, but those lot pages would lose the zoom viewer.

CDN: an ordinary day with the zoom viewer is about 56 GB, or 1,750 GB over May. The catalogue email, the reminder and two sale days larger than Sale 212 add about 325 GB.

Table 13. Work before and during Sale 214

| **When**                  | **Who**                     | **What**                                                                                                                                                                                                                             |
|---------------------------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| By Tue 12 May             | Jin Weaver                  | Add 50 GB to web-01 and to web-02                                                                                                                                                                                                    |
| By Fri 15 May             | Jin Weaver                  | Raise max_connections from 151 to 300 and check memory on db-01 afterwards. Do this before the web servers grow, since larger ones can open more connections. Run EXPLAIN on the bid history query and confirm it uses the new index |
| Sat 16 May, early morning | Jin Weaver                  | Enlarge web-01, then web-02, one restart each                                                                                                                                                                                        |
| Sat 16 or Sun 17 May      | Web Development, Jin Weaver | Rehearsal, early morning: 540 simulated bid pages refreshing every 5 seconds for 30 minutes. Pass if every server stays under 0.70 per vCPU                                                                                          |
| 19 and 20 May             | Web Development             | Watch db-01 and the web servers during the sessions. If any passes 0.70, change the bid page refresh to 15 seconds at once                                                                                                           |
| After close on 22 May     | Jin Weaver                  | Return both web servers to 2 vCPU, 4 GB. The extra disk stays                                                                                                                                                                        |

2.  MySQL 8.0 went out of support at the end of April, so it gets no more security fixes. Sale 214 will run on it. The move to MySQL 8.4 is planned for June and should not be brought forward ahead of the sale. Owner: Jin Weaver.

3.  Zoom viewer. Each web server takes on about 0.9 GB of tiles a day while scans are loading. With 50 GB more the disks stay under 80% until about 10 June at that rate, so a rule for removing old tiles is needed by then. A full month with the zoom viewer is likely to pass the CDN allowance whenever there is a large sale. Owner: Web Development.

4.  Lot search. The network that crawled it on 24 April is blocked, but another could do the same during a sale. A limit on searches per visitor at the CDN would prevent it. A full-text index would make each search cheaper, after Sale 214. Owner: Web Development.

5.  Size of db-01. With the index in place the larger server may be more than ordinary months need. Going back to the old size would save \$84 a month. Decide after Sale 214, not before. Owner: Jin Weaver.

#### 8. Bid page slowdown, 14 April (INC-0061)

**When.** To the nearest quarter hour it started at 13:45, soon after the second session opened, and ended at 15:30: an hour and three quarters. The first report from the phone desk was at 14:05 and the desk called it normal at 15:35. At the worst, from 14:30, half of all requests took longer than 4.7 seconds and one in twenty took longer than 9.8.

Table 14. The afternoon of 14 April, by quarter hour

| **From** | **Requests** | **db-01 load per vCPU** | **db-01 CPU** | **Busiest web load per vCPU** | **p95 response** | **5xx errors** | **Logged**                                    |
|----------|--------------|-------------------------|---------------|-------------------------------|------------------|----------------|-----------------------------------------------|
| 13:30    | 48,663       | 0.86                    | 87.4%         | 0.54                          | 492 ms           | 0              | Session 2 starts                              |
| 13:45    | 51,620       | 1.42                    | 96.8%         | 0.63                          | 2,140 ms         | 37             |                                               |
| 14:00    | 52,496       | 2.56                    | 99.1%         | 0.70                          | 5,890 ms         | 402            | 14:05 calls reach the phone desk              |
| 14:15    | 53,682       | 3.97                    | 99.4%         | 0.72                          | 8,410 ms         | 688            | 14:20 “Too many connections” in the error log |
| 14:30    | 52,752       | 4.73                    | 99.5%         | 0.69                          | 9,760 ms         | 811            |                                               |
| 14:45    | 56,970       | 4.44                    | 99.4%         | 0.70                          | 9,230 ms         | 743            |                                               |
| 15:00    | 55,383       | 3.60                    | 99.2%         | 0.73                          | 7,980 ms         | 596            |                                               |
| 15:15    | 35,774       | 1.53                    | 95.3%         | 0.51                          | 4,650 ms         | 158            | 15:20 refresh changed to 15 seconds           |
| 15:30    | 23,451       | 0.56                    | 51.0%         | 0.38                          | 421 ms           | 1              | 15:35 desk reports normal                     |

**What the servers were doing.** db-01 ran at 95% to 99.5% CPU from 13:45 to 15:30 with up to 4.7 times the work it had processors for. It was short of processor, not disk: time spent waiting for disk stayed at 3% or less. Queries queued, all 151 connections were taken, and 1,873 further attempts were refused during the day. Our servers returned 3,435 error responses between 13:45 and 15:30, about 1% of requests. The web servers were busy but not the cause. They peaked at 0.73 per vCPU and 70% CPU, partly from holding requests while they waited for the database.

**What caused it.** Every open bid page asks for the latest bids every 5 seconds, and each time the bid history query read all 413,000 rows in the bids table to find one lot, because there was no index on lot. The morning session was already over the watch limit, at 0.90. In the afternoon the bidders on the page asked for more than db-01 could answer, and once it fell behind each query took longer still: the slow ones averaged 1.3 seconds at 13:30 and 5.9 seconds at 14:30. No backup, nightly report, release or crawler was running at the time. The March record had listed the index for the April release. It was not in the release of 7 April and went in on 22 April, a week after the sale.

**Is it fixed?** The cause has been removed, but the fix has not yet been tested at the size of Sale 214. Three things were changed:

- Refresh every 15 seconds (14 April, 15:20). This ended the slowdown: requests fell by more than half and the page was normal within ten minutes. It was put back to 5 seconds the next morning, so it protects nothing now. It is the fallback for Sale 214.

- Larger db-01 (14 April, 21:30). This got Sale 212 through day 2 with 342 bidders, at 0.55 per vCPU and no slowdown. It gave more room but did not cure the cause. The query still read the whole table, and 38 runs took over a second.

- Index on bids (22 April, 22:00). This is the cure. At Sale 213 no bid history query took a second or longer, where Sale 211 in March had 63. At similar traffic, about 27,000 requests in 15 minutes, db-01’s load was roughly a third lower than on day 2 of Sale 212, on the same size of server.

Sale 213 had 186 bidders on the page at once, about a third of what Sale 214 expects. Scaled up, db-01 would reach about 0.55 per vCPU, under the watch limit, but that is an estimate. The connection limit that was hit on 14 April is still 151 and has to be raised whatever the load. The rehearsal in Table 13 is what would prove the fix.

For Jin: the exports do not show the index in use directly. The consignor report and prices realised queries also join bids by lot, and they read as many rows after 22 April as before. Hence the EXPLAIN in Table 13.

#### Appendix. How the figures are counted

- The month runs from 00:00 on the first to 24:00 on the last day, Eastern time. The host, load balancer and slow query exports are stamped in UTC and cut to the Eastern month. Times in this record are Eastern. CDN days are UTC days, as the CDN supplies them.

- Host and load balancer figures come in 15-minute samples, stamped with the start of the 15 minutes. Missing samples are left out, not filled in.

- Load is the 5-minute load average. Peak load is the highest sample. Load per vCPU divides it by the number of vCPUs the server had at that moment.

- Sale-day figures run from the start of the first session to the end of the last, lunch break included.

- GB means 1,000,000,000 bytes. Cache hit rate is cached divided by total.

- p95 response is the time within which 95% of requests in a 15-minute sample were answered. The monthly figure is the median of the samples.

- Buffer pool hit rate is 1 minus innodb_buffer_pool_reads divided by innodb_buffer_pool_read_requests, on month totals.

- Slow queries are grouped by statement, ignoring the values in them, and ranked by total time. The nightly backup (user hs_backup) counts in the number of slow queries but is left out of the ranking.

- Visits come from our own analytics, without known bots. Phones include the type the analytics calls phablet. Chrome on iPhone counts as Chrome. Browsers and systems with under 1% of visits, and any not recognised, go under Other, except Samsung Internet, which is always shown.

- New: db-01 is counted at 2 vCPU up to 21:30 on 14 April and at 4 vCPU from then on.

- New: peak database connections in Table 5 are for the whole day.

- New: the crawler of 24 April is counted in all but the visits. It added about 157,000 requests, 3% of those reaching lb-01.

- New: the Sale 214 estimates multiply the April peak by 540 and divide by the bidders on the page that day. The 540 is the sale team’s estimate of 30 April.
