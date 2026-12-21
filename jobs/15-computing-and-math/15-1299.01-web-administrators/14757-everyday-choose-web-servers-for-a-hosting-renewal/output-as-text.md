# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dulles\_Ridge\_recommendation.docx

[Open the file](output/Dulles_Ridge_recommendation.docx) · Word document, 39 KB

**To:** Harold Castillo, CFO **From:** Digital Operations (Janet Hunt, Brandon Young) **Date:** July 14, 2026

**Please approve an order for 15 web servers from Dulles Ridge Hosting by Friday, July 24.** The term is 24 months from October 1, 2026. It costs \$68,226 a year, plus \$189 to rent two extra servers for the November Americana sale. The first year comes to \$68,415, which is \$19,443 below the quote and \$3,585 under the budget.

**The date that matters is July 31.** If Dulles Ridge does not have our list by then, all 17 servers renew at their present sizes for 24 months, at \$87,858 a year.

#### What it costs

|                                    | **Quote as sent** | **Our order**     | **Budget**   |
|------------------------------------|-------------------|-------------------|--------------|
| Servers                            | 17                | 15                |              |
| Cost per month                     | \$7,321.50        | \$5,685.50        | \$6,000.00   |
| Cost per year                      | \$87,858          | \$68,226          | \$72,000     |
| Extra servers for November, 7 days | not included      | \$189             |              |
| **First year**                     | **\$87,858**      | **\$68,415**      | **\$72,000** |
| **Against the budget**             | **\$15,858 over** | **\$3,585 under** |              |
| Commitment over 24 months          | \$175,716         | \$136,452         |              |

Prices exclude tax. Backup, firewall and internet bandwidth are on a separate Dulles Ridge order and do not change.

#### What we are ordering

We checked three months of readings for every server, including our record online sale on May 14 (2,400 registered bidders). We then scaled that day up to the sales on the current calendar. Most of the servers are larger than their work needs.

| **What the servers do**           | **Now** | **Order** | **What changes**             | **Quote, per month** | **Order, per month** |
|-----------------------------------|---------|-----------|------------------------------|----------------------|----------------------|
| Public website and catalogue      | 3       | 3         | Half the size                | \$1,095.00           | \$579.00             |
| Live bidding                      | 4       | 3         | One fewer, same size         | \$1,188.00           | \$877.50             |
| Database                          | 2       | 2         | Same size, less storage      | \$2,264.00           | \$2,232.00           |
| Lot search                        | 2       | 2         | Same size, less storage      | \$840.00             | \$792.00             |
| Lot images                        | 1       | 1         | Less memory and storage      | \$626.00             | \$508.50             |
| Temporary page storage, for speed | 1       | 1         | Less memory                  | \$266.50             | \$152.50             |
| Consignor portal                  | 1       | 1         | No change in size            | \$246.00             | \$246.00             |
| Testing new versions              | 1       | 1         | Half the size                | \$401.00             | \$211.00             |
| Scheduled jobs and monitoring     | 1       | 1         | Half the size                | \$166.00             | \$87.00              |
| Old sale results site             | 1       | 0         | Dropped; nothing uses it now | \$229.00             | \$0.00               |
| **Total**                         | **17**  | **15**    |                              | **\$7,321.50**       | **\$5,685.50**       |

The website, bidding and search servers work in groups. Each group is sized so that a sale can go on if one of its servers fails.

#### How we handle the November Americana sale

The sale on November 12 is forecast at 3,600 online bidders, one and a half times our record. For that evening the website and live bidding each need one more server. **We recommend renting both for November 9 to 15, for \$189.** Keeping them permanently would cost \$5,826 a year and take the yearly total to \$74,052, over the budget. The other servers cannot be added for a week, so they are already sized for the November sale.

#### What could go wrong

- **More bidders than forecast in November.** The order has room for about 3,800. The database reaches our safety limit first, and it is already on the largest plan Dulles Ridge sells. Above that number the site could slow down. We will check the forecast again on October 19 and pause database work that the sale does not need, such as reports, that evening.

- **A server fails during the sale.** The website, bidding and search carry on. The second database server takes over, but it would run at about 94% of its capacity if reports were still running, which is another reason to pause them. Lot images and temporary page storage have one server each, as they do today, so a fault there would interrupt the site.

- **We order too small.** We can move to a larger server, add storage or add a server at any time at the quoted prices. We cannot reduce anything until the term ends, so we order what we need now and add later.

- **Another sale outgrows the bidding servers.** Three are enough for about 2,740 bidders. The May 13, 2027 fine art sale is forecast at 2,600, with two estates not yet signed. If the forecast rises above 2,740, we rent one more bidding server for that week, for \$115.

- **The move runs late.** Our lead developer, Tiffany Cox, needs about two weeks to rebuild the servers and is away August 3 to 14. She can start on August 17, and the present servers run until September 30. That leaves about a month to spare.

- **Storage fills up in the second year.** Extending it could add up to \$1,146 that year. The total would still be under \$72,000.

#### Dates

| **Date**            | **What happens**                                                                                                                                      | **Who**             |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| **Friday, July 24** | **Approve this order**                                                                                                                                | **Harold Castillo** |
| Monday, July 27     | Send our server list to Dulles Ridge. **Final deadline: Friday, July 31**                                                                             | Janet Hunt          |
| **Friday, July 31** | **Sign the revised quote. The present quote expires on August 7**                                                                                     | **Harold Castillo** |
| August 17 to 28     | Build and test the new servers. They are free until October 1                                                                                         | Tiffany Cox         |
| By September 30     | Finish the move and save a copy of the old results site, to keep for 12 months. The present servers are switched off that day and erased a week later | Digital Operations  |
| October 1           | New term and new prices start                                                                                                                         | Dulles Ridge        |
| October 26          | Last day to rent more servers for the November sale                                                                                                   | Digital Operations  |

## Dulles\_Ridge\_server\_review.xlsx

[Open the file](output/Dulles_Ridge_server_review.xlsx) · Excel workbook, 124 KB

**Sheet: Summary**

