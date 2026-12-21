# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AgriCore\_performance\_requirements.docx

[Open the file](inputs/AgriCore_performance_requirements.docx) · Word document, 38 KB

#### AgriCore Database Platform: Performance Requirements

**Portage Basin Grain Company, Toledo, Ohio  
**Capital request CR-2027-014. Version 2, 3 August 2026.  
Prepared by Diane George, Director of Information Technology. Agreed by Charles Fisher, VP Grain Operations, and Marvin King, Chief Financial Officer.

##### 1. Why we are replacing the platform

AgriCore runs scale tickets, contracts, settlements, the daily position and the general ledger for 22 elevators. In harvest 2025 drivers waited on the scale at the busy elevators because ticket saves took two seconds or more, and on many nights the position and settlement run was still going when the elevators opened. Manufacturer support on the storage array ends on 31 March 2027.

##### 2. What the new platform must do

Every requirement must be met at the harvest 2031 load worked out in section 3.

| **No.** | **Requirement**                           | **Measure**                                                                           |
|---------|-------------------------------------------|---------------------------------------------------------------------------------------|
| R1      | Ticket save time in the two busiest hours | 95th percentile no more than 1.0 second, and 99th percentile no more than 2.0 seconds |
| R2      | Nightly position and settlement run       | Starts 23:30, finished by 04:30                                                       |
| R3      | Storage response in the two busiest hours | Average data read no more than 5 ms, average log write no more than 2 ms              |
| R4      | Processor headroom                        | Average database server CPU no more than 70% over the two busiest hours               |
| R5      | Loss of a database server or storage unit | Back in service within 60 minutes, no more than 5 minutes of data lost                |
| R6      | Storage space                             | At least 20% of usable capacity free on 31 January 2032                               |

##### 3. Load and growth

The busiest day so far was Friday 17 October 2025. Its load is the starting point.

| **Harvest**                | **2021** | **2022** | **2023** | **2024** | **2025** |
|----------------------------|----------|----------|----------|----------|----------|
| Tickets on the busiest day | 3,634    | 3,871    | 4,168    | 4,447    | 4,765    |

- Peak load grows 7% a year, compounding, from harvest 2025.

- We take over the Deshler and Holgate elevators in spring 2027. That adds a one-time 12% to peak load from harvest 2027 onward.

- Database size grows 12% a year, compounding, from July 2026. The two elevators add a one-time 12% to it as well.

##### 4. Limits

- Capital available in fiscal 2027 is \$165,000, before sales tax. Anything above that needs a board vote in December.

- No production changes during the harvest freeze, 8 September to 4 December 2026. Deliveries and work on equipment not yet in service are allowed.

- Cutover must be complete by 31 January 2027.

- Purchase orders have to be issued by 30 September 2026 to hold the quoted prices.

- AgriCore stays on a database engine version its vendor certifies.

- Rack 3 has 12U free and two 30 A, 208 V circuits with room for any of the options.

##### 5. How costs are compared

- Five years, from 1 February 2027 to 31 January 2032.

- Straight totals, no discounting, sales tax left out.

- Count the quoted price, support, software licences and Software Assurance, hosting and circuit fees, the cost of keeping any equipment we already own, and power.

- Power: \$0.118 per kWh, 8,760 hours a year, multiplied by 1.5 to cover cooling.

- Leave out our own staff time.

## GRNSQL01\_diagnostics.xlsx

[Open the file](inputs/GRNSQL01_diagnostics.xlsx) · Excel workbook, 15 KB

**Sheet: Server**

| GRNSQL01 inventory |   |
|---|---|
| C. Romero, updated 5 Aug 2026 |   |
| Item | Detail |
| Host | GRNSQL01 (asset 10482), physical, Toledo server room, rack 3 |
| Role | Only production database server for AgriCore (scale tickets, contracts, settlements, position, GL) |
| Purchased | December 2020 |
| CPU | 2 x Intel Xeon Gold 6234, 8 cores each, 3.3 GHz base (16 cores, 32 threads) |
| Memory | 192 GB (12 x 16 GB). max server memory = 163,840 MB |
| Operating system | Windows Server 2022 Standard |
| Database engine | SQL Server 2022 Standard Edition, compatibility level 160 |
| Licences held | 8 two-core packs SQL Server Standard, per-core, with active Software Assurance (16 cores) |
| Settings | MAXDOP 8; cost threshold for parallelism 50; RCSI on for AgriCore; TDE on for AgriCore, AgriImages and StageDB |
| Storage | GRNSAN01, hybrid SAN bought 2018: 10K SAS with SSD read cache, dual controller, iSCSI over 2 x 10 GbE. Usable 11.2 TB. Used only by GRNSQL01. |
| Volumes | E: data, L: log, T: tempdb. All three are LUNs on the same SAN pool. |
| Network | Server room core switch is 10 GbE, 14 free SFP+ ports |
| Backups | Full Sunday, differential nightly, log every 15 minutes, to a separate backup appliance (not on GRNSAN01) |
| Recovery today | No second database server. Last bare-metal restore drill, 18 Apr 2026: 5 h 40 min to service. |
| Tuning | Index and query tuning completed August 2025, before the harvest capture. The heaviest remaining statements belong to the AgriCore vendor and cannot be changed by us. |
| Vendor support | AgriCore 11.4 is certified on SQL Server 2022. The vendor has SQL Server 2025 on its roadmap for AgriCore 12, no date given. No database feature in use requires Enterprise Edition. |
| Databases used by AgriCore | AgriCore, AgriImages, StageDB, ReportSnap. Reports run from ReportSnap, which is rebuilt by the nightly run. |

**Sheet: Waits**

| Wait statistics, Friday 17 Oct 2025, 14:00 to 16:00 |   |   |   |   |
|---|---|---|---|---|
| Difference between two sys.dm\_os\_wait\_stats snapshots. Idle and background waits filtered out. |   |   |   |   |
| wait\_type | waiting\_tasks | wait\_time\_s | avg\_wait\_ms | share\_of\_wait\_time |
| PAGEIOLATCH\_SH | 1463200 | 30082 | 20.56 | 0.5053 |
| WRITELOG | 1216400 | 11414.3 | 9.38 | 0.1917 |
| PAGEIOLATCH\_EX | 231900 | 4578.8 | 19.74 | 0.0769 |
| IO\_COMPLETION | 172300 | 2971.6 | 17.25 | 0.0499 |
| CXPACKET | 1984100 | 2817.4 | 1.42 | 0.0473 |
| LCK\_M\_X | 8120 | 2533.4 | 312 | 0.0426 |
| LCK\_M\_U | 5210 | 1398.4 | 268.4 | 0.0235 |
| ASYNC\_NETWORK\_IO | 802600 | 1372.4 | 1.71 | 0.0231 |
| SOS\_SCHEDULER\_YIELD | 3120500 | 967.4 | 0.31 | 0.0162 |
| PAGELATCH\_EX | 911300 | 565 | 0.62 | 0.0095 |
| CXSYNC\_PORT | 402200 | 374 | 0.93 | 0.0063 |
| PAGELATCH\_UP | 288700 | 167.4 | 0.58 | 0.0028 |
| LATCH\_EX | 361000 | 130 | 0.36 | 0.0022 |
| BACKUPIO | 11900 | 94 | 7.9 | 0.0016 |
| RESOURCE\_SEMAPHORE | 41 | 66.8 | 1630 | 0.0011 |
| THREADPOOL | 0 | 0 | 0 | 0 |

