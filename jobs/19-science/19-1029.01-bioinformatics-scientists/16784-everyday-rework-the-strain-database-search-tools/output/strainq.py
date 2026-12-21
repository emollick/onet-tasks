#!/usr/bin/env python3
# strainq.py  - query the Nordhem strain genome database
# v2.0  2026-02
#
# 1.0  2019-05  first version (list, gene)
# 1.2  2020-02  strain report
# 1.4  2021-09  compare, AMR, csv out
# 1.5  2022-11  -z for retired strains; Leuconostoc moved to code 10
# 1.6  2024-03  Propionibacterium = code 11
# 2.0  2026-02  commands are words, names are forgiving, results explain
#               themselves (SD-2026-031). Old options unchanged.
#
# Two ways in:
#   strainq.py gene cas9 --species thermophilus     new, for people
#   strainq.py -m 2 -g cas9 -t 3 -n 0 -o 1          old, for jobs and scripts
#
# Any call with -m goes to the OLD OPTIONS section below. Other programs read
# what that section prints, so its standard output must not change. Leave it
# alone and make changes in the new commands.
#
# Python 3.9, standard library only. The database is opened read-only.

import csv
import difflib
import getopt
import os
import pathlib
import re
import sqlite3
import sys
import textwrap
from decimal import Decimal, InvalidOperation

VERSION = "2.0"
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "strains.db")
CONTACT = "straindata@nordhemcultures.com"

WIDTH = 79              # PuTTY windows are 80 wide
DEF_IDENTITY = "90"     # percent
DEF_COVERAGE = "60"     # percent
DEF_LIMIT = 50          # lines on the screen; files are never cut short


def connect(path):
    """Open the database read-only, so nothing here can change or create it."""
    if not os.path.isfile(path):
        raise sqlite3.OperationalError("no such file: %s" % path)
    con = sqlite3.connect(pathlib.Path(path).resolve().as_uri() + "?mode=ro",
                          uri=True)
    con.row_factory = sqlite3.Row
    return con


# ===========================================================================
# OLD OPTIONS (-m 1 to -m 5).  Standard output is the same as v1.6.
#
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
# ===========================================================================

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


def old_list(con, o):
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


def old_gene(con, o):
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


def old_report(con, o):
    s = con.execute("SELECT s.*, sp.name FROM strains s JOIN species sp "
                    "ON sp.code = s.sp_code WHERE s.strain_id = ?",
                    (o["i"],)).fetchone()
    if not s:
        return
    a = con.execute("SELECT * FROM assembly WHERE strain_id = ?",
                    (o["i"],)).fetchone()
    print(s["strain_id"], s["name"], s["alt_name"], s["source"],
          s["country"], s["year"], s["status"])
    if a is None:       # v1.6 stopped here too, with a Python error
        sys.exit("strainq.py: %s has no genome in the database" % o["i"])
    print(a["acc"], a["tech"], a["len_bp"], a["n_ctg"], a["n50"], a["gc"],
          a["compl"], a["contam"], a["st"])
    rows = con.execute("SELECT g.cat, h.gene, h.pid, h.pcov, h.ctg, h.start, "
                       "h.end, h.strand, h.loc FROM hits h "
                       "JOIN genes g ON g.gene = h.gene WHERE h.strain_id = ? "
                       "ORDER BY g.cat, h.gene, h.ctg, h.start",
                       (o["i"],)).fetchall()
    out(["cat", "gene", "pid", "pcov", "ctg", "start", "end", "str", "loc"],
        rows, o["o"])


def old_compare(con, o):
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


def old_amr(con, o):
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


OLD_MODES = {1: (old_list, "list"), 2: (old_gene, "gene"),
             3: (old_report, "report"), 4: (old_compare, "compare"),
             5: (old_amr, "amr")}
OLD_OPTS = "m:t:g:i:q:x:c:n:o:d:z"


def is_old_call(argv):
    """True if the call uses -m. Also true for a broken old-style call."""
    if not argv or not argv[0].startswith("-") or argv[0].startswith("--"):
        return False
    try:
        return any(k == "-m" for k, _ in getopt.getopt(argv, OLD_OPTS)[0])
    except getopt.GetoptError:
        return (any(a.startswith("-m") for a in argv)
                and not {"-h", "--help", "-help"} & set(argv))


def old_main(argv):
    try:
        opts, _ = getopt.getopt(argv, OLD_OPTS)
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
        if o["t"]:
            int(o["t"])
    except (getopt.GetoptError, ValueError) as e:
        sys.exit("strainq.py: %s\nSee: strainq.py help old" % e)
    if o["m"] not in OLD_MODES:
        sys.exit("strainq.py: there is no -m %s\nSee: strainq.py help old"
                 % o["m"])
    if o["m"] == 4 and o["i"] is None:
        sys.exit("strainq.py: -m 4 needs -i\nSee: strainq.py help old")
    func, word = OLD_MODES[o["m"]]
    func(connect(o["d"]), o)
    # A person at a terminal gets a pointer. Jobs do not: cron would mail it.
    if sys.stdout.isatty() and sys.stderr.isatty():
        sys.stdout.flush()
        print("\n(Old-style command. The new one also tells you about lines cut "
              "off, retired\nstrains and strains with no genome.  See: "
              "strainq.py help %s)" % word, file=sys.stderr)


# ===========================================================================
# NEW COMMANDS: help
# ===========================================================================

