#!/usr/bin/env python3
"""
door_log.py - Sherman Creek dock door, crate in/out log (replaces NJ's version)

HOW TO RUN IT, every night after the last truck is in:
  1. Press Export on the reader and save the file in this folder with the others.
     Save the tablet export over door_tablet.csv. If the power blinked that day,
     save the reader's system log over door1_syslog.txt too.
  2. Open a command window in this folder and type:    python door_log.py
  3. It rebuilds door_log.csv from every door1_events_*.csv here. Read the list it
     prints: one line per load, then anything to check. Running it twice is harmless.

Keep in this folder: door1_events_*.csv (all weeks), door_tablet.csv,
door1_syslog.txt, tag_print_log.csv. Needs Python 3.7 or newer, nothing to install.
To run on chosen files only:  python door_log.py door1_events_2026-W12.csv

HOW IT DECIDES
  Direction  Beam 1 is inside, beam 2 is on the dock. Beam 1 blocked first and beam 2
             clear last = OUT. The other way round = IN. In and out by the same side =
             turned back, nothing logged. The antennas are not used for direction.
  On dolly   Only crates read strongly WHILE a beam is blocked. Crates waiting in the
             staging lane or sitting on the truck are read too, but weakly.
  Turn-back  If a dolly turns back and goes through within REPASS_SEC, the crates read
             on the first try count as gone, because the reader may not hear them twice.
  Same no.   10-01101 to 10-01114 were each printed on two crates. The chip ID (TID)
             tells them apart; see the tag_tid column.
"""
import argparse
import csv
import glob
import os
import re
import sys
from collections import Counter, namedtuple
from datetime import datetime, timedelta

# ---- settings -------------------------------------------------------------------
MIN_RSSI = -68.0        # dBm. March: weakest true crate -67.4, strongest stray in the beams -69.4
SURE_RSSI = -60.0       # dBm. needed for anything unusual (carried by hand, 11th crate, odd size)
DOLLY_SEC = 1.2         # beams blocked longer than this = dolly (people 0.4-0.7 s, dollies 1.8 s up)
REPASS_SEC = 10.0       # turned back, then through again within this many seconds
SAME_TRIP = timedelta(minutes=10)
DOLLY_MAX = 10          # crates on a dolly
COMPANY = 860007153     # our number inside the tag; other companies' tags are ignored
TYPES = (10, 20)        # 10 = standard, 20 = large
INSIDE, DOCK = "1", "2"  # beam (gpi) numbers
COLUMNS = ["time_local", "crate", "direction", "order",
           "went_out_on", "tag_tid", "best_rssi_dbm", "reads", "how", "note"]

Load = namedtuple("Load", "start end action order")
warnings = []


def warn(when, text):
    warnings.append((when, text))


# ---- tags -----------------------------------------------------------------------
def crate_label(epc):
    """GRAI-96 tag -> '10-00417', or None if it is not one of our crates."""
    try:
        bits = bin(int(epc, 16))[2:].zfill(96)
    except ValueError:
        return None
    if len(bits) != 96 or int(bits[:8], 2) != 0x33:
        return None
    partition = int(bits[11:14], 2)
    if partition > 6:
        return None
    company_bits = (40, 37, 34, 30, 27, 24, 20)[partition]
    company = int(bits[14:14 + company_bits], 2)
    kind = int(bits[14 + company_bits:58], 2)
    if company != COMPANY or kind not in TYPES:
        return None
    return "%d-%05d" % (kind, int(bits[58:], 2))


def load_print_log(path):
    """label -> list of chip IDs that were printed with it and passed verify."""
    tids = {}
    if not os.path.exists(path):
        warn(None, "%s not found: crates with the same number cannot be told apart" % path)
        return tids
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            if r["verify"].strip().upper() == "OK":
                tids.setdefault(r["label_text"], []).append(r["tid"])
    return tids


# ---- clock ---------------------------------------------------------------------
def utc_to_local(t):
    """New York time, with daylight saving (2nd Sunday of March to 1st Sunday of November)."""
    def sunday(month, n):
        d = datetime(t.year, month, 1)
        return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))
    dst = sunday(3, 2) + timedelta(hours=7) <= t < sunday(11, 1) + timedelta(hours=6)
    return t - timedelta(hours=4 if dst else 5)


