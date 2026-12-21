#!/usr/bin/env python3
"""
ldstmt.py - Totalized Load Data Statement (layout LS-2)

Builds the monthly statement for customers on Schedule LPS-T who take service
through more than one metering point. Reads the interval files, totalizes the
points, works out the billing determinants and writes one LS-2 file.

    python3 ldstmt.py --month 2025-11 --rev 0 --data . --out ./out

Python 3.9 or later, standard library only (the batch host has no pip).
See README_ldstmt.txt for file layouts and the batch rules.

Changes
  3.0    2019-04  rewritten from the VB6 version                     (S. Vasquez)
  3.1    2020-11  LS-2 layout, part E record                         (S. Vasquez)
  4.0    2022-03  ratchet read from peak_history.csv, not keyed      (S. Vasquez)
  4.1    2023-08  lagging kvarh only, per rate schedule rev of July  (S. Vasquez)
  4.1.2  2024-02  holiday list calculated instead of typed           (S. Vasquez)
  4.2.0  2026-01  AXM-8 solid-state meters, gateway export           (C. Munoz)
"""
import argparse
import csv
import gzip
import json
import math
import os
import struct
import sys
from datetime import date, datetime, timedelta

VERSION = "4.2.0"
LAYOUT = "LS-2"
Q = timedelta(minutes=15)


class Interval:
    """One 15-minute interval. Both stamps are the END of the interval."""
    __slots__ = ("end_cst", "end_local", "kwh", "kvarh", "qual")

    def __init__(self, end_cst, end_local, kwh, kvarh, qual="A"):
        self.end_cst = end_cst        # Central Standard, all year
        self.end_local = end_local    # prevailing time, what the customer's clock says
        self.kwh = kwh
        self.kvarh = kvarh
        self.qual = qual              # A actual, E estimated


# ---------------------------------------------------------------- calendar

