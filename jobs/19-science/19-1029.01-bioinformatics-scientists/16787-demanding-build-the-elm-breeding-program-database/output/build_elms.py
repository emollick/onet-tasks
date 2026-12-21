#!/usr/bin/env python3
"""
build_elms.py - builds elms.sqlite (everything) and elms_partner.sqlite (safe to send out)

    python3 build_elms.py                          (looks for a folder called "inputs")
    python3 build_elms.py --inputs DIR --out DIR
    python3 build_elms.py --partner-only           (fresh partner copy from the current elms.sqlite)

Needs Python 3.9+ and three libraries:  pip install openpyxl python-docx pypdf

How it works, in order
    1  read the workbook, log, trials, DNA files and documents as they are
    2  list every tree that ever existed (a re-used tag is a second tree)
    3  load moves, removals, trials and ratings, each tied to the right tree by date
    4  put both labs' DNA on one scale using the two standard trees, group matching samples
    5  decide what each living or dead tree really is (DNA first, label second)
    6  add the views that answer the four questions
    7  build the partner copy as a NEW file from an allowed list, then search it for leaks

The full build starts over from the source files. Once people enter new trees, moves and removals
straight into elms.sqlite, stop running it and use --partner-only instead. If elms.sqlite has been
changed since it was built, the full build refuses to overwrite it unless you add --force.

To look at new dates: UPDATE report_date SET on_date='2027-09-30' WHERE label='as_of';
"""
import argparse, collections, csv, datetime as dt, hashlib, itertools, os, re, sqlite3, sys

# ------------------------------------------------------------------------------------------
# SETTINGS - the things a person decided. Change them here.
# ------------------------------------------------------------------------------------------
REPORT_DATES = {                                   # the views read these from the database
    "grant_start": "2023-12-31",
    "as_of":       "2026-09-30",
}
SETTINGS = [  # key, value, where it comes from
    ("tolerant_max_dieback", 25,  "SOP-07 v2 s.5: average one-year dieback at or below this percentage"),
    ("tolerant_min_ramets",   8,  "SOP-07 v2 s.5: inoculated ramets with a one-year result"),
    ("tolerant_min_years",    2,  "SOP-07 v2 s.5: trial years"),
    ("control_min_dieback",  50,  "OUR DECISION, not in the SOP: a trial year counts only if the susceptible "
                                  "controls averaged at least this one-year dieback"),
    ("dead_of_DED_counts_as", 100, "OUR DECISION, not in the SOP: a ramet killed by DED before the one-year reading "
                                  "is scored as this dieback"),
]
# SOP-07 Appendix A, version 1 classes: class -> (low %, high %, value used in averages)
V1_CLASSES = {0: (0, 0, 0), 1: (1, 10, 5.5), 2: (11, 25, 18), 3: (26, 50, 38), 4: (51, 75, 63), 5: (76, 100, 88)}
PERCENT_FROM = "2021-01-01"                         # SOP-07 s.4: readings from this date are percentages

# The agreements are prose, so their terms are typed here. `must_contain` is checked against the PDF.
AGREEMENTS = [
    dict(id="2003-07", provider="Shenandoah Valley Elm Improvement Cooperative",
         title="Material Transfer Agreement No. 2003-07", signed="2003-03-12", seedlings=1, years=None,
         file="MTA_2003_Shenandoah.pdf",
         terms="Covers the six selections, everything propagated from them, and first-generation seedlings with one of "
               "them as either parent (1.1, 1.2). Later seed generations are free (1.3). No transfer to anyone without "
               "written consent, selection by selection (3.1); a plant that is covered through two selections needs both "
               "consents (3.2). No end date (4.1).",
         credit="Results may be published with acknowledgment of the Cooperative (2.1).",
         must_contain=["Effective March 12, 2003", "prior written consent", "no end date"],
         selections=[("SV-01", "2003-03-12", "dormant scions, 12", "Mt. Jackson ridge tree"),
                     ("SV-02", "2003-03-12", "dormant scions, 12", "Luray mill"),
                     ("SV-03", "2003-03-12", "dormant scions, 12", "Edinburg 7"),
                     ("SV-04", "2003-03-12", "dormant scions, 12", "Stony Creek"),
                     ("SV-05", "2003-03-12", "dormant scions, 12", "Woodstock courthouse"),
                     ("SV-06", "2003-03-12", "dormant scions, 12", "Toms Brook 2")]),
    dict(id="CVES-21-02", provider="Champlain Valley Elm Study",
         title="Plant Material Transfer Agreement CVES-21-02", signed="2021-03-02", seedlings=0, years=5,
         file="MTA_2021_Champlain.pdf",
         terms="Covers the five selections and anything propagated from them without passing through seed (A). Seedlings "
               "belong to the Trust. No transfer to anyone, city agencies included, for five years from each selection's "
               "shipment date; after that the restriction lapses by itself (B).",
         credit="The Trust may publish; the Study asks to be sent the numbers (B).",
         must_contain=["March 16, 2021", "November 15, 2022", "five years from the shipment date"],
         selections=[("CV-01", "2021-03-16", "budwood", None), ("CV-02", "2021-03-16", "budwood", None),
                     ("CV-03", "2021-03-16", "budwood", None),
                     ("CV-04", "2022-11-15", "dormant budwood with flower buds", None),
                     ("CV-05", "2022-11-15", "dormant budwood with flower buds", None)]),
]
CONSENTS = {"SV-02": ("2024-05-01", "Written consent under 3.1: the selection, anything propagated from it and any "
                                    "seedlings out of it may go to anyone.", "SV-02_release.eml", "written consent under 3.1")}

PEOPLE = [("GA", "George Armstrong", "nursery"), ("SG", "Silvia Guzman", "trials"),
          ("TF", "T. Fowler (Tyler)", "started the workbook, 2017"), ("YD", "Yuki Drummond", "database")]
SITES = [("KCY", "Kenilworth container yard", None), ("FLP", "Fort Lincoln plot", None),
         ("ORC", "Oxon Run clone bank", None), ("BLB", "Beltsville lease block (trials)", None),
         ("LNG", "Langdon nursery", "2024-02-29")]

LOCI = ["Uam-02", "Uam-03", "Uam-05", "Uam-07", "Uam-09", "Uam-11", "Uam-14", "Uam-18", "Uam-21", "Uam-26"]
LAB_PATUXENT, LAB_BLUEHERON = "Patuxent Genotyping Core", "Blue Heron Genomics"
STANDARDS = {"STD-Princeton": "Princeton", "PRINCETON": "Princeton",
             "STD-ValleyForge": "Valley Forge", "VALLEYFORGE": "Valley Forge"}
SAME_CLONE_MAX_MISMATCH = 2      # samples differing at 0-2 of 10 loci are one clone. Nothing falls between 2 and 6.
SEEDLING_MAX_MISFIT = 1          # loci at which a seedling may fail to fit its parents (missed peaks)
# Siberian elm (U. pumila) rootstock: fragments this short appear only in the rootstock reference samples
PUMILA_ALLELE_BELOW = {"Uam-07": 113, "Uam-11": 168}

# Partner copy: one-off remarks read by a person and cleared for release. Remarks used on three or more
# trees are stock phrases and pass; any other new remark is left out until it is added here.
PARTNER_REMARKS_OK = {
    "looks different, small leaves", "suckered hard from the base in 2021", "graft union buried when repotted",
    "snapped below first whorl in Feb 2021 ice storm, came back strong from the base",
    "told owner of source tree", "fence line for the new irrigation main",
    "seed spread to dry on the office windowsill", "open pollinated, seed swept up under the tree", "bagged 2/24",
    "bagged 3/2, two trees same morning", "bagged 3/2", "poor set, rain", "first flowers on the 2004 seedlings!",
    "pollen forced from the Nov 2022 budwood", "bag on the north branch torn, replaced same day",
    "MTA on file (2003)", "MTA on file (2021)", "not a clone, every one is different",
    "needs bigger pot", "pulled, chipped", "wood bagged and burned", "roots circling", "stump ground",
}

PROBLEMS = []
def warn(msg):
    PROBLEMS.append(msg); print("  CHECK:", msg)

