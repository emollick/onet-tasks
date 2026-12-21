# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## README\_peersim.md

[Open the file](inputs/README_peersim.md) · text, 5 KB

# peersim 2.3

Peer network test harness for the CommonLedger network. It models the peer layer
of our node client (discovery, dialing, slot limits, keepalive, block gossip,
catch-up sync) over the real node list. Maintainer: Reggie Kaplan, Ledger Platform.

    python peersim.py runfiles/S1-A-101.json
    python peersim.py runfiles/S1-A-101.json --out somewhere/else --data folder/with/csvs

Needs Python 3.8+ and nothing else. A run takes 2 to 10 seconds. The same run
file and seed give the same output on any machine. Output goes to
`results/<run_id>/` unless you say otherwise. The CSV inputs are looked for next
to the script unless you pass `--data`.

## Inputs

| File | What it is |
|---|---|
| `nodes_2026-12-07.csv` | Node inventory export. `status` is `in_service`, `planned` (January joiners) or `retired`. A run only loads the statuses in `include_status`. |
| `region_rtt.csv` | Round-trip ms between regions, October medians from the monitoring probes |
| `link_classes.csv` | Access link behavior. `access_ms` is one way, per end. `uplink_kbps` is the ledger's share. |

Regions: CHA Chattanooga, KNX Knoxville, TRI Tri-Cities, NSH Nashville, MEM
Jackson/Memphis, HSV Huntsville, NGA North Georgia, NMS North Mississippi.
`accepts_inbound = N` means the node sits behind carrier NAT or a utility
firewall and can only dial out.

## Run file

See `run_reference.json` for a complete one.

| Key | Meaning |
|---|---|
| `run_id`, `seed` | Name of the run; integer seed |
| `profile.dial_target` | Outbound peers each node tries to hold |
| `profile.max_peers` | Total peers, inbound and outbound |
| `profile.refresh_s` | Peer rotation interval. 0 = off |
| `include_status` | Inventory statuses to load |
| `warmup_s` | Peering only, no blocks, nothing counted |
| `duration_s` | End of the run, counted from 0 and including the warm-up |
| `snapshot_every_s` | Spacing of `peers.csv` snapshots, starting at the end of warm-up |
| `down_at_start` | Optional. A `select` for nodes that start powered off |
| `events` | List of events, below. Times are seconds from the start of the run |

```json
{"at_s": 300, "action": "stop",  "select": {"node_id": ["HMB-FN-01", "HMB-FN-02"]}}
{"at_s": 420, "action": "start", "select": {"node_id": ["HMB-FN-01", "HMB-FN-02"]}}
{"at_s": 300, "action": "cut",     "regions": ["MEM", "NMS"]}
{"at_s": 600, "action": "restore", "regions": ["MEM", "NMS"]}
{"at_s": 300, "action": "churn", "select": {"role": "full"}, "count": 2, "every_s": 20, "down_s": 60, "until_s": 600}
```

`select` can use `node_id`, `region`, `link_class`, `role` and `status`; a node
must match all the keys given, and each key takes one value or a list. `cut`
separates the named regions from everything else; they still reach each other.
`churn` takes `count` random nodes from the selection down every `every_s`
seconds, each for `down_s`, with the first group at `at_s` and none at or after
`until_s`.

## Output

| File | Columns |
|---|---|
| `blocks.csv` | `block`, `minted_ms`, `proposer`, `bytes` |
| `seen.csv` | One row the first time each node holds each block: `seen_ms` and `via` (`mint` at the proposer, `push`, `fetch` after an announcement, `sync` for catch-up) |
| `peers.csv` | Live connections at each snapshot: `t_s`, `dialer`, `listener`. One row per connection |
| `state.csv` | `down`, `up`, `cut`, `restored` per node, with time |
| `traffic.csv` | Per node after warm-up: bytes in and out on the wire, full blocks received, how many of those were duplicates, announcements, dials refused or unanswered |
| `run.json` | Copy of the run file |

All times are ms from the start of the run unless the column says `_s`.

## What is and isn't modeled

- Blocks come every 5 s, round robin over the seven validators. A proposer that
  is down or cut off is skipped. Once a minute a block carries the meter batch
  (38 to 54 KB); the rest are 6 to 13 KB. Sizes were fitted to November.
- A node pushes each new block to ceil(sqrt(peers)) of its peers and announces
  it to the others. A node that hears an announcement waits 500 ms for a push,
  then fetches. These are client constants, not profile settings.
- A silent peer holds its slot until keepalive expires, 15 to 30 s.
- With rotation on, a node that holds its dial target dials one extra peer each
  interval and, if that peer answers, drops the outbound peer it has held
  longest. With it off, a node that holds its dial target dials nobody.
- Boot nodes are only an entry point for a node with no peers. They get no
  special treatment after that.
- Consensus votes and discovery packets are left out. Both are small. There is
  no transaction gossip on our network; the utilities submit through the API.
- Downlink limits are not modeled.

## Checking your setup

`run_reference.json` is today's network (258 nodes in service) on the current
settings. Using the measures in section 5 of WR-TP-014 you should get:

| | T50 | T95 | T99 | Seen within 5 s | Highest LTE line, 30 days |
|---|---|---|---|---|---|
| Reference run | 133 ms | 626 ms | 826 ms | 100 % | 34.8 GB |
| Field capture, Nov 2 to 4, 2026 | 139 ms | 655 ms | 871 ms | 99.98 % | 33.1 GB |

