# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LRH-48213\_Evidence.xlsx

[Open the file](output/LRH-48213_Evidence.xlsx) · Excel workbook, 1.8 MB

**Sheet: Read me**

| Evidence for ticket LRH-48213 |   |   |
|---|---|---|
| MV8-DAL-20417, volume vol-7c41e, bid.bidblackland.com. Goes with our reply of January 23, 2026. All times are UTC unless marked Central. |   |   |
| What it shows | Figure | Where to check |
| Bids that failed at closing with the image backup running (5 sales in January) | 477 | Sales compared, row 10 |
| as a share of bid requests | 0.2671 | Sales compared, row 10 |
| Bids that failed at closing with no backup running (2 sales, including the busiest) | 0 | Sales compared, row 14 |
| Image backups completed since 2025-10-07 | 107 | Backup runs, last rows |
| Outside checks made during those runs | 921 | Backup runs, last rows |
| of those, slow (over 1,000 ms or timed out; normal is about 200 ms) | 898 | Backup runs, last rows |
| Slow checks at any other time since 2025-10-06, out of about 30,500 | 16 | Backup runs, last rows. All 16 are explained there |
| Highest write latency in any interval that was not degraded (ms) | 1.9 | Data - volume 5 min, column G |
| Highest write latency during a backup (ms) | 830.6 | Data - volume 5 min, column G |
| Service credit requested for December and January | 413.4 | Credit claim, foot of sheet |
| Sheets |   | Source |
| Sales compared: seven sale closings side by side, and a chart of four evenings |   | Your edge export, our server log, panel export |
| Backup runs: all 109 scheduled runs against the outside check |   | Panel job report, CheckPost |
| Credit claim: dates, times, minutes and amount |   | Panel job report, panel export, order LR-SO-25-0317-2 |
| Our side: the two faults we found that are ours |   | Panel export, your edge export, our nginx settings |
| Network trace: the bidder test you were asked about |   | Bidder |
| Data - bid requests: 5,031 requests joined on request ID |   | Your edge export of Jan 23, our nginx log and database |
| Data - volume 5 min: 5,179 intervals |   | Panel export, node agent |
| Data - outside checks: 31,404 checks |   | CheckPost account |

**Sheet: Sales compared**

| Same site, same month: sales that closed with and without the image backup running |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is the first 45 minutes of closing. Failed = the edge returned 502 or 504 to the bidder. All figures are formulas on the data sheets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sale closing | Window start (UTC) | Window end (UTC) | Image backup in the window? | Bidders registered | Bid requests | 502 (refused at once) | 504 (gave up at 30 s) | Failed | Failed % | 504s saved after the bidder saw the error | Average ut (s) | Write latency, average (ms) | Write latency, peak (ms) | Busiest 5 min, IOPS | Most of 3,000 IOPS ceiling used |
| Tue Jan 6, 7:00 PM CT | 2026-01-07 01:00 | 2026-01-07 01:45 | Yes, 01:00 to 01:42 | 487 | 356 | 31 | 63 | 94 | 0.264 | 33 | 11.9915 | 515.133 | 830.6 | 161 | 0.0537 |
| Tue Jan 13, 7:00 PM CT | 2026-01-14 01:00 | 2026-01-14 01:45 | Yes, 01:00 to 01:43 | 451 | 323 | 27 | 68 | 95 | 0.2941 | 45 | 12.9795 | 517.356 | 613.3 | 156 | 0.052 |
| Thu Jan 15, 7:00 PM CT | 2026-01-16 01:00 | 2026-01-16 01:45 | Yes, 01:00 to 01:38 | 498 | 376 | 25 | 81 | 106 | 0.2819 | 49 | 12.6829 | 470.656 | 732.7 | 189 | 0.063 |
| Tue Jan 20, 7:00 PM CT | 2026-01-21 01:00 | 2026-01-21 01:45 | Yes, 01:00 to 01:43 | 522 | 383 | 30 | 70 | 100 | 0.2611 | 42 | 12.4413 | 586.544 | 791.5 | 161 | 0.0537 |
| Thu Jan 22, 7:00 PM CT | 2026-01-23 01:00 | 2026-01-23 01:45 | Yes, 01:00 to 01:44 | 476 | 348 | 24 | 58 | 82 | 0.2356 | 32 | 12.142 | 529.656 | 684.4 | 171 | 0.057 |
| Backup running, 5 sales |   |   |   |   | 1786 | 137 | 340 | 477 | 0.2671 | 201 |   |   |   |   |   |
| Thu Jan 8, 7:00 PM CT | 2026-01-09 01:00 | 2026-01-09 01:45 | No, run skipped (pbs-dal-02 locked) | 655 | 562 | 0 | 0 | 0 | 0 | 0 | 0.1349 | 1.4667 | 1.9 | 569 | 0.1897 |
| Sat Jan 10, 1:00 PM CT | 2026-01-10 19:00 | 2026-01-10 19:45 | No, afternoon sale | 702 | 612 | 0 | 0 | 0 | 0 | 0 | 0.1332 | 1.3444 | 1.8 | 580 | 0.1933 |
| No backup running, 2 sales |   |   |   |   | 1174 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| What the write latency does on four evenings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The delay starts and stops with the backup job, with or without a sale. On Jan 17 the job queued and started at 02:31; the delay moved with it. On Jan 8 the job was skipped; there was no delay during a 655-bidder sale. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart data: write latency (ms), from the 5-minute data sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time (UTC) | Jan 20, sale, backup 01:00 | Jan 21, no sale, backup 01:00 | Jan 17, no sale, backup late 02:31 | Jan 8, sale, backup skipped |   |   |   |   |   |   |   |   |   |   |   |
| 00:00 | 1.6 | 1.1 | 1.7 | 0.8 |   |   |   |   |   |   |   |   |   |   |   |
| 00:05 | 1 | 1.7 | 1.8 | 1.5 |   |   |   |   |   |   |   |   |   |   |   |
| 00:10 | 1.8 | 1.7 | 1.4 | 1.6 |   |   |   |   |   |   |   |   |   |   |   |
| 00:15 | 1.4 | 1.4 | 1.8 | 1.7 |   |   |   |   |   |   |   |   |   |   |   |
| 00:20 | 1.1 | 1.7 | 1.4 | 1.1 |   |   |   |   |   |   |   |   |   |   |   |
| 00:25 | 0.9 | 1.5 | 1.8 | 1.1 |   |   |   |   |   |   |   |   |   |   |   |
| 00:30 | 1 | 1.1 | 0.8 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| 00:35 | 1 | 1.9 | 1.4 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| 00:40 | 1.6 | 1.7 | 1.8 | 1.1 |   |   |   |   |   |   |   |   |   |   |   |
| 00:45 | 1.6 | 1.2 | 1.5 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 00:50 | 1.3 | 1.8 | 0.9 | 1.5 |   |   |   |   |   |   |   |   |   |   |   |
| 00:55 | 1.3 | 1.8 | 0.8 | 1.4 |   |   |   |   |   |   |   |   |   |   |   |
| 01:00 | 385.8 | 169.2 | 1.4 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 01:05 | 791.5 | 270.3 | 1.8 | 1.6 |   |   |   |   |   |   |   |   |   |   |   |
| 01:10 | 706.7 | 306.1 | 1.7 | 1.9 |   |   |   |   |   |   |   |   |   |   |   |
| 01:15 | 616.9 | 285.9 | 1.3 | 1.7 |   |   |   |   |   |   |   |   |   |   |   |
| 01:20 | 641.1 | 218.1 | 1.3 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| 01:25 | 607.6 | 331.9 | 1 | 1.8 |   |   |   |   |   |   |   |   |   |   |   |
| 01:30 | 396.9 | 283.1 | 1.4 | 1.4 |   |   |   |   |   |   |   |   |   |   |   |
| 01:35 | 664.4 | 238.1 | 1.8 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 01:40 | 468 | 279.7 | 1.9 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 01:45 | 1 | 55.2 | 1.5 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 01:50 | 1.4 | 1.3 | 1.6 | 0.8 |   |   |   |   |   |   |   |   |   |   |   |
| 01:55 | 1.5 | 1.1 | 1 | 0.8 |   |   |   |   |   |   |   |   |   |   |   |
| 02:00 | 0.8 | 1.5 | 1.5 | 1.4 |   |   |   |   |   |   |   |   |   |   |   |
| 02:05 | 1.2 | 1.7 | 1.5 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| 02:10 | 1.1 | 1.3 | 1.6 | 1.8 |   |   |   |   |   |   |   |   |   |   |   |
| 02:15 | 1.1 | 0.9 | 1.1 | 1.6 |   |   |   |   |   |   |   |   |   |   |   |
| 02:20 | 1.5 | 1 | 1.7 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 02:25 | 1.6 | 0.8 | 0.9 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| 02:30 | 1.4 | 1.7 | 227.9 | 1.5 |   |   |   |   |   |   |   |   |   |   |   |
| 02:35 | 1.1 | 1 | 340.7 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| 02:40 | 1.3 | 1 | 201.6 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 02:45 | 1.5 | 1.3 | 193.7 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 02:50 | 1.2 | 0.9 | 311.5 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 02:55 | 1 | 1.9 | 356.2 | 1.8 |   |   |   |   |   |   |   |   |   |   |   |
| 03:00 | 1.1 | 1.5 | 265.4 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 03:05 | 1.6 | 1.2 | 287.5 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |
| 03:10 | 1.6 | 1.8 | 245 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |
| 03:15 | 1.3 | 0.8 | 1.6 | 1.2 |   |   |   |   |   |   |   |   |   |   |   |
| 03:20 | 1.6 | 1.4 | 1 | 1.4 |   |   |   |   |   |   |   |   |   |   |   |
| 03:25 | 1.2 | 1.1 | 1.5 | 1.4 |   |   |   |   |   |   |   |   |   |   |   |
| 03:30 | 1.7 | 1.5 | 1.4 | 0.9 |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Backup runs**

