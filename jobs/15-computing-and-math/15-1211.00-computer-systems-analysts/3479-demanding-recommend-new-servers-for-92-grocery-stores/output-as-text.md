# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## capital\_committee\_memo.docx

[Open the file](output/capital_committee_memo.docx) · Word document, 43 KB

**To:** Capital Committee  
**From:** Theresa Edwards, Director, Store Systems  
**Date:** October 27, 2026

#### What I am asking for

Please approve **\$1,750,000** to replace the back room servers in the 89 stores that will still be open after next June. Of that, \$1,695,224 is planned spending and \$54,776 is contingency. It covers buying, installing and running the servers for five years, before sales tax. The last page lists the few items we had no price for.

We would buy 115 servers, all from **Stillwater Technology Group**. Twenty-three stores get two servers. The other 66 get one, backed by a ready spare at each of our three Field Services depots. All 89 stores would then meet the recovery standard Operations set in September: everything running again within 6 hours at a store with a pharmacy or fuel, and 12 hours elsewhere. Today, when a server breaks, the store is down for 26 hours on average.

What gives is a second server in those 66 stores. It would cost about \$1.08 million more, and most of our outages would still happen. The outage table below shows why.

We also need three things by November 2:

1.  **The order placed.** Stillwater's prices expire November 30, and a late order pushes back the January start.

2.  **A written exception from Steven Lawrence for stores 10, 83 and 142.** They close by June 30, 2027, so they get no new server and will not meet the standard until then. The standard requires his approval before we commit money, so this comes first.

3.  **Steven's answer on batteries.** May we swap worn battery packs during the holiday freeze? If not, we start January 4.

#### What each store gets

The server runs the registers, pharmacy, fuel pumps, shelf labels and pickup. With one server, a technician has to drive the spare to the store and reload its data. Distance and data size decide who needs two: in 23 stores that trip takes more than 6 hours even with a backup copy in the rack. In Billings it would take nine.

| **Group**                   | **Stores** | **What they get**                                                                                                                                  | **Cost**        | **Store numbers**                                                                                                                                     |
|-----------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Two servers                 | 23         | Two servers holding the same live data, so either can run the store within 5 minutes. Each has its own battery unit; 10 stores need a new circuit. | \$751,567       | 3, 4, 5, 6, 7, 13, 32, 33, 36, 41, 52, 54, 55, 60, 63, 76, 91, 95, 110, 114, 126, 135, 141                                                            |
| One server plus backup unit | 31         | One server and a local copy of its data, so a reload takes under 3 hours instead of as many as 12.                                                 | \$464,064       | 11, 20, 23, 24, 25, 28, 39, 42, 45, 58, 59, 61, 67, 72, 75, 78, 82, 85, 87, 102, 104, 111, 113, 119, 120, 122, 130, 136, 140, 145, 147                |
| One server                  | 35         | One server, reloaded from our Spokane data center. These stores are close, have fast circuits or have the 12-hour standard.                        | \$446,474       | 8, 9, 14, 16, 19, 21, 27, 29, 31, 35, 37, 40, 46, 51, 57, 64, 68, 69, 77, 84, 92, 98, 100, 103, 105, 107, 108, 121, 125, 128, 129, 131, 133, 138, 143 |
| Closing                     | 3          | A year of security updates on the old server.                                                                                                      | \$3,540         | 10, 83, 142                                                                                                                                           |
| Depot spares                |            | One server, one battery unit and one USB box each at Spokane, Pasco and Missoula.                                                                  | \$29,580        |                                                                                                                                                       |
| **Total**                   | **92**     |                                                                                                                                                    | **\$1,695,224** |                                                                                                                                                       |

There are two sizes. The smaller E-8 (72) goes to Neighborhood stores and to Community stores with one server. The larger E-16 (43) goes to Marketplace stores, Community stores with two servers, and the depots. We sized them for Thanksgiving week, when registers run 34% to 47% busier than in September, when we took our measurements, plus 2% growth a year to 2031. (Group costs are rounded, so they add to \$1 more than the total.)

#### What it costs

| **Item**                                             | **Quantity** | **Cost**        | **Paid to**           |
|------------------------------------------------------|--------------|-----------------|-----------------------|
| Servers, with five years of next business day repair | 115          | \$779,750       | Stillwater            |
| Software that keeps paired servers in step           | 46           | \$75,900        | Stillwater            |
| Install and moving each store over                   | 89 stores    | \$101,800       | Stillwater            |
| Local backup units                                   | 31           | \$42,780        | Stillwater            |
| USB boxes for the fuel system's license key          | 62           | \$19,220        | Stillwater            |
| Battery units (UPS)                                  | 26           | \$22,360        | Stillwater            |
| Replacement battery packs, five years                | 201          | \$46,230        | Stillwater            |
| Windows Server licenses                              | 274          | \$292,906       | Microsoft reseller    |
| Licenses for each device that connects (CALs)        | 4,562        | \$174,268       | Microsoft reseller    |
| Security updates for the old servers until replaced  | 92 stores    | \$108,560       | Microsoft reseller    |
| New electrical circuits                              | 17           | \$31,450        | Electrical contractor |
| **Planned spending**                                 |              | **\$1,695,224** |                       |
| Contingency (3.2%)                                   |              | \$54,776        |                       |
| **Total request**                                    |              | **\$1,750,000** |                       |

**Why \$575,734 goes to Microsoft.** We own 2016 licenses without upgrade rights, so they do not carry over. Microsoft also ends regular support for our version on January 12, 2027. The holiday freeze runs through January 3, so every store needs a year of paid updates, sold only by the full year. Finishing in 2027 avoids a second year at \$2,360 a store.

All of it falls in fiscal 2027 except \$34,270 for later rounds of battery packs.

#### What two servers in every store would get us

Steven has asked for two servers in every store, so I had every outage ticket from the past three years re-sorted by what the technician actually found.

| **What went wrong**                           | **Outages, 3 years** | **Hours down** | **Outages, June to August** | **Would a second server have helped?** |
|-----------------------------------------------|----------------------|----------------|-----------------------------|----------------------------------------|
| A server broke                                | 24                   | 632            | 1                           | Yes                                    |
| The battery unit's battery failed             | 41                   | 148            | 12                          | Only with its own battery unit         |
| Network or carrier                            | 52                   | 193            | 3                           | No                                     |
| Software or payment processor                 | 42                   | 115            | 4                           | No                                     |
| Power out at the whole store                  | 16                   | 74             | 2                           | No                                     |
| Other: tripped breaker, unplugged, heat, leak | 14                   | 46             | 5                           | Rarely                                 |
| **Total**                                     | **189**              | **1,208**      | **27**                      |                                        |

**It would not put an end to the outages.** A second server helps when a server breaks. That was 24 of 189 outages, and 1 of the 27 this summer. The big problem this summer was old batteries, with 12. Two servers plugged into one worn-out battery go down together. The service desk logged 104 tickets as "Server", but only 22 of those were a broken server.

**Batteries are the cheap fix.** All 41 failures were packs dated at least four calendar years earlier, and 32 packs in our stores today are more than four years old. This plan replaces those first, then every pack about every three years, for \$46,230. New servers also have two power cords. In one-server stores the second goes straight to the wall, so a dead battery unit no longer leaves the server dark.

**Broken servers are rare but slow to fix,** at over half of all hours down. If the same 24 failures happened again, this plan would cut 632 hours to about 92. Two servers everywhere would cut them to about 2. So the extra \$1,078,788 buys about 90 fewer hours down, across the whole chain, over three years. It would also put us \$1,024,012 over the ceiling.

#### Why not the other options

All prices below cover the same 89 stores for five years, including what each quote leaves out.

| **Option**                                     | **Five-year cost** | **Stores meeting standard** | **Why not**                                                                                                                                                                                       |
|------------------------------------------------|--------------------|-----------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stillwater, two servers everywhere             | \$2,774,012        | 89                          | Works, but \$1.02 million over. Stillwater's own quote of \$2,058,960 leaves out licenses, power and batteries.                                                                                   |
| Cobalt Ridge, two servers everywhere           | \$3,119,648        | 89                          | The \$1,727,760 quote looks as if it fits. But its storage design needs a costlier edition of Windows than the one quoted: \$10,270 more per store. It also leaves out device licenses and power. |
| Altamont, three small servers everywhere       | \$2,310,709        | 0                           | The register and pharmacy vendors do not support the software it runs on. Every store has the registers, so no store can use it.                                                                  |
| Stillwater, one server everywhere, with spares | \$1,312,905        | 66                          | Saves \$382,319, but 23 stores miss the standard.                                                                                                                                                 |

Mixing suppliers does not help. A single Cobalt Ridge server costs \$3,761 more per store than the E-8 and \$711 more than the E-16, and we would need two sets of spares.

#### When it happens

| **Date**                | **Step**                                                                                                                |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------|
| By November 2           | Order from Stillwater. Microsoft purchases follow by December 18; those prices expire December 31.                      |
| December 28, January 11 | First 60 servers arrive, then the rest. Nothing changes in stores from November 2 to January 3.                         |
| Week of January 4       | Pilot in stores 13, 85, 105 and 145, then two weeks of watching. Battery swaps start.                                   |
| January 25 to June 12   | Two crews, six nights a week in total, skipping Easter and Memorial Day weeks. Pharmacies go first and finish by May 8. |
| July 6 to October 31    | Open weeks if we slip, before the next holiday freeze.                                                                  |

#### What we assumed, and what is still open

- **Pharmacy support, open.** RxCore, the pharmacy vendor, supports our current Windows version "until Microsoft support ends". We need them to confirm in writing that paid updates count. If not, we upgrade the pharmacy system on the old servers in January, at up to \$41,691 in extra licenses from contingency.

- **Three stores stand in for all.** Sizing rests on stores 91, 105 and 145, which Field Services says are typical. If our busiest one-server Community store runs hotter in line with its sales, it would reach 80% of its server in one peak half hour in 2031. The target is 75%.

- **Not priced.** We have no figures for repair cover on the old servers until they go, for disposing of them, or for our own crews' overtime. I have assumed operating budgets cover these, and that vendors do not charge to move their software to the new Windows version.

- **Contingency is thin.** The pharmacy fallback alone could use three quarters of it. If we need more room, the first cut is \$12,950 for separate circuits at seven one-server stores that share one with the break room.

- **One spare per depot.** Two failures in the same area within about a day would leave the second store waiting longer than the standard allows.

The workbook behind this memo has a line for every store, the sizing, and all the assumptions.

## store\_server\_workbook.xlsx

[Open the file](output/store_server_workbook.xlsx) · Excel workbook, 138 KB

**Sheet: Summary**

