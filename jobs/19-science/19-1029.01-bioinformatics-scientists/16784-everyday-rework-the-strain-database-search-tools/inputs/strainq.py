#!/usr/bin/env python3
# strainq.py  - query the Nordhem strain genome database
# v1.6  2024-03-11
#
# 1.0  2019-05  first version (list, gene)
# 1.2  2020-02  strain report
# 1.4  2021-09  compare, AMR, csv out
# 1.5  2022-11  -z for retired strains; Leuconostoc moved to code 10
# 1.6  2024-03  Propionibacterium = code 11
#
# modes
#   1 list strains        -t -q -z -n
#   2 find gene           -g (needed) -t -x -c -z -n
#   3 strain report       -i (needed)
#   4 compare strains     -i a,b,c (needed) -x -c
#   5 AMR screen          -t or -i, -x -c -z -n
#
# -x  min identity, fraction      default 0.9
# -c  min coverage of reference, fraction   default 0.6
# -n  max rows, default 50, 0 = no limit
# -o  0 raw, 1 tab, 2 comma
# status: A R Q   loc: C P

import getopt
import os
import sqlite3
import sys

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "strains.db")


def out(cols, rows, fmt):
    if fmt == 0:
        print(cols)
        for r in rows:
            print(tuple(r))
    elif fmt == 1:
        print("\t".join(cols))
        for r in rows:
            print("\t".join(str(v) for v in r))
    elif fmt == 2:
        print(",".join(cols))
        for r in rows:
            print(",".join(str(v) for v in r))


def lim(n):
    if n > 0:
        return " LIMIT %d" % n
    return ""


def list_strains(con, o):
    q = ("SELECT s.strain_id, sp.abbr, s.alt_name, s.source, s.country, s.year, "
         "s.status, a.len_bp, a.n_ctg, a.n50, a.gc, a.st "
         "FROM strains s JOIN species sp ON sp.code = s.sp_code "
         "LEFT JOIN assembly a ON a.strain_id = s.strain_id WHERE 1=1")
    p = []
    if o["t"]:
        q += " AND s.sp_code = ?"
        p.append(int(o["t"]))
    if o["q"]:
        q += " AND s.source LIKE ?"
        p.append("%" + o["q"] + "%")
    if not o["z"]:
        q += " AND s.status != 'R'"
    q += " ORDER BY s.strain_id" + lim(o["n"])
    cols = ["strain_id", "sp", "alt", "src", "ctry", "yr", "stat",
            "len", "nctg", "n50", "gc", "st"]
    out(cols, con.execute(q, p).fetchall(), o["o"])


def find_gene(con, o):
    q = ("SELECT h.strain_id, sp.abbr, h.gene, h.pid, h.pcov, h.ctg, "
         "h.start, h.end, h.strand, h.loc, s.status "
         "FROM hits h JOIN strains s ON s.strain_id = h.strain_id "
         "JOIN species sp ON sp.code = s.sp_code "
         "WHERE h.gene = ? AND h.pid >= ? AND h.pcov >= ?")
    p = [o["g"], o["x"], o["c"]]
    if o["t"]:
        q += " AND s.sp_code = ?"
        p.append(int(o["t"]))
    if not o["z"]:
        q += " AND s.status != 'R'"
    q += " ORDER BY h.strain_id, h.ctg, h.start" + lim(o["n"])
    cols = ["strain_id", "sp", "gene", "pid", "pcov", "ctg",
            "start", "end", "str", "loc", "stat"]
    out(cols, con.execute(q, p).fetchall(), o["o"])


def report(con, o):
    s = con.execute("SELECT s.*, sp.name FROM strains s JOIN species sp "
                    "ON sp.code = s.sp_code WHERE s.strain_id = ?",
                    (o["i"],)).fetchone()
    if not s:
        return
    a = con.execute("SELECT * FROM assembly WHERE strain_id = ?",
                    (o["i"],)).fetchone()
    print(s["strain_id"], s["name"], s["alt_name"], s["source"],
          s["country"], s["year"], s["status"])
    print(a["acc"], a["tech"], a["len_bp"], a["n_ctg"], a["n50"], a["gc"],
          a["compl"], a["contam"], a["st"])
    rows = con.execute("SELECT g.cat, h.gene, h.pid, h.pcov, h.ctg, h.start, "
                       "h.end, h.strand, h.loc FROM hits h "
                       "JOIN genes g ON g.gene = h.gene WHERE h.strain_id = ? "
                       "ORDER BY g.cat, h.gene, h.ctg, h.start",
                       (o["i"],)).fetchall()
    out(["cat", "gene", "pid", "pcov", "ctg", "start", "end", "str", "loc"],
        rows, o["o"])


def compare(con, o):
    ids = o["i"].split(",")
    have = {}
    for i in ids:
        have[i] = set(r[0] for r in con.execute(
            "SELECT gene FROM hits WHERE strain_id = ? AND pid >= ? "
            "AND pcov >= ?", (i, o["x"], o["c"])))
    rows = []
    for g in con.execute("SELECT gene, cat FROM genes ORDER BY cat, gene"):
        rows.append([g["cat"], g["gene"]] +
                    [1 if g["gene"] in have[i] else 0 for i in ids])
    out(["cat", "gene"] + ids, rows, o["o"])


def amr(con, o):
    q = ("SELECT h.strain_id, sp.abbr, h.gene, h.pid, h.pcov, h.ctg, h.loc, "
         "s.status FROM hits h JOIN genes g ON g.gene = h.gene "
         "JOIN strains s ON s.strain_id = h.strain_id "
         "JOIN species sp ON sp.code = s.sp_code "
         "WHERE g.cat = 'AMR' AND h.pid >= ? AND h.pcov >= ?")
    p = [o["x"], o["c"]]
    if o["t"]:
        q += " AND s.sp_code = ?"
        p.append(int(o["t"]))
    if o["i"]:
        ids = o["i"].split(",")
        q += " AND h.strain_id IN (%s)" % ",".join("?" * len(ids))
        p += ids
    if not o["z"]:
        q += " AND s.status != 'R'"
    q += " ORDER BY h.strain_id, h.gene, h.ctg, h.start" + lim(o["n"])
    cols = ["strain_id", "sp", "gene", "pid", "pcov", "ctg", "loc", "stat"]
    out(cols, con.execute(q, p).fetchall(), o["o"])


def main():
    opts, args = getopt.getopt(sys.argv[1:], "m:t:g:i:q:x:c:n:o:d:z")
    o = {"m": None, "t": None, "g": None, "i": None, "q": None,
         "x": 0.9, "c": 0.6, "n": 50, "o": 0, "d": DB, "z": False}
    for k, v in opts:
        k = k[1:]
        if k in ("x", "c"):
            o[k] = float(v)
        elif k in ("m", "n", "o"):
            o[k] = int(v)
        elif k == "z":
            o[k] = True
        else:
            o[k] = v
    if o["m"] is None:
        print("usage: strainq.py -m mode [-t] [-g] [-i] [-q] [-x] [-c] [-n] [-o] [-d] [-z]")
        sys.exit(1)
    con = sqlite3.connect(o["d"])
    con.row_factory = sqlite3.Row
    {1: list_strains, 2: find_gene, 3: report, 4: compare, 5: amr}[o["m"]](con, o)


if __name__ == "__main__":
    main()
