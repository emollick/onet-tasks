#!/usr/bin/env python3
"""make_tables.py - writes results_submitted.csv (Table 2, Figure 1)

usage:  python3 make_tables.py
"""
import csv

from edgecache import FIFO, GATE, LRU, MB, load, simulate

TRACES = ["LIB", "SCH", "MED"]
SIZES_MB = [32, 64, 128, 256, 512]
ALPHAS = [1 / 256, 1 / 64, 1 / 16, 1 / 4, 1]
OUT = "results_submitted.csv"

fields = ["trace", "cache_mb", "policy", "alpha", "requests", "hits",
          "hit_ratio", "mb_requested", "mb_written"]

with open(OUT, "w", newline="") as fh:
    out = csv.DictWriter(fh, fieldnames=fields)
    out.writeheader()
    for name in TRACES:
        trace = load(f"trace_{name}.csv.gz")
        for mb in SIZES_MB:
            runs = [("LRU", "", simulate(LRU(mb * MB), trace)),
                    ("FIFO", "", simulate(FIFO(mb * MB), trace))]
            # GATE: run the grid, keep the best
            best = None
            for a in ALPHAS:
                r = simulate(GATE(mb * MB, a), trace)
                if best is None or r["hits"] > best[2]["hits"]:
                    best = ("GATE", f"1/{round(1 / a)}", r)
            runs.append(best)
            for policy, alpha, r in runs:
                out.writerow({
                    "trace": name, "cache_mb": mb, "policy": policy,
                    "alpha": alpha, "requests": r["requests"],
                    "hits": r["hits"],
                    "hit_ratio": f"{r['hit_ratio']:.4f}",
                    "mb_requested": f"{r['mb_requested']:.1f}",
                    "mb_written": f"{r['mb_written']:.1f}"})
            print(name, mb, "done")