| Every image backup since 2025-10-07, set against the outside check and the volume statistics |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The start time has been 01:00 UTC throughout. The clocks went back on 2025-11-02, so 01:00 UTC moved from 8:00 PM Central, after our last lot closes at 7:40, to 7:00 PM Central, when lots start to close. Columns M to O start on 2026-01-06 because the panel keeps 18 days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Scheduled (UTC) | Started (UTC) | Finished (UTC) | Minutes | Result | Note | Scheduled, Central time | Sale closing 7:00 to 7:40 PM CT that evening? | Outside checks during the run | Of those, slow | Average check time (ms) | Degraded 5-min intervals | Peak write latency (ms) | Most IOPS used by the server |
| 661423 | 2025-10-07 01:00 | 2025-10-07 01:00 | 2025-10-07 01:44 | 44.0833 | OK |   | Mon Oct 6, 8:00 PM |   | 9 | 9 | 2331.78 |   |   |   |
| 661642 | 2025-10-08 01:00 | 2025-10-08 01:00 | 2025-10-08 01:43 | 43.1667 | OK |   | Tue Oct 7, 8:00 PM | Sale 413 | 9 | 9 | 2549.89 |   |   |   |
| 661855 | 2025-10-09 01:00 | 2025-10-09 01:00 | 2025-10-09 01:46 | 46.3167 | OK |   | Wed Oct 8, 8:00 PM |   | 9 | 9 | 2639.44 |   |   |   |
| 662082 | 2025-10-10 01:00 | 2025-10-10 01:00 | 2025-10-10 01:41 | 40.9833 | OK |   | Thu Oct 9, 8:00 PM | Sale 414 | 8 | 7 | 2827.12 |   |   |   |
| 662263 | 2025-10-11 01:00 | 2025-10-11 01:00 | 2025-10-11 01:46 | 46.1667 | OK |   | Fri Oct 10, 8:00 PM |   | 9 | 9 | 2813 |   |   |   |
| 662487 | 2025-10-12 01:00 | 2025-10-12 01:00 | 2025-10-12 01:41 | 41.4333 | OK |   | Sat Oct 11, 8:00 PM |   | 8 | 8 | 2395.38 |   |   |   |
| 662705 | 2025-10-13 01:00 | 2025-10-13 01:00 | 2025-10-13 01:45 | 44.9667 | OK |   | Sun Oct 12, 8:00 PM |   | 9 | 8 | 2379.44 |   |   |   |
| 662924 | 2025-10-14 01:00 | 2025-10-14 01:00 | 2025-10-14 01:38 | 38.3833 | OK |   | Mon Oct 13, 8:00 PM |   | 8 | 8 | 2888.25 |   |   |   |
| 663120 | 2025-10-15 01:00 | 2025-10-15 01:00 | 2025-10-15 01:45 | 44.6833 | OK |   | Tue Oct 14, 8:00 PM | Sale 415 | 9 | 9 | 2940.22 |   |   |   |
| 663352 | 2025-10-16 01:00 | 2025-10-16 01:00 | 2025-10-16 01:40 | 39.9 | OK |   | Wed Oct 15, 8:00 PM |   | 8 | 8 | 2617.5 |   |   |   |
| 663539 | 2025-10-17 01:00 | 2025-10-17 01:00 | 2025-10-17 01:38 | 38.6333 | OK |   | Thu Oct 16, 8:00 PM | Sale 416 | 8 | 8 | 2480.38 |   |   |   |
| 663720 | 2025-10-18 01:00 | 2025-10-18 01:00 | 2025-10-18 01:41 | 40.55 | OK |   | Fri Oct 17, 8:00 PM |   | 8 | 8 | 2611 |   |   |   |
| 663952 | 2025-10-19 01:00 | 2025-10-19 01:00 | 2025-10-19 01:42 | 42.55 | OK |   | Sat Oct 18, 8:00 PM |   | 9 | 8 | 2501.22 |   |   |   |
| 664163 | 2025-10-20 01:00 | 2025-10-20 01:00 | 2025-10-20 01:40 | 39.9333 | OK |   | Sun Oct 19, 8:00 PM |   | 8 | 7 | 2365.88 |   |   |   |
| 664365 | 2025-10-21 01:00 | 2025-10-21 01:00 | 2025-10-21 01:41 | 41.6333 | OK |   | Mon Oct 20, 8:00 PM |   | 8 | 8 | 2443.75 |   |   |   |
| 664558 | 2025-10-22 01:00 | 2025-10-22 01:00 | 2025-10-22 01:40 | 40.5667 | OK |   | Tue Oct 21, 8:00 PM | Sale 417 | 8 | 8 | 2318.38 |   |   |   |
| 664764 | 2025-10-23 01:00 | 2025-10-23 01:00 | 2025-10-23 01:44 | 43.75 | OK |   | Wed Oct 22, 8:00 PM |   | 9 | 8 | 2367.44 |   |   |   |
| 664984 | 2025-10-24 01:00 | 2025-10-24 01:00 | 2025-10-24 01:44 | 43.7333 | OK |   | Thu Oct 23, 8:00 PM | Sale 418 | 9 | 9 | 2933.67 |   |   |   |
| 665204 | 2025-10-25 01:00 | 2025-10-25 01:00 | 2025-10-25 01:43 | 42.5333 | OK |   | Fri Oct 24, 8:00 PM |   | 9 | 9 | 2756.22 |   |   |   |
| 665400 | 2025-10-26 01:00 | 2025-10-26 01:00 | 2025-10-26 01:44 | 44.7833 | OK |   | Sat Oct 25, 8:00 PM |   | 9 | 8 | 2259.44 |   |   |   |
| 665571 | 2025-10-27 01:00 | 2025-10-27 01:00 | 2025-10-27 01:44 | 44.1167 | OK |   | Sun Oct 26, 8:00 PM |   | 9 | 9 | 2828 |   |   |   |
| 665748 | 2025-10-28 01:00 | 2025-10-28 01:00 | 2025-10-28 01:42 | 42.0667 | OK |   | Mon Oct 27, 8:00 PM |   | 8 | 8 | 2983.5 |   |   |   |
| 665965 | 2025-10-29 01:00 | 2025-10-29 01:00 | 2025-10-29 01:39 | 39.25 | OK |   | Tue Oct 28, 8:00 PM | Sale 419 | 8 | 8 | 2917.75 |   |   |   |
| 666162 | 2025-10-30 01:00 | 2025-10-30 01:00 | 2025-10-30 01:41 | 41.4333 | OK |   | Wed Oct 29, 8:00 PM |   | 8 | 8 | 3106.62 |   |   |   |
| 666379 | 2025-10-31 01:00 | 2025-10-31 01:00 | 2025-10-31 01:46 | 46.2167 | OK |   | Thu Oct 30, 8:00 PM | Sale 420 | 9 | 9 | 2713.44 |   |   |   |
| 666615 | 2025-11-01 01:00 | 2025-11-01 01:00 | 2025-11-01 01:40 | 39.7 | OK |   | Fri Oct 31, 8:00 PM |   | 8 | 7 | 2637.88 |   |   |   |
| 666842 | 2025-11-02 01:00 | 2025-11-02 01:00 | 2025-11-02 01:41 | 41.2 | OK |   | Sat Nov 1, 8:00 PM |   | 8 | 8 | 2710.25 |   |   |   |
| 667061 | 2025-11-03 01:00 | 2025-11-03 01:00 | 2025-11-03 01:44 | 43.9 | OK |   | Sun Nov 2, 7:00 PM |   | 9 | 9 | 2360.44 |   |   |   |
| 667278 | 2025-11-04 01:00 | 2025-11-04 01:00 | 2025-11-04 01:43 | 43.1833 | OK |   | Mon Nov 3, 7:00 PM |   | 9 | 9 | 2101.89 |   |   |   |
| 667491 | 2025-11-05 01:00 | 2025-11-05 01:00 | 2025-11-05 01:46 | 46.3333 | OK |   | Tue Nov 4, 7:00 PM | Sale 421 | 9 | 9 | 8166.44 |   |   |   |
| 667717 | 2025-11-06 01:00 | 2025-11-06 01:00 | 2025-11-06 01:45 | 44.95 | OK |   | Wed Nov 5, 7:00 PM |   | 9 | 8 | 2228.67 |   |   |   |
| 667949 | 2025-11-07 01:00 | 2025-11-07 01:00 | 2025-11-07 01:46 | 46.0833 | OK |   | Thu Nov 6, 7:00 PM | Sale 422 | 9 | 9 | 7289.78 |   |   |   |
| 668155 | 2025-11-08 01:00 | 2025-11-08 01:00 | 2025-11-08 01:39 | 39.2333 | OK |   | Fri Nov 7, 7:00 PM |   | 8 | 8 | 2834.75 |   |   |   |
| 668336 | 2025-11-09 01:00 | 2025-11-09 01:00 | 2025-11-09 01:43 | 43.1 | OK |   | Sat Nov 8, 7:00 PM |   | 9 | 9 | 2192.56 |   |   |   |
| 668538 | 2025-11-10 01:00 | 2025-11-10 01:00 | 2025-11-10 01:40 | 39.8333 | OK |   | Sun Nov 9, 7:00 PM |   | 8 | 7 | 2302.38 |   |   |   |
| 668755 | 2025-11-11 01:00 | 2025-11-11 01:00 | 2025-11-11 01:45 | 44.7167 | OK |   | Mon Nov 10, 7:00 PM |   | 9 | 9 | 2894.67 |   |   |   |
| 668952 | 2025-11-12 01:00 | 2025-11-12 01:00 | 2025-11-12 01:46 | 45.9 | OK |   | Tue Nov 11, 7:00 PM | Sale 423 | 9 | 9 | 7988.22 |   |   |   |
| 669132 | 2025-11-13 01:00 | 2025-11-13 01:00 | 2025-11-13 01:38 | 38.35 | OK |   | Wed Nov 12, 7:00 PM |   | 8 | 8 | 2925.5 |   |   |   |
| 669329 | 2025-11-14 01:00 | 2025-11-14 01:00 | 2025-11-14 01:42 | 41.9833 | OK |   | Thu Nov 13, 7:00 PM | Sale 424 | 8 | 8 | 8949.75 |   |   |   |
| 669507 | 2025-11-15 01:00 | 2025-11-15 01:00 | 2025-11-15 01:45 | 44.7167 | OK |   | Fri Nov 14, 7:00 PM |   | 9 | 9 | 2834.22 |   |   |   |
| 669702 | 2025-11-16 01:00 | 2025-11-16 01:00 | 2025-11-16 01:43 | 42.9333 | OK |   | Sat Nov 15, 7:00 PM |   | 9 | 8 | 2631.67 |   |   |   |
| 669892 | 2025-11-17 01:00 | 2025-11-17 01:00 | 2025-11-17 01:45 | 45.5 | OK |   | Sun Nov 16, 7:00 PM |   | 9 | 9 | 2637.44 |   |   |   |
| 670089 | 2025-11-18 01:00 | 2025-11-18 01:00 | 2025-11-18 01:41 | 41.1833 | OK |   | Mon Nov 17, 7:00 PM |   | 8 | 8 | 2811.5 |   |   |   |
| 670306 | 2025-11-19 01:00 | 2025-11-19 01:00 | 2025-11-19 01:42 | 42.8 | OK |   | Tue Nov 18, 7:00 PM | Sale 425 | 9 | 9 | 6469.67 |   |   |   |
| 670481 | 2025-11-20 01:00 | 2025-11-20 01:00 | 2025-11-20 01:44 | 44.4 | OK |   | Wed Nov 19, 7:00 PM |   | 9 | 9 | 2711.67 |   |   |   |
| 670703 | 2025-11-21 01:00 | 2025-11-21 01:00 | 2025-11-21 01:46 | 46.1333 | OK |   | Thu Nov 20, 7:00 PM | Sale 426 | 9 | 9 | 8611.89 |   |   |   |
| 670892 | 2025-11-22 01:00 | 2025-11-22 01:00 | 2025-11-22 01:42 | 42.6333 | OK |   | Fri Nov 21, 7:00 PM |   | 9 | 9 | 2656 |   |   |   |
| 671114 | 2025-11-23 01:00 | 2025-11-23 01:00 | 2025-11-23 01:40 | 40.3167 | OK |   | Sat Nov 22, 7:00 PM |   | 8 | 8 | 2625.75 |   |   |   |
| 671300 | 2025-11-24 01:00 | 2025-11-24 01:00 | 2025-11-24 01:40 | 40.0667 | OK |   | Sun Nov 23, 7:00 PM |   | 8 | 7 | 2353.62 |   |   |   |
| 671532 | 2025-11-25 01:00 | 2025-11-25 01:00 | 2025-11-25 01:43 | 43.0833 | OK |   | Mon Nov 24, 7:00 PM |   | 9 | 9 | 2740.56 |   |   |   |
| 671736 | 2025-11-26 01:00 | 2025-11-26 01:00 | 2025-11-26 01:38 | 38.25 | OK |   | Tue Nov 25, 7:00 PM | Sale 427 | 8 | 8 | 7444.12 |   |   |   |
| 671918 | 2025-11-27 01:00 | 2025-11-27 02:04 | 2025-11-27 02:48 | 44.1 | OK | queued behind hv-dal-11 job 671915 | Wed Nov 26, 7:00 PM |   | 9 | 9 | 2592.89 |   |   |   |
| 672111 | 2025-11-28 01:00 | 2025-11-28 01:00 | 2025-11-28 01:39 | 39.2167 | OK |   | Thu Nov 27, 7:00 PM |   | 8 | 8 | 2512.75 |   |   |   |
| 672329 | 2025-11-29 01:00 | 2025-11-29 01:00 | 2025-11-29 01:45 | 45.3667 | OK |   | Fri Nov 28, 7:00 PM |   | 9 | 9 | 2130.89 |   |   |   |
| 672561 | 2025-11-30 01:00 | 2025-11-30 01:00 | 2025-11-30 01:45 | 44.7667 | OK |   | Sat Nov 29, 7:00 PM |   | 9 | 9 | 2190.89 |   |   |   |
| 672754 | 2025-12-01 01:00 | 2025-12-01 01:00 | 2025-12-01 01:46 | 45.6667 | OK |   | Sun Nov 30, 7:00 PM |   | 9 | 9 | 3060.44 |   |   |   |
| 672980 | 2025-12-02 01:00 | 2025-12-02 01:00 | 2025-12-02 01:43 | 43.1667 | OK |   | Mon Dec 1, 7:00 PM |   | 9 | 8 | 2696.11 |   |   |   |

