# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STR-2026-03\_site-technical-record.docx

[Open the file](inputs/STR-2026-03_site-technical-record.docx) · Word document, 127 KB

Halloran & Stern Philatelic Auctions, www.halloranstern.com  
Record STR-2026-03. Prepared by Brandon Vega, Web Development, 2 April 2026. Filed in the operations binder.

#### March in brief

The site was stable all month and Sale 211 on 18 March ran without trouble. The database server was the busiest machine during the sale: its load reached 0.71 per vCPU with 231 bidders on the bid page, just over our watch limit. The web servers had room to spare. CDN traffic was 1,104 GB, 55% of the plan allowance.

The one thing to keep an eye on is the database at Sale 212 in April, which will be larger (section 7).

Table 1. Key figures against last month and our limits

| **Measure**                                | **February** | **March**      | **Watch**   | **Act**     | **Status** |
|--------------------------------------------|--------------|----------------|-------------|-------------|------------|
| Visits                                     | 57,310       | 62,481         |             |             |            |
| Busiest web server, peak load per vCPU     | 0.17         | 0.56           | 0.70        | 1.00        | OK         |
| db-01, peak load per vCPU                  | 0.21         | 0.71           | 0.70        | 1.00        | Watch      |
| Highest memory use, any host               | 75.0%        | 77.4%          | 80%         | 90%         | OK         |
| Fullest disk at month end (web-01)         | 56.9%        | 58.0%          | 80%         | 90%         | OK         |
| Slowest 15 minutes, p95 response           | 402 ms       | 542 ms         | 1,000 ms    | 3,000 ms    | OK         |
| Requests ending in a 5xx error             | 0.03%        | 0.04%          | 0.50%       | 1.00%       | OK         |
| CDN traffic, share of 2,000 GB allowance   | 988 GB (49%) | 1,104 GB (55%) | 80%         | 100%        | OK         |
| Peak database connections, of 151          | 29 (19%)     | 89 (59%)       | 75%         | 90%         | OK         |
| Buffer pool hit rate                       | 99.4%        | 99.4%          | below 99.0% | below 98.0% | OK         |
| Visits on browsers below our support floor | 6.1%         | 5.8%           |             |             |            |

#### 1. Environment

Table 2. Servers and services at 31 March

| **Item**       | **Set-up**                                                                      | **Monthly cost** | **Next step up**                                                                                                                              |
|----------------|---------------------------------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| web-01, web-02 | 2 vCPU, 4 GB RAM, 160 GB disk each. nginx, PHP 8.3                              | \$48 each        | 4 vCPU, 8 GB: \$96 each. Billed by the day, so it can be for a sale week only. One restart per server, done in turn. Disk size stays the same |
| db-01          | 2 vCPU, 8 GB RAM, 200 GB disk. MySQL 8.0, buffer pool 5 GB, max_connections 151 | \$84             | 4 vCPU, 16 GB: \$168. Database offline for a few minutes                                                                                      |
| lb-01          | Load balancer, shares requests evenly between web-01 and web-02                 | \$12             | None needed                                                                                                                                   |
| Extra disk     | None in use                                                                     |                  | \$0.10 per GB a month, added to any server without a restart                                                                                  |
| CDN            | All public traffic passes through it. 2,000 GB a month included                 | \$150            | \$45 for each 500 GB block, or part of one, above the allowance                                                                               |

All servers are at Northmoor Hosting, Newark. Jin Weaver looks after the servers and the database under contract.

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

Table 4. Load by server, March

| **Server** | **Mean CPU** | **Peak CPU** | **Mean load** | **Peak load** | **Peak load per vCPU** | **When**      | **Peak memory** | **Disk, month end** |
|------------|--------------|--------------|---------------|---------------|------------------------|---------------|-----------------|---------------------|
| web-01     | 7.3%         | 46.5%        | 0.13          | 0.94          | 0.47                   | 18 Mar, 11:15 | 63.9%           | 58.0%               |
| web-02     | 6.9%         | 51.0%        | 0.13          | 1.11          | 0.56                   | 18 Mar, 14:15 | 63.3%           | 57.3%               |
| db-01      | 10.1%        | 70.1%        | 0.20          | 1.42          | 0.71                   | 18 Mar, 14:15 | 77.4%           | 49.6%               |

Figure 1. Highest load per vCPU each day

(picture)

On an ordinary day the web servers stay under 0.30 and db-01 under 0.55, its peak being the 04:15 backup. The sale is what loads the site: every open bid page asks the server for the latest bids every 5 seconds, and those requests cannot be cached.

Table 5. Sale 211, 18 March, 10:00 to 16:00

| **Measure**                                 | **Sale 211**       |
|---------------------------------------------|--------------------|
| Most bidders on the bid page at once        | 231                |
| Requests reaching our servers               | 741,453            |
| Peak load per vCPU, web-01 / web-02 / db-01 | 0.47 / 0.56 / 0.71 |
| Slowest 15 minutes, p95 response            | 542 ms             |
| Responses with a 5xx error                  | 50                 |
| Peak database connections, of 151           | 89                 |
| Slow queries                                | 72                 |

#### 3. Traffic and bandwidth

Table 6. Traffic, March

| **Measure**                 | **February** | **March** |
|-----------------------------|--------------|-----------|
| CDN traffic to visitors     | 988 GB       | 1,104 GB  |
| Fetched from our servers    | 102 GB       | 113 GB    |
| Cache hit rate, by bytes    | 89.7%        | 89.7%     |
| Cache hit rate, by requests | 71.9%        | 62.1%     |
| Requests at the CDN         | 5,014,000    | 6,232,262 |
| Requests reaching lb-01     | 1,412,000    | 2,405,467 |
| Median p95 response time    | 254 ms       | 261 ms    |
| 5xx responses               | 412          | 904       |

Table 7. CDN traffic by type of file

| **Type**               | **GB** | **Share** |
|------------------------|--------|-----------|
| Lot and page images    | 824    | 75%       |
| PDF catalogues         | 156    | 14%       |
| Scripts, styles, fonts | 71     | 6%        |
| Pages and bid updates  | 40     | 4%        |
| Other                  | 13     | 1%        |

Figure 2. CDN traffic per day

(picture)

The three busiest days were 18 March (59 GB), 3 March (59 GB) and 16 March (54 GB): the sale, the Sale 211 catalogue email and the sale reminder. The cache hit rate by requests fell because bid updates always go to our servers.

#### 4. Database

db-01 answered 30.3 million queries, about 977,000 a day. The slow query log holds 601 statements that took one second or longer.

Table 8. Five slowest queries by total time

| **Query**                                                                                   | **Count** | **Total, s** | **Mean, s** | **Longest, s** | **Mean rows read** |
|---------------------------------------------------------------------------------------------|-----------|--------------|-------------|----------------|--------------------|
| Nightly consignor report (INSERT INTO report_consignor_daily ... SELECT from lots and bids) | 31        | 515          | 16.6        | 18.9           | 2,359,658          |
| Lot search (SELECT from lots WHERE title, description or scott_no LIKE '%term%')            | 267       | 453          | 1.7         | 5.4            | 284,756            |
| Prices realised by category (SELECT from lots, categories, bids GROUP BY category)          | 115       | 294          | 2.6         | 7.9            | 930,919            |
| Bid history on the bid page (SELECT from bids WHERE lot_id, status ORDER BY created_at)     | 63        | 82           | 1.3         | 2.2            | 397,852            |
| Open invoices list (SELECT from invoices, users WHERE YEAR(created_at))                     | 28        | 58           | 2.1         | 6.1            | 63,437             |