## WR-TP-014\_RevC\_Peer\_Network\_Test\_Plan.docx

[Open the file](inputs/WR-TP-014_RevC_Peer_Network_Test_Plan.docx) · Word document, 40 KB

**Peer Network Test Plan: January 2027 Peer Settings**

CommonLedger production network \| Change record CHG-2026-0418

| **Rev** | **Date**   | **By**    | **Change**                                                                      |
|---------|------------|-----------|---------------------------------------------------------------------------------|
| A       | 2026-11-12 | R. Kaplan | First issue                                                                     |
| B       | 2026-11-24 | R. Kaplan | Added cold join (S4) for Toe River Highlands and Pickwick Shoals                |
| C       | 2026-12-08 | R. Kaplan | December 7 node export. LTE allotment set with A. Roberts. Approved: A. Marquez |

#### 1. Purpose

CommonLedger carries meter-data attestations and demand-response settlement for our member utilities. It runs 258 nodes today at member offices, substations and colocation sites. Two more utilities bring 34 nodes in January, for 292.

On October 22, 2026 a fiber cut isolated the Tri-Cities region for 52 minutes. When the path came back, the Tri-Cities nodes did not rejoin the rest of the network. They stayed behind until Member Network Operations restarted several of them by hand. This plan tests whether different peer settings fix that on the 292-node network, and what they cost in speed and in LTE data.

#### 2. Peer profiles under test

| **Profile** | **Dial target** | **Max peers** | **Rotation** | **Notes**                             |
|-------------|-----------------|---------------|--------------|---------------------------------------|
| A           | 5               | 20            | Off          | Current production settings           |
| B           | 8               | 30            | 60 s         | Candidate                             |
| C           | 14              | 50            | 60 s         | Candidate. Vendor’s published default |

Rotation is new to us. The client turns it on only when the dial target is 8 or more, so A with rotation is not an option. All nodes will be on client 24.10 before the January push.

#### 3. Scenarios

Run with peersim 2.3. Warm-up is 120 s in every scenario. Snapshots are every 30 s, except every 10 s in S4. All times below are seconds from the start of the run.

| **ID** | **Scenario**          | **Nodes**                               | **Ends at** | **What happens**                                                        |
|--------|-----------------------|-----------------------------------------|-------------|-------------------------------------------------------------------------|
| S1     | Steady state          | In service + planned (292)              | 1020        | Nothing. Normal operation.                                              |
| S2     | LTE churn             | In service + planned (292)              | 1020        | From 180 until 960, every 15 s, 5 random LTE nodes lose power for 45 s. |
| S3     | Region cut and return | In service + planned (292)              | 1500        | TRI is cut off from all other regions at 240 and restored at 840.       |
| S4     | Cold join             | In service at start; planned nodes join | 900         | The 34 planned nodes are down at the start and all power on at 240.     |

#### 4. Test matrix

Every profile in every scenario with seeds 101, 102 and 103: 3 × 4 × 3 = 36 runs. Name each run scenario-profile-seed, for example S3-B-102.

#### 5. Measures

- **Eligible pair.** A node and a block, where the node was up and not cut off from 60 s before the block was minted until 5 s after. A node that has been up since the start of the run always meets the 60 s. Leave out blocks minted in the last 5 s of the run, and leave out the proposer’s own copy.

- **T50, T95, T99.** Percentiles of arrival delay (seen minus minted) over all eligible pairs in a run, nearest rank. A pair never seen counts as later than any that was.

- **Coverage.** Share of eligible pairs seen within 5 s, one block period.

- **Connected.** At a snapshot, every settled node can reach every other settled node through live connections. A node is settled once it has been up for 30 s. In S3, count the Tri-Cities nodes as up throughout.

- **Rejoin time (S3).** From restoration until the last Tri-Cities node holds every block minted before restoration.

- **Join time (S4).** From power-on until every planned node has been seen at its dial target in a snapshot and holds every block minted before power-on. Report the later of the two.

- **LTE data.** Bytes in plus bytes out for each LTE node, scaled from the counted period to 30 days. 1 GB = 10⁹ bytes.

#### 6. Acceptance criteria

| **No.** | **Scenario** | **Criterion**                                                                                           |
|---------|--------------|---------------------------------------------------------------------------------------------------------|
| 1       | S1           | T95 no more than 750 ms and T99 no more than 1,000 ms                                                   |
| 2       | S1, S2       | Coverage at least 99.9 %                                                                                |
| 3       | S1, S2       | Connected at every snapshot, and no settled node with fewer than 3 peers                                |
| 4       | S3           | Rejoin time no more than 120 s, and connected at every snapshot from 120 s after restoration to the end |
| 5       | S4           | Join time no more than 120 s                                                                            |
| 6       | S1           | No LTE node above 40 GB per 30 days                                                                     |

A profile meets a criterion only if all three seeds meet it. Criterion 6 comes from the 50 GB data plan on the substation routers; the other 10 GB is held for SCADA polling and remote access.

The recommended profile is the one that meets all six. If more than one does, recommend the one that uses less LTE data. If none does, name the closest and what stops it.

#### 7. Run report

