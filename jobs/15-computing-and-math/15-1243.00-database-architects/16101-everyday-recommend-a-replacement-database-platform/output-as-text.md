# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AgriCore\_option\_evaluation.xlsx

[Open the file](output/AgriCore_option_evaluation.xlsx) · Excel workbook, 448 KB

**Sheet: Summary**

| AgriCore database platform: option evaluation |   |   |   |   |   |
|---|---|---|---|---|---|
| Capital request CR-2027-014. Every figure on this sheet is a live formula. Change inputs on the Assumptions sheet. |   |   |   |   |   |
| Recommendation: buy option C, Harborlight quote HL-10927 |   |   |   |   |   |
| Quoted price | 148700 | Before sales tax. Lines are on the Purchase order sheet. |   |   |   |
| Five-year cost | 196513 | 1 February 2027 to 31 January 2032 |   |   |   |
| Meets every requirement within the capital limit | C | Live. If this stops saying C after a change, revisit the recommendation. |   |   |   |
| Lowest five-year cost | C | Live |   |   |   |
| Load used, compared with 17 October 2025 | 1.6808 | Inside the range tested |   |   |   |
| Results at harvest 2031 load |   |   |   |   |   |
|   | Today | A: flash storage, keep server | B: big-memory server, keep storage | C: two-server pair | D: hosted in Columbus |
| R1: 95 in 100 ticket saves within (s) | 6.6153 | 0.815 | 1.9298 | 0.4438 | 1.1206 |
| R1: 99 in 100 ticket saves within (s) | 11.6562 | 1.485 | 3.612 | 0.8454 | 1.977 |
| R2: nightly run finishes | Not finished | 04:42 | 06:24 | 02:41 | 03:52 |
| R3: average data read (ms) | 46.5092 | 1.2435 | 0.5769 | 0.358 | 1.2951 |
| R3: average log write (ms) | 20.8694 | 1.0103 | 15.3592 | 0.6861 | 1.5258 |
| R4: average processor use | 0.5089 | 0.7681 | 0.5112 | 0.424 | 0.5735 |
| R5: back in service (minutes) | 340 | 340 | 340 | 0.4 | 15 |
| R6: space free, 31 January after harvest | 0.0768 | 0.3286 | 0.0768 | 0.3268 | 0.2614 |
| Requirements met, of six | 1 | 3 | 1 | 6 | 5 |
| First harvest it falls short, 2027 to 2031 | Already short | 2027 | 2027 | None | 2028 |
| Shaded = misses the requirement. With the agreed assumptions: option A is short from 2027 because it still has only one server. Its processor passes 70% from harvest 2030 and its nightly run overruns from harvest 2031. |   |   |   |   |   |
| Cost |   |   |   |   |   |
|   |   | A | B | C | D |
| Price on the quote (D: first year) |   | 133660 | 185772 | 148700 | 119980 |
| Within the capital limit? |   | Yes | No, board vote | Yes | Yes |
| Five-year cost |   | 228051 | 402311 | 196513 | 572133 |
| More than option C |   | 31538 | 205798 | 0 | 375621 |
| Sheets |   |   |   |   |   |
| Assumptions | Every input, with its source. Change numbers here. |   |   |   |   |
| Current workload | What is slowing AgriCore down today |   |   |   |   |
| 2031 sizing | Growth to harvest 2031: load, tickets, storage, space |   |   |   |   |
| Results | Test averages, estimates at 2031 load, pass or fail, harvest by harvest |   |   |   |   |
| Five-year cost | Cost by line and year for each option |   |   |   |   |
| Purchase order | Order lines, terms to change, dates |   |   |   |   |
| Memo check | Calculated figures in the memo beside their live values |   |   |   |   |
| Data replay, Data nightly, Data perfmon | Measured data as supplied |   |   |   |   |

**Sheet: Assumptions**

| Assumptions and inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on yellow = an input you can change. Each has its source. Everything else in the workbook calculates from here and from the measured data sheets. |   |   |   |   |   |   |
| 1. Requirements |   |   |   |   |   |   |
| Ref | Item | Value | Unit | Qty | Source | Note |
| 1 | R1: ticket save, 95th percentile, no more than | 1 | seconds |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 2 | R1: ticket save, 99th percentile, no more than | 2 | seconds |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 3 | R2: nightly run starts | 23:30 | time |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 4 | R2: nightly run finished by | 04:30 | time |   | AgriCore\_performance\_requirements.docx, s.2 | Gives a 300-minute window |
| 5 | R3: average data read, no more than | 5 | ms |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 6 | R3: average log write, no more than | 2 | ms |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 7 | R4: average processor use, no more than | 0.7 | of capacity |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 8 | R5: back in service within | 60 | minutes |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 9 | R5: data lost, no more than | 5 | minutes |   | AgriCore\_performance\_requirements.docx, s.2 |   |
| 10 | R6: usable capacity free, at least | 0.2 | of capacity |   | AgriCore\_performance\_requirements.docx, s.2 | Measured on 31 January after the target harvest |
| 2. Load and growth |   |   |   |   |   |   |
| Ref | Item | Value | Unit | Qty | Source | Note |
| 11 | Tickets on the busiest day, 17 October 2025 | 4765 | tickets |   | AgriCore\_performance\_requirements.docx, s.3; same figure in GRNSQL01\_diagnostics.xlsx, Nightly run |   |
| 12 | Peak load growth a year, from harvest 2025 | 0.07 | a year |   | AgriCore\_performance\_requirements.docx, s.3 |   |
| 13 | One-time increase in peak load, Deshler and Holgate | 0.12 | once |   | AgriCore\_performance\_requirements.docx, s.3 |   |
| 14 | First harvest with Deshler and Holgate | 2027 | harvest |   | AgriCore\_performance\_requirements.docx, s.3 |   |
| 15 | Harvest the platform must be sized for | 2031 | harvest |   | AgriCore\_performance\_requirements.docx, s.2 | Keep between 2027 and 2031 |
| 16 | Database size, 31 July 2026 | 4610 | GB (1,024 MB) |   | GRNSQL01\_diagnostics.xlsx, Database size, G17 | All AgriCore databases, logs and tempdb |
| 17 | Date of that size | 2026-07-31 | date |   | GRNSQL01\_diagnostics.xlsx, Database size, A17 |   |
| 18 | Database growth a year | 0.12 | a year |   | AgriCore\_performance\_requirements.docx, s.3 | Applied to the whole total. Logs and tempdb have stayed at 260 GB, so this is slightly cautious. |
| 19 | One-time increase in size, Deshler and Holgate | 0.12 | once |   | AgriCore\_performance\_requirements.docx, s.3 |   |
| 20 | Terabytes (as drives are sold) in 1,000 GB as SQL Server counts them | 1.0737 | factor |   | Arithmetic: 1,024³ ÷ 1,000³ | SQL Server GB are 7.4% larger than the GB in the quotes. Set to 1 to see that no pass or fail depends on it. |
| 3. Limits and dates |   |   |   |   |   |   |
| Ref | Item | Value | Unit | Qty | Source | Note |
| 21 | Capital available in fiscal 2027, before sales tax | 165000 | \$ |   | AgriCore\_performance\_requirements.docx, s.4 | Above this needs a board vote in December |
| 22 | Harvest freeze starts | 2026-09-08 | date |   | AgriCore\_performance\_requirements.docx, s.4 |   |
| 23 | Harvest freeze ends | 2026-12-04 | date |   | AgriCore\_performance\_requirements.docx, s.4 | Deliveries and work on equipment not in service are allowed during it |
| 24 | Cutover complete by | 2027-01-31 | date |   | AgriCore\_performance\_requirements.docx, s.4 |   |
| 25 | Orders issued by, to hold prices | 2026-09-30 | date |   | AgriCore\_performance\_requirements.docx, s.4; "Valid to" on each quote |   |
| 26 | Planned order date | 2026-09-11 | date |   | Judgment: the day after the committee meets on 10 September |   |
| 4. Cost rules |   |   |   |   |   |   |
| Ref | Item | Value | Unit | Qty | Source | Note |
| 27 | Cost period starts | 2027-02-01 | date |   | AgriCore\_performance\_requirements.docx, s.5 |   |
| 28 | Electricity price | 0.118 | \$ per kWh |   | AgriCore\_performance\_requirements.docx, s.5 |   |
| 29 | Hours a year | 8760 | hours |   | AgriCore\_performance\_requirements.docx, s.5 |   |
| 30 | Multiplier to cover cooling | 1.5 | times |   | AgriCore\_performance\_requirements.docx, s.5 |   |
| 5. Equipment and licenses we already own |   |   |   |   |   |   |
| Ref | Item | Value | Unit | Qty | Source | Note |
| 31 | GRNSQL01 hardware maintenance | 2150 | \$ a year |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 5 | Renewed each 1 February |
| 32 | GRNSQL01 maintenance, last renewal offered | 2029-02-01 | date |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 5 | Cover then ends 31 January 2030 |
| 33 | GRNSQL01 replacement, like for like | 38500 | \$ once |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 6 | Only option A keeps GRNSQL01. Placed in the year after its last cover ends. Includes 5-year support. |
| 34 | GRNSAN01 third-party maintenance | 16400 | \$ a year |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 8 | Only option B keeps GRNSAN01. Maker's cover is prepaid to 31 March 2027. |
| 35 | GRNSAN01 third-party maintenance starts | 2027-04-01 | date |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 8 |   |
| 36 | Count GRNSAN01 maintenance by the month or by whole contract year? | Month | Month / Year |   | Judgment: by the month, so only the 58 months inside the five-year period count | "Year" counts five full annual payments (\$82,000). It adds \$2,733 to option B only. |
| 37 | SQL Server Standard Software Assurance, two-core pack | 986 | \$ a year each | 8 | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 9; Server, row 12 | Renews each 1 February. Counted for A and C. B replaces it with Enterprise cover. D includes its own license, so it is dropped. |
| 38 | Power draw, GRNSQL01 | 510 | watts |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 10 | Also used for its replacement under option A (judgment: like for like) |
| 39 | Power draw, GRNSAN01 | 1480 | watts |   | GRNSQL01\_diagnostics.xlsx, Existing equipment, row 11 |   |
| 40 | Restore time with one database server | 340 | minutes |   | GRNSQL01\_diagnostics.xlsx, Server, row 18 | Last restore drill, 18 April 2026: 5 h 40 min. Applied to A and B. |
| 41 | Data at risk with one database server | 15 | minutes |   | GRNSQL01\_diagnostics.xlsx, Server, row 17 | Time between log backups. Applied to A and B. |
| 42 | GRNSAN01 usable capacity | 11.2 | TB |   | GRNSQL01\_diagnostics.xlsx, Server, row 14 |   |
| 6. Option A: Fort Meigs FM-26-3381 |   |   |   |   |   |   |
| Ref | Item | Value or unit price | Unit | Qty | Source | Note |
| 43 | All-flash array, 12 x 1.92 TB, with software | 96400 | \$ each | 1 | quote\_A, item 1 |   |
| 44 | Support, 24x7 with 4-hour parts, 5 years | 27900 | \$ each | 1 | quote\_A, item 2 |   |
| 45 | Optics and cabling | 1860 | \$ each | 1 | quote\_A, item 3 |   |
| 46 | Installation, LUN layout and data migration | 7500 | \$ each | 1 | quote\_A, item 4 |   |

