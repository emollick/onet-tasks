#!/usr/bin/env python3
"""
Longline 3.0.0rc2  -  nightly warehouse load utility
Skerry Pacific Seafoods, Data Platform Engineering

  longline_3.0.0rc2.py --db warehouse.db --config feeds.json migrate
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json run FEED FILE BATCH
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json night LANDING_DIR BATCH
  longline_3.0.0rc2.py --db warehouse.db --config feeds.json status

Release candidate 2, built 2026-03-03. See Longline_3.0_Release_Notes.docx.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sqlite3
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from zoneinfo import ZoneInfo

VERSION = "3.0.0rc2"
SCHEMA = 3
OPEN_END = "9999-12-31"
INFERRED_FROM = "1900-01-01"
KG_TO_LB = Decimal("2.2046")
CENT = Decimal("0.01")


class LonglineError(Exception):
    """Stops the command with a message."""


class RowReject(Exception):
    """Sends one row to ctl_reject and carries on."""


class ChunkAbort(Exception):
    """Rolls back the chunk in hand and stops the feed."""


# --------------------------------------------------------------------------- values
def clean(v):
    """Trim, and treat a blank as NULL (LR-06)."""
    if v is None:
        return None
    v = str(v).strip()
    return v or None


def parse_date(v):
    try:
        return date.fromisoformat((v or "").strip()).isoformat()
    except ValueError:
        raise RowReject("BAD_DATE")


def parse_utc(v):
    try:
        return datetime.strptime((v or "").strip(), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    except ValueError:
        raise RowReject("BAD_TIMESTAMP")


def stamp(ts):
    """Watermark form: 2026-02-23T10:00Z."""
    return ts.strftime("%Y-%m-%dT%H:%MZ")


def unstamp(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%MZ").replace(tzinfo=timezone.utc)


def raw(ts):
    return ts.strftime("%Y-%m-%d %H:%M")


def pounds(value, uom):
    try:
        w = Decimal((value or "").strip())
    except InvalidOperation:
        raise RowReject("BAD_WEIGHT")
    if w < 0:
        raise RowReject("NEGATIVE_WEIGHT")
    if uom == "KG":
        w *= KG_TO_LB
    return int(w.quantize(Decimal(1), ROUND_HALF_UP))


def extend(lb, price):
    if price is None:
        return None
    return float((Decimal(lb) * Decimal(price)).quantize(CENT, ROUND_HALF_UP))


def row_hash(values):
    """One digest over the tracked attributes, in config order."""
    parts = [v for v in (clean(x) for x in values) if v is not None]
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


# --------------------------------------------------------------------------- run counts
@dataclass
class Counts:
    read: int = 0
    inserted: int = 0
    updated: int = 0
    unchanged: int = 0
    rejected: int = 0

    def close(self):
        self.unchanged = self.read - self.inserted - self.updated - self.rejected

    @property
    def balanced(self):
        return self.read == self.inserted + self.updated + self.unchanged + self.rejected


# --------------------------------------------------------------------------- loader
class Loader:
    def __init__(self, db, config):
        if not os.path.exists(db):
            raise LonglineError("no such warehouse: %s" % db)
        self.con = sqlite3.connect(db, isolation_level=None)
        self.con.row_factory = sqlite3.Row
        with open(config, encoding="utf-8") as fh:
            self.cfg = json.load(fh)["feeds"]
        self.species = {r[0] for r in self.con.execute("SELECT species_code FROM ref_species")}

    def schema_version(self):
        return self.con.execute("SELECT version FROM ctl_schema").fetchone()[0]

    # ---- migrate ----------------------------------------------------------
    def migrate(self):
        """2.x warehouse to 3.0. Runs once per warehouse, in a single transaction."""
        if self.schema_version() >= SCHEMA:
            raise LonglineError("warehouse is already at schema %d" % self.schema_version())
        c = self.con
        c.execute("BEGIN")
        for feed in self.cfg.values():
            if feed["type"] != "scd2":
                continue
            t, sk = feed["target"], feed["sk"]
            c.execute("ALTER TABLE %s ADD COLUMN row_hash TEXT" % t)
            c.execute("ALTER TABLE %s ADD COLUMN is_inferred INTEGER NOT NULL DEFAULT 0" % t)
            for r in c.execute("SELECT * FROM %s" % t).fetchall():
                eff_to = r["eff_to"]
                if eff_to != OPEN_END:
                    eff_to = (date.fromisoformat(eff_to) + timedelta(days=1)).isoformat()
                c.execute("UPDATE %s SET row_hash=?, eff_to=? WHERE %s=?" % (t, sk),
                          (row_hash(r[a] for a in feed["attrs"]), eff_to, r[sk]))
        for r in c.execute("SELECT feed, watermark FROM ctl_watermark").fetchall():
            c.execute("UPDATE ctl_watermark SET watermark=? WHERE feed=?",
                      (stamp(parse_utc(r["watermark"])), r["feed"]))
        c.execute("UPDATE ctl_schema SET version=?", (SCHEMA,))
        c.execute("COMMIT")
        print("warehouse migrated to schema %d" % SCHEMA)

    # ---- run one feed -----------------------------------------------------
    def run(self, feed, path, batch):
        if self.schema_version() != SCHEMA:
            raise LonglineError("warehouse is at schema %d, run migrate first" % self.schema_version())
        self.name, self.feed, self.batch = feed, self.cfg[feed], batch
        self.counts = Counts()
        self._utc_offset = {}
        f = self.feed

        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.counts.read = len(rows)

        mark = self.watermark()
        since = unstamp(mark) - timedelta(minutes=f["overlap_minutes"]) if mark else None
        fresh = [r for r in rows if self.is_fresh(r, since)]
        if f["type"] == "scd2":
            fresh.sort(key=lambda r: (r["effective_date"], r["updated_at"]))

        status, rejects, done = "OK", [], 0
        size = f["chunk_size"]
        for start in range(0, len(fresh), size):
            chunk = fresh[start:start + size]
            before = Counts(**vars(self.counts))
            self.con.execute("BEGIN")
            try:
                self.load_chunk(chunk, rejects)
                done += len(chunk)
                if 100.0 * self.counts.rejected / done > f["max_reject_pct"]:
                    raise ChunkAbort()
                self.advance(chunk)
                self.con.execute("COMMIT")
            except ChunkAbort:
                self.con.execute("ROLLBACK")
                before.rejected = self.counts.rejected
                self.counts, status = before, "ABORTED"
                break
        self.report(path, rejects, status)
        return status

    def is_fresh(self, r, since):
        if since is None:
            return True
        try:
            return parse_utc(r["updated_at"]) > since
        except RowReject:
            return True         # let the row handler reject it properly

    def load_chunk(self, chunk, rejects):
        handler = getattr(self, "load_" + self.feed["handler"])
        for r in chunk:
            self.con.execute("SAVEPOINT r")
            try:
                outcome = handler(r)
                setattr(self.counts, outcome, getattr(self.counts, outcome) + 1)
            except RowReject as e:
                self.con.execute("ROLLBACK TO r")
                self.counts.rejected += 1
                rejects.append((str(e), json.dumps(r)))
            self.con.execute("RELEASE r")

    def watermark(self):
        r = self.con.execute("SELECT watermark FROM ctl_watermark WHERE feed=?", (self.name,)).fetchone()
        return r["watermark"] if r else None

    def advance(self, chunk):
        """Move the watermark with the chunk so a restart does not load it twice (LR-16)."""
        marks = [self.watermark()] if self.watermark() else []
        for r in chunk:
            try:
                marks.append(stamp(parse_utc(r["updated_at"])))
            except RowReject:
                pass
        if marks:
            self.con.execute(
                "INSERT INTO ctl_watermark(feed, watermark, batch) VALUES (?,?,?) "
                "ON CONFLICT(feed) DO UPDATE SET watermark=excluded.watermark, batch=excluded.batch",
                (self.name, max(marks), self.batch))

    def report(self, path, rejects, status):
        n = self.counts
        n.close()
        if status == "OK" and not n.balanced:
            status = "UNBALANCED"
        cur = self.con.execute(
            "INSERT INTO ctl_run(feed, batch, file_name, version, rows_read, inserted, updated, unchanged,"
            " rejected, status, started_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (self.name, self.batch, os.path.basename(path), VERSION, n.read, n.inserted, n.updated, n.unchanged,
             n.rejected, status, datetime.now().isoformat(" ", "seconds")))
        for reason, row in rejects:
            self.con.execute("INSERT INTO ctl_reject(run_id, feed, reason, raw_row) VALUES (?,?,?,?)",
                             (cur.lastrowid, self.name, reason, row))
        print("%-16s %s read=%d inserted=%d updated=%d unchanged=%d rejected=%d  %s  control: %s" % (
            self.name, self.batch, n.read, n.inserted, n.updated, n.unchanged, n.rejected, status,
            "BALANCED" if n.balanced else "OUT"))

    # ---- dimensions -------------------------------------------------------
    def load_dimension(self, r):
        f, c = self.feed, self.con
        t, sk = f["target"], f["sk"]
        key = [clean(r[k]) for k in f["key"]]
        if None in key:
            raise RowReject("MISSING_KEY")
        eff = parse_date(r["effective_date"])
        where = " AND ".join("%s=?" % k for k in f["key"])
        versions = c.execute("SELECT * FROM %s WHERE %s ORDER BY eff_from" % (t, where), key).fetchall()
        latest = versions[-1] if versions else None

        if clean(r["op"]) == "D":
            if latest is None or not latest["is_current"]:
                return "unchanged"
            c.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=1, batch=? WHERE %s=?" % (t, sk),
                      (eff, self.batch, latest[sk]))
            return "updated"

        cols = f["attrs"] + f["carried"]
        vals = [clean(r[a]) for a in cols]
        digest = row_hash(r[a] for a in f["attrs"])

        if latest is not None:
            if latest["is_inferred"]:
                self.overwrite(latest[sk], cols, vals, digest)
                return "updated"
            # most rows in a resend carry no change at all, so get those out of the way first
            if latest["row_hash"] == digest:
                return "unchanged"

        cover = next((v for v in versions if v["eff_from"] <= eff < v["eff_to"]), None)
        if cover is not None and cover["row_hash"] == digest:
            return "unchanged"
        if cover is not None and cover["eff_from"] == eff:
            self.overwrite(cover[sk], cols, vals, digest)
            self.repoint(key, cover[sk], eff, cover["eff_to"])
            return "updated"

        if cover is not None:
            eff_to, current, deleted = cover["eff_to"], cover["is_current"], cover["is_deleted"]
            c.execute("UPDATE %s SET eff_to=?, is_current=0, is_deleted=0 WHERE %s=?" % (t, sk), (eff, cover[sk]))
        else:
            later = [v["eff_from"] for v in versions if v["eff_from"] > eff]
            eff_to, current, deleted = (later[0], 0, 0) if later else (OPEN_END, 1, 0)
        names = f["key"] + cols + ["eff_from", "eff_to", "is_current", "is_deleted", "is_inferred", "row_hash",
                                   "batch"]
        cur = c.execute("INSERT INTO %s(%s) VALUES (%s)" % (t, ",".join(names), ",".join("?" * len(names))),
                        key + vals + [eff, eff_to, current, deleted, 0, digest, self.batch])
        self.repoint(key, cur.lastrowid, eff, eff_to)
        return "inserted" if latest is None else "updated"

    def overwrite(self, sk, cols, vals, digest):
        f = self.feed
        self.con.execute("UPDATE %s SET %s, row_hash=?, is_inferred=0, batch=? WHERE %s=?" % (
            f["target"], ", ".join("%s=?" % c for c in cols), f["sk"]), vals + [digest, self.batch, sk])

    def repoint(self, key, sk, eff_from, eff_to):
        """Ticket lines already loaded in this version's date range take its key, and its price (LR-12)."""
        c = self.con
        if self.name == "vessel":
            c.execute("UPDATE fact_fish_ticket SET vessel_sk=? WHERE vessel_id=? AND business_date>=? AND "
                      "business_date<?", (sk, key[0], eff_from, eff_to))
        elif self.name == "price":
            price = c.execute("SELECT price_per_lb FROM dim_price WHERE price_sk=?", (sk,)).fetchone()[0]
            for r in c.execute("SELECT rowid, weight_lb FROM fact_fish_ticket WHERE plant_code=? AND species_code=?"
                               " AND grade=? AND business_date>=? AND business_date<?",
                               key + [eff_from, eff_to]).fetchall():
                c.execute("UPDATE fact_fish_ticket SET price_sk=?, gross_value=? WHERE rowid=?",
                          (sk, extend(r["weight_lb"], price), r["rowid"]))

    # ---- facts ------------------------------------------------------------
    def as_of(self, table, keys, on):
        """The version in force on a date; intervals are [eff_from, eff_to)."""
        where = " AND ".join("%s=?" % k for k in keys)
        return self.con.execute("SELECT * FROM %s WHERE %s AND eff_from<=? AND ?<eff_to" % (table, where),
                                list(keys.values()) + [on, on]).fetchone()

    def plant_day(self, r, ts):
        """Plant row and business date by the plant's own clock (LR-10)."""
        code = clean(r["plant_code"])
        p = self.con.execute("SELECT * FROM dim_plant WHERE plant_code=? AND is_current=1", (code,)).fetchone()
        if p is None:
            raise RowReject("UNKNOWN_PLANT")
        if code not in self._utc_offset:        # zone lookups are slow, one per plant is plenty
            self._utc_offset[code] = ts.astimezone(ZoneInfo(p["tz_name"])).utcoffset()
        return p, (ts + self._utc_offset[code]).date().isoformat()

    def vessel_key(self, vessel_id, on):
        if vessel_id is None:
            raise RowReject("MISSING_KEY")
        v = self.as_of("dim_vessel", {"vessel_id": vessel_id}, on)
        if v is not None:
            return v["vessel_sk"]
        if self.con.execute("SELECT 1 FROM dim_vessel WHERE vessel_id=?", (vessel_id,)).fetchone():
            return -1
        return self.con.execute(
            "INSERT INTO dim_vessel(vessel_id, vessel_name, eff_from, eff_to, is_current, is_deleted, is_inferred,"
            " batch) VALUES (?,?,?,?,1,0,1,?)",
            (vessel_id, "(not yet received)", INFERRED_FROM, OPEN_END, self.batch)).lastrowid

    def load_fish_ticket(self, r):
        ticket, line = clean(r["ticket_no"]), clean(r["line_no"])
        if ticket is None or line is None:
            raise RowReject("MISSING_KEY")
        delivered, updated = parse_utc(r["delivered_at"]), parse_utc(r["updated_at"])
        sp, grade = clean(r["species_code"]), clean(r["grade"])
        if sp not in self.species:
            raise RowReject("UNKNOWN_SPECIES")
        p, on = self.plant_day(r, delivered)
        lb = pounds(r["weight"], p["weight_uom"])
        pr = self.as_of("dim_price", {"plant_code": p["plant_code"], "species_code": sp, "grade": grade}, on)
        rec = {
            "vessel_id": clean(r["vessel_id"]), "plant_code": p["plant_code"],
            "vessel_sk": self.vessel_key(clean(r["vessel_id"]), on), "plant_sk": p["plant_sk"],
            "price_sk": pr["price_sk"] if pr else -1,
            "delivered_at": raw(delivered), "business_date": on, "species_code": sp, "grade": grade,
            "weight_lb": lb, "gross_value": extend(lb, pr["price_per_lb"] if pr else None),
        }
        old = self.con.execute("SELECT * FROM fact_fish_ticket WHERE ticket_no=? AND line_no=?",
                               (ticket, line)).fetchone()
        if old is None:
            cols = ["ticket_no", "line_no", *rec, "updated_at", "batch"]
            self.con.execute("INSERT INTO fact_fish_ticket(%s) VALUES (%s)" % (
                ",".join(cols), ",".join("?" * len(cols))), [ticket, line, *rec.values(), raw(updated), self.batch])
            return "inserted"
        if raw(updated) < old["updated_at"] or all(old[k] == rec[k] for k in rec):
            return "unchanged"
        self.con.execute("UPDATE fact_fish_ticket SET %s, updated_at=?, batch=? WHERE ticket_no=? AND line_no=?" %
                         ", ".join("%s=?" % k for k in rec),
                         [*rec.values(), raw(updated), self.batch, ticket, line])
        return "updated"

    def load_settlement_adj(self, r):
        posted, updated = parse_date(r["posted_date"]), parse_utc(r["updated_at"])
        try:
            amount = float(Decimal((r["amount"] or "").strip()))
        except InvalidOperation:
            raise RowReject("BAD_AMOUNT")
        vessel = clean(r["vessel_id"])
        self.con.execute(
            "INSERT INTO fact_settlement_adj(vessel_id, vessel_sk, adj_type, amount, memo, posted_date, updated_at,"
            " batch) VALUES (?,?,?,?,?,?,?,?)",
            (vessel, self.vessel_key(vessel, posted), clean(r["adj_type"]), amount, clean(r["memo"]), posted,
             raw(updated), self.batch))
        return "inserted"

    def load_pallet_move(self, r):
        if clean(r["pallet_id"]) is None:
            raise RowReject("MISSING_KEY")
        moved, updated = parse_utc(r["moved_at"]), parse_utc(r["updated_at"])
        p, on = self.plant_day(r, moved)
        self.con.execute(
            "INSERT INTO fact_pallet_move(pallet_id, plant_sk, from_loc, to_loc, weight_lb, moved_at, business_date,"
            " updated_at, batch) VALUES (?,?,?,?,?,?,?,?,?)",
            (clean(r["pallet_id"]), p["plant_sk"], clean(r["from_loc"]), clean(r["to_loc"]),
             pounds(r["weight"], p["weight_uom"]), raw(moved), on, raw(updated), self.batch))
        return "inserted"

    # ---- night, status ----------------------------------------------------
    def night(self, landing, batch):
        worst = 0
        for feed in sorted(self.cfg, key=lambda k: self.cfg[k]["order"]):
            path = os.path.join(landing, "%s_%s.csv" % (feed, batch))
            if not os.path.exists(path):
                print("%-16s %s no file" % (feed, batch))
                continue
            if self.run(feed, path, batch) != "OK":
                worst = 1
        return worst

    def status(self):
        print("schema %d" % self.schema_version())
        for r in self.con.execute("SELECT * FROM ctl_watermark ORDER BY feed"):
            print("%-16s %-20s %s" % (r["feed"], r["watermark"], r["batch"]))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="longline", description="Longline " + VERSION)
    ap.add_argument("--db", required=True)
    ap.add_argument("--config", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("migrate")
    p = sub.add_parser("run")
    p.add_argument("feed")
    p.add_argument("file")
    p.add_argument("batch")
    p = sub.add_parser("night")
    p.add_argument("landing")
    p.add_argument("batch")
    sub.add_parser("status")
    a = ap.parse_args(argv)
    try:
        ll = Loader(a.db, a.config)
        if a.cmd == "migrate":
            ll.migrate()
        elif a.cmd == "run":
            return 0 if ll.run(a.feed, a.file, a.batch) == "OK" else 1
        elif a.cmd == "night":
            return ll.night(a.landing, a.batch)
        else:
            ll.status()
    except LonglineError as e:
        print("longline: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
