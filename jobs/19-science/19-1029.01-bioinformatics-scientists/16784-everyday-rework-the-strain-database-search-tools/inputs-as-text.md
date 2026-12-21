# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## crontab\_svc-strain.txt

[Open the file](inputs/crontab_svc-strain.txt) · text, 1 KB

```
# crontab -l  (user svc-strain, host nhc-bio02)  copied 30 Jan 2026  R. Castro
# python3 = 3.9.18
MAILTO=straindata@nordhemcultures.com
PATH=/usr/local/bin:/usr/bin:/bin
Q=/srv/strainq/strainq.py
EXP=/srv/share/exports

# full strain list, read by the freezer label program
15 2 * * *    python3 $Q -m 1 -z -n 0 -o 1 > $EXP/strain_list.tsv

# cas9 hits in thermophilus for the phage lab rotation sheet
30 2 * * 1    python3 $Q -t 3 -m 2 -g cas9 -n 0 -o 1 > $EXP/sthe_cas9.tsv

# citrate permease, flavor cultures
35 2 * * 1    python3 $Q -m 2 -g citP -x 0.95 -c 0.8 -n 0 -o 2 > $EXP/citP.csv

# cheese starter panel, side by side
40 2 * * 1    python3 $Q -m 4 -i ND0110,ND0325,ND0433,ND0553 -o 1 > $EXP/panel_compare.tsv

# safety screen (script)
0 6 * * 1     /srv/strainq/jobs/weekly_safety_screen.sh

# genome reports for the two reference strains
0 3 1 * *     python3 $Q -m 3 -i ND0086 -o 1 > $EXP/ref_ND0086.txt
5 3 1 * *     python3 $Q -m 3 -i ND0244 -o 1 > $EXP/ref_ND0244.txt
```

## putty\_log\_2026-01-28.txt

[Open the file](inputs/putty_log_2026-01-28.txt) · text, 7 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.01.28 10:04:17 =~=~=~=~=~=~=~=~=~=~=~=
login as: jchavez
[jchavez@nhc-bio02 ~]$ strainq.py
usage: strainq.py -m mode [-t] [-g] [-i] [-q] [-x] [-c] [-n] [-o] [-d] [-z]
[jchavez@nhc-bio02 ~]$ strainq.py -h
Traceback (most recent call last):
  File "/srv/strainq/strainq.py", line 170, in <module>
    main()
  File "/srv/strainq/strainq.py", line 148, in main
    opts, args = getopt.getopt(sys.argv[1:], "m:t:g:i:q:x:c:n:o:d:z")
  File "/usr/lib64/python3.9/getopt.py", line 95, in getopt
    opts, args = do_shorts(opts, args[0][1:], shortopts, args[1:])
  File "/usr/lib64/python3.9/getopt.py", line 195, in do_shorts
    if short_has_arg(opt, shortopts):
  File "/usr/lib64/python3.9/getopt.py", line 211, in short_has_arg
    raise GetoptError(_('option -%s not recognized') % opt, opt)
