"""
BatchWeigh - drug room weigh-up
Henry Fork Software, Hickory NC

    python batchweigh.py ticket LOT             print the weigh-up ticket
    python batchweigh.py weigh LOT              weigh up the lot at its station
    python batchweigh.py weigh LOT --replay F   same, but read a saved balance capture
                                                instead of the port. Nothing is written
                                                to the database on a replay.
    python batchweigh.py manual LOT LINE LOAD GRAMS OPERATOR
    python batchweigh.py void POUR_ID           reading should never have been taken
    python batchweigh.py dump POUR_ID           weighed right, then dumped (counts as used)

Add --db PATH if weighlog.db is not in the same folder.

Station PCs are Windows 10 with Python 3.8 and pyserial 3.5. Nothing else is installed
on them, so standard library only.

HISTORY
3.4.1  2026-06-02  AM  #219 Ticket printed machine number in the shade field.
3.4.0  2026-05-11  AM  #207 Lots carry their station number. #211 Machine fill rounded to
                       the nearest 10 L to match the paddle machine controllers.
3.3.0  2026-03-30  AM  #198 Usage report takes price changes in mid-month into account.
3.2.0  2026-02-27  AM  #176 Void and dump. Before this a bad pour was deleted by hand, so
                       pours.status is NULL on everything older than 3.2.
3.1.2  2026-01-12  JZ  #171 Wait for the bucket to come off before the next load.
"""

import argparse
import datetime
import os
import sqlite3
import sys

import scales

VERSION = "3.4.1"

LB_TO_KG = 0.45359237

BALANCE_NAME = "Ostrander PL-4100"
CAPACITY_G = 4100.0
BUCKET_ALLOWANCE_G = 300.0        # tare of the biggest bucket they use
MAX_LOAD_G = CAPACITY_G - BUCKET_ALLOWANCE_G

# class: (fraction of load, smallest tolerance in g)
TOLERANCE = {"DYE": (0.0025, 0.05), "CHEM": (0.01, 0.50)}

READINGS_NEEDED = 3               # stable readings in a row before we take the weight
READING_SPREAD_G = 0.02


class WeighError(Exception):
    pass


# ---------------------------------------------------------------- database

def connect(path):
    if not os.path.exists(path):
        raise WeighError("database not found: %s" % path)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def get_lot(db, lot_no):
    lot = db.execute(
        "SELECT l.*, r.shade FROM lots l JOIN recipes r ON r.recipe_no = l.recipe_no "
        "WHERE l.lot_no = ?", (lot_no,)).fetchone()
    if lot is None:
        raise WeighError("no such lot: %s" % lot_no)
    return lot


def get_station(db, station_no):
    return db.execute("SELECT * FROM stations WHERE station_no = ?",
                      (station_no,)).fetchone()


def get_lines(db, lot):
    return db.execute(
        "SELECT rl.line_no, rl.product_code, rl.basis, rl.amount, p.name, p.class "
        "FROM recipe_lines rl JOIN products p ON p.product_code = rl.product_code "
        "WHERE rl.recipe_no = ? ORDER BY rl.line_no", (lot["recipe_no"],)).fetchall()


def loads_done(db, lot_no, line_no):
    """Load numbers already weighed. Voided and dumped loads have to be done again."""
    rows = db.execute(
        "SELECT load_no FROM pours WHERE lot_no = ? AND line_no = ? "
        "AND (status IS NULL OR status NOT IN ('VOID', 'DUMP'))", (lot_no, line_no))
    return set(r["load_no"] for r in rows)


def record_pour(db, lot, line, load_no, grams, status, operator):
    db.execute(
        "INSERT INTO pours (lot_no, line_no, load_no, product_code, grams, weighed_at, "
        "station_no, operator, status) VALUES (?,?,?,?,?,?,?,?,?)",
        (lot["lot_no"], line["line_no"], load_no, line["product_code"], grams,
         datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), lot["station_no"],
         operator, status))
    db.commit()


# ---------------------------------------------------------------- recipe arithmetic

def lot_kg(lot):
    return lot["weight_lb"] * LB_TO_KG


def liquor_litres(lot):
    """Machine fill, to the nearest 10 L."""
    return int(round(lot_kg(lot) * lot["liquor_ratio"] / 10.0)) * 10


def target_grams(lot, line):
    if line["basis"] == "OWF":        # percent on weight of fabric
        return round(lot_kg(lot) * 1000.0 * line["amount"] / 100.0, 2)
    if line["basis"] == "GPL":        # grams per litre of liquor
        return round(liquor_litres(lot) * line["amount"], 2)
    raise WeighError("recipe line %s: unknown basis %r" % (line["line_no"], line["basis"]))


def split_loads(target):
    """Break a target weight into loads that will go on the balance."""
    loads = []
    left = target
    while left >= 0:
        loads.append(round(min(left, MAX_LOAD_G), 2))
        left = round(left - MAX_LOAD_G, 2)
    return loads


def tolerance_grams(product_class, load):
    fraction, smallest = TOLERANCE[product_class]
    return max(round(load * fraction, 2), smallest)


# ---------------------------------------------------------------- ticket

