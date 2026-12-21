# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WR-TR-031\_Peer\_Network\_Test\_Report.docx

[Open the file](output/WR-TR-031_Peer_Network_Test_Report.docx) · Word document, 232 KB

**Peer Network Test Report: January 2027 Peer Settings**

CommonLedger production network \| Change record CHG-2026-0418

| **Rev** | **Date**   | **By**     | **Change**                                    |
|---------|------------|------------|-----------------------------------------------|
| A       | 2026-12-11 | D. Alvarez | First issue. For the December 16 change board |

#### 1. Recommendation

**Approve CHG-2026-0418 with profile B.** It is the only one of the three profiles that met all six acceptance criteria with the January nodes on (292 nodes).

- **It fixes the October problem.** We simulated a Tri-Cities cut. Once the path returned, every node there caught up within 31 seconds, with no restarts. On today’s settings (A) they never rejoined, which is what happened on October 22.

- **It stays inside the LTE data plan.** The busiest substation line came to 37.0 GB a month against our 40 GB limit. The vendor’s default (C) rejoins just as quickly but puts almost every LTE line over the limit.

Table 1. Results against the acceptance criteria, worst of three runs

[TABLE]

T95 and T99 are the times by which 95 % and 99 % of block copies had arrived.

**Two conditions to attach to the approval**

1.  **Finish the client upgrades before the January 12 push.** On the December 7 inventory, 54 of the 258 nodes in service are not yet on client 24.10, eight of them in Tri-Cities. The test assumes that every node is. The workbook lists all 54.

2.  **Watch the LTE lines once the new utilities are on.** The 3 GB margin under profile B assumes blocks stay at their November size. If all blocks grew 13 %, in step with the node count, the busiest line would reach 41.5 GB. A line averaging more than 1.33 GB of ledger traffic a day is on course to exceed the limit. It would then need a larger plan or a smaller SCADA reserve.

Until the push the network stays on profile A, so a region cut before January 12 would still mean restarting nodes by hand.

#### 2. The three profiles

A peer is another node that a node keeps an open connection to. Blocks, one every 5 seconds, pass from peer to peer until every node has them. A profile sets three things:

- **Dial target:** how many connections each node tries to open itself.

- **Max peers:** the most connections it will hold, including those opened by others.

- **Rotation:** whether a node regularly opens a connection to a new peer and lets its oldest one go.

| **Profile** | **Dial target** | **Max peers** | **Rotation** | **Notes**                   |
|-------------|-----------------|---------------|--------------|-----------------------------|
| A           | 5               | 20            | Off          | Current production settings |
| B           | 8               | 30            | Every 60 s   | Recommended                 |
| C           | 14              | 50            | Every 60 s   | Vendor’s published default  |

#### 3. What the network did, and why

##### Tri-Cities cut off and returned (S3)

Tri-Cities, with 55 nodes once Toe River Highlands is on, was cut off from every other region for 10 minutes. Figure 1 follows the Tri-Cities node that was furthest behind.

Figure 1. Profile B catches up; today’s settings fall further behind

(picture: Line chart of blocks missing at the Tri-Cities node furthest behind. Both profiles climb to about 120 during the ten-minute cut. Profile B drops to zero 31 seconds after the path returns. Profile A keeps climbing to 233.)

Both profiles shown are single runs; for B it is the slowest of the three.

**Why A stays stuck.** Within about 30 seconds of the cut, nodes on each side drop the peers they can no longer reach. They then replace them with peers on their own side. Within six minutes every node had the connections it wanted, so it stopped looking. When the path returned, not one node tried to reach the other side in the 11 minutes left in the run. The network stayed in two pieces, each missing the blocks made on the other. Restarting a node by hand makes it look for peers afresh, which is why that worked in October.

**Why B and C recover.** Rotation makes every node try a new peer once a minute. With 292 nodes doing that, some reached across as soon as the path was back. Thirty seconds later profile B had at least 30 connections between Tri-Cities and the rest. Catch-up took 7, 31 and 7 seconds in the three runs, and the network was in one piece at every later snapshot.

##### LTE data (S1)

Figure 2. Only profile C goes over the 40 GB limit

(picture: Dot plot of monthly data for each LTE node. Profile A runs from 23 to 34 GB, profile B from 29 to 37 GB, profile C from 40 to 49 GB, against a 40 GB limit and a 50 GB plan.)

**What it means for the bills.** Moving from A to B adds about 5 GB a month to the average LTE line, from 27.7 to 32.8 GB. Every line still fits the 50 GB plan with the full 10 GB held back for SCADA polling and remote access. If those uses stay within their 10 GB, profile B should cause no overage. Separately, the new utilities bring 15 more LTE nodes (84 to 99) whichever profile is chosen. We had no plan rates, so this report gives no dollar figure.

**Why more peers cost more data.** Peers often send a node a block it already has. Under A, 46 % of the full blocks reaching LTE nodes were repeats; under B it was 54 % and under C 62 %. Profile C would take the average line to 44.5 GB and leave the busiest 1.3 GB for everything else.

##### Normal operation (S1)

All three profiles delivered every block to every node within 5 seconds. B is quicker than today: 95 % of copies arrived within 432 ms, against 668 ms under A. A node sends each block in full to some of its peers and only announces it to the others. A node that hears just the announcement waits half a second before asking for the block. With more peers, fewer nodes end up waiting. The slowest 1 % still do, so T99 changes little (847 ms under A, 803 ms under B).

##### LTE nodes losing power (S2)

Over 13 minutes, LTE nodes lost power 260 times in each run, five at a time for 45 seconds each. No block was late or missed at any node that counted, and the network stayed in one piece under every profile. LTE nodes sit behind carrier networks and can only connect outward. When one drops, no other node loses a connection it had opened itself.

##### January nodes joining together (S4)

All 34 nodes of Toe River Highlands and Pickwick Shoals powered on at once. They had every earlier block within 11 seconds and their full set of connections within 40 seconds under B (30 under A, 60 under C). Nodes open a few connections every 10 seconds, so a higher target takes longer. Switching them on a few at a time should be easier on the network than this.

#### 4. Extra checks

These go beyond the test plan and did not decide the recommendation. All use profile B.

| **Question**                                                               | **Result**                                                                                                  |
|----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Does it still rejoin after 52 minutes, the length of the October cut?      | Yes. All Tri-Cities nodes caught up in 23, 56 and 82 s. The limit is 120 s.                                 |
| What if only the once-a-minute meter batch grows 13 %?                     | Highest LTE line 38.6 GB. Within the limit.                                                                 |
| What if every block grows 13 %?                                            | Highest LTE line 40.0, 41.2 and 41.5 GB. **Over the limit in two of three runs.**                           |
| Does it hold between January 12 and the new utilities joining (258 nodes)? | Yes. T95 364 ms, highest LTE line 36.3 GB, Tri-Cities rejoins within 36 s.                                  |
| Do 15 minutes fairly represent a month of LTE use?                         | They lean high. In one four-hour run the busiest line came to 34.1 GB, because rotation evens out the load. |

