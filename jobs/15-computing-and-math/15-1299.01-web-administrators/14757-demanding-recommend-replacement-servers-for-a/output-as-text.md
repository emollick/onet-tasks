# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## memo\_new\_portal\_servers.docx

[Open the file](output/memo_new_portal_servers.docx) · Word document, 41 KB

**Memo**

**To:** Floyd Cruz, President  
**From:** Jordan Ward, Web Administrator  
**Copy:** Donna Papadakis, Christine Fisher  
**Date:** August 19, 2026  
**Subject:** New portal servers: what to sign this Friday (WEB-1187)

**Please sign the Preston Ridge order for \$37,100, before sales tax, this Friday, August 21.** It buys two new servers, one for the website and one for its database, with installation and five years of support. Their quote was \$111,500. I cut it down using the parts and prices in the back of the same quote.

- **It fits the money.** It is \$6,900 under the \$44,000 you approved. Hosting stays at \$1,150 a month.

- **It should last five years.** I sized it for October 2031, with our seats growing 8% a year and Red River on top.

- **There is one more bill, in 2029:** about \$16,500 for database licenses. The servers themselves stay.

- **The date matters.** One part takes seven weeks, and the new database has to be running before the Red River copy starts on November 2. Signing on August 28 still works, with no spare weekend. September 4 is too late.

- **One check comes first.** The price depends on database licenses we bought in 2018 also covering the 2019 version. Our license statement says they do. I will ask Lakewood to confirm it in writing before you sign. If their answer is not here by Friday, please wait until August 28.

#### What it costs

| **When**       | **What**                                                | **Amount**    |
|----------------|---------------------------------------------------------|---------------|
| On this order  | Website server, installed, five years of support        | \$17,570      |
| On this order  | Database server, installed, five years of support       | \$19,530      |
| **Now**        | **Order total. Approved: \$44,000. Left over: \$6,900** | **\$37,100**  |
| 2027 and 2028  | Nothing for servers                                     | \$0           |
| 2029           | Database licenses, four packs at today's \$4,120        | \$16,480      |
| Every month    | Trinity cabinet, \$1,150 for 60 months                  | \$69,000      |
| **Five years** | **October 2026 to September 2031**                      | **\$122,580** |

Christine, for 2029 I would pencil in **\$19,000**. That is \$16,480 plus my guess of 5% a year in price rises. It has to be spent before January 8, 2030, when Microsoft stops fixing the 2019 database version. These figures leave out sales tax and the StrataView subscription (\$14,200 a year), which is the same whatever we buy.

#### Why this one

**The database licenses are what made the quotes so different.** Microsoft charges by the number of cores, the working units inside a processor. Preston Ridge quoted 32 cores, and the licenses for them cost \$65,920. We already own enough for eight. So I chose the fastest eight-core processor on their list, and we buy no database licenses now.

**Eight fast cores are enough.** In the busy hour we try to keep the slowest searches under 400 milliseconds. The old server takes 686. In Piotr's tests the new setup took 149 at today's load. By October 2031 the load will be about double, and I expect about 220 on a busy day. A processor \$1,800 cheaper would go over 400 by then.

**The website server fixes two other problems.** With Red River's 900 logs a night, the old one would finish preparing images at about 5:35 am, after Midland starts work. The new one should finish by about 4:20 am. Its drives will be about 61% full in 2031.

**The support matches our contract with Kestrel.** It says a failed machine must be fixed within 8 business hours. This order puts a technician on site within four hours, day or night. Both hardware quotes as written offered the next business day, which could miss that.

#### Why not the others

| **Option**                        | **Up front**     | **Five years**    | **Why not**                                                                                                                                                                                 |
|-----------------------------------|------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Stemmons** as quoted            | \$40,799         | \$109,799         | The database license is the wrong kind. It covers five named people, but Microsoft counts everyone who uses the portal: 2,770 seats in January. Kestrel's contract requires valid licenses. |
| **Stemmons** with a valid license | \$55,140 or more | \$140,620 or more | Over the \$44,000. Both jobs also sit on one machine, so one failure stops everything. Support is next business day, and the swap has to happen in one weekend with no way back.            |
| **Preston Ridge** as quoted       | \$111,500        | \$180,500         | Far over the money. It would also overload the cabinet's power if one of the two feeds went down, and its image drives would be 97% full in January.                                        |
| **Northgate** hosting             | \$6,500          | About \$598,000   | \$6,244 a month from day one, and rising. The limit is \$2,500. We would also owe Trinity \$1,150 a month until March 2029.                                                                 |

Piotr liked the Stemmons machine best, and it was the quickest. But it was tested with a free test edition of the database that has no limits. The edition Stemmons actually quoted cannot use that much memory or that many cores.

#### When things happen

The website moves first, then the database. The cabinet cannot safely power both old servers and both new ones at once, so the old website server has to be out before the new database server goes in.

| **Date**       | **What**                                                                       | **Who**               |
|----------------|--------------------------------------------------------------------------------|-----------------------|
| Fri Aug 21     | Sign the order. It goes to Preston Ridge the same day                          | Floyd, Donna          |
| By Mon Aug 31  | Send Kestrel our written plan for replacing the old database                   | Helen                 |
| Fri Sep 18     | New website server installed beside the old one                                | Preston Ridge         |
| Sat Sep 26     | **Website moves**                                                              | Jordan, Piotr         |
| By Fri Oct 9   | Old website server out. Last database server part arrives                      | Jordan                |
| Week of Oct 12 | Pamela's disk shelf goes in, then the new database server                      | Pamela, Preston Ridge |
| Sat Oct 24     | **Database moves.** October 31 is the spare                                    | Jordan, Piotr         |
| By Fri Oct 30  | Old database server out. **Both old servers are gone**                         | Jordan                |
| Nov 2 to 20    | Red River copy. Nobody touches the portal                                      | Pamela                |
| Wed Nov 11     | Kestrel's last day for the old database version. We are done 18 days before it | \-                    |
| Mon Jan 4      | Red River's 640 seats go live                                                  | Helen, Pamela         |
| Mid-2029       | Buy the database licenses and upgrade                                          | Christine, Jordan     |

Kestrel also needs five days' notice of each move. Helen should send those by September 18 and October 16.

#### What I assumed, and what could go wrong

- **The 2018 licenses.** If Lakewood says they do not cover the 2019 version, we would need \$16,480 of licenses now. That makes \$53,580, which is \$9,580 over. Please do not sign in that case. I would come back to you with a new plan.