HELP = {
    "": """\
strainq %s - look things up in the Nordhem strain genome database

Type strainq.py and then one of these words:

  list       strains, by species or source
  gene       which strains have a gene
  amr        antimicrobial resistance screen, by strain or species
  compare    two or more strains side by side, showing the genes that differ
  report     everything on one strain
  genes      the gene names you can search for
  species    the species names you can use

Examples:
  strainq.py gene cas9 --species thermophilus
  strainq.py amr ND0645 ND0633 ND0622
  strainq.py list --species rhamnosus --out rhamnosus.csv

Help on one command:  strainq.py help gene
Old -m options:       strainq.py help old
Questions:            %s""" % (VERSION, CONTACT),

    "list": """\
strainq.py list     strains, by species or source

  strainq.py list --species rhamnosus
  strainq.py list --species thermophilus --source mozzarella

  --species NAME    one species. See: strainq.py species
  --source WORD     a word in the source, such as cheddar or raw milk
  --retired         include retired strains (left out if you don't ask)
  --limit N         lines to show, 50 if left out. --limit all shows all
  --wide            all columns. Too wide for an 80-column window
  --out FILE.csv    save all lines and columns to a file for Excel

Columns: Genome is the length in Mb, "none" if the strain has no genome.
With --wide or --out: Contigs = pieces the genome is in. N50 = half the genome
is in contigs this long or longer. GC = G+C content. ST = sequence type.""",

    "gene": """\
strainq.py gene NAME     which strains have a gene

  strainq.py gene lacZ --species freudenreichii
  strainq.py gene tetW --identity 95

Capitals, brackets and dashes don't matter: type tetW for tet(W).
For the gene names, type: strainq.py genes

  --species NAME    one species. See: strainq.py species
  --identity N      lowest identity in percent, 90 if left out
  --coverage N      lowest coverage in percent, 60 if left out
  --retired         include retired strains (left out if you don't ask)
  --limit N         lines to show, 50 if left out. --limit all shows all
  --wide            all columns. Too wide for an 80-column window
  --out FILE.csv    save all lines and columns to a file for Excel

Columns: Identity = how closely the strain's gene matches the reference gene.
Coverage = how much of the reference gene was found. Contig = the piece of the
genome it is on. Location = chromosome or plasmid.""",

    "amr": """\
strainq.py amr     antimicrobial resistance (AMR) screen

  strainq.py amr ND0645 ND0633 ND0622
  strainq.py amr --species thermophilus

Name the strains and you get a result for each one: genes found, nothing
found, or not screened because there is no genome. With a species you get the
hits, a count of strains with nothing found, and any strains with no genome.

  --species NAME    one species. See: strainq.py species
  --identity N      lowest identity in percent, 90 if left out
  --coverage N      lowest coverage in percent, 60 if left out
  --retired         include retired strains (left out if you don't ask)
  --limit N         lines to show, 50 if left out. --limit all shows all
  --wide            all columns. Too wide for an 80-column window
  --out FILE.csv    save to a file for Excel, with a line for every strain

Columns: the same as for gene. See: strainq.py help gene""",

    "compare": """\
strainq.py compare STRAIN STRAIN ...     strains side by side

  strainq.py compare ND0061 ND0454
  strainq.py compare ND0110 ND0325 ND0433 ND0553 --all

Shows the genes that differ between the strains.

  --all             every gene, not only the ones that differ
  --identity N      lowest identity in percent, 90 if left out
  --coverage N      lowest coverage in percent, 60 if left out
  --out FILE.csv    save to a file for Excel

yes   the gene is there
weak  there is a match, but below the cutoffs. Counts as no
no    no match
A strain with no genome can't be compared, and the result says so.
Retired strains can be compared too.""",

    "report": """\
strainq.py report STRAIN     everything on one strain

  strainq.py report ND0633

ND0633, nd0633, ND-0633 and ND633 all work.

  --wide            all columns. Too wide for an 80-column window
  --out FILE.csv    save the gene table to a file for Excel

The gene table has every match on record. Those marked "weak" are below the
usual cutoffs (90% identity, 60% coverage), so gene, amr and compare do not
count them.
N50 = half the genome is in contigs this long or longer.""",

    "genes": """\
strainq.py genes [WORD]     the gene names you can search for

  strainq.py genes             all of them, by group
  strainq.py genes nisin       only those with this word in the name,
                               the description or the group""",

    "species": """\
strainq.py species     the species names you can use

After --species you can type any of these:
  rhamnosus                       the last word, if only one species has it
  L. rhamnosus
  Lacticaseibacillus rhamnosus    the full name
  Lactobacillus rhamnosus         the old name
  7                               the old number""",

    "old": """\
The old options give the same output as before. Scripts can go on using them.

  Old            New
  -m 1           strainq.py list
  -m 2 -g cas9   strainq.py gene cas9
  -m 3 -i ID     strainq.py report ID
  -m 4 -i A,B    strainq.py compare A B --all
  -m 5 -i A,B    strainq.py amr A B
  -t 3           --species thermophilus   (a number works too)
  -q word        --source word
  -x 0.9         --identity 90            percent, not a fraction
  -c 0.6         --coverage 60            percent, not a fraction
  -n 0           --limit all
  -z             --retired
  -o 2 > x.csv   --out x.csv              (x.tsv for tabs)
  -d FILE        --db FILE                another copy of the database

Don't mix them: a command with -m takes only old options.""",
}

# Options each command takes
FLAGS = ("retired", "wide", "all", "help")
TAKES = {
    "list": ("species", "source", "retired", "limit", "wide", "out"),
    "gene": ("species", "identity", "coverage", "retired", "limit", "wide",
             "out"),
    "amr": ("species", "identity", "coverage", "retired", "limit", "wide",
            "out"),
    "compare": ("identity", "coverage", "all", "out"),
    "report": ("wide", "out"),
    "genes": (),
    "species": (),
}
OLD_LETTERS = {
    "t": "use --species", "q": "use --source",
    "x": "use --identity, in percent", "c": "use --coverage, in percent",
    "n": "use --limit", "z": "use --retired",
    "o": "use --out with a file name, such as --out result.csv",
    "g": "just type the gene name", "i": "just type the strain",
    "d": "use --db", "m": "leave it out, the word replaces it",
}


class Problem(Exception):
    """Something the user can put right. Shown as plain text."""


# ===========================================================================
# NEW COMMANDS: understanding what was typed
# ===========================================================================

def parse(cmd, argv):
    """Split the words after the command into names and options."""
    names, opts = [], {}
    i = 0
    while i < len(argv):
        # Word turns -- into a long dash, so take that too
        word = re.sub("^[–—]", "--", argv[i])
        i += 1
        if not word.startswith("-") or word == "-":
            names.append(word)
            continue
        key, eq, value = word.lstrip("-").partition("=")
        key = key.lower()
        if key in ("h", "?"):
            key = "help"
        if key not in TAKES[cmd] + ("help", "db"):
            raise Problem(unknown_option(cmd, word.partition("=")[0], key))
        if key in FLAGS:
            opts[key] = True
            continue
        if eq:
            values = [value] if value else []
        else:
            values = []
            many = key in ("species", "source")
            while i < len(argv) and (many or not values):
                if re.match("[-–—][^0-9]", argv[i]):
                    break
                values.append(argv[i])
                i += 1
        if not values:
            raise Problem("%s needs something after it.\nSee: strainq.py "
                          "help %s" % ("--" + key, cmd))
        opts[key] = values if key in ("species", "source") else values[0]
    return names, opts