#### 5. Limits of these results

- **This is a model, not the live network.** It comes within about 5 % of the November field capture, but that capture is of profile A. Rotation has never run on our network, so the first live evidence will come after the push.

- **November block sizes.** The model does not add traffic for the new utilities’ meters. Once they are on, block sizes should be measured and the LTE figures rerun.

- **LTE figures cover ledger blocks and announcements only.** Consensus votes and discovery traffic are left out; the harness notes call both small. Months with outages or many restarts are not included.

- **One kind of cut.** Only Tri-Cities was isolated, once per run. Other regions and links that drop repeatedly were not tested.

- **Every node on the same profile.** A push that has reached only part of the network was not tested.

#### 6. How the test was run

All 36 runs in WR-TP-014 Rev C were completed with peersim 2.3: three profiles, four scenarios, seeds 101, 102 and 103. We first repeated the reference run, and it matched Reggie Kaplan’s published figures.

| **Today’s network, profile A** | **T50** | **T95** | **T99** | **Within 5 s** | **Highest LTE line** |
|--------------------------------|---------|---------|---------|----------------|----------------------|
| This test                      | 133 ms  | 626 ms  | 826 ms  | 100 %          | 34.8 GB              |
| Published reference            | 133 ms  | 626 ms  | 826 ms  | 100 %          | 34.8 GB              |
| Field capture, Nov 2 to 4      | 139 ms  | 655 ms  | 871 ms  | 99.98 %        | 33.1 GB              |

The plan leaves a few edge cases open, such as a node that returns exactly 60 seconds before a block is made. We counted those in. Leaving them out changes no pass or fail. The readings are listed in the workbook.

Two files go with this report:

- **WR-TR-031_Run_Figures.xlsx:** figures for every run, every LTE node and every snapshot, and the list of nodes to upgrade.

- **WR-TR-031_Run_Files.zip:** run files, harness, inputs and scripts, with steps to repeat the test.

## WR-TR-031\_Run\_Figures.xlsx

[Open the file](output/WR-TR-031_Run_Figures.xlsx) · Excel workbook, 124 KB

**Sheet: Summary**

| WR-TR-031 Run figures: January 2027 peer settings |   |   |   |   |   |
|---|---|---|---|---|---|
| CommonLedger production network  \|  CHG-2026-0418  \|  Tested to WR-TP-014 Rev C with peersim 2.3  \|  Figures go with report WR-TR-031 Rev A |   |   |   |   |   |
| Profile B is the only one that meets all six criteria. |   |   |   |   |   |
| Worst of three runs, calculated from the Runs sheet. Limits (shaded) drive the Pass and Fail results there. |   |   |   |   |   |
| Criterion | Measure | Limit | A (today) | B | C (vendor default) |
| 1 | T95, steady state (ms) | 750 | 667.5 | 432.1 | 257.4 |
| 1 | T99, steady state (ms) | 1000 | 847.4 | 802.8 | 759.2 |
| 2 | Coverage, steady state and LTE churn (%) | 99.9 | 100 | 100 | 100 |
| 3 | Snapshots not connected, steady state and LTE churn | 0 | 0 | 0 | 0 |
| 3 | Fewest peers on a settled node | 3 | 5 | 6 | 6 |
| 4 | Rejoin time (s) | 120 | never | 30.5939 | 30.5328 |
| 4 | Snapshots not connected, from 120 s after restoration (of 54) | 0 | 54 | 0 | 0 |
| 5 | Join time (s) | 120 | 30 | 40 | 60 |
| 6 | Highest LTE line (GB per 30 days) | 40 | 33.9661 | 36.9885 | 48.7368 |
| Criterion | Pass or fail |   | A (today) | B | C (vendor default) |
| 1 | Speed, steady state | S1 | Pass | Pass | Pass |
| 2 | Coverage | S1 and S2 | Pass | Pass | Pass |
| 3 | Connected | S1 and S2 | Pass | Pass | Pass |
| 4 | Rejoin after a region cut | S3 | Fail | Pass | Pass |
| 5 | Cold join | S4 | Pass | Pass | Pass |
| 6 | LTE data | S1 | Pass | Pass | Fail |
|   | All six met |   | No | Yes | No |
| Check against the reference run (today’s 258 nodes, profile A, seed 1) |   |   |   |   |   |
|   | Measure | This test | Published reference | Field capture, Nov 2 to 4 | Difference from field |
|   | T50 (ms) | 132.5 | 133 | 139 | -0.0468 |
|   | T95 (ms) | 626.1 | 626 | 655 | -0.0441 |
|   | T99 (ms) | 825.6 | 826 | 871 | -0.0521 |
|   | Seen within 5 s (%) | 100 | 100 | 99.98 | 0.0002 |
|   | Highest LTE line (GB per 30 days) | 34.8129 | 34.8 | 33.1 | 0.0517 |

**Sheet: Runs**