- **Microsoft's rules and dates** are from my own knowledge, not the folder, and I could not look them up while writing this. I will ask Lakewood to check them in the same message. The main ones are that a new Windows license may run the older version StrataView needs, and that a public website needs no Windows user licenses.

- **Delivery.** The seven-week part comes from a distributor. If it is up to a week late, we use October 31. If it is two weeks late, we miss both weekends. The next chance would be after November 20, past Kestrel's date. I will ask Preston Ridge for a ship date as soon as you sign.

- **Growth.** Red River's seats also grow 8% a year, and nightly scanning stays at 900 logs. The website server has an empty slot for a second processor if scanning passes about 1,000.

- **The tests** used the 2022 database version and today's smaller database. We will run 2019, and the database will roughly double. I left a wide margin for that.

- **Repairs.** Four hours is when the technician arrives, not when the machine is fixed. No seller offered a guaranteed repair time.

- **The cabinet fee** stays at \$1,150 after the Trinity contract ends in March 2029.

One thing outside this purchase: the maker's support on our firewalls and network switches ends in October 2027, a year with no server money. Christine may want to know that now.

The working behind every figure, and the order to sign, are in the workbook portal_servers_workbook.xlsx. The order is the second tab.

## portal\_servers\_workbook.xlsx

[Open the file](output/portal_servers_workbook.xlsx) · Excel workbook, 48 KB

**Sheet: Summary**

| Which servers to buy for the portal: working papers |   |   |   |
|---|---|---|---|
| WEB-1187. Prices are before sales tax. Blue figures were typed in from the folder; black figures are calculated. |   |   |   |
| The answer |   |   |   |
| Buy two servers from Preston Ridge, changed from their quote PRT-88127: one 8-core database server that runs on the SQL Server licenses we already own, and one 16-core web server. The order is on the next tab. |   |   |   |
| Money | Figure | Limit | Where it comes from |
| Order total, before sales tax | 37100 | 44000 | Order tab. Limit: Christine, comment 6 |
| Left from the approved money | 6900 |   | Nothing more needs buying. Keep it unspent |
| Monthly running cost | 1150 | 2500 | Trinity service order, no change |
| Database licenses in 2029 | 16480 |   | 4 packs at today's price. Pencil in about \$19,000 |
| Five-year total | 122580 |   | Order, 2029 licenses and 60 months of cabinet |
| Size | Figure | Limit | Where it comes from |
| Load in October 2031, times June 2026 | 1.9452 |   | 8% growth on all seats, plus Red River |
| Same on a busy day | 2.0961 |   | Used for the checks below |
| Slowest 5% of queries in 2031, ms | 222.877 | 400 | Bench K8. The old server takes 686 ms today |
| Database CPU in 2031, % | 64.9642 | 80 | Geoline suggests no more than 70 to 80 |
| Tile build at 900 logs, minutes | 197.25 | 240 | 1:00 am to 5:00 am |
| Tile drive full in 2031 | 0.6109 | 0.8 | Geoline suggests under 80% |
| Rack units when finished | 17 | 21 | 19 at most with the old database server still in |
| Amps on one feed when finished | 12.8583 | 16 | 80% of a 20 amp feed |
| Amps on one feed at the worst step | 15.4583 | 16 | New database server in, old one not yet out |
| What I assumed |   |   |   |
| The 2018 SQL Server licenses carry the right to version 2019. The statement shows the cover that gives it. To be confirmed in writing before signing. |   |   |   |
| Red River seats grow 8% a year like ours, and nightly scans stay at 900 after January. |   |   |   |
| The cabinet fee stays at \$1,150 after the contract ends in March 2029. |   |   |   |
| A new Windows license may run the 2022 version, and a public website needs no Windows user licenses. Both are normal Microsoft terms. |   |   |   |
| New servers draw the maker's worst case, and the rest of the cabinet its highest reading in July. Real load will be lower. |   |   |   |
| Preston Ridge will ship and install the web server first, as their quote says they can. |   |   |   |
| Microsoft version rules and end-of-support dates are from my own knowledge. I had no internet access to re-check them. They are marked \* on the Licenses tab. |   |   |   |
| Tabs |   |   |   |
| Order | Send this one to Preston Ridge |   |   |
| Load, Busy hours, Speed test | How big the database server must be |   |   |
| Disk and tiles | How big the drives and the web server must be |   |   |
| Builds | Price and power of each Preston Ridge build |   |   |
| Cabinet | Space and power, option by option and step by step |   |   |
| Licenses | What we own and what each option would need |   |   |
| Five-year costs | Side by side |   |   |
| Options check | Every option against every requirement |   |   |
| Dates | The schedule, and what happens if signing slips |   |   |

**Sheet: Order**