**Sheet: File IO**

| File I/O by database file, Friday 17 Oct 2025, 14:00 to 16:00 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Difference between two sys.dm\_io\_virtual\_file\_stats snapshots, same window as the Waits sheet. |   |   |   |   |   |   |   |   |
| database | file | volume | reads | GB read | avg read ms | writes | GB written | avg write ms |
| AgriCore | AgriCore.mdf | E: | 12111776 | 132.8 | 20.8 | 2721221 | 23.9 | 13.3 |
| AgriCore | AgriCore\_02.ndf | E: | 11934530 | 130.9 | 20.6 | 2792832 | 24.5 | 13.2 |
| AgriCore | AgriCore\_03.ndf | E: | 11757285 | 128.9 | 21.3 | 2692576 | 23.6 | 13.6 |
| AgriCore | AgriCore\_04.ndf | E: | 12052694 | 132.2 | 20.4 | 2749865 | 24.1 | 13 |
| ReportSnap | ReportSnap.mdf | E: | 6971656 | 76.5 | 20.8 | 85933 | 0.8 | 13.3 |
| StageDB | StageDB.mdf | E: | 2304192 | 25.3 | 20.7 | 2449099 | 21.5 | 13.2 |
| AgriImages | AgriImages.mdf | E: | 1949701 | 21.4 | 20.6 | 830688 | 7.3 | 13.2 |
| AgriCore | AgriCore\_log.ldf | L: | 0 | 0 | 0 | 1587884 | 16.7 | 8.8 |
| StageDB | StageDB\_log.ldf | L: | 0 | 0 | 0 | 171368 | 1.8 | 8.6 |
| AgriImages | AgriImages\_log.ldf | L: | 0 | 0 | 0 | 63807 | 0.7 | 8.7 |
| tempdb | tempdev1.ndf | T: | 362369 | 20.7 | 17.2 | 392886 | 22.5 | 17.1 |
| tempdb | tempdev2.ndf | T: | 359833 | 20.7 | 16.7 | 394269 | 22.5 | 16.8 |
| tempdb | tempdev3.ndf | T: | 362443 | 20.7 | 17 | 389282 | 22.5 | 16.7 |
| tempdb | tempdev4.ndf | T: | 362399 | 20.7 | 16.6 | 391630 | 22.5 | 16.9 |
| tempdb | tempdev5.ndf | T: | 361570 | 20.7 | 16.9 | 392810 | 22.5 | 17.1 |
| tempdb | tempdev6.ndf | T: | 364824 | 20.7 | 16.8 | 391445 | 22.5 | 17.1 |
| tempdb | tempdev7.ndf | T: | 363275 | 20.7 | 17 | 391319 | 22.5 | 17 |
| tempdb | tempdev8.ndf | T: | 363799 | 20.7 | 16.6 | 394344 | 22.5 | 16.9 |

**Sheet: Nightly run**

| Nightly position and settlement run, harvest 2025 |   |   |   |   |   |
|---|---|---|---|---|---|
| From SQL Agent job history, job POS\_NIGHTLY. Harvest window only. |   |   |   |   |   |
| Ticket date | Day | Tickets posted | Run start | Run end | Minutes |
| 2025-09-22 | Mon | 1260 | 2025-09-22 23:30 | 2025-09-23 03:06 | 216 |
| 2025-09-23 | Tue | 1355 | 2025-09-23 23:30 | 2025-09-24 03:28 | 238 |
| 2025-09-24 | Wed | 1600 | 2025-09-24 23:30 | 2025-09-25 03:41 | 251 |
| 2025-09-25 | Thu | 1721 | 2025-09-25 23:30 | 2025-09-26 03:50 | 260 |
| 2025-09-26 | Fri | 1909 | 2025-09-26 23:30 | 2025-09-27 03:55 | 265 |
| 2025-09-27 | Sat | 1724 | 2025-09-27 23:30 | 2025-09-28 03:43 | 253 |
| 2025-09-28 | Sun | 776 | 2025-09-28 23:30 | 2025-09-29 02:51 | 201 |
| 2025-09-29 | Mon | 2128 | 2025-09-29 23:30 | 2025-09-30 04:12 | 282 |
| 2025-09-30 | Tue | 2454 | 2025-09-30 23:30 | 2025-10-01 04:22 | 292 |
| 2025-10-01 | Wed | 2599 | 2025-10-01 23:30 | 2025-10-02 04:28 | 298 |
| 2025-10-02 | Thu | 2903 | 2025-10-02 23:30 | 2025-10-03 04:59 | 329 |
| 2025-10-03 | Fri | 3085 | 2025-10-03 23:30 | 2025-10-04 05:13 | 343 |
| 2025-10-04 | Sat | 2740 | 2025-10-04 23:30 | 2025-10-05 04:44 | 314 |
| 2025-10-05 | Sun | 1219 | 2025-10-05 23:30 | 2025-10-06 03:21 | 231 |
| 2025-10-06 | Mon | 3095 | 2025-10-06 23:30 | 2025-10-07 05:06 | 336 |
| 2025-10-07 | Tue | 3380 | 2025-10-07 23:30 | 2025-10-08 05:26 | 356 |
| 2025-10-08 | Wed | 3715 | 2025-10-08 23:30 | 2025-10-09 05:37 | 367 |
| 2025-10-09 | Thu | 3910 | 2025-10-09 23:30 | 2025-10-10 05:56 | 386 |
| 2025-10-10 | Fri | 4086 | 2025-10-10 23:30 | 2025-10-11 06:05 | 395 |
| 2025-10-11 | Sat | 3609 | 2025-10-11 23:30 | 2025-10-12 05:35 | 365 |
| 2025-10-12 | Sun | 1501 | 2025-10-12 23:30 | 2025-10-13 03:35 | 245 |
| 2025-10-13 | Mon | 4059 | 2025-10-13 23:30 | 2025-10-14 06:07 | 397 |
| 2025-10-14 | Tue | 4109 | 2025-10-14 23:30 | 2025-10-15 06:17 | 407 |
| 2025-10-15 | Wed | 4215 | 2025-10-15 23:30 | 2025-10-16 06:21 | 411 |
| 2025-10-16 | Thu | 4438 | 2025-10-16 23:30 | 2025-10-17 06:25 | 415 |
| 2025-10-17 | Fri | 4765 | 2025-10-17 23:30 | 2025-10-18 06:50 | 440 |
| 2025-10-18 | Sat | 3800 | 2025-10-18 23:30 | 2025-10-19 05:54 | 384 |
| 2025-10-19 | Sun | 1610 | 2025-10-19 23:30 | 2025-10-20 03:36 | 246 |
| 2025-10-20 | Mon | 4008 | 2025-10-20 23:30 | 2025-10-21 06:06 | 396 |
| 2025-10-21 | Tue | 4127 | 2025-10-21 23:30 | 2025-10-22 06:15 | 405 |
| 2025-10-22 | Wed | 3984 | 2025-10-22 23:30 | 2025-10-23 06:05 | 395 |
| 2025-10-23 | Thu | 4166 | 2025-10-23 23:30 | 2025-10-24 06:16 | 406 |
| 2025-10-24 | Fri | 4221 | 2025-10-24 23:30 | 2025-10-25 06:17 | 407 |
| 2025-10-25 | Sat | 3275 | 2025-10-25 23:30 | 2025-10-26 05:18 | 348 |
| 2025-10-26 | Sun | 1391 | 2025-10-26 23:30 | 2025-10-27 03:25 | 235 |
| 2025-10-27 | Mon | 3085 | 2025-10-27 23:30 | 2025-10-28 05:12 | 342 |
| 2025-10-28 | Tue | 3161 | 2025-10-28 23:30 | 2025-10-29 05:14 | 344 |
| 2025-10-29 | Wed | 3220 | 2025-10-29 23:30 | 2025-10-30 05:16 | 346 |
| 2025-10-30 | Thu | 3282 | 2025-10-30 23:30 | 2025-10-31 05:24 | 354 |
| 2025-10-31 | Fri | 3244 | 2025-10-31 23:30 | 2025-11-01 05:09 | 339 |
| 2025-11-01 | Sat | 2376 | 2025-11-01 23:30 | 2025-11-02 04:32 | 302 |
| 2025-11-02 | Sun | 999 | 2025-11-02 23:30 | 2025-11-03 03:01 | 211 |
| 2025-11-03 | Mon | 2302 | 2025-11-03 23:30 | 2025-11-04 04:20 | 290 |
| 2025-11-04 | Tue | 2223 | 2025-11-04 23:30 | 2025-11-05 04:14 | 284 |
| 2025-11-05 | Wed | 2173 | 2025-11-05 23:30 | 2025-11-06 04:12 | 282 |
| 2025-11-06 | Thu | 2078 | 2025-11-06 23:30 | 2025-11-07 04:04 | 274 |
| 2025-11-07 | Fri | 1957 | 2025-11-07 23:30 | 2025-11-08 03:58 | 268 |
| 2025-11-08 | Sat | 1508 | 2025-11-08 23:30 | 2025-11-09 03:34 | 244 |
| 2025-11-09 | Sun | 583 | 2025-11-09 23:30 | 2025-11-10 02:40 | 190 |
| 2025-11-10 | Mon | 1303 | 2025-11-10 23:30 | 2025-11-11 03:20 | 230 |
| 2025-11-11 | Tue | 1256 | 2025-11-11 23:30 | 2025-11-12 03:15 | 225 |
| 2025-11-12 | Wed | 1212 | 2025-11-12 23:30 | 2025-11-13 03:13 | 223 |
| 2025-11-13 | Thu | 1079 | 2025-11-13 23:30 | 2025-11-14 03:05 | 215 |
| 2025-11-14 | Fri | 1033 | 2025-11-14 23:30 | 2025-11-15 03:14 | 224 |

