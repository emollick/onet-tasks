# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SQLPROD01\_options\_workbook.xlsx

[Open the file](output/SQLPROD01_options_workbook.xlsx) · Excel workbook, 99 KB

**Sheet: Summary**

| SQLPROD01 review: every option on the busiest night, and what it costs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All figures on this sheet are live links to the sheets behind it. Change the cells in blue on "Inputs" and everything moves. |   |   |   |   |   |   |   |   |   |   |
|   | Busiest night of 2028, order lines | 88183.1 |   |   |   |   |   |   |   |   |
|   | Minutes available, 7:00 to 9:30 p.m. | 150 |   |   |   |   |   |   |   |   |
|   | Capital limit / running-cost limit | 90000 | 12000 |   |   |   |   |   |   |   |
| ID | Option | Busiest night, min | Last wave out, 2028 | Last wave out, 2026 | Handhelds synced | Purchase before tax | Purchase, upper limit | Running cost change a year | 3-year cost over budget | Meets every requirement? |
| A | Do nothing | 297.929 | 23:57 | 23:43 | 08:38 | 0 | 0 | 0 | 0 | No |
| B | Two settings changes, buy nothing | 199.448 | 22:19 | 22:10 | 07:02 | 0 | 0 | 0 | 0 | No |
| C | RECOMMENDED: settings + two fast-clock hosts | 142.269 | 21:22 | 21:16 | 06:59 | 84532 | 89603.9 | 0 | 89603.9 | YES |
| C1 | Settings + one fast-clock host, old host as spare | 142.269 | 21:22 | 21:16 | 06:59 | 46716 | 49519 | 0 | 49519 | YES |
| D1 | Byrd option 2 as designed, both hosts in Richmond | 121.817 | 21:01 | 20:57 | 06:59 | 96032 | 101794 | 0 | 101794 | No |
| D2 | Byrd option 2 as designed, one host in Ashburn | 171.882 | 21:51 | 21:44 | 06:59 | 96032 | 101794 | 0 | 101794 | No |
| E1 | Byrd option 1 as quoted: large hosts + Enterprise | 223.391 | 22:43 | 22:32 | 07:01 | 304352 | 322613 | 22360 | 389693 | No |
| E2 | Byrd option 1 + the RouteOps replication change | 167.21 | 21:47 | 21:39 | 07:01 | 304352 | 322613 | 22360 | 389693 | No |
| F1 | Corvane F40 as quoted, no partner | 222.778 | 22:42 | 22:32 | 08:38 | 161400 | 171084 | 0 | 171084 | No |
| F2 | Corvane F40 + F20 in Ashburn, kept in step | 279.421 | 23:39 | 23:25 | 08:38 | 222700 | 236062 | 0 | 236062 | No |
| F3 | Corvane F40 + F20 + both settings changes | 180.94 | 22:00 | 21:52 | 07:02 | 222700 | 236062 | 0 | 236062 | No |
| G | Memory only, hosts to 1 TB and VM to 512 GB | 297.929 | 23:57 | 23:43 | 08:38 | 11400 | 12084 | 0 | 12084 | No |
| H | Azure VM | 166.216 | 21:46 | 21:38 | 07:00 | 38000 | 38000 | 95672 | 325016 | No |
| "Upper limit" adds 6% sales tax to every purchase line. The recommended purchase is inside \$90,000 even then. |   |   |   |   |   |   |   |   |   |   |
| C1 also meets the list, but only while its single new host is working. With that host down, the busiest night finishes when row B does. |   |   |   |   |   |   |   |   |   |   |
| 3-year cost is on top of what is already budgeted. SQL Server SA at \$7,888 a year is in the budget now and has to be renewed by June 30. |   |   |   |   |   |   |   |   |   |   |
| Where to look: Feb4 night = what is slow now. Options = the arithmetic. Scorecard = pass or fail with reasons. Cost = every quoted line. Sensitivity = what would break it. Checks = how well the arithmetic matches real nights. |   |   |   |   |   |   |   |   |   |   |
| Assumed rather than measured (see Inputs): sales tax, NVMe read and rack-to-rack commit speed, Enterprise reads of zero, one unhurried handheld sync of 17 minutes. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = typed in, with its source. Everything else in the workbook is a formula or raw data from the folder. |   |   |   |
| Input | Value | Unit | Source |
| Deadlines and schedule |   |   |   |
| Night Release start after cutover | 19:00 |   | Blue Slate plan v6 section 3: Shenandoah contract holds the cutoff at 6:45 p.m. to Dec 2028, so one run starts at 7:00 |
| Last wave out by | 21:30 |   | Terry Medina, Feb 19. Also the Teamsters start time in plan v6 section 3 |
| Last wave out by, when running from Ashburn | 23:30 |   | IT-STD-014 section 3 |
| Minutes available | 150 | min | Due minus start |
| Volume |   |   |   |
| Growth in order lines per year | 0.03 |   | Blue Slate plan v6 section 4, compounding from 2025 actuals, through 2028 |
| Depots after cutover | 3 |   | Blue Slate plan v6 section 2: Richmond, Chesapeake, Harrisonburg |
| Route solve, minutes per depot | 13.175 | min | Feb 4 run, 2 depots. Solver setting 12 min + about 1 min load and write-back. Solved one after another (support matrix section 3) |
| PRICE\_WORKERS | 8 |   | Support matrix section 6; 8 is the maximum |
| SQLPROD01 today |   |   |   |
| Processors SQL Server is using now | 4 |   | Diag pack, dm\_os\_schedulers: 4 VISIBLE ONLINE, 12 OFFLINE. The VM presents 16 sockets of 1 core; Standard edition uses at most 4 sockets |
| Processors SQL Server would use at 2 sockets x 8 cores | 16 |   | Same limit: 4 sockets or 24 cores, whichever is less. Confirmed by Corvane Appendix A, 2 x 8 on the same host type, 16 schedulers online |
| Log commit, RouteOps and OrderHub kept in step with Ashburn | 4.02 | ms | Infra notes, HS4200 latency on SQL01-LOG, 18:00-21:30. Session capture gives the same |
| of which local write | 0.92 | ms | Same |
| of which waiting for Ashburn to acknowledge | 3.1 | ms | Same. The circuit round trip alone is 2.94 ms and no faster path is on offer |
| Average data read during Night Release | 6.2 | ms | Diag pack waits, 18:15-21:15 |
| OrderHub log writes during Night Release | 5200 | writes | Diag pack File stats, 21:15 minus 18:15 |
| RouteOps log writes during Night Release | 632154 | writes | Same |
| Share of commits that stay in step with Ashburn after the split | 0.0082 |   | OrderHub must stay at zero loss, so its few writes keep the 4.02 ms |
| Storage speeds quoted or measured |   |   |   |
| Corvane F40 local log write | 0.35 | ms | CVQ-26-01188, lab, replication not installed |
| Corvane F40 data read during Night Release | 0.5 | ms | Same |
| NVMe local log write | 0.1 | ms | BST-4471 option 2, vendor bench |
| NVMe data read | 0.1 | ms | ASSUMPTION, not quoted. Deliberately favorable to the NVMe option |
| NVMe commit, both hosts in Richmond | 0.3 | ms | ASSUMPTION: local write, network hop in the rack, second write |
| Round trip Richmond to Ashburn | 2.94 | ms | Infra notes, ping average |
| Azure log write | 1.15 | ms | BST-4471 option 3, without the second zone copy |
| Azure data read | 1.9 | ms | Same |
| Enterprise edition data read | 0 | ms | ASSUMPTION: all of RouteOps in memory. Best case for that option |
| Continuity |   |   |   |
| Replication interval to set for RouteOps | 5 | min | Infra notes: HS4200 allows 5 to 1440 min |
| Worst-case RouteOps loss at that interval | 10 | min | Infra notes: worst lag is two periods |
| RouteOps loss allowed | 15 | min | IT-STD-014 rev 3 section 2 (was zero until August 2024) |
| Morning |   |   |   |
| Handhelds today | 96 |   | Diag pack, Handheld sync |
| Handhelds after cutover | 137 |   | Blue Slate plan v6 section 2; expected to stay at 137 |
| Processor seconds used 5:30 to 8:00 on Feb 4 | 31680 | sec | Diag pack, Query Store total |
| Reps start syncing | 05:30 |   | Blue Slate plan v6 section 5 |
| Last rep starts | 06:45 |   | Same. On Feb 4, 11 devices started in the 6:45 to 7:00 interval, later than the plan assumes |
| One device's sync when it is not queueing, upper limit | 17 | min | Handheld sync tab: the first device to finish on Feb 4. It already shared the server, so the true figure is probably lower. One data point |
| Everyone synced by | 07:00 |   | Terry Medina; plan v6 section 5 |
| Money and dates |   |   |   |
| Capital available, all in | 90000 | \$ | Janice Gray, Feb 19 |
| Increase in running cost available, per year | 12000 | \$ | Janice Gray, Feb 19 |
| Sales tax, upper limit | 0.06 |   | ASSUMPTION: 6.0% Richmond-area rate applied to every line. Quotes exclude tax. Services and downloads may be exempt, so the bill should be lower |
| Years counted | 3 |   | Requested |
| Purchase order out | 2026-03-06 |   | My planning date |
| Corvane order signed | 2026-02-27 |   | Last day of the promotional price |
| New platform must be carrying production by | 2026-05-17 |   | Sunday before Memorial Day week, the first week settings alone cannot carry |