| Purchase order to Preston Ridge Technology |   |   |   |   |   |
|---|---|---|---|---|---|
| To | Preston Ridge Technology, Preston Road, Dallas, TX 75248. Attn. Dmitri Munoz, 469-555-0117 |   |   |   |   |
| From | Palo Pinto Well Log Library, LLC, Dallas |   |   |   |   |
| Your quote | PRT-88127, August 5, 2026, good until September 4, 2026. This order changes the quote using your page 2 parts and prices. These quantities replace page 1. |   |   |   |   |
| Deliver to | Trinity Interchange Data Center, half cabinet 14-07. Our contact for access and dates: Jordan Ward |   |   |   |   |
| Terms | 30 days, US dollars, before sales tax, as quoted |   |   |   |   |
| Line | Part | Qty | Each | Total | Your lead time |
| Server 1. Portal (web) server. Ship and install first. |   |   |   |   |   |
| 1.1 | PRT-1160 server, 1U, two-socket, dual 1100 W power supplies, NVMe RAID controller, mirrored boot drives, 2 x 25 GbE | 1 | 4850 | 4850 | 3 weeks |
| 1.2 | Intel Xeon Silver 4514Y, 16 cores, 2.0 GHz, one fitted, second socket empty | 1 | 880 | 880 | 3 weeks |
| 1.3 | 16 GB DDR5-5600 memory module, one per memory channel | 8 | 320 | 2560 | 3 weeks |
| 1.4 | 3.84 TB NVMe drive, 1 DWPD, one RAID 5 set | 4 | 1150 | 4600 | 3 weeks |
| 1.5 | Windows Server 2025 Standard, 16-core license, volume license | 1 | 1180 | 1180 | 3 days |
| 1.6 | Support, 5 years, 4-hour on site, 24x7 (in place of the included 3 years next business day) | 1 | 2400 | 2400 | - |
| 1.7 | Rack, burn-in, operating system install, first visit | 1 | 1100 | 1100 | 5 working days |
|   | Server 1 total |   |   | 17570 |   |
| Server 2. Database server. Second visit. |   |   |   |   |   |
| 2.1 | PRT-1160 server, 1U, two-socket, dual 1100 W power supplies, NVMe RAID controller, mirrored boot drives, 2 x 25 GbE | 1 | 4850 | 4850 | 3 weeks |
| 2.2 | Intel Xeon Gold 6534, 8 cores, 3.9 GHz, one fitted, second socket empty | 1 | 2980 | 2980 | 7 weeks |
| 2.3 | 32 GB DDR5-5600 memory module, one per memory channel | 8 | 590 | 4720 | 3 weeks |
| 2.4 | 3.84 TB NVMe drive, 1 DWPD, one mirrored pair | 2 | 1150 | 2300 | 3 weeks |
| 2.5 | Windows Server 2025 Standard, 16-core license, volume license | 1 | 1180 | 1180 | 3 days |
| 2.6 | Support, 5 years, 4-hour on site, 24x7 (in place of the included 3 years next business day) | 1 | 2400 | 2400 | - |
| 2.7 | Rack, burn-in, operating system install, second visit | 1 | 1100 | 1100 | 5 working days |
|   | Server 2 total |   |   | 19530 |   |
|   | ORDER TOTAL before sales tax |   |   | 37100 |   |
| Instructions |   |   |   |   |   |
| 1 | Two visits, at the same price, as your quote allows. Please do not hold Server 1 for the Server 2 processor. |   |   |   |   |
| 2 | Visit 1, Server 1: week of September 14, 2026. Visit 2, Server 2: week of October 12, 2026. Do not power Server 2 in the cabinet until Jordan Ward confirms that old server PP-WEB01 is out. The cabinet power limit depends on it. |   |   |   |   |
| 3 | Install Windows Server 2022 Standard on both servers, under the downgrade right in the Windows Server 2025 volume license. Our portal software is not certified on Windows Server 2025. Register both licenses to Palo Pinto Well Log Library, LLC. |   |   |   |   |
| 4 | No SQL Server licenses are on this order. Please do not add any. |   |   |   |   |
| 5 | Each server takes two power cords, one to Feed A and one to Feed B, both 120 volt. |   |   |   |   |
| 6 | Please confirm by return: receipt of this order, the ship date of each part, both visit dates, and the start and end dates of the five-year support. |   |   |   |   |
| Approved for Palo Pinto Well Log Library, LLC |   |   |   |   |   |
| Signature |   |   |   |   |   |
| Name and title |   | Floyd Cruz, President |   |   |   |
| Date |   |   |   |   |   |
| Purchase order no. |   |   |   |   |   |

**Sheet: Load**

| How much work the servers must do by 2031 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Seats drive load. Use per seat does not change (Helen, comment 3). |   |   |   |   |   |   |   |   |   |
| Our seats, June 2026 | 2116 |   | Busy-hour requests/sec on June 24 (bench load 1.0) |   |   |   | 1240 |   |   |
| Growth a year | 0.08 |   | Busiest ordinary day, requests/sec |   |   |   | 1336.2 |   |   |
| Red River seats, from Jan 4, 2027 | 640 |   | Busiest day against June 24 |   |   |   | 1.0776 |   |   |
| When | Date | Our seats | Red River seats | All seats | Load, times June | Requests/sec, June-type day | Load on the busiest day | New server: slowest 5%, ms | New server: CPU % |
| Trace captured | 2026-06-24 | 2116 | 0 | 2116 | 1 | 1240 | 1.0776 | 151.638 | 34.0429 |
| Red River joins | 2027-01-04 | 2204.29 | 640 | 2844.29 | 1.3442 | 1666.79 | 1.4485 | 164.248 | 45.2436 |
| 1 year in | 2027-10-24 | 2344.66 | 680.757 | 3025.42 | 1.4298 | 1772.93 | 1.5407 | 169.175 | 48.0456 |
| 3 years in | 2029-10-24 | 2735.1 | 794.119 | 3529.22 | 1.6679 | 2068.16 | 1.7973 | 189.187 | 55.8965 |
| 4 years in | 2030-10-24 | 2953.76 | 857.603 | 3811.36 | 1.8012 | 2233.5 | 1.9409 | 200.394 | 60.293 |
| 5 years in (design point) | 2031-10-24 | 3189.89 | 926.163 | 4116.05 | 1.9452 | 2412.05 | 2.0961 | 222.877 | 64.9642 |
| I grow the Red River seats at 8% too. If they stay at 640 the 2031 load is lower, so this is the cautious reading. |   |   |   |   |   |   |   |   |   |
| The monthly statistics back the 8%: seats went from 1,696 in August 2023 to 2,130 in July 2026, about 8.1% a year. |   |   |   |   |   |   |   |   |   |
| The design point is five years from the database going live (October 24, 2026), because Floyd asked for five years from the day it goes in. |   |   |   |   |   |   |   |   |   |
| Web server in the same busy hour |   |   |   |   |   |   |   |   |   |
| Old web server CPU, busiest day, % | 38 |   |   |   |   |   |   |   |   |
| Old web server tile speed, per min | 1484 |   |   |   |   |   |   |   |   |
| New web server tile speed, per min | 2046 |   |   |   |   |   |   |   |   |
| New web server CPU in 2031, % | 53.6139 |   |   |   |   |   |   |   |   |
| Busy-hour traffic in 2031, Mbps (estimate) | 696.632 |   |   |   |   |   |   |   |   |
| The traffic line scales the web server network counter by 54%, the share of it that Trinity-side internet egress made up in July (41.9 TB of 77.4 TB). The cabinet port is 1,000 Mbps, so it is enough to 2031 but not by a wide margin. |   |   |   |   |   |   |   |   |   |

**Sheet: Speed test**

