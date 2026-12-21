"""Database layout and small shared helpers for tankrec (TR-114)."""
import datetime as dt
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    file_id   INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    sha256    TEXT NOT NULL UNIQUE,
    kind      TEXT NOT NULL,
    loaded_at TEXT NOT NULL,
    added     INTEGER NOT NULL,      -- records new to the database
    known     INTEGER NOT NULL,      -- records already held from an earlier file
    rejected  INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS rejects (
    file_id INTEGER, file TEXT, line TEXT, reason TEXT, content TEXT,
    UNIQUE (file, line, content));

CREATE TABLE IF NOT EXISTS sites (
    site TEXT PRIMARY KEY, name TEXT, address TEXT, town TEXT, hours TEXT, console TEXT);
CREATE TABLE IF NOT EXISTS tanks (
    site TEXT, tank INTEGER, product TEXT, capacity REAL, diameter REAL,
    construction TEXT, installed TEXT, detection TEXT, remarks TEXT,
    unit TEXT,                       -- '3+4' for tanks reconciled together
    PRIMARY KEY (site, tank));
CREATE TABLE IF NOT EXISTS dispensers (
    site TEXT, disp TEXT, grades TEXT, remarks TEXT, PRIMARY KEY (site, disp));
CREATE TABLE IF NOT EXISTS charts (
    site TEXT, tank INTEGER, height REAL, gallons REAL, PRIMARY KEY (site, tank, height));

CREATE TABLE IF NOT EXISTS polls (
    poll_id INTEGER PRIMARY KEY, site TEXT, taken_at TEXT, bday TEXT,
    complete INTEGER, sha TEXT, file TEXT, member TEXT,
    UNIQUE (site, taken_at, sha));
CREATE TABLE IF NOT EXISTS poll_tanks (
    poll_id INTEGER, tank INTEGER, label TEXT, volume REAL, tc REAL, ullage REAL,
    height REAL, water REAL, temp REAL, PRIMARY KEY (poll_id, tank));
CREATE TABLE IF NOT EXISTS deliveries (     -- console I202, kept once per drop
    site TEXT, tank INTEGER, start_at TEXT, end_at TEXT,
    start_gal REAL, end_gal REAL, start_ht REAL, end_ht REAL,
    file TEXT, member TEXT, PRIMARY KEY (site, tank, start_at));

CREATE TABLE IF NOT EXISTS totals (
    total_id INTEGER PRIMARY KEY, site TEXT, disp TEXT, grade TEXT,
    read_at TEXT, bday TEXT, value REAL, file TEXT, line INTEGER,
    UNIQUE (site, disp, grade, read_at, value));
CREATE TABLE IF NOT EXISTS bol (
    bol_id INTEGER PRIMARY KEY, bol_no TEXT, rev INTEGER, load_at TEXT, rack TEXT,
    site TEXT, product TEXT, gross REAL, temp REAL, api REAL, net REAL,
    truck TEXT, driver TEXT, entered TEXT, status TEXT, file TEXT, line INTEGER,
    UNIQUE (bol_no, rev, load_at, rack, site, product, gross, temp, api, net,
            truck, driver, entered, status));
CREATE TABLE IF NOT EXISTS bol_repeats (    -- the same line twice in one file
    bol_id INTEGER, file TEXT, line INTEGER, UNIQUE (bol_id, file, line));

CREATE TABLE IF NOT EXISTS corrections (
    corr_id TEXT PRIMARY KEY, kind TEXT, site TEXT, tank TEXT, disp TEXT, grade TEXT,
    to_site TEXT, to_tank TEXT, record TEXT, product TEXT, field TEXT, date TEXT,
    original TEXT, corrected TEXT, reason TEXT, evidence TEXT,
    entered_by TEXT, entered_at TEXT,
    withdrawn_by TEXT, withdrawn_at TEXT, withdrawn_reason TEXT);

CREATE TABLE IF NOT EXISTS closed_months (
    month TEXT PRIMARY KEY, closed_at TEXT, closed_by TEXT, snapshot TEXT);

CREATE INDEX IF NOT EXISTS ix_polls ON polls (site, bday);
CREATE INDEX IF NOT EXISTS ix_totals ON totals (site, disp, grade, bday);
"""


def connect(path):
    con = sqlite3.connect(path, timeout=30)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con


def now():
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def stamp(t):
    """Date and time as stored."""
    return t.strftime("%Y-%m-%d %H:%M")


def unstamp(s):
    return dt.datetime.strptime(s, "%Y-%m-%d %H:%M")


def business_day(t):
    """TR-114 4.1. Anything taken before 1:00 AM belongs to the day before."""
    return (t - dt.timedelta(hours=1)).date()


def site_code(v):
    s = str(v).strip()
    if s.endswith(".0"):
        s = s[:-2]
    return s.zfill(2)
