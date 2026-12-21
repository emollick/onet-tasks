#!/usr/bin/env python3
"""
Nightly extraction for the pool warehouse: Claimwright claims and contribution billing.

    python nightly_extract.py --date 2026-04-08
    python nightly_extract.py --first-load          (the very first night only)
    python nightly_extract.py --test-link           (signs on, reads nine rows, signs off)

It reads both sources, works out what changed since the landing was last loaded,
writes one change file per table and a manifest, and brings the landing up to date.
See README.txt for setup. Python 3.11 standard library; pyodbc only for the live system.
"""
import argparse
import configparser
import csv
import datetime as dt
import json
import os
import re
import sqlite3
import sys
import time
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# ---------------------------------------------------------------------------
# What is landed. Columns are in source order. The first one is the key.
# ---------------------------------------------------------------------------
CLAIM_TABLES = {
    "claim": ["claim_id", "claim_no", "member_no", "coverage_cd", "loss_dt", "report_dt",
              "status_cd", "close_dt", "adjuster_id", "loss_desc", "entry_ts", "last_upd_ts"],
    "claimant": ["claimant_id", "claim_id", "first_nm", "last_nm", "ssn", "birth_dt",
                 "injury_fl", "entry_ts", "last_upd_ts"],
    "reserve_txn": ["reserve_id", "claim_id", "bucket_cd", "txn_type", "change_amt",
                    "entry_user", "entry_ts", "last_upd_ts"],
    "payment": ["payment_id", "claim_id", "payee_id", "bucket_cd", "amount", "status_cd",
                "check_no", "issue_dt", "cleared_dt", "entry_user", "entry_ts", "last_upd_ts"],
    "claim_note": ["note_id", "claim_id", "note_type", "note_text", "entry_user",
                   "entry_ts", "last_upd_ts"],
    "payee": ["payee_id", "payee_name", "payee_type", "tax_id", "city", "state_cd",
              "zip", "active_fl"],
    "adjuster": ["adjuster_id", "adjuster_name", "unit", "active_fl"],
}
BILLING_TABLES = {
    "invoice": ["invoice_number", "member_number", "line_of_coverage", "term_year",
                "invoice_date", "due_date", "amount_billed", "balance", "status",
                "last_activity_date", "member_name"],
    "receipt": ["receipt_number", "invoice_number", "posting_date", "amount", "method",
                "reference"],
    "adjustment": ["adjustment_number", "invoice_number", "posting_date", "amount", "reason"],
}
SOURCES = {"clm": CLAIM_TABLES, "bil": BILLING_TABLES}
SOURCE_NAMES = {"clm": "Claimwright", "bil": "Billing"}
TABLES = {src + "_" + t: cols for src, group in SOURCES.items() for t, cols in group.items()}
TOTALLED = {"clm_reserve_txn": "change_amt", "clm_payment": "amount", "bil_invoice": "balance",
            "bil_receipt": "amount", "bil_adjustment": "amount"}
AMOUNTS = {"change_amt", "amount", "amount_billed", "balance"}
FREE_TEXT = {"loss_desc", "note_text", "payee_name", "first_nm", "last_nm"}

# ---------------------------------------------------------------------------
# How each Claimwright table is pulled, in the order it is pulled.
#   FULL   every row, every column
#   KEYS   the key and claim_id of every row: shows additions, removals and merged claims
#   SINCE  every column, rows entered or saved since the look-back date
# The file notes go last because they take the longest after payments and are needed least.
# ---------------------------------------------------------------------------
WEEKNIGHT = [("payment", "FULL"), ("claim", "FULL"),
             ("reserve_txn", "KEYS"), ("reserve_txn", "SINCE"),
             ("claimant", "KEYS"), ("claimant", "SINCE"),
             ("payee", "FULL"), ("adjuster", "FULL"), ("claim_note", "SINCE")]
EVERYTHING = [(t, "FULL") for t in
              ("payment", "claim", "reserve_txn", "claimant", "payee", "adjuster", "claim_note")]

LOOKBACK_DAYS = 7       # the range timed on the link
OVERLAP_DAYS = 3        # never start later than this many days before the last good read
BATCH = 5000
SIGN_ON_TRIES = 6       # 15 seconds apart


class SourceProblem(Exception):
    """The source could not be read properly. Its landing tables stay as they were."""


class OutOfTime(SourceProblem):
    pass


# ---------------------------------------------------------------------------
# Social Security numbers (board resolution 2024-17)
# ---------------------------------------------------------------------------
MASK = "[SSN]"
_LABEL = r"(?:\bs\.?s\.?n\b\.?|\bss\s?#|\bsocial(?!\s+(?:work|serv|media))(?:\s+sec(?:urity|\.)?)?\b)"
_DASH = r"\s?[-‐-―./ ]\s?"
# 123-45-6789 and the same with spaces, dots or slashes; also xxx-xx-6789
SSN_GROUPED = re.compile(r"(?<!\d)(?:\d{3}|[xX*#]{3})" + _DASH + r"(?:\d{2}|[xX*#]{2})" + _DASH
                         + r"\d{4}(?!\d)|(?<!\d)\d{3}[-. ]\d{6}(?!\d)")
# nine digits in a row
NINE_DIGITS = re.compile(r"(?<!\d)\d{9}(?!\d)")
# ... which are kept only straight after one of these words
KEEP_AFTER = re.compile(r"\b(?:policy|parcel|their file|EIN|FEIN)(?:\s+(?:no\.?|number|#))?[\s:#]*$",
                        re.I)