… (54 more rows in the original file)

**Sheet: Credit claim**

| Service credit request, Service Level Schedule 2.2 to 2.5 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Requested on January 23, 2026, for intervals from December 24, 2025. Months are in UTC (Part 3). Every interval starts at the time shown and they run on without a break. |   |   |   |   |   |   |   |   |
| Run date (UTC) | Run started | Run finished | First degraded interval | Last degraded interval | Degraded intervals | Minutes | Server IOPS at most, % of ceiling | Source |
| 2025-12-24 | 2025-12-24 01:00 | 2025-12-24 01:43 | 2025-12-24 01:00 | 2025-12-24 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2025-12-25 | 2025-12-25 01:00 | 2025-12-25 01:39 | 2025-12-25 01:00 | 2025-12-25 01:35 | 8 | 40 |   | Job report; hypervisor record requested |
| 2025-12-26 | 2025-12-26 01:00 | 2025-12-26 01:41 | 2025-12-26 01:00 | 2025-12-26 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2025-12-27 | 2025-12-27 01:00 | 2025-12-27 01:44 | 2025-12-27 01:00 | 2025-12-27 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2025-12-28 | 2025-12-28 01:00 | 2025-12-28 01:42 | 2025-12-28 01:00 | 2025-12-28 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2025-12-29 | 2025-12-29 01:00 | 2025-12-29 01:45 | 2025-12-29 01:00 | 2025-12-29 01:45 | 10 | 50 |   | Job report; hypervisor record requested |
| 2025-12-30 | 2025-12-30 01:00 | 2025-12-30 01:44 | 2025-12-30 01:00 | 2025-12-30 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2025-12-31 | 2025-12-31 01:00 | 2025-12-31 01:42 | 2025-12-31 01:00 | 2025-12-31 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2026-01-01 | 2026-01-01 01:00 | 2026-01-01 01:46 | 2026-01-01 01:00 | 2026-01-01 01:45 | 10 | 50 |   | Job report; hypervisor record requested |
| 2026-01-02 | 2026-01-02 01:00 | 2026-01-02 01:45 | 2026-01-02 01:00 | 2026-01-02 01:45 | 10 | 50 |   | Job report; hypervisor record requested |
| 2026-01-03 | 2026-01-03 01:00 | 2026-01-03 01:40 | 2026-01-03 01:00 | 2026-01-03 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2026-01-04 | 2026-01-04 01:00 | 2026-01-04 01:43 | 2026-01-04 01:00 | 2026-01-04 01:40 | 9 | 45 |   | Job report; hypervisor record requested |
| 2026-01-05 | 2026-01-05 01:00 | 2026-01-05 01:46 | 2026-01-05 01:00 | 2026-01-05 01:45 | 10 | 50 |   | Job report; hypervisor record requested |
| 2026-01-06 | 2026-01-06 01:00 | 2026-01-06 01:38 | 2026-01-06 01:00 | 2026-01-06 01:35 | 8 | 40 | 0.0307 | Node agent, measured |
| 2026-01-07 | 2026-01-07 01:00 | 2026-01-07 01:42 | 2026-01-07 01:00 | 2026-01-07 01:40 | 9 | 45 | 0.0537 | Node agent, measured |
| 2026-01-08 | 2026-01-08 01:00 | 2026-01-08 01:39 | 2026-01-08 01:00 | 2026-01-08 01:35 | 8 | 40 | 0.032 | Node agent, measured |
| 2026-01-10 | 2026-01-10 01:00 | 2026-01-10 01:44 | 2026-01-10 01:00 | 2026-01-10 01:40 | 9 | 45 | 0.0333 | Node agent, measured |
| 2026-01-11 | 2026-01-11 01:00 | 2026-01-11 01:45 | 2026-01-11 01:00 | 2026-01-11 01:45 | 10 | 50 | 0.0313 | Node agent, measured |
| 2026-01-12 | 2026-01-12 01:00 | 2026-01-12 01:45 | 2026-01-12 01:00 | 2026-01-12 01:45 | 10 | 50 | 0.0317 | Node agent, measured |
| 2026-01-13 | 2026-01-13 01:00 | 2026-01-13 01:46 | 2026-01-13 01:00 | 2026-01-13 01:45 | 10 | 50 | 0.0317 | Node agent, measured |
| 2026-01-14 | 2026-01-14 01:00 | 2026-01-14 01:43 | 2026-01-14 01:00 | 2026-01-14 01:40 | 9 | 45 | 0.052 | Node agent, measured |
| 2026-01-15 | 2026-01-15 01:00 | 2026-01-15 01:44 | 2026-01-15 01:00 | 2026-01-15 01:40 | 9 | 45 | 0.0337 | Node agent, measured |
| 2026-01-16 | 2026-01-16 01:00 | 2026-01-16 01:38 | 2026-01-16 01:00 | 2026-01-16 01:35 | 8 | 40 | 0.063 | Node agent, measured |
| 2026-01-17 | 2026-01-17 01:00 | 2026-01-17 01:46 | 2026-01-17 01:00 | 2026-01-17 01:45 | 10 | 50 | 0.0323 | Node agent, measured |
| 2026-01-18 | 2026-01-18 02:31 | 2026-01-18 03:14 | 2026-01-18 02:30 | 2026-01-18 03:10 | 9 | 45 | 0.0263 | Node agent, measured |
| 2026-01-19 | 2026-01-19 01:00 | 2026-01-19 01:43 | 2026-01-19 01:00 | 2026-01-19 01:40 | 9 | 45 | 0.0313 | Node agent, measured |
| 2026-01-20 | 2026-01-20 01:00 | 2026-01-20 01:46 | 2026-01-20 01:00 | 2026-01-20 01:45 | 10 | 50 | 0.0323 | Node agent, measured |
| 2026-01-21 | 2026-01-21 01:00 | 2026-01-21 01:43 | 2026-01-21 01:00 | 2026-01-21 01:40 | 9 | 45 | 0.0537 | Node agent, measured |
| 2026-01-22 | 2026-01-22 01:00 | 2026-01-22 01:46 | 2026-01-22 01:00 | 2026-01-22 01:45 | 10 | 50 | 0.0317 | Node agent, measured |
| 2026-01-23 | 2026-01-23 01:00 | 2026-01-23 01:44 | 2026-01-23 01:00 | 2026-01-23 01:40 | 9 | 45 | 0.057 | Node agent, measured |
| Result by month |   |   |   |   |   |   |   |   |
| Month | Degraded intervals | Degraded minutes | Credit rate (2.4) | MV-8 monthly fee | Credit requested | Note |   |   |
| December 2025 | 72 | 360 | 0.3 | 689 | 206.7 | Eight runs, Dec 24 to 31. Earlier runs are past the 30-day limit in 2.5 and are not claimed. |   |   |
| January 2026 | 204 | 1020 | 0.3 | 689 | 206.7 | To Jan 23 01:45. Over 360 minutes on measured intervals alone (Jan 6 to 23). |   |   |
| Total |   |   |   |   | 413.4 |   |   |   |
| How the December and early January counts were made |   |   |   |   |   |   |   |   |
| The panel keeps 18 days, so there is no node agent data before Jan 5 06:00. For those runs we count every 5-minute interval the job report shows the run touching. The same count matches the node agent exactly on all 17 runs where we have both. |   |   |   |   |   |   |   |   |
| What we left out |   |   |   |   |   |   |   |   |
| Jan 14, 20:05 to 21:00 UTC: 11 slow intervals caused by our own re-index at the IOPS ceiling (2.3 b and c). Jan 11, 06:00 to 08:00 UTC: your announced maintenance (2.3 a). Jan 9: the run was skipped and nothing was slow. |   |   |   |   |   |   |   |   |

