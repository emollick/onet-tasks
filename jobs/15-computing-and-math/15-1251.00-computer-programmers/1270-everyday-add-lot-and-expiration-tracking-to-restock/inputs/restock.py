#!/usr/bin/env python3
"""
restock.py - nightly station restock, central supply
Panorama Ambulance Service, Inc.

Usage (run from the folder that holds supply.db):

    python restock.py receive receipts_2026-03-09.csv
    python restock.py run --date 2026-03-09 --counts station_counts_2026-03-09.csv
    python restock.py onhand [item_no]

"run" reads the evening station counts, works out what each station needs to
get back to par, issues it from central supply and writes
    picklist_<date>.csv   what the night tech pulls
    shorts_<date>.csv     what we could not fill
    reorder_<date>.csv    items at or below reorder point, for Purchasing

Change history
  1.0  2017-08  R. Gibson   first version, replaced the Access database
  2.0  2020-04  R. Gibson   moved to SQLite, added issue packs
  2.1  2021-01  R. Gibson   last count wins when a station sends a recount
  2.2  2022-11  I. Walsh    CRIT flag on the pick list
  2.3  2024-02  I. Walsh    reorder file for Purchasing
  2.4  2025-06  I. Walsh    receipts kept in their own table
"""

import argparse
import csv
import sqlite3
import sys
from datetime import date, datetime

VERSION = "2.4"
DB_FILE = "supply.db"