LABEL_NEAR = re.compile(_LABEL + r"[^.;]{0,25}$", re.I)
# the last four: "SSN ending 1234", "last four of social 1234", "last four 1234 of SSN"
LAST4_AFTER = re.compile("(" + _LABEL + r"[^\d.;,]{0,30})\d{4}(?![\d])", re.I)
LAST4_BEFORE = re.compile(r"(\blast\s+(?:four|4)\b[^\d.;]{0,20})\d{4}(?!\d)(?=[^\d.;]{0,25}"
                          + _LABEL + ")", re.I)


def mask_ssn(text):
    """Put [SSN] where a Social Security number, or its last four, stands in free text."""
    if not text or not any(c.isdigit() for c in text):
        return text
    text = SSN_GROUPED.sub(MASK, text)

    def nine(m):
        before = text[:m.start()]
        if KEEP_AFTER.search(before) and not LABEL_NEAR.search(before):
            return m.group()
        return MASK
    text = NINE_DIGITS.sub(nine, text)
    text = LAST4_AFTER.sub(lambda m: m.group(1) + MASK, text)
    return LAST4_BEFORE.sub(lambda m: m.group(1) + MASK, text)


# First two digits the IRS does not use for employer numbers. A business payee whose number
# starts this way has something else in the field, quite possibly an owner's SSN.
NOT_EIN = {"00", "07", "08", "09", "17", "18", "19", "28", "29", "49", "69", "70", "78", "79",
           "89", "96", "97"}


def safe_tax_id(value):
    digits = re.sub(r"\D", "", value or "")
    return value if len(digits) == 9 and digits[:2] not in NOT_EIN else None


# ---------------------------------------------------------------------------
# Values as the landing wants them: text, empty stored as NULL
# ---------------------------------------------------------------------------
def money(value):
    return str(Decimal(str(value)).quantize(Decimal("0.01"), ROUND_HALF_UP))


def clean(column, value):
    if value is None or value == "":
        return None
    if column.endswith("_id") and column != "tax_id":
        return int(value)
    if column in AMOUNTS:
        return money(value)
    if isinstance(value, (dt.datetime, dt.date)):
        return value.strftime("%Y-%m-%d" if column.endswith("_dt") else "%Y-%m-%d %H:%M:%S")
    if column in FREE_TEXT:
        return mask_ssn(str(value))
    if column == "tax_id":
        return safe_tax_id(str(value))
    return str(value)


# ---------------------------------------------------------------------------
# Log: one text file per night, also shown on screen. Never holds row contents.
# ---------------------------------------------------------------------------
class Log:
    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.file = open(path, "a", encoding="utf-8")
        self.warnings = 0

    def __call__(self, text):
        line = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S  ") + text
        print(line, flush=True)
        self.file.write(line + "\n")
        self.file.flush()

    def warn(self, text):
        self.warnings += 1
        self("ATTENTION  " + text)


# ---------------------------------------------------------------------------
# The two ways to reach Claimwright. Both give: as_of, elapsed(), time_left(), fetch().
# ---------------------------------------------------------------------------
class Timing:
    def __init__(self, cfg):
        self.seconds = {k.lower(): int(v) for k, v in cfg["link seconds"].items()}
        w = cfg["window"]
        self.weeknight = (w["weeknight_opens"], w["weeknight_closes"])
        self.sunday = (w["sunday_opens"], w["sunday_closes"])
        self.margin = int(w["stop_before_close_seconds"])

    def expected(self, table, how):
        return self.seconds[table + " " + how.lower()]

    def plan(self, pulls):
        return (self.seconds["sign-on"] + self.seconds["look-ups"]
                + sum(self.expected(t, how) for t, how in pulls))

    def window(self, day, force_sunday=False):
        opens, closes = self.sunday if force_sunday or day.weekday() == 6 else self.weeknight
        at = [dt.datetime.combine(day, dt.time.fromisoformat(x)) for x in (opens, closes)]
        return at[0], at[1]


class CopySource:
    """A nightly copy. The clock is run forward by the timed seconds of every pull, so the
    night is held to the same window as the live system."""
    live = False

    def __init__(self, cfg, timing, day, first, log):
        path = Path(cfg["claimwright"]["copies_folder"]) / cfg["claimwright"]["copy_name"].replace(
            "{date}", day.isoformat())
        if not path.is_file():
            raise SourceProblem("no copy at " + str(path))
        opens, closes = timing.window(day, force_sunday=first)
        self.as_of = opens
        self.limit = (closes - opens).total_seconds() - timing.margin
        self.used = timing.seconds["sign-on"]
        self.db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
        self.cursor = None

    def elapsed(self):
        return self.used

    def time_left(self):
        return self.limit - self.used

    def fetch(self, sql, params=()):
        params = [p.strftime("%Y-%m-%d %H:%M:%S") if isinstance(p, dt.datetime) else p
                  for p in params]
        self.cursor = self.db.execute(sql, params)
        while rows := self.cursor.fetchmany(BATCH):
            yield rows

    def pulled(self, seconds):
        self.used += seconds

    def close(self):
        self.db.close()


