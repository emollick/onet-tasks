#!/usr/bin/env python3
"""
Longline 2.6.4  -  nightly warehouse load utility
Skerry Pacific Seafoods, Data Platform Engineering

  longline_2.6.4.py --db warehouse.db --config feeds.json run FEED FILE BATCH
  longline_2.6.4.py --db warehouse.db --config feeds.json night LANDING_DIR BATCH
  longline_2.6.4.py --db warehouse.db --config feeds.json status

Production release since 2024-09-17.
"""
import argparse
import csv
import json
import os
import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

VERSION = "2.6.4"
OPEN_END = "9999-12-31"
KG_TO_LB = 2.2046
PACIFIC = ZoneInfo("America/Los_Angeles")


class Reject(Exception):
    pass


class Abort(Exception):
    pass


def clean(v):
    v = (v or "").strip()
    return v or None


def day_before(iso):
    return (date.fromisoformat(iso) - timedelta(days=1)).isoformat()


def check_date(v):
    try:
        return date.fromisoformat((v or "").strip()).isoformat()
    except ValueError:
        raise Reject("BAD_DATE")


def check_ts(v):
    try:
        return datetime.strptime((v or "").strip(), "%Y-%m-%d %H:%M")
    except ValueError:
        raise Reject("BAD_TIMESTAMP")


def business_date(ts):
    return ts.replace(tzinfo=timezone.utc).astimezone(PACIFIC).date().isoformat()


def to_lb(raw, uom):
    try:
        w = float(raw)
    except (TypeError, ValueError):
        raise Reject("BAD_WEIGHT")
    if w < 0:
        raise Reject("NEGATIVE_WEIGHT")
    if uom == "KG":
        w = w * KG_TO_LB
    return int(round(w))


def money(lb, price):
    if price is None:
        return None
    return float((Decimal(lb) * Decimal(price)).quantize(Decimal("0.01"), ROUND_HALF_UP))


