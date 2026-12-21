# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CP-2026-03\_run\_conditions.docx

[Open the file](inputs/CP-2026-03_run_conditions.docx) · Word document, 37 KB

#### CP-2026-03 Replication run conditions

Kalohi Marine Lines, IT Continuity. Owner: Austin Harrison. 12 January 2026. For section 6 of the 2026 continuity plan.

##### Targets

| **Priority** | **Groups**                               | **Longest acceptable lag** |
|--------------|------------------------------------------|----------------------------|
| **1**        | Booking and billing, terminal operations | 15 minutes                 |
| **2**        | File and mail, general VMs, gate images  | 240 minutes                |

##### Runs

| **Run** | **Load**                   | **Circuits**                                                                                         |
|---------|----------------------------|------------------------------------------------------------------------------------------------------|
| **1**   | December 2025 as recorded  | As it happened: primary all month, except backup from 00:00 to 04:00 on 11 Dec (carrier card swap)   |
| **2**   | December plus gate cameras | Primary all month. Leave out the 11 Dec card swap                                                    |
| **3**   | December as recorded       | Primary lost Sat 20 Dec 12:00 to Tue 23 Dec 12:00, backup at its present 200 Mbps. Primary otherwise |
| **4**   | December plus gate cameras | Same as Run 3                                                                                        |
| **5**   | December plus gate cameras | Both circuits lost Fri 19 Dec 06:00 to 18:00, then straight back on primary. Primary otherwise       |

Every run covers 1 to 31 December in the 15-minute steps of the array export and starts with nothing waiting. The 11 Dec card swap belongs to Run 1 only. 20 to 23 December is used because it takes in the Saturday full image, the Sunday index rebuild and the last sailings before Christmas.

##### What to report for each run

- Worst lag for each priority, in minutes, with date and time. Lag is the age of the oldest write not yet at Hillsboro, read at the end of each 15-minute step, the same way the appliance reports it.

- Hours over target for each priority: 15-minute steps that end over target, added up.

- Peak journal use, in GB and as a share of capacity.

- Runs 3 to 5: time to clear, counted from the moment primary returns until nothing is left waiting in either priority.

##### Two further answers

- The lowest rate step in quote PCS-Q-26-0118 at which both priorities stay within target for the whole of Run 4.

- Journal fill time: both circuits down, gate cameras on, journal empty at the start. Give the shortest time to fill for any start in December that fills before the month ends, and say when it starts.

## PCS-Q-26-0118\_backup\_circuit\_renewal.pdf

[Open the file](inputs/PCS-Q-26-0118_backup_circuit_renewal.pdf) · PDF, 3 KB

```
Palolo Carrier Services
Renewal quote PCS-Q-26-0118
Date: 6 January 2026
Valid through: 30 January 2026
Customer: Kalohi Marine Lines, Inc., Honolulu, HI
Attention: Andrew Vega, Network Engineering
Circuit: PCS/EPL/200/HI-0926, Honolulu to Hillsboro, OR via Los Angeles
Current term ends: 28 February 2026
Committed rate
Monthly recurring
One-time
200 Mbps (current)
$4,150
$0
300 Mbps
$5,275
$0
400 Mbps
$6,240
$0
500 Mbps
$7,080
$0
600 Mbps
$7,860
$1,200
1,000 Mbps
$10,400
$1,200
Term: 36 months from 1 March 2026. One rate step applies for the whole term; upgrades in term are priced at the
table rate plus a $750 change fee.
All rate steps use the existing path and handoff. Round-trip time does not change with rate. The 600 and 1,000
Mbps steps need a new optic at the Honolulu demarcation, included in the one-time charge.
Service level: 99.9 % monthly availability. Mean time to restore target: 6 hours for terrestrial faults; submarine
cable faults are excluded. Prices exclude taxes and regulatory fees.
Accepted by: ______________________________ Rate step: ______________ Date: ____________
```

## array\_write\_rates\_2025-12.csv

[Open the file](inputs/array_write_rates_2025-12.csv) · CSV table, 109 KB

