#!/usr/bin/env python3
# ---------------------------------------------------------------------------
# MRX - Meter Read Exchange                        Tidemark Utility Software
# Builds the billing import file from the meter master and the network reads.
#
# 5.2.0  2024-09-16  exception codes INU and E3 added
# 5.2.1  2025-01-27  UNK reads listed in exception file
# 5.2.2  2025-06-09  compound meters: register 1 reads printed on detail line
# 5.2.3  2025-11-03  ini file replaces command line factors
# 5.2.4  2026-05-06  hotfix: TUS-4471 4502 4518 4526 4533
# ---------------------------------------------------------------------------
#
# python mrx_5.2.4.py --ini mrx.ini --master M.csv --reads R.csv
#        --close YYYY-MM-DD --out BILL.txt --exc EXC.csv

import argparse
import configparser
import csv
from collections import OrderedDict, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP

VERSION = "5.2.4"

CENT = Decimal("0.01")
GAL_PER_CCF = Decimal(748)
CF_PER_CCF = Decimal(100)
EASTERN = timedelta(hours=-4)


def rnd(x):
    return x.quantize(CENT, rounding=ROUND_HALF_UP)


def to_ccf(units, mult, uom):
    """register units -> CCF"""
    qty = Decimal(units) * Decimal(mult)
    if uom == "GAL":
        return qty / GAL_PER_CCF
    return qty / CF_PER_CCF


def parse_ts(txt):
    """head-end stamps are UTC, district runs on Eastern (TUS-4518)"""
    return datetime.strptime(txt, "%Y-%m-%dT%H:%M:%SZ") + EASTERN


def parse_day(txt):
    return datetime.strptime(txt, "%Y-%m-%d").date()


# --- load ------------------------------------------------------------------

def load_master(path):
    """account -> list of register rows, REG 1 first"""
    accts = OrderedDict()
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["STATUS"] == "R":
                continue
            accts.setdefault(row["ACCOUNT"], []).append(row)
    for rows in accts.values():
        rows.sort(key=lambda r: r["REG"])
    return accts


def load_reads(path):
    """(meter, reg) -> list of read rows"""
    reads = defaultdict(list)
    seen = set()
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            row["ts"] = parse_ts(row["READ_TS"])
            key = (row["METER_NO"], row["REG"], row["ts"].date())
            if key in seen:         # TUS-4533
                continue
            seen.add(key)
            reads[(row["METER_NO"], row["REG"])].append(row)
    return reads


# --- calculation -----------------------------------------------------------

def pick_reads(rows, prior_day, close_day):
    """latest usable read in the period"""
    ok = [r for r in rows
          if r["TYPE"] in ("A", "M") and r["READ"].strip() != ""
          and prior_day < r["ts"].date() <= close_day]
    if not ok:
        return []
    last = max(r["ts"] for r in ok)
    return [r for r in ok if r["ts"] == last]


def span(prior, cur, dials, mult, uom, limit):
    """usage in CCF between two reads of one register; None = negative"""
    if cur >= prior:
        return to_ccf(cur - prior, mult, uom)
    used = to_ccf(10 ** dials - prior + cur, mult, uom)     # TUS-4471
    if used > limit:
        return None
    return used


def register_usage(m, read, cfg):
    cur = int(read["READ"])
    prior = int(m["PRIOR_READ"])
    days = (read["ts"].date() - parse_day(m["PRIOR_DATE"])).days
    limit = cfg["rollover"] * Decimal(m["ADU"]) * days
    dials, mult, uom = int(m["DIALS"]), m["MULT"], m["UOM"]
    if not m["XCHG_DATE"]:
        return span(prior, cur, dials, mult, uom, limit)
    # meter exchanged during the period
    removed = span(prior, int(m["OLD_OUT"]), int(m["OLD_DIALS"]),
                   m["OLD_MULT"], m["OLD_UOM"], limit)      # TUS-4526
    new = span(int(m["NEW_IN"]), cur, dials, mult, uom, limit)
    if removed is None or new is None:
        return None
    return removed + new


def exception_code(status, usage, expected, cfg):
    if status == "I":
        return "INU" if usage > 0 else ""
    if usage == 0:
        return "ZRO"
    if usage > cfg["hi"] * expected:
        return "HI"
    if usage < cfg["lo"] * expected:
        return "LO"
    return ""