The consignor report runs at 03:30 when nobody is affected. Lot search reads the whole lots table each time, because a search for text anywhere in a field cannot use an ordinary index. All 63 bid history entries are from the day of Sale 211. That query reads every row in bids to find one lot's history, so it slows as bidders are added.

#### 5. Browsers and devices

Table 9. Device type

| **Device** | **Visits** | **Share** | **Share on sale day** | **Bidder logins** |
|------------|------------|-----------|-----------------------|-------------------|
| Desktop    | 38,526     | 61.7%     | 74.9%                 | 6,628             |
| Phone      | 17,024     | 27.2%     | 14.0%                 | 1,171             |
| Tablet     | 6,931      | 11.1%     | 11.1%                 | 1,304             |

Table 10. Browser

| **Browser**      | **Visits** | **Share** |
|------------------|------------|-----------|
| Safari           | 26,253     | 42.0%     |
| Chrome           | 22,697     | 36.3%     |
| Edge             | 8,326      | 13.3%     |
| Firefox          | 3,520      | 5.6%      |
| Samsung Internet | 926        | 1.5%      |
| Other            | 759        | 1.2%      |

Table 11. Operating system

| **System** | **Visits** | **Share** |
|------------|------------|-----------|
| Windows    | 25,203     | 40.3%     |
| macOS      | 12,423     | 19.9%     |
| iOS        | 12,202     | 19.5%     |
| iPadOS     | 6,352      | 10.2%     |
| Android    | 5,401      | 8.6%      |
| Other      | 900        | 1.4%      |

The commonest screen sizes were 1920x1080 (22% of visits), 1536x864 (10%) and 2560x1440 (8%).

3,651 visits (5.8%) came from browsers below the support floor, along with 635 of the 9,103 bidder logins (7.0%). The largest group is old iPads, most of them stuck on iOS 15 or 12 (1,394 visits), then old versions of Chrome on Windows and Mac (1,045), mostly version 109 on Windows 7 and 8.1. Our customers keep their equipment for a long time, so anything new on the bid page has to be tried on an old iPad.

#### 6. Changes and events

| **Date**                 | **What happened**                                                                  |
|--------------------------|------------------------------------------------------------------------------------|
| 3 March, 10:00           | Sale 211 PDF catalogue announced by email                                          |
| 10 March, 21:30          | Release 2026.03.1: lot page layout, photo captions                                 |
| 16 March, 10:00          | Sale 211 reminder email                                                            |
| 18 March, 10:00 to 16:00 | Sale 211, one day, 412 lots                                                        |
| 22 March, 02:00 to 02:45 | Server restarts for security updates, one at a time. No host metrics for this time |

#### 7. Watch items

1.  Database during sales. Sale 212 on 14 and 15 April is expected to draw more online bidders than Sale 211. The bid history query is what drives db-01 during a sale. An index on bids by lot would take most of that load away. Planned for the April release. Owner: Brandon Vega.

2.  MySQL 8.0 goes out of support at the end of April 2026. The move to MySQL 8.4 is planned for June, after the spring sales. Owner: Jin Weaver.

3.  Zoom viewer. It goes live in April and will add to CDN traffic and to the disks on the web servers. Compare both with this month's figures. Owner: Brandon Vega.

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

## analytics\_devices\_2026-04.csv

[Open the file](inputs/analytics_devices_2026-04.csv) · CSV table, 39 KB