| Figures for every run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per run. S1 steady state, S2 LTE churn, S3 region cut and return, S4 cold join. Delays in milliseconds. Criteria columns use the limits on the Summary sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Scenario | Profile | Seed | Eligible pairs | T50 (ms) | T95 (ms) | T99 (ms) | Seen after 5 s | Never seen | Coverage (%) | Snapshots | Snapshots connected | Fewest peers, settled node | Rejoin time (s) | Snapshots from 120 s after restoration |
| S1-A-101 | S1 | A | 101 | 52380 | 149.6 | 667.5 | 847.4 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S1-A-102 | S1 | A | 102 | 52380 | 148.9 | 662.9 | 840.8 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S1-A-103 | S1 | A | 103 | 52380 | 139.1 | 662.7 | 834.6 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S1-B-101 | S1 | B | 101 | 52380 | 118.4 | 402.4 | 795 | 0 | 0 | 100 | 30 | 30 | 8 |   |   |
| S1-B-102 | S1 | B | 102 | 52380 | 120.4 | 432.1 | 799.6 | 0 | 0 | 100 | 30 | 30 | 8 |   |   |
| S1-B-103 | S1 | B | 103 | 52380 | 123.4 | 397.4 | 802.8 | 0 | 0 | 100 | 30 | 30 | 8 |   |   |
| S1-C-101 | S1 | C | 101 | 52380 | 100.8 | 257.4 | 759.2 | 0 | 0 | 100 | 30 | 30 | 14 |   |   |
| S1-C-102 | S1 | C | 102 | 52380 | 101.5 | 236.7 | 754.7 | 0 | 0 | 100 | 30 | 30 | 14 |   |   |
| S1-C-103 | S1 | C | 103 | 52380 | 100.2 | 240.6 | 758.3 | 0 | 0 | 100 | 30 | 30 | 14 |   |   |
| S2-A-101 | S2 | A | 101 | 47250 | 139.8 | 621 | 835.1 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S2-A-102 | S2 | A | 102 | 47307 | 134.3 | 554 | 821.8 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S2-A-103 | S2 | A | 103 | 47352 | 130.8 | 576.9 | 821.8 | 0 | 0 | 100 | 30 | 30 | 5 |   |   |
| S2-B-101 | S2 | B | 101 | 47421 | 111.8 | 327.3 | 784.4 | 0 | 0 | 100 | 30 | 30 | 6 |   |   |
| S2-B-102 | S2 | B | 102 | 47373 | 113 | 321.2 | 785.7 | 0 | 0 | 100 | 30 | 30 | 6 |   |   |
| S2-B-103 | S2 | B | 103 | 47352 | 114.7 | 319.4 | 786 | 0 | 0 | 100 | 30 | 30 | 6 |   |   |
| S2-C-101 | S2 | C | 101 | 47301 | 95.1 | 226.6 | 741 | 0 | 0 | 100 | 30 | 30 | 6 |   |   |
| S2-C-102 | S2 | C | 102 | 47304 | 94.2 | 218.1 | 740.6 | 0 | 0 | 100 | 30 | 30 | 8 |   |   |
| S2-C-103 | S2 | C | 103 | 47433 | 94.7 | 215.4 | 742.5 | 0 | 0 | 100 | 30 | 30 | 7 |   |   |
| S3-A-101 | S3 | A | 101 | 73057 | 146.4 | not reached | not reached | 0 | 10113 | 86.1574 | 46 | 4 | 0 | never | 18 |
| S3-A-102 | S3 | A | 102 | 73057 | 142.3 | not reached | not reached | 0 | 10113 | 86.1574 | 46 | 4 | 0 | never | 18 |
| S3-A-103 | S3 | A | 103 | 73057 | 137.9 | not reached | not reached | 0 | 10113 | 86.1574 | 46 | 4 | 0 | never | 18 |
| S3-B-101 | S3 | B | 101 | 73057 | 115.6 | 389.3 | 788.1 | 0 | 0 | 100 | 46 | 25 | 0 | 7.2316 | 18 |
| S3-B-102 | S3 | B | 102 | 73057 | 117.5 | 420.9 | 794.3 | 0 | 0 | 100 | 46 | 25 | 0 | 30.5939 | 18 |
| S3-B-103 | S3 | B | 103 | 73057 | 114.1 | 420.6 | 790.8 | 0 | 0 | 100 | 46 | 25 | 0 | 7.1325 | 18 |
| S3-C-101 | S3 | C | 101 | 73057 | 99.2 | 242.9 | 756.6 | 0 | 0 | 100 | 46 | 25 | 0 | 5.4382 | 18 |
| S3-C-102 | S3 | C | 102 | 73057 | 96.7 | 228.8 | 752 | 0 | 0 | 100 | 46 | 25 | 0 | 15.9362 | 18 |
| S3-C-103 | S3 | C | 103 | 73057 | 96.1 | 243.1 | 752.8 | 0 | 0 | 100 | 46 | 25 | 1 | 30.5328 | 18 |
| S4-A-101 | S4 | A | 101 | 44172 | 139.6 | 675.1 | 837.6 | 0 | 0 | 100 | 78 | 78 | 5 |   |   |
| S4-A-102 | S4 | A | 102 | 44172 | 141.3 | 678.1 | 837.8 | 0 | 0 | 100 | 78 | 78 | 5 |   |   |
| S4-A-103 | S4 | A | 103 | 44172 | 135.9 | 660.2 | 831.3 | 0 | 0 | 100 | 78 | 78 | 5 |   |   |
| S4-B-101 | S4 | B | 101 | 44172 | 116.4 | 410.5 | 793 | 0 | 0 | 100 | 78 | 78 | 6 |   |   |
| S4-B-102 | S4 | B | 102 | 44172 | 117.1 | 382.7 | 788.8 | 0 | 0 | 100 | 78 | 78 | 7 |   |   |
| S4-B-103 | S4 | B | 103 | 44172 | 123.3 | 414.9 | 801.5 | 0 | 0 | 100 | 78 | 78 | 7 |   |   |
| S4-C-101 | S4 | C | 101 | 44172 | 98.9 | 241 | 754.1 | 0 | 0 | 100 | 78 | 78 | 7 |   |   |
| S4-C-102 | S4 | C | 102 | 44172 | 102.7 | 245 | 758.6 | 0 | 0 | 100 | 78 | 78 | 7 |   |   |
| S4-C-103 | S4 | C | 103 | 44172 | 101.9 | 248.8 | 759.2 | 0 | 0 | 100 | 78 | 78 | 7 |   |   |
| "not reached": more than 5 % of copies were never seen, so T95 and T99 have no value. "never": had not happened by the end of the run (660 s after restoration). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S2 LTE figures are lower because the nodes are off part of the time. S3 snapshots include the cut itself, when the network is split by design. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: LTE nodes**

