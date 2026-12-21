# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Asset\_and\_licence\_register.xlsx

[Open the file](inputs/Asset_and_licence_register.xlsx) · Excel workbook, 8 KB

**Sheet: Hardware**

| Tag | Name | What | Model | Bought | Vendor / PO | Warranty ends | Where | Notes |
|---|---|---|---|---|---|---|---|---|
| CS-011 | MEAS-SQL00 | Old database server | PowerEdge R530 | 2014-06-11 | Cimarron / 1187 | 2019-06-11 | Scrapped | Drives shredded 2023-05-02 |
| CS-019 | MEAS-SQL01 | Database server | PowerEdge R730, tag 7QK4WM2 | 2017-10-03 | Cimarron / 1362 | 2022-10-03 | Rack U12-13 | Two sockets, 8 cores each. Extended support quoted 2022, declined. |
| CS-023 | MEAS-UPS01 | UPS | APC SMX3000 | 2019-02-20 | Cimarron / 1440 | 2022-02-20 | Rack U1-4 | Batteries changed 2025-03 |
| CS-027 | MEAS-NAS01 | Backup NAS | Synology RS1221+, 8 x 8 TB | 2021-09-14 | Cimarron / 1533 | 2026-09-14 | Rack U8-9 | 1GbE ports only |
| CS-028 | MEAS-SW01 | Switch | Dell N1548, 48 x 1GbE, 4 x 10GbE SFP+ | 2018-04-04 | Cimarron / 1391 | Lifetime | Rack U20 |   |
| CS-031 | MEAS-APP01 | FlowDesk application server | PowerEdge R450, 12 cores, 64 GB | 2024-05-22 | Cimarron / 1671 | 2029-05-22 | Rack U10 | FlowDesk, PollWriter, portal |
| CS-033 | MEAS-FW01 | Firewall | FortiGate 60F | 2023-08-09 | Cimarron / 1628 | 2026-08-09 | Rack U21 | Renewal sent to Janet |
| CS-034 | Radio gateway | Licensed 900 MHz | GE MDS Master | 2016-03-15 | Field office | Expired | Tower shed | David looks after it |
| CS-036 | Cell gateways (3) | Cellular polling | Sierra RV50X | 2020-11-02 | Field office | Expired | Rack shelf | Two in use, one spare |
| CS-040 | KS-DESK | Desktop | OptiPlex 7010 | 2023-10-10 | Cimarron / 1640 | 2026-10-10 | Keisha |   |
| CS-041 | JL-LAP | Laptop | Latitude 5440 | 2023-10-10 | Cimarron / 1640 | 2026-10-10 | Janet |   |
| CS-042 | ML-LAP | Laptop | Precision 3581 | 2024-01-17 | Cimarron / 1655 | 2027-01-17 | Matthew |   |
| CS-044 | DS-BENCH | Bench PC | Built in house, 64 GB | 2025-02-03 | Newegg |   | Shop | David: device configuration and testing |

**Sheet: Software licences**

| Ref | Product | Metric | Quantity | Type | Bought | Order | Software Assurance / support ends | Assigned to | Notes |
|---|---|---|---|---|---|---|---|---|---|
| L-04 | SQL Server 2017 Standard | Server + CAL | 1 server, 10 device CALs | Perpetual | 2018-05-30 | Cimarron 1398 | None | Retired with MEAS-SQL00 | Key in safe |
| L-07 | Windows Server 2019 Standard | Core | 16 | Perpetual | 2019-03-12 | Cimarron 1444 | None | Spare |   |
| L-11 | Windows Server 2022 Standard | Core | 16 | Perpetual | 2023-03-09 | Cimarron 1611 | None | MEAS-SQL01 |   |
| L-12 | SQL Server 2022 Standard | Core (2-core packs) | 16 cores (8 packs) | Perpetual, CSP | 2023-03-09 | Cimarron 1611 | None. Offered at purchase, declined (EG). | MEAS-SQL01, since 2023-03-18 | No other SQL Server licences in use |
| L-13 | Windows Server 2022 Standard | Core | 16 | Perpetual | 2024-05-15 | Cimarron 1671 | None | MEAS-APP01 |   |
| L-14 | Windows Server 2022 User CAL | User | 15 | Perpetual | 2023-03-09 | Cimarron 1611 | None | All staff and service users |   |
| L-15 | FlowDesk 8.4 site licence | Meter runs | 5,000, raised to 6,500 on 2026-07-01 | Annual | 2018-05-30 | Halvorsen A-2093 | 2027-06-30 | One production database | Paid. Not part of the server budget. |
| L-16 | Microsoft 365 Business Premium | User | 8 | Annual | 2026-01-04 | CSP | 2027-01-03 | Staff |   |
| L-18 | Veeam Agent, server | Server | 1 | Annual | 2025-11-01 | Cimarron 1702 | 2026-10-31 | MEAS-APP01 | SQL01 uses native backup |
| L-19 | SQL Server 2022 Developer | n/a | n/a | Free |   | Download | n/a | ML-LAP | Not for production |

## Black\_Bear\_Creek\_services\_agreement.pdf

[Open the file](inputs/Black_Bear_Creek_services_agreement.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
BBC-2026-014
Page 1
Measurement Services Agreement
Agreement BBC-2026-014 (signed copy, conformed). Between Cherokee Strip Measurement Services, LLC
("CSMS"), 3114 S. Van Buren, Enid, Oklahoma, and Black Bear Creek Gathering, LLC ("Customer"), Oklahoma
City, Oklahoma. Signed June 30, 2026.
1. Term
1.1 Service starts October 1, 2026 at 9:00 a.m. Central (the start of the gas day) and runs for five years.
1.2 Either party may end this agreement for cause on 60 days' notice if a breach is not cured.
2. Services
2.1 CSMS will poll each meter run in Exhibit A every five minutes, validate and edit hourly records, calculate
volumes, and issue monthly volume statements.
2.2 CSMS will give Customer access to live values, alarms and volumes through its web portal.
2.3 CSMS will load Customer's history for the 36 production months before October 2026 (hourly records,
calculation detail and event records) before the service start. Five-minute poll data from before October 2026 is
not included.
2.4 CSMS will keep all measurement data for the term and for seven years after it ends.
3. Service levels
Ref.
Service
Level
3.1
Monthly statements
Delivered by 6:00 a.m. Central on the fourth business day after the production month
3.2
Record edits
Customer may submit edits for the production month until 10:00 p.m. Central on the third
business day
3.3
Live portal pages
95% of Customer's requests each month answered within 2 seconds, 7:00 a.m. to 6:00 p.m. on
business days
3.4
Polling
Values no older than 10 minutes, measured monthly
3.5
Recovery
After a failure of the measurement database server, service restored within 4 hours with no more
than 15 minutes of data lost
3.6 Holidays are New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and
Christmas Day.
4. Transition
4.1 For the October and November 2026 production months, CSMS may deliver Customer's statements by 6:00
a.m. Central on the sixth business day in place of the time in 3.1. CSMS must tell Customer in writing by October
15, 2026 if it will use this schedule.
4.2 The other service levels apply from the service start.
5. Fees and credits
5.1 Customer pays $6.40 per meter run per month for the runs in service on the first day of the month.
5.2 If CSMS misses a level in section 3, Customer receives a credit of 10% of that month's fee for each level
missed, up to 30%.

--- page 2 of 3 ---
BBC-2026-014
Page 2
5.3 Two late statements in any twelve months are a breach for the purposes of 1.2.
6. General
6.1 Oklahoma law applies. 6.2 Neither party is liable for events outside its reasonable control. Failure of
equipment owned by CSMS is not such an event. 6.3 Changes must be in writing.
Signed for CSMS: Earl Gonzalez, Owner, June 30, 2026
Signed for Customer: Kimberly Huang, Measurement Manager, June 30, 2026

