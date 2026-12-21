"""
LmDB loader: Listeria isolate log + sequencing runs -> database + search page

HOW TO RUN (Windows, Python 3.11 with openpyxl)
  1. Put these in the same folder as this script and LmDB.sqlite:
        Listeria_isolate_log.xlsx       current copy, replaces the old one
        snp_pairs_cumulative.tsv        current copy, replaces the old one
        LM2603_mlst.tsv                 new run
        LM2603_amrfinder.tsv            new run
  2. Open a command prompt in that folder and type:
        python lmdb_load.py
  3. Read the "CHECK THESE" list it prints, then copy Listeria_isolate_search.html
     to the shared drive over the old one.

GOOD TO KNOW
  - Keep LmDB.sqlite in the folder. Earlier runs are stored in it, so their files do not
    have to be there. If the files are there they are just loaded again.
  - Loading a run twice is safe. A run is always replaced, never added to.
  - To add or fix isolates, correct the log and run this again.
  - If it prints STOPPED, nothing was changed. Fix what it says and run it again.
  - To read input files from another folder:  python lmdb_load.py "D:\\some folder"
    The database and page are still written next to this script.
"""

import csv
import json
import os
import re
import sqlite3
import sys
from datetime import date, datetime
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("STOPPED: openpyxl is not installed. Run:  python -m pip install openpyxl")

# ---------------------------------------------------------------- settings
HERE = Path(__file__).resolve().parent
DB_FILE = HERE / "LmDB.sqlite"
PAGE_FILE = HERE / "Listeria_isolate_search.html"
LOG_NAME = "Listeria_isolate_log.xlsx"
SNP_NAME = "snp_pairs_cumulative.tsv"

RELATED_SNPS = 20            # "related" = this many SNPs or fewer
CONTROL_ST = "35"            # expected ST of CTRL-EGDe_<run>
MLST_SCHEME = "listeria_2"
QAC_GENES = {"qacH", "emrC", "bcrB", "bcrC"}

SAMPLE_TYPES = ["Env swab", "Raw material", "Product"]
NO_SITE_TYPES = {"Raw material", "Product"}      # these have no zone or site ID
SPECIES = ["monocytogenes", "innocua", "welshimeri", "seeligeri", "ivanovii", "grayi",
           "marthii"]
SPECIES_ALIASES = {"lm": "monocytogenes", "mono": "monocytogenes"}

# Log columns: heading in the workbook -> column in the database
LOG_COLUMNS = {
    "Isolate ID": "isolate_id", "LIMS sample": "lims_sample", "Date collected": "date_collected",
    "Plant": "plant_code", "Sample type": "sample_type", "Site ID": "site_id",
    "Site / product description": "site_description", "Area": "area", "Zone": "zone",
    "Species": "species", "Seq run": "seq_run", "Entered by": "entered_by",
    "Comments": "comments", "CAPA #": "capa",
}
OPTIONAL_LOG_COLUMNS = {"CAPA #"}                 # only on the sheets from 2026 on