| LTE data by node, GB per 30 days |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Criterion 6 uses the S1 columns only. Shaded: over the 40 GB limit. Bytes in plus bytes out after warm-up, scaled to 30 days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Utility | Site | Region | Status | S1-A-101 | S1-A-102 | S1-A-103 | S1-B-101 | S1-B-102 | S1-B-103 | S1-C-101 | S1-C-102 | S1-C-103 | S2-A-101 | S2-A-102 |
| HMB-SUB-01 | Hamby Electric Cooperative | Walnut Grove sub | CHA | In service | 27.533 | 26.818 | 27.02 | 33.19 | 31.474 | 33.981 | 46.515 | 45.096 | 46.89 | 19.754 | 27.938 |
| HMB-SUB-02 | Hamby Electric Cooperative | Hwy 41 sub | CHA | In service | 27.07 | 29.831 | 26.206 | 33.076 | 32.783 | 31.793 | 44.178 | 44.591 | 45.315 | 26.804 | 23.859 |
| HMB-SUB-03 | Hamby Electric Cooperative | Dry Creek sub | CHA | In service | 27.238 | 24.885 | 24.581 | 33.145 | 31.639 | 32.614 | 45.772 | 44.362 | 43.418 | 23.94 | 21.05 |
| HMB-SUB-04 | Hamby Electric Cooperative | North sub | CHA | In service | 26.943 | 28.643 | 26.4 | 33.414 | 31.537 | 30.808 | 46.073 | 44.577 | 45.776 | 25.611 | 27.309 |
| SQB-SUB-02 | Sequatchie Bend EMC | South sub | CHA | In service | 26.583 | 28.622 | 32.422 | 35.289 | 32.616 | 30.994 | 44.669 | 43.773 | 45.004 | 22.647 | 27.469 |
| SQB-SUB-03 | Sequatchie Bend EMC | Bluff sub | CHA | In service | 30.099 | 29.222 | 28.676 | 34.766 | 32.407 | 31.049 | 40.536 | 42.687 | 46.741 | 22.773 | 21.526 |
| SQB-SUB-04 | Sequatchie Bend EMC | Bypass sub | CHA | In service | 27.219 | 26.296 | 29.829 | 35.346 | 30.41 | 32.13 | 44.286 | 44.446 | 45.328 | 27.857 | 26.066 |
| SQB-SUB-05 | Sequatchie Bend EMC | Sawmill sub | CHA | In service | 28.41 | 28.149 | 27.839 | 33.821 | 33.776 | 32.423 | 43.322 | 44.91 | 43.143 | 24.786 | 22.901 |
| SQB-SUB-08 | Sequatchie Bend EMC | Ferry Rd sub | CHA | In service | 28.466 | 26.737 | 27.725 | 33.551 | 32.103 | 32.491 | 44.852 | 40.471 | 44.027 | 22.563 | 23.168 |
| OCW-SUB-03 | Ocowee Electric | Quarry sub | CHA | In service | 28.433 | 30.254 | 29.787 | 34.674 | 31.932 | 32.139 | 45.892 | 42.679 | 44.601 | 24.711 | 27.137 |
| OCW-SUB-04 | Ocowee Electric | Tower Rd sub | CHA | In service | 28.459 | 33.37 | 27.442 | 35.138 | 30.792 | 33.282 | 44.946 | 42.303 | 43.378 | 26.413 | 26.046 |
| BLG-SUB-01 | Bledsoe Gap Power Board | Shiloh sub | CHA | In service | 27.094 | 31.114 | 25.401 | 32.632 | 30.642 | 33.537 | 44.132 | 45.564 | 45.428 | 18.776 | 24.854 |
| BLG-SUB-03 | Bledsoe Gap Power Board | North sub | CHA | In service | 32.041 | 27.144 | 26.939 | 35.411 | 31.087 | 31.039 | 45.096 | 43.595 | 47.514 | 24.881 | 23.946 |
| TLC-SUB-01 | Tellico Plains Light &amp; Power | Cedar Grove sub | KNX | In service | 27.969 | 28.209 | 28.671 | 35.942 | 32.466 | 32.104 | 45.607 | 42.692 | 46.373 | 18.573 | 18.728 |
| TLC-SUB-04 | Tellico Plains Light &amp; Power | Industrial Park sub | KNX | In service | 27.878 | 26.977 | 26.601 | 35.867 | 29.809 | 32.131 | 44.701 | 42.151 | 43.446 | 21.341 | 22.206 |
| TLC-SUB-05 | Tellico Plains Light &amp; Power | Pine Hill sub | KNX | In service | 26.616 | 26.014 | 28.685 | 34.316 | 31.749 | 33.015 | 44.956 | 41.691 | 44.842 | 22.177 | 24.183 |
| CLN-SUB-02 | Clinch Fork Utilities Board | Bluff sub | KNX | In service | 27.928 | 28.538 | 29.522 | 33.28 | 30.564 | 29.786 | 46.662 | 44.731 | 44.993 | 26.695 | 26.765 |
| CLN-SUB-03 | Clinch Fork Utilities Board | River Rd sub | KNX | In service | 30.333 | 24.307 | 27.583 | 34.168 | 31.668 | 33.815 | 46.075 | 42.793 | 44.219 | 25.868 | 26.769 |
| CLN-SUB-04 | Clinch Fork Utilities Board | Lakeside sub | KNX | In service | 30.791 | 27.075 | 23.606 | 33.172 | 33.595 | 30.832 | 42.199 | 43.151 | 46.594 | 22.75 | 27.078 |
| LDN-SUB-01 | Loudon Ferry Electric | Lakeside sub | KNX | In service | 26.426 | 28.918 | 32.022 | 33.727 | 32.341 | 33.771 | 45.26 | 41.292 | 43.002 | 29.312 | 26.573 |
| LDN-SUB-02 | Loudon Ferry Electric | Oak Street sub | KNX | In service | 29.377 | 23.642 | 26.205 | 34.185 | 33.51 | 34.037 | 47.073 | 44.613 | 44.208 | 25.388 | 23.101 |
| LDN-SUB-03 | Loudon Ferry Electric | Shiloh sub | KNX | In service | 27.98 | 26.322 | 31.832 | 34.343 | 33.437 | 32.51 | 44.951 | 43.826 | 46.034 | 25.078 | 24.224 |
| LDN-SUB-04 | Loudon Ferry Electric | Hwy 41 sub | KNX | In service | 29.018 | 29.058 | 23.944 | 34.577 | 28.812 | 33.393 | 45.531 | 43.551 | 45.743 | 18.517 | 24.529 |
| CMB-SUB-01 | Cumberland Crest EC | Dry Creek sub | KNX | In service | 28.105 | 26.438 | 29.742 | 32.616 | 30.981 | 32.978 | 44.263 | 44.827 | 44.488 | 25.969 | 25.673 |
| CMB-SUB-02 | Cumberland Crest EC | River Rd sub | KNX | In service | 27.565 | 26.999 | 25.363 | 34.475 | 32.089 | 30.862 | 43.939 | 44.833 | 44.345 | 20.53 | 21.403 |
| CMB-SUB-05 | Cumberland Crest EC | Cross Roads sub | KNX | In service | 26.625 | 24.263 | 26.926 | 35.128 | 32.698 | 32.488 | 46.37 | 43.031 | 44.738 | 25.847 | 21.783 |
| CMB-SUB-08 | Cumberland Crest EC | Cedar Grove sub | KNX | In service | 29.921 | 28.629 | 26.808 | 33.849 | 31.527 | 32.421 | 47.395 | 43.727 | 47.265 | 24.273 | 25.593 |
| ALC-SUB-02 | Alcoa Road Municipal Electric | Cross Roads sub | KNX | In service | 29.855 | 26.977 | 25.389 | 34.281 | 30.339 | 30.637 | 44.071 | 43.693 | 44.489 | 22.532 | 23.42 |
| NLV-SUB-01 | Nolichucky Valley EC | Fairview sub | TRI | In service | 25.457 | 26.77 | 26.396 | 34.942 | 32.777 | 32.936 | 44.022 | 41.897 | 45.162 | 25.715 | 27.786 |
| NLV-SUB-02 | Nolichucky Valley EC | West Primary sub | TRI | In service | 25.791 | 29.162 | 28.886 | 33.503 | 30.7 | 33.566 | 44.992 | 42.955 | 46.073 | 26.698 | 29.043 |
| NLV-SUB-03 | Nolichucky Valley EC | Airport sub | TRI | In service | 28.69 | 27.493 | 29.415 | 35.195 | 31.526 | 33.64 | 43.064 | 41.63 | 45.657 | 26.651 | 23.227 |
| NLV-SUB-05 | Nolichucky Valley EC | Industrial Park sub | TRI | In service | 30.912 | 27.912 | 26.273 | 35.947 | 33.687 | 32.154 | 44.788 | 43.118 | 47.35 | 21.385 | 24.43 |
| NLV-SUB-06 | Nolichucky Valley EC | Depot sub | TRI | In service | 28.51 | 26.496 | 26.741 | 34.476 | 32.759 | 32.627 | 44.178 | 42.11 | 44.515 | 25.978 | 22.927 |
| HLR-SUB-01 | Holston Ridge Energy | South sub | TRI | In service | 30.183 | 29.181 | 28.417 | 33.529 | 31.901 | 32.995 | 45.402 | 44.036 | 44.289 | 22.735 | 23.986 |
| HLR-SUB-03 | Holston Ridge Energy | Mill Creek sub | TRI | In service | 26.765 | 26.566 | 25.153 | 31.885 | 32.375 | 29.155 | 46.193 | 42.355 | 43.269 | 23.236 | 26.036 |
| HLR-SUB-04 | Holston Ridge Energy | North sub | TRI | In service | 29.319 | 25.867 | 28.116 | 34.37 | 31.523 | 32.951 | 45.082 | 44.831 | 43.316 | 22.323 | 20.767 |
| HLR-SUB-05 | Holston Ridge Energy | Lakeside sub | TRI | In service | 26.392 | 26.866 | 25.964 | 35.919 | 33.048 | 33.618 | 44.208 | 43.578 | 45.396 | 25.778 | 21.883 |
| WTG-SUB-02 | Watauga Forks Power | Quarry sub | TRI | In service | 26.465 | 29.082 | 28.555 | 34.543 | 31.287 | 32.804 | 44.876 | 42.564 | 46.003 | 21.016 | 25.072 |
| WTG-SUB-03 | Watauga Forks Power | River Rd sub | TRI | In service | 26.87 | 29.393 | 27.228 | 34.444 | 31.397 | 33.709 | 46.643 | 44.021 | 45.603 | 23.805 | 22.966 |
| WTG-SUB-04 | Watauga Forks Power | Bypass sub | TRI | In service | 26.494 | 28.918 | 25.41 | 36.324 | 33.58 | 33.583 | 46.12 | 44.782 | 45.662 | 20.371 | 26.42 |
| WTG-SUB-05 | Watauga Forks Power | Bluff sub | TRI | In service | 30.548 | 28.66 | 27.29 | 35.493 | 31.693 | 32.286 | 46.992 | 39.763 | 48.737 | 25.889 | 24.542 |
| ERW-SUB-03 | Erwin Gap Utilities | College St sub | TRI | In service | 28.208 | 26.274 | 25.84 | 34.661 | 32.649 | 32.381 | 45.403 | 42.05 | 45.117 | 28.371 | 23.029 |
| STR-SUB-01 | Stones Crossing EMC | Piney sub | NSH | In service | 26.45 | 27.926 | 27.653 | 34.92 | 34.519 | 32.065 | 43.841 | 42.384 | 44.11 | 24.712 | 24.861 |
| STR-SUB-03 | Stones Crossing EMC | Industrial Park sub | NSH | In service | 28.031 | 26.711 | 27.54 | 35.898 | 31.142 | 32.969 | 43.55 | 45.619 | 43.406 | 26.877 | 24.856 |
| HRP-SUB-03 | Harpeth Rural Electric | New Hope sub | NSH | In service | 28.32 | 26.126 | 25.639 | 32.869 | 31.834 | 33.118 | 45.562 | 41.849 | 45.523 | 21.488 | 23.023 |
| HRP-SUB-04 | Harpeth Rural Electric | Sawmill sub | NSH | In service | 27.375 | 25.124 | 28.753 | 34.064 | 31.305 | 32.381 | 43.451 | 44.707 | 44.441 | 21.429 | 22.498 |
| DKR-SUB-02 | Duck River Bend EMC | Cedar Grove sub | NSH | In service | 29.374 | 26.285 | 27.504 | 32.459 | 33.461 | 34.163 | 45.089 | 42.403 | 43.817 | 21.523 | 25.242 |
| DKR-SUB-09 | Duck River Bend EMC | Sawmill sub | NSH | In service | 32.708 | 27.877 | 27.004 | 33.184 | 34.293 | 30.954 | 44.413 | 41.133 | 46.256 | 28.065 | 24.32 |
| CFK-SUB-01 | Caney Forks EC | Mill Creek sub | NSH | In service | 30.162 | 30.685 | 27.572 | 32.305 | 30.762 | 33.558 | 45.963 | 42.992 | 44.457 | 24.186 | 23.941 |
| CFK-SUB-02 | Caney Forks EC | Tower Rd sub | NSH | In service | 26.882 | 28.715 | 27.299 | 33.45 | 31.851 | 34.265 | 45.929 | 41.464 | 43.007 | 24.035 | 25.707 |
| CFK-SUB-03 | Caney Forks EC | Old Mill sub | NSH | In service | 23.723 | 30.699 | 26.328 | 35.111 | 35.4 | 29.629 | 47.588 | 43.358 | 45.722 | 25.121 | 24.574 |
| CFK-SUB-07 | Caney Forks EC | Bluff sub | NSH | In service | 26.471 | 29.36 | 26.265 | 35.338 | 32.691 | 33.144 | 44.552 | 44.423 | 46.721 | 25.056 | 25.78 |
| GLT-SUB-02 | Gallatin Pike Electric | Hospital sub | NSH | In service | 27.38 | 26.758 | 27.678 | 33.683 | 32.112 | 33.075 | 43.518 | 45.569 | 45.117 | 19.857 | 28.54 |
| HTC-SUB-01 | Hatchie Electric Cooperative | Cedar Grove sub | MEM | In service | 29.142 | 24.697 | 25.096 | 36.765 | 30.861 | 30.035 | 45.818 | 43.968 | 43.578 | 25.973 | 26.318 |
| HTC-SUB-02 | Hatchie Electric Cooperative | Dry Creek sub | MEM | In service | 24.138 | 26.695 | 28.371 | 34.814 | 30.285 | 34.944 | 43.962 | 45.557 | 44.729 | 23.557 | 21.79 |
| HTC-SUB-04 | Hatchie Electric Cooperative | Hospital sub | MEM | In service | 27.282 | 27.199 | 24.493 | 32.002 | 33.049 | 31.969 | 45.787 | 44.259 | 43.912 | 25.27 | 22.779 |
| HTC-SUB-05 | Hatchie Electric Cooperative | Union Grove sub | MEM | In service | 28.418 | 27.858 | 25.96 | 33.921 | 32.309 | 32.336 | 44.826 | 43.947 | 43.605 | 23.967 | 24.052 |