… (47 more rows in the original file)

**Sheet: Current workload**

| What is slowing AgriCore down today |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| GRNSQL01 and GRNSAN01, harvest 2025. Yellow cells are measured figures copied from the source files. |   |   |   |   |   |   |   |   |
| 1. The two busiest hours, Friday 17 October 2025, 14:00 to 16:00 |   |   |   |   |   |   |   |   |
| Measure | Figure | Limit or ceiling | Share of ceiling | How it is worked out |   |   |   |   |
| Window starts | 2025-10-17 14:01 |   |   | 24 five-minute samples. Each sample covers the five minutes before its time stamp. |   |   |   |   |
| Window ends | 2025-10-17 16:01 |   |   | Source: Data perfmon. Same window as the wait and file figures below. |   |   |   |   |
| Average processor use | 0.4098 | 0.7 | 0.5854 | The processor is not the constraint |   |   |   |   |
| Average storage operations a second | 11337.3 | 14900 | 0.7609 | Ceiling is the most GRNSAN01 could do in the DiskSpd test |   |   |   |   |
| Busiest five minutes, storage operations a second | 12618.3 | 14900 | 0.8469 |   |   |   |   |   |
| Average data read (ms) | 20.767 | 5 | 4.1534 | Weighted over the data files in section 3 |   |   |   |   |
| Average log write (ms) | 8.7777 | 2 | 4.3888 | Weighted over the log files in section 3 |   |   |   |   |
| Share of waiting time spent on storage | 0.8239 |   |   | Section 2. Includes the commit-to-log wait on every ticket save. |   |   |   |   |
| Cross-check: operations a second from file statistics | 11286.9 | 11337.3 | 0.9956 | Second source, same two hours. Agrees with the counters within 1%. |   |   |   |   |
| 2. What AgriCore was waiting for, same two hours |   |   |   |   |   |   |   |   |
| Source: GRNSQL01\_diagnostics.xlsx, sheet Waits. Grouping is ours. |   |   |   |   |   |   |   |   |
| Wait type | Waits | Seconds | Average ms | Share of time | Group |   |   |   |
| PAGEIOLATCH\_SH | 1463200 | 30082 | 20.559 | 0.5053 | Storage |   |   |   |
| WRITELOG | 1216400 | 11414.3 | 9.3837 | 0.1917 | Storage |   |   |   |
| PAGEIOLATCH\_EX | 231900 | 4578.8 | 19.7447 | 0.0769 | Storage |   |   |   |
| IO\_COMPLETION | 172300 | 2971.6 | 17.2467 | 0.0499 | Storage |   |   |   |
| CXPACKET | 1984100 | 2817.4 | 1.42 | 0.0473 | Processor |   |   |   |
| LCK\_M\_X | 8120 | 2533.4 | 311.995 | 0.0426 | Queue behind another save |   |   |   |
| LCK\_M\_U | 5210 | 1398.4 | 268.407 | 0.0235 | Queue behind another save |   |   |   |
| ASYNC\_NETWORK\_IO | 802600 | 1372.4 | 1.7099 | 0.0231 | Other |   |   |   |
| SOS\_SCHEDULER\_YIELD | 3120500 | 967.4 | 0.31 | 0.0162 | Processor |   |   |   |
| PAGELATCH\_EX | 911300 | 565 | 0.62 | 0.0095 | Other |   |   |   |
| CXSYNC\_PORT | 402200 | 374 | 0.9299 | 0.0063 | Processor |   |   |   |
| PAGELATCH\_UP | 288700 | 167.4 | 0.5798 | 0.0028 | Other |   |   |   |
| LATCH\_EX | 361000 | 130 | 0.3601 | 0.0022 | Other |   |   |   |
| BACKUPIO | 11900 | 94 | 7.8992 | 0.0016 | Backup |   |   |   |
| RESOURCE\_SEMAPHORE | 41 | 66.8 | 1629.27 | 0.0011 | Other |   |   |   |
| THREADPOOL | 0 | 0 | 0 | 0 | Processor |   |   |   |
| 3. File activity, same two hours |   |   |   |   |   |   |   |   |
| Source: GRNSQL01\_diagnostics.xlsx, sheet File IO. |   |   |   |   |   |   |   |   |
| Database | File | Volume | Reads | GB read | Avg read ms | Writes | GB written | Avg write ms |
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
| 4. The nightly position and settlement run, harvest 2025 |   |   |   |   |   |   |   |   |
| Measure | Figure | Limit or ceiling | Share of ceiling | How it is worked out |   |   |   |   |
| Nights recorded | 54 |   |   | 22 September to 14 November 2025 |   |   |   |   |
| Nights that finished after the 04:30 target | 27 | 54 | 0.5 |   |   |   |   |   |
| Longest run, minutes | 440 | 300 | 1.4667 | Night of 17 October |   |   |   |   |
| Longest run, finish time | 06:50 | 04:30 |   |   |   |   |   |   |
| Run window starts | 2025-10-17 23:30 |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: 2031 sizing**

| Load and size from harvest 2025 to harvest 2031 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Growth rules from the agreed requirements, section 3. |   |   |   |   |   |   |   |
| 1. Load by harvest |   |   |   |   |   |   |   |
| Harvest | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| Load compared with 17 October 2025 | 1 | 1.07 | 1.2823 | 1.372 | 1.4681 | 1.5709 | 1.6808 |
| Tickets on the busiest day | 4765 | 5098.55 | 6110.1 | 6537.81 | 6995.46 | 7485.14 | 8009.1 |
| Storage operations a second, two busiest hours (no change in memory) | 11337.3 | 12130.9 | 14537.7 | 15555.3 | 16644.2 | 17809.3 | 19055.9 |
| Storage operations a second, busiest five minutes | 12618.3 | 13501.6 | 16180.3 | 17313 | 18524.9 | 19821.6 | 21209.1 |
| 2. Database size on 31 January after each harvest |   |   |   |   |   |   |   |
| Harvest | 2025 | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| Date | 2026-01-31 | 2027-01-31 | 2028-01-31 | 2029-01-31 | 2030-01-31 | 2031-01-31 | 2032-01-31 |
| Years since the last measured size | Measured | 0.5 | 1.5 | 2.5 | 3.5 | 4.5 | 5.5 |
| Size in GB as SQL Server counts (1,024 MB) | 4361 | 4878.77 | 6119.92 | 6854.31 | 7676.83 | 8598.05 | 9629.82 |
| Size in TB as drives are sold | 4.6826 | 5.2385 | 6.5712 | 7.3598 | 8.2429 | 9.2321 | 10.3399 |
| 3. Space left on each option on 31 January after each harvest |   |   |   |   |   |   |   |
| Usable capacity free | Capacity, TB | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| A: all-flash array | 15.4 | 0.6598 | 0.5733 | 0.5221 | 0.4647 | 0.4005 | 0.3286 |
| B: existing GRNSAN01 | 11.2 | 0.5323 | 0.4133 | 0.3429 | 0.264 | 0.1757 | 0.0768 |
| C: each node | 15.36 | 0.6589 | 0.5722 | 0.5208 | 0.4634 | 0.399 | 0.3268 |
| D: hosted | 14 | 0.6258 | 0.5306 | 0.4743 | 0.4112 | 0.3406 | 0.2614 |
| Target: at least | 0.2 |   |   |   |   |   |   |
| 4. What the new platform has to carry at the target harvest |   |   |   |   |   |   |   |
| Measure | Figure |   | How it is worked out |   |   |   |   |
| Target load factor | 1.6808 |   | Growth compounded from 2025, times the one-time increase for the two elevators |   |   |   |   |
| Tickets on the busiest day | 8009.1 |   | Section 1 |   |   |   |   |
| Storage operations a second, busiest five minutes | 21209.1 |   | Section 1. The most each can do: GRNSAN01 14,900, A 141,600, C 588,000, D 42,000 (40,000 in the quote) |   |   |   |   |
| Database size, TB as drives are sold | 10.3399 |   | Section 2 |   |   |   |   |
| Smallest usable capacity that leaves the target free, TB | 12.9249 |   | Size ÷ (1 − free space target) |   |   |   |   |
| Longest nightly run allowed, minutes | 300 |   | 23:30 to 04:30 |   |   |   |   |
| 5. Check on the growth rates: history |   |   |   |   |   |   |   |
| Tickets on the busiest day | 2021 | 2022 | 2023 | 2024 | 2025 |   | Growth a year |
| Requirements, section 3 | 3634 | 3871 | 4168 | 4447 | 4765 |   | 0.0701 |
| Database size at 31 July, GB | 2023 | 2024 | 2025 | 2026 |   |   | Growth a year |
| GRNSQL01\_diagnostics.xlsx, Database size | 3281 | 3674 | 4128 | 4610 |   |   | 0.12 |
| Both agreed growth rates match the history. |   |   |   |   |   |   |   |