getopt.GetoptError: option -h not recognized
[jchavez@nhc-bio02 ~]$ strainq.py -m 2 -g lacz
['strain_id', 'sp', 'gene', 'pid', 'pcov', 'ctg', 'start', 'end', 'str', 'loc', 'stat']
[jchavez@nhc-bio02 ~]$ strainq.py -m 2 -g lacZ -t 11
['strain_id', 'sp', 'gene', 'pid', 'pcov', 'ctg', 'start', 'end', 'str', 'loc', 'stat']
('ND0012', 'PFRE', 'lacZ', 0.9845, 1.0, 'ctg015', 2059, 5136, '+', 'C', 'A')
('ND0062', 'PFRE', 'lacZ', 0.9961, 1.0, 'ctg001', 501747, 504824, '-', 'C', 'A')
('ND0175', 'PFRE', 'lacZ', 0.9781, 1.0, 'ctg023', 19343, 22420, '+', 'C', 'A')
('ND0232', 'PFRE', 'lacZ', 0.9608, 1.0, 'ctg036', 518, 3595, '-', 'C', 'A')
[jchavez@nhc-bio02 ~]$ strainq.py -m 1 -t 10
['strain_id', 'sp', 'alt', 'src', 'ctry', 'yr', 'stat', 'len', 'nctg', 'n50', 'gc', 'st']
('ND0172', 'LMES', None, 'Cultured butter', 'US', 1989, 'A', 2036282, 153, 25856, 37.7, 36)
('ND0207', 'LMES', None, 'Cultured butter', 'US', 1992, 'A', 2105802, 2, 2068607, 37.8, 80)
('ND0267', 'LMES', None, 'Cultured butter', 'US', 1998, 'A', 1997812, 167, 20445, 37.5, 162)
('ND0275', 'LMES', 'ML528', 'Cultured butter', 'FR', 1997, 'A', 1971815, 3, 1871157, 37.6, 64)
('ND0348', 'LMES', None, 'Mesophilic starter, undefined', 'US', 2003, 'A', 2063561, 143, 32842, 37.8, 80)
('ND0350', 'LMES', None, 'Mesophilic starter, undefined', 'US', 2003, 'A', 2028809, 2, 2005059, 37.7, 64)
('ND0390', 'LMES', 'HC854', 'Cultured butter', 'FR', 2007, 'A', 2010939, 3, 1910983, 37.7, 80)
('ND0610', 'LMES', None, 'Cultured butter', 'US', 2021, 'A', None, None, None, None, None)
('ND0616', 'LMES', 'Lot 30/2', 'Mesophilic starter, undefined', 'CH', 2022, 'A', 2107647, 3, 2055354, 37.7, 36)
[jchavez@nhc-bio02 ~]$ strainq.py -m 1 -t 3 -q mozzarella -o 2
strain_id,sp,alt,src,ctry,yr,stat,len,nctg,n50,gc,st
ND0310,STHE,None,Mozzarella whey,US,2000,A,1858216,1,1858216,39.0,85
ND0338,STHE,Lot 9/2,Mozzarella whey,US,2002,Q,1822311,93,53263,39.1,41
ND0419,STHE,PJ198,Mozzarella whey,US,2009,A,1830805,162,20856,39.0,196
ND0420,STHE,None,Mozzarella whey,US,2008,Q,1937806,1,1937806,38.9,141
ND0516,STHE,None,Mozzarella whey,FR,2014,A,1843524,1,1843524,38.9,74
ND0544,STHE,WS208,Mozzarella whey,IE,2016,A,1955697,100,61463,38.8,248
[jchavez@nhc-bio02 ~]$ exit

