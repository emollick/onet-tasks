# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## site\_technical\_record\_2026.xlsx

[Open the file](output/site_technical_record_2026.xlsx) · Excel workbook, 55 KB

**Sheet: Read me**

| Site technical record, 2026 |   |
|---|---|
| Unaweep Seed &amp; Nursery, Grand Junction. Kept by Emma Tanaka. Read by Wanda Wang, Harold Goldberg, Juan Espinoza. |   |
| What this is | The technical record of unaweepseed.com: what the server, the content delivery network and the database did each month, and what visitors used to reach us. One tab per month, one row per month on Trend, and the support matrix that follows from it. |
| Clock | The record is kept in Mountain time. The server metrics and the slow query log are stamped in UTC. A server metrics row is stamped with the start of its hour. CDN and Analytics figures are already in Mountain time. |
| Gaps | Missing hours are not filled or estimated. Hours recorded are stated, with the cause. |
| CPU | Every CPU figure is worked from the hourly average, cpu\_avg\_pct. The 95th percentile is the one Excel gives with PERCENTILE.INC. |
| Memory | Percent of 16,384 MB. |
| Transfer | 1 GB is 1,000,000,000 bytes. Origin transfer is total less cached. The hosting allowance is counted on origin transfer. |
| Database | Status counters run on from month to month, so each figure is the month-end snapshot less the month-start snapshot. Buffer pool hit rate is 1 less (Innodb\_buffer\_pool\_reads / Innodb\_buffer\_pool\_read\_requests). Queries per second is Queries / Uptime. Size is data plus indexes. |
| Slow queries | Grouped by the place on the site that runs them, with values replaced by ?, in order of total time. The nightly backup goes on the last line and is not counted against the limit. |
| Browsers | Share of all sessions in the month. A line is a browser on a platform, all versions and device categories together, so iPads are in iOS. Lines under 0.1%, and (not set), go to All others. |
| Oldest version at 95% | The highest major version which, together with everything newer, covers at least 95% of that line's sessions. Safari (in-app) reports no version and follows Safari on iOS. |
| Screens | Grouped by width. The reference screen is the commonest screen in the group. A group under 1.0% of sessions gets no reference screen in the support matrix. |
| Unusual traffic | Crawlers, mailings and incidents stay in the figures and are named in the observations. |
| Status | OK, Watch or Over, from the Limits tab. A value equal to a line counts as having reached it. |
| Observations | Four to six. Each gives its figure, gives the cause where the change log shows one and says so where it does not, and says what follows for design, testing or the server. |
| Tiers | Tier A from 2.0% of sessions, Tier B from 0.5%, Tier C below that, on unrounded shares. A line moves up as soon as it reaches the higher tier. It moves down only after two months running below its present tier. |
| Support matrix | One revision a month, numbered in order, in force from the second Monday after the month closes. The new revision replaces the old one on the tab. Printed on one page for the test bench. |
| Test bench |   |
| iPhone 8 | iOS 16.7, the last it will take |
| iPhone 12 | held at iOS 17.6 |
| iPhone 16 | iOS 26, kept current |
| iPad 9th gen | iPadOS 26, kept current |
| Pixel 7a | Android 16, kept current |
| Galaxy A15 | Android 15, Samsung Internet kept current |
| MacBook Air M2 | macOS 26, kept current |
| iMac 2017 | macOS 13, Safari held at 16.6 |
| Dell Latitude 5440 | Windows 11, all Windows browsers |
| Acer Chromebook 314 | ChromeOS, kept current |

**Sheet: Trend**

| Trend, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per closed month, taken from the monthly tabs. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Sessions | Phone share | Average CPU | Peak hourly CPU | Hours at 70% or above | 5xx errors | Total transfer, GB | Origin transfer, GB | Hit ratio, bytes | Queries per second | Buffer pool hit rate | Slow queries | Largest change of the month |
| January | 38914 | 0.498 | 0.171 | 0.298 | 0 | 0.0001 | 253.7 | 38.1 | 0.85 | 26.4 | 0.9981 | 74 | New host from the 12th. |
| February | 61207 | 0.503 | 0.219 | 0.44 | 0 | 0.0001 | 402.1 | 61.1 | 0.848 | 40.8 | 0.9992 | 121 | Server moved up to 4 vCPU and 16 GB. |
| March | 97530 | 0.507 | 0.288 | 0.632 | 0 | 0.0001 | 634.9 | 93.3 | 0.853 | 58.1 | 0.999 | 262 | Plant finder filters released. |
| April | 112846 | 0.511 | 0.316 | 0.784 | 4 | 0.0002 | 744.8 | 113.2 | 0.848 | 68.9 | 0.9988 | 291 | Spring orders opened on the 7th. |
| May | 96210 | 0.5158 | 0.2855 | 0.533 | 0 | 0.0001 | 638.151 | 93.8928 | 0.8529 | 56.4768 | 0.9991 | 243 | WordPress and WooCommerce updates. |
| June | 63484 | 0.5235 | 0.2302 | 0.384 | 0 | 0.0001 | 411.957 | 59.3299 | 0.856 | 40.3861 | 0.9993 | 155 | PHP 8.3 on the 30th. |
| July | 52137 | 0.5318 | 0.2028 | 0.325 | 0 | 0.0001 | 339.621 | 48.6465 | 0.8568 | 34.3094 | 0.9994 | 127 | Cart page revised for phones. |
| August | 78366 | 0.5618 | 0.2652 | 0.951 | 19 | 0.0012 | 617.13 | 151.672 | 0.7542 | 55.7824 | 0.9987 | 406 | Fall orders opened on the 25th. |
| September |   |   |   |   |   |   |   |   |   |   |   |   |   |
| October |   |   |   |   |   |   |   |   |   |   |   |   |   |
| November |   |   |   |   |   |   |   |   |   |   |   |   |   |
| December |   |   |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: 2026-08**