| Dulles Ridge renewal: what to order |   |   |   |   |   |
|---|---|---|---|---|---|
| Blagden Row Auctioneers, Digital Operations. Internal. Supports the recommendation of July 14, 2026. Prices exclude tax. |   |   |   |   |   |
| Cost against the quote and the budget |   |   |   |   |   |
|   | Quote as sent | Order | Budget | Order minus quote | Note |
| Permanent servers | 17 | 15 |   | -2 | Drop the old results site and the fourth bidding server. |
| Monthly | 7321.5 | 5685.5 | 6000 | -1636 |   |
| Yearly, permanent servers | 87858 | 68226 | 72000 | -19632 |   |
| November rental, 7 days |   | 188.8 |   | 188.8 | One web and one bidding server. |
| First contract year | 87858 | 68414.8 | 72000 | -19443.2 | October 1, 2026 to September 30, 2027. |
| Over or under budget (minus is under) | 15858 | -3585.2 |   |   |   |
| 24 months, permanent servers | 175716 | 136452 |   | -39264 | The commitment being signed, before the November rental. |
| Second year: most that disk growth could add |   | 1146 |   |   | If every disk that reaches 80% is extended. A 2027 sale above the limits on the November sheet would also need rented servers. |
| Where the saving comes from (per month) |   |   |   |   |   |
| Group | Quote | Order | Order minus quote | Servers | What is ordered |
| Web | 1095 | 579 | -516 | 3 to 3 | 3 x G4-16, 100 GB SSD, Ubuntu 24.04 |
| Bidding | 1188 | 877.5 | -310.5 | 4 to 3 | 3 x C8-16, 50 GB SSD, Ubuntu 24.04 |
| Database | 2264 | 2232 | -32 | 2 to 2 | 2 x M16-128, 700 GB NVMe, Ubuntu 24.04 |
| Search | 840 | 792 | -48 | 2 to 2 | 2 x G8-32, 250 GB NVMe, Rocky Linux 9 |
| Image | 626 | 508.5 | -117.5 | 1 to 1 | 1 x C8-16, 2,450 GB SSD, Ubuntu 24.04 |
| Cache | 266.5 | 152.5 | -114 | 1 to 1 | 1 x C4-8, 50 GB SSD, Ubuntu 24.04 |
| Portal | 246 | 246 | 0 | 1 to 1 | 1 x G4-16, 200 GB SSD, Windows Server 2022 |
| Staging | 401 | 211 | -190 | 1 to 1 | 1 x G4-16, 300 GB SSD, Ubuntu 24.04 |
| Support | 166 | 87 | -79 | 1 to 1 | 1 x C2-4, 100 GB SSD, Ubuntu 24.04 |
| Archive | 229 | 0 | -229 | 1 to 0 | Not renewed |
| Total | 7321.5 | 5685.5 | -1636 | 17 to 15 |   |
| Checks |   |   |   |   |   |
| Quote prices add up to the quoted yearly total | OK |   |   |   |   |
| Order list total equals the server review total | OK |   |   |   |   |
| Order list rental equals the November sheet | OK |   |   |   |   |
| All groups meet the CPU and memory limits | OK |   |   |   |   |
| All disks at or under 80% on September 30, 2027 | OK |   |   |   |   |
| Assumptions |   |   |   |   |   |
| The \$72,000 budget is compared with the quote on the same basis: 12 months from October 1, before tax, and without backup, firewall and bandwidth (service order SO-2231-B). |   |   |   |   |   |
| The May 13, 2027 sale is sized at its forecast of 2,600 bidders, although two estates are not signed. |   |   |   |   |   |
| One reading is set aside: staging CPU on June 9 (58.3%), a one-off load test. brw-web-03 has no readings for April 21. There was no sale that day, so its peak is not affected. |   |   |   |   |   |
| The claim that new processors do 20% to 30% more work is not counted. |   |   |   |   |   |
| Operating systems: Ubuntu 22.04 (April 2027) and Debian 12 (June 2028) lose support before the term ends on September 30, 2028. Debian 13, Rocky Linux 10 and Windows Server 2025 are not tested or not supported by the vendor. |   |   |   |   |   |
| The renewal has to be a fresh build in any case. Dulles Ridge does not offer the older systems now in use on the new platform, except Ubuntu 22.04. |   |   |   |   |   |

**Sheet: Server review**

| Server review: all 17 servers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings are Zabbix, April 1 to June 30, 2026. Limits are from the Web Server Standard, version 3. Percentages under "Check" are for the ordered server. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Server |   |   | What we have |   |   |   |   |   | Busiest use, Apr 1 to Jun 30 |   |   |   | What to order, and why |   |   |
| Server | Job | Group | Plan | vCPU | RAM GB | Data disk GB | Disk type | Operating system | CPU, busiest hour | Day | Memory, busiest hour GB | Disk used Jun 30 GB | Action | Plan | vCPU |
| brw-web-01 | Public site and catalogue | Web | G8-32 | 8 | 32 | 100 | SSD | Ubuntu 22.04 | 0.213 | 2026-05-14 | 9.2 | 41.2 | Smaller | G4-16 | 4 |
| brw-web-02 | Public site and catalogue | Web | G8-32 | 8 | 32 | 100 | SSD | Ubuntu 22.04 | 0.204 | 2026-05-14 | 9 | 40.8 | Smaller | G4-16 | 4 |
| brw-web-03 | Public site and catalogue | Web | G8-32 | 8 | 32 | 100 | SSD | Ubuntu 22.04 | 0.213 | 2026-05-14 | 9.1 | 41 | Smaller | G4-16 | 4 |
| brw-bid-01 | Live bidding | Bidding | C8-16 | 8 | 16 | 100 | SSD | Ubuntu 22.04 | 0.354 | 2026-05-14 | 10.2 | 22.1 | Same plan, smaller disk | C8-16 | 8 |
| brw-bid-02 | Live bidding | Bidding | C8-16 | 8 | 16 | 100 | SSD | Ubuntu 22.04 | 0.346 | 2026-05-14 | 10 | 21.7 | Same plan, smaller disk | C8-16 | 8 |
| brw-bid-03 | Live bidding | Bidding | C8-16 | 8 | 16 | 100 | SSD | Ubuntu 22.04 | 0.359 | 2026-05-14 | 10.2 | 22.4 | Same plan, smaller disk | C8-16 | 8 |
| brw-bid-04 | Live bidding | Bidding | C8-16 | 8 | 16 | 100 | SSD | Ubuntu 22.04 | 0.341 | 2026-05-14 | 9.9 | 21.5 | Do not renew | none |   |
| brw-db-01 | Database, primary | Database | M16-128 | 16 | 128 | 800 | NVMe | Ubuntu 22.04 | 0.44 | 2026-05-14 | 84.6 | 412.3 | Same plan, smaller disk | M16-128 | 16 |
| brw-db-02 | Database, replica | Database | M16-128 | 16 | 128 | 800 | NVMe | Ubuntu 22.04 | 0.186 | 2026-05-14 | 82.9 | 411.8 | Same plan, smaller disk | M16-128 | 16 |
| brw-srch-01 | Lot search | Search | G8-32 | 8 | 32 | 400 | NVMe | Rocky Linux 8 | 0.252 | 2026-05-14 | 21 | 148.4 | Same plan, smaller disk | G8-32 | 8 |
| brw-srch-02 | Lot search | Search | G8-32 | 8 | 32 | 400 | NVMe | Rocky Linux 8 | 0.244 | 2026-05-14 | 20.8 | 147.9 | Same plan, smaller disk | G8-32 | 8 |
| brw-img-01 | Lot images: storage, resizing, delivery | Image | G8-32 | 8 | 32 | 3000 | SSD | Debian 11 | 0.28 | 2026-05-14 | 7.4 | 1612 | Smaller | C8-16 | 8 |
| brw-cache-01 | Page and session cache | Cache | M4-32 | 4 | 32 | 50 | SSD | Debian 11 | 0.091 | 2026-05-14 | 6.1 | 11.8 | Smaller | C4-8 | 4 |
| brw-portal-01 | Consignor portal | Portal | G4-16 | 4 | 16 | 200 | SSD | Windows Server 2016 | 0.312 | 2026-06-01 | 9.8 | 104 | Same size | G4-16 | 4 |
| brw-stg-01 | Testing (not public) | Staging | G8-32 | 8 | 32 | 500 | SSD | Ubuntu 22.04 | 0.184 | 2026-05-06 | 11.1 | 214 | Smaller | G4-16 | 4 |
| brw-util-01 | Deployments, scheduled jobs, monitoring | Support | C4-8 | 4 | 8 | 200 | SSD | Ubuntu 20.04 | 0.223 | 2026-05-31 | 2.9 | 61.3 | Smaller | C2-4 | 2 |
| brw-arch-01 | Past sale results (old site) | Archive | G4-16 | 4 | 16 | 500 | SSD | Ubuntu 18.04 | 0.008 | 2026-04-05 | 1.2 | 287.4 | Do not renew | none |   |
| Monthly total, 17 servers now, 15 ordered |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yearly total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Order list**