| device\_type | os | os\_version | browser | browser\_version | resolution | visits | visits\_sale\_days | pageviews | bidder\_logins |
|---|---|---|---|---|---|---|---|---|---|
| Desktop | Windows | 11 | Chrome | 146 | 1920x1080 | 1614 | 375 | 13718 | 239 |
| Smartphone | iOS | 26.4 | Mobile Safari | 26.4 | 390x844 | 1531 | 139 | 8047 | 107 |
| Desktop | Windows | 11 | Chrome | 147 | 1920x1080 | 1509 | 348 | 13117 | 232 |
| Smartphone | iOS | 26.4 | Mobile Safari | 26.4 | 393x852 | 1353 | 156 | 6289 | 103 |
| Desktop | macOS | 26 | Safari | 26.4 | 1920x1080 | 1296 | 286 | 13332 | 202 |
| Desktop | Windows | 11 | Microsoft Edge | 146 | 1920x1080 | 1059 | 221 | 10135 | 159 |
| Desktop | Windows | 11 | Microsoft Edge | 147 | 1920x1080 | 1058 | 219 | 10698 | 166 |
| Desktop | macOS | 15 | Safari | 18.6 | 1920x1080 | 887 | 226 | 8708 | 146 |
| Desktop | Windows | 10 | Chrome | 146 | 1920x1080 | 826 | 189 | 8501 | 148 |
| Desktop | Windows | 10 | Chrome | 147 | 1920x1080 | 809 | 184 | 7941 | 140 |
| Smartphone | iOS | 26.4 | Mobile Safari | 26.4 | 430x932 | 794 | 83 | 4327 | 49 |
| Desktop | Windows | 11 | Chrome | 146 | 1536x864 | 767 | 158 | 7648 | 123 |
| Smartphone | iOS | 18.7 | Mobile Safari | 18.7 | 390x844 | 764 | 80 | 3632 | 49 |
| Smartphone | iOS | 26.3 | Mobile Safari | 26.3 | 390x844 | 757 | 99 | 4041 | 64 |
| Desktop | macOS | 26 | Safari | 26.3 | 1920x1080 | 706 | 145 | 6998 | 112 |
| Desktop | Windows | 11 | Chrome | 147 | 1536x864 | 702 | 143 | 6385 | 119 |
| Smartphone | iOS | 18.7 | Mobile Safari | 18.7 | 393x852 | 650 | 71 | 2641 | 40 |
| Smartphone | iOS | 26.4 | Mobile Safari | 26.4 | 402x874 | 639 | 75 | 2919 | 41 |
| Desktop | macOS | 26 | Safari | 26.4 | 1536x864 | 590 | 125 | 5041 | 109 |
| Desktop | Windows | 11 | Chrome | 147 | 2560x1440 | 578 | 121 | 5387 | 92 |
| Smartphone | iOS | 26.3 | Mobile Safari | 26.3 | 393x852 | 570 | 51 | 2843 | 41 |
| Tablet | iPadOS | 26.4 | Mobile Safari | 26.4 | 810x1080 | 565 | 105 | 4927 | 91 |
| Desktop | Windows | 11 | Chrome | 146 | 2560x1440 | 562 | 125 | 4770 | 75 |
| Desktop | macOS | 15 | Chrome | 147 | 1920x1080 | 561 | 105 | 5296 | 94 |
| Desktop | macOS | 15 | Chrome | 146 | 1920x1080 | 546 | 119 | 4643 | 91 |
| Tablet | iPadOS | 26.4 | Mobile Safari | 26.4 | 820x1180 | 542 | 93 | 4663 | 102 |
| Desktop | Windows | 10 | Microsoft Edge | 146 | 1920x1080 | 515 | 129 | 4481 | 96 |
| Desktop | Windows | 11 | Microsoft Edge | 146 | 1536x864 | 511 | 103 | 4061 | 83 |
| Desktop | Windows | 10 | Microsoft Edge | 147 | 1920x1080 | 502 | 97 | 5080 | 98 |
| Tablet | iPadOS | 26.4 | Mobile Safari | 26.4 | 768x1024 | 483 | 96 | 3716 | 97 |
| Smartphone | iOS | 26.4 | Mobile Safari | 26.4 | 375x667 | 476 | 53 | 2620 | 32 |
| Tablet | iPadOS | 18.7 | Mobile Safari | 18.7 | 810x1080 | 467 | 95 | 3494 | 92 |
| Desktop | macOS | 26 | Safari | 26.4 | 2560x1440 | 457 | 106 | 3954 | 76 |
| Tablet | iPadOS | 18.7 | Mobile Safari | 18.7 | 820x1180 | 448 | 77 | 3952 | 85 |
| Desktop | Windows | 11 | Microsoft Edge | 147 | 1536x864 | 420 | 89 | 3964 | 82 |
| Desktop | macOS | 15 | Safari | 18.6 | 1536x864 | 416 | 98 | 3785 | 75 |
| Desktop | Windows | 11 | Firefox | 149 | 1920x1080 | 396 | 90 | 3971 | 71 |
| Desktop | Windows | 11 | Microsoft Edge | 146 | 2560x1440 | 396 | 79 | 3531 | 69 |
| Desktop | macOS | 14 | Safari | 17.6 | 1920x1080 | 394 | 89 | 3350 | 68 |
| Desktop | Windows | 11 | Chrome | 146 | 1366x768 | 393 | 94 | 3774 | 67 |
| Tablet | iPadOS | 18.7 | Mobile Safari | 18.7 | 768x1024 | 393 | 79 | 3338 | 87 |
| Desktop | Windows | 10 | Chrome | 147 | 1536x864 | 392 | 71 | 3895 | 47 |
| Desktop | Windows | 10 | Chrome | 146 | 1536x864 | 387 | 99 | 3465 | 58 |
| Smartphone | iOS | 18.7 | Mobile Safari | 18.7 | 430x932 | 381 | 30 | 1846 | 23 |
| Desktop | Windows | 11 | Chrome | 147 | 1366x768 | 378 | 87 | 3599 | 53 |
| Desktop | macOS | 26 | Safari | 26.3 | 1536x864 | 357 | 75 | 3510 | 71 |
| Smartphone | iOS | 18.7 | Mobile Safari | 18.7 | 402x874 | 351 | 54 | 1950 | 25 |
| Tablet | iPadOS | 17.7 | Mobile Safari | 17.7 | 810x1080 | 333 | 62 | 2735 | 61 |
| Desktop | Windows | 11 | Chrome | 146 | 1440x900 | 332 | 78 | 3242 | 58 |
| Desktop | Windows | 11 | Microsoft Edge | 147 | 2560x1440 | 325 | 71 | 3083 | 50 |
| Smartphone | iOS | 26.3 | Mobile Safari | 26.3 | 430x932 | 320 | 34 | 1894 | 13 |
| Desktop | Windows | 11 | Chrome | 147 | 1440x900 | 319 | 66 | 2747 | 43 |
| Desktop | macOS | 15 | Safari | 18.6 | 2560x1440 | 318 | 73 | 2292 | 61 |
| Desktop | Windows | 7 | Chrome | 109 | 1920x1080 | 311 | 59 | 2719 | 49 |
| Tablet | iPadOS | 15.8 | Mobile Safari | 15.8 | 810x1080 | 310 | 59 | 2374 | 63 |
| Tablet | iPadOS | 17.7 | Mobile Safari | 17.7 | 820x1180 | 309 | 63 | 2458 | 59 |
| Tablet | iPadOS | 17.7 | Mobile Safari | 17.7 | 768x1024 | 304 | 47 | 2623 | 51 |
| Desktop | macOS | 26 | Safari | 26.4 | 1366x768 | 297 | 56 | 3141 | 51 |
| Tablet | iPadOS | 15.8 | Mobile Safari | 15.8 | 820x1180 | 296 | 61 | 2069 | 69 |

… (668 more rows in the original file)

## cdn\_daily\_2026-04.csv

[Open the file](inputs/cdn_daily_2026-04.csv) · CSV table, 3 KB

| date\_utc | requests | requests\_cached | bytes\_total | bytes\_cached | bytes\_images | bytes\_zoom\_tiles | bytes\_pdf | bytes\_html\_json | bytes\_js\_css\_fonts | bytes\_other |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 | 185562 | 132479 | 36584585882 | 33165870694 | 28609781586 | 0 | 3866647985 | 1271360803 | 2371699090 | 465096418 |
| 2026-04-02 | 258324 | 183003 | 67636800180 | 62154782514 | 38142088438 | 0 | 23586901066 | 1823453927 | 3504568605 | 579788144 |
| 2026-04-03 | 234002 | 164041 | 54885635767 | 49691277276 | 35699600775 | 0 | 13910677954 | 1748209785 | 2925936741 | 601210512 |
| 2026-04-04 | 163942 | 115873 | 31021445297 | 27773447459 | 24016111005 | 0 | 3366764947 | 1102052552 | 2128127229 | 408389564 |
| 2026-04-05 | 129988 | 90947 | 27766730014 | 24924138725 | 21821413924 | 0 | 2987466679 | 913262381 | 1706980062 | 337606968 |
| 2026-04-06 | 177376 | 124056 | 37397466610 | 33505426888 | 29281433185 | 0 | 3904441344 | 1316858841 | 2412363265 | 482369975 |
| 2026-04-07 | 200971 | 140697 | 39672507676 | 35457257048 | 31484599472 | 0 | 3473957692 | 1449601048 | 2724555603 | 539793861 |
| 2026-04-08 | 243650 | 185961 | 51166643349 | 44809743677 | 29061819625 | 13682848989 | 4091108540 | 1412547468 | 2508311406 | 410007321 |
| 2026-04-09 | 264226 | 208990 | 56739619966 | 48858192593 | 27407860259 | 21425602881 | 3615813044 | 1380272139 | 2464390302 | 445681341 |
| 2026-04-10 | 264022 | 210804 | 54492168790 | 46686853463 | 27041792402 | 19654944328 | 3780003830 | 1282837522 | 2361416123 | 371174585 |
| 2026-04-11 | 231609 | 184775 | 49575840955 | 42372770697 | 23789771591 | 18869991513 | 3488123154 | 1135041281 | 1936114451 | 356798965 |
| 2026-04-12 | 246087 | 198054 | 48113794994 | 41430078273 | 23859314299 | 17373503348 | 3196357784 | 1115254289 | 2208133728 | 361231546 |
| 2026-04-13 | 361839 | 290382 | 83612173228 | 73437415491 | 32654542895 | 28110325063 | 17606149098 | 1666265300 | 3114990239 | 459900633 |
| 2026-04-14 | 1675984 | 479936 | 141933212544 | 120357333981 | 65755207469 | 49135018363 | 15172457401 | 5349155425 | 5567677944 | 953695942 |
| 2026-04-15 | 1857453 | 500215 | 131968927358 | 111241820555 | 65091401608 | 47526320209 | 7783012356 | 5234558038 | 5430517417 | 903117730 |
| 2026-04-16 | 315005 | 250407 | 69117672492 | 59301831535 | 32220284530 | 26890455474 | 5127979454 | 1435217118 | 2907172240 | 536563676 |
| 2026-04-17 | 375018 | 299946 | 93284034701 | 82095832811 | 38583921032 | 29322768749 | 19705515220 | 1799843814 | 3376156236 | 495829650 |
| 2026-04-18 | 284943 | 227102 | 65830881529 | 57284618392 | 30012875214 | 21168927503 | 10331529848 | 1369640881 | 2468789236 | 479118847 |
| 2026-04-19 | 237009 | 189867 | 50393371799 | 43225928494 | 25239861998 | 18090201379 | 3507664248 | 1144180085 | 2056715391 | 354748698 |
| 2026-04-20 | 267314 | 212511 | 57966373937 | 50393782382 | 27716816176 | 22115740931 | 4062586231 | 1271249482 | 2353642464 | 446338653 |
| 2026-04-21 | 276730 | 222505 | 58241257985 | 50198043329 | 26859822775 | 22571845218 | 4592787147 | 1304813123 | 2446827432 | 465162290 |
| 2026-04-22 | 276410 | 220760 | 59606579909 | 50720476612 | 29090743476 | 22385577619 | 4018377346 | 1350780429 | 2405879184 | 355221855 |
| 2026-04-23 | 314296 | 251993 | 66486175202 | 57149548427 | 34055437074 | 23386389224 | 4151901712 | 1485968204 | 2869580510 | 536898478 |
| 2026-04-24 | 445694 | 230068 | 66271678321 | 51724747799 | 27859721699 | 23540932719 | 4608935639 | 7312881380 | 2440213842 | 508993042 |
| 2026-04-25 | 230181 | 183168 | 48240687102 | 41567022210 | 23091371057 | 18376624147 | 3301395140 | 1075031151 | 2034063844 | 362201763 |
| 2026-04-26 | 219569 | 174512 | 48143265834 | 41390368285 | 23030208581 | 18071383368 | 3506161100 | 1098452182 | 2107909621 | 329150982 |
| 2026-04-27 | 274977 | 220790 | 57270620265 | 49432197775 | 27728363027 | 21611091052 | 3930356268 | 1296942989 | 2277108696 | 426758233 |
| 2026-04-28 | 339680 | 271304 | 80710968900 | 70275845613 | 34701752169 | 26021439873 | 14865897990 | 1613354851 | 2888085143 | 620438874 |
| 2026-04-29 | 1014017 | 356297 | 101179352237 | 85569402847 | 42990323944 | 38345899999 | 11488430628 | 3329836943 | 4122681935 | 902178788 |
| 2026-04-30 | 291603 | 234239 | 61977199354 | 52858514631 | 30405462081 | 22807570884 | 4400130122 | 1335841580 | 2617486189 | 410708498 |

