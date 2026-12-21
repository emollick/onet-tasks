# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OCSQL01\_replacement\_recommendation.docx

[Open the file](output/OCSQL01_replacement_recommendation.docx) · Word document, 42 KB

**To:** Evelyn Castillo, CFO; Peter Gray, VP Operations  
**From:** Minh Pierce, Database Administrator **Through:** Sharon Morris, IT Director  
**Date:** July 16, 2026

#### Recommendation

**Buy Option B with add-on B1 from Fortification Technology Partners: \$50,560 before tax. Please sign the purchase order on Friday, July 17.** It is the lowest-cost choice that meets every service target you approved in June (IT-DB-014) through October 2031. Over five years it costs \$90,000. The other three cost \$134,120 to \$420,240. It is \$24,440 under the \$75,000 one-time limit.

**Should we go to Enterprise Edition? No.** It would add \$89,424 now and \$201,224 over five years, and the \$75,000 limit would be broken by the license alone. Our server is waiting on slow storage, and Enterprise does not fix storage. Standard Edition allows 24 cores and the new server has 16, about 41% busy at peak times in 2031. Enterprise would also let the server hold more data in memory, but once storage is fast, that would save less than a tenth of a second on a Dispatch board refresh.

#### What goes on the purchase order

| **Line (cite quotation FTP-Q-26-0718)**                                                                                                               | **Qty** | **Amount, before tax** |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------|------------------------|
| **Option B**, complete as quoted: 16-core server, 256 GB memory, four 3.84 TB drives, Windows Server, five years of 24x7 4-hour support, installation | 1       | \$44,860               |
| **Add-on B1**: two more 3.84 TB drives, six in total, shipped with the server                                                                         | 1       | \$5,700                |
| SQL Server licenses: none. The eight 2-core packs we own cover all 16 cores                                                                           | 0       | \$0                    |
| **Purchase order total (capital line 26-IT-07)**                                                                                                      |         | **\$50,560**           |

B1 is not optional. Without it, the server drops below the required 20% free space in about mid-2029 and is full before October 2031. Leave off add-on B2 (more memory, \$6,900): Standard Edition holds at most 128 GB of data in memory, and the 256 GB in the quote already covers that. Payment is due 30 days after delivery. Software Assurance on the packs we own, \$7,888 a year, renews November 1 whichever option you choose, and is ordered separately.

#### What is slowing the server down

**Storage.** Of all the time that work spends waiting inside the database, 78% is waiting on the 2018 storage unit, against 4% waiting for a processor. Reading data takes 13.6 milliseconds on average against a target of 3, and it slows to about 20 during the evening billing run. The processors are not the problem today: 52% busy at peak times, inside the 65% limit. The weekly backup takes 3 hours 25 minutes against a 2-hour target, also because of storage.

#### What Dispatch and Billing should expect

| **Average, weekdays**  | **Today**       | **Share spent waiting on storage** | **Target** | **Expected after cutover** | **Expected at 2031 volume** |
|------------------------|-----------------|------------------------------------|------------|----------------------------|-----------------------------|
| Dispatch board refresh | **5.6 sec**     | 83%                                | 2.0 sec    | 1.0 sec                    | 1.4 sec                     |
| Rate quote             | **0.87 sec**    | 73%                                | 0.5 sec    | 0.24 sec                   | 0.33 sec                    |
| POD image retrieval    | **2.3 sec**     | 88%                                | 1.5 sec    | 0.31 sec                   | 0.42 sec                    |
| Evening billing run    | **3 hr 35 min** | 76%                                | 90 min     | 54 min                     | 73 min                      |

All four miss their targets today and all four should meet them from the first day. The billing run starts at 7 p.m. and now ends around 10:35 p.m. It should end around 8 p.m. on an ordinary weekday and later at quarter-end. These are estimates: they shorten only the storage waits and take no credit for the faster processors. We will test them on a copy of production before cutover.

#### How each option does against the targets in 2031

| **Target**                               | **Limit**        | **A: keep server, new storage** | **B as quoted** | **B + B1 (buy)** | **C: 24-core server** | **Deltapoint hosting, standard** | **Deltapoint hosting, performance** |
|------------------------------------------|------------------|---------------------------------|-----------------|------------------|-----------------------|----------------------------------|-------------------------------------|
| Processor busy, peak times               | 65% or less      | **71%**                         | 41%             | 41%              | 31%                   | 56%                              | 56%                                 |
| Storage operations per second, rated     | 28,858 or more   | 110,000                         | 380,000         | 560,000          | 340,000               | **20,000**                       | 40,000                              |
| Storage delay, read / write              | 3 / 2 ms or less | 0.8 / 0.6                       | 0.2 / 0.1       | 0.2 / 0.1        | 0.2 / 0.1             | 1.1 / 1.4                        | 1.1 / 1.4                           |
| Weekly full backup                       | 2 hr or less     | 1.3 hr                          | 1.3 hr          | 1.3 hr           | 1.3 hr                | **3.9 hr**                       | 1.6 hr                              |
| Storage space still free                 | 20% or more      | 73%                             | **None, full**  | 32%              | 49%                   | 22%                              | 22%                                 |
| Survives a drive or power supply failure | Yes              | Yes                             | Yes             | Yes              | Yes                   | Yes                              | Yes                                 |
| 4-hour support to October 2031           | Yes              | Yes                             | Yes             | Yes              | Yes                   | Yes                              | Yes                                 |
| One-time cost                            | \$75,000 or less | \$67,680                        | \$44,860        | \$50,560         | **\$77,432**          | \$23,280                         | \$23,280                            |
| **Meets everything?**                    |                  | **No**                          | **No**          | **Yes**          | **No**                | **No**                           | **Yes**                             |

Red misses the target. The 2031 figures apply the shipment forecast (3,180 a day in 2026, 4,320 in 2031, up 36%) and our own database growth of about 57 GB a month.