| Server order: Blagden Row Auctioneers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Contract DRH-2231. Replaces section 1 of quote DRH-Q-26-0718. Term: 24 months, October 1, 2026 to September 30, 2028. |   |   |   |   |   |   |   |   |   |   |
| A. Permanent servers |   |   |   |   |   |   |   |   |   |   |
| Line | Use | Servers | Quantity | Plan | Data disk each (GB) | Disk type | Windows license | Operating system image | Price each per month | Monthly total |
| 1 | Web pool | brw-web-01, -02, -03 | 3 | G4-16 | 100 | SSD | No | Ubuntu Server 24.04 LTS | 193 | 579 |
| 2 | Bidding pool | brw-bid-01, -02, -03 | 3 | C8-16 | 50 | SSD | No | Ubuntu Server 24.04 LTS | 292.5 | 877.5 |
| 3 | Database pair | brw-db-01, -02 | 2 | M16-128 | 700 | NVMe | No | Ubuntu Server 24.04 LTS | 1116 | 2232 |
| 4 | Search pool | brw-srch-01, -02 | 2 | G8-32 | 250 | NVMe | No | Rocky Linux 9 | 396 | 792 |
| 5 | Image server | brw-img-01 | 1 | C8-16 | 2450 | SSD | No | Ubuntu Server 24.04 LTS | 508.5 | 508.5 |
| 6 | Cache server | brw-cache-01 | 1 | C4-8 | 50 | SSD | No | Ubuntu Server 24.04 LTS | 152.5 | 152.5 |
| 7 | Portal server | brw-portal-01 | 1 | G4-16 | 200 | SSD | Yes, 4 vCPU | Windows Server 2022 | 246 | 246 |
| 8 | Staging server | brw-stg-01 | 1 | G4-16 | 300 | SSD | No | Ubuntu Server 24.04 LTS | 211 | 211 |
| 9 | Support server | brw-util-01 | 1 | C2-4 | 100 | SSD | No | Ubuntu Server 24.04 LTS | 87 | 87 |
| Total |   |   | 15 |   |   |   |   |   |   | 5685.5 |
| Yearly total |   |   |   |   |   |   |   |   |   | 68226 |
| B. Short-term servers (quote section 4) |   |   |   |   |   |   |   |   |   |   |
| Line | Use | Dates | Quantity | Plan | Data disk each (GB) | Disk type | Windows license | Operating system image | Price each for 7 days | Total |
| 10 | Added to web pool | November 9 to 15, 2026 | 1 | G4-16 | 100 | SSD | No | Ubuntu Server 24.04 LTS | 73.6 | 73.6 |
| 11 | Added to bidding pool | November 9 to 15, 2026 | 1 | C8-16 | 50 | SSD | No | Ubuntu Server 24.04 LTS | 115.2 | 115.2 |
| Total |   |   | 2 |   |   |   |   |   |   | 188.8 |
| C. Servers not renewed |   |   |   |   |   |   |   |   |   |   |
| brw-bid-04 and brw-arch-01. Both end with the present contract on September 30, 2026. |   |   |   |   |   |   |   |   |   |   |
| D. Please confirm |   |   |   |   |   |   |   |   |   |   |
| 1. A revised quote at these sizes and prices, for signature. |   |   |   |   |   |   |   |   |   |   |
| 2. Permanent servers ready on August 17, 2026, free until October 1, 2026. |   |   |   |   |   |   |   |   |   |   |
| 3. Short-term servers booked for November 9 to 15, 2026. |   |   |   |   |   |   |   |   |   |   |
| 4. The network speed (Mbps) included with each server. |   |   |   |   |   |   |   |   |   |   |
| All plans are at the 24-month price. Each plan includes a 50 GB system disk. Prices exclude tax. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sizing**