# ------------------------------------------------------------------------------------------
# SCHEMA
# ------------------------------------------------------------------------------------------
SCHEMA = """
CREATE TABLE report_date(label TEXT PRIMARY KEY, on_date TEXT NOT NULL);
CREATE TABLE setting(key TEXT PRIMARY KEY, value REAL NOT NULL, source TEXT NOT NULL);

CREATE TABLE site(site_code TEXT PRIMARY KEY, name TEXT NOT NULL, closed_on TEXT);

CREATE TABLE clone(                     -- one row per genetically distinct elm in the collection
  clone_id TEXT PRIMARY KEY, dna_confirmed INTEGER NOT NULL);
CREATE TABLE accession(                 -- one row per source: cultivar, survivor, co-op selection
  accession_id TEXT PRIMARY KEY, kind TEXT NOT NULL, name TEXT, received_on TEXT, ploidy TEXT, notes TEXT,
  clone_id TEXT REFERENCES clone(clone_id));
CREATE TABLE source_tree(               -- where a survivor stands and who owns it
  accession_id TEXT PRIMARY KEY REFERENCES accession, place TEXT, lat REAL, lon REAL, {private_phone}
  ok_to_share_location TEXT);

CREATE TABLE agreement(agreement_id TEXT PRIMARY KEY, provider TEXT NOT NULL, title TEXT, signed_on TEXT,
  covers_first_generation_seedlings INTEGER NOT NULL, terms TEXT, credit TEXT);
CREATE TABLE agreement_selection(       -- held_until empty = no end date; released_on = consent given
  accession_id TEXT PRIMARY KEY REFERENCES accession, agreement_id TEXT NOT NULL REFERENCES agreement,
  shipped_on TEXT, supplied_as TEXT, {private_origin} held_until TEXT, released_on TEXT, release_note TEXT);

CREATE TABLE cross_book(                -- recorded parents, and the parents the DNA supports
  cross_id TEXT PRIMARY KEY, seed_parent_recorded TEXT NOT NULL, pollen_parent_recorded TEXT NOT NULL,
  seed_parent_tree TEXT REFERENCES tree(tree_id), spring INTEGER, seed_collected INTEGER, seedlings_kept INTEGER, notes TEXT,
  seed_parent_clone TEXT REFERENCES clone(clone_id), pollen_parent_clone TEXT REFERENCES clone(clone_id),
  parent_basis TEXT);

CREATE TABLE tree(                      -- one row per tree, living or dead. tree_id = tag + which use of that tag
  tree_id TEXT PRIMARY KEY, tag TEXT NOT NULL, tag_use INTEGER NOT NULL,
  accession_id TEXT REFERENCES accession, cross_id TEXT REFERENCES cross_book, seedling_no INTEGER,
  method TEXT, rootstock TEXT, propagated_from TEXT REFERENCES tree(tree_id),
  planted_as_written TEXT, planted_on TEXT NOT NULL CHECK(planted_on GLOB '????-??-??'), planted_is_approximate INTEGER NOT NULL,
  first_site TEXT NOT NULL REFERENCES site, workbook_site TEXT REFERENCES site, plot_row TEXT, plot_pos INTEGER,
  found_dead_on TEXT, workbook_status TEXT, known_from TEXT NOT NULL, notes TEXT,
  UNIQUE(tag, tag_use), UNIQUE(tag, planted_on), CHECK((accession_id IS NULL) <> (cross_id IS NULL)));
CREATE TABLE move(move_id INTEGER PRIMARY KEY, tree_id TEXT NOT NULL REFERENCES tree, moved_on TEXT NOT NULL CHECK(moved_on GLOB '????-??-??'),
  from_site TEXT NOT NULL REFERENCES site, to_site TEXT NOT NULL REFERENCES site {private_by});
CREATE TABLE removal(tree_id TEXT PRIMARY KEY REFERENCES tree, removed_on TEXT NOT NULL CHECK(removed_on GLOB '????-??-??'),
  site_code TEXT REFERENCES site, cause TEXT, remarks TEXT {private_by});

CREATE TABLE trial(trial_year INTEGER PRIMARY KEY, inoculated_on TEXT, inoculum TEXT, read_4wk_on TEXT, read_1yr_on TEXT,
  control_dieback REAL, counts INTEGER, /* 1 = controls fell sick, use it; set by hand for new trials */ why TEXT {private_lead});
CREATE TABLE trial_tree(trial_year INTEGER REFERENCES trial, tree_id TEXT REFERENCES tree, sheet_row INTEGER,
  block INTEGER, treatment TEXT NOT NULL CHECK(treatment IN ('fungus','water')), clone_as_written TEXT,
  caliper REAL, caliper_unit TEXT, caliper_cm REAL, remarks TEXT, PRIMARY KEY(trial_year, tree_id));
CREATE TABLE rating(                    -- value_as_written is never altered; percent is what the averages use
  trial_year INTEGER, tree_id TEXT, reading TEXT CHECK(reading IN ('4 weeks','1 year')), value_as_written REAL,
  scale TEXT, percent REAL, percent_low REAL, percent_high REAL, basis TEXT NOT NULL,
  PRIMARY KEY(trial_year, tree_id, reading), FOREIGN KEY(trial_year, tree_id) REFERENCES trial_tree);

CREATE TABLE lab(lab TEXT PRIMARY KEY, note TEXT);
CREATE TABLE dna_plate(plate TEXT PRIMARY KEY, lab TEXT REFERENCES lab, run_date TEXT, trust_samples INTEGER, primer_lot TEXT);
CREATE TABLE dna_sample(sample_id TEXT PRIMARY KEY, tree_id TEXT REFERENCES tree, tag_as_written TEXT, collected_on TEXT,
  tissue TEXT, lab TEXT REFERENCES lab, comment TEXT {private_collected});
CREATE TABLE dna_peak(                  -- both labs exactly as reported. size empty = that locus failed
  lab TEXT REFERENCES lab, sample_name TEXT, run_date TEXT, plate TEXT REFERENCES dna_plate, well TEXT, locus TEXT, dye TEXT,
  peak_no INTEGER, size REAL, height INTEGER, comment TEXT);
CREATE TABLE dna_scale(                 -- Blue Heron size minus this = Patuxent allele
  primer_lot TEXT, locus TEXT, dye TEXT, shift_bp REAL, standard_peaks INTEGER, worst_misfit_bp REAL, PRIMARY KEY(primer_lot, locus));
CREATE TABLE dna_allele(sample_id TEXT REFERENCES dna_sample, locus TEXT, allele INTEGER, PRIMARY KEY(sample_id, locus, allele)) WITHOUT ROWID;
CREATE TABLE dna_result(sample_id TEXT PRIMARY KEY REFERENCES dna_sample, loci_read INTEGER, genotype TEXT NOT NULL,
  reads_as TEXT, agrees_with_label INTEGER);
CREATE TABLE seedling_check(sample_id TEXT PRIMARY KEY REFERENCES dna_sample, cross_id TEXT REFERENCES cross_book, loci_compared INTEGER,
  misfits_recorded_parents INTEGER, misfits_dna_parents INTEGER, verdict TEXT);

CREATE TABLE tree_identity(             -- what each tree really is
  tree_id TEXT PRIMARY KEY REFERENCES tree, label TEXT NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('clone','cross seedling','control seedling','rootstock')),
  clone_id TEXT REFERENCES clone, basis TEXT NOT NULL, label_wrong INTEGER NOT NULL);
CREATE INDEX ix_tree_tag ON tree(tag); CREATE INDEX ix_move ON move(tree_id, moved_on);
CREATE INDEX ix_peak ON dna_peak(sample_name, locus); CREATE INDEX ix_ident ON tree_identity(clone_id);
"""
PRIVATE = {  # columns that exist only in the full database
    "private_phone": "owner_phone TEXT,", "private_origin": "origin TEXT,", "private_by": ", done_by TEXT REFERENCES person(initials)",
    "private_lead": ", lead TEXT", "private_collected": ", collected_by TEXT REFERENCES person(initials)"}
SCHEMA_FULL_ONLY = """
CREATE TABLE build_info(fingerprint TEXT);      -- lets the script notice that someone has edited the database
CREATE TABLE person(initials TEXT PRIMARY KEY, name TEXT, role TEXT);
CREATE TABLE document(file TEXT PRIMARY KEY, title TEXT, full_text TEXT NOT NULL);
CREATE TABLE source_file(file TEXT PRIMARY KEY, sha256 TEXT, rows_read INTEGER, goes_into TEXT);
CREATE TABLE decision(decision_id INTEGER PRIMARY KEY, topic TEXT, what_we_did TEXT, why TEXT, effect TEXT);
CREATE TABLE to_do(to_do_id INTEGER PRIMARY KEY, who TEXT, what TEXT, why TEXT);
"""