## db-01\_mysql-slow\_2026-04.log

[Open the file](inputs/db-01_mysql-slow_2026-04.log) · log, 814 KB

```
/usr/sbin/mysqld, Version: 8.0.39 (MySQL Community Server - GPL). started with:
Tcp port: 3306  Unix socket: /var/run/mysqld/mysqld.sock
Time                 Id Command    Argument
# Time: 2026-04-01T07:30:39.741453Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 412269
# Query_time: 16.355082  Lock_time: 0.000002 Rows_sent: 0  Rows_examined: 2366071
use hs_live;
SET timestamp=1775028623;
INSERT INTO report_consignor_daily (report_date, consignor_id, lots, bids, high_total) SELECT '2026-04-01', l.consignor_id, COUNT(DISTINCT l.id), COUNT(b.id), SUM(b.amount) FROM lots l LEFT JOIN bids b ON b.lot_id = l.id WHERE l.sale_no >= 205 GROUP BY l.consignor_id;
# Time: 2026-04-01T07:58:19.846382Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 412591
# Query_time: 1.318986  Lock_time: 0.000007 Rows_sent: 48  Rows_examined: 285422
SET timestamp=1775030298;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%trans-mississippi%' OR l.description LIKE '%trans-mississippi%' OR l.scott_no LIKE '%trans-mississippi%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-01T08:15:33.251276Z
# User@Host: hs_backup[hs_backup] @ db-01 [localhost]  Id: 412602
# Query_time: 7.942994  Lock_time: 0.000008 Rows_sent: 405360  Rows_examined: 405360
SET timestamp=1775031325;
SELECT /*!40001 SQL_NO_CACHE */ `id`, `lot_id`, `user_id`, `paddle_no`, `amount`, `channel`, `status`, `created_at` FROM `bids`;
# Time: 2026-04-01T08:15:59.883700Z
# User@Host: hs_backup[hs_backup] @ db-01 [localhost]  Id: 412925
# Query_time: 10.838585  Lock_time: 0.000002 Rows_sent: 285395  Rows_examined: 285395
SET timestamp=1775031349;
SELECT /*!40001 SQL_NO_CACHE */ * FROM `lots`;
# Time: 2026-04-01T13:34:10.382409Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 413114
# Query_time: 9.773185  Lock_time: 0.000000 Rows_sent: 18  Rows_examined: 941139
SET timestamp=1775050440;
SELECT c.name, COUNT(*) AS lots, SUM(l.price_realized) AS total, MAX(b.amount) AS top_bid FROM lots l JOIN categories c ON c.id = l.category_id LEFT JOIN bids b ON b.lot_id = l.id WHERE l.sale_no = 184 GROUP BY c.name ORDER BY total DESC;
# Time: 2026-04-01T14:04:49.156973Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 413321
# Query_time: 2.118941  Lock_time: 0.000007 Rows_sent: 48  Rows_examined: 285417
SET timestamp=1775052287;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%1869 pictorial%' OR l.description LIKE '%1869 pictorial%' OR l.scott_no LIKE '%1869 pictorial%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-01T15:12:20.765218Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 413574
# Query_time: 1.381355  Lock_time: 0.000001 Rows_sent: 211  Rows_examined: 64370
SET timestamp=1775056339;
SELECT i.*, u.last_name, u.first_name, u.email FROM invoices i JOIN users u ON u.id = i.user_id WHERE YEAR(i.created_at) = 2026 AND i.status IN ('open', 'part_paid') ORDER BY u.last_name;
# Time: 2026-04-01T15:21:04.929354Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 413690
# Query_time: 3.180709  Lock_time: 0.000001 Rows_sent: 17  Rows_examined: 905398
SET timestamp=1775056861;
SELECT c.name, COUNT(*) AS lots, SUM(l.price_realized) AS total, MAX(b.amount) AS top_bid FROM lots l JOIN categories c ON c.id = l.category_id LEFT JOIN bids b ON b.lot_id = l.id WHERE l.sale_no = 200 GROUP BY c.name ORDER BY total DESC;
# Time: 2026-04-01T16:23:35.498796Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414081
# Query_time: 3.523197  Lock_time: 0.000008 Rows_sent: 24  Rows_examined: 941518
SET timestamp=1775060611;
SELECT c.name, COUNT(*) AS lots, SUM(l.price_realized) AS total, MAX(b.amount) AS top_bid FROM lots l JOIN categories c ON c.id = l.category_id LEFT JOIN bids b ON b.lot_id = l.id WHERE l.sale_no = 159 GROUP BY c.name ORDER BY total DESC;
# Time: 2026-04-01T17:44:22.471417Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414105
# Query_time: 1.543174  Lock_time: 0.000001 Rows_sent: 9  Rows_examined: 285425
SET timestamp=1775065460;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%columbian%' OR l.description LIKE '%columbian%' OR l.scott_no LIKE '%columbian%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-01T18:27:14.173181Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414218
# Query_time: 1.530425  Lock_time: 0.000045 Rows_sent: 0  Rows_examined: 39332
SET timestamp=1775068032;
DELETE FROM sessions WHERE last_activity < 1775060832;
# Time: 2026-04-01T19:24:30.175628Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414373
# Query_time: 1.376822  Lock_time: 0.000000 Rows_sent: 9  Rows_examined: 285451
SET timestamp=1775071468;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%trans-mississippi%' OR l.description LIKE '%trans-mississippi%' OR l.scott_no LIKE '%trans-mississippi%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-01T19:50:28.140239Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414602
# Query_time: 1.258981  Lock_time: 0.000004 Rows_sent: 48  Rows_examined: 285431
SET timestamp=1775073026;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%washington franklin%' OR l.description LIKE '%washington franklin%' OR l.scott_no LIKE '%washington franklin%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-01T19:59:03.283778Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 414767
# Query_time: 2.822360  Lock_time: 0.000008 Rows_sent: 94  Rows_examined: 62746
SET timestamp=1775073540;
SELECT i.*, u.last_name, u.first_name, u.email FROM invoices i JOIN users u ON u.id = i.user_id WHERE YEAR(i.created_at) = 2026 AND i.status IN ('open', 'part_paid') ORDER BY u.last_name;
# Time: 2026-04-02T00:33:50.458698Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 414822
# Query_time: 2.013434  Lock_time: 0.000075 Rows_sent: 0  Rows_examined: 48333
SET timestamp=1775090028;
DELETE FROM sessions WHERE last_activity < 1775082828;
# Time: 2026-04-02T01:41:33.440222Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 414842
# Query_time: 1.022178  Lock_time: 0.000015 Rows_sent: 9  Rows_examined: 285446
SET timestamp=1775094092;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%hawaii missionary%' OR l.description LIKE '%hawaii missionary%' OR l.scott_no LIKE '%hawaii missionary%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-02T01:47:49.606141Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414845
# Query_time: 1.224873  Lock_time: 0.000003 Rows_sent: 48  Rows_examined: 285458
SET timestamp=1775094468;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%zeppelin%' OR l.description LIKE '%zeppelin%' OR l.scott_no LIKE '%zeppelin%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 96;
# Time: 2026-04-02T01:55:17.130222Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 414867
# Query_time: 2.307703  Lock_time: 0.000001 Rows_sent: 48  Rows_examined: 285462
SET timestamp=1775094914;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%airmail%' OR l.description LIKE '%airmail%' OR l.scott_no LIKE '%airmail%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 96;
# Time: 2026-04-02T06:22:19.410100Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 414929
# Query_time: 1.417694  Lock_time: 0.000000 Rows_sent: 48  Rows_examined: 285455
SET timestamp=1775110937;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%hawaii missionary%' OR l.description LIKE '%hawaii missionary%' OR l.scott_no LIKE '%hawaii missionary%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-02T06:22:45.459086Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 415328
# Query_time: 1.873398  Lock_time: 0.000002 Rows_sent: 48  Rows_examined: 285444
SET timestamp=1775110963;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%postmaster provisional%' OR l.description LIKE '%postmaster provisional%' OR l.scott_no LIKE '%postmaster provisional%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-02T07:30:39.965820Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 415406
# Query_time: 13.535555  Lock_time: 0.000001 Rows_sent: 0  Rows_examined: 2346455
SET timestamp=1775115026;
INSERT INTO report_consignor_daily (report_date, consignor_id, lots, bids, high_total) SELECT '2026-04-02', l.consignor_id, COUNT(DISTINCT l.id), COUNT(b.id), SUM(b.amount) FROM lots l LEFT JOIN bids b ON b.lot_id = l.id WHERE l.sale_no >= 205 GROUP BY l.consignor_id;
# Time: 2026-04-02T08:15:34.358712Z
# User@Host: hs_backup[hs_backup] @ db-01 [localhost]  Id: 415667
# Query_time: 8.049759  Lock_time: 0.000002 Rows_sent: 405920  Rows_examined: 405920
SET timestamp=1775117726;
SELECT /*!40001 SQL_NO_CACHE */ `id`, `lot_id`, `user_id`, `paddle_no`, `amount`, `channel`, `status`, `created_at` FROM `bids`;
# Time: 2026-04-02T08:15:58.509923Z
# User@Host: hs_backup[hs_backup] @ db-01 [localhost]  Id: 415967
# Query_time: 11.331319  Lock_time: 0.000000 Rows_sent: 285440  Rows_examined: 285440
SET timestamp=1775117747;
SELECT /*!40001 SQL_NO_CACHE */ * FROM `lots`;
# Time: 2026-04-02T11:56:49.925012Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 416063
# Query_time: 1.115093  Lock_time: 0.000001 Rows_sent: 48  Rows_examined: 285465
SET timestamp=1775131008;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%grill%' OR l.description LIKE '%grill%' OR l.scott_no LIKE '%grill%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 96;
# Time: 2026-04-02T13:16:24.763127Z
# User@Host: hs_app[hs_app] @ web-01 [10.20.4.11]  Id: 416178
# Query_time: 1.373818  Lock_time: 0.000001 Rows_sent: 48  Rows_examined: 285478
SET timestamp=1775135783;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%inverted jenny%' OR l.description LIKE '%inverted jenny%' OR l.scott_no LIKE '%inverted jenny%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-02T14:33:27.726138Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 416353
# Query_time: 1.338726  Lock_time: 0.000003 Rows_sent: 17  Rows_examined: 285480
SET timestamp=1775140406;
SELECT l.id, l.sale_no, l.lot_no, l.title, l.estimate_low, l.estimate_high, l.price_realized, l.thumb_path FROM lots l WHERE l.published = 1 AND (l.title LIKE '%penny black%' OR l.description LIKE '%penny black%' OR l.scott_no LIKE '%penny black%') ORDER BY l.sale_no DESC, l.lot_no ASC LIMIT 48 OFFSET 0;
# Time: 2026-04-02T14:42:37.581024Z
# User@Host: hs_app[hs_app] @ web-02 [10.20.4.12]  Id: 416460
# Query_time: 1.117856  Lock_time: 0.000001 Rows_sent: 31  Rows_examined: 285471
SET timestamp=1775140956;

… (the rest is in the original file)
```