**Sheet: Our side**

| Two faults that are ours, listed so nobody spends time on them |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. January 14, 20:05 to 21:00 UTC: our full re-index |   |   |   |   |   |   |   |
| You were right about this one. We ran reindex-lots --full in the middle of the day. It took the volume to its IOPS ceiling and 9 bids timed out. No image backup was running. In the evening slow periods the server uses under 7% of the ceiling. |   |   |   |   |   |   |   |
| Interval start (UTC) | Write latency (ms) | IOPS | % of ceiling |   |   |   |   |
| 2026-01-14 20:05 | 28.4 | 2989 | 0.9963 |   |   |   |   |
| 2026-01-14 20:10 | 25.6 | 2996 | 0.9987 |   |   |   |   |
| 2026-01-14 20:15 | 23.9 | 2992 | 0.9973 |   |   |   |   |
| 2026-01-14 20:20 | 28.5 | 2993 | 0.9977 |   |   |   |   |
| 2026-01-14 20:25 | 23.9 | 2987 | 0.9957 |   |   |   |   |
| 2026-01-14 20:30 | 22.5 | 2990 | 0.9967 |   |   |   |   |
| 2026-01-14 20:35 | 30.1 | 2996 | 0.9987 |   |   |   |   |
| 2026-01-14 20:40 | 27.5 | 2992 | 0.9973 |   |   |   |   |
| 2026-01-14 20:45 | 24.3 | 2989 | 0.9963 |   |   |   |   |
| 2026-01-14 20:50 | 26.3 | 2993 | 0.9977 |   |   |   |   |
| 2026-01-14 20:55 | 25.6 | 2992 | 0.9973 |   |   |   |   |
| 2. One or two bids a day refused with an instant 502 |   |   |   |   |   |   |   |
| Since 2025-11-14 our nginx has closed idle connections after 20 s, while your edge keeps them for up to 75 s. A bid sent down a connection at the moment we close it gets a 502, never reaches our log, and is not retried because it is a POST. All of them had been idle for 19.99 to 20.01 s. We are … |   |   |   |   |   |   |   |
| Received (UTC) | Edge node | Request ID | Edge status | ut (s) | uconn | uidle (s) | In our server log? |
| 2026-01-05 19:05 | edge-dal-2 | f75f0e234a921f5e | 502 | 0 | reuse | 20.002 | no |
| 2026-01-07 17:30 | edge-dal-1 | b7891d49c001fe72 | 502 | 0 | reuse | 20.004 | no |
| 2026-01-08 22:16 | edge-dal-1 | 7053eb4d47d11e6c | 502 | 0.001 | reuse | 20.005 | no |
| 2026-01-08 23:36 | edge-dal-1 | 398e068c00478a99 | 502 | 0.001 | reuse | 20.005 | no |
| 2026-01-09 00:38 | edge-dal-1 | b6953e00cad7c0a3 | 502 | 0.001 | reuse | 20.001 | no |
| 2026-01-09 00:39 | edge-dal-1 | 465583a2dbe3ca16 | 502 | 0 | reuse | 20.004 | no |
| 2026-01-09 20:43 | edge-dal-2 | 4e04e5985f4332ff | 502 | 0 | reuse | 20.008 | no |
| 2026-01-10 17:41 | edge-dal-2 | 21a4203493e927b3 | 502 | 0.001 | reuse | 19.997 | no |
| 2026-01-10 18:53 | edge-dal-2 | 347b8840b2c118f9 | 502 | 0.001 | reuse | 20.005 | no |
| 2026-01-11 23:43 | edge-dal-1 | f6ac958fe594be35 | 502 | 0.001 | reuse | 20.002 | no |
| 2026-01-12 00:21 | edge-dal-1 | b4ab423a6d67b7ad | 502 | 0.001 | reuse | 20.003 | no |
| 2026-01-12 21:58 | edge-dal-2 | 249f8254a8de6c77 | 502 | 0 | reuse | 20.004 | no |
| 2026-01-13 02:38 | edge-dal-2 | fb28c92f5db7a509 | 502 | 0.001 | reuse | 20.009 | no |
| 2026-01-13 04:17 | edge-dal-2 | 3c6e456f41e5dcc8 | 502 | 0.001 | reuse | 20.004 | no |
| 2026-01-13 14:55 | edge-dal-2 | c7863dd65be0b17e | 502 | 0.001 | reuse | 19.995 | no |
| 2026-01-13 21:43 | edge-dal-1 | 1add99701370c2a0 | 502 | 0.001 | reuse | 19.994 | no |
| 2026-01-13 22:32 | edge-dal-2 | 792acd32a9b34297 | 502 | 0 | reuse | 20 | no |
| 2026-01-14 23:17 | edge-dal-1 | bd4d1c36d7f67564 | 502 | 0.001 | reuse | 19.994 | no |
| 2026-01-15 23:28 | edge-dal-1 | b192b5fb7394412c | 502 | 0.001 | reuse | 20.008 | no |
| 2026-01-16 16:42 | edge-dal-2 | efc135cd849a37dd | 502 | 0.001 | reuse | 20.003 | no |
| 2026-01-16 19:02 | edge-dal-2 | b515082dc1c13022 | 502 | 0 | reuse | 20 | no |
| 2026-01-17 03:32 | edge-dal-2 | 52015546239394d9 | 502 | 0 | reuse | 20.003 | no |
| 2026-01-18 21:23 | edge-dal-1 | 493f4491d9fb5620 | 502 | 0.001 | reuse | 20.003 | no |
| 2026-01-20 15:15 | edge-dal-2 | e539a7318eaf3e40 | 502 | 0.001 | reuse | 19.998 | no |
| 2026-01-21 01:46 | edge-dal-1 | b67c4b27eaedd770 | 502 | 0 | reuse | 19.999 | no |
| 2026-01-22 02:23 | edge-dal-1 | bf88e3bc3fff5bc5 | 502 | 0 | reuse | 20.008 | no |
| 2026-01-22 20:02 | edge-dal-2 | 29cb3368fd32befa | 502 | 0 | reuse | 19.996 | no |
| 2026-01-22 22:36 | edge-dal-1 | 7fa294be6cece101 | 502 | 0.001 | reuse | 19.994 | no |
| 2026-01-22 22:56 | edge-dal-2 | dbde20b5e84fccfd | 502 | 0 | reuse | 20.009 | no |
| 2026-01-22 23:39 | edge-dal-2 | bf065081e7663340 | 502 | 0.001 | reuse | 19.997 | no |
| 2026-01-23 00:13 | edge-dal-2 | 0f27c73cf6f3c57a | 502 | 0.001 | reuse | 20.007 | no |

**Sheet: Network trace**

| Trace from a bidder's office, January 21, 2026, 16:18 UTC (10:18 AM Central) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| You were asked about this on January 21. We do not think it shows a fault and are not asking you to act on it. Hop 6 leaves 68.5% of probes to itself unanswered, but hops 7 and 8, which are reached through it, lose nothing. If hop 6 were dropping traffic, every hop after it would show the loss. … |   |   |   |   |   |   |   |   |
| Hop | Host | Loss % | Sent | Last (ms) | Average | Best | Worst | St. dev. |
| 1 | bidder's own network (removed) | 0 | 200 | 0.6 | 0.7 | 0.4 | 3.1 | 0.3 |
| 2 | bidder's provider (removed) | 0 | 200 | 8.1 | 8.8 | 6.9 | 19.4 | 1.8 |
| 3 | bidder's provider (removed) | 0 | 200 | 9 | 9.3 | 7.4 | 22.7 | 2 |
| 4 | 198.51.100.41 | 0 | 200 | 10.2 | 10.6 | 8.8 | 24 | 2.1 |
| 5 | 198.51.100.130 | 0.5 | 200 | 11.9 | 12 | 10.1 | 31.6 | 2.6 |
| 6 | 203.0.113.17 | 68.5 | 200 | 12.7 | 14.9 | 11 | 58.3 | 7.2 |
| 7 | 203.0.113.66 | 0 | 200 | 12.5 | 12.8 | 11.1 | 25.9 | 1.9 |
| 8 | edge-dal-1.llanoridgehost | 0 | 200 | 12.9 | 13.1 | 11.4 | 26.2 | 1.9 |

**Sheet: Data - bid requests**