| Store server replacement: what we buy and what it costs |   |   |   |   |   |
|---|---|---|---|---|---|
| Backs the capital committee memo of October 27, 2026. Five years, all in, before sales tax. Every number on this page is live. |   |   |   |   |   |
| What each group of stores gets | Stores | Servers | Cost | Average per store | Which stores |
| Two mirrored servers, second UPS | 23 | 46 | 751567 | 32676.8 | 3, 4, 5, 6, 7, 13, 32, 33, 36, 41, 52, 54, 55, 60, 63, 76, 91, 95, 110, 114, 126, 135, 141 |
| One server and a local backup unit | 31 | 31 | 464064 | 14969.8 | 11, 20, 23, 24, 25, 28, 39, 42, 45, 58, 59, 61, 67, 72, 75, 78, 82, 85, 87, 102, 104, 111, 113, 119, 120, 122, 130, 136, 140, 145, 147 |
| One server | 35 | 35 | 446474 | 12756.4 | 8, 9, 14, 16, 19, 21, 27, 29, 31, 35, 37, 40, 46, 51, 57, 64, 68, 69, 77, 84, 92, 98, 100, 103, 105, 107, 108, 121, 125, 128, 129, 131, 133, 138, 143 |
| No new server; closing by June 30, 2027 | 3 | 0 | 3540 | 1180 | 10, 83, 142 |
| Depot spares: 3 servers, 3 UPS units, 3 USB boxes |   | 3 | 29580 |   | Spokane, Pasco, Missoula |
| Total | 92 | 115 | 1,695,224.40 |   |   |
| Budget line | Quantity |   | Cost | Share | Paid to |
| E-8 servers, 5-year parts and labor | 72 |   | 406080 | 0.2395 | Stillwater |
| E-16 servers, including 3 depot spares | 43 |   | 373670 | 0.2204 | Stillwater |
| Mirroring software for two-server stores, per server | 46 |   | 75900 | 0.0448 | Stillwater |
| Install and migration, stores | 89 |   | 101800 | 0.0601 | Stillwater |
| Local backup units | 31 |   | 42780 | 0.0252 | Stillwater |
| USB boxes for fuel license keys, including 3 spares | 62 |   | 19220 | 0.0113 | Stillwater |
| UPS units: second unit at two-server stores, 3 spares | 26 |   | 22360 | 0.0132 | Stillwater |
| Battery packs, five years | 201 |   | 46230 | 0.0273 | Stillwater |
| Windows Server 2025 licenses | 274 |   | 292906 | 0.1728 | Microsoft reseller |
| Windows Server 2025 device CALs (right-to-connect licenses) | 4562 |   | 174268 | 0.1028 | Microsoft reseller |
| Security updates for the old servers, year 1 | 92 |   | 108560 | 0.064 | Microsoft reseller |
| New 20-amp circuits | 17 |   | 31450 | 0.0186 | Electrical contractor |
| Planned spend |   |   | 1,695,224.40 |   |   |
| Contingency, held back |   |   | 54775.6 | 0.0323 | As a share of planned spend |
| Ceiling |   |   | 1750000 |   |   |
| Paid to |   |   | Cost |   |   |
| Stillwater |   |   | 1088040 |   |   |
| Microsoft reseller |   |   | 575734 |   |   |
| Electrical contractor |   |   | 31450 |   |   |
| Spent after fiscal 2027: later battery packs |   |   | 34270 |   | Packs that reach 3 years after Sep 2027, and every later round. Included above. |
| Checks |   |   | Result |   |   |
| Budget lines add up to the store-by-store total |   |   | OK |   |   |
| Groups add up to the store-by-store total |   |   | OK |   |   |
| Within the ceiling |   |   | OK |   |   |
| All 92 stores accounted for |   |   | OK |   |   |
| Every open store meets the recovery standard |   |   | OK |   |   |
| No crew over three nights a week |   |   | OK |   |   |
| At least 80 Stillwater servers, for the quoted price |   |   | OK |   |   |

**Sheet: Stores**

| What each store gets and what it costs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per store. Every figure is a live formula off the Recovery, Sizing and Inputs tabs. Filter freely, but please do not sort: the tabs share row positions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Quantities |   |   |   |   |   |   |   |
| Store | City | State | Format | Pharmacy | Fuel | What it gets | Plan | Server model | New servers | Second UPS | New circuits | Local backup units | USB boxes | Windows licenses | Device CALs |
| 3 | Butte | MT | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 92 |
| 4 | Lewiston | ID | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 85 |
| 5 | East Wenatchee | WA | Community | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 1 | 0 | 2 | 6 | 46 |
| 6 | Lewistown | MT | Neighborhood | Y | N | Two mirrored servers (E-8) + second UPS | 3 | E-8 | 2 | 1 | 0 | 0 | 0 | 4 | 26 |
| 7 | Baker City | OR | Neighborhood | Y | N | Two mirrored servers (E-8) + second UPS | 3 | E-8 | 2 | 1 | 1 | 0 | 0 | 4 | 31 |
| 8 | Hermiston | OR | Community | Y | Y | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 1 | 3 | 62 |
| 9 | Helena | MT | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 1 | 0 | 0 | 2 | 25 |
| 10 | Yakima | WA | Community | Y | N | No new server; stays on old server until it closes | 0 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | Prosser | WA | Neighborhood | Y | N | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 0 | 2 | 30 |
| 13 | Sandpoint | ID | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 78 |
| 14 | Toppenish | WA | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 34 |
| 16 | Post Falls | ID | Community | Y | Y | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 1 | 3 | 51 |
| 19 | Liberty Lake | WA | Community | Y | Y | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 1 | 3 | 61 |
| 20 | Clarkston | WA | Neighborhood | N | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 2 | 37 |
| 21 | Superior | MT | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 35 |
| 23 | Spokane | WA | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 59 |
| 24 | Kennewick | WA | Marketplace | Y | Y | One server (E-16) + local backup unit | 2 | E-16 | 1 | 0 | 0 | 1 | 1 | 3 | 89 |
| 25 | Missoula | MT | Marketplace | Y | Y | One server (E-16) + local backup unit | 2 | E-16 | 1 | 0 | 0 | 1 | 1 | 3 | 94 |
| 27 | Kennewick | WA | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 28 |
| 28 | La Grande | OR | Community | N | N | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 0 | 2 | 51 |
| 29 | Spokane | WA | Community | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 61 |
| 31 | Chewelah | WA | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 37 |
| 32 | Wenatchee | WA | Community | Y | N | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 1 | 0 | 0 | 4 | 59 |
| 33 | Havre | MT | Community | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 54 |
| 35 | Lewiston | ID | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 30 |
| 36 | Yakima | WA | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 86 |
| 37 | Spokane | WA | Community | Y | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 46 |
| 39 | Pasco | WA | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 53 |
| 40 | Missoula | MT | Community | Y | Y | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 1 | 3 | 57 |
| 41 | Kalispell | MT | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 1 | 0 | 2 | 6 | 89 |
| 42 | Hamilton | MT | Community | Y | N | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 0 | 2 | 49 |
| 45 | Ellensburg | WA | Community | N | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 2 | 46 |
| 46 | Livingston | MT | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 28 |
| 51 | Republic | WA | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 31 |
| 52 | Great Falls | MT | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 89 |
| 54 | Dillon | MT | Neighborhood | N | Y | Two mirrored servers (E-8) + second UPS | 3 | E-8 | 2 | 1 | 1 | 0 | 2 | 4 | 29 |
| 55 | Kalispell | MT | Community | Y | N | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 0 | 4 | 56 |
| 57 | Coeur d'Alene | ID | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 32 |
| 58 | Anaconda | MT | Neighborhood | N | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 2 | 37 |
| 59 | Coeur d'Alene | ID | Community | Y | N | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 0 | 2 | 60 |
| 60 | Grangeville | ID | Neighborhood | Y | Y | Two mirrored servers (E-8) + second UPS | 3 | E-8 | 2 | 1 | 1 | 0 | 2 | 6 | 29 |
| 61 | Ritzville | WA | Neighborhood | N | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 2 | 37 |
| 63 | Moses Lake | WA | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 74 |
| 64 | Missoula | MT | Community | Y | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 62 |
| 67 | Pendleton | OR | Community | Y | N | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 1 | 1 | 0 | 2 | 54 |
| 68 | Selah | WA | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 1 | 0 | 0 | 2 | 35 |
| 69 | Spokane Valley | WA | Community | Y | Y | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 1 | 3 | 53 |
| 72 | Polson | MT | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 54 |
| 75 | Spokane Valley | WA | Marketplace | Y | Y | One server (E-16) + local backup unit | 2 | E-16 | 1 | 0 | 0 | 1 | 1 | 3 | 95 |
| 76 | Helena | MT | Marketplace | Y | Y | Two mirrored servers (E-16) + second UPS | 3 | E-16 | 2 | 1 | 0 | 0 | 2 | 6 | 96 |
| 77 | Cheney | WA | Community | Y | N | One server (E-8) | 1 | E-8 | 1 | 0 | 1 | 0 | 0 | 2 | 55 |
| 78 | Colville | WA | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 60 |
| 82 | Moscow | ID | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 55 |
| 83 | Spokane | WA | Neighborhood | N | N | No new server; stays on old server until it closes | 0 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 84 | Deer Lodge | MT | Neighborhood | N | N | One server (E-8) | 1 | E-8 | 1 | 0 | 0 | 0 | 0 | 2 | 33 |
| 85 | Hayden | ID | Community | Y | Y | One server (E-8) + local backup unit | 2 | E-8 | 1 | 0 | 0 | 1 | 1 | 3 | 62 |

… (41 more rows and more columns in the original file)

**Sheet: Recovery**