VIEWS = """
CREATE VIEW tree_on_date AS             -- every tree on every report date: was it alive, and where
SELECT d.label, d.on_date, t.tree_id, t.tag,
  (t.planted_on <= d.on_date AND NOT EXISTS (SELECT 1 FROM removal r WHERE r.tree_id = t.tree_id AND r.removed_on <= d.on_date)
     AND (t.found_dead_on IS NULL OR t.found_dead_on > d.on_date)) AS living,
  COALESCE((SELECT m.to_site FROM move m WHERE m.tree_id = t.tree_id AND m.moved_on <= d.on_date
            ORDER BY m.moved_on DESC, m.move_id DESC LIMIT 1), t.first_site) AS site_code
FROM report_date d CROSS JOIN tree t;

CREATE VIEW q1_living_trees_by_site AS
WITH n AS (SELECT site_code, SUM(label='grant_start') a, SUM(label='as_of') b FROM tree_on_date WHERE living GROUP BY site_code)
SELECT site_code, name AS site, living_at_grant_start, living_at_as_of, grant_start, as_of FROM (
  SELECT s.site_code, s.name, COALESCE(a,0) living_at_grant_start, COALESCE(b,0) living_at_as_of, 0 AS last_row FROM site s LEFT JOIN n USING(site_code)
  UNION ALL SELECT 'ALL', 'All sites', SUM(a), SUM(b), 1 FROM n)
CROSS JOIN (SELECT MAX(CASE label WHEN 'grant_start' THEN on_date END) grant_start, MAX(CASE label WHEN 'as_of' THEN on_date END) as_of FROM report_date)
ORDER BY last_row, name;

CREATE VIEW q2_living_clones AS         -- one row per genetically different elm alive in the collection
SELECT i.clone_id, COUNT(*) AS living_trees, c.dna_confirmed,
  (SELECT group_concat(accession_id, ' = ') FROM (SELECT accession_id FROM accession a WHERE a.clone_id = i.clone_id ORDER BY accession_id)) AS recorded_as,
  group_concat(t.tag, ' ') AS tags
FROM tree_on_date t JOIN tree_identity i USING(tree_id) JOIN clone c USING(clone_id)
WHERE t.label='as_of' AND t.living AND i.kind='clone' GROUP BY i.clone_id ORDER BY i.clone_id;

CREATE VIEW q2_living_clone_count AS
SELECT (SELECT on_date FROM report_date WHERE label='as_of') AS as_of, COUNT(*) AS different_elms_alive,
  SUM(dna_confirmed) AS confirmed_by_dna, SUM(1-dna_confirmed) AS not_yet_dna_tested, SUM(living_trees) AS living_trees,
  SUM(living_trees=1) AS down_to_one_tree FROM q2_living_clones;

CREATE VIEW q3_all_clones_scored AS     -- every clone ever inoculated, against the SOP-07 standard
WITH s AS (SELECT MAX(CASE key WHEN 'tolerant_max_dieback' THEN value END) mx, MAX(CASE key WHEN 'tolerant_min_ramets' THEN value END) mr,
                  MAX(CASE key WHEN 'tolerant_min_years' THEN value END) my FROM setting),
r AS (SELECT i.clone_id, g.trial_year, g.percent, g.percent_low, g.percent_high, tr.counts, g.basis
      FROM rating g JOIN trial_tree x USING(trial_year, tree_id) JOIN trial tr USING(trial_year) JOIN tree_identity i USING(tree_id)
      WHERE g.reading='1 year' AND x.treatment='fungus' AND i.kind='clone'),
a AS (SELECT clone_id, SUM(counts AND percent IS NOT NULL) ramets, COUNT(DISTINCT CASE WHEN counts AND percent IS NOT NULL THEN trial_year END) years,
        AVG(CASE WHEN counts THEN percent END) av, AVG(CASE WHEN counts THEN percent_low END) lo, AVG(CASE WHEN counts THEN percent_high END) hi,
        SUM(counts AND basis LIKE 'killed%') died, SUM(counts AND percent IS NULL) lost, SUM(NOT counts) failed_year FROM r GROUP BY clone_id)
SELECT a.clone_id, (SELECT group_concat(accession_id, ' = ') FROM (SELECT accession_id FROM accession c WHERE c.clone_id=a.clone_id ORDER BY accession_id)) AS recorded_as,
  ramets, years AS trial_years,
  (SELECT group_concat(y, ', ') FROM (SELECT DISTINCT trial_year y FROM r WHERE r.clone_id=a.clone_id AND counts AND percent IS NOT NULL ORDER BY y)) AS which_years,
  ROUND(av,1) AS average_dieback_pct, ROUND(lo,1) AS lowest_possible, ROUND(hi,1) AS highest_possible,
  died AS killed_before_reading, lost AS lost_to_other_causes, failed_year AS ramets_in_failed_year,
  CASE WHEN av<=mx AND ramets>=mr AND years>=my THEN 1 ELSE 0 END AS meets_standard,
  CASE WHEN av<=mx AND ramets>=mr AND years>=my THEN 'meets the standard'
       WHEN ramets=0 THEN 'no usable result' WHEN av>mx THEN 'average too high'
       ELSE 'average is low enough but too few ' || CASE WHEN ramets<mr AND years<my THEN 'ramets and years' WHEN ramets<mr THEN 'ramets' ELSE 'years' END END AS verdict
FROM a CROSS JOIN s ORDER BY meets_standard DESC, av;

CREATE VIEW q3_tolerant_clones AS
SELECT clone_id, recorded_as, ramets, trial_years, which_years, average_dieback_pct FROM q3_all_clones_scored WHERE meets_standard ORDER BY average_dieback_pct;

CREATE VIEW selection_status AS         -- is each co-op selection still restricted on the as_of date
SELECT s.accession_id, a.agreement_id, a.provider, a.covers_first_generation_seedlings AS covers_seedlings, s.held_until, s.released_on,
  NOT ((s.released_on IS NOT NULL AND s.released_on <= d.on_date) OR (s.held_until IS NOT NULL AND s.held_until <= d.on_date)) AS restricted
FROM agreement_selection s JOIN agreement a USING(agreement_id) JOIN report_date d ON d.label='as_of';

CREATE VIEW tree_restriction AS         -- which restricted selections reach each tree: itself, or a parent of a first-generation seedling
SELECT t.tree_id, s.accession_id AS selection, s.agreement_id, s.held_until, 'is ' || s.accession_id AS how
FROM tree t JOIN tree_identity i USING(tree_id) JOIN selection_status s ON s.accession_id = i.clone_id WHERE s.restricted AND i.kind='clone'
UNION
SELECT t.tree_id, s.accession_id, s.agreement_id, s.held_until, 'seedling of ' || s.accession_id
FROM tree t JOIN cross_book c USING(cross_id) JOIN selection_status s ON s.accession_id IN (c.seed_parent_clone, c.pollen_parent_clone)
WHERE s.restricted AND s.covers_seedlings;

CREATE VIEW q4_kenilworth_yard AS       -- every living tree in the yard with a verdict
SELECT t.tag, i.label, CASE i.kind WHEN 'clone' THEN i.clone_id WHEN 'rootstock' THEN 'Siberian elm rootstock' ELSE i.label END AS really_is,
  CASE WHEN i.kind='rootstock' THEN 'NO' WHEN r.how IS NOT NULL THEN 'NO' WHEN x.tree_id IS NOT NULL THEN 'HOLD' ELSE 'YES' END AS hand_over,
  CASE WHEN i.kind='rootstock' THEN 'graft has died; this is the Siberian elm rootstock'
       WHEN r.how IS NOT NULL THEN r.how || ' (agreement ' || r.agreement_id || COALESCE(', until ' || r.held_until, '') || ')'
       WHEN x.tree_id IS NOT NULL THEN 'free to give, but inoculated with live Dutch elm disease in ' || x.y
       ELSE 'free to give' END AS reason,
  i.label_wrong, i.basis AS identity_rests_on, COALESCE(q.verdict, 'never tested') AS tolerance_result, b.planted_on
FROM tree_on_date t JOIN tree b USING(tree_id) JOIN tree_identity i USING(tree_id)
LEFT JOIN (SELECT tree_id, group_concat(how, ' and ') how, MIN(agreement_id) agreement_id, MAX(held_until) held_until FROM tree_restriction GROUP BY tree_id) r USING(tree_id)
LEFT JOIN (SELECT tree_id, MAX(trial_year) y FROM trial_tree WHERE treatment='fungus' GROUP BY tree_id) x USING(tree_id)
LEFT JOIN q3_all_clones_scored q ON q.clone_id = i.clone_id
WHERE t.label='as_of' AND t.living AND t.site_code='KCY' ORDER BY t.tag;

CREATE VIEW q4_city_trees AS            -- the load list
SELECT tag, really_is AS tree, label AS tag_label_says, label_wrong, tolerance_result FROM q4_kenilworth_yard WHERE hand_over='YES' ORDER BY tag;

CREATE VIEW q4_city_count AS
SELECT hand_over, COUNT(*) AS trees FROM q4_kenilworth_yard GROUP BY hand_over ORDER BY hand_over DESC;
"""

