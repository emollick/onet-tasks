# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Holiday\_Readiness\_Evidence.xlsx

[Open the file](output/Holiday_Readiness_Evidence.xlsx) · Excel workbook, 189 KB

**Sheet: Summary**

| Fulfillment platform: conditions expected before January 4, 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| Evidence and calculations behind the memorandum of September 23, 2026. Records through September 20. Dates in column C are calculated and follow the Inputs sheet. |   |   |   |   |   |
| # | Problem | Date it affects the business | Figure behind the date | Act by | Sheet |
| 1 | EDI disk fills. Store and supplier orders stop | 2026-09-29 | 176.5 of 200 GB on Sep 20, growing 19 GB a week | Thu Sep 24 | Plan, Projection |
| 2 | Backups have left out 541 GB since August 23 | Now | Last full backup held 78% of the database | Thu Sep 24, noon | Backup |
| 3 | Shared storage pool fills. Every system on it stops writing | Oct 21 to Oct 25, 2026 | 95.4% allocated on Sep 20, 472 GB left | Submit Thu Sep 24, noon | Plan, Projection |
| 4 | Monitoring goes blind on disk space | 2026-09-29 | Agent 5.3 froze disk readings on two hosts on Sep 3. Seven more hosts are booked | Mon Sep 28 | Checked, Calendar |
| 5 | EDI memory runs out | 2026-11-16 | Passes the highest level on record on Nov 11 | Approve Sep 24, restart Nov 8 | Memory, Projection |
| 5a | EDI certificate expires | 2026-11-17 | About 190 partners need 30 days with the new one | Send by Oct 8 | Calendar |
| 6 | Nightly run misses 04:30 | 2026-11-12 | Finish on Nov 19: 6:46 with no action, 4:59 with the database repaired | Submit by Oct 1 | Nightly run |
| 7 | One application server cannot carry the floor | 2026-11-13 | One server alone: 88% on Sep 18, 109% on Nov 13, 125% on Nov 20 | Submit by Oct 1 | App servers, Nightly run |
|   | Lynchburg circuit | No date | 23% at the busiest five minutes outside the nightly backup copy | Do not order | Circuit |
|   | Alert rules | Average 32 pages a week now | Proposed rules: 26 pages in 12 weeks, highest 4-week average 4.5 a week | Load by Oct 9 | Rules, Replay, Pages by week |
| After the plan |   |   |   |   |   |
|   | Measure | Result | Basis |   |   |
|   | Pool 1 on January 4 | 97.1% | Full about, if growth continues: | 2027-02-04 |   |
|   | EDI memory, highest level (MB) | 6383.8 | Limit 8,192. Highest on record 6,471 |   |   |
|   | November 19 finish, repaired, larger batch server | 04:13 | Limit 04:30. Assumes allocation runs 1.5 times faster |   |   |
|   | November 19 finish with the early start as well | 03:13 | Still on time if the larger server gives no gain: | 03:59 |   |
|   | One application server on November 20 | 63% | 8 vCPU |   |   |
| Sheets |   |   |   |   |   |
|   | Calendar | Windows left, submission deadlines, where each action fits |   |   |   |
|   | Inputs | Every rate, its source and the assumptions that can be changed |   |   |   |
|   | Plan / Projection / Forecast | Storage, log, EDI disk and memory, day by day |   |   |   |
|   | Nightly run / App servers / Memory / Backup / Circuit | One sheet for each finding |   |   |   |
|   | Rules / Replay / Pages by week / Old alerts | Proposed alert rules and the twelve-week test |   |   |   |
|   | Checked | Items set aside, and what the records cannot settle |   |   |   |
|   | Daily / Runs | Source readings used by the formulas |   |   |   |

**Sheet: Calendar**

| Change windows left before the freeze, and where each action fits |   |   |   |   |   |
|---|---|---|---|---|---|
| Times are local. The freeze runs from Monday, October 12, 00:00 to Monday, January 4, 06:00. Only emergency changes approved by the CIO are allowed in it. |   |   |   |   |   |
| Sunday window, 06:00 to 10:00 | Booked for | Booked time | Time left | Usable | Comment |
| September 27 | UPS battery work | 06:00 to 10:00 | None | No | Whole window reserved. Platform on a single power feed, so a complete backup should exist before it |
| October 4 | Core switch firmware | 06:00 to 09:00 | 09:00 to 10:00 | Reserve only | Hosts have no network until 09:00. Needs submission by noon on Sep 24 (10 days) |
| October 11 | Monthly patching and reboot | 06:00 to 08:30 | 08:30 to 10:00 | Yes | Last window. Larger servers take effect with the patching reboot. Needs submission by noon on Oct 1 |
| Normal change submitted by 12:00 on | Advisory board | Earliest start, no interruption | Earliest date for a window (+10 days) | First Sunday window | Comment |
| 2026-09-24 | 2026-09-25 | 2026-09-28 | 2026-10-04 | 2026-10-04 | Same day as the meeting. The target for all normal changes in this plan |
| 2026-10-01 | 2026-10-02 | 2026-10-05 | 2026-10-11 | 2026-10-11 | Last date that still fits: window work Oct 11, other work Oct 5 to Oct 11 |
| 2026-10-08 | 2026-10-09 | 2026-10-12 | 2026-10-18 | 2026-10-18 | Too late. Both dates fall in the freeze |
| Action | Type | Submit by | Planned | Latest | Constraint and check |
| Add /pgdata2 to the backup job. Run a full backup | Standard | Not needed | Sep 24, start 12:00 | Start Sep 26, 12:00 | About 8 hours. Must not overlap the Sunday power work on Sep 27. Ms. Ivanova |
| Hold the August backups at Lynchburg from expiry | Standard | Not needed | Sep 24 | Nov 13 | August 16 full and daily copies through Aug 22. Release after a successful test restore |
| Test restore of the new backup | Normal | Sep 24, 12:00 | Week of Sep 28 | Oct 11 | Took 7 h 20 min in July. Test host only, no interruption |
| Copy aside the documents needed for Shenandoah Valley Produce, release EDI\_SPOOL\_PURGE, return trace to normal | Standard | Not needed | Sep 24 | Sep 25 | Backs out CHG-26-0395. Ms. Rodriguez. The purge removes everything older than seven days. Check the disk on the server itself |
| Roll back monitoring agent 5.3 on ofp-int01 and ofp-prn01. Withdraw CHG-26-0457 | Standard | Not needed | Sep 24 | Sep 28 | The upgrade of the remaining hosts is booked for Sep 29, 10:00. Mr. Scott |
| Remove slot rpt\_db03. Limit log kept for slots to 200 GB | Normal | Sep 24, 12:00 | Sep 28 | Oct 5 | No interruption. Outside the nightly run. Leave dw\_feed and db02\_lyn alone. Ms. Ivanova |
| Repack two tables, then trim /pgdata, /pgwal and the EDI spool | Normal | Sep 24, 12:00 | Sat Oct 3, 20:40 | Sat Oct 10 | No interruption. Not during a backup or the nightly run. Slot must be gone first. See Plan sheet |
| ofp-app01, ofp-app02 and ofp-bat01 from 4 to 8 vCPU | Normal | Sep 24, 12:00 | Oct 11 | Submit by Oct 1 | 15 min each, done with the patching reboot. One application server at a time. A third application server needs 2 h 30 min and an interruption, which no window left can hold |
| Load the new alert rules | Standard | Not needed | Oct 2 | Oct 9 | Rule edits are not allowed in the freeze |
| Order the new as2 certificate and send it to about 190 partners | Standard | Not needed | Order Sep 25, send by Oct 8 | Oct 16 | Partners need 30 days. Oct 8 supports Nov 8. Oct 16 supports Nov 15, the last Sunday before expiry on Nov 17 |
| Restart edi-gateway and change the certificate | Emergency (freeze) | CIO in writing | Sun Nov 8, 06:00 | Nov 15 | 10 min. Partners resend automatically. Memory passes its highest level on record about Nov 11 |
| Restart edi-gateway | Emergency (freeze) | CIO in writing | Sun Dec 6, 06:00 | Dec 6 | 10 min |
| Restart edi-gateway | Emergency (freeze) | CIO in writing | Sun Jan 3, 06:00 | Jan 3 | 10 min. Carries the gateway to patching on Jan 10 |
| Close orders and start the nightly run one hour earlier | Emergency (freeze) | CIO and Distribution | Thu Nov 19 | Tell stores by Nov 2 | One night. 315 stores. Scheduler job change |
| Order additional disk for Pool 1 | Purchase | CIO | Oct 30 | See Plan sheet | 8 to 10 weeks delivery. Install after Jan 4 |

**Sheet: Inputs**