def unknown_option(cmd, typed, key):
    see = "\nSee: strainq.py help %s" % cmd
    if key in OLD_LETTERS:
        return ("%s is one of the old options. With %s, %s.%s"
                % (typed, cmd, OLD_LETTERS[key], see))
    if key == "all" and "limit" in TAKES[cmd]:
        return "To see every line, use --limit all." + see
    if key in {k for v in TAKES.values() for k in v}:
        return "%s can't be used with %s.%s" % (typed, cmd, see)
    near = difflib.get_close_matches(key, TAKES[cmd], 1)
    if near:
        return "There is no option %s. Did you mean --%s?%s" % (typed, near[0],
                                                                see)
    return "There is no option %s.%s" % (typed, see)


def percent(opts, key, default):
    """Read a cutoff in percent. Returns (fraction for SQL, text to show)."""
    typed = opts.get(key, default)
    try:
        v = Decimal(typed.strip().rstrip("%").strip())
        if not v.is_finite():
            raise InvalidOperation
    except InvalidOperation:
        raise Problem("--%s needs a number in percent, such as --%s %s. "
                      "You typed %s." % (key, key, default, typed))
    if 0 < v <= 1:
        raise Problem("--%s is in percent, so %s would mean %s%%. Nothing was "
                      "searched.\nFor %s%%, type: --%s %s"
                      % ((key, typed, plain(v)) + (plain(v * 100),)
                         + (key, plain(v * 100))))
    if v < 0 or v > 100:
        raise Problem("--%s must be between 0 and 100. You typed %s."
                      % (key, typed))
    # Decimal, so that 89.97 gives exactly the same cutoff as 0.8997 did
    return float(v / 100), plain(v) + "%"


def plain(d):
    s = format(d, "f")
    return s.rstrip("0").rstrip(".") if "." in s else s


def line_limit(opts):
    """Number of lines to show, None for all."""
    typed = opts.get("limit")
    if typed is None:
        return None if "out" in opts else DEF_LIMIT
    if typed.lower() in ("all", "0"):
        return None
    if not re.fullmatch("[0-9]+", typed):
        raise Problem("--limit needs a whole number, or the word all. "
                      "You typed %s." % typed)
    return int(typed)


def out_file(opts):
    """Check the --out name before doing any work. Returns path or None."""
    if "out" not in opts:
        return None
    path = os.path.expanduser(opts["out"])
    ext = os.path.splitext(path)[1].lower()
    if ext not in (".csv", ".tsv", ".txt"):
        tip = ("" if ext else " For example: --out %s.csv"
               % (os.path.basename(path) or "result"))
        raise Problem("The file name after --out must end in .csv (opens in "
                      "Excel), or .tsv or .txt\nfor tabs. You typed %s.%s"
                      % (opts["out"], tip))
    return path


def squash(s):
    """tet(W), TetW and tet-w are all the same gene to us."""
    return re.sub("[^a-z0-9]", "", s.lower())


def find_gene_name(con, names):
    genes = con.execute("SELECT gene, cat, product FROM genes "
                        "ORDER BY gene").fetchall()
    typed = " ".join(names)
    for g in genes:
        if g["gene"] == typed:
            return g
    key = squash(typed)
    same = [g for g in genes if squash(g["gene"]) == key]
    if len(same) == 1:
        return same[0]
    if not same and len(names) > 1:
        if match_species(con, " ".join(names[1:])):
            raise Problem("To search one species, put --species before its "
                          "name:\n  strainq.py gene %s --species %s"
                          % (names[0], " ".join(names[1:])))
        raise Problem("Search for one gene at a time. You typed: %s" % typed)
    close = same
    if not close and len(key) > 1:
        close = [g for g in genes if squash(g["gene"]).startswith(key)
                 or (len(key) > 3 and key in squash(g["product"] or ""))]
    if not close:
        near = difflib.get_close_matches(key, [squash(g["gene"])
                                               for g in genes], 4, 0.6)
        close = [g for g in genes if squash(g["gene"]) in near]
    msg = "There is no gene called %s in the database. Nothing was searched."
    if close:
        msg += "\nDid you mean one of these?\n" + "\n".join(
            "  %-13s %s" % (g["gene"], g["product"]) for g in close)
    msg += "\nTo see all the gene names, type: strainq.py genes"
    raise Problem(msg % typed)


def name_words(s):
    return [w for w in re.split("[^a-z0-9]+", (s or "").lower())
            if w and w not in ("subsp", "ssp", "sp", "spp")]


def match_species(con, text):
    """Species that fit what was typed: number, code, new name or old name."""
    table = con.execute("SELECT * FROM species ORDER BY code").fetchall()
    text = text.strip()
    if re.fullmatch("[0-9]+", text):
        return [s for s in table if s["code"] == int(text)]
    hit = [s for s in table if s["abbr"].lower() == text.lower()]
    if hit:
        return hit
    typed = name_words(text)
    if not typed or max(len(w) for w in typed) < 3:
        return []

    def whole(name):    # "L. lactis" is all of "Lactococcus lactis"
        return (len(name) == len(typed) and name[0].startswith(typed[0])
                and name[1:] == typed[1:])

    def part(name):     # typed words start words of the name, in order
        rest = iter(name)
        return all(any(n.startswith(t) for n in rest) for t in typed)

    for test in (whole, part):
        hit = [s for s in table if any(
            n and test(n) for n in (name_words(s["name"]),
                                    name_words(s["old_name"])))]
        if hit:
            return hit
    return []


def get_species(con, opts, names):
    """Turn the words after --species into one species row, or None.

    Names can be more than one word without quotes, so take as many words as
    still make a species. Any left over go back to the names.
    """
    if "species" not in opts:
        return None
    words = opts["species"]
    found, used = [], 0
    for used in range(len(words), 0, -1):
        found = match_species(con, " ".join(words[:used]))
        if found:
            break
    if len(found) == 1:
        names[:0] = words[used:]
        return found[0]
    if found:
        raise Problem("%s fits more than one species. Type more of the name, "
                      "or the number:\n%s" % (
                          " ".join(words[:used]), species_lines(found)))
    raise Problem("There is no species called %s in the database. "
                  "These are the ones there are:\n%s" % (
                      " ".join(words), species_lines(
                          con.execute("SELECT * FROM species ORDER BY code"))))