**Sheet: Database size**

| Allocated database size at quarter end, GB |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| GB as reported by SQL Server (1 GB = 1,024 MB). |   |   |   |   |   |   |
| Date | AgriCore | AgriImages | StageDB | ReportSnap | Logs and tempdb | Total GB |
| 2023-07-31 | 1387 | 1181 | 148 | 305 | 260 | 3281 |
| 2023-10-31 | 1416 | 1225 | 151 | 313 | 260 | 3365 |
| 2024-01-31 | 1445 | 1270 | 155 | 321 | 260 | 3451 |
| 2024-04-30 | 1488 | 1327 | 161 | 332 | 260 | 3568 |
| 2024-07-31 | 1526 | 1381 | 165 | 342 | 260 | 3674 |
| 2024-10-31 | 1560 | 1435 | 170 | 351 | 260 | 3776 |
| 2025-01-31 | 1590 | 1486 | 174 | 360 | 260 | 3870 |
| 2025-04-30 | 1627 | 1545 | 179 | 370 | 260 | 3981 |
| 2025-07-31 | 1680 | 1618 | 186 | 384 | 260 | 4128 |
| 2025-10-31 | 1714 | 1677 | 191 | 394 | 260 | 4236 |
| 2026-01-31 | 1755 | 1744 | 196 | 406 | 260 | 4361 |
| 2026-04-30 | 1798 | 1815 | 202 | 418 | 260 | 4493 |
| 2026-07-31 | 1833 | 1881 | 207 | 429 | 260 | 4610 |

**Sheet: Existing equipment**

| Costs and power of what we already own |   |   |
|---|---|---|
| M. Nunez, 7 Aug 2026. Use these where an option keeps the equipment. |   |   |
| Item | Figure | Note |
| GRNSQL01 hardware maintenance | \$2,150 per year | Renewed each 1 February. The manufacturer will renew for the last time on 1 Feb 2029, so cover ends 31 Jan 2030. |
| GRNSQL01 replacement, like for like with current processors | \$38,500 once | Asset register planning figure, includes 5-year support. Needed only if GRNSQL01 is kept in service. |
| GRNSAN01 maintenance, manufacturer | Prepaid | Ends 31 Mar 2027. The manufacturer will not renew. |
| GRNSAN01 maintenance, third party | \$16,400 per year | Quoted 22 Jul 2026, available from 1 Apr 2027 through March 2032. Next-day parts. |
| SQL Server Standard Software Assurance | \$7,888 per year | 8 two-core packs at \$986. Renews each 1 February. Can be dropped if the licences are no longer used. |
| Power draw, GRNSQL01 | 510 W | Average measured at the PDU, June 2026 |
| Power draw, GRNSAN01 | 1,480 W | Average measured at the PDU, June 2026 |

## perfmon\_GRNSQL01\_2025-10-13\_to\_10-19.csv

[Open the file](inputs/perfmon_GRNSQL01_2025-10-13_to_10-19.csv) · CSV table, 415 KB