## lb-01\_requests\_2026-04.csv

[Open the file](inputs/lb-01_requests_2026-04.csv) · CSV table, 123 KB

| timestamp\_utc | requests | http\_2xx | http\_3xx | http\_4xx | http\_5xx | resp\_p50\_ms | resp\_p95\_ms |
|---|---|---|---|---|---|---|---|
| 2026-04-01T04:00:00Z | 118 | 111 | 2 | 5 | 0 | 78 | 238 |
| 2026-04-01T04:15:00Z | 118 | 114 | 3 | 0 | 1 | 65 | 208 |
| 2026-04-01T04:30:00Z | 113 | 108 | 3 | 1 | 1 | 66 | 208 |
| 2026-04-01T04:45:00Z | 110 | 107 | 1 | 2 | 0 | 70 | 229 |
| 2026-04-01T05:00:00Z | 124 | 117 | 5 | 2 | 0 | 67 | 223 |
| 2026-04-01T05:15:00Z | 134 | 128 | 4 | 2 | 0 | 76 | 240 |
| 2026-04-01T05:30:00Z | 130 | 122 | 6 | 2 | 0 | 62 | 202 |
| 2026-04-01T05:45:00Z | 119 | 111 | 5 | 3 | 0 | 68 | 220 |
| 2026-04-01T06:00:00Z | 109 | 104 | 4 | 1 | 0 | 65 | 207 |
| 2026-04-01T06:15:00Z | 130 | 127 | 2 | 1 | 0 | 61 | 192 |
| 2026-04-01T06:30:00Z | 117 | 110 | 5 | 2 | 0 | 73 | 237 |
| 2026-04-01T06:45:00Z | 125 | 118 | 6 | 1 | 0 | 74 | 227 |
| 2026-04-01T07:00:00Z | 110 | 101 | 5 | 4 | 0 | 62 | 217 |
| 2026-04-01T07:15:00Z | 127 | 117 | 6 | 4 | 0 | 69 | 224 |
| 2026-04-01T07:30:00Z | 112 | 106 | 2 | 4 | 0 | 86 | 264 |
| 2026-04-01T07:45:00Z | 136 | 127 | 7 | 2 | 0 | 71 | 220 |
| 2026-04-01T08:00:00Z | 129 | 123 | 3 | 3 | 0 | 69 | 214 |
| 2026-04-01T08:15:00Z | 123 | 119 | 4 | 0 | 0 | 101 | 335 |
| 2026-04-01T08:30:00Z | 136 | 129 | 6 | 1 | 0 | 71 | 222 |
| 2026-04-01T08:45:00Z | 134 | 124 | 5 | 5 | 0 | 66 | 226 |
| 2026-04-01T09:00:00Z | 150 | 141 | 5 | 4 | 0 | 68 | 225 |
| 2026-04-01T09:15:00Z | 145 | 138 | 5 | 2 | 0 | 66 | 222 |
| 2026-04-01T09:30:00Z | 156 | 149 | 7 | 0 | 0 | 59 | 203 |
| 2026-04-01T09:45:00Z | 187 | 183 | 2 | 2 | 0 | 80 | 251 |
| 2026-04-01T10:00:00Z | 144 | 134 | 8 | 2 | 0 | 68 | 220 |
| 2026-04-01T10:15:00Z | 230 | 216 | 9 | 5 | 0 | 71 | 229 |
| 2026-04-01T10:30:00Z | 222 | 206 | 14 | 2 | 0 | 80 | 244 |
| 2026-04-01T10:45:00Z | 233 | 225 | 6 | 2 | 0 | 79 | 265 |
| 2026-04-01T11:00:00Z | 254 | 241 | 11 | 2 | 0 | 66 | 219 |
| 2026-04-01T11:15:00Z | 371 | 349 | 15 | 7 | 0 | 60 | 208 |
| 2026-04-01T11:30:00Z | 326 | 304 | 18 | 4 | 0 | 81 | 252 |
| 2026-04-01T11:45:00Z | 357 | 336 | 16 | 5 | 0 | 76 | 250 |
| 2026-04-01T12:00:00Z | 406 | 383 | 15 | 7 | 1 | 80 | 248 |
| 2026-04-01T12:15:00Z | 518 | 498 | 15 | 4 | 1 | 78 | 239 |
| 2026-04-01T12:30:00Z | 533 | 512 | 14 | 7 | 0 | 65 | 225 |
| 2026-04-01T12:45:00Z | 601 | 571 | 19 | 11 | 0 | 83 | 293 |
| 2026-04-01T13:00:00Z | 617 | 575 | 32 | 10 | 0 | 77 | 239 |
| 2026-04-01T13:15:00Z | 704 | 671 | 25 | 7 | 1 | 82 | 277 |
| 2026-04-01T13:30:00Z | 846 | 802 | 31 | 13 | 0 | 76 | 251 |
| 2026-04-01T13:45:00Z | 811 | 775 | 26 | 10 | 0 | 93 | 299 |
| 2026-04-01T14:00:00Z | 726 | 699 | 21 | 5 | 1 | 86 | 287 |
| 2026-04-01T14:15:00Z | 981 | 946 | 27 | 8 | 0 | 97 | 285 |
| 2026-04-01T14:30:00Z | 935 | 893 | 30 | 12 | 0 | 95 | 296 |
| 2026-04-01T14:45:00Z | 976 | 939 | 27 | 9 | 1 | 102 | 331 |
| 2026-04-01T15:00:00Z | 1037 | 985 | 32 | 20 | 0 | 82 | 265 |
| 2026-04-01T15:15:00Z | 1164 | 1107 | 44 | 13 | 0 | 107 | 341 |
| 2026-04-01T15:30:00Z | 962 | 922 | 29 | 11 | 0 | 78 | 250 |
| 2026-04-01T15:45:00Z | 1072 | 1031 | 31 | 10 | 0 | 108 | 339 |
| 2026-04-01T16:00:00Z | 1212 | 1146 | 54 | 12 | 0 | 103 | 334 |
| 2026-04-01T16:15:00Z | 1209 | 1160 | 39 | 10 | 0 | 103 | 312 |
| 2026-04-01T16:30:00Z | 1115 | 1059 | 37 | 19 | 0 | 92 | 286 |
| 2026-04-01T16:45:00Z | 1078 | 1030 | 36 | 12 | 0 | 80 | 248 |
| 2026-04-01T17:00:00Z | 1233 | 1175 | 40 | 18 | 0 | 112 | 354 |
| 2026-04-01T17:15:00Z | 1092 | 1041 | 34 | 17 | 0 | 92 | 338 |
| 2026-04-01T17:30:00Z | 1076 | 1031 | 31 | 13 | 1 | 107 | 360 |
| 2026-04-01T17:45:00Z | 1060 | 1008 | 39 | 13 | 0 | 99 | 303 |
| 2026-04-01T18:00:00Z | 1289 | 1234 | 38 | 17 | 0 | 96 | 339 |
| 2026-04-01T18:15:00Z | 1057 | 1000 | 43 | 13 | 1 | 87 | 245 |
| 2026-04-01T18:30:00Z | 1150 | 1101 | 41 | 8 | 0 | 91 | 316 |