--- page 3 of 3 ---
BBC-2026-014
Page 3
Exhibit A. Meters in service at October 1, 2026
Route
Area
Stations
Single-run
Two-run
Three-run
Meter runs
BB-01
Ringwood North
136
43
71
22
251
BB-02
Ringwood South
128
41
64
23
238
BB-03
Carrier
141
46
69
26
262
BB-04
Lahoma
134
39
77
18
247
BB-05
Drummond
123
42
56
25
229
BB-06
Hennessey West
138
42
75
21
255
BB-07
Dover
131
37
76
18
243
BB-08
Waukomis
127
39
68
20
235
Total
1,058
329
556
173
1,960
A.1 Customer's connection program will add about 10 meter runs per month from January 2027 to the end of
2029. They will be added to existing routes.
A.2 All runs report hourly records and five-minute live values by cellular or licensed radio. Register format: EFM
Modbus, device list sent separately.
Exhibit B. Contacts
Role
Name
Email
Customer measurement
Kimberly Huang
khuang@blackbearcreekgathering.com
CSMS measurement
Keisha Stevens
keisha@csmeasurement-enid.com
CSMS systems
Matthew Luna
matthew@csmeasurement-enid.com
```

## Cimarron\_proposal\_CQ-26-0817.pdf

[Open the file](inputs/Cimarron_proposal_CQ-26-0817.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Cimarron Data Systems    CQ-26-0817
Page 1
Cimarron Data Systems
2208 N. Classen Blvd., Oklahoma City, OK 73106
Proposal CQ-26-0817
August 7, 2026
Cherokee Strip Measurement Services, LLC, Enid, OK
Attn: Janet Lee
Janet,
Thank you for letting us run our assessment on MEAS-SQL01. The server is nine years old and you are about to
add your largest customer. Our recommendation is a current generation two-socket PowerEdge with four times
the memory, twice the cores and all-flash storage. It comes in under the $40,000 you gave me.
1. What our assessment found
We ran our SQL health collector on July 28. Top waits since the last restart, idle waits removed:
Wait type
Wait hours
Share
What it points to
CXPACKET
2,636
32%
Parallel queries waiting on cores
PAGEIOLATCH_SH
2,297
28%
Data read from disk, not enough memory
WRITELOG
1,810
22%
Log writes
CXCONSUMER
899
11%
Parallel queries
LCK_M_S
136
2%
Locking
Peak CPU in the sample was 64%. CPU and memory are the two largest pressures on this server. The proposed
system addresses both.
2. Proposed system
Line
Item
Qty
Price
1
PowerEdge R760, 2-socket, 16 x 2.5" bays, PERC H965i, dual 1100 W PSU, iDRAC9
Enterprise, rails
1
$9,150
2
Intel Xeon Silver 4514Y, 16 cores, 2.0 GHz (3.4 GHz turbo)
2
$2,480
3
512 GB DDR5 (16 x 32 GB)
1
$11,200
4
1.92 TB SAS SSD, read intensive, RAID 5
8
$7,120
5
Windows Server 2022 Standard, 32 cores
1
$2,220
6
ProSupport next business day, 5 years
1
$3,350
7
Rack, cable, firmware, RAID and OS install
1
$1,200
Subtotal
$36,720
Sales tax 9.1% on lines 1 to 5 ($32,170)
$2,927
Total
$39,647
SQL Server licensing is by customer. We understand you own 16 cores of SQL Server 2022 Standard and have
assumed these move to the new server. Any further SQL Server licences are in section 4.
In stock at distribution. Ships 2 to 3 weeks after receipt of order (ARO).

--- page 2 of 3 ---
Cimarron Data Systems    CQ-26-0817
Page 2
3. Lab results
DiskSpd 2.2, software and hardware caching disabled at the host (-Sh), 100 GB test file, SQL-style patterns, our
Oklahoma City bench.
Test
8 x SAS SSD RAID 5 (line 4)
2 x NVMe RAID 1 (section 4)
4K random read, QD 32 x 8 threads
1,080,000 IOPS
1,920,000 IOPS
64K random read, QD 8
2.2 GB/s
5.1 GB/s
512K sequential read
3.1 GB/s
6.9 GB/s
8K sequential write, QD 1, average latency
0.14 ms
0.06 ms
8K sequential write, QD 1, 99th percentile
0.31 ms
0.11 ms
4. Option prices
Good for the same 14 days as the proposal. If you want to change the build, price it from here. All items before
tax.
Code
Item
Price
Lead time
A1
PowerEdge R660, 1U, 8 x 2.5" NVMe bays, PERC H965i, 2 x 480 GB M.2
boot, 2 x 10GbE, dual PSU, iDRAC9 Enterprise, rails. One or two processors.
$7,850
with CPU
A2
PowerEdge R760 as line 1
$9,150
in stock
B1
Xeon Silver 4514Y, 16 cores, 2.0 / 3.4 GHz
$1,240 ea
in stock
B2
Xeon Gold 6526Y, 16 cores, 2.8 / 3.9 GHz
$2,310 ea
4 to 5 wk ARO
B3
Xeon Gold 6544Y, 16 cores, 3.6 / 4.1 GHz
$4,150 ea
10 to 12 wk
ARO
B4
Xeon Gold 6534, 8 cores, 3.9 / 4.2 GHz
$2,480 ea
10 to 12 wk
ARO
C1
128 GB DDR5 (8 x 16 GB)
$2,860
with server
C2
256 GB DDR5 (8 x 32 GB)
$5,440
with server
C3
512 GB DDR5 (16 x 32 GB)
$11,200
with server
D1
1.92 TB NVMe SSD, read intensive, 1 DWPD
$790 ea
with server
D2
3.84 TB NVMe SSD, read intensive, 1 DWPD
$1,290 ea
with server
D3
3.2 TB NVMe SSD, mixed use, 3 DWPD
$1,870 ea
with server
D4
1.92 TB SAS SSD, read intensive, 1 DWPD
$890 ea
with server
E1
Windows Server 2022 Standard, 16 cores
$1,110
3 days
E2
SQL Server 2022 Standard, 2-core pack, no Software Assurance
$4,690
3 days
E3
SQL Server 2022 Standard, 2-core pack, with 3 years Software Assurance
$7,040
3 days
E4
SQL Server 2022 Enterprise, 2-core pack, no Software Assurance
$17,850
3 days
F1
ProSupport next business day, 5 years, R660 one processor
$2,650
F2
ProSupport 4-hour on site, 5 years, R660 one processor
$4,480
F3
Rack, cable, firmware, RAID and OS install
$1,200
Build-to-order processors cannot be expedited.

--- page 3 of 3 ---
Cimarron Data Systems    CQ-26-0817
Page 3
Parts for your existing R730 (tag 7QK4WM2)
Code
Item
Price
Lead time
G1
1.92 TB SAS SSD, hot plug, R730 carrier
$905 ea
1 wk
G2
Xeon E5-2667 v4 pair, refurbished, 8 cores, 3.2 / 3.6 GHz, with heatsinks
$640
1 wk
G3
16 GB RDIMM 2400
$74 ea
3 days
G4
PERC H730P battery
$168
3 days
G5
H730P controller, refurbished
$310
1 wk
G6
1100 W power supply
$195
3 days
G7
1.2 TB 10K SAS drive
$240 ea
3 days
G8
R730 processor blank and DIMM blanks
$35
3 days
G9
On-site labor, 2 hour minimum
$145/hr
5. Terms
Prices valid through August 21, 2026. Memory and flash prices are moving and we cannot hold them past that
date. Net 30. Sales tax 9.1% on hardware and software; support and labor are not taxed. Build-to-order items are
not returnable. ARO means from receipt of a signed purchase order.
Danielle Oliver
Account Manager
danielle.oliver@cimarrondatasystems.com
```

## Close\_history\_2025-06\_to\_2026-07.xlsx

[Open the file](inputs/Close_history_2025-06_to_2026-07.xlsx) · Excel workbook, 12 KB

**Sheet: Steps**