… (45 more rows and more columns in the original file)

**Sheet: Snapshots**

| Connectivity at every snapshot |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| In S3 the cut runs from 240 s to 840 s, so "not connected" in that window is expected. |   |   |   |   |   |   |   |   |   |   |
| Run | Time (s) | Live connections | Settled nodes | Separate groups | Largest group | Connected | Fewest peers | Nodes under 3 peers | Most peers | Links, Tri-Cities to rest |
| S1-A-101 | 120 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 150 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 180 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 210 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 240 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 270 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 300 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 330 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 360 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 390 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 420 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 450 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 480 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 510 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 540 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 570 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 600 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 630 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 660 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 690 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 720 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 750 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 780 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 810 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 840 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 870 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 900 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 930 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 960 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-101 | 990 | 1445 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 410 |
| S1-A-102 | 120 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 150 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 180 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 210 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 240 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 270 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 300 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 330 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 360 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 390 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 420 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 450 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 480 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 510 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 540 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 570 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 600 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 630 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 660 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 690 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 720 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 750 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 780 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 810 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 840 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 870 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |
| S1-A-102 | 900 | 1446 | 292 | 1 | 292 | Y | 5 | 0 | 20 | 437 |

… (1,599 more rows in the original file)

**Sheet: Extra checks**

| Extra checks, profile B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outside the test plan. They did not decide the recommendation. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Check | Nodes | Seed | T50 (ms) | T95 (ms) | T99 (ms) | Coverage (%) | Snapshots | Snapshots connected | Rejoin time (s) | Snapshots from 120 s after restoration | Of those, connected | Highest LTE line (GB/30 d) | LTE nodes over 40 GB |
| X1-B-101 | Region cut lasting 52 minutes | 292 | 101 | 112.7 | 382.7 | 786.2 | 100 | 130 | 25 | 22.6884 | 18 | 18 | 34.4507 | 0 |
| X1-B-102 | Region cut lasting 52 minutes | 292 | 102 | 115.1 | 392.7 | 789.6 | 99.9995 | 130 | 25 | 81.5877 | 18 | 18 | 34.4539 | 0 |
| X1-B-103 | Region cut lasting 52 minutes | 292 | 103 | 111.3 | 383.7 | 787.3 | 100 | 130 | 25 | 56.37 | 18 | 18 | 34.4015 | 0 |
| X2a-B-101 | Steady state, meter batch 13 % larger | 292 | 101 | 117.5 | 395.7 | 795.2 | 100 | 30 | 30 |   |   |   | 38.612 | 0 |
| X2a-B-102 | Steady state, meter batch 13 % larger | 292 | 102 | 123.4 | 433.8 | 803.1 | 100 | 30 | 30 |   |   |   | 38.4384 | 0 |
| X2a-B-103 | Steady state, meter batch 13 % larger | 292 | 103 | 123.8 | 417 | 802.7 | 100 | 30 | 30 |   |   |   | 38.3847 | 0 |
| X2b-B-101 | Steady state, every block 13 % larger | 292 | 101 | 123.3 | 449.1 | 802.4 | 100 | 30 | 30 |   |   |   | 39.9737 | 0 |
| X2b-B-102 | Steady state, every block 13 % larger | 292 | 102 | 122.9 | 438.3 | 801.4 | 100 | 30 | 30 |   |   |   | 41.515 | 4 |
| X2b-B-103 | Steady state, every block 13 % larger | 292 | 103 | 122.3 | 426.1 | 797.2 | 100 | 30 | 30 |   |   |   | 41.2489 | 1 |
| X3a-B-101 | Steady state, today’s 258 nodes | 258 | 101 | 114.9 | 363.5 | 787.9 | 100 | 30 | 30 |   |   |   | 36.2707 | 0 |
| X3a-B-102 | Steady state, today’s 258 nodes | 258 | 102 | 110.9 | 364 | 787.1 | 100 | 30 | 30 |   |   |   | 34.6982 | 0 |
| X3a-B-103 | Steady state, today’s 258 nodes | 258 | 103 | 112.2 | 364.4 | 786.6 | 100 | 30 | 30 |   |   |   | 35.8604 | 0 |
| X3b-B-101 | Region cut, today’s 258 nodes | 258 | 101 | 110.3 | 370.2 | 786.2 | 100 | 46 | 25 | 5.2086 | 18 | 18 | 34.2834 | 0 |
| X3b-B-102 | Region cut, today’s 258 nodes | 258 | 102 | 111.7 | 381.3 | 789.5 | 100 | 46 | 25 | 35.5237 | 18 | 18 | 35.0773 | 0 |
| X3b-B-103 | Region cut, today’s 258 nodes | 258 | 103 | 112.5 | 359.8 | 787.5 | 100 | 46 | 25 | 4.9689 | 18 | 18 | 35.2081 | 0 |
| X4-B-101 | Steady state, counted for four hours | 292 | 101 | 121.3 | 421.2 | 800 | 100 | 480 | 480 |   |   |   | 34.1479 | 0 |