**Sheet: Results**

| Replay results against the six requirements |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Averages of the good runs, worked to each harvest's load by straight line between the two loads tested (1.0 and 1.75). |   |   |   |   |   |   |   |   |
| 1. Average of the good runs at each load tested |   |   |   |   |   |   |   |   |
| Measure | Load | Today | A | B | C | D | Limit |   |
| Lower load tested | 1 |   |   |   |   |   |   |   |
| Higher load tested | 1.75 |   |   |   |   |   |   |   |
| Ticket save, 95 in 100 within (s) | 1 | 2.4033 | 0.5367 | 1.2067 | 0.3167 | 0.8967 | 1 |   |
| Ticket save, 95 in 100 within (s) | 1.75 | 7.0433 | 0.8433 | 2.0033 | 0.4567 | 1.1433 | 1 |   |
| Ticket save, 99 in 100 within (s) | 1 | 4.1067 | 0.9433 | 2.09 | 0.6033 | 1.5533 | 2 |   |
| Ticket save, 99 in 100 within (s) | 1.75 | 12.4233 | 1.54 | 3.7667 | 0.87 | 2.02 | 2 |   |
| Nightly run (minutes) | 1 | 440 | 186 | 242 | 114 | 158 | 300 |   |
| Nightly run (minutes) | 1.75 | Over 600 | 325 | 431 | 199 | 273 | 300 |   |
| Average data read (ms) | 1 | 20.8167 | 0.9167 | 0.35 | 0.24 | 0.8533 | 5 |   |
| Average data read (ms) | 1.75 | 49.12 | 1.2767 | 0.6 | 0.37 | 1.34 | 5 |   |
| Average log write (ms) | 1 | 8.53 | 0.7833 | 7.7733 | 0.5167 | 1.1233 | 2 |   |
| Average log write (ms) | 1.75 | 22.1233 | 1.0333 | 16.13 | 0.7033 | 1.5667 | 2 |   |
| Average processor use | 1 | 0.413 | 0.451 | 0.2963 | 0.2503 | 0.342 | 0.7 |   |
| Average processor use | 1.75 | 0.5187 | 0.8003 | 0.533 | 0.4417 | 0.597 | 0.7 |   |
| Source: Data replay. Three good runs per option and load, one nightly run per option and load. The two void runs (A-05 and D-02) are left out. The old system's nightly run at 1.75 was stopped at 600 minutes, unfinished. |   |   |   |   |   |   |   |   |
| 2. At the target harvest load |   |   |   |   |   |   |   |   |
| Load factor used | 1.6808 | Inside the range tested |   |   |   |   |   |   |
| Measure | Req. | Today | A | B | C | D | Limit |   |
| Ticket save, 95 in 100 within (s) | R1 | 6.6153 | 0.815 | 1.9298 | 0.4438 | 1.1206 | 1 |   |
| Ticket save, 99 in 100 within (s) | R1 | 11.6562 | 1.485 | 3.612 | 0.8454 | 1.977 | 2 |   |
| Nightly run (minutes) | R2 | Not finished | 312.178 | 413.566 | 191.159 | 262.392 | 300 |   |
| Average data read (ms) | R3 | 46.5092 | 1.2435 | 0.5769 | 0.358 | 1.2951 | 5 |   |
| Average log write (ms) | R3 | 20.8694 | 1.0103 | 15.3592 | 0.6861 | 1.5258 | 2 |   |
| Average processor use | R4 | 0.5089 | 0.7681 | 0.5112 | 0.424 | 0.5735 | 0.7 |   |
| Nightly run finishes at | R2 | Not finished | 04:42 | 06:24 | 02:41 | 03:52 | 04:30 |   |
| Back in service after losing a unit (minutes) | R5 | 340 | 340 | 340 | 0.4 | 15 | 60 |   |
| Data lost, up to (minutes) | R5 | 15 | 15 | 15 | 0 | 1 | 5 |   |
| Space free on 31 January after it | R6 | 0.0768 | 0.3286 | 0.0768 | 0.3268 | 0.2614 | 0.2 |   |
| 3. Pass or fail against each requirement, at the target harvest load |   |   |   |   |   |   |   |   |
| Requirement | Req. | Today | A | B | C | D |   |   |
| Ticket save time | R1 | Fail | Pass | Fail | Pass | Fail |   |   |
| Nightly run finished by 04:30 | R2 | Fail | Fail | Fail | Pass | Pass |   |   |
| Storage response | R3 | Fail | Pass | Fail | Pass | Pass |   |   |
| Processor headroom | R4 | Pass | Fail | Pass | Pass | Pass |   |   |
| Loss of a server or storage unit | R5 | Fail | Fail | Fail | Pass | Pass |   |   |
| Storage space | R6 | Fail | Pass | Fail | Pass | Pass |   |   |
| Requirements met, of six |   | 1 | 3 | 1 | 6 | 5 |   |   |
| 4. Harvest by harvest: when each option first falls short |   |   |   |   |   |   |   |   |
| Measure | Option | 2027 | 2028 | 2029 | 2030 | 2031 | First harvest short | Comment |
| Load factor |   | 1.2823 | 1.372 | 1.4681 | 1.5709 | 1.6808 |   |   |
| R1: Ticket save, 95 in 100 within (s) | A | 0.6521 | 0.6888 | 0.7281 | 0.7701 | 0.815 | None |   |
| R1: Ticket save, 95 in 100 within (s) | B | 1.5065 | 1.6019 | 1.7039 | 1.813 | 1.9298 | 2027 | Already over at October 2025 load |
| R1: Ticket save, 95 in 100 within (s) | C | 0.3694 | 0.3861 | 0.404 | 0.4232 | 0.4438 | None |   |
| R1: Ticket save, 95 in 100 within (s) | D | 0.9895 | 1.019 | 1.0506 | 1.0844 | 1.1206 | 2028 | Close to the limit in 2027 |
| R1: Ticket save, 99 in 100 within (s) | A | 1.1679 | 1.2393 | 1.3157 | 1.3975 | 1.485 | None |   |
| R1: Ticket save, 99 in 100 within (s) | B | 2.7211 | 2.9217 | 3.1364 | 3.3662 | 3.612 | 2027 |   |
| R1: Ticket save, 99 in 100 within (s) | C | 0.7037 | 0.7356 | 0.7698 | 0.8063 | 0.8454 | None |   |
| R1: Ticket save, 99 in 100 within (s) | D | 1.729 | 1.7848 | 1.8446 | 1.9085 | 1.977 | None |   |
| R2: Nightly run (minutes) | A | 238.317 | 254.953 | 272.753 | 291.799 | 312.178 | 2031 | One test run at each load |
| R2: Nightly run (minutes) | B | 313.137 | 335.756 | 359.959 | 385.856 | 413.566 | 2027 |   |
| R2: Nightly run (minutes) | C | 145.993 | 156.166 | 167.05 | 178.697 | 191.159 | None |   |
| R2: Nightly run (minutes) | D | 201.284 | 215.047 | 229.774 | 245.532 | 262.392 | None |   |
| R3: Average data read (ms) | A | 1.0522 | 1.0952 | 1.1414 | 1.1907 | 1.2435 | None |   |
| R3: Average data read (ms) | B | 0.4441 | 0.474 | 0.506 | 0.5403 | 0.5769 | None |   |
| R3: Average data read (ms) | C | 0.2889 | 0.3045 | 0.3211 | 0.3389 | 0.358 | None |   |
| R3: Average data read (ms) | D | 1.0365 | 1.0948 | 1.1571 | 1.2238 | 1.2951 | None |   |

… (48 more rows in the original file)

**Sheet: Five-year cost**