The report goes to the change board under number WR-TR-031. It gives the recommendation, the result of each profile against each criterion with the measured figures, what the network did in each scenario and why, and any limits on what the results show. Keep the run files and the per-run figures with it, so that anyone can repeat the test.

## link\_classes.csv

[Open the file](inputs/link_classes.csv) · CSV table, 1 KB

| link\_class | access\_ms | jitter\_ms | loss\_pct | uplink\_kbps | basis |
|---|---|---|---|---|---|
| fiber | 1.5 | 1 | 0.01 | 100000 | Member fiber and colo cross-connects |
| cable | 9 | 6 | 0.10 | 10000 | Business cable; upstream tier at most offices |
| microwave | 6 | 8 | 0.25 | 6000 | Licensed PtP backhaul; ledger VLAN share |
| lte | 38 | 30 | 0.60 | 2500 | Sept 2026 drive test; median substation uplink |

## nodes\_2026-12-07.csv

[Open the file](inputs/nodes_2026-12-07.csv) · CSV table, 28 KB

| node\_id | member | member\_name | site | region | role | link\_class | accepts\_inbound | client | status | commissioned |
|---|---|---|---|---|---|---|---|---|---|---|
| WRU-VAL-01 | WRU | Walden Ridge Utility Services | Broad St data hall | CHA | validator | fiber | Y | 24.10.0 | in\_service | 2024-04-11 |
| WRU-VAL-02 | WRU | Walden Ridge Utility Services | Broad St data hall | CHA | validator | fiber | Y | 24.10.0 | in\_service | 2024-05-12 |
| WRU-VAL-03 | WRU | Walden Ridge Utility Services | Knoxville colo | KNX | validator | fiber | Y | 24.10.0 | in\_service | 2024-06-13 |
| WRU-VAL-04 | WRU | Walden Ridge Utility Services | Johnson City colo | TRI | validator | fiber | Y | 24.10.0 | in\_service | 2024-07-14 |
| WRU-VAL-05 | WRU | Walden Ridge Utility Services | Nashville colo | NSH | validator | fiber | Y | 24.10.0 | in\_service | 2024-03-15 |
| WRU-VAL-06 | WRU | Walden Ridge Utility Services | Jackson colo | MEM | validator | fiber | Y | 24.10.0 | in\_service | 2024-04-16 |
| WRU-VAL-07 | WRU | Walden Ridge Utility Services | Huntsville colo | HSV | validator | fiber | Y | 24.10.0 | in\_service | 2024-05-17 |
| WRU-BOOT-01 | WRU | Walden Ridge Utility Services | Broad St data hall | CHA | boot | fiber | Y | 24.10.0 | in\_service | 2024-03-11 |
| WRU-BOOT-02 | WRU | Walden Ridge Utility Services | Nashville colo | NSH | boot | fiber | Y | 24.10.0 | in\_service | 2024-03-11 |
| WRU-BOOT-03 | WRU | Walden Ridge Utility Services | Knoxville colo | KNX | boot | fiber | Y | 24.10.0 | in\_service | 2024-03-11 |
| HMB-FN-01 | HMB | Hamby Electric Cooperative | HQ | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-06-18 |
| HMB-FN-02 | HMB | Hamby Electric Cooperative | Operations center | CHA | full | fiber | Y | 24.10.0 | in\_service | 2025-06-02 |
| HMB-FN-03 | HMB | Hamby Electric Cooperative | Warehouse/DR | CHA | full | fiber | Y | 24.9.1 | in\_service | 2025-06-14 |
| HMB-FN-04 | HMB | Hamby Electric Cooperative | District office A | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-05-22 |
| HMB-SUB-01 | HMB | Hamby Electric Cooperative | Walnut Grove sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2026-04-01 |
| HMB-SUB-02 | HMB | Hamby Electric Cooperative | Hwy 41 sub | CHA | edge | lte | N | 24.9.1 | in\_service | 2026-07-18 |
| HMB-SUB-03 | HMB | Hamby Electric Cooperative | Dry Creek sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2026-06-06 |
| HMB-SUB-04 | HMB | Hamby Electric Cooperative | North sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2024-11-23 |
| HMB-SUB-05 | HMB | Hamby Electric Cooperative | East Primary sub | CHA | edge | fiber | N | 24.10.0 | in\_service | 2026-10-28 |
| HMB-SUB-06 | HMB | Hamby Electric Cooperative | Oak Street sub | CHA | edge | cable | Y | 24.10.0 | in\_service | 2026-11-24 |
| SQB-FN-01 | SQB | Sequatchie Bend EMC | HQ | CHA | full | fiber | Y | 24.10.0 | in\_service | 2025-07-18 |
| SQB-FN-02 | SQB | Sequatchie Bend EMC | Operations center | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-09-01 |
| SQB-FN-03 | SQB | Sequatchie Bend EMC | Warehouse/DR | CHA | full | cable | N | 24.10.0 | in\_service | 2025-06-17 |
| SQB-FN-04 | SQB | Sequatchie Bend EMC | District office A | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-04-17 |
| SQB-SUB-01 | SQB | Sequatchie Bend EMC | Shiloh sub | CHA | edge | microwave | Y | 24.10.0 | in\_service | 2025-05-05 |
| SQB-SUB-02 | SQB | Sequatchie Bend EMC | South sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2024-05-20 |
| SQB-SUB-03 | SQB | Sequatchie Bend EMC | Bluff sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2025-02-17 |
| SQB-SUB-04 | SQB | Sequatchie Bend EMC | Bypass sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2026-05-03 |
| SQB-SUB-05 | SQB | Sequatchie Bend EMC | Sawmill sub | CHA | edge | lte | N | 24.9.1 | in\_service | 2026-01-20 |
| SQB-SUB-06 | SQB | Sequatchie Bend EMC | College St sub | CHA | edge | microwave | N | 24.10.0 | retired | 2025-07-26 |
| SQB-SUB-07 | SQB | Sequatchie Bend EMC | Ridgecrest sub | CHA | edge | fiber | Y | 24.9.1 | in\_service | 2024-04-06 |
| SQB-SUB-08 | SQB | Sequatchie Bend EMC | Ferry Rd sub | CHA | edge | lte | N | 24.9.1 | in\_service | 2026-01-08 |
| SQB-SUB-09 | SQB | Sequatchie Bend EMC | Union Grove sub | CHA | edge | lte | N | 24.10.0 | retired | 2025-07-24 |
| RDB-FN-01 | RDB | Red Bank Road Utility District | HQ | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-05-27 |
| RDB-FN-02 | RDB | Red Bank Road Utility District | Operations center | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-04-07 |
| RDB-FN-03 | RDB | Red Bank Road Utility District | Warehouse/DR | CHA | full | cable | N | 24.9.1 | in\_service | 2025-05-01 |
| RDB-SUB-01 | RDB | Red Bank Road Utility District | South sub | CHA | edge | cable | Y | 24.9.1 | in\_service | 2025-06-06 |
| RDB-SUB-02 | RDB | Red Bank Road Utility District | Depot sub | CHA | edge | fiber | N | 24.10.0 | in\_service | 2026-08-22 |
| RDB-SUB-03 | RDB | Red Bank Road Utility District | Oak Street sub | CHA | edge | microwave | Y | 24.9.1 | in\_service | 2025-04-26 |
| OCW-FN-01 | OCW | Ocowee Electric | HQ | CHA | full | fiber | Y | 24.10.0 | in\_service | 2025-05-17 |
| OCW-FN-02 | OCW | Ocowee Electric | Operations center | CHA | full | cable | Y | 24.10.0 | in\_service | 2025-05-21 |
| OCW-FN-03 | OCW | Ocowee Electric | Warehouse/DR | CHA | full | cable | Y | 24.10.0 | in\_service | 2025-05-27 |
| OCW-SUB-01 | OCW | Ocowee Electric | Sawmill sub | CHA | edge | microwave | N | 24.10.0 | in\_service | 2024-11-19 |
| OCW-SUB-02 | OCW | Ocowee Electric | Chestnut sub | CHA | edge | cable | Y | 24.10.0 | in\_service | 2025-10-26 |
| OCW-SUB-03 | OCW | Ocowee Electric | Quarry sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2026-07-12 |
| OCW-SUB-04 | OCW | Ocowee Electric | Tower Rd sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2024-09-23 |
| OCW-SUB-05 | OCW | Ocowee Electric | Spring Creek sub | CHA | edge | microwave | Y | 24.10.0 | in\_service | 2025-05-16 |
| BLG-FN-01 | BLG | Bledsoe Gap Power Board | HQ | CHA | full | fiber | Y | 24.10.0 | in\_service | 2024-05-06 |
| BLG-FN-02 | BLG | Bledsoe Gap Power Board | Operations center | CHA | full | fiber | Y | 24.10.0 | in\_service | 2025-07-09 |
| BLG-SUB-01 | BLG | Bledsoe Gap Power Board | Shiloh sub | CHA | edge | lte | N | 24.10.0 | in\_service | 2026-08-12 |
| BLG-SUB-02 | BLG | Bledsoe Gap Power Board | Walnut Grove sub | CHA | edge | fiber | N | 24.10.0 | in\_service | 2025-03-04 |
| BLG-SUB-03 | BLG | Bledsoe Gap Power Board | North sub | CHA | edge | lte | N | 24.9.1 | in\_service | 2026-03-16 |
| BLG-SUB-04 | BLG | Bledsoe Gap Power Board | Hwy 11 sub | CHA | edge | cable | Y | 24.10.0 | in\_service | 2024-09-10 |
| BLG-SUB-05 | BLG | Bledsoe Gap Power Board | Cross Roads sub | CHA | edge | fiber | N | 24.9.1 | in\_service | 2024-09-21 |
| TLC-FN-01 | TLC | Tellico Plains Light &amp; Power | HQ | KNX | full | fiber | Y | 24.10.0 | in\_service | 2025-06-02 |
| TLC-FN-02 | TLC | Tellico Plains Light &amp; Power | Operations center | KNX | full | fiber | N | 24.10.0 | in\_service | 2025-04-28 |
| TLC-FN-03 | TLC | Tellico Plains Light &amp; Power | Warehouse/DR | KNX | full | cable | Y | 24.10.0 | in\_service | 2024-08-06 |
| TLC-SUB-01 | TLC | Tellico Plains Light &amp; Power | Cedar Grove sub | KNX | edge | lte | N | 24.10.0 | in\_service | 2024-04-26 |
| TLC-SUB-02 | TLC | Tellico Plains Light &amp; Power | Airport sub | KNX | edge | fiber | Y | 24.10.0 | in\_service | 2024-01-22 |