# Trees and accessions typed in later get an identity automatically, so questions 2 to 4 do not miss them.
TRIGGERS = """
CREATE TRIGGER new_accession AFTER INSERT ON accession WHEN NEW.clone_id IS NULL AND NEW.kind IN ('cultivar','survivor','co-op selection') BEGIN
  INSERT OR IGNORE INTO clone VALUES(NEW.accession_id, 0);
  UPDATE accession SET clone_id = NEW.accession_id WHERE accession_id = NEW.accession_id;
END;
CREATE TRIGGER new_tree AFTER INSERT ON tree BEGIN
  INSERT INTO tree_identity(tree_id, label, kind, clone_id, basis, label_wrong)
  SELECT NEW.tree_id, COALESCE(NEW.accession_id, NEW.cross_id || ' #' || NEW.seedling_no, NEW.cross_id),
    CASE WHEN NEW.cross_id IS NOT NULL THEN 'cross seedling' WHEN a.clone_id IS NULL THEN 'control seedling' ELSE COALESCE(m.kind, 'clone') END,
    CASE WHEN NEW.cross_id IS NULL AND a.clone_id IS NOT NULL THEN CASE WHEN m.tree_id IS NULL THEN a.clone_id ELSE m.clone_id END END,
    CASE WHEN m.tree_id IS NULL THEN 'label' ELSE 'DNA of the tree it was cut from' END,
    CASE WHEN m.tree_id IS NULL THEN 0 ELSE m.clone_id IS NOT a.clone_id END
  FROM (SELECT 1) LEFT JOIN accession a ON a.accession_id = NEW.accession_id
  LEFT JOIN tree_identity m ON m.tree_id = NEW.propagated_from AND m.basis <> 'label' AND NEW.cross_id IS NULL;
END;
"""

def fingerprint(db):
    h = hashlib.sha256()
    for line in db.iterdump():
        if "build_info" not in line: h.update(line.encode())
    return h.hexdigest()

# ------------------------------------------------------------------------------------------
# small helpers
# ------------------------------------------------------------------------------------------
def iso(v):
    """Excel date, ISO text or m/d/yyyy text -> yyyy-mm-dd"""
    if v is None or v == "": return None
    if isinstance(v, (dt.datetime, dt.date)): return v.strftime("%Y-%m-%d")
    for f in ("%Y-%m-%d", "%m/%d/%Y"):
        try: return dt.datetime.strptime(v.strip(), f).strftime("%Y-%m-%d")
        except ValueError: pass
    raise ValueError(f"cannot read date {v!r}")

def planted(v):
    """returns (as written, date used, approximate?). 'spring 2003' -> Apr 15, 'fall 2003' -> Oct 15"""
    if isinstance(v, str):
        m = re.fullmatch(r"(spring|fall) (\d{4})", v.strip())
        if m: return v, f"{m[2]}-{'04' if m[1] == 'spring' else '10'}-15", 1
    return iso(v), iso(v), 0

def clean(v):
    return None if v is None or (isinstance(v, str) and not v.strip()) else (v.strip() if isinstance(v, str) else v)

def sheet(ws, header_row=1):
    rows = list(ws.iter_rows(values_only=True))
    head = [str(h) for h in rows[header_row - 1] if h is not None]
    return [(n, dict(zip(head, map(clean, r)))) for n, r in enumerate(rows[header_row:], header_row + 1) if any(c is not None for c in r)]

def doc_text(path):
    if path.endswith(".pdf"):
        import pypdf
        return "\n".join(p.extract_text() for p in pypdf.PdfReader(path).pages)
    if path.endswith(".docx"):
        import docx
        d = docx.Document(path)
        return "\n".join(p.text for p in d.paragraphs) + "".join("\n" + " | ".join(c.text for c in r.cells) for t in d.tables for r in t.rows)
    return open(path, encoding="utf-8").read()

def insert(db, table, rows):
    """rows: list of dicts with the same keys"""
    rows = list(rows)
    if not rows: return
    k = list(rows[0])
    db.executemany(f"INSERT INTO {table}({','.join(k)}) VALUES({','.join(':' + c for c in k)})", rows)

