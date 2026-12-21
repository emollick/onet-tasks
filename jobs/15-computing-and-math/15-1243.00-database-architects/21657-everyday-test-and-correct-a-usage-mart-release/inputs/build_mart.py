"""build_mart.py - builds the usage mart from a staging file.

    python build_mart.py stg_2026-08.db usage_mart.db

Runs 01_tables.sql, 02_load.sql and 03_views.sql from this folder against the
mart file, with staging attached as stg, then prints the row counts.
Creates the mart file if it does not exist. Needs SQLite 3.28 or later.
"""
import sqlite3
import sys
import time
from pathlib import Path

SCRIPTS = ("01_tables.sql", "02_load.sql", "03_views.sql")


def main(staging, mart):
    if not Path(staging).is_file():
        sys.exit(f"Staging file not found: {staging}")
    here = Path(__file__).resolve().parent
    con = sqlite3.connect(mart)
    con.execute("ATTACH DATABASE ? AS stg", (staging,))
    start = time.time()
    for name in SCRIPTS:
        con.executescript((here / name).read_text(encoding="utf-8"))
        print(f"{name:<16} ok")
    tables = con.execute(
        "SELECT name FROM main.sqlite_master WHERE type = 'table' ORDER BY name"
    ).fetchall()
    for (table,) in tables:
        rows = con.execute(f"SELECT COUNT(*) FROM main.{table}").fetchone()[0]
        print(f"  {table:<20}{rows:>9,}")
    print(f"Built {mart} in {time.time() - start:.1f} s")
    con.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
