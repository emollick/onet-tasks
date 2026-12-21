#!/usr/bin/env python3
"""
edi_notify.py - outbound warehouse advices (944 / 945 / 947) to storage customers

Runs as a service on EDI01. Every poll reads new WMS transactions, groups them
into one interchange per customer and sends it over AS2. Reads 997s back in.

  3.0.0  2023-09-12  mwhite   rewrite from the old DTS job
  3.1.0  2024-02-20  mwhite   947 added
  3.2.0  2024-11-04  mwhite   resend on MDN timeout
  3.3.0  2025-06-17  mwhite   15 min overlap, skip ids already in edi_sent
  3.4.2  2026-05-06  mwhite   CHG-0427 weight corrections now go out

usage:
  edi_notify.py --config edi_notify.ini                   run as a service
  edi_notify.py --config edi_notify.ini --once            one poll, then stop
  edi_notify.py --config edi_notify.ini --once --db wms_extract.sqlite --dry-run out/
      one poll against a copy of the database. Interchanges are written to out/
      and nothing is sent. State changes are rolled back unless --keep is given.
"""
import argparse
import configparser
import datetime as dt
import glob
import itertools
import logging
import os
import sqlite3
import sys
import time

VERSION = "3.4.2"
TS = "%Y-%m-%d %H:%M:%S"
DOC = {"RCV": ("944", "RE"), "SHP": ("945", "SW"), "ADJ": ("947", "AW")}

log = logging.getLogger("edi_notify")


class MDNTimeout(Exception):
    pass


# --------------------------------------------------------------- database

class Db:
    """SQL Server in production, sqlite for a copy of the tables."""

    def __init__(self, cfg, sqlite_path=None, asof=None):
        self.asof = asof
        if sqlite_path:
            self.kind = "sqlite"
            self.cn = sqlite3.connect(sqlite_path)
        else:
            import pyodbc
            self.kind = "mssql"
            self.cn = pyodbc.connect(cfg["db"]["dsn"], autocommit=False)

    def q(self, sql, args=()):
        cur = self.cn.cursor()
        cur.execute(sql, args)
        return cur.fetchall()

    def x(self, sql, args=()):
        cur = self.cn.cursor()
        cur.execute(sql, args)
        return cur.rowcount

    def now(self):
        """Database server time, not ours."""
        if self.asof:
            return self.asof
        if self.kind == "sqlite":
            return dt.datetime.now().strftime(TS)
        return self.q("SELECT CONVERT(varchar(19), SYSDATETIME(), 120)")[0][0]

    def state(self, key):
        return self.q("SELECT value FROM edi_state WHERE name = ?", (key,))[0][0]

    def set_state(self, key, value):
        self.x("UPDATE edi_state SET value = ? WHERE name = ?", (str(value), key))

    def next_no(self, key):
        n = int(self.state(key))
        self.set_state(key, n + 1)
        return n


# --------------------------------------------------------------- X12 4010

COLS = ("txn_id", "owner", "txn_type", "doc_no", "bol_no", "line_no", "item_no",
        "lot_no", "cases", "lbs", "reason", "party", "scac", "created_ts", "modified_ts")


def seg(*els):
    return "*".join("" if e is None else str(e) for e in els) + "~"


def ymd(ts):
    return ts[:10].replace("-", "")


def body_944(doc):
    h = doc[0]
    out = [seg("W17", "F", ymd(h["created_ts"]), h["doc_no"], h["bol_no"])]
    for r in doc:
        out.append(seg("W07", r["cases"], "CA", "", "VN", r["item_no"], "", "", r["lot_no"]))
        out.append(seg("W20", 1, "", "", "%.2f" % r["lbs"], "G", "L"))
    out.append(seg("W14", sum(r["cases"] for r in doc)))
    return out


def body_945(doc):
    h = doc[0]
    out = [seg("W06", "F", h["doc_no"], ymd(h["created_ts"]), h["bol_no"]),
           seg("N1", "ST", h["party"]),
           seg("G62", "11", ymd(h["created_ts"])),
           seg("W27", "M", h["scac"])]
    for n, r in enumerate(doc, 1):
        out.append(seg("LX", n))
        out.append(seg("W12", "CC", r["cases"], r["cases"], 0, "CA", "", "VN",
                       r["item_no"], r["lot_no"], "%.2f" % r["lbs"], "G", "L"))
    out.append(seg("W03", sum(r["cases"] for r in doc),
                   "%.2f" % sum(r["lbs"] for r in doc), "LB"))
    return out


