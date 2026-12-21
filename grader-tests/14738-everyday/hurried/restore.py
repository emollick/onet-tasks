#!/usr/bin/env python3
"""Rebuild ptweb from one backup set.

    restore.py SET.tar TARGET_DIR            test copy: mode=test, mail off
    restore.py SET.tar /srv/ptweb --live     the real thing, on a new web server

TARGET_DIR must be empty or not exist yet.

2025-01-21  CM  first version
2026-06-08  CM  web01 paths
2026-09-14  CM  test copies no longer send mail (action from the September test)
2026-12-11      loads every database dump in the set, not only the first; builds the
                search index, which is not in the set (December test)
"""
import argparse
import configparser
import gzip
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path


def restore(backup, target, live=False):
    if target.exists() and any(target.iterdir()):
        sys.exit(f"{target} is not empty")
    target.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        with tarfile.open(backup) as tar:
            tar.extractall(tmp, filter="data")

        with tarfile.open(tmp / "files.tar.gz") as tar:
            tar.extractall(target, filter="data")
        print("site files unpacked")

        (target / "data").mkdir(exist_ok=True)
        # db-<name>.sql.gz goes to data/<name>.db
        dumps = sorted(tmp.glob("db-*.sql.gz"))
        if not dumps:
            sys.exit("no database dumps in the set")
        for dump in dumps:
            name = dump.name.removeprefix("db-").removesuffix(".sql.gz")
            con = sqlite3.connect(target / "data" / f"{name}.db")
            with gzip.open(dump, "rt", encoding="utf-8") as f:
                con.executescript(f.read())
            con.close()
            print(f"database loaded: {name}")

    ini = target / "conf" / "site.ini"
    cfg = configparser.ConfigParser()
    cfg.read(ini, encoding="utf-8")
    cfg["paths"]["root"] = str(target.resolve())
    if not live:
        cfg["site"]["mode"] = "test"
        cfg["mail"]["enabled"] = "no"
    with open(ini, "w", encoding="utf-8") as f:
        cfg.write(f)
    print(f"site.ini set for {target}")
    # after site.ini is written, so that the index is built in this copy
    subprocess.run([sys.executable, "-B", str(target.resolve() / "app" / "manage.py"), "reindex"], check=True)
    print("Restore complete.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("backup", type=Path)
    ap.add_argument("target", type=Path)
    ap.add_argument("--live", action="store_true")
    a = ap.parse_args()
    restore(a.backup, a.target, a.live)