| # Array: KML-HNL-SAN01   Report: host write rate by consistency group   Exported 2026-01-12 14:06 HST by estone |   |   |   |   |
|---|---|---|---|---|
| # Unit: MB/s | mean over each 15-minute interval | before compression (1 MB = 1 | 000 | 000 bytes) |
| # Timestamps are interval START | HST |   |   |   |
| # 2025-12-09 10:15-11:00 poller restart | no samples |   |   |   |
| interval\_start | CG01\_BOOKING\_BILLING | CG02\_TERMINAL\_OPS | CG03\_FILE\_MAIL | CG04\_VM\_GENERAL |
| 2025-12-01 00:00 | 2.20 | 1.80 | 0.80 | 1.60 |
| 2025-12-01 00:15 | 2.20 | 1.88 | 0.74 | 1.64 |
| 2025-12-01 00:30 | 2.28 | 1.66 | 0.81 | 1.72 |
| 2025-12-01 00:45 | 1.77 | 1.61 | 0.71 | 1.81 |
| 2025-12-01 01:00 | 1.82 | 1.59 | 0.72 | 93.95 |
| 2025-12-01 01:15 | 1.81 | 1.75 | 0.76 | 83.52 |
| 2025-12-01 01:30 | 1.90 | 2.37 | 37.40 | 86.72 |
| 2025-12-01 01:45 | 1.92 | 2.13 | 35.59 | 106.36 |
| 2025-12-01 02:00 | 2.04 | 1.98 | 37.67 | 95.13 |
| 2025-12-01 02:15 | 2.14 | 1.90 | 38.74 | 1.37 |
| 2025-12-01 02:30 | 3.02 | 1.96 | 0.76 | 1.60 |
| 2025-12-01 02:45 | 2.48 | 2.14 | 0.69 | 1.52 |
| 2025-12-01 03:00 | 2.46 | 2.04 | 0.67 | 1.57 |
| 2025-12-01 03:15 | 2.68 | 1.70 | 0.68 | 2.05 |
| 2025-12-01 03:30 | 2.50 | 1.61 | 0.80 | 2.23 |
| 2025-12-01 03:45 | 2.43 | 1.80 | 0.79 | 1.96 |
| 2025-12-01 04:00 | 2.84 | 1.80 | 0.76 | 1.78 |
| 2025-12-01 04:15 | 3.21 | 2.11 | 0.61 | 1.90 |
| 2025-12-01 04:30 | 3.88 | 2.78 | 0.72 | 1.59 |
| 2025-12-01 04:45 | 3.32 | 2.51 | 0.75 | 1.57 |
| 2025-12-01 05:00 | 2.40 | 2.23 | 1.01 | 1.90 |
| 2025-12-01 05:15 | 1.81 | 2.58 | 0.99 | 2.09 |
| 2025-12-01 05:30 | 2.28 | 2.69 | 0.99 | 1.81 |
| 2025-12-01 05:45 | 2.43 | 3.00 | 1.11 | 2.05 |
| 2025-12-01 06:00 | 2.98 | 3.28 | 1.24 | 2.55 |
| 2025-12-01 06:15 | 3.64 | 3.31 | 1.42 | 3.28 |
| 2025-12-01 06:30 | 3.82 | 4.19 | 2.00 | 3.01 |
| 2025-12-01 06:45 | 4.12 | 4.18 | 2.43 | 3.30 |
| 2025-12-01 07:00 | 5.53 | 4.33 | 2.90 | 2.93 |
| 2025-12-01 07:15 | 6.52 | 5.77 | 3.36 | 3.21 |
| 2025-12-01 07:30 | 8.12 | 8.43 | 3.66 | 2.66 |
| 2025-12-01 07:45 | 6.77 | 9.95 | 3.73 | 2.60 |
| 2025-12-01 08:00 | 7.24 | 8.17 | 4.19 | 3.03 |
| 2025-12-01 08:15 | 7.28 | 11.34 | 4.83 | 3.18 |
| 2025-12-01 08:30 | 7.20 | 9.94 | 4.64 | 3.41 |
| 2025-12-01 08:45 | 7.71 | 10.20 | 4.57 | 4.08 |
| 2025-12-01 09:00 | 8.98 | 11.61 | 4.57 | 4.19 |
| 2025-12-01 09:15 | 8.46 | 11.38 | 4.33 | 4.30 |
| 2025-12-01 09:30 | 10.51 | 11.23 | 3.66 | 4.21 |
| 2025-12-01 09:45 | 8.52 | 9.84 | 3.48 | 4.35 |
| 2025-12-01 10:00 | 10.00 | 8.00 | 3.74 | 4.56 |
| 2025-12-01 10:15 | 9.45 | 8.75 | 3.62 | 4.34 |
| 2025-12-01 10:30 | 8.83 | 8.59 | 3.88 | 4.18 |
| 2025-12-01 10:45 | 8.71 | 8.76 | 3.36 | 3.68 |
| 2025-12-01 11:00 | 8.38 | 7.88 | 3.21 | 4.40 |
| 2025-12-01 11:15 | 8.32 | 10.39 | 4.01 | 4.05 |
| 2025-12-01 11:30 | 10.03 | 7.77 | 4.02 | 5.63 |
| 2025-12-01 11:45 | 9.46 | 7.13 | 3.64 | 4.85 |
| 2025-12-01 12:00 | 8.01 | 8.17 | 4.48 | 5.07 |
| 2025-12-01 12:15 | 7.86 | 8.34 | 4.56 | 5.20 |
| 2025-12-01 12:30 | 8.91 | 6.26 | 4.79 | 4.71 |
| 2025-12-01 12:45 | 7.81 | 7.04 | 4.63 | 4.09 |
| 2025-12-01 13:00 | 6.88 | 8.13 | 4.23 | 5.58 |
| 2025-12-01 13:15 | 6.54 | 7.79 | 5.18 | 6.39 |
| 2025-12-01 13:30 | 6.94 | 9.19 | 3.98 | 4.83 |

