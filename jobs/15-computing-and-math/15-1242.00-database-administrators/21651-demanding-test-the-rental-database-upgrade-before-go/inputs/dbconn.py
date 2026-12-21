"""Shared database connection for the rental app, plus the upgrade command.

    python dbconn.py upgrade --db rentals.db --script 041_upgrade.sql
"""
import argparse
import sqlite3
import sys

DB_PATH = "/srv/rentals/rentals.db"


def connect(path=DB_PATH):
    """Everything in the app (counter screen, nightly job, upgrades) connects through here."""
    con = sqlite3.connect(path, timeout=10)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA foreign_keys=ON")
    return con


def upgrade(path, script, expect=40):
    con = connect(path)
    ver = con.execute("PRAGMA user_version").fetchone()[0]
    if ver != expect:
        con.close()
        sys.exit(f"database is at version {ver}, expected {expect} - nothing done")
    with open(script, encoding="utf-8") as f:
        sql = f.read()
    try:
        con.executescript(sql)
    except sqlite3.Error as e:
        con.close()          # open transaction is rolled back
        sys.exit(f"UPGRADE FAILED, nothing changed: {e}")
    print("version now", con.execute("PRAGMA user_version").fetchone()[0])
    for t in ("contracts", "contract_lines", "charges", "payments"):
        print(f"  {t:<16}{con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>8}")
    con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["upgrade"])
    ap.add_argument("--db", default=DB_PATH)
    ap.add_argument("--script", required=True)
    a = ap.parse_args()
    upgrade(a.db, a.script)