| Inputs and measured rates |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs that can be changed. Other figures are calculated from the Daily and Runs sheets. All other sheets follow. |   |   |   |   |
| # | Item | Value | Unit | Source or method |
| 1 | Pool 1 usable capacity | 10240 | GB | Handbook section 4 |
| 2 | Transaction log volume (/pgwal) | 650 | GB | filesystem\_daily |
| 3 | EDI spool volume | 200 | GB | filesystem\_daily |
| 4 | EDI gateway Java memory limit | 8192 | MB | jvm\_metrics\_hourly |
| 5 | Nightly run must finish by | 04:30 | time | Handbook section 1 |
| 6 | EDI documents per 1,000 order lines | 45.4071 | documents | Daily, Aug 3 to Sep 19 |
| 7 | EDI spool growth per 1,000 documents | 0.3317 | GB | Array reading, Aug 4 to Sep 20. The server agent reading stopped moving on Sep 3 and is not used |
| 8 | Transaction log growth per 1,000 order lines | 0.035 | GB | Daily, Aug 12 (reporting server shut down) to Sep 19 |
| 9 | Document images growth per day | 3.75 | GB | Last 28 days |
| 10 | VDI, finance and system disks growth per day | 1.444 | GB | Since Aug 26, after LUN L014 was deleted |
| 11 | /pgdata2 growth per day | 1.1414 | GB | Last 28 days |
| 12 | /pgdata growth per day | 2.8596 | GB | Last 28 days. Uses space already held by its LUN until a trim is done, so it does not add to the pool before then |
| 13 | EDI memory kept per 1,000 documents | 13.2649 | MB | Memory sheet, average of the four periods between restarts |
| 14 | EDI memory just after a restart | 2649.4 | MB | Memory sheet |
| 15 | EDI memory, highest level on record | 6471 | MB | Sep 12 and 13, when the gateway spent 4.9% of its time on memory clean-up. It has never been tested above this |
| 16 | EDI memory, level treated as failure | 7200 | MB | Judgment. About 1,000 MB of working memory sits on top of the level after clean-up, so 7,200 is where the 8,192 MB limit is reached |
| 17 | Dead rows added per 1,000 order lines | 0.0034 | million | Daily, Aug 12 to Sep 19 |
| 18 | Dead rows, normal level | 0.6659 | million | Average, Jun 29 to Aug 11 |
| 19 | Allocate minutes per 1,000 lines, no dead rows | 0.3655 | min | Straight-line fit across all runs except Aug 5 |
| 20 | Added allocate minutes per 1,000 lines for each million dead rows | 0.0042 | min | Same fit |
| 21 | Wave plan coefficient (minutes = this ÷ 10,000 × thousands of lines²) | 12.2499 |   | Time rises with the square of the lines because the planner compares every order with every other. Fitted exponent on the 71 runs is 1.97 |
| 22 | Import, fixed minutes | 3.6988 | min | Straight-line fit |
| 23 | Import, minutes per 1,000 lines | 0.0858 | min | Straight-line fit |
| 24 | Extract, fixed minutes | 5.4302 | min | Straight-line fit |
| 25 | Extract, minutes per 1,000 lines | 0.0978 | min | Straight-line fit |
| 26 | Speed-up of the allocate step if ofp-bat01 goes from 4 to 8 vCPU | 1.5 | times | Assumption, not measured. ofp-bat01 runs at 96% CPU in this step while ofp-db01 is at about 50%. Doubling the processors could give up to 2.0. Check on the first large night after October 11 |
| 27 | App servers 07:00 CPU, fixed part (both added) | 12.4089 | % | App servers sheet |
| 28 | App servers 07:00 CPU per 1,000 lines of the night before | 0.3157 | % | App servers sheet |
| 29 | Overhead saved when one server carries the load | 5.7184 | % | Measured on Jul 22, when ofp-app01 carried the floor alone from 10:00 to 13:00 |
| 30 | Gateway purge released and trace turned down on | 2026-09-24 | date | Plan |
| 31 | Unused database slot removed on | 2026-09-28 | date | Plan. Earliest start for a normal change submitted by noon on Sep 24 |
| 32 | Database repack and storage trim on | 2026-10-03 | date | Plan. Saturday evening, when there is no nightly run. Fallback Saturday Oct 10 |
| 33 | EDI gateway restart 1 (monthly patching) | 2026-10-11 | date | Forward schedule, CHG-26-0461 |
| 34 | EDI gateway restart 2 | 2026-11-08 | date | Plan. Needs approval under the freeze |
| 35 | EDI gateway restart 3 | 2026-12-06 | date | Plan. Needs approval under the freeze |
| 36 | EDI gateway restart 4 | 2027-01-03 | date | Plan. Needs approval under the freeze |
| 37 | Server system to array size ratio, /pgdata | 1.0046 |   | Aug 22, the day before space was freed |
| 38 | Transaction log LUN after trim | 18.5 | GB | Level before Aug 12 |
| 39 | EDI spool LUN after purge and trim | 60 | GB | Judgment. It was 47 GB before Aug 3. 60 allows for some trace files to remain |
| 40 | Nightly run starts at | 22:30 | time | Handbook section 1 |
| 41 | Earlier start on the peak night | 60 | min | Plan for Thursday, November 19 |
|   | Model check: average size of error over 71 runs | 2.1027 | min | Runs sheet, column O |
|   | Model check: largest error on a normal night | 4.478 | min | Leaves out Jul 30 (import rerun) and Aug 5 (storage controller reset) |

**Sheet: Plan**

| Shared storage and the leftover database slot |   |   |   |   |
|---|---|---|---|---|
| One cause sits behind the growing transaction log, the slowing allocate step and much of the storage growth: a replication slot for a reporting server retired on August 12. |   |   |   |   |
|   | Space a trim would return on the plan date | GB |   | How |
| a | /pgdata LUN held by the array | 2082.5 | GB | Array reading, Sep 20. Flat since Aug 23, when 510 GB moved out |
| b | /pgdata in use on the trim date, at array size | 1689.22 | GB | Server reading plus daily growth |
| c | Returned from /pgdata | 393.279 | GB | a less b. Space the repack frees is not counted |
| d | Transaction log LUN when the slot is removed | 312.644 | GB | Array reading plus growth to the removal date |
| e | Returned from the transaction log | 294.144 | GB | Back to the level before Aug 12 |
| f | EDI spool LUN when the purge is released | 185.682 | GB | Array reading plus growth to the release date |
| g | Returned from the EDI spool | 125.682 | GB |   |
|   | Total returned | 813.106 | GB | c + e + g. /staging is left out because it refills every week |
|   | Dates from the projection | Date |   | Note |
|   | EDI spool full, no action | 2026-09-29 |   | Array reading of 176.5 GB on Sep 20. The server agent still shows 132 GB |
|   | Pool 1 reaches 97% (the array writes to the vendor mailbox only) | 2026-10-01 |   | Handbook section 4 |
|   | Pool 1 full, no action | 2026-10-25 |   | The array rejects new writes for every system in the pool |
|   | Transaction log volume full, no action | 2026-11-15 |   | The pool fills first, so this date would not be reached |
|   | Pool 1 full, slot removed and purge on, but no trim | 2026-11-26 |   | If the trim has to be abandoned, this is the time bought |
|   | Pool 1 on January 4 with the full plan | 9946.22 | GB | At current growth of all systems |
|   | as a share of capacity | 0.9713 |   |   |
|   | Pool 1 full after the full plan | 2027-02-04 |   | Date if growth continues as now |
|   | Last order date for new disk at 10 weeks | 2026-11-26 |   | Delivery is quoted at 8 to 10 weeks. Disk ordered on Sep 24 would arrive Nov 19 at the earliest, after the pool is full |
|   | the same, if database growth falls back to the rate before Aug 12 | 2026-12-07 |   | Database growth more than doubled after Aug 23 while old rows could not be cleared |
|   | Pool 1 full, straight line of total growth since Aug 26 | 2026-10-21 |   | Cross-check. Earlier than the date above because it assumes the EDI spool goes on growing past 200 GB |
|   | The leftover slot: evidence from the September 20 database capture | Value |   | Reading |
|   | Log kept for rpt\_db03 (retired server, inactive) | 253.2 | GB | Current position 2C1/4A91B3D8 less 281/FDC8C397. This accounts for the growth of /pgwal since Aug 12 |
|   | Log kept for dw\_feed (cloud warehouse, inactive at the moment of capture) | 0.38 | GB | Normal for an hourly load. Do not remove this slot |
|   | Log kept for db02\_lyn (Lynchburg standby, active) | 0 | GB | Healthy. Do not remove this slot |
|   | Oldest row version the database must keep | 3025673767 |   | Reported by the 21:31 vacuum. It is the same number as the xmin held by rpt\_db03, so this slot is also what stops old rows being cleared |
|   | Limit on log kept for slots (max\_slot\_wal\_keep\_size) | -1 (none) |   | Set a limit of 200 GB so that one dead slot cannot fill the volume again |
|   | Transaction log on /pgwal, Aug 11 and Sep 20 | 15 and 266 | GB | Growth begins on the day ofp-db03 was shut down (CHG-26-0409) |
|   | Order of work, Saturday October 3 (fallback October 10) | Start |   | Note |
|   | Trial trim of the EDI spool | 20:40 |   | About 6 min. Starts after the 20:15 backup. Watch disk delay. Stop if it passes 20 ms |
|   | Repack stock\_alloc and order\_line | 21:00 |   | 1 h 15 min. No nightly run on Saturdays |
|   | Trim /pgdata | 22:20 |   | About 50 min at 40 min per TB of free space |
|   | Trim /pgwal | 23:15 |   | About 25 min |
|   | Check pool reading | 23:55 |   | Daily array report |
|   | Switch the weekly trim timer back on | After a clean trial |   | Disabled since November 2024 after INC-24-1187. Vendor lists that fault as corrected in firmware 6.2. The array is on 6.4.2 |

**Sheet: Projection**