| How fast each setup was under load |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From Piotr's bench file, median of three runs. Pass mark: slowest 5% of database queries at or under 400 ms. |   |   |   |   |   |   |   |   |   |   |   |
| Pass mark, ms |   | 400 |   |   |   |   |   |   |   |   |   |
| Database CPU ceiling, % (Geoline suggests 70 to 80) |   | 80 |   |   |   |   |   |   |   |   |   |
| Slowest 5% of queries, ms, by load (1.0 is the June 24 busy hour, 1,240 requests a second) |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Processor | Cores or vCPU | Database memory, GB | 1 | 1.5 | 2 | 2.5 | 3 | At 2031 load, ms | Passes in 2031? | Can we buy it like that? |
| K1 | 2 x E5-2637 v4 | 8 | 56 | 686 | 1486 | fell over | not run | not run | over limit | No | Today's server, for comparison |
| K2 | 2 x Xeon Gold 6548Y+ (VM) | 48 | 440 | 116 | 125 | 133 | 146 | 167 | 135.499 | Yes | No. Test edition. SQL Standard can use at most 128 GB and 24 cores (2019, 2022)\* |
| K3 | 2 x Xeon Gold 6548Y+ (VM) | 16 | 120 | 197 | 216 | 253 | 338 | 631 | 269.339 | Yes | Yes, but needs 16 cores licensed. We own 8 |
| K4 | 2 x Xeon Gold 6548Y+ (VM) | 8 | 120 | 264 | 428 | 1175 | fell over | not run | over limit | No | Yes, on the 8 cores we own |
| K5 | 2 x Xeon Gold 6526Y | 32 | 440 | 122 | 128 | 138 | 151 | 169 | 140.499 | Yes | No. Same memory and core limits as K2 |
| K6 | 2 x Xeon Gold 6526Y | 32 | 120 | 158 | 166 | 178 | 197 | 227 | 181.652 | Yes | No. Standard 2019 and 2022 use at most 24 of the 32 cores |
| K7 | 1 x Xeon Gold 6534 | 8 | 440 | 113 | 124 | 153 | 212 | 389 | 164.341 | Yes | No. Standard cannot use 440 GB |
| K8 | 1 x Xeon Gold 6534 | 8 | 120 | 149 | 166 | 205 | 298 | 580 | 222.877 | Yes | Yes, on the 8 cores we own. THE CHOICE |
| K9 | 1 x Xeon Gold 5515+ | 8 | 120 | 176 | 230 | 390 | 925 | fell over | 492.843 | No | Yes, on the 8 cores we own |
| Database CPU, %, same runs |   |   |   |   |   |   |   |   |   |   |   |
| Setup | Processor | Cores or vCPU | Database memory, GB | 1 | 1.5 | 2 | 2.5 | 3 | At 2031 load, % |   |   |
| K1 | 2 x E5-2637 v4 | 8 | 56 | 61 | 85.7 | 99.5 | not run | not run | over limit |   |   |
| K2 | 2 x Xeon Gold 6548Y+ | 48 | 440 | 13.9 | 20 | 27.1 | 34.1 | 41.2 | 28.4456 |   |   |
| K3 | 2 x Xeon Gold 6548Y+ | 16 | 120 | 33.9 | 49.2 | 64.9 | 81.1 | 94.5 | 68.0141 |   |   |
| K4 | 2 x Xeon Gold 6548Y+ | 8 | 120 | 62.9 | 89.8 | 99.6 | 99.5 | not run | 99.5808 |   |   |
| K5 | 2 x Xeon Gold 6526Y | 32 | 440 | 17 | 24.9 | 33.1 | 41.3 | 49 | 34.6763 |   |   |
| K6 | 2 x Xeon Gold 6526Y | 32 | 120 | 17.9 | 26.1 | 35 | 43 | 51.6 | 36.5378 |   |   |
| K7 | 1 x Xeon Gold 6534 | 8 | 440 | 29.9 | 44.1 | 58 | 72.9 | 87.5 | 60.8642 |   |   |
| K8 | 1 x Xeon Gold 6534 | 8 | 120 | 31.7 | 46.8 | 62.1 | 77 | 94.6 | 64.9642 |   |   |
| K9 | 1 x Xeon Gold 5515+ | 8 | 120 | 43 | 63.9 | 85.5 | 99.1 | 99.5 | 88.1143 |   |   |
| How to read this |   |   |   |   |   |   |   |   |   |   |   |
| The Stemmons host looked best because the test edition let the database use 440 GB of memory and 48 vCPU. The edition we run and were quoted (Standard) cannot. K3 and K4 show the same host as we could really run it. |   |   |   |   |   |   |   |   |   |   |   |
| K9 is \$1,800 cheaper than K8 but goes over 400 ms on a busy day in 2031 and its CPU is already over the Geoline range at 2.0 times June. K8 costs the extra \$1,800 and 4 more weeks of lead time, and has room to spare. |   |   |   |   |   |   |   |   |   |   |   |
| \* From my own knowledge of Microsoft's limits. SQL Server 2025 Standard allows more, 256 GB and 32 cores, but StrataView 9.4 is not certified on it. |   |   |   |   |   |   |   |   |   |   |   |
| Values between test loads are read off a straight line between the two nearest runs. |   |   |   |   |   |   |   |   |   |   |   |
| The tests ran on SQL Server 2022 at compatibility level 150. We will run SQL Server 2019, whose own level is 150. I expect no meaningful difference, but it was not tested. |   |   |   |   |   |   |   |   |   |   |   |
| The tests used the 610 GB database. Ours will roughly double, so queries will go to disk more often than in the test. The gap between the 2031 figure and 400 ms is there to absorb that. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Busy hours**