**Sheet: Client upgrades**

| Nodes not yet on client 24.10 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 54 of 258 nodes in service, from the December 7 inventory. The plan calls for all of them to be upgraded before the January 12 push. |   |   |   |   |   |   |
| Node | Utility | Site | Region | Role | Link | Client |
| BLG-SUB-03 | Bledsoe Gap Power Board | North sub | CHA | edge | lte | 24.9.1 |
| BLG-SUB-05 | Bledsoe Gap Power Board | Cross Roads sub | CHA | edge | fiber | 24.9.1 |
| HMB-FN-03 | Hamby Electric Cooperative | Warehouse/DR | CHA | full | fiber | 24.9.1 |
| HMB-SUB-02 | Hamby Electric Cooperative | Hwy 41 sub | CHA | edge | lte | 24.9.1 |
| RDB-FN-03 | Red Bank Road Utility District | Warehouse/DR | CHA | full | cable | 24.9.1 |
| RDB-SUB-01 | Red Bank Road Utility District | South sub | CHA | edge | cable | 24.9.1 |
| RDB-SUB-03 | Red Bank Road Utility District | Oak Street sub | CHA | edge | microwave | 24.9.1 |
| SQB-SUB-05 | Sequatchie Bend EMC | Sawmill sub | CHA | edge | lte | 24.9.1 |
| SQB-SUB-07 | Sequatchie Bend EMC | Ridgecrest sub | CHA | edge | fiber | 24.9.1 |
| SQB-SUB-08 | Sequatchie Bend EMC | Ferry Rd sub | CHA | edge | lte | 24.9.1 |
| FLT-SUB-03 | Flint River Utilities | East Primary sub | HSV | edge | lte | 24.9.1 |
| PNT-SUB-02 | Paint Rock Electric | Hwy 41 sub | HSV | edge | lte | 24.9.1 |
| SND-FN-04 | Sand Mountain Crossing EC | District office A | HSV | full | fiber | 24.9.1 |
| SND-SUB-02 | Sand Mountain Crossing EC | Airport sub | HSV | edge | lte | 24.9.1 |
| SND-SUB-03 | Sand Mountain Crossing EC | Bypass sub | HSV | edge | lte | 24.7.2 |
| SND-SUB-06 | Sand Mountain Crossing EC | Ridgecrest sub | HSV | edge | lte | 24.9.1 |
| ALC-FN-02 | Alcoa Road Municipal Electric | Operations center | KNX | full | fiber | 24.9.1 |
| CLN-FN-01 | Clinch Fork Utilities Board | HQ | KNX | full | cable | 24.9.1 |
| CMB-FN-01 | Cumberland Crest EC | HQ | KNX | full | fiber | 24.9.1 |
| CMB-FN-03 | Cumberland Crest EC | Warehouse/DR | KNX | full | fiber | 24.9.1 |
| CMB-SUB-02 | Cumberland Crest EC | River Rd sub | KNX | edge | lte | 24.7.2 |
| CMB-SUB-05 | Cumberland Crest EC | Cross Roads sub | KNX | edge | lte | 24.9.1 |
| CMB-SUB-08 | Cumberland Crest EC | Cedar Grove sub | KNX | edge | lte | 24.9.1 |
| LDN-SUB-01 | Loudon Ferry Electric | Lakeside sub | KNX | edge | lte | 24.7.2 |
| TLC-SUB-03 | Tellico Plains Light &amp; Power | Shiloh sub | KNX | edge | fiber | 24.9.1 |
| FKD-SUB-01 | Forked Deer Utility Authority | Quarry sub | MEM | edge | cable | 24.7.2 |
| HTC-FN-03 | Hatchie Electric Cooperative | Warehouse/DR | MEM | full | cable | 24.9.1 |
| HTC-SUB-01 | Hatchie Electric Cooperative | Cedar Grove sub | MEM | edge | lte | 24.9.1 |
| OBN-FN-01 | Obion County Line EMC | HQ | MEM | full | fiber | 24.9.1 |
| CTS-SUB-03 | Cohutta Springs EMC | New Hope sub | NGA | edge | lte | 24.9.1 |
| CTS-SUB-05 | Cohutta Springs EMC | Lakeside sub | NGA | edge | lte | 24.7.2 |
| LFY-FN-01 | LaFayette Road Electric | HQ | NGA | full | fiber | 24.9.1 |
| LFY-SUB-02 | LaFayette Road Electric | Shiloh sub | NGA | edge | microwave | 24.7.2 |
| ACR-SUB-03 | Alcorn Ridge EPA | Chestnut sub | NMS | edge | lte | 24.7.2 |
| TSH-FN-02 | Tishomingo Line EPA | Operations center | NMS | full | fiber | 24.9.1 |
| TSH-SUB-01 | Tishomingo Line EPA | College St sub | NMS | edge | lte | 24.7.2 |
| TSH-SUB-05 | Tishomingo Line EPA | Walnut Grove sub | NMS | edge | microwave | 24.9.1 |
| CFK-FN-03 | Caney Forks EC | Warehouse/DR | NSH | full | cable | 24.9.1 |
| CFK-SUB-03 | Caney Forks EC | Old Mill sub | NSH | edge | lte | 24.9.1 |
| CFK-SUB-06 | Caney Forks EC | Oak Street sub | NSH | edge | fiber | 24.9.1 |
| DKR-FN-03 | Duck River Bend EMC | Warehouse/DR | NSH | full | cable | 24.9.1 |
| DKR-SUB-08 | Duck River Bend EMC | Hwy 11 sub | NSH | edge | fiber | 24.7.2 |
| HRP-FN-05 | Harpeth Rural Electric | District office B | NSH | full | cable | 24.7.2 |
| STR-FN-04 | Stones Crossing EMC | District office A | NSH | full | fiber | 24.7.2 |
| STR-SUB-02 | Stones Crossing EMC | College St sub | NSH | edge | microwave | 24.7.2 |
| STR-SUB-04 | Stones Crossing EMC | Depot sub | NSH | edge | microwave | 24.9.1 |
| ERW-SUB-01 | Erwin Gap Utilities | North sub | TRI | edge | fiber | 24.9.1 |
| ERW-SUB-03 | Erwin Gap Utilities | College St sub | TRI | edge | lte | 24.9.1 |
| HLR-SUB-04 | Holston Ridge Energy | North sub | TRI | edge | lte | 24.7.2 |
| NLV-FN-02 | Nolichucky Valley EC | Operations center | TRI | full | fiber | 24.9.1 |
| NLV-SUB-02 | Nolichucky Valley EC | West Primary sub | TRI | edge | lte | 24.9.1 |
| NLV-SUB-03 | Nolichucky Valley EC | Airport sub | TRI | edge | lte | 24.9.1 |
| NLV-SUB-04 | Nolichucky Valley EC | Mill Creek sub | TRI | edge | fiber | 24.9.1 |
| WTG-SUB-01 | Watauga Forks Power | North sub | TRI | edge | fiber | 24.7.2 |