**Sheet: Feb4 night**

| Where the minutes went on Wednesday, February 4 (49,806 lines) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From "NR session capture" in the diag pack. Each step is processor time + waiting for commits + waiting for reads + waiting for a processor. |   |   |   |   |   |   |   |   |   |   |   |
| Order lines that night |   | 49806 |   |   |   |   |   |   |   |   |   |
| Step | Sessions | Elapsed, sec | Processor, sec per session | Commits per session | Commit wait, sec | Read wait, sec | Processor queue, sec | Explained, sec | Elapsed, min | Commit wait, % of step | Unexplained |
| 10 Import/close orders | 1 | 448 | 298.836 | 49 | 0.196 | 147.923 | 0.328 | 447.283 | 7.4667 | 0.0004 | 0.0016 |
| 20 Allocate | 1 | 4093 | 2191.46 | 448254 | 1801.98 | 98.615 | 2.41 | 4094.47 | 68.2167 | 0.4403 | -0.0004 |
| 30 Price &amp; excise | 8 | 2787 | 1344.76 | 1557 | 6.28 | 2.48 | 1433.14 | 2786.66 | 46.45 | 0.0023 | 0.0001 |
| 40 Route solve | 1 | 1581 | 5.31 | 0 | 0 | 0 | 0 | solver time | 26.35 | 0 | n/a |
| 50 Pick release | 1 | 1428 | 697.284 | 169340 | 680.746 | 49.307 | 0.767 | 1428.1 | 23.8 | 0.4767 | -0.0001 |
| Total |   |   |   | 630099 | 2489.2 | 298.325 |   |   | 172.283 |   |   |
| Average commit wait, ms |   | 4.0203 |   |   |   |   |   |   |   |   |   |
| Extra time lost when 8 sessions share 4 processors |   | 1.033 | Measured step 30 time against processor time alone. Applied only where sessions outnumber processors. |   |   |   |   |   |   |   |   |
| Commits per order line, Allocate |   | 9 |   |   |   |   |   |   |   |   |   |
| Allocate runs as one session and waits for each commit before the next, so it cannot be sped up by more processors, only by a faster one or a shorter commit. |   |   |   |   |   |   |   |   |   |   |   |
| Price runs as 8 sessions on 4 processors, so each one spends about half its time waiting its turn. |   |   |   |   |   |   |   |   |   |   |   |
| Commit waits are counted once each; "Commits per session" for step 30 is per worker. |   |   |   |   |   |   |   |   |   |   |   |
| Raw capture (copied from the diag pack) |   |   |   |   |   |   |   |   |   |   |   |
| step | session\_id | elapsed\_ms | cpu\_time\_ms | wait\_type | waiting\_tasks\_count | wait\_time\_ms | signal\_wait\_time\_ms |   |   |   |   |
| 10 Import/close orders | 87 | 448000 | 298836 | WRITELOG | 49 | 196 | 2 |   |   |   |   |
| 10 Import/close orders | 87 | 448000 | 298836 | PAGEIOLATCH\_SH | 24099 | 147923 | 1195 |   |   |   |   |
| 10 Import/close orders | 87 | 448000 | 298836 | SOS\_SCHEDULER\_YIELD | 71151 | 328 | 328 |   |   |   |   |
| 20 Allocate | 91 | 4093000 | 2191464 | WRITELOG | 448254 | 1801981 | 26895 |   |   |   |   |
| 20 Allocate | 91 | 4093000 | 2191464 | PAGEIOLATCH\_SH | 16066 | 98615 | 796 |   |   |   |   |
| 20 Allocate | 91 | 4093000 | 2191464 | SOS\_SCHEDULER\_YIELD | 521777 | 2410 | 2410 |   |   |   |   |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | SOS\_SCHEDULER\_YIELD | 325876 | 1441808 | 1441308 |   |   |   |   |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 101 | 2787000 | 1336092 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | SOS\_SCHEDULER\_YIELD | 333723 | 1409635 | 1409135 |   |   |   |   |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 102 | 2787000 | 1368265 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | SOS\_SCHEDULER\_YIELD | 324170 | 1448801 | 1448301 |   |   |   |   |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 103 | 2787000 | 1329099 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | SOS\_SCHEDULER\_YIELD | 328385 | 1431518 | 1431018 |   |   |   |   |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 104 | 2787000 | 1346382 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | SOS\_SCHEDULER\_YIELD | 330837 | 1421467 | 1420967 |   |   |   |   |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 105 | 2787000 | 1356433 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | SOS\_SCHEDULER\_YIELD | 321755 | 1458704 | 1458204 |   |   |   |   |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 106 | 2787000 | 1319196 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | SOS\_SCHEDULER\_YIELD | 329932 | 1425178 | 1424678 |   |   |   |   |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 107 | 2787000 | 1352722 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | SOS\_SCHEDULER\_YIELD | 329244 | 1427999 | 1427499 |   |   |   |   |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | WRITELOG | 1557 | 6280 | 90 |   |   |   |   |
| 30 Price &amp; excise | 108 | 2787000 | 1349901 | PAGEIOLATCH\_SH | 398 | 2480 | 20 |   |   |   |   |
| 40 Route solve | 98 | 1581000 | 5310 | ASYNC\_NETWORK\_IO | 2212 | 3904 | 70 |   |   |   |   |
| 40 Route solve | 98 | 1581000 | 5310 | (sleeping - no request) |   |   |   |   |   |   |   |
| 50 Pick release | 94 | 1428000 | 697284 | WRITELOG | 169340 | 680746 | 10160 |   |   |   |   |
| 50 Pick release | 94 | 1428000 | 697284 | PAGEIOLATCH\_SH | 8033 | 49307 | 398 |   |   |   |   |
| 50 Pick release | 94 | 1428000 | 697284 | SOS\_SCHEDULER\_YIELD | 166020 | 767 | 767 |   |   |   |   |

**Sheet: Bench**

| Byrd Street bench runs: how fast each processor runs the same work |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Raw data from byrdstreet\_lab\_replay\_runs.csv below. Pass 1 of each set is a cold cache, so the ratios use passes 2 to 5 only. |   |   |   |   |   |   |   |   |   |
| Warm average processor ms per 20,000 lines | REF (today's hosts) | OPT1 8592+ | OPT2 EPYC 9175F | OPT3 Azure |   |   |   |   |   |
| 10 Import/close orders | 119714 | 98187 | 68886 | 91679.2 |   |   |   |   |   |
| 20 Allocate | 881146 | 726177 | 502728 | 677014 |   |   |   |   |   |
| 30 Price &amp; excise | 4,335,639.75 | 3574699 | 2,483,480.25 | 3,346,271.75 |   |   |   |   |   |
| 50 Pick release | 279331 | 231932 | 159534 | 215330 |   |   |   |   |   |
| Ratio to today's processor (lower is faster) | REF (today's hosts) | OPT1 8592+ | OPT2 EPYC 9175F | OPT3 Azure |   |   |   |   |   |
| 10 Import/close orders | 1 | 0.8202 | 0.5754 | 0.7658 |   |   |   |   |   |
| 20 Allocate | 1 | 0.8241 | 0.5705 | 0.7683 |   |   |   |   |   |
| 30 Price &amp; excise | 1 | 0.8245 | 0.5728 | 0.7718 |   |   |   |   |   |
| 50 Pick release | 1 | 0.8303 | 0.5711 | 0.7709 |   |   |   |   |   |
| Average, used in Options | 1 | 0.8248 | 0.5725 | 0.7692 |   |   |   |   |   |
| Allocate and Pick release use one processor each, so the per-core ratio is what counts. A host with three times the total throughput does not help them. |   |   |   |   |   |   |   |   |   |
| Raw runs |   |   |   |   |   |   |   |   |   |
| run\_id | platform | cpu | step | pass | lines\_replayed | sessions | cpu\_time\_ms | elapsed\_ms | note |
| BST-2601 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 1 | 20000 | 1 | 126963 | 172092 | cold cache |
| BST-2602 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 2 | 20000 | 1 | 118893 | 120075 |   |
| BST-2603 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 3 | 20000 | 1 | 119402 | 120168 |   |
| BST-2604 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 4 | 20000 | 1 | 120157 | 121301 |   |
| BST-2605 | REF | 2x Xeon Gold 6254 (18c) | 10 Import/close orders | 5 | 20000 | 1 | 120402 | 121208 |   |
| BST-2606 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 1 | 20000 | 1 | 939894 | 1269734 | cold cache |
| BST-2607 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 2 | 20000 | 1 | 873873 | 877732 |   |
| BST-2608 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 3 | 20000 | 1 | 883157 | 887239 |   |
| BST-2609 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 4 | 20000 | 1 | 884233 | 888230 |   |
| BST-2610 | REF | 2x Xeon Gold 6254 (18c) | 20 Allocate | 5 | 20000 | 1 | 883321 | 887079 |   |
| BST-2611 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 1 | 20000 | 8 | 4597658 | 776341 | cold cache |
| BST-2612 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 2 | 20000 | 8 | 4349999 | 546272 |   |
| BST-2613 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 3 | 20000 | 8 | 4273215 | 536871 |   |
| BST-2614 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 4 | 20000 | 8 | 4351889 | 546520 |   |
| BST-2615 | REF | 2x Xeon Gold 6254 (18c) | 30 Price &amp; excise | 5 | 20000 | 8 | 4367456 | 548353 |   |
| BST-2616 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 1 | 20000 | 1 | 292341 | 395216 | cold cache |
| BST-2617 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 2 | 20000 | 1 | 277974 | 279645 |   |
| BST-2618 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 3 | 20000 | 1 | 279690 | 281623 |   |
| BST-2619 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 4 | 20000 | 1 | 280715 | 282412 |   |
| BST-2620 | REF | 2x Xeon Gold 6254 (18c) | 50 Pick release | 5 | 20000 | 1 | 278945 | 280795 |   |
| BST-2621 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 1 | 20000 | 1 | 104011 | 140875 | cold cache |
| BST-2622 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 2 | 20000 | 1 | 98597 | 99552 |   |
| BST-2623 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 3 | 20000 | 1 | 97767 | 98812 |   |
| BST-2624 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 4 | 20000 | 1 | 98104 | 99021 |   |
| BST-2625 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 10 Import/close orders | 5 | 20000 | 1 | 98280 | 99148 |   |
| BST-2626 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 1 | 20000 | 1 | 777497 | 1050126 | cold cache |
| BST-2627 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 2 | 20000 | 1 | 724680 | 728431 |   |
| BST-2628 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 3 | 20000 | 1 | 725330 | 728681 |   |
| BST-2629 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 4 | 20000 | 1 | 725578 | 729005 |   |
| BST-2630 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 20 Allocate | 5 | 20000 | 1 | 729119 | 732752 |   |
| BST-2631 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 1 | 20000 | 8 | 3798236 | 641464 | cold cache |
| BST-2632 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 2 | 20000 | 8 | 3583293 | 450140 |   |
| BST-2633 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 3 | 20000 | 8 | 3562083 | 447647 |   |
| BST-2634 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 4 | 20000 | 8 | 3561703 | 447357 |   |
| BST-2635 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 30 Price &amp; excise | 5 | 20000 | 8 | 3591717 | 451629 |   |
| BST-2636 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 1 | 20000 | 1 | 245539 | 331936 | cold cache |
| BST-2637 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 2 | 20000 | 1 | 233059 | 234570 |   |
| BST-2638 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 3 | 20000 | 1 | 229913 | 231120 |   |
| BST-2639 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 4 | 20000 | 1 | 231939 | 233273 |   |
| BST-2640 | OPT1 | 1x Xeon Platinum 8592+ (64c) | 50 Pick release | 5 | 20000 | 1 | 232818 | 234286 |   |
| BST-2641 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 1 | 20000 | 1 | 72700 | 98962 | cold cache |
| BST-2642 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 2 | 20000 | 1 | 68569 | 69338 |   |
| BST-2643 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 3 | 20000 | 1 | 69304 | 70148 |   |
| BST-2644 | OPT2 | 1x EPYC 9175F (16c) | 10 Import/close orders | 4 | 20000 | 1 | 68648 | 69307 |   |