# ------------------------------------------------------------------------------------------
# the full database
# ------------------------------------------------------------------------------------------
def build_full(inp, out):
    import openpyxl
    f = lambda n: os.path.join(inp, n)
    if os.path.exists(out): os.remove(out)
    db = sqlite3.connect(out)
    db.executescript(SCHEMA_FULL_ONLY + SCHEMA.format(**PRIVATE))
    db.execute("PRAGMA foreign_keys=OFF")                # parents load after children in places; checked at the end
    files = collections.OrderedDict()                    # file -> (rows, where it went)

    wb = openpyxl.load_workbook(f("PET_nursery_workbook.xlsx"), data_only=True)
    acc, trees_x, moves, crosses = (sheet(wb[n]) for n in ("Accessions", "Trees", "Moves", "Crosses"))
    log = list(csv.DictReader(open(f("removals_log.csv"), encoding="utf-8", newline="")))
    files["PET_nursery_workbook.xlsx"] = (len(acc) + len(trees_x) + len(moves) + len(crosses), "accession, source_tree, tree, move, cross_book, document")
    files["removals_log.csv"] = (len(log), "removal (and tree, for tags that were later re-used)")

    insert(db, "report_date", [dict(label=k, on_date=v) for k, v in REPORT_DATES.items()])
    insert(db, "setting", [dict(key=a, value=b, source=c) for a, b, c in SETTINGS])
    insert(db, "person", [dict(initials=a, name=b, role=c) for a, b, c in PEOPLE])
    insert(db, "site", [dict(site_code=a, name=b, closed_on=c) for a, b, c in SITES])

    # --- documents
    texts = {}
    for n, title in [("MTA_2003_Shenandoah.pdf", "Agreement 2003-07"), ("MTA_2021_Champlain.pdf", "Agreement CVES-21-02"),
                     ("SV-02_release.eml", "Consent for SV-02, forwarded by J. Rice"), ("RE_nursery_records.eml", "G. Armstrong on tags, the log and Langdon"),
                     ("SOP-07_DED_inoculation_v2.docx", "SOP-07 version 2"), ("BlueHeron_run_report.pdf", "Blue Heron run summary 2022-2026")]:
        texts[n] = doc_text(f(n)); files[n] = (None, "document")
    readme = "\n".join(str(r[0]) for r in wb["READ ME"].iter_rows(values_only=True) if r[0])
    db.executemany("INSERT INTO document VALUES(?,?,?)", [(n, t, texts[n]) for n, t in
        [("MTA_2003_Shenandoah.pdf", "Agreement 2003-07"), ("MTA_2021_Champlain.pdf", "Agreement CVES-21-02"), ("SV-02_release.eml", "Consent for SV-02"),
         ("RE_nursery_records.eml", "G. Armstrong on tags, the log and Langdon"), ("SOP-07_DED_inoculation_v2.docx", "SOP-07 version 2"),
         ("BlueHeron_run_report.pdf", "Blue Heron run summary 2022-2026")]] + [("PET_nursery_workbook.xlsx / READ ME", "Workbook notes and codes", readme)])

    # --- agreements (typed above; make sure the documents still say so)
    squash = lambda s: re.sub(r"\s+", " ", s)
    files["MTA_2003_Shenandoah.pdf"] = files["MTA_2021_Champlain.pdf"] = (None, "agreement, agreement_selection, document")
    files["SV-02_release.eml"] = (None, "agreement_selection.released_on, document")
    for a in AGREEMENTS:
        for m in a["must_contain"]:
            if m not in squash(texts[a["file"]]): warn(f"{a['file']} no longer contains {m!r}; re-read it and fix AGREEMENTS")
        insert(db, "agreement", [dict(agreement_id=a["id"], provider=a["provider"], title=a["title"], signed_on=a["signed"],
               covers_first_generation_seedlings=a["seedlings"], terms=a["terms"], credit=a["credit"])])
        for s, shipped, form, origin in a["selections"]:
            c = CONSENTS.get(s)
            if c and c[3] not in squash(texts[c[2]]).replace("our ", ""): warn(f"consent wording for {s} not found in {c[2]}")
            until = f"{int(shipped[:4]) + a['years']}{shipped[4:]}" if a["years"] else None
            insert(db, "agreement_selection", [dict(accession_id=s, agreement_id=a["id"], shipped_on=shipped, supplied_as=form, origin=origin,
                   held_until=until, released_on=c[0] if c else None, release_note=c[1] if c else None)])

    # --- accessions
    kind, received = {}, {}
    for _, r in acc:
        a = r["Accession"]; kind[a] = r["Type"]; received[a] = iso(r["Received"]); wild = r["Type"] == "survivor"
        insert(db, "accession", [dict(accession_id=a, kind=r["Type"], name=None if wild else r["Name / where"], received_on=received[a],
                                      ploidy=r["Ploidy"], notes=r["Notes"], clone_id=None)])
        if wild:
            insert(db, "source_tree", [dict(accession_id=a, place=r["Name / where"], lat=r["Lat"], lon=r["Lon"], owner_phone=r["Owner phone"],
                                            ok_to_share_location=r["OK to share location?"])])
    cross_ids = {r["Cross"] for _, r in crosses}

    # --- trees. The log is the authority on removals. A log line whose tree is not the one now on the workbook
    #     line (different accession or planting date) is an earlier tree whose tag was hung again.
    recs, by_tag = [], collections.defaultdict(list)
    def add_tree(tag, label, seedling, plant, **k):
        w, d, approx = planted(plant)
        t = dict(tag=tag, label=label, seedling=int(seedling) if seedling else None, w=w, d=d, approx=approx, removed=None, **k)
        recs.append(t); by_tag[tag].append(t); return t
    for _, r in trees_x:
        add_tree(str(r["Tag"]).zfill(4), r["Accession"], r["Seedling"], r["Planted"], x=r, src="workbook")
    reused = 0
    for r in log:
        tag = r["tag"].zfill(4); _, d, _ = planted(r["planted"])
        hit = [t for t in by_tag[tag] if t["label"] == r["accession"] and t["d"] == d and str(t["seedling"] or "") == r["seedling"]]
        if hit: t = hit[0]
        else:
            t = add_tree(tag, r["accession"], r["seedling"], r["planted"], x=None, src="removals log (tag since re-used)"); reused += 1
        if t["removed"]: warn(f"tag {tag} removed twice in the log")
        t["removed"] = iso(r["removed"]); t["log"] = r
    for tag, ts in by_tag.items():
        ts.sort(key=lambda t: t["d"])
        for n, t in enumerate(ts, 1):
            t["use"] = n; t["id"] = f"{tag}.{n}"
            if n > 1 and not (ts[n - 2]["removed"] and ts[n - 2]["removed"] <= t["d"]): warn(f"tag {tag}: two trees at once")
    def tree_at(tag, date, what):
        """the tree that carried this tag on this date"""
        c = [t for t in by_tag.get(tag, []) if t["d"] <= date and (t["removed"] is None or t["removed"] >= date)]
        if len(c) != 1: warn(f"{what}: {len(c)} trees carried tag {tag} on {date}"); return None
        return c[0]

    mv = collections.defaultdict(list)
    for n, (_, r) in enumerate(moves, 1):
        t = tree_at(str(r["Tag"]).zfill(4), iso(r["Date"]), "move")
        mv[t["id"]].append(dict(move_id=n, tree_id=t["id"], moved_on=iso(r["Date"]), from_site=r["From"], to_site=r["To"], done_by=r["By"]))
    for t in recs:
        x = t["x"] or {}; m = sorted(mv[t["id"]], key=lambda m: m["moved_on"])
        last = x.get("Site") or t["log"]["site"]
        for a, b in zip(m, m[1:]):
            if a["to_site"] != b["from_site"]: warn(f"{t['id']}: moves do not join up")
        if m and m[-1]["to_site"] != last: warn(f"{t['id']}: last move and recorded site differ")
        mother = None
        if x.get("Prop from"):
            mother = tree_at(x["Prop from"], t["d"], f"mother of {t['id']}")
            if mother and mother["label"] != t["label"]: warn(f"{t['id']} is labeled {t['label']} but was cut from a {mother['label']}")
        t["mother"] = mother
        if x.get("Status") == "removed" and not t["removed"]: warn(f"{t['id']} is 'removed' in the workbook but not in the log")
        fd = re.search(r"found dead (\d+/\d+/\d+)", x.get("Notes") or "")
        cross = t["label"] in cross_ids
        insert(db, "tree", [dict(tree_id=t["id"], tag=t["tag"], tag_use=t["use"], accession_id=None if cross else t["label"],
               cross_id=t["label"] if cross else None, seedling_no=t["seedling"], method=x.get("Method"), rootstock=x.get("Rootstock"),
               propagated_from=mother and mother["id"], planted_as_written=t["w"], planted_on=t["d"], planted_is_approximate=t["approx"],
               first_site=m[0]["from_site"] if m else last, workbook_site=x.get("Site"), plot_row=x.get("Row"), plot_pos=x.get("Pos"),
               found_dead_on=iso(fd[1]) if fd else None, workbook_status=x.get("Status"), known_from=t["src"], notes=x.get("Notes"))])
        insert(db, "move", m)
        if t["removed"]:
            l = t["log"]
            insert(db, "removal", [dict(tree_id=t["id"], removed_on=t["removed"], site_code=l["site"], cause=l["cause"], remarks=l["remarks"] or None, done_by=l["by"])])

    # --- trials
    tw = openpyxl.load_workbook(f("DED_trials_2019-2025.xlsx"), data_only=True); n_trial = 0
    alias = {"V. Forge": "Valley Forge", "seedling": "SUS-OP"}
    for ws in tw:
        year = int(ws.title); top = {str(r[0]): r for r in ws.iter_rows(max_row=3, values_only=True)}
        inoc = iso(top["Inoculated"][1]); body = [(n, r) for n, r in sheet(ws, 5) if isinstance(r.get("Tag"), int)]
        col = lambda *starts: next(h for h in body[0][1] if h.lower().startswith(starts))
        c4, c1, cc = col("4 wk", "foliar"), col("1 yr", "dieback"), col("cal")
        def read_on(h):
            m = re.search(r"(\d+/\d+)(/\d+)?", h); return iso(m[0] if m[2] else f"{m[1]}/{year}") if m else None
        d4, d1 = read_on(c4), read_on(c1)
        # 2019 headings carry no dates: 4 weeks and 1 year after inoculation, both before the 2021 change of scale
        s4, s1 = ("percent" if (d or f"{year + k}-06-30") >= PERCENT_FROM else "version 1 class" for d, k in ((d4, 0), (d1, 1)))
        insert(db, "trial", [dict(trial_year=year, inoculated_on=inoc, inoculum=top["Inoculum"][1], read_4wk_on=d4, read_1yr_on=d1,
                                  control_dieback=None, counts=None, why=None, lead=next((c for c in next(ws.iter_rows(max_row=1, values_only=True))[1:] if c), None))])
        for n, r in body:
            n_trial += 1; tag = f"{r['Tag']:04d}"; t = tree_at(tag, inoc, f"trial {year}")
            w = r.get("Clone"); want = re.sub(r"^PET (\d\d)$", r"PET-0\1", alias.get(w, w)) if w else None
            if want and want != t["label"]: warn(f"trial {year} tag {tag}: sheet says {w}, records say {t['label']}")
            unit = "in" if "(in)" in cc else "cm"; cal = r[cc]
            insert(db, "trial_tree", [dict(trial_year=year, tree_id=t["id"], sheet_row=n, block=r.get("Blk", r.get("Block")),
                   treatment={"I": "fungus", "ONU": "fungus", "C": "water", "W": "water"}[r.get("Trt", r.get("Treatment"))], clone_as_written=w,
                   caliper=cal, caliper_unit=unit, caliper_cm=round(cal * 2.54, 1) if unit == "in" else cal, remarks=r.get("Remarks"))])
            for reading, v, scale in (("4 weeks", r[c4], s4), ("1 year", r[c1], s1)):
                lo = hi = p = v; basis = "read"
                if v is None:
                    cause = t["log"]["cause"] if t["removed"] else None; due = d1 or f"{year + 1}-06-30"
                    if reading == "1 year" and cause == "DED" and t["removed"] <= due:
                        lo = hi = p = dict((a, b) for a, b, _ in SETTINGS)["dead_of_DED_counts_as"]; basis = "killed by DED before the reading"
                    else: basis = f"no result: lost to {cause}" if cause else "no result"
                elif scale != "percent": lo, hi, p = V1_CLASSES[int(v)]
                insert(db, "rating", [dict(trial_year=year, tree_id=t["id"], reading=reading, value_as_written=v, scale=scale, percent=p,
                                           percent_low=lo, percent_high=hi, basis=basis)])
    files["DED_trials_2019-2025.xlsx"] = (n_trial, "trial, trial_tree, rating")
    floor = dict((a, b) for a, b, _ in SETTINGS)["control_min_dieback"]
    for y, m in db.execute("""SELECT trial_year, AVG(percent) FROM rating JOIN trial_tree USING(trial_year,tree_id) JOIN tree USING(tree_id)
                              WHERE reading='1 year' AND treatment='fungus' AND accession_id='SUS-OP' GROUP BY 1""").fetchall():
        db.execute("UPDATE trial SET control_dieback=?, counts=?, why=? WHERE trial_year=?", (round(m, 1), int(m >= floor),
                   "susceptible controls fell sick, so the infection worked" if m >= floor else
                   "susceptible controls stayed healthy, so the infection did not take and nobody was tested", y))

    # --- DNA: raw files
    insert(db, "lab", [dict(lab=LAB_PATUXENT, note="Project PGC-0418, 2018-2021. Whole-number allele lengths as called. -9 = failed after two attempts"),
                       dict(lab=LAB_BLUEHERON, note="2022-2026. Unrounded fragment sizes. NP = no peaks on the original and one repeat")])
    lot = {}
    for p, d, n, l in re.findall(r"(P\d\d)\s+(\d{4}-\d\d-\d\d)\s+(\d+)\s+(BH-\d+)", texts["BlueHeron_run_report.pdf"]):
        lot[p] = l; insert(db, "dna_plate", [dict(plate=p, lab=LAB_BLUEHERON, run_date=d, trust_samples=int(n), primer_lot=l)])
    samples = list(csv.DictReader(open(f("dna_samples.csv"), encoding="utf-8", newline=""))); st = {}
    for r in samples:
        t = tree_at(r["tag"].zfill(4), r["collected"], f"sample {r['sample_id']}") if r["tag"] else None
        st[r["sample_id"]] = t
        insert(db, "dna_sample", [dict(sample_id=r["sample_id"], tree_id=t and t["id"], tag_as_written=r["tag"] or None, collected_on=r["collected"],
               tissue=r["tissue"], lab=r["sent_to"], comment=r["comment"] or None, collected_by=r["collected_by"])])
    G, std, peaks = {}, {}, []                           # G[sample][locus] = frozenset of alleles, or None if failed
    pat = [l for l in open(f("ssr_patuxent_2018-2021.csv"), encoding="utf-8", newline="").read().splitlines() if not l.startswith("#")]
    for r in csv.DictReader(pat):
        s = r["sample_id"]; g = {}
        for L in LOCI:
            v = [int(r[f"{L}_{c}"]) for c in "abcd" if r[f"{L}_{c}"].strip()]; bad = not v or -9 in v
            g[L] = None if bad else frozenset(v)
            for n, a in enumerate([None] if bad else v, 1):
                peaks.append(dict(lab=LAB_PATUXENT, sample_name=s, run_date=r["run_date"], plate=None, well=None, locus=L, dye=None, peak_no=n, size=a,
                                  height=None, comment="-9" if bad else None))
        if s in STANDARDS:
            if std.setdefault(STANDARDS[s], g) != g: warn(f"Patuxent standard {s} differs between runs")
        else: G[s] = g
    bh = list(csv.DictReader(open(f("ssr_blueheron_2022-2026.txt"), encoding="utf-8", newline=""), delimiter="\t")); diffs = collections.defaultdict(list); dye = {}
    sizes = lambda r: [float(r[f"Size {i}"]) for i in range(1, 5) if r[f"Size {i}"].strip()]
    for r in bh:
        v = sizes(r); k = (lot[r["Plate"]], r["Marker"]); dye[k] = r["Dye"]
        for n, a in enumerate(v or [None], 1):
            peaks.append(dict(lab=LAB_BLUEHERON, sample_name=r["Sample Name"], run_date=r["Run Date"], plate=r["Plate"], well=r["Well"], locus=r["Marker"],
                              dye=r["Dye"], peak_no=n, size=a, height=int(r[f"Height {n}"]) if a else None, comment=r["Comment"] or None))
        if r["Sample Name"] in STANDARDS:
            ref = sorted(std[STANDARDS[r["Sample Name"]]][r["Marker"]])
            if len(ref) != len(v): warn(f"standard on plate {r['Plate']} {r['Marker']}: {len(v)} peaks, expected {len(ref)}")
            else: diffs[k] += [a - b for a, b in zip(v, ref)]
    insert(db, "dna_peak", peaks)
    shift = {k: sum(v) / len(v) for k, v in diffs.items()}
    insert(db, "dna_scale", [dict(primer_lot=k[0], locus=k[1], dye=dye[k], shift_bp=round(shift[k], 3), standard_peaks=len(v),
                                  worst_misfit_bp=round(max(abs(x - shift[k]) for x in v), 2)) for k, v in sorted(diffs.items())])
    for r in bh:
        if r["Sample Name"] in STANDARDS: continue
        v = [a - shift[lot[r["Plate"]], r["Marker"]] for a in sizes(r)]
        if any(abs(a - round(a)) > 0.35 for a in v): warn(f"{r['Sample Name']} {r['Marker']}: peak falls between alleles")
        G.setdefault(r["Sample Name"], {})[r["Marker"]] = frozenset(map(round, v)) if v else None
    if set(G) != set(st): warn(f"samples and results do not match: {sorted(set(G) ^ set(st))}")
    insert(db, "dna_allele", [dict(sample_id=s, locus=L, allele=a) for s, g in G.items() for L in LOCI if g[L] for a in sorted(g[L])])
    files["dna_samples.csv"] = (len(samples), "dna_sample")
    files["ssr_patuxent_2018-2021.csv"] = (len(pat) - 1, "dna_peak, dna_allele")
    files["ssr_blueheron_2022-2026.txt"] = (len(bh), "dna_peak, dna_allele")
    files["BlueHeron_run_report.pdf"] = (len(lot), "dna_plate, document")

    # --- DNA: group samples that match
    def mismatch(a, b):
        both = [L for L in LOCI if a[L] and b[L]]; return sum(a[L] != b[L] for L in both), len(both)
    ids = sorted(G); up = {s: s for s in ids}
    def root(s):
        while up[s] != s: s = up[s]
        return s
    for a, b in itertools.combinations(ids, 2):
        m, n = mismatch(G[a], G[b])
        if n >= 7 and m <= SAME_CLONE_MAX_MISMATCH: up[root(b)] = root(a)
        elif m <= 5 and n >= 7: warn(f"{a} and {b} differ at {m} loci: neither the same nor clearly different")
    group = {s: root(s) for s in ids}
    stock = {group[s] for s in ids if all(G[s][L] is None or min(G[s][L]) < c for L, c in PUMILA_ALLELE_BELOW.items())}
    for s in ids:
        if st[s] is None and group[s] not in stock: warn(f"{s} has no tag and is not rootstock")
    # an accession's own genotype is the one carried by most of its sampled trees, rootstock aside
    clones_of = lambda a: kind.get(a) in ("cultivar", "survivor", "co-op selection")
    votes = collections.defaultdict(lambda: collections.defaultdict(set))
    for s in ids:
        if st[s] and clones_of(st[s]["label"]) and group[s] not in stock: votes[st[s]["label"]][group[s]].add(st[s]["id"])
    home = {}
    for a, v in votes.items():
        top2 = sorted((len(x) for x in v.values()), reverse=True)[:2]
        if len(top2) == 2 and top2[0] == top2[1]: warn(f"{a}: its sampled trees are split evenly between two genotypes")
        home[a] = max(v, key=lambda g: len(v[g]))
    # accessions sharing a genotype are one clone, named for the cultivar or co-op selection if there is one, else the oldest
    rank = {"cultivar": 0, "co-op selection": 1, "survivor": 2}; name, clone = {}, {}
    for a in sorted(home, key=lambda a: (rank[kind[a]], received[a], a)): clone[a] = name.setdefault(home[a], a)
    for a in kind:
        if clones_of(a): clone.setdefault(a, a)
    insert(db, "clone", [dict(clone_id=c, dna_confirmed=int(c in name.values())) for c in sorted(set(clone.values()))])
    db.executemany("UPDATE accession SET clone_id=? WHERE accession_id=?", [(c, a) for a, c in clone.items()])
    ref = {}                                             # each clone's genotype: the commonest reading at each locus
    for g, c in name.items():
        m = [s for s in ids if group[s] == g]
        ref[c] = {L: (collections.Counter(G[s][L] for s in m if G[s][L]).most_common(1) or [(None,)])[0][0] for L in LOCI}

    # --- what each tree is
    latest = {}
    for s in sorted(ids, key=lambda s: next(r["collected"] for r in samples if r["sample_id"] == s)):
        if st[s]: latest[st[s]["id"]] = s                # the newest sample wins (0192 changed after it broke)
    def identify(t):
        if "ident" in t: return t["ident"]
        a = t["label"]; s = latest.get(t["id"])
        if a in cross_ids: r = ("cross seedling", None, "DNA of this tree" if s else "label")
        elif a == "SUS-OP": r = ("control seedling", None, "label")
        elif s: r = ("rootstock", None, "DNA of this tree") if group[s] in stock else ("clone", name.get(group[s]), "DNA of this tree")
        else:
            r = ("clone", clone[a], "label"); m = t["mother"]
            if m:                                        # a cutting is whatever the tree it was cut from is
                k, c, b = identify(m)
                if b != "label": r = (k, c, "DNA of the tree it was cut from")
        if r[0] == "clone" and r[1] is None: warn(f"{t['id']}: DNA matches no known clone")
        t["ident"] = r; return r
    for t in recs:
        k, c, b = identify(t); lab = t["label"] + (f" #{t['seedling']}" if t["seedling"] else "")
        wrong = int(k == "rootstock" or (k == "clone" and c != clone[t["label"]]))
        insert(db, "tree_identity", [dict(tree_id=t["id"], label=lab, kind=k, clone_id=c, basis=b, label_wrong=wrong)])
    gname = {}
    for s in ids: gname.setdefault(group[s], f"G{len(gname) + 1:03d}")
    for s in ids:
        t, g = st[s], group[s]
        reads = "Siberian elm rootstock" if g in stock else name.get(g) or (t["label"] + f" #{t['seedling']}")
        ok = None if t is None else 1 if t["label"] in cross_ids else int(g not in stock and name.get(g) == clone[t["label"]])
        insert(db, "dna_result", [dict(sample_id=s, loci_read=sum(G[s][L] is not None for L in LOCI), genotype=gname[g], reads_as=reads, agrees_with_label=ok)])

    # --- crosses: do the sampled seedlings fit the parents in the book?
    def misfit(k, m, p):
        L3 = [L for L in LOCI if k[L] and m[L] and p[L]]
        return sum(not (k[L] <= m[L] | p[L] and k[L] & m[L] and k[L] & p[L]) for L in L3), len(L3)
    for _, r in crosses:
        c, sp, pp = r["Cross"], r["Seed parent"], r["Pollen parent"]; note = r["Notes"]
        m = re.match(r"tree (\d{4}) ", sp); stree = tree_at(m[1], f"{r['Spring']}-04-01", c) if m else None
        sg = G[latest[stree["id"]]] if stree else ref[clone[sp]]; sclone = None if stree else clone[sp]; pclone = clone.get(pp)
        kids = [s for s in ids if st[s] and st[s]["label"] == c]; basis = "cross book"; final = pclone
        if kids and pclone:
            fits = lambda p: [misfit(G[s], sg, ref[p])[0] <= SEEDLING_MAX_MISFIT for s in kids]
            if any(fits(pclone)): basis = f"cross book, DNA agrees for {sum(fits(pclone))} of {len(kids)} sampled"
            else:
                alt = [p for p in ref if all(fits(p))]
                if len(alt) == 1: final = alt[0]; basis = f"DNA of {len(kids)} seedlings: pollen was {final}, not {pp}"
                else: warn(f"{c}: seedlings fit neither the book nor any one clone ({alt})")
        insert(db, "cross_book", [dict(cross_id=c, seed_parent_recorded=sp, pollen_parent_recorded=pp, seed_parent_tree=stree and stree["id"],
               spring=r["Spring"], seed_collected=r["Seed collected"], seedlings_kept=r["Seedlings kept"], notes=note, seed_parent_clone=sclone,
               pollen_parent_clone=final, parent_basis=basis)])
        for s in kids:
            if not pclone: continue
            a, n = misfit(G[s], sg, ref[pclone]); b, _ = misfit(G[s], sg, ref[final])
            v = "fits the recorded parents" if a <= SEEDLING_MAX_MISFIT else f"fits {sp} x {final} instead" if b <= SEEDLING_MAX_MISFIT else "pollen parent unknown, not in the collection"
            if v.startswith("pollen") and any(misfit(G[s], sg, ref[p])[0] <= SEEDLING_MAX_MISFIT for p in ref): warn(f"{s}: stray seedling has a possible parent")
            insert(db, "seedling_check", [dict(sample_id=s, cross_id=c, loci_compared=n, misfits_recorded_parents=a, misfits_dna_parents=b, verdict=v)])
        have = sum(t["label"] == c for t in recs)
        if have != r["Seedlings kept"]: warn(f"{c}: {r['Seedlings kept']} kept but {have} on file")

    for n, (rows, where) in files.items():
        insert(db, "source_file", [dict(file=n, sha256=hashlib.sha256(open(f(n), "rb").read()).hexdigest(), rows_read=rows, goes_into=where)])
    for n in sorted(os.listdir(inp)):
        if n not in files: warn(f"{n} is in the inputs folder but this script does not read it")
    db.executescript(VIEWS + TRIGGERS)
    db.executemany("INSERT INTO decision(topic,what_we_did,why,effect) VALUES(?,?,?,?)", DECISIONS)
    db.executemany("INSERT INTO to_do(who,what,why) VALUES(?,?,?)", TO_DO)
    db.commit()
    bad = db.execute("PRAGMA foreign_key_check").fetchall()
    if bad: warn(f"broken links between tables: {bad[:5]}")
    db.execute("INSERT INTO build_info VALUES(?)", (fingerprint(db),)); db.commit()
    print(f"  {len(recs)} trees ({reused} recovered from re-used tags), {len(moves)} moves, {len(log)} removals, {n_trial} trial trees, {len(samples)} DNA samples")
    return db