… (238 more rows in the original file)

## peersim.py

[Open the file](inputs/peersim.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""peersim - peer network test harness for the CommonLedger network

Discrete-event model of the node client's peer layer: discovery and dialing,
inbound slot limits, keepalive timeouts, block push / announce / fetch, and
catch-up sync. Node list, region round-trip times and access-link classes are
read from CSV, so the run uses the real network layout.

    python peersim.py RUNFILE.json [--out DIR] [--data DIR]

Standard library only, Python 3.8 or later. The same run file and seed always
give the same output. See README_peersim.md for the run file and output files.

Walden Ridge Utility Services, Ledger Platform.  Maintainer: R. Kaplan
v2.3  2026-11-19  sync announces new head; stale slots count against max_peers
v2.2  2026-09-03  churn event, link class filter
v2.0  2026-06-11  rewrite, per-sender uplink queue
"""
import argparse
import csv
import heapq
import json
import math
import os
import random
import sys

VERSION = "2.3"

# Client constants (node client 24.x defaults; not part of a peer profile)
BLOCK_PERIOD_MS = 5000
DIAL_TICK_MS = 10000          # each node checks its outbound slots this often
DIALS_PER_TICK = 3            # dial attempts per check
KEEPALIVE_MIN_MS = 15000      # a silent peer is dropped after 15 to 30 s
KEEPALIVE_MAX_MS = 30000
ANNOUNCE_WAIT_MS = 500        # wait for a push before fetching an announced block
FETCH_TIMEOUT_MS = 3000
SYNC_TIMEOUT_MS = 10000
SYNC_BATCH = 64
ANNOUNCE_BYTES = 130
REQUEST_BYTES = 160
WIRE_OVERHEAD = 1.06          # TCP/IP and framing
HEADER_CHECK_MS = 4
IMPORT_MS = {"validator": 15, "boot": 15, "full": 25, "edge": 60}


class Node:
    __slots__ = ("idx", "id", "region", "link", "role", "inbound", "status",
                 "up", "peers", "out", "have", "head", "base", "waiting",
                 "syncing", "uplink_free", "bytes_in", "bytes_out", "full_in",
                 "dup_in", "ann_in", "dial_fail", "known")

    def __init__(self, idx, row):
        self.idx = idx
        self.id = row["node_id"]
        self.region = row["region"]
        self.link = row["link_class"]
        self.role = row["role"]
        self.inbound = row["accepts_inbound"] == "Y"
        self.status = row["status"]
        self.up = True
        self.peers = {}          # peer idx -> connection number
        self.out = {}            # peers this node dialed, oldest first
        self.have = {}           # block -> True
        self.head = 0            # highest block held
        self.base = 0            # every block up to here is held
        self.waiting = {}        # announced, not yet held: block -> True
        self.syncing = 0         # time the current sync request expires
        self.uplink_free = 0.0
        self.known = {}          # (block, peer idx) -> True
        self.bytes_in = self.bytes_out = 0
        self.full_in = self.dup_in = self.ann_in = 0
        self.dial_fail = 0


class Sim:
    def __init__(self, run, data_dir):
        self.run = run
        self.profile = run["profile"]
        self.rng = random.Random(run["seed"])
        self.warmup = int(run.get("warmup_s", 120) * 1000)
        self.end = int(run["duration_s"] * 1000)
        self.snap_every = int(run.get("snapshot_every_s", 30) * 1000)
        self.q = []
        self.n_ev = 0
        self.now = 0.0
        self.conn_no = 0
        self.cut = {}            # regions currently cut off from the rest
        self.load(data_dir)
        self.blocks = []         # (block, minted_ms, proposer id, bytes)
        self.size = {}
        self.seen = []
        self.state_log = []
        self.snaps = []

    # ---- input -----------------------------------------------------------
    def load(self, d):
        inc = self.run.get("include_status", ["in_service"])
        with open(os.path.join(d, self.run["nodes"]), newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["status"] in inc]
        self.nodes = [Node(i, r) for i, r in enumerate(rows)]
        self.by_id = {n.id: n for n in self.nodes}
        with open(os.path.join(d, self.run.get("rtt", "region_rtt.csv")), newline="", encoding="utf-8") as f:
            self.rtt = {}
            for r in csv.DictReader(f):
                a = r.pop("region")
                for b, v in r.items():
                    self.rtt[a, b] = float(v)
        with open(os.path.join(d, self.run.get("links", "link_classes.csv")), newline="", encoding="utf-8") as f:
            self.links = {r["link_class"]: {k: float(v) for k, v in r.items()
                                            if k in ("access_ms", "jitter_ms", "loss_pct", "uplink_kbps")}
                          for r in csv.DictReader(f)}
        self.listeners = [n.idx for n in self.nodes if n.inbound]
        self.validators = [n for n in self.nodes if n.role == "validator"]
        self.boot = [n.idx for n in self.nodes if n.role == "boot"]

    def select(self, sel):
        """Nodes matching every key in sel (node_id, region, link_class, role, status)."""
        keys = {"node_id": "id", "region": "region", "link_class": "link",
                "role": "role", "status": "status"}
        bad = [k for k in sel if k not in keys]
        if bad:
            sys.exit("unknown select key: %s" % ", ".join(bad))
        out = self.nodes
        for k, want in sel.items():
            want = want if isinstance(want, list) else [want]
            out = [n for n in out if getattr(n, keys[k]) in want]
        if not out:
            sys.exit("select matches no nodes: %r" % (sel,))
        return out

    # ---- helpers ---------------------------------------------------------
    def at(self, t, fn, *args):
        self.n_ev += 1
        heapq.heappush(self.q, (t, self.n_ev, fn, args))

    def pick(self, seq):
        return seq[int(self.rng.random() * len(seq))]

    def reachable(self, a, b):
        return (a.region in self.cut) == (b.region in self.cut)

    def live(self, a, b, conn):
        return (a.up and b.up and a.peers.get(b.idx) == conn
                and b.peers.get(a.idx) == conn and self.reachable(a, b))

    def send(self, a, b, size, fn, *args):
        """Queue size bytes on a's uplink and deliver to b, if still connected."""
        conn = a.peers.get(b.idx)
        la, lb = self.links[a.link], self.links[b.link]
        wire = size * WIRE_OVERHEAD
        start = max(self.now, a.uplink_free)
        a.uplink_free = start + wire * 8 / la["uplink_kbps"]
        rtt = self.rtt[a.region, b.region] + 2 * (la["access_ms"] + lb["access_ms"])
        delay = rtt / 2 + self.rng.random() * (la["jitter_ms"] + lb["jitter_ms"])
        packets = math.ceil(size / 1400)
        p_loss = 1 - (1 - (la["loss_pct"] + lb["loss_pct"]) / 100) ** packets
        if self.rng.random() < p_loss:
            delay += max(200, 2 * rtt)          # one retransmission timeout
        if self.now >= self.warmup:
            a.bytes_out += wire
        self.at(a.uplink_free + delay, self.deliver, a, b, conn, wire, fn, args)

    def deliver(self, a, b, conn, wire, fn, args):
        if conn is None or not self.live(a, b, conn):
            return
        if self.now >= self.warmup:
            b.bytes_in += wire
        fn(b, a, *args)

    # ---- peers -----------------------------------------------------------
    def connect(self, a, b):
        self.conn_no += 1
        a.peers[b.idx] = b.peers[a.idx] = self.conn_no
        a.out[b.idx] = True
        b.out.pop(a.idx, None)
        self.at(self.now + self.rtt[a.region, b.region], self.status, a, b, self.conn_no)

    def status(self, a, b, conn):
        """Both ends compare heads once connected; the one behind syncs."""
        if self.live(a, b, conn):
            if b.head > a.base:
                self.start_sync(a, b)
            if a.head > b.base:
                self.start_sync(b, a)

    def drop(self, a, b, conn):
        if a.peers.get(b.idx) == conn:
            del a.peers[b.idx]
            a.out.pop(b.idx, None)
        if b.peers.get(a.idx) == conn:
            del b.peers[a.idx]
            b.out.pop(a.idx, None)

    def drop_one_side(self, a, b, conn):
        """Keepalive timeout at a for a peer that has gone silent."""
        if a.peers.get(b.idx) == conn and not self.live(a, b, conn):
            del a.peers[b.idx]
            a.out.pop(b.idx, None)

    def timeout(self):
        return KEEPALIVE_MIN_MS + self.rng.random() * (KEEPALIVE_MAX_MS - KEEPALIVE_MIN_MS)

    def try_dial(self, a, target=None):
        b = self.nodes[self.pick(self.listeners) if target is None else target]
        if b is a or b.idx in a.peers:
            return None
        limit = self.profile["max_peers"]
        used = len(b.peers) - (1 if a.idx in b.peers else 0)
        if not b.up or not self.reachable(a, b) or used >= limit:
            a.dial_fail += 1
            return None
        self.connect(a, b)
        return b

    def dial_tick(self, a):
        if a.up:
            p = self.profile
            for k in range(DIALS_PER_TICK):
                if len(a.out) >= p["dial_target"] or len(a.peers) >= p["max_peers"]:
                    break
                # a node with no peers at all tries a boot node first
                self.try_dial(a, self.pick(self.boot) if k == 0 and not a.peers else None)
        self.at(self.now + DIAL_TICK_MS, self.dial_tick, a)

    def refresh_tick(self, a):
        """Dial one new peer; if it answers, let go of the longest-held outbound peer."""
        if a.up and len(a.out) >= self.profile["dial_target"] and len(a.peers) <= self.profile["max_peers"]:
            oldest = next(iter(a.out))
            if self.try_dial(a) is not None:
                self.drop(a, self.nodes[oldest], a.peers[oldest])
        self.at(self.now + self.profile["refresh_s"] * 1000, self.refresh_tick, a)

    # ---- blocks ----------------------------------------------------------
    def mint(self, num):
        # round robin; a proposer that is down or cut off is skipped
        n_val = len(self.validators)
        for k in range(n_val):
            v = self.validators[(num + k) % n_val]
            if v.up and v.region not in self.cut:
                break
        else:
            sys.exit("no validator available at %.0f ms" % self.now)
        u = self.rng.random()
        # once a minute a block carries the meter batch
        size = int(38000 + 16000 * u) if num % 12 == 0 else int(6000 + 7000 * u)
        self.size[num] = size
        self.blocks.append((num, int(self.now), v.id, size))
        self.accept(v, num, None, "mint")
        self.at(self.now + BLOCK_PERIOD_MS, self.mint, num + 1)

    def accept(self, n, num, frm, via):
        n.have[num] = True
        n.waiting.pop(num, None)
        n.head = max(n.head, num)
        while n.base + 1 in n.have:
            n.base += 1
        self.seen.append((num, n.id, round(self.now, 1), via))
        if via == "sync":
            return
        self.at(self.now + HEADER_CHECK_MS, self.push, n, num)
        self.at(self.now + HEADER_CHECK_MS + IMPORT_MS[n.role], self.announce, n, num)

    def push(self, n, num):
        """Send the whole block to ceil(sqrt(peers)) peers not known to have it."""
        if not n.up:
            return
        fan = math.ceil(math.sqrt(len(n.peers))) if n.peers else 0
        cand = [i for i in n.peers if (num, i) not in n.known]
        for _ in range(min(fan, len(cand))):
            i = cand.pop(int(self.rng.random() * len(cand)))
            n.known[num, i] = True
            self.send(n, self.nodes[i], self.size[num], self.on_block, num, "push")

    def announce(self, n, num):
        if not n.up:
            return
        for i in list(n.peers):
            if (num, i) not in n.known:
                n.known[num, i] = True
                self.send(n, self.nodes[i], ANNOUNCE_BYTES, self.on_announce, num)

    def on_block(self, n, frm, num, via):
        n.known[num, frm.idx] = True
        if self.now >= self.warmup:
            n.full_in += 1
        if num in n.have:
            if self.now >= self.warmup:
                n.dup_in += 1
            return
        self.accept(n, num, frm, via)
        if n.base < num:
            self.start_sync(n, frm)

    def on_announce(self, n, frm, num):
        n.known[num, frm.idx] = True
        if self.now >= self.warmup:
            n.ann_in += 1
        if num in n.have:
            return
        if n.base < num - 1:
            self.start_sync(n, frm)
        elif num not in n.waiting:
            n.waiting[num] = True
            self.at(self.now + ANNOUNCE_WAIT_MS, self.fetch, n, frm, num)

    def fetch(self, n, frm, num):
        if not n.up or num in n.have:
            return
        if frm.idx not in n.peers:
            holders = [i for i in n.peers if (num, i) in n.known]
            if not holders:
                n.waiting.pop(num, None)
                return
            frm = self.nodes[self.pick(holders)]
        self.send(n, frm, REQUEST_BYTES, self.on_request, num)
        self.at(self.now + FETCH_TIMEOUT_MS, self.fetch, n, frm, num)

    def on_request(self, n, frm, num):
        if num in n.have:
            self.send(n, frm, self.size[num], self.on_block, num, "fetch")

    def start_sync(self, n, frm):
        if n.syncing > self.now:
            return
        want = [b for b in range(n.base + 1, frm.head + 1)
                if b not in n.have and b in frm.have][:SYNC_BATCH]
        if want:
            n.syncing = self.now + SYNC_TIMEOUT_MS
            self.send(n, frm, REQUEST_BYTES, self.on_sync_request, want)

    def on_sync_request(self, n, frm, want):
        self.send(n, frm, sum(self.size[b] for b in want), self.on_sync_blocks, want)

    def on_sync_blocks(self, n, frm, want):
        n.syncing = 0
        for b in want:
            if b not in n.have:
                self.accept(n, b, frm, "sync")
        if frm.head > n.base:
            self.start_sync(n, frm)
        self.at(self.now + IMPORT_MS[n.role], self.announce, n, n.head)

    # ---- scenario --------------------------------------------------------
    def stop(self, n):
        if not n.up:
            return
        n.up = False
        self.state_log.append((int(self.now), n.id, "down"))
        for i, conn in n.peers.items():
            self.at(self.now + self.timeout(), self.drop_one_side, self.nodes[i], n, conn)
        n.peers, n.out, n.waiting = {}, {}, {}
        n.syncing = 0

    def start(self, n):
        if n.up:
            return
        n.up = True
        n.uplink_free = self.now
        self.state_log.append((int(self.now), n.id, "up"))

    def do_cut(self, regions):
        for n in self.nodes:
            if n.region in regions:
                self.state_log.append((int(self.now), n.id, "cut"))
        for r in regions:
            self.cut[r] = True
        for a in self.nodes:
            for i, conn in a.peers.items():
                if not self.reachable(a, self.nodes[i]):
                    self.at(self.now + self.timeout(), self.drop_one_side, a, self.nodes[i], conn)

    def do_restore(self, regions):
        for n in self.nodes:
            if n.region in regions:
                self.state_log.append((int(self.now), n.id, "restored"))
        for r in regions:
            self.cut.pop(r, None)

    def churn_tick(self, e, pool):
        if self.now >= e["until_s"] * 1000:
            return
        ups = [n for n in pool if n.up]
        for _ in range(min(e["count"], len(ups))):
            n = ups.pop(int(self.rng.random() * len(ups)))
            self.stop(n)
            self.at(self.now + e["down_s"] * 1000, self.start, n)
        self.at(self.now + e["every_s"] * 1000, self.churn_tick, e, pool)

    def schedule(self):
        for e in self.run.get("events", []):
            t, act = e["at_s"] * 1000, e["action"]
            if act == "stop":
                for n in self.select(e["select"]):
                    self.at(t, self.stop, n)
            elif act == "start":
                for n in self.select(e["select"]):
                    self.at(t, self.start, n)
            elif act == "cut":
                self.at(t, self.do_cut, e["regions"])
            elif act == "restore":
                self.at(t, self.do_restore, e["regions"])
            elif act == "churn":
                self.at(t, self.churn_tick, e, self.select(e["select"]))
            else:
                sys.exit("unknown action: %s" % act)

    def snapshot(self):
        t = int(self.now / 1000)
        for a in self.nodes:
            for i in a.out:
                b = self.nodes[i]
                if self.live(a, b, a.peers[i]):
                    self.snaps.append((t, a.id, b.id))
        self.at(self.now + self.snap_every, self.snapshot)

    # ---- run -------------------------------------------------------------
    def execute(self):
        if "down_at_start" in self.run:
            for n in self.select(self.run["down_at_start"]):
                n.up = False
                self.state_log.append((0, n.id, "down"))
        for n in self.nodes:
            self.at(self.rng.random() * DIAL_TICK_MS, self.dial_tick, n)
            if self.profile.get("refresh_s"):
                self.at(self.rng.random() * self.profile["refresh_s"] * 1000, self.refresh_tick, n)
        self.at(self.warmup, self.mint, 1)
        self.at(self.warmup + 1, self.snapshot)     # 1 ms after any event due on the same second
        self.schedule()
        while self.q and self.q[0][0] <= self.end:
            self.now, _, fn, args = heapq.heappop(self.q)
            fn(*args)

    def write(self, out):
        os.makedirs(out, exist_ok=True)

        def dump(name, header, rows):
            with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(header)
                w.writerows(rows)
        dump("blocks.csv", ["block", "minted_ms", "proposer", "bytes"], self.blocks)
        dump("seen.csv", ["block", "node_id", "seen_ms", "via"], self.seen)
        dump("peers.csv", ["t_s", "dialer", "listener"], self.snaps)
        dump("state.csv", ["t_ms", "node_id", "event"], self.state_log)
        dump("traffic.csv",
             ["node_id", "bytes_in", "bytes_out", "full_blocks_in", "duplicate_blocks_in",
              "announcements_in", "dials_refused"],
             [(n.id, int(n.bytes_in), int(n.bytes_out), n.full_in, n.dup_in, n.ann_in, n.dial_fail)
              for n in self.nodes])
        with open(os.path.join(out, "run.json"), "w", encoding="utf-8") as f:
            json.dump(dict(self.run, peersim_version=VERSION), f, indent=2)


def main():
    ap = argparse.ArgumentParser(description="Peer network test harness")
    ap.add_argument("runfile")
    ap.add_argument("--out", help="output folder (default: results/<run_id>)")
    ap.add_argument("--data", help="folder holding the CSV inputs (default: this script's folder)")
    args = ap.parse_args()
    with open(args.runfile, encoding="utf-8") as f:
        run = json.load(f)
    sim = Sim(run, args.data or os.path.dirname(os.path.abspath(__file__)))
    sim.execute()
    out = args.out or os.path.join("results", run["run_id"])
    sim.write(out)
    print("%s: %d nodes, %d blocks, %d arrivals -> %s"
          % (run["run_id"], len(sim.nodes), len(sim.blocks), len(sim.seen), out))


if __name__ == "__main__":
    main()
```

## region\_rtt.csv

[Open the file](inputs/region_rtt.csv) · CSV table, 1 KB

| region | CHA | KNX | TRI | NSH | MEM | HSV | NGA | NMS |
|---|---|---|---|---|---|---|---|---|
| CHA | 1.8 | 12.5 | 17.1 | 14.6 | 20.4 | 8.4 | 8.0 | 17.8 |
| KNX | 12.5 | 2.6 | 9.8 | 15.4 | 28.1 | 15.9 | 13.2 | 22.6 |
| TRI | 17.1 | 9.8 | 2.6 | 21.3 | 35.4 | 25.7 | 17.3 | 30.2 |
| NSH | 14.6 | 15.4 | 21.3 | 1.9 | 17.2 | 12.8 | 15.1 | 14.5 |
| MEM | 20.4 | 28.1 | 35.4 | 17.2 | 2.4 | 16.0 | 22.0 | 11.6 |
| HSV | 8.4 | 15.9 | 25.7 | 12.8 | 16.0 | 3.1 | 10.7 | 10.6 |
| NGA | 8.0 | 13.2 | 17.3 | 15.1 | 22.0 | 10.7 | 1.6 | 18.2 |
| NMS | 17.8 | 22.6 | 30.2 | 14.5 | 11.6 | 10.6 | 18.2 | 1.7 |

## run\_reference.json

[Open the file](inputs/run_reference.json) · JSON data, 1 KB

```
{
  "run_id": "REF-A-1",
  "seed": 1,
  "profile": {
    "name": "A",
    "dial_target": 5,
    "max_peers": 20,
    "refresh_s": 0
  },
  "nodes": "nodes_2026-12-07.csv",
  "include_status": [
    "in_service"
  ],
  "warmup_s": 120,
  "duration_s": 720,
  "snapshot_every_s": 30,
  "events": []
}
```