| Five-year cost, 1 February 2027 to 31 January 2032 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Straight totals, no discounting, before sales tax, own staff time left out (requirements, section 5). |   |   |   |   |   |   |   |   |
| Cost line | Quoted price | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Five-year total | Basis |
| Year starts | Before start | 2027-02-01 | 2028-02-01 | 2029-02-01 | 2030-02-01 | 2031-02-01 |   |   |
| Option A: all-flash array, keep the server (Fort Meigs FM-26-3381) |   |   |   |   |   |   |   |   |
| Item 1: all-flash array | 96400 | 0 | 0 | 0 | 0 | 0 | 96400 | Quote FM-26-3381 |
| Item 2: support, 5 years | 27900 | 0 | 0 | 0 | 0 | 0 | 27900 | Quote FM-26-3381 |
| Item 3: optics and cabling | 1860 | 0 | 0 | 0 | 0 | 0 | 1860 | Quote FM-26-3381 |
| Item 4: installation and migration | 7500 | 0 | 0 | 0 | 0 | 0 | 7500 | Quote FM-26-3381 |
| GRNSQL01 hardware maintenance | 0 | 2150 | 2150 | 2150 | 0 | 0 | 6450 | Renewals on 1 February 2027, 2028 and 2029. No later renewal is offered. |
| GRNSQL01 replacement | 0 | 0 | 0 | 0 | 38500 | 0 | 38500 | Needed when the last maintenance ends on 31 January 2030 |
| SQL Server Standard Software Assurance | 0 | 7888 | 7888 | 7888 | 7888 | 7888 | 39440 | 8 two-core packs |
| Power and cooling | 0 | 2000.17 | 2000.17 | 2000.17 | 2000.17 | 2000.17 | 10000.9 | Array plus GRNSQL01 |
| Total, option A | 133660 | 12038.2 | 12038.2 | 12038.2 | 48388.2 | 9888.17 | 228051 |   |
| Option B: large-memory server, keep the storage (Black Swamp Q20260730-2) |   |   |   |   |   |   |   |   |
| Item 1: database server with support | 61300 | 0 | 0 | 0 | 0 | 0 | 61300 | Quote Q20260730-2 |
| Item 2: SQL Server step-up to Enterprise | 89424 | 0 | 0 | 0 | 0 | 0 | 89424 | Quote Q20260730-2 |
| Item 3: Enterprise Software Assurance | 30248 | 0 | 30248 | 30248 | 30248 | 30248 | 151240 | First year is in the quoted price. Four more years at the same rate (term 1). |
| Item 4: installation and cutover | 4800 | 0 | 0 | 0 | 0 | 0 | 4800 | Quote Q20260730-2 |
| GRNSAN01 third-party maintenance | 0 | 13666.7 | 16400 | 16400 | 16400 | 16400 | 79266.7 | From 1 April 2027, when the maker's prepaid cover ends. 58 months to 31 January 2032. |
| Power and cooling | 0 | 3256.09 | 3256.09 | 3256.09 | 3256.09 | 3256.09 | 16280.5 | New server plus GRNSAN01 |
| Total, option B | 185772 | 16922.8 | 49904.1 | 49904.1 | 49904.1 | 49904.1 | 402311 |   |
| Option C: two-server pair with its own storage (Harborlight HL-10927) |   |   |   |   |   |   |   |   |
| Item 1: two database server nodes | 117800 | 0 | 0 | 0 | 0 | 0 | 117800 | Quote HL-10927 |
| Item 2: support, 5 years, both nodes | 14700 | 0 | 0 | 0 | 0 | 0 | 14700 | Quote HL-10927 |
| Item 3: cables, optics and rail kits | 1800 | 0 | 0 | 0 | 0 | 0 | 1800 | Quote HL-10927 |
| Item 4: installation, migration and failover test | 14400 | 0 | 0 | 0 | 0 | 0 | 14400 | Quote HL-10927 |
| OPT-1: memory upgrade | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Declined. Switch on the Assumptions sheet. |
| OPT-2: SQL Server licenses for the second node | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Declined. Switch on the Assumptions sheet. Buying it would also add its own Software Assurance, which is not counted here. |
| SQL Server Standard Software Assurance | 0 | 7888 | 7888 | 7888 | 7888 | 7888 | 39440 | 8 two-core packs. Must stay active all five years to license the standby server. |
| Power and cooling | 0 | 1674.56 | 1674.56 | 1674.56 | 1674.56 | 1674.56 | 8372.81 | Both nodes |
| Total, option C | 148700 | 9562.56 | 9562.56 | 9562.56 | 9562.56 | 9562.56 | 196513 |   |
| Option D: hosted in Columbus (Great Lakes GLH-5520) |   |   |   |   |   |   |   |   |
| Item 1: onboarding and migration | 14500 | 0 | 0 | 0 | 0 | 0 | 14500 | Quote GLH-5520 |
| Item 2: hosted database instance | 0 | 97800 | 100734 | 103756 | 106869 | 110075 | 519233 | Fee rises 3% on each anniversary (term 2) |
| Item 3: private circuit | 0 | 7680 | 7680 | 7680 | 7680 | 7680 | 38400 | Fixed for the term |
| Total, option D | 14500 | 105480 | 108414 | 111436 | 114549 | 117755 | 572133 | No power cost to us. Software Assurance on our own licenses is dropped. |
| Comparison |   |   |   |   |   |   |   |   |
|   | A | B | C | D |   |   |   | Note |
| Five-year total | 228051 | 402311 | 196513 | 572133 |   |   |   |   |
| More than option C | 31538 | 205798 | 0 | 375621 |   |   |   |   |
| Rank, lowest cost first | 2 | 3 | 1 | 4 |   |   |   |   |
| Price on the quote, with any options taken | 133660 | 185772 | 148700 | 119980 |   |   |   | D is the first-year total |
| Agrees with the total printed on the quote? | Yes | Yes | Yes | Yes |   |   |   |   |
| Capital limit less quoted price | 31340 | -20772 | 16300 | 45020 |   |   |   |   |
| Within the capital limit? | Yes | No, board vote | Yes | Yes |   |   |   |   |
| Option B without its first year of Software Assurance |   | 155524 |   |   |   |   |   | If finance expensed that line, B would fit the limit. It still fails five requirements. |

**Sheet: Purchase order**

| Purchase order and dates |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| What to put on the order if the committee approves option C. |   |   |   |   |   |   |
| 1. Order lines: Harborlight Systems, Inc., quote HL-10927, 11 August 2026, valid to 30 September 2026 |   |   |   |   |   |   |
| Line | Description | Qty | Unit price | Extended | Order? | Reason |
| 1 | Database server node as specified | 2 | 58900 | 117800 | Yes | Two servers, each holding a full copy |
| 2 | Support, 24x7 with 4-hour parts, 5 years, per node | 2 | 7350 | 14700 | Yes | Covers both. Start date to be changed, see section 2 |
| 3 | Direct-attach cables, optics and rail kits | 1 | 1800 | 1800 | Yes | Needed for the copy link between the two servers |
| 4 | Installation, cluster and availability group setup, data migration, one failover test | 1 | 14400 | 14400 | Yes | Scope to be spelled out, see section 2 |
| OPT-1 | Memory upgrade to 384 GB per node, both nodes | 1 | 10320 | 10320 | No | Our SQL Server 2022 Standard license can use at most 128 GB for its data cache. The 192 GB in each server already covers that, and the tests met every target with it. |
| OPT-2 | SQL Server 2022 Standard, two-core pack, for the second node | 8 | 3945 | 31560 | No | Our 8 packs (16 cores) have active Software Assurance, which includes the right to a standby-only second server of the same size. |
|   | Order total before sales tax |   |   | 148700 | Within limit | Capital limit \$165,000, leaving \$16,300 |
|   | Order total if OPT-2 were also needed |   |   | 180260 | Over limit | Why the Software Assurance position should be confirmed in writing before ordering |
| 2. Terms to change or write in before signing |   |   |   |   |   |   |
| No. | Change |   |   |   | Type | Why |
| 1 | Term 2 now reads "Support starts on the date of shipment." Change to: support for both nodes starts on the date we accept the installed system and runs through 31 January 2032 at the earliest, at the quoted price. |   |   |   | Must change | As written, cover starts weeks before we use the equipment and ends before our five years are up, during harvest 2031. Dates below. |
| 2 | Line 4 to state: all four AgriCore databases (AgriCore, AgriImages, StageDB, ReportSnap) are set up on both servers and move together; the nightly job, logins and encryption certificate are on both; the failover test covers all of this before cutover. |   |   |   | Write in | Standard Edition allows one database per availability group, so four groups are needed. AgriCore uses all four, so they have to be on the same server. |
| 3. Support dates as the quote stands |   |   |   |   |   |   |
|   | Order issued |   |   | 2026-09-11 |   | Planned |
|   | Delivered, and support starts |   |   | 2026-10-30 |   | Seven weeks after order. Shipment will be a little earlier. |
|   | Five-year support ends |   |   | 2031-10-30 |   |   |
|   | Months without cover before 31 January 2032 |   |   | 3 |   | End of the cost period |
|   | Cost of that gap at the quoted support rate |   |   | 735 |   | Guide only, to size the request |
|   | Latest delivery, if ordered on the last day |   |   | 2026-11-18 |   |   |
| 4. Dates to hit |   |   |   |   |   |   |
| Date | What has to happen |   |   |   | Set by | Note |
| 2026-09-04 | Harborlight returns HL-10927 with both changes. Software Assurance position confirmed in writing. |   |   |   | Proposed | Six days before the committee |
| 2026-09-08 | Harvest freeze starts |   |   |   | Fixed |   |
| 2026-09-10 | Capital committee decides |   |   |   | Fixed |   |
| 2026-09-11 | Order issued |   |   |   | Proposed |   |
| 2026-09-30 | Last day to order at the quoted price |   |   |   | Fixed |   |
| 2026-10-30 | Equipment delivered if ordered on the planned date |   |   |   | Quote | Deliveries are allowed during the freeze |
| 2026-11-18 | Equipment delivered if ordered on the last day |   |   |   | Quote |   |
| 2026-11-30 | Build, trial migration and failover test finished |   |   |   | Proposed | Allowed in the freeze: the new servers are not in service. Load them from backups, not from the live system. |
| 2026-12-04 | Harvest freeze ends |   |   |   | Fixed |   |
| 2026-12-12 | Cutover weekend, 12 and 13 December |   |   |   | Proposed | Seven weeks before the deadline |
| 2027-01-09 | Reserve cutover weekend, 9 and 10 January |   |   |   | Proposed | Avoids the holidays and year end |
| 2027-01-31 | Cutover complete |   |   |   | Fixed |   |
| 2027-02-01 | Renew Standard Software Assurance, \$7,888. Do not renew GRNSQL01 maintenance. |   |   |   | Fixed | Renew every 1 February through 2031 |
| 2027-03-31 | Maker's support on GRNSAN01 ends. Retire GRNSAN01 and GRNSQL01 by then. |   |   |   | Fixed | Until then they are the fallback |
| 5. Points to confirm, not settled by the papers supplied |   |   |   |   |   |   |
| Software Assurance standby right: ask our Microsoft reseller to confirm in writing that 8 packs of SQL Server Standard with active Software Assurance cover a 16-core standby-only second server. The standby must not run reports or any other work. |   |   |   |   |   |   |
| Windows client access licenses: the new servers come with Windows Server 2025 and GRNSQL01 runs Windows Server 2022. The papers do not say which client licenses we hold. If they are 2022, ask Harborlight to load Windows Server 2022 under the 2025 license's downgrade right, or price the 2025 client … |   |   |   |   |   |   |

**Sheet: Memo check**

