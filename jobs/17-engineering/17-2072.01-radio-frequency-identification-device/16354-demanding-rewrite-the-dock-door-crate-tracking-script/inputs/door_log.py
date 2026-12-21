#!/usr/bin/env python3
"""
door_log.py - Sherman Creek dock door, crate in/out log
usage: python door_log.py door1_events_2026-W10.csv [more weeks...] > door_log.csv

NJ 1/29   first version
NJ 2/12   only write a crate again if 5 min have gone by (was filling up the log)
NJ 2/26   read orders off the door tablet
"""
import csv, sys
from datetime import datetime, timedelta

INSIDE, DOCK = ("1", "2"), ("3", "4")
TYPES = {"33083342AAF102": "10", "33083342AAF105": "20"}      # std, large
UTC_OFFSET = timedelta(hours=-5)
GAP = timedelta(minutes=5)


def crate_label(epc):
    t = TYPES.get(epc[:14])
    return None if t is None else "%s-%05d" % (t, int(epc[-6:], 16))


def load_tablet(path="door_tablet.csv"):
    rows = []
    for r in csv.DictReader(open(path)):
        if r["action"] != "DONE":
            rows.append((datetime.strptime(r["time"], "%m/%d/%y %I:%M:%S %p"), r["order"]))
    return rows


def order_at(tablet, t):
    cur = ""
    for when, order in tablet:
        if when <= t:
            cur = order
    return cur


def main(paths):
    tablet = load_tablet()
    seen = {}                        # label -> [first antenna, last antenna, first time, last time]
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["time_local", "crate", "direction", "order"])

    def flush(label):
        first, last, t0, t1 = seen.pop(label)
        # inside then dock = going out. anything else call it in
        d = "OUT" if first in INSIDE and last in DOCK else "IN"
        out.writerow([t0.strftime("%Y-%m-%d %H:%M:%S"), label, d, order_at(tablet, t0)])

    for p in paths:
        for r in csv.DictReader(open(p)):
            if r["event"] != "tag":
                continue
            label = crate_label(r["epc"])
            if label is None:
                continue
            t = datetime.strptime(r["reader_time"], "%Y-%m-%dT%H:%M:%S.%fZ") + UTC_OFFSET
            if label in seen and t - seen[label][3] > GAP:
                flush(label)
            if label in seen:
                seen[label][1], seen[label][3] = r["antenna"], t
            else:
                seen[label] = [r["antenna"], r["antenna"], t, t]
    for label in list(seen):
        flush(label)


if __name__ == "__main__":
    main(sys.argv[1:])
