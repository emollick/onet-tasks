# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DPS-SN-014\_slide\_cache\_service\_note.docx

[Open the file](inputs/DPS-SN-014_slide_cache_service_note.docx) · Word document, 40 KB

**Slide cache service note**

DPS-SN-014, revision 3, 13 October 2026  
Owner: Miguel Olson, Digital Pathology Systems. Hardware section reviewed by Gloria Salazar, Infrastructure.

#### 1. What the service does

Whole-slide images are stored in the object archive in the Oxmoor data room. The archive is built on hard disk and is sized for retention, not for speed. slidecached runs on a cache node in front of it and keeps recently used slides on a mirrored NVMe volume. The viewer, the QC station, the conference room viewers and the image-analysis batch runner all read through the same gateway, and the gateway asks slidecached first.

- Slides are cached whole. A slide is either resident or it is not.

- A new scan is always written to the archive. Whether a copy is also placed on the cache volume is up to the cache policy. The production policy places every one.

- A read that misses is served from the archive. Whether it is then kept on the cache volume is also up to the policy.

- A rescan (poor focus, missed tissue) keeps the slide ID. The old image is dropped from the cache and the new one arrives as a fresh PUT, usually with a different size.

There are two cache nodes, jvcache01 (active) and jvcache02 (standby). The standby receives the same cache writes as the active node, so the two must be configured alike.

#### 2. Current condition

Sign-out moved fully to digital in April 2026, and pathologists have reported slow opens since then, most often on Monday. From viewer telemetry, 1 to 12 October:

| **Slide open served from** | **Median** | **95th percentile** |
|----------------------------|------------|---------------------|
| Cache volume               | 0.9 s      | 1.8 s               |
| Archive                    | 11.4 s     | 26.0 s              |

The batch runner belongs to the Computational Pathology group. It starts at 21:00 on weeknights and normally finishes before 06:00. A weekend cohort starts on Saturday at about 08:00 and ends on Sunday. The runner works through a job in chunks of 64 slides and reads each chunk twice: once to build tissue masks, then again for inference. Most of its slides are archived retrospective cases. On weeknights it first takes a portion of that day's new scans.

#### 3. Service targets

These were agreed between Digital Pathology Systems, Infrastructure and Computational Pathology on 8 October 2026. They are measured on the request trace described in section 4, over 28 September to 11 October.

| **No.** | **Target**                                                                                                                                                                                                           |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| T1      | At least 95% of sign-out slide opens are served from the cache volume over the two weeks.                                                                                                                            |
| T2      | At least 90% of sign-out slide opens are served from the cache volume on every individual weekday.                                                                                                                   |
| T3      | Batch reads from the archive are no more than 5% above what the production policy causes on the present hardware. Overnight archive bandwidth is shared with the off-site replication job and is close to its limit. |
| T4      | No cache drive is projected to pass its rated write endurance before the nodes are retired on 31 December 2030.                                                                                                      |

#### 4. Request trace

slidecache_trace_20260921_20261011.csv.gz holds every whole-slide request to jvcache01 from Monday 21 September to Sunday 11 October 2026. The tile requests made while one slide is being viewed have been collapsed to a single open. Rows are in the order the gateway handled them.

| **Column** | **Meaning**                                                                                                                                                 |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ts         | Local time (Central), to the second                                                                                                                         |
| client     | signout = pathologist viewer; scanner = new scan or rescan; qc = histology QC station; conference = tumor board and teaching; batch = image-analysis runner |
| op         | PUT from the scanners, GET from everything else                                                                                                             |
| slide_id   | Accession, block and slide. S26-067832-B2 is block B, slide 2. IHC stains on block A1 are numbered i1, i2 and so on. Prefixes S23 to S25 are earlier years. |
| size_mb    | Size of the whole slide in MB (1 TB = 1,000,000 MB)                                                                                                         |