| (PDH-CSV 4.0) (Eastern Daylight Time)(240) | \\\\GRNSQL01\\Processor(\_Total)\\% Processor Time | \\\\GRNSQL01\\SQLServer:SQL Statistics\\Batch Requests/sec | \\\\GRNSQL01\\LogicalDisk(E:)\\Disk Reads/sec | \\\\GRNSQL01\\LogicalDisk(E:)\\Disk Writes/sec | \\\\GRNSQL01\\LogicalDisk(E:)\\Disk Read Bytes/sec | \\\\GRNSQL01\\LogicalDisk(E:)\\Disk Write Bytes/sec | \\\\GRNSQL01\\LogicalDisk(E:)\\Avg. Disk sec/Read | \\\\GRNSQL01\\LogicalDisk(E:)\\Avg. Disk sec/Write | \\\\GRNSQL01\\LogicalDisk(L:)\\Disk Writes/sec | \\\\GRNSQL01\\LogicalDisk(L:)\\Disk Write Bytes/sec | \\\\GRNSQL01\\LogicalDisk(L:)\\Avg. Disk sec/Write | \\\\GRNSQL01\\LogicalDisk(T:)\\Disk Reads/sec | \\\\GRNSQL01\\LogicalDisk(T:)\\Disk Writes/sec | \\\\GRNSQL01\\LogicalDisk(T:)\\Disk Bytes/sec | \\\\GRNSQL01\\LogicalDisk(T:)\\Avg. Disk sec/Transfer |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10/13/2025 00:00:07.740 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10/13/2025 00:05:07.265 | 30.1056 | 143.4236 | 9328.9861 | 1302.1472 | 532900307.5 | 36471331.3 | 0.032965 | 0.019694 | 169.7151 | 8417570.7 | 0.013705 | 976.9287 | 1058.3394 | 125046875.3 | 0.026919 |
| 10/13/2025 00:10:07.383 | 29.6332 | 143.8425 | 9509.1329 | 1325.3198 | 543541504.1 | 37177089.5 | 0.033157 | 0.023701 | 172.8734 | 8584170.3 | 0.013541 | 995.9611 | 1078.9579 | 127483026.6 | 0.023449 |
| 10/13/2025 00:15:07.753 | 29.0005 | 143.5269 | 9376.7677 | 1308.2910 | 535723837.4 | 36658563.8 | 0.028418 | 0.019922 | 170.5525 | 8461772.4 | 0.014376 | 981.9782 | 1063.8097 | 125693204.7 | 0.024755 |
| 10/13/2025 00:20:07.359 | 28.1370 | 143.6642 | 8936.7066 | 1252.0469 | 509568688.3 | 34928744.5 | 0.026902 | 0.017490 | 162.8823 | 8052835.2 | 0.010998 | 935.2878 | 1013.2284 | 119716835.1 | 0.017993 |
| 10/13/2025 00:25:07.472 | 30.0802 | 143.2745 | 9438.6766 | 1316.1309 | 539435724.9 | 36903083.8 | 0.032663 | 0.021956 | 171.6225 | 8519698.2 | 0.014609 | 988.5865 | 1070.9687 | 126539068.3 | 0.026301 |
| 10/13/2025 00:30:07.302 | 30.3043 | 145.0527 | 9869.0594 | 1371.7341 | 564750441.8 | 38585301.7 | 0.038778 | 0.027388 | 179.1980 | 8916396.3 | 0.017376 | 1033.9235 | 1120.0838 | 132342205.2 | 0.031294 |
| 10/13/2025 00:35:07.564 | 26.1123 | 144.4267 | 8640.6082 | 1214.4115 | 491877079.7 | 33761474.1 | 0.021724 | 0.013609 | 157.7473 | 7776541.7 | 0.009709 | 903.7574 | 979.0705 | 115680946.7 | 0.020447 |
| 10/13/2025 00:40:07.878 | 28.2640 | 143.7336 | 8778.1707 | 1231.7907 | 500143302.1 | 34305462.4 | 0.025381 | 0.015892 | 160.1198 | 7905478.2 | 0.009829 | 918.4638 | 995.0024 | 117563360.1 | 0.023111 |
| 10/13/2025 00:45:07.500 | 28.5500 | 144.3033 | 8604.3877 | 1209.7402 | 489742977.2 | 33619769.2 | 0.025090 | 0.015107 | 157.1108 | 7743111.5 | 0.010166 | 899.9374 | 974.9322 | 115191986.9 | 0.020140 |
| 10/13/2025 00:50:07.394 | 26.4566 | 144.2350 | 8373.6703 | 1180.2086 | 476049672.8 | 32713551.8 | 0.022851 | 0.012625 | 153.0840 | 7528949.8 | 0.008574 | 875.4823 | 948.4391 | 112061731.0 | 0.015725 |
| 10/13/2025 00:55:07.656 | 29.9886 | 143.8249 | 9627.8826 | 1340.5032 | 550596718.5 | 37643780.6 | 0.036871 | 0.021182 | 174.9439 | 8694488.1 | 0.015900 | 1008.5571 | 1092.6036 | 129095312.7 | 0.034271 |
| 10/13/2025 01:00:07.644 | 33.6285 | 143.0700 | 8764.4847 | 2588.0861 | 499422472.3 | 75980527.8 | 0.033546 | 0.023156 | 172.7154 | 8578658.5 | 0.016163 | 793.0825 | 859.1727 | 101514564.6 | 0.025917 |
| 10/13/2025 01:05:07.380 | 32.2229 | 143.7573 | 8330.9604 | 2461.7577 | 473579294.7 | 72089703.4 | 0.025839 | 0.018398 | 164.5074 | 8139018.0 | 0.012115 | 753.4840 | 816.2743 | 96445947.4 | 0.025047 |
| 10/13/2025 01:10:07.495 | 31.1906 | 144.2080 | 8287.1825 | 2448.9385 | 470916730.5 | 71689327.3 | 0.026817 | 0.015982 | 163.6916 | 8093884.0 | 0.010702 | 749.4367 | 811.8897 | 95927895.9 | 0.023382 |
| 10/13/2025 01:15:07.348 | 29.6601 | 143.3776 | 7797.6001 | 2306.5377 | 441954617.4 | 67326879.9 | 0.021711 | 0.014458 | 154.3673 | 7600505.9 | 0.008744 | 704.9223 | 763.6658 | 90230048.5 | 0.017999 |
| 10/13/2025 01:20:07.570 | 31.8647 | 143.9803 | 8561.7433 | 2528.9112 | 487255034.7 | 74149408.6 | 0.033190 | 0.020760 | 168.8970 | 8371916.5 | 0.012998 | 774.4890 | 839.0297 | 99134586.0 | 0.026986 |
| 10/13/2025 01:25:07.650 | 33.5813 | 143.6784 | 8969.2376 | 2647.5982 | 511498791.4 | 77799871.3 | 0.039861 | 0.026403 | 176.6239 | 8784493.3 | 0.017933 | 811.6661 | 879.3049 | 103893261.2 | 0.032145 |
| 10/13/2025 01:30:07.583 | 31.1087 | 143.3499 | 8038.9501 | 2376.8087 | 456292715.1 | 69486008.1 | 0.022885 | 0.015250 | 158.9490 | 7844573.5 | 0.010380 | 726.9222 | 787.4991 | 93046046.3 | 0.021800 |
| 10/13/2025 01:35:07.581 | 32.9396 | 142.7472 | 8230.6170 | 2432.7091 | 467759773.9 | 71212051.7 | 0.028252 | 0.016578 | 162.5676 | 8039523.2 | 0.010811 | 744.4673 | 806.5063 | 95291820.3 | 0.021494 |
| 10/13/2025 01:40:07.231 | 31.6064 | 143.8062 | 8993.9262 | 2654.7651 | 512947373.8 | 78018176.1 | 0.041168 | 0.024231 | 177.0970 | 8809206.9 | 0.017254 | 813.8999 | 881.7249 | 104179191.2 | 0.036132 |
| 10/13/2025 01:45:07.283 | 31.0518 | 143.6346 | 8289.5933 | 2449.7342 | 471139439.7 | 71722130.1 | 0.025041 | 0.018172 | 163.7178 | 8097432.0 | 0.011933 | 749.7294 | 812.2069 | 95965366.1 | 0.023446 |
| 10/13/2025 01:50:07.746 | 33.1780 | 143.9978 | 8313.1033 | 2456.5194 | 472485380.2 | 71925279.7 | 0.029204 | 0.016663 | 164.1766 | 8120498.1 | 0.010846 | 751.8259 | 814.4780 | 96233710.6 | 0.020677 |
| 10/13/2025 01:55:07.408 | 29.6145 | 143.9272 | 7819.1354 | 2312.7176 | 443157425.4 | 67508714.2 | 0.022507 | 0.013351 | 154.7950 | 7621214.5 | 0.008819 | 706.8150 | 765.7162 | 90472318.8 | 0.019147 |
| 10/13/2025 02:00:07.692 | 33.2890 | 143.8437 | 8852.3096 | 1989.1591 | 504531280.6 | 57570214.8 | 0.032023 | 0.026608 | 166.7170 | 8256347.5 | 0.016042 | 1055.7619 | 1143.7421 | 135137525.8 | 0.030379 |
| 10/13/2025 02:05:07.230 | 29.6068 | 143.5317 | 8553.9580 | 1924.4399 | 486854846.8 | 55586588.4 | 0.031633 | 0.019473 | 161.3136 | 7969799.7 | 0.012019 | 1019.5956 | 1104.5619 | 130508241.2 | 0.022333 |
| 10/13/2025 02:10:07.447 | 35.7141 | 143.1469 | 8998.8196 | 2020.8957 | 513329428.2 | 58555317.1 | 0.039254 | 0.022951 | 169.3391 | 8398586.5 | 0.016311 | 1073.7052 | 1163.1806 | 137434260.0 | 0.031317 |
| 10/13/2025 02:15:07.460 | 32.7343 | 144.1827 | 8518.5886 | 1916.8037 | 484663916.4 | 55342517.3 | 0.029930 | 0.021107 | 160.6983 | 7934595.0 | 0.012885 | 1015.1598 | 1099.7565 | 129940458.9 | 0.023508 |
| 10/13/2025 02:20:07.806 | 34.2376 | 144.0567 | 8681.1920 | 1952.0605 | 494338737.6 | 56427441.8 | 0.033047 | 0.020015 | 163.6323 | 8091296.6 | 0.014069 | 1034.9345 | 1121.1790 | 132471616.9 | 0.028398 |
| 10/13/2025 02:25:07.805 | 35.5067 | 143.7446 | 9184.8193 | 2061.2644 | 524293451.3 | 59786735.7 | 0.046207 | 0.027925 | 172.7225 | 8576504.0 | 0.021713 | 1096.1652 | 1187.5123 | 140309146.1 | 0.039562 |
| 10/13/2025 02:30:07.360 | 33.4522 | 143.6961 | 8941.1359 | 2008.4149 | 509827330.6 | 58163904.0 | 0.038350 | 0.027027 | 168.3168 | 8342091.2 | 0.015622 | 1066.5813 | 1155.4631 | 136522410.9 | 0.033411 |
| 10/13/2025 02:35:07.750 | 32.5722 | 143.0688 | 8999.6318 | 2021.0677 | 513388496.6 | 58561739.9 | 0.041531 | 0.023771 | 169.3509 | 8399508.3 | 0.017447 | 1073.8206 | 1163.3057 | 137449040.7 | 0.031481 |
| 10/13/2025 02:40:07.766 | 30.3864 | 143.6665 | 8304.5780 | 1870.3646 | 472024982.5 | 53923430.8 | 0.025802 | 0.017822 | 156.8117 | 7729576.2 | 0.011582 | 989.2804 | 1071.7205 | 126627895.6 | 0.021368 |
| 10/13/2025 02:45:07.484 | 30.9630 | 143.4396 | 8351.3057 | 1880.4864 | 474831695.6 | 54237678.2 | 0.026931 | 0.017062 | 157.6478 | 7774950.0 | 0.010819 | 995.0042 | 1077.9212 | 127360541.2 | 0.023780 |
| 10/13/2025 02:50:07.339 | 32.1152 | 143.8315 | 8389.4470 | 1888.7786 | 477042645.8 | 54486705.1 | 0.029294 | 0.017865 | 158.3515 | 7810950.7 | 0.011901 | 999.5519 | 1082.8478 | 127942637.3 | 0.023562 |
| 10/13/2025 02:55:07.332 | 32.8265 | 143.3471 | 8155.7389 | 1838.0694 | 463229418.9 | 52935977.5 | 0.025746 | 0.014067 | 154.1100 | 7586919.5 | 0.010215 | 971.2734 | 1052.2129 | 124322995.5 | 0.020175 |
| 10/13/2025 03:00:07.293 | 24.6086 | 143.4423 | 4826.4219 | 3921.6354 | 265481431.0 | 116941737.9 | 0.014945 | 0.009954 | 171.2495 | 8499203.8 | 0.005921 | 385.3128 | 417.4222 | 49320035.1 | 0.012710 |
| 10/13/2025 03:05:07.890 | 23.5365 | 143.4855 | 4523.3403 | 3661.7729 | 247474815.6 | 108958130.7 | 0.012031 | 0.007981 | 160.4245 | 7922633.4 | 0.004930 | 361.0621 | 391.1507 | 46215954.8 | 0.010563 |
| 10/13/2025 03:10:07.646 | 24.6213 | 143.6046 | 4599.2367 | 3726.6111 | 251965935.3 | 110948224.1 | 0.011871 | 0.008277 | 163.1334 | 8066427.0 | 0.005343 | 367.1226 | 397.7161 | 46991687.3 | 0.011711 |
| 10/13/2025 03:15:07.211 | 24.4124 | 144.2796 | 4548.5665 | 3681.9563 | 248862923.5 | 109566592.3 | 0.013079 | 0.008625 | 161.3139 | 7967008.6 | 0.005023 | 363.0049 | 393.2553 | 46464626.4 | 0.011489 |
| 10/13/2025 03:20:07.870 | 23.6381 | 143.9141 | 4419.5565 | 3572.0387 | 241251450.2 | 106195249.2 | 0.012370 | 0.007385 | 156.7117 | 7723324.4 | 0.004745 | 352.7188 | 382.1120 | 45148003.0 | 0.010511 |
| 10/13/2025 03:25:07.802 | 17.9274 | 143.1999 | 6472.5209 | 951.9549 | 363280151.7 | 25716683.3 | 0.011044 | 0.007698 | 145.7911 | 7144504.7 | 0.004667 | 160.5476 | 173.9265 | 20550087.1 | 0.008975 |
| 10/13/2025 03:30:07.884 | 21.8473 | 143.6508 | 8253.3360 | 1184.3723 | 468983799.9 | 32849976.8 | 0.015002 | 0.010047 | 184.5162 | 9204848.7 | 0.007054 | 197.7473 | 214.2262 | 25311648.7 | 0.011939 |
| 10/13/2025 03:35:07.261 | 5.1244 | 103.3353 | 444.2749 | 165.7031 | 5231780.7 | 1561056.0 | 0.005916 | 0.003801 | 14.7458 | 166096.6 | 0.002448 | 34.7512 | 37.6471 | 4448147.8 | 0.004650 |
| 10/13/2025 03:40:07.431 | 4.9457 | 104.1077 | 446.5241 | 166.2316 | 5258267.7 | 1566034.3 | 0.005316 | 0.003710 | 14.8149 | 166875.0 | 0.002300 | 34.8578 | 37.7626 | 4461800.6 | 0.004957 |
| 10/13/2025 03:45:07.265 | 5.0102 | 103.4858 | 444.7131 | 165.8061 | 5236941.2 | 1562026.0 | 0.005340 | 0.003374 | 14.7593 | 166248.3 | 0.002354 | 34.7719 | 37.6696 | 4450807.8 | 0.003951 |
| 10/13/2025 03:50:07.424 | 5.3110 | 103.9962 | 446.1996 | 166.1553 | 5254446.1 | 1565316.0 | 0.006179 | 0.003604 | 14.8049 | 166762.7 | 0.002391 | 34.8424 | 37.7460 | 4459830.7 | 0.004873 |
| 10/13/2025 03:55:07.375 | 4.9017 | 103.7158 | 445.3829 | 165.9635 | 5244829.5 | 1563508.6 | 0.005494 | 0.003898 | 14.7798 | 166480.1 | 0.002421 | 34.8037 | 37.7040 | 4454873.9 | 0.004336 |
| 10/13/2025 04:00:07.507 | 4.8982 | 104.8148 | 448.5833 | 166.7154 | 5282517.4 | 1570592.1 | 0.005502 | 0.003595 | 14.8782 | 167587.6 | 0.002140 | 34.9555 | 37.8684 | 4474300.2 | 0.004532 |
| 10/13/2025 04:05:07.735 | 5.2458 | 104.6549 | 448.1178 | 166.6060 | 5277035.6 | 1569561.8 | 0.005434 | 0.003583 | 14.8639 | 167426.5 | 0.002554 | 34.9334 | 37.8445 | 4471474.6 | 0.004757 |
| 10/13/2025 04:10:07.192 | 5.0559 | 103.7228 | 445.4032 | 165.9682 | 5245068.0 | 1563553.4 | 0.005438 | 0.003496 | 14.7805 | 166487.1 | 0.002500 | 34.8047 | 37.7051 | 4454996.8 | 0.005017 |
| 10/13/2025 04:15:07.804 | 5.1512 | 105.2022 | 449.7116 | 166.9804 | 5295804.3 | 1573089.4 | 0.005239 | 0.003401 | 14.9128 | 167978.1 | 0.002538 | 35.0090 | 37.9264 | 4481149.0 | 0.004368 |
| 10/13/2025 04:20:07.205 | 5.4561 | 105.4950 | 450.5644 | 167.1808 | 5305845.9 | 1574976.7 | 0.005547 | 0.003569 | 14.9390 | 168273.2 | 0.002174 | 35.0494 | 37.9702 | 4486324.9 | 0.004390 |
| 10/13/2025 04:25:07.580 | 5.0561 | 104.4173 | 447.4259 | 166.4434 | 5268887.5 | 1568030.3 | 0.005708 | 0.003327 | 14.8426 | 167187.1 | 0.002246 | 34.9006 | 37.8090 | 4467274.6 | 0.004710 |
| 10/13/2025 04:30:07.511 | 5.0966 | 104.2046 | 446.8064 | 166.2979 | 5261592.2 | 1566659.2 | 0.005613 | 0.003202 | 14.8236 | 166972.7 | 0.002150 | 34.8712 | 37.7771 | 4463514.2 | 0.004424 |
| 10/13/2025 04:35:07.301 | 5.0959 | 105.3720 | 450.2063 | 167.0967 | 5301629.1 | 1574184.2 | 0.005328 | 0.003529 | 14.9280 | 168149.3 | 0.002277 | 35.0324 | 37.9518 | 4484151.4 | 0.004388 |
| 10/13/2025 04:40:07.291 | 5.0916 | 104.9022 | 448.8380 | 166.7752 | 5285515.8 | 1571155.6 | 0.004943 | 0.003533 | 14.8860 | 167675.7 | 0.002338 | 34.9675 | 37.8815 | 4475845.7 | 0.004840 |
| 10/13/2025 04:45:07.690 | 4.8745 | 105.7383 | 451.2730 | 167.3473 | 5314190.8 | 1576545.2 | 0.005257 | 0.003246 | 14.9608 | 168518.4 | 0.002390 | 35.0830 | 38.0066 | 4490626.3 | 0.005141 |
| 10/13/2025 04:50:07.187 | 4.8661 | 106.0212 | 452.0970 | 167.5409 | 5323893.7 | 1578368.8 | 0.006116 | 0.003644 | 14.9861 | 168803.6 | 0.002425 | 35.1221 | 38.0489 | 4495627.7 | 0.004298 |

