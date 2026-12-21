#!/usr/bin/env python3
"""
restock.py - nightly station restock, central supply
Panorama Ambulance Service, Inc.

Usage (run from the folder that holds supply.db):

    python restock.py receive receipts_2026-03-09.csv
    python restock.py run --date 2026-03-09 --counts station_counts_2026-03-09.csv
    python restock.py onhand [item_no]
    python restock.py trace item_no lot_no

"run" reads the evening station counts, works out what each station needs to
get back to par, issues it from central supply by lot and writes
    picklist_<date>.csv   what the night tech pulls, and from which lot
    shorts_<date>.csv     what we could not fill
    pull_<date>.csv       lots too close to expiration to issue, or expired
    reorder_<date>.csv    items at or below reorder point, for Purchasing

Stock is kept by lot in the "lot" table. "stock" is a view that adds the lots
up, so it can be read but not updated. The days a lot must have left before it
may be issued are in the "shelf_life" table, by item category. load_lots.py
sets these up, once, before 3.0 is used.

"receive" and "run" do all of their work or none of it. If either one stops
with an error, supply.db is as it was before, and "run" leaves no files.

Change history
  1.0  2017-08  R. Gibson   first version, replaced the Access database
  2.0  2020-04  R. Gibson   moved to SQLite, added issue packs
  2.1  2021-01  R. Gibson   last count wins when a station sends a recount
  2.2  2022-11  I. Walsh    CRIT flag on the pick list
  2.3  2024-02  I. Walsh    reorder file for Purchasing
  2.4  2025-06  I. Walsh    receipts kept in their own table
  3.0  2026-03  I. Walsh    lot and expiration tracking, pull list, trace,
                            new shortage rule (CR-2026-014)
"""

import argparse
import csv
import os
import sqlite3
import sys
from calendar import monthrange
from contextlib import contextmanager
from datetime import date, datetime
from fractions import Fraction

VERSION = "3.0"
DB_FILE = "supply.db"
NOLOT = "NOLOT"         # lot number carried for items with dated = 'N'


def open_db():
    if not os.path.exists(DB_FILE):
        stop("%s is not in this folder" % DB_FILE)
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def has_lots(conn):
    """True once load_lots.py has set this database up for 3.0."""
    return conn.execute("SELECT 1 FROM sqlite_master WHERE type = 'table'"
                        " AND name = 'lot'").fetchone() is not None


def open_lot_db():
    conn = open_db()
    if not has_lots(conn):
        stop("supply.db has no lots yet, run load_lots.py first")
    return conn


@contextmanager
def all_or_nothing(conn):
    """One step: a single transaction, plus the files the step writes.

    Yields a list for write_csv to note its files in. If anything goes wrong
    the transaction is rolled back and those files are removed. The database is
    locked from the start, so a reader cannot hold up the commit at the end.
    """
    files = []
    try:
        with conn:
            conn.execute("BEGIN EXCLUSIVE")
            yield files
    except BaseException:
        for name in files:
            os.remove(name)
        raise