=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.01.28 13:31:52 =~=~=~=~=~=~=~=~=~=~=~=
login as: pjenkins
[pjenkins@nhc-bio02 ~]$ strainq.py -m 2 -g tet(W) -t 9
-bash: syntax error near unexpected token `('
[pjenkins@nhc-bio02 ~]$ strainq.py -m 2 -g 'tet(W)' -t 9 -x 90
['strain_id', 'sp', 'gene', 'pid', 'pcov', 'ctg', 'start', 'end', 'str', 'loc', 'stat']
[pjenkins@nhc-bio02 ~]$ strainq.py -m 2 -g 'tet(W)' -t 9
['strain_id', 'sp', 'gene', 'pid', 'pcov', 'ctg', 'start', 'end', 'str', 'loc', 'stat']
('ND0037', 'BLAC', 'tet(W)', 0.9989, 1.0, 'ctg004', 3129, 5045, '+', 'C', 'Q')
('ND0156', 'BLAC', 'tet(W)', 0.9989, 1.0, 'ctg037', 889, 2805, '+', 'C', 'A')
('ND0170', 'BLAC', 'tet(W)', 0.9973, 0.922, 'ctg020', 5875, 7641, '-', 'C', 'A')
('ND0178', 'BLAC', 'tet(W)', 0.9972, 1.0, 'ctg005', 73630, 75546, '+', 'C', 'A')
('ND0182', 'BLAC', 'tet(W)', 0.9979, 1.0, 'ctg002', 124377, 126293, '-', 'C', 'A')
('ND0208', 'BLAC', 'tet(W)', 0.9985, 1.0, 'ctg003', 83648, 85564, '+', 'C', 'A')
('ND0211', 'BLAC', 'tet(W)', 0.9981, 1.0, 'ctg001', 1172617, 1174533, '+', 'C', 'A')
('ND0263', 'BLAC', 'tet(W)', 0.9999, 1.0, 'ctg005', 69352, 71268, '+', 'C', 'Q')
('ND0320', 'BLAC', 'tet(W)', 0.9982, 1.0, 'ctg001', 1580803, 1582719, '-', 'C', 'A')
('ND0489', 'BLAC', 'tet(W)', 0.9993, 1.0, 'ctg001', 1526300, 1528216, '-', 'C', 'A')
('ND0508', 'BLAC', 'tet(W)', 1.0, 1.0, 'ctg001', 11070, 12986, '-', 'C', 'A')
('ND0580', 'BLAC', 'tet(W)', 0.9975, 1.0, 'ctg001', 397093, 399009, '-', 'C', 'A')
[pjenkins@nhc-bio02 ~]$ strainq.py -m 5 -i ND0645,ND0633,ND0622
['strain_id', 'sp', 'gene', 'pid', 'pcov', 'ctg', 'loc', 'stat']
('ND0645', 'LLAC', 'tet(S)', 0.9966, 1.0, 'ctg049', 'P', 'A')
[pjenkins@nhc-bio02 ~]$ strainq.py -m 3 -i ND-0633
[pjenkins@nhc-bio02 ~]$ strainq.py -m 3 -i ND0633
ND0633 Lactococcus cremoris T-12 Cheddar, 6 month US 2023 A
NDA02749.1 ILL 2552411 78 65460 35.6 100.0 0.6 169
['cat', 'gene', 'pid', 'pcov', 'ctg', 'start', 'end', 'str', 'loc']
('CAR', 'galK', 0.9878, 1.0, 'ctg011', 1173, 2336, '+', 'C')
('CAR', 'lacE', 0.9593, 1.0, 'ctg020', 22059, 23762, '+', 'P')
('CAR', 'lacF', 0.997, 0.914, 'ctg020', 23785, 24072, '+', 'P')
('CAR', 'lacG', 0.9663, 1.0, 'ctg020', 20589, 21992, '+', 'P')
('PHG', 'hsdR', 0.9708, 1.0, 'ctg038', 1735, 4836, '-', 'C')
('PHG', 'hsdS', 0.8686, 1.0, 'ctg038', 319, 1524, '-', 'C')
('PRT', 'pepN', 0.9623, 1.0, 'ctg021', 845, 3382, '-', 'C')
('PRT', 'pepX', 0.8557, 1.0, 'ctg045', 6387, 8675, '-', 'C')
('PRT', 'prtM', 0.9987, 1.0, 'ctg013', 2523, 3419, '+', 'P')
('PRT', 'prtP', 0.9978, 1.0, 'ctg013', 3457, 9342, '-', 'P')
('VIT', 'folP', 0.9902, 1.0, 'ctg001', 488285, 489082, '+', 'C')
[pjenkins@nhc-bio02 ~]$ strainq.py -m 3 -i ND0622
ND0622 Lactococcus cremoris None Mesophilic starter, undefined NO 2022 A
Traceback (most recent call last):
  File "/srv/strainq/strainq.py", line 170, in <module>
    main()
  File "/srv/strainq/strainq.py", line 166, in main
    {1: list_strains, 2: find_gene, 3: report, 4: compare, 5: amr}[o["m"]](con, o)
  File "/srv/strainq/strainq.py", line 101, in report
    print(a["acc"], a["tech"], a["len_bp"], a["n_ctg"], a["n50"], a["gc"],
TypeError: 'NoneType' object is not subscriptable
[pjenkins@nhc-bio02 ~]$ strainq.py -m 4 -i ND0633,ND0622
['cat', 'gene', 'ND0633', 'ND0622']
('AMR', 'ant(6)-Ia', 0, 0)
('AMR', "aph(3')-IIIa", 0, 0)
('AMR', 'erm(B)', 0, 0)
('AMR', 'lnu(A)', 0, 0)
('AMR', 'tet(M)', 0, 0)
('AMR', 'tet(S)', 0, 0)
('AMR', 'tet(W)', 0, 0)
('BAC', 'helJ', 0, 0)
('BAC', 'lcnA', 0, 0)
('BAC', 'nisA', 0, 0)
('BAC', 'nisB', 0, 0)
('BAC', 'nisC', 0, 0)
('BAC', 'plnE', 0, 0)
('BAC', 'plnF', 0, 0)
('BAM', 'hdcA', 0, 0)
('BAM', 'tdcA', 0, 0)
('CAR', 'galK', 1, 0)
('CAR', 'lacE', 1, 0)
('CAR', 'lacF', 1, 0)
('CAR', 'lacG', 1, 0)
('CAR', 'lacS', 0, 0)
('CAR', 'lacZ', 0, 0)
('CIT', 'citD', 0, 0)
('CIT', 'citE', 0, 0)
('CIT', 'citF', 0, 0)
('CIT', 'citP', 0, 0)
('EPS', 'epsA', 0, 0)
('EPS', 'epsD', 0, 0)
('EPS', 'epsE', 0, 0)
('PHG', 'abiA', 0, 0)
('PHG', 'abiD1', 0, 0)
('PHG', 'abiK', 0, 0)
('PHG', 'cas9', 0, 0)
('PHG', 'hsdR', 1, 0)
('PHG', 'hsdS', 0, 0)
('PRB', 'bshA', 0, 0)
('PRB', 'mub', 0, 0)
('PRB', 'spaA', 0, 0)
('PRB', 'spaB', 0, 0)
('PRB', 'spaC', 0, 0)
('PRT', 'pepN', 1, 0)
('PRT', 'pepX', 0, 0)
('PRT', 'prtB', 0, 0)
('PRT', 'prtH', 0, 0)
('PRT', 'prtM', 1, 0)
('PRT', 'prtP', 1, 0)
('PRT', 'prtS', 0, 0)
('VIT', 'cbiK', 0, 0)
('VIT', 'cobA', 0, 0)
('VIT', 'folP', 1, 0)
[pjenkins@nhc-bio02 ~]$ exit
```