# ------------------------------------------------------------------------------------------
# notes kept inside the full database (figures are as of the first build, October 2026)
# ------------------------------------------------------------------------------------------
DECISIONS = [
 ("Re-used tags", "A log entry that does not match the tree now on the workbook line became its own tree. tree_id is the tag plus .1, .2 for first and second use.",
  "Old lines were typed over.", "22 dead trees recovered, with their trials, moves and DNA."),
 ("Workbook against log", "The log wins.", "George: if a tree is in my log it is gone.", "Tags 0013, 0040, 0277, 0360, 0691 and 0898 are 'alive' in the workbook but gone."),
 ("Standing dead", "Not counted as living from the day found dead.", "George: found dead means dead and still standing.", "Tags 0016, 0398 and 0648."),
 ("Trees pulled in October 2026", "Counted as living on September 30.", "The log gives the day pulled, not the day of death.", "Tags 0019, 0147, 0257 and 0396."),
 ("Season-only planting dates", "Spring = April 15, fall = October 15. Wording kept.", "Needed for sorting.", "No answer changes."),
 ("Two labs, one scale", "Blue Heron sizes were shifted to Patuxent's scale with the two standard trees, separately for each primer lot and locus.",
  "The labs differ by up to 4 bp, and three loci shifted again when the dyes changed in 2024.", "Corrected peaks land within 0.3 bp of a whole allele."),
 ("Same clone", "Samples differing at 0-2 of 10 loci are one clone.", "No two samples differ at 3, 4 or 5 loci.", "Five survivor accessions turned out to be second copies."),
 ("What a tree is", "Its own newest DNA; else the DNA of the tree it was cut from; else its label.", "A cutting is the same plant as its parent.",
  "Labels of 22 trees overruled (7 of them rootstock)."),
 ("Failed trial", "2021 is kept but not counted.", "Controls averaged 6% dieback against 79-94% in other years.", "Counting it would pass PET-019 and SV-06."),
 ("Killed before the reading", "A ramet removed for DED before the one-year reading scores 100%. Ramets lost to storm or mower have no result.",
  "Leaving out the dead flatters the clone.", "Otherwise PET-038 would pass at 12%."),
 ("Old classes", "Converted to the middle of the class. The class itself is kept.", "SOP-07 Appendix A gives ranges.", "No pass or fail changes at either end of the ranges."),
 ("2025 pot trial", "Counted.", "The controls fell sick (91%).", "Half dose and only one full growing season in pots. Jefferson would not qualify without it."),
 ("Crosses C2021-02 and C2021-03", "Pollen parents exchanged.", "DNA of all 5 and all 6 sampled seedlings.", "C2021-03 is covered by agreement 2003-07; C2021-02 is not."),
 ("Inoculated trees", "Held off the city list.", "They were given live Dutch elm disease in May 2025.", "18 trees that no agreement restricts."),
]
TO_DO = [
 ("George", "Use the q4_city_trees list, not the tags or labels.", "Several labels in the yard are wrong."),
 ("George", "Pull and log 0016, 0398 and 0648.", "Standing dead."),
 ("George", "Correct 0013, 0040, 0277, 0360, 0691 and 0898 in the workbook.", "Log says gone, workbook says alive."),
 ("George", "Re-label 0860/0861, 0214/0215 with 0866-0870 and 0885-0887, 0523, 0222, and the rootstock trees.", "DNA does not match the labels."),
 ("George", "Was 0438 moved from Kenilworth to Oxon Run with 0437 and 0439?", "No move recorded."),
 ("George", "When were CV-04 and CV-05 really planted?", "Six are dated October 20 to November 8, 2022; the agreement says they shipped November 15."),
 ("George", "Stop re-hanging old tags.", "It erased 22 trees."),
 ("Silvia", "Confirm how to treat the 2021 trial, trees killed before the reading, and the 2025 pots, and add rules to SOP-07.", "The SOP is silent."),
 ("Silvia", "Re-sample 0222, 0523, 0866-0870, 0885-0887 and 0775, 0778, 0779; first samples of PET-073 and PET-074.", "Single or indirect evidence."),
 ("Silvia", "Sample the living grafts never tested.", "7 trees have already turned out to be rootstock."),
 ("Silvia", "One more PET-060 ramet, and a second year of CV-02.", "Both are close to qualifying."),
 ("Jeanette", "Ask the 11 owners whose location permission is blank.", "Treated as no."),
 ("Jeanette", "Tell the Cooperative about C2021-03.", "15 living seedlings we thought were free need its consent."),
 ("Jeanette", "Decide on re-collecting PET-006, 018, 029, 037, 048 and 050.", "No living tree left. PET-062 is also gone, and so is its source tree."),
 ("Anyone", "What was cross C2022-03?", "The number is skipped in the cross book."),
]