… (2,821 more rows in the original file)

## mysql\_status\_daily\_2026-04.csv

[Open the file](inputs/mysql_status_daily_2026-04.csv) · CSV table, 2 KB

| date\_et | questions | slow\_queries | max\_used\_connections | connection\_errors\_max\_connections | threads\_running\_peak | innodb\_buffer\_pool\_read\_requests | innodb\_buffer\_pool\_reads | created\_tmp\_disk\_tables |
|---|---|---|---|---|---|---|---|---|
| 2026-04-01 | 716603 | 18 | 27 | 0 | 4 | 434807155 | 2829234 | 2750 |
| 2026-04-02 | 1032340 | 28 | 31 | 0 | 3 | 629744065 | 3601530 | 4533 |
| 2026-04-03 | 873664 | 17 | 27 | 0 | 3 | 537030598 | 3625490 | 3482 |
| 2026-04-04 | 614321 | 17 | 25 | 0 | 5 | 397089978 | 2466208 | 2699 |
| 2026-04-05 | 537341 | 16 | 24 | 0 | 3 | 331727337 | 1934866 | 1912 |
| 2026-04-06 | 755452 | 19 | 26 | 0 | 5 | 465536234 | 2740918 | 2911 |
| 2026-04-07 | 796694 | 20 | 29 | 0 | 4 | 484907357 | 2820485 | 3287 |
| 2026-04-08 | 766450 | 27 | 26 | 0 | 5 | 503897488 | 2976213 | 3175 |
| 2026-04-09 | 729100 | 28 | 28 | 0 | 3 | 442692584 | 2775545 | 3209 |
| 2026-04-10 | 711354 | 17 | 26 | 0 | 5 | 431939278 | 2672589 | 2695 |
| 2026-04-11 | 628580 | 11 | 25 | 0 | 5 | 382673371 | 2448577 | 2258 |
| 2026-04-12 | 659326 | 12 | 27 | 0 | 3 | 391603669 | 2130076 | 2607 |
| 2026-04-13 | 981999 | 13 | 27 | 0 | 4 | 612999620 | 3727296 | 3644 |
| 2026-04-14 | 13847619 | 1231 | 151 | 1873 | 63 | 8611532956 | 96449169 | 64113 |
| 2026-04-15 | 15642311 | 70 | 96 | 0 | 14 | 9598765717 | 15446142 | 59247 |
| 2026-04-16 | 709446 | 17 | 26 | 0 | 4 | 444343234 | 724058 | 3000 |
| 2026-04-17 | 1025635 | 21 | 27 | 0 | 3 | 631543561 | 1076144 | 4115 |
| 2026-04-18 | 707097 | 12 | 25 | 0 | 5 | 430329944 | 756490 | 2972 |
| 2026-04-19 | 630639 | 18 | 24 | 0 | 3 | 381142078 | 657665 | 2845 |
| 2026-04-20 | 757931 | 20 | 25 | 0 | 3 | 481932705 | 817142 | 2976 |
| 2026-04-21 | 723278 | 13 | 27 | 0 | 3 | 433149635 | 759842 | 2520 |
| 2026-04-22 | 745583 | 25 | 25 | 0 | 4 | 461742835 | 727293 | 2746 |
| 2026-04-23 | 834030 | 20 | 29 | 0 | 3 | 494743425 | 874589 | 3547 |
| 2026-04-24 | 2553429 | 265 | 44 | 0 | 5 | 1782878631 | 2859436 | 11999 |
| 2026-04-25 | 622186 | 12 | 24 | 0 | 3 | 396044332 | 677938 | 2606 |
| 2026-04-26 | 622160 | 17 | 28 | 0 | 3 | 391138844 | 682655 | 2231 |
| 2026-04-27 | 749451 | 19 | 27 | 0 | 4 | 465287487 | 715122 | 2939 |
| 2026-04-28 | 925565 | 26 | 28 | 0 | 3 | 577602218 | 969133 | 3590 |
| 2026-04-29 | 7741729 | 31 | 58 | 0 | 10 | 4735828906 | 8193492 | 28480 |
| 2026-04-30 | 669001 | 10 | 27 | 0 | 5 | 415388512 | 810450 | 2789 |