| Sizing: work at the busiest hour against the limits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CPU is turned into vCPU in use so that servers of different sizes can be compared. Sale-driven groups are scaled by registered online bidders. Memory is not scaled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Servers now | Type | vCPU each now | vCPU in use, busiest hour | vCPU in use at 2,600 bidders | vCPU in use at 3,600 bidders | Plan ordered | Number ordered | vCPU each | RAM GB | CPU at 2,600 bidders | CPU at 3,600 bidders, as ordered | CPU at 3,600 with rented server | CPU limit | Memory, busiest GB |
| Web | 3 | Pool | 8 | 5.04 | 5.46 | 7.56 | G4-16 | 3 | 4 | 16 | 0.6825 | 0.945 | 0.63 | 0.8 | 9.2 |
| Bidding | 4 | Pool | 8 | 11.2 | 12.1333 | 16.8 | C8-16 | 3 | 8 | 16 | 0.7583 | 1.05 | 0.7 | 0.8 | 10.2 |
| Database | 2 | Pair | 16 | 7.04 | 7.6267 | 10.56 | M16-128 | 2 | 16 | 128 | 0.4767 | 0.66 | not needed | 0.7 | 84.6 |
| Search | 2 | Pool | 8 | 3.968 | 4.2987 | 5.952 | G8-32 | 2 | 8 | 32 | 0.5373 | 0.744 | not needed | 0.8 | 21 |
| Image | 1 | Single | 8 | 2.24 | 2.4267 | 3.36 | C8-16 | 1 | 8 | 16 | 0.3033 | 0.42 | not needed | 0.7 | 7.4 |
| Cache | 1 | Single | 4 | 0.364 | 0.3943 | 0.546 | C4-8 | 1 | 4 | 8 | 0.0986 | 0.1365 | not needed | 0.7 | 6.1 |
| Portal | 1 | Single | 4 | 1.248 | 1.248 | 1.248 | G4-16 | 1 | 4 | 16 | 0.312 | 0.312 | not needed | 0.7 | 9.8 |
| Staging | 1 | Single | 8 | 1.472 | 1.472 | 1.472 | G4-16 | 1 | 4 | 16 | 0.368 | 0.368 | not needed | 0.7 | 11.1 |
| Support | 1 | Single | 4 | 0.892 | 0.892 | 0.892 | C2-4 | 1 | 2 | 4 | 0.446 | 0.446 | not needed | 0.7 | 2.9 |
| How to read this sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pool: the CPU used by all members at the May 14 sale is added up and spread over the servers left when one is out. Daily peaks are added as if they fell in the same hour, which can only overstate the load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair: each database server is checked on its own, using the busier one, because the replica has to take over. If the primary fails during the November sale, the survivor would also carry the replica's own work: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Portal, staging and support do not follow bidder numbers, so their own busiest hour is used in every column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dulles Ridge says the new processors do 20% to 30% more work per vCPU. As the standard requires, this is not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A red figure is over the limit as ordered. It is the reason for renting one web and one bidding server in November. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Database survivor at 3,600 bidders, reports still running |   |   |   |   |   | 0.939 | Over the 70% limit, under 100%. Pause reports on the replica that evening. |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Plan options**

