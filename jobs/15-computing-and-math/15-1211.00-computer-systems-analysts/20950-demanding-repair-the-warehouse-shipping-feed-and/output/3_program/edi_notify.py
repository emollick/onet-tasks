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
  3.5.0  2026-05-25  mduncan  INC-2330 missing, repeated and refused advices. Four fixes:
         FIX 1  What to send is worked out by comparing inv_txn with edi_told (what
                the customer has been told, line by line). No time window any more.
         FIX 2  A changed weight goes as a 947 WC for the difference, never a second 945.
         FIX 3  After an MDN timeout the same interchange goes again on the SAME
                control number, until it is answered.
         FIX 4  The customer's own lot number is sent, nothing with a separator in it
                can go out, and each 997 is read set by set.
         Needs cutover_350.py run once first. Do not go back to 3.3.0 or 3.4.2.

usage:
  edi_notify.py --config edi_notify.ini                   run as a service
  edi_notify.py --config edi_notify.ini --once            one poll, then stop
  edi_notify.py --config edi_notify.ini --once --db wms_extract.sqlite --dry-run out/
      one poll against a copy of the database. Interchanges are written to out/
      and nothing is sent. State changes are rolled back unless --keep is given.
      (cutover_350.py must have been run on the copy)
  edi_notify.py --config edi_notify.ini --once --partner CHK --upto-txn 2207367
      one poll for one customer, nothing past that txn_id. For the restart.
  edi_notify.py --config edi_notify.ini --status
      what is unanswered, refused or on hold. Sends nothing.
  edi_notify.py --config edi_notify.ini --release 88636 --partner CHK
      let a refused or held document go again at the next poll, once its cause is fixed
"""
import argparse
import configparser
import datetime as dt
import glob
import http.client
import itertools
import logging
import os
import re
import sqlite3
import sys
import time

VERSION = "3.5.0"
TS = "%Y-%m-%d %H:%M:%S"
DOC = {"RCV": ("944", "RE"), "SHP": ("945", "SW"), "ADJ": ("947", "AW")}

log = logging.getLogger("edi_notify")


class MDNTimeout(Exception):
    pass


class BadElement(ValueError):
    """A value that would break the X12 envelope or the customer's lot rule."""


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

    def lock(self):
        """Held until commit. Stops two copies of this program picking up the same rows."""
        self.x("UPDATE edi_state SET value = value WHERE name = 'last_poll_ts'")

    def next_no(self, key):
        n = int(self.state(key))
        self.set_state(key, n + 1)
        return n


# --------------------------------------------------------------- X12 4010

COLS = ("txn_id", "owner", "txn_type", "doc_no", "bol_no", "line_no", "item_no",
        "lot_no", "cases", "lbs", "reason", "party", "scac", "created_ts", "modified_ts",
        "cust_lot_ref", "told_n", "told_cases", "told_lbs")


def seg(*els):
    els = ["" if e is None else str(e) for e in els]
    for e in els:
        # ISA16 is the one place the component separator belongs
        if re.search(r"[*~>\r\n]", e) and not (els[0] == "ISA" and e == ">"):
            raise BadElement("%s element %r contains a separator" % (els[0], e))
    return "*".join(els) + "~"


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
        import urllib.request
        req = urllib.request.Request(
            self.url + "/" + partner, data=payload.encode("ascii", "replace"),
            headers={"Content-Type": "application/edi-x12"})
        try:
            urllib.request.urlopen(req, timeout=self.timeout).read()
        except (OSError, http.client.HTTPException):    # timeout, refused, reset, HTTP error
            raise MDNTimeout()


# --------------------------------------------------------------- service