| Every bid request, 2026-01-05 to 2026-01-23 04:47 UTC |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to H are your edge export. I to K are the same request IDs in our server log and database. Bidder numbers and amounts are left out. |   |   |   |   |   |   |   |   |   |   |
| Received (UTC) | Edge node | Request ID | Lot | Edge status | ut (s) | uconn | uidle (s) | Our server log status | Our server time (s) | Bid saved in database |
| 2026-01-05 14:02 | edge-dal-2 | 3315b89948b66ad9 | 1644 | 200 | 0.165 | new |   | 200 | 0.163 | yes |
| 2026-01-05 14:21 | edge-dal-1 | 8198648eae4c3c30 | 1688 | 200 | 0.115 | new |   | 200 | 0.113 | yes |
| 2026-01-05 14:26 | edge-dal-2 | c84174088788e991 | 1708 | 200 | 0.107 | reuse | 2.086 | 200 | 0.105 | yes |
| 2026-01-05 14:32 | edge-dal-1 | ccb07b5bb34bae42 | 1882 | 200 | 0.139 | reuse | 7.907 | 200 | 0.137 | yes |
| 2026-01-05 14:49 | edge-dal-1 | b2e042bd07bc36c5 | 1712 | 200 | 0.12 | new |   | 200 | 0.118 | yes |
| 2026-01-05 14:52 | edge-dal-2 | 389fd599fc3e21d8 | 1831 | 200 | 0.08 | new |   | 200 | 0.078 | yes |
| 2026-01-05 16:04 | edge-dal-1 | 4debc1c9b431d6f0 | 1700 | 200 | 0.105 | new |   | 200 | 0.103 | yes |
| 2026-01-05 16:10 | edge-dal-1 | 5b1f2a1cd4f8feee | 1668 | 200 | 0.148 | new |   | 200 | 0.146 | yes |
| 2026-01-05 16:31 | edge-dal-2 | 3f20674907281c02 | 1682 | 200 | 0.193 | reuse | 7.447 | 200 | 0.191 | yes |
| 2026-01-05 16:34 | edge-dal-1 | 52adaf02108d707b | 1650 | 422 | 0.052 | reuse | 7.276 | 422 | 0.05 | no |
| 2026-01-05 17:00 | edge-dal-2 | c526c4e1c08309a5 | 1635 | 200 | 0.181 | reuse | 2.63 | 200 | 0.179 | yes |
| 2026-01-05 17:05 | edge-dal-1 | 6a4d0a3c1b1242c0 | 1858 | 200 | 0.159 | new |   | 200 | 0.157 | yes |
| 2026-01-05 17:51 | edge-dal-2 | c740f3018eabcc31 | 1624 | 200 | 0.049 | new |   | 200 | 0.047 | yes |
| 2026-01-05 17:56 | edge-dal-2 | d5dae831974a0f4c | 1749 | 200 | 0.267 | reuse | 2.504 | 200 | 0.265 | yes |
| 2026-01-05 18:06 | edge-dal-2 | 71996c8704b27f7d | 1604 | 200 | 0.122 | new |   | 200 | 0.12 | yes |
| 2026-01-05 18:09 | edge-dal-2 | 89b93240bb5152b2 | 1796 | 200 | 0.093 | new |   | 200 | 0.091 | yes |
| 2026-01-05 18:10 | edge-dal-1 | 857f311de3d0bb1c | 1702 | 200 | 0.08 | reuse | 12.703 | 200 | 0.078 | yes |
| 2026-01-05 18:18 | edge-dal-2 | ac6b486effa460d0 | 1708 | 200 | 0.116 | new |   | 200 | 0.114 | yes |
| 2026-01-05 18:22 | edge-dal-2 | c4a798a2f5847b92 | 1618 | 200 | 0.077 | reuse | 6.98 | 200 | 0.075 | yes |
| 2026-01-05 18:26 | edge-dal-1 | b2cac8ec69c01a94 | 1662 | 200 | 0.167 | reuse | 6.017 | 200 | 0.165 | yes |
| 2026-01-05 18:40 | edge-dal-1 | d8b145363e14be05 | 1893 | 200 | 0.087 | new |   | 200 | 0.085 | yes |
| 2026-01-05 18:46 | edge-dal-1 | 20b2b98b0a0b9ed8 | 1648 | 200 | 0.159 | reuse | 10.957 | 200 | 0.157 | yes |
| 2026-01-05 18:46 | edge-dal-2 | 4f847695c178ff10 | 1700 | 200 | 0.059 | reuse | 14.925 | 200 | 0.057 | yes |
| 2026-01-05 18:53 | edge-dal-1 | f06d6f13a83f64ec | 1618 | 200 | 0.123 | new |   | 200 | 0.121 | yes |
| 2026-01-05 19:05 | edge-dal-2 | f75f0e234a921f5e | 1642 | 502 | 0 | reuse | 20.002 | not received |   | no |
| 2026-01-05 19:43 | edge-dal-1 | f66a754ef7259f5f | 1854 | 409 | 0.075 | new |   | 409 | 0.073 | no |
| 2026-01-05 20:07 | edge-dal-2 | a3ba251abc0531c7 | 1605 | 200 | 0.105 | new |   | 200 | 0.103 | yes |
| 2026-01-05 20:10 | edge-dal-2 | 290c0d4e6cf862a0 | 1895 | 200 | 0.197 | reuse | 16.488 | 200 | 0.195 | yes |
| 2026-01-05 20:13 | edge-dal-1 | 96ab3e24ea311c2c | 1737 | 200 | 0.146 | reuse | 4.379 | 200 | 0.144 | yes |
| 2026-01-05 20:22 | edge-dal-1 | 2cae06973693d3f0 | 1684 | 200 | 0.148 | new |   | 200 | 0.146 | yes |
| 2026-01-05 20:29 | edge-dal-2 | 0ef944d9dc59453a | 1877 | 200 | 0.118 | reuse | 4.689 | 200 | 0.116 | yes |
| 2026-01-05 20:40 | edge-dal-2 | 3791757d57844367 | 1840 | 200 | 0.129 | new |   | 200 | 0.127 | yes |
| 2026-01-05 20:55 | edge-dal-1 | ac5ae8d633df025e | 1682 | 200 | 0.115 | new |   | 200 | 0.113 | yes |
| 2026-01-05 21:07 | edge-dal-1 | b936e15ac2522fe0 | 1700 | 200 | 0.125 | new |   | 200 | 0.123 | yes |
| 2026-01-05 21:07 | edge-dal-2 | 1d62def330ca9cb5 | 1697 | 200 | 0.178 | new |   | 200 | 0.176 | yes |
| 2026-01-05 21:08 | edge-dal-2 | 348bf34cbb6a349d | 1656 | 200 | 0.221 | reuse | 2.479 | 200 | 0.219 | yes |
| 2026-01-05 22:08 | edge-dal-2 | 0c61231017b5567d | 1735 | 200 | 0.116 | new |   | 200 | 0.114 | yes |
| 2026-01-05 22:11 | edge-dal-2 | 9de9effc175af6cf | 1722 | 200 | 0.149 | reuse | 4.328 | 200 | 0.147 | yes |
| 2026-01-05 22:56 | edge-dal-2 | 4950e0e0505fd76a | 1639 | 200 | 0.137 | new |   | 200 | 0.135 | yes |
| 2026-01-05 23:07 | edge-dal-2 | 87c9cd5dece553af | 1702 | 200 | 0.1 | new |   | 200 | 0.098 | yes |
| 2026-01-05 23:16 | edge-dal-2 | bf4018f7f02ceb28 | 1694 | 200 | 0.095 | reuse | 11.185 | 200 | 0.093 | yes |
| 2026-01-05 23:25 | edge-dal-1 | 0b28f151efaab468 | 1663 | 200 | 0.143 | new |   | 200 | 0.141 | yes |
| 2026-01-05 23:49 | edge-dal-1 | 9419856f80e61845 | 1709 | 200 | 0.124 | new |   | 200 | 0.122 | yes |
| 2026-01-05 23:50 | edge-dal-1 | f18f2ef5f444d5c6 | 1664 | 200 | 0.122 | reuse | 6.86 | 200 | 0.12 | yes |
| 2026-01-05 23:55 | edge-dal-2 | ae38457d122361d2 | 1694 | 200 | 0.09 | reuse | 5.408 | 200 | 0.088 | yes |
| 2026-01-06 00:18 | edge-dal-1 | 5f75364d5fc04061 | 1860 | 200 | 0.117 | new |   | 200 | 0.115 | yes |
| 2026-01-06 00:53 | edge-dal-1 | 346c29a5e4b205b6 | 1729 | 200 | 0.144 | new |   | 200 | 0.142 | yes |
| 2026-01-06 00:54 | edge-dal-1 | 729e82f1781e62ac | 1719 | 200 | 0.14 | new |   | 200 | 0.138 | yes |
| 2026-01-06 00:58 | edge-dal-2 | 2af591eb0c95319c | 1650 | 200 | 0.105 | reuse | 18.813 | 200 | 0.103 | yes |
| 2026-01-06 02:00 | edge-dal-1 | 8d1212d32ec62fdf | 1864 | 200 | 0.125 | new |   | 200 | 0.123 | yes |
| 2026-01-06 02:40 | edge-dal-1 | b7e37dd5dd707074 | 1704 | 422 | 0.055 | reuse | 15.991 | 422 | 0.053 | no |
| 2026-01-06 02:42 | edge-dal-1 | 47f727efe410e06d | 1637 | 200 | 0.14 | reuse | 5.659 | 200 | 0.138 | yes |
| 2026-01-06 03:32 | edge-dal-1 | fdd20dcb095798e3 | 1736 | 200 | 0.138 | reuse | 18.548 | 200 | 0.136 | yes |
| 2026-01-06 03:53 | edge-dal-2 | e2ebf17fd423668b | 1723 | 200 | 0.064 | new |   | 200 | 0.062 | yes |
| 2026-01-06 03:55 | edge-dal-2 | 1bde13f15e5b74a5 | 1789 | 200 | 0.071 | reuse | 13.782 | 200 | 0.069 | yes |
| 2026-01-06 12:35 | edge-dal-1 | 2838c6e2fe007ad0 | 1655 | 200 | 0.097 | reuse | 3.256 | 200 | 0.095 | yes |
| 2026-01-06 14:05 | edge-dal-1 | fc62bf620a4c31b4 | 1676 | 200 | 0.094 | reuse | 5.989 | 200 | 0.092 | yes |

… (4,974 more rows in the original file)

**Sheet: Data - volume 5 min**

