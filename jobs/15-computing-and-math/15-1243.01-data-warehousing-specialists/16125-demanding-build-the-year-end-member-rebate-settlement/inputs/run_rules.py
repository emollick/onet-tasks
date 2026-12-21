"""run_rules.py - run rule scripts against the warehouse.

    python run_rules.py --db sacriver_dw.db --set program_year=2026 [--set name=value ...] file1.sql [file2.sql ...]

Files run in the order given, as one transaction. If any file fails, everything is
rolled back and the warehouse is left the way it was.

{{name}} in a script is replaced with the value from --set.

A. Burns 2024-08
"""
import argparse
import re
import sqlite3
import sys


def render(sql, params, fname):
    def sub(m):
        key = m.group(1)
        if key not in params:
            sys.exit(f"{fname}: no value given for {{{{{key}}}}}")
        return params[key]
    return re.sub(r"\{\{(\w+)\}\}", sub, sql)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--set", action="append", default=[], metavar="name=value")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    params = dict(s.split("=", 1) for s in a.set)

    scripts = [(f, render(open(f, encoding="utf-8").read(), params, f)) for f in a.files]

    con = sqlite3.connect(a.db)
    con.execute("PRAGMA foreign_keys = ON")
    cur = con.cursor()
    cur.execute("BEGIN")
    try:
        for fname, sql in scripts:
            print("running", fname)
            cur.executescript(sql)
        con.commit()
        print("done")
    except Exception as e:
        con.rollback()
        print("FAILED, rolled back:", e)
        sys.exit(1)
    finally:
        con.close()


if __name__ == "__main__":
    main()