def open_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def stop(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def write_csv(name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("  wrote %s (%d lines)" % (name, len(rows)))


def round_up(qty, pack):
    """Round qty up to a whole number of issue packs."""
    return -(-qty // pack) * pack


# ------------------------------------------------------------------ receive

def cmd_receive(args):
    conn = open_db()
    items = {r["item_no"] for r in conn.execute("SELECT item_no FROM items")}
    with open(args.file, newline="", encoding="utf-8-sig") as f:
        lines = list(csv.DictReader(f))

    for n, r in enumerate(lines, start=2):
        if r["item_no"] not in items:
            stop("line %d: item %s not on file, nothing loaded" % (n, r["item_no"]))
        if not r["qty"].isdigit() or int(r["qty"]) == 0:
            stop("line %d: bad quantity '%s', nothing loaded" % (n, r["qty"]))

    if conn.execute("SELECT 1 FROM receipt WHERE source_file = ? LIMIT 1",
                    (args.file,)).fetchone():
        stop("%s has already been loaded" % args.file)

    with conn:
        for r in lines:
            conn.execute(
                "INSERT INTO receipt (po_no, item_no, qty, rcv_date, source_file)"
                " VALUES (?,?,?,?,?)",
                (r["po_no"], r["item_no"], int(r["qty"]), r["rcv_date"], args.file))
            conn.execute(
                "UPDATE stock SET qty_on_hand = qty_on_hand + ? WHERE item_no = ?",
                (int(r["qty"]), r["item_no"]))
    print("%d receipt lines loaded from %s" % (len(lines), args.file))


# ---------------------------------------------------------------------- run

def load_counts(conn, filename, stations, items, par):
    """Return {(station_no, item_no): on_hand}. A later count replaces an earlier one."""
    counts = {}
    stamp = {}
    with open(filename, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), start=2):
            key = (int(r["station_no"]), r["item_no"])
            if key[0] not in stations:
                print("  line %d: station %d not active, skipped" % (n, key[0]))
                continue
            if key[1] not in items:
                print("  line %d: item %s not active, skipped" % (n, key[1]))
                continue
            if key not in par:
                print("  line %d: item %s has no par at station %d, skipped"
                      % (n, key[1], key[0]))
                continue
            when = datetime.strptime(r["counted_at"], "%Y-%m-%d %H:%M")
            if key in stamp and when < stamp[key]:
                continue
            stamp[key] = when
            counts[key] = int(r["on_hand"])

    for st in sorted(stations):
        missing = [i for (s, i) in par if s == st and (s, i) not in counts]
        expected = [i for (s, i) in par if s == st]
        if len(missing) == len(expected):
            print("  NO COUNT from station %d %s - nothing will be issued to it"
                  % (st, stations[st]["name"]))
        else:
            for i in sorted(missing):
                print("  station %d did not count item %s - not issued" % (st, i))
    return counts


def cmd_run(args):
    run_date = datetime.strptime(args.date, "%Y-%m-%d").date()
    conn = open_db()
    if conn.execute("SELECT 1 FROM run_log WHERE run_date = ?",
                    (run_date.isoformat(),)).fetchone():
        stop("restock for %s has already been run" % run_date)

    print("Restock %s  run date %s" % (VERSION, run_date))
    stations = {r["station_no"]: r for r in conn.execute(
        "SELECT * FROM stations WHERE active = 'Y'")}
    items = {r["item_no"]: r for r in conn.execute(
        "SELECT * FROM items WHERE active = 'Y'")}
    par = {(r["station_no"], r["item_no"]): r for r in conn.execute("SELECT * FROM par")
           if r["station_no"] in stations and r["item_no"] in items}
    counts = load_counts(conn, args.counts, stations, items, par)
    stock = {r["item_no"]: r["qty_on_hand"] for r in conn.execute("SELECT * FROM stock")}

    picks, shorts = [], []
    for item_no in sorted(items):
        it = items[item_no]
        pack = it["issue_pack"]
        for st in sorted(stations):
            if (st, item_no) not in counts:
                continue
            p = par[(st, item_no)]
            have = counts[(st, item_no)]
            if have >= p["par_qty"]:
                continue
            need = round_up(p["par_qty"] - have, pack)
            give = min(need, stock[item_no] // pack * pack)
            if give > 0:
                stock[item_no] -= give
                picks.append((st, item_no, give, "CRIT" if have < p["min_qty"] else ""))
            if give < need:
                shorts.append((item_no, it["descr"], st, have, p["min_qty"],
                               p["par_qty"], need, give, need - give))

    with conn:
        for st, item_no, qty, flag in picks:
            conn.execute("INSERT INTO pick (run_date, station_no, item_no, qty)"
                         " VALUES (?,?,?,?)", (run_date.isoformat(), st, item_no, qty))
            conn.execute("UPDATE stock SET qty_on_hand = qty_on_hand - ? WHERE item_no = ?",
                         (qty, item_no))
        conn.execute("INSERT INTO run_log (run_date, run_at, version, pick_lines, units)"
                     " VALUES (?,?,?,?,?)",
                     (run_date.isoformat(), datetime.now().strftime("%Y-%m-%d %H:%M"),
                      VERSION, len(picks), sum(p[2] for p in picks)))

    d = run_date.isoformat()
    picks.sort(key=lambda p: (p[0], items[p[1]]["bin"], p[1]))
    write_csv("picklist_%s.csv" % d,
              ["station_no", "station_name", "bin", "item_no", "descr", "uom", "qty", "flag"],
              [(st, stations[st]["name"], items[i]["bin"], i, items[i]["descr"],
                items[i]["uom"], qty, flag) for st, i, qty, flag in picks])
    write_csv("shorts_%s.csv" % d,
              ["item_no", "descr", "station_no", "on_hand", "min_qty", "par_qty",
               "need", "issued", "short"], shorts)
    write_csv("reorder_%s.csv" % d,
              ["item_no", "descr", "uom", "on_hand", "reorder_pt", "order_qty"],
              [(i, items[i]["descr"], items[i]["uom"], stock[i],
                items[i]["reorder_pt"], items[i]["reorder_qty"])
               for i in sorted(items) if stock[i] <= items[i]["reorder_pt"]])
    print("Done. %d pick lines, %d units." % (len(picks), sum(p[2] for p in picks)))


# ------------------------------------------------------------------- onhand

def cmd_onhand(args):
    conn = open_db()
    sql = ("SELECT i.item_no, i.descr, i.uom, i.bin, s.qty_on_hand"
           " FROM items i JOIN stock s ON s.item_no = i.item_no")
    parms = ()
    if args.item_no:
        sql += " WHERE i.item_no = ?"
        parms = (args.item_no,)
    for r in conn.execute(sql + " ORDER BY i.item_no", parms):
        print("%-6s %-44s %-3s %-6s %6d" % tuple(r))


def main():
    ap = argparse.ArgumentParser(description="Central supply restock " + VERSION)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("receive", help="load a receipts file")
    p.add_argument("file")
    p.set_defaults(func=cmd_receive)
    p = sub.add_parser("run", help="nightly restock")
    p.add_argument("--date", default=date.today().isoformat())
    p.add_argument("--counts", required=True)
    p.set_defaults(func=cmd_run)
    p = sub.add_parser("onhand", help="list central supply stock")
    p.add_argument("item_no", nargs="?")
    p.set_defaults(func=cmd_onhand)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
