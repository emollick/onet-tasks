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
  4.3.0  2026-02  AXM-8 reading, changeover and ratchet corrected;   (Metering QA)
                  stops if a point has intervals missing

Meter entry in ldstmt_config.json, all of it taken from the completed field order
  "ct", "vt"      nameplate ratios seen at the point. The ratios the meter was
                  actually programmed with are read from the meter itself.
  "sn"            AXM-8 serial number, as it appears in the gateway file
  "from"          "YYYY-MM-DD HH:MM", prevailing: "Meter of record from"
  "feeder_open"   ["YYYY-MM-DD HH:MM", "YYYY-MM-DD HH:MM"], prevailing: "Feeder
                  opened / closed". Only for an exchange with the feeder dead.
"""
import argparse
import csv
import gzip
import json
import math
import os
import sys
from datetime import date, datetime, timedelta

VERSION = "4.3.0"
LAYOUT = "LS-2"
Q = timedelta(minutes=15)


class Interval:
    """One 15-minute interval. Both stamps are the END of the interval."""
    __slots__ = ("end_cst", "end_local", "kwh", "kvarh", "qual", "secs")

    def __init__(self, end_cst, end_local, kwh, kvarh, qual="A", secs=900):
        self.end_cst = end_cst        # Central Standard, all year
        self.end_local = end_local    # prevailing time, what the customer's clock says
        self.kwh = kwh
        self.kvarh = kvarh
        self.qual = qual              # A actual, E estimated
        self.secs = secs              # seconds of the interval the readings cover


def stop(msg):
    """End the job without writing a statement."""
    sys.exit("ldstmt: STOPPED, no statement written. " + msg)


def note(msg):
    print("NOTE  " + msg)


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


def month_grid(first, last):
    """Every interval the billing month should have, as {end_cst: end_local}."""
    grid = {}
    cst = first - timedelta(hours=2)
    while cst <= last:
        if first < prevailing(cst) <= last:
            grid[cst] = prevailing(cst)
        cst += Q
    return grid


# ---------------------------------------------------------------- readers

def read_recorder(path, point):
    """Pulse recorder file. Stamps are interval-ending, Central Standard all year, 2400 = midnight."""
    ratio = (point["ct"][0] / point["ct"][1]) * (point["vt"][0] / point["vt"][1])
    k = point["recorder"]["ke_wh"] * ratio / 1000.0       # primary kWh (or kvarh) per pulse
    out = []
    flagged = 0
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            if row["REC"] != point["recorder"]["id"]:
                continue
            d = datetime.strptime(row["DATE"], "%m/%d/%y")
            hhmm = int(row["TIME"])
            end_cst = d + timedelta(hours=hhmm // 100, minutes=hhmm % 100)
            out.append(Interval(end_cst, prevailing(end_cst),
                                int(row["CH1_KWH"]) * k, int(row["CH2_KVARH"]) * k))
            flagged += bool((row["ST"] or "").strip())
    if flagged:
        note("point %s: recorder flagged %d intervals in %s (ST column). Used as recorded."
             % (point["id"], flagged, os.path.basename(path)))
    return out


SNAP = 300                          # seconds between AXM-8 snapshots
ROLLOVER_WH = 10 ** 12              # energy registers restart at 0 after 999,999,999 kWh
CLOCK_NOT_SET = 1                   # status word 40029, bit 0
POWER_UP = 4                        # status word 40029, bit 2
CST = timedelta(hours=-6)           # meter and gateway stamps are UTC


class Reading:
    """One AXM-8 snapshot. Energy is in Wh and varh, as the registers have it."""
    __slots__ = ("seq", "rx", "stamp", "at", "wh", "varh", "status", "ratio")

    def __init__(self, seq, row):
        regs = row["regs"]
        self.seq = seq
        self.rx = datetime.strptime(row["rx_time"], "%Y-%m-%dT%H:%M:%SZ")
        self.stamp = datetime.strptime(row["meter_time"], "%Y-%m-%dT%H:%M:%SZ")
        self.at = self.stamp          # put right by set_times if the clock was not set
        self.wh = reg_energy(regs, 40011)
        self.varh = reg_energy(regs, 40017)       # quadrant 1 = lagging, delivered
        self.status = reg_u16(regs, 40029)
        self.ratio = (reg_u16(regs, 40030) / reg_u16(regs, 40031)
                      * reg_u16(regs, 40032) / reg_u16(regs, 40033))


def reg_u16(regs, addr):
    """Holding register addr (40001 is the first word of the block)."""
    i = (addr - 40001) * 4
    return int(regs[i:i + 4], 16)


def reg_energy(regs, addr):
    """UINT32 count and its UINT16 remainder, in Wh or varh. The FLOAT32 copies
    of these registers are not used: near 999,999,999 they move in steps of 64."""
    return (reg_u16(regs, addr) * 65536 + reg_u16(regs, addr + 1)) * 1000 + reg_u16(regs, addr + 2)


def read_snapshots(path, point):
    """The point's AXM-8 snapshots, each one once, in the order they were taken.
    The gateway sends batches again, and late, so order comes from SEQ and not
    from the file. SEQ goes 65535, 0, so it is carried on past the wrap."""
    sn = point["meter"]["sn"]
    found = {}
    last = None
    with gzip.open(path, "rt", newline="") as f:
        for row in csv.DictReader(f):
            if row["meter_sn"] != sn:
                continue
            seq = int(row["seq"])
            if last is not None:
                seq = last + (seq - last + 32768) % 65536 - 32768
            last = seq
            r = Reading(seq, row)
            if seq not in found:
                found[seq] = r
            elif (r.wh, r.varh, r.stamp) != (found[seq].wh, found[seq].varh, found[seq].stamp):
                stop("Meter %s sent two different readings numbered %s." % (sn, row["seq"]))
    return [found[s] for s in sorted(found)]


def set_times(reads, sn):
    """Time of readings taken while the meter clock was not set (it restarts at
    2000-01-01 after a loss of supply). SEQ keeps going, one every 300 s, so count
    back from the first reading after the clock was set. If the file ends first, or
    the supply is lost again, use the gateway clock less the meter clock."""
    n = 0
    for i in range(len(reads) - 1, -1, -1):
        r = reads[i]
        if not r.status & CLOCK_NOT_SET:
            continue
        n += 1
        nxt = reads[i + 1] if i + 1 < len(reads) else None
        if nxt and not nxt.status & POWER_UP:
            r.at = nxt.at - timedelta(seconds=SNAP * (nxt.seq - r.seq))
            if r.at <= r.rx + timedelta(seconds=60):
                continue
            # later than it was received: the supply was lost again in between
        j = i
        while (j > 0 and not reads[j].status & POWER_UP and reads[j - 1].status & CLOCK_NOT_SET
               and reads[j].stamp > reads[j - 1].stamp):
            j -= 1
        r.at = r.stamp + min(x.rx - x.stamp for x in reads[j:i + 1])
    if n:
        note("meter %s: clock not set on %d readings, times worked out from SEQ." % (sn, n))
    for a, b in zip(reads, reads[1:]):
        if b.at <= a.at:
            stop("Meter %s: readings %d and %d are out of time order (%s, %s UTC)."
                 % (sn, a.seq % 65536, b.seq % 65536, a.at, b.at))


def read_axm(path, point):
    """AXM-8 gateway export. Registers are running totals, so each reading is
    differenced against the one before it, and the energy between the two belongs
    to the time between the two. Where snapshots are missing the energy is spread
    evenly over the gap and every interval touched is marked E (Schedule 6(d))."""
    sn = point["meter"]["sn"]
    nameplate = (point["ct"][0] / point["ct"][1]) * (point["vt"][0] / point["vt"][1])
    # more than twice the transformers' rating is a bad register, not a load
    limit_wh = 2 * math.sqrt(3) * point["ct"][0] * point["vt"][0]      # in one hour
    reads = read_snapshots(path, point)
    set_times(reads, sn)
    slots = {}
    wrong = set()
    for a, b in zip(reads, reads[1:]):
        wh, varh = b.wh - a.wh, b.varh - a.varh
        if wh < 0:
            wh += ROLLOVER_WH
        if varh < 0:
            varh += ROLLOVER_WH
        # a meter loaded with the wrong ratios counts primary energy at those ratios
        scale = nameplate / b.ratio
        if abs(scale - 1) > 1e-9:
            wrong.add(round(scale, 4))
        secs = (b.at - a.at).total_seconds()
        if max(wh, varh) * scale > limit_wh * secs / 3600:
            stop("Meter %s: registers moved by %.0f kWh, %.0f kvarh between readings %d and %d."
                 % (sn, wh * scale / 1000, varh * scale / 1000, a.seq % 65536, b.seq % 65536))
        gap = secs > 1.5 * SNAP
        if gap:
            note("meter %s: no readings from %s to %s CST, %.0f kWh spread."
                 % (sn, a.at + CST, b.at + CST, wh * scale / 1000))
            if a.ratio != b.ratio:
                note("meter %s: program was changed inside that gap. Work out the gap by hand." % sn)
        t, until = a.at + CST, b.at + CST
        while t < until:
            end = t - timedelta(minutes=t.minute % 15, seconds=t.second) + Q
            part = (min(end, until) - t).total_seconds()
            if end not in slots:
                slots[end] = Interval(end, prevailing(end), 0.0, 0.0, "A", 0)
            s = slots[end]
            s.kwh += wh * scale / 1000.0 * part / secs
            s.kvarh += varh * scale / 1000.0 * part / secs
            s.secs += part
            if gap:
                s.qual = "E"
            t = end
    for x in sorted(wrong):
        note("meter %s: programmed ratios differ from nameplate, readings multiplied by %s." % (sn, x))
    return [slots[s] for s in sorted(slots)]


def local_time(text):
    return datetime.strptime(text, "%Y-%m-%d %H:%M")


def load_point(point, data_dir, cfg, first, last):
    """Every interval of the month for one point, or stop."""
    meter = point.get("meter")
    cut = opened = closed = None
    if meter:
        # meter of record: recorder up to the changeover, new meter from then on
        if len(meter["from"]) == 10:
            cut = local_time(meter["from"] + " 00:00")
            if first <= cut < last:
                stop("Point %s: \"from\" needs the time as well as the date, see the field order."
                     % point["id"])
        else:
            cut = local_time(meter["from"])
        if meter.get("feeder_open"):
            opened, closed = (local_time(x) for x in meter["feeder_open"])
    ivs = []
    if cut is None or cut > first:
        ivs += [i for i in read_recorder(os.path.join(data_dir, cfg["files"]["recorder"]), point)
                if cut is None or i.end_local <= cut]
    if cut is not None and cut < last:
        ivs += [i for i in read_axm(os.path.join(data_dir, cfg["files"]["gateway"]), point)
                if i.end_local > cut]

    grid = month_grid(first, last)
    got = {}
    for i in ivs:
        if i.end_cst in grid:
            if i.end_cst in got:
                stop("Point %s: interval ending %s CST is in the file twice." % (point["id"], i.end_cst))
            got[i.end_cst] = i
    missing = []
    for cst, end in grid.items():
        i = got.get(cst)
        have = i.secs if i else 0
        dead = 0
        if opened:
            dead = max(0, (min(end, closed) - max(end - Q, opened)).total_seconds())
        if have < 890 and not dead:
            missing.append(end)
            continue
        if i is None:
            i = got[cst] = Interval(cst, end, 0.0, 0.0)       # feeder open, no load
        if have + dead < 890:
            i.qual = "E"
            note("point %s: interval ending %s is only partly covered, marked E." % (point["id"], end))
    if missing:
        stop("Point %s: %d intervals have no reading, %s to %s. Check the interval files and the "
             "meter entry in the config." % (point["id"], len(missing), missing[0], missing[-1]))
    return [got[s] for s in sorted(got)]


# ---------------------------------------------------------------- determinants

def totalize(points_ivs):
    """Coincident 15-minute totals across all points."""
    tot = {}
    for ivs in points_ivs:
        for i in ivs:
            if i.end_cst not in tot:
                tot[i.end_cst] = Interval(i.end_cst, i.end_local, 0.0, 0.0)
            t = tot[i.end_cst]
            t.kwh += i.kwh
            t.kvarh += i.kvarh
            if i.qual == "E":
                t.qual = "E"
    return [tot[s] for s in sorted(tot)]


def whole(x):
    return int(math.floor(x + 0.5))


def cents(x):
    return math.floor(x * 100 + 0.5) / 100.0


def read_history(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def ratchet_kw(history, month, pct):
    """Ratchet: pct of the highest Maximum Demand in the 11 months before this one.
    Goes by month and not by line. A month with more than one line counts once, at
    its highest revision."""
    y, m = (int(x) for x in month.split("-"))
    n = y * 12 + m - 1
    wanted = ["%04d-%02d" % ((n - k) // 12, (n - k) % 12 + 1) for k in range(11, 0, -1)]
    stands = {}
    for r in history:
        if r["month"] not in stands or int(r["rev"]) >= int(stands[r["month"]]["rev"]):
            stands[r["month"]] = r
    absent = [w for w in wanted if w not in stands]
    if absent:
        note("peak history has no line for %s." % ", ".join(absent))
    return pct * max([int(stands[w]["max_demand_kw"]) for w in wanted if w in stands] or [0])


def determinants(tot, history, rates, month):
    kwh = sum(t.kwh for t in tot)
    kvarh = sum(t.kvarh for t in tot)
    onpk = sum(t.kwh for t in tot if is_on_peak(t.end_local))
    actual = [t for t in tot if t.qual != "E"]      # an estimated interval cannot set the demand
    if not actual:
        stop("Every interval in the month is estimated.")
    top = max(actual, key=lambda t: t.kwh)
    max_kw = whole(top.kwh * 4)
    pf = round(kwh / math.hypot(kwh, kvarh), 3)
    floor_kw = whole(ratchet_kw(history, month, rates["ratchet_pct"]))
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
                        whole(max([i.kwh for i in ivs if i.qual != "E"] or [0.0]) * 4),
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
    if a.month not in cfg["fuel"]:
        stop("No fuel cost adjustment in the config for %s." % a.month)
    first, last = month_window(a.month)
    points_ivs = [load_point(p, a.data, cfg, first, last) for p in cfg["points"]]

    hist_path = os.path.join(a.data, cfg["files"]["history"])
    tot = totalize(points_ivs)
    d = determinants(tot, read_history(hist_path), cfg["rates"], a.month)
    lines = charges(d, cfg["rates"], cfg["fuel"][a.month])

    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, "statement_%s_rev%d.csv" % (a.month, a.rev))
    write_statement(out, cfg, a.month, a.rev, points_ivs, d, lines)
    post_history(hist_path, a.month, d["max_kw"], a.rev)
    print("%s  max %d kW  billing %d kW  total %.2f" % (out, d["max_kw"], d["bill_kw"],
                                                       sum(x[3] for x in lines)))


if __name__ == "__main__":
    main()