… (36 more rows in the original file)

**Sheet: Volume**

| How big the busiest night is |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 2025 nightly lines for both companies added date by date, then grown. The two companies do not peak on the same night, so adding their separate peaks is not used. |   |   |   |   |   |   |   |   |
| Year |   | Growth factor | Busiest night, lines | Average night, lines |   |   |   |   |
| 2025 |   | 1 | 80700 | 51592.4 |   |   |   |   |
| 2026 |   | 1.03 | 83121 | 53140.1 |   |   |   |   |
| 2027 |   | 1.0609 | 85614.6 | 54734.3 |   |   |   |   |
| 2028 |   | 1.0927 | 88183.1 | 56376.4 |   |   |   |   |
| Busiest combined night in 2025 |   |   | 2025-11-24 |   |   |   |   |   |
| Blue Slate share of lines that night |   |   | 0.2736 |   |   |   |   |   |
| Blue Slate share of cases, full year |   |   | 0.105 |   |   |   |   |   |
| Busiest of each company added together, not used |   |   | 87730 |   |   |   |   |   |
| Nights over the 9:30 limit |   | Max lines by 9:30 | 2026 from Apr 20 | 2027 | 2028 | 2026 nights counted |   |   |
| Do nothing |   | 37700.7 | 177 | 247 | 249 | 178 |   |   |
| Settings only |   | 60916.9 | 41 | 55 | 78 | 178 |   |   |
| Recommended |   | 94818.3 | 0 | 0 | 0 | 178 |   |   |
| Nightly detail (order\_lines\_2025.xlsx). 2026 column = 2025 date x growth, used for planning the spring |   |   |   |   |   |   |   |   |
| Order date 2025 | Day | Chickahominy lines | Blue Slate lines | Combined 2025 | Chickahominy cases | Blue Slate cases | Same date 2026 | Finish on settings only, 2026 |
| 2025-01-02 | Thu | 34544 | 7853 | 42397 | 42717 | 4886 | 43668.9 | 20:58 |
| 2025-01-03 | Fri | 28977 | 5484 | 34461 | 35808 | 3129 | 35494.8 | 20:43 |
| 2025-01-06 | Mon | 36945 | 7703 | 44648 | 45150 | 4680 | 45987.4 | 21:02 |
| 2025-01-07 | Tue | 34718 | 7442 | 42160 | 41082 | 4081 | 43424.8 | 20:58 |
| 2025-01-08 | Wed | 35562 | 7505 | 43067 | 40206 | 4383 | 44359 | 20:59 |
| 2025-01-09 | Thu | 36886 | 7634 | 44520 | 43631 | 4319 | 45855.6 | 21:02 |
| 2025-01-10 | Fri | 28017 | 5531 | 33548 | 33224 | 3274 | 34554.4 | 20:42 |
| 2025-01-13 | Mon | 35100 | 7357 | 42457 | 41708 | 4130 | 43730.7 | 20:58 |
| 2025-01-14 | Tue | 33932 | 7139 | 41071 | 39829 | 4327 | 42303.1 | 20:56 |
| 2025-01-15 | Wed | 36585 | 7417 | 44002 | 47434 | 4182 | 45322.1 | 21:01 |
| 2025-01-16 | Thu | 37250 | 7510 | 44760 | 45970 | 4402 | 46102.8 | 21:03 |
| 2025-01-17 | Fri | 28350 | 6202 | 34552 | 33885 | 3468 | 35588.6 | 20:44 |
| 2025-01-20 | Mon | 36492 | 6608 | 43100 | 42831 | 3839 | 44393 | 21:00 |
| 2025-01-21 | Tue | 34529 | 7952 | 42481 | 41342 | 4586 | 43755.4 | 20:58 |
| 2025-01-22 | Wed | 38519 | 7643 | 46162 | 46638 | 4322 | 47546.9 | 21:05 |
| 2025-01-23 | Thu | 36074 | 8031 | 44105 | 43008 | 4665 | 45428.2 | 21:01 |
| 2025-01-24 | Fri | 27700 | 5052 | 32752 | 35016 | 2817 | 33734.6 | 20:40 |
| 2025-01-27 | Mon | 35664 | 7721 | 43385 | 43437 | 4475 | 44686.6 | 21:00 |
| 2025-01-28 | Tue | 35673 | 7596 | 43269 | 41613 | 4489 | 44567.1 | 21:00 |
| 2025-01-29 | Wed | 35578 | 7787 | 43365 | 40629 | 4394 | 44665.9 | 21:00 |
| 2025-01-30 | Thu | 35046 | 8135 | 43181 | 42486 | 4807 | 44476.4 | 21:00 |
| 2025-01-31 | Fri | 26356 | 5582 | 31938 | 34028 | 3208 | 32896.1 | 20:39 |
| 2025-02-03 | Mon | 34089 | 8851 | 42940 | 42283 | 5510 | 44228.2 | 20:59 |
| 2025-02-04 | Tue | 36570 | 7885 | 44455 | 43395 | 4577 | 45788.7 | 21:02 |
| 2025-02-05 | Wed | 35187 | 8836 | 44023 | 39247 | 5323 | 45343.7 | 21:01 |
| 2025-02-06 | Thu | 37045 | 8342 | 45387 | 45247 | 4887 | 46748.6 | 21:04 |
| 2025-02-07 | Fri | 27401 | 5928 | 33329 | 34762 | 3635 | 34328.9 | 20:41 |
| 2025-02-10 | Mon | 36208 | 8754 | 44962 | 43694 | 5041 | 46310.9 | 21:03 |
| 2025-02-11 | Tue | 33579 | 8939 | 42518 | 40690 | 5281 | 43793.5 | 20:58 |
| 2025-02-12 | Wed | 39238 | 8163 | 47401 | 45870 | 4801 | 48823 | 21:08 |
| 2025-02-13 | Thu | 37209 | 8750 | 45959 | 43487 | 4901 | 47337.8 | 21:05 |
| 2025-02-14 | Fri | 27298 | 6086 | 33384 | 33905 | 3684 | 34385.5 | 20:41 |
| 2025-02-17 | Mon | 39694 | 8143 | 47837 | 49082 | 4942 | 49272.1 | 21:08 |
| 2025-02-18 | Tue | 33460 | 7729 | 41189 | 40361 | 4577 | 42424.7 | 20:56 |
| 2025-02-19 | Wed | 37067 | 9131 | 46198 | 41924 | 5074 | 47583.9 | 21:05 |
| 2025-02-20 | Thu | 40114 | 8338 | 48452 | 46911 | 4949 | 49905.6 | 21:10 |
| 2025-02-21 | Fri | 28717 | 6383 | 35100 | 35286 | 3815 | 36153 | 20:45 |
| 2025-02-24 | Mon | 38038 | 7910 | 45948 | 47742 | 4659 | 47326.4 | 21:05 |
| 2025-02-25 | Tue | 37195 | 8150 | 45345 | 43139 | 4668 | 46705.3 | 21:04 |
| 2025-02-26 | Wed | 35871 | 7747 | 43618 | 42376 | 4449 | 44926.5 | 21:01 |
| 2025-02-27 | Thu | 35369 | 7786 | 43155 | 44105 | 4284 | 44449.7 | 21:00 |
| 2025-02-28 | Fri | 29430 | 7689 | 37119 | 37461 | 4691 | 38232.6 | 20:48 |
| 2025-03-03 | Mon | 37878 | 9184 | 47062 | 43681 | 5114 | 48473.9 | 21:07 |