def build_lines(accts, reads, close_day, cfg):
    lines = []
    for acct, regs in accts.items():
        m1 = regs[0]
        prior_day = parse_day(m1["PRIOR_DATE"])
        adu = sum(Decimal(m["ADU"]) for m in regs)
        base = dict(acct=acct, meter=m1["METER_NO"],
                    prior=int(m1["PRIOR_READ"]))
        picked = [pick_reads(reads.get((m["METER_NO"], m["REG"]), []),
                             prior_day, close_day) for m in regs]

        if not all(picked):
            days = (close_day - prior_day).days
            if len(regs) > 1 and any(picked):
                code = "CMP"
            elif int(m1["EST_CNT"]) + 1 >= cfg["max_est"]:
                code = "E3"
            else:
                code = "EST"
            lines.append(dict(base, day=close_day, cur=None, days=days,
                              usage=adu * days, rc="E", exc=code))
            continue

        for i in range(max(len(p) for p in picked)):
            sel = [p[min(i, len(p) - 1)] for p in picked]
            day = sel[0]["ts"].date()
            days = (day - prior_day).days
            rc = "M" if any(r["TYPE"] == "M" for r in sel) else "A"
            parts = [register_usage(m, r, cfg) for m, r in zip(regs, sel)]
            if any(p is None for p in parts):
                usage, rc, code = Decimal("0.00"), "N", "NEG"
            else:
                usage = sum(parts)
                code = exception_code(m1["STATUS"], rnd(usage), adu * days, cfg)
            lines.append(dict(base, day=day, cur=int(sel[0]["READ"]),
                              days=days, usage=usage, rc=rc, exc=code))
    return lines


# --- output ----------------------------------------------------------------

def write_bill(path, lines, close_day):
    total = Decimal("0.00")
    with open(path, "w", newline="") as fh:
        fh.write("H%-10s%s%s\r\n" % ("MRX" + VERSION, close_day.strftime("%Y%m"),
                                     close_day.strftime("%Y%m%d")))
        for ln in lines:
            cur = "%09d" % ln["cur"] if ln["cur"] is not None else " " * 9
            fh.write("D%-10s%-12s%s%09d%s%03d%010.2f%s%-3s\r\n" % (
                ln["acct"], ln["meter"], ln["day"].strftime("%Y%m%d"),
                ln["prior"], cur, ln["days"], rnd(ln["usage"]), ln["rc"], ln["exc"]))
            total += ln["usage"]
        fh.write("T%06d%012.2f\r\n" % (len(lines), rnd(total)))


def write_exceptions(path, lines, accts, reads):
    known = set()
    for regs in accts.values():
        for m in regs:
            known.add(m["METER_NO"])
            if m["OLD_METER"]:
                known.add(m["OLD_METER"])
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["ACCOUNT", "METER_NO", "CODE", "DAYS", "USAGE_CCF"])
        for ln in lines:
            if ln["exc"]:
                w.writerow([ln["acct"], ln["meter"], ln["exc"], ln["days"],
                            "%.2f" % rnd(ln["usage"])])
        for meter in sorted({k[0] for k in reads} - known):
            w.writerow(["", meter, "UNK", "", ""])


def main():
    ap = argparse.ArgumentParser(description="MRX " + VERSION)
    for opt in ("ini", "master", "reads", "close", "out", "exc"):
        ap.add_argument("--" + opt, required=True)
    a = ap.parse_args()

    ini = configparser.ConfigParser()
    with open(a.ini) as fh:
        ini.read_file(fh)
    cfg = dict(hi=Decimal(ini["checks"]["hi_factor"]),
               lo=Decimal(ini["checks"]["lo_factor"]),
               rollover=Decimal(ini["checks"]["rollover_factor"]),
               max_est=int(ini["checks"]["max_estimates"]))

    close_day = parse_day(a.close)
    accts = load_master(a.master)
    reads = load_reads(a.reads)
    lines = build_lines(accts, reads, close_day, cfg)
    write_bill(a.out, lines, close_day)
    write_exceptions(a.exc, lines, accts, reads)
    print("MRX %s  close %s  accounts %d  detail lines %d"
          % (VERSION, close_day, len(accts), len(lines)))


if __name__ == "__main__":
    main()