class Loader:
    def __init__(self, db, config):
        self.con = sqlite3.connect(db, isolation_level=None)
        self.con.row_factory = sqlite3.Row
        with open(config) as fh:
            self.cfg = json.load(fh)
        self.species = {r[0] for r in self.con.execute("SELECT species_code FROM ref_species")}

    # ------------------------------------------------------------------ run
    def run(self, feed, path, batch):
        f = self.cfg["feeds"][feed]
        self.f, self.batch = f, batch
        self.n = dict(read=0, ins=0, upd=0, unch=0, rej=0)
        row = self.con.execute("SELECT watermark FROM ctl_watermark WHERE feed=?", (feed,)).fetchone()
        wm = row["watermark"] if row else ""
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.n["read"] = len(rows)
        fresh = [r for r in rows if (r["updated_at"] or "").strip() >= wm]
        self.n["unch"] = len(rows) - len(fresh)
        rejects, status = [], "OK"
        self.con.execute("BEGIN")
        try:
            if f["type"] == "insert":
                # boundary minute is sent again in full, so take it out and put it back
                self.con.execute("DELETE FROM %s WHERE updated_at >= ?" % f["target"], (wm,))
            if f["type"] == "scd2":
                fresh.sort(key=lambda r: (r["effective_date"], r["updated_at"]))
            handler = getattr(self, "load_" + f["handler"])
            for r in fresh:
                try:
                    self.n[handler(r)] += 1
                except Reject as e:
                    self.n["rej"] += 1
                    rejects.append((str(e), json.dumps(r)))
            if fresh and 100.0 * self.n["rej"] / len(fresh) > f["max_reject_pct"]:
                raise Abort("reject limit exceeded")
            stamps = [r["updated_at"].strip() for r in fresh if clean(r["updated_at"])]
            if stamps:
                self.con.execute(
                    "INSERT INTO ctl_watermark(feed, watermark, batch) VALUES (?,?,?) "
                    "ON CONFLICT(feed) DO UPDATE SET watermark=excluded.watermark, batch=excluded.batch",
                    (feed, max(stamps), batch))
            self.con.execute("COMMIT")
        except Abort:
            self.con.execute("ROLLBACK")
            status = "ABORTED"
        self.finish(feed, path, rejects, status)
        return status

    def finish(self, feed, path, rejects, status):
        n = self.n
        cur = self.con.execute(
            "INSERT INTO ctl_run(feed, batch, file_name, version, rows_read, inserted, updated, unchanged,"
            " rejected, status, started_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (feed, self.batch, os.path.basename(path), VERSION, n["read"], n["ins"], n["upd"], n["unch"],
             n["rej"], status, datetime.now().isoformat(" ", "seconds")))
        for reason, raw in rejects:
            self.con.execute("INSERT INTO ctl_reject(run_id, feed, reason, raw_row) VALUES (?,?,?,?)",
                             (cur.lastrowid, feed, reason, raw))
        print("%-16s %s read=%d ins=%d upd=%d unch=%d rej=%d  %s" % (
            feed, self.batch, n["read"], n["ins"], n["upd"], n["unch"], n["rej"], status))

    # ----------------------------------------------------------- dimensions
    def load_dimension(self, r):
        f = self.f
        t, sk = f["target"], f["sk"]
        key = [clean(r[k]) for k in f["key"]]
        if None in key:
            raise Reject("MISSING_KEY")
        eff = check_date(r["effective_date"])
        where = " AND ".join("%s=?" % k for k in f["key"])
        cur = self.con.execute("SELECT * FROM %s WHERE %s AND is_current=1" % (t, where), key).fetchone()
        if clean(r["op"]) == "D":
            if cur is None:
                return "unch"
            self.con.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=1, batch=? WHERE %s=?" % (t, sk),
                             (day_before(eff), self.batch, cur[sk]))
            return "upd"
        vals = [clean(r[a]) for a in f["attrs"]]
        carried = [clean(r[c]) for c in f["carried"]]
        cols = f["attrs"] + f["carried"]
        if cur is not None:
            if eff < cur["eff_from"]:
                raise Reject("LATE_EFFECTIVE")
            if all(cur[a] == v for a, v in zip(f["attrs"], vals)):
                return "unch"
            if eff == cur["eff_from"]:
                self.con.execute("UPDATE %s SET %s, batch=? WHERE %s=?" % (
                    t, ", ".join("%s=?" % c for c in cols), sk), vals + carried + [self.batch, cur[sk]])
                return "upd"
            self.con.execute("UPDATE %s SET eff_to=?, is_current=0 WHERE %s=?" % (t, sk),
                             (day_before(eff), cur[sk]))
        names = f["key"] + cols + ["eff_from", "eff_to", "is_current", "is_deleted", "batch"]
        self.con.execute("INSERT INTO %s(%s) VALUES (%s)" % (t, ",".join(names), ",".join("?" * len(names))),
                         key + vals + carried + [eff, OPEN_END, 1, 0, self.batch])
        return "upd" if cur is not None else "ins"

    # ---------------------------------------------------------------- facts
    def as_of(self, table, keys, on):
        where = " AND ".join("%s=?" % k for k in keys)
        return self.con.execute(
            "SELECT * FROM %s WHERE %s AND ? BETWEEN eff_from AND eff_to ORDER BY eff_from" % (table, where),
            list(keys.values()) + [on]).fetchone()

    def plant(self, r, on):
        p = self.as_of("dim_plant", {"plant_code": clean(r["plant_code"])}, on)
        if p is None:
            raise Reject("UNKNOWN_PLANT")
        return p

    def load_fish_ticket(self, r):
        ticket, line = clean(r["ticket_no"]), clean(r["line_no"])
        if not ticket or not line:
            raise Reject("MISSING_KEY")
        delivered, stamp = check_ts(r["delivered_at"]), check_ts(r["updated_at"])
        sp, grade = clean(r["species_code"]), clean(r["grade"])
        if sp not in self.species:
            raise Reject("UNKNOWN_SPECIES")
        on = business_date(delivered)
        p = self.plant(r, on)
        lb = to_lb(r["weight"], p["weight_uom"])
        v = self.as_of("dim_vessel", {"vessel_id": clean(r["vessel_id"])}, on)
        pr = self.as_of("dim_price", {"plant_code": p["plant_code"], "species_code": sp, "grade": grade}, on)
        rec = dict(vessel_id=clean(r["vessel_id"]), plant_code=p["plant_code"],
                   vessel_sk=v["vessel_sk"] if v else -1, plant_sk=p["plant_sk"],
                   price_sk=pr["price_sk"] if pr else -1,
                   delivered_at=delivered.strftime("%Y-%m-%d %H:%M"), business_date=on, species_code=sp,
                   grade=grade, weight_lb=lb, gross_value=money(lb, pr["price_per_lb"] if pr else None))
        old = self.con.execute("SELECT * FROM fact_fish_ticket WHERE ticket_no=? AND line_no=?",
                               (ticket, line)).fetchone()
        ts = stamp.strftime("%Y-%m-%d %H:%M")
        if old is None:
            cols = ["ticket_no", "line_no"] + list(rec) + ["updated_at", "batch"]
            self.con.execute("INSERT INTO fact_fish_ticket(%s) VALUES (%s)" % (
                ",".join(cols), ",".join("?" * len(cols))), [ticket, line] + list(rec.values()) + [ts, self.batch])
            return "ins"
        if ts < old["updated_at"] or all(old[k] == rec[k] for k in rec):
            return "unch"
        self.con.execute("UPDATE fact_fish_ticket SET %s, updated_at=?, batch=? WHERE ticket_no=? AND line_no=?" %
                         ", ".join("%s=?" % k for k in rec), list(rec.values()) + [ts, self.batch, ticket, line])
        return "upd"

    def load_settlement_adj(self, r):
        posted, stamp = check_date(r["posted_date"]), check_ts(r["updated_at"])
        try:
            amt = float(Decimal(r["amount"]))
        except Exception:
            raise Reject("BAD_AMOUNT")
        v = self.as_of("dim_vessel", {"vessel_id": clean(r["vessel_id"])}, posted)
        self.con.execute("INSERT INTO fact_settlement_adj(vessel_id, vessel_sk, adj_type, amount, memo, posted_date,"
                         " updated_at, batch) VALUES (?,?,?,?,?,?,?,?)",
                         (clean(r["vessel_id"]), v["vessel_sk"] if v else -1, clean(r["adj_type"]), amt,
                          clean(r["memo"]), posted, stamp.strftime("%Y-%m-%d %H:%M"), self.batch))
        return "ins"

    def load_pallet_move(self, r):
        if not clean(r["pallet_id"]):
            raise Reject("MISSING_KEY")
        moved, stamp = check_ts(r["moved_at"]), check_ts(r["updated_at"])
        on = business_date(moved)
        p = self.plant(r, on)
        self.con.execute("INSERT INTO fact_pallet_move(pallet_id, plant_sk, from_loc, to_loc, weight_lb, moved_at,"
                         " business_date, updated_at, batch) VALUES (?,?,?,?,?,?,?,?,?)",
                         (clean(r["pallet_id"]), p["plant_sk"], clean(r["from_loc"]), clean(r["to_loc"]),
                          to_lb(r["weight"], p["weight_uom"]), moved.strftime("%Y-%m-%d %H:%M"), on,
                          stamp.strftime("%Y-%m-%d %H:%M"), self.batch))
        return "ins"

    # ---------------------------------------------------------------- night
    def night(self, landing, batch):
        worst = 0
        for feed in sorted(self.cfg["feeds"], key=lambda k: self.cfg["feeds"][k]["order"]):
            path = os.path.join(landing, "%s_%s.csv" % (feed, batch))
            if not os.path.exists(path):
                print("%-16s %s no file" % (feed, batch))
                continue
            if self.run(feed, path, batch) != "OK":
                worst = 1
        return worst

    def status(self):
        for r in self.con.execute("SELECT * FROM ctl_watermark ORDER BY feed"):
            print("%-16s %-20s %s" % (r["feed"], r["watermark"], r["batch"]))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="longline", description="Longline " + VERSION)
    ap.add_argument("--db", required=True)
    ap.add_argument("--config", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("feed"), p.add_argument("file"), p.add_argument("batch")
    p = sub.add_parser("night")
    p.add_argument("landing"), p.add_argument("batch")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    ll = Loader(a.db, a.config)
    if a.cmd == "run":
        return 0 if ll.run(a.feed, a.file, a.batch) == "OK" else 1
    if a.cmd == "night":
        return ll.night(a.landing, a.batch)
    ll.status()
    return 0


if __name__ == "__main__":
    sys.exit(main())