… (212 more rows in the original file)

**Sheet: Options**

| Time on the busiest night, option by option |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per option. Cream columns describe the option; the minutes are formulas. "Lines" in B4 applies to the whole table. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lines | 88183.1 | Busiest night of 2028. 2026 and 2027 finishes are in columns P and Q. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Option | Processor time vs today | Processors SQL can use | RouteOps commit, ms | OrderHub commit, ms | Read, ms | Import | Allocate | Price | Route solve | Pick release | Total, min | Last wave out | Spare min before 9:30 | 2026 busiest |
| A | Do nothing | 1 | 4 | 4.02 | 4.02 | 6.2 | 13.1988 | 120.823 | 82.2406 | 39.525 | 42.1417 | 297.929 | 23:57 | -147.929 | 23:43 |
| B | Two settings changes, buy nothing | 1 | 16 | 0.92 | 4.02 | 6.2 | 13.1944 | 80.1525 | 39.799 | 39.525 | 26.7773 | 199.448 | 22:19 | -49.4482 | 22:10 |
| C | RECOMMENDED: settings + two fast-clock hosts | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 39.525 | 17.9805 | 142.269 | 21:22 | 7.7308 | 21:16 |
| C1 | Settings + one fast-clock host, old host as spare | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 39.525 | 17.9805 | 142.269 | 21:22 | 7.7308 | 21:16 |
| D1 | Byrd option 2 as designed, both hosts in Richmond | 0.5725 | 16 | 0.3 | 0.3 | 0.1 | 5.1288 | 41.1069 | 22.7321 | 39.525 | 13.3245 | 121.817 | 21:01 | 28.1828 | 20:57 |
| D2 | Byrd option 2 as designed, one host in Ashburn | 0.5725 | 16 | 3.04 | 3.04 | 0.1 | 5.1327 | 77.3501 | 22.858 | 39.525 | 27.0163 | 171.882 | 21:51 | -21.8822 | 21:44 |
| E1 | Byrd option 1 as quoted: large hosts + Enterprise | 0.8248 | 16 | 4.02 | 4.02 | 0 | 7.2886 | 106.582 | 32.9139 | 39.525 | 37.0814 | 223.391 | 22:43 | -73.3909 | 22:32 |
| E2 | Byrd option 1 + the RouteOps replication change | 0.8248 | 16 | 0.92 | 4.02 | 0 | 7.2842 | 65.9114 | 32.7726 | 39.525 | 21.717 | 167.21 | 21:47 | -17.2102 | 21:39 |
| F1 | Corvane F40 as quoted, no partner | 1 | 4 | 0.35 | 0.35 | 0.5 | 9.1805 | 69.603 | 82.0047 | 39.525 | 22.465 | 222.778 | 22:42 | -72.7781 | 22:32 |
| F2 | Corvane F40 + F20 in Ashburn, kept in step | 1 | 4 | 3.45 | 3.45 | 0.5 | 9.185 | 110.608 | 82.1471 | 39.525 | 37.9558 | 279.421 | 23:39 | -129.421 | 23:25 |
| F3 | Corvane F40 + F20 + both settings changes | 1 | 16 | 0.35 | 3.45 | 0.5 | 9.1805 | 69.9375 | 39.7055 | 39.525 | 22.5914 | 180.94 | 22:00 | -30.94 | 21:52 |
| G | Memory only, hosts to 1 TB and VM to 512 GB | 1 | 4 | 4.02 | 4.02 | 6.2 | 13.1988 | 120.823 | 82.2406 | 39.525 | 42.1417 | 297.929 | 23:57 | -147.929 | 23:43 |
| H | Azure VM | 0.7692 | 16 | 1.15 | 1.15 | 1.9 | 8.1321 | 65.9174 | 30.5993 | 39.525 | 22.0424 | 166.216 | 21:46 | -16.2162 | 21:38 |
| How each step is worked out, per night: (processor seconds x processor ratio + commits x commit ms + read wait x read ms / 6.2) x lines / 49,806. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Price divides its processor time across the 8 workers, or across the processors SQL Server can use if that is fewer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Route solve is the solver's fixed time per depot and does not depend on the database server or on lines. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Handheld time is the later of (a) total processor demand / processors available, from 5:30, and (b) the last rep's start plus one unhurried sync. See "Morning". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 and D2 are the vendor's two placements. D2 could pass on time if RouteOps were copied to Ashburn without waiting, but it would still have no automatic restart in Richmond, which IT-STD-014 section 2.2 requires. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scorecard**

| Does each option meet every requirement? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Time and money tests are formulas. Continuity answers are my reading of IT-STD-014, with the reason in the last column. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Option | Busiest 2028 night by 9:30 | Handhelds by 7:00 | OrderHub: zero loss if site fails | RouteOps: 15 min or less | Automatic restart in Richmond | Supported by Stavewright | Capital, \$90,000 | Running, \$12,000 a year | Live before Memorial Day week | Meets everything | Why |
| A | Do nothing | No | No | Yes | Yes | Yes | Yes | Yes | Yes | n/a | No | Meets the continuity standard but is late on 177 of 178 order nights between April 20 and year end. |
| B | Two settings changes, buy nothing | No | Close | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Free and worth doing now. Carries ordinary nights to about 61,000 lines, so it fails from Memorial Day week. |
| C | RECOMMENDED: settings + two fast-clock hosts | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | YES | OrderHub stays in step with Ashburn. RouteOps is at most 10 min behind. VMware restarts the VM on the second new host. |
| C1 | Settings + one fast-clock host, old host as spare | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | YES | Passes while the new host is healthy. After a failure, or during maintenance, big nights run on the old host and finish as late as row B. |
| D1 | Byrd option 2 as designed, both hosts in Richmond | Yes | Yes | No | No | Yes | Yes | No | Yes | Yes | No | Basic Availability Groups allow two copies and both are in Richmond. If the building is lost, so are the orders. |
| D2 | Byrd option 2 as designed, one host in Ashburn | No | Yes | Yes | Yes | No | Yes | No | Yes | Yes | No | The only second copy is in Ashburn, so a server failure in Richmond means a site move. Section 2.2 rules that out. |
| E1 | Byrd option 1 as quoted: large hosts + Enterprise | No | Close | Yes | Yes | Yes | Yes | No | No | Yes | No | Three times the total throughput but each core does the job in only about 18% less time, and three of the four database steps use one core. |
| E2 | Byrd option 1 + the RouteOps replication change | No | Close | Yes | Yes | Yes | Yes | No | No | Yes | No | Still late with the replication change and everything in memory. |
| F1 | Corvane F40 as quoted, no partner | No | No | No | No | Yes | Yes | No | Yes | No | No | No Ashburn copy at all. The price step is not helped because SQL Server still sees 4 processors. |
| F2 | Corvane F40 + F20 in Ashburn, kept in step | No | No | Yes | Yes | Yes | Yes | No | Yes | No | No | Once replication is back on, each commit waits 3.10 ms for Ashburn again. |
| F3 | Corvane F40 + F20 + both settings changes | No | Close | Yes | Yes | Yes | Yes | No | Yes | No | No | Even with everything in its favor, Allocate is limited by the 2019 processor. |
| G | Memory only, hosts to 1 TB and VM to 512 GB | No | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | No | Standard edition cannot use the memory. |
| H | Azure VM | No | Close | No | Yes | No | Yes | Yes | No | Not stated | No | The Central US copy lags, so OrderHub is not at zero loss. The zone copy that would fix a server failure is not priced and would slow commits. No delivery date quoted. |
| "Close" means within 5 minutes of 7:00 on a deliberately cautious sync time. C1 passes the list but is turned down because it only passes while its one new host is up (Sensitivity, row "Spare host"). |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead times: Byrd option 2 up to 7 weeks and option 1 up to 9 weeks from the purchase order; Corvane up to 12 weeks from Feb 27; memory 2 weeks. Column K tests the longest quoted lead time and allows nothing for racking. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost**