| Day-by-day projection, September 21, 2026 to January 10, 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line carries forward the September 20 readings at the rates on the Inputs sheet, scaled by forecast orders. Red marks a limit reached. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Day | Week lines (000) | Share of week | Lines that night (000) | EDI documents (000) | EDI spool, no action (GB) | Transaction log, no action (GB) | Pool 1, no action (GB) | Pool 1, slot removed and purge on, no trim (GB) | Pool 1, full plan (GB) | EDI memory, patch restart only (MB) | EDI memory, planned restarts (MB) | Dead rows, no action (million) |
| 2026-09-21 | Mon | 1270 | 0.16 | 203.2 | 9.2267 | 179.561 | 272.918 | 9784.61 | 9784.61 | 9784.61 | 3665.39 | 3665.39 | 26.4412 |
| 2026-09-22 | Tue | 1270 | 0.15 | 190.5 | 8.6501 | 182.43 | 279.59 | 9800.49 | 9800.49 | 9800.49 | 3780.13 | 3780.13 | 27.0893 |
| 2026-09-23 | Wed | 1270 | 0.17 | 215.9 | 9.8034 | 185.682 | 287.153 | 9817.64 | 9817.64 | 9817.64 | 3910.18 | 3910.18 | 27.8237 |
| 2026-09-24 | Thu | 1270 | 0.2 | 254 | 11.5334 | 189.508 | 296.05 | 9836.7 | 9832.87 | 9832.87 | 4063.17 | 4063.17 | 28.6878 |
| 2026-09-25 | Fri | 1270 | 0.15 | 190.5 | 8.6501 | 192.378 | 302.722 | 9852.58 | 9845.88 | 9845.88 | 4177.91 | 4177.91 | 29.3358 |
| 2026-09-26 | Sat | 1270 | 0 | 0 | 0 | 192.378 | 302.722 | 9858.91 | 9852.22 | 9852.22 | 4177.91 | 4177.91 | 29.3358 |
| 2026-09-27 | Sun | 1280 | 0.17 | 217.6 | 9.8806 | 195.655 | 310.344 | 9876.15 | 9866.17 | 9866.17 | 4308.97 | 4308.97 | 30.0761 |
| 2026-09-28 | Mon | 1280 | 0.16 | 204.8 | 9.2994 | 198.74 | 317.518 | 9892.74 | 9872.51 | 9872.51 | 4432.33 | 4432.33 | 30.7728 |
| 2026-09-29 | Tue | 1280 | 0.15 | 192 | 8.7182 | 201.632 | 324.243 | 9907.06 | 9878.85 | 9878.85 | 4547.97 | 4547.97 | 31.4259 |
| 2026-09-30 | Wed | 1280 | 0.17 | 217.6 | 9.8806 | 204.91 | 331.865 | 9921.02 | 9885.18 | 9885.18 | 4679.04 | 4679.04 | 32.1661 |
| 2026-10-01 | Thu | 1280 | 0.2 | 256 | 11.6242 | 208.766 | 340.832 | 9936.32 | 9891.52 | 9891.52 | 4833.23 | 4833.23 | 33.037 |
| 2026-10-02 | Fri | 1280 | 0.15 | 192 | 8.7182 | 211.658 | 347.558 | 9949.38 | 9897.85 | 9897.85 | 4948.88 | 4948.88 | 33.6901 |
| 2026-10-03 | Sat | 1280 | 0 | 0 | 0 | 211.658 | 347.558 | 9955.72 | 9904.19 | 9091.08 | 4948.88 | 4948.88 | 33.6901 |
| 2026-10-04 | Sun | 1290 | 0.17 | 219.3 | 9.9578 | 214.962 | 355.239 | 9969.74 | 9910.52 | 9100.28 | 5080.97 | 5080.97 | 34.4362 |
| 2026-10-05 | Mon | 1290 | 0.16 | 206.4 | 9.372 | 218.071 | 362.469 | 9983.3 | 9916.86 | 9109.47 | 5205.29 | 5205.29 | 35.1383 |
| 2026-10-06 | Tue | 1290 | 0.15 | 193.5 | 8.7863 | 220.985 | 369.247 | 9996.41 | 9923.19 | 9118.67 | 5321.84 | 5321.84 | 35.7965 |
| 2026-10-07 | Wed | 1290 | 0.17 | 219.3 | 9.9578 | 224.288 | 376.928 | 10010.4 | 9929.53 | 9127.86 | 5453.93 | 5453.93 | 36.5426 |
| 2026-10-08 | Thu | 1290 | 0.2 | 258 | 11.715 | 228.175 | 385.965 | 10025.8 | 9935.86 | 9137.06 | 5609.33 | 5609.33 | 37.4202 |
| 2026-10-09 | Fri | 1290 | 0.15 | 193.5 | 8.7863 | 231.089 | 392.743 | 10038.9 | 9942.2 | 9146.25 | 5725.88 | 5725.88 | 38.0785 |
| 2026-10-10 | Sat | 1290 | 0 | 0 | 0 | 231.089 | 392.743 | 10045.3 | 9948.54 | 9155.45 | 5725.88 | 5725.88 | 38.0785 |
| 2026-10-11 | Sun | 1300 | 0.17 | 221 | 10.035 | 234.418 | 400.484 | 10059.3 | 9954.87 | 9164.64 | 2782.51 | 2782.51 | 38.8303 |
| 2026-10-12 | Mon | 1300 | 0.16 | 208 | 9.4447 | 237.551 | 407.77 | 10072.9 | 9961.21 | 9173.84 | 2907.8 | 2907.8 | 39.5378 |
| 2026-10-13 | Tue | 1300 | 0.15 | 195 | 8.8544 | 240.489 | 414.6 | 10086.1 | 9967.54 | 9183.03 | 3025.25 | 3025.25 | 40.2012 |
| 2026-10-14 | Wed | 1300 | 0.17 | 221 | 10.035 | 243.817 | 422.341 | 10100.2 | 9973.88 | 9192.23 | 3158.36 | 3158.36 | 40.953 |
| 2026-10-15 | Thu | 1300 | 0.2 | 260 | 11.8059 | 247.734 | 431.448 | 10115.6 | 9980.21 | 9201.42 | 3314.97 | 3314.97 | 41.8375 |
| 2026-10-16 | Fri | 1300 | 0.15 | 195 | 8.8544 | 250.671 | 438.279 | 10128.8 | 9986.55 | 9210.62 | 3432.42 | 3432.42 | 42.5008 |
| 2026-10-17 | Sat | 1300 | 0 | 0 | 0 | 250.671 | 438.279 | 10135.1 | 9992.88 | 9219.81 | 3432.42 | 3432.42 | 42.5008 |
| 2026-10-18 | Sun | 1320 | 0.17 | 224.4 | 10.1894 | 254.051 | 446.139 | 10149.3 | 9999.22 | 9229.01 | 3567.58 | 3567.58 | 43.2642 |
| 2026-10-19 | Mon | 1320 | 0.16 | 211.2 | 9.59 | 257.232 | 453.536 | 10163.1 | 10005.6 | 9238.2 | 3694.79 | 3694.79 | 43.9826 |
| 2026-10-20 | Tue | 1320 | 0.15 | 198 | 8.9906 | 260.215 | 460.472 | 10176.3 | 10011.9 | 9247.4 | 3814.05 | 3814.05 | 44.6562 |
| 2026-10-21 | Wed | 1320 | 0.17 | 224.4 | 10.1894 | 263.595 | 468.332 | 10190.5 | 10018.2 | 9256.59 | 3949.21 | 3949.21 | 45.4196 |
| 2026-10-22 | Thu | 1320 | 0.2 | 264 | 11.9875 | 267.572 | 477.579 | 10206.1 | 10024.6 | 9265.79 | 4108.23 | 4108.23 | 46.3176 |
| 2026-10-23 | Fri | 1320 | 0.15 | 198 | 8.9906 | 270.554 | 484.515 | 10219.4 | 10030.9 | 9274.98 | 4227.48 | 4227.48 | 46.9912 |
| 2026-10-24 | Sat | 1320 | 0 | 0 | 0 | 270.554 | 484.515 | 10225.7 | 10037.2 | 9284.18 | 4227.48 | 4227.48 | 46.9912 |
| 2026-10-25 | Sun | 1360 | 0.17 | 231.2 | 10.4981 | 274.037 | 492.613 | 10240.2 | 10043.6 | 9293.37 | 4366.74 | 4366.74 | 47.7777 |
| 2026-10-26 | Mon | 1360 | 0.16 | 217.6 | 9.8806 | 277.314 | 500.235 | 10254.1 | 10049.9 | 9302.57 | 4497.81 | 4497.81 | 48.5179 |
| 2026-10-27 | Tue | 1360 | 0.15 | 204 | 9.2631 | 280.387 | 507.381 | 10267.6 | 10056.2 | 9311.76 | 4620.68 | 4620.68 | 49.2119 |
| 2026-10-28 | Wed | 1360 | 0.17 | 231.2 | 10.4981 | 283.87 | 515.479 | 10282 | 10062.6 | 9320.96 | 4759.94 | 4759.94 | 49.9984 |
| 2026-10-29 | Thu | 1360 | 0.2 | 272 | 12.3507 | 287.967 | 525.006 | 10297.9 | 10068.9 | 9330.15 | 4923.77 | 4923.77 | 50.9237 |
| 2026-10-30 | Fri | 1360 | 0.15 | 204 | 9.2631 | 291.039 | 532.152 | 10311.4 | 10075.2 | 9339.35 | 5046.64 | 5046.64 | 51.6176 |
| 2026-10-31 | Sat | 1360 | 0 | 0 | 0 | 291.039 | 532.152 | 10317.7 | 10081.6 | 9348.54 | 5046.64 | 5046.64 | 51.6176 |
| 2026-11-01 | Sun | 1440 | 0.17 | 244.8 | 11.1157 | 294.727 | 540.727 | 10332.6 | 10087.9 | 9357.74 | 5194.09 | 5194.09 | 52.4504 |
| 2026-11-02 | Mon | 1440 | 0.16 | 230.4 | 10.4618 | 298.197 | 548.797 | 10347 | 10094.3 | 9366.93 | 5332.87 | 5332.87 | 53.2342 |
| 2026-11-03 | Tue | 1440 | 0.15 | 216 | 9.8079 | 301.451 | 556.363 | 10360.9 | 10100.6 | 9376.13 | 5462.97 | 5462.97 | 53.969 |
| 2026-11-04 | Wed | 1440 | 0.17 | 244.8 | 11.1157 | 305.138 | 564.938 | 10375.8 | 10106.9 | 9385.32 | 5610.42 | 5610.42 | 54.8017 |
| 2026-11-05 | Thu | 1440 | 0.2 | 288 | 13.0772 | 309.476 | 575.026 | 10392.3 | 10113.3 | 9394.52 | 5783.88 | 5783.88 | 55.7814 |
| 2026-11-06 | Fri | 1440 | 0.15 | 216 | 9.8079 | 312.73 | 582.592 | 10406.2 | 10119.6 | 9403.71 | 5913.99 | 5913.99 | 56.5162 |
| 2026-11-07 | Sat | 1440 | 0 | 0 | 0 | 312.73 | 582.592 | 10412.5 | 10125.9 | 9412.91 | 5913.99 | 5913.99 | 56.5162 |
| 2026-11-08 | Sun | 1620 | 0.17 | 275.4 | 12.5051 | 316.878 | 592.238 | 10428.5 | 10132.3 | 9422.1 | 6079.87 | 2815.28 | 57.4531 |
| 2026-11-09 | Mon | 1620 | 0.16 | 259.2 | 11.7695 | 320.783 | 601.317 | 10443.9 | 10138.6 | 9431.3 | 6235.99 | 2971.4 | 58.3348 |
| 2026-11-10 | Tue | 1620 | 0.15 | 243 | 11.0339 | 324.443 | 609.829 | 10458.7 | 10144.9 | 9440.49 | 6382.35 | 3117.77 | 59.1615 |
| 2026-11-11 | Wed | 1620 | 0.17 | 275.4 | 12.5051 | 328.591 | 619.476 | 10474.7 | 10151.3 | 9449.69 | 6548.23 | 3283.65 | 60.0983 |
| 2026-11-12 | Thu | 1620 | 0.2 | 324 | 14.7119 | 333.472 | 630.824 | 10492.4 | 10157.6 | 9458.88 | 6743.38 | 3478.8 | 61.2005 |
| 2026-11-13 | Fri | 1620 | 0.15 | 243 | 11.0339 | 337.132 | 639.336 | 10507.2 | 10163.9 | 9468.08 | 6889.75 | 3625.16 | 62.0271 |
| 2026-11-14 | Sat | 1620 | 0 | 0 | 0 | 337.132 | 639.336 | 10513.6 | 10170.3 | 9477.27 | 6889.75 | 3625.16 | 62.0271 |
| 2026-11-15 | Sun | 1880 | 0.17 | 319.6 | 14.5121 | 341.946 | 650.531 | 10530.6 | 10176.6 | 9486.47 | 7082.25 | 3817.66 | 63.1144 |
| 2026-11-16 | Mon | 1880 | 0.16 | 300.8 | 13.6585 | 346.477 | 661.067 | 10536.9 | 10182.9 | 9495.66 | 7263.43 | 3998.84 | 64.1376 |