| Plan options: every plan tried for every group |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The order uses the cheapest plan that passes every test. Filter "Result" to see why others were ruled out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Plan | vCPU | RAM GB | Plan price | Disk and license per server | Number needed | CPU | CPU limit | Memory | Monthly total | Production minimum met | Meets CPU and memory | Result |
| Web | C2-4 | 2 | 4 | 78 | 9 | 5 | 0.6825 | 0.8 | 2.3 | 435 | No | No | Below production minimum |
| Web | G2-8 | 2 | 8 | 96 | 9 | 5 | 0.6825 | 0.8 | 1.15 | 525 | No | No | Below production minimum |
| Web | C4-8 | 4 | 8 | 148 | 9 | 3 | 0.6825 | 0.8 | 1.15 | 471 | Yes | No | Too little memory |
| Web | G4-16 | 4 | 16 | 184 | 9 | 3 | 0.6825 | 0.8 | 0.575 | 579 | Yes | Yes | ORDER: cheapest that passes |
| Web | M4-32 | 4 | 32 | 262 | 9 | 3 | 0.6825 | 0.8 | 0.2875 | 813 | Yes | Yes | Passes, costs more |
| Web | C8-16 | 8 | 16 | 288 | 9 | 2 | 0.6825 | 0.8 | 0.575 | 594 | Yes | Yes | Passes, costs more |
| Web | G8-32 | 8 | 32 | 356 | 9 | 2 | 0.6825 | 0.8 | 0.2875 | 730 | Yes | Yes | Passes, costs more |
| Web | M8-64 | 8 | 64 | 508 | 9 | 2 | 0.6825 | 0.8 | 0.1437 | 1034 | Yes | Yes | Passes, costs more |
| Web | G16-64 | 16 | 64 | 696 | 9 | 2 | 0.3412 | 0.8 | 0.1437 | 1410 | Yes | Yes | Passes, costs more |
| Web | M12-96 | 12 | 96 | 756 | 9 | 2 | 0.455 | 0.8 | 0.0958 | 1530 | Yes | Yes | Passes, costs more |
| Web | M16-128 | 16 | 128 | 1004 | 9 | 2 | 0.3412 | 0.8 | 0.0719 | 2026 | Yes | Yes | Passes, costs more |
| Bidding | C2-4 | 2 | 4 | 78 | 4.5 | 9 | 0.7583 | 0.8 | 2.55 | 742.5 | No | No | Not tuned for this size |
| Bidding | G2-8 | 2 | 8 | 96 | 4.5 | 9 | 0.7583 | 0.8 | 1.275 | 904.5 | No | No | Not tuned for this size |
| Bidding | C4-8 | 4 | 8 | 148 | 4.5 | 5 | 0.7583 | 0.8 | 1.275 | 762.5 | Yes | No | Not tuned for this size |
| Bidding | G4-16 | 4 | 16 | 184 | 4.5 | 5 | 0.7583 | 0.8 | 0.6375 | 942.5 | Yes | Yes | Not tuned for this size |
| Bidding | M4-32 | 4 | 32 | 262 | 4.5 | 5 | 0.7583 | 0.8 | 0.3187 | 1332.5 | Yes | Yes | Not tuned for this size |
| Bidding | C8-16 | 8 | 16 | 288 | 4.5 | 3 | 0.7583 | 0.8 | 0.6375 | 877.5 | Yes | Yes | ORDER: cheapest that passes |
| Bidding | G8-32 | 8 | 32 | 356 | 4.5 | 3 | 0.7583 | 0.8 | 0.3187 | 1081.5 | Yes | Yes | Not tuned for this size |
| Bidding | M8-64 | 8 | 64 | 508 | 4.5 | 3 | 0.7583 | 0.8 | 0.1594 | 1537.5 | Yes | Yes | Not tuned for this size |
| Bidding | G16-64 | 16 | 64 | 696 | 4.5 | 2 | 0.7583 | 0.8 | 0.1594 | 1401 | Yes | Yes | Not tuned for this size |
| Bidding | M12-96 | 12 | 96 | 756 | 4.5 | 3 | 0.5056 | 0.8 | 0.1062 | 2281.5 | Yes | Yes | Not tuned for this size |
| Bidding | M16-128 | 16 | 128 | 1004 | 4.5 | 2 | 0.7583 | 0.8 | 0.0797 | 2017 | Yes | Yes | Not tuned for this size |
| Database | C2-4 | 2 | 4 | 78 | 112 | 2 | 5.28 | 0.7 | 21.15 | 380 | No | No | Below production minimum |
| Database | G2-8 | 2 | 8 | 96 | 112 | 2 | 5.28 | 0.7 | 10.575 | 416 | No | No | Below production minimum |
| Database | C4-8 | 4 | 8 | 148 | 112 | 2 | 2.64 | 0.7 | 10.575 | 520 | Yes | No | Too little CPU and memory |
| Database | G4-16 | 4 | 16 | 184 | 112 | 2 | 2.64 | 0.7 | 5.2875 | 592 | Yes | No | Too little CPU and memory |
| Database | M4-32 | 4 | 32 | 262 | 112 | 2 | 2.64 | 0.7 | 2.6437 | 748 | Yes | No | Too little CPU and memory |
| Database | C8-16 | 8 | 16 | 288 | 112 | 2 | 1.32 | 0.7 | 5.2875 | 800 | Yes | No | Too little CPU and memory |
| Database | G8-32 | 8 | 32 | 356 | 112 | 2 | 1.32 | 0.7 | 2.6437 | 936 | Yes | No | Too little CPU and memory |
| Database | M8-64 | 8 | 64 | 508 | 112 | 2 | 1.32 | 0.7 | 1.3219 | 1240 | Yes | No | Too little CPU and memory |
| Database | G16-64 | 16 | 64 | 696 | 112 | 2 | 0.66 | 0.7 | 1.3219 | 1616 | Yes | No | Too little memory |
| Database | M12-96 | 12 | 96 | 756 | 112 | 2 | 0.88 | 0.7 | 0.8812 | 1736 | Yes | No | Too little CPU and memory |
| Database | M16-128 | 16 | 128 | 1004 | 112 | 2 | 0.66 | 0.7 | 0.6609 | 2232 | Yes | Yes | ORDER: cheapest that passes |
| Search | C2-4 | 2 | 4 | 78 | 40 | 5 | 0.744 | 0.8 | 5.25 | 590 | No | No | Below production minimum |
| Search | G2-8 | 2 | 8 | 96 | 40 | 5 | 0.744 | 0.8 | 2.625 | 680 | No | No | Below production minimum |
| Search | C4-8 | 4 | 8 | 148 | 40 | 3 | 0.744 | 0.8 | 2.625 | 564 | Yes | No | Too little memory |
| Search | G4-16 | 4 | 16 | 184 | 40 | 3 | 0.744 | 0.8 | 1.3125 | 672 | Yes | No | Too little memory |
| Search | M4-32 | 4 | 32 | 262 | 40 | 3 | 0.744 | 0.8 | 0.6562 | 906 | Yes | Yes | Passes, costs more |
| Search | C8-16 | 8 | 16 | 288 | 40 | 2 | 0.744 | 0.8 | 1.3125 | 656 | Yes | No | Too little memory |
| Search | G8-32 | 8 | 32 | 356 | 40 | 2 | 0.744 | 0.8 | 0.6562 | 792 | Yes | Yes | ORDER: cheapest that passes |
| Search | M8-64 | 8 | 64 | 508 | 40 | 2 | 0.744 | 0.8 | 0.3281 | 1096 | Yes | Yes | Passes, costs more |
| Search | G16-64 | 16 | 64 | 696 | 40 | 2 | 0.372 | 0.8 | 0.3281 | 1472 | Yes | Yes | Passes, costs more |
| Search | M12-96 | 12 | 96 | 756 | 40 | 2 | 0.496 | 0.8 | 0.2188 | 1592 | Yes | Yes | Passes, costs more |
| Search | M16-128 | 16 | 128 | 1004 | 40 | 2 | 0.372 | 0.8 | 0.1641 | 2088 | Yes | Yes | Passes, costs more |
| Image | C2-4 | 2 | 4 | 78 | 220.5 | 1 | 1.68 | 0.7 | 1.85 | 298.5 | No | No | Below production minimum |
| Image | G2-8 | 2 | 8 | 96 | 220.5 | 1 | 1.68 | 0.7 | 0.925 | 316.5 | No | No | Below production minimum |
| Image | C4-8 | 4 | 8 | 148 | 220.5 | 1 | 0.84 | 0.7 | 0.925 | 368.5 | Yes | No | Too little CPU and memory |
| Image | G4-16 | 4 | 16 | 184 | 220.5 | 1 | 0.84 | 0.7 | 0.4625 | 404.5 | Yes | No | Too little CPU |
| Image | M4-32 | 4 | 32 | 262 | 220.5 | 1 | 0.84 | 0.7 | 0.2313 | 482.5 | Yes | No | Too little CPU |
| Image | C8-16 | 8 | 16 | 288 | 220.5 | 1 | 0.42 | 0.7 | 0.4625 | 508.5 | Yes | Yes | ORDER: cheapest that passes |
| Image | G8-32 | 8 | 32 | 356 | 220.5 | 1 | 0.42 | 0.7 | 0.2313 | 576.5 | Yes | Yes | Passes, costs more |
| Image | M8-64 | 8 | 64 | 508 | 220.5 | 1 | 0.42 | 0.7 | 0.1156 | 728.5 | Yes | Yes | Passes, costs more |
| Image | G16-64 | 16 | 64 | 696 | 220.5 | 1 | 0.21 | 0.7 | 0.1156 | 916.5 | Yes | Yes | Passes, costs more |
| Image | M12-96 | 12 | 96 | 756 | 220.5 | 1 | 0.28 | 0.7 | 0.0771 | 976.5 | Yes | Yes | Passes, costs more |
| Image | M16-128 | 16 | 128 | 1004 | 220.5 | 1 | 0.21 | 0.7 | 0.0578 | 1224.5 | Yes | Yes | Passes, costs more |
| Cache | C2-4 | 2 | 4 | 78 | 4.5 | 1 | 0.273 | 0.7 | 1.525 | 82.5 | No | No | Below production minimum |
| Cache | G2-8 | 2 | 8 | 96 | 4.5 | 1 | 0.273 | 0.7 | 0.7625 | 100.5 | No | Yes | Below production minimum |

