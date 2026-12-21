# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DP-2026-0391\_hosting\_proposal.pdf

[Open the file](inputs/DP-2026-0391_hosting_proposal.pdf) · PDF, 4 KB

```
Deltapoint Data Centers  |  Proposal DP-2026-0391  |  July 9, 2026
Page 1
Deltapoint Data Centers
Highland Colony Parkway, Ridgeland, MS 39157 | 601-555-0176
Hosting proposal DP-2026-0391
Date
July 9, 2026, open for acceptance through August 7, 2026
Prepared for
Sharon Morris, Old Canton Motor Freight, Inc.
Prepared by
Elizabeth Rivera, Hosting Sales
Service
Managed virtual server for SQL Server production
Configuration
Item
Included
Virtual processors
24 vCPU (12 physical cores, two threads each). Rated 138 on the Tarrant sizing tool, release
26.2, against 108 for your present 2 x Xeon Gold 6134
Memory
256 GB
Block storage
10,000 GB usable, mirrored flash
Storage performance, standard tier
Limited to 20,000 IOPS and 500 MB/s for the server as a whole. Average latency 1.1 ms read,
1.4 ms write
Operating system
Windows Server 2022 Standard, patched by Deltapoint
Network
Private fiber circuit to your Jackson office, 1 Gb/s, 3 ms round trip
Backups
To the Deltapoint repository over the same storage path. Read rate limited by the storage tier
Support
24x7, 4-hour hardware response, for the life of the agreement
Redundancy
Automatic restart on a second host; redundant power and drives
Pricing, before tax
Charge
Amount $
Setup and migration assistance, one time
7,500.00
Monthly service, 60-month agreement, per month
4,280.00
Optional performance tier: 40,000 IOPS and 1,200 MB/s, added per month
1,350.00
Conditions
Old Canton Motor Freight supplies the SQL Server core licenses, with active Software Assurance, one core license for
each vCPU. The monthly charge is fixed for 60 months from the start of service. Service can start six weeks after signature.
Storage beyond 10,000 GB is $0.11 per GB per month.
Elizabeth Rivera
erivera@deltapointdc.com
```

## FTP-Q-26-0718\_server\_and\_storage\_quote.pdf