| Site technical record, August 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| unaweepseed.com. Mountain time. Closed 4 September 2026 by ET. |   |   |   |   |   |   |   |   |   |
| 1. Server load |   |   |   |   |   |   |   |   |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | Hour | Avg CPU |   |
| Hours recorded | 741 |   |   |   |   | of 744 in the month. Three lost to security patching at the host on 12 August | 00:00 | 0.1809 |   |
| Average CPU | 0.2652 |   |   |   |   |   | 01:00 | 0.2493 |   |
| 95th percentile hourly CPU | 0.613 |   |   |   |   |   | 02:00 | 0.1572 |   |
| Peak hourly CPU | 0.951 | 0.75 | 0.9 | Over |   | 25 August, 10:00 | 03:00 | 0.1558 |   |
| Hours with CPU at or above 70% | 19 | 8 | 24 | Watch |   | 13 on the nights of the crawler, 15 to 17 August, and 6 on 25 August | 04:00 | 0.1556 |   |
| Peak 5-minute load average | 8.75 | 4 | 8 | Over |   | 25 August, 10:00, on 4 vCPU | 05:00 | 0.1877 |   |
| Average memory used | 0.5848 |   |   |   |   |   | 06:00 | 0.1884 |   |
| Peak memory used | 0.8007 | 0.8 | 0.9 | Watch |   | 25 August, 10:00 | 07:00 | 0.2521 |   |
| Peak PHP workers busy | 40 | 32 | 40 | Over |   | 25 August, 09:00 to 12:00, of 40 | 08:00 | 0.2972 |   |
| Disk used at month end, GB | 100.7 | 128 | 160 | OK |   | of 160 GB | 09:00 | 0.3331 |   |
| Requests reaching the server | 1431901 |   |   |   |   |   | 10:00 | 0.3437 |   |
| Requests answered with a 5xx error | 0.0012 | 0.001 | 0.005 | Watch |   | 1,781 requests, 1,642 of them on 25 August, 09:00 to 12:00 | 11:00 | 0.3252 |   |
|   |   |   |   |   |   |   | 12:00 | 0.3283 |   |
| 2. Bandwidth |   |   |   |   |   |   | 13:00 | 0.3101 |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | 14:00 | 0.2944 |   |
| Total transfer, GB | 617.13 |   |   |   |   | Busiest day 25 August, 91.3 GB | 15:00 | 0.2866 |   |
| Origin transfer, GB | 151.672 | 140 | 200 | Watch |   | 76% of the 200 GB allowance. Busiest day 25 August, 27.3 GB | 16:00 | 0.28 |   |
| Cache hit ratio, by bytes | 0.7542 | 0.8 | 0.7 | Watch |   |   | 17:00 | 0.2822 |   |
| Cache hit ratio, by requests | 0.8274 |   |   |   |   | 8,318,511 requests in all | 18:00 | 0.2945 |   |
| Transfer per session, MB | 7.875 |   |   |   |   |   | 19:00 | 0.3225 |   |
|   |   |   |   |   |   |   | 20:00 | 0.3338 |   |
| Content type | Requests | GB | Share of GB | From cache |   |   | 21:00 | 0.3154 |   |
| WebP | 1942439 | 175.635 | 0.2846 | 0.8932 |   |   | 22:00 | 0.2763 |   |
| JPEG | 1618699 | 141.273 | 0.2289 | 0.8871 |   |   | 23:00 | 0.2045 |   |
| PNG | 296786 | 98.5152 | 0.1596 | 0.2963 |   |   |   |   |   |
| JavaScript | 1780569 | 72.1696 | 0.1169 | 0.93 |   |   |   |   |   |
| Video (MP4) | 16186 | 45.7435 | 0.0741 | 0.86 |   |   | Day | Cache, GB | Origin, GB |
| Web font | 485609 | 26.9265 | 0.0436 | 0.96 |   |   | 1 | 9.491 | 1.5426 |
| HTML | 1020849 | 26.8517 | 0.0435 | 0.0321 |   |   | 2 | 10.5836 | 1.8647 |
| CSS | 728414 | 18.5593 | 0.0301 | 0.94 |   |   | 3 | 10.0891 | 1.739 |
| Other | 105221 | 6.7133 | 0.0109 | 0.5 |   |   | 4 | 9.9438 | 1.8912 |
| JSON / API | 323739 | 4.7421 | 0.0077 | 0.02 |   |   | 5 | 10.021 | 1.7852 |
|   |   |   |   |   |   |   | 6 | 9.4341 | 1.5935 |
| 3. Database |   |   |   |   |   |   | 7 | 10.1091 | 1.6548 |
| Measure | Value | Watch from | Limit | Status |   | Detail | 8 | 8.6908 | 1.4674 |
| Queries per second, average | 55.7824 |   |   |   |   | 149,407,656 queries | 9 | 11.8101 | 2.1313 |
| Buffer pool hit rate | 0.9987 | 0.995 | 0.98 | OK |   |   | 10 | 10.8217 | 1.7462 |
| Peak database connections | 57 | 100 | 151 | OK |   | 25 August, 09:00 to 12:00 | 11 | 11.2786 | 1.8735 |
| Temporary tables written to disk | 0.117 | 0.15 | 0.25 | OK |   |   | 12 | 10.1804 | 1.8261 |
| Database size at month end, GB | 2.5634 |   |   |   |   |   | 13 | 9.3179 | 1.6497 |
| Slow queries, backup excluded | 406 | 300 | 600 | Watch |   | Queries of 2 seconds or longer | 14 | 9.4361 | 1.5227 |
|   |   |   |   |   |   |   | 15 | 9.2409 | 3.5462 |
| Slow queries, by place on the site | Count | Total s | Average s | Longest s | Avg rows examined | Statement pattern | 16 | 9.6329 | 3.6307 |
| Plant finder, filter results | 163 | 730.071 | 4.479 | 14.6907 | 410029 | SELECT SQL\_CALC\_FOUND\_ROWS wp\_posts.ID FROM wp\_posts INNER JOIN wp\_postmeta AS mt1 ... INNER JOIN wp\_postmeta AS mt2 ... WHERE mt1.meta\_key = ? AND mt1.meta\_value = ? AND mt2.meta\_key = ? AND CAST(mt2.meta\_value AS SIGNED) &lt;= ? ... LIMIT ?, ? | 17 | 11.9958 | 3.6328 |
| Admin, order search | 61 | 321.653 | 5.273 | 10.1383 | 269689 | SELECT DISTINCT o.id FROM wp\_wc\_orders o LEFT JOIN wp\_wc\_order\_addresses a ... WHERE a.email LIKE ? OR a.last\_name LIKE ? ORDER BY o.id DESC LIMIT ? | 18 | 10.5606 | 1.7589 |
| Cart, ship-week picker | 94 | 320.708 | 3.4118 | 6.199 | 188114 | SELECT w.week\_start, w.slots\_left FROM wp\_usn\_ship\_weeks w WHERE w.zone = ? AND DATE(w.week\_start) &gt;= ? ORDER BY w.week\_start | 19 | 10.6658 | 1.75 |
| Admin, sales report | 18 | 118.875 | 6.6042 | 12.0408 | 540873 | SELECT SUM(total\_sales), COUNT(order\_id) ... FROM wp\_wc\_order\_stats WHERE date\_created &gt;= ? AND date\_created &lt;= ? GROUP BY time\_interval | 20 | 15.1159 | 6.2213 |
| Product page, related plants | 37 | 108.168 | 2.9235 | 7.1697 | 60912.3 | SELECT p.ID FROM wp\_posts p INNER JOIN wp\_term\_relationships tr ... WHERE tr.term\_taxonomy\_id IN (?) ORDER BY RAND() LIMIT ? | 21 | 12.9606 | 5.0728 |
| Every page, settings load | 22 | 52.7089 | 2.3959 | 3.4651 | 3180.59 | SELECT option\_name, option\_value FROM wp\_options WHERE autoload IN (?) | 22 | 12.4623 | 4.9877 |
| Stock sync from the warehouse | 11 | 29.6599 | 2.6964 | 3.5176 | 1 | UPDATE wp\_wc\_product\_meta\_lookup SET stock\_quantity = ?, stock\_status = ? WHERE product\_id = ? | 23 | 14.2836 | 5.8922 |
| Nightly database backup (not counted) | 31 | 596.064 | 19.2279 | 21.2182 | 1,511,500.00 | SELECT /\*!40001 SQL\_NO\_CACHE \*/ \* FROM \`wp\_postmeta\` | 24 | 22.1996 | 9.5715 |
|   |   |   |   |   |   |   | 25 | 63.9925 | 27.2603 |
| 4. Browsers and devices |   |   |   |   |   |   | 26 | 37.2859 | 15.7777 |
| Device | Sessions | Share | July share | Purchases | Purchase rate |   | 27 | 23.0055 | 9.565 |
| Phone | 44028 | 0.5618 | 0.5318 | 852 | 0.0194 |   | 28 | 17.594 | 7.2112 |
| Desktop | 31403 | 0.4007 | 0.4313 | 1604 | 0.0511 |   | 29 | 14.4825 | 5.8732 |

… (39 more rows in the original file)

(2 charts on this sheet)

**Sheet: 2026-07**

| Site technical record, July 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| unaweepseed.com. Mountain time. Closed 4 August 2026 by ET. |   |   |   |   |   |   |   |   |   |
| 1. Server load |   |   |   |   |   |   |   |   |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | Hour | Avg CPU |   |
| Hours recorded | 744 |   |   |   |   | of 744 in the month | 00:00 | 0.1063 |   |
| Average CPU | 0.2028 |   |   |   |   |   | 01:00 | 0.1861 |   |
| 95th percentile hourly CPU | 0.287 |   |   |   |   |   | 02:00 | 0.0927 |   |
| Peak hourly CPU | 0.325 | 0.75 | 0.9 | OK |   | 13 July, 10:00 | 03:00 | 0.0884 |   |
| Hours with CPU at or above 70% | 0 | 8 | 24 | OK |   |   | 04:00 | 0.0934 |   |
| Peak 5-minute load average | 1.56 | 4 | 8 | OK |   | 20 July, 20:00, on 4 vCPU | 05:00 | 0.1126 |   |
| Average memory used | 0.5649 |   |   |   |   |   | 06:00 | 0.1559 |   |
| Peak memory used | 0.6049 | 0.8 | 0.9 | OK |   | 13 July, 10:00 | 07:00 | 0.2005 |   |
| Peak PHP workers busy | 10 | 32 | 40 | OK |   | 7 July, 11:00, of 40 | 08:00 | 0.2377 |   |
| Disk used at month end, GB | 96.6 | 128 | 160 | OK |   | of 160 GB | 09:00 | 0.2664 |   |
| Requests reaching the server | 889209 |   |   |   |   |   | 10:00 | 0.2691 |   |
| Requests answered with a 5xx error | 0.0001 | 0.001 | 0.005 | OK |   | 101 requests | 11:00 | 0.2652 |   |
|   |   |   |   |   |   |   | 12:00 | 0.2594 |   |
| 2. Bandwidth |   |   |   |   |   |   | 13:00 | 0.2489 |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | 14:00 | 0.2408 |   |
| Total transfer, GB | 339.621 |   |   |   |   | Busiest day 13 July, 13.6 GB | 15:00 | 0.2323 |   |
| Origin transfer, GB | 48.6465 | 140 | 200 | OK |   | 24% of the 200 GB allowance. Busiest day 13 July, 2.0 GB | 16:00 | 0.2239 |   |
| Cache hit ratio, by bytes | 0.8568 | 0.8 | 0.7 | OK |   |   | 17:00 | 0.2277 |   |
| Cache hit ratio, by requests | 0.8372 |   |   |   |   | 5,474,409 requests in all | 18:00 | 0.2414 |   |
| Transfer per session, MB | 6.514 |   |   |   |   |   | 19:00 | 0.2549 |   |
|   |   |   |   |   |   |   | 20:00 | 0.2732 |   |
| Content type | Requests | GB | Share of GB | From cache |   |   | 21:00 | 0.2541 |   |
| WebP | 1313858 | 117.808 | 0.3469 | 0.9027 |   |   | 22:00 | 0.1955 |   |
| JPEG | 1094881 | 87.6841 | 0.2582 | 0.8925 |   |   | 23:00 | 0.1418 |   |
| JavaScript | 1204369 | 47.2795 | 0.1392 | 0.93 |   |   |   |   |   |
| Video (MP4) | 10948 | 29.8265 | 0.0878 | 0.86 |   |   |   |   |   |
| Web font | 328464 | 17.3188 | 0.051 | 0.96 |   |   | Day | Cache, GB | Origin, GB |
| HTML | 574812 | 13.777 | 0.0406 | 0.04 |   |   | 1 | 9.6505 | 1.5169 |
| CSS | 492696 | 11.4172 | 0.0336 | 0.94 |   |   | 2 | 8.2453 | 1.2872 |
| PNG | 164232 | 7.0642 | 0.0208 | 0.93 |   |   | 3 | 9.2378 | 1.4815 |
| Other | 71173 | 4.426 | 0.013 | 0.5 |   |   | 4 | 7.9511 | 1.4527 |
| JSON / API | 218976 | 3.0193 | 0.0089 | 0.02 |   |   | 5 | 9.2027 | 1.4253 |
|   |   |   |   |   |   |   | 6 | 10.4328 | 1.7767 |
| 3. Database |   |   |   |   |   |   | 7 | 10.3622 | 1.7451 |
| Measure | Value | Watch from | Limit | Status |   | Detail | 8 | 9.6124 | 1.6239 |
| Queries per second, average | 34.3094 |   |   |   |   | 91,894,199 queries | 9 | 8.5463 | 1.4688 |
| Buffer pool hit rate | 0.9994 | 0.995 | 0.98 | OK |   |   | 10 | 8.5867 | 1.5253 |
| Peak database connections | 19 | 100 | 151 | OK |   | 1 July, 20:00 | 11 | 8.2177 | 1.5065 |
| Temporary tables written to disk | 0.066 | 0.15 | 0.25 | OK |   |   | 12 | 8.912 | 1.5547 |
| Database size at month end, GB | 2.41 |   |   |   |   |   | 13 | 11.5534 | 2.0256 |
| Slow queries, backup excluded | 127 | 300 | 600 | OK |   | Queries of 2 seconds or longer | 14 | 10.4617 | 1.8438 |
|   |   |   |   |   |   |   | 15 | 9.8304 | 1.633 |
| Slow queries, by place on the site | Count | Total s | Average s | Longest s | Avg rows examined | Statement pattern | 16 | 9.5427 | 1.4782 |
| Plant finder, filter results | 58 | 258.266 | 4.4529 | 16.3098 | 409034 | SELECT SQL\_CALC\_FOUND\_ROWS wp\_posts.ID FROM wp\_posts INNER JOIN wp\_postmeta AS mt1 ... INNER JOIN wp\_postmeta AS mt2 ... WHERE mt1.meta\_key = ? AND mt1.meta\_value = ? AND mt2.meta\_key = ? AND CAST(mt2.meta\_value AS SIGNED) &lt;= ? ... LIMIT ?, ? | 17 | 8.5402 | 1.2803 |
| Admin, order search | 27 | 132.464 | 4.9061 | 10.5485 | 265958 | SELECT DISTINCT o.id FROM wp\_wc\_orders o LEFT JOIN wp\_wc\_order\_addresses a ... WHERE a.email LIKE ? OR a.last\_name LIKE ? ORDER BY o.id DESC LIMIT ? | 18 | 8.6138 | 1.5081 |
| Admin, sales report | 17 | 130.333 | 7.6666 | 11.974 | 541564 | SELECT SUM(total\_sales), COUNT(order\_id) ... FROM wp\_wc\_order\_stats WHERE date\_created &gt;= ? AND date\_created &lt;= ? GROUP BY time\_interval | 19 | 9.7398 | 1.629 |
| Product page, related plants | 14 | 42.7403 | 3.0529 | 4.4621 | 61165.2 | SELECT p.ID FROM wp\_posts p INNER JOIN wp\_term\_relationships tr ... WHERE tr.term\_taxonomy\_id IN (?) ORDER BY RAND() LIMIT ? | 20 | 11.5842 | 1.878 |
| Every page, settings load | 6 | 14.0544 | 2.3424 | 2.921 | 3167 | SELECT option\_name, option\_value FROM wp\_options WHERE autoload IN (?) | 21 | 8.9014 | 1.4251 |
| Stock sync from the warehouse | 5 | 12.6452 | 2.529 | 3.3744 | 1 | UPDATE wp\_wc\_product\_meta\_lookup SET stock\_quantity = ?, stock\_status = ? WHERE product\_id = ? | 22 | 9.921 | 1.7166 |
| Nightly database backup (not counted) | 31 | 603.703 | 19.4743 | 22.2615 | 1490500 | SELECT /\*!40001 SQL\_NO\_CACHE \*/ \* FROM \`wp\_postmeta\` | 23 | 9.2268 | 1.6171 |
|   |   |   |   |   |   |   | 24 | 7.6212 | 1.2972 |
| 4. Browsers and devices |   |   |   |   |   |   | 25 | 8.009 | 1.2785 |
| Device | Sessions | Share | June share | Purchases | Purchase rate |   | 26 | 9.9291 | 1.6094 |
| Phone | 27728 | 0.5318 | 0.5235 | 258 | 0.0093 |   | 27 | 9.9037 | 1.694 |
| Desktop | 22485 | 0.4313 | 0.4403 | 605 | 0.0269 |   | 28 | 10.3573 | 1.7596 |
| Tablet | 1924 | 0.0369 | 0.0363 | 40 | 0.0208 |   | 29 | 9.8494 | 1.5247 |

… (38 more rows in the original file)

(2 charts on this sheet)

**Sheet: 2026-06**

| Site technical record, June 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| unaweepseed.com. Mountain time. Closed 2 July 2026 by ET. |   |   |   |   |   |   |   |   |   |
| 1. Server load |   |   |   |   |   |   |   |   |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | Hour | Avg CPU |   |
| Hours recorded | 719 |   |   |   |   | of 720 in the month. One lost to network work at the host on 18 June | 00:00 | 0.1146 |   |
| Average CPU | 0.2302 |   |   |   |   |   | 01:00 | 0.1896 |   |
| 95th percentile hourly CPU | 0.3351 |   |   |   |   |   | 02:00 | 0.0935 |   |
| Peak hourly CPU | 0.384 | 0.75 | 0.9 | OK |   | 8 June, 10:00 | 03:00 | 0.0928 |   |
| Hours with CPU at or above 70% | 0 | 8 | 24 | OK |   |   | 04:00 | 0.0964 |   |
| Peak 5-minute load average | 1.85 | 4 | 8 | OK |   | 2 June, 12:00, on 4 vCPU | 05:00 | 0.1227 |   |
| Average memory used | 0.5736 |   |   |   |   |   | 06:00 | 0.1756 |   |
| Peak memory used | 0.6239 | 0.8 | 0.9 | OK |   | 8 June, 10:00 | 07:00 | 0.2294 |   |
| Peak PHP workers busy | 12 | 32 | 40 | OK |   | 8 June, 10:00, of 40 | 08:00 | 0.2753 |   |
| Disk used at month end, GB | 94.1 | 128 | 160 | OK |   | of 160 GB | 09:00 | 0.3035 |   |
| Requests reaching the server | 1042904 |   |   |   |   |   | 10:00 | 0.3175 |   |
| Requests answered with a 5xx error | 0.0001 | 0.001 | 0.005 | OK |   | 128 requests | 11:00 | 0.2992 |   |
|   |   |   |   |   |   |   | 12:00 | 0.3017 |   |
| 2. Bandwidth |   |   |   |   |   |   | 13:00 | 0.2839 |   |
| Measure | Value | Watch from | Limit | Status |   | Detail | 14:00 | 0.2791 |   |
| Total transfer, GB | 411.957 |   |   |   |   | Busiest day 8 June, 17.4 GB | 15:00 | 0.2659 |   |
| Origin transfer, GB | 59.3299 | 140 | 200 | OK |   | 30% of the 200 GB allowance. Busiest day 8 June, 2.4 GB | 16:00 | 0.2589 |   |
| Cache hit ratio, by bytes | 0.856 | 0.8 | 0.7 | OK |   |   | 17:00 | 0.2581 |   |
| Cache hit ratio, by requests | 0.8427 |   |   |   |   | 6,644,614 requests in all | 18:00 | 0.2737 |   |
| Transfer per session, MB | 6.4892 |   |   |   |   |   | 19:00 | 0.3018 |   |
|   |   |   |   |   |   |   | 20:00 | 0.3139 |   |
| Content type | Requests | GB | Share of GB | From cache |   |   | 21:00 | 0.2898 |   |
| WebP | 1594707 | 138.863 | 0.3371 | 0.9001 |   |   | 22:00 | 0.2262 |   |
| JPEG | 1328922 | 108.177 | 0.2626 | 0.8923 |   |   | 23:00 | 0.1566 |   |
| JavaScript | 1461815 | 59.2634 | 0.1439 | 0.93 |   |   |   |   |   |
| Video (MP4) | 13289 | 36.391 | 0.0883 | 0.86 |   |   |   |   |   |
| Web font | 398676 | 20.853 | 0.0506 | 0.96 |   |   | Day | Cache, GB | Origin, GB |
| HTML | 697684 | 16.6017 | 0.0403 | 0.04 |   |   | 1 | 14.1825 | 2.318 |
| CSS | 598015 | 13.9197 | 0.0338 | 0.94 |   |   | 2 | 14.3125 | 2.2616 |
| PNG | 199338 | 8.6659 | 0.021 | 0.93 |   |   | 3 | 13.3218 | 2.2518 |
| Other | 86384 | 5.5902 | 0.0136 | 0.5 |   |   | 4 | 12.6028 | 2.2189 |
| JSON / API | 265784 | 3.6321 | 0.0088 | 0.02 |   |   | 5 | 11.588 | 1.9399 |
|   |   |   |   |   |   |   | 6 | 11.0634 | 1.7791 |
| 3. Database |   |   |   |   |   |   | 7 | 12.6352 | 2.0403 |
| Measure | Value | Watch from | Limit | Status |   | Detail | 8 | 15.034 | 2.3583 |
| Queries per second, average | 40.3861 |   |   |   |   | 104,680,742 queries | 9 | 12.6297 | 1.989 |
| Buffer pool hit rate | 0.9993 | 0.995 | 0.98 | OK |   |   | 10 | 12.1827 | 2.1762 |
| Peak database connections | 21 | 100 | 151 | OK |   | 1 June, 10:00 | 11 | 12.1834 | 1.9846 |
| Temporary tables written to disk | 0.068 | 0.15 | 0.25 | OK |   |   | 12 | 10.3272 | 1.6955 |
| Database size at month end, GB | 2.36 |   |   |   |   |   | 13 | 9.585 | 1.7325 |
| Slow queries, backup excluded | 155 | 300 | 600 | OK |   | Queries of 2 seconds or longer | 14 | 10.4178 | 2.0104 |
|   |   |   |   |   |   |   | 15 | 13.6032 | 2.3389 |
| Slow queries, by place on the site | Count | Total s | Average s | Longest s | Avg rows examined | Statement pattern | 16 | 12.9761 | 2.0275 |
| Plant finder, filter results | 71 | 271.151 | 3.819 | 8.5038 | 411092 | SELECT SQL\_CALC\_FOUND\_ROWS wp\_posts.ID FROM wp\_posts INNER JOIN wp\_postmeta AS mt1 ... INNER JOIN wp\_postmeta AS mt2 ... WHERE mt1.meta\_key = ? AND mt1.meta\_value = ? AND mt2.meta\_key = ? AND CAST(mt2.meta\_value AS SIGNED) &lt;= ? ... LIMIT ?, ? | 17 | 12.4531 | 1.9839 |
| Admin, order search | 33 | 153.659 | 4.6563 | 9.7852 | 269066 | SELECT DISTINCT o.id FROM wp\_wc\_orders o LEFT JOIN wp\_wc\_order\_addresses a ... WHERE a.email LIKE ? OR a.last\_name LIKE ? ORDER BY o.id DESC LIMIT ? | 18 | 9.7834 | 1.5745 |
| Admin, sales report | 16 | 99.8621 | 6.2414 | 11.6452 | 535104 | SELECT SUM(total\_sales), COUNT(order\_id) ... FROM wp\_wc\_order\_stats WHERE date\_created &gt;= ? AND date\_created &lt;= ? GROUP BY time\_interval | 19 | 9.9859 | 1.7445 |
| Product page, related plants | 20 | 55.6589 | 2.7829 | 5.1489 | 60551.2 | SELECT p.ID FROM wp\_posts p INNER JOIN wp\_term\_relationships tr ... WHERE tr.term\_taxonomy\_id IN (?) ORDER BY RAND() LIMIT ? | 20 | 10.6099 | 1.7492 |
| Stock sync from the warehouse | 7 | 18.5364 | 2.6481 | 2.8508 | 1 | UPDATE wp\_wc\_product\_meta\_lookup SET stock\_quantity = ?, stock\_status = ? WHERE product\_id = ? | 21 | 11.2244 | 1.8896 |
| Every page, settings load | 8 | 16.727 | 2.0909 | 2.3535 | 3146.25 | SELECT option\_name, option\_value FROM wp\_options WHERE autoload IN (?) | 22 | 11.7048 | 1.8794 |
| Nightly database backup (not counted) | 30 | 574.931 | 19.1644 | 21.6631 | 1469150 | SELECT /\*!40001 SQL\_NO\_CACHE \*/ \* FROM \`wp\_postmeta\` | 23 | 11.3615 | 2.1162 |
|   |   |   |   |   |   |   | 24 | 12.0375 | 2.0115 |
| 4. Browsers and devices |   |   |   |   |   |   | 25 | 11.0934 | 2.0313 |
| Device | Sessions | Share | May share | Purchases | Purchase rate |   | 26 | 9.354 | 1.458 |
| Phone | 33231 | 0.5235 | 0.5158 | 330 | 0.0099 |   | 27 | 9.0277 | 1.6825 |
| Desktop | 27951 | 0.4403 | 0.4484 | 751 | 0.0269 |   | 28 | 11.0553 | 2.0071 |
| Tablet | 2302 | 0.0363 | 0.0358 | 54 | 0.0235 |   | 29 | 12.2961 | 2.0675 |

… (36 more rows in the original file)

(2 charts on this sheet)

**Sheet: Support matrix**

| Browser and device support matrix |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Revision 8. In force from 14 September 2026. Based on August 2026. ET |   |   |   |   |   |   |   |   |   |
| Browser | Platform | Engine | Tier | Oldest version | July share | August share | Tested | Test on | Change in this revision |
| Safari | iOS | WebKit | A | 17 | 0.3291 | 0.3353 | Every release | iPhone 12 (oldest), iPhone 16 (current), iPad 9th gen | Oldest version was 16, iPhone 12 replaces iPhone 8 |
| Chrome | Windows | Blink | A | 144 | 0.1917 | 0.1794 | Every release | Dell Latitude 5440 | Oldest version was 141 |
| Chrome | Android | Blink | A | 145 | 0.1571 | 0.1628 | Every release | Pixel 7a, Galaxy A15 | Oldest version was 144 |
| Chrome | macOS | Blink | A | 145 | 0.0692 | 0.0637 | Every release | MacBook Air M2 | Oldest version was 143 |
| Safari | macOS | WebKit | A | 16 | 0.0682 | 0.0628 | Every release | MacBook Air M2 (current), iMac 2017 (oldest) |   |
| Edge | Windows | Blink | A | 146 | 0.0504 | 0.0471 | Every release | Dell Latitude 5440 | Oldest version was 145 |
| Safari (in-app) | iOS | WebKit | A | As Safari iOS | 0.0287 | 0.0402 | Every release | iPhone 16, link opened from Facebook and Instagram |   |
| Android Webview | Android | Blink | A | 146 | 0.0159 | 0.0241 | Every release | Galaxy A15, link opened from Facebook and Instagram | Up from Tier B, version was 145, Instagram added |
| Firefox | Windows | Gecko | A | 136 | 0.0221 | 0.0175 | Every release | Dell Latitude 5440 | First month under the Tier A line |
| Samsung Internet | Android | Blink | B | 25 | 0.0181 | 0.0165 | October 2026 | Galaxy A15 | Down from Tier A after two months under 2.0% |
| Chrome | iOS | WebKit | B | 138 | 0.0138 | 0.0147 | October 2026 | iPhone 16 |   |
| Chrome | ChromeOS | Blink | B | 126 | 0.0079 | 0.011 | October 2026 | Acer Chromebook 314 |   |
| Firefox | macOS | Gecko | B | 136 | 0.0068 | 0.0062 | October 2026 | MacBook Air M2 |   |
| Opera | Windows | Blink | C |   | 0.0044 | 0.0038 | Not tested |   | Down from Tier B after two months under 0.5% |
| Chrome | Linux | Blink | C |   | 0.004 | 0.0036 | Not tested |   |   |
| Edge | macOS | Blink | C |   | 0.0031 | 0.0027 | Not tested |   |   |
| Firefox | Linux | Gecko | C |   | 0.0027 | 0.0023 | Not tested |   |   |
| Firefox | Android | Gecko | C |   | 0.0023 | 0.0021 | Not tested |   |   |
| Amazon Silk | Android | Blink | C |   | 0.0018 | 0.0016 | Not tested |   |   |
| Tier A: full design and function, tested at every release. Tier B: everything works, small visual differences accepted, checked each quarter (January, April, July, October). Tier C and anything not listed: content readable and orders can be placed, not tested. |   |   |   |   |   |   |   |   |   |
| Screen widths for design files |   |   |   |   |   |   |   |   |   |
| Width, CSS px |   |   |   | Reference screen | July share | August share | Change in this revision |   |   |
| Under 360 |   |   |   | None | 0.0016 | 0.0017 |   |   |   |
| 360 to 389 |   |   |   | 360 x 800 | 0.1173 | 0.1241 |   |   |   |
| 390 to 429 |   |   |   | 393 x 852 | 0.3409 | 0.3598 | Was 390 x 844 |   |   |
| 430 to 767 |   |   |   | 430 x 932 | 0.0698 | 0.0741 |   |   |   |
| 768 to 1023 |   |   |   | 820 x 1180 | 0.0329 | 0.0331 |   |   |   |
| 1024 to 1439 |   |   |   | 1366 x 768 | 0.0635 | 0.0604 |   |   |   |
| 1440 and wider |   |   |   | 1920 x 1080 | 0.37 | 0.3429 |   |   |   |

**Sheet: Limits**

| Limits |   |   |   |
|---|---|---|---|
| Agreed January 2026, revised 2 February with the larger server. JE, HG. |   |   |   |
| Measure | Watch from | Limit | Direction |
| Peak hourly CPU | 0.75 | 0.9 | Higher is worse |
| Hours with CPU at or above 70% | 8 | 24 | Higher is worse |
| Peak 5-minute load average | 4 | 8 | Higher is worse |
| Peak memory used | 0.8 | 0.9 | Higher is worse |
| Peak PHP workers busy | 32 | 40 | Higher is worse |
| Disk used at month end, GB | 128 | 160 | Higher is worse |
| Requests answered with a 5xx error | 0.001 | 0.005 | Higher is worse |
| Origin transfer, GB | 140 | 200 | Higher is worse |
| Cache hit ratio, by bytes | 0.8 | 0.7 | Lower is worse |
| Buffer pool hit rate | 0.995 | 0.98 | Lower is worse |
| Peak database connections | 100 | 151 | Higher is worse |
| Temporary tables written to disk | 0.15 | 0.25 | Higher is worse |
| Slow queries, backup excluded | 300 | 600 | Higher is worse |

**Sheet: Change log**

| Change log, 2026 |   |   |
|---|---|---|
| Anything that could move a figure. Times are Mountain. |   |   |
| Date | By | What changed |
| 2026-01-12 | JE | Site moved to Rimrock Managed Hosting, WordPress and WooCommerce on 2 vCPU, 8 GB. |
| 2026-01-13 | JE | Database slow query threshold set to 2 seconds. |
| 2026-02-02 | JE | Server moved up a size to 4 vCPU, 16 GB, 160 GB disk, 40 PHP workers. Allowance 200 GB origin transfer a month. |
| 2026-02-17 | ET | Product photos converted to WebP, JPEG kept as fallback. |
| 2026-03-09 | ET | Plant finder filters released. |
| 2026-04-07 | OM | Spring orders opened, mailing to 29,800 at 09:00. |
| 2026-04-09 | JE | Page cache lifetime raised from 10 minutes to 1 hour. |
| 2026-05-19 | JE | WordPress and WooCommerce updates. |
| 2026-06-18 | Host | Network work 03:00 to 04:00, one hour of metrics lost. |
| 2026-06-30 | JE | PHP 8.2 to 8.3. |
| 2026-07-14 | ET | Cart page layout revised for phones. |
| 2026-07-22 | OM | First Facebook post with product links instead of home page links. |
| 2026-08-11 | JE | Ship-week picker added to the cart at 10:00. |
| 2026-08-12 | Host | Security patching 02:00 to 05:00. Site stayed up, monitoring agent off, three hours of metrics lost. |
| 2026-08-17 | JE | Crawler working through plant finder filter addresses overnight since the 15th, about 7,600 requests an hour. Rate limit set at the CDN at 06:00. |
| 2026-08-20 | ET / OM | Fall catalog page live at 10:00. 22 plates in PNG as supplied by the printer, 900 MB with originals. |
| 2026-08-24 | OM | Facebook and Instagram ads for fall orders started, run to 12 September. |
| 2026-08-25 | OM | Fall orders opened 09:00. Mailing to 31,200 at 09:30. |
| 2026-08-25 | JE | Error pages seen at checkout 09:00 to 12:00, all PHP workers in use. |
| 2026-08-27 | JE | Ship-week query rewritten and index added on zone and week\_start, 07:00. No slow entries since. |
| ET Emma Tanaka, JE Juan Espinoza, OM Opal McDonald, Host Rimrock Managed Hosting |   |   |

## support\_matrix\_revision\_8.pdf

[Open the file](output/support_matrix_revision_8.pdf) · PDF, 62 KB

```
Browser and device support matrix
Revision 8. In force from 14 September 2026. Based on August 2026. ET
Browser
Platform
Engine
Tier
Oldest version
July share August share
Tested
Test on
Change in this revision
Safari
iOS
WebKit
A
17
32.91%
33.53%
Every release
iPhone 12 (oldest), iPhone 16 (current), iPad 9th gen
Oldest version was 16, iPhone 12 replaces iPhone 8
Chrome
Windows
Blink
A
144
19.17%
17.94%
Every release
Dell Latitude 5440
Oldest version was 141
Chrome
Android
Blink
A
145
15.71%
16.28%
Every release
Pixel 7a, Galaxy A15
Oldest version was 144
Chrome
macOS
Blink
A
145
6.92%
6.37%
Every release
MacBook Air M2
Oldest version was 143
Safari
macOS
WebKit
A
16
6.82%
6.28%
Every release
MacBook Air M2 (current), iMac 2017 (oldest)
Edge
Windows
Blink
A
146
5.04%
4.71%
Every release
Dell Latitude 5440
Oldest version was 145
Safari (in-app)
iOS
WebKit
A
As Safari iOS
2.87%
4.02%
Every release
iPhone 16, link opened from Facebook and Instagram
Android Webview
Android
Blink
A
146
1.59%
2.41%
Every release
Galaxy A15, link opened from Facebook and Instagram
Up from Tier B, version was 145, Instagram added
Firefox
Windows
Gecko
A
136
2.21%
1.75%
Every release
Dell Latitude 5440
First month under the Tier A line
Samsung Internet
Android
Blink
B
25
1.81%
1.65%
October 2026
Galaxy A15
Down from Tier A after two months under 2.0%
Chrome
iOS
WebKit
B
138
1.38%
1.47%
October 2026
iPhone 16
Chrome
ChromeOS
Blink
B
126
0.79%
1.10%
October 2026
Acer Chromebook 314
Firefox
macOS
Gecko
B
136
0.68%
0.62%
October 2026
MacBook Air M2
Opera
Windows
Blink
C
0.44%
0.38%
Not tested
Down from Tier B after two months under 0.5%
Chrome
Linux
Blink
C
0.40%
0.36%
Not tested
Edge
macOS
Blink
C
0.31%
0.27%
Not tested
Firefox
Linux
Gecko
C
0.27%
0.23%
Not tested
Firefox
Android
Gecko
C
0.23%
0.21%
Not tested
Amazon Silk
Android
Blink
C
0.18%
0.16%
Not tested
Screen widths for design files
Width, CSS px
Reference screen
July share August share
Under 360
None
0.2%
0.2%
360 to 389
360 x 800
11.7%
12.4%
390 to 429
393 x 852
34.1%
36.0%
Was 390 x 844
430 to 767
430 x 932
7.0%
7.4%
768 to 1023
820 x 1180
3.3%
3.3%
1024 to 1439
1366 x 768
6.3%
6.0%
1440 and wider
1920 x 1080
37.0%
34.3%
Tier A: full design and function, tested at every release. Tier B: everything works, small visual differences accepted, checked each quarter (January, April, July, October). Tier C and anything not listed: content readable and orders can be placed, not 
tested.
Change in this 
revision
```
