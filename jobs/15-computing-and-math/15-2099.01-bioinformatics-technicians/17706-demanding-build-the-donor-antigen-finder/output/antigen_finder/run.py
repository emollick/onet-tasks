#!/usr/bin/env python3
"""Antigen finder: build the database and the search pages from a folder of exports.

    python run.py EXPORTS_FOLDER [--out FOLDER] [--as-of YYYY-MM-DD]
"""
import argparse
import os
import sqlite3
import sys
import tempfile
from collections import Counter
from pathlib import Path

from finder.build_db import build
from finder.load import StopBuild
from finder.page import write_page

DB, DESK, HOSPITAL, LOG = ("antigen_finder.sqlite", "antigen_finder.html",
                           "antigen_finder_hospital_copy.html", "build_report.txt")


def main():
    ap = argparse.ArgumentParser(description="Build the antigen database and search pages.")
    ap.add_argument("exports", help="folder holding the exports")
    ap.add_argument("--out", default="finder_output", help="where to write (default: finder_output)")
    ap.add_argument("--as-of", help="shelf date, if the inventory file name does not carry it")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    # Build beside the live files and swap at the end, so a failed run leaves
    # the last good set in place.
    with tempfile.TemporaryDirectory(dir=out, prefix="building_") as tmp:
        tmp = Path(tmp)
        try:
            as_of, s = build(args.exports, tmp / DB, args.as_of)
            db = sqlite3.connect(tmp / DB)
            numbers = {r[0] for r in db.execute("SELECT number_used FROM donor_number")}
            db.close()
            sizes = {name: write_page(tmp / DB, tmp / name, name == HOSPITAL, numbers) for name in (DESK, HOSPITAL)}
        except (StopBuild, OSError) as err:
            print(f"STOPPED: {err}\nNothing was replaced. The files in {out} are from the last good run.",
                  file=sys.stderr)
            return 1
        lines = [f"Antigen finder build. Shelf as of close of business {as_of}", "INTERNAL: holds donor numbers", "",
                 f"{s['donors']} donors, {s['donations']} donations, {s['units']} unit containers, "
                 f"{s['plates']} array plates, {s['determinations']} results on file", ""]
        counts = Counter(i[0] for i in s["issues"])
        lines += ["To look at: " + (", ".join(f"{k} {n}" for k, n in counts.items()) or "nothing"), ""]
        for kind in counts:
            lines += [kind] + [f"  {ref}: {detail}" for k, ref, detail in s["issues"] if k == kind] + [""]
        (tmp / LOG).write_text("\n".join(lines), encoding="utf-8")
        for name in (DB, DESK, HOSPITAL, LOG):
            os.replace(tmp / name, out / name)
    print("\n".join(lines[:6]))
    print(f"Written to {out}: {DB}, {DESK} ({sizes[DESK] // 1024} KB), {HOSPITAL} ({sizes[HOSPITAL] // 1024} KB), {LOG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