[Open the file](inputs/FTP-Q-26-0718_server_and_storage_quote.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Fortification Technology Partners  |  Quotation FTP-Q-26-0718  |  July 8, 2026
Page 1
Fortification Technology Partners
410 Fortification Street, Suite 200, Jackson, MS 39202 | 601-555-0142
Quotation FTP-Q-26-0718
Date
July 8, 2026
Valid through
July 31, 2026
Prepared for
Sharon Morris, IT Director, Old Canton Motor Freight, Inc., Jackson, MS
Prepared by
Henry Mills, Account Manager
Regarding
Production SQL Server platform, OCSQL01
Sharon, here are the three configurations we discussed on July 1. Option A keeps your present server and replaces the
storage under it. Options B and C are new servers with storage inside the chassis. SQL Server licenses are not in these
totals; use the agreement price sheet. All prices are before tax.
Option A: keep OCSQL01, add all-flash storage
Part
Description
Qty
Unit $
Amount $
CV-C220-12N
Corvane C220 all-flash array, dual controller, 12 x 3.84 TB NVMe,
dual-drive parity, redundant power
1
46,800.00
46,800.00
CV-SUP5-4H
C220 support, 24x7, 4-hour on-site, 60 months
1
9,600.00
9,600.00
NIC-25G2-R
Dual-port 25 GbE adapter for existing OCSQL01
2
590.00
1,180.00
SW-25G-12
12-port 25 GbE storage switch
2
2,950.00
5,900.00
SVC-ARR
Rack, configure, present volumes, assist with data move
1
4,200.00
4,200.00
Option A one-time total
67,680.00
OCSQL01 itself would move to our third-party hardware maintenance when manufacturer support ends: 24x7, 4-hour
on-site, $5,400.00 per year billed annually, available through October 2031 at this rate. This is in addition to the one-time
total.

--- page 2 of 3 ---
Fortification Technology Partners  |  Quotation FTP-Q-26-0718  |  July 8, 2026
Page 2
Option B: new 16-core server
Part
Description
Qty
Unit $
Amount $
TS260-CH
Tarrant TS260 2U server chassis, 2-socket board, one socket
populated
1
7,150.00
7,150.00
CPU-6724P
Intel Xeon 6724P, 16 cores, 3.6 GHz base
1
3,640.00
3,640.00
MEM-32R5
32 GB DDR5 RDIMM (256 GB total)
8
780.00
6,240.00
RC-NV10
Hardware RAID controller for NVMe, protected write cache
1
1,980.00
1,980.00
NV-384MU
3.84 TB NVMe SSD, mixed use, 3 DWPD (RAID 10)
4
2,850.00
11,400.00
BOOT-M2
Mirrored boot pair, 960 GB
1
860.00
860.00
NIC-25G2
Dual-port 25 GbE adapter
1
590.00
590.00
PSU-R
Redundant hot-plug power supplies, pair
1
720.00
720.00
WS-16
Windows Server Standard, 16 cores, downgrade rights to 2022
1
1,180.00
1,180.00
TS-SUP5-4H
Server support, 24x7, 4-hour on-site, 60 months
1
7,900.00
7,900.00
SVC-SRV
Burn-in, rack, RAID and firmware configuration
1
3,200.00
3,200.00
Option B one-time total, as configured
44,860.00
Factory add-ons for Option B
Amount $
B1
Two more 3.84 TB mixed-use NVMe drives, 6 in total, one RAID 10 group
5,700.00
B2
Memory raised from 256 GB to 512 GB (8 x 64 GB)
6,900.00
Option C: new 24-core server
Part
Description
Qty
Unit $
Amount $
TS260-CH
Tarrant TS260 2U server chassis, 2-socket board, one socket
populated
1
7,150.00
7,150.00
CPU-6527P
Intel Xeon 6527P, 24 cores, 3.0 GHz base
1
4,980.00
4,980.00
MEM-48R5
48 GB DDR5 RDIMM (384 GB total)
8
1,140.00
9,120.00
RC-NV10
Hardware RAID controller for NVMe, protected write cache
1
1,980.00
1,980.00
NV-768RI
7.68 TB NVMe SSD, read intensive, 1 DWPD (RAID 10)
4
5,240.00
20,960.00
BOOT-M2
Mirrored boot pair, 960 GB
1
860.00
860.00
NIC-25G2
Dual-port 25 GbE adapter
1
590.00
590.00
PSU-R11
Redundant hot-plug power supplies, 1100 W, pair
1
840.00
840.00
WS-24
Windows Server Standard, 24 cores, downgrade rights to 2022
1
1,772.00
1,772.00
TS-SUP5-4H+
Server support, 24x7, 4-hour on-site, 60 months
1
10,200.00
10,200.00
SVC-SRV
Burn-in, rack, RAID and firmware configuration
1
3,200.00
3,200.00
Option C one-time total
61,652.00

--- page 3 of 3 ---
Fortification Technology Partners  |  Quotation FTP-Q-26-0718  |  July 8, 2026
Page 3
Performance and sizing data
Storage figures are the manufacturers' ratings at 8 KB, 70% read and 30% write, random. Usable capacity is after RAID, in
decimal terabytes, with no allowance for data reduction.
Option A
Option B
Option B with B1
Option C
Data drives
12 x 3.84 TB
4 x 3.84 TB
6 x 3.84 TB
4 x 7.68 TB
Usable capacity
29.20 TB
7.68 TB
11.52 TB
15.36 TB
Rated IOPS
110,000
380,000
560,000
340,000
Average read latency
0.8 ms
0.2 ms
0.2 ms
0.2 ms
Average write latency
0.6 ms
0.1 ms
0.1 ms
0.1 ms
Sustained sequential read
2,600 MB/s
11,000 MB/s
16,000 MB/s
11,000 MB/s
Free drive bays
13
12
10
12
CPU ratings are relative SQL Server transaction throughput from the Tarrant sizing tool, release 26.2. They compare whole
systems at the same % Processor Time.
System
Cores
Clock (base)
Rating
OCSQL01 today and Option A: 2 x Xeon Gold 6134
16
3.2 GHz
108
Option B: 1 x Xeon 6724P
16
3.6 GHz
186
Option C: 1 x Xeon 6527P
24
3.0 GHz
251
Delivery and terms
Option A
Option B
Option C
Delivery after receipt of order
6 weeks
8 weeks
10 weeks
On-site installation
2 days
1 day
1 day
Add-ons ordered with the server ship in the same delivery. Drives added later are quoted at the price then current. The
60-month support terms run from November 1, 2026 through October 31, 2031; the standard warranty covers new
equipment until then. Net 30 days from delivery.Purchase orders should cite the quotation number, the option letter and
any add-on codes. Please allow one week between delivery and cutover for burn-in.
Henry Mills
hmills@fortificationtech.com
```

## IT-DB-014\_database\_service\_targets.docx

[Open the file](inputs/IT-DB-014_database_service_targets.docx) · Word document, 38 KB

Old Canton Motor Freight, Inc. \| IT-DB-014, version 1.2 \| Approved 24 June 2026 by Peter Gray (VP Operations) and Evelyn Castillo (CFO)

#### 1. Scope

These targets apply to the production SQL Server, OCSQL01, which runs the HaulLogic transportation management system, billing, EDI, proof-of-delivery (POD) images and report staging for all nine terminals. Whatever runs the production databases after October 2026 has to meet them on the day it goes live and still meet them in October 2031.

#### 2. Response targets

Averages as reported by Query Store and the job history on weekdays.

| **Transaction**        | **Asked for by**         | **Target**          |
|------------------------|--------------------------|---------------------|
| Dispatch board refresh | Ngozi Hamilton, Dispatch | 2.0 seconds or less |
| Rate quote             | Customer service         | 0.5 seconds or less |
| POD image retrieval    | Opal Guzman, Billing     | 1.5 seconds or less |
| Evening billing run    | Opal Guzman, Billing     | 90 minutes or less  |

#### 3. Platform targets

| **No.** | **Item**           | **Target**                                                                                                                                                |
|---------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| P1      | CPU                | 95th percentile of % Processor Time in the operating window is 65% or less at 2031 load                                                                   |
| P2      | Storage IOPS       | Rated IOPS at least equal to the highest five-minute total (data + log + tempdb, reads + writes) in the operating window, at 2031 load, plus 25% headroom |
| P3      | Storage latency    | Data file reads average 3 ms or less; log writes average 2 ms or less                                                                                     |
| P4      | Weekly full backup | Finishes in 2 hours or less at the October 2031 data size                                                                                                 |
| P5      | Capacity           | At least 20% of usable space still free in October 2031, with all data, log and tempdb files on the volume                                                |
| P6      | Fault tolerance    | Keeps running with no data loss after the failure of any one drive or any one power supply                                                                |
| P7      | Support            | Hardware support with 4-hour response, available through October 2031                                                                                     |

#### 4. How we measure and project

- Operating window: Monday to Friday, 06:00 to 24:00, company holidays excluded. Five-minute samples. Independence Day was observed on Friday 3 July 2026.

- CPU and IOPS are scaled by average shipments per day, 2031 over 2026. Measured load has followed shipment count closely since we began tracking it in 2021.

- Database size is projected from our own month-end size history. For planning, transaction log files and tempdb stay at their present sizes.

- CPU ratings from a supplier's sizing tool may be used to convert our measured CPU to another processor.

#### 5. Shipment forecast

| **Year** | **Average shipments per day** | **Basis**                                      |
|----------|-------------------------------|------------------------------------------------|
| 2024     | 2,940                         | Actual                                         |
| 2025     | 3,060                         | Actual                                         |
| 2026     | 3,180                         | Actual to May, forecast after                  |
| 2027     | 3,340                         | Forecast                                       |
| 2028     | 3,690                         | Forecast; Shreveport terminal opens March 2028 |
| 2029     | 3,910                         | Forecast                                       |
| 2030     | 4,110                         | Forecast                                       |
| 2031     | 4,320                         | Forecast                                       |

#### 6. Fixed points

- Database software: SQL Server 2022. HaulLogic 9.4 is certified on SQL Server 2022 Standard and Enterprise and not yet on any later version.

- Disaster recovery: log shipping to OCSQL02 in Meridian stays as it is. OCSQL02 has its own line in the 2027 plan.

- On-site backups go to the existing backup appliance in Jackson, which is not being replaced.

- One-time spending: no more than \$75,000 before tax, including any new software licenses. This is capital line 26-IT-07.

- Costs are compared over five years, November 2026 through October 2031, before tax.

- Cutover: no later than Sunday 25 October 2026. Manufacturer support on the present server ends 31 October 2026.

## Keoni\_Ramos\_OCSQL01\_baseline\_files.eml

[Open the file](inputs/Keoni_Ramos_OCSQL01_baseline_files.eml) · email, 2 KB

```
From: Keoni Ramos <kramos@oldcantonmf.com>
To: Minh Pierce <mpierce@oldcantonmf.com>
Cc: Sharon Morris <smorris@oldcantonmf.com>
Date: Mon, 06 Jul 2026 09:42:00 -0500
Subject: OCSQL01 baseline files

Minh,

The three-week collection on OCSQL01 finished last night. Files:

- OCSQL01_perfmon_20260615-20260705.csv: five-minute averages, June 15 through July 5, so it has quarter-end close in it (June 30 and July 1). F: is data, L: is log, T: is tempdb.
- OCSQL01_dmv_snapshot_20260706.xlsx: server settings, waits, file I/O, and the key transactions you picked out of Query Store.
- db_size_history.csv: month-end sizes for the last two years. tempdb and the log files aren't in it. Use the File IO sheet for those.

Things you'll see in the data:

- Three samples are missing on Sunday June 21. That was the patch reboot, 06:10 to 06:20. The DMV numbers count from that restart.
- Full backup runs Sundays from 01:00, differentials the other nights at 01:00. The full is taking about 3 hours 25 minutes. The SAN is what holds it back.
- I tested the backup appliance on its own last month. It takes 900 MB/s of compressed data, steady. Our fulls compress about 1.6 to 1, counting the POD images, which barely compress at all.
- Saturday 22:00 is index maintenance.
- Dispatch confirmed nothing unusual in those three weeks. No outages, no big one-off loads.

The old SAN stays in service for the file server and the VMs, whatever you pick for SQL.

Keoni Ramos
Systems Administrator
Old Canton Motor Freight, Inc.
601-555-0118
```

## OCSQL01\_dmv\_snapshot\_20260706.xlsx

[Open the file](inputs/OCSQL01_dmv_snapshot_20260706.xlsx) · Excel workbook, 12 KB

**Sheet: Server**

| item | value |
|---|---|
| Server name | OCSQL01 |
| Role | Production SQL Server: HaulLogic TMS, billing, EDI, POD images, reporting staging |
| Physical / virtual | Physical, 2U rack, Jackson server room rack B3 |
| In service since | October 2018 |
| Manufacturer support ends | 2026-10-31 |
| Operating system | Windows Server 2022 Standard |
| SQL Server version | Microsoft SQL Server 2022, 64-bit (16.0) |
| SQL Server edition | Standard Edition: Core-based Licensing |
| Processors | 2 x Intel Xeon Gold 6134, 8 cores each, 3.20 GHz |
| Physical cores / logical processors | 16 / 32 |
| NUMA nodes | 2 |
| Physical memory | 128 GB |
| max server memory (MB) | 114,688 (112 GB) |
| min server memory (MB) | 16,384 |
| Target / total server memory | 112 GB / 112 GB |
| max degree of parallelism | 4 |
| cost threshold for parallelism | 50 |
| optimize for ad hoc workloads | 1 |
| backup compression default | 1 |
| tempdb files | 8 data files x 19 GB, 1 log 8 GB |
| Data volume F: | Shared hybrid SAN (2018), iSCSI 10 GbE, 24 x 1.2 TB 10K SAS with SSD read cache. 4,096 GB LUN |
| Log volume L: | Same SAN, separate LUN, 300 GB |
| Tempdb volume T: | Same SAN, separate LUN, 200 GB |
| Disaster recovery | Log shipping every 15 min to OCSQL02, Meridian terminal |
| SQL Server last started | 2026-06-21 06:21 |
| Snapshot taken | 2026-07-06 00:05 |

**Sheet: Waits**

| sys.dm\_os\_wait\_stats, accumulated since restart 2026-06-21 06:21. Idle, background and backup waits already filtered out. |   |   |   |   |   |
|---|---|---|---|---|---|
| wait\_type | waiting\_tasks\_count | wait\_time\_s | signal\_wait\_time\_s | avg\_wait\_ms | pct\_of\_total |
| PAGEIOLATCH\_SH | 182161354 | 3,187,823.70 | 12751.3 | 17.5 | 50.8 |
| WRITELOG | 171511628 | 1,234,883.70 | 37046.5 | 7.2 | 19.7 |
| CXPACKET | 113043394 | 576521 | 51886.9 | 5.1 | 9.2 |
| PAGEIOLATCH\_EX | 24157218 | 352695 | 2116.2 | 14.6 | 5.6 |
| SOS\_SCHEDULER\_YIELD | 213912884 | 278087 | 273915 | 1.3 | 4.4 |
| ASYNC\_NETWORK\_IO | 76304290 | 183130 | 9156.5 | 2.4 | 2.9 |
| LCK\_M\_S | 703855 | 149217 | 298.4 | 212 | 2.4 |
| IO\_COMPLETION | 10921141 | 128870 | 515.5 | 11.8 | 2.1 |
| LCK\_M\_U | 496288 | 81391.2 | 162.8 | 164 | 1.3 |
| RESOURCE\_SEMAPHORE | 45725 | 40695.6 | 40.7 | 890 | 0.6 |
| PAGELATCH\_EX | 84782545 | 33913 | 6782.6 | 0.4 | 0.5 |
| LATCH\_EX | 24664013 | 27130.4 | 2713 | 1.1 | 0.4 |

**Sheet: File IO**

| sys.dm\_io\_virtual\_file\_stats joined to sys.master\_files, accumulated since restart 2026-06-21 06:21. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| database\_name | logical\_file | volume | type | size\_gb | num\_of\_reads | read\_gb | io\_stall\_read\_ms | num\_of\_writes | written\_gb | io\_stall\_write\_ms | avg\_read\_ms | avg\_write\_ms |
| FreightOps | FreightOps\_Data1 | F: | ROWS | 304 | 348921244 | 7283.5 | 4130873255 | 89691693 | 1126 | 498649271 | 11.8 | 5.6 |
| FreightOps | FreightOps\_Data2 | F: | ROWS | 304 | 353133288 | 7371.4 | 4486573922 | 93697581 | 1176.3 | 506270891 | 12.7 | 5.4 |
| FreightOps | FreightOps\_Data3 | F: | ROWS | 304 | 376891533 | 7867.3 | 4389549232 | 88252682 | 1107.9 | 470423383 | 11.6 | 5.3 |
| FreightOps | FreightOps\_Data4 | F: | ROWS | 304 | 351044029 | 7327.8 | 4610604353 | 92898052 | 1166.2 | 501359745 | 13.1 | 5.4 |
| PODImages | PODImages\_Data1 | F: | ROWS | 512 | 189806112 | 3962.1 | 2394021377 | 23694131 | 297.5 | 131602680 | 12.6 | 5.6 |
| PODImages | PODImages\_Data2 | F: | ROWS | 512 | 192240490 | 4012.9 | 2356128007 | 23202353 | 291.3 | 126021174 | 12.3 | 5.4 |
| BillingAR | BillingAR\_Data | F: | ROWS | 320 | 685609791 | 14311.6 | 8296610657 | 194356022 | 2439.9 | 1022978724 | 12.1 | 5.3 |
| EDIGateway | EDIGateway\_Data | F: | ROWS | 240 | 166990858 | 3485.8 | 2115447617 | 85387162 | 1071.9 | 456171965 | 12.7 | 5.3 |
| ReportStaging | ReportStaging\_Data | F: | ROWS | 168 | 210514156 | 4394.3 | 2664154973 | 68447982 | 859.3 | 396905485 | 12.7 | 5.8 |
| FleetMaint | FleetMaint\_Data | F: | ROWS | 48 | 22739776 | 474.7 | 278796805 | 4858242 | 61 | 26254082 | 12.3 | 5.4 |
| DBAdmin | DBAdmin\_Data | F: | ROWS | 6 | 5682358 | 118.6 | 68511028 | 3125565 | 39.2 | 17928290 | 12.1 | 5.7 |
| FreightOps | FreightOps\_Log | L: | LOG | 96 | 1303037 | 3889.8 | 7658277 | 332163658 | 4406.9 | 1315109359 | 5.9 | 4 |
| PODImages | PODImages\_Log | L: | LOG | 32 | 149907 | 447.5 | 881716 | 35912681 | 476.5 | 151775619 | 5.9 | 4.2 |
| BillingAR | BillingAR\_Log | L: | LOG | 48 | 680757 | 2032.2 | 4308053 | 159656594 | 2118.2 | 640753421 | 6.3 | 4 |
| EDIGateway | EDIGateway\_Log | L: | LOG | 24 | 283305 | 845.7 | 1683197 | 66975465 | 888.6 | 263157615 | 5.9 | 3.9 |
| ReportStaging | ReportStaging\_Log | L: | LOG | 16 | 84510 | 252.3 | 514783 | 20949929 | 278 | 87408379 | 6.1 | 4.2 |
| FleetMaint | FleetMaint\_Log | L: | LOG | 3 | 9299 | 27.8 | 55425 | 2400478 | 31.8 | 10270392 | 6 | 4.3 |
| DBAdmin | DBAdmin\_Log | L: | LOG | 1 | 5089 | 15.2 | 31313 | 1215442 | 16.1 | 4803840 | 6.2 | 4 |
| tempdb | temp1 | T: | ROWS | 19 | 31032082 | 1763 | 318145062 | 34798211 | 2009.3 | 203625371 | 10.3 | 5.9 |
| tempdb | temp2 | T: | ROWS | 19 | 30875149 | 1754 | 319981302 | 34429408 | 1988 | 198725961 | 10.4 | 5.8 |
| tempdb | temp3 | T: | ROWS | 19 | 30674298 | 1742.6 | 309907185 | 34490115 | 1991.5 | 202715801 | 10.1 | 5.9 |
| tempdb | temp4 | T: | ROWS | 19 | 31016584 | 1762.1 | 329337235 | 34156695 | 1972.3 | 205286765 | 10.6 | 6 |
| tempdb | temp5 | T: | ROWS | 19 | 31186716 | 1771.7 | 320072157 | 34615675 | 1998.8 | 206624462 | 10.3 | 6 |
| tempdb | temp6 | T: | ROWS | 19 | 30993063 | 1760.7 | 311869142 | 34777297 | 2008.1 | 206926507 | 10.1 | 6 |
| tempdb | temp7 | T: | ROWS | 19 | 30984497 | 1760.3 | 350780784 | 34434216 | 1988.3 | 199536063 | 11.3 | 5.8 |
| tempdb | temp8 | T: | ROWS | 19 | 30895916 | 1755.2 | 320034619 | 34352436 | 1983.6 | 191835484 | 10.4 | 5.6 |
| tempdb | templog | T: | LOG | 8 | 902 | 0.1 | 9315 | 8588733 | 495.9 | 52135986 | 10.3 | 6.1 |

**Sheet: Key transactions**

| Query Store (sys.query\_store\_runtime\_stats, sys.query\_store\_wait\_stats) and msdb job history, weekdays 2026-06-22 to 2026-07-03. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The evening billing run is one job with 8 sessions side by side, each taking a group of terminals; figures are the average per session. |   |   |   |   |   |   |   |   |   |   |   |
| For parallel plans, CPU and wait time are summed over all workers and exceed elapsed time. |   |   |   |   |   |   |   |   |   |   |   |
| business\_function | object | degree\_of\_parallelism | executions | avg\_elapsed\_ms | avg\_cpu\_ms | avg\_buffer\_io\_wait\_ms | avg\_log\_io\_wait\_ms | avg\_lock\_wait\_ms | avg\_other\_wait\_ms | avg\_logical\_reads\_8k | avg\_physical\_reads |
| Dispatch board refresh | usp\_DispatchBoard\_Refresh | 1 | 61240 | 5630 | 690 | 4650 | 0 | 170 | 120 | 412600 | 320 |
| Rate quote | usp\_Rating\_GetQuote | 1 | 188300 | 870 | 145 | 620 | 15 | 60 | 30 | 38900 | 44 |
| POD image retrieval | usp\_POD\_GetImage | 1 | 42180 | 2290 | 60 | 2010 | 0 | 10 | 210 | 1480 | 142 |
| Shipment status update | usp\_Shipment\_UpdateStatus | 1 | 523900 | 191 | 21 | 84 | 34 | 46 | 6 | 960 | 6 |
| EDI 214 inbound post | usp\_EDI214\_Post | 1 | 231700 | 267 | 38 | 155 | 41 | 22 | 11 | 2310 | 11 |
| Evening billing run, per session | job: OCMF\_Evening\_Billing | 1 | 9 | 12900000 | 2880000 | 8880000 | 900000 | 120000 | 120000 | 268000000 | 11500000 |
| Monthly revenue report | usp\_Rpt\_RevenueByLane | 4 | 37 | 1268000 | 1104000 | 3105000 | 0 | 21000 | 186000 | 196400000 | 171900 |

## OCSQL01\_perfmon\_20260615-20260705.csv

[Open the file](inputs/OCSQL01_perfmon_20260615-20260705.csv) · CSV table, 1.0 MB

| (PDH-CSV 4.0) (Central Daylight Time)(300) | \\\\OCSQL01\\Processor(\_Total)\\% Processor Time | \\\\OCSQL01\\Memory\\Available MBytes | \\\\OCSQL01\\SQLServer:SQL Statistics\\Batch Requests/sec | \\\\OCSQL01\\SQLServer:Buffer Manager\\Page life expectancy | \\\\OCSQL01\\SQLServer:Memory Manager\\Memory Grants Pending | \\\\OCSQL01\\LogicalDisk(F:)\\Disk Reads/sec | \\\\OCSQL01\\LogicalDisk(F:)\\Disk Writes/sec | \\\\OCSQL01\\LogicalDisk(F:)\\Avg. Disk sec/Read | \\\\OCSQL01\\LogicalDisk(F:)\\Avg. Disk sec/Write | \\\\OCSQL01\\LogicalDisk(F:)\\Disk Read Bytes/sec | \\\\OCSQL01\\LogicalDisk(F:)\\Disk Write Bytes/sec | \\\\OCSQL01\\LogicalDisk(L:)\\Disk Writes/sec | \\\\OCSQL01\\LogicalDisk(L:)\\Avg. Disk sec/Write | \\\\OCSQL01\\LogicalDisk(L:)\\Disk Write Bytes/sec | \\\\OCSQL01\\LogicalDisk(T:)\\Disk Reads/sec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 06/15/2026 00:00:00.112 |   | 9100 |   | 2318 | 0 |   |   |   |   |   |   |   |   |   |   |
| 06/15/2026 00:05:00.113 | 12.07 | 9072 | 457.6 | 2219 | 0 | 859.7 | 253.4 | 0.00428 | 0.00169 | 15664075 | 3061531 | 186.4 | 0.00176 | 2643802 | 63.7 |
| 06/15/2026 00:10:00.114 | 10.08 | 9015 | 510.6 | 2401 | 0 | 928.8 | 242.4 | 0.00434 | 0.00199 | 19260142 | 3029877 | 199.5 | 0.00184 | 3090135 | 62.6 |
| 06/15/2026 00:15:00.115 | 11.52 | 8897 | 450.2 | 2550 | 0 | 888.9 | 206.1 | 0.00406 | 0.00184 | 14974549 | 2629059 | 181.9 | 0.00187 | 2457238 | 64.3 |
| 06/15/2026 00:20:00.116 | 14.34 | 8962 | 376.4 | 2993 | 0 | 853.1 | 197.7 | 0.0036 | 0.00198 | 15175989 | 2576533 | 180.9 | 0.00206 | 2573602 | 82.2 |
| 06/15/2026 00:25:00.117 | 12.88 | 8877 | 373.4 | 2790 | 0 | 777.7 | 207.5 | 0.00362 | 0.00198 | 13493827 | 2913230 | 187.0 | 0.00185 | 2657860 | 70.2 |
| 06/15/2026 00:30:00.118 | 10.0 | 8832 | 431.0 | 2947 | 0 | 767.8 | 194.2 | 0.00407 | 0.0017 | 12659257 | 2569360 | 196.2 | 0.00193 | 2662503 | 75.7 |
| 06/15/2026 00:35:00.112 | 9.52 | 8902 | 350.3 | 3309 | 0 | 778.4 | 183.5 | 0.00436 | 0.00179 | 14981747 | 2362229 | 164.0 | 0.0017 | 2319964 | 80.3 |
| 06/15/2026 00:40:00.113 | 10.19 | 8907 | 366.4 | 3411 | 0 | 689.0 | 186.6 | 0.00416 | 0.00225 | 13062080 | 2434320 | 164.1 | 0.00165 | 2336512 | 68.3 |
| 06/15/2026 00:45:00.114 | 13.19 | 8877 | 350.1 | 2814 | 0 | 681.5 | 200.2 | 0.00398 | 0.00191 | 12739564 | 2706594 | 193.8 | 0.00172 | 2847682 | 70.8 |
| 06/15/2026 00:50:00.115 | 12.42 | 8920 | 354.5 | 2540 | 0 | 843.9 | 209.1 | 0.00392 | 0.00185 | 15742922 | 2539322 | 185.6 | 0.00202 | 2488646 | 71.2 |
| 06/15/2026 00:55:00.116 | 12.41 | 8970 | 363.6 | 2747 | 0 | 811.7 | 198.4 | 0.00448 | 0.00183 | 14771419 | 2519085 | 192.8 | 0.00184 | 2695235 | 78.5 |
| 06/15/2026 01:00:00.117 | 17.4 | 9012 | 373.8 | 2662 | 0 | 1264.7 | 195.1 | 0.00439 | 0.0021 | 240075052 | 2539336 | 171.7 | 0.00211 | 2469785 | 53.8 |
| 06/15/2026 01:05:00.118 | 18.11 | 9074 | 282.6 | 2814 | 0 | 1213.9 | 188.0 | 0.00426 | 0.00222 | 235905527 | 2372244 | 174.1 | 0.00199 | 2617704 | 64.7 |
| 06/15/2026 01:10:00.112 | 17.73 | 9083 | 351.5 | 2554 | 0 | 1169.6 | 166.0 | 0.00421 | 0.00214 | 219258171 | 1982101 | 166.4 | 0.00201 | 2311876 | 59.5 |
| 06/15/2026 01:15:00.113 | 14.25 | 9088 | 320.4 | 2316 | 0 | 1170.9 | 159.2 | 0.00448 | 0.00198 | 250514628 | 1744344 | 154.7 | 0.00214 | 2219498 | 50.9 |
| 06/15/2026 01:20:00.114 | 14.68 | 9182 | 322.7 | 2397 | 0 | 1157.2 | 167.1 | 0.0046 | 0.00197 | 249349176 | 2010908 | 162.4 | 0.00186 | 2433584 | 52.6 |
| 06/15/2026 01:25:00.115 | 15.28 | 9224 | 311.2 | 2484 | 0 | 1093.2 | 160.3 | 0.00431 | 0.00211 | 243320583 | 1676528 | 172.0 | 0.00184 | 2585523 | 46.4 |
| 06/15/2026 01:30:00.116 | 16.58 | 9279 | 350.3 | 2934 | 0 | 1148.7 | 176.2 | 0.00471 | 0.00222 | 247482766 | 2017730 | 148.8 | 0.00182 | 2096633 | 42.0 |
| 06/15/2026 01:35:00.117 | 15.44 | 9357 | 304.1 | 2627 | 0 | 1112.6 | 171.9 | 0.00436 | 0.00213 | 248382335 | 1981877 | 165.4 | 0.00178 | 2192709 | 44.0 |
| 06/15/2026 01:40:00.118 | 14.85 | 9310 | 274.8 | 2492 | 0 | 1154.2 | 169.4 | 0.0044 | 0.0024 | 255181476 | 2127904 | 170.4 | 0.00176 | 2528477 | 58.0 |
| 06/15/2026 01:45:00.112 | 8.64 | 9267 | 288.0 | 2728 | 0 | 692.9 | 165.9 | 0.00427 | 0.00238 | 13270578 | 2159174 | 133.8 | 0.00172 | 1734293 | 55.6 |
| 06/15/2026 01:50:00.113 | 10.72 | 9242 | 225.2 | 2454 | 0 | 666.1 | 163.3 | 0.00373 | 0.0021 | 11512907 | 2389032 | 128.0 | 0.00192 | 1919512 | 44.8 |
| 06/15/2026 01:55:00.114 | 10.29 | 9284 | 285.5 | 2516 | 0 | 629.1 | 153.8 | 0.00371 | 0.00239 | 10974197 | 1771350 | 139.5 | 0.00174 | 2151191 | 42.5 |
| 06/15/2026 02:00:00.115 | 10.31 | 9364 | 286.2 | 2412 | 0 | 657.3 | 159.4 | 0.00336 | 0.00226 | 10693445 | 1997510 | 138.2 | 0.00167 | 1993443 | 48.0 |
| 06/15/2026 02:05:00.116 | 11.49 | 9379 | 278.3 | 2426 | 0 | 603.6 | 163.6 | 0.00353 | 0.00242 | 9980930 | 2257135 | 112.9 | 0.00169 | 1681949 | 50.3 |
| 06/15/2026 02:10:00.117 | 9.96 | 9377 | 307.3 | 2568 | 0 | 637.5 | 165.1 | 0.00418 | 0.00244 | 11649175 | 2184497 | 125.8 | 0.00151 | 1856050 | 55.1 |
| 06/15/2026 02:15:00.118 | 9.14 | 9365 | 288.2 | 2459 | 0 | 627.2 | 151.1 | 0.00361 | 0.00267 | 12457306 | 1864806 | 146.0 | 0.00173 | 2113893 | 50.9 |
| 06/15/2026 02:20:00.112 | 9.02 | 9472 | 285.6 | 2595 | 0 | 742.2 | 171.6 | 0.00339 | 0.00272 | 12050993 | 2255033 | 152.2 | 0.00185 | 2073014 | 61.0 |
| 06/15/2026 02:25:00.113 | 9.22 | 9466 | 316.6 | 2065 | 0 | 667.0 | 172.3 | 0.00339 | 0.00298 | 12515080 | 2289800 | 123.0 | 0.00181 | 1695692 | 64.0 |
| 06/15/2026 02:30:00.114 | 9.98 | 9548 | 315.9 | 2216 | 0 | 663.8 | 167.4 | 0.00397 | 0.00224 | 11375346 | 2136725 | 171.4 | 0.00186 | 2649488 | 50.3 |
| 06/15/2026 02:35:00.115 | 8.34 | 9490 | 301.5 | 2479 | 0 | 607.7 | 179.8 | 0.00363 | 0.00219 | 10169829 | 2269772 | 117.0 | 0.00176 | 1583504 | 52.3 |
| 06/15/2026 02:40:00.116 | 6.82 | 9487 | 299.2 | 2347 | 0 | 548.8 | 173.9 | 0.00363 | 0.00219 | 9689286 | 1962163 | 150.3 | 0.00169 | 2194255 | 41.3 |
| 06/15/2026 02:45:00.117 | 7.39 | 9480 | 191.3 | 2015 | 0 | 546.6 | 163.4 | 0.00415 | 0.00217 | 9502824 | 1988017 | 152.3 | 0.0019 | 2091074 | 49.7 |
| 06/15/2026 02:50:00.118 | 9.18 | 9478 | 310.8 | 1886 | 0 | 497.5 | 152.6 | 0.00406 | 0.00192 | 9199879 | 1888093 | 131.7 | 0.0019 | 1949776 | 38.7 |
| 06/15/2026 02:55:00.112 | 11.5 | 9473 | 277.1 | 2087 | 0 | 517.9 | 157.1 | 0.00476 | 0.00188 | 9201143 | 2037343 | 164.3 | 0.00164 | 2467857 | 45.7 |
| 06/15/2026 03:00:00.113 | 8.43 | 9520 | 185.2 | 2472 | 0 | 607.2 | 159.7 | 0.00472 | 0.00224 | 11561304 | 2078470 | 135.6 | 0.00141 | 1941641 | 51.3 |
| 06/15/2026 03:05:00.114 | 10.46 | 9478 | 295.4 | 2857 | 0 | 583.2 | 166.3 | 0.0048 | 0.00217 | 10675982 | 2024830 | 122.9 | 0.00164 | 1644396 | 67.0 |
| 06/15/2026 03:10:00.115 | 12.54 | 9548 | 264.6 | 2902 | 0 | 588.7 | 166.9 | 0.00501 | 0.00186 | 9197368 | 2142524 | 123.3 | 0.00162 | 1810031 | 64.7 |
| 06/15/2026 03:15:00.116 | 9.47 | 9503 | 219.1 | 2791 | 0 | 608.0 | 159.4 | 0.00493 | 0.00164 | 10223249 | 1718859 | 146.4 | 0.00163 | 2035529 | 70.9 |
| 06/15/2026 03:20:00.117 | 8.01 | 9570 | 245.6 | 2934 | 0 | 640.9 | 173.6 | 0.00452 | 0.00169 | 11672179 | 2024064 | 132.6 | 0.00155 | 1824327 | 68.3 |
| 06/15/2026 03:25:00.118 | 8.86 | 9650 | 333.8 | 2748 | 0 | 713.5 | 178.4 | 0.00494 | 0.00191 | 13045041 | 2170744 | 155.7 | 0.00149 | 2060372 | 62.9 |
| 06/15/2026 03:30:00.112 | 10.59 | 9694 | 337.9 | 2559 | 0 | 737.9 | 193.0 | 0.00493 | 0.00227 | 12116768 | 2349687 | 136.8 | 0.00151 | 1938324 | 71.8 |
| 06/15/2026 03:35:00.113 | 10.28 | 9702 | 269.9 | 2723 | 0 | 755.2 | 182.5 | 0.00437 | 0.00203 | 13011638 | 2440363 | 155.2 | 0.00185 | 2132967 | 82.5 |
| 06/15/2026 03:40:00.114 | 11.24 | 9749 | 305.1 | 2389 | 0 | 730.8 | 198.5 | 0.00433 | 0.00204 | 13719066 | 2172288 | 135.5 | 0.0022 | 1715589 | 68.2 |
| 06/15/2026 03:45:00.115 | 6.07 | 9718 | 283.9 | 2507 | 0 | 639.4 | 177.0 | 0.00375 | 0.00189 | 10567311 | 2283022 | 171.5 | 0.00184 | 2387821 | 65.3 |
| 06/15/2026 03:50:00.116 | 10.12 | 9627 | 356.2 | 2377 | 0 | 662.3 | 186.0 | 0.00441 | 0.00204 | 10405294 | 2190051 | 156.0 | 0.00174 | 2158236 | 68.4 |
| 06/15/2026 03:55:00.117 | 11.34 | 9569 | 302.1 | 2353 | 0 | 653.2 | 186.6 | 0.00471 | 0.00223 | 10113304 | 2506684 | 184.5 | 0.00179 | 2606742 | 64.5 |
| 06/15/2026 04:00:00.118 | 8.88 | 9605 | 329.3 | 2524 | 0 | 632.3 | 180.6 | 0.00455 | 0.00228 | 11082777 | 2072466 | 155.3 | 0.00165 | 2420475 | 66.3 |
| 06/15/2026 04:05:00.112 | 8.97 | 9596 | 320.6 | 2760 | 0 | 659.7 | 205.8 | 0.0046 | 0.00225 | 10388316 | 2411619 | 169.6 | 0.00174 | 2435315 | 66.3 |
| 06/15/2026 04:10:00.113 | 13.07 | 9677 | 382.8 | 2918 | 0 | 703.5 | 217.4 | 0.00428 | 0.00214 | 13529809 | 2564107 | 169.0 | 0.00195 | 2637332 | 83.9 |
| 06/15/2026 04:15:00.114 | 11.25 | 9643 | 339.9 | 2540 | 0 | 749.3 | 227.3 | 0.00456 | 0.0021 | 12410781 | 2818873 | 152.1 | 0.00164 | 2095690 | 63.7 |
| 06/15/2026 04:20:00.115 | 11.4 | 9618 | 380.5 | 2449 | 0 | 788.9 | 240.6 | 0.00391 | 0.00211 | 14646838 | 2973782 | 175.6 | 0.00168 | 2481079 | 88.0 |
| 06/15/2026 04:25:00.116 | 12.2 | 9585 | 439.0 | 2275 | 0 | 855.6 | 249.3 | 0.00466 | 0.00209 | 15623682 | 2887853 | 181.8 | 0.00176 | 2421349 | 79.0 |
| 06/15/2026 04:30:00.117 | 13.87 | 9535 | 474.9 | 2690 | 0 | 839.5 | 233.9 | 0.00523 | 0.00253 | 13209407 | 2888879 | 179.7 | 0.00174 | 2371745 | 89.7 |
| 06/15/2026 04:35:00.118 | 15.14 | 9495 | 479.4 | 2828 | 0 | 837.8 | 241.5 | 0.0051 | 0.00241 | 16180626 | 2768655 | 216.9 | 0.00182 | 3529582 | 65.0 |
| 06/15/2026 04:40:00.112 | 13.7 | 9441 | 514.8 | 2534 | 0 | 995.7 | 287.1 | 0.00437 | 0.00229 | 16941617 | 3741149 | 204.3 | 0.00192 | 2920480 | 71.3 |
| 06/15/2026 04:45:00.113 | 12.36 | 9485 | 502.6 | 2306 | 0 | 1055.6 | 285.5 | 0.00359 | 0.00212 | 17798611 | 3788528 | 231.7 | 0.00178 | 3699643 | 92.4 |
| 06/15/2026 04:50:00.114 | 13.85 | 9470 | 499.7 | 2112 | 0 | 1091.2 | 281.9 | 0.00392 | 0.00224 | 22306816 | 3536422 | 231.7 | 0.00191 | 3443641 | 114.6 |

… (5,986 more rows and more columns in the original file)

## db\_size\_history.csv

[Open the file](inputs/db_size_history.csv) · CSV table, 6 KB

| month\_end | database\_name | data\_allocated\_gb | data\_used\_gb | note |
|---|---|---|---|---|
| 2024-06-30 | FreightOps | 768 | 651.0 |   |
| 2024-06-30 | PODImages | 384 | 323.6 |   |
| 2024-06-30 | BillingAR | 208 | 175.4 |   |
| 2024-06-30 | EDIGateway | 264 | 231.5 |   |
| 2024-06-30 | ReportStaging | 152 | 116.3 |   |
| 2024-06-30 | FleetMaint | 36 | 30.2 |   |
| 2024-06-30 | DBAdmin | 6 | 3.6 |   |
| 2024-07-31 | FreightOps | 768 | 665.6 |   |
| 2024-07-31 | PODImages | 384 | 349.2 |   |
| 2024-07-31 | BillingAR | 208 | 178.9 |   |
| 2024-07-31 | EDIGateway | 272 | 234.7 |   |
| 2024-07-31 | ReportStaging | 152 | 117.0 |   |
| 2024-07-31 | FleetMaint | 38 | 30.8 |   |
| 2024-07-31 | DBAdmin | 6 | 3.6 |   |
| 2024-08-31 | FreightOps | 832 | 693.6 |   |
| 2024-08-31 | PODImages | 448 | 378.0 |   |
| 2024-08-31 | BillingAR | 208 | 185.4 |   |
| 2024-08-31 | EDIGateway | 272 | 237.5 |   |
| 2024-08-31 | ReportStaging | 152 | 118.0 |   |
| 2024-08-31 | FleetMaint | 38 | 31.3 |   |
| 2024-08-31 | DBAdmin | 6 | 3.6 |   |
| 2024-09-30 | FreightOps | 832 | 703.5 |   |
| 2024-09-30 | PODImages | 448 | 407.6 |   |
| 2024-09-30 | BillingAR | 224 | 189.2 |   |
| 2024-09-30 | EDIGateway | 272 | 240.9 |   |
| 2024-09-30 | ReportStaging | 152 | 118.8 |   |
| 2024-09-30 | FleetMaint | 38 | 31.9 |   |
| 2024-09-30 | DBAdmin | 6 | 3.6 |   |
| 2024-10-31 | FreightOps | 832 | 730.6 |   |
| 2024-10-31 | PODImages | 512 | 436.5 |   |
| 2024-10-31 | BillingAR | 224 | 195.4 |   |
| 2024-10-31 | EDIGateway | 280 | 243.5 |   |
| 2024-10-31 | ReportStaging | 152 | 119.7 |   |
| 2024-10-31 | FleetMaint | 38 | 32.3 |   |
| 2024-10-31 | DBAdmin | 6 | 3.6 |   |
| 2024-11-30 | FreightOps | 896 | 749.0 |   |
| 2024-11-30 | PODImages | 512 | 464.4 |   |
| 2024-11-30 | BillingAR | 224 | 201.6 |   |
| 2024-11-30 | EDIGateway | 280 | 247.2 |   |
| 2024-11-30 | ReportStaging | 152 | 120.7 |   |
| 2024-11-30 | FleetMaint | 40 | 32.7 |   |
| 2024-11-30 | DBAdmin | 6 | 3.6 |   |
| 2024-12-31 | FreightOps | 896 | 764.9 |   |
| 2024-12-31 | PODImages | 576 | 493.8 |   |
| 2024-12-31 | BillingAR | 240 | 205.9 |   |
| 2024-12-31 | EDIGateway | 288 | 250.7 |   |
| 2024-12-31 | ReportStaging | 152 | 121.8 |   |
| 2024-12-31 | FleetMaint | 40 | 33.3 |   |
| 2024-12-31 | DBAdmin | 6 | 3.6 |   |
| 2025-01-31 | FreightOps | 896 | 782.7 |   |
| 2025-01-31 | PODImages | 576 | 523.7 |   |
| 2025-01-31 | BillingAR | 240 | 211.1 |   |
| 2025-01-31 | EDIGateway | 288 | 253.9 |   |
| 2025-01-31 | ReportStaging | 160 | 122.3 |   |
| 2025-01-31 | FleetMaint | 40 | 33.6 |   |
| 2025-01-31 | DBAdmin | 6 | 3.6 |   |
| 2025-02-28 | FreightOps | 960 | 806.1 |   |
| 2025-02-28 | PODImages | 576 | 538.2 |   |
| 2025-02-28 | BillingAR | 240 | 216.9 |   |

… (116 more rows in the original file)

## sql\_license\_position.xlsx

[Open the file](inputs/sql_license_position.xlsx) · Excel workbook, 6 KB

**Sheet: Owned**

| product | edition | license\_type | quantity\_packs | cores\_covered | software\_assurance | sa\_paid\_through | assigned\_to |
|---|---|---|---|---|---|---|---|
| SQL Server 2022 | Standard | Core, 2-core pack | 8 | 16 | Yes | 2026-10-31 | OCSQL01 (production) |
| SQL Server 2022 | Standard | Failover rights under SA | 0 | 0 | Covered by production SA | 2026-10-31 | OCSQL02 (DR, passive) |
| Windows Server 2022 | Standard | Core, 16-core pack | 1 | 16 | No |   | OCSQL01 |
| Windows Server 2022 | Standard | Core, 16-core pack | 1 | 16 | No |   | OCSQL02 |

**Sheet: Price sheet**

| Agreement pricing confirmed by Fortification Technology Partners, 2026-07-08. Before tax. |   |   |   |
|---|---|---|---|
| Use these SA rates flat for all five years. SA on the 8 packs we own renews 2026-11-01 whichever way we go. |   |   |   |
| SA on stepped-up packs is the Enterprise rate and replaces the Standard rate. |   |   |   |
| sku\_description | unit | license\_usd | sa\_per\_year\_usd |
| SQL Server Standard, core license | 2-core pack | 3945 | 986 |
| SQL Server Enterprise, core license | 2-core pack | 15123 | 3781 |
| SQL Server step-up, Standard with SA to Enterprise | 2-core pack | 11178 | 3781 |