| The 10 to 11 am busy hour, every weekday in the export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hourly averages of the 15-minute counters, June 29 to July 31, 2026. 10 to 11 am is the busiest hour on every ordinary weekday. |   |   |   |   |   |   |
| Day | Database requests/sec | Database CPU % | Web CPU % | Web network, MB/sec | Counts? | Why not |
| 2026-06-29 | 1232.5 | 57.8 | 35.8 | 76.8 | Yes |   |
| 2026-06-30 | 1237.8 | 57 | 34.4 | 77 | Yes |   |
| 2026-07-01 | 1330.5 | 62.4 | 37.6 | 82.2 | Yes |   |
| 2026-07-02 | 1224 | 58.4 | 35.6 | 76.1 | Yes |   |
| 2026-07-03 | 226.5 | 12.8 | 8.8 | 14.8 | No | Office closed, holiday |
| 2026-07-06 | 1243.8 | 59 | 35.4 | 76.5 | Yes |   |
| 2026-07-07 | 1325.5 | 61.8 | 38 | 82.2 | Yes |   |
| 2026-07-08 | 1248.5 | 58.6 | 34.6 | 78.2 | Yes |   |
| 2026-07-09 | 1284.8 | 60 | 35.6 | 79.7 | Yes |   |
| 2026-07-10 | 1062.8 | 51 | 31.5 | 66 | Yes |   |
| 2026-07-13 | 1243 | 57.6 | 34.9 | 76.1 | Yes |   |
| 2026-07-14 | 2658.5 | 93.5 | 54.2 | 164 | No | One subscriber's runaway script, July 14 to 16. Stopped, and the API is now limited to 5 requests/sec per seat |
| 2026-07-15 | 2699 | 94 | 53.1 | 167.1 | No | One subscriber's runaway script, July 14 to 16. Stopped, and the API is now limited to 5 requests/sec per seat |
| 2026-07-16 | 2559.5 | 91.5 | 52.2 | 159.8 | No | One subscriber's runaway script, July 14 to 16. Stopped, and the API is now limited to 5 requests/sec per seat |
| 2026-07-17 | 1077.2 | 51.6 | 29.7 | 67.3 | Yes |   |
| 2026-07-20 | 1265.2 | 57 | 36.4 | 79 | Yes |   |
| 2026-07-21 | 1248.5 | 57.2 | 34.8 | 78.3 | Yes |   |
| 2026-07-22 | 1301.8 | 60.4 | 37 | 80.2 | Yes |   |
| 2026-07-23 | 1277.5 | 58.4 | 36.5 | 79.4 | Yes |   |
| 2026-07-24 | 1057.5 | 49.8 | 30.9 | 66 | Yes |   |
| 2026-07-27 | 1243.5 | 59 | 34.2 | 76.9 | Yes |   |
| 2026-07-28 | 1336.2 | 60.7 | 37.6 | 82.9 | Yes |   |
| 2026-07-29 | 1223.5 | 57.4 | 35.8 | 75 | Yes |   |
| 2026-07-30 | 1268.5 | 59.5 | 36.5 | 77.7 | Yes |   |
| 2026-07-31 | 1070.5 | 50.4 | 30.9 | 65.4 | Yes |   |
| Average, days that count | 1228.72 | 57.381 | 34.9381 | 76.1381 |   |   |
| Busiest day that counts | 1336.2 | 62.4 | 38 | 82.9 |   |   |
| The quotes' talk of 95% and 96% CPU is not daytime load. 95% on the web server is the tile builder between 1 and 4 am, which takes all the CPU there is by design. 96% on the database server is the July 14 to 16 script. The database server also runs at about 70% early on Sundays for its index job. |   |   |   |   |   |   |
| The database server reaches only about 60% CPU in the busy hour and is slow because it has too little memory and keeps going back to disk. |   |   |   |   |   |   |

**Sheet: Disk and tiles**

| Disk space and the nightly tile build |   |   |   |
|---|---|---|---|
| Sizes from the inventory Storage tab, August 1, 2026. TB as the drive makers count them. |   |   |   |
| Tile drive on the web server |   |   |   |
| Tiles now, TB | 4.24 |   | Inventory, PP-WEB01 T: |
| Logs on the site now, millions | 3.12 |   | Inventory, note on T: |
| TB per million logs | 1.359 |   |   |
| Red River logs, millions | 0.93 |   | Pamela, comment 4. Same size per log as ours |
| Red River tiles, TB | 1.2638 |   |   |
| Growth now, TB a year | 0.2 |   | August 2025 to August 2026 |
| Growth from January 2027, TB a year | 0.3 |   | 600 logs a night becomes 900 |
| In January 2027, TB | 5.5872 |   | The old 6 TB drive would be over 90% full |
| In October 2031, TB | 7.0372 |   | 58 months after January 2027 |
| Drive space needed to stay under 80% full, TB | 8.7965 |   | Geoline sizing note |
| Buying: 4 x 3.84 TB in RAID 5, usable TB | 11.52 |   | One drive can fail without losing data |
| Full in October 2031 | 0.6109 |   |   |
| Preston Ridge as quoted: 4 x 1.92 TB in RAID 5, usable TB | 5.76 |   | Too small |
| Full in January 2027 | 0.97 |   |   |
| Stemmons as suggested: 7.5 TB, full in October 2031 | 0.9383 |   | Over 80%. The machine has enough disk in total if it is divided differently |
| Database drive |   |   |   |
| Database now, TB | 0.61 |   | Inventory, PP-SQL01 E: |
| Red River merged in, TB | 0.19 |   | Pamela, comment 4 |
| Growth now, TB a year | 0.085 |   | August 2025 to August 2026 |
| Log and temporary files, TB | 0.19 |   | Steady |
| In October 2031, TB | 1.6417 |   | Growth raised by half from January, as for tiles |
| Buying: 2 x 3.84 TB mirrored, usable TB | 3.84 |   | The same drives Piotr tested on. Never above 15% busy |
| Full in October 2031 | 0.4275 |   |   |
| Average written to the database files now, TB a day | 0.297 |   | From the counters, all 35 days |
| Same in 2031, share of what the drives are rated for (1 full write a day) | 0.1504 |   | So the dearer 3-writes-a-day drives are not needed |
| Nightly tile build: starts 1:00 am, must finish by 5:00 am (240 minutes) |   |   |   |
| Machine | Minutes for 600 logs (median) | Minutes for 900 logs | Finishes at, 900 logs. In time? |
| Old web server, 2 x E5-2630 v4 | 183.5 | 275.25 | No, 5:35 AM |
| 1 x Xeon Silver 4514Y, 128 GB (buying) | 131.5 | 197.25 | Yes, 4:17 AM |
| 1 x Xeon Gold 6526Y, 128 GB | 101.4 | 152.1 | Yes, 3:32 AM |
| 2 x Xeon Silver 4514Y, 256 GB (as quoted) | 66.6 | 99.9 | Yes, 2:39 AM |
| Stemmons host, 32 vCPU | 45.9 | 68.85 | Yes, 2:08 AM |
| Most logs a night one Silver 4514Y can finish by 5:00 am | 1095.06 |   |   |
| Scanning volume has been flat for three years, so I hold it at 900 a night. If it passes about 1,000 a night, a second processor fits the empty socket. |   |   |   |

**Sheet: Builds**