… (2,921 more rows in the original file)

## gatecam\_write\_estimate\_revC.xlsx

[Open the file](inputs/gatecam_write_estimate_revC.xlsx) · Excel workbook, 9 KB

**Sheet: Per transaction**

| GATECAM - storage write estimate for SAN01 |   |   |   |   |   |
|---|---|---|---|---|---|
| M. Willis, Terminal Systems. Rev C, 8 Jan 2026. Go-live 6 Apr 2026, all gates. |   |   |   |   |   |
| What is written per gate transaction | Count | MB each | MB per transaction | Consistency group | Note |
| Still images (front, rear, two sides, seal) | 5 | 3.2 | 16 | CG05 GATE\_IMAGES | JPEG, does not compress |
| Video clips, 20 s at 12 Mbps | 4 | 30 | 120 | CG05 GATE\_IMAGES | H.264, does not compress |
| Plate/container read results, event rows, indexes | 1 | 1.5 | 1.5 | CG02 TERMINAL\_OPS | Database writes, same compression as the rest of CG02 |
| 1 MB = 1,000,000 bytes. Written to the array as the truck clears the gate. |   |   |   |   |   |
| Adds to existing CG02 load. Nothing in CG01, CG03 or CG04 changes. |   |   |   |   |   |
| Pilot lane at Honolulu in November averaged 135 MB of images and video per transaction over 412 transactions. |   |   |   |   |   |

**Sheet: Transactions per hour**

| Hour starting | Mon-Fri | Saturday | Sunday |   |
|---|---|---|---|---|
| 00:00 | 0 | 0 | 0 | Gate transactions, all terminals combined, in and out. |
| 01:00 | 0 | 0 | 0 | Averages for December 2025 from the terminal system. |
| 02:00 | 0 | 0 | 0 | Spread evenly within the hour. |
| 03:00 | 0 | 0 | 0 | Gates closed Sundays and 25 December (no transactions). |
| 04:00 | 0 | 0 | 0 | 24, 26 and 31 December ran normal gate hours: use the weekday column. |
| 05:00 | 38 | 0 | 0 |   |
| 06:00 | 96 | 44 | 0 |   |
| 07:00 | 128 | 66 | 0 |   |
| 08:00 | 142 | 72 | 0 |   |
| 09:00 | 150 | 70 | 0 |   |
| 10:00 | 146 | 58 | 0 |   |
| 11:00 | 118 | 40 | 0 |   |
| 12:00 | 92 | 18 | 0 |   |
| 13:00 | 134 | 6 | 0 |   |
| 14:00 | 138 | 0 | 0 |   |
| 15:00 | 112 | 0 | 0 |   |
| 16:00 | 64 | 0 | 0 |   |
| 17:00 | 22 | 0 | 0 |   |
| 18:00 | 8 | 0 | 0 |   |
| 19:00 | 0 | 0 | 0 |   |
| 20:00 | 0 | 0 | 0 |   |
| 21:00 | 0 | 0 | 0 |   |
| 22:00 | 0 | 0 | 0 |   |
| 23:00 | 0 | 0 | 0 |   |
| Total | 1388 | 374 | 0 |   |

## replication\_lag\_daily\_2025-12.csv