class LiveSource:
    """Claimwright itself, through the one read-only login. Everything is read inside a single
    SNAPSHOT transaction: no locks, no half-finished check run, all tables at one moment."""
    live = True

    def __init__(self, cfg, timing, day, first, log):
        import pyodbc
        self.pyodbc = pyodbc
        pyodbc.pooling = False      # or the driver would hold the session open after we close it
        text = cfg["claimwright"]["connection_string"].replace(
            "{PASSWORD}", os.environ.get("CLAIMWRIGHT_PASSWORD", ""))
        started = time.monotonic()
        for attempt in range(1, SIGN_ON_TRIES + 1):
            try:
                self.db = pyodbc.connect(text, timeout=20, autocommit=True)
                break
            except pyodbc.Error as err:
                if attempt == SIGN_ON_TRIES:
                    raise SourceProblem("could not sign on after %d tries (%s)"
                                        % (attempt, err_code(err)))
                log("sign-on refused (" + err_code(err) + "), trying again in 15 seconds")
                time.sleep(15)
        try:
            now = self.server_clock()
            opens, closes = timing.window(day)
            if 0 < (opens - now).total_seconds() <= 120:    # our clock runs a little fast
                time.sleep((opens - now).total_seconds() + 1)
                now = self.server_clock()
            self.started = time.monotonic()
            if now.date() != day:
                raise SourceProblem("the live system can only be read for today, "
                                    + now.date().isoformat())
            if not opens <= now < closes:
                raise SourceProblem("the window is closed; the Claimwright clock says "
                                    + now.strftime("%H:%M:%S"))
            self.as_of = now.replace(microsecond=0)
            self.limit = (closes - now).total_seconds() - timing.margin
            self.db.execute("SET TRANSACTION ISOLATION LEVEL SNAPSHOT")
            self.db.autocommit = False
        except BaseException:
            self.db.close()
            raise
        log("signed on in %.0f seconds" % (self.started - started))

    def server_clock(self):
        return self.db.execute("SELECT SYSDATETIME()").fetchone()[0].replace(tzinfo=None)

    def elapsed(self):
        return time.monotonic() - self.started

    def time_left(self):
        return self.limit - self.elapsed()

    def fetch(self, sql, params=()):
        left = int(self.time_left())
        if left < 1:
            raise OutOfTime("stopped before the window closed")
        self.db.timeout = left
        cursor = self.db.cursor()
        try:
            cursor.execute(sql, list(params))
            while rows := cursor.fetchmany(BATCH):
                yield rows
                if self.time_left() <= 0:
                    cursor.cancel()
                    raise OutOfTime("stopped before the window closed")
        except self.pyodbc.Error as err:
            if err.args and err.args[0] == "HYT00":
                raise OutOfTime("stopped before the window closed")
            raise SourceProblem("read failed (" + err_code(err) + ")")

    def pulled(self, seconds):
        pass

    def close(self):
        try:
            self.db.rollback()
        finally:
            self.db.close()


def err_code(err):
    return str(err.args[0]) if getattr(err, "args", None) else type(err).__name__


# ---------------------------------------------------------------------------
# The landing: a SQLite file holding every table as it stands, plus a little bookkeeping
# ---------------------------------------------------------------------------
def q(name):
    return '"' + name + '"'


def open_landing(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, isolation_level=None)
    for table, cols in TABLES.items():
        defs = []
        for i, c in enumerate(cols):
            kind = "INTEGER" if c.endswith("_id") and c != "tax_id" else "TEXT"
            defs.append(q(c) + " " + kind + (" PRIMARY KEY" if i == 0 else ""))
        db.execute("CREATE TABLE IF NOT EXISTS %s (%s)" % (table, ", ".join(defs)))
    db.execute("CREATE INDEX IF NOT EXISTS ix_note_claim ON clm_claim_note (claim_id)")
    # one line per table per night that landed; as_of is the moment the source was read
    db.execute("""CREATE TABLE IF NOT EXISTS loads (run_dt TEXT, source TEXT, table_name TEXT,
                  as_of TEXT, how TEXT, ins INT, upd INT, del INT, rows_after INT, amt_after TEXT,
                  PRIMARY KEY (run_dt, table_name))""")
    # what the latest night replaced, so that running it again starts from the same place
    db.execute("""CREATE TABLE IF NOT EXISTS undo (source TEXT, table_name TEXT, key, old TEXT)""")
    # billing runs read, and runs known to be missing
    db.execute("""CREATE TABLE IF NOT EXISTS billing_runs (run_no INTEGER PRIMARY KEY,
                  seen_dt TEXT, status TEXT, recovered_dt TEXT)""")
    return db


def one(db, sql, params=()):
    row = db.execute(sql, params).fetchone()
    return row[0] if row else None


def undo_night(db, source, run_dt):
    """Put the source's tables back to where they stood before run_dt."""
    for table, key, old in db.execute(
            "SELECT table_name, key, old FROM undo WHERE source = ?", (source,)).fetchall():
        cols = TABLES[table]
        if old is None:
            db.execute("DELETE FROM %s WHERE %s = ?" % (table, q(cols[0])), (key,))
        else:
            db.execute("INSERT OR REPLACE INTO %s VALUES (%s)"
                       % (table, ",".join("?" * len(cols))), json.loads(old))
    db.execute("DELETE FROM undo WHERE source = ?", (source,))
    db.execute("DELETE FROM loads WHERE source = ? AND run_dt = ?", (source, run_dt))
    if source == "bil":
        db.execute("DELETE FROM billing_runs WHERE seen_dt = ?", (run_dt,))
        db.execute("UPDATE billing_runs SET status = 'missing', recovered_dt = NULL "
                   "WHERE recovered_dt = ?", (run_dt,))