| FlowDesk month-end close - step statistics (from cs\_close\_stats on MEAS-SQL01) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| physical\_reads\_gb, log\_flushes and round\_trips are for the close session only. app\_server\_min is time spent rendering on MEAS-APP01. |   |   |   |   |   |   |   |   |   |   |   |
| prod\_month | meter\_runs | step | step\_name | start | end | elapsed\_min | sql\_cpu\_min | physical\_reads\_gb | log\_flushes | round\_trips | app\_server\_min |
| 2025-06 | 2558 | 1 | Validate hourly records | 2025-07-03 22:00 | 2025-07-03 22:40 | 40.2 | 38.9 | 7.9 | 2129 | 18070 | 0 |
| 2025-06 | 2558 | 2 | Recalculate volumes | 2025-07-03 22:40 | 2025-07-04 00:57 | 137.4 | 135.4 | 11.9 | 1940 | 20351 | 0 |
| 2025-06 | 2558 | 3 | Post daily and monthly | 2025-07-04 00:57 | 2025-07-04 01:14 | 16.4 | 11.8 | 5.3 | 614129 | 626411 | 0 |
| 2025-06 | 2558 | 4 | Rolling 24-month balance | 2025-07-04 01:14 | 2025-07-04 02:19 | 65.5 | 17.8 | 288.3 | 2138 | 25120 | 0 |
| 2025-06 | 2558 | 5 | Statements and exports | 2025-07-04 02:19 | 2025-07-04 02:46 | 26.4 | 6.8 | 2.8 | 1467 | 1634953 | 10.1 |
| 2025-07 | 2566 | 1 | Validate hourly records | 2025-08-05 22:00 | 2025-08-05 22:41 | 41.9 | 40.5 | 8.2 | 2064 | 18223 | 0 |
| 2025-07 | 2566 | 2 | Recalculate volumes | 2025-08-05 22:41 | 2025-08-06 01:04 | 142.1 | 140.1 | 12.4 | 1292 | 20884 | 0 |
| 2025-07 | 2566 | 3 | Post daily and monthly | 2025-08-06 01:04 | 2025-08-06 01:21 | 16.9 | 12.1 | 5.4 | 636797 | 649532 | 0 |
| 2025-07 | 2566 | 4 | Rolling 24-month balance | 2025-08-06 01:21 | 2025-08-06 02:26 | 65.5 | 17.5 | 289.2 | 1439 | 26172 | 0 |
| 2025-07 | 2566 | 5 | Statements and exports | 2025-08-06 02:26 | 2025-08-06 02:53 | 26.9 | 6.9 | 2.9 | 2176 | 1643442 | 10.4 |
| 2025-08 | 2579 | 1 | Validate hourly records | 2025-09-04 22:00 | 2025-09-04 22:41 | 41.5 | 40.2 | 8.4 | 1979 | 18091 | 0 |
| 2025-08 | 2579 | 2 | Recalculate volumes | 2025-09-04 22:41 | 2025-09-05 01:07 | 145.5 | 143.4 | 12.3 | 1755 | 20815 | 0 |
| 2025-08 | 2579 | 3 | Post daily and monthly | 2025-09-05 01:07 | 2025-09-05 01:24 | 17.1 | 12.4 | 5.3 | 640257 | 653062 | 0 |
| 2025-08 | 2579 | 4 | Rolling 24-month balance | 2025-09-05 01:24 | 2025-09-05 02:29 | 65 | 17.6 | 291 | 2325 | 25464 | 0 |
| 2025-08 | 2579 | 5 | Statements and exports | 2025-09-05 02:29 | 2025-09-05 02:56 | 27.1 | 7 | 2.9 | 1424 | 1644135 | 10.5 |
| 2025-09 | 2590 | 1 | Validate hourly records | 2025-10-03 22:00 | 2025-10-03 22:40 | 40.9 | 39.6 | 8.1 | 1081 | 18442 | 0 |
| 2025-09 | 2590 | 2 | Recalculate volumes | 2025-10-03 22:40 | 2025-10-04 01:01 | 140.1 | 138.1 | 12.2 | 1128 | 20564 | 0 |
| 2025-09 | 2590 | 3 | Post daily and monthly | 2025-10-04 01:01 | 2025-10-04 01:17 | 16.5 | 11.9 | 5.1 | 621944 | 634382 | 0 |
| 2025-09 | 2590 | 4 | Rolling 24-month balance | 2025-10-04 01:17 | 2025-10-04 02:22 | 65 | 17.3 | 291.8 | 1823 | 26393 | 0 |
| 2025-09 | 2590 | 5 | Statements and exports | 2025-10-04 02:22 | 2025-10-04 02:49 | 26.7 | 6.8 | 2.8 | 1263 | 1652406 | 10.3 |
| 2025-10 | 2611 | 1 | Validate hourly records | 2025-11-05 22:00 | 2025-11-05 22:42 | 42.4 | 41.1 | 8.4 | 1666 | 18154 | 0 |
| 2025-10 | 2611 | 2 | Recalculate volumes | 2025-11-05 22:42 | 2025-11-06 01:06 | 144 | 142 | 12.5 | 1508 | 21103 | 0 |
| 2025-10 | 2611 | 3 | Post daily and monthly | 2025-11-06 01:06 | 2025-11-06 01:23 | 17.3 | 12.5 | 5.4 | 648357 | 661324 | 0 |
| 2025-10 | 2611 | 4 | Rolling 24-month balance | 2025-11-06 01:23 | 2025-11-06 02:30 | 66.1 | 17.8 | 293.2 | 2102 | 26619 | 0 |
| 2025-10 | 2611 | 5 | Statements and exports | 2025-11-06 02:30 | 2025-11-06 02:57 | 27.4 | 7 | 2.9 | 2310 | 1675336 | 10.6 |
| 2025-11 | 2624 | 1 | Validate hourly records | 2025-12-03 22:00 | 2025-12-03 22:41 | 41.4 | 40.1 | 8.2 | 1120 | 18095 | 0 |
| 2025-11 | 2624 | 2 | Recalculate volumes | 2025-12-03 22:41 | 2025-12-04 01:01 | 140.3 | 138.2 | 12.2 | 1683 | 21031 | 0 |
| 2025-11 | 2624 | 3 | Post daily and monthly | 2025-12-04 01:01 | 2025-12-04 01:18 | 16.6 | 12 | 5.3 | 630390 | 642997 | 0 |
| 2025-11 | 2624 | 4 | Rolling 24-month balance | 2025-12-04 01:18 | 2025-12-04 02:25 | 66.5 | 17.8 | 295.3 | 2462 | 26148 | 0 |
| 2025-11 | 2624 | 5 | Statements and exports | 2025-12-04 02:25 | 2025-12-04 02:52 | 27.1 | 6.9 | 2.9 | 1787 | 1681512 | 10.4 |
| 2025-12 | 2639 | 1 | Validate hourly records | 2026-01-06 22:00 | 2026-01-06 22:42 | 42.5 | 41.1 | 8.5 | 1922 | 18607 | 0 |
| 2025-12 | 2639 | 2 | Recalculate volumes | 2026-01-06 22:42 | 2026-01-07 01:30 | 168 | 143.5 | 12.8 | 1216 | 20824 | 0 |
| 2025-12 | 2639 | 3 | Post daily and monthly | 2026-01-07 01:30 | 2026-01-07 01:47 | 17.2 | 12.3 | 5.5 | 655037 | 668137 | 0 |
| 2025-12 | 2639 | 4 | Rolling 24-month balance | 2026-01-07 01:47 | 2026-01-07 02:54 | 67 | 18 | 298.4 | 1506 | 26046 | 0 |
| 2025-12 | 2639 | 5 | Statements and exports | 2026-01-07 02:55 | 2026-01-07 03:22 | 27.7 | 7.2 | 3 | 1609 | 1692902 | 10.6 |
| 2026-01 | 2655 | 1 | Validate hourly records | 2026-02-04 22:00 | 2026-02-04 22:43 | 43.3 | 41.9 | 8.6 | 1452 | 18592 | 0 |
| 2026-01 | 2655 | 2 | Recalculate volumes | 2026-02-04 22:43 | 2026-02-05 01:12 | 149.4 | 147.2 | 13 | 2358 | 21489 | 0 |
| 2026-01 | 2655 | 3 | Post daily and monthly | 2026-02-05 01:12 | 2026-02-05 01:30 | 17.5 | 12.5 | 5.6 | 658866 | 672043 | 0 |
| 2026-01 | 2655 | 4 | Rolling 24-month balance | 2026-02-05 01:30 | 2026-02-05 02:37 | 67.5 | 18.1 | 298.2 | 979 | 27035 | 0 |
| 2026-01 | 2655 | 5 | Statements and exports | 2026-02-05 02:37 | 2026-02-05 03:05 | 28 | 7.3 | 3 | 2264 | 1686124 | 10.9 |
| 2026-02 | 2668 | 1 | Validate hourly records | 2026-03-04 22:00 | 2026-03-04 22:39 | 39.1 | 37.9 | 7.6 | 2442 | 19007 | 0 |
| 2026-02 | 2668 | 2 | Recalculate volumes | 2026-03-04 22:39 | 2026-03-05 00:51 | 132.3 | 130.4 | 11.7 | 2198 | 21641 | 0 |
| 2026-02 | 2668 | 3 | Post daily and monthly | 2026-03-05 00:51 | 2026-03-05 01:07 | 15.9 | 11.5 | 5 | 598463 | 610432 | 0 |
| 2026-02 | 2668 | 4 | Rolling 24-month balance | 2026-03-05 01:07 | 2026-03-05 02:15 | 67.5 | 18.2 | 301.9 | 2532 | 26339 | 0 |
| 2026-02 | 2668 | 5 | Statements and exports | 2026-03-05 02:15 | 2026-03-05 02:41 | 26.3 | 6.6 | 2.7 | 1645 | 1690061 | 9.8 |
| 2026-03 | 2681 | 1 | Validate hourly records | 2026-04-03 22:00 | 2026-04-03 22:43 | 43.2 | 41.8 | 8.7 | 2565 | 18502 | 0 |
| 2026-03 | 2681 | 2 | Recalculate volumes | 2026-04-03 22:43 | 2026-04-04 01:11 | 147.9 | 145.8 | 12.9 | 2583 | 21097 | 0 |
| 2026-03 | 2681 | 3 | Post daily and monthly | 2026-04-04 01:11 | 2026-04-04 01:28 | 17.6 | 12.6 | 5.6 | 665394 | 678701 | 0 |
| 2026-03 | 2681 | 4 | Rolling 24-month balance | 2026-04-04 01:28 | 2026-04-04 02:35 | 66.8 | 18.2 | 302.4 | 2148 | 27138 | 0 |
| 2026-03 | 2681 | 5 | Statements and exports | 2026-04-04 02:35 | 2026-04-04 03:04 | 28.4 | 7.3 | 3 | 1973 | 1716417 | 11.1 |
| 2026-04 | 2921 | 1 | Validate hourly records | 2026-05-05 22:00 | 2026-05-05 22:46 | 46.4 | 44.9 | 9.1 | 1843 | 20778 | 0 |
| 2026-04 | 2921 | 2 | Recalculate volumes | 2026-05-05 22:46 | 2026-05-06 01:22 | 155.6 | 153.3 | 13.8 | 2169 | 23480 | 0 |
| 2026-04 | 2921 | 3 | Post daily and monthly | 2026-05-06 01:22 | 2026-05-06 03:42 | 140.6 | 13.6 | 5.8 | 701364 | 715391 | 0 |
| 2026-04 | 2921 | 4 | Rolling 24-month balance | 2026-05-06 03:42 | 2026-05-06 04:55 | 73.1 | 19.6 | 327.3 | 1127 | 28807 | 0 |
| 2026-04 | 2921 | 5 | Statements and exports | 2026-05-06 04:55 | 2026-05-06 05:26 | 30.1 | 7.6 | 3.2 | 2390 | 1866388 | 11.6 |
| 2026-05 | 2929 | 1 | Validate hourly records | 2026-06-03 22:00 | 2026-06-03 22:47 | 47.3 | 45.8 | 9.4 | 1586 | 20149 | 0 |
| 2026-05 | 2929 | 2 | Recalculate volumes | 2026-06-03 22:47 | 2026-06-04 01:28 | 161.4 | 159.1 | 14.1 | 2139 | 23083 | 0 |

… (13 more rows in the original file)

**Sheet: Close log**

| Run night | Production month | Finished | Statements out | Who | Notes |
|---|---|---|---|---|---|
| 2025-07-03 | 2025-06 | 2025-07-04 02:46 | 05:22 | KS | Normal. |
| 2025-08-05 | 2025-07 | 2025-08-06 02:53 | 05:22 | KS | Normal. |
| 2025-09-04 | 2025-08 | 2025-09-05 02:56 | 05:22 | KS | Two runs held for missing gas analysis (R07-118, R07-119). Released after recalculation on the 5th. |
| 2025-10-03 | 2025-09 | 2025-10-04 02:49 | 05:35 | KS | Normal. |
| 2025-11-05 | 2025-10 | 2025-11-06 02:57 | 05:10 | KS |   |
| 2025-12-03 | 2025-11 | 2025-12-04 02:52 | 05:22 | KS | Statement email bounced for one owner, resent. |
| 2026-01-06 | 2025-12 | 2026-01-07 03:22 | 05:35 | KS | Step 2 stopped on a bad orifice plate size (R03-044). Fixed and restarted from the failed run, lost about 22 min. |
| 2026-02-04 | 2026-01 | 2026-02-05 03:05 | 05:22 | KS | Normal. |
| 2026-03-04 | 2026-02 | 2026-03-05 02:41 | 05:22 | KS | Short month. |
| 2026-04-03 | 2026-03 | 2026-04-04 03:04 | 05:22 | KS | Normal. Last close before Turkey Creek. |
| 2026-05-05 | 2026-04 | 2026-05-06 05:26 | 06:20 | KS | First close with Turkey Creek Operating (236 runs, route R13). Much slower. Watched it from home, step 3 just crawled. |
| 2026-06-03 | 2026-05 | 2026-06-04 05:39 | 06:41 | KS | Slow again. Statements late to two operators. |
| 2026-07-06 | 2026-06 | 2026-07-07 05:23 | 06:25 | KS | Slow. Started checking exceptions before step 5 was done. |
| 2026-08-05 | 2026-07 | 2026-08-06 05:41 | 06:48 | KS | Slow. Statements went out 06:48, late. Three calls from operators before 8. |

## David\_Singh\_cheaper\_option\_2026-08-11.eml

[Open the file](inputs/David_Singh_cheaper_option_2026-08-11.eml) · email, 3 KB

```
From: David Singh <david@csmeasurement-enid.com>
To: Matthew Luna <matthew@csmeasurement-enid.com>
Cc: Janet Lee <janet@csmeasurement-enid.com>
Date: Tue, 11 Aug 2026 16:47:12 -0500
Subject: Cheaper option for the SQL server

Matthew,

Before we spend 40 grand on a Dell, look at this. I put a Samsung 990 PRO 4TB in the bench PC and ran Microsoft's disk tool on it. 1.65 million IOPS and 13.5 GB a second. Danielle's lab only gets 1.08 million out of eight SAS drives.

Two of these on a PCIe card with mirroring in Windows would be about $850 total. The R730 has open slots. I can have it in over a weekend and we put the whole database on it.

The server is slow because it still has spinning disks. That is all it is.

David

------------------------------------------------------------
PS C:\diskspd> .\diskspd.exe -c2G -b8K -d30 -o32 -t8 -r -w30 C:\test\sql.dat

Command Line: diskspd.exe -c2G -b8K -d30 -o32 -t8 -r -w30 C:\test\sql.dat

Input parameters:

	timespan:   1
	-------------
	duration: 30s
	warm up time: 5s
	cool down time: 0s
	random seed: 0
	path: 'C:\test\sql.dat'
		think time: 0ms
		burst size: 0
		using software cache
		using hardware write cache, writethrough off
		performing mix test (read/write ratio: 70/30)
		block size: 8KiB
		using random I/O (alignment: 8KiB)
		number of outstanding I/O operations per thread: 32
		threads per file: 8
		using I/O Completion Ports
		IO priority: normal

Results for timespan 1:
*******************************************************************************
actual test time:	30.00s
thread count:		8
proc count:		24

Total IO
thread |       bytes     |     I/Os     |    MiB/s   |  I/O per s |  file
------------------------------------------------------------------------------
     0 |   50,734,596,096 |     6,193,188 |   1612.81 |  206439.60 | C:\test\sql.dat (2GiB)
     1 |   50,581,463,040 |     6,174,495 |   1607.94 |  205816.50 | C:\test\sql.dat (2GiB)
     2 |   50,902,179,840 |     6,213,645 |   1618.14 |  207121.50 | C:\test\sql.dat (2GiB)
     3 |   50,466,914,304 |     6,160,512 |   1604.30 |  205350.40 | C:\test\sql.dat (2GiB)
     4 |   50,690,162,688 |     6,187,764 |   1611.40 |  206258.80 | C:\test\sql.dat (2GiB)
     5 |   50,810,421,248 |     6,202,444 |   1615.22 |  206748.13 | C:\test\sql.dat (2GiB)
     6 |   50,377,981,952 |     6,149,656 |   1601.47 |  204988.53 | C:\test\sql.dat (2GiB)
     7 |   50,642,501,632 |     6,181,946 |   1609.88 |  206064.87 | C:\test\sql.dat (2GiB)
------------------------------------------------------------------------------
total:   405,206,220,800 |    49,463,650 |  12881.16 | 1648788.33
```