| Recovery: how fast each store is back, and so what it needs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tests each store against Recovery Standard v2.1. The plan takes the cheapest option that passes: one server, then one server with a local backup unit, then two servers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To try a different answer for a store, type 1, 2 or 3 in the yellow column. Costs on every other tab follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Store | City | Format | Pharmacy or fuel | Depot | Drive (hrs) | Standard (hrs) | Restore over circuit (hrs) | Restore from local unit (hrs) | Back in service, spare + circuit (hrs) | Back in service, spare + local unit (hrs) | Rule picks (0 closing, 1, 2, 3) | Override | Plan used | Planned recovery (hrs) | Room to spare (hrs) |
| 3 | Butte | Marketplace | Y | Missoula | 2 | 6 | 4.9667 | 2.4833 | 9.4667 | 6.9833 | 3 |   | 3 | 0.0833 | 5.9167 |
| 4 | Lewiston | Marketplace | Y | Spokane | 2.2 | 6 | 4.9222 | 2.4611 | 9.6222 | 7.1611 | 3 |   | 3 | 0.0833 | 5.9167 |
| 5 | East Wenatchee | Community | Y | Pasco | 2.9 | 6 | 5.5139 | 1.1028 | 10.9139 | 6.5028 | 3 |   | 3 | 0.0833 | 5.9167 |
| 6 | Lewistown | Neighborhood | Y | Missoula | 4.6 | 6 | 7.2222 | 0.7222 | 14.3222 | 7.8222 | 3 |   | 3 | 0.0833 | 5.9167 |
| 7 | Baker City | Neighborhood | Y | Pasco | 3.1 | 6 | 7.5278 | 0.7528 | 13.1278 | 6.3528 | 3 |   | 3 | 0.0833 | 5.9167 |
| 8 | Hermiston | Community | Y | Pasco | 0.7 | 6 | 1.2806 | 1.2806 | 4.4806 | 4.4806 | 1 |   | 1 | 4.4806 | 1.5194 |
| 9 | Helena | Neighborhood | N | Missoula | 2.1 | 12 | 3.6389 | 0.7278 | 8.2389 | 5.3278 | 1 |   | 1 | 8.2389 | 3.7611 |
| 10 | Yakima | Community | Y | Pasco | 1.6 | 6 | 13.7222 | 1.3722 | 17.8222 | 5.4722 | 0 |   | 0 | n/a | n/a |
| 11 | Prosser | Neighborhood | Y | Pasco | 0.7 | 6 | 6.8333 | 0.6833 | 10.0333 | 3.8833 | 2 |   | 2 | 3.8833 | 2.1167 |
| 13 | Sandpoint | Marketplace | Y | Spokane | 1.6 | 6 | 4.8778 | 2.4389 | 8.9778 | 6.5389 | 3 |   | 3 | 0.0833 | 5.9167 |
| 14 | Toppenish | Neighborhood | N | Pasco | 1.2 | 12 | 6.5 | 0.65 | 10.2 | 4.35 | 1 |   | 1 | 10.2 | 1.8 |
| 16 | Post Falls | Community | Y | Spokane | 0.5 | 6 | 1.1222 | 1.1222 | 4.1222 | 4.1222 | 1 |   | 1 | 4.1222 | 1.8778 |
| 19 | Liberty Lake | Community | Y | Spokane | 0.5 | 6 | 1.3611 | 1.3611 | 4.3611 | 4.3611 | 1 |   | 1 | 4.3611 | 1.6389 |
| 20 | Clarkston | Neighborhood | Y | Spokane | 2.2 | 6 | 7.4167 | 0.7417 | 12.1167 | 5.4417 | 2 |   | 2 | 5.4417 | 0.5583 |
| 21 | Superior | Neighborhood | N | Missoula | 1.1 | 12 | 6.75 | 0.675 | 10.35 | 4.275 | 1 |   | 1 | 10.35 | 1.65 |
| 23 | Spokane | Community | Y | Spokane | 0.5 | 6 | 6.2361 | 1.2472 | 9.2361 | 4.2472 | 2 |   | 2 | 4.2472 | 1.7528 |
| 24 | Kennewick | Marketplace | Y | Pasco | 0.3 | 6 | 5.05 | 2.525 | 7.85 | 5.325 | 2 |   | 2 | 5.325 | 0.675 |
| 25 | Missoula | Marketplace | Y | Missoula | 0.3 | 6 | 5.1056 | 2.5528 | 7.9056 | 5.3528 | 2 |   | 2 | 5.3528 | 0.6472 |
| 27 | Kennewick | Neighborhood | N | Pasco | 0.3 | 12 | 3.8472 | 0.7694 | 6.6472 | 3.5694 | 1 |   | 1 | 6.6472 | 5.3528 |
| 28 | La Grande | Community | N | Pasco | 2.3 | 12 | 12.0278 | 1.2028 | 16.8278 | 6.0028 | 2 |   | 2 | 6.0028 | 5.9972 |
| 29 | Spokane | Community | N | Spokane | 0.5 | 12 | 2.4889 | 1.2444 | 5.4889 | 4.2444 | 1 |   | 1 | 5.4889 | 6.5111 |
| 31 | Chewelah | Neighborhood | N | Spokane | 1.1 | 12 | 6.25 | 0.625 | 9.85 | 4.225 | 1 |   | 1 | 9.85 | 2.15 |
| 32 | Wenatchee | Community | Y | Pasco | 2.9 | 6 | 5.4583 | 1.0917 | 10.8583 | 6.4917 | 3 |   | 3 | 0.0833 | 5.9167 |
| 33 | Havre | Community | Y | Missoula | 4.9 | 6 | 2.7667 | 1.3833 | 10.1667 | 8.7833 | 3 |   | 3 | 0.0833 | 5.9167 |
| 35 | Lewiston | Neighborhood | N | Spokane | 2.2 | 12 | 3.6806 | 0.7361 | 8.3806 | 5.4361 | 1 |   | 1 | 8.3806 | 3.6194 |
| 36 | Yakima | Marketplace | Y | Pasco | 1.6 | 6 | 4.5944 | 2.2972 | 8.6944 | 6.3972 | 3 |   | 3 | 0.0833 | 5.9167 |
| 37 | Spokane | Community | Y | Spokane | 0.4 | 6 | 2.3944 | 1.1972 | 5.2944 | 4.0972 | 1 |   | 1 | 5.2944 | 0.7056 |
| 39 | Pasco | Community | Y | Pasco | 0.3 | 6 | 6.5278 | 1.3056 | 9.3278 | 4.1056 | 2 |   | 2 | 4.1056 | 1.8944 |
| 40 | Missoula | Community | Y | Missoula | 0.3 | 6 | 2.2722 | 1.1361 | 5.0722 | 3.9361 | 1 |   | 1 | 5.0722 | 0.9278 |
| 41 | Kalispell | Marketplace | Y | Missoula | 2.9 | 6 | 2.3083 | 2.3083 | 7.7083 | 7.7083 | 3 |   | 3 | 0.0833 | 5.9167 |
| 42 | Hamilton | Community | Y | Missoula | 1 | 6 | 6.8194 | 1.3639 | 10.3194 | 4.8639 | 2 |   | 2 | 4.8639 | 1.1361 |
| 45 | Ellensburg | Community | Y | Pasco | 1.9 | 6 | 6.4167 | 1.2833 | 10.8167 | 5.6833 | 2 |   | 2 | 5.6833 | 0.3167 |
| 46 | Livingston | Neighborhood | N | Missoula | 3.9 | 12 | 2.9861 | 0.5972 | 9.3861 | 6.9972 | 1 |   | 1 | 9.3861 | 2.6139 |
| 51 | Republic | Neighborhood | N | Spokane | 2.6 | 12 | 3.9583 | 0.7917 | 9.0583 | 5.8917 | 1 |   | 1 | 9.0583 | 2.9417 |
| 52 | Great Falls | Marketplace | Y | Missoula | 3.1 | 6 | 2.5806 | 2.5806 | 8.1806 | 8.1806 | 3 |   | 3 | 0.0833 | 5.9167 |
| 54 | Dillon | Neighborhood | Y | Missoula | 3.3 | 6 | 5.9722 | 0.5972 | 11.7722 | 6.3972 | 3 |   | 3 | 0.0833 | 5.9167 |
| 55 | Kalispell | Community | Y | Missoula | 2.9 | 6 | 2.2333 | 1.1167 | 7.6333 | 6.5167 | 3 |   | 3 | 0.0833 | 5.9167 |
| 57 | Coeur d'Alene | Neighborhood | N | Spokane | 0.6 | 12 | 4 | 0.8 | 7.1 | 3.9 | 1 |   | 1 | 7.1 | 4.9 |
| 58 | Anaconda | Neighborhood | Y | Missoula | 1.9 | 6 | 7.0556 | 0.7056 | 11.4556 | 5.1056 | 2 |   | 2 | 5.1056 | 0.8944 |
| 59 | Coeur d'Alene | Community | Y | Spokane | 0.5 | 6 | 6.8611 | 1.3722 | 9.8611 | 4.3722 | 2 |   | 2 | 4.3722 | 1.6278 |
| 60 | Grangeville | Neighborhood | Y | Spokane | 3.7 | 6 | 6.5833 | 0.6583 | 12.7833 | 6.8583 | 3 |   | 3 | 0.0833 | 5.9167 |
| 61 | Ritzville | Neighborhood | Y | Spokane | 1.1 | 6 | 3.0694 | 0.6139 | 6.6694 | 4.2139 | 2 |   | 2 | 4.2139 | 1.7861 |
| 63 | Moses Lake | Marketplace | Y | Pasco | 1.6 | 6 | 5.3222 | 2.6611 | 9.4222 | 6.7611 | 3 |   | 3 | 0.0833 | 5.9167 |
| 64 | Missoula | Community | Y | Missoula | 0.3 | 6 | 1.3722 | 1.3722 | 4.1722 | 4.1722 | 1 |   | 1 | 4.1722 | 1.8278 |
| 67 | Pendleton | Community | Y | Pasco | 1.2 | 6 | 6.1111 | 1.2222 | 9.8111 | 4.9222 | 2 |   | 2 | 4.9222 | 1.0778 |
| 68 | Selah | Neighborhood | N | Pasco | 1.6 | 12 | 3.7639 | 0.7528 | 7.8639 | 4.8528 | 1 |   | 1 | 7.8639 | 4.1361 |
| 69 | Spokane Valley | Community | Y | Spokane | 0.6 | 6 | 2.1611 | 1.0806 | 5.2611 | 4.1806 | 1 |   | 1 | 5.2611 | 0.7389 |
| 72 | Polson | Community | Y | Missoula | 1.4 | 6 | 5.9861 | 1.1972 | 9.8861 | 5.0972 | 2 |   | 2 | 5.0972 | 0.9028 |
| 75 | Spokane Valley | Marketplace | Y | Spokane | 0.4 | 6 | 5.2556 | 2.6278 | 8.1556 | 5.5278 | 2 |   | 2 | 5.5278 | 0.4722 |
| 76 | Helena | Marketplace | Y | Missoula | 2.1 | 6 | 5.1 | 2.55 | 9.7 | 7.15 | 3 |   | 3 | 0.0833 | 5.9167 |
| 77 | Cheney | Community | Y | Spokane | 0.5 | 6 | 1.325 | 1.325 | 4.325 | 4.325 | 1 |   | 1 | 4.325 | 1.675 |
| 78 | Colville | Community | Y | Spokane | 1.6 | 6 | 5.6528 | 1.1306 | 9.7528 | 5.2306 | 2 |   | 2 | 5.2306 | 0.7694 |
| 82 | Moscow | Community | Y | Spokane | 1.7 | 6 | 10.9167 | 1.0917 | 15.1167 | 5.2917 | 2 |   | 2 | 5.2917 | 0.7083 |
| 83 | Spokane | Neighborhood | N | Spokane | 0.3 | 12 | 3.4861 | 0.6972 | 6.2861 | 3.4972 | 0 |   | 0 | n/a | n/a |
| 84 | Deer Lodge | Neighborhood | N | Missoula | 1.5 | 12 | 6.5556 | 0.6556 | 10.5556 | 4.6556 | 1 |   | 1 | 10.5556 | 1.4444 |
| 85 | Hayden | Community | Y | Spokane | 0.8 | 6 | 6.7917 | 1.3583 | 10.0917 | 4.6583 | 2 |   | 2 | 4.6583 | 1.3417 |

… (36 more rows and more columns in the original file)

**Sheet: Sizing**