## server\_metrics\_2026-04.csv

[Open the file](inputs/server_metrics_2026-04.csv) · CSV table, 511 KB

| timestamp\_utc | host | cpu\_pct | iowait\_pct | load5 | mem\_used\_pct | disk\_used\_pct | net\_in\_mbps | net\_out\_mbps |
|---|---|---|---|---|---|---|---|---|
| 2026-04-01T04:00:00Z | db-01 | 7.1 | 0.9 | 0.13 | 73.4 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T04:00:00Z | web-01 | 4.0 | 0.2 | 0.06 | 50.6 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T04:00:00Z | web-02 | 4.1 | 0.1 | 0.06 | 48.3 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T04:15:00Z | db-01 | 6.8 | 0.5 | 0.12 | 73.0 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T04:15:00Z | web-01 | 4.1 | 0.2 | 0.07 | 50.7 | 57.9 | 0.06 | 0.04 |
| 2026-04-01T04:15:00Z | web-02 | 4.0 | 0.3 | 0.06 | 48.1 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T04:30:00Z | db-01 | 6.6 | 0.4 | 0.12 | 73.2 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T04:30:00Z | web-01 | 4.3 | 0.2 | 0.07 | 50.9 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T04:30:00Z | web-02 | 4.0 | 0.2 | 0.07 | 48.3 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T04:45:00Z | db-01 | 7.0 | 1.1 | 0.13 | 73.1 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T04:45:00Z | web-01 | 4.3 | 0.3 | 0.07 | 50.8 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T04:45:00Z | web-02 | 4.1 | 0.3 | 0.06 | 47.9 | 57.4 | 0.06 | 0.03 |
| 2026-04-01T05:00:00Z | db-01 | 6.8 | 0.5 | 0.13 | 73.1 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T05:00:00Z | web-01 | 4.5 | 0.1 | 0.07 | 50.5 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T05:00:00Z | web-02 | 3.9 | 0.1 | 0.06 | 47.8 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T05:15:00Z | db-01 | 7.2 | 0.8 | 0.14 | 73.0 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T05:15:00Z | web-01 | 4.1 | 0.1 | 0.07 | 50.6 | 57.9 | 0.06 | 0.04 |
| 2026-04-01T05:15:00Z | web-02 | 3.7 | 0.1 | 0.06 | 48.0 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T05:30:00Z | db-01 | 6.5 | 0.5 | 0.12 | 73.4 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T05:30:00Z | web-01 | 4.2 | 0.5 | 0.06 | 50.5 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T05:30:00Z | web-02 | 4.0 | 0.2 | 0.06 | 48.5 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T05:45:00Z | db-01 | 6.7 | 0.1 | 0.12 | 73.4 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T05:45:00Z | web-01 | 4.0 | 0.2 | 0.07 | 50.1 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T05:45:00Z | web-02 | 4.0 | 0.2 | 0.07 | 48.5 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T06:00:00Z | db-01 | 6.6 | 0.3 | 0.11 | 73.5 | 49.6 | 0.0 | 0.04 |
| 2026-04-01T06:00:00Z | web-01 | 4.0 | 0.3 | 0.06 | 49.9 | 58.0 | 0.06 | 0.03 |
| 2026-04-01T06:00:00Z | web-02 | 3.8 | 0.3 | 0.06 | 48.8 | 57.4 | 0.06 | 0.03 |
| 2026-04-01T06:15:00Z | db-01 | 7.2 | 0.4 | 0.13 | 73.5 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T06:15:00Z | web-01 | 4.7 | 0.6 | 0.07 | 49.4 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T06:15:00Z | web-02 | 4.0 | 0.2 | 0.06 | 48.9 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T06:30:00Z | db-01 | 7.2 | 0.5 | 0.13 | 73.6 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T06:30:00Z | web-01 | 4.5 | 0.4 | 0.07 | 49.1 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T06:30:00Z | web-02 | 4.5 | 0.3 | 0.07 | 48.7 | 57.3 | 0.06 | 0.04 |
| 2026-04-01T06:45:00Z | db-01 | 7.2 | 2.7 | 0.13 | 73.7 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T06:45:00Z | web-01 | 4.2 | 0.2 | 0.07 | 48.7 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T06:45:00Z | web-02 | 4.4 | 0.3 | 0.07 | 48.5 | 57.4 | 0.06 | 0.03 |
| 2026-04-01T07:00:00Z | db-01 | 6.5 | 0.5 | 0.13 | 73.3 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T07:00:00Z | web-01 | 16.7 | 0.0 | 0.4 | 48.5 | 57.9 | 0.06 | 0.03 |
| 2026-04-01T07:00:00Z | web-02 | 4.1 | 0.3 | 0.07 | 47.8 | 57.4 | 0.06 | 0.03 |
| 2026-04-01T07:15:00Z | db-01 | 6.2 | 0.7 | 0.12 | 73.2 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T07:15:00Z | web-01 | 4.1 | 0.1 | 0.07 | 48.9 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T07:15:00Z | web-02 | 4.2 | 0.1 | 0.07 | 47.3 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T07:30:00Z | db-01 | 27.4 | 0.3 | 0.58 | 73.1 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T07:30:00Z | web-01 | 4.3 | 0.1 | 0.07 | 49.3 | 58.0 | 0.06 | 0.03 |
| 2026-04-01T07:30:00Z | web-02 | 4.1 | 0.2 | 0.07 | 47.5 | 57.4 | 0.06 | 0.03 |
| 2026-04-01T07:45:00Z | db-01 | 6.2 | 0.5 | 0.12 | 73.2 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T07:45:00Z | web-01 | 4.3 | 0.4 | 0.07 | 48.8 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T07:45:00Z | web-02 | 4.0 | 0.3 | 0.06 | 47.6 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T08:00:00Z | db-01 | 6.4 | 0.3 | 0.12 | 73.0 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T08:00:00Z | web-01 | 4.3 | 0.2 | 0.07 | 48.9 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T08:00:00Z | web-02 | 4.2 | 0.8 | 0.07 | 47.1 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T08:15:00Z | db-01 | 40.1 | 9.7 | 0.87 | 73.0 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T08:15:00Z | web-01 | 4.5 | 0.3 | 0.07 | 48.7 | 57.9 | 0.06 | 0.04 |
| 2026-04-01T08:15:00Z | web-02 | 4.1 | 0.2 | 0.07 | 47.4 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T08:30:00Z | db-01 | 6.9 | 0.8 | 0.13 | 72.9 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T08:30:00Z | web-01 | 4.6 | 0.2 | 0.08 | 49.1 | 58.0 | 0.06 | 0.04 |
| 2026-04-01T08:30:00Z | web-02 | 4.0 | 0.1 | 0.07 | 47.8 | 57.4 | 0.06 | 0.04 |
| 2026-04-01T08:45:00Z | db-01 | 7.1 | 2.1 | 0.12 | 73.1 | 49.6 | 0.01 | 0.04 |
| 2026-04-01T08:45:00Z | web-01 | 4.4 | 0.3 | 0.07 | 49.0 | 58.0 | 0.06 | 0.04 |