## FlowDesk\_8.4\_platform\_notes.pdf

[Open the file](inputs/FlowDesk_8.4_platform_notes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
FD84-PLAT rev 6    Halvorsen Measurement Software
Page 1
FlowDesk 8.4 Platform Notes
Halvorsen Measurement Software, Tulsa, OK. Document FD84-PLAT, revision 6, May 2026. Support contact: Evelyn Hamilton,
evelyn.hamilton@halvorsenmeasurement.com
1. Supported platforms
Component
Supported
Database server OS
Windows Server 2019, 2022
Database
SQL Server 2019, 2022. Standard or Enterprise. SQL Server 2025 is planned for
FlowDesk 9.
Application server
Windows Server 2019, 2022
Production databases per site
One. PollWriter, the portal and the close all use the same database.
Virtual machines
Supported
FlowDesk 8.4 is supported through June 2031.
2. How the parts use the database
Unit of work. FlowDesk counts meter runs. A station with two runs is two runs for polling, for the close and for
licensing.
PollWriter runs on the application server. It collects every run each five minutes through a pool of communication
threads. One writer then decodes and stores the results, route by route. Each run produces six history records.
Each record is stored with one call and committed before the next is sent. The store stage must finish before the
next cycle starts. If it does not, the next cycle is delayed, and field devices drop live values they cannot send.
Live values. PollWriter updates dbo.LiveValue for a route inside a transaction on a second connection. The
transaction stays open until the history records for that route are stored, so that a route always shows values from
one cycle.
Portal. The live pages (/live/status, /live/alarms) read dbo.LiveValue for all of the customer's routes. They use the
database default isolation level. Other pages read history tables.
Close. The close is one SQL Agent job with five steps, run in order. Recalculation (AGA 3, AGA 8) is a CLR
assembly inside SQL Server. A close runs in one session and one worker thread. Only one close can run at a time
in a database. A close can be limited to one or more customers with /GROUP; groups then need separate closes.
Step 4 reads HourlyHist and CalcDetail for the last 24 production months of the runs being closed. Step 5 runs on
the application server and reads from the database one item at a time.

--- page 2 of 2 ---
FD84-PLAT rev 6    Halvorsen Measurement Software
Page 2
3. Database options
Option
Status in 8.4
Notes
READ_COMMITTED_SNAP
SHOT
Supported
Default ON for databases created by 8.2 or later. Upgrades leave the
existing setting. Needs a short period with no other connections to
change.
Page compression
Supported
HourlyHist, CalcDetail, RawPoll and EventAudit, closed months only.
These four tables are partitioned by production month. Leave the open
month uncompressed.
Delayed durability
Not supported
FlowDesk relies on full durability when it acknowledges a poll to the
device.
Memory-optimized tables
Not supported
Columnstore indexes
Not supported
On FlowDesk tables.
Log shipping
Supported
Standby must be the same SQL Server major version.
Basic availability group
Supported
One database. Synchronous mode adds to commit time.
Transparent data encryption
Supported
4. Processor results for the close
SQL CPU time for a full close, relative to a Xeon E5-2620 v4. Higher is faster. Measured with normal polling
running beside the close. A close that takes 100 SQL CPU minutes on the E5-2620 v4 takes 50 on a processor
rated 2.00.
Processor
Cores
Relative speed
Xeon E5-2620 v4
8
1.00
Xeon E5-2667 v4
8
1.19
Azure Ebdsv5 (8 vCPU)
4 + HT
1.38
Xeon Silver 4514Y
16
1.42
EPYC 9124
16
1.49
Xeon Gold 6526Y
16
1.66
Xeon Gold 6544Y
16
1.86
Xeon Gold 6534
8
1.92
5. Moving the database to another server
Halvorsen supports a server move when the customer has re-run one closed month on the new server and
compared it with the original. Send the comparison report to support. Allow ten business days from the start of the
test to sign-off. There is no charge. The old server may stay in production until cutover.
6. Known limits
Runs per database: tested to 12,000. Portal users: tested to 400 at one time. PollWriter commit batching is
planned for FlowDesk 9, date not announced.
```

## MEAS-SQL01\_config\_2026-08-10.txt

[Open the file](inputs/MEAS-SQL01_config_2026-08-10.txt) · text, 31 KB

```
MEAS-SQL01 configuration dump
Collected 2026-08-10 08:31 by mluna with cs_collect.ps1
======================================================================

[1] SYSTEM
----------------------------------------------------------------------
Host Name:                 MEAS-SQL01
OS Name:                   Microsoft Windows Server 2022 Standard
OS Version:                10.0.20348 N/A Build 20348
Original Install Date:     3/18/2023, 10:42:07 AM
System Manufacturer:       Dell Inc.
System Model:              PowerEdge R730
Service Tag:               7QK4WM2       (shipped 2017-10-03)
Processor(s):              2 Processor(s) Installed.
                           [01]: Intel(R) Xeon(R) CPU E5-2620 v4 @ 2.10GHz, 8 cores, 16 logical
                           [02]: Intel(R) Xeon(R) CPU E5-2620 v4 @ 2.10GHz, 8 cores, 16 logical
Physical memory:           131,072 MB    (8 x 16 GB RDIMM 2400, A1-A4 on CPU1, B1-B4 on CPU2)
BIOS system profile:       Performance
Windows power plan:        High performance
NIC:                       Broadcom 5720 1GbE x4 (2 teamed)
Virtualization:            none, physical install
Uptime since:              2025-11-16 06:09

PCIe slots in use:         none

[2] NETWORK
----------------------------------------------------------------------
ping MEAS-APP01  (100 packets)   min 0.2 ms  avg 0.31 ms  max 0.9 ms   loss 0%
ping MEAS-NAS01  (100 packets)   min 0.2 ms  avg 0.34 ms  max 1.1 ms   loss 0%
Internet: fixed wireless, 200/40 Mbps, plus LTE failover
Outages logged last 12 months: 2025-10-07 (3h05m), 2026-01-24 ice (7h40m), 2026-05-19 storm (2h20m)

[3] STORAGE CONTROLLER   (perccli64 /c0 show, /c0/vall show all, /c0/bbu show)
----------------------------------------------------------------------
Product Name = PERC H730P Mini
Serial Number = 79R0B2H
FW Package Build = 25.5.9.0001
Cache size = 2048 MB

VD LIST :
=======
-------------------------------------------------------------
DG/VD TYPE  State Access Consist Cache Cac sCC     Size Name
-------------------------------------------------------------
0/0   RAID1 Optl  RW     Yes     RWTD  -   ON  278.875 GB OS
1/1   RAID5 Optl  RW     Yes     RWTD  -   ON    7.639 TB DATA
-------------------------------------------------------------
Cac=CacheCade|Rec=Recovery|OfLn=OffLine|Pdgd=Partially Degraded|Dgrd=Degraded
Optl=Optimal|RO=Read Only|RW=Read Write|B=Blocked|Consist=Consistent|
R=Read Ahead Always|NR=No Read Ahead|WB=WriteBack|
AWB=Always WriteBack|WT=WriteThrough|C=Cached IO|D=Direct IO|sCC=Scheduled Check Consistency

VD1 Properties :
==============
Strip Size = 64 KB
Number of Blocks = 16404971520
Span Depth = 1
Number of Drives Per Span = 8
Write Cache(initial setting) = WriteBack
Disk Cache Policy = Disabled
Encryption = None
Data Protection = None
Active Operations = None
Creation Date = 18-03-2023

PD LIST :
=======
---------------------------------------------------------------------------
EID:Slt DID State DG     Size Intf Med SED PI SeSz Model            Sp
---------------------------------------------------------------------------
64:0     0 Onln   0 278.875 GB SAS  HDD N   N  512B ST300MP0005     U
64:1     1 Onln   0 278.875 GB SAS  HDD N   N  512B ST300MP0005     U
64:2     2 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:3     3 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:4     4 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:5     5 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:6     6 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:7     7 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0099     U
64:8     8 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
64:9     9 Onln   1 1.090 TB SAS  HDD N   N  512B ST1200MM0088     U
---------------------------------------------------------------------------

BBU_Info :
========
---------------------------------------------------------
Model State  RetentionTime Temp Mode MfgDate    Next Learn
---------------------------------------------------------
BBU   Failed 0 hour(s)     38C  -    2017/08/22 None
---------------------------------------------------------

Volumes on VD1:  F: (SQLData, SQLLog, TempDB)   7.64 TB, 5.97 TB free

[4] SQL SERVER
----------------------------------------------------------------------
Microsoft SQL Server 2022 (RTM-CU18) (KB5050771) - 16.0.4185.3 (X64)
Standard Edition (64-bit) on Windows Server 2022 Standard
Instance: default.  Service account: CSMS\svc_sql.  Instant file initialization: enabled
Last start: 2025-11-16 06:12

name                                  value_in_use
max server memory (MB)                112640
min server memory (MB)                0
max degree of parallelism             8
cost threshold for parallelism        50
optimize for ad hoc workloads         1
backup compression default            1
clr enabled                           1
clr strict security                   1
remote admin connections              1
tempdb                                8 data files x 8 GB, 1 log 8 GB

[5] DATABASES   (sys.databases)
----------------------------------------------------------------------
name          compat recovery is_auto_shrink page_verify snapshot_isolation is_rcsi_on delayed_durability query_store
master        160    SIMPLE   0              CHECKSUM    ON                 0          DISABLED           0
model         160    SIMPLE   0              CHECKSUM    OFF                0          DISABLED           0
msdb          160    SIMPLE   0              CHECKSUM    ON                 0          DISABLED           0
tempdb        160    SIMPLE   0              CHECKSUM    OFF                0          DISABLED           0
FLOWDESK      160    FULL     0              CHECKSUM    OFF                0          DISABLED           1
CS_ADMIN      160    SIMPLE   0              CHECKSUM    OFF                0          DISABLED           0

FLOWDESK files: FLOWDESK_1.mdf, FLOWDESK_2.ndf, FLOWDESK_log.ldf 120 GB (214 VLFs, 1 GB growth)

[6] FLOWDESK TABLES   (sizes in MB)
----------------------------------------------------------------------
table                            rows     reserved         data        index
dbo.HourlyHist            116,797,810      163,196      102,814       60,382
dbo.CalcDetail            233,595,620      143,997       90,718       53,279
dbo.RawPoll             1,401,573,720      583,989      367,913      216,075
dbo.EventAudit             97,598,170       76,798       48,383       28,415
dbo.MeterRun                    3,306           14            9            4
dbo.LiveValue                  70,560          212          148           63
dbo.PlateHistory               41,877           61           42           18
dbo.GasAnalysis               166,204          498          348          149
dbo.CloseWork               2,187,360        2,940        2,058          882
dbo.StatementArchive          158,900        3,380        2,366        1,014
dbo.AlarmCurrent                5,210           38           26           11
dbo.PortalUser                    211            1            0            0

Meter-run months held, Jan 2021 to Jul 2026: 159,997
Data compression in use: none

sp_estimate_data_compression_savings, run 2026-08-09
table              type   current_MB   estimated_MB
dbo.HourlyHist     PAGE      163,196       70,174
dbo.CalcDetail     PAGE      143,997       66,238
dbo.RawPoll        PAGE      583,989      239,435
dbo.EventAudit     PAGE       76,798       52,991

Meter runs by customer, 2026-08-10
customer  runs   polling routes
C101       905   R01 R05 R09 R12
C102       452   R02 R07
C103       447   R03 R10
C104       221   R04
C106       229   R06
C107       214   R08
C109       128   R11
C112       105   R11
C118       239   R13

[7] DATABASE SIZE AT MONTH END   (GB used / compressed full backup GB)
----------------------------------------------------------------------
month        used_GB   backup_GB
2025-06      743.5      293.7
2025-07      758.7      299.7
2025-08      773.9      305.7
2025-09      789.2      311.7
2025-10      804.6      317.8
2025-11      820.1      323.9
2025-12      835.7      330.1
2026-01      851.4      336.3
2026-02      867.2      342.5
2026-03      883.0      348.8
2026-04      900.3      355.6
2026-05      917.6      362.4
2026-06      934.9      369.3
2026-07      952.3      376.1

[8] SQL AGENT JOBS
----------------------------------------------------------------------
job                          schedule                        last duration
cs_backup_full               Sun 10:00                       03:38
cs_backup_diff               Mon-Sat 01:00                   00:21
cs_backup_log                hourly on the hour              00:01
cs_checkdb                   Sat 22:00                       06:50
cs_index_maint               Sun 04:55                       02:31
cs_stats_update              daily 03:00                     00:17
cs_close_month_end           3rd business day 22:00          07:41
cs_snapshot                  every 30 min                    00:00
Backups go to \\MEAS-NAS01\sqlbackup. NAS is copied off site nightly.

[9] RESTORE TEST LOG
----------------------------------------------------------------------
2025-03-15  FLOWDESK full+diff+logs from NAS to MEAS-SQL01 as FLOWDESK_RT.   4h 31m   OK
2026-03-14  FLOWDESK full+diff+logs from NAS to MEAS-SQL01 as FLOWDESK_RT.   5h 04m   OK
            Started from a working server. No hardware or OS work in these times.

[10] iDRAC LIFECYCLE LOG   (exported 2026-08-10, newest first, from 2025-09-01)
----------------------------------------------------------------------
2026-08-03 07:45:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-08-03 02:10:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-07-27 07:21:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-07-27 02:14:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-07-24 13:36:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-07-24 13:04:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-07-20 07:28:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-07-20 02:17:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-07-15 17:02:00  Warning        TMP0120  The system inlet temperature is greater than the upper warning threshold.
2026-07-14 16:40:00  Warning        TMP0120  The system inlet temperature is greater than the upper warning threshold.
2026-07-13 07:55:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-07-13 02:16:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-07-06 08:04:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-07-06 02:10:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-07-03 07:13:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-07-03 07:06:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-07-01 13:48:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-07-01 13:24:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-06-29 07:14:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-06-29 02:15:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-06-22 07:56:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-06-22 02:14:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-06-20 10:01:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-06-20 09:50:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-06-15 07:46:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-06-15 02:11:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-06-08 07:32:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-06-08 02:10:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-06-03 02:30:00  Informational  RDU0011  The power supplies are redundant.
2026-06-03 02:29:00  Informational  PSU0800  Power Supply 2: Status = 0x1
2026-06-03 02:15:00  Critical       PSU0003  The power input for power supply 2 is lost.
2026-06-03 02:15:00  Critical       RDU0012  Power supply redundancy is lost.
2026-06-01 07:23:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-06-01 02:16:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-05-30 14:45:00  Informational  USR0032  The session for mluna from 10.20.1.57 using GUI is logged off.
2026-05-30 14:41:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.57 and GUI.
2026-05-29 13:07:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-29 12:37:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-25 12:15:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-25 12:00:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-25 07:17:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-05-25 02:11:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-05-23 13:53:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-23 13:30:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-20 15:13:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-20 14:34:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-19 20:02:00  Informational  RDU0011  The power supplies are redundant.
2026-05-19 20:01:00  Informational  PSU0800  Power Supply 2: Status = 0x1
2026-05-19 19:47:00  Critical       PSU0003  The power input for power supply 2 is lost.
2026-05-19 19:47:00  Critical       RDU0012  Power supply redundancy is lost.
2026-05-19 15:52:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-19 15:31:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-18 09:08:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-05-18 08:38:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-05-18 08:06:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-05-18 02:13:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-05-12 10:04:00  Informational  USR0032  The session for mluna from 10.20.1.57 using GUI is logged off.
2026-05-12 09:35:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.57 and GUI.
2026-05-11 07:17:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-05-11 02:13:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-05-04 07:13:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-05-04 02:14:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-04-27 07:21:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-04-27 02:17:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-04-20 07:56:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-04-20 02:11:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-04-15 14:34:00  Informational  USR0032  The session for mluna from 10.20.1.57 using GUI is logged off.
2026-04-15 14:02:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.57 and GUI.
2026-04-13 07:38:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-04-13 02:15:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-04-12 17:13:00  Informational  USR0032  The session for mluna from 10.20.1.57 using GUI is logged off.
2026-04-12 16:59:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.57 and GUI.
2026-04-11 07:58:00  Critical       BAT1002  The battery on Integrated RAID Controller 1 has failed.
2026-04-11 03:30:00  Informational  BAT1025  A learn cycle started for the battery on Integrated RAID Controller 1.
2026-04-09 11:27:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-04-09 11:06:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-04-06 07:45:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-04-06 02:16:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-03-30 07:31:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-03-30 02:15:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-03-29 09:05:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-03-29 08:34:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-03-23 07:15:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-03-23 02:18:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-03-16 08:04:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-03-16 02:10:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-03-15 12:56:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-03-15 12:53:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-03-09 07:42:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.
2026-03-09 02:15:00  Informational  CTL37    A Patrol Read operation started for Integrated RAID Controller 1.
2026-03-07 13:23:00  Informational  USR0032  The session for mluna from 10.20.1.41 using GUI is logged off.
2026-03-07 13:02:00  Informational  USR0030  Successfully logged in using mluna, from 10.20.1.41 and GUI.
2026-03-02 07:51:00  Informational  CTL38    The Patrol Read operation completed for Integrated RAID Controller 1.

… (the rest is in the original file)
```

## Performance\_targets\_2026-2029.docx

[Open the file](inputs/Performance_targets_2026-2029.docx) · Word document, 37 KB

#### Database performance targets, 2026 to 2029

Janet Lee and Keisha Stevens, August 12, 2026. Agreed with Earl.

##### What the system has to do

| Area              | Target                                                                                       | Where it comes from                                                                                                                                 |
|-------------------|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Month-end close   | Starts 10:00 p.m. on the third business day. All five steps finished by 4:00 a.m.            | Edits are open until 10:00 p.m. Statements are due at 6:00 a.m. Keisha needs two hours for exceptions. All customer agreements have the same dates. |
| Polling           | Store stage of every five-minute cycle finished within 240 seconds                           | FlowDesk needs under 300. We want room for a bad cycle.                                                                                             |
| Portal live pages | 95% of requests within 2 seconds for each customer, 7 a.m. to 6 p.m. on business days        | Customer agreements                                                                                                                                 |
| Recovery          | Back in service within 4 hours of a database server failure, 15 minutes of data lost at most | Customer agreements                                                                                                                                 |

##### How long it has to last

Through the close for December 2029 production. FlowDesk stays until at least then. We do not want to buy another database server before 2030.

##### Growth to plan for

- Customers we have today: 2,940 meter runs in July 2026. Plan on 6% a year, compounded, from there.

- Black Bear Creek: see the agreement. Live on October 1, 2026.

- Nothing is purged in this period.

##### Money

- Up to \$40,000 this calendar year for everything: hardware, licences, tax, labor from outside.

- Up to \$500 a month of new recurring cost.

- Earl will not finance it and will not go over.

##### What stays as it is

MEAS-APP01 (bought 2024), the NAS, the switch and the UPS. The rack has 9U free. The UPS can take one more server of about 600 W.

## Plainsline\_hosting\_proposal\_PH-2291.pdf

[Open the file](inputs/Plainsline_hosting_proposal_PH-2291.pdf) · PDF, 4 KB

```
Plainsline Hosting    PH-2291    August 6, 2026
Page 1
Plainsline Hosting
1 West Third Street, Suite 900, Tulsa, OK 74103
Hosted SQL Server for Cherokee Strip Measurement Services
Reference PH-2291, August 6, 2026. Prepared by Luis Lewis.
Summary
We propose moving the FLOWDESK database to a virtual machine in Azure South Central US, managed by Plainsline.
You stop buying servers, storage grows when you need it, and backups are copied to a second region. FlowDesk,
PollWriter and your desktops stay in Enid and connect to the new server over a site-to-site VPN.
What you get
Item
Detail
Virtual machine
E8bds v5, 8 vCPU, 64 GB memory
Data and log
Premium SSD v2, 4 TB, 20,000 IOPS, 600 MB/s
SQL Server
2022 Standard, 8 vCPU
Backup
Full weekly, differential nightly, log every 15 minutes, second region
Management
Patching, monitoring, 8 to 6 help desk
Proof of concept, July 27 to 29
We restored your July 26 backup and ran connection and storage tests from your office.
Test
Result
SELECT COUNT over HourlyHist, one month, cold cache
3.8 s (MEAS-SQL01: 9.6 s)
64K random read, QD 8
590 MB/s
8K sequential write, QD 1, average latency
1.3 ms
Round trip, Enid office to VM over VPN, 5,000 packets
average 21.4 ms, 95th percentile 29 ms, loss 0.1%
Portal page /volumes/daily, 200 requests
median 0.7 s
The month-end close was not run in the proof of concept. From the query test we expect it to take less than half the
present time.
Price
Monthly charge
With Azure Hybrid Benefit
Licence included
Compute, Windows
$612
$612
SQL Server Standard, 8 vCPU
$0
$584
Storage
$438
$438
Backup and second region
$146
$146
Management
$295
$295
Total per month
$1,491
$2,075
One-time migration and VPN setup: $4,800. Minimum term 36 months. Azure Hybrid Benefit applies your existing SQL
Server core licences to the hosted server, subject to Microsoft terms. Prices are held through September 15, 2026.
Luis Lewis
luis.lewis@plainslinehosting.com
```

## poll\_cycles\_and\_host\_0803-0809.csv

[Open the file](inputs/poll_cycles_and_host_0803-0809.csv) · CSV table, 109 KB

| cycle\_start | runs\_polled | records\_stored | log\_flushes | store\_sec | overrun | host\_cpu\_pct | page\_life\_expectancy | batch\_requests\_sec |
|---|---|---|---|---|---|---|---|---|
| 2026-08-03 00:00 | 2938 | 17622 | 17622 | 298.6 |   | 5.6 | 3986 | 119 |
| 2026-08-03 00:05 | 2938 | 17616 | 17616 | 282.6 |   | 5.0 | 4182 | 131 |
| 2026-08-03 00:10 | 2938 | 17622 | 17622 | 286.9 |   | 4.8 | 5375 | 126 |
| 2026-08-03 00:15 | 2938 | 17627 | 17627 | 289.6 |   | 4.4 | 5077 | 113 |
| 2026-08-03 00:20 | 2938 | 17625 | 17625 | 283.3 |   | 5.5 | 5367 | 113 |
| 2026-08-03 00:25 | 2938 | 17625 | 17625 | 290.9 |   | 5.7 | 4637 | 110 |
| 2026-08-03 00:30 | 2938 | 17625 | 17625 | 294.0 |   | 4.1 | 5382 | 127 |
| 2026-08-03 00:35 | 2938 | 17625 | 17625 | 288.1 |   | 5.3 | 5052 | 126 |
| 2026-08-03 00:40 | 2938 | 17628 | 17628 | 297.3 |   | 4.3 | 5077 | 122 |
| 2026-08-03 00:45 | 2938 | 17623 | 17623 | 273.8 |   | 5.1 | 5373 | 109 |
| 2026-08-03 00:50 | 2938 | 17627 | 17627 | 287.4 |   | 4.5 | 5091 | 125 |
| 2026-08-03 00:55 | 2938 | 17625 | 17625 | 280.0 |   | 3.6 | 5847 | 130 |
| 2026-08-03 01:00 | 2938 | 17619 | 17619 | 278.4 |   | 6.4 | 5807 | 119 |
| 2026-08-03 01:05 | 2938 | 17619 | 17619 | 277.7 |   | 6.2 | 5634 | 114 |
| 2026-08-03 01:10 | 2938 | 17616 | 17616 | 286.4 |   | 5.1 | 4342 | 122 |
| 2026-08-03 01:15 | 2938 | 17624 | 17624 | 283.1 |   | 5.3 | 4337 | 107 |
| 2026-08-03 01:20 | 2938 | 17622 | 17622 | 275.2 |   | 5.2 | 6153 | 131 |
| 2026-08-03 01:25 | 2938 | 17622 | 17622 | 281.2 |   | 5.0 | 4624 | 115 |
| 2026-08-03 01:30 | 2938 | 17626 | 17626 | 279.3 |   | 4.8 | 4841 | 132 |
| 2026-08-03 01:35 | 2938 | 17619 | 17619 | 270.0 |   | 5.1 | 4859 | 113 |
| 2026-08-03 01:40 | 2938 | 17616 | 17616 | 288.9 |   | 5.4 | 4418 | 94 |
| 2026-08-03 01:45 | 2938 | 17623 | 17623 | 283.1 |   | 5.1 | 5680 | 121 |
| 2026-08-03 01:50 | 2938 | 17620 | 17620 | 287.7 |   | 4.4 | 4663 | 116 |
| 2026-08-03 01:55 | 2938 | 17618 | 17618 | 275.9 |   | 4.9 | 4581 | 126 |
| 2026-08-03 02:00 | 2938 | 17615 | 17615 | 289.1 |   | 4.6 | 5166 | 120 |
| 2026-08-03 02:05 | 2938 | 17622 | 17622 | 284.9 |   | 4.8 | 5365 | 123 |
| 2026-08-03 02:10 | 2938 | 17622 | 17622 | 279.2 |   | 4.2 | 5711 | 114 |
| 2026-08-03 02:15 | 2938 | 17619 | 17619 | 280.9 |   | 5.1 | 6194 | 105 |
| 2026-08-03 02:20 | 2938 | 17622 | 17622 | 290.7 |   | 5.7 | 5304 | 118 |
| 2026-08-03 02:25 | 2938 | 17625 | 17625 | 279.9 |   | 5.0 | 5736 | 107 |
| 2026-08-03 02:30 | 2938 | 17618 | 17618 | 305.9 | Y | 4.8 | 5050 | 125 |
| 2026-08-03 02:35 | 2938 | 17617 | 17617 | 278.3 |   | 5.2 | 4764 | 120 |
| 2026-08-03 02:40 | 2938 | 17622 | 17622 | 280.8 |   | 4.5 | 5254 | 130 |
| 2026-08-03 02:45 | 2938 | 17615 | 17615 | 298.4 |   | 4.8 | 6365 | 118 |
| 2026-08-03 02:50 | 2938 | 17618 | 17618 | 285.7 |   | 5.4 | 4900 | 121 |
| 2026-08-03 02:55 | 2938 | 17618 | 17618 | 286.5 |   | 4.8 | 4854 | 132 |
| 2026-08-03 03:00 | 2938 | 17619 | 17619 | 280.8 |   | 5.1 | 5356 | 124 |
| 2026-08-03 03:05 | 2938 | 17628 | 17628 | 290.8 |   | 4.3 | 4526 | 102 |
| 2026-08-03 03:10 | 2938 | 17619 | 17619 | 279.4 |   | 4.3 | 5265 | 127 |
| 2026-08-03 03:15 | 2938 | 17616 | 17616 | 286.3 |   | 5.6 | 5410 | 138 |
| 2026-08-03 03:20 | 2938 | 17616 | 17616 | 280.9 |   | 5.2 | 4805 | 111 |
| 2026-08-03 03:25 | 2938 | 17628 | 17628 | 284.9 |   | 5.3 | 4677 | 123 |
| 2026-08-03 03:30 | 2938 | 17617 | 17617 | 295.9 |   | 5.0 | 4694 | 117 |
| 2026-08-03 03:35 | 2938 | 17615 | 17615 | 282.4 |   | 5.7 | 5033 | 108 |
| 2026-08-03 03:40 | 2938 | 17626 | 17626 | 288.9 |   | 5.0 | 4047 | 109 |
| 2026-08-03 03:45 | 2938 | 17627 | 17627 | 285.4 |   | 4.4 | 4842 | 108 |
| 2026-08-03 03:50 | 2938 | 17622 | 17622 | 268.3 |   | 4.4 | 4731 | 128 |
| 2026-08-03 03:55 | 2938 | 17626 | 17626 | 283.3 |   | 5.2 | 5188 | 118 |
| 2026-08-03 04:00 | 2938 | 17624 | 17624 | 284.6 |   | 5.6 | 5658 | 128 |
| 2026-08-03 04:05 | 2938 | 17626 | 17626 | 289.5 |   | 5.0 | 5127 | 126 |
| 2026-08-03 04:10 | 2938 | 17625 | 17625 | 291.8 |   | 4.4 | 4888 | 126 |
| 2026-08-03 04:15 | 2938 | 17618 | 17618 | 282.8 |   | 5.1 | 6112 | 108 |
| 2026-08-03 04:20 | 2938 | 17625 | 17625 | 283.1 |   | 5.5 | 4611 | 137 |
| 2026-08-03 04:25 | 2938 | 17619 | 17619 | 281.6 |   | 5.6 | 5310 | 146 |
| 2026-08-03 04:30 | 2938 | 17627 | 17627 | 287.4 |   | 4.6 | 6185 | 128 |
| 2026-08-03 04:35 | 2938 | 17619 | 17619 | 281.5 |   | 4.9 | 4588 | 116 |
| 2026-08-03 04:40 | 2938 | 17628 | 17628 | 280.8 |   | 4.3 | 5815 | 112 |
| 2026-08-03 04:45 | 2938 | 17626 | 17626 | 282.4 |   | 5.3 | 4753 | 126 |
| 2026-08-03 04:50 | 2938 | 17628 | 17628 | 283.6 |   | 4.6 | 4913 | 115 |

… (1,957 more rows in the original file)

## portal\_requests\_0803-0807.csv

[Open the file](inputs/portal_requests_0803-0807.csv) · CSV table, 1.2 MB

| request\_time | customer | page | http\_status | elapsed\_ms | sql\_elapsed\_ms | sql\_cpu\_ms | logical\_reads | physical\_reads |
|---|---|---|---|---|---|---|---|---|
| 2026-08-03 07:00:14 | C103 | /trend/run | 200 | 777 | 302 | 269 | 25767 | 11 |
| 2026-08-03 07:00:21 | C109 | /live/status | 200 | 407 | 72 | 68 | 1910 | 0 |
| 2026-08-03 07:00:24 | C103 | /live/status | 200 | 369 | 120 | 56 | 2141 | 40 |
| 2026-08-03 07:00:31 | C102 | /live/status | 200 | 15884 | 15583 | 54 | 1798 | 0 |
| 2026-08-03 07:00:41 | C103 | /trend/run | 200 | 538 | 158 | 92 | 20761 | 40 |
| 2026-08-03 07:01:16 | C101 | /trend/run | 200 | 1987 | 243 | 229 | 17212 | 0 |
| 2026-08-03 07:01:36 | C107 | /volumes/daily | 200 | 683 | 142 | 119 | 4691 | 11 |
| 2026-08-03 07:01:53 | C101 | /volumes/daily | 200 | 389 | 65 | 61 | 5125 | 0 |
| 2026-08-03 07:01:55 | C109 | /live/alarms | 200 | 316 | 52 | 49 | 1084 | 0 |
| 2026-08-03 07:01:56 | C106 | /volumes/daily | 200 | 646 | 92 | 71 | 4703 | 11 |
| 2026-08-03 07:02:08 | C101 | /statements/pdf | 200 | 869 | 175 | 165 | 5764 | 0 |
| 2026-08-03 07:02:09 | C101 | /volumes/daily | 200 | 347 | 71 | 67 | 5411 | 0 |
| 2026-08-03 07:02:19 | C101 | /volumes/daily | 200 | 355 | 131 | 123 | 5471 | 0 |
| 2026-08-03 07:02:31 | C112 | /live/status | 200 | 413 | 82 | 78 | 2272 | 0 |
| 2026-08-03 07:02:31 | C118 | /volumes/daily | 200 | 455 | 101 | 91 | 6072 | 3 |
| 2026-08-03 07:02:50 | C101 | /volumes/daily | 200 | 685 | 141 | 129 | 4575 | 3 |
| 2026-08-03 07:02:57 | C102 | /live/status | 200 | 493 | 74 | 70 | 2000 | 0 |
| 2026-08-03 07:03:20 | C101 | /live/status | 200 | 3272 | 2988 | 27 | 1912 | 0 |
| 2026-08-03 07:03:25 | C106 | /volumes/daily | 200 | 663 | 80 | 75 | 5071 | 0 |
| 2026-08-03 07:03:43 | C102 | /live/alarms | 200 | 200 | 53 | 35 | 1704 | 11 |
| 2026-08-03 07:03:47 | C101 | /live/status | 200 | 350 | 71 | 63 | 2253 | 3 |
| 2026-08-03 07:03:52 | C102 | /live/status | 200 | 277 | 74 | 70 | 2170 | 0 |
| 2026-08-03 07:04:15 | C109 | /volumes/daily | 200 | 573 | 42 | 40 | 8655 | 0 |
| 2026-08-03 07:04:32 | C101 | /live/status | 200 | 294 | 47 | 44 | 1772 | 0 |
| 2026-08-03 07:04:36 | C118 | /volumes/daily | 200 | 503 | 110 | 104 | 4391 | 0 |
| 2026-08-03 07:04:39 | C106 | /live/alarms | 200 | 265 | 94 | 32 | 1605 | 40 |
| 2026-08-03 07:04:52 | C101 | /live/alarms | 200 | 298 | 77 | 57 | 1146 | 11 |
| 2026-08-03 07:04:57 | C101 | /trend/run | 200 | 963 | 340 | 321 | 17406 | 0 |
| 2026-08-03 07:05:00 | C101 | /volumes/daily | 200 | 435 | 73 | 69 | 7200 | 0 |
| 2026-08-03 07:05:07 | C102 | /trend/run | 200 | 1368 | 270 | 239 | 20506 | 11 |
| 2026-08-03 07:05:14 | C102 | /live/status | 200 | 471 | 85 | 76 | 2818 | 3 |
| 2026-08-03 07:05:20 | C102 | /volumes/daily | 200 | 540 | 102 | 92 | 5168 | 3 |
| 2026-08-03 07:05:21 | C101 | /live/alarms | 200 | 3647 | 3438 | 64 | 949 | 11 |
| 2026-08-03 07:05:25 | C101 | /statements/pdf | 200 | 625 | 134 | 126 | 13141 | 0 |
| 2026-08-03 07:05:41 | C109 | /volumes/daily | 200 | 570 | 136 | 72 | 3810 | 40 |
| 2026-08-03 07:05:50 | C101 | /live/status | 200 | 200 | 93 | 84 | 1915 | 3 |
| 2026-08-03 07:05:59 | C101 | /live/alarms | 200 | 374 | 53 | 50 | 969 | 0 |
| 2026-08-03 07:06:02 | C106 | /volumes/daily | 200 | 456 | 131 | 108 | 5175 | 11 |
| 2026-08-03 07:06:04 | C101 | /trend/run | 200 | 894 | 197 | 170 | 23768 | 11 |
| 2026-08-03 07:06:27 | C101 | /live/status | 200 | 252 | 60 | 57 | 1740 | 0 |
| 2026-08-03 07:06:29 | C118 | /live/status | 200 | 393 | 124 | 61 | 2208 | 40 |
| 2026-08-03 07:06:37 | C101 | /live/status | 200 | 14511 | 14326 | 49 | 2107 | 0 |
| 2026-08-03 07:06:56 | C103 | /trend/run | 200 | 1197 | 288 | 272 | 19846 | 0 |
| 2026-08-03 07:06:58 | C118 | /live/status | 200 | 457 | 55 | 36 | 1651 | 11 |
| 2026-08-03 07:07:00 | C104 | /live/status | 200 | 400 | 76 | 56 | 1378 | 11 |
| 2026-08-03 07:07:19 | C104 | /volumes/daily | 200 | 496 | 129 | 117 | 5549 | 3 |
| 2026-08-03 07:07:21 | C101 | /live/status | 200 | 295 | 69 | 65 | 2176 | 0 |
| 2026-08-03 07:07:22 | C103 | /statements/pdf | 200 | 790 | 148 | 140 | 6227 | 0 |
| 2026-08-03 07:07:26 | C101 | /live/status | 200 | 408 | 104 | 41 | 1447 | 40 |
| 2026-08-03 07:07:40 | C102 | /live/status | 200 | 282 | 46 | 43 | 2030 | 0 |
| 2026-08-03 07:07:40 | C104 | /live/status | 200 | 281 | 54 | 46 | 2257 | 3 |
| 2026-08-03 07:07:51 | C104 | /live/status | 200 | 338 | 85 | 80 | 1795 | 0 |
| 2026-08-03 07:08:11 | C106 | /volumes/daily | 200 | 570 | 117 | 110 | 4543 | 0 |
| 2026-08-03 07:08:12 | C104 | /trend/run | 200 | 1245 | 421 | 340 | 25140 | 40 |
| 2026-08-03 07:08:32 | C101 | /live/status | 200 | 435 | 48 | 45 | 2715 | 0 |
| 2026-08-03 07:08:43 | C103 | /trend/run | 200 | 993 | 343 | 324 | 18685 | 0 |
| 2026-08-03 07:08:44 | C102 | /live/alarms | 200 | 360 | 100 | 79 | 1280 | 11 |
| 2026-08-03 07:08:58 | C104 | /live/alarms | 200 | 292 | 100 | 38 | 1115 | 40 |
| 2026-08-03 07:09:28 | C101 | /trend/run | 200 | 665 | 251 | 237 | 28402 | 0 |

… (20,234 more rows in the original file)

## sql\_snapshots\_0803-0810.xlsx

[Open the file](inputs/sql_snapshots_0803-0810.xlsx) · Excel workbook, 399 KB

**Sheet: About**

- MEAS-SQL01 snapshots, taken every 30 minutes by the SQL Agent job cs\_snapshot
- Period 2026-08-03 00:00 to 2026-08-10 00:00. Instance last restarted 2025-11-16 06:12.
- Sheet waits: sys.dm\_os\_wait\_stats (times in ms).
- Sheet files: sys.dm\_io\_virtual\_file\_stats (stalls in ms). The eight tempdb data files are added together.
- Values are as read from the DMV at snapshot\_time.

**Sheet: waits**

| snapshot\_time | wait\_type | waiting\_tasks\_count | wait\_time\_ms | signal\_wait\_time\_ms |
|---|---|---|---|---|
| 2026-08-03 | ASYNC\_NETWORK\_IO | 29007423 | 102455289 | 5122764 |
| 2026-08-03 | BACKUPIO | 9001980 | 332142029 | 0 |
| 2026-08-03 | CHECKPOINT\_QUEUE | 375812 | 22548733743 | 0 |
| 2026-08-03 | CMEMTHREAD | 392362 | 114524 | 57262 |
| 2026-08-03 | CXCONSUMER | 151421626 | 3318442904 | 66368858 |
| 2026-08-03 | CXPACKET | 298182581 | 9735610192 | 292068305 |
| 2026-08-03 | DIRTY\_PAGE\_POLL | 224213520 | 22930928241 | 0 |
| 2026-08-03 | HADR\_FILESTREAM\_IOMGR\_IOCOMPLETION | 45037479 | 22518739625 | 0 |
| 2026-08-03 | IO\_COMPLETION | 22347051 | 352813133 | 0 |
| 2026-08-03 | LATCH\_EX | 65094453 | 430594864 | 21529743 |
| 2026-08-03 | LAZYWRITER\_SLEEP | 23205083 | 23205083328 | 0 |
| 2026-08-03 | LCK\_M\_IS | 7894 | 7787068 | 0 |
| 2026-08-03 | LCK\_M\_S | 55482 | 499252150 | 0 |
| 2026-08-03 | LCK\_M\_U | 48935 | 9281800 | 0 |
| 2026-08-03 | LCK\_M\_X | 30631 | 5385181 | 0 |
| 2026-08-03 | MEMORY\_ALLOCATION\_EXT | 1782750324 | 5328670 | 0 |
| 2026-08-03 | PAGEIOLATCH\_EX | 23644066 | 311733123 | 3117331 |
| 2026-08-03 | PAGEIOLATCH\_SH | 767749619 | 8483377048 | 84833770 |
| 2026-08-03 | PAGELATCH\_EX | 32656957 | 4237421 | 1271226 |
| 2026-08-03 | PAGELATCH\_SH | 25280668 | 3083994 | 925198 |
| 2026-08-03 | PREEMPTIVE\_OS\_WRITEFILE | 220554 | 5914039 | 0 |
| 2026-08-03 | RESOURCE\_SEMAPHORE | 0 | 0 | 0 |
| 2026-08-03 | SOS\_SCHEDULER\_YIELD | 713404821 | 198857250 | 194880105 |
| 2026-08-03 | SQLTRACE\_INCREMENTAL\_FLUSH\_SLEEP | 5660489 | 22641959961 | 0 |
| 2026-08-03 | THREADPOOL | 0 | 0 | 0 |
| 2026-08-03 | WRITELOG | 1285027406 | 6681300341 | 133626006 |
| 2026-08-03 | XE\_TIMER\_EVENT | 4541475 | 22707375239 | 0 |
| 2026-08-03 00:30 | ASYNC\_NETWORK\_IO | 29008132 | 102465428 | 5123271 |
| 2026-08-03 00:30 | BACKUPIO | 9002680 | 332163029 | 0 |
| 2026-08-03 00:30 | CHECKPOINT\_QUEUE | 375842 | 22550533743 | 0 |
| 2026-08-03 00:30 | CMEMTHREAD | 392392 | 114539 | 57269 |
| 2026-08-03 00:30 | CXCONSUMER | 151421848 | 3318448984 | 66368979 |
| 2026-08-03 00:30 | CXPACKET | 298182681 | 9735612692 | 292068380 |
| 2026-08-03 00:30 | DIRTY\_PAGE\_POLL | 224231120 | 22932728241 | 0 |
| 2026-08-03 00:30 | HADR\_FILESTREAM\_IOMGR\_IOCOMPLETION | 45041079 | 22520539625 | 0 |
| 2026-08-03 00:30 | IO\_COMPLETION | 22347155 | 352817218 | 0 |
| 2026-08-03 00:30 | LATCH\_EX | 65094668 | 430595172 | 21529758 |
| 2026-08-03 00:30 | LAZYWRITER\_SLEEP | 23206883 | 23206883328 | 0 |
| 2026-08-03 00:30 | LCK\_M\_IS | 7894 | 7787068 | 0 |
| 2026-08-03 00:30 | LCK\_M\_S | 55482 | 499252150 | 0 |
| 2026-08-03 00:30 | LCK\_M\_U | 48941 | 9282792 | 0 |
| 2026-08-03 00:30 | LCK\_M\_X | 30635 | 5385935 | 0 |
| 2026-08-03 00:30 | MEMORY\_ALLOCATION\_EXT | 1782919008 | 5328989 | 0 |
| 2026-08-03 00:30 | PAGEIOLATCH\_EX | 23644563 | 311737646 | 3117376 |
| 2026-08-03 00:30 | PAGEIOLATCH\_SH | 767751653 | 8483400439 | 84834004 |
| 2026-08-03 00:30 | PAGELATCH\_EX | 32659578 | 4237662 | 1271298 |
| 2026-08-03 00:30 | PAGELATCH\_SH | 25281815 | 3084135 | 925240 |
| 2026-08-03 00:30 | PREEMPTIVE\_OS\_WRITEFILE | 220578 | 5914441 | 0 |
| 2026-08-03 00:30 | RESOURCE\_SEMAPHORE | 0 | 0 | 0 |
| 2026-08-03 00:30 | SOS\_SCHEDULER\_YIELD | 713432129 | 198861312 | 194884086 |
| 2026-08-03 00:30 | SQLTRACE\_INCREMENTAL\_FLUSH\_SLEEP | 5660939 | 22643759961 | 0 |
| 2026-08-03 00:30 | THREADPOOL | 0 | 0 | 0 |
| 2026-08-03 00:30 | WRITELOG | 1285133506 | 6682477538 | 133643664 |
| 2026-08-03 00:30 | XE\_TIMER\_EVENT | 4541835 | 22709175239 | 0 |
| 2026-08-03 01:00 | ASYNC\_NETWORK\_IO | 29009142 | 102476258 | 5123812 |
| 2026-08-03 01:00 | BACKUPIO | 9002680 | 332163029 | 0 |
| 2026-08-03 01:00 | CHECKPOINT\_QUEUE | 375872 | 22552333743 | 0 |
| 2026-08-03 01:00 | CMEMTHREAD | 392406 | 114551 | 57275 |
| 2026-08-03 01:00 | CXCONSUMER | 151422090 | 3318451888 | 66369037 |

… (9,040 more rows in the original file)

**Sheet: files**

| snapshot\_time | file | path | num\_of\_reads | num\_of\_bytes\_read | io\_stall\_read\_ms | num\_of\_writes | num\_of\_bytes\_written | io\_stall\_write\_ms |
|---|---|---|---|---|---|---|---|---|
| 2026-08-03 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514218334 | 52233496704315 | 6598321905 | 105348840 | 2212325643346 | 2111557763 |
| 2026-08-03 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404028691 | 41040604553390 | 5184395782 | 82597821 | 1734554255797 | 1651850024 |
| 2026-08-03 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272054 | 999936000000 | 13124160 | 1285027406 | 7838667182132 | 6581080836 |
| 2026-08-03 | tempdev (8 files) | F:\\TempDB\\ | 70680372 | 4263120000000 | 979276570 | 76241065 | 4536168000000 | 1461902712 |
| 2026-08-03 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641115 | 67211472000 | 19003248 |
| 2026-08-03 00:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514219473 | 52233506955675 | 6598334890 | 105356414 | 2212484709106 | 2111687169 |
| 2026-08-03 00:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404029586 | 41040612608030 | 5184405985 | 82602787 | 1734658547677 | 1651947873 |
| 2026-08-03 00:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272243 | 1000096000000 | 13126260 | 1285133506 | 7839314392132 | 6582240375 |
| 2026-08-03 00:30 | tempdev (8 files) | F:\\TempDB\\ | 70680999 | 4263170000000 | 979280662 | 76241445 | 4536228000000 | 1461914117 |
| 2026-08-03 00:30 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641241 | 67217832000 | 19005539 |
| 2026-08-03 01:00 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514220498 | 52233516183915 | 6598346579 | 105363312 | 2212629557026 | 2111830145 |
| 2026-08-03 01:00 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404030391 | 41040619858790 | 5184415169 | 82606845 | 1734743749717 | 1652030827 |
| 2026-08-03 01:00 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272251 | 1000096000000 | 13126260 | 1285239434 | 7839960552932 | 6583382768 |
| 2026-08-03 01:00 | tempdev (8 files) | F:\\TempDB\\ | 70681845 | 4263220000000 | 979286676 | 76242112 | 4536248000000 | 1461921349 |
| 2026-08-03 01:00 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641419 | 67225712000 | 19006735 |
| 2026-08-03 01:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514221191 | 52233522423435 | 6598354482 | 105369565 | 2212760869186 | 2111971031 |
| 2026-08-03 01:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404030936 | 41040624761270 | 5184421379 | 82612893 | 1734870753517 | 1652145601 |
| 2026-08-03 01:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272448 | 1000256000000 | 13128360 | 1285345406 | 7840606982132 | 6584477563 |
| 2026-08-03 01:30 | tempdev (8 files) | F:\\TempDB\\ | 70682323 | 4263250000000 | 979293841 | 76243123 | 4536258000000 | 1461931832 |
| 2026-08-03 01:30 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641494 | 67229592000 | 19009018 |
| 2026-08-03 02:00 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514222570 | 52233534831915 | 6598370200 | 105374988 | 2212874764786 | 2112064893 |
| 2026-08-03 02:00 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404032019 | 41040634510790 | 5184433728 | 82617938 | 1734976708597 | 1652253646 |
| 2026-08-03 02:00 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272465 | 1000256000000 | 13128360 | 1285451386 | 7841253460132 | 6585595215 |
| 2026-08-03 02:00 | tempdev (8 files) | F:\\TempDB\\ | 70683036 | 4263290000000 | 979301064 | 76243764 | 4536298000000 | 1461942757 |
| 2026-08-03 02:00 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641638 | 67235992000 | 19009668 |
| 2026-08-03 02:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514223649 | 52233544538955 | 6598382495 | 105380341 | 2212987178626 | 2112159460 |
| 2026-08-03 02:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404032867 | 41040642137750 | 5184443389 | 82623733 | 1735098399397 | 1652382430 |
| 2026-08-03 02:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272639 | 1000416000000 | 13130460 | 1285557354 | 7841899864932 | 6586701720 |
| 2026-08-03 02:30 | tempdev (8 files) | F:\\TempDB\\ | 70683894 | 4263310000000 | 979305678 | 76244462 | 4536328000000 | 1461953314 |
| 2026-08-03 02:30 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641740 | 67242272000 | 19011067 |
| 2026-08-03 03:00 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514224565 | 52233552784395 | 6598392940 | 105388143 | 2213151007186 | 2112308863 |
| 2026-08-03 03:00 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404033586 | 41040648616310 | 5184451595 | 82628071 | 1735189505797 | 1652457188 |
| 2026-08-03 03:00 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272646 | 1000416000000 | 13130460 | 1285663456 | 7842547087132 | 6587832038 |
| 2026-08-03 03:00 | tempdev (8 files) | F:\\TempDB\\ | 70684613 | 4263330000000 | 979310926 | 76245418 | 4536388000000 | 1461969286 |
| 2026-08-03 03:00 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641868 | 67249272000 | 19012084 |
| 2026-08-03 03:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514225506 | 52233561256635 | 6598403671 | 105393299 | 2213259281506 | 2112398837 |
| 2026-08-03 03:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404034326 | 41040655273070 | 5184460027 | 82633376 | 1735300903237 | 1652571788 |
| 2026-08-03 03:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272827 | 1000576000000 | 13132560 | 1285769439 | 7843193583432 | 6588942985 |
| 2026-08-03 03:30 | tempdev (8 files) | F:\\TempDB\\ | 70684928 | 4263380000000 | 979318393 | 76246506 | 4536418000000 | 1461978413 |
| 2026-08-03 03:30 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1641964 | 67252672000 | 19013365 |
| 2026-08-03 04:00 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514226327 | 52233568645275 | 6598413030 | 105400449 | 2213409433186 | 2112558693 |
| 2026-08-03 04:00 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404034971 | 41040661078430 | 5184467381 | 82637595 | 1735389505597 | 1652644687 |
| 2026-08-03 04:00 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1272862 | 1000576000000 | 13132560 | 1285875556 | 7843840897132 | 6590073357 |
| 2026-08-03 04:00 | tempdev (8 files) | F:\\TempDB\\ | 70685271 | 4263410000000 | 979325742 | 76246982 | 4536448000000 | 1461983279 |
| 2026-08-03 04:00 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1642144 | 67258632000 | 19014814 |
| 2026-08-03 04:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514227216 | 52233576643755 | 6598423161 | 105408258 | 2213573438146 | 2112715869 |
| 2026-08-03 04:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404035669 | 41040667362950 | 5184475341 | 82642118 | 1735484483557 | 1652740956 |
| 2026-08-03 04:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1273055 | 1000736000000 | 13134660 | 1285981588 | 7844487692332 | 6591204241 |
| 2026-08-03 04:30 | tempdev (8 files) | F:\\TempDB\\ | 70685690 | 4263450000000 | 979332656 | 76248154 | 4536498000000 | 1461997511 |
| 2026-08-03 04:30 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1642332 | 67265512000 | 19016906 |
| 2026-08-03 05:00 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514227909 | 52233582878235 | 6598431059 | 105415165 | 2213718485986 | 2112866401 |
| 2026-08-03 05:00 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404036214 | 41040672261470 | 5184481546 | 82648044 | 1735608927877 | 1652848832 |
| 2026-08-03 05:00 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1273057 | 1000736000000 | 13134660 | 1286087582 | 7845134255732 | 6592298602 |
| 2026-08-03 05:00 | tempdev (8 files) | F:\\TempDB\\ | 70686094 | 4263480000000 | 979335771 | 76248561 | 4536548000000 | 1462003347 |
| 2026-08-03 05:00 | templog | F:\\TempDB\\templog.ldf | 0 | 0 | 0 | 1642517 | 67270432000 | 19018077 |
| 2026-08-03 05:30 | FLOWDESK\_data1 | F:\\SQLData\\FLOWDESK\_1.mdf | 514229296 | 52233595367355 | 6598446878 | 105420249 | 2213825231506 | 2112956326 |
| 2026-08-03 05:30 | FLOWDESK\_data2 | F:\\SQLData\\FLOWDESK\_2.ndf | 404037304 | 41040682074350 | 5184493976 | 82652587 | 1735704340117 | 1652933163 |
| 2026-08-03 05:30 | FLOWDESK\_log | F:\\SQLLog\\FLOWDESK\_log.ldf | 1273243 | 1000896000000 | 13136760 | 1286193522 | 7845780489732 | 6593420562 |
| 2026-08-03 05:30 | tempdev (8 files) | F:\\TempDB\\ | 70686873 | 4263530000000 | 979338914 | 76249370 | 4536568000000 | 1462008400 |

… (1,626 more rows in the original file)