| Sizing: which server each format needs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Three sample stores stand in for their formats, per G. Valdez. Tested at the Thanksgiving-week peak with growth to 2031, not at the September level we measured. |   |   |   |   |   |   |   |   |   |
| 1. What a store needs at its busiest half hour | Neighborhood | Community | Marketplace |   |   |   |   |   |   |
| Store measured | 91 | 105 | 145 |   |   |   |   |   |   |
| September peak, all systems (GHz) | 4.574 | 11.809 | 16.321 |   |   |   |   |   |   |
| of which registers, POS01 (GHz) | 3.3 | 8.5 | 11.7 |   |   |   |   |   |   |
| Holiday multiple on registers | 1.34 | 1.4286 | 1.4687 |   |   |   |   |   |   |
| Holiday peak today, all systems (GHz) | 5.696 | 15.4519 | 21.8046 |   |   |   |   |   |   |
| Holiday peak in 2031 with growth (GHz) | 6.2539 | 16.9838 | 23.9725 |   |   |   |   |   |   |
| Most memory given to VMs at any store of this format (GB) | 42 | 58 | 84 |   |   |   |   |   |   |
| Most disk provisioned at any store of this format (TB) | 0.41 | 0.68 | 1.31 |   |   |   |   |   |   |
| 2. What each model can carry | Cores | GHz per core | Memory (GB) | Usable disk (TB) | Price | Plan limit alone (GHz) | Memory alone (GB) | Plan limit in a mirrored pair, one down (GHz) | Memory in a pair (GB) |
| E-8 | 8 | 3 | 96 | 1.92 | 5640 | 18 | 90 | 13.5 | 82 |
| E-16 | 16 | 2.7 | 128 | 3.84 | 8690 | 32.4 | 122 | 28.35 | 114 |
| E-24 | 24 | 2.6 | 256 | 5.76 | 12450 | 46.8 | 250 | 42.9 | 242 |
| 3. Smallest model that fits | Neighborhood | Community | Marketplace |   |   |   |   |   |   |
| Store with one server | E-8 | E-8 | E-16 |   |   |   |   |   |   |
| Store with two servers (either must run everything) | E-8 | E-16 | E-16 |   |   |   |   |   |   |
| Share of one server used at the 2031 peak | 0.2606 | 0.7077 | 0.5549 |   |   |   |   |   |   |
| Share of the surviving server used at the 2031 peak, pair | 0.3474 | 0.4493 | 0.6342 |   |   |   |   |   |   |
| Same, if the pair were E-8s (why Community pairs need E-16) | 0.3474 | 0.9435 | 1.3318 |   |   |   |   |   |   |
| Share of a single E-8 used at today's holiday peak | 0.2373 | 0.6438 | 0.9085 |   |   |   |   |   |   |
| 4. Stress test: what if a store runs hotter than the sample store, in step with its sales? |   |   |   |   |   |   |   |   |   |
| Multiplies the register load by store sales / sample store sales. This is a check on the "three stores are typical" assumption, not the plan basis. |   |   |   |   |   |   |   |   |   |
|   | Neighborhood | Community | Marketplace |   |   |   |   |   |   |
| Highest-selling one-server store of this format, sales vs. sample store | 1.3522 | 1.1649 | 1.1455 |   |   |   |   |   |   |
| Share of its server used at the 2031 peak | 0.3337 | 0.8016 | 0.6201 |   |   |   |   |   |   |
| Above the 75% planning line but well short of full, for one half hour a year. Watch the first Thanksgiving; we would not spend on it now. |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| The options on one basis |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every column covers the 89 stores that stay open, five years, everything each option needs but its quote leaves out. Before sales tax. |   |   |   |   |   |   |
|   | Recommended | Two Stillwater servers everywhere | Cobalt Ridge pair everywhere | Altamont everywhere | One Stillwater server everywhere, with spares and backup units | One Stillwater server everywhere, nothing else |
| Servers | 753680 | 1339420 | 1361700 | 1303850 | 544660 | 544660 |
| Mirroring software | 75900 | 293700 | 0 | 0 | 0 | 0 |
| Install | 101800 | 151300 | 128160 | 0 | 84550 | 84550 |
| Windows Server licenses | 292906 | 455394 | 1095590 | 683091 | 227697 | 227697 |
| Device CALs | 174268 | 174268 | 174268 | 174268 | 174268 | 174268 |
| Security updates for the old servers, year 1 | 108560 | 108560 | 108560 | 108560 | 108560 | 108560 |
| USB boxes for fuel keys (stores and depots) | 19220 | 27590 | 27590 | 0 | 14260 | 14260 |
| Local backup units | 42780 | 0 | 0 | 0 | 74520 | 0 |
| Second UPS | 19780 | 76540 | 76540 | 0 | 0 | 0 |
| Circuits | 31450 | 83250 | 83250 | 0 | 14800 | 0 |
| Batteries | 46230 | 61410 | 61410 | 40940 | 40940 | 40940 |
| Depot spare servers and UPS units | 28650 | 2580 | 2580 | 0 | 28650 | 0 |
| Total, five years | 1,695,224.40 | 2,774,012.40 | 3,119,648.40 | 2,310,709.40 | 1,312,905.40 | 1,194,935.40 |
| Under (over) the \$1.75 million ceiling | 54775.6 | -1,024,012.40 | -1,369,648.40 | -560709 | 437095 | 555065 |
| Compared with recommended | 0 | 1078788 | 1424424 | 615485 | -382319 | -500289 |
| Open stores that meet the recovery standard | 89 | 89 | 89 | 0, not supported | 66 | 0 |
| Vendor quote for 92 stores |   | 2058960 | 1727760 | 1347800 |   |   |
| Why not |   | Meets the standard, but about \$1 million over the ceiling. Priced here with the smaller E-8 in Neighborhood stores, so cheaper than the E-16 pairs quoted. | The quote pairs Windows Standard with Storage Spaces Direct, which Microsoft includes only in Datacenter edition. Fixing that adds \$10,270 a store. The quote also leaves out CALs, power and the USB boxes. | StoreLink and RxCore do not support its hypervisor (HiveOS, KVM). Every store runs StoreLink, so no store can use it. License line assumes any VM can run on any of the three nodes. | Cheapest design that has spares. 23 stores still miss the standard: the drive plus the restore takes too long. | With no spare at the depot, every store waits for next business day parts, as today. |
| Mix and match: could Cobalt Ridge supply the one-server stores? | Two Windows licenses | Three Windows licenses |   |   |   |   |
| Cobalt Ridge Solo, installed, with the same Windows licenses | 12489 | 13558 |   |   |   |   |
| Stillwater E-8, installed | 8728 | 9797 |   |   |   |   |
| Stillwater E-16, installed | 11778 | 12847 |   |   |   |   |
| No. Stillwater is cheaper for both sizes, and one supplier means one set of spares. |   |   |   |   |   |   |
| Cobalt Ridge, per store: from the quote to what works | Per store |   |   |   |   |   |
| As quoted | 18780 |   |   |   |   |   |
| Take out 2 Standard licenses in the quote (at \$1,020) | -2040 |   |   |   |   |   |
| Add 2 Datacenter licenses at our reseller price | 12310 |   |   |   |   |   |
| Pair that will run, before CALs, power and USB boxes | 29050 |   |   |   |   |   |
| Device CALs or User CALs? | Count | Cost |   |   |   |   |
| Device CALs, open stores | 4562 | 174268 |   |   |   |   |
| User CALs, open stores | 8484 | 420806 |   |   |   |   |

**Sheet: Outages**

| What actually took the stores down, October 2023 to September 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All 189 service desk tickets, re-sorted by what the resolution notes say, not by the category picked when the store called. |   |   |   |   |   |   |   |   |   |
| Actual cause | Code used below | Outages | Hours down | Share of outages | Share of hours | Average hours each | Logged by the desk as "Server" | Jun to Aug 2026: outages | Would a second server have helped? |
| Server hardware failed | Server hardware | 24 | 631.7 | 0.127 | 0.523 | 26.3208 | 22 | 1 | Yes |
| Battery backup (UPS) battery failed | UPS battery | 41 | 148.3 | 0.2169 | 0.1228 | 3.6171 | 34 | 12 | Only with its own UPS |
| Network or carrier | Network | 52 | 192.7 | 0.2751 | 0.1595 | 3.7058 | 12 | 3 | No |
| Software, patches, payment processor | Software | 42 | 115 | 0.2222 | 0.0952 | 2.7381 | 22 | 4 | No |
| Power out at the whole store | Utility | 16 | 74 | 0.0847 | 0.0613 | 4.625 | 0 | 2 | No |
| Other back room: breaker, unplugged, heat, leak | Back room other | 14 | 46.1 | 0.0741 | 0.0382 | 3.2929 | 14 | 5 | Rarely |
| All |   | 189 | 1207.8 |   |   |   | 104 | 27 |   |
| Replay of the 24 server failures |   |   |   |   |   |   |   |   |   |
| Hours down as it happened |   |   | 631.7 |   |   |   |   |   |   |
| Hours down under the recommended plan |   |   | 91.6331 |   |   |   |   |   |   |
| Hours down with two servers in every store |   |   | 1.9992 |   |   |   |   |   |   |
| Oldest battery pack still in service, years at Oct 27, 2026 |   |   | 7.7782 |   |   |   |   |   |   |
| Packs 4 or more years old at Oct 27, 2026 |   |   | 32 |   |   |   |   |   |   |
| Packs 3 or more years old at Oct 27, 2026 |   |   | 37 |   |   |   |   |   |   |
| The battery failures were all packs dated four or more calendar years earlier. The replay shows scale only: it uses planning times and assumes failures land where they did before. |   |   |   |   |   |   |   |   |   |
| Ticket | Fiscal year | Store | City | Opened | Hours down | Desk category | Actual cause | Hours under this plan | Resolution notes |
| INC048474 | FY24 | 54 | Dillon | 2023-10-15 19:06 | 0.9 | Server | Software |   | ShelfMark batch corrupted price table. Reloaded from host file. No hardware issue. KB updated. /mk |
| INC048838 | FY24 | 6 | Lewistown | 2023-10-27 10:17 | 1.1 | Network | Network |   | Firewall firmware bug dropped the VPN tunnel. Rolled back. Confirmed with store lead. |
| INC049145 | FY24 | 55 | Kalispell | 2023-11-04 06:05 | 5.4 | Power | UPS battery |   | UPS would not restart after brief outage. Battery pack 2017. Tech brought new pack, powered up, checked databases. /mk |
| INC049361 | FY24 | 110 | Great Falls | 2023-11-08 06:21 | 5.3 | Network | Network |   | Carrier maintenance not announced. Circuit back on its own. Cards worked on LTE. |
| INC049608 | FY24 | 75 | Spokane Valley | 2023-11-18 17:40 | 4.7 | POS application | Software |   | StoreLink loyalty connector timeout. Vendor hot fix. Vendor case open. /gv |
| INC049827 | FY24 | 10 | Yakima | 2023-11-26 15:41 | 5.7 | Network | Network |   | Access point controller cert expired. Renewed. Cards worked on LTE. |
| INC049947 | FY24 | 35 | Lewiston | 2023-12-11 09:18 | 2.4 | Server | Network |   | Server was up the whole time. Switch stack member failed, registers on dead ports. Moved cables, replaced switch. /mk |
| INC050280 | FY24 | 82 | Moscow | 2023-12-12 13:06 | 6 | Power | Utility |   | Windstorm, Kootenai Electric feeder down. Store closed until power back. |
| INC050501 | FY24 | 33 | Havre | 2023-12-21 19:22 | 2.4 | Server | Network |   | Could not ping from HQ. WAN circuit down, server healthy at store. Carrier ticket closed. |
| INC050834 | FY24 | 92 | Airway Heights | 2023-12-25 09:40 | 2.2 | Server | UPS battery |   | Hard power loss, no hardware errors in iDRAC. UPS battery 2017, held less than 10 sec under load. New batteries. /gv |
| INC051252 | FY24 | 83 | Spokane | 2023-12-25 23:02 | 2.4 | Server | UPS battery |   | Found UPS in fault with replace-battery light, output off. Battery dated 2018, swollen. Replaced. No server fault found. |
| INC051469 | FY24 | 35 | Lewiston | 2023-12-29 21:50 | 44.7 | Server | Server hardware | 8.3806 | Second disk failed in the mirror before the first was swapped. Array lost. New disks, rebuilt host, restore ran overnight over the store circuit. Store lead stayed late to verify lanes. /dl |
| INC051659 | FY24 | 61 | Ritzville | 2023-12-30 10:53 | 4.7 | Server | Network |   | Server was up the whole time. Switch stack member failed, registers on dead ports. Moved cables, replaced switch. NOC ticket linked. |
| INC051734 | FY24 | 40 | Missoula | 2024-01-21 00:28 | 3 | Server | UPS battery |   | Found UPS in fault with replace-battery light, output off. Battery dated 2019, swollen. Replaced. No server fault found. /gv |
| INC051995 | FY24 | 13 | Sandpoint | 2024-01-23 09:55 | 5.6 | Power | Utility |   | Utility outage Kootenai Electric. UPS ran out after about 20 min as designed. Systems up after power returned. |
| INC052237 | FY24 | 122 | Spokane | 2024-01-25 23:14 | 20.3 | Server | Server hardware | 3.7333 | RAID controller fault (PERC), volume offline. Controller and 2 disks replaced under NBD, then full restore from Spokane. /gv |
| INC052560 | FY24 | 40 | Missoula | 2024-01-27 13:15 | 2.3 | Network | Network |   | Access point controller cert expired. Renewed. NOC ticket linked. |
| INC052814 | FY24 | 10 | Yakima | 2024-02-01 17:19 | 3.4 | Server | UPS battery |   | Hard power loss, no hardware errors in iDRAC. UPS battery 2019, held less than 10 sec under load. New batteries. Store said lights never went fully out. /dl |
| INC053005 | FY24 | 85 | Hayden | 2024-02-06 13:49 | 4.1 | Network | Network |   | Carrier maintenance not announced. Circuit back on its own. Cards worked on LTE. /mk |
| INC053177 | FY24 | 82 | Moscow | 2024-02-09 13:29 | 3.9 | Server | UPS battery |   | Found UPS in fault with replace-battery light, output off. Battery dated 2018, swollen. Replaced. No server fault found. Store said lights never went fully out. /rt |
| INC053279 | FY24 | 55 | Kalispell | 2024-02-21 07:30 | 3.4 | Server | Network |   | Could not ping from HQ. WAN circuit down, server healthy at store. Carrier ticket closed. /mk |
| INC053432 | FY24 | 125 | Spokane | 2024-03-04 18:33 | 3.9 | POS application | Software |   | StoreLink loyalty connector timeout. Vendor hot fix. Watching for repeat. /gv |
| INC053513 | FY24 | 27 | Kennewick | 2024-03-19 05:23 | 2.3 | Power | UPS battery |   | UPS dropped the load on a 4 second sag. Batteries tested bad, pack dated 2019. New pack fitted, server came up clean. |
| INC053741 | FY24 | 100 | Spokane | 2024-03-20 06:21 | 4.6 | Network | Network |   | Carrier maintenance not announced. Circuit back on its own. /rt |
| INC053919 | FY24 | 10 | Yakima | 2024-03-30 06:28 | 6.5 | Power | Utility |   | Area outage, Avista restored power. Server shut down clean, brought back up by phone with store lead. /gv |
| INC054058 | FY24 | 85 | Hayden | 2024-04-15 11:49 | 2.6 | Power | Utility |   | Windstorm, Kootenai Electric feeder down. Store closed until power back. /mk |
| INC054145 | FY24 | 16 | Post Falls | 2024-05-01 02:58 | 23.8 | POS application | Server hardware | 4.1222 | RAID controller fault (PERC), volume offline. Controller and 2 disks replaced under NBD, then full restore from Spokane. Parts ticket with Dell closed. /gv |
| INC054323 | FY24 | 23 | Spokane | 2024-05-08 17:18 | 2.8 | Power | Utility |   | Utility outage Avista. UPS ran out after about 20 min as designed. Systems up after power returned. /dl |
| INC054387 | FY24 | 60 | Grangeville | 2024-05-13 22:12 | 26.7 | Server | Server hardware | 0.0833 | RAID controller fault (PERC), volume offline. Controller and 2 disks replaced under NBD, then full restore from Spokane. Store lead stayed late to verify lanes. /mk |
| INC054759 | FY24 | 52 | Great Falls | 2024-05-19 15:00 | 2.4 | POS application | Software |   | StoreLink 11.3 to 11.4 upgrade left old config on lanes. Re-pushed. Watching for repeat. /mk |
| INC055038 | FY24 | 105 | Spokane | 2024-05-25 11:04 | 1.5 | Server | Software |   | StoreLink service account password expired. Reset. /rt |
| INC055367 | FY24 | 52 | Great Falls | 2024-05-31 08:37 | 28.6 | Server | Server hardware | 0.0833 | Uncorrectable memory errors, DIMM A3. Waited on part. Replaced DIMM, memtest clean, VMs restarted. |
| INC055560 | FY24 | 138 | Spokane | 2024-06-18 07:44 | 24.9 | Server | Server hardware | 5.5306 | Motherboard failed, no POST. Dell tech on site with board next business day. Restored VMs from Spokane image. Store took orders by hand for pharmacy. /dl |
| INC055631 | FY24 | 32 | Wenatchee | 2024-07-08 03:15 | 5.9 | Server | UPS battery |   | UPS would not restart after brief outage. Battery pack 2018. Tech brought new pack, powered up, checked databases. /rt |
| INC055832 | FY24 | 135 | Bozeman | 2024-07-16 11:19 | 3.7 | Server | Software |   | Monthly Windows patch hung on reboot of POS01. Rolled back patch. KB updated. /dl |
| INC056028 | FY24 | 37 | Spokane | 2024-07-19 17:36 | 1.7 | Server | UPS battery |   | Server itself fine. UPS failed self test and shut off. Pack from 2020. Bypassed, then battery replaced. Verified lanes and pumps before leaving. /dl |
| INC056118 | FY24 | 147 | Deer Park | 2024-07-30 06:46 | 2.8 | Server | UPS battery |   | Server itself fine. UPS failed self test and shut off. Pack from 2019. Bypassed, then battery replaced. |
| INC056452 | FY24 | 23 | Spokane | 2024-07-30 13:07 | 2.6 | Server | UPS battery |   | UPS dropped the load on a 4 second sag. Batteries tested bad, pack dated 2018. New pack fitted, server came up clean. Store said lights never went fully out. |
| INC056771 | FY24 | 40 | Missoula | 2024-07-31 04:13 | 1.5 | Server | Network |   | VLAN change pushed to wrong template, server ports isolated. Change backed out. Cards worked on LTE. /dl |
| INC056896 | FY24 | 63 | Moses Lake | 2024-08-18 09:12 | 3.8 | Server | UPS battery |   | Found UPS in fault with replace-battery light, output off. Battery dated 2018, swollen. Replaced. No server fault found. Second time this year for this rack. |
| INC057234 | FY24 | 46 | Livingston | 2024-08-21 03:30 | 6.4 | Server | UPS battery |   | Each reboot lines up with the UPS transferring to battery and dropping. Pack original to 2019. Replaced pack, stable since. Old pack recycled. |