def species_lines(rows):
    lines = []
    for s in rows:
        lines.append("  %2d  %s" % (s["code"], s["name"]))
        if s["old_name"]:
            lines.append("      was %s" % s["old_name"])
    return "\n".join(lines)


def get_strains(con, names):
    """Read strain IDs however they are written. Stops if any is unknown."""
    text = re.sub(r"(?i)\bND[\s_-]+(?=[0-9])", "ND", " ".join(names))
    ids, bad = [], []
    for word in re.split(r"[\s,;]+", text.strip(" ,;")):
        m = re.fullmatch("(?i)(?:ND)?([0-9]+)", word)
        sid = "ND%04d" % int(m.group(1)) if m else None
        if sid and con.execute("SELECT 1 FROM strains WHERE strain_id = ?",
                               (sid,)).fetchone():
            if sid not in ids:
                ids.append(sid)
        else:
            bad.append(sid or word)
    if bad:
        msg = "\n".join("There is no strain %s in the database." % b
                        for b in bad)
        if any(not b.startswith("ND") for b in bad):
            msg += "\nStrain IDs look like ND0427."
        if ids:
            msg += "\nNothing was run for the others. Correct it and try again."
        raise Problem(msg)
    return ids


def need_no_names(con, cmd, names):
    if not names:
        return
    typed = " ".join(names)
    if cmd == "list" and match_species(con, typed):
        raise Problem("To list one species, put --species before its name:\n"
                      "  strainq.py list --species %s" % typed)
    if cmd == "list" and re.match("(?i)nd[ -]?[0-9]", typed):
        raise Problem("To look up one strain, type: strainq.py report %s"
                      % typed)
    raise Problem("I don't know what to do with: %s\nSee: strainq.py help %s"
                  % (typed, cmd))


# ===========================================================================
# NEW COMMANDS: showing results
#
# A result line is a dict. Its keys are the column headings used in files and
# with --wide. SCREEN has the shorter form used in the ordinary tables.
# ===========================================================================

SCREEN = {
    "Identity (%)": ("Identity", "%s%%"),
    "Coverage (%)": ("Coverage", "%s%%"),
    "Genome (Mb)": ("Genome", "%s Mb"),
}
RIGHT = {"Identity (%)", "Coverage (%)", "Genome (Mb)", "Genome (bp)",
         "Contigs", "N50 (bp)", "GC (%)", "ST", "Start", "End", "No.",
         "Year", "Strains", "Retired"}
HIT_COLS = ["Strain", "Species", "Status", "Gene", "Identity (%)",
            "Coverage (%)", "Location", "Contig", "Start", "End", "Strand"]
HIT_SQL = ("SELECT h.*, s.status, s.sp_code, sp.name, g.cat, g.product "
           "FROM hits h JOIN strains s ON s.strain_id = h.strain_id "
           "JOIN species sp ON sp.code = s.sp_code "
           "JOIN genes g ON g.gene = h.gene ")


def meanings(con, field):
    """Code -> meaning, from code_list."""
    return dict(con.execute("SELECT code, meaning FROM code_list "
                            "WHERE field = ?", (field,)).fetchall())


def word_for(codes, code):
    """'Quarantine, identity or purity check open' -> 'Quarantine'"""
    return (codes.get(code) or str(code)).split(",")[0]


def short(name):
    """Lactococcus lactis -> L. lactis (subspecies: the last word)"""
    w = name.split()
    return "%s. %s" % (w[0][0], w[-1])


def hit_line(h, status, loc):
    # Identity is stored to 4 places and coverage to 3. Show all of them:
    # 89.99 rounded to 90.0 would look as if it should have been listed.
    return {"Strain": h["strain_id"], "Species": h["name"],
            "Status": word_for(status, h["status"]), "Gene": h["gene"],
            "Product": h["product"],
            "Identity (%)": "%.2f" % (h["pid"] * 100),
            "Coverage (%)": "%.1f" % (h["pcov"] * 100),
            "Location": word_for(loc, h["loc"]), "Contig": h["ctg"],
            "Start": h["start"], "End": h["end"], "Strand": h["strand"]}


def table(cols, rows, wide=False, indent=""):
    """Lines of an aligned table, heading first, that fits the window."""
    head, body = [], [[] for _ in rows]
    for c in cols:
        title, form = (c, "%s") if wide else SCREEN.get(c, (c, "%s"))
        head.append(title)
        for line, r in zip(body, rows):
            v = r.get(c)
            v = "" if v is None else v
            if c == "Species" and not wide:
                v = short(v)
            if c == "Genome (Mb)" and v == "":
                line.append("none")
            else:
                line.append(form % v if v != "" else "")
    size = [max([len(head[i])] + [len(b[i]) for b in body])
            for i in range(len(cols))]
    gap = 2
    if not wide:
        def total():
            return len(indent) + sum(size) + gap * (len(size) - 1)
        if total() > WIDTH:
            gap = 1
        if total() > WIDTH and "Source" in cols:    # cut only as a last resort
            k = cols.index("Source")
            size[k] = max(12, size[k] - (total() - WIDTH))
            for b in body:
                if len(b[k]) > size[k]:
                    b[k] = b[k][:size[k] - 3] + "..."
    lines = []
    for b in [head] + body:
        lines.append((indent + (" " * gap).join(
            v.rjust(n) if c in RIGHT else v.ljust(n)
            for c, v, n in zip(cols, b, size))).rstrip())
    return lines


def say(label, text):
    """One labelled line of the summary, wrapped."""
    print(textwrap.fill(text, WIDTH, initial_indent="%-14s " % (label + ":"),
                        subsequent_indent=" " * 15, break_on_hyphens=False,
                        break_long_words=False))


def title(text):
    print(textwrap.fill(text, WIDTH, break_on_hyphens=False))


def count(n, thing):
    return "%d %s%s" % (n, thing, "" if n == 1 else "s")


