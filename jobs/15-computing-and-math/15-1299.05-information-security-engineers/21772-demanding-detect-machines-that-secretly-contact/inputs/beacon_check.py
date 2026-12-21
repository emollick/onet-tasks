#!/usr/bin/env python3
"""beacon_check.py - look for regular connections in yesterday's conn.log
P. Castro, Feb 2026. Usage: beacon_check.py conn.log [conn.log ...] > tickets.txt
"""
import sys, gzip, ipaddress, statistics
from collections import defaultdict

ALLOW = "allowlist_current.txt"
MIN_CONNS = 20
MAX_CV = 0.25          # stdev / mean of the gaps

nets = []
for line in open(ALLOW):
    line = line.split("#")[0].strip()
    try:
        nets.append(ipaddress.ip_network(line))
    except ValueError:
        pass           # TODO names

def allowed(ip):
    a = ipaddress.ip_address(ip)
    return any(a in n for n in nets)

pairs = defaultdict(list)
for path in sys.argv[1:]:
    fh = gzip.open(path, "rt") if path.endswith(".gz") else open(path)
    for line in fh:
        if line.startswith("#"):
            continue
        f = line.rstrip("\n").split("\t")
        ts, src, dst, dport, state = float(f[0]), f[2], f[4], f[5], f[11]
        if state != "SF" or ipaddress.ip_address(dst).is_private:
            continue
        if not allowed(dst):
            pairs[(src, dst, dport)].append(ts)

n = 0
for (src, dst, dport), times in sorted(pairs.items()):
    if len(times) < MIN_CONNS:
        continue
    times.sort()
    gaps = [b - a for a, b in zip(times, times[1:])]
    mean = statistics.mean(gaps)
    if mean and statistics.pstdev(gaps) / mean < MAX_CV:
        n += 1
        print(f"TICKET {n}: {src} -> {dst}:{dport}  {len(times)} connections, every {mean:.0f}s")