The client column was added afterwards by joining the gateway access log. slidecached itself sees only the slide ID, the size, the operation and the time, and the gateway is under a vendor support contract and will not be changed this year.

The trace begins with slides already in use that were scanned before 21 September, so the first week is treated as warm-up.

#### 5. Policy plugins and replay

slidecached loads its policy from a single Python file. The interface and the production policy (LRU) are in policy_base.py. replay.py runs the trace through any plugin at a given capacity using the same calls as the daemon, and it is the agreed way to measure T1 to T3. Plugins are installed beside policy_base.py and should import CachePolicy from it.

#### 6. Capacity

Each node has eight U.2 bays. The cache volume is RAID 10 across all installed drives, and slidecached is given 90% of the usable space. Changing the number or type of drives means rebuilding the volume, after which the cache starts empty. Nothing is lost, because the archive holds every slide. Drive counts, wear readings and the quoted options are in cache_node_hardware.xlsx.

## cache\_node\_hardware.xlsx

[Open the file](inputs/cache_node_hardware.xlsx) · Excel workbook, 10 KB

**Sheet: Options**

| Cache node drive options |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared by Gloria Salazar, Infrastructure, 12 October 2026. Prices from Altamont Data Systems quote ADS-26-4417, valid to 13 November 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Description | Drives per node | Drive size (TB) | Drive type | Rated endurance per drive (TBW, host writes) | New drives to buy per node | Unit price (USD) | Cost per node (USD) | Cost for both nodes (USD) | Raw per node (TB) | Usable, RAID 10 (TB) | Given to slidecached, 90% (TB) |
| A | Keep the four installed drives | 4 | 1.92 | TLC, 1 DWPD | 3504 | 0 | 0 | 0 | 0 | 7.68 | 3.84 | 3.456 |
| B | Keep the four installed drives and fill the four empty bays with the same model | 8 | 1.92 | TLC, 1 DWPD | 3504 | 4 | 1085 | 4340 | 8680 | 15.36 | 7.68 | 6.912 |
| C | Replace with eight larger TLC drives | 8 | 3.84 | TLC, 1 DWPD | 7008 | 8 | 1940 | 15520 | 31040 | 30.72 | 15.36 | 13.824 |
| D | Replace with eight QLC drives | 8 | 7.68 | QLC, 0.4 DWPD | 5606 | 8 | 2875 | 23000 | 46000 | 61.44 | 30.72 | 27.648 |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |
| All drives are 2.5 in. U.2 NVMe with a five-year warranty. TBW is on host writes, so no write amplification factor needs to be applied. |   |   |   |   |   |   |   |   |   |   |   |   |
| RAID 10 writes each cached slide to two drives and spreads the load evenly across the mirror pairs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Infrastructure would install the drives in a normal maintenance window. No outside labor is charged. |   |   |   |   |   |   |   |   |   |   |   |   |
| Drives removed under C or D would go to spares and have no trade-in value. |   |   |   |   |   |   |   |   |   |   |   |   |
| Infrastructure proposed option C on 1 October, on the basis of capacity alone. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drive wear**

| Wear readings, installed drives |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SMART log read 12 October 2026. All drives installed 14 April 2023. |   |   |   |   |   |   |   |   |   |   |
| Node | Bay | Mirror pair | Serial | Size (TB) | Power-on hours | Host writes to date (TB) | Rated endurance (TBW) | Percentage used | Media errors | Available spare (%) |
| jvcache01 | 0 | 1 | KT19T2-4471 | 1.92 | 30569 | 2061 | 3504 | 0.5882 | 0 | 100 |
| jvcache01 | 1 | 1 | KT19T2-4478 | 1.92 | 30569 | 2061 | 3504 | 0.5882 | 0 | 100 |
| jvcache01 | 2 | 2 | KT19T2-4480 | 1.92 | 30568 | 2038 | 3504 | 0.5816 | 0 | 100 |
| jvcache01 | 3 | 2 | KT19T2-4493 | 1.92 | 30569 | 2039 | 3504 | 0.5819 | 0 | 99 |
| jvcache02 | 0 | 1 | KT19T2-4502 | 1.92 | 30525 | 2060 | 3504 | 0.5879 | 0 | 100 |
| jvcache02 | 1 | 1 | KT19T2-4507 | 1.92 | 30525 | 2061 | 3504 | 0.5882 | 0 | 100 |
| jvcache02 | 2 | 2 | KT19T2-4511 | 1.92 | 30526 | 2037 | 3504 | 0.5813 | 0 | 100 |
| jvcache02 | 3 | 2 | KT19T2-4526 | 1.92 | 30525 | 2038 | 3504 | 0.5816 | 0 | 100 |