… (1,957 more rows and more columns in the original file)

## quote\_A\_fort\_meigs\_FM-26-3381.pdf

[Open the file](inputs/quote_A_fort_meigs_FM-26-3381.pdf) · PDF, 3 KB

```
Fort Meigs Technology Group  |  FM-26-3381
Page 1
Fort Meigs Technology Group
410 Louisiana Avenue, Perrysburg, OH 43551
QUOTATION
No. FM-26-3381
Date 6 August 2026
Valid to 30 September 2026
Prepared for
Portage Basin Grain Company, 2140 Front Street, Toledo, OH 43605
Attn: Diane George, Director of Information Technology
Contact
Ann Robertson, Senior Account Manager, arobertson@fortmeigstech.com, 419-555-0142
Customer reference
CR-2027-014, Option A
All-flash array for GRNSQL01
Replaces GRNSAN01. The existing database server stays in place and connects through your current 10 GbE
switch.
Specification
Array
2U, dual active controllers, 12 x 1.92 TB NVMe SSD, dual parity
Capacity
15.4 TB usable after parity and system space. 46 TB effective, assuming 3:1 compression
and deduplication.
Host connection
iSCSI, two 10 GbE paths per controller
Performance
Up to 150,000 IOPS at 8 KB, 70% read. Latency under 1 ms.
Typical power
780 W
Pricing
Item
Description
Qty
Unit
Extended
1
All-flash array, 12 x 1.92 TB, with software
1
$96,400.00
$96,400.00
2
Support, 24x7 with 4-hour parts, 5 years
1
$27,900.00
$27,900.00
3
Optics and cabling
1
$1,860.00
$1,860.00
4
Installation, LUN layout and data migration
1
$7,500.00
$7,500.00
Total before tax
$133,660.00
Terms
1. Support starts on the date of installation.
2. Delivery six weeks after receipt of order.
3. Payment net 30. Sales tax is added at invoice.
```