# AMRFinderPlus columns: name in the database -> heading in 4.x, heading in 3.x
AMR_COLUMNS = {
    "sample_name": ("Name",),
    "contig": ("Contig id",),
    "start": ("Start",),
    "stop": ("Stop",),
    "strand": ("Strand",),
    "gene": ("Element symbol", "Gene symbol"),
    "gene_description": ("Element name", "Sequence name"),
    "scope": ("Scope",),
    "type": ("Type", "Element type"),
    "subtype": ("Subtype", "Element subtype"),
    "class": ("Class",),
    "subclass": ("Subclass",),
    "method": ("Method",),
    "target_length": ("Target length",),
    "reference_length": ("Reference sequence length",),
    "pct_coverage": ("% Coverage of reference", "% Coverage of reference sequence"),
    "pct_identity": ("% Identity to reference", "% Identity to reference sequence"),
    "accession": ("Closest reference accession", "Accession of closest sequence"),
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS plant (
    plant_code TEXT PRIMARY KEY, plant_name TEXT, state TEXT, products TEXT, also_logged_as TEXT);
CREATE TABLE IF NOT EXISTS st_lookup (
    st INTEGER PRIMARY KEY, cc TEXT, lineage TEXT, serogroup TEXT);
CREATE TABLE IF NOT EXISTS isolate (
    isolate_id TEXT PRIMARY KEY, lims_sample TEXT, date_collected TEXT,
    plant_code TEXT REFERENCES plant(plant_code), sample_type TEXT, site_id TEXT,
    site_description TEXT, area TEXT, zone INTEGER CHECK (zone BETWEEN 1 AND 4), species TEXT,
    seq_run TEXT, entered_by TEXT, comments TEXT, capa TEXT);
CREATE INDEX IF NOT EXISTS ix_isolate_lims ON isolate(lims_sample);
CREATE TABLE IF NOT EXISTS run (
    run_id TEXT PRIMARY KEY, amrfinder_format TEXT, assemblies INTEGER,
    control_st TEXT, control_ok INTEGER);
-- One row per assembly, including run controls and superseded results.
-- is_current = 1 marks the one result per isolate that searches and counts use.
CREATE TABLE IF NOT EXISTS sequence (
    sequence_id INTEGER PRIMARY KEY, run_id TEXT NOT NULL REFERENCES run(run_id),
    sample_name TEXT NOT NULL, isolate_id TEXT, repeat_no INTEGER NOT NULL,
    is_control INTEGER NOT NULL, is_current INTEGER NOT NULL DEFAULT 0,
    st_reported TEXT, st TEXT, qac_marker TEXT, UNIQUE (run_id, sample_name));
CREATE INDEX IF NOT EXISTS ix_sequence_isolate ON sequence(isolate_id);
CREATE TABLE IF NOT EXISTS allele (
    sequence_id INTEGER NOT NULL REFERENCES sequence(sequence_id), locus_order INTEGER,
    locus TEXT, allele TEXT, PRIMARY KEY (sequence_id, locus));
CREATE TABLE IF NOT EXISTS gene_hit (
    hit_id INTEGER PRIMARY KEY, sequence_id INTEGER NOT NULL REFERENCES sequence(sequence_id),
    gene TEXT, gene_description TEXT, scope TEXT, type TEXT, subtype TEXT, class TEXT,
    subclass TEXT, method TEXT, is_complete INTEGER, pct_coverage REAL, pct_identity REAL,
    target_length INTEGER, reference_length INTEGER, contig TEXT, start INTEGER, stop INTEGER,
    strand TEXT, accession TEXT);
CREATE INDEX IF NOT EXISTS ix_gene_hit_sequence ON gene_hit(sequence_id);
CREATE TABLE IF NOT EXISTS snp_pair (
    isolate_a TEXT, isolate_b TEXT, distance INTEGER NOT NULL,
    PRIMARY KEY (isolate_a, isolate_b), CHECK (isolate_a < isolate_b));

-- One row per isolate in the log with its current result. This is what the page shows.
DROP VIEW IF EXISTS v_strain_by_plant;
DROP VIEW IF EXISTS v_isolate;
CREATE VIEW v_isolate AS
    SELECT i.*, p.plant_name, s.sequence_id, s.run_id AS current_run, s.st, l.cc, l.lineage,
           l.serogroup, COALESCE(s.qac_marker, 'Not sequenced') AS qac_marker
    FROM isolate i
    LEFT JOIN plant p ON p.plant_code = i.plant_code
    LEFT JOIN sequence s ON s.isolate_id = i.isolate_id AND s.is_current = 1
    LEFT JOIN st_lookup l ON CAST(l.st AS TEXT) = s.st;
CREATE VIEW v_strain_by_plant AS
    SELECT plant_code, CAST(st AS INTEGER) AS st, cc, COUNT(*) AS isolates,
           COUNT(DISTINCT site_id) AS site_ids, SUM(qac_marker = 'Yes') AS qac_yes,
           MIN(date_collected) AS first_collected, MAX(date_collected) AS last_collected
    FROM v_isolate WHERE st GLOB '[0-9]*' AND plant_code IS NOT NULL
    GROUP BY plant_code, st;
"""


class Stop(Exception):
    """A problem that has to be fixed before anything is changed."""


WARNINGS = []


def warn(message, items=()):
    """Remember something for the CHECK THESE list at the end."""
    WARNINGS.append((message, list(items)))


# ---------------------------------------------------------------- cleaning values
def text(value):
    if value is None:
        return None
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    cleaned = " ".join(str(value).split())
    return cleaned or None


def key(value):
    """Spelling key: ignores case, full stops and extra spaces."""
    return " ".join(str(value).lower().replace(".", " ").split())


def clean_date(value):
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    for fmt in ("%m/%d/%y", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(value).strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return None


def clean_zone(value):
    match = re.fullmatch(r"(?:zone|z)?\s*([1-4])", str(text(value) or ""), re.I)
    return int(match.group(1)) if match else None


def clean_species(value):
    words = key(value)
    words = re.sub(r"^(l|listeria)\s+", "", words)
    words = SPECIES_ALIASES.get(words, words)
    return "Listeria " + words if words in SPECIES else None


def natural(name):
    """Sort key so that LM2610 comes after LM2609 and LM2701 after both."""
    return [(0, int(p), "") if p.isdigit() else (1, 0, p.lower())
            for p in re.split(r"(\d+)", name) if p]


# ---------------------------------------------------------------- reading the files
def read_log(path):
    if not path.exists():
        raise Stop(f"{LOG_NAME} is not in {path.parent}")
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except PermissionError:
        raise Stop(f"{LOG_NAME} is open in Excel. Close it and run this again.")
    for needed in ("Plants", "ST lookup"):
        if needed not in book.sheetnames:
            raise Stop(f'{LOG_NAME} has no "{needed}" sheet')
    year_sheets = [s for s in book.sheetnames if re.fullmatch(r"20\d\d", s.strip())]
    if not year_sheets:
        raise Stop(f"{LOG_NAME} has no year sheets (2024, 2025, ...)")

    def rows(sheet, required):
        lines = book[sheet].iter_rows(values_only=True)
        heads = [text(h) for h in next(lines, ())]
        missing = [c for c in required if c not in heads]
        if missing:
            raise Stop(f'{LOG_NAME}, sheet "{sheet}": column not found: {", ".join(missing)}')
        for number, line in enumerate(lines, start=2):
            if any(text(v) for v in line):
                yield number, {h: v for h, v in zip(heads, line) if h}

    plants, spelling = [], {}
    for _, r in rows("Plants", ["Code", "Plant", "State", "Products", "Also logged as"]):
        code = text(r["Code"]).upper()
        plants.append((code, text(r["Plant"]), text(r["State"]), text(r["Products"]),
                       text(r["Also logged as"])))
        for name in [code, r["Plant"]] + str(r["Also logged as"] or "").split(";"):
            if text(name):
                spelling[key(name)] = code

    lookup = [(int(r["ST"]), text(r["CC"]), text(r["Lineage"]), text(r["PCR serogroup"]))
              for _, r in rows("ST lookup", ["ST", "CC", "Lineage", "PCR serogroup"])]

    isolates, problems, new_columns = {}, [], set()
    for sheet in year_sheets:
        for number, r in rows(sheet, [c for c in LOG_COLUMNS if c not in OPTIONAL_LOG_COLUMNS]):
            new_columns |= {c for c in r if c not in LOG_COLUMNS}
            rec = {col: text(r.get(head)) for head, col in LOG_COLUMNS.items()}
            iso = rec["isolate_id"]
            if not iso:
                problems.append(f"sheet {sheet} row {number}: no isolate ID, row not loaded")
                continue
            iso = rec["isolate_id"] = iso.upper()
            if iso in isolates:
                problems.append(f"{iso}: entered twice, second one not loaded "
                                f"(sheet {sheet} row {number})")
                continue

            rec["plant_code"] = spelling.get(key(r["Plant"] or ""))
            if not rec["plant_code"]:
                problems.append(f'{iso}: plant "{text(r["Plant"]) or ""}" is not on the Plants '
                                'sheet. Left blank and not in Strains by plant. Add the spelling '
                                'to "Also logged as" and run this again.')

            rec["date_collected"] = clean_date(r["Date collected"])
            if not rec["date_collected"]:
                problems.append(f'{iso}: date "{text(r["Date collected"]) or ""}" not '
                                "understood. Left blank.")
            elif rec["date_collected"][:4] != sheet.strip():
                problems.append(f'{iso}: date {rec["date_collected"]} is on the {sheet} sheet')

            species = clean_species(r["Species"] or "")
            if not species:
                problems.append(f'{iso}: species "{rec["species"] or ""}" not recognized. '
                                "Loaded as typed.")
            rec["species"] = species or rec["species"]

            kind = next((t for t in SAMPLE_TYPES if key(t) == key(r["Sample type"] or "")), None)
            if not kind:
                problems.append(f'{iso}: sample type "{rec["sample_type"] or ""}" not recognized. '
                                "Loaded as typed.")
            rec["sample_type"] = kind or rec["sample_type"]

            if rec["sample_type"] in NO_SITE_TYPES:
                if rec["zone"] or rec["site_id"]:
                    problems.append(f'{iso}: {rec["sample_type"].lower()} with a zone or site ID '
                                    "in the log. Not loaded.")
                rec["zone"] = rec["site_id"] = None
            else:
                typed, rec["zone"] = rec["zone"], clean_zone(r["Zone"])
                if rec["zone"] is None:
                    problems.append(f'{iso}: zone "{typed or ""}" is not 1 to 4. Left blank.')
                if not rec["site_id"]:
                    problems.append(f"{iso}: swab with no site ID")
                else:
                    rec["site_id"] = rec["site_id"].upper()
                    if rec["plant_code"] and not rec["site_id"].startswith(rec["plant_code"]):
                        problems.append(f'{iso}: site {rec["site_id"]} does not belong to plant '
                                        f'{rec["plant_code"]}')
            isolates[iso] = rec
    if not isolates:
        raise Stop(f"{LOG_NAME} has no isolates in it")
    if problems:
        warn("Log entries to correct:", problems)
    if new_columns:
        warn("The log has new columns that are not loaded:", sorted(new_columns))
    return plants, lookup, isolates


def open_tsv(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            return [row for row in csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
                    if any(cell.strip() for cell in row)]
    except PermissionError:
        raise Stop(f"{path.name} is open in another program. Close it and run this again.")


def read_mlst(path):
    """{sample name: (ST as reported, [(locus, allele), ...])}"""
    result, schemes = {}, set()
    for number, row in enumerate(open_tsv(path), start=1):
        genes = [re.fullmatch(r"(\w+)\((.*)\)", c.strip()) for c in row[3:]]
        if len(row) != 10 or not all(genes):
            raise Stop(f"{path.name} line {number} is not mlst output (file, scheme, ST, 7 genes)")
        name = re.sub(r"(\.contigs)?\.(fa|fasta|fna)$", "", re.split(r"[\\/]", row[0].strip())[-1])
        if name in result:
            raise Stop(f"{path.name}: {name} is listed twice")
        schemes.add(row[1].strip())
        result[name] = (row[2].strip(), [(g.group(1), g.group(2)) for g in genes])
    if not result:
        raise Stop(f"{path.name} is empty")
    if schemes != {MLST_SCHEME}:
        warn(f"{path.name}: scheme is {', '.join(sorted(schemes))}, expected {MLST_SCHEME}")
    return result


def read_amrfinder(path):
    """(format, [hit, ...]). Columns are found by heading, so 3.x and 4.x both work."""
    rows = open_tsv(path)
    if not rows:
        raise Stop(f"{path.name} is empty")
    heads = [h.strip() for h in rows[0]]
    where = {}
    for col, names in AMR_COLUMNS.items():
        found = [heads.index(n) for n in names if n in heads]
        if not found:
            raise Stop(f'{path.name}: column "{names[0]}" not found. '
                       "Has AMRFinderPlus changed its headings again?")
        where[col] = found[0]
    hits = []
    for number, row in enumerate(rows[1:], start=2):
        if len(row) != len(heads):
            raise Stop(f"{path.name} line {number} is cut short or damaged")
        hits.append({col: row[i].strip() for col, i in where.items()})
    return ("4.x" if "Element symbol" in heads else "3.x"), hits


def read_snps(path):
    if not path.exists():
        raise Stop(f"{SNP_NAME} is not in {path.parent}")
    rows = open_tsv(path)
    if not rows or [h.strip() for h in rows[0]] != ["Seq1", "Seq2", "Distance"]:
        raise Stop(f"{SNP_NAME}: the headings should be Seq1, Seq2, Distance")
    pairs = {}
    for number, row in enumerate(rows[1:], start=2):
        try:
            a, b = sorted(split_name(name)[0] for name in row[:2])
            distance = int(row[2])
        except (ValueError, IndexError):
            raise Stop(f"{SNP_NAME} line {number} is damaged")
        if a != b and not a.startswith("CTRL") and not b.startswith("CTRL"):
            pairs[a, b] = min(distance, pairs.get((a, b), distance))
    return pairs


def find_runs(folder):
    """{run: (mlst file, amrfinder file)}. A run needs both, or QAC would be wrong."""
    found = {}
    for path in sorted(folder.glob("*.tsv")):
        match = re.fullmatch(r"(.+)_(mlst|amrfinder)\.tsv", path.name, re.I)
        if match and re.fullmatch(r"LM\d+", match.group(1), re.I):
            found.setdefault(match.group(1).upper(), {})[match.group(2).lower()] = path
        elif path.name.lower() != SNP_NAME.lower():
            warn(f"File ignored, name is not <run>_mlst.tsv or <run>_amrfinder.tsv: {path.name}")
    for run, files in found.items():
        for part in ("mlst", "amrfinder"):
            if part not in files:
                raise Stop(f"{run}_{part}.tsv is missing. A run needs both of its files.")
    return {run: (found[run]["mlst"], found[run]["amrfinder"])
            for run in sorted(found, key=natural)}


# ---------------------------------------------------------------- applying the rules
def split_name(sample):
    """BFL-24-0005_R2 -> (BFL-24-0005, 2)"""
    match = re.fullmatch(r"(.+?)_R(\d+)", sample.strip(), re.I)
    return (match.group(1).upper(), int(match.group(2))) if match else (sample.strip().upper(), 1)


def sequence_type(reported, alleles):
    if reported != "-":
        return reported
    missing = any(a == "-" or "?" in a for _, a in alleles)
    return "Incomplete" if missing else "Novel"


def is_complete(method):
    return not (method.upper().startswith("PARTIAL") or method.upper() == "INTERNAL_STOP")


def qac_marker(hits):
    found = {h["gene"] for h in hits} & QAC_GENES
    complete = {h["gene"] for h in hits if is_complete(h["method"])}
    if "qacH" in complete or "emrC" in complete or {"bcrB", "bcrC"} <= complete:
        return "Yes"
    return "Partial" if found else "No"


# ---------------------------------------------------------------- writing the database
def load_run(db, run, mlst, amr_format, hits):
    """Replace everything held for this run."""
    db.execute("DELETE FROM gene_hit WHERE sequence_id IN "
               "(SELECT sequence_id FROM sequence WHERE run_id = ?)", (run,))
    db.execute("DELETE FROM allele WHERE sequence_id IN "
               "(SELECT sequence_id FROM sequence WHERE run_id = ?)", (run,))
    db.execute("DELETE FROM sequence WHERE run_id = ?", (run,))
    db.execute("DELETE FROM run WHERE run_id = ?", (run,))

    control = f"CTRL-EGDe_{run}"
    control_st = next((st for name, (st, _) in mlst.items() if name.upper() == control.upper()), None)
    db.execute("INSERT INTO run VALUES (?,?,?,?,?)",
               (run, amr_format, len(mlst), control_st, int(control_st == CONTROL_ST)))

    by_sample = {}
    for hit in hits:
        by_sample.setdefault(hit["sample_name"], []).append(hit)
    no_mlst = sorted(set(by_sample) - set(mlst))
    if no_mlst:
        warn(f"{run}: in the AMRFinder file but not the mlst file, not loaded:", no_mlst)
    no_hits = sorted(set(mlst) - set(by_sample))
    if no_hits:
        warn(f"{run}: no AMRFinder hits at all, so QAC marker shows No. Every L. monocytogenes "
             "should have at least fosX and lin, so ask Igor about:", no_hits)

    for sample, (reported, alleles) in mlst.items():
        own_hits = by_sample.get(sample, [])
        is_control = sample.upper().startswith("CTRL")
        isolate, repeat = (None, 1) if is_control else split_name(sample)
        seq_id = db.execute(
            "INSERT INTO sequence (run_id, sample_name, isolate_id, repeat_no, is_control, "
            "st_reported, st, qac_marker) VALUES (?,?,?,?,?,?,?,?)",
            (run, sample, isolate, repeat, int(is_control), reported,
             sequence_type(reported, alleles), qac_marker(own_hits))).lastrowid
        db.executemany("INSERT INTO allele VALUES (?,?,?,?)",
                       [(seq_id, n, g, a) for n, (g, a) in enumerate(alleles, start=1)])
        cols = [c for c in AMR_COLUMNS if c != "sample_name"]
        db.executemany(
            f"INSERT INTO gene_hit (sequence_id, is_complete, {', '.join(cols)}) "
            f"VALUES (?,?{',?' * len(cols)})",
            [[seq_id, int(is_complete(h["method"]))] + [h[c] for c in cols] for h in own_hits])


def mark_current(db):
    """The latest run wins; within a run, the highest _R number."""
    db.execute("UPDATE sequence SET is_current = 0")
    groups = {}
    for r in db.execute("SELECT * FROM sequence WHERE is_control = 0"):
        groups.setdefault(r["isolate_id"], []).append(r)
    worse = []
    for isolate, rows in groups.items():
        rows.sort(key=lambda r: (natural(r["run_id"]), r["repeat_no"]))
        db.execute("UPDATE sequence SET is_current = 1 WHERE sequence_id = ?",
                   (rows[-1]["sequence_id"],))
        earlier = [r["st"] for r in rows[:-1] if r["st"].isdigit()]
        if earlier and rows[-1]["st"] != earlier[-1]:
            worse.append(f"{isolate}: was ST {earlier[-1]}, now {rows[-1]['st']} "
                         f"({rows[-1]['run_id']})")
    if worse:
        warn("Repeat gave a different ST from the earlier run (latest is used):", worse)


def cross_checks(db, runs, pairs, snps_unchanged):
    def column(sql, *args):
        return [r[0] for r in db.execute(sql, args)]

    for run, control_st in db.execute(
            "SELECT run_id, control_st FROM run WHERE control_ok = 0 ORDER BY 1"):
        problem = (f"MISSING. CTRL-EGDe_{run} is not in the mlst file." if control_st is None else
                   f"FAILED. CTRL-EGDe_{run} typed as ST {control_st}, should be ST {CONTROL_ST}.")
        warn(f"{run}: CONTROL {problem} Do not share the page until Igor has looked.")

    missing = column("SELECT sample_name || '  (' || run_id || ')' FROM sequence WHERE is_control = 0 "
                     "AND isolate_id NOT IN (SELECT isolate_id FROM isolate) ORDER BY 1")
    if missing:
        warn("Sequenced but NOT IN THE LOG. Stored in the database, not on the search page. "
             "Add them to the log and run this again:", missing)

    held = {(r[0], r[1]) for r in db.execute("SELECT isolate_id, run_id FROM sequence")}
    absent = [f"{iso}  ({run})" for iso, logged in
              db.execute("SELECT isolate_id, seq_run FROM isolate WHERE seq_run IS NOT NULL")
              for run in re.findall(r"LM\d+", logged.upper()) if (iso, run) not in held]
    if absent:
        shown = absent[:15] + ([f"... and {len(absent) - 15} more"] if len(absent) > 15 else [])
        warn("The log says these were sequenced, but the database has no result for them:", shown)

    unknown = column("SELECT DISTINCT 'ST ' || st FROM sequence WHERE is_current = 1 AND st NOT IN "
                     "('Novel','Incomplete') AND st NOT IN (SELECT CAST(st AS TEXT) FROM st_lookup)")
    if unknown:
        warn("Not on the ST lookup sheet, so CC, lineage and serogroup are blank. "
             "Add them to the sheet and run this again:", unknown)

    in_pairs = {i for pair in pairs for i in pair}
    if snps_unchanged:
        warn(f"A new run was loaded but {SNP_NAME} is the same as last time, so the new isolates "
             "will be missing related isolates. Get Igor's updated file and run this again.")
    for run in [] if snps_unchanged else runs:
        ours = column("SELECT isolate_id FROM sequence WHERE run_id = ? AND is_current = 1", run)
        if ours and not in_pairs.intersection(ours):
            warn(f"{run}: none of its isolates are in {SNP_NAME}, so they will show no related "
                 "isolates. Is this Igor's updated file?")
    strangers = sorted(in_pairs - set(column("SELECT isolate_id FROM sequence WHERE is_control = 0")))
    if strangers:
        shown = strangers[:15] + ([f"... and {len(strangers) - 15} more"] if len(strangers) > 15 else [])
        warn(f"In {SNP_NAME} but no sequencing result is loaded for them:", shown)


# ---------------------------------------------------------------- building the page
def page_data(db):
    alleles, hits, related, runs_of = {}, {}, {}, {}
    for r in db.execute("SELECT * FROM allele ORDER BY sequence_id, locus_order"):
        alleles.setdefault(r["sequence_id"], []).append([r["locus"], r["allele"]])
    for r in db.execute("SELECT * FROM gene_hit ORDER BY type DESC, class DESC, gene"):
        hits.setdefault(r["sequence_id"], []).append(
            [r["gene"], r["gene_description"], r["type"], r["subtype"], r["class"], r["method"],
             r["pct_coverage"], r["pct_identity"], r["is_complete"]])
    logged = {r[0] for r in db.execute("SELECT isolate_id FROM isolate")}
    for a, b, d in db.execute("SELECT * FROM snp_pair WHERE distance <= ?", (RELATED_SNPS,)):
        if a in logged and b in logged:
            related.setdefault(a, []).append([b, d])
            related.setdefault(b, []).append([a, d])
    for r in db.execute("SELECT isolate_id, run_id FROM sequence WHERE is_current = 0 AND is_control = 0"):
        runs_of.setdefault(r["isolate_id"], []).append(r["run_id"])

    isolates = []
    for r in db.execute("SELECT * FROM v_isolate ORDER BY isolate_id"):
        rec = {k: r[k] for k in r.keys() if k not in ("sequence_id", "plant_name")}
        rec["sequenced"] = r["sequence_id"] is not None
        rec["alleles"] = alleles.get(r["sequence_id"], [])
        rec["hits"] = hits.get(r["sequence_id"], [])
        rec["related"] = related.get(r["isolate_id"], [])
        rec["earlier_runs"] = runs_of.get(r["isolate_id"], [])
        isolates.append(rec)
    return {
        "related_snps": RELATED_SNPS,
        "runs": sorted((r[0] for r in db.execute("SELECT run_id FROM run")), key=natural),
        "plants": [dict(r) for r in db.execute("SELECT plant_code, plant_name FROM plant ORDER BY 1")],
        "isolates": isolates,
        "strains": [dict(r) for r in db.execute(
            "SELECT * FROM v_strain_by_plant ORDER BY plant_code, isolates DESC, st")],
    }


def write_page(db):
    data = json.dumps(page_data(db), separators=(",", ":")).replace("<", "\\u003c")
    temp = PAGE_FILE.with_suffix(".tmp")
    temp.write_text(PAGE.replace("__DATA__", data), encoding="utf-8")
    os.replace(temp, PAGE_FILE)


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Listeria isolate search</title>
<style>
*{box-sizing:border-box}
html{scrollbar-gutter:stable}
body{margin:0;font:16px/1.4 "Segoe UI",Arial,sans-serif;color:#1a1a1a;background:#fff}
header{background:#17365c;color:#fff;padding:10px 20px 0;display:flex;flex-wrap:wrap;gap:4px 28px;align-items:flex-end}
h1{font-size:22px;margin:0 0 10px;font-weight:600}
nav{display:flex;gap:4px}
nav a{color:#fff;text-decoration:none;padding:8px 18px;font-size:17px;border-radius:4px 4px 0 0;background:#2c5282}
nav a.on{background:#fff;color:#17365c;font-weight:600}
#loaded{margin:0 0 10px auto;font-size:15px}
main{padding:14px 20px 40px}
label{display:block;font-size:15px;font-weight:600}
input,select{width:100%;height:36px;margin-top:2px;padding:4px 7px;font:inherit;font-weight:400;border:1px solid #767676;border-radius:3px;background:#fff;color:inherit}
input.set,select.set{background:#fff6d6;border:2px solid #8a5a00}
:focus-visible{outline:3px solid #1f6feb;outline-offset:1px}
button{font:inherit;height:36px;padding:0 16px;border:1px solid #17365c;border-radius:3px;background:#fff;color:#17365c;font-weight:600;cursor:pointer}
button:hover{background:#e8eef6}
button:disabled{opacity:.45;cursor:default}
#filters{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px 14px}
@media(max-width:900px){#filters{grid-template-columns:repeat(3,minmax(0,1fr))}}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin:14px 0 8px}
.count{font-size:21px;font-weight:600}
.bar .push{margin-left:auto}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;padding:6px 9px;border-bottom:1px solid #cfd6de;vertical-align:top}
thead th{background:#e3e9f1;position:sticky;top:0;border-bottom:2px solid #17365c;z-index:1}
th button{all:unset;cursor:pointer;font-weight:600;white-space:nowrap}
th button:focus-visible{outline:3px solid #1f6feb}
tr.go{cursor:pointer}
tr.go:hover td{background:#eef4fb}
a{color:#0b4f9e}
.nw{white-space:nowrap}
.n{text-align:right}
.q{display:inline-block;padding:0 9px;border-radius:3px;white-space:nowrap}
.q.Yes{background:#a61b1b;color:#fff;font-weight:600}
.q.Partial{background:#ffd978;font-weight:600}
.q.No{border:1px solid #8a949e}
.q.Not{color:#555;padding:0}
.muted{color:#555}
.note{color:#444;font-size:15px;margin:8px 0;max-width:1050px}
h2{font-size:24px;margin:10px 0 2px}
h3{font-size:18px;margin:22px 0 6px;color:#17365c}
.cols{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);gap:0 32px}
@media(max-width:900px){.cols{grid-template-columns:1fr}}
.kv th{width:165px;font-weight:600;background:none}
.scroll{overflow-x:auto}
.alleles td,.alleles th{text-align:center;position:static}
.empty{padding:22px;background:#f3f5f8;font-size:18px}
[hidden]{display:none!important}
@media print{header,#filters,button{display:none}thead th{position:static}}
</style>
</head>
<body>
<noscript><p style="padding:20px;font-size:18px">This page needs JavaScript. Open it in Microsoft Edge from the shared drive.</p></noscript>
<header>
  <h1>Listeria isolate search</h1>
  <nav><a href="#search" id="t-search">Find isolates</a><a href="#strains" id="t-strains">Strains by plant</a></nav>
  <p id="loaded"></p>
</header>
<main>
<section id="search" hidden>
  <form id="filters" autocomplete="off">
    <label>Isolate ID or LIMS no.<input id="f-id" type="search" placeholder="e.g. BFL-25-0060"></label>
    <label>Plant<select id="f-plant"></select></label>
    <label>Collected from<input id="f-from" type="date"></label>
    <label>Collected to<input id="f-to" type="date"></label>
    <label>Site or product contains<input id="f-site" type="search" placeholder="e.g. drain"></label>
    <label>Sample type<select id="f-type"></select></label>
    <label>Zone<select id="f-zone"></select></label>
    <label>Species<select id="f-species"></select></label>
    <label>ST<select id="f-st"></select></label>
    <label>CC<select id="f-cc"></select></label>
    <label>Gene (any hit)<select id="f-gene"></select></label>
    <label>QAC marker<select id="f-qac"></select></label>
  </form>
  <div class="bar"><span class="count" id="count" role="status"></span><button id="clear" type="button">Clear all filters</button>
    <button id="csv" type="button" class="push">Save list as CSV</button></div>
  <table id="list"><thead></thead><tbody></tbody></table>
  <div class="empty" id="none" hidden></div>
  <p class="note">QAC marker is the sanitizer (quaternary ammonium) tolerance flag. Yes: complete qacH, complete emrC, or complete bcrB and bcrC together. Partial: any of those genes, but not enough for Yes. No: none of them. It reports genes found; it is not a test of the sanitizer itself.</p>
</section>
<section id="strains" hidden>
  <div class="bar"><label>Plant<select id="s-plant"></select></label></div>
  <table id="strainlist"><thead></thead><tbody></tbody></table>
  <p class="note" id="strainnote"></p>
</section>
<section id="detail" hidden></section>
</main>
<script id="data" type="application/json">__DATA__</script>
<script>
"use strict";
const D = JSON.parse(document.getElementById("data").textContent);
const $ = id => document.getElementById(id);
const esc = v => v == null ? "" : String(v).replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
const day = v => v ? v.slice(5, 7) + "/" + v.slice(8, 10) + "/" + v.slice(0, 4) : "";
const plural = (n, w) => n.toLocaleString("en-US") + " " + w + (n === 1 ? "" : "s");
const byId = new Map(D.isolates.map(r => [r.isolate_id, r]));
const plantName = Object.fromEntries(D.plants.map(p => [p.plant_code, p.plant_name]));
const plantLabel = c => c ? c + " - " + plantName[c] : "";
const qac = v => '<span class="q ' + v.split(" ")[0] + '">' + esc(v) + "</span>";
const link = id => '<a href="#isolate/' + encodeURIComponent(id) + '">' + esc(id) + "</a>";
const site = r => esc(r.site_description) + (r.site_id ? ' <span class="muted nw">(' + esc(r.site_id) + ")</span>" : "");

/* numbers sort as numbers (also CC9 before CC121), blanks always last */
const natural = new Intl.Collator("en", {numeric: true, sensitivity: "base"}).compare;
function sorted(rows, col, dir) {
  return rows.slice().sort((a, b) => {
    const x = a[col], y = b[col], ex = x == null || x === "", ey = y == null || y === "";
    if (ex || ey) return ex - ey || natural(a.isolate_id || "", b.isolate_id || "");
    return dir * natural(String(x), String(y)) || natural(a.isolate_id || "", b.isolate_id || "");
  });
}
function heads(table, cols, state, redraw) {
  const tr = document.createElement("tr");
  cols.forEach(c => {
    const th = document.createElement("th"), b = document.createElement("button"), on = state.col === c.key;
    b.textContent = c.head + (on ? (state.dir > 0 ? " \u25B2" : " \u25BC") : "");
    b.title = "Sort by " + c.head;
    if (c.num) th.className = "n";
    if (on) th.setAttribute("aria-sort", state.dir > 0 ? "ascending" : "descending");
    b.onclick = () => {
      state.dir = on ? -state.dir : 1; state.col = c.key; redraw();
      table.tHead.querySelectorAll("button")[cols.indexOf(c)].focus();
    };
    th.append(b); tr.append(th);
  });
  table.tHead.replaceChildren(tr);
}

/* ---------- find isolates ---------- */
const LIST = [
  {key: "isolate_id", head: "Isolate ID", html: r => link(r.isolate_id), cls: "nw"},
  {key: "date_collected", head: "Collected", csv: "Date collected", html: r => day(r.date_collected), cls: "nw"},
  {key: "plant_code", head: "Plant", html: r => '<span title="' + esc(plantName[r.plant_code]) + '">' + esc(r.plant_code) + "</span>"},
  {key: "site_description", head: "Site or product", html: site},
  {key: "zone", head: "Zone", html: r => esc(r.zone)},
  {key: "sample_type", head: "Sample type", html: r => esc(r.sample_type), cls: "nw"},
  {key: "species", head: "Species", html: r => "<i>" + esc(r.species) + "</i>", cls: "nw"},
  {key: "st", head: "ST", html: r => esc(r.st)},
  {key: "cc", head: "CC", html: r => esc(r.cc)},
  {key: "qac_marker", head: "QAC marker", html: r => qac(r.qac_marker)}
];
const listSort = {col: "date_collected", dir: -1};
const F = ["id", "plant", "from", "to", "site", "type", "zone", "species", "st", "cc", "gene", "qac"];
const distinct = f => [...new Set(D.isolates.flatMap(f).filter(v => v != null && v !== ""))].map(String).sort(natural);
function options(id, values, label) {
  $(id).innerHTML = '<option value="">All</option>' + values.map(v =>
    '<option value="' + esc(v) + '">' + esc(label ? label(v) : v) + "</option>").join("");
}
const used = distinct(r => r.plant_code);
options("f-plant", used, plantLabel);
options("s-plant", used, plantLabel);
options("f-type", distinct(r => r.sample_type));
options("f-zone", [...distinct(r => r.zone), "none"], v => v === "none" ? "No zone (product, raw)" : v);
options("f-species", distinct(r => r.species));
options("f-st", distinct(r => r.st));
options("f-cc", distinct(r => r.cc));
options("f-gene", distinct(r => r.hits.map(h => h[0])));
options("f-qac", ["Yes", "Partial", "No", "Not sequenced"]);

const val = k => $("f-" + k).value.trim();
const idMatch = (r, q) => (r.isolate_id + " " + (r.lims_sample || "")).toUpperCase().includes(q.toUpperCase());
function matches() {
  const v = Object.fromEntries(F.map(k => [k, val(k)]));
  const words = v.site.toLowerCase().split(/\s+/).filter(Boolean);
  return D.isolates.filter(r =>
    (!v.id || idMatch(r, v.id)) &&
    (!v.plant || r.plant_code === v.plant) &&
    (!v.from || (r.date_collected && r.date_collected >= v.from)) &&
    (!v.to || (r.date_collected && r.date_collected <= v.to)) &&
    words.every(w => ((r.site_description || "") + " " + (r.site_id || "")).toLowerCase().includes(w)) &&
    (!v.type || r.sample_type === v.type) &&
    (!v.zone || (v.zone === "none" ? r.zone == null : String(r.zone) === v.zone)) &&
    (!v.species || r.species === v.species) &&
    (!v.st || r.st === v.st) &&
    (!v.cc || r.cc === v.cc) &&
    (!v.gene || r.hits.some(h => h[0] === v.gene)) &&
    (!v.qac || r.qac_marker === v.qac));
}
let shown = [];
function drawList() {
  F.forEach(k => $("f-" + k).classList.toggle("set", !!val(k)));
  shown = sorted(matches(), listSort.col, listSort.dir);
  $("count").textContent = plural(shown.length, "isolate") + (shown.length === 1 ? " matches" : " match");
  heads($("list"), LIST, listSort, drawList);
  $("list").tBodies[0].innerHTML = shown.map(r => '<tr class="go" data-id="' + esc(r.isolate_id) + '">' +
    LIST.map(c => "<td" + (c.cls ? ' class="' + c.cls + '"' : "") + ">" + c.html(r) + "</td>").join("") + "</tr>").join("");
  $("list").hidden = !shown.length;
  $("none").hidden = !!shown.length;
  $("csv").disabled = !shown.length;
  if (!shown.length) {
    const hidden = val("id") ? D.isolates.filter(r => idMatch(r, val("id"))).length : 0;
    $("none").textContent = hidden
      ? plural(hidden, "isolate") + ' with "' + val("id") + '" in the ID or LIMS number, hidden by the other filters. Clear all filters and search the number again.'
      : "No isolates match. Filters in use are shaded yellow.";
  }
}
function clearFilters() { F.forEach(k => { $("f-" + k).value = ""; }); }
$("filters").addEventListener("input", drawList);
$("filters").addEventListener("submit", e => e.preventDefault());
$("clear").onclick = () => { clearFilters(); drawList(); $("f-id").focus(); };
document.addEventListener("click", e => {
  const tr = e.target.closest("tr.go");
  if (!tr || e.target.closest("a") || String(getSelection())) return;
  if (tr.dataset.id) location.hash = "isolate/" + encodeURIComponent(tr.dataset.id);
  else openStrain(tr.dataset.plant, tr.dataset.st);
});
$("csv").onclick = () => {
  const cell = v => { v = v == null ? "" : String(v); return /[",\r\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
  const cols = LIST.flatMap(c => c.key === "site_description" ? [{key: "site_id", head: "Site ID"}, c] : [c]);
  const lines = [cols.map(c => cell(c.csv || c.head)).join(",")].concat(
    shown.map(r => cols.map(c => cell(c.key === "date_collected" ? day(r[c.key]) : r[c.key])).join(",")));
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob(["\uFEFF" + lines.join("\r\n") + "\r\n"], {type: "text/csv"}));
  a.download = "Listeria_isolates.csv";
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 5000);
};

/* ---------- strains by plant ---------- */
const STRAINS = [
  {key: "plant_code", head: "Plant", html: r => esc(plantLabel(r.plant_code))},
  {key: "st", head: "ST", html: r => '<a href="#search" data-strain>' + esc(r.st) + "</a>"},
  {key: "cc", head: "CC", html: r => esc(r.cc)},
  {key: "isolates", head: "Isolates", num: 1},
  {key: "site_ids", head: "Different site IDs", num: 1},
  {key: "qac_yes", head: "QAC marker Yes", num: 1},
  {key: "first_collected", head: "First collected", html: r => day(r.first_collected)},
  {key: "last_collected", head: "Last collected", html: r => day(r.last_collected)}
];
const strainSort = {col: null, dir: 1};
function drawStrains() {
  const p = $("s-plant").value;
  $("s-plant").classList.toggle("set", !!p);
  let rows = D.strains.filter(r => !p || r.plant_code === p);
  if (strainSort.col) rows = sorted(rows, strainSort.col, strainSort.dir);
  heads($("strainlist"), STRAINS, strainSort, drawStrains);
  $("strainlist").tBodies[0].innerHTML = rows.map(r =>
    '<tr class="go" data-plant="' + esc(r.plant_code) + '" data-st="' + esc(r.st) + '">' + STRAINS.map(c =>
    "<td" + (c.num ? ' class="n"' : "") + ">" + (c.html ? c.html(r) : esc(r[c.key])) + "</td>").join("") + "</tr>").join("");
  const open = D.isolates.filter(r => (!p || r.plant_code === p) && (r.st === "Novel" || r.st === "Incomplete")).length;
  $("strainnote").textContent = "Click a row to list its isolates. Assigned STs only: " +
    plural(open, "isolate") + " with a Novel or Incomplete ST " + (open === 1 ? "is" : "are") + " not counted here. " +
    "Two plants with the same ST do not necessarily share a strain. Open an isolate to see which others are within " +
    D.related_snps + " SNPs of it.";
}
$("s-plant").onchange = drawStrains;
$("strainlist").addEventListener("click", e => {
  if (!e.target.closest("[data-strain]")) return;
  e.preventDefault();
  const tr = e.target.closest("tr");
  openStrain(tr.dataset.plant, tr.dataset.st);
});
function openStrain(plant, st) {
  clearFilters();
  $("f-plant").value = plant; $("f-st").value = st;
  drawList(); listScroll = 0;
  location.hash = "search";
}

/* ---------- one isolate ---------- */
function whyQac(r) {
  const has = (g, full) => r.hits.some(h => h[0] === g && (!full || h[8]));
  if (r.qac_marker === "Yes") {
    const why = ["qacH", "emrC"].filter(g => has(g, true));
    if (has("bcrB", true) && has("bcrC", true)) why.push("bcrB and bcrC");
    return "complete " + why.join(", ");
  }
  if (r.qac_marker === "Partial")
    return ["qacH", "emrC", "bcrB", "bcrC"].filter(g => has(g)).map(g => g + (has(g, true) ? " complete" : " not complete")).join(", ") +
      (has("bcrB") !== has("bcrC") ? ", " + (has("bcrB") ? "bcrC" : "bcrB") + " not found" : "");
  return "";
}
function drawDetail(r) {
  const row = (k, v) => "<tr><th>" + k + "</th><td>" + (v == null ? "" : v) + "</td></tr>";
  const rel = r.related.map(([id, d]) => ({d, r: byId.get(id)}))
    .sort((a, b) => a.d - b.d || natural(b.r.date_collected || "", a.r.date_collected || ""));
  const per = {};
  rel.forEach(x => { per[x.r.plant_code] = (per[x.r.plant_code] || 0) + 1; });
  let h = '<p class="bar"><button type="button" id="back">\u25C0 Back to list</button></p>' +
    "<h2>" + esc(r.isolate_id) + "</h2><div>" + esc([plantName[r.plant_code], r.site_description, day(r.date_collected)].filter(Boolean).join(", ")) + "</div>" +
    '<div class="cols"><div><h3>Log entry</h3><table class="kv">' +
    row("Isolate ID", esc(r.isolate_id)) + row("LIMS sample", esc(r.lims_sample)) + row("Date collected", day(r.date_collected)) +
    row("Plant", esc(plantLabel(r.plant_code))) + row("Sample type", esc(r.sample_type)) + row("Site ID", esc(r.site_id)) +
    row("Site or product", esc(r.site_description)) + row("Area", esc(r.area)) + row("Zone", esc(r.zone)) +
    row("Species", "<i>" + esc(r.species) + "</i>") + row("Seq run", esc(r.seq_run)) + row("Entered by", esc(r.entered_by)) +
    row("Comments", esc(r.comments)) + row("CAPA #", esc(r.capa)) + "</table></div><div>";
  if (!r.sequenced) {
    h += '<h3>Sequencing</h3><p class="empty">Not sequenced, so there is no ST, gene or related-isolate result.</p></div></div>';
  } else {
    const why = whyQac(r);
    h += '<h3>Sequence type</h3><table class="kv">' +
      row("ST", "<b>" + esc(r.st) + "</b>" + (r.st === "Incomplete" ? " (a gene is missing or partial)" : r.st === "Novel" ? " (all seven genes found, combination has no ST number)" : "")) +
      row("CC", esc(r.cc)) + row("Lineage", esc(r.lineage)) + row("Serogroup", esc(r.serogroup)) +
      row("QAC marker", qac(r.qac_marker) + (why ? " " + esc(why) : "")) +
      row("Result from run", esc(r.current_run) + (r.earlier_runs.length ? " (repeat; replaces the result from " + esc(r.earlier_runs.join(", ")) + ")" : "")) + "</table>" +
      '<h3>Allele calls</h3><div class="scroll"><table class="alleles"><thead><tr>' + r.alleles.map(a => "<th>" + esc(a[0]) + "</th>").join("") +
      "</tr></thead><tbody><tr>" + r.alleles.map(a => "<td>" + esc(a[1]) + "</td>").join("") + "</tr></tbody></table></div>" +
      (/[-?~]/.test(r.alleles.map(a => a[1]).join("")) ? '<p class="note">- missing, ? partial, ~ new allele close to that number</p>' : "") + "</div></div>" +
      "<h3>Gene hits (" + r.hits.length + ")</h3>" + (r.hits.length ? '<div class="scroll"><table><thead><tr><th>Gene</th><th>Description</th><th>Class</th><th>Method</th><th class="n">Coverage %</th><th class="n">Identity %</th></tr></thead><tbody>' +
      r.hits.map(g => "<tr><td><b>" + esc(g[0]) + "</b></td><td>" + esc(g[1]) + '</td><td class="nw">' + (g[4] && g[4] !== "NA" ? esc(g[4]) : esc(g[3]) + ' <span class="muted">(no class given)</span>') +
        '</td><td class="nw">' + esc(g[5]) + (g[8] ? "" : " <b>(not complete)</b>") + '</td><td class="n">' + Number(g[6]).toFixed(2) + '</td><td class="n">' + Number(g[7]).toFixed(2) + "</td></tr>").join("") + "</tbody></table></div>" : '<p class="empty">No gene hits.</p>') +
      "<h3>Related isolates: " + rel.length + " within " + D.related_snps + " SNPs" + (rel.length ? " (" + Object.keys(per).sort().map(p => p + " " + per[p]).join(", ") + ")" : "") + "</h3>" +
      (rel.length ? '<table><thead><tr><th class="n">SNPs</th><th>Isolate ID</th><th>Plant</th><th>Site or product</th><th>Collected</th><th>ST</th></tr></thead><tbody>' +
      rel.map(x => '<tr class="go" data-id="' + esc(x.r.isolate_id) + '"><td class="n"><b>' + x.d + '</b></td><td class="nw">' + link(x.r.isolate_id) + '</td><td class="nw">' +
        esc(plantLabel(x.r.plant_code)) + "</td><td>" + site(x.r) + '</td><td class="nw">' + day(x.r.date_collected) + "</td><td>" + esc(x.r.st) + "</td></tr>").join("") + "</tbody></table>"
      : '<p class="empty">No other sequenced isolate is within ' + D.related_snps + " SNPs.</p>");
  }
  $("detail").innerHTML = h;
  $("back").onclick = () => { location.hash = "search"; };
}

/* ---------- which view is showing (the browser Back button works) ---------- */
let listScroll = 0, view = "";
addEventListener("scroll", () => { if (view === "search") listScroll = scrollY; });
function route() {
  const hash = decodeURIComponent(location.hash.slice(1)), id = hash.startsWith("isolate/") ? hash.slice(8) : "";
  const next = byId.has(id) ? "detail" : hash === "strains" ? "strains" : "search";
  const keep = listScroll;
  view = "";
  if (next === "detail") drawDetail(byId.get(id));
  ["search", "strains", "detail"].forEach(s => { $(s).hidden = s !== next; });
  $("t-search").classList.toggle("on", next !== "strains");
  $("t-strains").classList.toggle("on", next === "strains");
  scrollTo(0, next === "search" ? keep : 0);
  listScroll = keep; view = next;
}
addEventListener("hashchange", route);
const newest = D.isolates.map(r => r.date_collected || "").sort().pop();
$("loaded").textContent = plural(D.isolates.length, "isolate") + ", newest " + day(newest) + ". Runs loaded: " + D.runs.join(", ");
drawList(); drawStrains(); route();
</script>
</body>
</html>
"""


# ---------------------------------------------------------------- main
def main():
    folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
    if not folder.is_dir():
        raise Stop(f"Folder not found: {folder}")
    print(f"Reading files in {folder}")

    # Read and check everything before touching the database.
    plants, lookup, isolates = read_log(folder / LOG_NAME)
    runs = {run: (read_mlst(m), *read_amrfinder(a)) for run, (m, a) in find_runs(folder).items()}
    pairs = read_snps(folder / SNP_NAME)

    new_db = not DB_FILE.exists()
    db = sqlite3.connect(DB_FILE, isolation_level=None)
    db.row_factory = sqlite3.Row
    try:
        for statement in re.sub(r"--.*", "", SCHEMA).split(";"):
            db.execute(statement)
        before = {r[0] for r in db.execute("SELECT isolate_id FROM isolate")}
        had_runs = {r[0] for r in db.execute("SELECT run_id FROM run")}
        old_pairs = {(r[0], r[1]): r[2] for r in db.execute("SELECT * FROM snp_pair")}
        db.execute("BEGIN")
        for table in ("snp_pair", "isolate", "plant", "st_lookup"):
            db.execute(f"DELETE FROM {table}")
        db.executemany("INSERT INTO plant VALUES (?,?,?,?,?)", plants)
        db.executemany("INSERT INTO st_lookup VALUES (?,?,?,?)", lookup)
        cols = list(LOG_COLUMNS.values())
        db.executemany(f"INSERT INTO isolate ({', '.join(cols)}) VALUES ({','.join('?' * len(cols))})",
                       [[rec[c] for c in cols] for rec in isolates.values()])
        for run, (mlst, amr_format, hits) in runs.items():
            load_run(db, run, mlst, amr_format, hits)
        db.executemany("INSERT INTO snp_pair VALUES (?,?,?)", [(a, b, d) for (a, b), d in pairs.items()])
        mark_current(db)
        new_run = bool(had_runs and set(runs) - had_runs)
        cross_checks(db, runs, pairs, snps_unchanged=new_run and pairs == old_pairs)
        gone = sorted(before - set(isolates))
        if gone:
            warn("Were in the last copy of the log but not this one, so they are no longer on the "
                 "page. Is this the full log?", gone[:15] + (["..."] if len(gone) > 15 else []))
        db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        db.close()
        if new_db:
            DB_FILE.unlink(missing_ok=True)
        raise
    write_page(db)

    print("\nLOADED" + ("  (no LmDB.sqlite was here, so a new one was made)" if new_db else ""))
    print(f"  Log: {len(isolates)} isolates ({len(set(isolates) - before)} new)")
    print(f"  SNP pairs: {len(pairs)}")
    for run in sorted((r[0] for r in db.execute("SELECT run_id FROM run")), key=natural):
        r = db.execute("SELECT * FROM run WHERE run_id = ?", (run,)).fetchone()
        samples = db.execute("SELECT COUNT(*) FROM sequence WHERE run_id = ? AND is_control = 0",
                             (run,)).fetchone()[0]
        state = ("already in database, no files this time" if run not in runs
                 else "replaced" if run in had_runs else "new")
        print(f"  {run}: {samples} samples, control ST {r['control_st'] or 'missing'} "
              f"{'OK' if r['control_ok'] else 'NOT OK'} ({state})")
    if not runs:
        print("  No run files found in this folder.")
    print("  QAC marker: " + ", ".join(f"{r[0]} {r[1]}" for r in db.execute(
        "SELECT qac_marker, COUNT(*) FROM v_isolate GROUP BY 1 ORDER BY 2 DESC")))
    db.close()

    print("\nCHECK THESE")
    if not WARNINGS:
        print("  Nothing to check.")
    for message, items in WARNINGS:
        print(f"  * {message}")
        for item in items:
            print(f"      {item}")
    print(f"\nDONE. Copy this file to the shared drive:\n  {PAGE_FILE}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    try:
        main()
    except Stop as problem:
        sys.exit(f"\nSTOPPED, nothing was changed.\n  {problem}")
    except PermissionError as problem:
        sys.exit(f"\nSTOPPED. Windows would not open or write this file. Close it and run this "
                 f"again.\n  {problem.filename}")
    except sqlite3.OperationalError as problem:
        sys.exit(f"\nSTOPPED, nothing was changed. The database is in use or damaged.\n  {problem}")