… (55 more rows in the original file)

(2 charts on this sheet)

**Sheet: Nightly run**

| Nightly run: forecast finish times, September 21 to January 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limit is 04:30. First pick is 05:00 and first trucks leave at 07:15. Red marks a late finish. Closed nights and Saturdays are blank. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night of | Day | Lines (000) | Import (min) | Allocate, no action (min) | Allocate, database repaired (min) | Wave plan (min) | Extract (min) | Finish, no action | Finish, database repaired | Finish, repaired and larger batch server | Finish, same plus early start on Nov 19 | Late by, no action (min) | Late by, repaired (min) | One app server next morning, CPU (%) | Late nights |
| 2026-09-21 | Mon | 203.2 | 21.1429 | 97.0823 | 97.0823 | 50.5802 | 25.3109 | 01:44 | 01:44 | 01:44 | 01:44 | 0 | 0 | 70.8345 | Number of nights after 04:30 |
| 2026-09-22 | Tue | 190.5 | 20.0526 | 91.539 | 91.539 | 44.4552 | 24.0683 | 01:30 | 01:30 | 01:30 | 01:30 | 0 | 0 | 66.8255 | First late night |
| 2026-09-23 | Wed | 215.9 | 22.2331 | 104.418 | 104.418 | 57.1003 | 26.5534 | 02:00 | 02:00 | 02:00 | 02:00 | 0 | 0 | 74.8435 | Finish on Thursday, November 19 |
| 2026-09-24 | Thu | 254 | 25.5039 | 123.776 | 123.776 | 79.0316 | 30.281 | 02:48 | 02:48 | 02:48 | 02:48 | 0 | 0 | 86.8705 | Finish on Thursday, December 17 |
| 2026-09-25 | Fri | 190.5 | 20.0526 | 93.3566 | 93.3566 | 44.4552 | 24.0683 | 01:31 | 01:31 | 01:31 | 01:31 | 0 | 0 | 66.8255 |   |
| 2026-09-26 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   | Tests on the November 19 night |
| 2026-09-27 | Sun | 217.6 | 22.3791 | 107.321 | 107.321 | 58.0031 | 26.7197 | 02:04 | 02:04 | 02:04 | 02:04 | 0 | 0 | 75.3801 | Case |
| 2026-09-28 | Mon | 204.8 | 21.2802 | 101.614 | 101.614 | 51.3799 | 25.4674 | 01:49 | 01:49 | 01:49 | 01:49 | 0 | 0 | 71.3396 | Forecast, Thursday share 20% |
| 2026-09-29 | Tue | 192 | 20.1814 | 95.796 | 95.796 | 45.1581 | 24.2151 | 01:35 | 01:35 | 01:35 | 01:35 | 0 | 0 | 67.299 | Thursday share 21% (Demand Planning allows one point either way) |
| 2026-09-30 | Wed | 217.6 | 22.3791 | 109.253 | 109.253 | 58.0031 | 26.7197 | 02:06 | 02:06 | 02:06 | 02:06 | 0 | 0 | 75.3801 | As forecast, larger server gives no gain |
| 2026-10-01 | Thu | 256 | 25.6756 | 129.48 | 129.48 | 80.281 | 30.4767 | 02:55 | 02:55 | 02:55 | 02:55 | 0 | 0 | 87.5018 | Share 21%, larger server gives no gain |
| 2026-10-02 | Fri | 192 | 20.1814 | 97.6423 | 97.6423 | 45.1581 | 24.2151 | 01:37 | 01:37 | 01:37 | 01:37 | 0 | 0 | 67.299 | Same night last year (Nov 2025 volume, clean database) |
| 2026-10-03 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-04 | Sun | 219.3 | 22.525 | 112.221 | 80.7681 | 58.9129 | 26.8861 | 02:10 | 01:39 | 01:39 | 01:39 | 0 | 0 | 75.9168 | Largest order night that still finishes by 04:30 with the database repaired and no other change (000 lines) |
| 2026-10-05 | Mon | 206.4 | 21.4176 | 106.235 | 76.017 | 52.1858 | 25.624 | 01:55 | 01:25 | 01:25 | 01:25 | 0 | 0 | 71.8446 |   |
| 2026-10-06 | Tue | 193.5 | 20.3102 | 100.136 | 71.2659 | 45.8664 | 24.3618 | 01:40 | 01:11 | 01:11 | 01:11 | 0 | 0 | 67.7725 | Adding processors cannot speed up the wave planner, which uses one thread. |
| 2026-10-07 | Wed | 219.3 | 22.525 | 114.182 | 80.7681 | 58.9129 | 26.8861 | 02:12 | 01:39 | 01:39 | 01:39 | 0 | 0 | 75.9168 | It can speed up the allocate step, which uses all processors. |
| 2026-10-08 | Thu | 258 | 25.8473 | 135.294 | 95.0212 | 81.5403 | 30.6724 | 03:03 | 02:23 | 02:23 | 02:23 | 0 | 0 | 88.1332 | The November 19 finish with no action assumes the pool has not filled before then. It would have. |
| 2026-10-09 | Fri | 193.5 | 20.3102 | 102.011 | 71.2659 | 45.8664 | 24.3618 | 01:42 | 01:11 | 01:11 | 01:11 | 0 | 0 | 67.7725 |   |
| 2026-10-10 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-11 | Sun | 221 | 22.671 | 117.215 | 81.3942 | 59.8298 | 27.0524 | 02:16 | 01:40 | 01:13 | 01:13 | 0 | 0 | 76.4534 |   |
| 2026-10-12 | Mon | 208 | 21.555 | 110.945 | 76.6063 | 52.998 | 25.7805 | 02:01 | 01:26 | 01:01 | 01:01 | 0 | 0 | 72.3497 |   |
| 2026-10-13 | Tue | 195 | 20.4389 | 104.56 | 71.8184 | 46.5803 | 24.5086 | 01:46 | 01:13 | 00:49 | 00:49 | 0 | 0 | 68.246 |   |
| 2026-10-14 | Wed | 221 | 22.671 | 119.207 | 81.3942 | 59.8298 | 27.0524 | 02:18 | 01:40 | 01:13 | 01:13 | 0 | 0 | 76.4534 |   |
| 2026-10-15 | Thu | 260 | 26.019 | 141.22 | 95.7578 | 82.8094 | 30.8681 | 03:10 | 02:25 | 01:53 | 01:53 | 0 | 0 | 88.7645 |   |
| 2026-10-16 | Fri | 195 | 20.4389 | 106.465 | 71.8184 | 46.5803 | 24.5086 | 01:47 | 01:13 | 00:49 | 00:49 | 0 | 0 | 68.246 |   |
| 2026-10-17 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-18 | Sun | 224.4 | 22.9628 | 123.244 | 82.6464 | 61.6849 | 27.385 | 02:25 | 01:44 | 01:17 | 01:17 | 0 | 0 | 77.5267 |   |
| 2026-10-19 | Mon | 211.2 | 21.8297 | 116.638 | 77.7848 | 54.6413 | 26.0936 | 02:09 | 01:30 | 01:04 | 01:04 | 0 | 0 | 73.3599 |   |
| 2026-10-20 | Tue | 198 | 20.6965 | 109.915 | 72.9233 | 48.0246 | 24.8021 | 01:53 | 01:16 | 00:52 | 00:52 | 0 | 0 | 69.193 |   |
| 2026-10-21 | Wed | 224.4 | 22.9628 | 125.298 | 82.6464 | 61.6849 | 27.385 | 02:27 | 01:44 | 01:17 | 01:17 | 0 | 0 | 77.5267 |   |
| 2026-10-22 | Thu | 264 | 26.3624 | 148.416 | 97.231 | 85.377 | 31.2594 | 03:21 | 02:30 | 01:57 | 01:57 | 0 | 0 | 90.0272 |   |
| 2026-10-23 | Fri | 198 | 20.6965 | 111.879 | 72.9233 | 48.0246 | 24.8021 | 01:55 | 01:16 | 00:52 | 00:52 | 0 | 0 | 69.193 |   |
| 2026-10-24 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-25 | Sun | 231.2 | 23.5466 | 131.41 | 85.1508 | 65.48 | 28.0503 | 02:38 | 01:52 | 01:23 | 01:23 | 0 | 0 | 79.6732 |   |
| 2026-10-26 | Mon | 217.6 | 22.3791 | 124.364 | 80.142 | 58.0031 | 26.7197 | 02:21 | 01:37 | 01:10 | 01:10 | 0 | 0 | 75.3801 |   |
| 2026-10-27 | Tue | 204 | 21.2116 | 117.193 | 75.1331 | 50.9792 | 25.3891 | 02:04 | 01:22 | 00:57 | 00:57 | 0 | 0 | 71.087 |   |
| 2026-10-28 | Wed | 231.2 | 23.5466 | 133.591 | 85.1508 | 65.48 | 28.0503 | 02:40 | 01:52 | 01:23 | 01:23 | 0 | 0 | 79.6732 |   |
| 2026-10-29 | Thu | 272 | 27.0492 | 158.234 | 100.177 | 90.6298 | 32.0421 | 03:37 | 02:39 | 02:06 | 02:06 | 0 | 0 | 92.5526 |   |
| 2026-10-30 | Fri | 204 | 21.2116 | 119.277 | 75.1331 | 50.9792 | 25.3891 | 02:06 | 01:22 | 00:57 | 00:57 | 0 | 0 | 71.087 |   |
| 2026-10-31 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-01 | Sun | 244.8 | 24.7141 | 143.998 | 90.1597 | 73.4101 | 29.3809 | 03:01 | 02:07 | 01:37 | 01:37 | 0 | 0 | 83.9663 |   |
| 2026-11-02 | Mon | 230.4 | 23.4779 | 136.295 | 84.8562 | 65.0276 | 27.9721 | 02:42 | 01:51 | 01:23 | 01:23 | 0 | 0 | 79.4207 |   |
| 2026-11-03 | Tue | 216 | 22.2417 | 128.45 | 79.5527 | 57.1532 | 26.5632 | 02:24 | 01:35 | 01:08 | 01:08 | 0 | 0 | 74.8751 |   |
| 2026-11-04 | Wed | 244.8 | 24.7141 | 146.443 | 90.1597 | 73.4101 | 29.3809 | 03:03 | 02:07 | 01:37 | 01:37 | 0 | 0 | 83.9663 |   |
| 2026-11-05 | Thu | 288 | 28.4227 | 173.484 | 106.07 | 101.606 | 33.6075 | 04:07 | 02:59 | 02:24 | 02:24 | 0 | 0 | 97.6033 |   |
| 2026-11-06 | Fri | 216 | 22.2417 | 130.787 | 79.5527 | 57.1532 | 26.5632 | 02:26 | 01:35 | 01:08 | 01:08 | 0 | 0 | 74.8751 |   |
| 2026-11-07 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-08 | Sun | 275.4 | 27.341 | 167.849 | 101.43 | 92.9097 | 32.3748 | 03:50 | 02:44 | 02:10 | 02:10 | 0 | 0 | 93.6258 |   |
| 2026-11-09 | Mon | 259.2 | 25.9503 | 158.946 | 95.4632 | 82.3006 | 30.7898 | 03:27 | 02:24 | 01:52 | 01:52 | 0 | 0 | 88.512 |   |
| 2026-11-10 | Tue | 243 | 24.5596 | 149.865 | 89.4968 | 72.3345 | 29.2048 | 03:05 | 02:05 | 01:35 | 01:35 | 0 | 0 | 83.3981 |   |
| 2026-11-11 | Wed | 275.4 | 27.341 | 170.943 | 101.43 | 92.9097 | 32.3748 | 03:53 | 02:44 | 02:10 | 02:10 | 0 | 0 | 93.6258 |   |
| 2026-11-12 | Thu | 324 | 31.5132 | 202.626 | 119.329 | 128.595 | 37.1297 | 05:09 | 03:46 | 03:06 | 03:06 | 39.864 | 0 | 108.967 |   |
| 2026-11-13 | Fri | 243 | 24.5596 | 152.823 | 89.4968 | 72.3345 | 29.2048 | 03:08 | 02:05 | 01:35 | 01:35 | 0 | 0 | 83.3981 |   |
| 2026-11-14 | Sat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-15 | Sun | 319.6 | 31.1355 | 202.472 | 117.709 | 125.126 | 36.6992 | 05:05 | 03:40 | 03:01 | 03:01 | 35.4328 | 0 | 107.578 |   |
| 2026-11-16 | Mon | 300.8 | 29.5216 | 191.869 | 110.784 | 110.838 | 34.8599 | 04:37 | 03:16 | 02:39 | 02:39 | 7.0889 | 0 | 101.644 |   |