def load_clock_steps(pattern):
    """After a power cut the reader's clock is slow until it finds a time server.
    Returns [(boot time, time of correction, seconds to add)], in reader time."""
    steps, boot = [], None
    for path in sorted(glob.glob(pattern)):
        with open(path) as f:
            for line in f:
                stamp = line[:20]
                try:
                    t = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
                except ValueError:
                    continue
                if "boot, reason=" in line:
                    boot = t
                m = re.search(r"time stepped ([+-]?[\d.]+) s", line)
                if m and boot is not None:
                    item = (boot, t, float(m.group(1)))
                    if item not in steps:
                        steps.append(item)
                    boot = None
    return steps


# ---- input files ---------------------------------------------------------------
def load_events(paths, steps):
    """All reader rows in the order the reader sent them, with corrected local time."""
    files = []
    for p in paths:
        with open(p, newline="") as f:
            rows = list(csv.DictReader(f))
        if rows:
            files.append((rows[0]["reader_time"], p, rows))
    files.sort(key=lambda x: x[:2])

    seen, rows = set(), []
    for _, _, part in files:
        for r in part:
            key = (r["seq"], r["reader_time"], r["event"], r["antenna"], r["epc"], r["gpi"], r["gpi_state"])
            if key not in seen:          # same rows exported twice
                seen.add(key)
                rows.append(r)

    last_seq, last_t, step, unsure = -1, None, None, False
    for r in rows:
        t = datetime.strptime(r["reader_time"].rstrip("Z").ljust(23, "0") if "." in r["reader_time"]
                              else r["reader_time"].rstrip("Z") + ".000", "%Y-%m-%dT%H:%M:%S.%f")
        seq = int(r["seq"])
        if seq < last_seq:                # reader restarted, counter went back to 1
            step = next((s for s in steps if s[0] <= t <= s[1]), None)
            unsure = step is None and t < last_t
            if step:
                back = utc_to_local(step[0] + timedelta(seconds=step[2]))
                warn(back, "reader lost power and came back about %s with its clock %.0f min slow "
                     "(times corrected). A dolly may have gone by while it was off"
                     % (back.strftime("%I:%M %p").lstrip("0"), step[2] / 60))
                r["restart"] = utc_to_local(last_t)
            elif unsure:
                warn(utc_to_local(t), "reader restarted and its clock went backwards, but the correction is not "
                     "in door1_syslog.txt. Save a fresh system log and run again; times below may be wrong")
        if step and t > step[1]:
            step = None
        last_seq, last_t = seq, t
        r["when"] = utc_to_local(t + timedelta(seconds=step[2]) if step else t)
    return rows


def load_tablet(path):
    """Loads as (start, end, LOAD/UNLOAD, order). A missing DONE ends at the next load."""
    loads = []
    with open(path, newline="") as f:
        rows = [(datetime.strptime(r["time"], "%m/%d/%y %I:%M:%S %p"), r["action"], r["order"])
                for r in csv.DictReader(f)]
    rows.sort(key=lambda r: r[0])
    for when, action, order in rows:
        if action == "DONE":
            if loads and loads[-1].end is None:
                loads[-1] = loads[-1]._replace(end=when)
        else:
            if loads and loads[-1].end is None:
                loads[-1] = loads[-1]._replace(end=min(when, loads[-1].start + timedelta(hours=1)))
            loads.append(Load(when, None, action, order))
    if loads and loads[-1].end is None:
        loads[-1] = loads[-1]._replace(end=loads[-1].start + timedelta(hours=1))
    return loads


def load_at(loads, t):
    return next((x for x in reversed(loads) if x.start <= t <= x.end), None)