| The memo's calculated figures, checked against this workbook |   |   |   |   |
|---|---|---|---|---|
| Column C is typed from the memo. Column D is live. If you change an assumption, the rows it moves show "Changed". |   |   |   |   |
| Where in the memo | Figure | In the memo | Live value | Same? |
| Recommendation | Order total, option C | 148700 | 148700 | Same |
| Recommendation | Five-year cost, option C | 196513 | 196513 | Same |
| Recommendation | Capital left after option C | 16300 | 16300 | Same |
| What is slowing AgriCore down | Share of waiting that is for storage | 0.82 | 0.8239 | Same |
| What is slowing AgriCore down | Average processor use | 0.41 | 0.4098 | Same |
| What is slowing AgriCore down | Average data read today (ms) | 20.8 | 20.767 | Same |
| What is slowing AgriCore down | Average log write today (ms) | 8.8 | 8.7777 | Same |
| What is slowing AgriCore down | Storage operations a second, busiest five minutes | 12618 | 12618.3 | Same |
| What is slowing AgriCore down | Most the old storage can do | 14900 | 14900 | Same |
| What is slowing AgriCore down | Share of that limit | 0.85 | 0.8469 | Same |
| What is slowing AgriCore down | Same measure at harvest 2031 | 21209 | 21209.1 | Same |
| What is slowing AgriCore down | Nights past 04:30 | 27 | 27 | Same |
| What is slowing AgriCore down | Nights recorded | 54 | 54 | Same |
| What is slowing AgriCore down | Worst night, finish time | 06:50 | 06:50 | Same |
| What is slowing AgriCore down | 95 in 100 ticket saves at October 2025 load, old system (s) | 2.4 | 2.4033 | Same |
| What is slowing AgriCore down | Same at harvest 2031 load (s) | 6.62 | 6.6153 | Same |
| Results at harvest 2031 | Load factor, harvest 2031 | 1.68 | 1.6808 | Same |
| Results at harvest 2031 | Tickets on the busiest day, 2031 | 8009 | 8009.1 | Same |
| Results at harvest 2031 | Database size, January 2032 (TB) | 10.3 | 10.3399 | Same |
| Results at harvest 2031 | Option A, 95 in 100 saves (s) | 0.82 | 0.815 | Same |
| Results at harvest 2031 | Option A, 99 in 100 saves (s) | 1.48 | 1.485 | Same |
| Results at harvest 2031 | Option A, nightly run finishes | 04:42 | 04:42 | Same |
| Results at harvest 2031 | Option A, data read (ms) | 1.2 | 1.2435 | Same |
| Results at harvest 2031 | Option A, log write (ms) | 1 | 1.0103 | Same |
| Results at harvest 2031 | Option A, processor use | 0.77 | 0.7681 | Same |
| Results at harvest 2031 | Option A, back in service (minutes) | 340 | 340 | Same |
| Results at harvest 2031 | Option A, space free | 0.33 | 0.3286 | Same |
| Results at harvest 2031 | Option A, requirements met | 3 | 3 | Same |
| Results at harvest 2031 | Option B, 95 in 100 saves (s) | 1.93 | 1.9298 | Same |
| Results at harvest 2031 | Option B, 99 in 100 saves (s) | 3.61 | 3.612 | Same |
| Results at harvest 2031 | Option B, nightly run finishes | 06:24 | 06:24 | Same |
| Results at harvest 2031 | Option B, data read (ms) | 0.6 | 0.5769 | Same |
| Results at harvest 2031 | Option B, log write (ms) | 15.4 | 15.3592 | Same |
| Results at harvest 2031 | Option B, processor use | 0.51 | 0.5112 | Same |
| Results at harvest 2031 | Option B, back in service (minutes) | 340 | 340 | Same |
| Results at harvest 2031 | Option B, space free | 0.08 | 0.0768 | Same |
| Results at harvest 2031 | Option B, requirements met | 1 | 1 | Same |
| Results at harvest 2031 | Option C, 95 in 100 saves (s) | 0.44 | 0.4438 | Same |
| Results at harvest 2031 | Option C, 99 in 100 saves (s) | 0.85 | 0.8454 | Same |
| Results at harvest 2031 | Option C, nightly run finishes | 02:41 | 02:41 | Same |
| Results at harvest 2031 | Option C, data read (ms) | 0.4 | 0.358 | Same |
| Results at harvest 2031 | Option C, log write (ms) | 0.7 | 0.6861 | Same |
| Results at harvest 2031 | Option C, processor use | 0.42 | 0.424 | Same |
| Results at harvest 2031 | Option C, back in service (minutes) | 0.4 | 0.4 | Same |
| Results at harvest 2031 | Option C, space free | 0.33 | 0.3268 | Same |
| Results at harvest 2031 | Option C, requirements met | 6 | 6 | Same |
| Results at harvest 2031 | Option D, 95 in 100 saves (s) | 1.12 | 1.1206 | Same |
| Results at harvest 2031 | Option D, 99 in 100 saves (s) | 1.98 | 1.977 | Same |
| Results at harvest 2031 | Option D, nightly run finishes | 03:52 | 03:52 | Same |
| Results at harvest 2031 | Option D, data read (ms) | 1.3 | 1.2951 | Same |
| Results at harvest 2031 | Option D, log write (ms) | 1.5 | 1.5258 | Same |
| Results at harvest 2031 | Option D, processor use | 0.57 | 0.5735 | Same |
| Results at harvest 2031 | Option D, back in service (minutes) | 15 | 15 | Same |
| Results at harvest 2031 | Option D, space free | 0.26 | 0.2614 | Same |
| Results at harvest 2031 | Option D, requirements met | 5 | 5 | Same |
| Five-year cost | Option A, paid up front | 133660 | 133660 | Same |
| Five-year cost | Option A, keeping old equipment | 44950 | 44950 | Same |

… (55 more rows in the original file)

**Sheet: Data replay**

| Replay test results, copied from replay\_test\_results.xlsx |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M. Nunez, 3 August 2026. Void runs are kept here and left out of every average. |   |   |   |   |   |   |   |   |   |   |   |
| Two-hour interactive runs |   |   |   |   |   |   |   |   |   |   |   |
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
| Nightly position and settlement run, minutes by step |   |   |   |   |   |   |   |   |   |   |   |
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
| Raw storage limits from DiskSpd |   |   |   |   |   |   |   |   |   |   |   |
| Option | Storage |   |   | Max IOPS, 8 KB, 70/30 | Read ms at max | Write ms at max | Max MB/s, sequential read |   |   |   |   |
| Baseline and B | GRNSAN01 |   |   | 14900 | 61.4 | 38.2 | 840 |   |   |   |   |
| A | All-flash array, 10 GbE iSCSI, 2 paths |   |   | 141600 | 0.88 | 0.61 | 2180 |   |   |   |   |
| C | Local NVMe, hardware RAID 10 |   |   | 588000 | 0.21 | 0.09 | 18400 |   |   |   |   |
| D | Provider NVMe tier |   |   | 42000 | 1.46 | 1.12 | 1250 |   |   |   |   |

**Sheet: Data nightly**

| Nightly position and settlement run, harvest 2025 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| GRNSQL01\_diagnostics.xlsx, sheet Nightly run (SQL Agent job history, POS\_NIGHTLY). |   |   |   |   |   |   |
| Ticket date | Day | Tickets posted | Run start | Run end | Minutes | Past the finish time? |
| 2025-09-22 | Mon | 1260 | 2025-09-22 23:30 | 2025-09-23 03:06 | 216 | On time |
| 2025-09-23 | Tue | 1355 | 2025-09-23 23:30 | 2025-09-24 03:28 | 238 | On time |
| 2025-09-24 | Wed | 1600 | 2025-09-24 23:30 | 2025-09-25 03:41 | 251 | On time |
| 2025-09-25 | Thu | 1721 | 2025-09-25 23:30 | 2025-09-26 03:50 | 260 | On time |
| 2025-09-26 | Fri | 1909 | 2025-09-26 23:30 | 2025-09-27 03:55 | 265 | On time |
| 2025-09-27 | Sat | 1724 | 2025-09-27 23:30 | 2025-09-28 03:43 | 253 | On time |
| 2025-09-28 | Sun | 776 | 2025-09-28 23:30 | 2025-09-29 02:51 | 201 | On time |
| 2025-09-29 | Mon | 2128 | 2025-09-29 23:30 | 2025-09-30 04:12 | 282 | On time |
| 2025-09-30 | Tue | 2454 | 2025-09-30 23:30 | 2025-10-01 04:22 | 292 | On time |
| 2025-10-01 | Wed | 2599 | 2025-10-01 23:30 | 2025-10-02 04:28 | 298 | On time |
| 2025-10-02 | Thu | 2903 | 2025-10-02 23:30 | 2025-10-03 04:59 | 329 | Late |
| 2025-10-03 | Fri | 3085 | 2025-10-03 23:30 | 2025-10-04 05:13 | 343 | Late |
| 2025-10-04 | Sat | 2740 | 2025-10-04 23:30 | 2025-10-05 04:44 | 314 | Late |
| 2025-10-05 | Sun | 1219 | 2025-10-05 23:30 | 2025-10-06 03:21 | 231 | On time |
| 2025-10-06 | Mon | 3095 | 2025-10-06 23:30 | 2025-10-07 05:06 | 336 | Late |
| 2025-10-07 | Tue | 3380 | 2025-10-07 23:30 | 2025-10-08 05:26 | 356 | Late |
| 2025-10-08 | Wed | 3715 | 2025-10-08 23:30 | 2025-10-09 05:37 | 367 | Late |
| 2025-10-09 | Thu | 3910 | 2025-10-09 23:30 | 2025-10-10 05:56 | 386 | Late |
| 2025-10-10 | Fri | 4086 | 2025-10-10 23:30 | 2025-10-11 06:05 | 395 | Late |
| 2025-10-11 | Sat | 3609 | 2025-10-11 23:30 | 2025-10-12 05:35 | 365 | Late |
| 2025-10-12 | Sun | 1501 | 2025-10-12 23:30 | 2025-10-13 03:35 | 245 | On time |
| 2025-10-13 | Mon | 4059 | 2025-10-13 23:30 | 2025-10-14 06:07 | 397 | Late |
| 2025-10-14 | Tue | 4109 | 2025-10-14 23:30 | 2025-10-15 06:17 | 407 | Late |
| 2025-10-15 | Wed | 4215 | 2025-10-15 23:30 | 2025-10-16 06:21 | 411 | Late |
| 2025-10-16 | Thu | 4438 | 2025-10-16 23:30 | 2025-10-17 06:25 | 415 | Late |
| 2025-10-17 | Fri | 4765 | 2025-10-17 23:30 | 2025-10-18 06:50 | 440 | Late |
| 2025-10-18 | Sat | 3800 | 2025-10-18 23:30 | 2025-10-19 05:54 | 384 | Late |
| 2025-10-19 | Sun | 1610 | 2025-10-19 23:30 | 2025-10-20 03:36 | 246 | On time |
| 2025-10-20 | Mon | 4008 | 2025-10-20 23:30 | 2025-10-21 06:06 | 396 | Late |
| 2025-10-21 | Tue | 4127 | 2025-10-21 23:30 | 2025-10-22 06:15 | 405 | Late |
| 2025-10-22 | Wed | 3984 | 2025-10-22 23:30 | 2025-10-23 06:05 | 395 | Late |
| 2025-10-23 | Thu | 4166 | 2025-10-23 23:30 | 2025-10-24 06:16 | 406 | Late |
| 2025-10-24 | Fri | 4221 | 2025-10-24 23:30 | 2025-10-25 06:17 | 407 | Late |
| 2025-10-25 | Sat | 3275 | 2025-10-25 23:30 | 2025-10-26 05:18 | 348 | Late |
| 2025-10-26 | Sun | 1391 | 2025-10-26 23:30 | 2025-10-27 03:25 | 235 | On time |
| 2025-10-27 | Mon | 3085 | 2025-10-27 23:30 | 2025-10-28 05:12 | 342 | Late |
| 2025-10-28 | Tue | 3161 | 2025-10-28 23:30 | 2025-10-29 05:14 | 344 | Late |
| 2025-10-29 | Wed | 3220 | 2025-10-29 23:30 | 2025-10-30 05:16 | 346 | Late |
| 2025-10-30 | Thu | 3282 | 2025-10-30 23:30 | 2025-10-31 05:24 | 354 | Late |
| 2025-10-31 | Fri | 3244 | 2025-10-31 23:30 | 2025-11-01 05:09 | 339 | Late |
| 2025-11-01 | Sat | 2376 | 2025-11-01 23:30 | 2025-11-02 04:32 | 302 | Late |
| 2025-11-02 | Sun | 999 | 2025-11-02 23:30 | 2025-11-03 03:01 | 211 | On time |
| 2025-11-03 | Mon | 2302 | 2025-11-03 23:30 | 2025-11-04 04:20 | 290 | On time |
| 2025-11-04 | Tue | 2223 | 2025-11-04 23:30 | 2025-11-05 04:14 | 284 | On time |
| 2025-11-05 | Wed | 2173 | 2025-11-05 23:30 | 2025-11-06 04:12 | 282 | On time |
| 2025-11-06 | Thu | 2078 | 2025-11-06 23:30 | 2025-11-07 04:04 | 274 | On time |
| 2025-11-07 | Fri | 1957 | 2025-11-07 23:30 | 2025-11-08 03:58 | 268 | On time |
| 2025-11-08 | Sat | 1508 | 2025-11-08 23:30 | 2025-11-09 03:34 | 244 | On time |
| 2025-11-09 | Sun | 583 | 2025-11-09 23:30 | 2025-11-10 02:40 | 190 | On time |
| 2025-11-10 | Mon | 1303 | 2025-11-10 23:30 | 2025-11-11 03:20 | 230 | On time |
| 2025-11-11 | Tue | 1256 | 2025-11-11 23:30 | 2025-11-12 03:15 | 225 | On time |
| 2025-11-12 | Wed | 1212 | 2025-11-12 23:30 | 2025-11-13 03:13 | 223 | On time |
| 2025-11-13 | Thu | 1079 | 2025-11-13 23:30 | 2025-11-14 03:05 | 215 | On time |
| 2025-11-14 | Fri | 1033 | 2025-11-14 23:30 | 2025-11-15 03:14 | 224 | On time |
| The clocks went back on the night of 1 November, so that run took an hour longer than its start and end times suggest. It was late either way. Minutes are left as the job history recorded them. |   |   |   |   |   |   |