**Response targets in 2031.** On the same estimate as the table on page 1, A, B, C and Deltapoint’s performance tier would all meet them. Deltapoint comes closest to missing: 1.8 seconds for the Dispatch board and 86 minutes for billing, before any delay on the line to its data center. Its standard tier would hit its storage ceiling at quarter-end.

**Why the others lose**

- **Option A** cures the slowness but keeps the 2018 processors. They go over the 65% limit in 2030. It also costs \$44,120 more than B + B1 over five years, including \$5,400 a year to maintain the old server.

- **Option C** performs well, but its 24 cores need four more SQL Server packs (\$15,780). That puts it \$2,432 over the spending limit, for capacity we do not need.

- **Deltapoint at its base price** is too slow on two counts: storage operations and backup. Its faster storage tier (\$1,350 more a month) meets every target, so it loses on cost alone: \$420,240, more than four times B + B1.

#### Five-year cost, November 2026 to October 2031, before tax

|                                  | **A: keep server, new storage** | **B as quoted** | **B + B1 (buy)** | **C: 24-core server** | **Deltapoint hosting, standard** | **Deltapoint hosting, performance** |
|----------------------------------|---------------------------------|-----------------|------------------|-----------------------|----------------------------------|-------------------------------------|
| Hardware, or hosting setup       | \$67,680                        | \$44,860        | \$50,560         | \$61,652              | \$7,500                          | \$7,500                             |
| New SQL Server licenses          | \$0                             | \$0             | \$0              | \$15,780              | \$15,780                         | \$15,780                            |
| **One-time total**               | **\$67,680**                    | **\$44,860**    | **\$50,560**     | **\$77,432**          | **\$23,280**                     | **\$23,280**                        |
| Maintenance or hosting, 5 years  | \$27,000                        | \$0             | \$0              | \$0                   | \$256,800                        | \$337,800                           |
| Software Assurance, added packs  | \$0                             | \$0             | \$0              | \$19,720              | \$19,720                         | \$19,720                            |
| Software Assurance, packs we own | \$39,440                        | \$39,440        | \$39,440         | \$39,440              | \$39,440                         | \$39,440                            |
| **Five-year total**              | **\$134,120**                   | **\$84,300**    | **\$90,000**     | **\$136,592**         | **\$339,240**                    | **\$420,240**                       |

B as quoted is cheaper only because it leaves out the drives we will need.

#### Dates we have to hit

| **Date**            | **What happens**                                                                                         |
|---------------------|----------------------------------------------------------------------------------------------------------|
| **Fri, July 17**    | Sign and send the purchase order                                                                         |
| **Fri, July 31**    | Last day of the Fortification quote. After this the prices are no longer held                            |
| Fri, September 11   | Server and drives delivered, eight weeks after a July 17 order. Installation, burn-in and testing follow |
| **Sun, October 4**  | Planned cutover, after quarter-end close. Fallback Sundays are October 11 and 18                         |
| **Sun, October 25** | Last cutover date allowed under IT-DB-014                                                                |
| Sat, October 31     | Manufacturer support on the present server ends                                                          |

#### What this depends on

Speeds and processor ratings are the suppliers’ figures, not our measurements. There is room for error: Option B would still meet the processor target if it delivered a third less than its rating, and storage space holds if our data grows up to 31% faster than it has. If testing in September falls short, we stay on the present server and settle it with Fortification before October 25. The calculations are in the accompanying workbook, OCSQL01_replacement_workbook.xlsx.

## OCSQL01\_replacement\_workbook.xlsx