# ---- the door ------------------------------------------------------------------
class Pass:
    """One trip through the beams, from first beam blocked to both clear."""
    def __init__(self, start, beam):
        self.start, self.first, self.last, self.end = start, beam, beam, None
        self.reads = {}                    # (label, twin tid or '') -> [tid, best rssi, count]
        self.how = "read at the door"

    @property
    def seconds(self):
        return (self.end - self.start).total_seconds()

    @property
    def dolly(self):
        return self.seconds >= DOLLY_SEC

    @property
    def direction(self):
        if self.first == self.last:
            return None                    # turned back, or only one beam tripped
        return "OUT" if self.first == INSIDE else "IN"


def find_passes(rows, tids):
    passes, cur, blocked = [], None, {INSIDE: False, DOCK: False}
    for r in rows:
        if "restart" in r:                 # power cut: forget a half-finished pass
            cur, blocked = None, {INSIDE: False, DOCK: False}
        if r["event"] == "gpi" and r["gpi"] in blocked:
            on = r["gpi_state"] == "1"
            if on and cur is None:
                cur = Pass(r["when"], r["gpi"])
            blocked[r["gpi"]] = on
            if cur is not None and not on:
                cur.last = r["gpi"]
                if not any(blocked.values()):
                    cur.end = r["when"]
                    passes.append(cur)
                    cur = None
        elif r["event"] == "tag" and cur is not None:     # beams clear = not on a dolly
            label = crate_label(r["epc"])
            if label is None:
                continue
            known = tids.get(label, [])
            tid = r["tid"] or (known[0] if len(known) == 1 else "")
            key = (label, tid if len(known) > 1 else "")
            got = cur.reads.setdefault(key, [tid, -999.0, 0])
            got[0] = got[0] or tid
            got[1] = max(got[1], int(r["peak_rssi_cdbm"]) / 100.0)
            got[2] += 1
    for p in passes:
        p.reads = on_dolly(p, tids)
    return passes


def on_dolly(p, tids):
    """Drop what was not on this dolly."""
    floor = MIN_RSSI if p.dolly else SURE_RSSI
    reads = {k: v for k, v in p.reads.items() if v[1] >= floor}
    # a same-number crate read once with and once without its chip ID is one crate
    for key in [k for k in reads if k[1] == "" and len(tids.get(k[0], [])) > 1]:
        if any(k[0] == key[0] and k[1] for k in reads):
            del reads[key]
    if reads:
        size = Counter(k[0][:2] for k in reads).most_common(1)[0][0]      # one size per dolly
        reads = {k: v for k, v in reads.items() if k[0][:2] == size or v[1] >= SURE_RSSI}
    ranked = sorted(reads, key=lambda k: -reads[k][1])
    for key in ranked[DOLLY_MAX:]:
        if reads[key][1] < SURE_RSSI:
            del reads[key]
    return reads


def settle_turn_backs(passes):
    """Dolly goes part way, backs up, then goes through: give the second trip its crates."""
    dollies = [p for p in passes if p.dolly]
    for a, b in zip(dollies, dollies[1:]):
        if a.direction is not None or not a.reads:
            continue
        gap = (b.start - a.end).total_seconds()
        if (b.direction and b.first == a.first and gap <= REPASS_SEC
                and (not b.reads or set(a.reads) & set(b.reads))):
            for key, v in a.reads.items():
                b.reads.setdefault(key, v)
            b.how = "turned back, then went through"
        else:
            warn(a.start, "a dolly with %d crates turned back and did not go through. Not logged" % len(a.reads))


def build_log(passes, loads):
    # one line per crate per trip: if it shows up on two dollies of one load, keep the stronger
    best, order_of = [], {}
    recent = {}
    for p in passes:
        if p.direction is None:
            continue
        load = load_at(loads, p.start)
        order_of[id(p)] = load
        for key, v in p.reads.items():
            old = recent.get((key, p.direction))
            if old is not None and p.start - best[old][0].start <= SAME_TRIP:
                if v[1] > best[old][2][1]:
                    best[old] = (p, key, v)
                continue
            recent[(key, p.direction)] = len(best)
            best.append((p, key, v))
    best.sort(key=lambda x: (x[0].start, x[1]))

    out, state = [], {}
    for p, key, (tid, rssi, n) in best:
        load, d = order_of[id(p)], p.direction
        order = load.order if load else ""
        was, was_order = state.get(key, (None, ""))
        note = ""
        if d == "OUT":
            went_out_on = order
            if was == "OUT":
                note = "door missed it coming back from %s" % (was_order or "its last order")
        else:
            went_out_on = was_order if was == "OUT" else ""
            if was == "IN":
                note = "door missed it going out"
            elif was is None:
                note = "first time seen at the door"
        if key[1] or (not tid):
            note = "; ".join(x for x in (note, "two crates carry this number, go by tag_tid") if x)
        if load is None:
            note = "; ".join(x for x in (note, "no load open on the tablet") if x)
        state[key] = (d, order)
        out.append([p.start.strftime("%Y-%m-%d %H:%M:%S"), key[0], d, order, went_out_on,
                    tid, "%.1f" % rssi, n, p.how, note])
    return out