| Node agent statistics for vol-7c41e (vdb), every 5-minute interval, 2026-01-05 06:00 to 2026-01-23 05:55 UTC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Panel export, unchanged. IOPS, MB/s and Degraded are worked out here. Degraded = average write latency of 20 ms or more (Service Level Schedule 2.2). Gap at 2026-01-11 06:20 to 06:40 is your announced maintenance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Interval start (UTC) | Reads/s | Writes/s | Read kB/s | Write kB/s | Read latency (ms) | Write latency (ms) | Queue depth | Volume busy % | CPU user % | CPU system % | CPU I/O wait % | PHP workers busy (of 40) | PHP queue (max 128) | IOPS | % of 3,000 IOPS ceiling |
| 2026-01-05 06:00 | 21 | 25 | 707 | 363 | 1.2 | 0.9 | 0 | 2 | 2.8 | 1.7 | 0.7 | 1 | 0 | 46 | 0.0153 |
| 2026-01-05 06:05 | 28 | 28 | 668 | 440 | 0.5 | 1.3 | 0.1 | 2 | 2.8 | 1.4 | 0.5 | 3 | 0 | 56 | 0.0187 |
| 2026-01-05 06:10 | 19 | 26 | 609 | 436 | 0.9 | 1.7 | 0.1 | 2 | 3.6 | 1.6 | 0.5 | 3 | 0 | 45 | 0.015 |
| 2026-01-05 06:15 | 21 | 23 | 697 | 315 | 0.5 | 0.9 | 0 | 2 | 4.2 | 1.4 | 0.8 | 2 | 0 | 44 | 0.0147 |
| 2026-01-05 06:20 | 24 | 24 | 667 | 315 | 0.7 | 1.2 | 0 | 2 | 3.5 | 1.5 | 0.8 | 2 | 0 | 48 | 0.016 |
| 2026-01-05 06:25 | 20 | 25 | 661 | 408 | 1 | 1.3 | 0.1 | 2 | 4 | 1.2 | 0.5 | 2 | 0 | 45 | 0.015 |
| 2026-01-05 06:30 | 26 | 26 | 595 | 394 | 1.3 | 0.9 | 0.1 | 2 | 4.2 | 1.2 | 0.4 | 2 | 0 | 52 | 0.0173 |
| 2026-01-05 06:35 | 24 | 24 | 696 | 275 | 1.1 | 1.4 | 0.1 | 2 | 4.2 | 1.2 | 0.8 | 1 | 0 | 48 | 0.016 |
| 2026-01-05 06:40 | 29 | 28 | 886 | 444 | 0.9 | 1.5 | 0.1 | 2 | 3.9 | 1.5 | 0.6 | 2 | 0 | 57 | 0.019 |
| 2026-01-05 06:45 | 29 | 24 | 648 | 324 | 0.6 | 1 | 0 | 2 | 3 | 1.2 | 0.7 | 2 | 0 | 53 | 0.0177 |
| 2026-01-05 06:50 | 26 | 22 | 736 | 281 | 0.7 | 0.9 | 0 | 2 | 4.3 | 1.6 | 0.4 | 2 | 0 | 48 | 0.016 |
| 2026-01-05 06:55 | 22 | 28 | 703 | 474 | 0.9 | 1.8 | 0.1 | 2 | 4.2 | 1.7 | 0.5 | 2 | 0 | 50 | 0.0167 |
| 2026-01-05 07:00 | 27 | 25 | 749 | 349 | 1.1 | 1.6 | 0.1 | 2 | 4.4 | 1.1 | 0.4 | 3 | 0 | 52 | 0.0173 |
| 2026-01-05 07:05 | 28 | 20 | 835 | 229 | 0.7 | 1.2 | 0 | 2 | 4 | 1.6 | 0.6 | 2 | 0 | 48 | 0.016 |
| 2026-01-05 07:10 | 31 | 21 | 946 | 351 | 1.3 | 1.1 | 0.1 | 2 | 2.9 | 1.2 | 0.5 | 2 | 0 | 52 | 0.0173 |
| 2026-01-05 07:15 | 22 | 25 | 666 | 344 | 0.8 | 1.9 | 0.1 | 2 | 4.3 | 1.2 | 0.6 | 2 | 0 | 47 | 0.0157 |
| 2026-01-05 07:20 | 29 | 19 | 757 | 261 | 0.8 | 0.9 | 0 | 2 | 3.2 | 1.5 | 0.8 | 2 | 0 | 48 | 0.016 |
| 2026-01-05 07:25 | 28 | 24 | 771 | 330 | 0.8 | 1 | 0 | 2 | 3.5 | 1.5 | 0.3 | 1 | 0 | 52 | 0.0173 |
| 2026-01-05 07:30 | 1336 | 22 | 74434 | 347 | 2.5 | 0.9 | 3.3 | 41 | 11.9 | 1.3 | 4.6 | 2 | 0 | 1358 | 0.4527 |
| 2026-01-05 07:35 | 1386 | 27 | 73315 | 318 | 1.7 | 1.1 | 2.5 | 43 | 13 | 1.2 | 4.5 | 3 | 0 | 1413 | 0.471 |
| 2026-01-05 07:40 | 1294 | 24 | 72692 | 308 | 2.6 | 1.4 | 3.4 | 40 | 12.5 | 1.3 | 4.4 | 3 | 0 | 1318 | 0.4393 |
| 2026-01-05 07:45 | 1369 | 23 | 70821 | 315 | 2.2 | 0.9 | 3 | 42 | 12.1 | 1.6 | 4.4 | 2 | 0 | 1392 | 0.464 |
| 2026-01-05 07:50 | 1390 | 27 | 79580 | 381 | 1.9 | 1 | 2.7 | 43 | 12.2 | 1.4 | 4.8 | 2 | 0 | 1417 | 0.4723 |
| 2026-01-05 07:55 | 1367 | 23 | 78554 | 361 | 2.3 | 1 | 3.1 | 42 | 11.8 | 1.3 | 4.8 | 1 | 0 | 1390 | 0.4633 |
| 2026-01-05 08:00 | 30 | 19 | 897 | 219 | 0.7 | 1.4 | 0 | 2 | 3 | 1.2 | 0.6 | 2 | 0 | 49 | 0.0163 |
| 2026-01-05 08:05 | 30 | 27 | 912 | 364 | 1.3 | 1.3 | 0.1 | 2 | 2.8 | 1.2 | 0.4 | 2 | 0 | 57 | 0.019 |
| 2026-01-05 08:10 | 28 | 23 | 747 | 261 | 0.5 | 1.8 | 0.1 | 2 | 3.8 | 1.3 | 0.7 | 3 | 0 | 51 | 0.017 |
| 2026-01-05 08:15 | 527 | 302 | 13184 | 4224 | 1 | 1 | 0.9 | 25 | 20.1 | 1.3 | 0.6 | 1 | 0 | 829 | 0.2763 |
| 2026-01-05 08:20 | 472 | 326 | 11809 | 4570 | 0.7 | 1.1 | 0.7 | 24 | 18.8 | 1.3 | 0.4 | 2 | 0 | 798 | 0.266 |
| 2026-01-05 08:25 | 486 | 332 | 12143 | 4648 | 1 | 1.7 | 1 | 25 | 19.7 | 1.1 | 0.4 | 2 | 0 | 818 | 0.2727 |
| 2026-01-05 08:30 | 410 | 339 | 10258 | 4740 | 0.7 | 1.6 | 0.9 | 23 | 19.1 | 1.2 | 0.8 | 2 | 0 | 749 | 0.2497 |
| 2026-01-05 08:35 | 493 | 252 | 12314 | 3533 | 0.7 | 1.4 | 0.7 | 23 | 19.3 | 1.7 | 0.4 | 3 | 0 | 745 | 0.2483 |
| 2026-01-05 08:40 | 517 | 283 | 12916 | 3956 | 1.2 | 1.6 | 1.1 | 24 | 18.9 | 1.3 | 0.8 | 3 | 0 | 800 | 0.2667 |
| 2026-01-05 08:45 | 23 | 24 | 505 | 282 | 0.6 | 1.6 | 0.1 | 2 | 3.8 | 1.6 | 0.6 | 2 | 0 | 47 | 0.0157 |
| 2026-01-05 08:50 | 19 | 20 | 626 | 219 | 1 | 1.3 | 0 | 2 | 4 | 1.3 | 0.7 | 1 | 0 | 39 | 0.013 |
| 2026-01-05 08:55 | 27 | 24 | 778 | 282 | 1.3 | 1.7 | 0.1 | 2 | 3.6 | 1.5 | 0.6 | 3 | 0 | 51 | 0.017 |
| 2026-01-05 09:00 | 31 | 28 | 806 | 325 | 1.3 | 1.3 | 0.1 | 2 | 3.9 | 1.7 | 0.6 | 2 | 0 | 59 | 0.0197 |
| 2026-01-05 09:05 | 31 | 19 | 922 | 297 | 0.9 | 1.2 | 0.1 | 2 | 3.3 | 1.4 | 0.4 | 2 | 0 | 50 | 0.0167 |
| 2026-01-05 09:10 | 28 | 23 | 919 | 360 | 0.9 | 1 | 0 | 2 | 2.8 | 1.1 | 0.8 | 2 | 0 | 51 | 0.017 |
| 2026-01-05 09:15 | 31 | 27 | 923 | 446 | 1.1 | 0.8 | 0.1 | 2 | 3.5 | 1.2 | 0.5 | 3 | 0 | 58 | 0.0193 |
| 2026-01-05 09:20 | 31 | 20 | 807 | 317 | 1 | 1.7 | 0.1 | 2 | 3.5 | 1.4 | 0.6 | 1 | 0 | 51 | 0.017 |
| 2026-01-05 09:25 | 28 | 25 | 736 | 414 | 0.8 | 1.1 | 0 | 2 | 2.9 | 1.6 | 0.8 | 2 | 0 | 53 | 0.0177 |
| 2026-01-05 09:30 | 29 | 22 | 767 | 310 | 0.7 | 1.4 | 0.1 | 2 | 3.1 | 1.2 | 0.7 | 3 | 0 | 51 | 0.017 |
| 2026-01-05 09:35 | 30 | 27 | 948 | 324 | 1.1 | 1 | 0.1 | 2 | 3.2 | 1.5 | 0.8 | 3 | 0 | 57 | 0.019 |
| 2026-01-05 09:40 | 31 | 19 | 948 | 250 | 0.8 | 1.4 | 0.1 | 2 | 3.2 | 1.6 | 0.4 | 1 | 0 | 50 | 0.0167 |
| 2026-01-05 09:45 | 26 | 20 | 640 | 279 | 0.7 | 1.2 | 0 | 2 | 3.2 | 1.4 | 0.4 | 2 | 0 | 46 | 0.0153 |
| 2026-01-05 09:50 | 19 | 22 | 478 | 325 | 1.2 | 1.4 | 0.1 | 2 | 2.9 | 1.2 | 0.5 | 3 | 0 | 41 | 0.0137 |
| 2026-01-05 09:55 | 22 | 20 | 502 | 273 | 1.1 | 1.8 | 0.1 | 2 | 3.6 | 1.2 | 0.4 | 2 | 0 | 42 | 0.014 |
| 2026-01-05 10:00 | 28 | 21 | 810 | 247 | 0.6 | 1.5 | 0 | 2 | 4.1 | 1.4 | 0.8 | 1 | 0 | 49 | 0.0163 |
| 2026-01-05 10:05 | 19 | 25 | 435 | 306 | 0.9 | 1.4 | 0.1 | 2 | 3.7 | 1.4 | 0.3 | 3 | 0 | 44 | 0.0147 |
| 2026-01-05 10:10 | 26 | 29 | 763 | 421 | 0.7 | 1.2 | 0.1 | 2 | 4.1 | 1.5 | 0.4 | 3 | 0 | 55 | 0.0183 |
| 2026-01-05 10:15 | 32 | 23 | 964 | 325 | 0.8 | 1.3 | 0.1 | 2 | 4.3 | 1.3 | 0.6 | 1 | 0 | 55 | 0.0183 |
| 2026-01-05 10:20 | 33 | 25 | 818 | 399 | 1.1 | 1.3 | 0.1 | 2 | 3 | 1.4 | 0.5 | 1 | 0 | 58 | 0.0193 |
| 2026-01-05 10:25 | 25 | 24 | 541 | 396 | 0.9 | 1.6 | 0.1 | 2 | 4 | 1.3 | 0.7 | 2 | 0 | 49 | 0.0163 |
| 2026-01-05 10:30 | 30 | 23 | 718 | 342 | 1.2 | 1.7 | 0.1 | 2 | 2.9 | 1.7 | 0.6 | 2 | 0 | 53 | 0.0177 |
| 2026-01-05 10:35 | 31 | 25 | 1043 | 309 | 1.1 | 1.6 | 0.1 | 2 | 2.9 | 1.6 | 0.4 | 2 | 0 | 56 | 0.0187 |
| 2026-01-05 10:40 | 24 | 20 | 641 | 233 | 0.8 | 1 | 0 | 2 | 3.7 | 1.4 | 0.4 | 2 | 0 | 44 | 0.0147 |