… (43 more rows in the original file)

**Sheet: Disks**

| Data disks: growth and size to order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard, section 4: no more than 80% full at the end of the first contract year (September 30, 2027). Sold in 50 GB steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Server | Disk type | Disk now GB | Used Apr 1 GB | Used Jun 30 GB | Growth GB per day | Use on Sep 30, 2027 GB | Smallest size that holds it at 80% GB | Order GB | Full on Sep 30, 2027 | Full if one step (50 GB) smaller | Use on Sep 30, 2028 GB | Reaches 80% | Size needed to end of term GB | Extra per month if extended |
| brw-web-01 | SSD | 100 | 40.3 | 41.2 | 0.01 | 45.77 | 100 | 100 | 0.4577 | 0.9154 | 49.43 | after the term | 100 | 0 |
| brw-web-02 | SSD | 100 | 39.9 | 40.8 | 0.01 | 45.37 | 100 | 100 | 0.4537 | 0.9074 | 49.03 | after the term | 100 | 0 |
| brw-web-03 | SSD | 100 | 40.1 | 41 | 0.01 | 45.57 | 100 | 100 | 0.4557 | 0.9114 | 49.23 | after the term | 100 | 0 |
| brw-bid-01 | SSD | 100 | 22.1 | 22.1 | 0 | 22.1 | 50 | 50 | 0.442 | smallest sold | 22.1 | after the term | 50 | 0 |
| brw-bid-02 | SSD | 100 | 21.7 | 21.7 | 0 | 21.7 | 50 | 50 | 0.434 | smallest sold | 21.7 | after the term | 50 | 0 |
| brw-bid-03 | SSD | 100 | 22.4 | 22.4 | 0 | 22.4 | 50 | 50 | 0.448 | smallest sold | 22.4 | after the term | 50 | 0 |
| brw-bid-04 | SSD | 100 | 21.5 | 21.5 | 0 | 21.5 |   | none |   |   |   |   |   |   |
| brw-db-01 | NVMe | 800 | 387.1 | 412.3 | 0.28 | 540.26 | 700 | 700 | 0.7718 | 0.8312 | 642.74 | 2027-12-09 12:00 | 850 | 24 |
| brw-db-02 | NVMe | 800 | 386.6 | 411.8 | 0.28 | 539.76 | 700 | 700 | 0.7711 | 0.8304 | 642.24 | 2027-12-11 06:51 | 850 | 24 |
| brw-srch-01 | NVMe | 400 | 141 | 148.4 | 0.0822 | 185.965 | 250 | 250 | 0.7439 | 0.9298 | 216.051 | 2028-03-18 17:41 | 300 | 8 |
| brw-srch-02 | NVMe | 400 | 140.5 | 147.9 | 0.0822 | 185.465 | 250 | 250 | 0.7419 | 0.9273 | 215.551 | 2028-03-24 19:40 | 300 | 8 |
| brw-img-01 | SSD | 3000 | 1549.7 | 1612 | 0.6922 | 1928.34 | 2450 | 2450 | 0.7871 | 0.8035 | 2181.68 | 2027-11-14 17:52 | 2750 | 27 |
| brw-cache-01 | SSD | 50 | 11.8 | 11.8 | 0 | 11.8 | 50 | 50 | 0.236 | smallest sold | 11.8 | after the term | 50 | 0 |
| brw-portal-01 | SSD | 200 | 98.1 | 104 | 0.0656 | 133.979 | 200 | 200 | 0.6699 | 0.8932 | 157.989 | after the term | 200 | 0 |
| brw-stg-01 | SSD | 500 | 211 | 214 | 0.0333 | 229.218 | 300 | 300 | 0.7641 | 0.9169 | 241.406 | 2028-08-18 18:44 | 350 | 4.5 |
| brw-util-01 | SSD | 200 | 59.8 | 61.3 | 0.0167 | 68.9319 | 100 | 100 | 0.6893 | 1.3786 | 75.0441 | after the term | 100 | 0 |
| brw-arch-01 | SSD | 500 | 287.4 | 287.4 | 0 | 287.4 |   | none |   |   |   |   |   |   |
| Extra per month by the end of the term if every disk is extended |   |   |   |   |   |   |   |   |   |   |   |   |   | 95.5 |
| Most this could add in the second contract year (12 months) |   |   |   |   |   |   |   |   |   |   |   |   |   | 1146 |
| Growth is the change from April 1 to June 30 divided by 90 days. A straight-line fit through all 91 readings gives the same sizes to order. Members of a pool or pair get the same disk. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| brw-bid-04 and brw-arch-01 are not renewed. The final copy of brw-arch-01 needs 287 GB of storage for 12 months; none of the ordered disks is sized for it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: November**

| November 12 Americana sale: rent or keep? |   |   |   |   |
|---|---|---|---|---|
| Forecast 3,600 online bidders, 1.5 times the busiest sale measured (2,400 on May 14, 2026). |   |   |   |   |
| CPU on the remaining servers with one out (limit 80%) |   |   |   |   |
|   | Web | Bidding |   | What it means |
| Plan | G4-16 | C8-16 |   |   |
| Permanent servers ordered | 3 | 3 |   |   |
| CPU at 2,600 bidders, permanent servers only | 0.6825 | 0.7583 |   | Passes. Covers every other sale on the calendar. |
| CPU at 3,600 bidders, permanent servers only | 0.945 | 1.05 |   | Fails. Each pool is one server short on November 12. |
| CPU at 3,600 bidders, one rented server added | 0.63 | 0.7 |   | Passes. |
| Cost of the extra server in each pool |   |   |   |   |
|   | Web | Bidding | Both | Basis |
| Rent for 7 days, November 9 to 15 | 73.6 | 115.2 | 188.8 | 40% of the monthly plan price. Includes a data disk of up to 100 GB. |
| Keep permanently, per year | 2316 | 3510 | 5826 | Plan and data disk, 12 months. Cannot be removed before the term ends. |
| Extra cost of keeping, per year | 2242.4 | 3394.8 | 5637.2 |   |
| Yearly total if both were permanent |   |   | 74052 | Over the \$72,000 budget. |
| Recommendation: rent one web server and one bidding server for November 9 to 15. |   |   |   |   |
| Most registered bidders each group can carry inside the limit |   |   |   |   |
| Group | Permanent servers only | With rented servers | Forecast, Nov 12 | Note |
| Web | 3047 | 4571 | 3600 | Rent more if the forecast rises. |
| Bidding | 2742 | 4114 | 3600 | Any other sale forecast above this needs a rented server. May 13, 2027 is forecast at 2,600 and has two estates not yet signed. |
| Database | 3818 | n/a | 3600 | The tightest limit on November 12. Already the largest plan; it cannot be added to for a week. |
| Search | 3870 | n/a | 3600 | Cannot be added to for a week. |
| Image | 6000 | n/a | 3600 |   |
| Cache | 18461 | n/a | 3600 |   |
| Timing |   |   |   |   |
| Step | Date |   |   | Note |
| Order with the main list | By July 31, 2026 |   |   | Booking now avoids a separate October deadline. |
| Online bidder forecast checked again | October 19, 2026 |   |   | National press starts in mid-October. |
| Last day to order or add rented servers | October 26, 2026 |   |   | 10 business days before November 9. |
| Rented servers start | November 9, 2026 |   |   | Monday. Three days to install and test. November 11 is Veterans Day. |
| Sale | November 12, 2026 |   |   | Thursday, 5 pm, single session. |
| Rented servers end | November 15, 2026 |   |   | Seven days, one charge. |
| Network |   |   |   |   |
| At the May 14 sale the image server sent 486 Mbps in its busiest hour. Scaled to November that is about 729 Mbps. |   |   |   |   |
| The quote does not give the network speed of each server. The order list asks Dulles Ridge to confirm it. The standard sets no network limit. |   |   |   |   |