def new_stage(db, table):
    """Tonight's rows as read, and tonight's keys, held in temporary tables."""
    cols = TABLES[table]
    kind = "INTEGER" if table.startswith("clm_") else "TEXT"
    for name in ("stage_", "keys_", "change_"):
        db.execute("DROP TABLE IF EXISTS temp." + q(name + table))
    body = ", ".join(q(c) + (" %s PRIMARY KEY" % kind if i == 0 else "")
                     for i, c in enumerate(cols))
    db.execute("CREATE TEMP TABLE stage_%s (%s)" % (table, body))
    db.execute("CREATE TEMP TABLE keys_%s (k %s PRIMARY KEY, claim_id INTEGER)" % (table, kind))
    db.execute("CREATE TEMP TABLE change_%s (chg_cd TEXT, %s)" % (table, body))


def stage_rows(db, table, rows, replace=False):
    db.executemany("INSERT %s INTO stage_%s VALUES (%s)"
                   % ("OR REPLACE" if replace else "", table,
                      ",".join("?" * len(TABLES[table]))), rows)


def work_out_changes(db, table, gone_sql, gone_params=()):
    """Compare the stage with the landing. gone_sql picks the landed keys that were removed."""
    cols = TABLES[table]
    key = q(cols[0])
    db.execute("INSERT INTO change_{t} SELECT 'I', s.* FROM stage_{t} s LEFT JOIN main.{t} l "
               "ON l.{k} = s.{k} WHERE l.{k} IS NULL".format(t=table, k=key))
    differs = " OR ".join("s.{c} IS NOT l.{c}".format(c=q(c)) for c in cols[1:])
    db.execute("INSERT INTO change_{t} SELECT 'U', s.* FROM stage_{t} s JOIN main.{t} l "
               "ON l.{k} = s.{k} WHERE {d}".format(t=table, k=key, d=differs))
    if gone_sql:
        db.execute("INSERT INTO change_{t} SELECT 'D', l.* FROM main.{t} l WHERE l.{k} IN ({g})"
                   .format(t=table, k=key, g=gone_sql), gone_params)


def apply_changes(db, source, table, run_dt, as_of, how):
    cols = TABLES[table]
    key = q(cols[0])
    old = db.execute("SELECT c.{k}, c.chg_cd, l.* FROM change_{t} c LEFT JOIN main.{t} l "
                     "ON l.{k} = c.{k}".format(t=table, k=key))
    writer = db.cursor()
    while batch := old.fetchmany(BATCH):
        writer.executemany("INSERT INTO undo VALUES (?,?,?,?)",
                           [(source, table, r[0], None if r[1] == "I" else json.dumps(r[2:]))
                            for r in batch])
    db.execute("DELETE FROM main.{t} WHERE {k} IN (SELECT {k} FROM change_{t} WHERE chg_cd = 'D')"
               .format(t=table, k=key))
    db.execute("INSERT OR REPLACE INTO main.{t} SELECT {c} FROM change_{t} WHERE chg_cd <> 'D'"
               .format(t=table, c=", ".join(q(c) for c in cols)))
    n = dict(db.execute("SELECT chg_cd, COUNT(*) FROM change_%s GROUP BY chg_cd" % table))
    rows_after, amt_after = standing(db, table)
    db.execute("INSERT INTO loads VALUES (?,?,?,?,?,?,?,?,?,?)",
               (run_dt, source, table, as_of, how, n.get("I", 0), n.get("U", 0), n.get("D", 0),
                rows_after, amt_after))


def standing(db, table):
    """Rows in the landing now, and the total of the column Regina wants totalled."""
    rows = one(db, "SELECT COUNT(*) FROM main." + table)
    if table not in TOTALLED:
        return rows, ""
    cents = one(db, "SELECT SUM(CAST(ROUND(CAST(%s AS REAL) * 100) AS INTEGER)) FROM main.%s"
                % (q(TOTALLED[table]), table)) or 0
    return rows, str(Decimal(cents).scaleb(-2).quantize(Decimal("0.01")))