… (8,566 more rows in the original file)

## site\_calendar\_2026-04.xlsx

[Open the file](inputs/site_calendar_2026-04.xlsx) · Excel workbook, 8 KB

**Sheet: Sales**

| Live sales, April and May 2026 (all times Eastern) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sale | Title | Date | Session 1 | Session 2 | Lots | Online bidders registered | Most bidders on the bid page at once | Notes |
| 212 | United States &amp; Possessions, day 1 | 2026-04-14 | 10:00-12:30 | 13:30-17:00 | 590 | 611 | 398 | See INC-0061 |
| 212 | United States &amp; Possessions, day 2 | 2026-04-15 | 10:00-12:30 | 13:30-16:30 | 550 | 611 | 342 | Same registrations as day 1 |
| 213 | Postal History of New York State | 2026-04-29 | 11:00-13:00 | 14:00-16:30 | 385 | 274 | 186 |   |
| 214 | The Aldersgate Collection, day 1 | 2026-05-19 | 10:00-12:30 | 13:30-17:30 | 760 | 830 expected | 540 expected | Lucas's estimate, 30 April |
| 214 | The Aldersgate Collection, day 2 | 2026-05-20 | 10:00-12:30 | 13:30-17:30 | 745 | 830 expected | 540 expected | Same registrations as day 1 |

**Sheet: Changes and events**

| Website changes and events (all times Eastern) |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Time | Type | What happened | Logged by | Ref |
| 2026-04-02 | 10:00 | Email | Sale 212 PDF catalogue live and announced. 18,400 recipients. | C. Herrera |   |
| 2026-04-07 | 22:00 | Release | Release 2026.04.1: zoom viewer on lot pages. Zoom tiles are written to the local disk of web-01 and web-02 (full copy on each) and served through the CDN. Tiles for Sales 209 to 213 were made overnight, finished about 05:00 on 8 April. | B. Vega | WEB-0441 |
| 2026-04-08 | 09:00 | Studio | Studio starts loading scans for Sale 214. Zoom tiles are made each day as scans come in. Last scans due Fri 15 May. | Y. Moreno |   |
| 2026-04-13 | 16:00 | Email | Sale 212 reminder. 18,350 recipients. | C. Herrera |   |
| 2026-04-14 | 14:05 | Incident | Bid page very slow, phone desk getting calls from online bidders. | L. Fuller | INC-0061 |
| 2026-04-14 | 14:20 | Incident | App error log full of "SQLSTATE\[HY000\] \[1040\] Too many connections". | C. Herrera | INC-0061 |
| 2026-04-14 | 15:20 | Config | Bid page refresh changed from every 5 seconds to every 15 seconds. | C. Herrera | INC-0061 |
| 2026-04-14 | 15:35 | Incident | Bid page back to normal at the desk. | L. Fuller | INC-0061 |
| 2026-04-14 | 21:30 | Infrastructure | db-01 resized from 2 vCPU / 8 GB to 4 vCPU / 16 GB, InnoDB buffer pool raised from 5 GB to 11 GB. Database offline about 6 minutes. | J. Weaver | WEB-0452 |
| 2026-04-15 | 09:00 | Config | Bid page refresh put back to every 5 seconds. | C. Herrera | INC-0061 |
| 2026-04-17 | 10:00 | Email | Sale 213 PDF catalogue live and announced. 11,900 recipients. | C. Herrera |   |
| 2026-04-19 | 02:00 | Infrastructure | Monitoring agent updated on all three hosts. No host metrics 02:00 to 03:15. Site stayed up. | J. Weaver | WEB-0455 |
| 2026-04-22 | 22:00 | Release | Release 2026.04.2: new index on bids (lot\_id, status, created\_at); invoice PDF footer corrected. | B. Vega | WEB-0453 |
| 2026-04-24 | 08:45 | Security | One hosting network had been paging through lot search since about 01:15. Blocked at the CDN. | C. Herrera | WEB-0461 |
| 2026-04-28 | 10:00 | Email | Sale 213 reminder. 11,850 recipients. | C. Herrera |   |
| 2026-05-05 | 10:00 | Email | Planned: Sale 214 PDF catalogue live and announced, about 18,500 recipients. | C. Herrera |   |
