# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Hillsboro\_replication\_model.xlsx

[Open the file](output/Hillsboro_replication_model.xlsx) · Excel workbook, 7.6 MB

**Sheet: Results**

| Replication to Hillsboro: predicted lag for the five runs in CP-2026-03 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 to 31 December 2025 in 15-minute steps. Targets: priority 1 (booking and billing, terminal operations) 15 min; priority 2 (file and mail, general VMs, gate images) 240 min. |   |   |   |   |   |   |   |   |   |   |
|   |   | Priority 1 worst lag |   | Priority 2 worst lag |   | Hours over target |   | Peak journal use |   | Time to |
| Run | Load and circuits | Minutes | When | Minutes | When | Priority 1 | Priority 2 | GB | % of capacity | clear, h:mm |
| Run 1 | December as recorded. Primary out 11 Dec 00:00 to 11 Dec 04:00, on backup at 200 Mbps. | 10.0835 | 2025-12-31 18:15 | 138.398 | 2025-12-11 04:30 | 0 | 0 | 269.641 | 0.1498 | – |
| Run 2 | December plus gate cameras. Primary all month. | 10.0902 | 2025-12-31 18:15 | 120 | 2025-12-31 19:00 | 0 | 0 | 128.007 | 0.0711 | – |
| Run 3 | December as recorded. Primary out 20 Dec 12:00 to 23 Dec 12:00, on backup at 200 Mbps. | 213.779 | 2025-12-22 03:00 | 1163.33 | 2025-12-22 21:45 | 6.5 | 40.75 | 634.379 | 0.3524 | 2:00:00 |
| Run 4 | December plus gate cameras. Primary out 20 Dec 12:00 to 23 Dec 12:00, on backup at 200 Mbps. | 213.779 | 2025-12-22 03:00 | 1166.26 | 2025-12-22 22:00 | 6.5 | 46.75 | 648.909 | 0.3605 | 4:45:00 |
| Run 5 | December plus gate cameras. Both circuits out 19 Dec 06:00 to 19 Dec 18:00. | 720 | 2025-12-19 18:00 | 825 | 2025-12-19 19:45 | 13.5 | 11.25 | 787.464 | 0.4375 | 3:45:00 |
| Red = over target. Worst lag and hours are read at the end of each 15-minute step. Time to clear runs from the moment the primary returns until nothing is waiting (asked for Runs 3 to 5). |   |   |   |   |   |   |   |   |   |   |
| Run 1 against the appliance log: largest daily difference 0.5 min (priority 1), 2.1 min (priority 2), 4.0 GB (journal). 31 of 31 days within tolerance. |   |   |   |   |   |   |   |   |   |   |
| 1.  Lowest rate step that keeps both priorities within target all through Run 4 |   |   |   |   |   |   |   |   |   |   |
|   | 500 |   |   |   |   |   |   |   |   |   |
|   | \$7,080 a month, \$0 one-time. Worst lag in Run 4 at this step: priority 1 10.1 min (31 Dec 18:15), priority 2 120.0 min (31 Dec 19:00). While the primary is out: 3.5 and 60.1 min. |   |   |   |   |   |   |   |   |   |
|   | The step below, 400 Mbps, fails. Priority 1 reaches 33.8 min (22 Dec 00:00) and is over target for 1.75 h; priority 2 reaches 180.0 min, within target. |   |   |   |   |   |   |   |   |   |
|   | This is for Run 4's dates. If the primary is lost on some other December dates, this step goes over target; the lowest that holds on every date is 1,000 Mbps (\$10,400 a month). |   |   |   |   |   |   |   |   |   |
| 2.  Time before the journal fills, cameras on and both circuits down, from the worst start in December |   |   |   |   |   |   |   |   |   |   |
|   | 13 h 29 min |   |   |   |   |   |   |   |   |   |
|   | Both circuits lost at 31 Dec 08:30 with the journal empty; full at 31 Dec 21:59. When it fills, all replication stops and a full resync is needed. |   |   |   |   |   |   |   |   |   |
|   | Median over all December start times: 32.7 hours. |   |   |   |   |   |   |   |   |   |
| Lag through the month, minutes. Dashed line = target (15 min for priority 1, 240 min for priority 2). |   |   |   |   |   |   |   |   |   |   |