| What each Preston Ridge build costs and draws |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Prices and worst-case watts from page 2 of PRT-88127. |   |   |   |   |   |   |
| Part | Each | Watts | Buying: web | Buying: database | As quoted: web | As quoted: database |
| PRT-1160 server, 1U, two-socket | 4850 | 100 | 1 | 1 | 1 | 1 |
| Intel Xeon Silver 4514Y, 16 cores, 2.0 GHz | 880 | 150 | 1 | 0 | 2 | 0 |
| Intel Xeon Gold 5515+, 8 cores, 3.2 GHz | 1180 | 165 | 0 | 0 | 0 | 0 |
| Intel Xeon Gold 6526Y, 16 cores, 2.8 GHz | 1690 | 195 | 0 | 0 | 0 | 2 |
| Intel Xeon Gold 6534, 8 cores, 3.9 GHz | 2980 | 195 | 0 | 1 | 0 | 0 |
| 16 GB DDR5-5600 memory module | 320 | 5 | 8 | 0 | 0 | 0 |
| 32 GB DDR5-5600 memory module | 590 | 8 | 0 | 8 | 8 | 16 |
| 1.92 TB NVMe drive, 1 DWPD | 690 | 12 | 0 | 0 | 4 | 0 |
| 3.84 TB NVMe drive, 1 DWPD | 1150 | 13 | 4 | 2 | 0 | 6 |
| Windows Server 2025 Standard, 16-core license, volume license | 1180 | 0 | 1 | 1 | 2 | 2 |
| SQL Server 2025 Standard, per core, 2-core pack | 4120 | 0 | 0 | 0 | 0 | 16 |
| Support, 5 years, 4-hour on site, 24x7 (in place of the included 3 years next business day) | 2400 | 0 | 1 | 1 | 0 | 0 |
| Rack, burn-in, operating system install | 1100 | 0 | 1 | 1 | 1 | 1 |
| Price |   |   | 17570 | 19530 | 17550 | 93950 |
| Worst-case watts |   |   | 342 | 385 | 512 | 696 |
| Amps at 120 volts |   |   | 2.85 | 3.2083 | 4.2667 | 5.8 |
| Both servers, buying |   |   | 37100 |   |   |   |
| Matches the order tab? |   |   | Yes |   |   |   |
| Both servers, as quoted on page 1 |   |   | 111500 |   |   |   |
| Which processor for the database server |   |   |   |   |   |   |
| Processor | Cores to license | 2-core packs needed | Packs to buy (we own 4) | Whole order | Within \$44,000? | Fast enough in 2031? |
| 1 x Xeon Gold 5515+ | 8 | 4 | 0 | 35300 | Yes | No |
| 1 x Xeon Gold 6534 (buying) | 8 | 4 | 0 | 37100 | Yes | Yes |
| 1 x Xeon Gold 6526Y | 16 | 8 | 4 | 52290 | No | Not tested alone |
| 2 x Xeon Gold 6526Y, as quoted | 32 | 16 | 12 | 86940 | No | Yes |
| Every core in the machine must be licensed. Eight is all we own, and the only 8-core processor fast enough to 2031 is the Gold 6534. |   |   |   |   |   |   |

**Sheet: Cabinet**

| Does it fit in cabinet 14-07? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Readings from the Trinity report of August 6, 2026 (30-day peaks). New servers at the maker's worst-case watts. |   |   |   |   |   |   |
| Rack units in the cabinet | 21 |   |   |   |   |   |
| Feed size, amps at 120 volts | 20 |   |   |   |   |   |
| Most we may load, amps (80% for steady load) | 16 |   |   |   |   |   |
| Rule: if one feed is down, the other must carry everything. Trinity takes Feed A down on November 14 and Feed B on November 21, 2026. The electrical code holds steady load on a 20 amp circuit to 80%, which is 16 amps. |   |   |   |   |   |   |
| What is in there today |   |   |   |   |   |   |
| Device | Rack units | Feed A, amps | Feed B, amps | Both, amps |   |   |
| PP-FW01 | 1 | 0.35 | 0.3 | 0.65 |   |   |
| PP-FW02 | 1 | 0.3 | 0.3 | 0.6 |   |   |
| PP-SW01 | 1 | 0.25 | 0.25 | 0.5 |   |   |
| PP-SW02 | 1 | 0.25 | 0.25 | 0.5 |   |   |
| PP-NAS01 | 3 | 0.8 | 0.75 | 1.55 |   |   |
| PP-NAS01-S1 (shelf) | 2 | 0.2 | 0.2 | 0.4 |   |   |
| PP-BKP01 | 2 | 0.65 | 0.6 | 1.25 |   |   |
| KVM drawer | 1 | 0.15 | 0 | 0.15 |   |   |
| Cell modem | 0 | 0.1 | 0 | 0.1 |   |   |
| Patch panel | 1 | 0 | 0 | 0 |   |   |
| PP-WEB01 (going) | 2 | 1.05 | 0.95 | 2 |   |   |
| PP-SQL01 (going) | 2 | 1.35 | 1.25 | 2.6 |   |   |
| Total today | 17 | 5.45 | 4.85 | 10.3 |   |   |
| Staying, without the two old servers | 13 |   |   | 5.7 |   |   |
| Second disk shelf, week of October 12 | 2 |   |   | 1.1 |   |   |
| Our plan, step by step (all load on one feed) |   |   |   |   |   |   |
| Step | When | Rack units | Amps | Units fit? | Power fits? |   |
| Today | Now | 17 | 10.3 | Yes | Yes |   |
| New web server in | Sep 18 | 18 | 13.15 | Yes | Yes |   |
| Old web server out | By Oct 9 | 16 | 11.15 | Yes | Yes |   |
| Second disk shelf in | Wk of Oct 12 | 18 | 12.25 | Yes | Yes |   |
| New database server in | By Oct 16 | 19 | 15.4583 | Yes | Yes |   |
| Old database server out. Finished | By Oct 30 | 17 | 12.8583 | Yes | Yes |   |
| The order matters. With both old servers, the new shelf and both new servers all on, one feed would carry more than 16 amps (see the last columns below). One goes in, one comes out. |   |   |   |   |   |   |
| Every option |   |   |   |   |   |   |
| Option | New rack units | New amps | Amps when finished | Fits when finished? | Amps if old servers stay on | Can old and new run together? |
| Buying: changed Preston Ridge | 2 | 6.0583 | 12.8583 | Yes | 17.4583 | No, so one at a time |
| Preston Ridge as quoted | 2 | 10.0667 | 16.8667 | No | 21.4667 | No |
| Stemmons host, 826 W | 2 | 6.8833 | 13.6833 | Yes | 18.2833 | No, so a one-weekend swap |
| Northgate, old servers out | 0 | 0 | 6.8 | Yes | 11.4 | Yes |
| Space is tight but works in every case: 17 units today, 19 with the new shelf, 21 with two more on top. Preston Ridge as quoted would need the 208 volt change at \$410.00 a month plus \$1,450.00. |   |   |   |   |   |   |

**Sheet: Licenses**