**Sheet: Data perfmon**

| Performance counters, 13 to 19 October 2025, five-minute samples |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| perfmon\_GRNSQL01\_2025-10-13\_to\_10-19.csv. Columns A to R as exported, with short headings (first sample is blank at source). S and T are added here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample time | % Processor | Batch req/s | E: reads/s | E: writes/s | E: read bytes/s | E: write bytes/s | E: s/read | E: s/write | L: writes/s | L: write bytes/s | L: s/write | T: reads/s | T: writes/s | T: bytes/s | T: s/transfer |
| 2025-10-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025-10-13 00:05 | 30.1056 | 143.424 | 9328.99 | 1302.15 | 532,900,307.50 | 36,471,331.30 | 0.033 | 0.0197 | 169.715 | 8,417,570.70 | 0.0137 | 976.929 | 1058.34 | 125,046,875.30 | 0.0269 |
| 2025-10-13 00:10 | 29.6332 | 143.843 | 9509.13 | 1325.32 | 543,541,504.10 | 37,177,089.50 | 0.0332 | 0.0237 | 172.873 | 8,584,170.30 | 0.0135 | 995.961 | 1078.96 | 127,483,026.60 | 0.0234 |
| 2025-10-13 00:15 | 29.0005 | 143.527 | 9376.77 | 1308.29 | 535,723,837.40 | 36,658,563.80 | 0.0284 | 0.0199 | 170.553 | 8,461,772.40 | 0.0144 | 981.978 | 1063.81 | 125,693,204.70 | 0.0248 |
| 2025-10-13 00:20 | 28.137 | 143.664 | 8936.71 | 1252.05 | 509,568,688.30 | 34,928,744.50 | 0.0269 | 0.0175 | 162.882 | 8,052,835.20 | 0.011 | 935.288 | 1013.23 | 119,716,835.10 | 0.018 |
| 2025-10-13 00:25 | 30.0802 | 143.274 | 9438.68 | 1316.13 | 539,435,724.90 | 36,903,083.80 | 0.0327 | 0.022 | 171.623 | 8,519,698.20 | 0.0146 | 988.587 | 1070.97 | 126,539,068.30 | 0.0263 |
| 2025-10-13 00:30 | 30.3043 | 145.053 | 9869.06 | 1371.73 | 564,750,441.80 | 38,585,301.70 | 0.0388 | 0.0274 | 179.198 | 8,916,396.30 | 0.0174 | 1033.92 | 1120.08 | 132,342,205.20 | 0.0313 |
| 2025-10-13 00:35 | 26.1123 | 144.427 | 8640.61 | 1214.41 | 491,877,079.70 | 33,761,474.10 | 0.0217 | 0.0136 | 157.747 | 7,776,541.70 | 0.0097 | 903.757 | 979.071 | 115,680,946.70 | 0.0204 |
| 2025-10-13 00:40 | 28.264 | 143.734 | 8778.17 | 1231.79 | 500,143,302.10 | 34,305,462.40 | 0.0254 | 0.0159 | 160.12 | 7,905,478.20 | 0.0098 | 918.464 | 995.002 | 117,563,360.10 | 0.0231 |
| 2025-10-13 00:45 | 28.55 | 144.303 | 8604.39 | 1209.74 | 489,742,977.20 | 33,619,769.20 | 0.0251 | 0.0151 | 157.111 | 7,743,111.50 | 0.0102 | 899.937 | 974.932 | 115,191,986.90 | 0.0201 |
| 2025-10-13 00:50 | 26.4566 | 144.235 | 8373.67 | 1180.21 | 476,049,672.80 | 32,713,551.80 | 0.0229 | 0.0126 | 153.084 | 7,528,949.80 | 0.0086 | 875.482 | 948.439 | 112061731 | 0.0157 |
| 2025-10-13 00:55 | 29.9886 | 143.825 | 9627.88 | 1340.5 | 550,596,718.50 | 37,643,780.60 | 0.0369 | 0.0212 | 174.944 | 8,694,488.10 | 0.0159 | 1008.56 | 1092.6 | 129,095,312.70 | 0.0343 |
| 2025-10-13 01:00 | 33.6285 | 143.07 | 8764.48 | 2588.09 | 499,422,472.30 | 75,980,527.80 | 0.0335 | 0.0232 | 172.715 | 8,578,658.50 | 0.0162 | 793.082 | 859.173 | 101,514,564.60 | 0.0259 |
| 2025-10-13 01:05 | 32.2229 | 143.757 | 8330.96 | 2461.76 | 473,579,294.70 | 72,089,703.40 | 0.0258 | 0.0184 | 164.507 | 8139018 | 0.0121 | 753.484 | 816.274 | 96,445,947.40 | 0.025 |
| 2025-10-13 01:10 | 31.1906 | 144.208 | 8287.18 | 2448.94 | 470,916,730.50 | 71,689,327.30 | 0.0268 | 0.016 | 163.692 | 8093884 | 0.0107 | 749.437 | 811.89 | 95,927,895.90 | 0.0234 |
| 2025-10-13 01:15 | 29.6601 | 143.378 | 7797.6 | 2306.54 | 441,954,617.40 | 67,326,879.90 | 0.0217 | 0.0145 | 154.367 | 7,600,505.90 | 0.0087 | 704.922 | 763.666 | 90,230,048.50 | 0.018 |
| 2025-10-13 01:20 | 31.8647 | 143.98 | 8561.74 | 2528.91 | 487,255,034.70 | 74,149,408.60 | 0.0332 | 0.0208 | 168.897 | 8,371,916.50 | 0.013 | 774.489 | 839.03 | 99134586 | 0.027 |
| 2025-10-13 01:25 | 33.5813 | 143.678 | 8969.24 | 2647.6 | 511,498,791.40 | 77,799,871.30 | 0.0399 | 0.0264 | 176.624 | 8,784,493.30 | 0.0179 | 811.666 | 879.305 | 103,893,261.20 | 0.0321 |
| 2025-10-13 01:30 | 31.1087 | 143.35 | 8038.95 | 2376.81 | 456,292,715.10 | 69,486,008.10 | 0.0229 | 0.0152 | 158.949 | 7,844,573.50 | 0.0104 | 726.922 | 787.499 | 93,046,046.30 | 0.0218 |
| 2025-10-13 01:35 | 32.9396 | 142.747 | 8230.62 | 2432.71 | 467,759,773.90 | 71,212,051.70 | 0.0283 | 0.0166 | 162.568 | 8,039,523.20 | 0.0108 | 744.467 | 806.506 | 95,291,820.30 | 0.0215 |
| 2025-10-13 01:40 | 31.6064 | 143.806 | 8993.93 | 2654.77 | 512,947,373.80 | 78,018,176.10 | 0.0412 | 0.0242 | 177.097 | 8,809,206.90 | 0.0173 | 813.9 | 881.725 | 104,179,191.20 | 0.0361 |
| 2025-10-13 01:45 | 31.0518 | 143.635 | 8289.59 | 2449.73 | 471,139,439.70 | 71,722,130.10 | 0.025 | 0.0182 | 163.718 | 8097432 | 0.0119 | 749.729 | 812.207 | 95,965,366.10 | 0.0234 |
| 2025-10-13 01:50 | 33.178 | 143.998 | 8313.1 | 2456.52 | 472,485,380.20 | 71,925,279.70 | 0.0292 | 0.0167 | 164.177 | 8,120,498.10 | 0.0108 | 751.826 | 814.478 | 96,233,710.60 | 0.0207 |
| 2025-10-13 01:55 | 29.6145 | 143.927 | 7819.14 | 2312.72 | 443,157,425.40 | 67,508,714.20 | 0.0225 | 0.0134 | 154.795 | 7,621,214.50 | 0.0088 | 706.815 | 765.716 | 90,472,318.80 | 0.0191 |
| 2025-10-13 02:00 | 33.289 | 143.844 | 8852.31 | 1989.16 | 504,531,280.60 | 57,570,214.80 | 0.032 | 0.0266 | 166.717 | 8,256,347.50 | 0.016 | 1055.76 | 1143.74 | 135,137,525.80 | 0.0304 |
| 2025-10-13 02:05 | 29.6068 | 143.532 | 8553.96 | 1924.44 | 486,854,846.80 | 55,586,588.40 | 0.0316 | 0.0195 | 161.314 | 7,969,799.70 | 0.012 | 1019.6 | 1104.56 | 130,508,241.20 | 0.0223 |
| 2025-10-13 02:10 | 35.7141 | 143.147 | 8998.82 | 2020.9 | 513,329,428.20 | 58,555,317.10 | 0.0393 | 0.023 | 169.339 | 8,398,586.50 | 0.0163 | 1073.71 | 1163.18 | 137434260 | 0.0313 |
| 2025-10-13 02:15 | 32.7343 | 144.183 | 8518.59 | 1916.8 | 484,663,916.40 | 55,342,517.30 | 0.0299 | 0.0211 | 160.698 | 7934595 | 0.0129 | 1015.16 | 1099.76 | 129,940,458.90 | 0.0235 |
| 2025-10-13 02:20 | 34.2376 | 144.057 | 8681.19 | 1952.06 | 494,338,737.60 | 56,427,441.80 | 0.033 | 0.02 | 163.632 | 8,091,296.60 | 0.0141 | 1034.93 | 1121.18 | 132,471,616.90 | 0.0284 |
| 2025-10-13 02:25 | 35.5067 | 143.745 | 9184.82 | 2061.26 | 524,293,451.30 | 59,786,735.70 | 0.0462 | 0.0279 | 172.722 | 8576504 | 0.0217 | 1096.17 | 1187.51 | 140,309,146.10 | 0.0396 |
| 2025-10-13 02:30 | 33.4522 | 143.696 | 8941.14 | 2008.41 | 509,827,330.60 | 58163904 | 0.0384 | 0.027 | 168.317 | 8,342,091.20 | 0.0156 | 1066.58 | 1155.46 | 136,522,410.90 | 0.0334 |
| 2025-10-13 02:35 | 32.5722 | 143.069 | 8999.63 | 2021.07 | 513,388,496.60 | 58,561,739.90 | 0.0415 | 0.0238 | 169.351 | 8,399,508.30 | 0.0174 | 1073.82 | 1163.31 | 137,449,040.70 | 0.0315 |
| 2025-10-13 02:40 | 30.3864 | 143.667 | 8304.58 | 1870.36 | 472,024,982.50 | 53,923,430.80 | 0.0258 | 0.0178 | 156.812 | 7,729,576.20 | 0.0116 | 989.28 | 1071.72 | 126,627,895.60 | 0.0214 |
| 2025-10-13 02:45 | 30.963 | 143.44 | 8351.31 | 1880.49 | 474,831,695.60 | 54,237,678.20 | 0.0269 | 0.0171 | 157.648 | 7774950 | 0.0108 | 995.004 | 1077.92 | 127,360,541.20 | 0.0238 |
| 2025-10-13 02:50 | 32.1152 | 143.832 | 8389.45 | 1888.78 | 477,042,645.80 | 54,486,705.10 | 0.0293 | 0.0179 | 158.351 | 7,810,950.70 | 0.0119 | 999.552 | 1082.85 | 127,942,637.30 | 0.0236 |
| 2025-10-13 02:55 | 32.8265 | 143.347 | 8155.74 | 1838.07 | 463,229,418.90 | 52,935,977.50 | 0.0257 | 0.0141 | 154.11 | 7,586,919.50 | 0.0102 | 971.273 | 1052.21 | 124,322,995.50 | 0.0202 |
| 2025-10-13 03:00 | 24.6086 | 143.442 | 4826.42 | 3921.64 | 265481431 | 116,941,737.90 | 0.0149 | 0.01 | 171.25 | 8,499,203.80 | 0.0059 | 385.313 | 417.422 | 49,320,035.10 | 0.0127 |
| 2025-10-13 03:05 | 23.5365 | 143.486 | 4523.34 | 3661.77 | 247,474,815.60 | 108,958,130.70 | 0.012 | 0.008 | 160.424 | 7,922,633.40 | 0.0049 | 361.062 | 391.151 | 46,215,954.80 | 0.0106 |
| 2025-10-13 03:10 | 24.6213 | 143.605 | 4599.24 | 3726.61 | 251,965,935.30 | 110,948,224.10 | 0.0119 | 0.0083 | 163.133 | 8066427 | 0.0053 | 367.123 | 397.716 | 46,991,687.30 | 0.0117 |
| 2025-10-13 03:15 | 24.4124 | 144.28 | 4548.57 | 3681.96 | 248,862,923.50 | 109,566,592.30 | 0.0131 | 0.0086 | 161.314 | 7,967,008.60 | 0.005 | 363.005 | 393.255 | 46,464,626.40 | 0.0115 |
| 2025-10-13 03:20 | 23.6381 | 143.914 | 4419.56 | 3572.04 | 241,251,450.20 | 106,195,249.20 | 0.0124 | 0.0074 | 156.712 | 7,723,324.40 | 0.0047 | 352.719 | 382.112 | 45148003 | 0.0105 |
| 2025-10-13 03:25 | 17.9274 | 143.2 | 6472.52 | 951.955 | 363,280,151.70 | 25,716,683.30 | 0.011 | 0.0077 | 145.791 | 7,144,504.70 | 0.0047 | 160.548 | 173.927 | 20,550,087.10 | 0.009 |
| 2025-10-13 03:30 | 21.8473 | 143.651 | 8253.34 | 1184.37 | 468,983,799.90 | 32,849,976.80 | 0.015 | 0.01 | 184.516 | 9,204,848.70 | 0.0071 | 197.747 | 214.226 | 25,311,648.70 | 0.0119 |
| 2025-10-13 03:35 | 5.1244 | 103.335 | 444.275 | 165.703 | 5,231,780.70 | 1561056 | 0.0059 | 0.0038 | 14.7458 | 166097 | 0.0024 | 34.7512 | 37.6471 | 4,448,147.80 | 0.0046 |
| 2025-10-13 03:40 | 4.9457 | 104.108 | 446.524 | 166.232 | 5,258,267.70 | 1,566,034.30 | 0.0053 | 0.0037 | 14.8149 | 166875 | 0.0023 | 34.8578 | 37.7626 | 4,461,800.60 | 0.005 |
| 2025-10-13 03:45 | 5.0102 | 103.486 | 444.713 | 165.806 | 5,236,941.20 | 1562026 | 0.0053 | 0.0034 | 14.7593 | 166248 | 0.0024 | 34.7719 | 37.6696 | 4,450,807.80 | 0.004 |
| 2025-10-13 03:50 | 5.311 | 103.996 | 446.2 | 166.155 | 5,254,446.10 | 1565316 | 0.0062 | 0.0036 | 14.8049 | 166763 | 0.0024 | 34.8424 | 37.746 | 4,459,830.70 | 0.0049 |
| 2025-10-13 03:55 | 4.9017 | 103.716 | 445.383 | 165.964 | 5,244,829.50 | 1,563,508.60 | 0.0055 | 0.0039 | 14.7798 | 166480 | 0.0024 | 34.8037 | 37.704 | 4,454,873.90 | 0.0043 |
| 2025-10-13 04:00 | 4.8982 | 104.815 | 448.583 | 166.715 | 5,282,517.40 | 1,570,592.10 | 0.0055 | 0.0036 | 14.8782 | 167588 | 0.0021 | 34.9555 | 37.8684 | 4,474,300.20 | 0.0045 |
| 2025-10-13 04:05 | 5.2458 | 104.655 | 448.118 | 166.606 | 5,277,035.60 | 1,569,561.80 | 0.0054 | 0.0036 | 14.8639 | 167426 | 0.0026 | 34.9334 | 37.8445 | 4,471,474.60 | 0.0048 |
| 2025-10-13 04:10 | 5.0559 | 103.723 | 445.403 | 165.968 | 5245068 | 1,563,553.40 | 0.0054 | 0.0035 | 14.7805 | 166487 | 0.0025 | 34.8047 | 37.7051 | 4,454,996.80 | 0.005 |
| 2025-10-13 04:15 | 5.1512 | 105.202 | 449.712 | 166.98 | 5,295,804.30 | 1,573,089.40 | 0.0052 | 0.0034 | 14.9128 | 167978 | 0.0025 | 35.009 | 37.9264 | 4481149 | 0.0044 |
| 2025-10-13 04:20 | 5.4561 | 105.495 | 450.564 | 167.181 | 5,305,845.90 | 1,574,976.70 | 0.0055 | 0.0036 | 14.939 | 168273 | 0.0022 | 35.0494 | 37.9702 | 4,486,324.90 | 0.0044 |
| 2025-10-13 04:25 | 5.0561 | 104.417 | 447.426 | 166.443 | 5,268,887.50 | 1,568,030.30 | 0.0057 | 0.0033 | 14.8426 | 167187 | 0.0022 | 34.9006 | 37.809 | 4,467,274.60 | 0.0047 |
| 2025-10-13 04:30 | 5.0966 | 104.205 | 446.806 | 166.298 | 5,261,592.20 | 1,566,659.20 | 0.0056 | 0.0032 | 14.8236 | 166973 | 0.0022 | 34.8712 | 37.7771 | 4,463,514.20 | 0.0044 |
| 2025-10-13 04:35 | 5.0959 | 105.372 | 450.206 | 167.097 | 5,301,629.10 | 1,574,184.20 | 0.0053 | 0.0035 | 14.928 | 168149 | 0.0023 | 35.0324 | 37.9518 | 4,484,151.40 | 0.0044 |
| 2025-10-13 04:40 | 5.0916 | 104.902 | 448.838 | 166.775 | 5,285,515.80 | 1,571,155.60 | 0.0049 | 0.0035 | 14.886 | 167676 | 0.0023 | 34.9675 | 37.8815 | 4,475,845.70 | 0.0048 |