[Open the file](inputs/replication_lag_daily_2025-12.csv) · CSV table, 2 KB

| # Appliance: KML-HNL-REP01/02   Report: daily peak replication lag and journal use   Exported 2026-01-12 14:11 HST by estone |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Lag in minutes; journal in GB (1 GB = 1 | 000 | 000 | 000 bytes); times HST | end of sample |   |   |
| date | p1\_peak\_lag\_min | p1\_peak\_time | p2\_peak\_lag\_min | p2\_peak\_time | journal\_peak\_gb | link\_state |
| 2025-12-01 | 0.4 | 12:15 | 5.7 | 02:15 | 27.0 | PRIMARY |
| 2025-12-02 | 1.7 | 17:45 | 80.8 | 18:15 | 44.6 | PRIMARY |
| 2025-12-03 | 0.4 | 08:00 | 3.3 | 02:15 | 14.3 | PRIMARY |
| 2025-12-04 | 0.5 | 11:30 | 0.5 | 09:30 | 1.4 | PRIMARY |
| 2025-12-05 | 0.3 | 09:00 | 18.0 | 02:30 | 82.1 | PRIMARY |
| 2025-12-06 | 0.2 | 09:15 | 9.5 | 02:15 | 52.0 | PRIMARY |
| 2025-12-07 | 0.4 | 16:30 | 6.7 | 02:15 | 34.5 | PRIMARY |
| 2025-12-08 | 0.2 | 14:45 | 10.6 | 02:15 | 56.9 | PRIMARY |
| 2025-12-09 | 0.3 | 15:45 | 4.1 | 02:15 | 19.4 | PRIMARY |
| 2025-12-10 | 0.5 | 18:00 | 5.0 | 02:15 | 25.8 | PRIMARY |
| 2025-12-11 | 0.3 | 08:15 | 140.5 | 04:30 | 273.6 | BACKUP 00:00-04:00 |
| 2025-12-12 | 0.2 | 18:45 | 5.6 | 02:15 | 26.4 | PRIMARY |
| 2025-12-13 | 0.4 | 14:45 | 6.5 | 02:15 | 34.5 | PRIMARY |
| 2025-12-14 | 0.4 | 16:00 | 0.4 | 15:30 | 0.8 | PRIMARY |
| 2025-12-15 | 0.4 | 13:30 | 5.7 | 02:15 | 26.8 | PRIMARY |
| 2025-12-16 | 1.6 | 17:00 | 39.3 | 17:30 | 36.1 | PRIMARY |
| 2025-12-17 | 0.1 | 13:00 | 3.7 | 02:15 | 15.7 | PRIMARY |
| 2025-12-18 | 0.5 | 10:45 | 4.2 | 02:15 | 17.8 | PRIMARY |
| 2025-12-19 | 0.1 | 17:30 | 0.1 | 15:00 | 1.6 | PRIMARY |
| 2025-12-20 | 0.2 | 06:00 | 14.8 | 02:30 | 64.9 | PRIMARY |
| 2025-12-21 | 0.4 | 06:00 | 13.7 | 02:30 | 63.8 | PRIMARY |
| 2025-12-22 | 0.4 | 15:00 | 8.8 | 02:15 | 48.2 | PRIMARY |
| 2025-12-23 | 0.2 | 12:45 | 1.9 | 02:15 | 8.6 | PRIMARY |
| 2025-12-24 | 0.1 | 05:45 | 6.0 | 02:15 | 29.8 | PRIMARY |
| 2025-12-25 | 0.5 | 07:45 | 12.3 | 02:30 | 59.7 | PRIMARY |
| 2025-12-26 | 0.2 | 10:30 | 2.5 | 02:15 | 11.3 | PRIMARY |
| 2025-12-27 | 0.4 | 10:15 | 9.2 | 02:15 | 48.5 | PRIMARY |
| 2025-12-28 | 0.5 | 05:45 | 0.7 | 07:15 | 1.7 | PRIMARY |
| 2025-12-29 | 0.2 | 18:45 | 7.0 | 02:15 | 32.2 | PRIMARY |
| 2025-12-30 | 0.2 | 11:45 | 8.7 | 02:15 | 44.6 | PRIMARY |
| 2025-12-31 | 10.4 | 18:15 | 121.2 | 19:00 | 126.4 | PRIMARY |

## replicator\_config\_export.txt

[Open the file](inputs/replicator_config_export.txt) · text, 2 KB