## strainq.py

[Open the file](inputs/strainq.py) · Python code, 6 KB

```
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
```

## strainq\_comments.xlsx

[Open the file](inputs/strainq_comments.xlsx) · Excel workbook, 8 KB

**Sheet: strainq comments**

| No. | Date | From | Group | Comment | Triage | Note (A. West) |
|---|---|---|---|---|---|---|
| 1 | 2025-11-04 | Joyce Chavez | Dairy Applications | I use this maybe twice a month and I can never remember which number is which. Is gene search -m 2 or -m 3? I keep a sticky note. Words would be better than numbers. | In |   |
| 2 | 2025-11-06 | Andrew Carter | Fermentation | strainq.py -h gives a Python error. The quick guide is from 2021 and doesn't have Propionibacterium in it. I shouldn't have to open a Word file to find out what -c does. | In |   |
| 3 | 2025-11-12 | Ama Munoz | Quality | Looking for tet(W). Linux says syntax error near unexpected token. Randy told me to put quotes round it, then aph(3')-IIIa wouldn't work with the same quotes. Can I just type tetW? | In | Same for all the bracketed names |
| 4 | 2025-11-13 | Joyce Chavez | Dairy Applications | Typed lacz, got the heading line and nothing under it. It has to be lacZ. I can't tell 'no strain has it' apart from 'you spelled it wrong'. Also no way to see which genes are in there. | In |   |
| 5 | 2025-11-19 | Tuan Hernandez | Phage Lab | Searched cas9 in thermophilus and built a plate from the list. It had stopped at 50 lines and didn't say so. There were more strains. And some strains are on two lines because they have two cas9 genes, so the line count isn't the strain count either. | In | Say how many found, and how many strains |
| 6 | 2025-11-20 | Alice Baker | Probiotics | What number is rhamnosus? I'd like to type the name. Most of my group still say Lactobacillus rhamnosus and Lactobacillus plantarum, so please take the old names too. | In | Old names are in the species table |
| 7 | 2025-12-02 | Shirley Webb | Strain Bank | Tube labels say ND-0427 style, the freezer sheet drops the zeros (ND427), people type nd0427. The program only takes ND0427 written exactly like that. If I get it wrong I get a blank screen, not even 'no such strain'. | In |   |
| 8 | 2025-12-03 | Ama Munoz | Quality | Put -x 90 for 90 percent identity and got no hits at all. It wants 0.9. Every other tool I use, and our SOP, says percent. Please show percent in the results too. | In | Percent in, percent out. If someone types 0.9 out of habit it should not quietly run at 0.9 % |
| 9 | 2025-12-09 | Andrew Carter | Fermentation | What are pid, pcov, nctg, stat Q, loc P? I worked out some of them. Genome length in bases is hard to read, Mb would do. | In | Meanings are in code\_list |
| 10 | 2025-12-11 | Alice Baker | Probiotics | erm(B) search in thermophilus didn't list ND0570, and I know it has it. Turns out retired strains are left out unless you use -z. Fine, but say so on the screen. | In | Keep them out by default. Say how many were left out and how to see them |
| 11 | 2025-12-16 | Patricia Jenkins | Regulatory | I send the output to a file and open it in Excel. With -o 2 any source with a comma in it (Raw milk, farm bulk tank) pushes the rest of the row over one column. With -o 1 the empty cells say None. | In | Wants to name an output file rather than use &gt; |
| 12 | 2025-12-17 | Patricia Jenkins | Regulatory | Safety screen on three strains for a customer letter: ND0645, ND0633, ND0622. One line came back, for ND0645. It took me until the next day to find out that ND0633 was clean and ND0622 has never been sequenced. Those are very different things in a letter. | In | Important. Show which strains were screened with nothing found and which have no genome. With a species, counts are enough for the clean ones |
| 13 | 2026-01-07 | Tuan Hernandez | Phage Lab | Compare prints every gene in the database. ND0061 against ND0454 is 50 lines and I want the 4 that differ. The full list is useful sometimes, so keep it available. | In |   |
| 14 | 2026-01-08 | Tuan Hernandez | Phage Lab | Compared ND0633 with ND0622 and 0622 came out as all zeros. It isn't missing everything, it just has no genome. | In | Same cause as the safety screen one |
| 15 | 2026-01-13 | Joyce Chavez | Dairy Applications | The lines wrap in my PuTTY window (80 wide) and I lose track of which row I'm on. Columns don't line up either. | In | Default tables should fit 80. Leave a way to get all the columns |
| 16 | 2026-01-14 | Shirley Webb | Strain Bank | Report on ND0622 gives a Python error about NoneType. I thought I had broken something. | In | Show the strain details and say there is no genome |
| 17 | 2026-01-15 | Andrew Carter | Fermentation | Could this be a web page? I'd never use the command line by choice. | Out | Separate project, asked for in next year's budget |
| 18 | 2026-01-21 | Tuan Hernandez | Phage Lab | Would like to search CRISPR spacers against our phage genomes. | Out | Needs new data in the database |
| 19 | 2026-01-22 | Shirley Webb | Strain Bank | Source for ND0337 should read Yogurt, commercial. It was typed in wrong. | Out | Shirley and I will fix in the database |
| 20 | 2026-01-30 | Randy Castro | IT | Jobs under svc-strain call this with the old options and other programs read the files they write. Those have to keep coming out the same to the byte. Server is Python 3.9 with nothing extra installed and I'd like to leave it that way. People run it as strainq.py, it's on the PATH. | In | Crontab and script attached to the ticket |

## strainq\_quick\_guide.docx

[Open the file](inputs/strainq_quick_guide.docx) · Word document, 38 KB

For strainq version 1.4. strainq looks up strains, genes and resistance hits in the Nordhem strain genome database.

#### Getting in

Open PuTTY, choose nhc-bio02, and log in with your network name and password. Type the commands below at the prompt and press Enter.

#### Modes

| **-m** | **What it does**     | **Options**                                |
|--------|----------------------|--------------------------------------------|
| 1      | List strains         | -t -q -n                                   |
| 2      | Find a gene          | -g (required) -t -x -c -n                  |
| 3      | Report on one strain | -i (required)                              |
| 4      | Compare strains      | -i with commas, no spaces (required) -x -c |
| 5      | AMR hits             | -t or -i, -x -c -n                         |

#### Options

| **Option** | **Meaning**                                |
|------------|--------------------------------------------|
| -t         | Species number, see below                  |
| -g         | Gene name, exact                           |
| -i         | Strain ID, exact                           |
| -q         | Word in the source                         |
| -x         | Minimum identity, 0 to 1 (0.9 if left out) |
| -c         | Minimum coverage, 0 to 1 (0.6 if left out) |
| -n         | Maximum rows (50 if left out)              |
| -o         | 0 screen, 1 tab, 2 comma                   |

#### Species numbers

| **No.** | **Species**                        |
|---------|------------------------------------|
| 1       | Lactococcus lactis subsp. lactis   |
| 2       | Lactococcus lactis subsp. cremoris |
| 3       | Streptococcus thermophilus         |
| 4       | Lactobacillus bulgaricus           |
| 5       | Lactobacillus helveticus           |
| 6       | Lactobacillus paracasei            |
| 7       | Lactobacillus rhamnosus            |
| 8       | Lactobacillus plantarum            |
| 9       | Bifidobacterium lactis             |

#### Examples

All L. helveticus strains

> strainq.py -m 1 -t 5

Strains with the PrtS proteinase

> strainq.py -m 2 -g prtS -t 3

Everything on ND0086

> strainq.py -m 3 -i ND0086

Two strains side by side, for Excel

> strainq.py -m 4 -i ND0061,ND0110 -o 2 \> compare.csv

## strains.db

[Open the file](inputs/strains.db) · SQLite database, 280 KB

**Table: species** (11 rows)

| code | abbr | name | old\_name |
|---|---|---|---|
| 1 | LLAC | Lactococcus lactis | Lactococcus lactis subsp. lactis |
| 2 | LCRE | Lactococcus cremoris | Lactococcus lactis subsp. cremoris |
| 3 | STHE | Streptococcus thermophilus | Streptococcus salivarius subsp. thermophilus |
| 4 | LBUL | Lactobacillus delbrueckii subsp. bulgaricus | Lactobacillus bulgaricus |
| 5 | LHEL | Lactobacillus helveticus |   |
| 6 | LPAC | Lacticaseibacillus paracasei | Lactobacillus paracasei |
| 7 | LRHA | Lacticaseibacillus rhamnosus | Lactobacillus rhamnosus |
| 8 | LPLA | Lactiplantibacillus plantarum | Lactobacillus plantarum |
| 9 | BLAC | Bifidobacterium animalis subsp. lactis | Bifidobacterium lactis |
| 10 | LMES | Leuconostoc mesenteroides |   |
| 11 | PFRE | Propionibacterium freudenreichii | Propionibacterium shermanii |

**Table: strains** (266 rows)

| strain\_id | sp\_code | alt\_name | source | country | year | status | dep\_date |
|---|---|---|---|---|---|---|---|
| ND0007 | 1 | M-2 | Cultured butter | DK | 1972 | A | 1988-12-23 |
| ND0010 | 6 |   | Raw milk cheese | US | 1973 | A | 1986-09-15 |
| ND0012 | 11 | T-89 | Swiss cheese | FR | 1972 | A | 1987-02-12 |
| ND0013 | 2 | Lot 30/1 | Gouda, farmhouse | NL | 1973 | R | 1988-07-25 |
| ND0014 | 2 | Lot 18/2 | Gouda, farmhouse | NL | 1973 | A | 1989-09-23 |
| ND0017 | 8 |   | Corn silage | FR | 1973 | A | 1985-05-28 |
| ND0021 | 1 | Vat 13/1 | Raw milk, farm bulk tank | US | 1974 | A | 1988-09-18 |
| ND0024 | 6 |   | Infant stool | NL | 1974 | Q | 1988-06-04 |
| ND0027 | 2 | PJ717 | Mesophilic starter, undefined | US | 1974 | A | 1990-08-15 |
| ND0028 | 6 | T-5 | Infant stool | US | 1976 | A | 1988-07-03 |
| ND0029 | 4 |   | Yogurt, commercial | CA | 1976 | A | 1989-05-06 |
| ND0031 | 1 | B-49 | Raw milk cheese | US | 1975 | A | 1985-03-17 |
| ND0032 | 5 | HC86 | Swiss cheese whey | NO | 1976 | R | 1989-08-11 |
| ND0035 | 4 | WS493 | Yogurt, household | BG | 1976 | A | 1987-01-08 |
| ND0037 | 9 | HC651 | Adult stool | US | 1976 | Q | 1986-01-08 |

… (251 more rows in the original file)

**Table: assembly** (255 rows)

| strain\_id | acc | tech | len\_bp | n\_ctg | n50 | gc | compl | contam | st |
|---|---|---|---|---|---|---|---|---|---|
| ND0007 | NDA02101.2 | ILL | 2558389 | 37 | 127917 | 35.4 | 99.1 | 0.1 | 231 |
| ND0010 | NDA02102.2 | ILL | 3072870 | 110 | 71820 | 46.5 | 99.1 | 0.7 | 241 |
| ND0012 | NDA02106.1 | ILL | 2661387 | 51 | 199941 | 67.5 | 99.5 | 0.8 | 13 |
| ND0013 | NDA02109.1 | ILL | 2553485 | 131 | 42299 | 35.7 | 99.3 | 0.7 | 158 |
| ND0014 | NDA02112.1 | ILL | 2572594 | 97 | 49958 | 35.8 | 98.9 | 0.3 | 189 |
| ND0017 | NDA02116.2 | ONT | 3287634 | 2 | 3248511 | 44.7 | 99.4 | 0.3 | 191 |
| ND0021 | NDA02120.1 | ILL | 2505995 | 114 | 43835 | 35.3 | 98.4 | 0.4 | 28 |
| ND0024 | NDA02124.1 | ILL | 3148399 | 100 | 53852 | 46.1 | 99.1 | 0.2 | 143 |
| ND0027 | NDA02125.1 | ILL | 2441195 | 164 | 25790 | 35.9 | 99.2 | 0.5 | 249 |
| ND0028 | NDA02128.1 | ILL | 3145445 | 59 | 97114 | 46.3 | 99.3 | 0.3 | 119 |
| ND0029 | NDA02129.1 | ILL | 1776705 | 122 | 40316 | 49.5 | 99.5 | 0.6 | 18 |
| ND0031 | NDA02132.1 | ILL | 2433148 | 30 | 219389 | 35.4 | 99.8 | 0.1 | 192 |
| ND0032 | NDA02135.1 | ILL | 2135519 | 161 | 20982 | 36.8 | 98.5 | 0.4 | 216 |
| ND0035 | NDA02138.1 | ILL | 1871804 | 167 | 23236 | 49.9 | 100 | 0.2 | 101 |
| ND0037 | NDA02141.1 | ILL | 1932162 | 45 | 146540 | 60.3 | 99.3 | 0.1 | 98 |

… (240 more rows in the original file)

**Table: genes** (50 rows)

| gene | cat | product | ref\_len |
|---|---|---|---|
| lacZ | CAR | Beta-galactosidase | 1026 |
| lacS | CAR | Lactose permease | 634 |
| lacG | CAR | 6-phospho-beta-galactosidase | 468 |
| lacE | CAR | PTS lactose-specific EIICB component | 568 |
| lacF | CAR | PTS lactose-specific EIIA component | 105 |
| galK | CAR | Galactokinase | 388 |
| citP | CIT | Citrate permease | 442 |
| citD | CIT | Citrate lyase acyl carrier protein | 97 |
| citE | CIT | Citrate lyase beta subunit | 302 |
| citF | CIT | Citrate lyase alpha subunit | 512 |
| prtP | PRT | Cell envelope proteinase PrtP | 1962 |
| prtM | PRT | Foldase PrtM | 299 |
| prtS | PRT | Cell envelope proteinase PrtS | 1585 |
| prtB | PRT | Cell envelope proteinase PrtB | 1946 |
| prtH | PRT | Cell envelope proteinase PrtH | 1849 |

… (35 more rows in the original file)

**Table: hits** (2,547 rows)

| hit\_id | strain\_id | gene | ctg | start | end | strand | pid | pcov | loc |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ND0007 | lacG | ctg016 | 3264 | 4667 | + | 0.9554 | 1 | P |
| 2 | ND0007 | lacE | ctg016 | 4762 | 6465 | + | 0.96 | 1 | P |
| 3 | ND0007 | lacF | ctg016 | 6720 | 7034 | + | 0.9761 | 1 | P |
| 4 | ND0007 | galK | ctg007 | 31057 | 32220 | - | 0.9345 | 1 | C |
| 5 | ND0007 | citD | ctg003 | 15304 | 15594 | + | 0.9777 | 1 | C |
| 6 | ND0007 | citE | ctg003 | 15817 | 16722 | + | 0.962 | 1 | C |
| 7 | ND0007 | citF | ctg003 | 16872 | 18407 | + | 0.8817 | 1 | C |
| 8 | ND0007 | prtP | ctg015 | 37098 | 42935 | - | 0.8643 | 0.992 | P |
| 9 | ND0007 | prtM | ctg015 | 36213 | 37076 | + | 0.9868 | 0.963 | P |
| 10 | ND0007 | pepN | ctg017 | 28649 | 31168 | + | 0.9876 | 0.993 | C |
| 11 | ND0007 | pepX | ctg009 | 60680 | 62968 | + | 0.9866 | 1 | C |
| 12 | ND0007 | nisA | ctg001 | 117141 | 117251 | + | 0.9648 | 0.649 | C |
| 13 | ND0007 | nisB | ctg001 | 117279 | 120257 | + | 0.9556 | 1 | C |
| 14 | ND0007 | nisC | ctg001 | 120481 | 121722 | + | 0.9551 | 1 | C |
| 15 | ND0007 | abiA | ctg016 | 8959 | 10842 | - | 0.9783 | 1 | P |

… (2,532 more rows in the original file)

**Table: code\_list** (18 rows)

| field | code | meaning |
|---|---|---|
| status | A | Active |
| status | Q | Quarantine, identity or purity check open |
| status | R | Retired, no longer used in products |
| loc | C | Chromosome |
| loc | P | Plasmid |
| cat | AMR | Antimicrobial resistance |
| cat | BAC | Bacteriocin |
| cat | BAM | Biogenic amine formation |
| cat | CAR | Lactose use |
| cat | CIT | Citrate use |
| cat | EPS | Exopolysaccharide |
| cat | PHG | Phage defence |
| cat | PRB | Host adhesion and bile tolerance |
| cat | PRT | Proteolysis |
| cat | VIT | Vitamin synthesis |

… (3 more rows in the original file)

## weekly\_safety\_screen.sh

[Open the file](inputs/weekly_safety_screen.sh) · shell script, 1 KB

```
#!/bin/bash
# weekly_safety_screen.sh   runs Mondays 06:00 from svc-strain crontab
# AMR hits by species for the QA share, plus a count of hits on plasmids
# R. Castro 2022-06, last change 2024-03-12 (added 11)
set -e
Q=${Q:-/srv/strainq/strainq.py}
OUT=${OUT:-/srv/share/qa/amr}
D=$(date +%Y%m%d)

: > "$OUT/plasmid_count_$D.txt"
for T in 1 2 3 4 5 6 7 8 9 10 11; do
    F="$OUT/amr_sp${T}_$D.tsv"
    python3 "$Q" -m 5 -t $T -x 0.8 -c 0.6 -n 0 -o 1 > "$F"
    # column 7 = loc
    N=$(tail -n +2 "$F" | awk -F'\t' '$7 == "P"' | wc -l)
    echo "species $T plasmid hits $N" >> "$OUT/plasmid_count_$D.txt"
done

# tet(W) in Bifidobacterium is tracked on its own
python3 "$Q" -m 2 -g 'tet(W)' -t 9 -x 0.9 -n 0 -o 1 > "$OUT/tetW_blac_$D.tsv"
```