… (1,959 more rows and more columns in the original file)

## AgriCore\_recommendation\_memo.docx

[Open the file](output/AgriCore_recommendation_memo.docx) · Word document, 42 KB

**To:** Marvin King, Chief Financial Officer; Charles Fisher, VP Grain Operations

**From:** Nicole Matthews, Database Architect

**Cc:** Diane George, Director of Information Technology

**Date:** 26 August 2026

**Subject:** AgriCore database platform, capital request CR-2027-014: buy option C

#### Recommendation

Buy option C: two new database servers from Harborlight Systems, quote HL-10927, for **\$148,700** before sales tax. Each server has its own storage and a full copy of AgriCore, so if one fails the other takes over. AgriCore stays on SQL Server 2022, the version its vendor certifies.

It is the only option that meets all six requirements at harvest 2031 load. It also costs the least over five years, **\$196,513**, and leaves \$16,300 of the \$165,000 capital limit unspent. Please approve it on 10 September so we can order on 11 September. Harborlight must first change the date its support starts (see “What goes on the purchase order”).

#### What is slowing AgriCore down today

The storage unit is the cause. It was bought in 2018 and every ticket save has to wait for it. In the two busiest hours of 17 October 2025, 82% of AgriCore’s waiting time was spent on storage, while the server’s processor was only 41% busy. An average data read took 20.8 milliseconds (ms) against our target of 5. An average log write, the step that makes a ticket save permanent, took 8.8 ms against a target of 2.