def print_ticket(db, lot_no, out=sys.stdout):
    lot = get_lot(db, lot_no)
    station = get_station(db, lot["station_no"])
    w = out.write
    w("=" * 64 + "\n")
    w("WEIGH-UP TICKET      LOT %-12s      BatchWeigh %s\n" % (lot_no, VERSION))
    w("=" * 64 + "\n")
    w("Shade    %-28s Recipe   %s\n" % (lot["shade"], lot["recipe_no"]))
    w("Machine  %-28s Station  %s\n" % (lot["machine"], station["name"]))
    w("Weight   %-28s Balance  %s\n" % (
        "%.1f lb / %.2f kg" % (lot["weight_lb"], lot_kg(lot)), BALANCE_NAME))
    w("Fill     %-28s Ratio    %g:1\n" % ("%d L" % liquor_litres(lot), lot["liquor_ratio"]))
    w("-" * 64 + "\n")
    w("LN  PRODUCT                             LOAD      GRAMS     +/-\n")
    w("-" * 64 + "\n")
    for line in get_lines(db, lot):
        loads = split_loads(target_grams(lot, line))
        for i, load in enumerate(loads, 1):
            label = "%-7s %-24s" % (line["product_code"], line["name"][:24])
            w("%2s  %-33s %2d/%-2d %10.2f %7.2f\n" % (
                line["line_no"] if i == 1 else "", label if i == 1 else "",
                i, len(loads), load, tolerance_grams(line["class"], load)))
    w("-" * 64 + "\n")


# ---------------------------------------------------------------- weighing

def open_port(station):
    import serial                      # pyserial, only on the station PCs
    return serial.Serial(station["port"], 2400, bytesize=7, parity="E", stopbits=1,
                         timeout=1)


def wait_for_clear(readings, last_load):
    """Bucket has to come off before we start looking for the next load."""
    for r in readings:
        if r is not None and r.grams < last_load * 0.10:
            return
    raise WeighError("balance stopped sending")


def capture_weight(readings, target, tol):
    """Return the weight once it has sat still, net and in tolerance."""
    run = []
    for r in readings:
        if r is None or not r.stable or not r.net or abs(r.grams - target) > tol:
            run = []
            continue
        if run and abs(r.grams - run[0]) > READING_SPREAD_G:
            run = []
        run.append(r.grams)
        if len(run) == READINGS_NEEDED:
            return run[-1]
    raise WeighError("balance stopped sending")


def weigh_lot(db, lot_no, replay=None, operator="", out=sys.stdout):
    """Run the weigh-up. Returns [(line_no, load_no, product_code, grams), ...]"""
    lot = get_lot(db, lot_no)
    station = get_station(db, lot["station_no"])
    driver = scales.get_driver(station["balance"])
    stream = open(replay, "rb") if replay else open_port(station)
    readings = driver.readings(stream)
    taken = []
    last_load = None
    try:
        for line in get_lines(db, lot):
            loads = split_loads(target_grams(lot, line))
            done = loads_done(db, lot_no, line["line_no"])
            for load_no, load in enumerate(loads, 1):
                if load_no in done:
                    continue
                if last_load is not None:
                    wait_for_clear(readings, last_load)
                tol = tolerance_grams(line["class"], load)
                out.write("%2d  %-7s load %d/%d  target %9.2f  " % (
                    line["line_no"], line["product_code"], load_no, len(loads), load))
                out.flush()
                grams = capture_weight(readings, load, tol)
                out.write("took %9.2f\n" % grams)
                if not replay:
                    record_pour(db, lot, line, load_no, grams, "OK", operator)
                taken.append((line["line_no"], load_no, line["product_code"], grams))
                last_load = load
    finally:
        stream.close()
    return taken


def manual_entry(db, lot_no, line_no, load_no, grams, operator):
    lot = get_lot(db, lot_no)
    for line in get_lines(db, lot):
        if line["line_no"] == line_no:
            record_pour(db, lot, line, load_no, grams, "MAN", operator)
            return
    raise WeighError("lot %s has no line %s" % (lot_no, line_no))


def mark_pour(db, pour_id, status):
    cur = db.execute("UPDATE pours SET status = ? WHERE pour_id = ?", (status, pour_id))
    if cur.rowcount != 1:
        raise WeighError("no such pour: %s" % pour_id)
    db.commit()


# ---------------------------------------------------------------- command line

def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(prog="batchweigh", description="BatchWeigh " + VERSION)
    ap.add_argument("--db", default=os.path.join(here, "weighlog.db"))
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    p = sub.add_parser("ticket")
    p.add_argument("lot")
    p = sub.add_parser("weigh")
    p.add_argument("lot")
    p.add_argument("--replay")
    p.add_argument("--operator", default="")
    p = sub.add_parser("manual")
    p.add_argument("lot")
    p.add_argument("line", type=int)
    p.add_argument("load", type=int)
    p.add_argument("grams", type=float)
    p.add_argument("operator")
    for name in ("void", "dump"):
        p = sub.add_parser(name)
        p.add_argument("pour_id", type=int)
    args = ap.parse_args(argv)

    try:
        db = connect(args.db)
        if args.cmd == "ticket":
            print_ticket(db, args.lot)
        elif args.cmd == "weigh":
            weigh_lot(db, args.lot, args.replay, args.operator)
        elif args.cmd == "manual":
            manual_entry(db, args.lot, args.line, args.load, args.grams, args.operator)
        else:
            mark_pour(db, args.pour_id, args.cmd.upper())
    except (WeighError, scales.ScaleError) as e:
        sys.stderr.write("\nBatchWeigh: %s\n" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
