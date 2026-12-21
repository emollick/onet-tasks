#!/usr/bin/env python3
"""
duesheet.py - builds the Friday due list for the Caravan fleet.

  python duesheet.py 2026-05-08

Reads   duesheet_tables.xlsx   (Anita keys this)
        flight_log_2026-01-01_2026-05-08.csv   (dispatch export)
Writes  duelist_<date>.csv

W. Kennedy   v0.9  Dec 2025
             v0.9.1  12 Jan 2026  sort by tail
             v0.9.3  02 Feb 2026  DUE SOON was too chatty, cut back
"""
import csv
import sys
from datetime import date, datetime, timedelta
from openpyxl import load_workbook

TABLES = "duesheet_tables.xlsx"
FLTLOG = "flight_log_2026-01-01_2026-05-08.csv"

TOL_PCT = 0.10          # AAIP 3.2
TOL_MAX_HRS = 10.0
TOL_MAX_LDG = 25
TOL_DAYS = 15

SOON_HRS = 20.0
SOON_LDG = 25
SOON_DAYS = 30


def d(v):
    """Excel or ISO text to date; blank to None."""
    if v in (None, ""):
        return None
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    return datetime.strptime(str(v)[:10], "%Y-%m-%d").date()


def sheet(wb, name):
    rows = list(wb[name].iter_rows(values_only=True))
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:] if any(c is not None for c in r)]


def load(asof):
    wb = load_workbook(TABLES, data_only=True)
    t = {n: sheet(wb, n) for n in ("AIRCRAFT", "TASK_DEF", "COMPLIANCE", "COMPONENTS")}
    with open(FLTLOG, newline="") as f:
        t["LEGS"] = [r for r in csv.DictReader(f) if d(r["log_date"]) < asof]
    return t


def totals(t):
    """Current aircraft hours and landings."""
    out = {}
    for a in t["AIRCRAFT"]:
        legs = [r for r in t["LEGS"] if r["tail"] == a["tail"]]
        hrs = sum(float(r["hobbs_in"]) - float(r["hobbs_out"]) for r in legs)
        out[a["tail"]] = {"tt": a["base_tt"] + hrs, "ldg": a["base_ldg"] + len(legs)}
    return out


def add_months(dt, n):
    return dt + timedelta(days=30 * int(n))


def latest(t, tail, code):
    recs = [c for c in t["COMPLIANCE"] if c["tail"] == tail and c["task_code"] == code]
    recs = [c for c in recs if d(c["comp_date"]) is not None]
    return max(recs, key=lambda c: d(c["comp_date"])) if recs else None


def status(left, unit, interval):
    if unit == "HRS":
        tol, soon = min(TOL_PCT * interval, TOL_MAX_HRS), SOON_HRS
    elif unit in ("LDG", "CYC"):
        tol, soon = min(TOL_PCT * interval, TOL_MAX_LDG), SOON_LDG
    else:
        tol, soon = TOL_DAYS, SOON_DAYS
    if left < -tol:
        return "OVERDUE"
    if left < 0:
        return "IN TOL"
    if left <= soon:
        return "DUE SOON"
    return "OK"


def line(tail, td, sn, last_date, last_val, due, left, unit, interval):
    return {
        "tail": tail, "task_code": td["task_code"], "title": td["title"],
        "type": td["type"], "serial": sn or "",
        "last_date": last_date or "",
        "last_value": "" if last_val is None else round(last_val, 1),
        "due": due if isinstance(due, date) else round(due, 1),
        "remaining": round(left, 1), "unit": unit,
        "status": status(left, unit, interval),
    }


def task_line(t, now, tail, td, asof, defs):
    """Inspections, regulatory items, ADs: keyed by tail."""
    src = defs[td["parent"]] if td["parent"] else td   # AD done with a check rides with it
    rec = latest(t, tail, src["task_code"])
    if rec is None:
        return None
    if src["int_hrs"]:
        due = rec["comp_tt"] + src["int_hrs"]
        return line(tail, td, None, d(rec["comp_date"]), rec["comp_tt"], due,
                    due - now["tt"], "HRS", src["int_hrs"])
    elif src["int_ldg"]:
        due = rec["comp_ldg"] + src["int_ldg"]
        return line(tail, td, None, d(rec["comp_date"]), rec["comp_ldg"], due,
                    due - now["ldg"], "LDG", src["int_ldg"])
    elif src["int_months"]:
        due = add_months(d(rec["comp_date"]), src["int_months"])
    else:
        due = d(rec["comp_date"]) + timedelta(days=int(src["int_days"]))
    return line(tail, td, None, d(rec["comp_date"]), None, due,
                (due - asof).days, "DAYS", 0)


def comp_line(t, now, c, td, asof):
    """Overhaul and life-limited items: one row per limit in COMPONENTS."""
    tail = c["tail"]
    if c["used_at_install"] is None:
        return None
    inst = d(c["install_date"])
    if td["int_hrs"]:
        used = c["used_at_install"] + now["tt"] - c["tt_at_install"]
        due = now["tt"] + td["int_hrs"] - used
        return line(tail, td, c["serial"], inst, used, due, td["int_hrs"] - used,
                    "HRS", td["int_hrs"])
    elif td["int_cyc"]:
        flown = [r for r in t["LEGS"] if r["tail"] == tail and d(r["log_date"]) > inst]
        used = c["used_at_install"] + len(flown)
        return line(tail, td, c["serial"], inst, used, td["int_cyc"],
                    td["int_cyc"] - used, "CYC", td["int_cyc"])
    elif td["int_months"]:
        due = add_months(d(c["oh_date"]), td["int_months"])
        return line(tail, td, c["serial"], inst, None, due, (due - asof).days, "DAYS", 0)


def build(t, asof):
    now = totals(t)
    defs = {x["task_code"]: x for x in t["TASK_DEF"]}
    out = []
    for a in t["AIRCRAFT"]:
        tail = a["tail"]
        for td in t["TASK_DEF"]:
            if td["type"] in ("OH", "LLP"):
                for c in t["COMPONENTS"]:
                    if c["tail"] == tail and c["task_code"] == td["task_code"] and not c["removed_date"]:
                        out.append(comp_line(t, now[tail], c, td, asof))
            else:
                out.append(task_line(t, now[tail], tail, td, asof, defs))
    return now, [r for r in out if r]


if __name__ == "__main__":
    asof = d(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    now, rows = build(load(asof), asof)
    name = f"duelist_{asof}.csv"
    with open(name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for k, v in now.items():
        print(f"{k}  TT {v['tt']:.1f}  LDG {v['ldg']}")
    print(f"{len(rows)} lines -> {name}")