[Open the file](output/OCSQL01_replacement_workbook.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| OCSQL01 replacement: results |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every figure on this sheet is a formula. Change the blue cells on Inputs, Options or Prices and it recalculates. |   |   |   |   |   |   |   |
| Buy Option B with add-on B1. Stay on SQL Server Standard Edition. |   |   |   |   |   |   |   |
| Check: with the current inputs, B + B1 meets every platform and response target and is the cheapest that does. |   |   |   |   |   |   |   |
| Against the 2031 targets | Limit | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| P1  CPU, 95th percentile | 0.65 | 0.7121 | 0.4135 | 0.4135 | 0.3064 | 0.5573 | 0.5573 |
| P2  Rated IOPS | 28857.6 | 110000 | 380000 | 560000 | 340000 | 20000 | 40000 |
| P3  Data reads, ms | 3 | 0.8 | 0.2 | 0.2 | 0.2 | 1.1 | 1.1 |
| P3  Log writes, ms | 2 | 0.6 | 0.1 | 0.1 | 0.1 | 1.4 | 1.4 |
| P4  Weekly full backup, hours | 2 | 1.345 | 1.345 | 1.345 | 1.345 | 3.8736 | 1.614 |
| P5  Space free, October 2031 | 0.2 | 0.7317 | -0.02 | 0.32 | 0.49 | 0.2166 | 0.2166 |
| P6  Survives one drive or power supply failure | yes | yes | yes | yes | yes | yes | yes |
| P7  4-hour support through October 2031 | yes | yes | yes | yes | yes | yes | yes |
| One-time spending | 75000 | 67680 | 44860 | 50560 | 77432 | 23280 | 23280 |
| Targets and limits missed |   | 1 | 1 | 0 | 1 | 2 | 0 |
| Meets everything? |   | FAIL | FAIL | PASS | FAIL | FAIL | PASS |
| Five-year cost, before tax |   | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| One-time |   | 67680 | 44860 | 50560 | 77432 | 23280 | 23280 |
| Five-year total |   | 134120 | 84300 | 90000 | 136592 | 339240 | 420240 |
| more (less) than B + B1 |   | 44120 | -5700 | 0 | 46592 | 249240 | 330240 |
| Response times, Option B + B1 | Target | Today | Of which storage | At cutover | At 2031 load |   |   |
| Dispatch board refresh, s | 2 | 5.63 | 0.8259 | 1.0483 | 1.4241 |   |   |
| Rate quote, s | 0.5 | 0.87 | 0.7299 | 0.2444 | 0.3321 |   |   |
| POD image retrieval, s | 1.5 | 2.29 | 0.8777 | 0.3095 | 0.4205 |   |   |
| Evening billing run, minutes | 90 | 215 | 0.7581 | 53.6726 | 72.9138 |   |   |
| Growth in use |   |   |   |   |   |   |   |
| Shipments per day, 2026 to 2031, yearly growth | 0.0632 |   |   |   |   |   |   |
| Load growth, 2031 over 2026 | 0.3585 |   |   |   |   |   |   |
| Database growth, GB per month | 57.4506 |   |   |   |   |   |   |
| Red = misses the target. Deltapoint is shown at both storage tiers because the standard tier in the base price misses two targets. Option B is shown with and without B1 because B as quoted runs out of space. |   |   |   |   |   |   |   |
| Sheets: Inputs, Options, Prices (change these) \| Current load, Projection 2031, Targets test, Response, Cost, Enterprise, Margins, Dates (results) \| Data\_ sheets (source data). |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: growth, targets and rules |   |   |   |
|---|---|---|---|
| Blue on cream = type over it. Source for each is in column D. |   |   |   |
| Growth |   |   |   |
| Average shipments per day | IT-DB-014 | Used | Source / note |
| 2024 | 2940 | 2940 | IT-DB-014 section 5. Actual |
| 2025 | 3060 | 3060 | IT-DB-014 section 5. Actual |
| 2026 | 3180 | 3180 | IT-DB-014 section 5. Actual to May, forecast after |
| 2027 | 3340 | 3340 | IT-DB-014 section 5. Forecast |
| 2028 | 3690 | 3690 | IT-DB-014 section 5. Forecast; Shreveport terminal opens March 2028 |
| 2029 | 3910 | 3910 | IT-DB-014 section 5. Forecast |
| 2030 | 4110 | 4110 | IT-DB-014 section 5. Forecast |
| 2031 | 4320 | 4320 | IT-DB-014 section 5. Forecast |
| CHANGE ME: shipment growth per year, 2026 to 2031 (blank = use forecast) |   | 0.0632 | Column C shows the yearly rate in use. Type e.g. 8% in column B to override the forecast. |
| Load growth factor, 2031 over 2026 |   | 1.3585 | IT-DB-014 section 4: CPU and IOPS scale with average shipments per day |
| CHANGE ME: database growth, as % of measured monthly growth | 1 |   | 100% = our own two-year history. 125% = a quarter faster. |
| Project data size to | 2031-10-31 |   | IT-DB-014 sections 1 and 3 |
| Targets (IT-DB-014 sections 2, 3 and 6) |   |   |   |
| P1  CPU, 95th percentile in the operating window, at most | 0.65 |   |   |
| P2  Headroom on peak five-minute IOPS | 0.25 |   |   |
| P3  Data file reads, average ms, at most | 3 |   |   |
| P3  Log writes, average ms, at most | 2 |   |   |
| P4  Weekly full backup, hours, at most | 2 |   |   |
| P5  Usable space still free in October 2031, at least | 0.2 |   | Data, log and tempdb files all on the volume |
| Dispatch board refresh, seconds, at most | 2 |   | Ngozi Hamilton, Dispatch |
| Rate quote, seconds, at most | 0.5 |   | Customer service |
| POD image retrieval, seconds, at most | 1.5 |   | Opal Guzman, Billing |
| Evening billing run, minutes, at most | 90 |   | Opal Guzman, Billing |
| One-time spending limit, before tax, including new software licenses | 75000 |   | Capital line 26-IT-07 |
| Cutover no later than | 2026-10-25 |   | Sunday |
| How load is measured |   |   |   |
| Operating window starts, hour | 6 |   | Monday to Friday, IT-DB-014 section 4 |
| Operating window ends, hour | 24 |   |   |
| Company holiday in the collection period | 2026-07-03 |   | Independence Day observed, IT-DB-014 section 4 |
| Further holiday (blank) |   |   | June 19 ran at normal load, so it is treated as a working day |
| Evening billing run starts, hour | 19 |   | Read from the performance data: load steps up at 19:00 every working day |
| Full backup compression, to 1 | 1.6 |   | Keoni Ramos, July 6. Includes POD images. |
| Backup appliance, MB/s of compressed data | 900 |   | Keoni Ramos, July 6. Existing appliance in Jackson, not being replaced. |
| Bytes in one SQL Server GB | 1073741824 |   | SQL Server counts 1,024-based GB; drives and quotes count 1,000-based. See Current load, backup cross-check. |
| Physical cores today | 16 |   | DMV snapshot, Server sheet |
| Logical processors today | 32 |   | DMV snapshot, Server sheet |

**Sheet: Options**

| Options: what each one delivers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Supplier ratings and terms. Blue on cream = type over it. |   |   |   |   |   |   |   |
| Item | Unit | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| CPU rating, Tarrant tool release 26.2 (today = 108) | rating | 108 | 186 | 186 | 251 | 138 | 138 |
| Cores to license for SQL Server | cores | 16 | 16 | 16 | 24 | 24 | 24 |
| Memory | GB | 128 | 256 | 256 | 384 | 256 | 256 |
| Usable capacity | decimal TB | 29.2 | 7.68 | 11.52 | 15.36 | 10 | 10 |
| Rated IOPS | IOPS | 110000 | 380000 | 560000 | 340000 | 20000 | 40000 |
| Average read latency | ms | 0.8 | 0.2 | 0.2 | 0.2 | 1.1 | 1.1 |
| Average write latency | ms | 0.6 | 0.1 | 0.1 | 0.1 | 1.4 | 1.4 |
| Sequential read | MB/s | 2600 | 11000 | 16000 | 11000 | 500 | 1200 |
| Backup appliance limit applies? | 1 = yes | 1 | 1 | 1 | 1 | 0 | 0 |
| Survives loss of any one drive or power supply (P6) | yes / no | yes | yes | yes | yes | yes | yes |
| 4-hour hardware support through October 2031 (P7) | yes / no | yes | yes | yes | yes | yes | yes |
| Delivery or service start after order | weeks | 6 | 8 | 8 | 10 | 6 | 6 |
| Burn-in before cutover | days | 7 | 7 | 7 | 7 | 7 | 7 |
| Evidence. P6: A, dual-controller array with dual-drive parity and redundant power; B and C, RAID 10, mirrored boot pair, redundant power supplies and protected write cache; Deltapoint, redundant power and drives with automatic restart on a second host. The quote does not describe OCSQL01's own … |   |   |   |   |   |   |   |
| P7: A, third-party maintenance for OCSQL01 (4-hour on-site) at \$5,400 a year through October 2031, plus 60-month array support. B and C, 60-month 4-hour support, November 1, 2026 to October 31, 2031. Deltapoint, 4-hour hardware response for the life of the agreement; a 60-month term that starts in … |   |   |   |   |   |   |   |
| Storage figures are supplier ratings (Fortification: 8 KB, 70% read, random). They have not been measured here. Capacity is after RAID in decimal terabytes; Deltapoint's 10,000 GB is taken as decimal. |   |   |   |   |   |   |   |
| Backups: at Deltapoint they go to the Deltapoint repository, so the Jackson appliance does not apply and the storage tier sets the speed. The proposal does not say whether the backup's writes share the same MB/s limit; if they do, the performance tier would also miss the two-hour target. |   |   |   |   |   |   |   |
| Burn-in of one week is Fortification's request. The same week is assumed for Deltapoint. |   |   |   |   |   |   |   |

**Sheet: Prices**

| Prices: quotes, hosting and licenses, before tax |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue on cream = type over it. Totals feed the Cost sheet. |   |   |   |   |   |   |
| Option | Part | Description | Qty | Unit \$ | Amount \$ | Note |
| A | CV-C220-12N | Corvane C220 all-flash array, dual controller, 12 x 3.84 TB NVMe | 1 | 46800 | 46800 |   |
| A | CV-SUP5-4H | C220 support, 24x7, 4-hour on-site, 60 months | 1 | 9600 | 9600 |   |
| A | NIC-25G2-R | Dual-port 25 GbE adapter for existing OCSQL01 | 2 | 590 | 1180 |   |
| A | SW-25G-12 | 12-port 25 GbE storage switch | 2 | 2950 | 5900 |   |
| A | SVC-ARR | Rack, configure, present volumes, assist with data move | 1 | 4200 | 4200 |   |
| B | TS260-CH | Tarrant TS260 2U server chassis, 2-socket board, one socket populated | 1 | 7150 | 7150 |   |
| B | CPU-6724P | Intel Xeon 6724P, 16 cores, 3.6 GHz base | 1 | 3640 | 3640 |   |
| B | MEM-32R5 | 32 GB DDR5 RDIMM (256 GB total) | 8 | 780 | 6240 |   |
| B | RC-NV10 | Hardware RAID controller for NVMe, protected write cache | 1 | 1980 | 1980 |   |
| B | NV-384MU | 3.84 TB NVMe SSD, mixed use, 3 DWPD (RAID 10) | 4 | 2850 | 11400 |   |
| B | BOOT-M2 | Mirrored boot pair, 960 GB | 1 | 860 | 860 |   |
| B | NIC-25G2 | Dual-port 25 GbE adapter | 1 | 590 | 590 |   |
| B | PSU-R | Redundant hot-plug power supplies, pair | 1 | 720 | 720 |   |
| B | WS-16 | Windows Server Standard, 16 cores, downgrade rights to 2022 | 1 | 1180 | 1180 |   |
| B | TS-SUP5-4H | Server support, 24x7, 4-hour on-site, 60 months | 1 | 7900 | 7900 |   |
| B | SVC-SRV | Burn-in, rack, RAID and firmware configuration | 1 | 3200 | 3200 |   |
| B1 | B1 | Two more 3.84 TB mixed-use NVMe drives, 6 in total, one RAID 10 group | 1 | 5700 | 5700 |   |
| B2 | B2 | Memory raised from 256 GB to 512 GB (8 x 64 GB). Not recommended. | 1 | 6900 | 6900 |   |
| C | TS260-CH | Tarrant TS260 2U server chassis, 2-socket board, one socket populated | 1 | 7150 | 7150 |   |
| C | CPU-6527P | Intel Xeon 6527P, 24 cores, 3.0 GHz base | 1 | 4980 | 4980 |   |
| C | MEM-48R5 | 48 GB DDR5 RDIMM (384 GB total) | 8 | 1140 | 9120 |   |
| C | RC-NV10 | Hardware RAID controller for NVMe, protected write cache | 1 | 1980 | 1980 |   |
| C | NV-768RI | 7.68 TB NVMe SSD, read intensive, 1 DWPD (RAID 10) | 4 | 5240 | 20960 |   |
| C | BOOT-M2 | Mirrored boot pair, 960 GB | 1 | 860 | 860 |   |
| C | NIC-25G2 | Dual-port 25 GbE adapter | 1 | 590 | 590 |   |
| C | PSU-R11 | Redundant hot-plug power supplies, 1100 W, pair | 1 | 840 | 840 |   |
| C | WS-24 | Windows Server Standard, 24 cores, downgrade rights to 2022 | 1 | 1772 | 1772 |   |
| C | TS-SUP5-4H+ | Server support, 24x7, 4-hour on-site, 60 months | 1 | 10200 | 10200 |   |
| C | SVC-SRV | Burn-in, rack, RAID and firmware configuration | 1 | 3200 | 3200 |   |
| Totals by quote option |   |   |   |   |   |   |
| A |   | One-time total, Fortification FTP-Q-26-0718 |   |   | 67680 | Agrees to quote |
| B |   | One-time total, Fortification FTP-Q-26-0718 |   |   | 44860 | Agrees to quote |
| B1 |   | Add-on |   |   | 5700 | Agrees to quote |
| B2 |   | Add-on |   |   | 6900 | Agrees to quote |
| C |   | One-time total, Fortification FTP-Q-26-0718 |   |   | 61652 | Agrees to quote |
| Recurring and hosting charges |   |   |   |   |   |   |
|   |   | OCSQL01 third-party hardware maintenance, per year (Option A only) |   | 5400 |   | FTP-Q-26-0718 page 1 |
|   |   | Deltapoint setup and migration assistance, one time |   | 7500 |   | DP-2026-0391 |
|   |   | Deltapoint monthly service |   | 4280 |   | DP-2026-0391 |
|   |   | Deltapoint performance tier, added per month |   | 1350 |   | DP-2026-0391 |
| SQL Server licenses, per 2-core pack (license workbook, confirmed July 8, 2026) |   |   |   |   |   |   |
|   |   | Standard, license |   | 3945 |   |   |
|   |   | Standard, Software Assurance (SA) per year |   | 986 |   |   |
|   |   | Enterprise, license |   | 15123 |   |   |
|   |   | Enterprise, SA per year |   | 3781 |   |   |
|   |   | Step-up, Standard with SA to Enterprise, license |   | 11178 |   |   |
|   |   | Standard packs owned (2 cores each, all on OCSQL01) |   | 8 |   | SA paid through October 31, 2026 |

**Sheet: Current load**

| Current load on OCSQL01, June 15 to July 5, 2026 |   |   |   |   |
|---|---|---|---|---|
| Calculated from the Data\_ sheets. |   |   |   |   |
| Measure | Value | Target | Result | How it is worked out |
| CPU and storage load, operating window |   |   |   |   |
| Five-minute samples in the window | 3024 |   |   | 14 working days x 216 samples. Weekends and July 3 excluded. |
| CPU, average | 0.3996 |   |   |   |
| CPU, 95th percentile | 0.5242 | 0.65 | PASS | Passes today. CPU is not what makes the server slow. |
| Highest five-minute total IOPS | 16993.9 |   |   | Data reads + writes, log writes, tempdb reads + writes. Log reads are not in the collection; File IO shows about 2 a second. |
| Time of that peak | 2026-07-01 19:25 |   |   | Quarter-end close, evening billing run |
| Data file read latency, average ms | 13.6162 | 3 | FAIL | Weighted by number of reads |
| Log write latency, average ms | 4.4807 | 2 | FAIL | Weighted by number of writes |
| Data file read latency during the evening billing run, ms | 20.4622 |   |   | From 19:00 for the measured average length of the run |
| Log write latency during the evening billing run, ms | 6.6348 |   |   |   |
| CPU during the first hour of the billing run, average | 0.4773 |   |   |   |
| What sessions wait for, since June 21 restart |   |   |   |   |
| All storage waits | 0.7816 |   |   | Reading data + writing the log + other storage |
| Reading data from disk | 0.5643 |   |   |   |
| Writing the transaction log | 0.1968 |   |   |   |
| Other storage | 0.0205 |   |   |   |
| Parallel query coordination | 0.0919 |   |   |   |
| Waiting for a CPU | 0.0443 |   |   |   |
| Locking | 0.0368 |   |   |   |
| Network / client | 0.0292 |   |   |   |
| Waiting for memory | 0.0065 |   |   |   |
| In-memory latches | 0.0097 |   |   |   |
| Response times, weekdays June 22 to July 3 |   |   |   |   |
| Dispatch board refresh, s | 5.63 | 2 | FAIL |   |
| of which waiting on storage | 0.8259 |   |   | (Data read wait + log wait) / elapsed time |
| Rate quote, s | 0.87 | 0.5 | FAIL |   |
| of which waiting on storage | 0.7299 |   |   | (Data read wait + log wait) / elapsed time |
| POD image retrieval, s | 2.29 | 1.5 | FAIL |   |
| of which waiting on storage | 0.8777 |   |   | (Data read wait + log wait) / elapsed time |
| Evening billing run, minutes | 215 | 90 | FAIL |   |
| of which waiting on storage | 0.7581 |   |   | (Data read wait + log wait) / elapsed time |
| Size and backup |   |   |   |   |
| Data in use, June 30, 2026, SQL Server GB | 2816.8 |   |   |   |
| Data files allocated, June 30, 2026, SQL Server GB | 3022 |   |   | Agrees to the File IO sheet |
| Data files per the File IO sheet | 3022 |   |   | Cross-check |
| Transaction log files, GB | 220 |   |   |   |
| tempdb files, GB | 160 |   |   |   |
| Data volume F: size, GB | 4096 |   |   | DMV snapshot, Server sheet |
| Data read by one Sunday full backup, decimal GB | 3008.23 |   |   | Average of three Sundays from the performance data |
| Same figure in 1,024-based GB | 2801.63 |   |   | Within 1% of the data in use. This confirms that SQL Server sizes are 1,024-based and that a full backup reads used data, not allocated space. |
| Full backup length today, hours | 3.4167 | 2 | FAIL | 3 hours 25 minutes, Keoni Ramos, July 6 |

**Sheet: Projection 2031**

| Projection to October 2031 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CPU and IOPS follow shipments per day; data size follows our own month-end history (IT-DB-014 section 4). |   |   |   |   |   |   |   |
| CPU and storage load by year |   |   |   |   |   |   |   |
| Measure | Unit | 2026 | 2027 | 2028 | 2029 | 2030 | 2031 |
| Average shipments per day | per day | 3180 | 3340 | 3690 | 3910 | 4110 | 4320 |
| Growth over 2026 | factor | 1 | 1.0503 | 1.1604 | 1.2296 | 1.2925 | 1.3585 |
| CPU p95: Option A (today's processors) | % | 0.5242 | 0.5506 | 0.6083 | 0.6445 | 0.6775 | 0.7121 |
| CPU p95: Option B | % | 0.3044 | 0.3197 | 0.3532 | 0.3743 | 0.3934 | 0.4135 |
| CPU p95: Option C | % | 0.2256 | 0.2369 | 0.2617 | 0.2773 | 0.2915 | 0.3064 |
| CPU p95: Deltapoint | % | 0.4103 | 0.4309 | 0.476 | 0.5044 | 0.5302 | 0.5573 |
| Highest five-minute IOPS | IOPS | 16993.9 | 17848.9 | 19719.3 | 20895 | 21963.8 | 23086.1 |
| IOPS the storage must be rated for | IOPS | 21242.4 | 22311.2 | 24649.2 | 26118.8 | 27454.8 | 28857.6 |
| Database size at October 2031, SQL Server GB |   |   |   |   |   |   |   |
| Database | Used, June 2026 | Growth per month (trend) | Fit (R squared) | Used, Oct 2031 | Allocated, June 2026 | Allocated / used today | Allocated, Oct 2031 |
| FreightOps | 1121.2 | 19.672 | 0.9994 | 2380.21 | 1216 | 1.0846 | 2581.46 |
| PODImages | 998.4 | 28.0408 | 0.9996 | 2793.01 | 1024 | 1.0256 | 2864.63 |
| BillingAR | 297.6 | 5.0975 | 0.9996 | 623.837 | 320 | 1.0753 | 670.793 |
| EDIGateway | 216 | 3.2466 | 0.9983 | 423.78 | 240 | 1.1111 | 470.867 |
| ReportStaging | 137.8 | 0.8965 | 0.9996 | 195.179 | 168 | 1.2192 | 237.953 |
| FleetMaint | 42.2 | 0.4972 | 0.9991 | 74.0228 | 48 | 1.1374 | 84.1965 |
| DBAdmin | 3.6 | 0 | flat | 3.6 | 6 | 1.6667 | 6 |
| Total | 2816.8 | 57.4506 |   | 6493.64 | 3022 | 1.0728 | 6915.9 |
| Months from last month-end to the end date | 64 |   |   |   |   |   |   |
| Log files + tempdb, kept at present size | 380 |   |   |   |   |   |   |
| All files on the volume, October 2031, SQL Server GB | 7295.9 |   |   |   |   |   |   |
| the same in decimal TB, as drives are sold | 7.8339 |   |   |   |   |   |   |
| Data a full backup reads, October 2031, decimal GB | 6972.49 |   |   |   |   |   |   |
| EDIGateway trend starts in February 2025, after the one-time archive and purge. Using the raw two-year change would understate growth by about 4 GB a month. |   |   |   |   |   |   |   |
| Growth in every database has been a straight line (R squared above 0.99), so it is projected in GB per month, not as a compounding percentage. Files are assumed to keep today's ratio of allocated to used space. |   |   |   |   |   |   |   |

**Sheet: Targets test**

| Each option against each platform target at 2031 load |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Figure first, then pass or fail. |   |   |   |   |   |   |   |
| Target | Limit | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| P1  CPU, 95th percentile at 2031 load | 0.65 | 0.7121 | 0.4135 | 0.4135 | 0.3064 | 0.5573 | 0.5573 |
| result |   | FAIL | PASS | PASS | PASS | PASS | PASS |
| P2  Rated IOPS | 28857.6 | 110000 | 380000 | 560000 | 340000 | 20000 | 40000 |
| result |   | PASS | PASS | PASS | PASS | FAIL | PASS |
| P3  Data file reads, ms | 3 | 0.8 | 0.2 | 0.2 | 0.2 | 1.1 | 1.1 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| P3  Log writes, ms | 2 | 0.6 | 0.1 | 0.1 | 0.1 | 1.4 | 1.4 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| P4  Weekly full backup in October 2031, hours | 2 | 1.345 | 1.345 | 1.345 | 1.345 | 3.8736 | 1.614 |
| result |   | PASS | PASS | PASS | PASS | FAIL | PASS |
| P5  Space still free in October 2031 | 0.2 | 0.7317 | -0.02 | 0.32 | 0.49 | 0.2166 | 0.2166 |
| result |   | PASS | FAIL | PASS | PASS | PASS | PASS |
| P6  Survives loss of any one drive or power supply | yes | yes | yes | yes | yes | yes | yes |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| P7  4-hour support through October 2031 | yes | yes | yes | yes | yes | yes | yes |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| One-time spending, before tax | 75000 | 67680 | 44860 | 50560 | 77432 | 23280 | 23280 |
| result |   | PASS | PASS | PASS | FAIL | PASS | PASS |
| Targets and limits missed |   | 1 | 1 | 0 | 1 | 2 | 0 |
| Meets everything? |   | FAIL | FAIL | PASS | FAIL | FAIL | PASS |
| P1: measured 95th percentile x shipment growth x (108 / option rating).   P2: highest five-minute total x shipment growth x 1.25.   P4: data in use / the slowest step. On site the appliance sets the pace (900 MB/s compressed x 1.6 = 1,440 MB/s of data), so faster drives do not shorten it. |   |   |   |   |   |   |   |
| P5: capacity is compared in the same unit: SQL Server counts in 1,024-based GB, drives are sold in decimal TB, and 1 SQL Server GB = 1.074 decimal GB. On the planned growth, ignoring the difference would flatter free space by 5 to 7 points but would not change any pass or fail. |   |   |   |   |   |   |   |

**Sheet: Response**

| Response times: today, at cutover and at 2031 load |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Estimates built from the Query Store breakdown. Storage waits shrink with storage latency; everything else is left as measured. |   |   |   |   |   |   |   |
| Where the time goes today |   |   |   |   |   |   |   |
| Transaction | Target | Average today | CPU | Reading data | Writing log | Locks | Other |
| Dispatch board refresh, s | 2 | 5.63 | 0.69 | 4.65 | 0 | 0.17 | 0.12 |
| Rate quote, s | 0.5 | 0.87 | 0.145 | 0.62 | 0.015 | 0.06 | 0.03 |
| POD image retrieval, s | 1.5 | 2.29 | 0.06 | 2.01 | 0 | 0.01 | 0.21 |
| Evening billing run, minutes | 90 | 215 | 48 | 148 | 15 | 2 | 2 |
| Estimate at cutover (2026 load) |   |   |   |   |   |   |   |
| Transaction | Target | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| Dispatch board refresh, s | 2 | 1.2532 | 1.0483 | 1.0483 | 1.0483 | 1.3557 | 1.3557 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Rate quote, s | 0.5 | 0.2734 | 0.2444 | 0.2444 | 0.2444 | 0.2898 | 0.2898 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| POD image retrieval, s | 1.5 | 0.3981 | 0.3095 | 0.3095 | 0.3095 | 0.4424 | 0.4424 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Evening billing run, minutes | 90 | 59.1428 | 53.6726 | 53.6726 | 53.6726 | 63.1213 | 63.1213 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Estimate at 2031 load, every part scaled up with shipments |   |   |   |   |   |   |   |
| Transaction | Target | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| Dispatch board refresh, s | 2 | 1.7025 | 1.4241 | 1.4241 | 1.4241 | 1.8416 | 1.8416 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Rate quote, s | 0.5 | 0.3715 | 0.3321 | 0.3321 | 0.3321 | 0.3937 | 0.3937 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| POD image retrieval, s | 1.5 | 0.5408 | 0.4205 | 0.4205 | 0.4205 | 0.601 | 0.601 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Evening billing run, minutes | 90 | 80.3449 | 72.9138 | 72.9138 | 72.9138 | 85.7496 | 85.7496 |
| result |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Method: data-read wait x (new read latency / measured read latency) + log wait x (new write latency / measured write latency) + CPU, lock and other time as measured. Billing uses the latency measured during the billing run; the others use the whole operating window. |   |   |   |   |   |   |   |
| Cautious on purpose: no credit is taken for faster processors, and the 2031 block lengthens every call by the full shipment growth although most single calls should not grow that much. |   |   |   |   |   |   |   |
| Deltapoint: the 3 ms network round trip between Jackson and the data center is not included, because the number of round trips per screen is not known. It can only add time. The standard tier is capped at 20,000 IOPS; the projected 2031 peak is above that, so its evening and quarter-end times would … |   |   |   |   |   |   |   |
| These are estimates. They are to be proved with a restored copy of production during burn-in, before cutover. The billing run ends when its slowest session ends; figures are the average session. |   |   |   |   |   |   |   |

**Sheet: Cost**

| Five-year cost, November 2026 to October 2031, before tax |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same period and same rules for every option. |   |   |   |   |   |   |
| Cost, before tax | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| Hardware, Windows, support and installation; or hosting setup | 67680 | 44860 | 50560 | 61652 | 7500 | 7500 |
| SQL Server Standard packs to add (2 cores each) | 0 | 0 | 0 | 4 | 4 | 4 |
| New SQL Server licenses | 0 | 0 | 0 | 15780 | 15780 | 15780 |
| One-time total | 67680 | 44860 | 50560 | 77432 | 23280 | 23280 |
| Within the one-time spending limit? | PASS | PASS | PASS | FAIL | PASS | PASS |
| Over (under) the limit | -7320 | -30140 | -24440 | 2432 | -51720 | -51720 |
| Yearly |   |   |   |   |   |   |
| SA on the 8 packs we own, per year (same for all) | 7888 | 7888 | 7888 | 7888 | 7888 | 7888 |
| SA on added packs, per year | 0 | 0 | 0 | 3944 | 3944 | 3944 |
| Server maintenance or hosting, per year | 5400 | 0 | 0 | 0 | 51360 | 67560 |
| Yearly total | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Cash by year |   |   |   |   |   |   |
| One-time, at purchase | 67680 | 44860 | 50560 | 77432 | 23280 | 23280 |
| Year 1: November 2026 to October 2027 | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Year 2: November 2027 to October 2028 | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Year 3: November 2028 to October 2029 | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Year 4: November 2029 to October 2030 | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Year 5: November 2030 to October 2031 | 13288 | 7888 | 7888 | 11832 | 63192 | 79392 |
| Five-year total | 134120 | 84300 | 90000 | 136592 | 339240 | 420240 |
| more (less) than B + B1 | 44120 | -5700 | 0 | 46592 | 249240 | 330240 |
| five-year total without SA on the 8 packs we own | 94680 | 44860 | 50560 | 97152 | 299800 | 380800 |
| SA is held flat for five years, as the license workbook instructs. No inflation or discounting. Nothing is assumed for power, cooling or staff time. |   |   |   |   |   |   |
| Deltapoint requires one SQL Server core license with active SA for each of the 24 virtual processors, hence 4 more packs. Option C has 24 physical cores and needs the same 4. |   |   |   |   |   |   |
| Deltapoint billing starts when the service starts. Any weeks before November 1, 2026 would be extra and are not counted here. |   |   |   |   |   |   |
| Not included for any option: OCSQL02 in Meridian, which has its own line in the 2027 plan. |   |   |   |   |   |   |

**Sheet: Enterprise**

| Enterprise Edition: do we need it? |   |   |   |   |
|---|---|---|---|---|
| No. Option B is inside the Standard core limit, and fast storage removes the reason to want a bigger cache. |   |   |   |   |
| What Enterprise would change | Standard allows | We would use | Still inside Standard? | Why |
| Processor cores for one SQL Server 2022 instance | 24 | 16 | yes | Option B has 16 cores, 41% busy (95th percentile) at 2031 load. |
| Memory for caching data, GB | 128 | 128 | at the cap | B2 (512 GB) would not raise this cap, so it would sit mostly idle. 256 GB covers the 128 GB cache plus Windows and SQL Server's other memory. |
| What a bigger cache could gain on the new server (Option B + B1, at cutover) |   |   |   |   |
| Transaction | Estimate | If no read ever touched disk | Gain | Comment |
| Dispatch board refresh, s | 1.0483 | 0.98 | 0.0683 | The most extra memory could ever save |
| Rate quote, s | 0.2444 | 0.2353 | 0.0091 |   |
| POD image retrieval, s | 0.3095 | 0.28 | 0.0295 |   |
| Evening billing run, minutes | 53.6726 | 52.2261 | 1.4466 |   |
| What it would cost on Option B + B1 |   |   |   |   |
| Item | Amount |   |   | How |
| Step-up license, 8 packs | 89424 |   |   | \$11,178 a pack |
| One-time total with Option B + B1 | 139984 |   |   | Against the \$75,000 limit |
| over the limit by | 64984 |   |   |   |
| Extra SA per year | 22360 |   |   | Enterprise rate replaces the Standard rate |
| Extra cost over five years | 201224 |   |   |   |
| Revisit only if one database server ever needs more than 24 cores, or HaulLogic needs a feature that only Enterprise has. The edition limits above are Microsoft's published limits for SQL Server 2022; they are not in the file set. |   |   |   |   |

**Sheet: Margins**

| How far things can move before the answer changes |   |   |   |
|---|---|---|---|
| Break-even points, recalculated live. |   |   |   |
| Question | Break-even | Used in the plan | Reading |
| CPU rating the new server needs to pass P1 in 2031 | 118.324 | 186 | Option B passes unless it delivers 36% less than its supplier rating. |
| Shipments per day in 2031 at which Option B reaches the CPU limit | 6790.85 | 4320 | Break-even against the 2031 forecast. |
| Shipments per day at which Option A reaches the CPU limit | 3943.08 | 4110 | The plan column is the 2030 forecast. If it is the higher of the two, Option A misses the CPU target from 2030. |
| Option B as quoted: date it drops below 20% free | 2029-07-30 | 2031-10-31 | Why B1 goes on the purchase order now. |
| Data growth, GB per month, at which B + B1 drops below 20% free | 75.4572 | 57.4506 | Room for growth 31% faster than planned. |
| Data growth if it sped up in step with shipments, GB per month | 70.5617 | 57.4506 | Still under the break-even in the row above. |
| Backup compression below which P4 fails on site, to 1 | 1.076 | 1.6 | POD images barely compress and their share is rising, so the ratio may slip. There is room. |
| CPU on Option B during the first billing hour at 2031 load, billing at full speed | 0.4623 | 0.65 | Faster storage squeezes the same billing work into about an hour, so CPU rises in that hour. |
| the same for Option A | 0.7755 | 0.65 | Option A keeps the 2018 processors. |
| Reduction in Option C needed to meet the spending limit | 2432 | 77432 | Even then C buys capacity we do not need, and costs more over five years. |
| Deltapoint monthly charge (performance tier) at which it matches B + B1 | 126 | 5630 | Hosting cannot be negotiated into contention. |

**Sheet: Dates**

| Dates |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change the order date to see the effect. |   |   |   |   |   |   |   |
| Order date | 2026-07-17 |   |   |   |   |   |   |
| By option |   | A: keep server, new storage | B as quoted: 16-core server | B + B1: with six drives | C: 24-core server | Deltapoint, standard tier | Deltapoint, performance tier |
| Quote or proposal valid through |   | 2026-07-31 | 2026-07-31 | 2026-07-31 | 2026-07-31 | 2026-08-07 | 2026-08-07 |
| Delivery or service start |   | 2026-08-28 | 2026-09-11 | 2026-09-11 | 2026-09-25 | 2026-08-28 | 2026-08-28 |
| Earliest Sunday after burn-in |   | 2026-09-06 | 2026-09-20 | 2026-09-20 | 2026-10-04 | 2026-09-06 | 2026-09-06 |
| In time for the cutover deadline? |   | PASS | PASS | PASS | PASS | PASS | PASS |
| Last order date, from quote expiry and deadline |   | 2026-07-31 | 2026-07-31 | 2026-07-31 | 2026-07-31 | 2026-08-07 | 2026-08-07 |
| Plan for Option B + B1 |   |   |   |   |   |   |   |
| Step | Date |   |   |   |   |   |   |
| Purchase order signed and sent | 2026-07-17 |   |   |   |   |   |   |
| Fortification quote expires | 2026-07-31 |   |   |   |   |   |   |
| Server and extra drives delivered (8 weeks) | 2026-09-11 |   |   |   |   |   |   |
| Install and burn-in starts; test with a copy of production | 2026-09-14 |   |   |   |   |   |   |
| Quarter-end close: no changes to production | 2026-09-30 |   |   |   |   |   |   |
| Cutover, planned | 2026-10-04 |   |   |   |   |   |   |
| Last possible cutover Sunday (fallbacks: October 11 and 18) | 2026-10-25 |   |   |   |   |   |   |
| Manufacturer support and paid SA on OCSQL01 end | 2026-10-31 |   |   |   |   |   |   |
| SA renewal on the 8 packs and five-year server support start | 2026-11-01 |   |   |   |   |   |   |
| The earliest Sunday is September 20. October 4 is planned so that the new server is tested properly and the cutover falls after quarter-end close. Even an order placed on July 31 allows cutover on October 11. |   |   |   |   |   |   |   |

… (5 more sheets in the original file: Data\_Perfmon, Data\_DBSize, Data\_Waits, Data\_FileIO, Data\_Transactions)