**Sheet: Notes**

| How the figures were worked out |   |
|---|---|
| Source | peersim 2.3 output, scored with score\_runs.py. Both are in WR-TR-031\_Run\_Files.zip with the run files. The measures are those in section 5 of WR-TP-014 Rev C. |
| Eligible pairs | A node that came up exactly 60 s before a block was made, or went down exactly 5 s after, is counted. S2 power events fall on the same seconds as blocks, so this matters there. A block made exactly 5 s before the end of the run is counted. |
| Connected | A path between two settled nodes may pass through a node that is live but not yet settled. |
| Dial target in S4 | Judged on the connections a node opened itself. Snapshots are 10 s apart, so join times are rounded up to the next 10 s. |
| Effect of these choices | Scored the stricter way (intervals without their end points, settled nodes only), S2 and S3 give the same pass or fail for every criterion. |
| Cross-check | Delay, coverage, connectivity and fewest-peers figures were recalculated with separate code for all 37 runs and agreed. |
| LTE data | Scaled from the counted period (run length less 120 s warm-up) to 30 days. 1 GB = 1,000,000,000 bytes. Consensus votes and discovery packets are not modeled. |
| 13 % growth | 292 nodes divided by 258. An illustration of block sizes growing in step with the node count, not a forecast. |
| Nodes | Five retired nodes in the inventory are left out, as the plan specifies. |