## policy\_base.py

[Open the file](inputs/policy_base.py) · Python code, 3 KB

```
"""
slidecached - eviction/admission plugin interface, and the policy in production.

A plugin is one Python file that defines a subclass of CachePolicy. slidecached
loads it at start-up with the usable capacity of the cache volume in MB and then
calls it, single threaded, once per whole-slide request.

What the daemon guarantees
  * on_hit    - the slide is resident and is being read (op is always "GET").
  * on_miss   - the slide is not resident. op is "GET" for a viewer, QC or batch
                read and "PUT" for a new image arriving from the scanners.
                Return (admit, evict):
                  admit  True  -> the slide is written to the cache volume
                         False -> it is served from (or stored in) the archive only
                  evict  list of resident slide ids to drop before the write
  * on_remove - the daemon has dropped a resident slide itself. This happens when
                a slide is rescanned: the old image is removed, then on_miss is
                called with op "PUT" for the new one. Slides named in an evict
                list do NOT come back through on_remove.

What the daemon requires
  * The resident set never exceeds capacity_mb.
  * Only resident slides are named in evict.
  * Decisions use only the arguments given here. The gateway does not pass the
    calling client to slidecached.
  * Work per call stays small as the cache grows (constant or logarithmic in the
    number of slides; no scans of the whole cache), and any history kept for
    slides that are no longer resident is bounded.
  * Standard library only (production runs Python 3.11, no third-party packages).
"""
from collections import OrderedDict


class CachePolicy:
    name = "base"

    def __init__(self, capacity_mb):
        self.capacity_mb = int(capacity_mb)

    def on_hit(self, key, size_mb, op, ts):
        raise NotImplementedError

    def on_miss(self, key, size_mb, op, ts):
        raise NotImplementedError

    def on_remove(self, key):
        raise NotImplementedError


class LRUPolicy(CachePolicy):
    """In production since slidecached 1.0. Admits everything."""
    name = "lru"

    def __init__(self, capacity_mb):
        super().__init__(capacity_mb)
        self.entries = OrderedDict()      # slide id -> size_mb, oldest first
        self.used_mb = 0

    def on_hit(self, key, size_mb, op, ts):
        self.entries.move_to_end(key)

    def on_miss(self, key, size_mb, op, ts):
        if size_mb > self.capacity_mb:
            return False, []
        evict = []
        while self.used_mb + size_mb > self.capacity_mb:
            victim, victim_mb = self.entries.popitem(last=False)
            self.used_mb -= victim_mb
            evict.append(victim)
        self.entries[key] = size_mb
        self.used_mb += size_mb
        return True, evict

    def on_remove(self, key):
        self.used_mb -= self.entries.pop(key)
```

## replay.py

[Open the file](inputs/replay.py) · Python code, 4 KB