| Line items and 3-year cost |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every line as quoted, quantities in blue. Running costs are shown as the change from what is already in the budget. |   |   |   |   |   |   |   |   |
| Summary by option |   |   |   |   |   |   |   |   |
| Option |   | Purchase before tax |   | Tax, upper limit |   | Purchase, upper limit | Running cost change a year | 3-year total, upper limit, over today's budget |
| A | Do nothing | 0 |   | 0 |   | 0 | 0 | 0 |
| B | Two settings changes, buy nothing | 0 |   | 0 |   | 0 | 0 | 0 |
| C | RECOMMENDED: settings + two fast-clock hosts | 84532 |   | 5071.92 |   | 89603.9 | 0 | 89603.9 |
| C1 | Settings + one fast-clock host, old host as spare | 46716 |   | 2802.96 |   | 49519 | 0 | 49519 |
| D1 | Byrd option 2 as designed, both hosts in Richmond | 96032 |   | 5761.92 |   | 101794 | 0 | 101794 |
| D2 | Byrd option 2 as designed, one host in Ashburn | 96032 |   | 5761.92 |   | 101794 | 0 | 101794 |
| E1 | Byrd option 1 as quoted: large hosts + Enterprise | 304352 |   | 18261.1 |   | 322613 | 22360 | 389693 |
| E2 | Byrd option 1 + the RouteOps replication change | 304352 |   | 18261.1 |   | 322613 | 22360 | 389693 |
| F1 | Corvane F40 as quoted, no partner | 161400 |   | 9684 |   | 171084 | 0 | 171084 |
| F2 | Corvane F40 + F20 in Ashburn, kept in step | 222700 |   | 13362 |   | 236062 | 0 | 236062 |
| F3 | Corvane F40 + F20 + both settings changes | 222700 |   | 13362 |   | 236062 | 0 | 236062 |
| G | Memory only, hosts to 1 TB and VM to 512 GB | 11400 |   | 684 |   | 12084 | 0 | 12084 |
| H | Azure VM | 38000 |   | 0 |   | 38000 | 95672 | 325016 |
| Already in the budget and unchanged by options A to D, F and G: SQL Server Standard SA \$7,888 a year (renewal due June 30, 2026, must be kept) and vSphere on the existing 108 cores \$16,200 a year. |   |   |   |   |   |   |   |   |
| Line items |   |   |   |   |   |   |   |   |
| Option | Line | Source | Qty | Unit price | Per | Type | 3-year extended | Note |
| B | Two settings changes | Own staff | 1 | 0 | One | One-time | 0 | Sunday windows, no purchase |
| C | Host, EPYC 9175F 16-core, 384 GB | BST-4471 option 2 | 2 | 24850 | One | One-time | 49700 |   |
| C | Dual-port 16 Gb FC adapter | BST-4471 option 2, optional line | 2 | 1610 | One | One-time | 3220 | Replaces the NVMe kit |
| C | Hardware support, 3 years 24x7 | BST-4471 option 2 | 2 | 2980 | One | One-time | 5960 |   |
| C | vSphere subscription, 3 years prepaid, per core | BST-4471 option 2 | 32 | 450 | One | One-time | 14400 | All 108 cores we own are in use |
| C | Installation and migration | BST-4471 option 2 | 1 | 8900 | One | One-time | 8900 | Price holds without the NVMe kit |
| C | Windows Server 2025 Standard, 16-core | License register, price list | 2 | 1176 | One | One-time | 2352 | Covers 2 VMs per host; only SQLPROD01 runs here. Datacenter would be \$6,771 each |
| C1 | Host, EPYC 9175F 16-core, 384 GB | BST-4471 option 2 | 1 | 24850 | One | One-time | 24850 |   |
| C1 | Dual-port 16 Gb FC adapter | BST-4471 option 2, optional line | 1 | 1610 | One | One-time | 1610 | Replaces the NVMe kit |
| C1 | Hardware support, 3 years 24x7 | BST-4471 option 2 | 1 | 2980 | One | One-time | 2980 |   |
| C1 | vSphere subscription, 3 years prepaid, per core | BST-4471 option 2 | 16 | 450 | One | One-time | 7200 | All 108 cores we own are in use |
| C1 | Installation and migration | BST-4471 option 2 | 1 | 8900 | One | One-time | 8900 | Quoted for two hosts; one-host price not quoted |
| C1 | Windows Server 2025 Standard, 16-core | License register, price list | 1 | 1176 | One | One-time | 1176 | Covers 2 VMs per host; only SQLPROD01 runs here. Datacenter would be \$6,771 each |
| D1 | Host, EPYC 9175F 16-core, 384 GB | BST-4471 option 2 | 2 | 24850 | One | One-time | 49700 |   |
| D1 | NVMe kit, 4x 3.2 TB | BST-4471 option 2 | 2 | 7360 | One | One-time | 14720 |   |
| D1 | Hardware support, 3 years 24x7 | BST-4471 option 2 | 2 | 2980 | One | One-time | 5960 |   |
| D1 | vSphere subscription, 3 years prepaid, per core | BST-4471 option 2 | 32 | 450 | One | One-time | 14400 |   |
| D1 | Installation and migration | BST-4471 option 2 | 1 | 8900 | One | One-time | 8900 |   |
| D1 | Windows Server 2025 Standard, 16-core | License register, price list | 2 | 1176 | One | One-time | 2352 | Not in the quote |
| D2 | Host, EPYC 9175F 16-core, 384 GB | BST-4471 option 2 | 2 | 24850 | One | One-time | 49700 |   |
| D2 | NVMe kit, 4x 3.2 TB | BST-4471 option 2 | 2 | 7360 | One | One-time | 14720 |   |
| D2 | Hardware support, 3 years 24x7 | BST-4471 option 2 | 2 | 2980 | One | One-time | 5960 |   |
| D2 | vSphere subscription, 3 years prepaid, per core | BST-4471 option 2 | 32 | 450 | One | One-time | 14400 |   |
| D2 | Installation and migration | BST-4471 option 2 | 1 | 8900 | One | One-time | 8900 |   |
| D2 | Windows Server 2025 Standard, 16-core | License register, price list | 2 | 1176 | One | One-time | 2352 | Not in the quote |
| E1 | Host, Platinum 8592+ 64-core, 768 GB | BST-4471 option 1 | 2 | 46900 | One | One-time | 93800 |   |
| E1 | Hardware support, 3 years 24x7 | BST-4471 option 1 | 2 | 5680 | One | One-time | 11360 |   |
| E1 | vSphere subscription, 3 years prepaid, per core | BST-4471 option 1 | 128 | 450 | One | One-time | 57600 |   |
| E1 | SQL Server 2022 Enterprise, 2-core pack | BST-4471 option 1 | 8 | 15123 | One | One-time | 120984 |   |
| E1 | Installation and migration | BST-4471 option 1 | 1 | 11200 | One | One-time | 11200 |   |
| E1 | Windows Server 2025 Standard, 16-core | License register, price list | 8 | 1176 | One | One-time | 9408 | Not in the quote. 64 cores per host = 4 packs each |
| E1 | Software Assurance, Enterprise, per year | BST-4471 option 1 | 8 | 3781 | Year | Running | 90744 |   |
| E1 | Less: Standard edition SA no longer needed | License register | -1 | 7888 | Year | Running | -23664 |   |
| E2 | Host, Platinum 8592+ 64-core, 768 GB | BST-4471 option 1 | 2 | 46900 | One | One-time | 93800 |   |
| E2 | Hardware support, 3 years 24x7 | BST-4471 option 1 | 2 | 5680 | One | One-time | 11360 |   |
| E2 | vSphere subscription, 3 years prepaid, per core | BST-4471 option 1 | 128 | 450 | One | One-time | 57600 |   |
| E2 | SQL Server 2022 Enterprise, 2-core pack | BST-4471 option 1 | 8 | 15123 | One | One-time | 120984 |   |
| E2 | Installation and migration | BST-4471 option 1 | 1 | 11200 | One | One-time | 11200 |   |
| E2 | Windows Server 2025 Standard, 16-core | License register, price list | 8 | 1176 | One | One-time | 9408 | Not in the quote. 64 cores per host = 4 packs each |
| E2 | Software Assurance, Enterprise, per year | BST-4471 option 1 | 8 | 3781 | Year | Running | 90744 |   |

… (18 more rows in the original file)

**Sheet: Sensitivity**