def save(path, cols, rows):
    """Write rows to a file that Excel opens with everything in its column."""
    text = [["" if r.get(c) is None else r[c] for c in cols] for r in rows]
    # Excel needs a mark at the front to read accents. Leave it off otherwise.
    ascii_only = all(str(v).isascii() for r in text for v in r)
    csv_file = path.lower().endswith(".csv")
    try:
        with open(path, "w", newline="", encoding="utf-8"
                  if ascii_only or not csv_file else "utf-8-sig") as f:
            w = csv.writer(f, delimiter="," if csv_file else "\t",
                           lineterminator="\n")
            w.writerow(cols)
            w.writerows(text)
    except OSError as e:
        raise Problem("Could not write %s: %s." % (path, e.strerror))
    say("Saved", "%s, %s under the headings"
        % (path, count(len(rows), "line")))


def status_note(con, lines):
    for m in meanings(con, "status").values():
        w, comma, rest = m.partition(",")
        if w != "Active" and comma and any(r.get("Status") == w
                                           for r in lines):
            say(w, rest.strip())


class Scope:
    """The strains a search covers, and the ones it can't or doesn't."""

    def __init__(self, con, species, ids, with_retired):
        q = ("SELECT s.strain_id, s.status, sp.name, a.strain_id AS genome "
             "FROM strains s JOIN species sp ON sp.code = s.sp_code "
             "LEFT JOIN assembly a ON a.strain_id = s.strain_id")
        p = []
        if species:
            q += " WHERE s.sp_code = ?"
            p = [species["code"]]
        elif ids:
            q += " WHERE s.strain_id IN (%s)" % ",".join("?" * len(ids))
            p = ids
        self.info = {r["strain_id"]: r for r in
                     con.execute(q + " ORDER BY s.strain_id", p)}
        self.retired = [i for i, r in self.info.items()
                        if r["status"] == "R" and not with_retired]
        left = [i for i in self.info if i not in self.retired]
        self.no_genome = [i for i in left if not self.info[i]["genome"]]
        self.searched = [i for i in left if self.info[i]["genome"]]


def split_hits(hits, scope, identity, coverage):
    """Sort hits into shown, too weak, and in strains left out as retired."""
    good, weak, retired = [], [], []
    for h in hits:
        ok = h["pid"] >= identity and h["pcov"] >= coverage
        if h["strain_id"] in scope.retired:
            if ok:
                retired.append(h)
        elif h["strain_id"] in scope.info:
            (good if ok else weak).append(h)
    return good, weak, retired


def strains_in(hits):
    return len({h["strain_id"] for h in hits})


def cutoff_line(con, identity, id_text, coverage, cov_text):
    title("Cutoffs: identity %s or more, coverage %s or more"
          % (id_text, cov_text))
    low = con.execute("SELECT min(pid), min(pcov) FROM hits").fetchone()
    if low[0] is not None and (identity < low[0] or coverage < low[1]):
        title("(The weakest matches in the database are %.2f%% identity and "
              "%.1f%% coverage. Anything weaker was never recorded.)"
              % (low[0] * 100, low[1] * 100))


def notes_on_weak(weak, identity, coverage):
    if not weak:
        return
    ids = sorted({h["strain_id"] for h in weak})
    need = []
    if min(h["pid"] for h in weak) < identity:
        need.append("--identity %d" % int(min(h["pid"] for h in weak) * 100))
    if min(h["pcov"] for h in weak) < coverage:
        need.append("--coverage %d" % int(min(h["pcov"] for h in weak) * 100))
    say("Weaker", "%s below the cutoffs, not listed, in %s%s. To see %s, "
        "use: %s" % ("1 match" if len(weak) == 1
                     else "%d matches" % len(weak),
                     count(len(ids), "strain"),
                     ": " + ", ".join(ids) if len(ids) <= 10 else "",
                     "it" if len(weak) == 1 else "them", " ".join(need)))


def notes_on_scope(scope, retired_hits, what, verb):
    if scope.no_genome:
        say("No genome", "%s NOT %s: %s" % (
            count(len(scope.no_genome), "strain"), verb,
            ", ".join(scope.no_genome)))
    if scope.retired:
        n = strains_in(retired_hits)
        say("Retired", "%s left out, %s with %s. To include %s, add: --retired"
            % (count(len(scope.retired), "strain"), n or "none", what,
               "it" if len(scope.retired) == 1 else "them"))


def shown_note(lines, shown, what):
    """Say so, loudly, when the list has been cut short."""
    if len(shown) < len(lines):
        some, every = (len({r["Strain"] for r in x}) for x in (shown, lines))
        say("CUT SHORT", "this is only the first %d of %d %ss%s. For the whole "
            "list, add: --limit all" % (
                len(shown), len(lines), what, "" if what == "strain"
                else " (%d of %d strains)" % (some, every)))


# ===========================================================================
# NEW COMMANDS: the commands
# ===========================================================================