# FIX 1. The old query asked "what changed between the last poll and now?" by modified_ts.
# modified_ts is written when the line is keyed, but nobody else can see the line until the
# whole load commits. Since READ_COMMITTED_SNAPSHOT went on (CHG-0398, 11 Apr 2026) a poll no
# longer waits for an open load, so a line keyed before a poll and committed after it was
# stepped over for good. This query has no window: a line stays on the list until edi_told
# says it has gone. It is one statement, so it sees a load whole or not at all.
# created_ts is only a floor, to leave out years that were settled before the cutover.
SELECT_SQL = """
    SELECT t.txn_id, t.owner, t.txn_type, t.doc_no, t.bol_no, t.line_no, t.item_no, t.lot_no,
           t.cases, t.lbs, t.reason, t.party, t.scac, t.created_ts, t.modified_ts,
           m.cust_lot_ref, h.n, h.cases, h.lbs
      FROM inv_txn t
      LEFT JOIN lot_master m ON m.lot_no = t.lot_no
      LEFT JOIN (SELECT txn_id, COUNT(*) AS n, SUM(cases) AS cases, SUM(lbs) AS lbs,
                        SUM(CASE WHEN status IN ('REJ', 'HELD') THEN 1 ELSE 0 END) AS stuck
                   FROM edi_told
                  WHERE status <> 'VOID'
                  GROUP BY txn_id) h ON h.txn_id = t.txn_id
     WHERE t.created_ts >= ?
       AND (h.txn_id IS NULL
            OR (h.stuck = 0 AND (h.cases <> t.cases OR ROUND(h.lbs, 2) <> ROUND(t.lbs, 2))))
     ORDER BY t.txn_id
"""
# edi_told.status: BASE settled at the cutover   NONE sent, no 997 yet   ACK accepted
#                  REJ  refused by the customer  HELD kept back by us    VOID released, ignore


def cents(v):
    return int(round(float(v) * 100))