```
#!/usr/bin/env python3
"""
Replay a slidecached request trace against a policy plugin.

  python replay.py TRACE.csv.gz --policy policy_base.py:LRUPolicy --capacity-tb 3.456
  python replay.py TRACE.csv.gz --policy my_policy.py:MyPolicy --capacity-tb 3.456 --out run.csv

Starts with an empty cache, replays every row in order, and reports on the rows
from --measure-from onward (default 2026-09-28, i.e. one week of warm-up).
Whole slides are cached, 1 TB = 1,000,000 MB. A miss becomes resident at once;
fill time and concurrent requests for the same slide are not modelled.
--out writes one line per request with the outcome, for further analysis.
"""
import argparse
import csv
import gzip
import importlib.util
from collections import defaultdict


def load_policy(spec):
    path, cls = spec.rsplit(":", 1)
    mod_spec = importlib.util.spec_from_file_location("policy_plugin", path)
    mod = importlib.util.module_from_spec(mod_spec)
    mod_spec.loader.exec_module(mod)
    return getattr(mod, cls)


def read_trace(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", newline="") as f:
        for r in csv.DictReader(f):
            yield r["ts"], r["client"], r["op"], r["slide_id"], int(r["size_mb"])


def replay(trace, policy):
    """Yield (ts, client, op, slide_id, size_mb, outcome) for each request.

    outcome: hit | miss_fill | miss_bypass for GET, put_fill | put_bypass for PUT
    """
    resident, used = {}, 0
    for ts, client, op, key, size in trace:
        if op == "PUT" and key in resident:          # rescan replaces the old image
            used -= resident.pop(key)
            policy.on_remove(key)
        if key in resident:
            policy.on_hit(key, size, op, ts)
            yield ts, client, op, key, size, "hit"
            continue
        admit, evict = policy.on_miss(key, size, op, ts)
        for victim in evict:
            if victim not in resident:
                raise RuntimeError(f"{ts}: evicted non-resident slide {victim}")
            used -= resident.pop(victim)
        if admit:
            resident[key] = size
            used += size
        if used > policy.capacity_mb:
            raise RuntimeError(f"{ts}: capacity exceeded ({used} > {policy.capacity_mb} MB)")
        yield ts, client, op, key, size, ("put_" if op == "PUT" else "miss_") + ("fill" if admit else "bypass")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("trace")
    ap.add_argument("--policy", required=True, help="file.py:ClassName")
    ap.add_argument("--capacity-tb", type=float, required=True)
    ap.add_argument("--measure-from", default="2026-09-28")
    ap.add_argument("--out")
    a = ap.parse_args()

    policy = load_policy(a.policy)(round(a.capacity_tb * 1_000_000))
    gets, hits, miss_mb = defaultdict(int), defaultdict(int), defaultdict(int)
    written_mb, days = 0, set()
    out = open(a.out, "w", newline="") if a.out else None
    w = csv.writer(out) if out else None
    if w:
        w.writerow(["ts", "client", "op", "slide_id", "size_mb", "outcome"])
    for row in replay(read_trace(a.trace), policy):
        if w:
            w.writerow(row)
        ts, client, op, _, size, outcome = row
        if ts < a.measure_from:
            continue
        days.add(ts[:10])
        if outcome.endswith("fill"):
            written_mb += size
        if op == "GET":
            gets[client] += 1
            if outcome == "hit":
                hits[client] += 1
            else:
                miss_mb[client] += size
    if out:
        out.close()

    print(f"policy {policy.name}   capacity {a.capacity_tb} TB   {len(days)} days from {a.measure_from}")
    print(f"{'client':<12}{'GETs':>8}{'hits':>8}{'hit %':>8}{'archive read TB':>17}")
    for c in sorted(gets):
        print(f"{c:<12}{gets[c]:>8}{hits[c]:>8}{100 * hits[c] / gets[c]:>8.2f}{miss_mb[c] / 1e6:>17.2f}")
    print(f"written to cache volume: {written_mb / 1e6:.2f} TB ({written_mb / 1e6 / len(days):.2f} TB/day)")


if __name__ == "__main__":
    main()
```

## slidecache\_trace\_20260921\_20261011.csv.gz

[Open the file](inputs/slidecache_trace_20260921_20261011.csv.gz) · GZ file, 858 KB

GZ file (858 KB).