# ---- what Brian sees -----------------------------------------------------------
def report(log, passes, loads, rows):
    print("load                        dollies  crates")
    for x in loads:
        want = "OUT" if x.action == "LOAD" else "IN"
        mine = [p for p in passes if p.direction and x.start <= p.start <= x.end and p.dolly]
        if not mine:
            if rows and rows[0]["when"] <= x.start <= rows[-1]["when"]:
                warn(x.start, "%s %s is on the tablet but no dolly went through" % (x.action, x.order))
            continue
        n = sum(1 for r in log if r[2] == want
                and x.start <= datetime.strptime(r[0], "%Y-%m-%d %H:%M:%S") + timedelta(seconds=1)
                and datetime.strptime(r[0], "%Y-%m-%d %H:%M:%S") <= x.end)
        print("%s  %-6s %-8s %5d   %5d" % (x.start.strftime("%m/%d %I:%M %p"), x.action, x.order, len(mine), n))
        wrong = [p for p in mine if p.direction != want and p.reads]
        if wrong:
            warn(x.start, "%d dolly trips went %s during %s %s" % (len(wrong), wrong[0].direction, x.action, x.order))
        silent = [p for p in mine if not p.reads]
        if len(silent) > 1:
            warn(x.start, "%s %s: %d dollies had no crates on them; only the last one (empty dollies) should"
                 % (x.action, x.order, len(silent)))
    loose = sum(1 for r in log if not r[3])
    if loose:
        warn(None, "%d crates went through with no load open on the tablet (order left blank)" % loose)
    print("\nCheck the crate column against the count on the order or the pickup slip. The door misses a few.")
    if warnings:
        print("\nTO CHECK")
        for when, text in sorted(warnings, key=lambda w: w[0] or datetime.min):
            print("  %s  %s" % (when.strftime("%m/%d %I:%M %p") if when else " " * 14, text))


def main():
    ap = argparse.ArgumentParser(description="Build door_log.csv from the dock door exports.")
    ap.add_argument("files", nargs="*", help="reader exports (default: every door1_events_*.csv here)")
    ap.add_argument("--tablet", default="door_tablet.csv")
    ap.add_argument("--syslog", default="door1_syslog*.txt")
    ap.add_argument("--printlog", default="tag_print_log.csv")
    ap.add_argument("--out", default="door_log.csv")
    a = ap.parse_args()

    files = a.files or sorted(glob.glob("door1_events_*.csv"))
    if not files:
        sys.exit("No door1_events_*.csv in this folder. Export from the reader first.")
    for need in files + [a.tablet]:
        if not os.path.exists(need):
            sys.exit("Cannot find %s in this folder." % need)

    tids = load_print_log(a.printlog)
    rows = load_events(files, load_clock_steps(a.syslog))
    loads = load_tablet(a.tablet)
    passes = find_passes(rows, tids)
    settle_turn_backs(passes)
    log = build_log(passes, loads)
    report(log, passes, loads, rows)

    tmp = a.out + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS)
        w.writerows(log)
    try:
        os.replace(tmp, a.out)
    except PermissionError:
        sys.exit("\n%s is open in Excel. Close it and run again." % a.out)
    print("\nWrote %s: %d lines (%d out, %d in)." % (
        a.out, len(log), sum(r[2] == "OUT" for r in log), sum(r[2] == "IN" for r in log)))


if __name__ == "__main__":
    main()