| What would break the recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same arithmetic as "Options", run on the recommended plan with one thing changed at a time. Busiest night of 2028 unless the row says otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Lines | Processor ratio | Processors | RouteOps commit | OrderHub commit | Read, ms | Import | Allocate | Price | Route solve | Pick | Total, min | Last wave out | Spare min before limit | On time? |
| Recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Busiest night of 2028 | 88183.1 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 39.525 | 17.9805 | 142.269 | 21:22 | 7.7308 | Yes |
| Busiest night of 2026 | 83121 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 8.8833 | 49.4915 | 21.523 | 39.525 | 16.9484 | 136.371 | 21:16 | 13.6288 | Yes |
| Busiest night of 2027 | 85614.6 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.1498 | 50.9762 | 22.1687 | 39.525 | 17.4568 | 139.277 | 21:19 | 10.7234 | Yes |
| What could go wrong |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth 5% a year instead of 3% | 93420.3 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.9841 | 55.6239 | 24.1899 | 39.525 | 19.0484 | 148.371 | 21:28 | 1.6288 | Yes |
| Growth 6% a year | 96115 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 10.272 | 57.2283 | 24.8876 | 39.525 | 19.5979 | 151.511 | 21:31 | -1.5108 | LATE |
| 10% more lines than planned | 97001.4 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 10.3668 | 57.7561 | 25.1171 | 39.525 | 19.7786 | 152.544 | 21:32 | -2.5436 | LATE |
| New processor 5% slower than the bench | 88183.1 | 0.6011 | 16 | 0.92 | 4.02 | 6.2 | 9.6768 | 54.3565 | 23.9696 | 39.525 | 18.5695 | 146.097 | 21:26 | 3.9026 | Yes |
| New processor 10% slower than the bench | 88183.1 | 0.6297 | 16 | 0.92 | 4.02 | 6.2 | 9.9292 | 56.2076 | 25.1055 | 39.525 | 19.1585 | 149.926 | 21:29 | 0.0743 | Yes |
| Local commit 1.2 ms instead of 0.92 ms | 88183.1 | 0.5725 | 16 | 1.2 | 4.02 | 6.2 | 9.4247 | 56.179 | 22.8465 | 39.525 | 19.3683 | 147.344 | 21:27 | 2.6565 | Yes |
| Local commit 1.5 ms | 88183.1 | 0.5725 | 16 | 1.5 | 4.02 | 6.2 | 9.4252 | 60.1148 | 22.8602 | 39.525 | 20.8552 | 152.78 | 21:32 | -2.7804 | LATE |
| Route solve takes 15 min per depot, not 13.2 | 88183.1 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 45 | 17.9805 | 147.744 | 21:27 | 2.2558 | Yes |
| Growth 4%, processor 5% slower, commit 1.1 ms, all together | 90776.5 | 0.6011 | 16 | 1.1 | 4.02 | 6.2 | 9.9616 | 58.3861 | 24.683 | 39.525 | 20.034 | 152.59 | 21:32 | -2.5898 | LATE |
| What each part is worth: leave one out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New hosts, but VM left at 16 sockets x 1 core | 88183.1 | 0.5725 | 4 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 47.0496 | 39.525 | 17.9805 | 166.485 | 21:46 | -16.485 | LATE |
| New hosts, but RouteOps still in step with Ashburn | 88183.1 | 0.5725 | 16 | 4.02 | 4.02 | 6.2 | 9.4288 | 93.1761 | 22.975 | 39.525 | 33.345 | 198.45 | 22:18 | -48.4499 | LATE |
| Both settings, but no new hosts | 88183.1 | 1 | 16 | 0.92 | 4.02 | 6.2 | 13.1944 | 80.1525 | 39.799 | 39.525 | 26.7773 | 199.448 | 22:19 | -49.4482 | LATE |
| Spring 2026 on the two settings alone, before the hosts arrive |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Busiest night April 20 to May 15 (about May 1) | 60296.2 | 1 | 16 | 0.92 | 4.02 | 6.2 | 9.0218 | 54.8052 | 27.213 | 39.525 | 18.3093 | 148.874 | 21:28 | 1.1256 | Yes |
| Busiest night of Memorial Day week, if the hosts are late | 68744.3 | 1 | 16 | 0.92 | 4.02 | 6.2 | 10.2859 | 62.4839 | 31.0258 | 39.525 | 20.8746 | 164.195 | 21:44 | -14.1952 | LATE |
| the same night with the hosts in | 68744.3 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 7.3469 | 40.9314 | 17.8004 | 39.525 | 14.017 | 119.621 | 20:59 | 30.3794 | Yes |
| Relief we hold in reserve (Terry's call, after Thanksgiving) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solver limit 12 to 10 min per depot | 88183.1 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 33.525 | 17.9805 | 136.269 | 21:16 | 13.7308 | Yes |
| Solver limit 12 to 8 min per depot | 88183.1 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 9.4243 | 52.5055 | 22.8338 | 27.525 | 17.9805 | 130.269 | 21:10 | 19.7308 | Yes |
| Growth 6% a year, solver limit 8 min | 96115 | 0.5725 | 16 | 0.92 | 4.02 | 6.2 | 10.272 | 57.2283 | 24.8876 | 27.525 | 19.5979 | 139.511 | 21:19 | 10.4892 | Yes |
| Failure cases |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spare host: option C1 after its new host fails | 88183.1 | 1 | 16 | 0.92 | 4.02 | 6.2 | 13.1944 | 80.1525 | 39.799 | 39.525 | 26.7773 | 199.448 | 22:19 | -49.4482 | LATE |
| Running from Ashburn on the 2019 host, limit 11:30 p.m. | 88183.1 | 1 | 16 | 0.92 | 0.92 | 6.2 | 13.1944 | 79.818 | 39.7978 | 39.525 | 26.6509 | 198.986 | 22:18 | 71.0139 | Yes |
| Break points for the recommended plan, busiest night of 2028, one thing at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most lines that still finish by 9:30 | 94818.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| that is above plan by | 0.0752 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| growth per year that uses up the margin | 0.0552 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slowest RouteOps commit that still finishes, ms | 1.3466 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest processor ratio that still finishes (bench says) | 0.6303 | 0.5725 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Morning**

| Handheld sync |   |   |   |   |   |
|---|---|---|---|---|---|
| Morning load follows the number of devices, not order volume (support matrix, section 5). |   |   |   |   |   |
| Processor seconds per device | 330 |   |   |   |   |
|   | Feb 4: 96 devices | 137 devices, do nothing | 137 devices, settings only | 137 devices, settings + new hosts |   |
| Devices | 96 | 137 | 137 | 137 |   |
| Processor ratio | 1 | 1 | 1 | 0.5725 |   |
| Processors SQL Server can use | 4 | 4 | 16 | 16 |   |
| Processor seconds needed | 31680 | 45210 | 45210 | 25881.6 |   |
| Minutes to work through it, flat out | 132 | 188.375 | 47.0938 | 26.96 |   |
| Server catches up at | 07:42 | 08:38 | 06:17 | 05:56 |   |
| Last rep starts | 06:45 | 06:45 | 06:45 | 06:45 |   |
| One unhurried sync, upper limit, min | 17 | 17 | 17 | 14.6486 |   |
| Last rep finishes if the server is not the limit | 07:02 | 07:02 | 07:02 | 06:59 |   |
| Everyone synced by (later of the two) | 07:42 | 08:38 | 07:02 | 06:59 |   |
| Latest start that still makes 7:00 | none | none | 06:43 | 06:45 |   |
| Check: the last device on Feb 4 finished at 7:43. Four processors flat out from 5:30 would finish the measured work at the time in B12. |   |   |   |   |   |
| Busiest 15 minutes of arrivals after cutover (19 of 96 devices today, scaled to 137), processors needed on today's hosts: |   |   |   | 9.942 | of 16 |
| Raw: Handheld sync tab |   |   |   |   |   |
| interval\_start | started | finished | still running | median minutes |   |
| 2026-02-04 05:30:00 | 15 | 0 | 15 |   |   |
| 2026-02-04 05:45:00 | 19 | 1 | 33 | 17 |   |
| 2026-02-04 06:00:00 | 19 | 4 | 48 | 29 |   |
| 2026-02-04 06:15:00 | 17 | 8 | 57 | 38 |   |
| 2026-02-04 06:30:00 | 15 | 12 | 60 | 46 |   |
| 2026-02-04 06:45:00 | 11 | 14 | 57 | 51 |   |
| 2026-02-04 07:00:00 | 0 | 17 | 40 | 54 |   |
| 2026-02-04 07:15:00 | 0 | 19 | 21 | 55 |   |
| 2026-02-04 07:30:00 | 0 | 21 | 0 | 52 |   |
| Raw: Query Store 05:30-08:00, CPU by object |   |   |   |   |   |
| object | executions | avg\_cpu\_ms | total\_cpu\_sec | share of CPU |   |
| usp\_SyncDownRoute | 427843 | 19.4 | 8300 | 0.262 |   |
| usp\_PriceBookDelta | 134334 | 44.1 | 5924 | 0.187 |   |
| usp\_AcctBalanceByRoute | 329371 | 12.6 | 4150 | 0.131 |   |
| usp\_OnHandByCodeDate | 370193 | 8.9 | 3295 | 0.104 |   |
| usp\_PlanogramPull | 103653 | 21.7 | 2249 | 0.071 |   |
| usp\_PutOrderDraft | 800336 | 1.9 | 1521 | 0.048 |   |
| usp\_OrderLineValidate | 1548800 | 0.9 | 1394 | 0.044 |   |
| usp\_KegDepositBalance | 148800 | 6.6 | 982 | 0.031 |   |
| usp\_ARHoldCheck | 294171 | 2.8 | 824 | 0.026 |   |
| usp\_PromoEligibility | 45852 | 15.2 | 697 | 0.022 |   |
| usp\_DeviceHeartbeat | 950400 | 0.3 | 285 | 0.009 |   |
| (all other statements) | 200167 | 10.288 | 2059 | 0.065 |   |
| No single procedure dominates, so this is a shortage of processors, not one bad query. |   |   |   |   |   |

**Sheet: Waits**

| Why the Corvane wait chart points at the wrong problem |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Differences between the cumulative counters in "Waits 15min". The disk waits are real, but they happen overnight in maintenance, not in Night Release or the morning sync. |   |   |   |   |   |   |   |   |
| Share of wait time | Night Release 18:15-21:15 | Maintenance 23:00-05:00 | Morning sync 05:30-08:00 | Full 24 hours |   |   |   |   |
| SOS\_SCHEDULER\_YIELD | 0.8068 | 0 | 0.8873 | 0.2942 |   |   |   |   |
| WRITELOG | 0.1708 | 0.0114 | 0.0358 | 0.0402 |   |   |   |   |
| PAGEIOLATCH\_SH | 0.0199 | 0.7667 | 0.0557 | 0.5137 |   |   |   |   |
| PAGEIOLATCH\_EX | 0 | 0.034 | 0 | 0.0205 |   |   |   |   |
| CXPACKET | 0 | 0.0805 | 0.0075 | 0.0605 |   |   |   |   |
| BACKUPIO | 0 | 0.0621 | 0 | 0.0374 |   |   |   |   |
| BACKUPTHREAD | 0 | 0.028 | 0 | 0.0168 |   |   |   |   |
| LCK\_M\_U | 0 | 0 | 0.0097 | 0.0046 |   |   |   |   |
| LATCH\_EX | 0 | 0.0099 | 0 | 0.0059 |   |   |   |   |
| PAGELATCH\_EX | 0 | 0 | 0.0036 | 0.001 |   |   |   |   |
| ASYNC\_IO\_COMPLETION | 0 | 0.0069 | 0 | 0.0042 |   |   |   |   |
| ASYNC\_NETWORK\_IO | 0.0021 | 0.0003 | 0.0003 | 0.0008 |   |   |   |   |
| LCK\_M\_S | 0.0003 | 0 | 0 | 0.0001 |   |   |   |   |
| MEMORY\_ALLOCATION\_EXT | 0.0001 | 0 | 0 | 0 |   |   |   |   |
| Share of the day's read waits that fall between 11 p.m. and 5 a.m. |   |   |   |   | 0.8975 |   |   |   |
| SOS\_SCHEDULER\_YIELD = waiting for a processor. WRITELOG = waiting for a commit. PAGEIOLATCH = waiting for a disk read. |   |   |   |   |   |   |   |   |
| Corvane's 21.7 ms average read is since January 11 and is set by the overnight jobs. During Night Release reads average 6.2 ms and are 2% of waits. |   |   |   |   |   |   |   |   |
| Raw cumulative counters, wait\_time\_ms |   |   |   |   |   |   |   |   |
| wait\_type | 2026-02-04 12:00 | 2026-02-04 18:15 | 2026-02-04 21:15 | 2026-02-04 23:00 | 2026-02-05 05:00 | 2026-02-05 05:30 | 2026-02-05 08:00 | 2026-02-05 12:00 |
| SOS\_SCHEDULER\_YIELD | 1478543045 | 1479475900 | 1491199785 | 1491199785 | 1491199785 | 1491199785 | 1564217343 | 1564839947 |
| WRITELOG | 268018060 | 270631565 | 273113961 | 273113961 | 275131839 | 275131839 | 278080628 | 279822591 |
| PAGEIOLATCH\_SH | 3816354894 | 3822706573 | 3822995750 | 3822995750 | 3958233678 | 3958233678 | 3962815692 | 3967039403 |
| PAGEIOLATCH\_EX | 149986540 | 149986540 | 149986540 | 149986540 | 155989134 | 155989134 | 155989134 | 155989134 |
| CXPACKET | 397217515 | 398981606 | 398981606 | 398981606 | 413177100 | 413177100 | 413791701 | 414971915 |
| BACKUPIO | 247850781 | 247850781 | 247850781 | 247850781 | 258806964 | 258806964 | 258806964 | 258806964 |
| BACKUPTHREAD | 110883349 | 110883349 | 110883349 | 110883349 | 115825819 | 115825819 | 115825819 | 115825819 |
| LCK\_M\_U | 30077867 | 30397967 | 30397967 | 30397967 | 30397967 | 30397967 | 31199197 | 31412857 |
| LATCH\_EX | 39420430 | 39420430 | 39420430 | 39420430 | 41163848 | 41163848 | 41163848 | 41163848 |
| PAGELATCH\_EX | 6415607 | 6415607 | 6415607 | 6415607 | 6415607 | 6415607 | 6709899 | 6709899 |
| ASYNC\_IO\_COMPLETION | 27651458 | 27651458 | 27651458 | 27651458 | 28875958 | 28875958 | 28875958 | 28875958 |
| ASYNC\_NETWORK\_IO | 5446178 | 5508772 | 5538800 | 5556270 | 5616434 | 5621341 | 5646716 | 5687305 |
| LCK\_M\_S | 736072 | 744532 | 748690 | 751093 | 759139 | 759841 | 763207 | 768607 |
| MEMORY\_ALLOCATION\_EXT | 276724 | 279906 | 281452 | 282338 | 285381 | 285643 | 286920 | 288961 |

**Sheet: Checks**

| Can the arithmetic be trusted? |   |   |   |   |
|---|---|---|---|---|
| Against Corvane's own lab, against every Night Release since October, and bench processor against production processor. Section 5 is what to expect after each change. |   |   |   |   |
| 1. The model against Corvane's own lab: 16 processors, 0.35 ms commit, 0.5 ms read, today's processor, 49,806 lines |   |   |   |   |
| Step | Corvane lab, min | Model, min | Difference |   |
| Import | 5.2 | 5.1852 | -0.0148 |   |
| Allocate | 39.3 | 39.3119 | 0.0119 |   |
| Price | 22.4 | 22.4251 | 0.0251 |   |
| Pick release | 12.7 | 12.6883 | -0.0117 |   |
| Total | 79.6 | 79.6105 | 0.0105 |   |
| 2. What made Corvane's lab 45% faster |   |   |   |   |
| Cause | Minutes saved | Share | Do we need the array for it? |   |
| 16 processors instead of 4 | 23.8913 | 0.3602 | No. VM setting |   |
| No replication to Ashburn | 31.992 | 0.4823 | No. Array setting, RouteOps only |   |
| The flash itself | 10.4535 | 0.1576 | Yes |   |
| Total explained | 66.3368 |   |   |   |
| Corvane's claimed saving | 66.4 |   |   |   |
| Flash saving as a share of today's database steps | 0.0716 |   |   |   |
| 3. The model against 98 real nights (History sheet) |   |   |   |   |
| Average error, min | 0.0701 |   |   |   |
| Average error, sign ignored, min | 0.83 |   |   |   |
| Furthest under, min (Jan 14: step 30 failed and was rerun) | -16.4788 |   |   |   |
| Furthest over, min | 2.672 |   |   |   |
| Dec 30, largest night: model minus actual, min | 1.1853 |   |   |   |
| Nights that finished after 9:30 p.m. | 3 |   |   |   |
| Average route solve, min, 2 depots | 26.0946 |   |   |   |
| 4. Byrd Street's reference host against our production host, Allocate, processor ms per line |   |   |   |   |
| Production, Feb 4 | 44 |   |   |   |
| Bench reference | 44.0573 |   |   |   |
| Bench / production | 1.0013 |   |   |   |
| 5. What Caleb should see, minutes per step, for a night of this many lines (change the blue cell) |   |   |   |   |
| Order lines | 40000 |   |   |   |
| Step | Today, Feb 4 rate | After 2 x 8 processors | After the replication split | After the new hosts |
| Import | 5.9966 | 5.9966 | 5.985 | 4.2749 |
| Allocate | 54.7859 | 54.7859 | 36.3573 | 23.8166 |
| Price | 37.3047 | 18.1172 | 18.0529 | 10.3574 |
| Pick release | 19.1142 | 19.1142 | 12.1462 | 8.156 |

… (1 more sheets in the original file: History)

## SQLPROD01\_recommendation\_memo.docx

[Open the file](output/SQLPROD01_recommendation_memo.docx) · Word document, 120 KB

**To:** Ngozi Lucas **For:** Luis, Janice **Date:** February 25, 2026

**Don't sign the Corvane quote. Change two settings in March, which costs nothing, and order two faster servers from Byrd Street for \$84,532 before tax.** With all three done, the busiest night of 2028 finishes at 9:22 p.m. Left alone, it would finish at 11:57. The purchase stays under \$90,000 even if sales tax lands on every line (\$89,604), and running costs do not go up.

**I need one decision: Janice's approval in time for the purchase order to go out by Friday, March 6.** If it goes out after March 20, the servers may miss Memorial Day week, the first week the settings alone cannot carry.

#### What is slowing us down

The servers look only 25% busy, so nobody suspected them. Three things are holding the work up, and disk speed is not one of them.

- **SQL Server is using 4 of its 16 processors.** The virtual machine presents 16 one-core sockets, and Standard edition uses at most four sockets. That is the handheld problem: the morning sync needs about 132 minutes of those four, so a 5:30 start ends around 7:43. It also doubles the length of the pricing step. We already pay to license all 16.

- **Every RouteOps save waits for Ashburn.** A save takes 4.02 ms, and 3.10 ms of that is the trip to Ashburn and back. Allocate makes nine saves per order line, one after another. On February 4 those waits were 30 of its 68 minutes. The continuity standard dropped the zero-loss rule for RouteOps in August 2024, but the storage was never changed to match.

- **The processors date from 2019.** Allocate and pick release each run on one core, so more cores do not help them. Only faster ones do.

Blue Slate makes this urgent. It is about 10% of our cases but 27% of the order lines on the busiest night. It also adds a third depot to the route solve, and moves the start from 6:15 to 7:00. The holidays gave us three late nights (November 24, December 23 and 30). If we change nothing, 177 of the 178 order nights from April 20 to year end run past 9:30. The busiest night grows from 80,700 lines (both companies, November 24, 2025) to about 88,200 in 2028.

(picture: Stacked bars of Night Release minutes by step on the busiest night of 2028 for four options, against the 9:30 p.m. limit. Only the recommended option finishes in time.)

*Busiest night of 2028, minutes by step. The same arithmetic lands within a minute, on average, of the 98 nights since October.*

#### What to do

All three parts are needed. New servers without the processor setting finish at 9:46, and without the replication change at 10:18. The settings without new servers finish at 10:19.

##### 1. Give SQL Server all 16 processors. Sunday, March 1, 6 to 10 a.m. About 10 minutes down.

- Shut down SQLPROD01. In the .vmx, change **cpuid.coresPerSocket from "1" to "8"**. Leave numvcpus at 16. Make the same edit to the Ashburn copy.

- Check that sys.dm_os_schedulers shows **16 rows VISIBLE ONLINE** (4 today). To undo it, set the value back to 1.

- Leave these alone: MAXDOP 4, max server memory 180,224 MB, VM memory 192 GB, PRICE_WORKERS 8, solver limit 12.

##### 2. Stop RouteOps waiting for Ashburn, keep OrderHub waiting. Sunday, March 8, 6 to 10 a.m.

This uses the 15-minute allowance Luis and Janice approved in August 2024, so it needs no exception. The order matters. OrderHub must stay at zero loss, and today it shares D: and L: with RouteOps. **Move OrderHub first. Change the RouteOps mode last.**

1.  By Friday, March 6, create two HS4200 volumes, about 200 GB for OrderHub data and 60 GB for its log. Put both in a new group, **RCG-ORDERHUB, mode SYNC**, partner ASH-HS4200. Attach them to SQLPROD01 on scsi1 (pvscsi) and to the Ashburn copy. Confirm Ashburn has the space, and wait for state=in-sync.

2.  Stop RouteOps, OrderHub and the SQL Agent jobs. Take full and log backups of both databases.

3.  Take OrderHub offline, copy OrderHub_data and OrderHub_log to the new drives, give the SQL Server service account rights to them, repoint them with ALTER DATABASE ... MODIFY FILE, and bring it online. Run DBCC CHECKDB on OrderHub. Keep the old files for a week.

4.  Check that RCG-ORDERHUB is in-sync and SYNC. Only then set **RCG-SQL01 (OS, DATA, LOG, TEMP) to PERIODIC, 5 minutes**. Worst-case loss for RouteOps is then 10 minutes, against 15 allowed.

5.  Check that host-write latency on SQL01-LOG has dropped from about 4.0 to about 0.9 ms, and that the new OrderHub log volume still shows about 4 ms. To undo it, set RCG-SQL01 back to SYNC. That can be done online.

6.  Add one step to the Ashburn runbook: **run roh_reconcile before opening the system to users**, because the two databases will come up at slightly different points in time.

##### 3. Order two fast-clock servers. Purchase order by March 6, SQLPROD01 moved Sunday, May 3.

Ask Jamal to reissue BST-4471 Option 2 with the changes below. The quote says lines can be ordered separately and that leaving out the NVMe does not change the support or installation price.

| **Order line**                                                                 | **Qty** | **Unit** | **Total**    |
|--------------------------------------------------------------------------------|---------|----------|--------------|
| Host, 1x EPYC 9175F, 384 GB, 2x 25 GbE, boot drives                            | 2       | \$24,850 | \$49,700     |
| Dual-port 16 Gb FC adapter (the "optional" line) **in place of the NVMe kits** | 2       | \$1,610  | \$3,220      |
| Hardware support, 3 years 24x7                                                 | 2       | \$2,980  | \$5,960      |
| vSphere subscription, 3 years prepaid, per core                                | 32      | \$450    | \$14,400     |
| Installation and migration                                                     | 1       | \$8,900  | \$8,900      |
| Windows Server 2025 Standard, 16-core (through our CSP, not in Byrd's quote)   | 2       | \$1,176  | \$2,352      |
| **Total before sales tax**                                                     |         |          | **\$84,532** |

- Both servers go in Richmond, in their own two-host cluster with HA on, connected to the HS4200. Only SQLPROD01 runs there. Windows Standard covers that. Datacenter would push the total to \$95,722.

- These are AMD and our current hosts are Intel, so the move is **with the VM powered off**, not a live vMotion. Keep 16 vCPU at 8 cores per socket and 192 GB. The current hosts stay as a fallback.

- Before accepting them, have Byrd Street run the replay kit on the delivered servers. Warm Allocate for 20,000 lines should take about 8 min 25 sec. Don't accept them above 8 min 50 sec.

What Caleb should see, in minutes, on a 40,000-line night:

| **Step**         | **Today** | **After change 1** | **After change 2** | **After the new servers** |
|------------------|-----------|--------------------|--------------------|---------------------------|
| Allocate         | 55        | 55                 | 36                 | 24                        |
| Price and excise | 37        | 18                 | 18                 | 10                        |
| Pick release     | 19        | 19                 | 12                 | 8                         |

#### What I would turn down

| **Option**                                       | **Busiest night, 2028**          | **3-year cost\*** | **Why not**                                                                                                                                                                   |
|--------------------------------------------------|----------------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Corvane F40 as quoted                            | 10:42 p.m.                       | \$171,084         | It cannot replicate to our Ashburn array, so there would be no off-site copy of orders. Over budget.                                                                          |
| Corvane F40 + F20 in Ashburn, plus both settings | 10:00 p.m.                       | \$236,062         | Still late with everything in its favor, and arrives May 8 to 22.                                                                                                             |
| Byrd option 1: large hosts, SQL Enterprise       | 9:47 p.m. at best                | \$389,693         | Three times the total capacity, but each core needs only 18% less time. Still late.                                                                                           |
| Byrd option 2 as designed, with NVMe             | 9:01 or 9:51 p.m.                | \$101,794         | Both servers in Richmond: no Ashburn copy. One in Ashburn: late, and no automatic restart in Richmond. Breaks the standard either way, and over budget once Windows is added. |
| Azure                                            | 9:46 p.m.                        | \$325,016         | Adds \$95,672 a year. OrderHub is not at zero loss as priced.                                                                                                                 |
| Memory only                                      | 11:57 p.m.                       | \$12,084          | Standard edition holds at most 128 GB of data in memory, and we are already there. No gain.                                                                                   |
| One new server, old host as spare                | 9:22 p.m., or 10:19 on the spare | \$49,519          | The real cheaper choice. It saves \$40,085, but a server failure in a holiday week puts us back to late nights.                                                               |

\*On top of today's budget, with 6% sales tax on every purchase line except Azure's services.

**On Corvane's 45%:** the result is real, but the array earned little of it. Of the 66 minutes saved, 24 came from their test VM having all 16 processors and 32 from running without replication. The flash itself gave about 10. The slow disk reads on their chart are mostly our own maintenance: 90% of that waiting falls between 11 p.m. and 5 a.m.

**Delayed durability** would also remove the save waits, but Stavewright does not support it on either database.

#### What it costs

- **Up front:** \$84,532, or at most \$89,604 with tax. That leaves \$396 to \$5,468, so there is no real contingency. Racks, power, FC ports and optics are already in place.

- **Running:** no increase through spring 2029. Support and vSphere are prepaid. If Janice would rather book those two as running cost, they come to \$6,787 a year, inside her \$12,000.

- **Already budgeted, and must not lapse:** the SQL Server Software Assurance renewal, \$7,888, due June 30. It covers the Ashburn copy. Also note that vSphere on the existing hosts ends November 30, 2028, in the middle of that holiday season.

#### What has to happen by when

| **Date**       | **What**                                                                                          | **Who**       |
|----------------|---------------------------------------------------------------------------------------------------|---------------|
| Fri, Feb 27    | Corvane price expires. Let it.                                                                    | Marvin        |
| Sun, Mar 1     | Change 1, 16 processors. Caleb compares that Monday's sync and Night Release.                     | Marvin, Caleb |
| **Fri, Mar 6** | **Capital approved, purchase order out.** Last safe date March 20. Byrd's prices hold to April 2. | Janice, Ngozi |
| Sun, Mar 8     | Change 2, split replication. March 15 is the spare Sunday.                                        | Marvin, Caleb |
| Sun, Mar 29    | Ashburn exercise, run with the split and roh_reconcile.                                           | Marvin        |
| Mon, Apr 20    | Blue Slate cutover, on the two settings changes.                                                  | Bryan         |
| By Fri, Apr 24 | Servers delivered (6 to 7 weeks). Rack, test, accept.                                             | Marvin        |
| **Sun, May 3** | **SQLPROD01 moves to the new servers.** May 10 and 17 are spare.                                  | Marvin, Caleb |
| May 18 to 22   | Memorial Day week, first big week.                                                                | Terry         |

#### Where it could still go wrong

- **The margin is thin by 2028.** It is 14 minutes on the busiest night of 2026 and 8 in 2028. Growth above about 5.5% a year, or servers 10% slower than the bench, uses it up. The reserve is the route solver: cutting its limit from 12 to 10 minutes per depot gives back 6 minutes, and 8 gives back 12, for 1 to 2% more route miles. That is Terry's call after Thanksgiving.

- **A failure mid-run on a peak night will be late.** A restart repeats the current step. On January 14 a locked printer account cost 16 minutes. If a server dies during Allocate, we could lose up to 53. Running from Ashburn is covered: the 2028 peak would finish there about 10:18, against its 11:30 limit.

- **Spring is tight until the servers are in.** On the settings alone we can finish about 61,000 lines by 9:30. The busiest night before Memorial Day week should be near 60,300, around May 1, which finishes at 9:28. If the servers slip past May 17, the worst night that week ends about 9:44.

- **Reps who start late will finish late.** One sync takes up to 17 minutes even when the server is free, and 11 of 96 devices started after 6:45 on February 4. Terry needs everyone started by 6:40, or 6:45 once the new servers are in. The 17 minutes rests on a single device, so check it on Monday, March 2.

- **Two things I could not confirm:** free space on the Ashburn array for the OrderHub volumes, and whether our network switches accept the new servers' 25 Gb ports. Marvin should check both before March 6.