**Sheet: Prices and limits**

| Prices, limits and other inputs |   |   |   |   |
|---|---|---|---|---|
| Typed from the quote, the standard and the sale calendar. Blue figures are inputs; the other sheets calculate from them. |   |   |   |   |
| Server plan | vCPU | RAM (GB) | 24-month price |   |
| C2-4 | 2 | 4 | 78 |   |
| G2-8 | 2 | 8 | 96 |   |
| C4-8 | 4 | 8 | 148 |   |
| G4-16 | 4 | 16 | 184 |   |
| M4-32 | 4 | 32 | 262 |   |
| C8-16 | 8 | 16 | 288 |   |
| G8-32 | 8 | 32 | 356 |   |
| M8-64 | 8 | 64 | 508 |   |
| G16-64 | 16 | 64 | 696 |   |
| M12-96 | 12 | 96 | 756 |   |
| M16-128 | 16 | 128 | 1004 |   |
| Other prices and limits | Value |   |   | Source |
| SSD data disk, per GB per month | 0.09 |   |   | Quote, section 3 |
| NVMe data disk, per GB per month | 0.16 |   |   | Quote, section 3 |
| Windows Server license, per vCPU per month | 11 |   |   | Quote, section 3 |
| Short-term server, share of monthly price per 7 days | 0.4 |   |   | Quote, section 4 |
| CPU limit, single server or database pair | 0.7 |   |   | Standard, section 2 |
| CPU limit, pool with one server out | 0.8 |   |   | Standard, section 2 |
| Memory limit | 0.8 |   |   | Standard, section 2 |
| Disk limit at end of first contract year | 0.8 |   |   | Standard, section 4 |
| Bidders at busiest sale measured (May 14, 2026) | 2400 |   |   | Sale calendar, BR-2635 |
| Bidders at largest sale on the calendar (Nov 12, 2026) | 3600 |   |   | Sale calendar, BR-2645 |
| Bidders at next largest sale (May 13, 2027) | 2600 |   |   | Sale calendar, BR-2654 |
| Date of busiest sale measured | 2026-05-14 |   |   | Sale calendar |
| Last day of readings | 2026-06-30 |   |   | Zabbix export |
| End of first contract year | 2027-09-30 |   |   | Quote |
| End of term | 2028-09-30 |   |   | Quote |
| Yearly budget | 72000 |   |   | Janet Hunt, July 9, 2026 |
| Yearly total in the quote | 87858 |   |   | Quote, section 1 |

**Sheet: Readings**