def body_947(doc):
    h = doc[0]
    out = [seg("W15", ymd(h["created_ts"]), h["doc_no"])]
    for r in doc:
        out.append(seg("W19", r["reason"], r["cases"], "CA", "", "VN", r["item_no"],
                       r["lot_no"], "%.2f" % r["lbs"], "G", "L"))
    return out


BODY = {"944": body_944, "945": body_945, "947": body_947}


def group_docs(rows):
    """One transaction set per document and bill of lading."""
    key = lambda r: (r["txn_type"], r["doc_no"], r["bol_no"] or "")
    rows = sorted(rows, key=lambda r: key(r) + (r["line_no"],))
    return [list(g) for _, g in itertools.groupby(rows, key)]


def build_interchange(sender, receiver, isa_no, gs_next, docs, stamp):
    """Returns (text, index). index = [(doc, gs_no, st_no), ...]"""
    d, t = stamp[2:10].replace("-", ""), stamp[11:16].replace(":", "")
    out = [seg("ISA", "00", " " * 10, "00", " " * 10, "ZZ", sender.ljust(15), "ZZ",
               receiver.ljust(15), d, t, "U", "00401", "%09d" % isa_no, "0", "P", ">")]
    index, st, ngroups = [], 0, 0
    for txn_type in ("RCV", "SHP", "ADJ"):
        sub = [x for x in docs if x[0]["txn_type"] == txn_type]
        if not sub:
            continue
        ts_id, fg = DOC[txn_type]
        gs = gs_next()
        ngroups += 1
        out.append(seg("GS", fg, sender, receiver, "20" + d, t, gs, "X", "004010"))
        for doc in sub:
            st += 1
            body = BODY[ts_id](doc)
            out.append(seg("ST", ts_id, "%04d" % st))
            out.extend(body)
            out.append(seg("SE", len(body) + 2, "%04d" % st))
            index.append((doc, gs, "%04d" % st))
        out.append(seg("GE", len(sub), gs))
    out.append(seg("IEA", ngroups, "%09d" % isa_no))
    return "\n".join(out) + "\n", index


# --------------------------------------------------------------- transport

class AS2:
    """Hands the payload to the local AS2 gateway and waits for the MDN."""

    def __init__(self, cfg, dry_dir=None):
        self.url = cfg["as2"]["gateway_url"]
        self.timeout = cfg["as2"].getint("mdn_timeout")
        self.dry_dir = dry_dir

    def post(self, partner, isa_no, payload):
        if self.dry_dir:
            os.makedirs(self.dry_dir, exist_ok=True)
            with open(os.path.join(self.dry_dir, "%s_%09d.edi" % (partner, isa_no)), "w") as f:
                f.write(payload)
            return
        import socket
        import urllib.error
        import urllib.request
        req = urllib.request.Request(
            self.url + "/" + partner, data=payload.encode("ascii", "replace"),
            headers={"Content-Type": "application/edi-x12"})
        try:
            urllib.request.urlopen(req, timeout=self.timeout).read()
        except (socket.timeout, urllib.error.URLError):
            raise MDNTimeout()


# --------------------------------------------------------------- service

SELECT_SQL = """
    SELECT txn_id, owner, txn_type, doc_no, bol_no, line_no, item_no, lot_no,
           cases, lbs, reason, party, scac, created_ts, modified_ts
      FROM inv_txn
     WHERE modified_ts > ?
       AND modified_ts <= ?
     ORDER BY txn_id
"""