def cmd_list(con, names, opts):
    sp = get_species(con, opts, names)
    need_no_names(con, "list", names)
    limit, path = line_limit(opts), out_file(opts)
    status = meanings(con, "status")
    source = " ".join(opts.get("source", []))
    q = ("SELECT s.*, sp.name, a.len_bp, a.n_ctg, a.n50, a.gc, a.st "
         "FROM strains s JOIN species sp ON sp.code = s.sp_code "
         "LEFT JOIN assembly a ON a.strain_id = s.strain_id "
         "WHERE (? IS NULL OR s.sp_code = ?) "
         "AND (? = '' OR instr(lower(s.source), lower(?))) "
         "ORDER BY s.strain_id")
    code = sp["code"] if sp else None
    found = con.execute(q, (code, code, source, source)).fetchall()
    if not found and source:
        every = [r[0] for r in con.execute(
            "SELECT DISTINCT source FROM strains WHERE source IS NOT NULL "
            "ORDER BY source")]
        if not any(source.lower() in s.lower() for s in every):
            raise Problem("No source has \"%s\" in it. The sources are:\n%s"
                          % (source, "\n".join("  " + s for s in every)))
    keep = [r for r in found if "retired" in opts or r["status"] != "R"]
    rows = [{"Strain": r["strain_id"], "Species": r["name"],
             "Other name": r["alt_name"], "Source": r["source"],
             "Country": r["country"], "Year": r["year"],
             "Status": word_for(status, r["status"]),
             "Genome (Mb)": None if r["len_bp"] is None
             else "%.2f" % (r["len_bp"] / 1e6),
             "Genome (bp)": r["len_bp"], "Contigs": r["n_ctg"],
             "N50 (bp)": r["n50"], "GC (%)": r["gc"], "ST": r["st"]}
            for r in keep]
    shown = rows[:limit]

    title("Strains: %s%s" % (sp["name"] if sp else "all species",
                             ", source has \"%s\"" % source if source else ""))
    print()
    every_col = ["Strain", "Species", "Other name", "Source", "Country",
                 "Year", "Status", "Genome (Mb)", "Genome (bp)", "Contigs",
                 "N50 (bp)", "GC (%)", "ST"]
    wide = "wide" in opts
    if wide:
        cols = every_col
    elif sp:            # species is in the title, so there is room for more
        cols = ["Strain", "Other name", "Source", "Year", "Status",
                "Genome (Mb)"]
    else:
        cols = ["Strain", "Species", "Source", "Status", "Genome (Mb)"]
    if shown and not path:
        print("\n".join(table(cols, shown, wide)), end="\n\n")
    say("Found", count(len(rows), "strain"))
    shown_note(rows, shown, "strain")
    none = [r["Strain"] for r in rows if r["Genome (bp)"] is None]
    if none:
        say("No genome", "%s: %s" % (count(len(none), "strain"),
                                     ", ".join(none)))
    gone = len(found) - len(keep)
    if gone:
        say("Retired", "%s left out. To include %s, add: --retired"
            % (count(gone, "strain"), "it" if gone == 1 else "them"))
    if path:
        save(path, every_col, shown)
    else:
        status_note(con, shown)
        if shown and not wide:
            say("More columns", "add --wide, or save to a file with "
                "--out FILE.csv")


def cmd_gene(con, names, opts):
    sp = get_species(con, opts, names)
    if not names:
        raise Problem("Which gene? For example: strainq.py gene cas9\n"
                      "To see all the gene names, type: strainq.py genes")
    gene = find_gene_name(con, names)
    identity, id_text = percent(opts, "identity", DEF_IDENTITY)
    coverage, cov_text = percent(opts, "coverage", DEF_COVERAGE)
    limit, path = line_limit(opts), out_file(opts)
    scope = Scope(con, sp, None, "retired" in opts)
    hits = con.execute(HIT_SQL + "WHERE h.gene = ? "
                       "ORDER BY h.strain_id, h.ctg, h.start",
                       (gene["gene"],)).fetchall()
    good, weak, retired = split_hits(hits, scope, identity, coverage)
    status, loc = meanings(con, "status"), meanings(con, "loc")
    lines = [hit_line(h, status, loc) for h in good]
    shown = lines[:limit]

    title("%s (%s) in %s" % (gene["gene"], gene["product"],
                             sp["name"] if sp else "all species"))
    cutoff_line(con, identity, id_text, coverage, cov_text)
    print()
    wide = "wide" in opts
    if shown and not path:
        cols = HIT_COLS if wide else ["Strain", "Species", "Identity (%)",
                                      "Coverage (%)", "Location", "Contig",
                                      "Status"]
        print("\n".join(table(cols, shown, wide)), end="\n\n")
    n = strains_in(good)
    if good:
        say("Found", "%s in %s%s" % (
            count(len(good), "hit"), count(n, "strain"),
            ". Some strains have more than one copy, one line for each"
            if n < len(good) else ""))
    else:
        say("Found", "nothing. No strain searched has %s at these cutoffs"
            % gene["gene"])
    shown_note(lines, shown, "hit")
    say("Searched", "%s with a genome" % count(len(scope.searched), "strain"))
    notes_on_scope(scope, retired, "this gene", "searched")
    notes_on_weak(weak, identity, coverage)
    if path:
        save(path, HIT_COLS, shown)
    else:
        status_note(con, shown)


def cmd_amr(con, names, opts):
    sp = get_species(con, opts, names)
    if sp and names:
        raise Problem("Give strains or a species, not both. You typed %s and "
                      "--species %s." % (" ".join(names), sp["name"]))
    if names and match_species(con, " ".join(names)) \
            and not re.search("[0-9]", names[0]):
        raise Problem("To screen one species, put --species before its name:\n"
                      "  strainq.py amr --species %s" % " ".join(names))
    ids = get_strains(con, names) if names else None
    identity, id_text = percent(opts, "identity", DEF_IDENTITY)
    coverage, cov_text = percent(opts, "coverage", DEF_COVERAGE)
    limit, path = line_limit(opts), out_file(opts)
    scope = Scope(con, sp, ids, "retired" in opts)
    hits = con.execute(HIT_SQL + "WHERE g.cat = 'AMR' ORDER BY h.strain_id, "
                       "h.gene, h.ctg, h.start").fetchall()
    good, weak, retired = split_hits(hits, scope, identity, coverage)
    status, loc = meanings(con, "status"), meanings(con, "loc")
    lines = [dict(hit_line(h, status, loc), Result="AMR gene found")
             for h in good]
    shown = lines[:limit]
    panel = [r[0] for r in con.execute("SELECT gene FROM genes WHERE "
                                       "cat = 'AMR' ORDER BY gene")]

    def result(i):
        """What to say about one strain."""
        if i in scope.retired:
            return "NOT SCREENED, retired. To include it, add: --retired"
        if i in scope.no_genome:
            return "NOT SCREENED, no genome in the database"
        n = sum(h["strain_id"] == i for h in good)
        if n:
            return count(n, "AMR hit") + " found"
        below = ["%s %.2f%%" % (h["gene"], h["pid"] * 100)
                 for h in weak if h["strain_id"] == i]
        if below:
            return "Screened, nothing above the cutoffs (weaker: %s)" \
                % ", ".join(below)
        return "Screened, nothing found"

    title("AMR screen: %s" % (sp["name"] if sp else count(len(ids), "strain")
                              if ids else "all species"))
    cutoff_line(con, identity, id_text, coverage, cov_text)
    title("Looks for %s: %s" % (count(len(panel), "gene"), ", ".join(panel)))
    print()
    if ids:
        for i in ids:
            print(textwrap.fill(result(i), WIDTH, initial_indent=i + "  ",
                                subsequent_indent=" " * 8))
        print()
    wide = "wide" in opts
    if shown and not path:
        cols = HIT_COLS if wide else ["Strain", "Species", "Gene",
                                      "Identity (%)", "Coverage (%)",
                                      "Location", "Status"]
        if sp and not wide:
            cols.remove("Species")
        print("\n".join(table(cols, shown, wide)), end="\n\n")
    n = strains_in(good)
    if not ids:
        say("Screened", "%s with a genome" % count(len(scope.searched),
                                                   "strain"))
        say("Found", "%s in %s" % (count(len(good), "hit"),
                                   count(n, "strain")) if good else "no hits")
    shown_note(lines, shown, "hit")
    if not ids:
        say("Nothing found", "%s screened, no AMR gene at these cutoffs"
            % count(len(scope.searched) - n, "strain"))
        notes_on_scope(scope, retired, "AMR hits", "SCREENED")
    notes_on_weak(weak, identity, coverage)
    if path:
        # The file has to make sense on its own: a line for every strain
        rest = [{"Strain": i, "Species": scope.info[i]["name"],
                 "Status": word_for(status, scope.info[i]["status"]),
                 "Result": result(i).split(". To")[0]}
                for i in scope.info
                if i not in {h["strain_id"] for h in good}
                and (ids or i not in scope.retired)]
        save(path, HIT_COLS[:3] + ["Result"] + HIT_COLS[3:],
             sorted(shown + rest, key=lambda r: r["Strain"]))
    else:
        status_note(con, shown)