| Zabbix daily readings, April 1 to June 30, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Unchanged from the export, with two columns added: Group, and Set aside (readings left out of the sizing). |   |   |   |   |   |   |   |   |   |
| Date | Server | CPU average % | CPU busiest hour % | Memory average GB | Memory busiest hour GB | Data disk used GB | Network out, busiest hour Mbps | Group | Set aside |
| 2026-04-01 | brw-web-01 | 2.2 | 5.3 | 7.3 | 7.7 | 40.3 | 37.1 | Web |   |
| 2026-04-01 | brw-web-02 | 2.6 | 5.7 | 7.1 | 7.5 | 39.9 | 32 | Web |   |
| 2026-04-01 | brw-web-03 | 1.9 | 5.1 | 7.3 | 7.7 | 40.1 | 33 | Web |   |
| 2026-04-01 | brw-bid-01 | 1.1 | 2.5 | 6.8 | 7.1 | 22.1 | 4.3 | Bidding |   |
| 2026-04-01 | brw-bid-02 | 1 | 2.5 | 6.9 | 7.1 | 21.7 | 3.9 | Bidding |   |
| 2026-04-01 | brw-bid-03 | 1.2 | 2.7 | 6.9 | 7.2 | 22.4 | 4.3 | Bidding |   |
| 2026-04-01 | brw-bid-04 | 0.9 | 2.5 | 6.6 | 7.1 | 21.5 | 3.9 | Bidding |   |
| 2026-04-01 | brw-db-01 | 5 | 11.9 | 77.8 | 82.1 | 387.1 | 62 | Database |   |
| 2026-04-01 | brw-db-02 | 2 | 4.6 | 78 | 81 | 386.6 | 24.2 | Database |   |
| 2026-04-01 | brw-srch-01 | 2.3 | 6.3 | 18 | 19.4 | 141 | 12.5 | Search |   |
| 2026-04-01 | brw-srch-02 | 2.4 | 6.5 | 18.6 | 19.4 | 140.5 | 11.6 | Search |   |
| 2026-04-01 | brw-img-01 | 3.9 | 9.5 | 5.6 | 5.8 | 1549.7 | 89.2 | Image |   |
| 2026-04-01 | brw-cache-01 | 0.9 | 2.1 | 5.3 | 5.6 | 11.8 | 18.8 | Cache |   |
| 2026-04-01 | brw-portal-01 | 11.1 | 28.6 | 8.8 | 9.4 | 98.1 | 7.2 | Portal |   |
| 2026-04-01 | brw-stg-01 | 3.6 | 9.8 | 9.5 | 9.8 | 211 | 2.7 | Staging |   |
| 2026-04-01 | brw-util-01 | 6.7 | 20 | 2.5 | 2.7 | 59.8 | 4.1 | Support |   |
| 2026-04-01 | brw-arch-01 | 0.3 | 0.7 | 1.1 | 1.2 | 287.4 | 0 | Archive |   |
| 2026-04-02 | brw-web-01 | 2.3 | 5 | 7.2 | 7.5 | 40.3 | 38 | Web |   |
| 2026-04-02 | brw-web-02 | 2.2 | 5.7 | 7.3 | 7.6 | 39.9 | 30.6 | Web |   |
| 2026-04-02 | brw-web-03 | 2.1 | 5.6 | 7.3 | 7.7 | 40.1 | 33.4 | Web |   |
| 2026-04-02 | brw-bid-01 | 1.1 | 2.5 | 6.9 | 7.2 | 22.2 | 4.2 | Bidding |   |
| 2026-04-02 | brw-bid-02 | 1 | 2.4 | 6.7 | 7.1 | 21.6 | 4.2 | Bidding |   |
| 2026-04-02 | brw-bid-03 | 1 | 2.6 | 6.8 | 7.2 | 22.4 | 4.2 | Bidding |   |
| 2026-04-02 | brw-bid-04 | 0.9 | 2.2 | 6.6 | 7 | 21.5 | 3.6 | Bidding |   |
| 2026-04-02 | brw-db-01 | 4.3 | 10.3 | 78.4 | 81.9 | 387.1 | 57.1 | Database |   |
| 2026-04-02 | brw-db-02 | 2.1 | 4.7 | 76.7 | 79.4 | 387.3 | 23.3 | Database |   |
| 2026-04-02 | brw-srch-01 | 3 | 6.9 | 18.1 | 19.4 | 141.2 | 11.4 | Search |   |
| 2026-04-02 | brw-srch-02 | 2.5 | 6.1 | 18.2 | 19.2 | 140.6 | 12.5 | Search |   |
| 2026-04-02 | brw-img-01 | 4.4 | 9.6 | 5.5 | 5.9 | 1550.3 | 96.4 | Image |   |
| 2026-04-02 | brw-cache-01 | 1 | 2.3 | 5.3 | 5.7 | 11.8 | 18.7 | Cache |   |
| 2026-04-02 | brw-portal-01 | 13.2 | 30.3 | 9 | 9.3 | 98.1 | 7 | Portal |   |
| 2026-04-02 | brw-stg-01 | 3.4 | 8.2 | 9.3 | 9.7 | 211.1 | 2 | Staging |   |
| 2026-04-02 | brw-util-01 | 6.9 | 19.2 | 2.6 | 2.7 | 59.8 | 4.5 | Support |   |
| 2026-04-02 | brw-arch-01 | 0.2 | 0.6 | 1.1 | 1.1 | 287.4 | 0 | Archive |   |
| 2026-04-03 | brw-web-01 | 2.1 | 5.2 | 7.1 | 7.5 | 40.3 | 30.7 | Web |   |
| 2026-04-03 | brw-web-02 | 2 | 4.9 | 7.3 | 7.6 | 39.9 | 30.5 | Web |   |
| 2026-04-03 | brw-web-03 | 2.3 | 6 | 7.4 | 7.7 | 40.1 | 36.6 | Web |   |
| 2026-04-03 | brw-bid-01 | 0.9 | 2.3 | 6.7 | 7.2 | 22.1 | 3.7 | Bidding |   |
| 2026-04-03 | brw-bid-02 | 1.1 | 2.5 | 6.8 | 7.1 | 21.7 | 4 | Bidding |   |
| 2026-04-03 | brw-bid-03 | 1 | 2.5 | 6.8 | 7.1 | 22.4 | 3.9 | Bidding |   |
| 2026-04-03 | brw-bid-04 | 1 | 2.3 | 6.7 | 7 | 21.6 | 3.6 | Bidding |   |
| 2026-04-03 | brw-db-01 | 4.1 | 10.7 | 77.5 | 80.7 | 387.6 | 65.4 | Database |   |
| 2026-04-03 | brw-db-02 | 2.3 | 5.3 | 77 | 79.5 | 387.2 | 23 | Database |   |
| 2026-04-03 | brw-srch-01 | 3 | 7.4 | 18.6 | 19.5 | 141.2 | 11.3 | Search |   |
| 2026-04-03 | brw-srch-02 | 2.5 | 6.9 | 18 | 19.2 | 140.6 | 11.8 | Search |   |
| 2026-04-03 | brw-img-01 | 4.3 | 9.8 | 5.6 | 5.9 | 1552.3 | 82.8 | Image |   |
| 2026-04-03 | brw-cache-01 | 0.9 | 2.1 | 5.3 | 5.6 | 11.8 | 18.2 | Cache |   |
| 2026-04-03 | brw-portal-01 | 6.4 | 14.7 | 8.3 | 8.8 | 98.2 | 2.8 | Portal |   |
| 2026-04-03 | brw-stg-01 | 3.4 | 8.4 | 9 | 9.5 | 211.1 | 1.9 | Staging |   |
| 2026-04-03 | brw-util-01 | 5.8 | 18.5 | 2.6 | 2.7 | 59.9 | 4.1 | Support |   |
| 2026-04-03 | brw-arch-01 | 0.3 | 0.7 | 1.1 | 1.1 | 287.4 | 0 | Archive |   |
| 2026-04-04 | brw-web-01 | 1.5 | 4 | 7.2 | 7.6 | 40.4 | 24.2 | Web |   |
| 2026-04-04 | brw-web-02 | 1.4 | 3.6 | 6.9 | 7.4 | 39.9 | 23.7 | Web |   |
| 2026-04-04 | brw-web-03 | 1.9 | 4.2 | 7.3 | 7.7 | 40.1 | 26 | Web |   |
| 2026-04-04 | brw-bid-01 | 1 | 2.4 | 6.7 | 7.1 | 22.1 | 3.9 | Bidding |   |
| 2026-04-04 | brw-bid-02 | 0.9 | 2.4 | 6.8 | 7.1 | 21.8 | 3.8 | Bidding |   |
| 2026-04-04 | brw-bid-03 | 1.1 | 2.7 | 6.8 | 7.2 | 22.3 | 3.7 | Bidding |   |

… (1,490 more rows in the original file)