… (55 more rows and more columns in the original file)

**Sheet: App servers**

| Application servers: can one carry the floor alone? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 07:00 is the busiest hour. CPU follows the size of the order run the night before. The handbook requires either server to be able to carry the floor if the other is lost. |   |   |   |   |   |   |   |   |   |
| Morning of | Day | Lines, night before (000) | CPU of both at 07:00, added (%) | Five-min peaks of both, added (%) | One server alone: Wednesday, July 22, 10:00 to 13:00 (CHG-26-0381) |   |   |   |   |
| 2026-06-30 | Tue | 234.518 | 86.4 | 99.2 |   |   |   |   |   |
| 2026-07-01 | Wed | 211.508 | 79.7 | 91.1 | Hour | Expected of both, fitted (%) | Seen on ofp-app01 alone (%) | Five-min peak alone (%) | Saved (%) |
| 2026-07-02 | Thu | 237.808 | 86.7 | 101.4 | 10:00 | 65.7776 | 59.4 | 68.6 | 6.3776 |
| 2026-07-03 | Fri | 296.062 | 103.9 | 119.2 | 11:00 | 60.494 | 55 | 61.7 | 5.494 |
| 2026-07-06 | Mon | 210.554 | 79.8 | 95.4 | 12:00 | 55.6838 | 50.4 | 56.9 | 5.2838 |
| 2026-07-07 | Tue | 194.908 | 70.3 | 82.8 |   |   |   |   |   |
| 2026-07-08 | Wed | 181.154 | 68.2 | 78.4 |   |   |   |   |   |
| 2026-07-09 | Thu | 205.673 | 76.9 | 89.1 | Average saved by running one server |   |   |   | 5.7184 |
| 2026-07-10 | Fri | 235.673 | 85.8 | 98.9 |   |   |   |   |   |
| 2026-07-13 | Mon | 213.321 | 81.9 | 95.7 |   |   |   |   |   |
| 2026-07-14 | Tue | 195.438 | 74.3 | 85.4 | Point | Lines the night before (000) | One server, 4 vCPU (%) | One server, 8 vCPU (%) |   |
| 2026-07-15 | Wed | 185.926 | 70.1 | 79.8 | Fri Sep 18, 2026 (latest) | 258.801 | 88.386 | 44.193 |   |
| 2026-07-16 | Thu | 209.095 | 76.8 | 87.1 | Fri Nov 13 | 324 | 108.967 | 54.4837 |   |
| 2026-07-17 | Fri | 247.283 | 90.4 | 104.3 | Fri Nov 20 (peak) | 376 | 125.382 | 62.6911 |   |
| 2026-07-20 | Mon | 207.27 | 78 | 89.5 | Fri Nov 27 | 327.711 | 110.139 | 55.0694 |   |
| 2026-07-21 | Tue | 201.841 | 75.6 | 85.6 | Fri Dec 18 | 340 | 114.018 | 57.009 |   |
| 2026-07-22 | Wed | 186.814 | 70.3 | 80.5 |   |   |   |   |   |
| 2026-07-23 | Thu | 203.713 | 75.6 | 86.8 | Lines at which one server reaches 100% | 295.592 |   |   |   |
| 2026-07-24 | Fri | 254.584 | 93.2 | 108.4 |   |   |   |   |   |
| 2026-07-27 | Mon | 207.114 | 79.5 | 91.9 | These are hourly averages. Five-minute peaks run about 12 to 17 points higher, |   |   |   |   |
| 2026-07-28 | Tue | 195.312 | 71.8 | 83.3 | so a loss on a Friday morning would already be felt today at about 100%. |   |   |   |   |
| 2026-07-29 | Wed | 190.951 | 72.7 | 84.8 | Memory is not the limit: ofp-app01 memory did not rise on July 22. |   |   |   |   |
| 2026-07-30 | Thu | 208.343 | 79.2 | 91.1 | With both servers up, each stays under 70% on the peak morning. The risk is the loss of one. |   |   |   |   |
| 2026-07-31 | Fri | 251.129 | 91.1 | 104.9 |   |   |   |   |   |
| 2026-08-03 | Mon | 208.418 | 77.5 | 89.8 |   |   |   |   |   |
| 2026-08-04 | Tue | 201.927 | 76.2 | 86.9 |   |   |   |   |   |
| 2026-08-05 | Wed | 183.619 | 70.6 | 79.5 |   |   |   |   |   |
| 2026-08-06 | Thu | 210.67 | 79.5 | 91.3 |   |   |   |   |   |
| 2026-08-07 | Fri | 253.185 | 93.9 | 111.3 |   |   |   |   |   |
| 2026-08-10 | Mon | 218.149 | 81.5 | 93.9 |   |   |   |   |   |
| 2026-08-11 | Tue | 201.905 | 77.6 | 90.6 |   |   |   |   |   |
| 2026-08-12 | Wed | 186.392 | 72.4 | 84.3 |   |   |   |   |   |
| 2026-08-13 | Thu | 212.6 | 77.9 | 89.3 |   |   |   |   |   |
| 2026-08-14 | Fri | 258.858 | 95.5 | 109.8 |   |   |   |   |   |
| 2026-08-17 | Mon | 210.586 | 78.4 | 90.4 |   |   |   |   |   |
| 2026-08-18 | Tue | 200.946 | 76.3 | 86.1 |   |   |   |   |   |
| 2026-08-19 | Wed | 195.795 | 73.5 | 85.3 |   |   |   |   |   |
| 2026-08-20 | Thu | 215.361 | 81.2 | 92.2 |   |   |   |   |   |
| 2026-08-21 | Fri | 243.609 | 89.7 | 102.9 |   |   |   |   |   |
| 2026-08-24 | Mon | 214.745 | 80.4 | 93.9 |   |   |   |   |   |
| 2026-08-25 | Tue | 201.954 | 77.6 | 88.9 |   |   |   |   |   |
| 2026-08-26 | Wed | 189.613 | 71.4 | 82.3 |   |   |   |   |   |
| 2026-08-27 | Thu | 205.313 | 77.5 | 88.5 |   |   |   |   |   |
| 2026-08-28 | Fri | 258.221 | 93.6 | 106.1 |   |   |   |   |   |
| 2026-08-31 | Mon | 235.079 | 87.8 | 100 |   |   |   |   |   |
| 2026-09-01 | Tue | 209.432 | 79.2 | 89.2 |   |   |   |   |   |
| 2026-09-02 | Wed | 203.673 | 77.6 | 91.1 |   |   |   |   |   |
| 2026-09-03 | Thu | 231.745 | 86.5 | 98.6 |   |   |   |   |   |
| 2026-09-04 | Fri | 254.816 | 91.4 | 103 |   |   |   |   |   |
| 2026-09-07 | Mon | 203.499 | 77.9 | 89.6 |   |   |   |   |   |
| 2026-09-08 | Tue | 195.331 | 75.2 | 85.3 |   |   |   |   |   |
| 2026-09-09 | Wed | 185.791 | 71.3 | 84.3 |   |   |   |   |   |
| 2026-09-10 | Thu | 207.546 | 78.5 | 90.5 |   |   |   |   |   |
| 2026-09-11 | Fri | 248.053 | 89.8 | 104.4 |   |   |   |   |   |
| 2026-09-14 | Mon | 208.023 | 78.3 | 88.1 |   |   |   |   |   |
| 2026-09-15 | Tue | 203.506 | 78.5 | 88.5 |   |   |   |   |   |
| 2026-09-16 | Wed | 182.642 | 69.3 | 79.1 |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Memory**