def stop(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def write_csv(files, name, header, rows):
    with open(name, "w", newline="", encoding="utf-8") as f:
        files.append(name)
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("  wrote %s (%d lines)" % (name, len(rows)))


def round_up(qty, pack):
    """Round qty up to a whole number of issue packs."""
    return -(-qty // pack) * pack


def read_exp(text):
    """Return an expiration as a date. Month and year only means the last day
    of that month. Raises ValueError if it is not a date."""
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    for fmt in ("%Y-%m", "%m/%Y"):
        try:
            return month_end(datetime.strptime(text, fmt))
        except ValueError:
            pass
    raise ValueError("bad expiration '%s'" % text)


def month_end(d):
    return date(d.year, d.month, monthrange(d.year, d.month)[1])


def lot_order(lot):
    """Sort key for issuing: earliest expiration, then lower lot number.

    Lot numbers that are all digits compare as numbers, the rest as text.
    """
    no = lot["lot_no"]
    number = (0, int(no), no) if no.isdecimal() else (1, 0, no)
    return (lot["exp_date"] or "", number)


# ------------------------------------------------------------------ receive

def cmd_receive(args):
    conn = open_lot_db()
    with all_or_nothing(conn):
        receive(conn, args.file)


def receive(conn, filename):
    items = {r["item_no"]: r for r in conn.execute("SELECT * FROM items")}
    on_file = {(r["item_no"], r["lot_no"]): r["exp_date"]
               for r in conn.execute("SELECT * FROM lot")}
    with open(filename, newline="", encoding="utf-8-sig") as f:
        lines = list(csv.DictReader(f))

    receipts = []
    for n, r in enumerate(lines, start=2):
        if r["item_no"] not in items:
            stop("line %d: item %s not on file, nothing loaded" % (n, r["item_no"]))
        it = items[r["item_no"]]
        if not r["qty"].isdigit() or int(r["qty"]) == 0:
            stop("line %d: bad quantity '%s', nothing loaded" % (n, r["qty"]))
        if int(r["qty"]) % it["issue_pack"]:
            stop("line %d: item %s quantity %s is not a whole number of issue packs"
                 " of %d, nothing loaded" % (n, it["item_no"], r["qty"], it["issue_pack"]))

        if it["dated"] == "N":
            lot_no, exp = NOLOT, None
        else:
            lot_no = (r.get("lot_no") or "").strip()
            exp = (r.get("exp_date") or "").strip()
            if not lot_no or not exp:
                stop("line %d: item %s came without a lot or expiration, nothing loaded"
                     % (n, it["item_no"]))
            try:
                exp = read_exp(exp).isoformat()
            except ValueError as e:
                stop("line %d: item %s lot %s: %s, nothing loaded"
                     % (n, it["item_no"], lot_no, e))
            have = on_file.setdefault((it["item_no"], lot_no), exp)
            if have != exp:
                stop("line %d: item %s lot %s came with expiration %s but is on file"
                     " with %s, nothing loaded" % (n, it["item_no"], lot_no, exp, have))
        receipts.append((r["po_no"], it["item_no"], int(r["qty"]), r["rcv_date"],
                         filename, lot_no, exp))

    if conn.execute("SELECT 1 FROM receipt WHERE source_file = ? LIMIT 1",
                    (filename,)).fetchone():
        stop("%s has already been loaded" % filename)

    for rec in receipts:
        conn.execute(
            "INSERT INTO receipt (po_no, item_no, qty, rcv_date, source_file,"
            " lot_no, exp_date) VALUES (?,?,?,?,?,?,?)", rec)
        add_to_lot(conn, rec[1], rec[5], rec[6], rec[2])
    print("%d receipt lines loaded from %s" % (len(lines), filename))


def add_to_lot(conn, item_no, lot_no, exp, qty):
    conn.execute("INSERT INTO lot (item_no, lot_no, exp_date, qty) VALUES (?,?,?,?)"
                 " ON CONFLICT (item_no, lot_no) DO UPDATE SET qty = qty + excluded.qty",
                 (item_no, lot_no, exp, qty))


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


def share_out(usable, wants, pack):
    """Split what there is of one item between the stations that need it.

    usable is how many may be issued, in whole packs. wants is a list of dicts
    in station order with st, have, min, par, drive and need. Returns
    {station_no: qty}, zeros included.
    """
    if usable >= sum(w["need"] for w in wants):
        return {w["st"]: w["need"] for w in wants}

    give = {w["st"]: 0 for w in wants}
    # Up to minimum first, longest drive first.
    for w in sorted(wants, key=lambda w: (-w["drive"], w["st"])):
        if w["have"] < w["min"]:
            qty = min(round_up(w["min"] - w["have"], pack), w["need"], usable)
            give[w["st"]] = qty
            usable -= qty
    # Then a pack at a time to whoever is lowest as a percent of par.
    while usable >= pack:
        w = min((w for w in wants if give[w["st"]] < w["need"]),
                key=lambda w: (Fraction(w["have"] + give[w["st"]], w["par"]), w["st"]))
        give[w["st"]] += pack
        usable -= pack
    return give


def load_lots(conn, items, run_date):
    """Return (usable, held), each {item_no: [lot, ...]} in the order to issue.

    A lot is usable if it has no expiration, or has at least the days left
    that shelf_life asks for. Lots with nothing left are not included.
    """
    min_days = {r["category"]: r["min_days"] for r in conn.execute("SELECT * FROM shelf_life")}
    usable = {i: [] for i in items}
    held = {i: [] for i in items}
    for r in conn.execute("SELECT * FROM lot WHERE qty > 0"):
        lot = dict(r, days_left=None)
        ok = True
        if lot["exp_date"]:
            category = items[lot["item_no"]]["category"]
            if category not in min_days:
                stop("item %s: category %s is not in the shelf_life table"
                     % (lot["item_no"], category))
            lot["days_left"] = (date.fromisoformat(lot["exp_date"]) - run_date).days
            ok = lot["days_left"] >= min_days[category]
        (usable if ok else held)[lot["item_no"]].append(lot)
    for lots in list(usable.values()) + list(held.values()):
        lots.sort(key=lot_order)
    return usable, held


def cmd_run(args):
    run_date = datetime.strptime(args.date, "%Y-%m-%d").date()
    conn = open_lot_db()
    with all_or_nothing(conn) as files:
        run(conn, files, run_date, args.counts)


def run(conn, files, run_date, counts_file):
    d = run_date.isoformat()
    if conn.execute("SELECT 1 FROM run_log WHERE run_date = ?", (d,)).fetchone():
        stop("restock for %s has already been run" % run_date)

    print("Restock %s  run date %s" % (VERSION, run_date))
    stations = {r["station_no"]: r for r in conn.execute(
        "SELECT * FROM stations WHERE active = 'Y'")}
    all_items = {r["item_no"]: r for r in conn.execute("SELECT * FROM items")}
    items = {i: r for i, r in all_items.items() if r["active"] == "Y"}
    par = {(r["station_no"], r["item_no"]): r for r in conn.execute("SELECT * FROM par")
           if r["station_no"] in stations and r["item_no"] in items}
    counts = load_counts(conn, counts_file, stations, items, par)
    usable, held = load_lots(conn, all_items, run_date)

    # picks: (station_no, item_no, lot, qty, flag), each item's lots in issue order
    picks, shorts = [], []
    for item_no in sorted(items):
        it = items[item_no]
        pack = it["issue_pack"]
        wants = []
        for st in sorted(stations):
            if (st, item_no) not in counts:
                continue
            p = par[(st, item_no)]
            have = counts[(st, item_no)]
            if have >= p["par_qty"]:
                continue
            wants.append({"st": st, "have": have, "min": p["min_qty"], "par": p["par_qty"],
                          "drive": stations[st]["drive_min"],
                          "need": round_up(p["par_qty"] - have, pack)})

        lots = usable[item_no]
        give = share_out(sum(lot["qty"] for lot in lots) // pack * pack, wants, pack)
        for w in wants:
            left = give[w["st"]]
            for lot in lots:
                qty = min(left, lot["qty"])
                if qty > 0:
                    lot["qty"] -= qty
                    left -= qty
                    picks.append((w["st"], item_no, lot, qty,
                                  "CRIT" if w["have"] < w["min"] else ""))
            if give[w["st"]] < w["need"]:
                shorts.append((item_no, it["descr"], w["st"], w["have"], w["min"], w["par"],
                               w["need"], give[w["st"]], w["need"] - give[w["st"]]))

    units = sum(p[3] for p in picks)
    for st, item_no, lot, qty, flag in picks:
        conn.execute("INSERT INTO pick (run_date, station_no, item_no, qty, lot_no)"
                     " VALUES (?,?,?,?,?)", (d, st, item_no, qty, lot["lot_no"]))
        conn.execute("UPDATE lot SET qty = qty - ? WHERE item_no = ? AND lot_no = ?",
                     (qty, item_no, lot["lot_no"]))
    conn.execute("INSERT INTO run_log (run_date, run_at, version, pick_lines, units)"
                 " VALUES (?,?,?,?,?)",
                 (d, datetime.now().strftime("%Y-%m-%d %H:%M"), VERSION, len(picks), units))

    picks.sort(key=lambda p: (p[0], items[p[1]]["bin"], p[1], lot_order(p[2])))
    write_csv(files, "picklist_%s.csv" % d,
              ["station_no", "station_name", "bin", "item_no", "descr", "uom",
               "lot_no", "exp_date", "qty", "flag"],
              [(st, stations[st]["name"], items[i]["bin"], i, items[i]["descr"],
                items[i]["uom"], lot["lot_no"], lot["exp_date"], qty, flag)
               for st, i, lot, qty, flag in picks])
    write_csv(files, "shorts_%s.csv" % d,
              ["item_no", "descr", "station_no", "on_hand", "min_qty", "par_qty",
               "need", "issued", "short"], shorts)
    write_csv(files, "pull_%s.csv" % d,
              ["bin", "item_no", "descr", "lot_no", "exp_date", "days_left", "qty", "status"],
              [(all_items[i]["bin"], i, all_items[i]["descr"], lot["lot_no"], lot["exp_date"],
                lot["days_left"], lot["qty"],
                "EXPIRED" if lot["days_left"] < 0 else "SHORT DATED")
               for i in sorted(all_items, key=lambda i: (all_items[i]["bin"], i))
               for lot in held[i]])
    reorder = []
    for i in sorted(items):
        usable_qty = sum(lot["qty"] for lot in usable[i])
        if usable_qty <= items[i]["reorder_pt"]:
            reorder.append((i, items[i]["descr"], items[i]["uom"], usable_qty,
                            usable_qty + sum(lot["qty"] for lot in held[i]),
                            items[i]["reorder_pt"], items[i]["reorder_qty"]))
    write_csv(files, "reorder_%s.csv" % d,
              ["item_no", "descr", "uom", "usable_qty", "on_hand", "reorder_pt", "order_qty"],
              reorder)
    print("Done. %d pick lines, %d units." % (len(picks), units))


# ---------------------------------------------------------- onhand and trace

def cmd_onhand(args):
    conn = open_lot_db()
    sql = ("SELECT i.item_no, i.descr, i.uom, i.bin, s.qty_on_hand"
           " FROM items i JOIN stock s ON s.item_no = i.item_no")
    parms = ()
    if args.item_no:
        sql += " WHERE i.item_no = ?"
        parms = (args.item_no,)
    for r in conn.execute(sql + " ORDER BY i.item_no", parms).fetchall():
        print("%-6s %-44s %-3s %-6s %6d" % tuple(r))
        lots = conn.execute("SELECT * FROM lot WHERE item_no = ? AND qty > 0", (r["item_no"],))
        for lot in sorted(lots, key=lot_order):
            exp = "exp " + lot["exp_date"] if lot["exp_date"] else ""
            print("         lot %-20s %-14s %6d" % (lot["lot_no"], exp, lot["qty"]))


def cmd_trace(args):
    conn = open_lot_db()
    key = (args.item_no, args.lot_no)
    it = conn.execute("SELECT * FROM items WHERE item_no = ?", key[:1]).fetchone()
    if not it:
        stop("item %s not on file" % args.item_no)
    lot = conn.execute("SELECT * FROM lot WHERE item_no = ? AND lot_no = ?", key).fetchone()
    if not lot:
        known = [r["lot_no"] for r in conn.execute(
            "SELECT lot_no FROM lot WHERE item_no = ? ORDER BY lot_no", key[:1])]
        stop("item %s has no lot %s. Lots on file: %s"
             % (args.item_no, args.lot_no, ", ".join(known) or "none"))

    print("Item %s  %s" % (it["item_no"], it["descr"]))
    print("Lot  %s  %s" % (lot["lot_no"],
                           "exp " + lot["exp_date"] if lot["exp_date"] else "no expiration"))
    print("Received")
    start = conn.execute("SELECT * FROM lot_start WHERE item_no = ? AND lot_no = ?",
                         key).fetchone()
    if start:
        print("  already on the shelf at the starting lot count %15d %s" % (start["qty"], it["uom"]))
        print("    (from %s; receipts and issues" % start["source_file"])
        print("    before that count were not kept by lot, so no date or PO)")
    receipts = conn.execute("SELECT * FROM receipt WHERE item_no = ? AND lot_no = ?"
                            " ORDER BY rcv_date, id", key).fetchall()
    for r in receipts:
        print("  %s  %-35s %15d %s" % (r["rcv_date"], r["po_no"], r["qty"], it["uom"]))
    print("Issued")
    picks = conn.execute("SELECT p.*, s.name FROM pick p JOIN stations s"
                         " ON s.station_no = p.station_no WHERE item_no = ? AND lot_no = ?"
                         " ORDER BY run_date, p.station_no, id", key).fetchall()
    for p in picks:
        print("  %s  %2d %-32s %15d %s"
              % (p["run_date"], p["station_no"], p["name"], p["qty"], it["uom"]))
    print("  %-47s %15d %s" % ("total issued" if picks else "none",
                               sum(p["qty"] for p in picks), it["uom"]))
    print("%-49s %15d %s" % ("Left in central supply", lot["qty"], it["uom"]))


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
    p = sub.add_parser("onhand", help="list central supply stock by lot")
    p.add_argument("item_no", nargs="?")
    p.set_defaults(func=cmd_onhand)
    p = sub.add_parser("trace", help="show where a lot came from and where it went")
    p.add_argument("item_no")
    p.add_argument("lot_no")
    p.set_defaults(func=cmd_trace)
    args = ap.parse_args()
    try:
        args.func(args)
    except (OSError, sqlite3.Error) as e:
        stop("%s. Nothing was changed in %s." % (e, DB_FILE))


if __name__ == "__main__":
    main()
