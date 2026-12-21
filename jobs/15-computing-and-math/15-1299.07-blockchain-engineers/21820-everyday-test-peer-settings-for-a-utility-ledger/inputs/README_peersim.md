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