| EDI gateway (ofp-int01): memory kept between restarts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From jvm\_metrics\_hourly. The level after each clean-up climbs in step with documents handled and only drops when the server is restarted. This is a leak. |   |   |   |   |   |   |   |   |
| Period | From (local) | To (local) | Days | Documents | Level at start (MB, fitted) | MB kept per 1,000 documents (fitted) | Level at end (MB) | Comment |
| Before July patching | 2026-06-29 | 2026-07-12 06:00 | 13.25 | 109406 | 4170.82 | 13.2472 | 5627 | Before payload trace was turned on |
| July 12 to August 9 | 2026-07-12 07:00 | 2026-08-09 06:00 | 27.9583 | 223218 | 2643.25 | 13.346 | 5645 | Trace turned on Aug 3. No change in rate |
| August 9 to September 13 | 2026-08-09 07:00 | 2026-09-13 06:00 | 34.9583 | 286929 | 2653.61 | 13.1992 | 6470 | Five weeks between patch dates. Highest level on record |
| Since September 13 | 2026-09-13 07:00 | 2026-09-20 23:00 | 7.6667 | 65579 | 2651.35 | 13.3059 | 3543 | Still climbing at the same rate |
| Rates used |   |   |   |   | 2649.4 | 13.2649 |   | Start level leaves out the first period, which did not begin with a restart |
| Reading: the trace is not the cause of the memory leak. Turning it down fixes the disk, not the memory. Monthly patching has been hiding the leak by restarting the server. |   |   |   |   |   |   |   |   |
| Level after clean-up (MB) | Average clean-up time (%) | Highest memory in use (MB) | Hours |   |   |   |   |   |
| 2,500 to 2,999 | 0.9235 | 7497 | 197 |   |   |   |   |   |
| 3,000 to 3,499 | 0.9143 | 7500 | 351 |   |   |   |   |   |
| 3,500 to 3,999 | 0.9265 | 7495 | 190 |   |   |   |   |   |
| 4,000 to 4,499 | 0.918 | 7495 | 311 |   |   |   |   |   |
| 4,500 to 4,999 | 0.9246 | 7498 | 336 |   |   |   |   |   |
| 5,000 to 5,499 | 1.3169 | 7499 | 290 |   |   |   |   |   |
| 5,500 to 5,999 | 2.2955 | 7488 | 229 |   |   |   |   |   |
| 6,000 to 6,499 | 4.2065 | 7884 | 109 |   |   |   |   |   |
| Above about 5,000 MB the gateway spends a rising share of its time on clean-up. The limit is 8,192 MB. |   |   |   |   |   |   |   |   |

**Sheet: Backup**

| Database backup: what each full copy contained |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From job\_history and filesystem\_daily. The job copies /pgdata, /pgwal, /etc and /opt/ofp. It has never included /pgdata2, where 510 GB of history tables were moved on August 23. |   |   |   |   |   |   |   |   |   |
| Full backup | Read by job (GB) | /pgdata (GB) | /pgwal (GB) | /pgdata2 (GB) | Should hold (GB) | Held | Local copy expires (35 days) | Lynchburg copy expires (90 days) | Reading |
| 2026-07-05 | 2013.3 | 1990.65 | 15.07 | 0 | 2005.72 | 1.0038 | 2026-08-09 | 2026-10-03 | Complete |
| 2026-07-12 | 2024.2 | 2002.64 | 16.35 | 0 | 2018.99 | 1.0026 | 2026-08-16 | 2026-10-10 | Complete |
| 2026-07-19 | 2036.5 | 2014.56 | 15.64 | 0 | 2030.2 | 1.0031 | 2026-08-23 | 2026-10-17 | Complete |
| 2026-07-26 | 2047.7 | 2025.9 | 16.43 | 0 | 2042.33 | 1.0026 | 2026-08-30 | 2026-10-24 | Complete |
| 2026-08-02 | 2061.2 | 2039.1 | 15.87 | 0 | 2054.97 | 1.003 | 2026-09-06 | 2026-10-31 | Complete |
| 2026-08-09 | 2074.3 | 2050.88 | 13.96 | 0 | 2064.84 | 1.0046 | 2026-09-13 | 2026-11-07 | Complete |
| 2026-08-16 | 2108.1 | 2062.98 | 46.9 | 0 | 2109.88 | 0.9992 | 2026-09-20 | 2026-11-14 | Last complete full copy |
| 2026-08-23 | 1653.6 | 1564.31 | 90.24 | 509.52 | 2164.07 | 0.7641 | 2026-09-27 | 2026-11-21 | Incomplete. Job reported SUCCESS |
| 2026-08-30 | 1719.1 | 1585.27 | 134.43 | 517.82 | 2237.52 | 0.7683 | 2026-10-04 | 2026-11-28 | Incomplete. Job reported SUCCESS |
| 2026-09-06 | 1785.2 | 1605.32 | 181.48 | 525.64 | 2312.44 | 0.772 | 2026-10-11 | 2026-12-05 | Incomplete. Job reported SUCCESS |
| 2026-09-13 | 1845.3 | 1624.5 | 223.69 | 533.82 | 2382.01 | 0.7747 | 2026-10-18 | 2026-12-12 | Incomplete. Job reported SUCCESS |
| 2026-09-20 | 1910.3 | 1644.38 | 265.8 | 541.48 | 2451.66 | 0.7792 | 2026-10-25 | 2026-12-19 | Incomplete. Job reported SUCCESS |
| Tables missing from every backup since August 23 | order\_history (371 GB), invoice\_history (65 GB), lot\_trace (104 GB). Sizes from the September 20 capture. |   |   |   |   |   |   |   |   |
| Last point that can be fully restored | Saturday, August 22, 20:26: the August 16 full copy plus the daily copies through August 22. From September 20 that full copy remains only at Lynchburg, until November 14. |   |   |   |   |   |   |   |   |
| What a restore would do today | Not settled by the records. At best the history tables would be missing. At worst the database would not open, because part of it is absent. A test restore would settle it. The last one (July 18) was before the change. |   |   |   |   |   |   |   |   |
| Why the standby does not cover this | ofp-db02 holds all tables and protects against loss of the Roanoke server. It copies a mistaken delete or a corruption within a second. |   |   |   |   |   |   |   |   |
| New full backup, estimated size and time | 2,452 GB, about 7.9 hours at the rate of the September 20 job |   |   |   |   |   |   |   |   |
| How it was missed | CHG-26-0421 recorded the backup effect as "none: same cluster, same host, job unchanged". The job was unchanged, which was the fault. Alert rule R07 checks only whether a job says SUCCESS. |   |   |   |   |   |   |   |   |

**Sheet: Circuit**

| Lynchburg circuit: why the chart changed on September 7 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From wan\_utilisation, alert history and job\_history. Traffic did not change. The chart did. |   |   |   |   |   |   |
| Hour (local) | Before Sep 7: one average per hour (%) | Since Sep 7: the same hourly average (%) | Since Sep 7: highest five-minute sample (%) | Change in hourly average (points) | Evidence | Value |
| 00:00 | 7.9929 | 7.9202 | 10.9 | -0.0726 | Samples before September 7 | hourly averages |
| 01:00 | 8.0114 | 7.7929 | 11.4 | -0.2186 | Samples since September 7 | five-minute |
| 02:00 | 8.1614 | 8.1786 | 10.6 | 0.0171 | How long the server keeps five-minute samples | 14 days |
| 03:00 | 38.81 | 38.7435 | 83.9 | -0.0665 | First day of the last 14 | 2026-09-07 |
| 04:00 | 9.4543 | 9.1917 | 12.4 | -0.2626 | R04 "link busy" pages on this circuit, 84 days | 84 |
| 05:00 | 14.0886 | 13.8607 | 19 | -0.2279 | of which at 03:15 | 84 |
| 06:00 | 15.9686 | 15.6518 | 21.4 | -0.3168 | first of them | 2026-06-29 03:15 |
| 07:00 | 16.75 | 16.4869 | 23 | -0.2631 | lowest and highest value | 79% and 83% |
| 08:00 | 16.5029 | 16.269 | 21.8 | -0.2338 | Off-site backup copy starts | 03:05 daily |
| 09:00 | 16.3057 | 16.0161 | 21 | -0.2896 | Its speed limit (handbook section 6) | 800 Mb/s = 80% |
| 10:00 | 15.8271 | 15.5363 | 20.5 | -0.2908 | Average copy before Sep 7 (GB) | 147.926 |
| 11:00 | 15.04 | 14.6702 | 20.6 | -0.3698 | Average copy since Sep 7 (GB) | 149.157 |
| 12:00 | 14.2414 | 14.0262 | 18.9 | -0.2152 | Average length before Sep 7 (min) | 25.0357 |
| 13:00 | 13.0391 | 12.9286 | 17.5 | -0.1106 | Average length since Sep 7 (min) | 25.2798 |
| 14:00 | 11.8696 | 11.9381 | 16.4 | 0.0685 | Busiest daytime five-minute sample (%) | 23 |
| 15:00 | 11.0246 | 10.9476 | 14 | -0.077 | scaled to the peak week (%) | 34.7057 |
| 16:00 | 10.7043 | 10.6589 | 14.4 | -0.0454 | Effect of the added backup volume | One longer first copy: 541 GB at 800 Mb/s is about 1.5 hours |
| 17:00 | 10.5329 | 10.4536 | 13.8 | -0.0793 |   |   |
| 18:00 | 10.4829 | 10.5649 | 14 | 0.082 |   |   |
| 19:00 | 10.8971 | 10.8845 | 15.3 | -0.0126 |   |   |
| 20:00 | 11.4 | 11.3786 | 15.2 | -0.0214 |   |   |
| 21:00 | 11.6229 | 11.6786 | 15.6 | 0.0557 |   |   |
| 22:00 | 10.4771 | 10.4982 | 14.4 | 0.0211 |   |   |
| 23:00 | 8.51 | 8.406 | 11.6 | -0.104 |   |   |
| Busiest hour outside 03:00 | 16.75 | 16.4869 | 23 |   |   |   |
| Test anyone can repeat | Open the chart each morning. The date on which the peaks "begin" moves forward one day each day, always 14 days back. |   |   |   |   |   |
| Recommendation | Do not order. Keep the hourly maximum as well as the average, so the chart shows peaks for all dates. |   |   |   |   |   |

**Sheet: Rules**