… (148 more rows in the original file)

**Sheet: Schedule**

| When each store is done |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two crews, up to three nights a week each; one night for one server, two for two servers. Freeze weeks from the Recovery Standard are left empty. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Milestone |   |   |   |   | Date |   |   |   |   |   |   |   |   |   |   |
| Capital committee |   |   |   |   | Oct 27, 2026 |   |   |   |   |   |   |   |   |   |   |
| Order servers from Stillwater (quote expires Nov 30) |   |   |   |   | By Nov 2, 2026 |   |   |   |   |   |   |   |   |   |   |
| Buy Microsoft licenses, CALs and security updates (prices expire Dec 31) |   |   |   |   | By Dec 18, 2026 |   |   |   |   |   |   |   |   |   |   |
| First 60 servers arrive, 8 weeks from order |   |   |   |   | Dec 28, 2026 |   |   |   |   |   |   |   |   |   |   |
| Holiday freeze ends |   |   |   |   | Jan 3, 2027 |   |   |   |   |   |   |   |   |   |   |
| Pilot: stores 13, 85, 105 and 145. Two stores for each server model |   |   |   |   | Week of Jan 4, 2027 |   |   |   |   |   |   |   |   |   |   |
| Old battery packs (4 years and up) swapped, stores not already done |   |   |   |   | From Jan 4, 2027, or in November if Operations allows it during the freeze |   |   |   |   |   |   |   |   |   |   |
| Remaining servers arrive, 10 weeks from order |   |   |   |   | Jan 11, 2027 |   |   |   |   |   |   |   |   |   |   |
| Microsoft ends regular support for Windows Server 2016 |   |   |   |   | Jan 12, 2027 |   |   |   |   |   |   |   |   |   |   |
| Two-week pilot watch, then go or no-go |   |   |   |   | Jan 11 to 24, 2027 |   |   |   |   |   |   |   |   |   |   |
| Rollout, pharmacy stores first |   |   |   |   | Jan 25 to Jun 12, 2027 |   |   |   |   |   |   |   |   |   |   |
| Stores 142, 83 and 10 close |   |   |   |   | Mar 31, May 31, Jun 30, 2027 |   |   |   |   |   |   |   |   |   |   |
| Spare weeks before the next holiday freeze |   |   |   |   | Jul 6 to Oct 31, 2027 |   |   |   |   |   |   |   |   |   |   |
| If the order slips past Nov 30 both the quote and the January pilot slip with it. If any store is still on the old system in January 2028 it needs year 2 updates at \$2,360. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week of | Nights, crew 1 | Nights, crew 2 | Nights, total | Limit (6) |   | Order | Store | City | Depot | Pharmacy | Nights | Crew | Week of | Phase | New circuit first? |
| 2027-01-04 | 3 | 2 | 5 | OK |   | 1 | 85 | Hayden | Spokane | Y | 1 | 1 | 2027-01-04 | Pilot |   |
| 2027-01-25 | 3 | 3 | 6 | OK |   | 2 | 105 | Spokane | Spokane | Y | 1 | 1 | 2027-01-04 | Pilot |   |
| 2027-02-01 | 3 | 3 | 6 | OK |   | 3 | 145 | Spokane | Spokane | Y | 1 | 1 | 2027-01-04 | Pilot |   |
| 2027-02-08 | 3 | 3 | 6 | OK |   | 4 | 13 | Sandpoint | Spokane | Y | 2 | 2 | 2027-01-04 | Pilot |   |
| 2027-02-15 | 3 | 3 | 6 | OK |   | 5 | 33 | Havre | Missoula | Y | 2 | 1 | 2027-01-25 | Rollout |   |
| 2027-02-22 | 3 | 3 | 6 | OK |   | 6 | 72 | Polson | Missoula | Y | 1 | 1 | 2027-01-25 | Rollout |   |
| 2027-03-01 | 3 | 3 | 6 | OK |   | 7 | 4 | Lewiston | Spokane | Y | 2 | 2 | 2027-01-25 | Rollout |   |
| 2027-03-08 | 3 | 3 | 6 | OK |   | 8 | 82 | Moscow | Spokane | Y | 1 | 2 | 2027-01-25 | Rollout |   |
| 2027-03-15 | 3 | 3 | 6 | OK |   | 9 | 6 | Lewistown | Missoula | Y | 2 | 1 | 2027-02-01 | Rollout |   |
| 2027-03-29 | 3 | 3 | 6 | OK |   | 10 | 42 | Hamilton | Missoula | Y | 1 | 1 | 2027-02-01 | Rollout |   |
| 2027-04-05 | 3 | 3 | 6 | OK |   | 11 | 78 | Colville | Spokane | Y | 1 | 2 | 2027-02-01 | Rollout |   |
| 2027-04-12 | 3 | 3 | 6 | OK |   | 12 | 111 | Newport | Spokane | Y | 1 | 2 | 2027-02-01 | Rollout |   |
| 2027-04-19 | 3 | 3 | 6 | OK |   | 13 | 69 | Spokane Valley | Spokane | Y | 1 | 2 | 2027-02-01 | Rollout |   |
| 2027-04-26 | 3 | 3 | 6 | OK |   | 14 | 141 | Billings | Missoula | Y | 2 | 1 | 2027-02-08 | Rollout | Yes |
| 2027-05-03 | 3 | 3 | 6 | OK |   | 15 | 25 | Missoula | Missoula | Y | 1 | 1 | 2027-02-08 | Rollout |   |
| 2027-05-10 | 3 | 3 | 6 | OK |   | 16 | 7 | Baker City | Pasco | Y | 2 | 2 | 2027-02-08 | Rollout | Yes |
| 2027-05-17 | 3 | 3 | 6 | OK |   | 17 | 67 | Pendleton | Pasco | Y | 1 | 2 | 2027-02-08 | Rollout | Yes |
| 2027-05-31 | 3 | 3 | 6 | OK |   | 18 | 91 | Libby | Missoula | Y | 2 | 1 | 2027-02-15 | Rollout | Yes |
| 2027-06-07 | 3 | 2 | 5 | OK |   | 19 | 40 | Missoula | Missoula | Y | 1 | 1 | 2027-02-15 | Rollout |   |
| Total nights | 57 | 55 | 112 |   |   | 20 | 60 | Grangeville | Spokane | Y | 2 | 2 | 2027-02-15 | Rollout | Yes |
|   |   |   |   |   |   | 21 | 130 | Pullman | Spokane | Y | 1 | 2 | 2027-02-15 | Rollout | Yes |
|   |   |   |   |   |   | 22 | 5 | East Wenatchee | Pasco | Y | 2 | 1 | 2027-02-22 | Rollout | Yes |
|   |   |   |   |   |   | 23 | 120 | Walla Walla | Pasco | Y | 1 | 1 | 2027-02-22 | Rollout |   |
|   |   |   |   |   |   | 24 | 135 | Bozeman | Missoula | Y | 2 | 2 | 2027-02-22 | Rollout |   |
|   |   |   |   |   |   | 25 | 64 | Missoula | Missoula | Y | 1 | 2 | 2027-02-22 | Rollout |   |
|   |   |   |   |   |   | 26 | 114 | Orofino | Spokane | Y | 2 | 1 | 2027-03-01 | Rollout | Yes |
|   |   |   |   |   |   | 27 | 147 | Deer Park | Spokane | Y | 1 | 1 | 2027-03-01 | Rollout |   |
|   |   |   |   |   |   | 28 | 32 | Wenatchee | Pasco | Y | 2 | 2 | 2027-03-01 | Rollout | Yes |
|   |   |   |   |   |   | 29 | 113 | Sunnyside | Pasco | Y | 1 | 2 | 2027-03-01 | Rollout |   |
|   |   |   |   |   |   | 30 | 95 | Whitefish | Missoula | Y | 2 | 1 | 2027-03-08 | Rollout |   |
|   |   |   |   |   |   | 31 | 9 | Helena | Missoula | N | 1 | 1 | 2027-03-08 | Rollout | Yes |
|   |   |   |   |   |   | 32 | 126 | Omak | Spokane | Y | 2 | 2 | 2027-03-08 | Rollout | Yes |
|   |   |   |   |   |   | 33 | 16 | Post Falls | Spokane | Y | 1 | 2 | 2027-03-08 | Rollout |   |
|   |   |   |   |   |   | 34 | 52 | Great Falls | Missoula | Y | 2 | 1 | 2027-03-15 | Rollout |   |
|   |   |   |   |   |   | 35 | 21 | Superior | Missoula | N | 1 | 1 | 2027-03-15 | Rollout |   |
|   |   |   |   |   |   | 36 | 36 | Yakima | Pasco | Y | 2 | 2 | 2027-03-15 | Rollout |   |
|   |   |   |   |   |   | 37 | 8 | Hermiston | Pasco | Y | 1 | 2 | 2027-03-15 | Rollout |   |
|   |   |   |   |   |   | 38 | 19 | Liberty Lake | Spokane | Y | 1 | 1 | 2027-03-29 | Rollout |   |
|   |   |   |   |   |   | 39 | 23 | Spokane | Spokane | Y | 1 | 1 | 2027-03-29 | Rollout |   |
|   |   |   |   |   |   | 40 | 59 | Coeur d'Alene | Spokane | Y | 1 | 1 | 2027-03-29 | Rollout |   |
|   |   |   |   |   |   | 41 | 46 | Livingston | Missoula | N | 1 | 2 | 2027-03-29 | Rollout |   |
|   |   |   |   |   |   | 42 | 110 | Great Falls | Missoula | Y | 2 | 2 | 2027-03-29 | Rollout |   |