def nth_weekday(year, month, weekday, n):
    d = date(year, month, 1)
    d += timedelta(days=(weekday - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def prevailing(cst):
    """Central Standard -> prevailing Central (adds the hour in summer)."""
    start = datetime.combine(nth_weekday(cst.year, 3, 6, 2), datetime.min.time()) + timedelta(hours=2)
    stop = datetime.combine(nth_weekday(cst.year, 11, 6, 1), datetime.min.time()) + timedelta(hours=1)
    if start <= cst < stop:
        return cst + timedelta(hours=1)
    return cst


def is_holiday(d):
    if (d.month, d.day) in ((1, 1), (7, 4), (12, 25)):
        return True
    if d == nth_weekday(d.year, 9, 0, 1) or d == nth_weekday(d.year, 11, 3, 4):
        return True
    last_may = date(d.year, 5, 31)
    return d == last_may - timedelta(days=last_may.weekday())


def is_on_peak(end_local):
    """On-peak test for the interval that ENDS at end_local."""
    t = end_local - Q
    d = t.date()
    if d.weekday() >= 5 or is_holiday(d):
        return False
    h = t.hour
    if d.month in (6, 7, 8, 9):
        return 14 <= h < 20
    return 6 <= h < 10 or 17 <= h < 21


def month_window(month):
    y, m = (int(x) for x in month.split("-"))
    first = datetime(y, m, 1)
    last = datetime(y + (m == 12), m % 12 + 1, 1)
    return first, last


# ---------------------------------------------------------------- readers

def read_recorder(path, point):
    """Pulse recorder file. Stamps are interval-ending, Central Standard all year, 2400 = midnight."""
    ratio = (point["ct"][0] / point["ct"][1]) * (point["vt"][0] / point["vt"][1])
    k = point["recorder"]["ke_wh"] * ratio / 1000.0       # primary kWh (or kvarh) per pulse
    out = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row["REC"] != point["recorder"]["id"]:
                continue
            d = datetime.strptime(row["DATE"], "%m/%d/%y")
            hhmm = int(row["TIME"])
            end_cst = d + timedelta(hours=hhmm // 100, minutes=hhmm % 100)
            out.append(Interval(end_cst, prevailing(end_cst),
                                int(row["CH1_KWH"]) * k, int(row["CH2_KVARH"]) * k))
    return out


def reg_f32(regs, addr):
    """32-bit float at holding register addr (40001 is the first word of the block)."""
    i = (addr - 40001) * 4
    return struct.unpack(">f", bytes.fromhex(regs[i:i + 8]))[0]


MAX_GAP = timedelta(hours=3)        # longer than this = meter was out of service
GW_TO_CST = timedelta(hours=-6)     # gateway stamps are UTC


def read_axm(path, point):
    """AXM-8 gateway export. Registers are running totals, so each reading is
    differenced against the one before it from the same meter."""
    recs = []
    with gzip.open(path, "rt", newline="") as f:
        for row in csv.DictReader(f):
            recs.append({
                "sn": row["meter_sn"],
                "ts": datetime.strptime(row["meter_time"], "%Y-%m-%dT%H:%M:%SZ"),
                "kwh": reg_f32(row["regs"], 40001),
                "kvarh": reg_f32(row["regs"], 40005),
            })
    slots = {}
    for r in recs:
        if r["sn"] != point["meter"]["sn"]:
            continue
        # find the reading before this one
        prev = None
        for q in recs:
            if q["sn"] == r["sn"] and q["ts"] < r["ts"]:
                if prev is None or q["ts"] > prev["ts"]:
                    prev = q
        if prev is None or r["ts"] - prev["ts"] > MAX_GAP:
            continue
        dkwh = r["kwh"] - prev["kwh"]
        if dkwh < 0:
            dkwh = 0.0              # register was reset
        dkvarh = r["kvarh"] - prev["kvarh"]
        cst = r["ts"] + GW_TO_CST
        slot = cst - timedelta(minutes=cst.minute % 15, seconds=cst.second) + Q
        if slot not in slots:
            slots[slot] = Interval(slot, slot, 0.0, 0.0)
        slots[slot].kwh += dkwh
        slots[slot].kvarh += dkvarh
    return [slots[s] for s in sorted(slots)]


def load_point(point, data_dir, cfg, first, last):
    ivs = read_recorder(os.path.join(data_dir, cfg["files"]["recorder"]), point)
    meter = point.get("meter")
    if meter:
        # recorder up to the changeover date, new meter from then on
        cut = datetime.strptime(meter["from"], "%Y-%m-%d")
        if cut < last:
            ivs = [i for i in ivs if i.end_local <= cut]
            ivs += [i for i in read_axm(os.path.join(data_dir, cfg["files"]["gateway"]), point)
                    if i.end_local > cut]
    return [i for i in ivs if first < i.end_local <= last]


# ---------------------------------------------------------------- determinants

def totalize(points_ivs):
    """Coincident 15-minute totals across all points."""
    stamps = []
    for ivs in points_ivs:
        for i in ivs:
            if i.end_cst not in stamps:
                stamps.append(i.end_cst)
    stamps.sort()
    tot = []
    for s in stamps:
        t = Interval(s, None, 0.0, 0.0)
        for ivs in points_ivs:
            for i in ivs:
                if i.end_cst == s:
                    t.end_local = i.end_local
                    t.kwh += i.kwh
                    t.kvarh += i.kvarh
                    if i.qual == "E":
                        t.qual = "E"
        tot.append(t)
    return tot


def whole(x):
    return int(math.floor(x + 0.5))


def cents(x):
    return math.floor(x * 100 + 0.5) / 100.0


def read_history(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def ratchet_kw(history, pct):
    """Ratchet: pct of the highest Maximum Demand in the preceding 11 months."""
    prior = history[-11:]
    return pct * max(int(r["max_demand_kw"]) for r in prior)


def determinants(tot, history, rates):
    kwh = sum(t.kwh for t in tot)
    kvarh = sum(t.kvarh for t in tot)
    onpk = sum(t.kwh for t in tot if is_on_peak(t.end_local))
    top = max(tot, key=lambda t: t.kwh)
    max_kw = whole(top.kwh * 4)
    pf = round(kwh / math.hypot(kwh, kvarh), 3)
    floor_kw = whole(ratchet_kw(history, rates["ratchet_pct"]))
    base = max(max_kw, floor_kw)
    bill_kw = whole(base * rates["pf_base"] / pf) if pf < rates["pf_base"] else base
    return {"kwh": whole(kwh), "kvarh": whole(kvarh), "onpk": whole(onpk),
            "max_kw": max_kw, "max_at": top.end_local, "pf": pf,
            "ratchet_kw": floor_kw, "bill_kw": bill_kw}


def charges(d, rates, fuel):
    off = d["kwh"] - d["onpk"]
    return [
        ("CUST", 1, rates["customer"], cents(rates["customer"])),
        ("DMD", d["bill_kw"], rates["demand_kw"], cents(d["bill_kw"] * rates["demand_kw"])),
        ("ENON", d["onpk"], rates["energy_on"], cents(d["onpk"] * rates["energy_on"])),
        ("ENOF", off, rates["energy_off"], cents(off * rates["energy_off"])),
        ("FCA", d["kwh"], fuel, cents(d["kwh"] * fuel)),
    ]


# ---------------------------------------------------------------- output

def write_statement(path, cfg, month, rev, points_ivs, d, lines):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")
        w.writerow(["H", LAYOUT, cfg["account"], month, rev, cfg["customer"]])
        for p, ivs in zip(cfg["points"], points_ivs):
            w.writerow(["P", p["id"], p["name"],
                        whole(sum(i.kwh for i in ivs)),
                        whole(sum(i.kvarh for i in ivs)),
                        whole(max(i.kwh for i in ivs) * 4),
                        sum(1 for i in ivs if i.qual == "E")])
        w.writerow(["T", d["kwh"], d["kvarh"], d["onpk"], d["kwh"] - d["onpk"]])
        w.writerow(["D", d["max_kw"], d["max_at"].strftime("%Y-%m-%d %H:%M"),
                    "%.3f" % d["pf"], d["ratchet_kw"], d["bill_kw"]])
        for code, qty, rate, amt in lines:
            w.writerow(["C", code, qty, "%.6f" % rate, "%.2f" % amt])
        w.writerow(["E", "%.2f" % sum(x[3] for x in lines)])


def post_history(path, month, max_kw, rev):
    with open(path, "a", newline="") as f:
        csv.writer(f, lineterminator="\r\n").writerow([month, max_kw, rev])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Totalized load data statement")
    ap.add_argument("--month", required=True, help="YYYY-MM")
    ap.add_argument("--rev", type=int, default=0)
    ap.add_argument("--data", default=".")
    ap.add_argument("--out", default=".")
    a = ap.parse_args(argv)

    with open(os.path.join(a.data, "ldstmt_config.json")) as f:
        cfg = json.load(f)
    first, last = month_window(a.month)
    points_ivs = [load_point(p, a.data, cfg, first, last) for p in cfg["points"]]
    if not all(points_ivs):
        sys.exit("ldstmt: no interval data for %s" % a.month)

    hist_path = os.path.join(a.data, cfg["files"]["history"])
    tot = totalize(points_ivs)
    d = determinants(tot, read_history(hist_path), cfg["rates"])
    lines = charges(d, cfg["rates"], cfg["fuel"][a.month])

    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, "statement_%s_rev%d.csv" % (a.month, a.rev))
    write_statement(out, cfg, a.month, a.rev, points_ivs, d, lines)
    post_history(hist_path, a.month, d["max_kw"], a.rev)
    print("%s  max %d kW  billing %d kW  total %.2f" % (out, d["max_kw"], d["bill_kw"],
                                                       sum(x[3] for x in lines)))


if __name__ == "__main__":
    main()