… (5,122 more rows and more columns in the original file)

**Sheet: Data - outside checks**

| Outside check of bid.bidblackland.com/health/db, every 5 minutes, 2025-10-06 to 2026-01-23 UTC |   |   |   |   |
|---|---|---|---|---|
| CheckPost, not Llano Ridge. Each check writes a row to our database and reads it back; it gives up after 10 s. Exported in Central time, converted here (UTC-5 to 2025-11-02, then UTC-6). Slow = over 1,000 ms, a timeout or an error. |   |   |   |   |
| Checked at (UTC) | Checked at (Central) | Result | Time (ms) | Slow (1 = yes) |
| 2025-10-06 05:02 | 2025-10-06 00:02 | 200 | 178 | 0 |
| 2025-10-06 05:07 | 2025-10-06 00:07 | 200 | 180 | 0 |
| 2025-10-06 05:12 | 2025-10-06 00:12 | 200 | 226 | 0 |
| 2025-10-06 05:17 | 2025-10-06 00:17 | 200 | 211 | 0 |
| 2025-10-06 05:22 | 2025-10-06 00:22 | 200 | 203 | 0 |
| 2025-10-06 05:27 | 2025-10-06 00:27 | 200 | 203 | 0 |
| 2025-10-06 05:32 | 2025-10-06 00:32 | 200 | 215 | 0 |
| 2025-10-06 05:37 | 2025-10-06 00:37 | 200 | 190 | 0 |
| 2025-10-06 05:42 | 2025-10-06 00:42 | 200 | 176 | 0 |
| 2025-10-06 05:47 | 2025-10-06 00:47 | 200 | 192 | 0 |
| 2025-10-06 05:52 | 2025-10-06 00:52 | 200 | 172 | 0 |
| 2025-10-06 05:57 | 2025-10-06 00:57 | 200 | 234 | 0 |
| 2025-10-06 06:02 | 2025-10-06 01:02 | 200 | 238 | 0 |
| 2025-10-06 06:07 | 2025-10-06 01:07 | 200 | 221 | 0 |
| 2025-10-06 06:12 | 2025-10-06 01:12 | 200 | 189 | 0 |
| 2025-10-06 06:17 | 2025-10-06 01:17 | 200 | 191 | 0 |
| 2025-10-06 06:22 | 2025-10-06 01:22 | 200 | 168 | 0 |
| 2025-10-06 06:27 | 2025-10-06 01:27 | 200 | 212 | 0 |
| 2025-10-06 06:32 | 2025-10-06 01:32 | 200 | 241 | 0 |
| 2025-10-06 06:37 | 2025-10-06 01:37 | 200 | 219 | 0 |
| 2025-10-06 06:42 | 2025-10-06 01:42 | 200 | 249 | 0 |
| 2025-10-06 06:47 | 2025-10-06 01:47 | 200 | 237 | 0 |
| 2025-10-06 06:52 | 2025-10-06 01:52 | 200 | 256 | 0 |
| 2025-10-06 06:57 | 2025-10-06 01:57 | 200 | 214 | 0 |
| 2025-10-06 07:02 | 2025-10-06 02:02 | 200 | 196 | 0 |
| 2025-10-06 07:07 | 2025-10-06 02:07 | 200 | 220 | 0 |
| 2025-10-06 07:12 | 2025-10-06 02:12 | 200 | 174 | 0 |
| 2025-10-06 07:17 | 2025-10-06 02:17 | 200 | 210 | 0 |
| 2025-10-06 07:22 | 2025-10-06 02:22 | 200 | 177 | 0 |
| 2025-10-06 07:27 | 2025-10-06 02:27 | 200 | 174 | 0 |
| 2025-10-06 07:32 | 2025-10-06 02:32 | 200 | 211 | 0 |
| 2025-10-06 07:37 | 2025-10-06 02:37 | 200 | 207 | 0 |
| 2025-10-06 07:42 | 2025-10-06 02:42 | 200 | 178 | 0 |
| 2025-10-06 07:47 | 2025-10-06 02:47 | 200 | 193 | 0 |
| 2025-10-06 07:52 | 2025-10-06 02:52 | 200 | 181 | 0 |
| 2025-10-06 07:57 | 2025-10-06 02:57 | 200 | 199 | 0 |
| 2025-10-06 08:02 | 2025-10-06 03:02 | 200 | 190 | 0 |
| 2025-10-06 08:07 | 2025-10-06 03:07 | 200 | 211 | 0 |
| 2025-10-06 08:12 | 2025-10-06 03:12 | 200 | 239 | 0 |
| 2025-10-06 08:17 | 2025-10-06 03:17 | 200 | 208 | 0 |
| 2025-10-06 08:22 | 2025-10-06 03:22 | 200 | 173 | 0 |
| 2025-10-06 08:27 | 2025-10-06 03:27 | 200 | 237 | 0 |
| 2025-10-06 08:32 | 2025-10-06 03:32 | 200 | 209 | 0 |
| 2025-10-06 08:37 | 2025-10-06 03:37 | 200 | 195 | 0 |
| 2025-10-06 08:42 | 2025-10-06 03:42 | 200 | 202 | 0 |
| 2025-10-06 08:47 | 2025-10-06 03:47 | 200 | 222 | 0 |
| 2025-10-06 08:52 | 2025-10-06 03:52 | 200 | 167 | 0 |
| 2025-10-06 08:57 | 2025-10-06 03:57 | 200 | 203 | 0 |
| 2025-10-06 09:02 | 2025-10-06 04:02 | 200 | 216 | 0 |
| 2025-10-06 09:07 | 2025-10-06 04:07 | 200 | 178 | 0 |
| 2025-10-06 09:12 | 2025-10-06 04:12 | 200 | 185 | 0 |
| 2025-10-06 09:17 | 2025-10-06 04:17 | 200 | 177 | 0 |
| 2025-10-06 09:22 | 2025-10-06 04:22 | 200 | 189 | 0 |
| 2025-10-06 09:27 | 2025-10-06 04:27 | 200 | 183 | 0 |
| 2025-10-06 09:32 | 2025-10-06 04:32 | 200 | 161 | 0 |
| 2025-10-06 09:37 | 2025-10-06 04:37 | 200 | 206 | 0 |
| 2025-10-06 09:42 | 2025-10-06 04:42 | 200 | 223 | 0 |

… (31,347 more rows in the original file)

## LRH-48213\_Reply\_to\_Llano\_Ridge.docx

[Open the file](output/LRH-48213_Reply_to_Llano_Ridge.docx) · Word document, 40 KB

January 23, 2026. To Jason Walsh, for Platform Engineering. Copies: Jacob Henderson, Gerald White.  
Server MV8-DAL-20417, volume vol-7c41e, hypervisor hv-dal-11, backup group C. Attached: LRH-48213_Evidence.xlsx.

Jason,

Please pass this to Platform Engineering today and raise the ticket to P2. Our largest sale starts closing at **2026‑01‑30 01:00 UTC** (Thursday, January 29, 7:00 PM Central).

The sale-night errors come from your image backup. Group C starts at 01:00 UTC. Since the clocks changed on November 2 that is 7:00 PM Central, the minute our lots begin to close. While the run is on, average write latency on our volume goes from under 2 ms to more than 500 ms, and about one bid in four fails. With no run on, none do.

#### What we need from you

|     | **Request**                                                                                     | **Details**                                                                                                                                                                                                                                                                                                                | **Confirm by**                                       |
|-----|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| 1   | **Move the server to backup group G** (09:00 UTC)                                               | Second choice: H (11:00 UTC). Please do not use A, B, D, E or F: they fall in our bidding hours or on top of our own night jobs. This is our one free change for the year. Under section 7.2, a request received before 5:00 PM Central today is carried out in the 06:00 to 08:00 UTC window on **Thursday, January 29**. | Mon Jan 26, noon Central: date, group and hypervisor |
| 2   | **Hold the run due 2026-01-28 01:00 UTC**                                                       | Tuesday evening's sale.                                                                                                                                                                                                                                                                                                    | Mon Jan 26, noon Central                             |
| 3   | **Hold the run due 2026-01-30 01:00 UTC**                                                       | The large sale. Please place this hold even though the move is booked. If the move is done by then the hold has nothing to act on; please do not apply it to the group G run at 09:00 UTC. The run due 2026-01-29 01:00 UTC should go ahead.                                                                               | Mon Jan 26, noon Central                             |
| 4   | **Apply a service credit of \$413.40**                                                          | December and January, 30% of \$689.00 each. Basis below.                                                                                                                                                                                                                                                                   | Next invoice                                         |
| 5   | **Send the hypervisor latency records** for vol-7c41e, 2025-12-24 00:00 to 2026-01-23 02:00 UTC | Please save them now, before the 60-day limit, and tell us why an image run delays writes this much. Moving the run protects our sales but does not cure the delay.                                                                                                                                                        | Fri Feb 6                                            |
| 6   | **Keep the ticket open** and add a contact                                                      | Please do not close it on Monday. Add webdev@bidblackland.com as our second technical contact.                                                                                                                                                                                                                             | Today                                                |

Please make no plan change on January 28. We are not taking the MV-16: it would keep the same backup group, so the run would still start as our lots close.

#### What we found

First 45 minutes of each closing, from your edge export and the node agent. "Failed" means the bidder got a 502 or 504.