def cmd_compare(con, names, opts):
    ids = get_strains(con, names) if names else []
    if len(ids) < 2:
        raise Problem("Give two or more different strains. For example:\n"
                      "  strainq.py compare ND0061 ND0454")
    identity, id_text = percent(opts, "identity", DEF_IDENTITY)
    coverage, cov_text = percent(opts, "coverage", DEF_COVERAGE)
    path = out_file(opts)
    scope = Scope(con, None, ids, True)
    status, cat = meanings(con, "status"), meanings(con, "cat")
    real = [i for i in ids if i not in scope.no_genome]
    yes, some = {}, {}
    for i in real:
        rows = con.execute("SELECT gene, pid, pcov FROM hits "
                           "WHERE strain_id = ?", (i,)).fetchall()
        some[i] = {h["gene"] for h in rows}
        yes[i] = {h["gene"] for h in rows
                  if h["pid"] >= identity and h["pcov"] >= coverage}
    genes = con.execute("SELECT * FROM genes ORDER BY cat, gene").fetchall()
    rows, n_all, n_none = [], 0, 0
    for g in genes:
        have = sum(g["gene"] in yes[i] for i in real)
        n_all += have == len(real)
        n_none += have == 0
        if "all" in opts or 0 < have < len(real):
            r = {"Group": cat.get(g["cat"], g["cat"]), "Gene": g["gene"],
                 "Product": g["product"]}
            for i in ids:
                r[i] = ("no genome" if i not in real
                        else "yes" if g["gene"] in yes[i]
                        else "weak" if g["gene"] in some[i] else "no")
            rows.append(r)

    title("Comparing %s" % count(len(ids), "strain"))
    cutoff_line(con, identity, id_text, coverage, cov_text)
    print()
    for i in ids:
        s = scope.info[i]
        print(("%s  %-18s %-11s%s" % (
            i, short(s["name"]), word_for(status, s["status"]),
            "" if i in real else "NO GENOME, can't be compared")).rstrip())
    print()
    if len(real) < 2 and not (real and "all" in opts):
        say("Result", "no comparison. It takes two strains with a genome, and "
            + ("only %s has one" % real[0] if real else "none of these has "
               "one"))
        if real:
            say("Instead", "strainq.py report %s" % real[0])
        if path:
            say("Not saved", "%s was not written" % path)
        return
    if rows and not path:
        for k in range(0, len(real), 8):        # 8 strains fit across
            lines = table(["Gene"] + real[k:k + 8], rows, indent="  ")
            print(lines[0])
            group = None
            for r, line in zip(rows, lines[1:]):
                if r["Group"] != group:
                    group = r["Group"]
                    print(group)
                print(line)
            print()
    if len(real) > 1:
        n_diff = len(genes) - n_all - n_none
        say("Result", "%d of %s %s. %d in %s, %d in %s" % (
            n_diff, count(len(genes), "gene"),
            "differs" if n_diff == 1 else "differ", n_all,
            "both" if len(real) == 2 else "all %d" % len(real), n_none,
            "neither" if len(real) == 2 else "none of them"))
    if any(r[i] == "weak" for r in rows for i in real):
        say("weak", "there is a match, but below the cutoffs. Counts as no")
    if path:
        save(path, ["Group", "Gene", "Product"] + ids, rows)
    if "all" not in opts:
        say("Every gene", "add: --all")