```
KML-HNL-REP01> show running-config summary
! Halyard Replicator 7.4.2   cluster KML-HNL-REP01/02   peer KML-HIO-REP01/02 (Hillsboro)
! exported 2026-01-12 14:22 HST  user estone

mode                    asynchronous, continuous journal
clock                   HST (UTC-10), no DST

KML-HNL-REP01> show groups
 group  name              priority  target-rpo  compression  state
                                                (Dec mean)
 -----  ----------------  --------  ----------  -----------  -----------
 CG01   BOOKING_BILLING   1         15 min      2.40 : 1     replicating
 CG02   TERMINAL_OPS      1         15 min      1.90 : 1     replicating
 CG03   FILE_MAIL         2         240 min     1.50 : 1     replicating
 CG04   VM_GENERAL        2         240 min     1.80 : 1     replicating
 CG05   GATE_IMAGES       2         240 min     1.00 : 1     defined, no volumes (GATECAM)

 scheduler    strict priority: priority 2 sends only when nothing is waiting in priority 1
 ordering     first in, first out across all groups in the same priority
 framing      6.0 % added to compressed data (headers, checksums, acks)

KML-HNL-REP01> show sessions
 tcp-sessions            5 per cluster (license limit), shared by all groups
 tcp-window              1024 KiB per session, fixed (1 KiB = 1,024 bytes)
 ! send rate at any moment = the lower of
 !    (a) the WAN QoS share for replication on the circuit in use
 !    (b) tcp-sessions x tcp-window / round-trip time of the circuit in use

KML-HNL-REP01> show link-policy
 path 1   PRIMARY   active
 path 2   BACKUP    standby   failover automatic, failback automatic
 load-sharing       off (one path in use at a time)

KML-HNL-REP01> show journal
 capacity                1,800 GB usable, one pool shared by all groups (1 GB = 10^9 bytes)
 stored as               compressed and framed, same bytes as sent on the wire
 released                on acknowledgement from peer
 on-full                 all groups suspended; full resync required
 lag-report              age of the oldest write not yet acknowledged by peer, sampled every 15 min

KML-HNL-REP01> exit
```

## wan\_circuits.xlsx

[Open the file](inputs/wan_circuits.xlsx) · Excel workbook, 7 KB

**Sheet: Circuits**

| Honolulu - Hillsboro DR circuits |   |   |
|---|---|---|
| Maintained by A. Vega, Network Engineering. Last update 12 Jan 2026 |   |   |
| Item | Primary | Backup |
| Carrier | Moana Crest Networks | Palolo Carrier Services |
| Circuit ID | MCN-HNLHIO-1G-04417 | PCS/EPL/200/HI-0926 |
| Service | Ethernet private line | Ethernet private line |
| Route | Honolulu - Hillsboro direct | Honolulu - Los Angeles - Hillsboro |
| Committed rate, Mbps (1 Mbps = 1,000,000 bits/s) | 1000 | 200 |
| Round-trip time, ms (Dec mean, both directions idle to busy within 1 ms) | 58 | 92 |
| Packet loss, Dec | &lt; 0.001 % | &lt; 0.001 % |
| QoS share for replication, day window | 0.4 | 0.45 |
| QoS share for replication, night window | 0.6 | 0.8 |
| Contract end | 31 Aug 2028 | 28 Feb 2026 (renewal quote PCS-Q-26-0118) |
| Day window is 05:00 to 19:00, Monday to Saturday. All other hours, and all of Sunday, are night window. No holiday calendar on the routers. |   |   |
| The share is a hard cap on replication, in % of committed rate. Framing counts against it. The rest is for voice, Citrix, email and internet breakout at Hillsboro. |   |   |
| If the backup rate changes, the shares stay as they are. |   |   |

**Sheet: Carrier tickets Q4 2025**

| Ticket | Circuit | Start (HST) | End (HST) | What happened | Replication path |
|---|---|---|---|---|---|
| MCN-CHG-88213 | Primary | 2025-10-16 00:00 | 2025-10-16 02:30 | Planned. Software upgrade, Hillsboro PE router | Backup |
| PCS-INC-30177 | Backup | 2025-11-04 13:20 | 2025-11-04 15:05 | Fiber cut, Los Angeles metro. Restored on protect | No change (primary in use) |
| MCN-CHG-90562 | Primary | 2025-12-11 00:00 | 2025-12-11 04:00 | Planned. Line card swap, Honolulu | Backup 00:00 to 04:00 |