… (47 more rows and more columns in the original file)

**Sheet: Inputs**

| Inputs: prices, rates and planning rules |   |   |
|---|---|---|
| Blue cells are typed in from the source shown. Change one and everything else follows. All prices before sales tax. |   |   |
| Budget | Value | Source |
| Ceiling, all in, before sales tax | 1750000 | T. Edwards, Oct 12 |
| Stillwater unit prices | Value | Source |
| E-8 server (8 cores, 96 GB, 1.92 TB usable), 5 years next business day | 5640 | Stillwater Q-40871 rev B |
| E-16 server (16 cores, 128 GB, 3.84 TB usable), 5 years next business day | 8690 | Stillwater Q-40871 rev B |
| E-24 server (24 cores, 256 GB, 5.76 TB usable), 5 years next business day | 12450 | Stillwater Q-40871 rev B (not used) |
| MirrorStor two-server mirroring, per server, 5 years | 1650 | Stillwater Q-40871 rev B |
| LB-4 local backup unit, 5 years | 1380 | Stillwater Q-40871 rev B |
| UPS-1500 battery backup unit | 860 | Stillwater Q-40871 rev B |
| BAT-1500 replacement battery pack (fits our APC units and the new ones) | 230 | Stillwater Q-40871 rev B |
| NU-2 network USB box, for the fuel license key | 310 | Stillwater Q-40871 rev B |
| Install, one server, including migration | 950 | Stillwater Q-40871 rev B |
| Install, two servers, including migration | 1700 | Stillwater Q-40871 rev B |
| Microsoft, through our reseller (good through 12/31/2026) | Value | Source |
| Windows Server 2025 Standard, 16-core license | 1069 | microsoft\_licenses\_and\_prices.xlsx. Each license covers 2 Windows VMs; minimum 16 cores per server |
| Windows Server 2025 Datacenter, 16-core license | 6155 | microsoft\_licenses\_and\_prices.xlsx. Used only to price Cobalt Ridge |
| Windows Server 2025 Device CAL | 38.2 | microsoft\_licenses\_and\_prices.xlsx |
| Windows Server 2025 User CAL | 49.6 | microsoft\_licenses\_and\_prices.xlsx (comparison only) |
| Extended Security Updates, year 1, per store host | 1180 | microsoft\_licenses\_and\_prices.xlsx. Full year only, no proration |
| Extended Security Updates, year 2, per store host | 2360 | microsoft\_licenses\_and\_prices.xlsx. Not needed if we finish in 2027 |
| Back room | Value | Source |
| Add one dedicated 20A circuit, incl. permit | 1850 | back\_room\_survey\_2026.xlsx, Costs tab |
| Other proposals | Value | Source |
| Cobalt Ridge: EP-216 server | 7650 | CR-26-1187 |
| Cobalt Ridge: install per store, pair | 1440 | CR-26-1187 |
| Cobalt Ridge: EdgePair as quoted, per store | 18780 | CR-26-1187 (includes 2 Standard licenses) |
| Cobalt Ridge: EdgePair Solo, one server with one Standard license | 10470 | CR-26-1187 |
| Cobalt Ridge: install, Solo | 950 | CR-26-1187 |
| Altamont: three-node cluster, console and install, per store | 14650 | AE-5520 |
| Stillwater: two E-16 everywhere, as quoted, per store | 22380 | Stillwater Q-40871 rev B |
| Recovery planning times (hours) | Value | Source |
| Alert, triage and confirm it is the server | 0.5 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Load the spare and leave the depot | 0.5 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Swap the hardware, set address and join management | 1 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Check applications and hand back | 0.5 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Restore rate over the store circuit, share of rated speed | 0.8 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Restore rate from a local backup unit, MB per second | 100 | store\_recovery\_standard\_v2.1.docx, section 3 |
| Size factor on VM data (1.000 as listed; try 1.074 if the inventory GB are binary) | 1 | At 1.074 every store still passes; 103, 105 and 121 would each add a backup unit (\$4,140 in all) |
| Standard: stores with pharmacy or fuel, hours | 6 | store\_recovery\_standard\_v2.1.docx, section 1 |
| Standard: all other stores, hours | 12 | store\_recovery\_standard\_v2.1.docx, section 1 |
| Margin wanted before relying on the store circuit for a restore, hours | 0.5 | Our rule. Adds a backup unit at store 136, which would otherwise pass by 17 minutes |
| Two-server failover, hours (5 minutes, top of the range) | 0.0833 | Stillwater Q-40871 rev B, 3 to 5 minutes |
| Sizing rules | Value | Source |
| Share of server clock we plan to use at the busiest time | 0.75 | Stillwater Q-40871 rev B, section 4 |
| Memory kept for the host, GB | 6 | Stillwater Q-40871 rev B |
| MirrorStor: cores held back per server | 2 | Stillwater Q-40871 rev B |
| MirrorStor: memory held back per server, GB | 8 | Stillwater Q-40871 rev B |
| Growth in busiest-hour transactions, per year | 0.02 | Busiest week rose 2.1% to 2.3% between 2024 and 2025; average volume about 1% |
| Holiday peaks from Nov 2025 to Nov 2031 | 6 | Last holiday inside the five-year life |
| Choices and counts | Value | Source |
| Spare servers (E-16), one per depot | 3 | Spokane, Pasco, Missoula. E-16 because each depot covers at least one store that needs it; it can also stand in for an E-8 |
| Spare UPS units, one per depot | 3 | Our choice |
| Spare USB boxes, one per depot | 3 | Our choice |
| Fix circuits shared with the break room at one-server stores? (1 yes, 0 no) | 1 | Our choice. The log has three trips of this kind |
| Battery packs over five years, per existing UPS | 2 | Never let a pack pass about 3 years; none failed before its 4th calendar year |
| Battery packs over five years, per new UPS | 1 | Comes with a new pack; replaced once |

**Sheet: Store data**

| Store data as supplied |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Store list Oct 2026, VM inventory Oct 5 (four powered-off copies of POS01 left out, they are not backed up or moved), back room survey summer 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Store | City | State | Format | Status | Open after June 2027 (1/0) | Pharmacy | Fuel | Pickup | Devices | Employees | Avg weekly sales | Depot | Drive time, one way (hrs) | Circuit (Mbps) | VM data in use (GB) |
| 3 | Butte | MT | Marketplace | Open | 1 | Y | Y | Y | 92 | 211 | 1173500 | Missoula | 2 | 500 | 894 |
| 4 | Lewiston | ID | Marketplace | Open | 1 | Y | Y | Y | 85 | 177 | 901700 | Spokane | 2.2 | 500 | 886 |
| 5 | East Wenatchee | WA | Community | Open | 1 | Y | Y | Y | 46 | 122 | 609400 | Pasco | 2.9 | 200 | 397 |
| 6 | Lewistown | MT | Neighborhood | Open | 1 | Y | N | N | 26 | 50 | 228400 | Missoula | 4.6 | 100 | 260 |
| 7 | Baker City | OR | Neighborhood | Open | 1 | Y | N | N | 31 | 47 | 150600 | Pasco | 3.1 | 100 | 271 |
| 8 | Hermiston | OR | Community | Open | 1 | Y | Y | Y | 62 | 104 | 514000 | Pasco | 0.7 | 1000 | 461 |
| 9 | Helena | MT | Neighborhood | Open | 1 | N | N | N | 25 | 48 | 216600 | Missoula | 2.1 | 200 | 262 |
| 10 | Yakima | WA | Community | Closing - relocation not approved, lease ends 6/30/2027 | 0 | Y | N | Y | 50 | 90 | 552600 | Pasco | 1.6 | 100 | 494 |
| 11 | Prosser | WA | Neighborhood | Open | 1 | Y | N | N | 30 | 40 | 142700 | Pasco | 0.7 | 100 | 246 |
| 13 | Sandpoint | ID | Marketplace | Open | 1 | Y | Y | Y | 78 | 168 | 926600 | Spokane | 1.6 | 500 | 878 |
| 14 | Toppenish | WA | Neighborhood | Open | 1 | N | N | N | 34 | 48 | 195200 | Pasco | 1.2 | 100 | 234 |
| 16 | Post Falls | ID | Community | Open | 1 | Y | Y | Y | 51 | 108 | 584700 | Spokane | 0.5 | 1000 | 404 |
| 19 | Liberty Lake | WA | Community | Open | 1 | Y | Y | Y | 61 | 90 | 499600 | Spokane | 0.5 | 1000 | 490 |
| 20 | Clarkston | WA | Neighborhood | Open | 1 | N | Y | N | 37 | 34 | 240400 | Spokane | 2.2 | 100 | 267 |
| 21 | Superior | MT | Neighborhood | Open | 1 | N | N | N | 35 | 36 | 249900 | Missoula | 1.1 | 100 | 243 |
| 23 | Spokane | WA | Community | Open | 1 | Y | Y | Y | 59 | 96 | 595600 | Spokane | 0.5 | 200 | 449 |
| 24 | Kennewick | WA | Marketplace | Open | 1 | Y | Y | Y | 89 | 171 | 1080600 | Pasco | 0.3 | 500 | 909 |
| 25 | Missoula | MT | Marketplace | Open | 1 | Y | Y | Y | 94 | 209 | 1034700 | Missoula | 0.3 | 500 | 919 |
| 27 | Kennewick | WA | Neighborhood | Open | 1 | N | N | N | 28 | 35 | 260700 | Pasco | 0.3 | 200 | 277 |
| 28 | La Grande | OR | Community | Open | 1 | N | N | Y | 51 | 109 | 598700 | Pasco | 2.3 | 100 | 433 |
| 29 | Spokane | WA | Community | Open | 1 | N | N | Y | 61 | 119 | 686100 | Spokane | 0.5 | 500 | 448 |
| 31 | Chewelah | WA | Neighborhood | Open | 1 | N | N | N | 37 | 43 | 229300 | Spokane | 1.1 | 100 | 225 |
| 32 | Wenatchee | WA | Community | Open | 1 | Y | N | Y | 59 | 113 | 502000 | Pasco | 2.9 | 200 | 393 |
| 33 | Havre | MT | Community | Open | 1 | Y | Y | Y | 54 | 115 | 625000 | Missoula | 4.9 | 500 | 498 |
| 35 | Lewiston | ID | Neighborhood | Open | 1 | N | N | N | 30 | 49 | 178900 | Spokane | 2.2 | 200 | 265 |
| 36 | Yakima | WA | Marketplace | Open | 1 | Y | Y | Y | 86 | 175 | 1091400 | Pasco | 1.6 | 500 | 827 |
| 37 | Spokane | WA | Community | Open | 1 | Y | N | Y | 46 | 117 | 550800 | Spokane | 0.4 | 500 | 431 |
| 39 | Pasco | WA | Community | Open | 1 | Y | Y | Y | 53 | 104 | 442700 | Pasco | 0.3 | 200 | 470 |
| 40 | Missoula | MT | Community | Open | 1 | Y | Y | Y | 57 | 121 | 567000 | Missoula | 0.3 | 500 | 409 |
| 41 | Kalispell | MT | Marketplace | Open | 1 | Y | Y | Y | 89 | 182 | 1276100 | Missoula | 2.9 | 1000 | 831 |
| 42 | Hamilton | MT | Community | Open | 1 | Y | N | Y | 49 | 111 | 435800 | Missoula | 1 | 200 | 491 |
| 45 | Ellensburg | WA | Community | Open | 1 | N | Y | Y | 46 | 89 | 545700 | Pasco | 1.9 | 200 | 462 |
| 46 | Livingston | MT | Neighborhood | Open | 1 | N | N | N | 28 | 50 | 218000 | Missoula | 3.9 | 200 | 215 |
| 51 | Republic | WA | Neighborhood | Open | 1 | N | N | N | 31 | 38 | 211200 | Spokane | 2.6 | 200 | 285 |
| 52 | Great Falls | MT | Marketplace | Open | 1 | Y | Y | Y | 89 | 210 | 1116900 | Missoula | 3.1 | 1000 | 929 |
| 54 | Dillon | MT | Neighborhood | Open | 1 | N | Y | N | 29 | 42 | 242900 | Missoula | 3.3 | 100 | 215 |
| 55 | Kalispell | MT | Community | Open | 1 | Y | N | Y | 56 | 109 | 570900 | Missoula | 2.9 | 500 | 402 |
| 57 | Coeur d'Alene | ID | Neighborhood | Open | 1 | N | N | N | 32 | 40 | 222300 | Spokane | 0.6 | 200 | 288 |
| 58 | Anaconda | MT | Neighborhood | Open | 1 | N | Y | N | 37 | 40 | 155100 | Missoula | 1.9 | 100 | 254 |
| 59 | Coeur d'Alene | ID | Community | Open | 1 | Y | N | N | 60 | 101 | 637400 | Spokane | 0.5 | 200 | 494 |
| 60 | Grangeville | ID | Neighborhood | Open | 1 | Y | Y | N | 29 | 43 | 144100 | Spokane | 3.7 | 100 | 237 |
| 61 | Ritzville | WA | Neighborhood | Open | 1 | N | Y | N | 37 | 46 | 209500 | Spokane | 1.1 | 200 | 221 |
| 63 | Moses Lake | WA | Marketplace | Open | 1 | Y | Y | Y | 74 | 186 | 1165900 | Pasco | 1.6 | 500 | 958 |
| 64 | Missoula | MT | Community | Open | 1 | Y | N | Y | 62 | 108 | 594900 | Missoula | 0.3 | 1000 | 494 |
| 67 | Pendleton | OR | Community | Open | 1 | Y | N | N | 54 | 94 | 663700 | Pasco | 1.2 | 200 | 440 |
| 68 | Selah | WA | Neighborhood | Open | 1 | N | N | N | 35 | 41 | 258300 | Pasco | 1.6 | 200 | 271 |
| 69 | Spokane Valley | WA | Community | Open | 1 | Y | Y | Y | 53 | 93 | 660400 | Spokane | 0.6 | 500 | 389 |
| 72 | Polson | MT | Community | Open | 1 | Y | Y | Y | 54 | 107 | 529500 | Missoula | 1.4 | 200 | 431 |
| 75 | Spokane Valley | WA | Marketplace | Open | 1 | Y | Y | Y | 95 | 213 | 1109800 | Spokane | 0.4 | 500 | 946 |
| 76 | Helena | MT | Marketplace | Open | 1 | Y | Y | Y | 96 | 192 | 951800 | Missoula | 2.1 | 500 | 918 |
| 77 | Cheney | WA | Community | Open | 1 | Y | N | Y | 55 | 121 | 476400 | Spokane | 0.5 | 1000 | 477 |
| 78 | Colville | WA | Community | Open | 1 | Y | Y | Y | 60 | 102 | 649100 | Spokane | 1.6 | 200 | 407 |
| 82 | Moscow | ID | Community | Open | 1 | Y | Y | Y | 55 | 107 | 442700 | Spokane | 1.7 | 100 | 393 |
| 83 | Spokane | WA | Neighborhood | Closing - lease ends 5/31/2027 | 0 | N | N | N | 30 | 46 | 217900 | Spokane | 0.3 | 200 | 251 |
| 84 | Deer Lodge | MT | Neighborhood | Open | 1 | N | N | N | 33 | 43 | 210400 | Missoula | 1.5 | 100 | 236 |
| 85 | Hayden | ID | Community | Open | 1 | Y | Y | Y | 62 | 107 | 454100 | Spokane | 0.8 | 200 | 489 |
| 87 | Othello | WA | Neighborhood | Open | 1 | N | Y | N | 33 | 39 | 183200 | Pasco | 0.9 | 200 | 274 |