def cmd_report(con, names, opts):
    if not names:
        raise Problem("Which strain? For example: strainq.py report ND0633")
    ids = get_strains(con, names)
    if len(ids) > 1:
        raise Problem("report takes one strain at a time. To put strains side "
                      "by side:\n  strainq.py compare %s" % " ".join(ids))
    path = out_file(opts)
    sid = ids[0]
    s = con.execute("SELECT s.*, sp.name FROM strains s JOIN species sp "
                    "ON sp.code = s.sp_code WHERE s.strain_id = ?",
                    (sid,)).fetchone()
    a = con.execute("SELECT * FROM assembly WHERE strain_id = ?",
                    (sid,)).fetchone()
    status, loc = meanings(con, "status"), meanings(con, "loc")
    cat = meanings(con, "cat")

    def item(label, value):
        print("  %-15s %s" % (label, "-" if value is None else value))

    print("%s  %s" % (sid, s["name"]))
    print()
    item("Other name", s["alt_name"])
    item("Source", s["source"])
    item("Country, year", "%s, %s" % (s["country"] or "-", s["year"] or "-"))
    item("Status", status.get(s["status"], s["status"]))
    print()
    if a is None:
        print("NO GENOME. %s has no genome in the database, so there is "
              "nothing to say" % sid)
        print("about its genes. It does not mean that the genes are missing.")
        if path:
            print()
            say("Not saved", "%s was not written" % path)
        return
    item("Genome", "%.2f Mb in %s, N50 %.2f Mb" % (
        a["len_bp"] / 1e6, count(a["n_ctg"], "contig"), a["n50"] / 1e6))
    item("Accession", a["acc"])
    item("Sequenced with", meanings(con, "tech").get(a["tech"], a["tech"]))
    item("GC content", "%s%%" % a["gc"])
    item("Completeness", "%s%%" % a["compl"])
    item("Contamination", "%s%%" % a["contam"])
    item("Sequence type", "ST%s" % a["st"] if a["st"] is not None else None)
    print()
    hits = con.execute(HIT_SQL + "WHERE h.strain_id = ? ORDER BY g.cat, "
                       "h.gene, h.ctg, h.start", (sid,)).fetchall()
    cut_i, cut_c = float(DEF_IDENTITY) / 100, float(DEF_COVERAGE) / 100
    rows = [dict(hit_line(h, status, loc), Group=cat.get(h["cat"], h["cat"]),
                 Note="" if h["pid"] >= cut_i and h["pcov"] >= cut_c
                 else "weak") for h in hits]
    n_weak = sum(r["Note"] == "weak" for r in rows)
    wide = "wide" in opts
    if rows and not path:
        cols = ["Gene", "Identity (%)", "Coverage (%)", "Location", "Contig"]
        if wide:
            cols += ["Start", "End", "Strand"]
        cols.append("Note")
        if wide:
            cols.append("Product")
        lines = table(cols, rows, wide, indent="  ")
        print(lines[0])
        group = None
        for r, line in zip(rows, lines[1:]):
            if r["Group"] != group:
                group = r["Group"]
                print(group)
            print(line)
        print()
    say("Found", "%s, every match on record" % count(len(rows), "hit"))
    if n_weak:
        say("weak", "%d below the usual cutoffs (%s%% identity, %s%% coverage)."
            " gene, amr and compare do not count %s"
            % (n_weak, DEF_IDENTITY, DEF_COVERAGE,
               "it" if n_weak == 1 else "them"))
    if path:
        save(path, ["Strain", "Species", "Status", "Group", "Gene", "Product"]
             + HIT_COLS[4:] + ["Note"], rows)


def cmd_genes(con, names, opts):
    cat = meanings(con, "cat")
    word = " ".join(names)
    genes = con.execute("SELECT * FROM genes ORDER BY cat, gene").fetchall()
    found = [g for g in genes if not word
             or (squash(word) and squash(word) in squash(g["gene"]))
             or word.lower() in (g["product"] or "").lower()
             or word.lower() in cat.get(g["cat"], "").lower()
             or word.lower() == g["cat"].lower()]
    if not found:
        raise Problem("No gene has \"%s\" in its name, description or group.\n"
                      "To see all of them, type: strainq.py genes" % word)
    group = None
    for g in found:
        if g["cat"] != group:
            group = g["cat"]
            print("%s (%s)" % (cat.get(group, group), group))
        print("  %-13s %s" % (g["gene"], g["product"]))
    print()
    say("Found", "%s" % count(len(found), "gene"))
    eg = next((g["gene"] for g in found if "(" in g["gene"]), None)
    if eg:
        say("To search", "leave out brackets, quotes and dashes: strainq.py "
            "gene %s" % re.sub("[^A-Za-z0-9]", "", eg))
    else:
        say("To search", "strainq.py gene %s" % found[0]["gene"])


def cmd_species(con, names, opts):
    need_no_names(con, "species", names)
    print("%3s  %-45s %7s %7s" % ("No.", "Species", "Strains", "Retired"))
    for s in con.execute(
            "SELECT sp.*, count(s.strain_id) AS n, "
            "coalesce(sum(s.status = 'R'), 0) AS r FROM species sp "
            "LEFT JOIN strains s ON s.sp_code = sp.code "
            "GROUP BY sp.code ORDER BY sp.code"):
        print("%3d  %-45s %7d %7d" % (s["code"], s["name"], s["n"] - s["r"],
                                      s["r"]))
        if s["old_name"]:
            print("       was %s" % s["old_name"])
    print()
    print("After --species, type the new name, the old name, the last word of "
          "either, or\nthe number.  For example: strainq.py list --species "
          "rhamnosus")


COMMANDS = {"list": cmd_list, "gene": cmd_gene, "amr": cmd_amr,
            "compare": cmd_compare, "report": cmd_report,
            "genes": cmd_genes, "species": cmd_species}


def run(argv):
    if not argv:
        print(HELP[""])
        return 1                # as v1.6 did
    if is_old_call(argv):
        old_main(argv)
        return 0
    cmd = argv[0].lower()
    if cmd in ("-v", "--version", "version"):
        print("strainq " + VERSION)
        return 0
    if cmd in ("help", "-h", "--help", "-help", "-?"):
        topic = argv[1].lower() if len(argv) > 1 else ""
        if topic not in HELP:
            raise Problem("There is no help on %s. Type: strainq.py help"
                          % argv[1])
        print(HELP[topic])
        return 0
    if cmd.startswith("-") and {"-h", "--help", "-help"} & set(argv):
        print(HELP[""])
        return 0
    if cmd.startswith("-"):
        raise Problem("Start with a word that says what you want, such as: "
                      "strainq.py gene cas9\nFor the list of words, type: "
                      "strainq.py help")
    if cmd not in COMMANDS:
        near = difflib.get_close_matches(cmd, COMMANDS, 1)
        raise Problem("strainq.py has no command called %s.%s\nFor the list, "
                      "type: strainq.py help"
                      % (argv[0], " Did you mean %s?" % near[0] if near
                         else ""))
    names, opts = parse(cmd, argv[1:])
    if "help" in opts or [n.lower() for n in names] == ["help"]:
        print(HELP[cmd])
        return 0
    COMMANDS[cmd](connect(opts.get("db", DB)), names, opts)
    return 0


def main():
    try:
        code = run(sys.argv[1:])
        sys.stdout.flush()
    except Problem as e:
        print(e, file=sys.stderr)
        code = 2
    except sqlite3.Error as e:
        print("strainq.py: could not read the database (%s).\nPlease tell %s."
              % (e, CONTACT), file=sys.stderr)
        code = 1
    except BrokenPipeError:     # strainq.py ... | head
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        code = 1
    sys.exit(code)


if __name__ == "__main__":
    main()