At the busiest moment the unit handled 12,618 reads and writes a second, 85% of the 14,900 it can do. Harvest 2031 would need about 21,209. Nights have the same problem: the position and settlement run finished after 04:30 on 27 of 54 harvest nights, and at 06:50 on the worst.

Tuning will not fix this. We finished ours in August 2025, and the heaviest work left is inside the vendor’s software. If we changed nothing, the time within which 95 in 100 tickets save would go from 2.40 seconds to 6.62 by harvest 2031.

#### How each option does at harvest 2031 load

Harvest 2031 load is 1.68 times last October’s: 7% growth a year, plus 12% for Deshler and Holgate. That is 8,009 tickets on the busiest day. Marcus tested each option at 1.0 and 1.75 times last October’s load, and the figures for R1 to R4 are worked out between those results. For R5, A and B show our last restore drill, C was tested by cutting the power to one server at last October’s load, and D is the provider’s promise. For R6, the databases reach 10.3 TB. Shaded cells miss the requirement.

[TABLE]

#### What each option costs over five years

1 February 2027 to 31 January 2032, before sales tax, with no discounting and our own staff time left out.

|                                                    | **A**         | **B**         | **C**         | **D**         |
|----------------------------------------------------|---------------|---------------|---------------|---------------|
| Paid up front to the supplier                      | \$133,660     | \$185,772     | \$148,700     | \$14,500      |
| Keeping equipment we already own                   | \$44,950      | \$79,267      | –             | –             |
| Microsoft Software Assurance, yearly license cover | \$39,440      | \$120,992     | \$39,440      | –             |
| Hosting and circuit fees                           | –             | –             | –             | \$557,633     |
| Power and cooling                                  | \$10,001      | \$16,280      | \$8,373       | –             |
| **Five-year total**                                | **\$228,051** | **\$402,311** | **\$196,513** | **\$572,133** |
| More than option C                                 | \$31,538      | \$205,798     | –             | \$375,621     |
| Within the \$165,000 capital limit?                | Yes           | **No**        | Yes           | Yes           |

A keeps today’s server, which needs \$6,450 of maintenance and then a \$38,500 replacement in early 2030. B keeps the 2018 storage unit, and its up-front price includes the first year of Software Assurance. D’s first-year bill is \$119,980.

#### Why the other three were turned down

**A, new storage only, would be fast enough through harvest 2029, then falls short.** The server we already have becomes the limit: 67% busy in harvest 2029 and 72% in harvest 2030, against a limit of 70%. In harvest 2031 the nightly run finishes 12 minutes late. The replacement server due in 2030 might cure both, but nobody has tested that. It would not cure the larger problem. With one server, A fails the recovery requirement from the first day.

**B, a new server with large memory, falls short from its first harvest.** Memory speeds up reads, but every ticket save still has to be written to the old storage. Even at last October’s load, 95 in 100 tickets took up to 1.21 seconds and a log write took 7.8 ms. The nightly run is late from harvest 2027 and space drops below 20% after harvest 2030. B is also \$20,772 over the capital limit, so it would wait for the December board vote, after its price expires. Moving the first year of Software Assurance out of capital would bring it to \$155,524 but would not cure any of its failures.

**D, hosting, would do for harvest 2027 and falls short from harvest 2028.** It misses only one requirement, but that is the one drivers feel. Each ticket save makes 38 round trips to Columbus, which adds 0.42 seconds that faster equipment cannot remove. The 95-in-100 time is 0.99 seconds in harvest 2027 and 1.02 in harvest 2028. D would last to 2031 only if growth were about 2.7% a year, not 7%. It costs the most, and leaving the 60-month contract early costs half of the remaining instance fees.

#### What we give up with option C

- **Someone else running it.** We look after two servers ourselves. D would have taken that work away.

- **Use of the second server.** Our licenses let it stand by and take over. It cannot run reports or other work.

- **Protection if the server room is lost.** Both servers sit in the same room. After a fire or flood we would restore from backups, as we would today. The requirements do not cover this case.

- **The lowest price up front.** C costs \$15,040 more than A on the day we order.

- **Certainty after 2031.** Testing stopped at 1.75 times last October’s load, and harvest 2032 would reach 1.80. The tests also used today’s database size, which will roughly double. C has the most speed to spare of the four, but we should check it against real figures after each harvest.

#### What goes on the purchase order

Harborlight Systems, Inc., quote **HL-10927**, dated 11 August 2026, valid to 30 September 2026.

| **Line** | **Description**                                                                                                                                  | **Amount**    | **Order?** |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------|------------|
| 1        | Two database servers as specified, at \$58,900                                                                                                   | \$117,800     | Yes        |
| 2        | Support for both, 24x7 with 4-hour parts, 5 years                                                                                                | \$14,700      | Yes        |
| 3        | Cables, optics and rail kits                                                                                                                     | \$1,800       | Yes        |
| 4        | Installation, setup, data migration, one failover test                                                                                           | \$14,400      | Yes        |
|          | **Order total before sales tax**                                                                                                                 | **\$148,700** |            |
| OPT-1    | More memory, 384 GB in each server. Our edition of SQL Server can use only 128 GB for its data cache, and the 192 GB quoted already covers that. | \$10,320      | No         |
| OPT-2    | SQL Server licenses for the second server. The Software Assurance we already pay for covers a standby server of this size.                       | \$31,560      | No         |

**Change before we sign: term 2, “Support starts on the date of shipment.”** As written, five years of support would run out around 30 October 2031, in the middle of harvest and three months before our five years end. Replace it with: “Support for both servers starts on the date the customer accepts the installed system and runs at least through 31 January 2032, at the quoted price.” The gap is worth about \$735 at the quoted rate.

**Write into line 4:** all four AgriCore databases, the nightly job, the logins and the encryption certificate are set up on both servers. The failover test moves all of them together and is passed before cutover.

**Confirm before ordering:** our Microsoft reseller should put the OPT-2 position in writing. If we did have to buy OPT-2, the order would be \$180,260, over the capital limit.

#### Dates we have to hit

| **Date**         | **What has to happen**                                                                                                                          |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| 4 September 2026 | Harborlight returns the quote with both changes. Reseller confirms the standby license.                                                         |
| 10 September     | Capital committee decides. The harvest freeze is already on (8 September to 4 December).                                                        |
| 11 September     | Order issued. **30 September is the last day** the price holds.                                                                                 |
| 30 October       | Equipment arrives, seven weeks after the order (18 November if we order on the last day).                                                       |
| November         | Build, trial migration from backups, and failover test. The freeze allows this because the new servers are not yet in service.                  |
| 12–13 December   | Cutover weekend. Reserve: 9–10 January 2027.                                                                                                    |
| 31 January 2027  | **Deadline for cutover.**                                                                                                                       |
| 1 February 2027  | Renew Software Assurance, \$7,888, and every year after. If it lapses, the standby is not licensed. Do not renew maintenance on the old server. |
| 31 March 2027    | Manufacturer support on the old storage ends. Old server and storage are out of use by then.                                                    |

The figures here come from the attached workbook, AgriCore_option_evaluation.xlsx. Its “Memo check” sheet lists the calculated ones beside their live values.