… (35 more rows and more columns in the original file)

**Sheet: Perf peaks**

| Processor use by half hour, stores 91, 105 and 145 (MHz) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Highest 30-minute average seen at each time of day over 28 days, Sep 6 to Oct 3, 2026. Adding the highs is slightly cautious: they did not all fall on the same day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Holiday column scales only POS01, in step with busiest-hour transactions (StoreLink guidance). The other systems do not depend on lane traffic. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Store 91 (Neighborhood) |   |   |   |   |   |   | Store 105 (Community) |   |   |   |   |   |   |   |
| Half hour starting | POS01 | RX01 | FUEL01 | INF01 | LBL01 | Total, September | Total, holiday | POS01 | RX01 | FUEL01 | INF01 | LBL01 | PKP01 | Total, September | Total, holiday |
| 00:00 | 249 | 142 | 296 | 866 | 141 | 1694 | 1778.66 | 635 | 291 | 430 | 1838 | 372 | 252 | 3818 | 4090.14 |
| 00:30 | 250 | 142 | 286 | 1356 | 136 | 2170 | 2255 | 623 | 290 | 418 | 2871 | 372 | 257 | 4831 | 5098 |
| 01:00 | 252 | 141 | 299 | 1500 | 141 | 2333 | 2418.68 | 646 | 300 | 428 | 3200 | 379 | 258 | 5211 | 5487.86 |
| 01:30 | 248 | 141 | 297 | 1336 | 162 | 2184 | 2268.32 | 650 | 295 | 436 | 2840 | 444 | 254 | 4919 | 5197.57 |
| 02:00 | 251 | 137 | 301 | 870 | 294 | 1853 | 1938.34 | 625 | 296 | 432 | 1816 | 792 | 254 | 4215 | 4482.86 |
| 02:30 | 249 | 143 | 307 | 462 | 647 | 1808 | 1892.66 | 648 | 293 | 427 | 976 | 1840 | 258 | 4442 | 4719.71 |
| 03:00 | 253 | 145 | 295 | 279 | 1236 | 2208 | 2294.02 | 640 | 292 | 432 | 613 | 3369 | 255 | 5601 | 5875.29 |
| 03:30 | 256 | 142 | 303 | 234 | 1800 | 2735 | 2822.04 | 641 | 295 | 436 | 498 | 4900 | 263 | 7033 | 7307.71 |
| 04:00 | 249 | 142 | 298 | 224 | 1800 | 2713 | 2797.66 | 639 | 296 | 446 | 493 | 4859 | 254 | 6987 | 7260.86 |
| 04:30 | 249 | 139 | 302 | 222 | 1257 | 2169 | 2253.66 | 657 | 290 | 429 | 470 | 3521 | 252 | 5619 | 5900.57 |
| 05:00 | 256 | 141 | 330 | 224 | 653 | 1604 | 1691.04 | 661 | 297 | 485 | 478 | 1761 | 258 | 3940 | 4223.29 |
| 05:30 | 266 | 140 | 373 | 227 | 299 | 1305 | 1395.44 | 700 | 301 | 543 | 478 | 834 | 260 | 3116 | 3416 |
| 06:00 | 306 | 142 | 477 | 226 | 184 | 1335 | 1439.04 | 774 | 307 | 671 | 466 | 499 | 259 | 2976 | 3307.71 |
| 06:30 | 335 | 152 | 588 | 221 | 163 | 1459 | 1572.9 | 864 | 318 | 827 | 487 | 440 | 257 | 3193 | 3563.29 |
| 07:00 | 401 | 166 | 664 | 236 | 166 | 1633 | 1769.34 | 1017 | 349 | 943 | 472 | 443 | 251 | 3475 | 3910.86 |
| 07:30 | 485 | 205 | 690 | 227 | 175 | 1782 | 1946.9 | 1230 | 426 | 953 | 491 | 462 | 250 | 3812 | 4339.14 |
| 08:00 | 627 | 271 | 575 | 231 | 178 | 1882 | 2095.18 | 1581 | 582 | 827 | 472 | 490 | 255 | 4207 | 4884.57 |
| 08:30 | 825 | 401 | 466 | 222 | 186 | 2100 | 2380.5 | 2022 | 831 | 676 | 472 | 503 | 253 | 4757 | 5623.57 |
| 09:00 | 985 | 558 | 379 | 225 | 193 | 2340 | 2674.9 | 2561 | 1200 | 552 | 472 | 524 | 254 | 5563 | 6660.57 |
| 09:30 | 1232 | 761 | 327 | 220 | 199 | 2739 | 3157.88 | 3260 | 1611 | 458 | 493 | 536 | 261 | 6619 | 8016.14 |
| 10:00 | 1481 | 955 | 302 | 227 | 206 | 3171 | 3674.54 | 3765 | 2009 | 447 | 478 | 576 | 299 | 7574 | 9187.57 |
| 10:30 | 1720 | 1049 | 305 | 231 | 211 | 3516 | 4100.8 | 4322 | 2190 | 443 | 463 | 596 | 351 | 8365 | 10217.3 |
| 11:00 | 1838 | 1073 | 303 | 223 | 219 | 3656 | 4280.92 | 4778 | 2208 | 424 | 472 | 597 | 488 | 8967 | 11014.7 |
| 11:30 | 1975 | 981 | 308 | 222 | 225 | 3711 | 4382.5 | 4835 | 2010 | 422 | 484 | 619 | 725 | 9095 | 11167.1 |
| 12:00 | 1934 | 792 | 299 | 221 | 223 | 3469 | 4126.56 | 5106 | 1600 | 424 | 480 | 621 | 1087 | 9318 | 11506.3 |
| 12:30 | 1903 | 578 | 301 | 217 | 232 | 3231 | 3878.02 | 4811 | 1253 | 427 | 463 | 648 | 1635 | 9237 | 11298.9 |
| 13:00 | 1770 | 418 | 304 | 220 | 228 | 2940 | 3541.8 | 4409 | 874 | 429 | 479 | 624 | 2079 | 8894 | 10783.6 |
| 13:30 | 1592 | 288 | 300 | 223 | 235 | 2638 | 3179.28 | 4202 | 608 | 442 | 466 | 630 | 2352 | 8700 | 10500.9 |
| 14:00 | 1501 | 246 | 314 | 223 | 225 | 2509 | 3019.34 | 3942 | 508 | 454 | 476 | 611 | 2290 | 8281 | 9970.43 |
| 14:30 | 1484 | 231 | 327 | 230 | 220 | 2492 | 2996.56 | 3892 | 479 | 472 | 476 | 618 | 2116 | 8053 | 9721 |
| 15:00 | 1700 | 264 | 356 | 226 | 228 | 2774 | 3352 | 4313 | 545 | 515 | 466 | 595 | 1631 | 8065 | 9913.43 |
| 15:30 | 2156 | 301 | 386 | 224 | 212 | 3279 | 4012.04 | 5330 | 618 | 549 | 486 | 584 | 1259 | 8826 | 11110.3 |
| 16:00 | 2769 | 355 | 415 | 220 | 204 | 3963 | 4904.46 | 6907 | 720 | 592 | 478 | 569 | 986 | 10252 | 13212.1 |
| 16:30 | 3127 | 388 | 434 | 221 | 203 | 4373 | 5436.18 | 7953 | 796 | 634 | 480 | 555 | 845 | 11263 | 14671.4 |
| 17:00 | 3300 | 405 | 450 | 227 | 192 | 4574 | 5696 | 8500 | 843 | 658 | 459 | 519 | 830 | 11809 | 15451.9 |
| 17:30 | 3300 | 372 | 476 | 222 | 185 | 4555 | 5677 | 8500 | 792 | 666 | 471 | 507 | 796 | 11732 | 15374.9 |
| 18:00 | 3046 | 347 | 442 | 220 | 178 | 4233 | 5268.64 | 8047 | 719 | 635 | 469 | 489 | 758 | 11117 | 14565.7 |
| 18:30 | 2437 | 297 | 409 | 219 | 173 | 3535 | 4363.58 | 6432 | 630 | 596 | 463 | 475 | 641 | 9237 | 11993.6 |
| 19:00 | 1832 | 249 | 375 | 225 | 168 | 2849 | 3471.88 | 4701 | 525 | 532 | 471 | 465 | 521 | 7215 | 9229.71 |
| 19:30 | 1312 | 211 | 361 | 222 | 158 | 2264 | 2710.08 | 3313 | 422 | 518 | 479 | 425 | 413 | 5570 | 6989.86 |
| 20:00 | 829 | 176 | 328 | 238 | 153 | 1724 | 2005.86 | 2138 | 371 | 465 | 485 | 428 | 331 | 4218 | 5134.29 |
| 20:30 | 535 | 156 | 315 | 224 | 149 | 1379 | 1560.9 | 1390 | 326 | 445 | 475 | 417 | 293 | 3346 | 3941.71 |
| 21:00 | 404 | 148 | 313 | 218 | 147 | 1230 | 1367.36 | 1000 | 318 | 436 | 483 | 399 | 268 | 2904 | 3332.57 |
| 21:30 | 304 | 142 | 311 | 226 | 143 | 1126 | 1229.36 | 770 | 312 | 430 | 478 | 397 | 253 | 2640 | 2970 |
| 22:00 | 265 | 141 | 298 | 229 | 143 | 1076 | 1166.1 | 679 | 300 | 420 | 478 | 393 | 254 | 2524 | 2815 |
| 22:30 | 249 | 142 | 293 | 234 | 140 | 1058 | 1142.66 | 646 | 287 | 434 | 504 | 398 | 259 | 2528 | 2804.86 |
| 23:00 | 250 | 147 | 302 | 293 | 140 | 1132 | 1217 | 649 | 292 | 425 | 602 | 383 | 257 | 2608 | 2886.14 |
| 23:30 | 246 | 144 | 300 | 459 | 139 | 1288 | 1371.64 | 638 | 295 | 431 | 995 | 375 | 256 | 2990 | 3263.43 |