## quote\_B\_black\_swamp\_Q20260730-2.pdf

[Open the file](inputs/quote_B_black_swamp_Q20260730-2.pdf) · PDF, 4 KB

```
Black Swamp Data Systems  |  Q20260730-2
Page 1
Black Swamp Data Systems
1055 East Wooster Street, Bowling Green, OH 43402
QUOTATION
No. Q20260730-2
Date 30 July 2026
Valid to 30 September 2026
Prepared for
Portage Basin Grain Company, 2140 Front Street, Toledo, OH 43605
Attn: Diane George, Director of Information Technology
Contact
Carl Jacobs, Solutions Consultant, cjacobs@blackswampdata.com, 419-555-0177
Customer reference
CR-2027-014, Option B
Large-memory database server with SQL Server Enterprise Edition
Replaces GRNSQL01 and keeps GRNSAN01. With 1 TB of memory the working data is held in RAM, so reads no longer
depend on the storage array. Enterprise Edition is needed to use that memory.
Specification
Server
2U, 2 x Intel Xeon Gold 6534, 8 cores each, 3.9 GHz base (16 cores)
Memory
1 TB (16 x 64 GB DDR5)
Local storage
2 x 480 GB M.2, mirrored, operating system only
Network
2 x dual-port 10/25 GbE. Connects to GRNSAN01 by iSCSI.
Operating system
Windows Server 2025 Standard, 16 cores
Typical power
620 W
Pricing
Item
Description
Qty
Unit
Extended
1
Database server as specified, with 5-year 24x7 4-hour support
1
$61,300.00
$61,300.00
2
SQL Server step-up, Standard to Enterprise, two-core pack
8
$11,178.00
$89,424.00
3
SQL Server Enterprise Software Assurance, two-core pack, first year
8
$3,781.00
$30,248.00
4
Installation and cutover
1
$4,800.00
$4,800.00
Total before tax
$185,772.00
Terms
1. Software Assurance is billed at the same rate each year after the first. It replaces your Standard Edition Software Assurance.
2. Step-up licences require active Software Assurance on the Standard Edition licences they replace.
3. Delivery five weeks after receipt of order.
4. Payment net 30. Sales tax is added at invoice.
```