class Notifier:

    def __init__(self, cfg, db, as2, dry=False, keep=False, only=None, upto=None):
        self.cfg, self.db, self.as2, self.dry, self.keep = cfg, db, as2, dry, keep
        self.sender = cfg["edi"]["sender_id"]
        self.start_from = cfg["edi"]["start_from"]
        self.ack_minutes = cfg["edi"].getint("ack_minutes")
        self.attempts = cfg["as2"].getint("max_attempts")
        self.partners = dict(cfg["partners"])          # owner code -> receiver id
        if only:
            self.partners = {only: self.partners[only]}
        self.upto = upto
        self.lot_rule = dict(cfg["lot_rule"]) if cfg.has_section("lot_rule") else {}

    def commit(self):
        if not self.dry or self.keep:
            self.db.cn.commit()

    def poll(self):
        # anything still unanswered goes first
        silent = [owner for owner in self.partners if not self.flush(owner)]
        self.db.lock()
        hi = self.db.now()
        t0 = time.time()
        rows = [dict(zip(COLS, r)) for r in self.db.q(SELECT_SQL, (self.start_from,))]
        rows = [r for r in rows if r["owner"] in self.partners
                and (self.upto is None or r["txn_id"] <= self.upto)]
        log.info("poll hi=%s rows=%d q=%.1fs", hi, len(rows), time.time() - t0)
        for owner in self.partners:
            mine = [r for r in rows if r["owner"] == owner]
            if mine and not self.db.q("SELECT COUNT(*) FROM edi_told WHERE partner = ?", (owner,))[0][0]:
                log.error("ATTENTION %s was never cut over (edi_told is empty), nothing sent", owner)
                continue
            docs = self.sendable(owner, mine)
            if docs:
                self.queue(owner, docs, hi)
        self.db.set_state("last_poll_ts", hi)          # a heartbeat now, nothing depends on it
        self.commit()
        for owner in self.partners:
            if owner not in silent:                    # no answer a moment ago, leave it a poll
                self.flush(owner)
        self.late_acks(hi)

    def sendable(self, owner, rows):
        """Rows to documents. One that can't be sent safely is logged every poll and left out;
        it goes by itself once the data is put right."""
        out = []
        for r in rows:
            r["tell_cases"], r["tell_lbs"] = r["cases"], r["lbs"]
            # FIX 4. Our lot AR6053-01* is the customer's lot AR6053-01R.
            r["lot_no"] = r["cust_lot_ref"] or r["lot_no"]
            if r["told_n"]:
                # FIX 2. Already told, and the row has changed since.
                if r["txn_type"] != "SHP" or r["cases"] != r["told_cases"]:
                    log.error("ATTENTION %s %s txn %s changed after it was sent and it is not a"
                              " reweigh. Not sent, needs a person", owner, r["doc_no"], r["txn_id"])
                    continue
                more = (cents(r["lbs"]) - cents(r["told_lbs"])) / 100.0
                r.update(txn_type="ADJ", doc_no="WC-" + r["doc_no"], bol_no=None, reason="WC",
                         cases=0, lbs=-more,            # heavier shipment = less stock
                         created_ts=r["modified_ts"], tell_cases=0, tell_lbs=more)
            out.append(r)
        good = []
        for doc in group_docs(out):
            try:
                BODY[DOC[doc[0]["txn_type"]][0]](doc)
                for r in doc:
                    if not re.fullmatch(self.lot_rule.get(owner, ".+"), r["lot_no"]):
                        raise BadElement("lot %r is not allowed by the customer" % r["lot_no"])
                good.append(doc)
            except Exception as e:                     # one bad document must not stop the rest
                log.error("ATTENTION %s %s not sent: %s", owner, doc[0]["doc_no"], e)
        return good

    def queue(self, owner, docs, stamp):
        """Build the interchange and store it, with its numbers and lines. poll() commits all of
        that as one piece BEFORE anything is sent, so a crash can neither lose it nor use its
        number twice."""
        isa = self.db.next_no("next_isa_" + owner)
        text, index = build_interchange(
            self.sender, self.partners[owner], isa,
            lambda: self.db.next_no("next_gs_" + owner), docs, stamp)
        self.db.x("INSERT INTO edi_outbox (partner, isa_ctrl, payload, docs, line_cnt, status,"
                  " queued_ts) VALUES (?,?,?,?,?,'PENDING',?)",
                  (owner, isa, text, len(docs), sum(len(d) for d in docs), stamp))
        for doc, gs, st in index:
            for r in doc:
                self.db.x("INSERT INTO edi_told (txn_id, partner, doc_type, isa_ctrl, gs_ctrl,"
                          " st_ctrl, cases, lbs, status, told_ts) VALUES (?,?,?,?,?,?,?,?,'NONE',?)",
                          (r["txn_id"], owner, DOC[r["txn_type"]][0], isa, gs, st,
                           r["tell_cases"], r["tell_lbs"], stamp))
        self.archive(owner, isa, text)

    def flush(self, owner):
        """FIX 3. Send what is stored, oldest first. A retry is the same bytes and the same
        ISA13, so if the first copy did arrive the customer drops the second (guide, s.3).
        If nothing answers, it stays PENDING, later ones wait behind it, and the next poll
        tries again."""
        for isa, text, ndocs, nlines in self.db.q(
                "SELECT isa_ctrl, payload, docs, line_cnt FROM edi_outbox"
                " WHERE partner = ? AND status = 'PENDING' ORDER BY isa_ctrl", (owner,)):
            for attempt in range(1, self.attempts + 1):
                try:
                    self.as2.post(owner, isa, text)
                    break
                except MDNTimeout:
                    log.warning("MDN timeout %s isa=%09d attempt=%d", owner, isa, attempt)
            else:
                log.error("ATTENTION %s isa=%09d unanswered, kept for the next poll", owner, isa)
                return False
            self.db.x("UPDATE edi_outbox SET status = 'SENT', sent_ts = ? WHERE partner = ?"
                      " AND isa_ctrl = ?", (self.db.now(), owner, isa))
            self.commit()
            log.info("sent %s isa=%09d docs=%d lines=%d", owner, isa, ndocs, nlines)
        return True

    def archive(self, owner, isa, text):
        if self.dry:
            return
        path = os.path.join(self.cfg["edi"]["archive_dir"], "%s_%09d.edi" % (owner, isa))
        with open(path, "w") as f:
            f.write(text)

    def read_acks(self):
        """FIX 4. Set by set. A part-accepted group (AK9*P) is not an accepted one."""
        for path in sorted(glob.glob(os.path.join(self.cfg["edi"]["inbound_dir"], "*.997"))):
            with open(path) as f:
                segs = [s.strip().split("*") for s in f.read().split("~") if s.strip()]
            owner = os.path.basename(path)[:3]
            gs, st, why = None, None, []
            for s in segs:
                if s[0] == "AK1":
                    gs, st = int(s[2]), None
                elif s[0] == "AK2":
                    st, why = s[2], []
                elif s[0] in ("AK3", "AK4"):
                    why.append("*".join(s))
                elif s[0] == "AK5":
                    self.mark(owner, gs, st, s[1] in ("A", "E"), " ".join(why))
                elif s[0] == "AK9" and st is None:     # refused whole, no set detail
                    self.mark(owner, gs, None, s[1] in ("A", "E"), "*".join(s))
            self.db.cn.commit()
            os.replace(path, path + ".done")

    def mark(self, owner, gs, st, ok, why):
        where, args = "partner = ? AND gs_ctrl = ?", [owner, gs]
        if st:
            where, args = where + " AND st_ctrl = ?", args + [st]
        n = self.db.x("UPDATE edi_told SET status = ? WHERE status = 'NONE' AND " + where,
                      ["ACK" if ok else "REJ"] + args)
        if not n:
            log.info("997 %s gs=%s st=%s nothing waiting for it", owner, gs, st)
        elif ok:
            log.info("997 %s gs=%s st=%s ACK", owner, gs, st)
        else:
            docs = self.db.q("SELECT DISTINCT doc_no FROM inv_txn WHERE txn_id IN"
                             " (SELECT txn_id FROM edi_told WHERE " + where + ")", args)
            log.error("ATTENTION 997 %s gs=%s st=%s REFUSED, not on the customer's books: %s  %s",
                      owner, gs, st, ", ".join(d[0] for d in docs), why)

    def late_acks(self, hi):
        before = (dt.datetime.strptime(hi, TS) - dt.timedelta(minutes=self.ack_minutes)).strftime(TS)
        for owner, isa in self.db.q(
                "SELECT DISTINCT t.partner, t.isa_ctrl FROM edi_told t JOIN edi_outbox o"
                " ON o.partner = t.partner AND o.isa_ctrl = t.isa_ctrl"
                " WHERE t.status = 'NONE' AND o.status = 'SENT' AND o.sent_ts < ?", (before,)):
            log.error("ATTENTION %s isa=%09d no 997 after %d minutes", owner, isa, self.ack_minutes)

    def status(self):
        """Everything a person should look at. Nothing listed means nothing is stuck."""
        for owner in self.partners:
            for isa, since in self.db.q("SELECT isa_ctrl, queued_ts FROM edi_outbox WHERE partner = ?"
                                        " AND status = 'PENDING' ORDER BY isa_ctrl", (owner,)):
                print("%s  PENDING  isa=%09d since %s" % (owner, isa, since))
            for st, doc, isa, n in self.db.q(
                    "SELECT e.status, t.doc_no, e.isa_ctrl, COUNT(*) FROM edi_told e JOIN inv_txn t"
                    " ON t.txn_id = e.txn_id WHERE e.partner = ? AND e.status IN ('NONE','REJ','HELD')"
                    " GROUP BY e.status, t.doc_no, e.isa_ctrl ORDER BY e.status, t.doc_no", (owner,)):
                print("%s  %-7s  %s  isa=%09d  lines=%d" % (
                    owner, "NO 997" if st == "NONE" else st, doc, isa or 0, n))

    def release(self, owner, doc_no):
        n = self.db.x("UPDATE edi_told SET status = 'VOID' WHERE partner = ? AND status IN"
                      " ('REJ','HELD') AND txn_id IN (SELECT txn_id FROM inv_txn WHERE owner = ?"
                      " AND doc_no = ?)", (owner, owner, doc_no))
        self.commit()
        log.warning("released %s %s, %d lines, goes at the next poll", owner, doc_no, n)
        print("%d lines released" % n)

    def run(self):
        every = self.cfg["edi"].getint("poll_minutes") * 60
        while True:
            for step in (self.read_acks, self.poll):
                try:
                    step()
                except Exception:
                    self.db.cn.rollback()
                    log.exception("%s failed, will try again next cycle", step.__name__)
            time.sleep(every - time.time() % every)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--db", help="sqlite copy of the WMS tables")
    ap.add_argument("--dry-run", metavar="DIR")
    ap.add_argument("--asof", help="pretend the database clock reads this (YYYY-MM-DD HH:MM:SS)")
    ap.add_argument("--keep", action="store_true", help="with --dry-run, keep state changes")
    ap.add_argument("--partner", help="this customer only")
    ap.add_argument("--upto-txn", type=int, help="leave anything past this txn_id for the next poll")
    ap.add_argument("--status", action="store_true", help="list what is unanswered, refused or held")
    ap.add_argument("--release", metavar="DOC", help="with --partner, send a refused document again")
    a = ap.parse_args(argv)

    cfg = configparser.ConfigParser()
    cfg.optionxform = str
    cfg.read(a.config)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)-5s %(message)s",
        **({"stream": sys.stdout} if a.dry_run else {"filename": cfg["edi"]["log_file"]}))
    db = Db(cfg, a.db, a.asof)
    n = Notifier(cfg, db, AS2(cfg, a.dry_run), dry=bool(a.dry_run), keep=a.keep,
                 only=a.partner, upto=a.upto_txn)
    if a.status:
        n.status()
        return
    if a.release:
        if not a.partner:
            ap.error("--release needs --partner")
        n.release(a.partner, a.release)
        return
    log.info("edi_notify %s start", VERSION)
    if a.once:
        if not a.dry_run:
            n.read_acks()
        n.poll()
    elif a.partner or a.upto_txn:
        ap.error("--partner and --upto-txn go with --once")
    else:
        n.run()


if __name__ == "__main__":
    main()