| **Window start (UTC)** | **Image backup**                | **Bids** | **Failed** | **Average write latency** | **Most of IOPS ceiling used** | **PHP workers busy (of 40)** |
|------------------------|---------------------------------|----------|------------|---------------------------|-------------------------------|------------------------------|
| 2026-01-07 01:00       | running                         | 356      | 94         | 515 ms                    | 5%                            | 40                           |
| 2026-01-14 01:00       | running                         | 323      | 95         | 517 ms                    | 5%                            | 40                           |
| 2026-01-16 01:00       | running                         | 376      | 106        | 471 ms                    | 6%                            | 40                           |
| 2026-01-21 01:00       | running                         | 383      | 100        | 587 ms                    | 5%                            | 40                           |
| 2026-01-23 01:00       | running                         | 348      | 82         | 530 ms                    | 6%                            | 40                           |
| 2026-01-09 01:00       | **skipped** (pbs-dal-02 locked) | 562      | **0**      | 1.5 ms                    | 19%                           | 18                           |
| 2026-01-10 19:00       | none due (afternoon sale)       | 612      | **0**      | 1.3 ms                    | 19%                           | 19                           |

**What visitors see.** Of the 477 failed bids, 340 waited 30 seconds for a 504 and 137 got an immediate 502. Examples: 71e8149b52fc63f2 (504, 2026-01-21 01:11:07), faa6da5a03d85585 (502, 01:11:19), fab205ad941c38f4 (504, 2026-01-23 01:10:51), 1088e7e7f40f81ed (502, 01:13:58).

**It is every night, not only sale nights.** On the 12 evenings without a sale, write latency during the run still averaged 257 ms with the volume under 4% of its ceiling. With few bidders on the site, nobody noticed. On January 18 the run queued until 02:31 UTC and the delay moved with it.

**It goes back to before November.** Our outside check writes to the database every 5 minutes. Since October 7 it was slow on 898 of 921 checks made during your 107 completed runs. At all other times it was slow 16 times in about 30,500: 11 were our own job on January 14 and 5 your maintenance on January 11. In October the run fell at 8:00 PM Central, after our last lot closes.

#### Points already raised on the ticket

- **IOPS ceiling, January 14.** You were right. From 20:05 to 21:00 UTC we ran a full re-index by day and hit the ceiling. That was ours, is not in the credit request, and is not what happens on sale nights.

- **PHP workers.** The log lines are real, but the workers are full because they are waiting on the disk. Two clean sales needed 19 at most. At about 119 MB each, 150 would need some 17 GB on a 16 GB server, and our database allows 100 connections. We are staying at 40.

- **Healthy pool and 100% uptime.** A 24-hour average across the pool will not show 45 minutes on one volume. The uptime check loads the home page; it does not save a bid.

- **Network.** The bidder's trace is in the workbook. Hop 6 leaves 68.5% of probes to itself unanswered, but hops 7 and 8 beyond it lose nothing, so we do not read it as a fault. No action needed.

- **Occasional 502s in quiet hours (31 since January 5).** Ours. Our nginx closes idle connections at 20 s and your edge reuses them for up to 75 s. We are raising our setting to 90 s.

#### Service credit request

We request credit under sections 2.2 to 2.5 of the Service Level Schedule for intervals at or above 20 ms, starting at these times (UTC), all dated within the last 30 days:

| **Month**     | **Dates and times relied on**                                                         | **Degraded time** | **Credit**    |
|---------------|---------------------------------------------------------------------------------------|-------------------|---------------|
| December 2025 | Nightly from 01:00, Dec 24 to 31 (8 runs)                                             | 360 min           | 30%: \$206.70 |
| January 2026  | Nightly from 01:00, Jan 1 to 8, 10 to 17 and 19 to 23; from 02:30 on Jan 18 (22 runs) | 1,020 min         | 30%: \$206.70 |

January 6 to 23 is measured by the node agent: 780 minutes, over the 360-minute line by itself. The panel keeps 18 days, so December 24 to January 5 is counted from your job report; the same count matches the node agent on all 17 runs where both exist. In the measured runs we used no more than 7% of the IOPS ceiling, and none of the runs fell in announced maintenance. First and last intervals for every run are in the "Credit claim" sheet.

**Contact for this ticket:** Web Developer, Blackland Kitchen & Fixture Auctions, webdev@bidblackland.com. Please copy Gerald and me.

Thank you,

Judith Spencer  
Owner, Blackland Kitchen & Fixture Auctions

## Note\_to\_Judith\_Bidding\_Site\_and\_Casa\_Linda.docx

[Open the file](output/Note_to_Judith_Bidding_Site_and_Casa_Linda.docx) · Word document, 40 KB

For Judith, from the Web Developer. January 23, 2026. Internal: please do not forward to Llano Ridge.

**The reply to Llano Ridge has to reach them before 5:00 PM today.** Then their fix lands early Thursday, before Casa Linda. After 5:00 it lands on Friday, the morning after. Waiting until tomorrow could also cost \$68.90 of the refund.

#### What is happening

Llano Ridge copies our whole server every night. For about 45 minutes, saving anything on the site, such as a bid, takes hundreds of times longer than normal. The copy runs on a clock that ignores daylight saving. Until November 2 it started at 8:00 PM, after our last lot. Since then it has started at 7:00, just as lots begin to close.

On the five January sale nights when it ran, 477 of 1,786 closing bids got an error, about one in four. On January 8 the copy was skipped and no bids failed. None failed on Saturday the 10th either, our busiest sale since at least October.

So Gerald is right about sale nights. Two smaller problems are ours: one or two bids a day failing on quiet days (a setting we changed November 14), and the slow afternoon of January 14 (a big re-index we ran at 2:00 PM).

#### Your questions

**The bigger server: no, do not sign.** The nightly copy would still start at 7:00. It costs \$459 more a month and starts a new 24-month contract, \$27,552 for the server alone; the current one ends in March 2027. On the 10th we used less than half of the server we have.

**Closing at 8:00: no.** It would help for six weeks. On March 8 the clocks change and the copy moves back to 8:00, right on top of us again. The reply asks Llano Ridge to move it to 3:00 AM (4:00 in summer), which works all year with sales at 7:00.

**The mixer goes to Emma Hunt, paddle 1187, at \$1,450.** Her bid reached us at 7:14 PM Tuesday and was saved at 7:15, even though she saw an error. Paddle 1311 is next at \$1,400. Our files do not show the exact closing time for lot 2261, but neighboring lots were still taking bids after 7:20. Before Ebony calls anyone, she should check whose card was charged Tuesday night. If it was 1311, refund him first.

**What Ebony can tell the three bidders** (without saying who the other bidders were):

| **Bidder**              | **Was the bid saved?**                    | **What to say**                                                                                                                           |
|-------------------------|-------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| Emma Hunt, 1187         | **Yes.** \$1,450, lot 2261                | The error was on our end. Your bid was saved, it was the highest, and the mixer is yours.                                                 |
| Terry Russell, 1043     | **No.** \$425, lot 2096, Jan 14, 2:33 PM  | We are sorry, it did not take. Our site was overloaded by our own maintenance. The cooler sold to another bidder on January 15 for \$425. |
| Jacqueline Wilson, 1262 | **No.** \$375, lot 2204, Jan 16, 10:42 AM | We are sorry, it never reached us, because of a setting on our side. The stools sold to another bidder on January 20 for \$265.           |

Both lost bids were our doing, so any goodwill gesture is your call. There are others like Emma: on those five nights 201 bids were saved although the bidder saw an error, and 65 of them won the lot. Another 276 were lost. I can give Ebony the list.

**Money back: \$413.40.** The contract allows at most 30% of the \$689 server fee per month, and only for the last 30 days. That is \$206.70 each for December and January. December sits exactly on the line, so they may allow only \$137.80 for it (\$344.50 in all). November is too old to claim. You could ask Jacob for it as a favor, another \$206.70, but I would wait until the copy has moved. I kept it out of the ticket. Asking every month also matters: if they miss the standard in three months out of six and we asked for a credit each time, we can leave without charge.

**Ravi's test** is in the workbook, with his client's details removed. It is not the cause. The router he points to ignores many test messages, but everything beyond it arrives with no loss. Please have Ebony thank him.

#### What we fix on our side

| **When**                     | **What**                                                                                                                                                                                        |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sat Jan 24, early            | Put the November 14 setting back (Gerald and I; a few seconds, no sale on). This stops the odd failed bid on quiet days.                                                                        |
| From today                   | No re-indexing or manual backups between 6:00 AM and midnight. PHP workers stay at 40; the 150 Llano Ridge suggested would run the server out of memory.                                        |
| Wed Jan 28, noon             | Freeze the site: no changes until Casa Linda is invoiced.                                                                                                                                       |
| Thu Jan 29, about 10:00 PM   | Gerald starts the card run by hand once the last lot closes, and switches off the 11:15 one for that night so no card is charged twice. He and I check beforehand that it is safe to run early. |
| Fri Jan 30                   | Change the database password and the card and backup keys. They are written out in the server settings file in our folder, so that file must never go to Llano Ridge.                           |
| Week of Feb 2                | Change the error page so a slow bid ends with a clear "saved" or "not saved".                                                                                                                   |
| Before Mar 8, only if needed | If Llano Ridge gives us our second choice, 5:00 AM, move the morning "closing today" email later. Otherwise the copy would slow it down once the clocks change.                                 |

#### What could still go wrong on the 29th

- **Llano Ridge does not act.** The reply asks for two things, the move and a one-night hold on Thursday's copy. Either one protects the sale. I will chase at noon Monday. If neither is confirmed by noon Wednesday, Gerald places the hold himself in their control panel, which their guide allows. Last resort: start closing at 8:00 that one night and finish at 10:40. You would need to decide that on Wednesday so bidders get a day's notice.

- **The hold does not work.** Tuesday's sale is our test, because its copy is on hold too. If bids are slow at 7:05 on Tuesday, we have two days to act. Holding the copies means two missed nightly backups, but our own database backup still runs at 1:30 each morning.

- **The crowd.** 1,140 are registered; our biggest crowd since October was 702. Scaling up from that night, we would use about 31 of 40 workers and two thirds of the processor. That should hold, but it is an estimate, and a late rush of sign-ups would eat the margin. I will watch it all evening.

- **The card run.** It takes about 50 minutes for a normal sale and has never faced 612 lots. The bank cuts off at 12:30 AM, hence the early start.

- **Anything else on the night.** I open an emergency ticket (answered in 15 minutes, day or night) and you extend the closing times. Please keep your phone on.