## quote\_C\_harborlight\_HL-10927.pdf

[Open the file](inputs/quote_C_harborlight_HL-10927.pdf) · PDF, 4 KB

```
Harborlight Systems, Inc.  |  HL-10927
Page 1
Harborlight Systems, Inc.
733 Adams Street, Toledo, OH 43604
QUOTATION
No. HL-10927
Date 11 August 2026
Valid to 30 September 2026
Prepared for
Portage Basin Grain Company, 2140 Front Street, Toledo, OH 43605
Attn: Diane George, Director of Information Technology
Contact
Emily Peterson, Account Executive, epeterson@harborlightsystems.com, 419-555-0119
Customer reference
CR-2027-014, Option C
Two-node database server pair with local NVMe storage
Replaces both GRNSQL01 and GRNSAN01. Each node holds a full copy of the databases on its own drives. SQL
Server Standard Edition basic availability groups keep the second node in step.
Specification
Each node
2U, 1 x AMD EPYC 9175F, 16 cores, 4.2 GHz base
Memory per node
192 GB (12 x 16 GB DDR5)
Data drives per node
8 x 3.84 TB NVMe, mixed use, 3 drive writes per day, hardware RAID 10. 15.36 TB
usable.
Boot drives per node
2 x 480 GB M.2, mirrored
Network per node
Dual-port 25 GbE, direct cable between nodes for replication. Dual-port 10 GbE to your
switch.
Operating system
Windows Server 2025 Standard, 16 cores, one licence per node
Typical power
540 W per node
Pricing
Item
Description
Qty
Unit
Extended
1
Database server node as specified
2
$58,900.00
$117,800.00
2
Support, 24x7 with 4-hour parts, 5 years, per node
2
$7,350.00
$14,700.00
3
Direct-attach cables, optics and rail kits
1
$1,800.00
$1,800.00
4
Installation, cluster and availability group setup, data migration,
one failover test
1
$14,400.00
$14,400.00
Total before tax
$148,700.00
Optional items, not included in the total
OPT-1
Memory upgrade to 384 GB (12 x 32 GB) per node, price for both nodes
$10,320.00
OPT-2
SQL Server 2022 Standard, two-core pack, 8 packs at $3,945.00. For the second
node if your Software Assurance does not cover it.
$31,560.00
Terms
1. Price assumes customer-supplied SQL Server licences.
2. Support starts on the date of shipment.
3. Delivery seven weeks after receipt of order.
4. Payment net 30. Sales tax is added at invoice.
```

## quote\_D\_great\_lakes\_GLH-5520.pdf

[Open the file](inputs/quote_D_great_lakes_GLH-5520.pdf) · PDF, 4 KB

```
Great Lakes Hosted Systems  |  GLH-5520
Page 1
Great Lakes Hosted Systems
88 East Broad Street, Columbus, OH 43215
SERVICE PROPOSAL
No. GLH-5520
Date 4 August 2026
Valid to 30 September 2026
Prepared for
Portage Basin Grain Company, 2140 Front Street, Toledo, OH 43605
Attn: Diane George, Director of Information Technology
Contact
Solutions Desk, solutions@greatlakeshosted.com, 614-555-0160
Customer reference
CR-2027-014, Option D
Hosted SQL Server, dedicated database tier
Replaces both GRNSQL01 and GRNSAN01 with a dedicated managed instance in our Columbus data center. Your
application servers stay in Toledo.
Specification
Compute
16 dedicated vCPU, 256 GB memory
Storage
NVMe tier, 14 TB included, up to 40,000 IOPS
Database engine
SQL Server 2022. Licence included in the monthly fee.
Availability
Standby copy in a second room. Failover within 15 minutes, data loss up to 1 minute.
Backups
Daily full and 15-minute log backups, kept 35 days
Connection
Private circuit, Toledo to Columbus, 1 Gb/s
Pricing
Item
Description
Qty
Unit
Extended
1
Onboarding and data migration, one time
1
$14,500.00
$14,500.00
2
Hosted database instance, per month, first year
12
$8,150.00
$97,800.00
3
Private circuit, per month
12
$640.00
$7,680.00
First-year total before tax
$119,980.00
Terms
1. Term 60 months from service start.
2. The instance fee rises 3% on each anniversary of the service start. The circuit fee is fixed for the term.
3. Early termination: 50% of the remaining instance fees.
4. Onboarding takes six weeks from signature.
```

## replay\_test\_results.xlsx

[Open the file](inputs/replay_test_results.xlsx) · Excel workbook, 12 KB

**Sheet: Method**

| AgriCore replay tests, July 2026 |   |
|---|---|
| M. Nunez, 3 Aug 2026 |   |
| Item | Detail |
| Purpose | Replay the same captured harvest load against each option, on loaned or trial equipment built to the quoted specification. |
| Source load | AgriCore capture from GRNSQL01, Friday 17 Oct 2025, 14:00 to 16:00, the busiest two hours of harvest 2025. |
| Load factor | 1.0 = the capture as recorded. 1.75 = the same statements at 1.75 times the session and ticket rate. |
| Interactive runs | Two hours each. Three good runs per option and load factor. Database restored between runs. |
| Nightly runs | One full POS\_NIGHTLY run per option and load factor, using 17 Oct 2025 data. At 1.75 the ticket and contract rows were multiplied to match. |
| Baseline | GRNSQL01 and GRNSAN01 as they are today. Baseline, A and B ran on weekends with AgriCore closed to users. |
| Option A | Fort Meigs loaner all-flash array, connected to GRNSQL01 over the existing 10 GbE switch. GRNSQL01 otherwise unchanged. |
| Option B | Black Swamp loaner server, SQL Server Enterprise evaluation, 960 GB max server memory, warmed before each run. Data, log and tempdb on GRNSAN01. |
| Option C | Harborlight loaner pair, local NVMe, SQL Server Standard. Basic availability groups with synchronous commit to the second node for the whole test. |
| Option D | Great Lakes trial instance in Columbus. Application servers stayed in Toledo, as they will. Round trip measured at 11 ms. One ticket save makes 38 round trips. |
| Save time | Seconds from the Save click to confirmation at the scale house workstation. Percentiles are over all ticket saves in the run. |
| CPU | Average % Processor Time on the database server over the two hours. |
| Failover test | Option C: power pulled on the active node during a 1.0 replay, 16 Jul 2026. Service back in 24 seconds, no committed ticket lost. Not tested on D; the provider states 15 minutes. A and B each have one database server, so there was nothing to test. |

**Sheet: Interactive runs**