… (more columns in the original file)

**Sheet: Weekly volume**

| Front-end volume by week |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Busiest-hour and average weekly transactions per store. September is an ordinary month; the peak is Thanksgiving week. |   |   |   |   |   |   |
|   | Neighborhood | Community | Marketplace |   |   |   |
| Busiest hour, whole period | 134 | 390 | 680 |   |   |   |
| Busiest hour, four weeks of the performance pull (w/e Sep 12 to Oct 3, 2026) | 100 | 273 | 463 |   |   |   |
| Holiday peak as a multiple of September | 1.34 | 1.4286 | 1.4687 |   |   |   |
| Growth in the Thanksgiving-week busiest hour, 2024 to 2025 | 0.0229 | 0.0209 | 0.0226 |   |   |   |
| Week ending | Neighborhood: busiest hour | Community: busiest hour | Marketplace: busiest hour | Neighborhood: weekly transactions | Community: weekly transactions | Marketplace: weekly transactions |
| 2024-10-05 | 97 | 267 | 455 | 6122 | 15032 | 24978 |
| 2024-10-12 | 96 | 264 | 440 | 6015 | 15102 | 25104 |
| 2024-10-19 | 95 | 263 | 442 | 6097 | 14926 | 24449 |
| 2024-10-26 | 98 | 259 | 441 | 6064 | 15029 | 25038 |
| 2024-11-02 | 95 | 266 | 442 | 6127 | 14691 | 24606 |
| 2024-11-09 | 98 | 267 | 451 | 6195 | 14823 | 24858 |
| 2024-11-16 | 98 | 267 | 444 | 6054 | 15006 | 25127 |
| 2024-11-23 | 110 | 299 | 510 | 6660 | 16267 | 27075 |
| 2024-11-30 | 131 | 382 | 665 | 7388 | 18786 | 31678 |
| 2024-12-07 | 96 | 258 | 439 | 6079 | 15022 | 25205 |
| 2024-12-14 | 98 | 266 | 449 | 6160 | 14718 | 24757 |
| 2024-12-21 | 110 | 299 | 511 | 6666 | 16282 | 27100 |
| 2024-12-28 | 125 | 359 | 623 | 7279 | 18452 | 31085 |
| 2025-01-04 | 93 | 256 | 438 | 5802 | 14480 | 23533 |
| 2025-01-11 | 92 | 257 | 438 | 5800 | 14400 | 23765 |
| 2025-01-18 | 92 | 249 | 424 | 5884 | 14271 | 23575 |
| 2025-01-25 | 94 | 248 | 431 | 5912 | 14205 | 24259 |
| 2025-02-01 | 92 | 256 | 429 | 5862 | 14402 | 23868 |
| 2025-02-08 | 94 | 252 | 424 | 5799 | 14153 | 24159 |
| 2025-02-15 | 94 | 256 | 430 | 5924 | 14425 | 23618 |
| 2025-02-22 | 94 | 252 | 437 | 5818 | 14277 | 24290 |
| 2025-03-01 | 96 | 266 | 445 | 6217 | 14966 | 24904 |
| 2025-03-08 | 95 | 268 | 452 | 6113 | 14920 | 25269 |
| 2025-03-15 | 96 | 261 | 456 | 6132 | 14794 | 25142 |
| 2025-03-22 | 98 | 265 | 454 | 6108 | 15106 | 25059 |
| 2025-03-29 | 97 | 263 | 453 | 6110 | 14887 | 25144 |
| 2025-04-05 | 98 | 264 | 451 | 6098 | 15056 | 24582 |
| 2025-04-12 | 97 | 267 | 455 | 6092 | 14976 | 25064 |
| 2025-04-19 | 113 | 309 | 526 | 6569 | 16045 | 26707 |
| 2025-04-26 | 97 | 269 | 451 | 6209 | 15213 | 24979 |
| 2025-05-03 | 98 | 264 | 454 | 6080 | 15199 | 25114 |
| 2025-05-10 | 95 | 265 | 449 | 6186 | 15132 | 25101 |
| 2025-05-17 | 98 | 266 | 444 | 6168 | 15071 | 24628 |
| 2025-05-24 | 97 | 266 | 442 | 6135 | 14886 | 25086 |
| 2025-05-31 | 96 | 260 | 445 | 6142 | 14815 | 24857 |
| 2025-06-07 | 95 | 263 | 452 | 6092 | 15004 | 25083 |
| 2025-06-14 | 98 | 263 | 449 | 6102 | 14798 | 24839 |
| 2025-06-21 | 98 | 259 | 443 | 6081 | 14970 | 25096 |
| 2025-06-28 | 96 | 269 | 449 | 6162 | 15067 | 25256 |
| 2025-07-05 | 115 | 315 | 537 | 6770 | 16537 | 27524 |
| 2025-07-12 | 99 | 263 | 442 | 6241 | 15086 | 25323 |
| 2025-07-19 | 97 | 261 | 458 | 6085 | 15092 | 25131 |
| 2025-07-26 | 97 | 262 | 449 | 6136 | 14920 | 25394 |
| 2025-08-02 | 99 | 262 | 451 | 6246 | 15091 | 25407 |
| 2025-08-09 | 96 | 265 | 451 | 6146 | 15269 | 24890 |
| 2025-08-16 | 97 | 263 | 458 | 6093 | 15029 | 25268 |
| 2025-08-23 | 97 | 269 | 447 | 6075 | 14955 | 25274 |
| 2025-08-30 | 96 | 263 | 451 | 6123 | 15282 | 25149 |
| 2025-09-06 | 97 | 261 | 448 | 6194 | 15175 | 25270 |
| 2025-09-13 | 96 | 265 | 450 | 6175 | 14976 | 25053 |
| 2025-09-20 | 97 | 262 | 460 | 6216 | 14862 | 25052 |
| 2025-09-27 | 97 | 268 | 454 | 6243 | 14855 | 25037 |

… (53 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and what we could not settle from the folder |   |   |
|---|---|---|
| # | Assumption | Why, and what changes if it is wrong |
| 1 | Stores 10, 83 and 142 get no new server. | They close by June 30, 2027. They get a year of security updates and stay on the old server, so they will not meet the new recovery times. The standard asks for written approval from the VP Store Operations before money is committed. If store 10 relocates after all, one server with a local backup … |
| 2 | Stores 91, 105 and 145 stand for their formats. | Told to use them. We tested the busiest-selling stores against them on the Sizing tab; nothing changes. |
| 3 | The September numbers are scaled up to Thanksgiving week. | Registers run 1.34 to 1.47 times busier in the holiday peak hour than in September. Only the register system is scaled, per StoreLink guidance. With 2% growth a year the E-8 stays inside the planning limit in Community stores to 2031. Growth above about 3.2% a year would call for the E-16 there, … |
| 4 | Every Windows VM is upgraded to Windows Server 2025 as it moves. | Windows Server 2016 leaves regular Microsoft support on January 12, 2027 (public Microsoft date). StoreLink, RxCore and FuelLink support 2025 on Hyper-V. ShelfMark supports 2025 but names no hypervisors, so get that in writing. We assume our own staff do the upgrades and the vendors do not charge; … |
| 5 | New Windows licenses and CALs are needed. | Our 2016 licenses and CALs have no Software Assurance, so they do not carry over. One Standard license covers two Windows VMs on one server. In a two-server store each server is licensed for every Windows VM, because either may run them all. The Linux pickup VM needs none. |
| 6 | Security updates are bought for all 92 stores. | Nothing can change in stores before January 4 and support ends January 12. The pilot stores are included because we may need to fall back to the old servers. |
| 7 | RxCore accepts Windows Server 2016 with paid security updates until each pharmacy moves. | OPEN. RxCore says it supports 2016 "until Microsoft support ends". If paid updates do not count, we would upgrade the pharmacy VM on the old servers in January. Licenses cannot be moved between servers within 90 days, so pharmacies due to move before mid-April might need an extra one: 39 stores, up … |
| 8 | Storage Spaces Direct needs Windows Server Datacenter. | Public Microsoft edition rule; affects only the Cobalt Ridge price. Ask them to confirm in writing. |
| 9 | Hyper-V cannot pass a USB key through to a VM. | The 43 fuel stores therefore get the network USB box. FuelLink supports and has tested these. |
| 10 | A failed UPS does not take down a one-server store for long. | New servers have two power cords: one goes to the UPS, the other straight to the wall. Two-server stores get a second UPS and a second circuit so nothing is shared. |
| 11 | In two-server stores whose second circuit feeds the switch rack (33 and 76), that circuit is used. | The survey says it has capacity. If Facilities disagrees, add \$1,850 each. |
| 12 | A fuel store's USB box is a single point of failure. | Two-server fuel stores are the far ones, so each keeps a spare box on the shelf. Nearer fuel stores get one from the depot. |
| 13 | Spares: one E-16 at each depot. | Covers both models. Two failures in one depot's area within about a day of each other would use up the spare; the second store would then miss the standard. |
| 14 | Not in the total because the folder has no price: warranty on the old Dell servers until they are replaced, wiping and disposal of the old servers, overtime and travel for our own crews. | OPEN. We assume these sit in existing operating budgets. If any do not, the cost comes out of the contingency. |
| 15 | Four powered-off register copies (stores 9, 31, 72, 113) are not moved. | They are marked as old copies. Gerald should confirm before they are deleted. |
| 16 | Pickup VMs go to Ubuntu 24.04 in the same visit. | Ubuntu 22.04 leaves free support in spring 2027. No license cost. |
