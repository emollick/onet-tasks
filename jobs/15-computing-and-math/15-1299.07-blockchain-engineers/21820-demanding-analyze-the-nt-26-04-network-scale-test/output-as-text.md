# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NT-26-04\_report.docx

[Open the file](output/NT-26-04_report.docx) · Word document, 238 KB

Uwharrie Grid Exchange Cooperative, Network Engineering. September 16, 2026.  
Page 1 is for the Member Onboarding Committee. The rest is for the network team.

#### Summary for the committee

**Do not take Wave 1 live on October 5. Move it to October 26, on condition that new network settings first pass a lab test and then run cleanly on the live network. With them we expect to reach 2,400 nodes on February 1, 2027, three weeks later than planned.**

The ledger publishes a block of energy records every 30 seconds. Each block has to spread across the network within 1.2 seconds, because that is when the validators (the 21 machines that approve blocks) vote on it. On the live network our slower blocks already take 1.06 seconds. With today's settings, Wave 1 would push that to about 1.46.

(picture: Line chart. With today's settings the forecast passes the 1.2 second limit between today and Wave 1 and reaches 1.8 seconds at Wave 3. With new settings it stays between 0.5 and 0.7 seconds up to 2,400 nodes.)

*Figure 1. Time for a block to reach 95% of the network, slower blocks (19 in 20 are faster). Shading is our margin of error.*

**The September lab test looked better than it was.** The lab was faster than the real network: about half of the field devices' block links took a short cut that does not exist in the field. One of the three runs also failed the plan's delivery test, and all three used more mobile data than our plan will allow.

**The fix is a settings change.** The machines in our data centers have fast lines, but today's settings hold them to the same limit on passing blocks along as a substation. The new settings give them most of that work. Nobody has run these settings yet. We have the lab from September 21 to October 2 to prove them.

**Two problems are here now, whatever we decide about growth:**

- **Mobile data.** On October 1 the allowance drops from 50 GB to 28 GB per SIM. Our field devices average 36. That costs about \$8,900 a month at today's size until the new settings are in, which should bring use to about 22 GB.

- **Charlotte.** 13 of the 21 validators are in one building. If it goes down, the ledger stops. The building has power maintenance on November 14.

**What we ask the committee to approve**

| **Decision**                                                                                                                                                  | **By**                               |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Move Wave 1 to October 26 and each later wave back one step. If the lab test fails, Wave 1 stays on hold.                                                     | Thursday                             |
| Take the two half racks on offer at Morrisville and put new data-center machines there and in Greer, not Charlotte.                                           | September 30, when the quote expires |
| Start the search for a fourth data-center site, for at least three validators. With three sites there is no arrangement that survives losing any one of them. | Thursday                             |
| Release Waves 4 and 5 only if the live network after Wave 3 is doing what we forecast (section 3).                                                            | Checked in early January             |

#### 1. How the network behaved

T95 is the time from publish until 95% of in-service nodes hold a block. The run figure is the 95th percentile of T95 over 120 blocks. Both follow plan section 5. All figures here are measured, with clock errors removed and every in-service node counted.

|                               | **R1, 600 nodes** | **R2, 1,200 nodes** | **R3, 1,200, 10% killed** | **Limit** | **Verdict**           |
|-------------------------------|-------------------|---------------------|---------------------------|-----------|-----------------------|
| A1 Run figure                 | 508 ms            | 751 ms              | 793 ms                    | 1,200 ms  | Pass, but see below   |
| Median T95                    | 446 ms            | 698 ms              | 665 ms                    |           |                       |
| Blocks that never reached 95% | 0                 | 0                   | 3                         |           |                       |
| A2 Delivery                   | 99.97%            | 99.96%              | 99.34%                    | 99.5%     | **Fail in R3**        |
| A3 Churn                      |                   |                     | A2 not met                | A1 and A2 | **Fail**              |
| A4 Gateway data, GB a month   | 36.6              | 36.2                | 35.8                      | 28        | **Fail in every run** |

These replace the September 11 summary, which had every run green. Its figures can be reproduced exactly. Four things change them.

- **Clocks.** Arrival times come from each host's own clock, and up to three hosts per run were 240 to 650 ms out (h04 in R1; h07, h12 and h16 in R2; h07 and h16 in R3). The raw data has 13,061 arrivals earlier than the block was published. Corrected from the chrony log, it has none. The error made the network look slower: R2 was reported at 1,169 ms.

- **Short cuts.** shape_host.sh puts delay, rate limits and carrier NAT on each host's outside interface. Containers on the same host skip all three: their round trip is 0.3 ms, against about 110 ms between hosts. In R2, 37% of block-feed links and 77% of first deliveries were inside one host. 719 links joined two gateways, which carrier NAT makes impossible in the field.

- **Killed nodes.** The summary left out the 120 nodes killed in R3. Under the plan they count from the moment they restart. Offices took 66 s on average to hold a block again. Gateways took 398 s, and the slowest 13.5 minutes.

- **Data.** The 17.3 GB reported was received block payload only. The contract counts everything, both ways: 34.3 GB of payload in R2 plus 1.9 GB of other traffic. August on the live fleet was 36.0.

(picture: Three small charts. Left: R2 block times as recorded drop when the clock on host h12 is reset, while corrected times stay level near 700 ms. Middle: run figure 508 ms in the lab, 1,096 ms forecast without the short cuts, 1,060 ms on the live network. Right: 119 restarted nodes missed the first block after T+30 and the number took about 12 minutes to fall to zero.)

*Figure 2. (a) Clock error, removed. (b) The short cuts halved the lab's run figure, in ms. (c) Nodes missing each block in R3.*

**What this means for A1.** The lab at 600 nodes gave 508 ms. The live fleet at 640 gave 1,060 in August. A1 passed on a network about twice as fast as ours, so it is not evidence for growth. The same holds for A2 in R1 and R2. I estimate R2 with the short cuts closed at about 1,600 ms, a fail.

#### 2. 2,400 nodes on today's settings: no

We can go to about **720 nodes**, 80 more than today. The live fleet has 140 ms of headroom and Wave 1 alone would use about 350. Until the new settings are live, hold the fleet at 700. The table uses rev 6 of the schedule. Peer slots are counted from the config. Everything to the right of them is forecast (section 6). A block needs 15 of the 21 votes (section 4).

| **Step, rev 6 date** | **Nodes** | **Gateways per core or office node** | **Peer slots used** | **Run figure**         | **Blocks short of 15 votes in time** | **Gateways with no block feed** | **Delivery** |
|----------------------|-----------|--------------------------------------|---------------------|------------------------|--------------------------------------|---------------------------------|--------------|
| Today                | 640       | 0.6                                  | 63%                 | 1,110 ms (live: 1,060) | under 1%                             | 0%                              | 100%         |
| Wave 1, October 5    | 900       | 1.1                                  | 74%                 | 1,460 ms               | 4%                                   | 0%                              | 100%         |
| Wave 2, October 26   | 1,200     | 1.6                                  | 87%                 | 1,690 ms               | 35%                                  | 0%                              | 100%         |
| Wave 3, November 16  | 1,550     | 2.2                                  | 100%                | 1,840 ms               | 59%                                  | under 1%                        | 100%         |
| Wave 4, December 7   | 1,950     | 2.8                                  | 114%                | not reached            | 74%                                  | 13%                             | 93%          |
| Wave 5, January 11   | 2,400     | 3.4                                  | 131%                | not reached            | 88%                                  | 26%                             | 83%          |

Three limits come in this order:

- **Time, at about 720 nodes.** A gateway needs 96 ms of uplink to send one copy of a block and an office 24 ms. A core node needs 0.5 ms, but its block-feed mesh is capped at 12 like everyone else's. More nodes mean more slow hops.

- **Block-feed slots, from about 1,550.** Gateways can dial out but cannot be dialed. Every gateway link has to land on a core or office node, and D_high allows 12 on each.

- **Peer slots, past 1,550.** max_peers 50 runs out. Gateways that cannot connect get no blocks.

**Raising max_peers to 200 everywhere, as the handoff note suggests, fixes only the third.** The forecast at 2,400 is then about 2,320 ms. The "mesh full" warnings in the log are the second limit starting to show.

#### 3. What to change

uledger-2400.yaml holds the full config. All changes are class overrides: core nodes do the fan-out, gateways keep just enough links to be safe.

| **Class** | **Change from 7c1e0f**                               | **Why**                                                                                                           |
|-----------|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| core      | D 6 to 40, D_low 5 to 30, D_high 12 to 60            | Moves the fan-out to 1 Gbps uplinks. Without it the 2,400-node forecast is about 1,830 ms                         |
| core      | max_peers 50 to 200, target_outbound 12 to 30        | Room for gateways to connect, and a tighter core. The second cuts the CLT1-down figure from about 1,010 to 810 ms |
| office    | max_peers 50 to 120                                  | An office will need about 70 peer slots at 2,400                                                                  |
| gateway   | D 6 to 3, D_low 5 to 2, D_high 12 to 4, D_out 2 to 1 | Data use follows the number of block-feed links: from 36 GB a month to 20 to 22                                   |

**Forecast at 2,400: run figure about 670 ms, delivery above 99.9%, gateway data about 20 GB.** With block checking 50% slower, gateway and office uplinks halved, LTE delay 50% longer and core uplinks at a fifth, all at once, it is about 1,050 ms. I left the 1,200 ms vote timer alone: a longer timer would hide the problem.

**Rollout, if the cage run passes.** Core October 7, offices October 8 to 9, gateways October 12 to 16, watch until October 23. Each stage is forecast to be faster than today. Take Wave 1 live on October 26 only if the live fleet has held a run figure of 700 ms or less for seven days (forecast 520) and gateways are on course for 24 GB a month or less (forecast 22).

| **Wave**    | **1**      | **2**       | **3**      | **4**      | **5**      |
|-------------|------------|-------------|------------|------------|------------|
| New date    | October 26 | November 16 | December 7 | January 11 | February 1 |
| Nodes after | 900        | 1,200       | 1,550      | 1,950      | 2,400      |

**Gate for Waves 4 and 5.** The cage cannot hold 2,400 nodes (section 5), so the live network has to confirm the last step. Go on only if, after Wave 3, the live run figure is 750 ms or less (forecast 600) and gateway data is 24 GB or less. **Watch block size too.** The plan forecast 60,000 bytes at 2,400 nodes. August was already 60,200 at 640. Above about 77,000 bytes the gateways pass 28 GB again, even on the new settings.

#### 4. What we could lose

A block needs 15 of 21 votes. That assumes equal votes and the usual two-thirds rule. The config does not say so, so confirm it before moving validators. R3 does not answer this question: it spared the validators, and its kills were scattered at random. The votes below are arithmetic. The T95 figures are forecasts.

| **If we lose**                            | **Today**                                                                   | **At 2,400, new settings and layout below**                                               |
|-------------------------------------------|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| CLT1 (13 validators, 41 of 64 core nodes) | **Ledger stops.** 8 votes left                                              | Runs on exactly 15 votes. About 810 ms                                                    |
| RDU1 (5 validators)                       | Runs, 16 votes, one to spare                                                | Runs on exactly 15. About 740 ms                                                          |
| GSP1 (3 validators)                       | Runs, 18 votes                                                              | Runs on exactly 15. About 690 ms                                                          |
| Any 7 validators                          | **Ledger stops**                                                            | **Ledger stops**                                                                          |
| Blue Ridge Mobile (78% of gateways)       | Ledger runs. 192 gateways, 30% of nodes, get no blocks and post no readings | Ledger runs. 1,451 gateways, 60% of nodes, cut off. Their return is the hard part (below) |
| 10% of nodes at random                    | Ledger runs. Gateways took 6.6 min on average to rejoin in R3               | Ledger runs, about 680 ms. Rejoin time unknown                                            |
| Half the offices, at random               | Not forecast                                                                | Ledger runs, about 690 ms. Under 1% of gateways lose their feed                           |

**Before November 14: move seven validators out of CLT1, to a 6 / 9 / 6 split (CLT1 / RDU1 / GSP1).** Existing core nodes there can take them. Move one at a time, and stop the old one before starting the new one. The landlord expects no loss of load, but for six hours CLT1 is on one feed. After the move, losing CLT1 leaves 15 votes. RDU1 becomes the site we cannot lose, so this is a stopgap.

**Then: a fourth site, at 6 / 6 / 6 / 3.** Three sites cannot do it: even 7 / 7 / 7 leaves 14 votes. With four, any one site can go, though losing one of the larger three leaves no vote to spare. At August's 99.4% of votes on time, about one slot in twelve would still miss while a site is down.

**New core nodes.** The schedule puts all 32 in CLT1. Losing CLT1 at 2,400 would then mean about 1,160 ms, right at the limit, against 810 if they are spread. Plan on 14 at RDU1, 7 at GSP1 and 11 at the fourth site. I assumed seven nodes to a half rack, so check the space.

**Rejoining is the weak spot.** Once more than 5% of nodes are up without blocks, T95 cannot be met. At 640 nodes that is 33. The August 19 storm took out 27. I have no forecast for 1,451 gateways coming back at once, so the cage run tests it.

#### 5. Next run: September 21 to October 2

**The hosts cannot hold 2,400.** At 60 containers a host, the lowest free memory was 58 of 256 GiB, about 3.3 GiB a container. Going to 120 a host would need about 400. Run **1,440 nodes, 72 a host**, with the Wave 5 mix: 58 core, 266 office, 1,116 gateway. The ratio of gateways to other nodes is what fills the slots, and it matches 2,400 exactly.

**Before any run.** (1) Replace shape_host.sh with v2.0, which shapes each container's own interface. It is in the workbook and has not yet been run. Accept it when 60 ping pairs, half of them on one host, match the link profile within 15 ms, and nothing can open a connection to a gateway. (2) Step every clock with chronyc makestep. All hosts must be within 5 ms at the start and at every 10-minute check, or the run does not count. (3) Log total interface bytes per gateway, and free memory. (4) Count every in-service node.

| **Run**                   | **Nodes, config**   | **What happens**                                                                                                                                               | **Forecast run figure**          |
|---------------------------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| A Sept 23                 | 640, 7c1e0f         | 60 min steady                                                                                                                                                  | 1,130 ms (median 920)            |
| B Sept 24                 | 900, 7c1e0f         | 60 min steady. Checks the case for holding Wave 1                                                                                                              | 1,460 ms                         |
| C Sept 25, repeat Sept 29 | 1,440, uledger-2400 | 180 min, validators 6 / 9 / 6. T+60 kill 144 non-validators at random, restart T+70. T+100 cut Blue Ridge Mobile, restore T+110. T+140 cut CLT1, restore T+150 | 640 ms steady, 880 with CLT1 cut |
| D Sept 30                 | 1,440, uledger-2400 | 60 min, blocks averaging 80,000 bytes                                                                                                                          | 680 ms                           |

**Pass or fail.** All of these must hold, in both C runs where C is named. One miss means the settings do not go live.

- **A:** median T95 between 837 and 1,023 ms, within 10% of the live fleet's 930. If not, stop. The lab still does not match the field.

- **C speed:** run figure 800 ms or less over the first 60 minutes, and in D. 1,200 ms or less during each of the two cuts (20 blocks each).

- **C delivery:** 99.5% or more from the start to T+100, restarted nodes counted. This is the test R3 failed.

- **C recovery:** after each event, 95% of returning nodes hold a block within 5 minutes, one metering interval. In R3 67% did.

- **C votes:** at least 15 validators hold every block within 900 ms of publish, the CLT1 cut included.

- **C data:** 26 GB a month or less per gateway in the first 60 minutes, counting all traffic both ways.

B has no pass mark. If it comes in at 1,200 ms or less, the case for holding Wave 1 is wrong and the date should be reopened that day. October 1 and 2 are spare. Host placement, timeline and commands are in the workbook, sheets Next_run, Run_nodes and Shaper_v2.

#### 6. What is estimated, and how good it is

Forecasts come from a block-by-block model of the network. I took link behavior from the R2 trace and the June field survey, then checked the model on networks with known answers. It gave 522 ms for R1 (measured 508) and 768 for R2 (751). For the live fleet, which I did not use to set it up, it gave 1,108 (August: 1,060).

| **Estimate**                     | **How good**                                                                                      | **What would change it**     |
|----------------------------------|---------------------------------------------------------------------------------------------------|------------------------------|
| Run figures on today's settings  | Good. About 10% either way. The 720-node limit could be anywhere from 650 to 800                  | Runs A and B                 |
| Run figures on the new settings  | Fair. About 25% either way. Nobody has run a core node with 40 block-feed links                   | Runs C and D                 |
| Blocks short of 15 votes         | Direction only. The model overstates this at 640 nodes                                            | Run B                        |
| Gateway data on the new settings | Fair. 20 to 22 GB, at most about 25 if links carry as many repeats as the worst in R2             | Run C, then the October bill |
| Time for gateways to rejoin      | No forecast. R3 measured 63 gateways, with short cuts helping                                     | Run C                        |
| Overage, \$8,900 a month         | Good for October. It is August use at the new price. At 2,400 on today's settings: about \$67,000 | October bill                 |

## NT-26-04\_results.xlsx

[Open the file](output/NT-26-04_results.xlsx) · Excel workbook, 302 KB

**Sheet: Read\_me**

| NT-26-04 results: the numbers behind the report |   |   |
|---|---|---|
| Runs R1 to R3, 9 to 11 September 2026. Times are milliseconds unless a heading says otherwise. |   |   |
| Sheet | What is on it | Source |
| Summary | Results and pass or fail for each criterion, by run | Formulas on T95\_by\_block and Gateway\_data |
| Handoff\_check | 11 September figures against the recount | Handoff email, same captures |
| T95\_by\_block | One row per block, with the deciding node and the arithmetic | arrivals.csv, blocks.csv, harness.log |
| Clock\_offsets | Clock error of every host, every 10 minutes | harness.log |
| R3\_restarts | How long each killed node took to come back | harness.log, arrivals.csv |
| Mesh\_links | Links inside one host against links between hosts | mesh\_links.csv, nodes.csv, trace\_r2.csv |
| Gateway\_data | Data per gateway, per run | mesh\_links.csv, NOR-2026-08 |
| Wave\_capacity | How full the peer and block-feed slots get at each wave | onboarding\_schedule\_rev6.xlsx, uledger.yaml |
| Site\_loss | Votes left after losing a site | onboarding\_schedule\_rev6.xlsx, NOR-2026-08 |
| SIM\_cost | Overage cost and block size limit | onboarding\_schedule\_rev6.xlsx |
| Model | How forecasts were made and how they compare with known results | Estimate |
| Forecasts | Every forecast quoted in the report | Estimate |
| Next\_run | Set-up, timeline and pass marks for 21 September | New |
| Run\_nodes | Node list to load for the next run | New |
| Shaper\_v2 | Corrected WAN emulation script | New, from shape\_host.sh v1.4 |
| Model\_code | Code for the model | New |
| How to trace a figure |   |   |
| 1. Find it in the table below. 2. Go to the cell. 3. Follow the formula to the per-block, per-gateway or per-node row. 4. That row names the run, block and node to look up in the capture file. |   |   |
| Measured: Summary to Gateway\_data. Arithmetic on planning data: Wave\_capacity, Site\_loss, SIM\_cost. Estimates: Model, Forecasts. |   |   |
| Blue type = typed-in input. Red fill = fails or never reached. Yellow fill = clock more than 50 ms out. |   |   |
| Figure in the report | What it says | Cell |
| 508 / 751 / 793 ms | T95 run figure, corrected | Summary row 6 |
| 99.97 / 99.96 / 99.34% | Delivery | Summary row 12 |
| 36.6 / 36.2 / 35.8 GB | Gateway data a month | Summary row 14 |
| 51% / 37% | Gateway link ends, and all links, inside one host, R2 | Mesh\_links row 63 |
| 77% | First deliveries over a same-host link | Mesh\_links row 70 |
| 398 s / 66 s | Mean time to rejoin, gateways and offices | R3\_restarts L6, L7 |
| about 720 nodes | Where today's settings cross 1,200 ms | Forecasts I34 |
| 1,460 ms | Wave 1 on today's settings | Forecasts I8 |
| 83% | Delivery at 2,400, today's settings | Forecasts L12 |
| 2,320 ms | 2,400 nodes, max\_peers 200 only | Forecasts I18 |
| about 670 ms | 2,400 nodes, new settings | Forecasts I51 |
| 1,160 / 810 ms | 2,400 nodes, CLT1 down, core all at CLT1 / spread | Forecasts I52, I53 |
| 1,050 ms | All four model inputs wrong together | Forecasts I71 |
| \$8,900 / \$67,000 | Overage a month | SIM\_cost C13, C18 |
| 100% / 114% / 131% | Peer slots used at Waves 3, 4, 5 | Wave\_capacity J14 to J16 |
| 15 of 21 | Votes a block needs | Site\_loss B6 |

**Sheet: Summary**

| Results against the plan, by run |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure here is a formula on the sheets behind it. "Corrected" means host clock error taken out. "As recorded" uses the raw clocks, as the 11 September summary did. |   |   |   |   |   |
|   | R1 | R2 | R3 | Plan limit | Where it comes from |
| Nodes | 600 | 1200 | 1200 |   | nodes.csv |
| T95 run figure, corrected | 508 | 751.1 | 792.8 | 1200 | T95\_by\_block column N. 95th percentile of 120 blocks, nearest rank: the 114th smallest |
| Median T95, corrected | 445.55 | 698.15 | 665 |   | Same column. "Not reached" ranks last |
| Blocks that never reached 95% | 0 | 0 | 3 |   | Same column. R3: b062, b063, b064 |
| T95 run figure, as recorded | 792 | 1169 | 937 |   | T95\_by\_block column O, raw clocks, all nodes in service |
| Node and block pairs in service | 72000 | 144000 | 141480 |   | T95\_by\_block column H |
| Pairs missed | 20 | 58 | 934 |   | T95\_by\_block column P. No block arrived later than its own slot |
| Delivery | 0.9997 | 0.9996 | 0.9934 | 0.995 | Pairs held / pairs in service |
| Gateway block payload, both ways, GB/mo | 34.6949 | 34.2692 | 33.922 |   | Gateway\_data |
| Gateway data in total, GB/mo | 36.5949 | 36.1692 | 35.822 | 28 | Gateway\_data. Includes 1.9 GB of other traffic from NOR-2026-08 |
| Criterion | R1 | R2 | R3 | Overall | Reading |
| A1  T95 run figure 1,200 ms or less | pass | pass | pass | pass | Passes on a testbed that was faster than the field. Does not show the real network would pass |
| A2  Delivery 99.5% or more | pass | pass | FAIL | FAIL | R3 misses by 0.16 of a point. 892 of its 934 misses are killed nodes after they restarted |
| A3  A1 and A2 both hold in R3 | n/a | n/a | FAIL | FAIL | Fails on A2 |
| A4  Gateway data within 28 GB | FAIL | FAIL | FAIL | FAIL | The fleet is over too: 36.0 GB in August |
| How R3 was counted: a restarted node is in service from its container start (T+30:00 to T+30:27), so its first counted block is b062. Counting b061 as well makes delivery 99.26%, also a fail. |   |   |   |   |   |
| Leaving out the 120 killed nodes, as the 11 September summary did, gives 35 misses and 99.97%. |   |   |   |   |   |

**Sheet: Handoff\_check**

| 11 September summary against the recount |   |   |   |   |
|---|---|---|---|---|
| Left: figures in the handoff email. Right: the same quantity recomputed here from the same captures. |   |   |   |   |
| Statement on 11 September | Handoff | Recomputed the same way | Correct figure | What changed |
| R1 T95 run figure | 792 | 792 | 508 | h04 clock was 348 to 384 ms fast. Blocks proposed on other hosts looked late on h04, and the whole network looked late for blocks h04 proposed |
| R2 T95 run figure | 1169 | 1169 | 751.1 | h07 and h12 fast by 398 to 652 ms, h16 slow by about 300 ms |
| R3 T95 run figure | 880 | 880 | 792.8 | Killed nodes left out, and h07 and h16 clocks off. As recorded with every node counted: 937 |
| R3 delivery | 1 | 0.9997 | 0.9934 | Killed nodes left out. Plan section 5 counts a node from the moment its container starts |
| R2 gateway data, GB/mo | 17.3 | 17.3467 | 36.1692 | Counted received payload only. The contract counts all data, both ways |
| R2 mean links per node | 6.8 | 6.8067 | 4.2733 | Right figure is links that cross between hosts. 37% of R2 links were inside one host |
| "No gateway is under 5" | true | true | 681 of 720 under 5 | Counting only links the field could have |

**Sheet: T95\_by\_block**

| T95 for each of the 360 blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T95 corrected = (arrival at the deciding node - that host's clock error) - (publish time - proposer host's clock error). Column N is that formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deciding node: the node whose arrival brings the count to 95% of nodes in service, after clock correction. Its recorded arrival is the cell in arrivals.csv for that run, node and block. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clock errors come from sheet Clock\_offsets (positive = host clock fast). In service follows plan section 5, with container start and stop times from harness.log. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Block | T+ min | Proposer | Proposer host | Publish (recorded) | Proposer clock error | Nodes in service | Nodes needed (95%) | Nodes that got it | Deciding node | Arrival (recorded) | Its clock error | T95 corrected | T95 as recorded | Missed (in service) |
| R1 | b001 | 0 | n0037 | h07 | 60 | -1.2 | 600 | 570 | 600 | n0583 | 525 | -1.5 | 465.3 | 776 | 0 |
| R1 | b002 | 0.5 | n0199 | h03 | 23 | -1.5 | 600 | 570 | 600 | n0323 | 521 | -1.2 | 497.7 | 802 | 0 |
| R1 | b003 | 1 | n0022 | h06 | 45 | -0.2 | 600 | 570 | 600 | n0038 | 460 | 1.6 | 413.2 | 700 | 0 |
| R1 | b004 | 1.5 | n0012 | h02 | 32 | -0.8 | 600 | 570 | 600 | n0232 | 489 | -1.5 | 457.7 | 761 | 0 |
| R1 | b005 | 2 | n0116 | h01 | 40 | -0.5 | 600 | 570 | 600 | n0006 | 517 | 1.6 | 474.9 | 720 | 0 |
| R1 | b006 | 2.5 | n0120 | h10 | 62 | -1.5 | 600 | 570 | 600 | n0310 | 496 | -0.2 | 432.7 | 710 | 0 |
| R1 | b007 | 3 | n0265 | h04 | 59 | 382.2 | 600 | 570 | 599 | n0006 | 139 | 1.6 | 460.6 | 305 | 1 |
| R1 | b008 | 3.5 | n0030 | h09 | 36 | 2.4 | 600 | 570 | 599 | n0529 | 464 | 1.6 | 428.8 | 707 | 1 |
| R1 | b009 | 4 | n0203 | h03 | 52 | -1.5 | 600 | 570 | 599 | n0583 | 447 | -1.5 | 395 | 692 | 1 |
| R1 | b010 | 4.5 | n0030 | h09 | 52 | 2.4 | 600 | 570 | 599 | n0061 | 493 | -1.5 | 444.9 | 736 | 1 |
| R1 | b011 | 5 | n0112 | h06 | 24 | -0.2 | 600 | 570 | 600 | n0130 | 543 | -1.2 | 520 | 704 | 0 |
| R1 | b012 | 5.5 | n0091 | h04 | 49 | 380.7 | 600 | 570 | 600 | n0125 | 112 | 1.6 | 442.1 | 201 | 0 |
| R1 | b013 | 6 | n0208 | h05 | 50 | 1.6 | 600 | 570 | 600 | n0566 | 483 | -1.5 | 436.1 | 734 | 0 |
| R1 | b014 | 6.5 | n0022 | h06 | 61 | -0.2 | 600 | 570 | 600 | n0485 | 461 | 1.6 | 398.2 | 670 | 0 |
| R1 | b015 | 7 | n0012 | h02 | 52 | -0.8 | 600 | 570 | 600 | n0246 | 528 | -1.5 | 476.7 | 788 | 0 |
| R1 | b016 | 7.5 | n0176 | h04 | 23 | 379.5 | 600 | 570 | 600 | n0581 | 50 | 1.6 | 404.9 | 337 | 0 |
| R1 | b017 | 8 | n0116 | h01 | 36 | -0.5 | 600 | 570 | 600 | n0513 | 512 | -1.5 | 477 | 692 | 0 |
| R1 | b018 | 8.5 | n0091 | h04 | 41 | 378.9 | 600 | 570 | 600 | n0421 | 103 | 1.6 | 439.3 | 244 | 0 |
| R1 | b019 | 9 | n0012 | h02 | 57 | -0.8 | 600 | 570 | 600 | n0060 | 546 | 1.6 | 486.6 | 799 | 0 |
| R1 | b020 | 9.5 | n0118 | h05 | 41 | 1.6 | 600 | 570 | 600 | n0315 | 451 | -0.8 | 412.4 | 676 | 0 |
| R1 | b021 | 10 | n0108 | h10 | 21 | -1.5 | 600 | 570 | 600 | n0440 | 884 | 378 | 483.5 | 708 | 0 |
| R1 | b022 | 10.5 | n0265 | h04 | 28 | 377.7 | 600 | 570 | 600 | n0141 | 78 | -0.8 | 428.5 | 209 | 0 |
| R1 | b023 | 11 | n0118 | h05 | 52 | 1.6 | 600 | 570 | 600 | n0334 | 483 | 1.6 | 431 | 712 | 0 |
| R1 | b024 | 11.5 | n0142 | h04 | 45 | 377.1 | 600 | 570 | 600 | n0322 | 152 | -1.5 | 485.6 | 400 | 0 |
| R1 | b025 | 12 | n0138 | h07 | 47 | -1.2 | 600 | 570 | 598 | n0213 | 530 | 1.6 | 480.2 | 811 | 2 |
| R1 | b026 | 12.5 | n0012 | h02 | 31 | -0.8 | 600 | 570 | 598 | n0008 | 526 | -1.2 | 495.4 | 765 | 2 |
| R1 | b027 | 13 | n0022 | h06 | 44 | -0.2 | 600 | 570 | 599 | n0039 | 468 | -1.2 | 425 | 713 | 1 |
| R1 | b028 | 13.5 | n0138 | h07 | 35 | -1.2 | 600 | 570 | 600 | n0206 | 506 | -0.2 | 470 | 786 | 0 |
| R1 | b029 | 14 | n0112 | h06 | 50 | -0.2 | 600 | 570 | 600 | n0564 | 557 | -1.2 | 508 | 689 | 0 |
| R1 | b030 | 14.5 | n0179 | h08 | 47 | 1.6 | 600 | 570 | 600 | n0486 | 513 | -1.5 | 469.1 | 734 | 0 |
| R1 | b031 | 15 | n0037 | h07 | 38 | -1.2 | 600 | 570 | 600 | n0307 | 886 | 375 | 471.8 | 766 | 0 |
| R1 | b032 | 15.5 | n0022 | h06 | 39 | -0.2 | 600 | 570 | 600 | n0485 | 450 | 1.6 | 409.2 | 707 | 0 |
| R1 | b033 | 16 | n0199 | h03 | 35 | -1.5 | 600 | 570 | 600 | n0165 | 924 | 374.4 | 513.1 | 803 | 0 |
| R1 | b034 | 16.5 | n0247 | h09 | 40 | 2.4 | 600 | 570 | 599 | n0174 | 492 | 1.6 | 452.8 | 716 | 1 |
| R1 | b035 | 17 | n0112 | h06 | 23 | -0.2 | 600 | 570 | 599 | n0181 | 519 | -1.5 | 497.3 | 674 | 1 |
| R1 | b036 | 17.5 | n0179 | h08 | 36 | 1.6 | 600 | 570 | 599 | n0202 | 853 | 373.5 | 445.1 | 745 | 1 |
| R1 | b037 | 18 | n0030 | h09 | 34 | 2.4 | 600 | 570 | 600 | n0310 | 416 | -0.2 | 384.6 | 621 | 0 |
| R1 | b038 | 18.5 | n0265 | h04 | 50 | 372.9 | 600 | 570 | 600 | n0206 | 195 | -0.2 | 518.1 | 299 | 0 |
| R1 | b039 | 19 | n0199 | h03 | 35 | -1.5 | 600 | 570 | 600 | n0128 | 910 | 372.6 | 500.9 | 797 | 0 |
| R1 | b040 | 19.5 | n0142 | h04 | 58 | 372.3 | 600 | 570 | 600 | n0554 | 147 | 2.4 | 458.9 | 393 | 0 |
| R1 | b041 | 20 | n0208 | h05 | 53 | 1.6 | 600 | 570 | 600 | n0112 | 482 | -0.2 | 430.8 | 689 | 0 |
| R1 | b042 | 20.5 | n0022 | h06 | 57 | -0.2 | 600 | 570 | 600 | n0265 | 862 | 371.7 | 433.1 | 715 | 0 |
| R1 | b043 | 21 | n0247 | h09 | 57 | 2.4 | 600 | 570 | 600 | n0555 | 467 | -0.8 | 413.2 | 648 | 0 |
| R1 | b044 | 21.5 | n0120 | h10 | 30 | -1.5 | 600 | 570 | 600 | n0183 | 473 | -0.2 | 441.7 | 649 | 0 |
| R1 | b045 | 22 | n0037 | h07 | 40 | -1.2 | 600 | 570 | 600 | n0002 | 877 | 370.8 | 465 | 750 | 0 |
| R1 | b046 | 22.5 | n0247 | h09 | 42 | 2.4 | 600 | 570 | 600 | n0073 | 462 | -0.5 | 422.9 | 715 | 0 |
| R1 | b047 | 23 | n0121 | h01 | 43 | -0.5 | 600 | 570 | 600 | n0422 | 449 | 1.6 | 403.9 | 673 | 0 |
| R1 | b048 | 23.5 | n0118 | h05 | 41 | 1.6 | 600 | 570 | 600 | n0579 | 825 | 369.9 | 415.7 | 698 | 0 |
| R1 | b049 | 24 | n0121 | h01 | 19 | -0.5 | 600 | 570 | 600 | n0075 | 424 | -1.5 | 406 | 675 | 0 |
| R1 | b050 | 24.5 | n0030 | h09 | 34 | 2.4 | 600 | 570 | 600 | n0323 | 454 | -1.2 | 423.6 | 685 | 0 |
| R1 | b051 | 25 | n0179 | h08 | 42 | 1.6 | 600 | 570 | 600 | n0595 | 528 | -1.5 | 489.1 | 758 | 0 |
| R1 | b052 | 25.5 | n0142 | h04 | 51 | 368.7 | 600 | 570 | 600 | n0232 | 135 | -1.5 | 454.2 | 365 | 0 |
| R1 | b053 | 26 | n0138 | h07 | 55 | -1.2 | 600 | 570 | 600 | n0167 | 519 | -1.5 | 464.3 | 737 | 0 |
| R1 | b054 | 26.5 | n0179 | h08 | 31 | 1.6 | 600 | 570 | 600 | n0167 | 506 | -1.5 | 478.1 | 753 | 0 |
| R1 | b055 | 27 | n0208 | h05 | 54 | 1.6 | 600 | 570 | 600 | n0167 | 476 | -1.5 | 425.1 | 702 | 0 |

… (305 more rows in the original file)

**Sheet: Clock\_offsets**

| Host clock error from chronyc tracking (ms, positive = fast) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings from harness.log, "System time" field, every 10 minutes. The error between readings is the straight line through them (columns K and L). |   |   |   |   |   |   |   |   |   |   |   |
| R2 h12: chrony restarted at T+33:58.9 and stepped the clock by -628.1 ms. The line covers the four readings before the step. After it the error is +0.3 ms. |   |   |   |   |   |   |   |   |   |   |   |
| Plan section 4 relied on chrony holding the hosts together. Four hosts were not held: h04 in R1; h07, h12 and h16 in R2; h07 and h16 in R3. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Host | T+0 | T+10 | T+20 | T+30 | T+40 | T+50 | T+60 | Largest error | Error at T+0 (line) | Change per min |
| R1 | h01 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | 0.5 | -0.5 | 0 |
| R1 | h02 | -0.8 | -0.8 | -0.8 | -0.8 | -0.8 | -0.8 | -0.8 | 0.8 | -0.8 | 0 |
| R1 | h03 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | 1.5 | -1.5 | 0 |
| R1 | h04 | 383.9 | 377.9 | 371.9 | 365.9 | 359.9 | 353.9 | 347.9 | 383.9 | 383.9 | -0.6 |
| R1 | h05 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 0 |
| R1 | h06 | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | 0.2 | -0.2 | 0 |
| R1 | h07 | -1.2 | -1.2 | -1.2 | -1.2 | -1.2 | -1.2 | -1.2 | 1.2 | -1.2 | 0 |
| R1 | h08 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 0 |
| R1 | h09 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 2.4 | 0 |
| R1 | h10 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | -1.5 | 1.5 | -1.5 | 0 |
| R2 | h01 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | -0.3 | 0.3 | -0.3 | 0 |
| R2 | h02 | -0.9 | -0.9 | -0.9 | -0.9 | -0.9 | -0.9 | -0.9 | 0.9 | -0.9 | 0 |
| R2 | h03 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | -1.1 | 1.1 | -1.1 | 0 |
| R2 | h04 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0 |
| R2 | h05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R2 | h06 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0 |
| R2 | h07 | 445.8 | 437.8 | 429.8 | 421.8 | 413.8 | 405.8 | 397.8 | 445.8 | 445.8 | -0.8 |
| R2 | h08 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 1.6 | 0 |
| R2 | h09 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 0 |
| R2 | h10 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0 |
| R2 | h11 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0 |
| R2 | h12 | 651.9 | 644.9 | 637.9 | 630.9 | 0.3 | 0.3 | 0.3 | 651.9 | 651.9 | -0.7 |
| R2 | h13 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | 0.7 | -0.7 | 0 |
| R2 | h14 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0 |
| R2 | h15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R2 | h16 | -311.9 | -306.9 | -301.9 | -296.9 | -291.9 | -286.9 | -281.9 | 311.9 | -311.9 | 0.5 |
| R2 | h17 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0 |
| R2 | h18 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0 |
| R2 | h19 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | 0.7 | -0.7 | 0 |
| R2 | h20 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 0 |
| R3 | h01 | -2.9 | -2.9 | -2.9 | -2.9 | -2.9 | -2.9 | -2.9 | 2.9 | -2.9 | 0 |
| R3 | h02 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0 |
| R3 | h03 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 1.9 | 0 |
| R3 | h04 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 0 |
| R3 | h05 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | -0.7 | 0.7 | -0.7 | 0 |
| R3 | h06 | -1.7 | -1.7 | -1.7 | -1.7 | -1.7 | -1.7 | -1.7 | 1.7 | -1.7 | 0 |
| R3 | h07 | 360.8 | 352.8 | 344.8 | 336.8 | 328.8 | 320.8 | 312.8 | 360.8 | 360.8 | -0.8 |
| R3 | h08 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0 |
| R3 | h09 | -0.4 | -0.4 | -0.4 | -0.4 | -0.4 | -0.4 | -0.4 | 0.4 | -0.4 | 0 |
| R3 | h10 | -2.1 | -2.1 | -2.1 | -2.1 | -2.1 | -2.1 | -2.1 | 2.1 | -2.1 | 0 |
| R3 | h11 | -0.6 | -0.6 | -0.6 | -0.6 | -0.6 | -0.6 | -0.6 | 0.6 | -0.6 | 0 |
| R3 | h12 | 2.7 | 2.7 | 2.7 | 2.7 | 2.7 | 2.7 | 2.7 | 2.7 | 2.7 | 0 |
| R3 | h13 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 1.8 | 0 |
| R3 | h14 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 1.1 | 0 |
| R3 | h15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R3 | h16 | -267.9 | -262.9 | -257.9 | -252.9 | -247.9 | -242.9 | -237.9 | 267.9 | -267.9 | 0.5 |
| R3 | h17 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0 |
| R3 | h18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| R3 | h19 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | -0.5 | 0.5 | -0.5 | 0 |
| R3 | h20 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0 |
| Checks on the correction |   |   |   |   |   |   |   |   |   |   |   |
| Run |   | Arrivals recorded | Earlier than publish, as recorded | Earlier than publish, corrected |   |   |   |   |   |   |   |
| R1 |   | 71980 | 7582 | 0 |   |   |   |   |   |   |   |
| R2 |   | 143942 | 4485 | 0 |   |   |   |   |   |   |   |
| R3 |   | 140546 | 994 | 0 |   |   |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: R3\_restarts**

| R3: the 120 nodes that were killed and restarted |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stop and start times from harness.log. First block: first non-blank arrival after the start, arrivals.csv. These nodes were left out of the 11 September R3 row. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Class | Host | Killed, s from T+0 | Started, s from T+0 | First block held after start | Seconds from start to that block's slot | Blocks missed after start | Class | Nodes | Mean s | Median s | Longest s | Blocks missed |
| n0382 | core | h07 | 1184.95 | 1801.31 | b062 | 28.691 | 0 | core | 6 | 48.4398 | 45.364 | 74.676 | 7 |
| n0423 | core | h08 | 1194.3 | 1826.84 | b063 | 33.163 | 1 | gateway | 63 | 397.896 | 376.213 | 809.644 | 803 |
| n0563 | core | h11 | 1188.24 | 1812.71 | b063 | 47.287 | 1 | office | 51 | 65.9898 | 66.015 | 99.887 | 82 |
| n0594 | core | h08 | 1189.33 | 1815.32 | b064 | 74.676 | 2 |   |   |   |   |   |   |
| n0628 | core | h20 | 1187.18 | 1826.62 | b064 | 63.381 | 2 |   |   |   |   |   |   |
| n0926 | core | h20 | 1195.02 | 1816.56 | b063 | 43.441 | 1 |   |   |   |   |   |   |
| n0017 | gateway | h10 | 1193.69 | 1806.26 | b078 | 503.743 | 16 |   |   |   |   |   |   |
| n0023 | gateway | h11 | 1196.63 | 1813.37 | b071 | 286.635 | 9 |   |   |   |   |   |   |
| n0110 | gateway | h15 | 1186.02 | 1817.94 | b072 | 312.06 | 10 |   |   |   |   |   |   |
| n0111 | gateway | h15 | 1185.4 | 1824.12 | b072 | 305.878 | 10 |   |   |   |   |   |   |
| n0123 | gateway | h16 | 1191.55 | 1807.57 | b078 | 502.431 | 16 |   |   |   |   |   |   |
| n0132 | gateway | h20 | 1194.45 | 1814.38 | b064 | 75.619 | 2 |   |   |   |   |   |   |
| n0210 | gateway | h09 | 1184.76 | 1812.85 | b068 | 197.146 | 6 |   |   |   |   |   |   |
| n0226 | gateway | h10 | 1192.71 | 1804.27 | b076 | 445.731 | 14 |   |   |   |   |   |   |
| n0241 | gateway | h13 | 1197.31 | 1801.88 | b068 | 208.12 | 6 |   |   |   |   |   |   |
| n0254 | gateway | h08 | 1197.07 | 1826.62 | b072 | 303.375 | 10 |   |   |   |   |   |   |
| n0268 | gateway | h20 | 1197.07 | 1802.11 | b087 | 777.889 | 25 |   |   |   |   |   |   |
| n0288 | gateway | h03 | 1185.49 | 1807.74 | b082 | 622.259 | 20 |   |   |   |   |   |   |
| n0377 | gateway | h03 | 1187.09 | 1802.05 | b070 | 267.953 | 8 |   |   |   |   |   |   |
| n0392 | gateway | h20 | 1188.53 | 1814.75 | b083 | 645.247 | 21 |   |   |   |   |   |   |
| n0395 | gateway | h02 | 1196.78 | 1812.91 | b069 | 227.092 | 7 |   |   |   |   |   |   |
| n0531 | gateway | h20 | 1195.63 | 1824.94 | b078 | 485.058 | 16 |   |   |   |   |   |   |
| n0553 | gateway | h18 | 1186.65 | 1825.57 | b077 | 454.43 | 15 |   |   |   |   |   |   |
| n0576 | gateway | h11 | 1190.33 | 1808.26 | b078 | 501.743 | 16 |   |   |   |   |   |   |
| n0609 | gateway | h09 | 1189.2 | 1810.3 | b068 | 199.7 | 6 |   |   |   |   |   |   |
| n0630 | gateway | h09 | 1185.63 | 1801.36 | b067 | 178.64 | 5 |   |   |   |   |   |   |
| n0634 | gateway | h03 | 1186.59 | 1811.27 | b064 | 78.735 | 2 |   |   |   |   |   |   |
| n0646 | gateway | h11 | 1195.48 | 1804.84 | b068 | 205.164 | 6 |   |   |   |   |   |   |
| n0670 | gateway | h05 | 1190.96 | 1823.12 | b078 | 486.875 | 16 |   |   |   |   |   |   |
| n0678 | gateway | h02 | 1195.76 | 1800.71 | b077 | 479.287 | 15 |   |   |   |   |   |   |
| n0695 | gateway | h08 | 1188.47 | 1817.04 | b075 | 402.961 | 13 |   |   |   |   |   |   |
| n0701 | gateway | h02 | 1195.89 | 1814.84 | b066 | 135.156 | 4 |   |   |   |   |   |   |
| n0737 | gateway | h12 | 1187.87 | 1825.35 | b067 | 154.654 | 5 |   |   |   |   |   |   |
| n0744 | gateway | h11 | 1186.3 | 1804.57 | b067 | 175.427 | 5 |   |   |   |   |   |   |
| n0746 | gateway | h10 | 1196.38 | 1824.3 | b073 | 335.701 | 11 |   |   |   |   |   |   |
| n0753 | gateway | h11 | 1192.15 | 1820.11 | b070 | 249.894 | 8 |   |   |   |   |   |   |
| n0763 | gateway | h04 | 1192.51 | 1805.01 | b070 | 264.995 | 8 |   |   |   |   |   |   |
| n0767 | gateway | h19 | 1194.6 | 1806.85 | b073 | 353.146 | 11 |   |   |   |   |   |   |
| n0782 | gateway | h02 | 1188.28 | 1804.73 | b085 | 715.27 | 23 |   |   |   |   |   |   |
| n0784 | gateway | h06 | 1190.77 | 1809.89 | b082 | 620.112 | 20 |   |   |   |   |   |   |
| n0787 | gateway | h13 | 1195.98 | 1823.84 | b069 | 216.158 | 7 |   |   |   |   |   |   |
| n0793 | gateway | h02 | 1193.31 | 1800.88 | b082 | 629.119 | 20 |   |   |   |   |   |   |
| n0794 | gateway | h17 | 1189.46 | 1805.57 | b083 | 654.431 | 21 |   |   |   |   |   |   |
| n0826 | gateway | h18 | 1189.85 | 1804.35 | b072 | 325.648 | 10 |   |   |   |   |   |   |
| n0831 | gateway | h17 | 1195.42 | 1807.06 | b076 | 442.939 | 14 |   |   |   |   |   |   |
| n0833 | gateway | h14 | 1187.86 | 1808.13 | b064 | 81.872 | 5 |   |   |   |   |   |   |
| n0841 | gateway | h16 | 1192.03 | 1801.86 | b066 | 148.136 | 4 |   |   |   |   |   |   |
| n0854 | gateway | h06 | 1187.82 | 1823.57 | b082 | 606.433 | 20 |   |   |   |   |   |   |
| n0865 | gateway | h12 | 1191.75 | 1825.68 | b071 | 274.319 | 9 |   |   |   |   |   |   |
| n0869 | gateway | h16 | 1186.69 | 1813.16 | b077 | 466.838 | 15 |   |   |   |   |   |   |
| n0883 | gateway | h14 | 1193.45 | 1819.49 | b079 | 520.505 | 17 |   |   |   |   |   |   |
| n0952 | gateway | h09 | 1187.58 | 1818.16 | b088 | 791.836 | 26 |   |   |   |   |   |   |
| n0958 | gateway | h10 | 1195.29 | 1825 | b068 | 184.997 | 6 |   |   |   |   |   |   |
| n0959 | gateway | h08 | 1186.34 | 1801.59 | b072 | 328.411 | 10 |   |   |   |   |   |   |
| n0961 | gateway | h19 | 1193.96 | 1825.29 | b080 | 544.71 | 18 |   |   |   |   |   |   |
| n0962 | gateway | h08 | 1188.84 | 1822.75 | b082 | 607.246 | 20 |   |   |   |   |   |   |
| n0964 | gateway | h02 | 1192.31 | 1813.79 | b074 | 376.213 | 12 |   |   |   |   |   |   |

… (63 more rows in the original file)

**Sheet: Mesh\_links**

| Mesh links, same host against different hosts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From mesh\_links.csv, host from nodes.csv. A link between two containers on one host never crosses eth0, so shape\_host.sh v1.4 gives it no delay, no rate limit and no carrier NAT. |   |   |   |   |   |   |   |   |
| Profile round trip = 2 x (access + region + access) from shape\_host.sh. |   |   |   |   |   |   |   |   |
| Run | T+ min | One end | Other end | Same host? | Links | Median round trip, measured | Median round trip, profile | Copies per block on a link |
| R1 | 60 | core | core | no | 18 | 8.205 | 8 | 1.1429 |
| R1 | 60 | core | core | yes | 5 | 0.28 | 8 | 1.0822 |
| R1 | 60 | core | gateway | no | 116 | 102.62 | 102 | 1.2381 |
| R1 | 60 | core | gateway | yes | 60 | 0.3 | 102 | 1.1079 |
| R1 | 60 | core | office | no | 159 | 26.85 | 28 | 1.1751 |
| R1 | 60 | core | office | yes | 58 | 0.29 | 26 | 1.0725 |
| R1 | 60 | gateway | gateway | yes | 163 | 0.3 | 192 | 1.1245 |
| R1 | 60 | office | gateway | no | 544 | 117.03 | 116 | 1.2018 |
| R1 | 60 | office | gateway | yes | 348 | 0.29 | 116 | 1.0846 |
| R1 | 60 | office | office | no | 385 | 40.31 | 40 | 1.1782 |
| R1 | 60 | office | office | yes | 118 | 0.285 | 40 | 1.0554 |
| R2 | 60 | core | core | no | 14 | 10.815 | 11 | 1.1119 |
| R2 | 60 | core | core | yes | 5 | 0.27 | 8 | 1.085 |
| R2 | 60 | core | gateway | no | 370 | 102.775 | 103 | 1.2145 |
| R2 | 60 | core | gateway | yes | 132 | 0.29 | 104 | 1.0886 |
| R2 | 60 | core | office | no | 140 | 27.3 | 28 | 1.131 |
| R2 | 60 | core | office | yes | 24 | 0.275 | 28 | 1.0745 |
| R2 | 60 | gateway | gateway | yes | 719 | 0.29 | 192 | 1.0999 |
| R2 | 60 | office | gateway | no | 1659 | 116.69 | 116 | 1.1971 |
| R2 | 60 | office | gateway | yes | 576 | 0.29 | 116 | 1.0737 |
| R2 | 60 | office | office | no | 381 | 41.13 | 40 | 1.1553 |
| R2 | 60 | office | office | yes | 64 | 0.28 | 42 | 1.0441 |
| R3 | 20 | core | core | no | 13 | 8.12 | 8 | 1.1043 |
| R3 | 20 | core | core | yes | 2 | 0.3 | 11 | 1.0406 |
| R3 | 20 | core | gateway | no | 346 | 102.4 | 104 | 1.2239 |
| R3 | 20 | core | gateway | yes | 105 | 0.29 | 104 | 1.1019 |
| R3 | 20 | core | office | no | 140 | 26.99 | 28 | 1.142 |
| R3 | 20 | core | office | yes | 35 | 0.28 | 28 | 1.0639 |
| R3 | 20 | gateway | gateway | yes | 688 | 0.3 | 192 | 1.1011 |
| R3 | 20 | office | gateway | no | 1765 | 117.71 | 116 | 1.2019 |
| R3 | 20 | office | gateway | yes | 557 | 0.29 | 116 | 1.0727 |
| R3 | 20 | office | office | no | 349 | 40.46 | 40 | 1.1581 |
| R3 | 20 | office | office | yes | 62 | 0.27 | 40 | 1.0375 |
| R3 | 30 | core | core | no | 14 | 8.26 | 8 | 1.0519 |
| R3 | 30 | core | gateway | no | 321 | 102.28 | 104 | 1.1992 |
| R3 | 30 | core | gateway | yes | 95 | 0.3 | 104 | 1.0836 |
| R3 | 30 | core | office | no | 128 | 26.99 | 27 | 1.1211 |
| R3 | 30 | core | office | yes | 31 | 0.29 | 28 | 1.0686 |
| R3 | 30 | gateway | gateway | yes | 637 | 0.29 | 192 | 1.0926 |
| R3 | 30 | office | gateway | no | 1557 | 117.53 | 116 | 1.1907 |
| R3 | 30 | office | gateway | yes | 511 | 0.29 | 116 | 1.0657 |
| R3 | 30 | office | office | no | 257 | 40.78 | 40 | 1.1534 |
| R3 | 30 | office | office | yes | 51 | 0.27 | 40 | 1.0459 |
| R3 | 60 | core | core | no | 16 | 8.12 | 8 | 1.1145 |
| R3 | 60 | core | core | yes | 4 | 0.345 | 8 | 1.0205 |
| R3 | 60 | core | gateway | no | 354 | 102.255 | 104 | 1.1877 |
| R3 | 60 | core | gateway | yes | 115 | 0.29 | 102 | 1.0706 |
| R3 | 60 | core | office | no | 172 | 26.945 | 26 | 1.1333 |
| R3 | 60 | core | office | yes | 46 | 0.29 | 28 | 1.0509 |
| R3 | 60 | gateway | gateway | yes | 736 | 0.29 | 192 | 1.07 |
| R3 | 60 | office | gateway | no | 1741 | 117.56 | 116 | 1.1681 |
| R3 | 60 | office | gateway | yes | 632 | 0.29 | 116 | 1.0471 |
| R3 | 60 | office | office | no | 396 | 40.205 | 40 | 1.1443 |
| R3 | 60 | office | office | yes | 110 | 0.27 | 42 | 1.0186 |
| Run | T+ min | All links | Same-host links | Share same host | Gateway to gateway links | Gateway link ends on the same host | Gateways under 5 links to other hosts | Gateways under 5 links, all |
| R1 | 60 | 1974 | 752 | 0.381 | 163 | 0.5265 | 231 | 0 |

… (24 more rows in the original file)

**Sheet: Gateway\_data**

| Gateway data, scaled to a 30-day month |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Block payload bytes per gateway from mesh\_links.csv, both directions, summed over the snapshots of the run (each run is 1 hour, so x 720). |   |   |   |   |   |   |   |   |   |   |
| The captures hold block payload only. Votes, telemetry, peer gossip and management come from NOR-2026-08 section 3: 1.9 GB per SIM. |   |   |   |   |   |   |   |   |   |   |
| The contract counts total data (onboarding schedule, sheet Connectivity). The 11 September figure counted received payload only. |   |   |   |   |   |   |   |   |   |   |
| Run | Gateway | Received, bytes | Sent, bytes | Received, GB/mo | Sent, GB/mo | Both, GB/mo | Mean per gateway, GB a month | R1 | R2 | R3 |
| R1 | n0002 | 36612102 | 14301233 | 26.3607 | 10.2969 | 36.6576 | Block payload received | 18.0505 | 17.3467 | 17.6334 |
| R1 | n0003 | 22666796 | 19427565 | 16.3201 | 13.9878 | 30.3079 | Block payload sent | 16.6444 | 16.9224 | 16.2887 |
| R1 | n0005 | 33532842 | 16509961 | 24.1436 | 11.8872 | 36.0308 | Everything else (NOR-2026-08) | 1.9 | 1.9 | 1.9 |
| R1 | n0006 | 31178250 | 18650899 | 22.4483 | 13.4286 | 35.877 | Total | 36.5949 | 36.1692 | 35.822 |
| R1 | n0013 | 27595544 | 21627748 | 19.8688 | 15.572 | 35.4408 | Allowance from 1 October | 28 | 28 | 28 |
| R1 | n0014 | 28830008 | 11795765 | 20.7576 | 8.493 | 29.2506 | Over (+) or under (-) | 8.5949 | 8.1692 | 7.822 |
| R1 | n0015 | 12922354 | 25693754 | 9.3041 | 18.4995 | 27.8036 |   |   |   |   |
| R1 | n0017 | 19884523 | 21022419 | 14.3169 | 15.1361 | 29.453 | Production check, August 2026 |   |   |   |
| R1 | n0019 | 33568402 | 9524047 | 24.1692 | 6.8573 | 31.0266 | Total per SIM (NOR-2026-08) | 36 |   |   |
| R1 | n0021 | 28966384 | 21355133 | 20.8558 | 15.3757 | 36.2315 |   |   |   |   |
| R1 | n0023 | 13885106 | 25053089 | 9.9973 | 18.0382 | 28.0355 |   |   |   |   |
| R1 | n0025 | 33695509 | 16036176 | 24.2608 | 11.546 | 35.8068 |   |   |   |   |
| R1 | n0026 | 24536464 | 17797982 | 17.6663 | 12.8145 | 30.4808 |   |   |   |   |
| R1 | n0027 | 19630018 | 22143886 | 14.1336 | 15.9436 | 30.0772 |   |   |   |   |
| R1 | n0028 | 28080764 | 29615963 | 20.2182 | 21.3235 | 41.5416 |   |   |   |   |
| R1 | n0029 | 19144106 | 30305791 | 13.7838 | 21.8202 | 35.6039 |   |   |   |   |
| R1 | n0031 | 22014072 | 36116945 | 15.8501 | 26.0042 | 41.8543 |   |   |   |   |
| R1 | n0032 | 30968751 | 19996505 | 22.2975 | 14.3975 | 36.695 |   |   |   |   |
| R1 | n0035 | 20868740 | 20496694 | 15.0255 | 14.7576 | 29.7831 |   |   |   |   |
| R1 | n0038 | 32579199 | 26115018 | 23.457 | 18.8028 | 42.2598 |   |   |   |   |
| R1 | n0039 | 33767351 | 24167083 | 24.3125 | 17.4003 | 41.7128 |   |   |   |   |
| R1 | n0041 | 17973955 | 23875141 | 12.9412 | 17.1901 | 30.1313 |   |   |   |   |
| R1 | n0042 | 29164582 | 21095352 | 20.9985 | 15.1887 | 36.1872 |   |   |   |   |
| R1 | n0044 | 31020948 | 34465643 | 22.3351 | 24.8153 | 47.1503 |   |   |   |   |
| R1 | n0047 | 27435601 | 14178759 | 19.7536 | 10.2087 | 29.9623 |   |   |   |   |
| R1 | n0048 | 18365760 | 30823167 | 13.2233 | 22.1927 | 35.416 |   |   |   |   |
| R1 | n0055 | 27787733 | 14467518 | 20.0072 | 10.4166 | 30.4238 |   |   |   |   |
| R1 | n0061 | 31697182 | 18244221 | 22.822 | 13.1358 | 35.9578 |   |   |   |   |
| R1 | n0062 | 24188573 | 24882851 | 17.4158 | 17.9157 | 35.3314 |   |   |   |   |
| R1 | n0065 | 25708566 | 15105395 | 18.5102 | 10.8759 | 29.3861 |   |   |   |   |
| R1 | n0066 | 37562309 | 12955817 | 27.0449 | 9.3282 | 36.3731 |   |   |   |   |
| R1 | n0067 | 21991735 | 28186049 | 15.834 | 20.294 | 36.128 |   |   |   |   |
| R1 | n0068 | 39274229 | 36249172 | 28.2774 | 26.0994 | 54.3768 |   |   |   |   |
| R1 | n0072 | 19822570 | 29461487 | 14.2723 | 21.2123 | 35.4845 |   |   |   |   |
| R1 | n0075 | 29591125 | 20471258 | 21.3056 | 14.7393 | 36.0449 |   |   |   |   |
| R1 | n0080 | 28901998 | 28810012 | 20.8094 | 20.7432 | 41.5526 |   |   |   |   |
| R1 | n0081 | 14663560 | 31945096 | 10.5578 | 23.0005 | 33.5582 |   |   |   |   |
| R1 | n0083 | 25626344 | 16020366 | 18.451 | 11.5347 | 29.9856 |   |   |   |   |
| R1 | n0084 | 18330797 | 31282061 | 13.1982 | 22.5231 | 35.7213 |   |   |   |   |
| R1 | n0085 | 23859041 | 24731926 | 17.1785 | 17.807 | 34.9855 |   |   |   |   |
| R1 | n0087 | 13932687 | 26231719 | 10.0315 | 18.8868 | 28.9184 |   |   |   |   |
| R1 | n0088 | 25822281 | 23960827 | 18.592 | 17.2518 | 35.8438 |   |   |   |   |
| R1 | n0089 | 23576695 | 17860943 | 16.9752 | 12.8599 | 29.8351 |   |   |   |   |
| R1 | n0090 | 28050988 | 23946736 | 20.1967 | 17.2416 | 37.4384 |   |   |   |   |
| R1 | n0092 | 28056713 | 22128150 | 20.2008 | 15.9323 | 36.1331 |   |   |   |   |
| R1 | n0094 | 25469772 | 16686343 | 18.3382 | 12.0142 | 30.3524 |   |   |   |   |
| R1 | n0098 | 20481905 | 21067924 | 14.747 | 15.1689 | 29.9159 |   |   |   |   |
| R1 | n0100 | 29877707 | 12340388 | 21.5119 | 8.8851 | 30.397 |   |   |   |   |
| R1 | n0101 | 17103300 | 30507684 | 12.3144 | 21.9655 | 34.2799 |   |   |   |   |
| R1 | n0102 | 15136187 | 25392631 | 10.8981 | 18.2827 | 29.1807 |   |   |   |   |
| R1 | n0103 | 28245151 | 22754053 | 20.3365 | 16.3829 | 36.7194 |   |   |   |   |
| R1 | n0106 | 27636771 | 22330082 | 19.8985 | 16.0777 | 35.9761 |   |   |   |   |
| R1 | n0110 | 26668722 | 23050932 | 19.2015 | 16.5967 | 35.7982 |   |   |   |   |
| R1 | n0111 | 21079639 | 27466344 | 15.1773 | 19.7758 | 34.9531 |   |   |   |   |
| R1 | n0115 | 27374485 | 22991236 | 19.7096 | 16.5537 | 36.2633 |   |   |   |   |

… (1,625 more rows in the original file)

**Sheet: Wave\_capacity**

| Room for gateways at each wave, today's settings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gateways sit behind carrier NAT. They can dial out but nobody can dial them, so every gateway link lands on a core or office node. |   |   |   |   |   |   |   |   |   |   |   |   |
| Node counts: onboarding\_schedule\_rev6.xlsx, sheet Network size (checked against the Schedule sheet). Settings: uledger.yaml 7c1e0f. Blue cells are inputs. |   |   |   |   |   |   |   |   |   |   |   |   |
| max\_peers |   | 50 |   |   |   |   |   |   |   |   |   |   |
| target\_outbound |   | 12 |   |   |   |   |   |   |   |   |   |   |
| D\_low |   | 5 |   |   |   |   |   |   |   |   |   |   |
| D\_high |   | 12 |   |   |   |   |   |   |   |   |   |   |
| Step | Go-live, rev 6 | Core | Office | Gateway | Total | Gateways per core or office node | Peer slots offered | Peer slots asked for | Peer slots used | Block-feed slots offered | Block-feed slots gateways need | Used by gateways alone |
| In service 31 Aug |   | 64 | 330 | 246 | 640 | 0.6244 | 19700 | 12408 | 0.6298 | 4728 | 1230 | 0.2602 |
| Wave 1 | 5 Oct 2026 | 68 | 360 | 472 | 900 | 1.1028 | 21400 | 15936 | 0.7447 | 5136 | 2360 | 0.4595 |
| Wave 2 | 26 Oct 2026 | 76 | 384 | 740 | 1200 | 1.6087 | 23000 | 19920 | 0.8661 | 5520 | 3700 | 0.6703 |
| Wave 3 | 16 Nov 2026 | 84 | 408 | 1058 | 1550 | 2.1504 | 24600 | 24504 | 0.9961 | 5904 | 5290 | 0.896 |
| Wave 4 | 7 Dec 2026 | 90 | 428 | 1432 | 1950 | 2.7645 | 25900 | 29616 | 1.1435 | 6216 | 7160 | 1.1519 |
| Wave 5 | 11 Jan 2027 | 96 | 444 | 1860 | 2400 | 3.4444 | 27000 | 35280 | 1.3067 | 6480 | 9300 | 1.4352 |
| Peer slots asked for: each gateway dials 12. Each core or office node dials 12 and each of those links uses a slot at both ends. |   |   |   |   |   |   |   |   |   |   |   |   |
| Block-feed slots are mesh links. D\_high caps them at 12 a node. Raising max\_peers does not touch this limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| Over 100% some gateways are left short. The share left with no feed at all is on sheet Forecasts. |   |   |   |   |   |   |   |   |   |   |   |   |
| Testbed mix against schedule mix at 1,200 nodes |   |   |   |   |   |   |   |   |   |   |   |   |
| R2 as run |   | 84 | 396 | 720 | 1200 | 1.5 |   |   |   |   |   |   |
| Wave 2, rev 6 |   | 76 | 384 | 740 | 1200 | 1.6087 |   |   |   |   |   |   |

**Sheet: Site\_loss**

| Votes left when a site goes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Site counts: onboarding\_schedule\_rev6.xlsx, sheet Core sites, and NOR-2026-08 section 4. They agree: 13, 5 and 3. |   |   |   |   |   |   |   |   |   |   |
| Assumption: votes are equal and a block needs more than two thirds of them, 15 of 21. That is standard for this kind of engine but is not written in the config. Confirm before moving validators. |   |   |   |   |   |   |   |   |   |   |
| Validators | 21 |   |   |   |   |   |   |   |   |   |
| Votes a block needs | 15 |   |   |   |   |   |   |   |   |   |
| Layout | CLT1 | RDU1 | GSP1 | Site 4 | Total | Left if CLT1 goes | Left if RDU1 goes | Left if GSP1 goes | Left if site 4 goes | Sites whose loss stops the ledger |
| Today | 13 | 5 | 3 | 0 | 21 | 8 | 16 | 18 | 21 | 1 |
| Best with three sites, every site equal | 7 | 7 | 7 | 0 | 21 | 14 | 14 | 14 | 21 | 3 |
| Before 14 November (recommended) | 6 | 9 | 6 | 0 | 21 | 15 | 12 | 15 | 21 | 1 |
| With a fourth site (recommended) | 6 | 6 | 6 | 3 | 21 | 15 | 15 | 15 | 18 | 0 |
| Chance a block gets its 15 votes while CLT1 is down, if each vote is on time |   |   |   |   |   |   |   |   |   |   |
| Votes on time, August average (NOR-2026-08) | 0.994 |   |   |   |   |   |   |   |   |   |
| All 15 of 15 on time | 0.9137 |   |   |   |   |   |   |   |   |   |
| With exactly 15 validators left, about one slot in twelve would miss at that rate. The next slot comes 30 s later. |   |   |   |   |   |   |   |   |   |   |
| Gateways behind each carrier (schedule, sheet Connectivity) |   |   |   |   |   |   |   |   |   |   |
|   | Share | Gateways today | Of 640 nodes | Gateways at 2,400 | Of 2,400 nodes |   |   |   |   |   |
| Blue Ridge Mobile | 0.78 | 191.88 | 0.2998 | 1450.8 | 0.6045 |   |   |   |   |   |
| Palmetto Cellular | 0.22 | 54.12 | 0.0846 | 409.2 | 0.1705 |   |   |   |   |   |

**Sheet: SIM\_cost**

| Overage on the SIM plan from 1 October |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| \$4.50 per GB over 28 GB, pooled over active SIMs (onboarding\_schedule\_rev6.xlsx, sheet Connectivity). |   |   |   |   |   |   |
| Today's settings: 36.0 GB per SIM, the August average (NOR-2026-08). New settings: forecast. It needs the cage run and then one billing month to confirm. |   |   |   |   |   |   |
| Allowance, GB | 28 |   |   |   |   |   |
| Price per GB over, \$ | 4.5 |   |   |   |   |   |
| Use at today's settings, GB | 36 |   |   |   |   |   |
| Payload for one copy, GB/mo | 5.184 |   |   |   |   |   |
| Copies per link (R2, cross-host) | 1.19 |   |   |   |   |   |
| Everything else, GB | 1.9 |   |   |   |   |   |
| Step | Gateways | Overage per month, today's settings | Feed links per gateway, new settings | Use per SIM, new settings, GB | Overage per month, new settings | Largest mean block that fits 28 GB, bytes |
| In service 31 Aug | 246 | 8856 | 3.31 | 22.3193 | 0 | 76692.3 |
| Wave 1 | 472 | 16992 | 3.24 | 21.8874 | 0 | 78349.2 |
| Wave 2 | 740 | 26640 | 3.18 | 21.5173 | 0 | 79827.5 |
| Wave 3 | 1058 | 38088 | 3.15 | 21.3322 | 0 | 80587.8 |
| Wave 4 | 1432 | 51552 | 3.08 | 20.9004 | 0 | 82419.3 |
| Wave 5 | 1860 | 66960 | 2.98 | 20.2835 | 0 | 85185.1 |
| Mean block size was 58,900 bytes in June, 59,700 in July and 60,200 in August. The plan's 60,000-byte forecast for 2,400 nodes has already been passed at 640, so block size needs watching. |   |   |   |   |   |   |

**Sheet: Model**

| How the forecasts were made |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A block-by-block model of the network. Link behaviour was read from the R2 trace. It was then run on three networks whose answer is known. |   |   |   |   |   |   |   |
| What one hop costs |   |   |   |   |   |   |   |
| Term | core | office | gateway | Source |   |   |   |
| Check the block before passing it on, ms (spread 20%) | 14 | 37 | 95 | R2 trace, same-host deliveries. Spread measured the same way |   |   |   |
| Copy time on the uplink, 60,000 bytes, ms | 0.48 | 24 | 96 | Uplink rate in shape\_host.sh. Copies queue one after another: office deliveries in the trace arrive at 1, 2, 3 ... copy times |   |   |   |
| Access delay, ms one way | 1 | 7 | 45 | June field survey, in shape\_host.sh |   |   |   |
| Region to region, ms one way | 2-14 | 2-14 | 2-14 | June field survey, in shape\_host.sh |   |   |   |
| Delivery time = wait in the uplink queue + copy time + one-way delay + two round trips. The two round trips are TCP opening its window (fitted: 1.99 for core, 1.94 for office). |   |   |   |   |   |   |   |
| Nodes dial at random for target\_outbound peers. They pick block-feed peers at random among those, within D\_low, D and D\_high. Missed blocks are fetched on the 1 s heartbeat. |   |   |   |   |   |   |   |
| Check against known answers |   |   |   |   |   |   |   |
| Network | Median T95, measured | Median T95, model | Run figure, measured | Run figure, model (mean of 5) | Run figure, model (range) | Error in run figure | What it tests |
| R1, links as captured | 445.55 | 448.5 | 508 | 522.4 | 518 to 526 | 0.0283 | Link behaviour, with the same-host short cuts left in |
| R2, links as captured | 698.15 | 691.3 | 751.1 | 768.4 | 761 to 775 | 0.023 | Link behaviour, with the same-host short cuts left in |
| Production, August, 640 nodes | 930 | 921 | 1060 | 1107.8 | 1022 to 1226 | 0.0451 | The whole model on the real network. These figures were not used to set it up (NOR-2026-08 section 2) |
| How good the forecasts are |   |   |   |   |   |   |   |
| Today's settings: within 5% of production at 640 nodes, on the high side. Treat growth forecasts as good to about 10%. |   |   |   |   |   |   |   |
| New settings: nobody has run them. The model says what the known delays add up to. It does not know about software limits on a core node with 40 block-feed links. Treat as good to about 25% until the cage run. |   |   |   |   |   |   |   |
| Not modelled: how long nodes take to rejoin, peer score pruning, LTE congestion, memory. |   |   |   |   |   |   |   |
| Slots without a block at 640 nodes: model 0.0 to 0.3%, production 0.013% in August. The model overstates this, so use it for direction only. |   |   |   |   |   |   |   |

… (5 more sheets in the original file: Forecasts, Next\_run, Run\_nodes, Shaper\_v2, Model\_code)

## uledger-2400.yaml

[Open the file](output/uledger-2400.yaml) · YAML, 3 KB

```
# uledgerd 3.8.2 - candidate fleet config for 2,400 nodes, all nodes
# Based on uledger.yaml git 7c1e0f, 2026-06-30. Written 2026-09-16 for the cage run
# that starts 21 September (NT-26-04 report, section 5, runs C and D).
# Not for production until that run passes. Roll back to 7c1e0f.
#
# Every change is in class_overrides at the bottom. Everything above it is the
# same as 7c1e0f. "Forecast" means the model in NT-26-04_results.xlsx, sheets
# Model and Forecasts. T95 figures are run figures at 2,400 nodes.

network:
  id: uwharrie-interval-ledger
  topic: /uledger/block/2
  transport: tcp
  slot_seconds: 30
  block_max_bytes: 131072

consensus:
  engine: bft
  validators: 21            # fixed set, core class only
  vote_timer_ms: 1200       # from proposer publish

connections:
  max_peers: 50             # inbound + outbound
  target_outbound: 12
  dial_timeout_s: 10
  discovery: kad-dht

gossip:                     # gossipsub v1.1
  D: 6
  D_low: 5
  D_high: 12
  D_out: 2
  D_lazy: 6
  gossip_factor: 0.25
  heartbeat_ms: 1000
  history_length: 5
  history_gossip: 3
  prune_backoff_s: 60
  flood_publish: false
  validate_before_forward: true
  peer_score:
    enabled: true
    first_message_deliveries_weight: 1.0
    mesh_message_deliveries_weight: -0.5
    ip_colocation_weight: 0     # off since 3.6, co-op offices share egress IPs

# Values set here replace the ones above for that node class.
# Any key under connections: or gossip: may be given. Unknown keys stop the daemon.
class_overrides:
  core:                     # 1 Gbps uplink, so core nodes carry the fan-out
    D: 40                   # was 6. A copy costs a core node 0.5 ms of uplink, an office 24 ms, a gateway 96 ms
    D_low: 30               # was 5. Keeps a core node refilling its mesh after a site or carrier outage
    D_high: 60              # was 12. Adds about 4,600 block-feed slots for gateways, which can only dial out.
                            #   With these three left at 6/5/12 and the rest of this file: about 1,830 ms, fails
    max_peers: 200          # was 50. Forecast need is about 90 per core node, more when a site is down.
                            #   With 50 here and on office, about 1 gateway in 4 gets no block feed
    target_outbound: 30     # was 12. More core-to-core links. With CLT1 down: about 810 ms, against 1,010 at 12
  office:                   # 20 Mbps uplink: block fan-out stays at 6/5/12
    max_peers: 120          # was 50. Forecast need is about 70 per office once 1,860 gateways each dial 12 peers
  gateway:                  # LTE behind carrier NAT, 28 GB a month pooled from 1 October
    D: 3                    # was 6. Data use follows this number: about 36 GB a month at 6, 20 to 22 GB at 3
    D_low: 2                # was 5. Must not exceed D
    D_high: 4               # was 12. Caps block traffic per SIM when many core nodes ask for a link
    D_out: 1                # was 2. gossipsub needs D_out below D_low and no more than D/2
```