| What we own, and what each option would really need |   |   |
|---|---|---|
| Microsoft rules and end dates marked \* are from my own knowledge, not from the folder. I had no internet access to re-check them. |   |   |
| What we already own |   |   |
| Item | What we have | What it lets us do |
| SQL Server Standard, 2-core licenses | 4 packs = 8 cores, perpetual | Bought March 2018 as version 2017 with Software Assurance to February 28, 2021. Software Assurance gives the right to any version released while it runs\*. SQL Server 2019 came out in November 2019\*, so we may run 2019 on 8 cores for good. SQL Server 2022 came out in November 2022\*, after it lapsed, … |
| Moving them to the new server | Allowed | A license may move to another machine once it has been on the old one for 90 days\*. Until the move weekend, testing on the new server uses Microsoft's free Developer edition\*. The licenses move on the day, and the old server stops serving the portal. |
| Windows Server 2016 on the old servers | OEM | Tied to the old machines\*. Cannot move. New Windows licenses are on the order. |
| Windows Server user CALs | 30, good to version 2019\* | Not needed for a public website and the database behind it, which Microsoft treats as a web workload\*. None are on the order. |
| What will be installed |   |   |
| Server | Version | Why |
| Both new servers | Windows Server 2022 Standard | Certified for StrataView 9.4. We buy the 2025 license because that is what is sold, and volume licenses may run an older version\*. Windows 2022 gets fixes until October 14, 2031\*. Move to 2025 with the 2029 work, at no license cost. |
| New database server | SQL Server 2019 Standard, compatibility level 150 | Certified for StrataView 9.4 and covered by the 8 cores we own. One 8-core processor, so all cores in the machine are licensed. Gets fixes until January 8, 2030\*. |
| What the 2029 bill is |   |   |
| 4 packs of SQL Server 2025 Standard | 16480 | At today's price of \$4,120 a pack. Needed before January 8, 2030. StrataView 10, due in the second half of 2027, will be tested on it. Fixes to about January 2036\*. |
| Same, if prices rise 5% a year for 3 years | 19077.7 | My guess at price rises. Suggested amount to pencil in: \$19,000. |
| Why the Stemmons license does not work |   |   |
| Way to license it | Cost | Notes |
| As quoted: one server license and 5 user CALs | 2139 | Covers five people. Microsoft counts every person who reaches the database through the website, even when the site signs in with one shared account\*. |
| Same, with a CAL for every seat in January 2027 (2,130 + 640) | 638089 | Seats in July 2026 plus Red River, at the quoted \$230. Grows with every new seat. |
| Per core, all 64 cores in the host | 131840 | The normal rule: every core in the machine. At the Preston Ridge price, the only per-core price we have been given. |
| Per core, only the 16 vCPU the database needs, with Software Assurance | 57680 | Microsoft now asks for Software Assurance to license a virtual machine on its own\*. Three years only, then renew. |
| Per core, 16 vCPU, our 8 cores plus 4 new packs | 16480 | The kindest reading, and the one I use in the cost comparison. It may not be allowed without Software Assurance. |
| Per core, 8 vCPU, only the 8 cores we own | 0 | No cost, but over 400 ms from 1.4 times the June load (bench K4). With Red River we are there on busy days in January 2027. |

**Sheet: Five-year costs**

| Five-year costs side by side |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 60 months, October 2026 to September 2031, before sales tax. Nothing here includes StrataView (\$14,200 a year), which is the same in every option. |   |   |   |   |   |   |   |
|   | Buying: changed Preston Ridge | Stemmons as quoted | Stemmons with a valid license | Preston Ridge as quoted | Preston Ridge quoted, made to fit | Northgate hosting |   |
| Machines, software, install, support as quoted | 37100 | 40799 | 40799 | 111500 | 111500 | 6500 |   |
| Take out the SQL server license and 5 CALs | 0 | 0 | -2139 | 0 | 0 | 0 |   |
| Add database licenses needed now | 0 | 0 | 16480 | 0 | 0 | 0 |   |
| Five-year, 4-hour support on both servers | 0 | 0 | 0 | 0 | 4800 | 0 |   |
| Bigger tile drives (4 x 3.84 TB for 1.92 TB) | 0 | 0 | 0 | 0 | 1840 | 0 |   |
| 208 volt power change, one time | 0 | 0 | 0 | 0 | 1450 | 0 |   |
| Paid up front | 37100 | 40799 | 55140 | 111500 | 119590 | 6500 |   |
| Approved | 44000 | 44000 | 44000 | 44000 | 44000 | 44000 |   |
| Left over (or short) | 6900 | 3201 | -11140 | -67500 | -75590 | 37500 |   |
| Database licenses in 2029 | 16480 | 0 | 16480 | 0 | 0 | 0 |   |
| Trinity cabinet, \$1,150 a month | 69000 | 69000 | 69000 | 69000 | 69000 | 34500 |   |
| 208 volt power, \$410 a month | 0 | 0 | 0 | 0 | 24600 | 0 |   |
| Northgate monthly charges (worked out below) | 0 | 0 | 0 | 0 | 0 | 556997 |   |
| Five-year total | 122580 | 109799 | 140620 | 180500 | 213190 | 597997 |   |
| Against what I recommend | 0 | -12781 | 18040 | 57920 | 90610 | 475417 |   |
| Highest monthly running cost | 1150 | 1150 | 1150 | 1150 | 1560 | 10788.6 |   |
| Within \$44,000 and \$2,500 a month? | Yes | Yes | No | No | No | No |   |
| Can we use it as it stands? | Yes | No, license | No, support too slow | No, power, disk, support | Yes, but far over | No, monthly cost |   |
| Stemmons as quoted has the lowest total only because the license is wrong. It is there for reference. |   |   |   |   |   |   |   |
| The Trinity contract ends March 31, 2029. I assume the same fee to 2031. Under Northgate the fee is still owed to that date (30 months), and I give Northgate the benefit of no cabinet after it. |   |   |   |   |   |   |   |
| The money for 2027 and 2028 is untouched in what I recommend. The 2029 figure is at today's price; pencil in about \$19,000. |   |   |   |   |   |   |   |
| Northgate, month by month in each year |   |   |   |   |   |   |   |
|   | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |   | Source |
| Middle of the year | 2027-04-01 | 2028-04-01 | 2029-04-01 | 2030-04-01 | 2031-04-01 |   |   |
| Seats against June 2026 | 1.292 | 1.4788 | 1.597 | 1.7247 | 1.8626 |   | Load tab. Red River 9 months in year 1 |
| Data sent out, TB a month | 40.8284 | 46.7303 | 50.4661 | 54.5005 | 58.8574 |   | June 2026: 31.6. July left out (script) |
| Log originals, TB | 43.2802 | 47.6391 | 51.9862 | 56.3332 | 60.6802 |   | Inventory. Red River originals left out |
| SSD needed, TB | 8.3532 | 8.8567 | 9.3589 | 9.8611 | 10.3632 |   | Tiles at 80% full, database, log, Windows |
| Platform fee | 3480 | 3480 | 3480 | 3480 | 3480 |   | Term is 36 months; same rates assumed after |
| Larger database machine, 16 vCPU | 0 | 1710 | 1710 | 1710 | 1710 |   | 8 vCPU too slow from year 2 (bench K4) |
| Originals at \$22 a TB | 952.164 | 1048.06 | 1143.7 | 1239.33 | 1334.96 |   |   |
| Data out at \$70 a TB, after 5 TB free | 2507.99 | 2921.12 | 3182.63 | 3465.04 | 3770.02 |   |   |
| Extra SSD at \$90 a TB, over 8 TB | 31.7889 | 77.1068 | 122.301 | 167.495 | 212.689 |   |   |
| Northgate, per month | 6971.94 | 9236.29 | 9638.62 | 10061.9 | 10507.7 |   |   |
| On the day we start, at June traffic | 6244 |   |   |   |   |   | Plus \$1,150 to Trinity until March 2029 |