# ------------------------------------------------------------------------------------------
# the partner copy: a new file, filled from an allowed list
# ------------------------------------------------------------------------------------------
PARTNER_NOTE = [
 ("What this is", "The elm records of the Potomac Elm Trust: trees, sources, crosses, moves, removals, Dutch elm disease trials and DNA results, 2001 to October 9, 2026."),
 ("What was left out", "Owner phone numbers; addresses, coordinates and notes for every survivor tree whose owner has not agreed to share its location; "
  "staff names and initials; correspondence and internal notes. 'withheld' marks a location or remark that was removed."),
 ("Please do not", "try to work out or visit withheld source trees."),
 ("Restricted material", "Being listed here is not an offer. Some clones and seedlings may not be passed on: see selection_status and tree_restriction."),
 ("Credit", "SV selections were supplied by the Shenandoah Valley Elm Improvement Cooperative under agreement 2003-07. CV selections were supplied by the Champlain Valley Elm Study under agreement CVES-21-02."),
 ("Trial ratings", "Use 'percent'. The 2021 trial did not infect its controls and is not counted."),
 ("Start with", "the views q1_ to q4_, then tree, tree_identity and clone."),
]
def build_partner(full, out):
    if os.path.exists(out): os.remove(out)
    db = sqlite3.connect(out); full.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=OFF")
    db.executescript("CREATE TABLE about(topic TEXT PRIMARY KEY, text TEXT NOT NULL);" + SCHEMA.format(**{k: "" for k in PRIVATE}))
    db.executemany("INSERT INTO about VALUES(?,?)", PARTNER_NOTE)
    stock = {r[0] for r in full.execute("SELECT notes FROM tree WHERE notes IS NOT NULL GROUP BY notes HAVING COUNT(*)>=3")}
    withheld = []
    def remark(v):
        if v is None or v in stock or v in PARTNER_REMARKS_OK or re.fullmatch(r"found dead \d+/\d+/\d{4}, not pulled yet", v): return v
        for p in re.split(r"(?<=\w)[,.] ", v):           # keep a cleared opening phrase, drop the rest
            if v.startswith(p) and p in PARTNER_REMARKS_OK: return p + " [rest withheld]"
        cut = next((p for p in sorted(PARTNER_REMARKS_OK, key=len, reverse=True) if v.startswith(p)), None)
        withheld.append(v); return cut + " [rest withheld]" if cut else "withheld"
    shareable = {r[0] for r in full.execute("SELECT accession_id FROM source_tree WHERE ok_to_share_location='Y'")}
    for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name<>'about'").fetchall():
        cols = [c[1] for c in db.execute(f"PRAGMA table_info({t})")]
        for r in full.execute(f"SELECT {','.join(cols)} FROM {t}").fetchall():
            r = dict(r)
            if t == "source_tree" and r["accession_id"] not in shareable: r.update(place="withheld", lat=None, lon=None)
            if t == "accession" and r["kind"] == "survivor" and r["accession_id"] not in shareable and r["notes"]: r["notes"] = "withheld"
            if t in ("tree", "cross_book"): r["notes"] = remark(r["notes"])
            if t == "removal": r["remarks"] = remark(r["remarks"])
            insert(db, t, [r])
    db.executescript(VIEWS); db.commit()
    if db.execute("PRAGMA foreign_key_check").fetchall(): warn("partner copy has broken links")
    # look for anything that should not be there, in every cell and in the raw file
    secret = set()
    for r in full.execute("SELECT * FROM source_tree"):
        if r["owner_phone"]: secret.add(r["owner_phone"])
        if r["accession_id"] not in shareable: secret |= {r["place"], re.sub(r"^rear lot behind | \(alley side\)$", "", r["place"]), str(r["lat"]), str(r["lon"])}
    for r in full.execute("SELECT * FROM source_tree WHERE ok_to_share_location='Y'"): secret -= {str(r["lat"]), str(r["lon"])}  # PET-043 and PET-046 share a longitude
    secret |= {r[0] for r in full.execute("SELECT name FROM person")} | {p[1].split()[0] for p in PEOPLE if len(p[1].split()[0]) > 2} | set(withheld)
    text = "\n".join(str(v) for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view')").fetchall() for r in db.execute(f"SELECT * FROM {t}") for v in r if v is not None)
    db.execute("VACUUM"); db.close(); raw = open(out, "rb").read().decode("latin-1")
    leaks = [s for s in secret if s in text or s in raw] + re.findall(r"\b\d{3}-\d{3}-\d{4}\b|[\w.]+@[\w.]+\.\w+|gate code|night shift", text + raw)
    if leaks: os.remove(out); sys.exit(f"STOPPED: the partner copy contained {leaks}. It has been deleted.")
    print(f"  {len(secret)} private items searched for, none found. {len(withheld)} remarks withheld or shortened:")
    for w in withheld: print("     -", w)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Build elms.sqlite and elms_partner.sqlite")
    ap.add_argument("--inputs", default=next((p for p in ("inputs", os.path.join(here, "inputs"), os.path.join(here, "..", "inputs")) if os.path.isdir(p)), "inputs"))
    ap.add_argument("--out", default=here)
    ap.add_argument("--partner-only", action="store_true", help="make a new partner copy from the existing elms.sqlite")
    ap.add_argument("--force", action="store_true", help="overwrite elms.sqlite even if it has been edited"); a = ap.parse_args()
    main_db, partner_db = os.path.join(a.out, "elms.sqlite"), os.path.join(a.out, "elms_partner.sqlite")
    if a.partner_only:
        if not os.path.exists(main_db): sys.exit(f"{main_db} not found")
        return build_partner(sqlite3.connect(main_db), partner_db)
    if os.path.exists(main_db) and not a.force:
        old = sqlite3.connect(main_db)
        try: edited = old.execute("SELECT fingerprint FROM build_info").fetchone()[0] != fingerprint(old)
        except (sqlite3.Error, TypeError): edited = False
        old.close()
        if edited: sys.exit("elms.sqlite has been edited since it was built, and a rebuild would lose those edits. Use --partner-only, or --force to start over.")
    if not os.path.isdir(a.inputs): sys.exit(f"No folder {a.inputs!r}. Use --inputs to say where the source files are.")
    print("Building elms.sqlite"); full = build_full(a.inputs, main_db)
    print("Building elms_partner.sqlite"); build_partner(full, partner_db)
    print("\nAnswers")
    for v in ("q1_living_trees_by_site", "q2_living_clone_count", "q3_tolerant_clones", "q4_city_count"):
        c = full.execute(f"SELECT * FROM {v}"); print(f"\n{v}\n  " + " | ".join(d[0] for d in c.description))
        for r in c: print("  " + " | ".join(str(x) for x in r))
    full.execute("VACUUM"); full.close()
    print(f"\nDone. {len(PROBLEMS)} item(s) marked CHECK above." if PROBLEMS else "\nDone. Every consistency check passed.")

if __name__ == "__main__":
    main()