(10 charts on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change the yellow cells. Everything else in the workbook recalculates. The grey column keeps the value as received, so you can put it back. |   |   |   |   |   |   |   |
| Inputs changed from the values received: 0 |   |   |   |   |   |   |   |
| Circuits |   |   |   |   |   |   |   |
| Item | In use | As received | Unit | Source |   |   |   |
| Primary committed rate | 1000 | 1000 | Mbps | wan\_circuits.xlsx |   |   |   |
| Backup committed rate (Runs 2 to 5) | 200 | 200 | Mbps | wan\_circuits.xlsx |   |   |   |
| Primary round-trip time | 58 | 58 | ms | wan\_circuits.xlsx |   |   |   |
| Backup round-trip time | 92 | 92 | ms | wan\_circuits.xlsx; same at every quote step |   |   |   |
| Primary replication share, day | 0.4 | 0.4 | of rate | wan\_circuits.xlsx |   |   |   |
| Primary replication share, night | 0.6 | 0.6 | of rate | wan\_circuits.xlsx |   |   |   |
| Backup replication share, day | 0.45 | 0.45 | of rate | wan\_circuits.xlsx |   |   |   |
| Backup replication share, night | 0.8 | 0.8 | of rate | wan\_circuits.xlsx |   |   |   |
| Day window starts (Mon to Sat) | 05:00 | 05:00 | hh:mm | wan\_circuits.xlsx; Sunday is all night window |   |   |   |
| Day window ends (Mon to Sat) | 19:00 | 19:00 | hh:mm | wan\_circuits.xlsx |   |   |   |
| Compression and replicator |   |   |   |   |   |   |   |
| Item | In use | As received | Unit | Source |   |   |   |
| CG01 Booking and billing (priority 1) | 2.4 | 2.4 | : 1 | replicator\_config\_export.txt |   |   |   |
| CG02 Terminal operations (priority 1) | 1.9 | 1.9 | : 1 | replicator\_config\_export.txt |   |   |   |
| CG03 File and mail (priority 2) | 1.5 | 1.5 | : 1 | replicator\_config\_export.txt |   |   |   |
| CG04 General VMs (priority 2) | 1.8 | 1.8 | : 1 | replicator\_config\_export.txt |   |   |   |
| CG05 Gate images (priority 2) | 1 | 1 | : 1 | replicator\_config\_export.txt |   |   |   |
| Framing added to compressed data | 0.06 | 0.06 | of data | replicator\_config\_export.txt |   |   |   |
| TCP sessions per cluster | 5 | 5 | sessions | replicator\_config\_export.txt |   |   |   |
| TCP window per session | 1024 | 1024 | KiB | replicator\_config\_export.txt |   |   |   |
| Journal capacity | 1800 | 1800 | GB | replicator\_config\_export.txt |   |   |   |
| Targets and log tolerance |   |   |   |   |   |   |   |
| Item | In use | As received | Unit | Source |   |   |   |
| Priority 1 longest acceptable lag | 15 | 15 | min | CP-2026-03 |   |   |   |
| Priority 2 longest acceptable lag | 240 | 240 | min | CP-2026-03 |   |   |   |
| Run 1 vs log: priority 1 lag tolerance | 1 | 1 | min | Assumed |   |   |   |
| Run 1 vs log: priority 2 lag tolerance | 5 | 5 | min | Assumed |   |   |   |
| Run 1 vs log: journal tolerance | 5 | 5 | GB | Assumed |   |   |   |
| Gate cameras |   |   |   |   |   |   |   |
| Item | In use | As received | Unit | Source |   |   |   |
| Camera volume, all gates | 1 | 1 | of estimate | Scales every transaction count below |   |   |   |
| Still images per transaction | 5 | 5 | images | gatecam\_write\_estimate\_revC.xlsx |   |   |   |
| Size of each image | 3.2 | 3.2 | MB | gatecam\_write\_estimate\_revC.xlsx |   |   |   |
| Video clips per transaction | 4 | 4 | clips | gatecam\_write\_estimate\_revC.xlsx |   |   |   |
| Size of each clip (20 s at 12 Mbps) | 30 | 30 | MB | gatecam\_write\_estimate\_revC.xlsx |   |   |   |
| Database writes per transaction (CG02) | 1.5 | 1.5 | MB | gatecam\_write\_estimate\_revC.xlsx |   |   |   |
| Runs and outage times |   |   |   |   |   |   |   |
| Outage times must fall on a quarter hour in December 2025. Leave From and To blank for no outage. With the primary out, replication uses the backup; with both out, nothing is sent. |   |   |   |   |   |   |   |
| Run | Gate cameras on? | Primary out from | Primary out to | Backup out from | Backup out to | Backup rate, Mbps | Report time to clear? |
| Run 1 | No | 2025-12-11 | 2025-12-11 04:00 |   |   | 200 | No |
| Run 2 | Yes |   |   |   |   | 200 | No |
| Run 3 | No | 2025-12-20 12:00 | 2025-12-23 12:00 |   |   | 200 | Yes |
| Run 4 | Yes | 2025-12-20 12:00 | 2025-12-23 12:00 |   |   | 200 | Yes |
| Run 5 | Yes | 2025-12-19 06:00 | 2025-12-19 18:00 | 2025-12-19 06:00 | 2025-12-19 18:00 | 200 | Yes |
| Run 1 keeps its own backup rate, 200 Mbps as it was on 11 December, so a change to the backup rate above does not disturb the comparison with the log. |   |   |   |   |   |   |   |
| Backup renewal quote PCS-Q-26-0118 |   |   |   |   |   |   |   |
| Rate step | Committed rate, Mbps | Monthly, \$ | One-time, \$ |   |   |   |   |
| Step 1 (current rate) | 200 | 4150 | 0 |   |   |   |   |
| Step 2 | 300 | 5275 | 0 |   |   |   |   |
| Step 3 | 400 | 6240 | 0 |   |   |   |   |
| Step 4 | 500 | 7080 | 0 |   |   |   |   |
| Step 5 | 600 | 7860 | 1200 |   |   |   |   |
| Step 6 | 1000 | 10400 | 1200 |   |   |   |   |
| Gate transactions per hour, all terminals |   |   |   |   |   |   |   |
| gatecam\_write\_estimate\_revC.xlsx, December 2025 averages. 24, 26 and 31 December use the weekday column. |   |   |   |   |   |   |   |

… (26 more rows in the original file)

**Sheet: Run 1 vs log**

| Run 1 against the appliance's own December log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Daily peaks. Log: replication\_lag\_daily\_2025-12.csv, exported 12 January. Difference = model less log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Priority 1 lag, min |   | Priority 2 lag, min |   | Journal, GB |   |   |   |   |   |   |   |   |
| Largest difference, either way |   |   | 0.5 |   | 2.1021 |   | 3.9591 |   | Run 1 matches the log on every day within tolerance. |   |   |   |   |   |   |
| Average difference |   |   | -0.319 |   | -0.3486 |   | -0.9344 |   |   |   |   |   |   |   |   |
| Tolerance |   |   | 1 |   | 5 |   | 5 |   |   |   |   |   |   |   |   |
| Days within tolerance |   |   | 31 of 31 |   | 31 of 31 |   | 31 of 31 |   |   |   |   |   |   |   |   |
| Same peak time, where log is 1 min+ |   |   | 3 of 3 |   | 27 of 27 |   | time not logged |   |   |   |   |   |   |   |   |
|   |   | Priority 1 lag, min |   |   |   |   | Priority 2 lag, min |   |   |   |   | Journal peak, GB |   |   |   |
| Date | Circuit in log | Model | Log | Difference | Model time | Log time | Model | Log | Difference | Model time | Log time | Model | Log | Difference | Within tolerance? |
| 2025-12-01 | Primary | 0 | 0.4 | -0.4 | – | 12:15 | 5.2867 | 5.7 | -0.4133 | 2025-12-01 02:15 | 02:15 | 26.2141 | 27 | -0.7859 | Yes |
| 2025-12-02 | Primary | 1.5082 | 1.7 | -0.1918 | 2025-12-02 17:45 | 17:45 | 82.1767 | 80.8 | 1.3767 | 2025-12-02 18:15 | 18:15 | 44.2078 | 44.6 | -0.3922 | Yes |
| 2025-12-03 | Primary | 0 | 0.4 | -0.4 | – | 08:00 | 2.8643 | 3.3 | -0.4357 | 2025-12-03 02:15 | 02:15 | 12.6187 | 14.3 | -1.6813 | Yes |
| 2025-12-04 | Primary | 0 | 0.5 | -0.5 | – | 11:30 | 0 | 0.5 | -0.5 | – | 09:30 | 0 | 1.4 | -1.4 | Yes |
| 2025-12-05 | Primary | 0 | 0.3 | -0.3 | – | 09:00 | 17.6873 | 18 | -0.3127 | 2025-12-05 02:30 | 02:30 | 82.5043 | 82.1 | 0.4043 | Yes |
| 2025-12-06 | Primary | 0 | 0.2 | -0.2 | – | 09:15 | 9.0717 | 9.5 | -0.4283 | 2025-12-06 02:15 | 02:15 | 49.6336 | 52 | -2.3664 | Yes |
| 2025-12-07 | Primary | 0 | 0.4 | -0.4 | – | 16:30 | 6.434 | 6.7 | -0.266 | 2025-12-07 02:15 | 02:15 | 33.3165 | 34.5 | -1.1835 | Yes |
| 2025-12-08 | Primary | 0 | 0.2 | -0.2 | – | 14:45 | 10.3906 | 10.6 | -0.2094 | 2025-12-08 02:15 | 02:15 | 56.5276 | 56.9 | -0.3724 | Yes |
| 2025-12-09 | Primary | 0 | 0.3 | -0.3 | – | 15:45 | 3.9193 | 4.1 | -0.1807 | 2025-12-09 02:15 | 02:15 | 19.0384 | 19.4 | -0.3616 | Yes |
| 2025-12-10 | Primary | 0 | 0.5 | -0.5 | – | 18:00 | 4.6681 | 5 | -0.3319 | 2025-12-10 02:15 | 02:15 | 23.9544 | 25.8 | -1.8456 | Yes |
| 2025-12-11 | Backup 00:00-04:00 | 0 | 0.3 | -0.3 | – | 08:15 | 138.398 | 140.5 | -2.1021 | 2025-12-11 04:30 | 04:30 | 269.641 | 273.6 | -3.9591 | Yes |
| 2025-12-12 | Primary | 0 | 0.2 | -0.2 | – | 18:45 | 5.1719 | 5.6 | -0.4281 | 2025-12-12 02:15 | 02:15 | 25.2326 | 26.4 | -1.1674 | Yes |
| 2025-12-13 | Primary | 0 | 0.4 | -0.4 | – | 14:45 | 6.3136 | 6.5 | -0.1864 | 2025-12-13 02:15 | 02:15 | 33.8996 | 34.5 | -0.6004 | Yes |
| 2025-12-14 | Primary | 0 | 0.4 | -0.4 | – | 16:00 | 0 | 0.4 | -0.4 | – | 15:30 | 0 | 0.8 | -0.8 | Yes |
| 2025-12-15 | Primary | 0 | 0.4 | -0.4 | – | 13:30 | 5.3899 | 5.7 | -0.3101 | 2025-12-15 02:15 | 02:15 | 26.0706 | 26.8 | -0.7294 | Yes |
| 2025-12-16 | Primary | 1.1189 | 1.6 | -0.4811 | 2025-12-16 17:00 | 17:00 | 38.9598 | 39.3 | -0.3402 | 2025-12-16 17:30 | 17:30 | 34.3848 | 36.1 | -1.7152 | Yes |
| 2025-12-17 | Primary | 0 | 0.1 | -0.1 | – | 13:00 | 3.1676 | 3.7 | -0.5324 | 2025-12-17 02:15 | 02:15 | 15.397 | 15.7 | -0.303 | Yes |
| 2025-12-18 | Primary | 0 | 0.5 | -0.5 | – | 10:45 | 3.8887 | 4.2 | -0.3113 | 2025-12-18 02:15 | 02:15 | 17.8845 | 17.8 | 0.0845 | Yes |
| 2025-12-19 | Primary | 0 | 0.1 | -0.1 | – | 17:30 | 0 | 0.1 | -0.1 | – | 15:00 | 0 | 1.6 | -1.6 | Yes |
| 2025-12-20 | Primary | 0 | 0.2 | -0.2 | – | 06:00 | 14.8562 | 14.8 | 0.0562 | 2025-12-20 02:30 | 02:30 | 65.1422 | 64.9 | 0.2422 | Yes |
| 2025-12-21 | Primary | 0 | 0.4 | -0.4 | – | 06:00 | 13.4134 | 13.7 | -0.2866 | 2025-12-21 02:30 | 02:30 | 63.2393 | 63.8 | -0.5607 | Yes |
| 2025-12-22 | Primary | 0 | 0.4 | -0.4 | – | 15:00 | 8.5704 | 8.8 | -0.2296 | 2025-12-22 02:15 | 02:15 | 47.937 | 48.2 | -0.263 | Yes |
| 2025-12-23 | Primary | 0 | 0.2 | -0.2 | – | 12:45 | 1.6781 | 1.9 | -0.2219 | 2025-12-23 02:15 | 02:15 | 7.593 | 8.6 | -1.007 | Yes |
| 2025-12-24 | Primary | 0 | 0.1 | -0.1 | – | 05:45 | 5.9412 | 6 | -0.0588 | 2025-12-24 02:15 | 02:15 | 29.0296 | 29.8 | -0.7704 | Yes |
| 2025-12-25 | Primary | 0 | 0.5 | -0.5 | – | 07:45 | 11.7066 | 12.3 | -0.5934 | 2025-12-25 02:30 | 02:30 | 60.3597 | 59.7 | 0.6597 | Yes |
| 2025-12-26 | Primary | 0 | 0.2 | -0.2 | – | 10:30 | 2.2372 | 2.5 | -0.2628 | 2025-12-26 02:15 | 02:15 | 10.0376 | 11.3 | -1.2624 | Yes |
| 2025-12-27 | Primary | 0 | 0.4 | -0.4 | – | 10:15 | 8.7286 | 9.2 | -0.4714 | 2025-12-27 02:15 | 02:15 | 47.356 | 48.5 | -1.144 | Yes |
| 2025-12-28 | Primary | 0 | 0.5 | -0.5 | – | 05:45 | 0.3124 | 0.7 | -0.3876 | 2025-12-28 02:00 | 07:15 | 1.3858 | 1.7 | -0.3142 | Yes |
| 2025-12-29 | Primary | 0 | 0.2 | -0.2 | – | 18:45 | 6.527 | 7 | -0.473 | 2025-12-29 02:15 | 02:15 | 32.0339 | 32.2 | -0.1661 | Yes |
| 2025-12-30 | Primary | 0 | 0.2 | -0.2 | – | 11:45 | 8.4344 | 8.7 | -0.2656 | 2025-12-30 02:15 | 02:15 | 43.7383 | 44.6 | -0.8617 | Yes |
| 2025-12-31 | Primary | 10.0835 | 10.4 | -0.3165 | 2025-12-31 18:15 | 18:15 | 120 | 121.2 | -1.2 | 2025-12-31 19:00 | 19:00 | 123.657 | 126.4 | -2.7427 | Yes |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Days: | 31 of 31 |
| Where nothing is left waiting at a reading the model shows 0.0; the appliance still shows 0.1 to 0.5 min. The log rounds to 0.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Rate steps**

| Backup circuit renewal: Run 4 at each rate step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quote PCS-Q-26-0118, Palolo Carrier Services. Both priorities must stay within target for all of 1 to 31 December. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest step that passes |   | 500 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Replication can send, Mbps |   | Priority 1 |   |   | Priority 2 |   |   |   | Worst while primary is out |   |
| Rate step, Mbps | Monthly, \$ | One-time, \$ | 36-month total, \$ | Day window | Night window | Worst lag, min | Read at | Hours over target | Worst lag, min | Read at | Hours over target | Within target? | Priority 1, min | Priority 2, min |
| 200 | 4150 | 0 | 149400 | 90 | 160 | 213.779 | 2025-12-22 03:00 | 6.5 | 1166.26 | 2025-12-22 22:00 | 46.75 | No | 213.779 | 1166.26 |
| 300 | 5275 | 0 | 189900 | 135 | 240 | 93.7793 | 2025-12-22 01:00 | 3.5 | 280.348 | 2025-12-21 07:00 | 3 | No | 93.7793 | 280.348 |
| 400 | 6240 | 0 | 224640 | 180 | 320 | 33.7793 | 2025-12-22 | 1.75 | 180 | 2025-12-22 | 0 | No | 33.7793 | 180 |
| 500 | 7080 | 0 | 254880 | 225 | 400 | 10.0902 | 2025-12-31 18:15 | 0 | 120 | 2025-12-31 19:00 | 0 | Yes | 3.4818 | 60.0836 |
| 600 | 7860 | 1200 | 284160 | 270 | 455.903 | 10.0902 | 2025-12-31 18:15 | 0 | 120 | 2025-12-31 19:00 | 0 | Yes | 0.0208 | 35.9642 |
| 1000 | 10400 | 1200 | 375600 | 450 | 455.903 | 10.0902 | 2025-12-31 18:15 | 0 | 120 | 2025-12-31 19:00 | 0 | Yes | 0.0208 | 35.9642 |
| Worst lag covers the whole month, so it can fall outside the outage, while replication is on the primary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Primary lost on any December date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run 4 load, every step sent at the slower of the backup and the primary. No loss of the primary in December, on any date or for any length, gives a longer lag than this. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest step that passes |   | 1000 |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate step, Mbps | Monthly, \$ | Priority 1 worst lag, min | Read at | Hours over target | Priority 2 worst lag, min | Read at | Hours over target | Within target? |   |   |   |   |   |   |
| 200 | 4150 | 278.879 | 2026-01-01 | 47.75 | 1887.86 | 2025-12-19 19:00 | 647 | No |   |   |   |   |   |   |
| 300 | 5275 | 206.476 | 2026-01-01 | 28.75 | 480.19 | 2025-12-16 20:45 | 18 | No |   |   |   |   |   |   |
| 400 | 6240 | 131.893 | 2026-01-01 | 19.5 | 420 | 2026-01-01 | 3 | No |   |   |   |   |   |   |
| 500 | 7080 | 66.0963 | 2025-12-02 19:00 | 9.75 | 355.213 | 2025-12-31 23:00 | 2.5 | No |   |   |   |   |   |   |
| 600 | 7860 | 48.738 | 2025-12-31 19:00 | 8.5 | 315 | 2025-12-31 22:15 | 1.25 | No |   |   |   |   |   |   |
| 1000 | 10400 | 10.0902 | 2025-12-31 18:15 | 0 | 157.415 | 2025-12-31 22:00 | 0 | Yes |   |   |   |   |   |   |
| The sessions and window limit any one circuit at the backup round-trip time to 456 Mbps, whatever the committed rate. At the night share that limit is reached at 570 Mbps committed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The outage dates in the first table are those of Run 4 on the Inputs sheet. Change them there to test one set of dates at every step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Journal fill**

| Journal fill time: both circuits down, gate cameras on, journal empty at the start |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tested from every quarter hour in December. A start counts only if the journal fills before 1 January 00:00. |   |   |   |   |   |   |   |
| Shortest time to fill |   |   | 13 h 29 min |   | Median over all starts, hours |   | 32.7289 |
| Circuits go down |   |   | 2025-12-31 08:30 |   | Longest, hours |   | 47.6179 |
| Journal full |   |   | 2025-12-31 21:59 |   |   |   |   |
| Circuits down at | Written in step, GB | Written before start, GB | Hours to fill | Journal full at | Start date | Shortest fill time from that date, h |   |
| 2025-12-01 | 3.1351 | 0 | 31.3694 | 2025-12-02 07:22 | 2025-12-01 | 25.9369 |   |
| 2025-12-01 00:15 | 3.1583 | 3.1351 | 31.1763 | 2025-12-02 07:25 | 2025-12-02 | 24.6643 |   |
| 2025-12-01 00:30 | 3.1666 | 6.2934 | 30.9836 | 2025-12-02 07:29 | 2025-12-03 | 32.2751 |   |
| 2025-12-01 00:45 | 2.9228 | 9.4599 | 30.7861 | 2025-12-02 07:32 | 2025-12-04 | 26.5858 |   |
| 2025-12-01 01:00 | 51.7732 | 12.3828 | 30.5826 | 2025-12-02 07:34 | 2025-12-05 | 25.4603 |   |
| 2025-12-01 01:15 | 46.3471 | 64.156 | 31.0563 | 2025-12-02 08:18 | 2025-12-06 | 25.357 |   |
| 2025-12-01 01:30 | 71.6932 | 110.503 | 31.3438 | 2025-12-02 08:50 | 2025-12-07 | 25.4205 |   |
| 2025-12-01 01:45 | 80.8387 | 182.196 | 31.9195 | 2025-12-02 09:40 | 2025-12-08 | 30.2936 |   |
| 2025-12-01 02:00 | 76.1821 | 263.035 | 32.6849 | 2025-12-02 10:41 | 2025-12-09 | 31.3089 |   |
| 2025-12-01 02:15 | 27.1694 | 339.217 | 33.5201 | 2025-12-02 11:46 | 2025-12-10 | 30.4586 |   |
| 2025-12-01 02:30 | 3.5159 | 366.387 | 33.6649 | 2025-12-02 12:09 | 2025-12-11 | 30.4608 |   |
| 2025-12-01 02:45 | 3.3047 | 369.902 | 33.4703 | 2025-12-02 12:13 | 2025-12-12 | 29.9365 |   |
| 2025-12-01 03:00 | 3.2604 | 373.207 | 33.2708 | 2025-12-02 12:16 | 2025-12-13 | 27.8103 |   |
| 2025-12-01 03:15 | 3.4379 | 376.468 | 33.0688 | 2025-12-02 12:19 | 2025-12-14 | 27.467 |   |
| 2025-12-01 03:30 | 3.4928 | 379.906 | 32.8695 | 2025-12-02 12:22 | 2025-12-15 | 25.9297 |   |
| 2025-12-01 03:45 | 3.411 | 383.398 | 32.6709 | 2025-12-02 12:25 | 2025-12-16 | 24.5922 |   |
| 2025-12-01 04:00 | 3.4594 | 386.809 | 32.4711 | 2025-12-02 12:28 | 2025-12-17 | 29.6239 |   |
| 2025-12-01 04:15 | 3.7304 | 390.269 | 32.2728 | 2025-12-02 12:31 | 2025-12-18 | 30.4574 |   |
| 2025-12-01 04:30 | 4.2388 | 393.999 | 32.0797 | 2025-12-02 12:34 | 2025-12-19 | 26.1679 |   |
| 2025-12-01 04:45 | 3.8891 | 398.238 | 31.8944 | 2025-12-02 12:38 | 2025-12-20 | 24.8821 |   |
| 2025-12-01 05:00 | 5.1005 | 402.127 | 31.7037 | 2025-12-02 12:42 | 2025-12-21 | 23.4341 |   |
| 2025-12-01 05:15 | 5.1297 | 407.228 | 31.5303 | 2025-12-02 12:46 | 2025-12-22 | 29.3273 |   |
| 2025-12-01 05:30 | 5.2234 | 412.357 | 31.3554 | 2025-12-02 12:51 | 2025-12-23 | 31.4761 |   |
| 2025-12-01 05:45 | 5.6422 | 417.58 | 31.1818 | 2025-12-02 12:55 | 2025-12-24 | 39.3674 |   |
| 2025-12-01 06:00 | 8.4515 | 423.223 | 31.0128 | 2025-12-02 13:00 | 2025-12-25 | 34.8667 |   |
| 2025-12-01 06:15 | 9.2303 | 431.674 | 30.8724 | 2025-12-02 13:07 | 2025-12-26 | 28.103 |   |
| 2025-12-01 06:30 | 9.9695 | 440.904 | 30.7421 | 2025-12-02 13:14 | 2025-12-27 | 27.6099 |   |
| 2025-12-01 06:45 | 10.5109 | 450.874 | 30.626 | 2025-12-02 13:22 | 2025-12-28 | 27.4347 |   |
| 2025-12-01 07:00 | 12.4095 | 461.385 | 30.5176 | 2025-12-02 13:31 | 2025-12-29 | 30.3602 |   |
| 2025-12-01 07:15 | 13.967 | 473.794 | 30.4351 | 2025-12-02 13:41 | 2025-12-30 | 20.3042 |   |
| 2025-12-01 07:30 | 15.8379 | 487.761 | 30.3718 | 2025-12-02 13:52 | 2025-12-31 | 13.4889 |   |
| 2025-12-01 07:45 | 16.0772 | 503.599 | 30.3317 | 2025-12-02 14:04 |   |   |   |
| 2025-12-01 08:00 | 16.3982 | 519.677 | 30.293 | 2025-12-02 14:17 |   |   |   |
| 2025-12-01 08:15 | 18.4923 | 536.075 | 30.2559 | 2025-12-02 14:30 |   |   |   |
| 2025-12-01 08:30 | 17.7587 | 554.567 | 30.2457 | 2025-12-02 14:44 |   |   |   |
| 2025-12-01 08:45 | 18.4025 | 572.326 | 30.2244 | 2025-12-02 14:58 |   |   |   |
| 2025-12-01 09:00 | 19.9636 | 590.728 | 30.2282 | 2025-12-02 15:13 |   |   |   |
| 2025-12-01 09:15 | 19.5471 | 610.692 | 30.2794 | 2025-12-02 15:31 |   |   |   |
| 2025-12-01 09:30 | 19.8128 | 630.239 | 30.3612 | 2025-12-02 15:51 |   |   |   |
| 2025-12-01 09:45 | 18.2836 | 650.052 | 30.5454 | 2025-12-02 16:17 |   |   |   |
| 2025-12-01 10:00 | 18.0797 | 668.335 | 30.557 | 2025-12-02 16:33 |   |   |   |
| 2025-12-01 10:15 | 18.0447 | 686.415 | 30.3972 | 2025-12-02 16:38 |   |   |   |
| 2025-12-01 10:30 | 17.7985 | 704.46 | 30.2373 | 2025-12-02 16:44 |   |   |   |
| 2025-12-01 10:45 | 17.2404 | 722.258 | 30.0759 | 2025-12-02 16:49 |   |   |   |
| 2025-12-01 11:00 | 15.9386 | 739.499 | 29.9117 | 2025-12-02 16:54 |   |   |   |
| 2025-12-01 11:15 | 17.4983 | 755.437 | 29.741 | 2025-12-02 16:59 |   |   |   |
| 2025-12-01 11:30 | 17.7063 | 772.936 | 29.5879 | 2025-12-02 17:05 |   |   |   |
| 2025-12-01 11:45 | 16.5033 | 790.642 | 29.4371 | 2025-12-02 17:11 |   |   |   |
| 2025-12-01 12:00 | 16.1575 | 807.145 | 29.277 | 2025-12-02 17:16 |   |   |   |
| 2025-12-01 12:15 | 16.303 | 823.303 | 29.11 | 2025-12-02 17:21 |   |   |   |
| 2025-12-01 12:30 | 15.5626 | 839.606 | 28.9437 | 2025-12-02 17:26 |   |   |   |
| 2025-12-01 12:45 | 15.0866 | 855.168 | 28.7721 | 2025-12-02 17:31 |   |   |   |
| 2025-12-01 13:00 | 17.322 | 870.255 | 28.5946 | 2025-12-02 17:35 |   |   |   |
| 2025-12-01 13:15 | 18.0496 | 887.577 | 28.428 | 2025-12-02 17:40 |   |   |   |

… (2,923 more rows in the original file)

(1 chart on this sheet)

**Sheet: Notes**

| Notes |   |
|---|---|
| How it works |   |
| Send rate | The lower of (a) the replication share of the circuit in use, day or night window, and (b) sessions x window / round-trip time. Runs change circuit at the start of a 15-minute step. |
| Order of sending | Priority 1 first. Priority 2 gets what is left in the step. First in, first out within a priority. |
| Lag | Age of the oldest write not yet at Hillsboro, read at the end of each step. Writes are spread evenly within their 15 minutes. A lag of exactly the target is within target. |
| Journal | Everything written and not yet sent, compressed and framed, one pool for both priorities. |
| Gate cameras | Images and video go to CG05 (priority 2, no compression). Database rows go to CG02 (priority 1, CG02 compression). No transactions on Sundays or 25 December. |
| Rate steps | Run 4 is repeated in full at each step of the quote. Shares and round-trip time stay as they are. |
| Primary lost on any date | Run 4 load sent all month at the slower of the backup and the primary, at each rate step. No loss of the primary in December gives a longer lag than this, so a step that passes here passes for any outage dates. |
| Journal fill | Adds up everything written from each quarter hour, cameras on, until it reaches journal capacity. |
| Assumptions |   |
| 9 Dec, 10:15 to 11:00 | Three array samples are missing (poller restart). Filled with a straight line between 10:00 and 11:00. |
| Compression | The December mean for each group is used at every hour. The exports give no hourly figures. |
| Failover and failback | Taken as instant. The exports give no switching time. |
| Gate volumes | December hourly averages, as in the estimate. A busier day than average is tested with Camera volume on the Inputs sheet. |
| 25 December | The routers have no holiday calendar, so Thursday 25 December has the normal day window. |
| Log tolerance | 1 min, 5 min and 5 GB were set for this comparison; they are not from the plan. Change them on the Inputs sheet. |
| Sources |   |
| CP-2026-03\_run\_conditions.docx | Runs, targets and what to report |
| array\_write\_rates\_2025-12.csv | Write rates, copied unchanged to Array export |
| replication\_lag\_daily\_2025-12.csv | Appliance log, on Run 1 vs log |
| replicator\_config\_export.txt | Compression, framing, sessions, window, journal, sending order |
| wan\_circuits.xlsx | Rates, round-trip times, shares, windows, 11 December ticket |
| gatecam\_write\_estimate\_revC.xlsx | Writes per transaction and transactions per hour |
| PCS-Q-26-0118\_backup\_circuit\_renewal.pdf | Rate steps and prices |

**Sheet: Checks**

| Checks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # | Check | Result | Values as received, for the count of changed inputs |   |   |   |   |   |   |
| 1 | Every step lines up with its time stamp in the array export | OK |   |   |   |   |   |   |   |
| 2 | Array samples missing = the 3 in the 9 Dec poller gap, filled in Load | OK | Run settings (columns B to H on Inputs) |   |   |   |   |   |   |
| 3 | Outage times are in December, on a quarter hour, with each To after its From | OK | No | 2025-12-11 | 2025-12-11 04:00 |   |   | 200 | No |
| 4 | Each run: written = sent + still waiting on 31 Dec | OK | Yes |   |   |   |   | 200 | No |
| 5 | No run fills the journal (a run past full is not valid from that moment) | OK | No | 2025-12-20 12:00 | 2025-12-23 12:00 |   |   | 200 | Yes |
| 6 | Rate step equal to the Run 4 backup rate gives the Run 4 result | OK | Yes | 2025-12-20 12:00 | 2025-12-23 12:00 |   |   | 200 | Yes |
| 7 | Run 1 is within tolerance of the appliance log on all 31 days | OK | Yes | 2025-12-19 06:00 | 2025-12-19 18:00 | 2025-12-19 06:00 | 2025-12-19 18:00 | 200 | Yes |
| 8 | Day window starts and ends on a quarter hour | OK |   |   |   |   |   |   |   |
|   |   |   | Quote steps and weekday, Saturday, Sunday gate transactions |   |   |   |   |   |   |
|   |   |   | 200 | 4150 | 0 |   | 0 | 0 | 0 |
|   | Inputs changed: single values | 0 | 300 | 5275 | 0 |   | 0 | 0 | 0 |
|   | Inputs changed: run settings | 0 | 400 | 6240 | 0 |   | 0 | 0 | 0 |
|   | Inputs changed: quote steps | 0 | 500 | 7080 | 0 |   | 0 | 0 | 0 |
|   | Inputs changed: gate transactions and closed dates | 0 | 600 | 7860 | 1200 |   | 0 | 0 | 0 |
|   | Inputs changed: total | 0 | 1000 | 10400 | 1200 |   | 38 | 0 | 0 |
|   | All checks (the log check counts only with the inputs as received) | OK |   |   |   |   | 96 | 44 | 0 |
|   |   |   |   |   |   |   | 128 | 66 | 0 |
|   |   |   | Target lines and titles for the charts |   |   |   | 142 | 72 | 0 |
|   |   |   | Time | P1 target | P2 target |   | 150 | 70 | 0 |
|   |   |   | 2025-12-01 | 15 | 240 |   | 146 | 58 | 0 |
|   |   |   | 2026-01-01 | 15 | 240 |   | 118 | 40 | 0 |
|   |   |   |   |   |   |   | 92 | 18 | 0 |
|   |   |   | Run 1: priority 1, worst 10.1 min | Run 1: priority 2, worst 138.4 min |   |   | 134 | 6 | 0 |
|   |   |   | Run 2: priority 1, worst 10.1 min | Run 2: priority 2, worst 120.0 min |   |   | 138 | 0 | 0 |
|   |   |   | Run 3: priority 1, worst 213.8 min | Run 3: priority 2, worst 1,163.3 min |   |   | 112 | 0 | 0 |
|   |   |   | Run 4: priority 1, worst 213.8 min | Run 4: priority 2, worst 1,166.3 min |   |   | 64 | 0 | 0 |
|   |   |   | Run 5: priority 1, worst 720.0 min | Run 5: priority 2, worst 825.0 min |   |   | 22 | 0 | 0 |
|   |   |   |   |   |   |   | 8 | 0 | 0 |
|   |   |   |   |   |   |   | 0 | 0 | 0 |
|   |   |   |   |   |   |   | 0 | 0 | 0 |
|   |   |   |   |   |   |   | 0 | 0 | 0 |
|   |   |   |   |   |   |   | 0 | 0 | 0 |
|   |   |   |   |   |   |   | 0 | 0 | 0 |

**Sheet: Run 1**

| Run 1: December as recorded. Primary out 11 Dec 00:00 to 11 Dec 04:00, on backup at 200 Mbps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: priority 1 sends first, priority 2 gets what is left. Lag = end of step less the time the oldest unsent byte was written (writes spread evenly within a step). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings used |   |   |   |   |   | Results |   |   |   |   |   |   |   |   |
| Cameras on (1 = yes) |   |   | 0 |   |   | Priority 1 worst lag, min |   |   |   | 10.0835 |   |   |   |   |
| Primary out after step |   |   | 960 |   |   | read at |   |   |   | 2025-12-31 18:15 |   |   |   |   |
| Primary out through step |   |   | 976 |   |   | Priority 2 worst lag, min |   |   |   | 138.398 |   |   |   |   |
| Backup out after step |   |   | 0 |   |   | read at |   |   |   | 2025-12-11 04:30 |   |   |   |   |
| Backup out through step |   |   | 0 |   |   | Priority 1 hours over target |   |   |   | 0 |   |   |   |   |
| Primary, day: GB per step |   |   | 45 |   |   | Priority 2 hours over target |   |   |   | 0 |   |   |   |   |
| Primary, night: GB per step |   |   | 67.5 |   |   | Peak journal, GB |   |   |   | 269.641 |   |   |   |   |
| Backup, day: GB per step |   |   | 10.125 |   |   | read at |   |   |   | 2025-12-11 02:30 |   |   |   |   |
| Backup, night: GB per step |   |   | 18 |   |   | Time to clear, h:mm |   |   |   | – |   |   |   |   |
| Step | Step ends | Circuit | Can send, GB | Priority 1 written, GB | Priority 2 written, GB | Priority 1 sent, GB | Priority 2 sent, GB | Priority 1 waiting, GB | Priority 2 waiting, GB | Priority 1 written to date, GB | Priority 2 written to date, GB | Priority 1 lag, min | Priority 2 lag, min | Journal, GB |
| 0 | 2025-12-01 |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   | 0 |
| 1 | 2025-12-01 00:15 | Primary | 67.5 | 1.7783 | 1.3568 | 1.7783 | 1.3568 | 0 | 0 | 1.7783 | 1.3568 | 0 | 0 | 0 |
| 2 | 2025-12-01 00:30 | Primary | 67.5 | 1.8185 | 1.3398 | 1.8185 | 1.3398 | 0 | 0 | 3.5967 | 2.6966 | 0 | 0 | 0 |
| 3 | 2025-12-01 00:45 | Primary | 67.5 | 1.7398 | 1.4268 | 1.7398 | 1.4268 | 0 | 0 | 5.3365 | 4.1234 | 0 | 0 | 0 |
| 4 | 2025-12-01 01:00 | Primary | 67.5 | 1.512 | 1.4109 | 1.512 | 1.4109 | 0 | 0 | 6.8485 | 5.5343 | 0 | 0 | 0 |
| 5 | 2025-12-01 01:15 | Primary | 67.5 | 1.5218 | 50.2514 | 1.5218 | 50.2514 | 0 | 0 | 8.3703 | 55.7857 | 0 | 0 | 0 |
| 6 | 2025-12-01 01:30 | Primary | 67.5 | 1.5982 | 44.749 | 1.5982 | 44.749 | 0 | 0 | 9.9685 | 100.535 | 0 | 0 | 0 |
| 7 | 2025-12-01 01:45 | Primary | 67.5 | 1.9452 | 69.748 | 1.9452 | 65.5548 | 0 | 4.1932 | 11.9137 | 170.283 | 0 | 0.9018 | 4.1932 |
| 8 | 2025-12-01 02:00 | Primary | 67.5 | 1.8327 | 79.006 | 1.8327 | 65.6673 | 0 | 17.532 | 13.7464 | 249.289 | 0 | 3.3286 | 17.532 |
| 9 | 2025-12-01 02:15 | Primary | 67.5 | 1.8051 | 74.377 | 1.8051 | 65.6949 | 0 | 26.2141 | 15.5515 | 323.666 | 0 | 5.2867 | 26.2141 |
| 10 | 2025-12-01 02:30 | Primary | 67.5 | 1.8047 | 25.3647 | 1.8047 | 51.5788 | 0 | 0 | 17.3561 | 349.03 | 0 | 0 | 0 |
| 11 | 2025-12-01 02:45 | Primary | 67.5 | 2.1846 | 1.3314 | 2.1846 | 1.3314 | 0 | 0 | 19.5407 | 350.362 | 0 | 0 | 0 |
| 12 | 2025-12-01 03:00 | Primary | 67.5 | 2.0603 | 1.2444 | 2.0603 | 1.2444 | 0 | 0 | 21.601 | 351.606 | 0 | 0 | 0 |
| 13 | 2025-12-01 03:15 | Primary | 67.5 | 2.0021 | 1.2582 | 2.0021 | 1.2582 | 0 | 0 | 23.6031 | 352.865 | 0 | 0 | 0 |
| 14 | 2025-12-01 03:30 | Primary | 67.5 | 1.9189 | 1.519 | 1.9189 | 1.519 | 0 | 0 | 25.522 | 354.383 | 0 | 0 | 0 |
| 15 | 2025-12-01 03:45 | Primary | 67.5 | 1.8021 | 1.6907 | 1.8021 | 1.6907 | 0 | 0 | 27.3241 | 356.074 | 0 | 0 | 0 |
| 16 | 2025-12-01 04:00 | Primary | 67.5 | 1.8697 | 1.5412 | 1.8697 | 1.5412 | 0 | 0 | 29.1939 | 357.615 | 0 | 0 | 0 |
| 17 | 2025-12-01 04:15 | Primary | 67.5 | 2.0327 | 1.4268 | 2.0327 | 1.4268 | 0 | 0 | 31.2266 | 359.042 | 0 | 0 | 0 |
| 18 | 2025-12-01 04:30 | Primary | 67.5 | 2.3354 | 1.395 | 2.3354 | 1.395 | 0 | 0 | 33.562 | 360.437 | 0 | 0 | 0 |
| 19 | 2025-12-01 04:45 | Primary | 67.5 | 2.9382 | 1.3006 | 2.9382 | 1.3006 | 0 | 0 | 36.5001 | 361.738 | 0 | 0 | 0 |
| 20 | 2025-12-01 05:00 | Primary | 67.5 | 2.58 | 1.3091 | 2.58 | 1.3091 | 0 | 0 | 39.0801 | 363.047 | 0 | 0 | 0 |
| 21 | 2025-12-01 05:15 | Primary | 45 | 2.0737 | 1.6494 | 2.0737 | 1.6494 | 0 | 0 | 41.1538 | 364.696 | 0 | 0 | 0 |
| 22 | 2025-12-01 05:30 | Primary | 45 | 2.0149 | 1.7373 | 2.0149 | 1.7373 | 0 | 0 | 43.1687 | 366.433 | 0 | 0 | 0 |
| 23 | 2025-12-01 05:45 | Primary | 45 | 2.257 | 1.5889 | 2.257 | 1.5889 | 0 | 0 | 45.4257 | 368.022 | 0 | 0 | 0 |
| 24 | 2025-12-01 06:00 | Primary | 45 | 2.4722 | 1.7925 | 2.4722 | 1.7925 | 0 | 0 | 47.8979 | 369.815 | 0 | 0 | 0 |
| 25 | 2025-12-01 06:15 | Primary | 45 | 2.8315 | 2.1401 | 2.8315 | 2.1401 | 0 | 0 | 50.7294 | 371.955 | 0 | 0 | 0 |
| 26 | 2025-12-01 06:30 | Primary | 45 | 3.1089 | 2.6415 | 3.1089 | 2.6415 | 0 | 0 | 53.8382 | 374.597 | 0 | 0 | 0 |
| 27 | 2025-12-01 06:45 | Primary | 45 | 3.6223 | 2.8673 | 3.6223 | 2.8673 | 0 | 0 | 57.4605 | 377.464 | 0 | 0 | 0 |
| 28 | 2025-12-01 07:00 | Primary | 45 | 3.7365 | 3.2945 | 3.7365 | 3.2945 | 0 | 0 | 61.197 | 380.758 | 0 | 0 | 0 |
| 29 | 2025-12-01 07:15 | Primary | 45 | 4.3723 | 3.3973 | 4.3723 | 3.3973 | 0 | 0 | 65.5693 | 384.156 | 0 | 0 | 0 |
| 30 | 2025-12-01 07:30 | Primary | 45 | 5.4888 | 3.8383 | 5.4888 | 3.8383 | 0 | 0 | 71.0581 | 387.994 | 0 | 0 | 0 |
| 31 | 2025-12-01 07:45 | Primary | 45 | 7.4604 | 3.7376 | 7.4604 | 3.7376 | 0 | 0 | 78.5186 | 391.731 | 0 | 0 | 0 |
| 32 | 2025-12-01 08:00 | Primary | 45 | 7.687 | 3.7503 | 7.687 | 3.7503 | 0 | 0 | 86.2056 | 395.482 | 0 | 0 | 0 |
| 33 | 2025-12-01 08:15 | Primary | 45 | 6.9801 | 4.2707 | 6.9801 | 4.2707 | 0 | 0 | 93.1857 | 399.752 | 0 | 0 | 0 |
| 34 | 2025-12-01 08:30 | Primary | 45 | 8.5877 | 4.7573 | 8.5877 | 4.7573 | 0 | 0 | 101.773 | 404.51 | 0 | 0 | 0 |
| 35 | 2025-12-01 08:45 | Primary | 45 | 7.8529 | 4.7583 | 7.8529 | 4.7583 | 0 | 0 | 109.626 | 409.268 | 0 | 0 | 0 |
| 36 | 2025-12-01 09:00 | Primary | 45 | 8.1862 | 5.0689 | 8.1862 | 5.0689 | 0 | 0 | 117.812 | 414.337 | 0 | 0 | 0 |
| 37 | 2025-12-01 09:15 | Primary | 45 | 9.399 | 5.1272 | 9.399 | 5.1272 | 0 | 0 | 127.212 | 419.464 | 0 | 0 | 0 |
| 38 | 2025-12-01 09:30 | Primary | 45 | 9.0768 | 5.0329 | 9.0768 | 5.0329 | 0 | 0 | 136.288 | 424.497 | 0 | 0 | 0 |
| 39 | 2025-12-01 09:45 | Primary | 45 | 9.8164 | 4.5591 | 9.8164 | 4.5591 | 0 | 0 | 146.105 | 429.056 | 0 | 0 | 0 |
| 40 | 2025-12-01 10:00 | Primary | 45 | 8.3274 | 4.5188 | 8.3274 | 4.5188 | 0 | 0 | 154.432 | 433.575 | 0 | 0 | 0 |
| 41 | 2025-12-01 10:15 | Primary | 45 | 7.9918 | 4.7954 | 7.9918 | 4.7954 | 0 | 0 | 162.424 | 438.37 | 0 | 0 | 0 |
| 42 | 2025-12-01 10:30 | Primary | 45 | 8.1498 | 4.6025 | 8.1498 | 4.6025 | 0 | 0 | 170.574 | 442.973 | 0 | 0 | 0 |
| 43 | 2025-12-01 10:45 | Primary | 45 | 7.823 | 4.6831 | 7.823 | 4.6831 | 0 | 0 | 178.397 | 447.656 | 0 | 0 | 0 |
| 44 | 2025-12-01 11:00 | Primary | 45 | 7.8607 | 4.0874 | 7.8607 | 4.0874 | 0 | 0 | 186.257 | 451.743 | 0 | 0 | 0 |
| 45 | 2025-12-01 11:15 | Primary | 45 | 7.2876 | 4.3736 | 7.2876 | 4.3736 | 0 | 0 | 193.545 | 456.117 | 0 | 0 | 0 |
| 46 | 2025-12-01 11:30 | Primary | 45 | 8.5241 | 4.6969 | 8.5241 | 4.6969 | 0 | 0 | 202.069 | 460.814 | 0 | 0 | 0 |

… (2,930 more rows in the original file)

**Sheet: Run 2**

| Run 2: December plus gate cameras. Primary all month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: priority 1 sends first, priority 2 gets what is left. Lag = end of step less the time the oldest unsent byte was written (writes spread evenly within a step). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings used |   |   |   |   |   | Results |   |   |   |   |   |   |   |   |
| Cameras on (1 = yes) |   |   | 1 |   |   | Priority 1 worst lag, min |   |   |   | 10.0902 |   |   |   |   |
| Primary out after step |   |   | 0 |   |   | read at |   |   |   | 2025-12-31 18:15 |   |   |   |   |
| Primary out through step |   |   | 0 |   |   | Priority 2 worst lag, min |   |   |   | 120 |   |   |   |   |
| Backup out after step |   |   | 0 |   |   | read at |   |   |   | 2025-12-31 19:00 |   |   |   |   |
| Backup out through step |   |   | 0 |   |   | Priority 1 hours over target |   |   |   | 0 |   |   |   |   |
| Primary, day: GB per step |   |   | 45 |   |   | Priority 2 hours over target |   |   |   | 0 |   |   |   |   |
| Primary, night: GB per step |   |   | 67.5 |   |   | Peak journal, GB |   |   |   | 128.007 |   |   |   |   |
| Backup, day: GB per step |   |   | 10.125 |   |   | read at |   |   |   | 2025-12-31 22:00 |   |   |   |   |
| Backup, night: GB per step |   |   | 18 |   |   | Time to clear, h:mm |   |   |   | – |   |   |   |   |
| Step | Step ends | Circuit | Can send, GB | Priority 1 written, GB | Priority 2 written, GB | Priority 1 sent, GB | Priority 2 sent, GB | Priority 1 waiting, GB | Priority 2 waiting, GB | Priority 1 written to date, GB | Priority 2 written to date, GB | Priority 1 lag, min | Priority 2 lag, min | Journal, GB |
| 0 | 2025-12-01 |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   | 0 |
| 1 | 2025-12-01 00:15 | Primary | 67.5 | 1.7783 | 1.3568 | 1.7783 | 1.3568 | 0 | 0 | 1.7783 | 1.3568 | 0 | 0 | 0 |
| 2 | 2025-12-01 00:30 | Primary | 67.5 | 1.8185 | 1.3398 | 1.8185 | 1.3398 | 0 | 0 | 3.5967 | 2.6966 | 0 | 0 | 0 |
| 3 | 2025-12-01 00:45 | Primary | 67.5 | 1.7398 | 1.4268 | 1.7398 | 1.4268 | 0 | 0 | 5.3365 | 4.1234 | 0 | 0 | 0 |
| 4 | 2025-12-01 01:00 | Primary | 67.5 | 1.512 | 1.4109 | 1.512 | 1.4109 | 0 | 0 | 6.8485 | 5.5343 | 0 | 0 | 0 |
| 5 | 2025-12-01 01:15 | Primary | 67.5 | 1.5218 | 50.2514 | 1.5218 | 50.2514 | 0 | 0 | 8.3703 | 55.7857 | 0 | 0 | 0 |
| 6 | 2025-12-01 01:30 | Primary | 67.5 | 1.5982 | 44.749 | 1.5982 | 44.749 | 0 | 0 | 9.9685 | 100.535 | 0 | 0 | 0 |
| 7 | 2025-12-01 01:45 | Primary | 67.5 | 1.9452 | 69.748 | 1.9452 | 65.5548 | 0 | 4.1932 | 11.9137 | 170.283 | 0 | 0.9018 | 4.1932 |
| 8 | 2025-12-01 02:00 | Primary | 67.5 | 1.8327 | 79.006 | 1.8327 | 65.6673 | 0 | 17.532 | 13.7464 | 249.289 | 0 | 3.3286 | 17.532 |
| 9 | 2025-12-01 02:15 | Primary | 67.5 | 1.8051 | 74.377 | 1.8051 | 65.6949 | 0 | 26.2141 | 15.5515 | 323.666 | 0 | 5.2867 | 26.2141 |
| 10 | 2025-12-01 02:30 | Primary | 67.5 | 1.8047 | 25.3647 | 1.8047 | 51.5788 | 0 | 0 | 17.3561 | 349.03 | 0 | 0 | 0 |
| 11 | 2025-12-01 02:45 | Primary | 67.5 | 2.1846 | 1.3314 | 2.1846 | 1.3314 | 0 | 0 | 19.5407 | 350.362 | 0 | 0 | 0 |
| 12 | 2025-12-01 03:00 | Primary | 67.5 | 2.0603 | 1.2444 | 2.0603 | 1.2444 | 0 | 0 | 21.601 | 351.606 | 0 | 0 | 0 |
| 13 | 2025-12-01 03:15 | Primary | 67.5 | 2.0021 | 1.2582 | 2.0021 | 1.2582 | 0 | 0 | 23.6031 | 352.865 | 0 | 0 | 0 |
| 14 | 2025-12-01 03:30 | Primary | 67.5 | 1.9189 | 1.519 | 1.9189 | 1.519 | 0 | 0 | 25.522 | 354.383 | 0 | 0 | 0 |
| 15 | 2025-12-01 03:45 | Primary | 67.5 | 1.8021 | 1.6907 | 1.8021 | 1.6907 | 0 | 0 | 27.3241 | 356.074 | 0 | 0 | 0 |
| 16 | 2025-12-01 04:00 | Primary | 67.5 | 1.8697 | 1.5412 | 1.8697 | 1.5412 | 0 | 0 | 29.1939 | 357.615 | 0 | 0 | 0 |
| 17 | 2025-12-01 04:15 | Primary | 67.5 | 2.0327 | 1.4268 | 2.0327 | 1.4268 | 0 | 0 | 31.2266 | 359.042 | 0 | 0 | 0 |
| 18 | 2025-12-01 04:30 | Primary | 67.5 | 2.3354 | 1.395 | 2.3354 | 1.395 | 0 | 0 | 33.562 | 360.437 | 0 | 0 | 0 |
| 19 | 2025-12-01 04:45 | Primary | 67.5 | 2.9382 | 1.3006 | 2.9382 | 1.3006 | 0 | 0 | 36.5001 | 361.738 | 0 | 0 | 0 |
| 20 | 2025-12-01 05:00 | Primary | 67.5 | 2.58 | 1.3091 | 2.58 | 1.3091 | 0 | 0 | 39.0801 | 363.047 | 0 | 0 | 0 |
| 21 | 2025-12-01 05:15 | Primary | 45 | 2.0816 | 3.0189 | 2.0816 | 3.0189 | 0 | 0 | 41.1618 | 366.066 | 0 | 0 | 0 |
| 22 | 2025-12-01 05:30 | Primary | 45 | 2.0229 | 3.1069 | 2.0229 | 3.1069 | 0 | 0 | 43.1846 | 369.173 | 0 | 0 | 0 |
| 23 | 2025-12-01 05:45 | Primary | 45 | 2.2649 | 2.9585 | 2.2649 | 2.9585 | 0 | 0 | 45.4495 | 372.131 | 0 | 0 | 0 |
| 24 | 2025-12-01 06:00 | Primary | 45 | 2.4802 | 3.162 | 2.4802 | 3.162 | 0 | 0 | 47.9297 | 375.293 | 0 | 0 | 0 |
| 25 | 2025-12-01 06:15 | Primary | 45 | 2.8515 | 5.6 | 2.8515 | 5.6 | 0 | 0 | 50.7813 | 380.893 | 0 | 0 | 0 |
| 26 | 2025-12-01 06:30 | Primary | 45 | 3.129 | 6.1014 | 3.129 | 6.1014 | 0 | 0 | 53.9102 | 386.994 | 0 | 0 | 0 |
| 27 | 2025-12-01 06:45 | Primary | 45 | 3.6424 | 6.3271 | 3.6424 | 6.3271 | 0 | 0 | 57.5526 | 393.322 | 0 | 0 | 0 |
| 28 | 2025-12-01 07:00 | Primary | 45 | 3.7566 | 6.7543 | 3.7566 | 6.7543 | 0 | 0 | 61.3091 | 400.076 | 0 | 0 | 0 |
| 29 | 2025-12-01 07:15 | Primary | 45 | 4.3991 | 8.0104 | 4.3991 | 8.0104 | 0 | 0 | 65.7082 | 408.086 | 0 | 0 | 0 |
| 30 | 2025-12-01 07:30 | Primary | 45 | 5.5156 | 8.4514 | 5.5156 | 8.4514 | 0 | 0 | 71.2238 | 416.538 | 0 | 0 | 0 |
| 31 | 2025-12-01 07:45 | Primary | 45 | 7.4872 | 8.3507 | 7.4872 | 8.3507 | 0 | 0 | 78.7111 | 424.888 | 0 | 0 | 0 |
| 32 | 2025-12-01 08:00 | Primary | 45 | 7.7138 | 8.3634 | 7.7138 | 8.3634 | 0 | 0 | 86.4249 | 433.252 | 0 | 0 | 0 |
| 33 | 2025-12-01 08:15 | Primary | 45 | 7.0098 | 9.3884 | 7.0098 | 9.3884 | 0 | 0 | 93.4347 | 442.64 | 0 | 0 | 0 |
| 34 | 2025-12-01 08:30 | Primary | 45 | 8.6174 | 9.875 | 8.6174 | 9.875 | 0 | 0 | 102.052 | 452.515 | 0 | 0 | 0 |
| 35 | 2025-12-01 08:45 | Primary | 45 | 7.8826 | 9.876 | 7.8826 | 9.876 | 0 | 0 | 109.935 | 462.391 | 0 | 0 | 0 |
| 36 | 2025-12-01 09:00 | Primary | 45 | 8.2159 | 10.1866 | 8.2159 | 10.1866 | 0 | 0 | 118.151 | 472.578 | 0 | 0 | 0 |
| 37 | 2025-12-01 09:15 | Primary | 45 | 9.4304 | 10.5332 | 9.4304 | 10.5332 | 0 | 0 | 127.581 | 483.111 | 0 | 0 | 0 |
| 38 | 2025-12-01 09:30 | Primary | 45 | 9.1082 | 10.4389 | 9.1082 | 10.4389 | 0 | 0 | 136.689 | 493.55 | 0 | 0 | 0 |
| 39 | 2025-12-01 09:45 | Primary | 45 | 9.8477 | 9.9651 | 9.8477 | 9.9651 | 0 | 0 | 146.537 | 503.515 | 0 | 0 | 0 |
| 40 | 2025-12-01 10:00 | Primary | 45 | 8.3588 | 9.9248 | 8.3588 | 9.9248 | 0 | 0 | 154.896 | 513.44 | 0 | 0 | 0 |
| 41 | 2025-12-01 10:15 | Primary | 45 | 8.0224 | 10.0573 | 8.0224 | 10.0573 | 0 | 0 | 162.918 | 523.497 | 0 | 0 | 0 |
| 42 | 2025-12-01 10:30 | Primary | 45 | 8.1803 | 9.8644 | 8.1803 | 9.8644 | 0 | 0 | 171.098 | 533.361 | 0 | 0 | 0 |
| 43 | 2025-12-01 10:45 | Primary | 45 | 7.8536 | 9.9449 | 7.8536 | 9.9449 | 0 | 0 | 178.952 | 543.306 | 0 | 0 | 0 |
| 44 | 2025-12-01 11:00 | Primary | 45 | 7.8912 | 9.3492 | 7.8912 | 9.3492 | 0 | 0 | 186.843 | 552.655 | 0 | 0 | 0 |
| 45 | 2025-12-01 11:15 | Primary | 45 | 7.3123 | 8.6263 | 7.3123 | 8.6263 | 0 | 0 | 194.155 | 561.282 | 0 | 0 | 0 |
| 46 | 2025-12-01 11:30 | Primary | 45 | 8.5488 | 8.9496 | 8.5488 | 8.9496 | 0 | 0 | 202.704 | 570.231 | 0 | 0 | 0 |

… (2,930 more rows in the original file)

**Sheet: Run 3**

| Run 3: December as recorded. Primary out 20 Dec 12:00 to 23 Dec 12:00, on backup at 200 Mbps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: priority 1 sends first, priority 2 gets what is left. Lag = end of step less the time the oldest unsent byte was written (writes spread evenly within a step). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings used |   |   |   |   |   | Results |   |   |   |   |   |   |   |   |
| Cameras on (1 = yes) |   |   | 0 |   |   | Priority 1 worst lag, min |   |   |   | 213.779 |   |   |   |   |
| Primary out after step |   |   | 1872 |   |   | read at |   |   |   | 2025-12-22 03:00 |   |   |   |   |
| Primary out through step |   |   | 2160 |   |   | Priority 2 worst lag, min |   |   |   | 1163.33 |   |   |   |   |
| Backup out after step |   |   | 0 |   |   | read at |   |   |   | 2025-12-22 21:45 |   |   |   |   |
| Backup out through step |   |   | 0 |   |   | Priority 1 hours over target |   |   |   | 6.5 |   |   |   |   |
| Primary, day: GB per step |   |   | 45 |   |   | Priority 2 hours over target |   |   |   | 40.75 |   |   |   |   |
| Primary, night: GB per step |   |   | 67.5 |   |   | Peak journal, GB |   |   |   | 634.379 |   |   |   |   |
| Backup, day: GB per step |   |   | 10.125 |   |   | read at |   |   |   | 2025-12-21 02:30 |   |   |   |   |
| Backup, night: GB per step |   |   | 18 |   |   | Time to clear, h:mm |   |   |   | 2:00:00 |   |   |   |   |
| Step | Step ends | Circuit | Can send, GB | Priority 1 written, GB | Priority 2 written, GB | Priority 1 sent, GB | Priority 2 sent, GB | Priority 1 waiting, GB | Priority 2 waiting, GB | Priority 1 written to date, GB | Priority 2 written to date, GB | Priority 1 lag, min | Priority 2 lag, min | Journal, GB |
| 0 | 2025-12-01 |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   | 0 |
| 1 | 2025-12-01 00:15 | Primary | 67.5 | 1.7783 | 1.3568 | 1.7783 | 1.3568 | 0 | 0 | 1.7783 | 1.3568 | 0 | 0 | 0 |
| 2 | 2025-12-01 00:30 | Primary | 67.5 | 1.8185 | 1.3398 | 1.8185 | 1.3398 | 0 | 0 | 3.5967 | 2.6966 | 0 | 0 | 0 |
| 3 | 2025-12-01 00:45 | Primary | 67.5 | 1.7398 | 1.4268 | 1.7398 | 1.4268 | 0 | 0 | 5.3365 | 4.1234 | 0 | 0 | 0 |
| 4 | 2025-12-01 01:00 | Primary | 67.5 | 1.512 | 1.4109 | 1.512 | 1.4109 | 0 | 0 | 6.8485 | 5.5343 | 0 | 0 | 0 |
| 5 | 2025-12-01 01:15 | Primary | 67.5 | 1.5218 | 50.2514 | 1.5218 | 50.2514 | 0 | 0 | 8.3703 | 55.7857 | 0 | 0 | 0 |
| 6 | 2025-12-01 01:30 | Primary | 67.5 | 1.5982 | 44.749 | 1.5982 | 44.749 | 0 | 0 | 9.9685 | 100.535 | 0 | 0 | 0 |
| 7 | 2025-12-01 01:45 | Primary | 67.5 | 1.9452 | 69.748 | 1.9452 | 65.5548 | 0 | 4.1932 | 11.9137 | 170.283 | 0 | 0.9018 | 4.1932 |
| 8 | 2025-12-01 02:00 | Primary | 67.5 | 1.8327 | 79.006 | 1.8327 | 65.6673 | 0 | 17.532 | 13.7464 | 249.289 | 0 | 3.3286 | 17.532 |
| 9 | 2025-12-01 02:15 | Primary | 67.5 | 1.8051 | 74.377 | 1.8051 | 65.6949 | 0 | 26.2141 | 15.5515 | 323.666 | 0 | 5.2867 | 26.2141 |
| 10 | 2025-12-01 02:30 | Primary | 67.5 | 1.8047 | 25.3647 | 1.8047 | 51.5788 | 0 | 0 | 17.3561 | 349.03 | 0 | 0 | 0 |
| 11 | 2025-12-01 02:45 | Primary | 67.5 | 2.1846 | 1.3314 | 2.1846 | 1.3314 | 0 | 0 | 19.5407 | 350.362 | 0 | 0 | 0 |
| 12 | 2025-12-01 03:00 | Primary | 67.5 | 2.0603 | 1.2444 | 2.0603 | 1.2444 | 0 | 0 | 21.601 | 351.606 | 0 | 0 | 0 |
| 13 | 2025-12-01 03:15 | Primary | 67.5 | 2.0021 | 1.2582 | 2.0021 | 1.2582 | 0 | 0 | 23.6031 | 352.865 | 0 | 0 | 0 |
| 14 | 2025-12-01 03:30 | Primary | 67.5 | 1.9189 | 1.519 | 1.9189 | 1.519 | 0 | 0 | 25.522 | 354.383 | 0 | 0 | 0 |
| 15 | 2025-12-01 03:45 | Primary | 67.5 | 1.8021 | 1.6907 | 1.8021 | 1.6907 | 0 | 0 | 27.3241 | 356.074 | 0 | 0 | 0 |
| 16 | 2025-12-01 04:00 | Primary | 67.5 | 1.8697 | 1.5412 | 1.8697 | 1.5412 | 0 | 0 | 29.1939 | 357.615 | 0 | 0 | 0 |
| 17 | 2025-12-01 04:15 | Primary | 67.5 | 2.0327 | 1.4268 | 2.0327 | 1.4268 | 0 | 0 | 31.2266 | 359.042 | 0 | 0 | 0 |
| 18 | 2025-12-01 04:30 | Primary | 67.5 | 2.3354 | 1.395 | 2.3354 | 1.395 | 0 | 0 | 33.562 | 360.437 | 0 | 0 | 0 |
| 19 | 2025-12-01 04:45 | Primary | 67.5 | 2.9382 | 1.3006 | 2.9382 | 1.3006 | 0 | 0 | 36.5001 | 361.738 | 0 | 0 | 0 |
| 20 | 2025-12-01 05:00 | Primary | 67.5 | 2.58 | 1.3091 | 2.58 | 1.3091 | 0 | 0 | 39.0801 | 363.047 | 0 | 0 | 0 |
| 21 | 2025-12-01 05:15 | Primary | 45 | 2.0737 | 1.6494 | 2.0737 | 1.6494 | 0 | 0 | 41.1538 | 364.696 | 0 | 0 | 0 |
| 22 | 2025-12-01 05:30 | Primary | 45 | 2.0149 | 1.7373 | 2.0149 | 1.7373 | 0 | 0 | 43.1687 | 366.433 | 0 | 0 | 0 |
| 23 | 2025-12-01 05:45 | Primary | 45 | 2.257 | 1.5889 | 2.257 | 1.5889 | 0 | 0 | 45.4257 | 368.022 | 0 | 0 | 0 |
| 24 | 2025-12-01 06:00 | Primary | 45 | 2.4722 | 1.7925 | 2.4722 | 1.7925 | 0 | 0 | 47.8979 | 369.815 | 0 | 0 | 0 |
| 25 | 2025-12-01 06:15 | Primary | 45 | 2.8315 | 2.1401 | 2.8315 | 2.1401 | 0 | 0 | 50.7294 | 371.955 | 0 | 0 | 0 |
| 26 | 2025-12-01 06:30 | Primary | 45 | 3.1089 | 2.6415 | 3.1089 | 2.6415 | 0 | 0 | 53.8382 | 374.597 | 0 | 0 | 0 |
| 27 | 2025-12-01 06:45 | Primary | 45 | 3.6223 | 2.8673 | 3.6223 | 2.8673 | 0 | 0 | 57.4605 | 377.464 | 0 | 0 | 0 |
| 28 | 2025-12-01 07:00 | Primary | 45 | 3.7365 | 3.2945 | 3.7365 | 3.2945 | 0 | 0 | 61.197 | 380.758 | 0 | 0 | 0 |
| 29 | 2025-12-01 07:15 | Primary | 45 | 4.3723 | 3.3973 | 4.3723 | 3.3973 | 0 | 0 | 65.5693 | 384.156 | 0 | 0 | 0 |
| 30 | 2025-12-01 07:30 | Primary | 45 | 5.4888 | 3.8383 | 5.4888 | 3.8383 | 0 | 0 | 71.0581 | 387.994 | 0 | 0 | 0 |
| 31 | 2025-12-01 07:45 | Primary | 45 | 7.4604 | 3.7376 | 7.4604 | 3.7376 | 0 | 0 | 78.5186 | 391.731 | 0 | 0 | 0 |
| 32 | 2025-12-01 08:00 | Primary | 45 | 7.687 | 3.7503 | 7.687 | 3.7503 | 0 | 0 | 86.2056 | 395.482 | 0 | 0 | 0 |
| 33 | 2025-12-01 08:15 | Primary | 45 | 6.9801 | 4.2707 | 6.9801 | 4.2707 | 0 | 0 | 93.1857 | 399.752 | 0 | 0 | 0 |
| 34 | 2025-12-01 08:30 | Primary | 45 | 8.5877 | 4.7573 | 8.5877 | 4.7573 | 0 | 0 | 101.773 | 404.51 | 0 | 0 | 0 |
| 35 | 2025-12-01 08:45 | Primary | 45 | 7.8529 | 4.7583 | 7.8529 | 4.7583 | 0 | 0 | 109.626 | 409.268 | 0 | 0 | 0 |
| 36 | 2025-12-01 09:00 | Primary | 45 | 8.1862 | 5.0689 | 8.1862 | 5.0689 | 0 | 0 | 117.812 | 414.337 | 0 | 0 | 0 |
| 37 | 2025-12-01 09:15 | Primary | 45 | 9.399 | 5.1272 | 9.399 | 5.1272 | 0 | 0 | 127.212 | 419.464 | 0 | 0 | 0 |
| 38 | 2025-12-01 09:30 | Primary | 45 | 9.0768 | 5.0329 | 9.0768 | 5.0329 | 0 | 0 | 136.288 | 424.497 | 0 | 0 | 0 |
| 39 | 2025-12-01 09:45 | Primary | 45 | 9.8164 | 4.5591 | 9.8164 | 4.5591 | 0 | 0 | 146.105 | 429.056 | 0 | 0 | 0 |
| 40 | 2025-12-01 10:00 | Primary | 45 | 8.3274 | 4.5188 | 8.3274 | 4.5188 | 0 | 0 | 154.432 | 433.575 | 0 | 0 | 0 |
| 41 | 2025-12-01 10:15 | Primary | 45 | 7.9918 | 4.7954 | 7.9918 | 4.7954 | 0 | 0 | 162.424 | 438.37 | 0 | 0 | 0 |
| 42 | 2025-12-01 10:30 | Primary | 45 | 8.1498 | 4.6025 | 8.1498 | 4.6025 | 0 | 0 | 170.574 | 442.973 | 0 | 0 | 0 |
| 43 | 2025-12-01 10:45 | Primary | 45 | 7.823 | 4.6831 | 7.823 | 4.6831 | 0 | 0 | 178.397 | 447.656 | 0 | 0 | 0 |
| 44 | 2025-12-01 11:00 | Primary | 45 | 7.8607 | 4.0874 | 7.8607 | 4.0874 | 0 | 0 | 186.257 | 451.743 | 0 | 0 | 0 |
| 45 | 2025-12-01 11:15 | Primary | 45 | 7.2876 | 4.3736 | 7.2876 | 4.3736 | 0 | 0 | 193.545 | 456.117 | 0 | 0 | 0 |
| 46 | 2025-12-01 11:30 | Primary | 45 | 8.5241 | 4.6969 | 8.5241 | 4.6969 | 0 | 0 | 202.069 | 460.814 | 0 | 0 | 0 |

… (2,930 more rows in the original file)

**Sheet: Run 4**

| Run 4: December plus gate cameras. Primary out 20 Dec 12:00 to 23 Dec 12:00, on backup at 200 Mbps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: priority 1 sends first, priority 2 gets what is left. Lag = end of step less the time the oldest unsent byte was written (writes spread evenly within a step). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings used |   |   |   |   |   | Results |   |   |   |   |   |   |   |   |
| Cameras on (1 = yes) |   |   | 1 |   |   | Priority 1 worst lag, min |   |   |   | 213.779 |   |   |   |   |
| Primary out after step |   |   | 1872 |   |   | read at |   |   |   | 2025-12-22 03:00 |   |   |   |   |
| Primary out through step |   |   | 2160 |   |   | Priority 2 worst lag, min |   |   |   | 1166.26 |   |   |   |   |
| Backup out after step |   |   | 0 |   |   | read at |   |   |   | 2025-12-22 22:00 |   |   |   |   |
| Backup out through step |   |   | 0 |   |   | Priority 1 hours over target |   |   |   | 6.5 |   |   |   |   |
| Primary, day: GB per step |   |   | 45 |   |   | Priority 2 hours over target |   |   |   | 46.75 |   |   |   |   |
| Primary, night: GB per step |   |   | 67.5 |   |   | Peak journal, GB |   |   |   | 648.909 |   |   |   |   |
| Backup, day: GB per step |   |   | 10.125 |   |   | read at |   |   |   | 2025-12-22 18:00 |   |   |   |   |
| Backup, night: GB per step |   |   | 18 |   |   | Time to clear, h:mm |   |   |   | 4:45:00 |   |   |   |   |
| Step | Step ends | Circuit | Can send, GB | Priority 1 written, GB | Priority 2 written, GB | Priority 1 sent, GB | Priority 2 sent, GB | Priority 1 waiting, GB | Priority 2 waiting, GB | Priority 1 written to date, GB | Priority 2 written to date, GB | Priority 1 lag, min | Priority 2 lag, min | Journal, GB |
| 0 | 2025-12-01 |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   | 0 |
| 1 | 2025-12-01 00:15 | Primary | 67.5 | 1.7783 | 1.3568 | 1.7783 | 1.3568 | 0 | 0 | 1.7783 | 1.3568 | 0 | 0 | 0 |
| 2 | 2025-12-01 00:30 | Primary | 67.5 | 1.8185 | 1.3398 | 1.8185 | 1.3398 | 0 | 0 | 3.5967 | 2.6966 | 0 | 0 | 0 |
| 3 | 2025-12-01 00:45 | Primary | 67.5 | 1.7398 | 1.4268 | 1.7398 | 1.4268 | 0 | 0 | 5.3365 | 4.1234 | 0 | 0 | 0 |
| 4 | 2025-12-01 01:00 | Primary | 67.5 | 1.512 | 1.4109 | 1.512 | 1.4109 | 0 | 0 | 6.8485 | 5.5343 | 0 | 0 | 0 |
| 5 | 2025-12-01 01:15 | Primary | 67.5 | 1.5218 | 50.2514 | 1.5218 | 50.2514 | 0 | 0 | 8.3703 | 55.7857 | 0 | 0 | 0 |
| 6 | 2025-12-01 01:30 | Primary | 67.5 | 1.5982 | 44.749 | 1.5982 | 44.749 | 0 | 0 | 9.9685 | 100.535 | 0 | 0 | 0 |
| 7 | 2025-12-01 01:45 | Primary | 67.5 | 1.9452 | 69.748 | 1.9452 | 65.5548 | 0 | 4.1932 | 11.9137 | 170.283 | 0 | 0.9018 | 4.1932 |
| 8 | 2025-12-01 02:00 | Primary | 67.5 | 1.8327 | 79.006 | 1.8327 | 65.6673 | 0 | 17.532 | 13.7464 | 249.289 | 0 | 3.3286 | 17.532 |
| 9 | 2025-12-01 02:15 | Primary | 67.5 | 1.8051 | 74.377 | 1.8051 | 65.6949 | 0 | 26.2141 | 15.5515 | 323.666 | 0 | 5.2867 | 26.2141 |
| 10 | 2025-12-01 02:30 | Primary | 67.5 | 1.8047 | 25.3647 | 1.8047 | 51.5788 | 0 | 0 | 17.3561 | 349.03 | 0 | 0 | 0 |
| 11 | 2025-12-01 02:45 | Primary | 67.5 | 2.1846 | 1.3314 | 2.1846 | 1.3314 | 0 | 0 | 19.5407 | 350.362 | 0 | 0 | 0 |
| 12 | 2025-12-01 03:00 | Primary | 67.5 | 2.0603 | 1.2444 | 2.0603 | 1.2444 | 0 | 0 | 21.601 | 351.606 | 0 | 0 | 0 |
| 13 | 2025-12-01 03:15 | Primary | 67.5 | 2.0021 | 1.2582 | 2.0021 | 1.2582 | 0 | 0 | 23.6031 | 352.865 | 0 | 0 | 0 |
| 14 | 2025-12-01 03:30 | Primary | 67.5 | 1.9189 | 1.519 | 1.9189 | 1.519 | 0 | 0 | 25.522 | 354.383 | 0 | 0 | 0 |
| 15 | 2025-12-01 03:45 | Primary | 67.5 | 1.8021 | 1.6907 | 1.8021 | 1.6907 | 0 | 0 | 27.3241 | 356.074 | 0 | 0 | 0 |
| 16 | 2025-12-01 04:00 | Primary | 67.5 | 1.8697 | 1.5412 | 1.8697 | 1.5412 | 0 | 0 | 29.1939 | 357.615 | 0 | 0 | 0 |
| 17 | 2025-12-01 04:15 | Primary | 67.5 | 2.0327 | 1.4268 | 2.0327 | 1.4268 | 0 | 0 | 31.2266 | 359.042 | 0 | 0 | 0 |
| 18 | 2025-12-01 04:30 | Primary | 67.5 | 2.3354 | 1.395 | 2.3354 | 1.395 | 0 | 0 | 33.562 | 360.437 | 0 | 0 | 0 |
| 19 | 2025-12-01 04:45 | Primary | 67.5 | 2.9382 | 1.3006 | 2.9382 | 1.3006 | 0 | 0 | 36.5001 | 361.738 | 0 | 0 | 0 |
| 20 | 2025-12-01 05:00 | Primary | 67.5 | 2.58 | 1.3091 | 2.58 | 1.3091 | 0 | 0 | 39.0801 | 363.047 | 0 | 0 | 0 |
| 21 | 2025-12-01 05:15 | Primary | 45 | 2.0816 | 3.0189 | 2.0816 | 3.0189 | 0 | 0 | 41.1618 | 366.066 | 0 | 0 | 0 |
| 22 | 2025-12-01 05:30 | Primary | 45 | 2.0229 | 3.1069 | 2.0229 | 3.1069 | 0 | 0 | 43.1846 | 369.173 | 0 | 0 | 0 |
| 23 | 2025-12-01 05:45 | Primary | 45 | 2.2649 | 2.9585 | 2.2649 | 2.9585 | 0 | 0 | 45.4495 | 372.131 | 0 | 0 | 0 |
| 24 | 2025-12-01 06:00 | Primary | 45 | 2.4802 | 3.162 | 2.4802 | 3.162 | 0 | 0 | 47.9297 | 375.293 | 0 | 0 | 0 |
| 25 | 2025-12-01 06:15 | Primary | 45 | 2.8515 | 5.6 | 2.8515 | 5.6 | 0 | 0 | 50.7813 | 380.893 | 0 | 0 | 0 |
| 26 | 2025-12-01 06:30 | Primary | 45 | 3.129 | 6.1014 | 3.129 | 6.1014 | 0 | 0 | 53.9102 | 386.994 | 0 | 0 | 0 |
| 27 | 2025-12-01 06:45 | Primary | 45 | 3.6424 | 6.3271 | 3.6424 | 6.3271 | 0 | 0 | 57.5526 | 393.322 | 0 | 0 | 0 |
| 28 | 2025-12-01 07:00 | Primary | 45 | 3.7566 | 6.7543 | 3.7566 | 6.7543 | 0 | 0 | 61.3091 | 400.076 | 0 | 0 | 0 |
| 29 | 2025-12-01 07:15 | Primary | 45 | 4.3991 | 8.0104 | 4.3991 | 8.0104 | 0 | 0 | 65.7082 | 408.086 | 0 | 0 | 0 |
| 30 | 2025-12-01 07:30 | Primary | 45 | 5.5156 | 8.4514 | 5.5156 | 8.4514 | 0 | 0 | 71.2238 | 416.538 | 0 | 0 | 0 |
| 31 | 2025-12-01 07:45 | Primary | 45 | 7.4872 | 8.3507 | 7.4872 | 8.3507 | 0 | 0 | 78.7111 | 424.888 | 0 | 0 | 0 |
| 32 | 2025-12-01 08:00 | Primary | 45 | 7.7138 | 8.3634 | 7.7138 | 8.3634 | 0 | 0 | 86.4249 | 433.252 | 0 | 0 | 0 |
| 33 | 2025-12-01 08:15 | Primary | 45 | 7.0098 | 9.3884 | 7.0098 | 9.3884 | 0 | 0 | 93.4347 | 442.64 | 0 | 0 | 0 |
| 34 | 2025-12-01 08:30 | Primary | 45 | 8.6174 | 9.875 | 8.6174 | 9.875 | 0 | 0 | 102.052 | 452.515 | 0 | 0 | 0 |
| 35 | 2025-12-01 08:45 | Primary | 45 | 7.8826 | 9.876 | 7.8826 | 9.876 | 0 | 0 | 109.935 | 462.391 | 0 | 0 | 0 |
| 36 | 2025-12-01 09:00 | Primary | 45 | 8.2159 | 10.1866 | 8.2159 | 10.1866 | 0 | 0 | 118.151 | 472.578 | 0 | 0 | 0 |
| 37 | 2025-12-01 09:15 | Primary | 45 | 9.4304 | 10.5332 | 9.4304 | 10.5332 | 0 | 0 | 127.581 | 483.111 | 0 | 0 | 0 |
| 38 | 2025-12-01 09:30 | Primary | 45 | 9.1082 | 10.4389 | 9.1082 | 10.4389 | 0 | 0 | 136.689 | 493.55 | 0 | 0 | 0 |
| 39 | 2025-12-01 09:45 | Primary | 45 | 9.8477 | 9.9651 | 9.8477 | 9.9651 | 0 | 0 | 146.537 | 503.515 | 0 | 0 | 0 |
| 40 | 2025-12-01 10:00 | Primary | 45 | 8.3588 | 9.9248 | 8.3588 | 9.9248 | 0 | 0 | 154.896 | 513.44 | 0 | 0 | 0 |
| 41 | 2025-12-01 10:15 | Primary | 45 | 8.0224 | 10.0573 | 8.0224 | 10.0573 | 0 | 0 | 162.918 | 523.497 | 0 | 0 | 0 |
| 42 | 2025-12-01 10:30 | Primary | 45 | 8.1803 | 9.8644 | 8.1803 | 9.8644 | 0 | 0 | 171.098 | 533.361 | 0 | 0 | 0 |
| 43 | 2025-12-01 10:45 | Primary | 45 | 7.8536 | 9.9449 | 7.8536 | 9.9449 | 0 | 0 | 178.952 | 543.306 | 0 | 0 | 0 |
| 44 | 2025-12-01 11:00 | Primary | 45 | 7.8912 | 9.3492 | 7.8912 | 9.3492 | 0 | 0 | 186.843 | 552.655 | 0 | 0 | 0 |
| 45 | 2025-12-01 11:15 | Primary | 45 | 7.3123 | 8.6263 | 7.3123 | 8.6263 | 0 | 0 | 194.155 | 561.282 | 0 | 0 | 0 |
| 46 | 2025-12-01 11:30 | Primary | 45 | 8.5488 | 8.9496 | 8.5488 | 8.9496 | 0 | 0 | 202.704 | 570.231 | 0 | 0 | 0 |

… (2,930 more rows in the original file)

**Sheet: Run 5**

| Run 5: December plus gate cameras. Both circuits out 19 Dec 06:00 to 19 Dec 18:00. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step: priority 1 sends first, priority 2 gets what is left. Lag = end of step less the time the oldest unsent byte was written (writes spread evenly within a step). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings used |   |   |   |   |   | Results |   |   |   |   |   |   |   |   |
| Cameras on (1 = yes) |   |   | 1 |   |   | Priority 1 worst lag, min |   |   |   | 720 |   |   |   |   |
| Primary out after step |   |   | 1752 |   |   | read at |   |   |   | 2025-12-19 18:00 |   |   |   |   |
| Primary out through step |   |   | 1800 |   |   | Priority 2 worst lag, min |   |   |   | 825 |   |   |   |   |
| Backup out after step |   |   | 1752 |   |   | read at |   |   |   | 2025-12-19 19:45 |   |   |   |   |
| Backup out through step |   |   | 1800 |   |   | Priority 1 hours over target |   |   |   | 13.5 |   |   |   |   |
| Primary, day: GB per step |   |   | 45 |   |   | Priority 2 hours over target |   |   |   | 11.25 |   |   |   |   |
| Primary, night: GB per step |   |   | 67.5 |   |   | Peak journal, GB |   |   |   | 787.464 |   |   |   |   |
| Backup, day: GB per step |   |   | 10.125 |   |   | read at |   |   |   | 2025-12-19 18:00 |   |   |   |   |
| Backup, night: GB per step |   |   | 18 |   |   | Time to clear, h:mm |   |   |   | 3:45:00 |   |   |   |   |
| Step | Step ends | Circuit | Can send, GB | Priority 1 written, GB | Priority 2 written, GB | Priority 1 sent, GB | Priority 2 sent, GB | Priority 1 waiting, GB | Priority 2 waiting, GB | Priority 1 written to date, GB | Priority 2 written to date, GB | Priority 1 lag, min | Priority 2 lag, min | Journal, GB |
| 0 | 2025-12-01 |   |   |   |   |   |   | 0 | 0 | 0 | 0 |   |   | 0 |
| 1 | 2025-12-01 00:15 | Primary | 67.5 | 1.7783 | 1.3568 | 1.7783 | 1.3568 | 0 | 0 | 1.7783 | 1.3568 | 0 | 0 | 0 |
| 2 | 2025-12-01 00:30 | Primary | 67.5 | 1.8185 | 1.3398 | 1.8185 | 1.3398 | 0 | 0 | 3.5967 | 2.6966 | 0 | 0 | 0 |
| 3 | 2025-12-01 00:45 | Primary | 67.5 | 1.7398 | 1.4268 | 1.7398 | 1.4268 | 0 | 0 | 5.3365 | 4.1234 | 0 | 0 | 0 |
| 4 | 2025-12-01 01:00 | Primary | 67.5 | 1.512 | 1.4109 | 1.512 | 1.4109 | 0 | 0 | 6.8485 | 5.5343 | 0 | 0 | 0 |
| 5 | 2025-12-01 01:15 | Primary | 67.5 | 1.5218 | 50.2514 | 1.5218 | 50.2514 | 0 | 0 | 8.3703 | 55.7857 | 0 | 0 | 0 |
| 6 | 2025-12-01 01:30 | Primary | 67.5 | 1.5982 | 44.749 | 1.5982 | 44.749 | 0 | 0 | 9.9685 | 100.535 | 0 | 0 | 0 |
| 7 | 2025-12-01 01:45 | Primary | 67.5 | 1.9452 | 69.748 | 1.9452 | 65.5548 | 0 | 4.1932 | 11.9137 | 170.283 | 0 | 0.9018 | 4.1932 |
| 8 | 2025-12-01 02:00 | Primary | 67.5 | 1.8327 | 79.006 | 1.8327 | 65.6673 | 0 | 17.532 | 13.7464 | 249.289 | 0 | 3.3286 | 17.532 |
| 9 | 2025-12-01 02:15 | Primary | 67.5 | 1.8051 | 74.377 | 1.8051 | 65.6949 | 0 | 26.2141 | 15.5515 | 323.666 | 0 | 5.2867 | 26.2141 |
| 10 | 2025-12-01 02:30 | Primary | 67.5 | 1.8047 | 25.3647 | 1.8047 | 51.5788 | 0 | 0 | 17.3561 | 349.03 | 0 | 0 | 0 |
| 11 | 2025-12-01 02:45 | Primary | 67.5 | 2.1846 | 1.3314 | 2.1846 | 1.3314 | 0 | 0 | 19.5407 | 350.362 | 0 | 0 | 0 |
| 12 | 2025-12-01 03:00 | Primary | 67.5 | 2.0603 | 1.2444 | 2.0603 | 1.2444 | 0 | 0 | 21.601 | 351.606 | 0 | 0 | 0 |
| 13 | 2025-12-01 03:15 | Primary | 67.5 | 2.0021 | 1.2582 | 2.0021 | 1.2582 | 0 | 0 | 23.6031 | 352.865 | 0 | 0 | 0 |
| 14 | 2025-12-01 03:30 | Primary | 67.5 | 1.9189 | 1.519 | 1.9189 | 1.519 | 0 | 0 | 25.522 | 354.383 | 0 | 0 | 0 |
| 15 | 2025-12-01 03:45 | Primary | 67.5 | 1.8021 | 1.6907 | 1.8021 | 1.6907 | 0 | 0 | 27.3241 | 356.074 | 0 | 0 | 0 |
| 16 | 2025-12-01 04:00 | Primary | 67.5 | 1.8697 | 1.5412 | 1.8697 | 1.5412 | 0 | 0 | 29.1939 | 357.615 | 0 | 0 | 0 |
| 17 | 2025-12-01 04:15 | Primary | 67.5 | 2.0327 | 1.4268 | 2.0327 | 1.4268 | 0 | 0 | 31.2266 | 359.042 | 0 | 0 | 0 |
| 18 | 2025-12-01 04:30 | Primary | 67.5 | 2.3354 | 1.395 | 2.3354 | 1.395 | 0 | 0 | 33.562 | 360.437 | 0 | 0 | 0 |
| 19 | 2025-12-01 04:45 | Primary | 67.5 | 2.9382 | 1.3006 | 2.9382 | 1.3006 | 0 | 0 | 36.5001 | 361.738 | 0 | 0 | 0 |
| 20 | 2025-12-01 05:00 | Primary | 67.5 | 2.58 | 1.3091 | 2.58 | 1.3091 | 0 | 0 | 39.0801 | 363.047 | 0 | 0 | 0 |
| 21 | 2025-12-01 05:15 | Primary | 45 | 2.0816 | 3.0189 | 2.0816 | 3.0189 | 0 | 0 | 41.1618 | 366.066 | 0 | 0 | 0 |
| 22 | 2025-12-01 05:30 | Primary | 45 | 2.0229 | 3.1069 | 2.0229 | 3.1069 | 0 | 0 | 43.1846 | 369.173 | 0 | 0 | 0 |
| 23 | 2025-12-01 05:45 | Primary | 45 | 2.2649 | 2.9585 | 2.2649 | 2.9585 | 0 | 0 | 45.4495 | 372.131 | 0 | 0 | 0 |
| 24 | 2025-12-01 06:00 | Primary | 45 | 2.4802 | 3.162 | 2.4802 | 3.162 | 0 | 0 | 47.9297 | 375.293 | 0 | 0 | 0 |
| 25 | 2025-12-01 06:15 | Primary | 45 | 2.8515 | 5.6 | 2.8515 | 5.6 | 0 | 0 | 50.7813 | 380.893 | 0 | 0 | 0 |
| 26 | 2025-12-01 06:30 | Primary | 45 | 3.129 | 6.1014 | 3.129 | 6.1014 | 0 | 0 | 53.9102 | 386.994 | 0 | 0 | 0 |
| 27 | 2025-12-01 06:45 | Primary | 45 | 3.6424 | 6.3271 | 3.6424 | 6.3271 | 0 | 0 | 57.5526 | 393.322 | 0 | 0 | 0 |
| 28 | 2025-12-01 07:00 | Primary | 45 | 3.7566 | 6.7543 | 3.7566 | 6.7543 | 0 | 0 | 61.3091 | 400.076 | 0 | 0 | 0 |
| 29 | 2025-12-01 07:15 | Primary | 45 | 4.3991 | 8.0104 | 4.3991 | 8.0104 | 0 | 0 | 65.7082 | 408.086 | 0 | 0 | 0 |
| 30 | 2025-12-01 07:30 | Primary | 45 | 5.5156 | 8.4514 | 5.5156 | 8.4514 | 0 | 0 | 71.2238 | 416.538 | 0 | 0 | 0 |
| 31 | 2025-12-01 07:45 | Primary | 45 | 7.4872 | 8.3507 | 7.4872 | 8.3507 | 0 | 0 | 78.7111 | 424.888 | 0 | 0 | 0 |
| 32 | 2025-12-01 08:00 | Primary | 45 | 7.7138 | 8.3634 | 7.7138 | 8.3634 | 0 | 0 | 86.4249 | 433.252 | 0 | 0 | 0 |
| 33 | 2025-12-01 08:15 | Primary | 45 | 7.0098 | 9.3884 | 7.0098 | 9.3884 | 0 | 0 | 93.4347 | 442.64 | 0 | 0 | 0 |
| 34 | 2025-12-01 08:30 | Primary | 45 | 8.6174 | 9.875 | 8.6174 | 9.875 | 0 | 0 | 102.052 | 452.515 | 0 | 0 | 0 |
| 35 | 2025-12-01 08:45 | Primary | 45 | 7.8826 | 9.876 | 7.8826 | 9.876 | 0 | 0 | 109.935 | 462.391 | 0 | 0 | 0 |
| 36 | 2025-12-01 09:00 | Primary | 45 | 8.2159 | 10.1866 | 8.2159 | 10.1866 | 0 | 0 | 118.151 | 472.578 | 0 | 0 | 0 |
| 37 | 2025-12-01 09:15 | Primary | 45 | 9.4304 | 10.5332 | 9.4304 | 10.5332 | 0 | 0 | 127.581 | 483.111 | 0 | 0 | 0 |
| 38 | 2025-12-01 09:30 | Primary | 45 | 9.1082 | 10.4389 | 9.1082 | 10.4389 | 0 | 0 | 136.689 | 493.55 | 0 | 0 | 0 |
| 39 | 2025-12-01 09:45 | Primary | 45 | 9.8477 | 9.9651 | 9.8477 | 9.9651 | 0 | 0 | 146.537 | 503.515 | 0 | 0 | 0 |
| 40 | 2025-12-01 10:00 | Primary | 45 | 8.3588 | 9.9248 | 8.3588 | 9.9248 | 0 | 0 | 154.896 | 513.44 | 0 | 0 | 0 |
| 41 | 2025-12-01 10:15 | Primary | 45 | 8.0224 | 10.0573 | 8.0224 | 10.0573 | 0 | 0 | 162.918 | 523.497 | 0 | 0 | 0 |
| 42 | 2025-12-01 10:30 | Primary | 45 | 8.1803 | 9.8644 | 8.1803 | 9.8644 | 0 | 0 | 171.098 | 533.361 | 0 | 0 | 0 |
| 43 | 2025-12-01 10:45 | Primary | 45 | 7.8536 | 9.9449 | 7.8536 | 9.9449 | 0 | 0 | 178.952 | 543.306 | 0 | 0 | 0 |
| 44 | 2025-12-01 11:00 | Primary | 45 | 7.8912 | 9.3492 | 7.8912 | 9.3492 | 0 | 0 | 186.843 | 552.655 | 0 | 0 | 0 |
| 45 | 2025-12-01 11:15 | Primary | 45 | 7.3123 | 8.6263 | 7.3123 | 8.6263 | 0 | 0 | 194.155 | 561.282 | 0 | 0 | 0 |
| 46 | 2025-12-01 11:30 | Primary | 45 | 8.5488 | 8.9496 | 8.5488 | 8.9496 | 0 | 0 | 202.704 | 570.231 | 0 | 0 | 0 |

… (2,930 more rows in the original file)

… (4 more sheets in the original file: Rate steps calc, Any date calc, Load, Array export)