**Sheet: Options check**

| Every option against what we need |   |   |   |   |
|---|---|---|---|---|
| What we need | Buying: changed Preston Ridge | Stemmons as quoted | Preston Ridge as quoted | Northgate as quoted |
| \$44,000 or less up front, all in | Yes. \$37,100 | No. \$40,799 as quoted, but \$55,140 or more with a valid license | No. \$111,500 | Yes. \$6,500 |
| \$2,500 a month or less | Yes. \$1,150 | Yes. \$1,150 | Yes. \$1,150, or \$1,560 with the power change | No. \$6,244 on day one, plus \$1,150 to Trinity |
| Valid licenses (Kestrel 4.4) | Yes. The 8 cores we own | No. Five CALs for over 2,000 users | Yes. All 32 cores | Yes. Included |
| Versions certified for StrataView 9.4 | Yes. Windows 2022, SQL 2019 | Only if 2022 versions are installed. The quote does not say so | Only if 2022 versions are installed. The quote does not say so | Yes for SQL 2022. Windows version not stated |
| Busy hour under 400 ms to October 2031 | Yes. About 220 ms | Not as tested, which cannot be bought. Yes with 16 vCPU licensed | Yes | No. 8 vCPU goes over 400 ms on busy days once Red River joins. The larger one is \$1,710 a month more |
| Tiles done by 5 am at 900 logs | Yes. 4:17 am | Yes. 2:08 am | Yes. 2:39 am | Not tested |
| Tile drive under 80% full to 2031 | Yes. 61% | No as divided (94%). Yes if divided differently | No. 97% in January 2027 | No. Needs more SSD, \$90 a TB a month |
| Power on one feed, 16 amps or less | Yes. 12.9 amps | Yes. 13.7 amps | No. 16.9 amps | Yes |
| Space, 21 units | Yes | Yes | Yes | Yes |
| Down no more than 8 business hours (Kestrel 5.1) | Yes. 4-hour on-site, 24x7, five years | No. Next business day. One machine carries both | No. Next business day, and only three years | Credits only, at 99.9% |
| A way back if the move goes wrong | Yes. One server at a time, old one kept | No. Old out, new in, one weekend | No. Old and new database servers together go over the power limit | Yes |
| Database moved before November 2 | Yes. October 24 | Yes, but not before Labor Day any more | Yes | Yes. 8 weeks from signing |

**Sheet: Dates**

| From signature to old servers out |   |   |   |
|---|---|---|---|
| Dates assume Floyd signs on Friday, August 21. |   |   |   |
| When | What | Who | Why then |
| Before signing | Get Lakewood to confirm in writing that our 8 SQL cores cover version 2019, and check that the 2019 download and key are on the Microsoft licensing site | Jordan | The whole price rests on it |
| 2026-08-21 | Sign the order and send it the same day | Floyd, Donna | Quote runs out September 4. Database processor takes 7 weeks |
| 2026-08-31 | Send Kestrel the written plan for the old database | Helen | Kestrel 4.3, and Helen promised it by month end |
| 2026-09-11 | Web server parts arrive | Preston Ridge | 3 weeks from order |
| 2026-09-18 | New web server racked and running beside the old one. Give Kestrel notice of the move | Preston Ridge, Helen | 5 working days after parts. Kestrel 5.2 asks for 5 days |
| 2026-09-26 | Move the website. Saturday, outside business hours | Jordan, Piotr | No tile build Saturday or Sunday |
| 2026-10-09 | Old web server out of the cabinet, drives wiped. Database processor arrives | Jordan | Must be out before the new shelf and the database server go in |
| 2026-10-12 | Week of: second disk shelf in. Preston Ridge's second visit, new database server running by Friday October 16 | Pamela, Preston Ridge | October 12 is a federal holiday, so allow until Monday October 19 |
| 2026-10-16 | Give Kestrel notice of the database move | Helen | 5 days ahead |
| 2026-10-24 | Move the database. Saturday, outside business hours | Jordan, Piotr | Spare weekend: October 31 |
| 2026-10-30 | Old database server out, drives wiped. Cabinet finished. Confirm to Kestrel in writing | Jordan, Helen | Pamela needs the portal left alone from November 2 |
| 2026-11-02 | Red River copy to November 20. No moves, no restarts | Pamela | Goes straight onto the new, bigger drives |
| 2026-11-11 | Last day Kestrel allows the old database version | - | 120 days after July 14, 2026 |
| 2026-11-14 | Trinity takes Feed A down. Feed B on November 21 | Trinity | Everything runs on one feed: 12.9 of 16 amps |
| 2026-12-31 | Support contract on the old servers ends | - | Will not be renewed |
| 2027-01-04 | Red River's 640 seats go live | Helen, Pamela | 900 logs a night from here |
| Mid-2029 | Buy 4 packs of SQL Server 2025. Upgrade the database and Windows once on StrataView 10 | Christine, Jordan | SQL Server 2019 fixes stop January 8, 2030 |
| If he signs later |   |   |   |
| Signed | What happens | Parts in, database | Result |
| 2026-08-21 | New database server ready October 16. Move October 24 | 2026-10-09 | Works, with October 31 spare |
| 2026-08-28 | Ready October 23. Move October 31 | 2026-10-16 | Works, with no spare weekend |
| 2026-09-04 | Ready October 30, the day before the last free weekend | 2026-10-23 | No. One day to test. The next chance is after November 20, past Kestrel's November 11 |