class Notifier:

    def __init__(self, cfg, db, as2, dry=False):
        self.cfg, self.db, self.as2, self.dry = cfg, db, as2, dry
        self.sender = cfg["edi"]["sender_id"]
        self.overlap = cfg["edi"].getint("overlap_minutes")
        self.attempts = cfg["as2"].getint("max_attempts")
        self.partners = dict(cfg["partners"])          # owner code -> receiver id

    def poll(self):
        hi = self.db.now()
        wm = self.db.state("last_poll_ts")
        lo = (dt.datetime.strptime(wm, TS) - dt.timedelta(minutes=self.overlap)).strftime(TS)
        t0 = time.time()
        rows = [dict(zip(COLS, r)) for r in self.db.q(SELECT_SQL, (lo, hi))]
        log.info("poll wm=%s hi=%s rows=%d q=%.1fs", wm, hi, len(rows), time.time() - t0)
        for owner in self.partners:
            mine = [r for r in rows if r["owner"] == owner]
            if mine:
                self.transmit(owner, group_docs(mine), hi)
        self.db.set_state("last_poll_ts", hi)
        if not self.dry:
            self.db.cn.commit()

    def transmit(self, owner, docs, stamp):
        for attempt in range(1, self.attempts + 1):
            isa = self.db.next_no("next_isa_" + owner)
            text, index = build_interchange(
                self.sender, self.partners[owner], isa,
                lambda: self.db.next_no("next_gs_" + owner), docs, stamp)
            self.archive(owner, isa, text)
            try:
                self.as2.post(owner, isa, text)
                log.info("sent %s isa=%09d docs=%d lines=%d", owner, isa, len(docs),
                         sum(len(d) for d in docs))
                break
            except MDNTimeout:
                log.warning("MDN timeout %s isa=%09d attempt=%d", owner, isa, attempt)
        else:
            log.error("giving up %s isa=%09d after %d attempts", owner, isa, self.attempts)
        for doc, gs, st in index:
            for n, r in enumerate(doc, 1):
                self.db.x("INSERT INTO edi_sent (txn_id, partner, doc_type, isa_ctrl, gs_ctrl,"
                          " st_ctrl, line_no, sent_ts, ack_status) VALUES (?,?,?,?,?,?,?,?,?)",
                          (r["txn_id"], owner, DOC[r["txn_type"]][0], isa, gs, st, n, stamp, "NONE"))

    def archive(self, owner, isa, text):
        if self.dry:
            return
        path = os.path.join(self.cfg["edi"]["archive_dir"], "%s_%09d.edi" % (owner, isa))
        with open(path, "w") as f:
            f.write(text)

    def read_acks(self):
        for path in sorted(glob.glob(os.path.join(self.cfg["edi"]["inbound_dir"], "*.997"))):
            with open(path) as f:
                segs = [s.strip().split("*") for s in f.read().split("~") if s.strip()]
            owner = os.path.basename(path)[:3]
            gs = None
            for s in segs:
                if s[0] == "AK1":
                    gs = s[2]
                elif s[0] == "AK9":
                    status = "REJ" if s[1] == "R" else "ACK"
                    n = self.db.x("UPDATE edi_sent SET ack_status = ? WHERE partner = ? AND gs_ctrl = ?",
                                  (status, owner, int(gs)))
                    if not n:
                        log.info("997 %s gs=%s not in edi_sent, ignored", owner, gs)
                    elif status == "REJ":
                        log.warning("997 %s gs=%s AK9=%s REJ", owner, gs, s[1])
                    else:
                        log.info("997 %s gs=%s AK9=%s ACK", owner, gs, s[1])
            os.replace(path, path + ".done")
        self.db.cn.commit()

    def run(self):
        every = self.cfg["edi"].getint("poll_minutes") * 60
        while True:
            try:
                self.read_acks()
                self.poll()
            except Exception:
                self.db.cn.rollback()
                log.exception("poll failed, will try again next cycle")
            time.sleep(every - time.time() % every)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--db", help="sqlite copy of the WMS tables")
    ap.add_argument("--dry-run", metavar="DIR")
    ap.add_argument("--asof", help="pretend the database clock reads this (YYYY-MM-DD HH:MM:SS)")
    ap.add_argument("--keep", action="store_true", help="with --dry-run, keep state changes")
    a = ap.parse_args(argv)

    cfg = configparser.ConfigParser()
    cfg.optionxform = str
    cfg.read(a.config)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)-5s %(message)s",
        **({"stream": sys.stdout} if a.dry_run else {"filename": cfg["edi"]["log_file"]}))
    db = Db(cfg, a.db, a.asof)
    n = Notifier(cfg, db, AS2(cfg, a.dry_run), dry=bool(a.dry_run))
    log.info("edi_notify %s start overlap=%d", VERSION, n.overlap)
    if a.once:
        n.poll()
        if a.dry_run and a.keep:
            db.cn.commit()
    else:
        n.run()


if __name__ == "__main__":
    main()