## WR-TR-031\_Run\_Files.zip

[Open the file](output/WR-TR-031_Run_Files.zip) · ZIP archive, 93 KB

```
WR-TR-031_run_files/figures_extra/snapshots.csv  (54,397 bytes)
WR-TR-031_run_files/figures_extra/lte_nodes.csv  (42,822 bytes)
WR-TR-031_run_files/figures_extra/per_run.csv  (2,963 bytes)
WR-TR-031_run_files/runfiles/S4-A-103.json  (480 bytes)
WR-TR-031_run_files/runfiles/S3-B-101.json  (517 bytes)
WR-TR-031_run_files/runfiles/S1-C-102.json  (320 bytes)
WR-TR-031_run_files/runfiles/S2-A-103.json  (512 bytes)
WR-TR-031_run_files/runfiles/S3-C-101.json  (518 bytes)
WR-TR-031_run_files/runfiles/S2-C-101.json  (514 bytes)
WR-TR-031_run_files/runfiles/S4-B-102.json  (481 bytes)
WR-TR-031_run_files/runfiles/S4-C-101.json  (482 bytes)
WR-TR-031_run_files/runfiles/S4-A-102.json  (480 bytes)
WR-TR-031_run_files/runfiles/S2-C-102.json  (514 bytes)
WR-TR-031_run_files/runfiles/S1-B-102.json  (319 bytes)
WR-TR-031_run_files/runfiles/S2-A-101.json  (512 bytes)
WR-TR-031_run_files/runfiles/S2-B-103.json  (513 bytes)
WR-TR-031_run_files/runfiles/S3-B-103.json  (517 bytes)
WR-TR-031_run_files/runfiles/S4-B-103.json  (481 bytes)
WR-TR-031_run_files/runfiles/S2-C-103.json  (514 bytes)
WR-TR-031_run_files/runfiles/S4-B-101.json  (481 bytes)
WR-TR-031_run_files/runfiles/S1-A-102.json  (318 bytes)
WR-TR-031_run_files/runfiles/S1-B-103.json  (319 bytes)
WR-TR-031_run_files/runfiles/S2-B-102.json  (513 bytes)
WR-TR-031_run_files/runfiles/S2-B-101.json  (513 bytes)
WR-TR-031_run_files/runfiles/S4-A-101.json  (480 bytes)
WR-TR-031_run_files/runfiles/S4-C-102.json  (482 bytes)
WR-TR-031_run_files/runfiles/S3-A-103.json  (516 bytes)
WR-TR-031_run_files/runfiles/S3-B-102.json  (517 bytes)
WR-TR-031_run_files/runfiles/S3-C-103.json  (518 bytes)
WR-TR-031_run_files/runfiles/S1-A-103.json  (318 bytes)
WR-TR-031_run_files/runfiles/S4-C-103.json  (482 bytes)
WR-TR-031_run_files/runfiles/S1-C-103.json  (320 bytes)
WR-TR-031_run_files/runfiles/S1-B-101.json  (319 bytes)
WR-TR-031_run_files/runfiles/S1-C-101.json  (320 bytes)
WR-TR-031_run_files/runfiles/S3-C-102.json  (518 bytes)
WR-TR-031_run_files/runfiles/S2-A-102.json  (512 bytes)
WR-TR-031_run_files/runfiles/S1-A-101.json  (318 bytes)
WR-TR-031_run_files/runfiles/S3-A-102.json  (516 bytes)
WR-TR-031_run_files/runfiles/S3-A-101.json  (516 bytes)
WR-TR-031_run_files/run_extra.py  (2,292 bytes)
WR-TR-031_run_files/run_matrix.py  (594 bytes)
WR-TR-031_run_files/README.md  (1,499 bytes)
WR-TR-031_run_files/nodes_2026-12-07.csv  (28,867 bytes)
WR-TR-031_run_files/figures/snapshots.csv  (70,966 bytes)
WR-TR-031_run_files/figures/lte_nodes.csv  (101,614 bytes)
WR-TR-031_run_files/figures/per_run.csv  (6,165 bytes)
WR-TR-031_run_files/score_runs.py  (10,062 bytes)
WR-TR-031_run_files/region_rtt.csv  (386 bytes)
WR-TR-031_run_files/link_classes.csv  (318 bytes)
WR-TR-031_run_files/peersim.py  (19,394 bytes)
WR-TR-031_run_files/run_reference.json  (298 bytes)
WR-TR-031_run_files/runfiles_extra/X3a-B-103.json  (305 bytes)
WR-TR-031_run_files/runfiles_extra/X3a-B-101.json  (305 bytes)
WR-TR-031_run_files/runfiles_extra/X2a-B-101.json  (345 bytes)
WR-TR-031_run_files/runfiles_extra/X3a-B-102.json  (305 bytes)
WR-TR-031_run_files/runfiles_extra/X2b-B-102.json  (370 bytes)
WR-TR-031_run_files/runfiles_extra/X2a-B-102.json  (345 bytes)
WR-TR-031_run_files/runfiles_extra/X1-B-101.json  (518 bytes)
WR-TR-031_run_files/runfiles_extra/X2a-B-103.json  (345 bytes)
WR-TR-031_run_files/runfiles_extra/X1-B-102.json  (518 bytes)
WR-TR-031_run_files/runfiles_extra/X2b-B-101.json  (370 bytes)
WR-TR-031_run_files/runfiles_extra/X3b-B-101.json  (503 bytes)
WR-TR-031_run_files/runfiles_extra/X1-B-103.json  (518 bytes)
WR-TR-031_run_files/runfiles_extra/X3b-B-102.json  (503 bytes)
WR-TR-031_run_files/runfiles_extra/X3b-B-103.json  (503 bytes)
WR-TR-031_run_files/runfiles_extra/X2b-B-103.json  (370 bytes)
WR-TR-031_run_files/runfiles_extra/X4-B-101.json  (320 bytes)
WR-TR-031_run_files/make_runfiles.py  (2,084 bytes)
WR-TR-031_run_files/README_peersim.md  (5,161 bytes)
```