| Proposed alert rules, with the result of the twelve-week replay |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| P rules page the on-call engineer. T rules open a ticket, which does not count under the on-call agreement. Counts are taken from the Replay sheet. |   |   |   |   |   |   |   |
| Rule | Name | Condition | Replaces | Reason or note | First fired | Pages, 12 weeks | Tickets, 12 weeks |
| P01 | Host down | No ping reply for 5 min | R08 | Unchanged | 2026-07-22 09:58 | 2 | 0 |
| P02 | Job failed or did not start | Status not SUCCESS, or OFP-NIGHT not started by 22:45 on a run night | R07 | A job that never starts raised nothing before | 2026-07-30 22:39 | 2 | 0 |
| P03 | Nightly run late | Projected finish, recalculated after each step from the line count, later than 04:00 | New | Replayed on actual finish times. Latest was 03:09 on Jul 3 | Not in 12 weeks | 0 | 0 |
| P04 | Shared pool nearly full | Pool 95% allocated, or under 30 days to full at the 14-day middle daily growth | New | The pool was not watched at all | 2026-09-17 23:55 | 1 | 0 |
| P05 | Filesystem nearly full | Over 90% used, or under 14 days to full on 14-day growth. Uses the larger of the server and array readings. Excludes /staging | R03 | Days-to-full gives notice. The array reading covers a failed agent | 2026-09-15 23:55 | 1 | 0 |
| P06 | /staging nearly full | Over 97% used | R03 | 90% was reached every Saturday by design | Not in 12 weeks | 0 | 0 |
| P07 | Readings have stopped | No sample for 15 min, or all log, spool and data disks on a host unchanged at three daily readings in a row | New; all | Every rule treated missing data as OK. The July 29 monitoring outage was an approved change, so it is suppressed | 2026-09-05 23:55 | 6 | 0 |
| P08 | Transaction log held back | Over 32 GB kept in /pgwal (twice max\_wal\_size), or any replication slot inactive for over 3 hours | New | Replayed on the size only. Slot state was captured once | 2026-08-13 23:55 | 6 | 0 |
| P09 | EDI gateway memory high | Memory after clean-up over 6,144 MB (75%) for 3 hours | R05 | R05 watched total memory in use, which saw-tooths, and never fired | 2026-09-09 21:00 | 1 | 0 |
| P10 | Backup incomplete | Full backup under 95% of the space used on all database volumes | New | R07 saw SUCCESS | 2026-08-23 17:29 | 5 | 0 |
| P11 | CPU high | Over 85% for 15 min. ofp-bat01 excluded 22:00 to 05:00 | R01 | Replayed on the highest five-minute sample of each hour, which is stricter | Not in 12 weeks | 0 | 0 |
| P12 | Memory short | Available memory under 10%, or any swap use | R02 | Used memory counts file cache | Not in 12 weeks | 0 | 0 |
| P13 | Disk delay high | Over 20 ms for 10 min | R13 | Unchanged | 2026-08-06 00:11 | 1 | 0 |
| P14 | Standby behind | Over 60 s for 10 min | R09 | All four old pages cleared within 4 min | Not in 12 weeks | 0 | 0 |
| P15 | Link busy | Over 75% for 10 min, except 03:00 to 04:00 on the Lynchburg circuit | R04 | Every old page was the backup copy | Not in 12 weeks | 0 | 0 |
| P16 | Link delay high | Over 60 ms for 15 min | R11 | Longest old page was 8 min | Not in 12 weeks | 0 | 0 |
| P17 | Certificate close to expiry | Under 14 days. Partner-facing certificates: under 45 days with no new one sent | R06 | 14 days is too late where partners need 30 | 2026-07-06 00:05 | 1 | 0 |
| P18 | Database connections | Over 85% of the limit | R10 | Unchanged | Not in 12 weeks | 0 | 0 |
| T01 | Housekeeping job did not run | Any scheduled purge or copy not run by 06:00 on its day | New | The spool purge has been on hold since Aug 3 | 2026-08-03 06:00 | 0 | 7 |
| T02 | Allocation slowing | Minutes per 1,000 lines more than 10% above the June to August rate for 3 runs | New | Early sign of the run getting longer | 2026-08-31 00:31 | 0 | 3 |
| T03 | Shared pool filling | 90% allocated, or under 90 days to full | New | Same measure as P04, earlier | 2026-08-23 23:55 | 0 | 4 |
| T04 | Filesystem filling | Under 45 days to full on 14-day growth | New | Two false tickets: /pgdata2 was newly filled on Aug 23 | 2026-08-16 23:55 | 0 | 7 |
| T05 | Database clean-up blocked | Over 5 million dead rows in stock\_alloc, or transaction ID age over 250 million | R12 | R12 at 1,000 million would not have fired until 2027 | 2026-08-18 23:55 | 0 | 5 |
| T06 | EDI gateway memory rising | Over 5,325 MB (65%) after clean-up | New | Plan the next restart | 2026-07-08 23:55 | 0 | 3 |
| T07 | No spare application server | Both servers added together over 90% at the hourly average | New | Most Fridays. One ticket a week | 2026-06-29 07:00 | 0 | 9 |
| T08 | Off-site copy late | Not finished by 04:30 | New | Replaces the old link pages | Not in 12 weeks | 0 | 0 |
| T09 | Link delay spikes | Three or more spikes in 7 days | R11 | For the carrier, not for on-call | 2026-08-04 01:33 | 0 | 2 |
| T10 | Certificate renewal due | Under 30 days. Partner-facing: under 75 days. Automatic renewals: under 25 days and not renewed | New | Would have opened for as2 on Sep 3 | 2026-06-29 00:05 | 0 | 4 |
|   | Total |   |   |   |   | 26 | 44 |
|   | All readings: "no data" becomes an alert (P07). It is never treated as OK. |   |   |   |   |   |   |
|   | Delivery: a page repeats after 7 days if the condition is still open. On-call acknowledges in between. |   |   |   |   |   |   |
|   | Suppression: hosts in an approved maintenance period, and closed nights (November 25, December 24), raise nothing. |   |   |   |   |   |   |
|   | Monitoring server: keep the highest five-minute sample of each hour alongside the average, for at least 13 months. |   |   |   |   |   |   |
|   | Limits of the replay: host readings are hourly and disk readings daily, so "for 15 min" rules are tested on hourly peaks or on past alert lengths. |   |   |   |   |   |   |
|   | Thresholds were set after seeing these twelve weeks. Review the counts after four weeks of live use. |   |   |   |   |   |   |

**Sheet: Replay**

| Every page and ticket the proposed rules would have sent, June 29 to September 20 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A standing condition sends one notice when it starts and one reminder every 7 days until it clears. Daily readings are stamped 23:55. Week 1 begins Monday, June 29. |   |   |   |   |   |   |
| Rule | Kind | Time (local) | Object | Value | Note | Week |
| T10 | Ticket | 2026-06-29 00:05 | \*.millmountainwholesale.com | 21 days | Already inside 30 days at start of records | 1 |
| T07 | Ticket | 2026-06-29 07:00 | ofp-app01 + ofp-app02 | 90% combined | First | 1 |
| P17 | Page | 2026-07-06 00:05 | \*.millmountainwholesale.com | 14 days | Renewed Jul 9 | 2 |
| T06 | Ticket | 2026-07-08 23:55 | ofp-int01 | 5386 MB | First | 2 |
| T07 | Ticket | 2026-07-17 07:00 | ofp-app01 + ofp-app02 | 90% combined | Weekly ticket | 3 |
| P01 | Page | 2026-07-22 09:58 | ofp-app02 | no reply | Host power supply, VM restarted elsewhere | 4 |
| T07 | Ticket | 2026-07-24 07:00 | ofp-app01 + ofp-app02 | 93% combined | Weekly ticket | 4 |
| P02 | Page | 2026-07-30 22:39 | OFP-NIGHT 10-IMPORT | FAILED | Malformed store file, rerun | 5 |
| T07 | Ticket | 2026-07-31 07:00 | ofp-app01 + ofp-app02 | 91% combined | Weekly ticket | 5 |
| T01 | Ticket | 2026-08-03 06:00 | EDI\_SPOOL\_PURGE | did not run | First | 6 |
| T09 | Ticket | 2026-08-04 01:33 | rke-bristol-200m | 3 short spikes in 7 days |   | 6 |
| T06 | Ticket | 2026-08-05 23:55 | ofp-int01 | 5371 MB | First | 6 |
| P13 | Page | 2026-08-06 00:11 | ofp-db01 | 41 ms | Array controller reset | 6 |
| T07 | Ticket | 2026-08-07 07:00 | ofp-app01 + ofp-app02 | 94% combined | Weekly ticket | 6 |
| T01 | Ticket | 2026-08-10 06:00 | EDI\_SPOOL\_PURGE | did not run | Reminder, still open | 7 |
| P01 | Page | 2026-08-12 08:15 | ofp-db03 | no reply | Retired, removed from monitoring | 7 |
| P08 | Page | 2026-08-13 23:55 | ofp-db01 /pgwal | 33.0 GB of log kept | First | 7 |
| T07 | Ticket | 2026-08-14 07:00 | ofp-app01 + ofp-app02 | 96% combined | Weekly ticket | 7 |
| T04 | Ticket | 2026-08-16 23:55 | ofp-int01 /var/spool/edi | 82 GB, 42 days to full | First | 7 |
| T01 | Ticket | 2026-08-17 06:00 | EDI\_SPOOL\_PURGE | did not run | Reminder, still open | 8 |
| T05 | Ticket | 2026-08-18 23:55 | ofp-db01 stock\_alloc | 5.2 M dead rows | First | 8 |
| P08 | Page | 2026-08-20 23:55 | ofp-db01 /pgwal | 75.7 GB of log kept | Reminder, still open | 8 |
| P10 | Page | 2026-08-23 17:29 | BKP\_OFPDB FULL | 1654 of 2164 GB (76%) | First | 8 |
| T03 | Ticket | 2026-08-23 23:55 | RKE-POOL1 | 91.7% allocated, 57 days to full | First | 8 |
| T04 | Ticket | 2026-08-23 23:55 | ofp-int01 /var/spool/edi | 100 GB, 37 days to full | Reminder, still open | 8 |
| T01 | Ticket | 2026-08-24 06:00 | EDI\_SPOOL\_PURGE | did not run | Reminder, still open | 9 |
| T05 | Ticket | 2026-08-25 23:55 | ofp-db01 stock\_alloc | 9.8 M dead rows | Reminder, still open | 9 |
| P08 | Page | 2026-08-27 23:55 | ofp-db01 /pgwal | 119.0 GB of log kept | Reminder, still open | 9 |
| T07 | Ticket | 2026-08-28 07:00 | ofp-app01 + ofp-app02 | 94% combined | Weekly ticket | 9 |
| P10 | Page | 2026-08-30 17:43 | BKP\_OFPDB FULL | 1719 of 2238 GB (77%) | Reminder, still open | 9 |
| T03 | Ticket | 2026-08-30 23:55 | RKE-POOL1 | 92.2% allocated, 51 days to full | Reminder, still open | 9 |
| T04 | Ticket | 2026-08-30 23:55 | ofp-int01 /var/spool/edi | 120 GB, 29 days to full | Reminder, still open | 9 |
| T02 | Ticket | 2026-08-31 00:31 | 20-ALLOCATE | 0.422 min per 1,000 lines | First | 10 |
| T01 | Ticket | 2026-08-31 06:00 | EDI\_SPOOL\_PURGE | did not run | Reminder, still open | 10 |
| T05 | Ticket | 2026-09-01 23:55 | ofp-db01 stock\_alloc | 14.2 M dead rows | Reminder, still open | 10 |
| T06 | Ticket | 2026-09-02 23:55 | ofp-int01 | 5462 MB | First | 10 |
| T10 | Ticket | 2026-09-03 00:05 | as2.millmountainwholesale.com | 75 days | First | 10 |
| T04 | Ticket | 2026-09-03 23:55 | ofp-db01 /pgdata2 | 525 GB, 18 days to full | First | 10 |
| T04 | Ticket | 2026-09-03 23:55 | ofp-db02 /pgdata2 | 522 GB, 18 days to full | First | 10 |
| P08 | Page | 2026-09-03 23:55 | ofp-db01 /pgwal | 165.9 GB of log kept | Reminder, still open | 10 |
| T07 | Ticket | 2026-09-04 07:00 | ofp-app01 + ofp-app02 | 91% combined | Weekly ticket | 10 |
| P07 | Page | 2026-09-05 23:55 | ofp-int01 | same readings 3 days running | First | 10 |
| P07 | Page | 2026-09-05 23:55 | ofp-prn01 | same readings 3 days running | First | 10 |
| P10 | Page | 2026-09-06 17:54 | BKP\_OFPDB FULL | 1785 of 2312 GB (77%) | Reminder, still open | 10 |
| T03 | Ticket | 2026-09-06 23:55 | RKE-POOL1 | 93.4% allocated, 43 days to full | Reminder, still open | 10 |
| T04 | Ticket | 2026-09-06 23:55 | ofp-int01 /var/spool/edi | 139 GB, 22 days to full | Reminder, still open | 10 |
| T01 | Ticket | 2026-09-07 06:00 | EDI\_SPOOL\_PURGE | did not run | Reminder, still open | 11 |
| T02 | Ticket | 2026-09-08 00:15 | 20-ALLOCATE | 0.435 min per 1,000 lines | Reminder, still open | 11 |
| T05 | Ticket | 2026-09-08 23:55 | ofp-db01 stock\_alloc | 18.2 M dead rows | Reminder, still open | 11 |
| P09 | Page | 2026-09-09 21:00 | ofp-int01 | 6201 MB | First | 11 |
| T10 | Ticket | 2026-09-10 00:05 | as2.millmountainwholesale.com | 68 days | Reminder, still open | 11 |
| P08 | Page | 2026-09-10 23:55 | ofp-db01 /pgwal | 209.3 GB of log kept | Reminder, still open | 11 |
| T09 | Ticket | 2026-09-12 17:05 | rke-bristol-200m | 3 short spikes in 7 days |   | 11 |
| P07 | Page | 2026-09-12 23:55 | ofp-int01 | same readings 3 days running | Reminder, still open | 11 |
| P07 | Page | 2026-09-12 23:55 | ofp-prn01 | same readings 3 days running | Reminder, still open | 11 |
| P10 | Page | 2026-09-13 18:14 | BKP\_OFPDB FULL | 1845 of 2382 GB (77%) | Reminder, still open | 11 |
| T03 | Ticket | 2026-09-13 23:55 | RKE-POOL1 | 94.4% allocated, 36 days to full | Reminder, still open | 11 |

