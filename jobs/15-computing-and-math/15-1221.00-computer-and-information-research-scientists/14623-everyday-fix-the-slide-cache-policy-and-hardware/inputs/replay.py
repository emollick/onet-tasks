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