| Two-hour replay runs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Option | Load factor | Started | Result | Ticket save p50 (s) | Ticket save p95 (s) | Ticket save p99 (s) | Data read avg (ms) | Log write avg (ms) | CPU avg (%) | Note |
| BASE-01 | Baseline | 1 | 2026-07-11 06:00 | good | 0.72 | 2.45 | 4.09 | 20.26 | 8.46 | 41.2 |   |
| BASE-02 | Baseline | 1 | 2026-07-11 08:45 | good | 0.7 | 2.38 | 4.1 | 21.7 | 8.53 | 41.9 |   |
| BASE-03 | Baseline | 1 | 2026-07-11 11:28 | good | 0.72 | 2.38 | 4.13 | 20.49 | 8.6 | 40.8 |   |
| BASE-04 | Baseline | 1.75 | 2026-07-11 22:19 | good | 2.34 | 7.06 | 12.58 | 49.19 | 22.24 | 52.1 |   |
| BASE-05 | Baseline | 1.75 | 2026-07-12 01:05 | good | 2.4 | 7.01 | 12.35 | 48.25 | 22.24 | 51.7 |   |
| BASE-06 | Baseline | 1.75 | 2026-07-12 03:48 | good | 2.26 | 7.06 | 12.34 | 49.92 | 21.89 | 51.8 |   |
| C-01 | C | 1 | 2026-07-14 09:00 | good | 0.15 | 0.32 | 0.62 | 0.25 | 0.52 | 24.6 |   |
| C-02 | C | 1 | 2026-07-14 11:40 | good | 0.15 | 0.32 | 0.59 | 0.23 | 0.51 | 25.7 |   |
| C-03 | C | 1 | 2026-07-14 14:21 | good | 0.15 | 0.31 | 0.6 | 0.24 | 0.52 | 24.8 |   |
| C-04 | C | 1.75 | 2026-07-14 19:43 | good | 0.19 | 0.46 | 0.85 | 0.37 | 0.69 | 44.6 |   |
| C-05 | C | 1.75 | 2026-07-14 22:27 | good | 0.19 | 0.46 | 0.88 | 0.36 | 0.71 | 44.8 |   |
| C-06 | C | 1.75 | 2026-07-15 01:11 | good | 0.19 | 0.45 | 0.88 | 0.38 | 0.71 | 43.1 |   |
| A-01 | A | 1 | 2026-07-18 06:00 | good | 0.23 | 0.54 | 0.95 | 0.92 | 0.77 | 45.1 |   |
| A-02 | A | 1 | 2026-07-18 08:41 | good | 0.25 | 0.53 | 0.94 | 0.91 | 0.8 | 45 |   |
| A-03 | A | 1 | 2026-07-18 11:19 | good | 0.24 | 0.54 | 0.94 | 0.92 | 0.78 | 45.2 |   |
| A-04 | A | 1.75 | 2026-07-18 17:50 | good | 0.33 | 0.87 | 1.56 | 1.27 | 1.03 | 80.8 |   |
| A-05 | A | 1.75 | 2026-07-18 20:36 | void | 0.44 | 1.57 | 3.58 | 3.58 | 1.73 | 93.1 | VOID. Weekly integrity check was still enabled on GRNSQL01 and overlapped the run. Disabled and repeated. |
| A-06 | A | 1.75 | 2026-07-18 23:14 | good | 0.33 | 0.82 | 1.53 | 1.28 | 1.03 | 80.3 |   |
| A-07 | A | 1.75 | 2026-07-19 01:57 | good | 0.33 | 0.84 | 1.53 | 1.28 | 1.04 | 79 |   |
| B-01 | B | 1 | 2026-07-25 06:00 | good | 0.37 | 1.2 | 2.04 | 0.35 | 7.61 | 30.3 |   |
| B-02 | B | 1 | 2026-07-25 08:40 | good | 0.38 | 1.21 | 2.12 | 0.36 | 7.82 | 29.3 |   |
| B-03 | B | 1 | 2026-07-25 11:20 | good | 0.39 | 1.21 | 2.11 | 0.34 | 7.89 | 29.3 |   |
| B-04 | B | 1.75 | 2026-07-25 18:52 | good | 0.63 | 2.02 | 3.71 | 0.6 | 16.25 | 52.3 |   |
| B-05 | B | 1.75 | 2026-07-25 21:34 | good | 0.6 | 2 | 3.78 | 0.6 | 15.93 | 52.6 |   |
| B-06 | B | 1.75 | 2026-07-26 00:12 | good | 0.63 | 1.99 | 3.81 | 0.6 | 16.21 | 55 |   |
| D-01 | D | 1 | 2026-07-28 07:00 | good | 0.58 | 0.89 | 1.56 | 0.87 | 1.1 | 34.1 |   |
| D-02 | D | 1 | 2026-07-28 09:44 | void |   |   |   |   |   |   | VOID. Trial VPN tunnel dropped 47 minutes in. Repeated. |
| D-03 | D | 1 | 2026-07-28 12:30 | good | 0.59 | 0.87 | 1.55 | 0.85 | 1.12 | 33.8 |   |
| D-04 | D | 1 | 2026-07-28 15:08 | good | 0.58 | 0.93 | 1.55 | 0.84 | 1.15 | 34.7 |   |
| D-05 | D | 1.75 | 2026-07-28 21:12 | good | 0.67 | 1.16 | 2.03 | 1.35 | 1.55 | 59.2 |   |
| D-06 | D | 1.75 | 2026-07-28 23:53 | good | 0.68 | 1.14 | 2 | 1.34 | 1.56 | 59.4 |   |
| D-07 | D | 1.75 | 2026-07-29 02:39 | good | 0.72 | 1.13 | 2.03 | 1.33 | 1.59 | 60.5 |   |

**Sheet: Nightly runs**

| Nightly position and settlement run, minutes by step |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Option | Load factor | Started | 1 Ticket roll-up | 2 Contract match | 3 Settlement pricing | 4 Position build | 5 GL post | 6 ReportSnap rebuild | Total minutes | Note |
| BASE-N1 | Baseline | 1 | 2026-07-11 14:14 | 51 | 105 | 103 | 113 | 42 | 26 | 440 |   |
| BASE-N2 | Baseline | 1.75 | 2026-07-12 06:28 |   |   |   |   |   |   |   | Stopped at 600 minutes during step 4. Not completed. |
| C-N1 | C | 1 | 2026-07-14 17:04 | 14 | 27 | 27 | 29 | 11 | 6 | 114 |   |
| C-N2 | C | 1.75 | 2026-07-15 03:55 | 24 | 48 | 48 | 49 | 18 | 12 | 199 |   |
| A-N1 | A | 1 | 2026-07-18 13:59 | 22 | 43 | 46 | 46 | 18 | 11 | 186 |   |
| A-N2 | A | 1.75 | 2026-07-19 04:35 | 37 | 77 | 81 | 82 | 29 | 19 | 325 |   |
| B-N1 | B | 1 | 2026-07-25 14:05 | 26 | 61 | 59 | 60 | 22 | 14 | 242 |   |
| B-N2 | B | 1.75 | 2026-07-26 02:53 | 51 | 101 | 103 | 110 | 41 | 25 | 431 |   |
| D-N1 | D | 1 | 2026-07-28 17:49 | 19 | 35 | 40 | 40 | 14 | 10 | 158 |   |
| D-N2 | D | 1.75 | 2026-07-29 05:25 | 32 | 69 | 61 | 68 | 26 | 17 | 273 |   |

**Sheet: Storage ceiling**

| Raw storage limits from DiskSpd |   |   |   |   |   |
|---|---|---|---|---|---|
| Ten-minute runs, queue depth raised until IOPS stopped rising. |   |   |   |   |   |
| Option | Storage | Max IOPS, 8 KB, 70/30 read/write | Read ms at max | Write ms at max | Max MB/s, 512 KB sequential read |
| Baseline and B | GRNSAN01 | 14900 | 61.4 | 38.2 | 840 |
| A | All-flash array, 10 GbE iSCSI, 2 paths | 141600 | 0.88 | 0.61 | 2180 |
| C | Local NVMe, hardware RAID 10 | 588000 | 0.21 | 0.09 | 18400 |
| D | Provider NVMe tier | 42000 | 1.46 | 1.12 | 1250 |