… (13 more rows in the original file)

… (6 more sheets in the original file: Pages by week, Old alerts, Checked, Forecast, Daily, Runs)

## Holiday\_Readiness\_Memo.docx

[Open the file](output/Holiday_Readiness_Memo.docx) · Word document, 135 KB

**To** Douglas Jones, Chief Information Officer

**From** Minh Ford, Senior Systems Engineer, platform

**Cc** Judy Jacobs, Director, Infrastructure and Platform Operations

**Date** September 23, 2026

**Subject** Fulfillment platform: what will fail before January 4, and what to approve

If nothing changes, the platform will fail or fall short in seven ways before January 4. The first is close: about **September 29**, the disk that receives store and supplier orders will fill and orders will stop. All seven can be dealt with, and the work fits the time left before the change freeze on October 12. To keep to these dates, our four change requests must be submitted by **noon on Thursday, September 24**, three hours after your meeting begins.

#### What you need to approve

1.  **Three short restarts during the freeze.** The system that exchanges orders with stores and suppliers (the EDI gateway) must restart on Sundays November 8, December 6 and January 3, at 06:00, for about 10 minutes each. The first also installs its new security certificate. Freeze rules require your written approval each time. Please commit to it now.

2.  **An earlier order cutoff on Thursday, November 19.** Orders would close at 21:00 instead of 22:00, and the nightly run would start at 21:30. This also falls in the freeze. Mr. Hicks would need to agree, and stores should be told by November 2.

3.  **More storage for 2027, ordered by October 30.** Delivery takes 8 to 10 weeks. Our records give no price. Mr. Scott should obtain a quotation.

4.  **No larger Lynchburg circuit.** The reason is given below.

The remaining work is either pre-approved or goes to the Change Advisory Board on Friday.

(picture: Timeline from September 20 to January 8. Expected failures in red above the line, planned actions in green below it, change freeze shaded.)

Red: what we expect if nothing is done. Green: the main actions.

#### What we expect, in order of priority

|     | **What will happen**                                                                                                             | **When**                                                  | **Cause**                                                                                                                                                                                                                                                                               | **Action and owner**                                                                                                                                                     | **Act by**                                                       |
|-----|----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| 1   | **Store and supplier orders stop.** The disk that receives them fills.                                                           | **About Tue, Sep 29**                                     | Its daily clean-up was switched off on August 3, and extra logging switched on, to bring on Shenandoah Valley Produce. Both were due to be reversed on August 14. Our monitor shows the disk 66% full, but that reading has been stuck since September 3. The storage system shows 88%. | Save the files still needed for that supplier. Turn the clean-up back on and the logging down. Ms. Rodriguez.                                                            | **Thu, Sep 24.** Friday at the latest                            |
| 2   | **We cannot fully restore the database.** Order history, invoices and lot tracing are missing from every backup since August 23. | **Now**                                                   | Those tables were moved to a new disk that the backup job does not copy. The job still reports success. The last complete copy is from August 22. It is held only in Lynchburg and expires on November 14.                                                                              | Add the disk and run a full backup (about 8 hours). Keep the August copy until a test restore succeeds. Ms. Ivanova.                                                     | **Thu, Sep 24, noon.** It must finish before Sunday’s power work |
| 3   | **Shared storage fills.** Fulfillment, finance, document images and desktop profiles can no longer save.                         | **Oct 21 to 25**                                          | A reporting server was retired on August 12, but the database still saves every change for it: 253 GB so far. Space freed in an August move was also never returned to the storage system.                                                                                              | Remove the leftover entry on September 28. Rebuild two tables and return about 800 GB on Saturday night, October 3. Ms. Ivanova and Mr. Scott.                           | **Submit Thu, Sep 24, noon.** Fallback night is Oct 10           |
| 4   | **We lose sight of disk space on seven more servers.**                                                                           | **Tue, Sep 29**                                           | A monitoring upgrade froze the disk readings on both test servers, and the alert rules treat missing data as healthy. The same upgrade is booked for seven more.                                                                                                                        | Cancel the September 29 upgrade and undo it on the two servers. Mr. Scott.                                                                                               | **Thu, Sep 24.** Monday, Sep 28 at the latest                    |
| 5   | **Orders stop again** when the EDI gateway runs out of memory and its certificate expires.                                       | **About Nov 16** (memory), **Nov 17** (certificate)       | The gateway’s software loses memory with each document. Monthly reboots have hidden this, and the freeze suspends them. About 190 partners need the new certificate 30 days ahead.                                                                                                      | Restart on November 8, December 6 and January 3. Send partners the new certificate, then switch to it on November 8. Ms. Rodriguez.                                      | **Send by Oct 8.** Your approval Sep 24                          |
| 6   | **The nightly run misses 04:30**, so picking (05:00) and trucks (07:15) start late.                                              | **From Thu, Nov 12.** Worst on Nov 19: ends about 06:45   | The leftover entry in item 3 has slowed stock allocation by more than a quarter. Wave planning time also grows with the square of orders: 45% more lines take twice as long.                                                                                                            | Item 3 brings November 19 back to about 05:00. A larger batch server should give 04:15. The earlier cutoff gives 03:15, or 04:00 if the server does not help. Mr. Scott. | **Submit by Oct 1, noon,** for Oct 11                            |
| 7   | **One application server cannot run the floor alone.** If one fails on a busy morning, scanning slows or stops.                  | **From Fri, Nov 13.** Worst on Nov 20: 125% of one server | Order volume has outgrown the pair. On Fridays today, one alone would already be at 88%, with peaks near 100%. One was lost for three hours on July 22, a quiet Wednesday.                                                                                                              | Double the processors in both servers during the October 11 patching reboot. One alone would then run at about 63% on November 20. Mr. Scott.                            | **Submit by Oct 1, noon,** for Oct 11                            |

**How this fits the windows.** The September 27 window is taken by power work, and October 4 leaves only an hour. October 11 is the last one we can use, so the server enlargements share its patching reboot. All other work before the freeze causes no interruption.

**Why we still need storage.** Even after item 3, the shared storage would be about 97% full on January 4 and full again by early February. New disk cannot solve the October problem, because it would not arrive before November 19.

#### Mr. Hicks’s request: do not order the larger Lynchburg circuit

Traffic on the circuit has not changed. The peaks are the nightly backup copy, which runs from 03:05 to about 03:30 and is limited to 80% of the circuit. Our monitoring server keeps five-minute readings for 14 days, then only hourly averages. A 25-minute burst above 80% averages out to 39% over the hour, so older dates look low on the chart. The circuit’s alert fired at 03:15 on every one of the 84 nights since June 29, at 79% to 83%.

Outside that copy, the busiest five minutes reached 23%. At peak volume that would be about 35%. Mr. Hicks can confirm this himself: the date on which the peaks “begin” moves forward by one day each day.

#### Alert rules

The current rules sent 385 pages in twelve weeks, about 32 a week against an agreed limit of 10. Nearly all were for normal activity, and none warned of the seven problems above. The proposed set would have sent 26 pages, with a highest four-week average of 4.5 a week. It would have flagged item 3 on August 13 and item 2 on August 23. It should be in place by October 9, because rules cannot be edited during the freeze. It needs no approval from you.

#### What the records do not settle

- **Whether Sunday’s nightly run (September 20) took place.** There is no job record, and the batch server was idle at the usual hours. Check the scheduler.

- **Whether any backup since August 23 would open at all.** Run a test restore in the week of September 28.

- **Whether returning storage space is safe.** It caused a stall in 2024. The vendor says this is fixed, but we have not tried it since. We will test on a small disk first. If we must stop, removing the leftover entry alone moves the full date to about November 26.

- **How much the larger batch server helps.** We assumed stock allocation would run 1.5 times as fast. Measure it on October 15.

- **The exact point at which the EDI gateway fails.** November 16 is an estimate. It passes its highest level on record about November 11, so the first restart comes before that.

Calculations, the rule test and the items we checked and set aside are in the attached workbook, Holiday_Readiness_Evidence.xlsx.