# ---------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------
def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    with open(part, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    os.replace(part, path)


def change_file(folder, table, day):
    return folder / ("%s_%s.csv" % (table, day.strftime("%Y%m%d")))


def write_changes(db, folder, table, day):
    run_dt = day.isoformat()
    cols = TABLES[table]
    rows = db.execute("SELECT {c}, chg_cd, '{d}' FROM change_{t} ORDER BY {k}".format(
        c=", ".join(q(c) for c in cols), d=run_dt, t=table, k=q(cols[0])))
    write_csv(change_file(folder, table, day), cols + ["chg_cd", "run_dt"], rows)


# ---------------------------------------------------------------------------
# Claimwright
# ---------------------------------------------------------------------------
def confirmed_eins(settings_folder):
    """Sole proprietors whose W-9 has been checked and shows an EIN: payee_id, ein."""
    path = settings_folder / "confirmed_eins.csv"
    if not path.is_file():
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [(int(r["payee_id"]), re.sub(r"\D", "", r["ein"])) for r in csv.DictReader(f)]


def select_list(table, eins):
    """Columns to ask for. Social Security numbers held in their own field are not even read."""
    out, params = [], []
    for c in CLAIM_TABLES[table]:
        if c == "ssn":
            out.append("NULL AS ssn")
        elif c == "tax_id":
            extra = " OR (payee_id = ? AND tax_id = ?)" * len(eins)
            params = [x for pair in eins for x in pair]
            out.append("CASE WHEN payee_type IN ('C','P','G')%s THEN tax_id END AS tax_id" % extra)
        else:
            out.append(c)
    return ", ".join(out), params


def pull(db, src, timing, log, table, how, cutoff, eins):
    need = timing.expected(table, how)
    if need > src.time_left():
        raise OutOfTime("%s %s needs up to %d seconds and only %d are left"
                        % (table, how, need, max(0, src.time_left())))
    began, rows = src.elapsed(), 0
    name = "clm_" + table
    cols = CLAIM_TABLES[table]
    if how == "KEYS":
        for batch in src.fetch("SELECT %s, claim_id FROM %s" % (cols[0], table)):
            db.executemany("INSERT INTO keys_%s VALUES (?,?)" % name, [tuple(r) for r in batch])
            rows += len(batch)
    else:
        listed, params = select_list(table, eins)
        sql = "SELECT %s FROM %s" % (listed, table)
        if how == "SINCE":
            sql += " WHERE entry_ts >= ? OR last_upd_ts >= ?"
            params = params + [cutoff, cutoff]
        for batch in src.fetch(sql, params):
            stage_rows(db, name, [[clean(c, v) for c, v in zip(cols, r)] for r in batch])
            rows += len(batch)
    src.pulled(need)
    log("  %-12s %-5s %9d rows  %5d s" % (table, how, rows, src.elapsed() - began))


def look_up(db, src, table, ids, eins):
    """Fetch single rows by key, which is quick however big the table."""
    listed, params = select_list(table, eins)
    key = CLAIM_TABLES[table][0]
    cols = CLAIM_TABLES[table]
    found = 0
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        sql = "SELECT %s FROM %s WHERE %s IN (%s)" % (listed, table, key, ",".join("?" * len(part)))
        for batch in src.fetch(sql, params + part):
            stage_rows(db, "clm_" + table, [[clean(c, v) for c, v in zip(cols, r)] for r in batch],
                       replace=True)
            found += len(batch)
    return found


def check_not_short(db, table, seen_in, log):
    """A pull that comes back much smaller than the landing is a bad read, not a mass deletion."""
    landed = one(db, "SELECT COUNT(*) FROM main." + table)
    key = q(TABLES[table][0])
    missing = one(db, "SELECT COUNT(*) FROM main.%s WHERE %s NOT IN (SELECT %s FROM %s)"
                  % (table, key, "k" if seen_in.startswith("keys_") else key, seen_in))
    if missing > max(50, landed // 100):
        raise SourceProblem("%s: %d of %d landed rows were not in the pull. That is too many to "
                            "be deletions, so it is treated as a bad read" % (table, missing, landed))


def run_claims(db, cfg, timing, day, folder, settings_folder, first_load, log):
    run_dt = day.isoformat()
    last = {t: one(db, "SELECT MAX(as_of) FROM loads WHERE table_name = ?", ("clm_" + t,))
            for t in CLAIM_TABLES}
    first = last["claim"] is None
    if first and not first_load:
        raise SourceProblem("Claimwright has never been loaded here. Start with --first-load")
    sunday = day.weekday() == 6
    pulls = EVERYTHING if first or sunday else WEEKNIGHT
    how = dict((t, h) for t, h in pulls)
    planned = timing.plan(pulls)
    opens, closes = timing.window(day)
    length = (closes - opens).total_seconds()
    is_live = cfg["claimwright"]["source"].strip().lower() == "live"
    log("Claimwright: %s. Up to %d seconds needed of %d in the window"
        % ("first load, everything" if first else
           "Sunday, everything read again" if sunday else "weeknight", planned, length))
    if planned > length:
        if is_live:
            raise SourceProblem("this load does not fit tonight's window. Run it on a Sunday")
        log.warn("on the live system this load would have to be run on a Sunday")

    src = (LiveSource if is_live else CopySource)(cfg, timing, day, first, log)
    try:
        cutoff = min(src.as_of - dt.timedelta(days=LOOKBACK_DAYS),
                     min((dt.datetime.fromisoformat(v) for v in last.values() if v),
                         default=src.as_of) - dt.timedelta(days=OVERLAP_DAYS))
        eins = confirmed_eins(settings_folder)
        for t in CLAIM_TABLES:
            new_stage(db, "clm_" + t)
        skipped = set()
        keep_going = cfg["claimwright"].getboolean("land_without_notes") and not first
        for table, kind in pulls:
            try:
                pull(db, src, timing, log, table, kind, cutoff, eins)
            except OutOfTime as err:
                # notes are last, so the other six are complete by now
                if table == "claim_note" and keep_going:
                    log.warn("file notes not read: %s. The other six tables land" % err)
                    skipped.add(table)
                    continue
                raise
            if kind == "SINCE" and table != "claim_note":
                # Single rows still to fetch: keys never landed, and rows now under another claim.
                # A merge changes claim_id on the child rows without touching their dates.
                ids = [r[0] for r in db.execute(
                    "SELECT y.k FROM keys_clm_{t} y LEFT JOIN main.clm_{t} l ON l.{k} = y.k "
                    "WHERE (l.{k} IS NULL OR l.claim_id IS NOT y.claim_id) "
                    "AND y.k NOT IN (SELECT {k} FROM stage_clm_{t})".format(
                        t=table, k=CLAIM_TABLES[table][0]))]
                if ids:
                    log("  %-12s %d rows looked up by key"
                        % (table, look_up(db, src, table, ids, eins)))
        if not (first or sunday):
            if "claim_note" not in skipped:
                # Notes under a claim that no longer exists were merged away or removed with it.
                asked = [r[0] for r in db.execute(
                    "SELECT note_id FROM main.clm_claim_note WHERE claim_id NOT IN "
                    "(SELECT claim_id FROM stage_clm_claim) "
                    "AND note_id NOT IN (SELECT note_id FROM stage_clm_claim_note)")]
                if asked:
                    n = look_up(db, src, "claim_note", asked, eins)
                    log("  %-12s %d of %d notes found under another claim, the rest are gone"
                        % ("claim_note", n, len(asked)))
            src.pulled(timing.seconds["look-ups"])
        log("  finished reading %d seconds into the window" % src.elapsed())
        as_of = src.as_of.strftime("%Y-%m-%d %H:%M:%S")
    finally:
        src.close()

    # Claimwright is closed. The rest is local.
    for table, cols in CLAIM_TABLES.items():
        if table in skipped:
            continue
        name, key = "clm_" + table, cols[0]
        if how[table] == "FULL":
            check_not_short(db, name, "stage_" + name, log)
            gone = "SELECT {k} FROM main.{t} EXCEPT SELECT {k} FROM stage_{t}".format(k=key, t=name)
            params = ()
        elif table == "claim_note":
            # A landed note dated inside the look-back must be in the pull unless it was removed.
            # A removed note older than that shows up only on Sunday, when every note is read.
            since = cutoff.strftime("%Y-%m-%d %H:%M:%S")
            gone = ("SELECT note_id FROM main.clm_claim_note WHERE (entry_ts >= ? OR last_upd_ts "
                    ">= ? OR claim_id NOT IN (SELECT claim_id FROM stage_clm_claim)) "
                    "AND note_id NOT IN (SELECT note_id FROM stage_clm_claim_note)")
            params = (since, since)
        else:
            check_not_short(db, name, "keys_" + name, log)
            gone = "SELECT {k} FROM main.{t} EXCEPT SELECT k FROM keys_{t}".format(k=key, t=name)
            params = ()
        work_out_changes(db, name, gone, params)
        apply_changes(db, "clm", name, run_dt, as_of, how[table])
    for table in CLAIM_TABLES:
        write_changes(db, folder, "clm_" + table, day)
    late_check_run(db, src.as_of, log)
    full = one(db, "SELECT MAX(run_dt) FROM loads WHERE table_name='clm_claim_note' AND how='FULL'")
    if full and (day - dt.date.fromisoformat(full)).days > 7:
        log.warn("file notes were last read in full on %s. Notes removed since may still be here"
                 % full)


def late_check_run(db, as_of, log):
    """Checks run Tuesday and Thursday at 10 pm, all or nothing. If the run had not finished when
    we read, payments asked for before it are still 'requested' in the landing."""
    run = as_of.replace(hour=22, minute=0, second=0)
    while run > as_of or run.weekday() not in (1, 3):
        run -= dt.timedelta(days=1)
    n, cents = db.execute("SELECT COUNT(*), SUM(ROUND(CAST(amount AS REAL) * 100)) "
                          "FROM clm_payment WHERE status_cd = 'REQ' AND entry_ts < ?",
                          (run.strftime("%Y-%m-%d %H:%M:%S"),)).fetchone()
    if n:
        log.warn("{:%a %b %d} check run had not gone through when Claimwright was read. {} payments, "
                 "${:,.2f}, are still shown as requested, and their reserves have not been taken "
                 "down. For today, use Claimwright itself for the outstanding check list"
                 .format(run, n, cents / 100))


# ---------------------------------------------------------------------------
# Billing
# ---------------------------------------------------------------------------
ZONED = {"{": ("0", 1), "}": ("0", -1)}
ZONED.update({c: (str(i), 1) for i, c in enumerate("ABCDEFGHI", 1)})
ZONED.update({c: (str(i), -1) for i, c in enumerate("JKLMNOPQR", 1)})
ZONED.update({str(i): (str(i), 1) for i in range(10)})


def zoned(text):
    """Zoned amount with the sign in its last position, in cents."""
    digit, sign = ZONED[text[-1]]
    return sign * int(text[:-1] + digit)


def dollars(text):
    return str(Decimal(zoned(text)).scaleb(-2).quantize(Decimal("0.01")))


def ymd(text):
    if not text.strip("0 "):
        return None
    return dt.datetime.strptime(text, "%Y%m%d").date().isoformat()


def text_or_none(text):
    return text.strip() or None


# record type: table, then (first position, last position, conversion), positions as in the layout
RECORDS = {
    "1": ("bil_invoice", [(2, 9, text_or_none), (10, 13, text_or_none), (14, 16, text_or_none),
                          (17, 20, text_or_none), (21, 28, ymd), (29, 36, ymd), (37, 45, dollars),
                          (46, 54, dollars), (55, 55, text_or_none), (56, 63, ymd),
                          (64, 103, text_or_none)]),
    "2": ("bil_receipt", [(2, 8, text_or_none), (9, 16, text_or_none), (17, 24, ymd),
                          (25, 33, dollars), (34, 34, text_or_none), (35, 46, text_or_none)]),
    "3": ("bil_adjustment", [(2, 8, text_or_none), (9, 16, text_or_none), (17, 24, ymd),
                             (25, 33, dollars), (34, 36, text_or_none)]),
}


def read_header(path):
    """Run date and run number, or None if this is not a billing file."""
    with open(path, encoding="cp1252", errors="replace", newline="") as f:
        line = f.readline().rstrip("\r\n").ljust(31)
    if line[:7] != "HCTBEXP" or not line[26:31].isdigit():
        return None
    return line[12:20], int(line[26:31])


def read_billing(path):
    """Rows by table. Raises SourceProblem unless the file is whole and agrees with its trailer."""
    with open(path, encoding="cp1252", errors="replace", newline="") as f:
        lines = [x.rstrip("\r") for x in f.read().split("\n")]
    while lines and not lines[-1].strip("\x1a \t"):
        lines.pop()
    if not lines or lines[-1][:1] != "T":
        raise SourceProblem(path.name + " has no trailer, so it is not complete")
    rows = {"bil_invoice": [], "bil_receipt": [], "bil_adjustment": []}
    try:
        if "".join(x[:1] for x in lines) != "H" + "".join(
                sorted(x[:1] for x in lines[1:-1])) + "T":
            raise ValueError("records out of order")
        for line in lines[1:-1]:
            table, fields = RECORDS[line[0]]
            line = line.ljust(112)
            rows[table].append([conv(line[a - 1:b]) for a, b, conv in fields])
        t = lines[-1].ljust(112)
        claimed = [int(t[1:6]), int(t[6:11]), int(t[11:16]),
                   dollars(t[16:27]), dollars(t[27:38]), dollars(t[38:49])]
    except (KeyError, ValueError) as err:
        raise SourceProblem("%s has a record that does not follow the layout (%s)"
                            % (path.name, type(err).__name__))
    found = [len(r) for r in rows.values()]
    for (table, r) in rows.items():
        at = TABLES[table].index(TOTALLED[table])
        found.append(str(sum((Decimal(x[at]) for x in r), Decimal("0.00"))))
        if len({x[0] for x in r}) != len(r):
            raise SourceProblem("%s repeats a %s number" % (path.name, table[4:]))
    if claimed != found:
        raise SourceProblem("%s does not agree with its trailer: trailer says %s, file holds %s"
                            % (path.name, claimed, found))
    return rows


def run_billing(db, cfg, day, folder, first_load, log):
    run_dt = day.isoformat()
    billing = Path(cfg["billing"]["folder"])
    path = billing / cfg["billing"]["file_name"].replace("{date}", day.strftime("%Y%m%d"))
    last_run = one(db, "SELECT MAX(run_no) FROM billing_runs WHERE status = 'read'")
    if last_run is None and not first_load:
        raise SourceProblem("billing has never been loaded here. Start with --first-load")
    if not path.is_file():
        raise SourceProblem("no file at " + str(path))
    header = read_header(path)
    if header is None:
        raise SourceProblem(path.name + " does not start with a CTBEXP header")
    if header[0] != day.strftime("%Y%m%d"):
        raise SourceProblem("%s was run on %s, not %s" % (path.name, header[0], run_dt))
    run_no = header[1]
    if last_run is not None and run_no <= last_run:
        raise SourceProblem("%s is run %d, but run %d has already been landed"
                            % (path.name, run_no, last_run))
    rows = read_billing(path)
    log("Billing: run %d, %d invoices, %d receipts, %d adjustments, agrees with its trailer"
        % (run_no, *[len(r) for r in rows.values()]))

    # A receipt is written to one run only. A run number we never saw means receipts we never saw.
    start = int(cfg["billing"].get("first_run_wanted") or run_no)
    for n in range(start if last_run is None else last_run + 1, run_no):
        db.execute("INSERT OR IGNORE INTO billing_runs VALUES (?,?,'missing',NULL)", (n, run_dt))
    db.execute("INSERT INTO billing_runs VALUES (?,?,'read',NULL)", (run_no, run_dt))

    for t in rows:
        new_stage(db, t)
        stage_rows(db, t, rows[t])
    # Any file in the folder that carries a missing run number fills the gap.
    # Only its receipts and adjustments are used: tonight's invoices are newer.
    missing = {r[0] for r in db.execute("SELECT run_no FROM billing_runs WHERE status='missing'")}
    for other in sorted(billing.glob("CTBEXP*.txt")) if missing else []:
        h = read_header(other)
        if h and h[1] in missing:
            try:
                found = read_billing(other)
            except SourceProblem as err:
                log.warn("run %d found but not usable: %s" % (h[1], err))
                continue
            for t in ("bil_receipt", "bil_adjustment"):
                have = {r[0] for r in db.execute("SELECT * FROM stage_" + t)}
                stage_rows(db, t, [r for r in found[t] if r[0] not in have])
            db.execute("UPDATE billing_runs SET status='recovered', recovered_dt=? WHERE run_no=?",
                       (run_dt, h[1]))
            missing.discard(h[1])
            log("  run %d picked up from %s: %d receipts, %d adjustments"
                % (h[1], other.name, len(found["bil_receipt"]), len(found["bil_adjustment"])))
    for n in sorted(missing):
        log.warn("billing run %d never reached the folder. Its receipts and adjustments are not "
                 "in the landing. Write it out again from CT40 option 7 within 30 days of that "
                 "run and save it here as CTBEXP_run%05d.txt" % (n, n))

    # Paid invoices drop off the file after 28 days and receipts are written once, so a row that
    # is not on tonight's file has not been deleted. Billing never sends a D.
    for t in rows:
        work_out_changes(db, t, None)
        apply_changes(db, "bil", t, run_dt, run_dt + " 00:30:00", "FILE")
    for t in rows:
        write_changes(db, folder, t, day)


# ---------------------------------------------------------------------------
# One night
# ---------------------------------------------------------------------------
def read_settings(settings_path):
    cfg = configparser.ConfigParser(interpolation=None)
    if not cfg.read(settings_path, encoding="utf-8"):
        raise SystemExit("settings file not found: " + str(settings_path))
    return cfg


def test_link(settings_path):
    """Sign on to the live system, read the adjuster table, sign off. Lands nothing."""
    cfg = read_settings(settings_path)
    try:
        src = LiveSource(cfg, Timing(cfg), dt.date.today(), False, print)
        try:
            n = sum(len(b) for b in src.fetch("SELECT adjuster_id FROM adjuster"))
        finally:
            src.close()
    except SourceProblem as err:
        print("Link test failed: %s" % err)
        return 1
    print("Link test passed. Claimwright clock %s, %d adjusters read" % (src.as_of, n))
    return 0


def run_night(settings_path, day, first_load):
    cfg = read_settings(settings_path)
    settings_folder = Path(settings_path).resolve().parent
    # folders in the settings file are taken from where the settings file is
    for section, key in (("claimwright", "copies_folder"), ("billing", "folder"),
                         ("landing", "database"), ("landing", "files"), ("landing", "logs")):
        cfg[section][key] = str(settings_folder / cfg[section][key])
    timing = Timing(cfg)
    folder = Path(cfg["landing"]["files"])
    run_dt = day.isoformat()
    log = Log(Path(cfg["landing"]["logs"]) / ("nightly_%s.log" % day.strftime("%Y%m%d")))
    log("Night of %s" % run_dt)
    db = open_landing(Path(cfg["landing"]["database"]))
    newest = one(db, "SELECT MAX(run_dt) FROM loads")
    if newest and run_dt < newest:
        log("Stopped: %s has already been landed, and an earlier night cannot be run after it"
            % newest)
        return 2

    failed = []
    for source in ("clm", "bil"):
        # One transaction for each source: it lands whole or not at all.
        db.execute("BEGIN IMMEDIATE")
        before = one(db, "SELECT COUNT(*) FROM loads WHERE source = ? AND run_dt = ?",
                     (source, run_dt))
        try:
            if before:
                log("%s has been run for this night before. Starting again from the night before"
                    % SOURCE_NAMES[source])
                undo_night(db, source, run_dt)
            else:
                db.execute("DELETE FROM undo WHERE source = ?", (source,))
            if source == "clm":
                run_claims(db, cfg, timing, day, folder, settings_folder, first_load, log)
            else:
                run_billing(db, cfg, day, folder, first_load, log)
            db.execute("COMMIT")
        except Exception as err:
            db.execute("ROLLBACK")
            failed.append(source)
            reason = str(err) if isinstance(err, SourceProblem) else (
                "unexpected %s at line %s" % (type(err).__name__, line_of(err)))
            log.warn("%s NOT LANDED: %s. Its tables stay as they were" % (SOURCE_NAMES[source], reason))
            if not before:
                for t in SOURCES[source]:
                    write_csv(change_file(folder, source + "_" + t, day),
                              TABLES[source + "_" + t] + ["chg_cd", "run_dt"], [])

    manifest = []
    for table in TABLES:
        row = db.execute("SELECT ins, upd, del, rows_after, amt_after FROM loads "
                         "WHERE run_dt = ? AND table_name = ?", (run_dt, table)).fetchone()
        manifest.append([run_dt, table, *(row or (0, 0, 0, *standing(db, table)))])
    write_csv(folder / ("manifest_%s.csv" % day.strftime("%Y%m%d")),
              ["run_dt", "table_name", "ins", "upd", "del", "rows_after", "amt_after"], manifest)
    for m in manifest:
        log("  %-16s %7d I %6d U %5d D %9d rows  %s" % tuple(m[1:]))
    log("Finished. %s" % ("%d thing(s) need attention, see above" % log.warnings
                          if log.warnings else "Nothing needs attention"))
    db.close()
    return 1 if failed else 0


def line_of(err):
    tb = err.__traceback__
    while tb and tb.tb_next:
        tb = tb.tb_next
    return tb.tb_lineno if tb else "?"


def main():
    p = argparse.ArgumentParser(description="Nightly extraction for the pool warehouse")
    p.add_argument("--date", type=dt.date.fromisoformat, default=dt.date.today(),
                   help="morning to run, 2026-04-08. Today if left out")
    p.add_argument("--first-load", action="store_true", help="needed on the very first night only")
    p.add_argument("--test-link", action="store_true",
                   help="sign on to the live system, read nine rows and sign off")
    p.add_argument("--settings", default=str(Path(__file__).resolve().parent / "settings.ini"))
    a = p.parse_args()
    if a.test_link:
        return test_link(a.settings)
    return run_night(a.settings, a.date, a.first_load)


if __name__ == "__main__":
    sys.exit(main())
