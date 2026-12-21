"""SQLite access and schema for HaulerLink."""
import sqlite3

from flask import current_app, g

SCHEMA = """
CREATE TABLE IF NOT EXISTS accounts (
    id              INTEGER PRIMARY KEY,
    name            TEXT NOT NULL,
    webhook_url     TEXT,
    webhook_key     TEXT,
    created_at      INTEGER NOT NULL
);

-- viewer / manager belong to a customer account.
-- support is our own help desk and is not tied to one account.
CREATE TABLE IF NOT EXISTS users (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER REFERENCES accounts(id),
    email           TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    phone           TEXT,
    role            TEXT NOT NULL CHECK (role IN ('viewer', 'manager', 'support')),
    pw_hash         TEXT NOT NULL,
    pw_epoch        INTEGER NOT NULL DEFAULT 0,
    active          INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS password_resets (
    token           TEXT PRIMARY KEY,
    user_id         INTEGER NOT NULL REFERENCES users(id),
    created_at      INTEGER NOT NULL,
    used_at         INTEGER
);

CREATE TABLE IF NOT EXISTS sites (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    site_code       TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    site_key        TEXT NOT NULL,
    last_seen       INTEGER
);

CREATE TABLE IF NOT EXISTS tickets (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    site_id         INTEGER NOT NULL REFERENCES sites(id),
    ticket_no       TEXT NOT NULL,
    weighed_at      TEXT NOT NULL,
    truck           TEXT,
    hauler          TEXT,
    driver          TEXT,
    material        TEXT,
    gross_lb        INTEGER NOT NULL,
    tare_lb         INTEGER NOT NULL,
    net_lb          INTEGER NOT NULL,
    note            TEXT,
    status          TEXT NOT NULL DEFAULT 'open',
    billed_at       INTEGER,
    UNIQUE (site_id, ticket_no)
);

CREATE INDEX IF NOT EXISTS ix_tickets_acct ON tickets (account_id, weighed_at);

CREATE TABLE IF NOT EXISTS webhook_queue (
    id              INTEGER PRIMARY KEY,
    account_id      INTEGER NOT NULL REFERENCES accounts(id),
    body            TEXT NOT NULL,
    tries           INTEGER NOT NULL DEFAULT 0,
    next_try        INTEGER NOT NULL
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DB_PATH"], timeout=10)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    get_db().executescript(SCHEMA)
    get_db().commit()
