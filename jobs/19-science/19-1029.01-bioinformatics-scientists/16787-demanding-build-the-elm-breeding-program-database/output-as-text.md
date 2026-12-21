# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_elms.py

[Open the file](output/build_elms.py) · Python code, 60 KB

```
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

… (the rest is in the original file)
```

## elm\_database\_memo.docx

[Open the file](output/elm_database_memo.docx) · Word document, 224 KB

For the Board of the Potomac Elm Trust, meeting of October 29, 2026. Prepared for Jeanette Rice. Records run through October 9, 2026.

The Trust now has one database holding every tree we have a record of: 915, living and dead. The four answers:

- **Living trees:** 690 on December 31, 2023, and 694 on September 30, 2026.

- **Genetically different elms alive in the clone collection:** 78. DNA confirms 76; two new ones are not yet tested.

- **Clones that meet our tolerant standard:** 10.

- **Kenilworth trees ready for the city next spring:** 114. Another 18 are ours to give, but we infected them with Dutch elm disease in 2025, so they are held back. The other 56 must stay.

**Labels in the Kenilworth yard cannot be trusted on their own.** DNA shows that 18 trees there labeled as free to give belong to an agreement that forbids it, and two are Siberian elm. Please load from the tag list in section 4.

#### How the tables fit together

(picture: Diagram: agreements restrict sources; sources are parents of crosses; both lead to trees; each tree has moves, removals, trial ratings, DNA samples and one verdict on what it really is.)

Everything hangs on the tree. Each tree keeps what its label says and, separately, what it really is; the answers use the second. The four answers are saved as views (names beginning q1 to q4). To ask them again next year, change the “as of” date in the report_date table. From now on, new trees, moves and removals should be entered in the database, not the old workbook.

#### 1. Living trees at each site

| **Site**                        | **Dec 31, 2023** | **Sept 30, 2026** | **Change** |
|---------------------------------|------------------|-------------------|------------|
| Beltsville lease block (trials) | 217              | 172               | −45        |
| Fort Lincoln plot               | 112              | 150               | +38        |
| Kenilworth container yard       | 148              | 188               | +40        |
| Langdon nursery                 | 115              | 0                 | −115       |
| Oxon Run clone bank             | 98               | 184               | +86        |
| **All sites**                   | **690**          | **694**           | **+4**     |

The count includes cross seedlings and control seedlings. Langdon closed in February 2024 and its 115 trees moved to Oxon Run and Fort Lincoln. **Kenilworth did not double.** It grew by 40 trees, about a quarter: 75 came in, 22 moved out and 13 were lost.

#### 2. Genetically different elms: 78

Our tags show 84 named clones alive. DNA changes that number in three ways:

- **Five “survivors” are second copies.** PET-041 and PET-056 are Princeton. PET-070 is Valley Forge. PET-067 is the same elm as PET-031, and PET-063 the same as PET-015.

- **PET-037 and PET-048 are gone.** Each was grafted onto Siberian elm roots. The graft died, the roots grew up, and the tree kept its label.

- **PET-058 is still with us,** by one DNA test, in a single tree labeled PET-017 (tag 0222, Fort Lincoln). Its source tree came down in 2018, so this may be the last one anywhere.

84 – 5 – 2 + 1 = 78. The two untested are PET-073 and PET-074. In all, seven clones have no living tree left here: PET-006, 018, 029, 037, 048, 050 and 062. Four more are down to one: PET-003, 040, 058 and 061.

#### 3. Clones that meet the tolerant standard

The standard (SOP-07) is an average of 25% crown dieback or less one year after infection, from at least 8 inoculated trees of the clone (“ramets”) and at least two trial years.

| **Clone**                      | **Ramets** | **Trial years**  | **Average dieback** |
|--------------------------------|------------|------------------|---------------------|
| Valley Forge (= PET-070)       | 14         | 2019, 2022, 2024 | 6.2%                |
| PET-034                        | 9          | 2020, 2023       | 6.7%                |
| Jefferson                      | 10         | 2022, 2025       | 9.5%                |
| SV-05 (restricted)             | 10         | 2019, 2023       | 11.3%               |
| New Harmony                    | 10         | 2020, 2023       | 11.5%               |
| SV-03 (restricted)             | 9          | 2022, 2023       | 11.7%               |
| PET-031 (= PET-067)            | 10         | 2022, 2024       | 15.0%               |
| PET-026                        | 9          | 2022, 2023       | 16.1%               |
| PET-012                        | 9          | 2022, 2023       | 17.8%               |
| Princeton (= PET-041, PET-056) | 12         | 2019, 2022, 2023 | 18.3%               |

**Close:** PET-060 averages 20% but has 7 ramets, one short. CV-02 averages 12%, from 5 ramets in one year. PET-031 and PET-067 qualify only because DNA shows they are one clone.

**Not on the list, though you may expect them:** PET-023 looks tolerant at 24% until three Siberian elm rootstocks are taken out; then it is 34%. PET-019, SV-06 and PET-038 depend on calls explained in section 5.

#### 4. Kenilworth trees the city can have

**Load these 114.** They are free of both agreements and were never given the disease. Being free to give is not proof of tolerance: the 26 in the first row are the best choice for streets.

| **Group**                              | **No.** | **Tags**                                                                                                                                                                                                                                                                                                                                                                                               |
|----------------------------------------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Clones that meet the tolerant standard | 26      | **Jefferson** 0356 0795 0796 0883 0884; **New Harmony** 0377 0897; **PET-012** 0241 0462 0836; **PET-026** 0877 0878; **PET-031** 0843 0844; **PET-034** 0274 0498 0893; **Princeton** 0861\* 0862 0863 0864 0865; **Valley Forge** 0495 0496 0873 0874                                                                                                                                                |
| Clones never tried in our trials       | 38      | **CV-03** 0499 0841 0842; **Delaware \#2** 0855 0857; **PET-001** 0845 0846; **PET-005** 0749 0750; **PET-011** 0445 0784 0785; **PET-016** 0744 0888; **PET-020** 0787 0788 0789 0885\* 0886\* 0887\*; **PET-024** 0847 0848; **PET-033** 0889 0890 0891; **PET-039** 0858 0859; **PET-043** 0899; **PET-047** 0900 0901; **PET-053** 0849 0850; **PET-064** 0854; **SV-02** 0686 0879 0880 0881 0882 |
| Clones tried, standard not met         | 11      | **CV-01** 0810 0811 0815 0816 0817; **PET-009** 0871 0872; **PET-055** 0823 0824; **PET-060** 0813 0814                                                                                                                                                                                                                                                                                                |
| Cross seedlings, untried               | 39      | **C2021-01** 0614 0616 0617 0618 0619 0620 0621 0622; **C2022-02** 0715 0716 0717 0718 0719 0720 0721 0722; **C2023-01** 0759 0761 0762 0763 0764 0765 0767 0768 0769; **C2023-02** 0751 0752 0753 0754 0755 0756 0757 0758; **C2023-03** 0773 0774 0775 0777 0778 0779                                                                                                                                |

\* Label is wrong. 0861 is tagged CV-05 but is Princeton. 0885, 0886 and 0887 are tagged SV-04 but were cut from a tree that DNA shows is PET-020. Please have 0775, 0778 and 0779 DNA tested before they leave (see Silvia, section 6). PET-055 averaged 61% dieback in trials; the city should know it is a poor choice for streets.

**Leave these 74 in the yard.**

| **Why**                                                                           | **No.** | **Tags**                                                                                            |
|-----------------------------------------------------------------------------------|---------|-----------------------------------------------------------------------------------------------------|
| Infected with live Dutch elm disease, May 2025 (Jefferson, CV-01, CV-02, PET-055) | 18      | 0790 0791 0792 0793 0794 0797 0798 0799 0800 0801 0805 0806 0807 0808 0809 0818 0819 0821           |
| Shenandoah selections SV-01, SV-04, SV-06: no consent yet                         | 18      | 0482 0486 0656 0684 0825 0826 0827 0828 0829 0830 0831 0851 0852 0866\* 0867\* 0868\* 0869\* 0870\* |
| Seedlings with SV-05 or SV-06 as a parent (C2022-01, C2022-04)                    | 16      | 0695 0696 0698 0699 0700 0701 0702 0703 0704 0705 0708 0709 0710 0711 0712 0713                     |
| Seedlings of cross C2021-03: the pollen was SV-04, not Princeton                  | 12      | 0598 0599 0600 0601 0602 0604 0605 0606 0607 0608 0609 0610                                         |
| Champlain selections CV-04, CV-05: held until November 15, 2027                   | 8       | 0832 0833 0834 0835 0860\* 0894 0895 0896                                                           |
| Siberian elm rootstock, labeled PET-011 and PET-033                               | 2       | 0747\* 0748\*                                                                                       |

\* Looks free by its label but is not: 0860 (tagged Princeton) is CV-05, and 0866 to 0870 (tagged PET-020) were cut from a tree that is SV-04. Tag 0648 is dead and still standing; it is in neither list.

**What the agreements say.** The Shenandoah agreement (2003) covers six selections, anything propagated from them, and their first-generation seedlings, “whatever the plant is called or labeled” (clauses 1.1 and 1.2). It has no end date and needs written consent for each selection. Consent has been given only for SV-02, on May 1, 2024, so SV-02 and its Valley Forge seedlings may go. Grandchildren are free (1.3), which clears C2023-01. The Champlain agreement (2021) runs five years from shipment and names city agencies as off limits until then. CV-01, 02 and 03 came free on March 16, 2026. Seedlings are never covered.

#### 5. The calls we made

| **What we decided**                                                            | **Why**                                                                                                  | **What it changes**                                                                                                                                                           |
|--------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| George’s log beats the workbook. Dead but still standing is not living.        | His rule. He writes the log the day he pulls a tree.                                                     | Six trees marked alive are gone: 0013, 0040, 0277, 0360, 0691, 0898. Three are standing dead: 0016, 0398, 0648. Four pulled in early October count as living on September 30. |
| A tag hung a second time is a second tree.                                     | The old line had been typed over.                                                                        | 22 dead trees recovered from the log, with their trial and DNA results.                                                                                                       |
| DNA beats the label, and a cutting is whatever its parent tree is.             | Several tags or labels were swapped.                                                                     | 22 trees re-identified, 7 of them as rootstock. The label is kept beside the verdict.                                                                                         |
| The two labs were put on one scale using the two standard trees both labs ran. | They report the same DNA up to 4 units apart, and the gap shifted in 2024.                               | Without this, the same clone looks like two.                                                                                                                                  |
| The pollen on two 2021 crosses was exchanged.                                  | Both were bagged the same day. All 11 seedlings tested say so.                                           | C2021-03 becomes restricted. C2021-02 (Oxon Run) becomes free.                                                                                                                |
| Trees we infected stay off the city list.                                      | No agreement forbids giving them, but they were given live Dutch elm disease.                            | 18 trees held: the list is 114, not 132.                                                                                                                                      |
| The 2021 trial does not count.                                                 | Its control seedlings averaged 6% dieback; in other years 79 to 94%. The infection did not take.         | Counting it would pass PET-019 (18%) and SV-06 (20%).                                                                                                                         |
| A tree killed by the disease before its one-year reading scores 100%.          | Skipping the dead flatters the clone.                                                                    | PET-038 averages 36%. Skipping its three dead would pass it at 12%.                                                                                                           |
| The old 0 to 5 ratings became the middle of their range.                       | The 2019 trial and the first 2020 reading used them.                                                     | Nothing. No clone changes at either end of the ranges.                                                                                                                        |
| The 2025 pot trial counts.                                                     | Its controls fell sick (91%). But it used half the dose, on trees one growing season old instead of two. | Jefferson would not qualify without it.                                                                                                                                       |

#### 6. What needs sorting out

##### Jeanette

- Tell the Shenandoah Cooperative about C2021-03: 15 living seedlings we thought were ours need its consent before they go anywhere.

- Before the partner copy goes out: it leaves out all phone numbers, staff names and correspondence, and every location where the owner said no or we have no answer (25 trees). It does include 10 private home addresses whose owners said yes. Please be sure they meant yes to a wider circle.

- Ask the 11 owners with no answer on file. Decide whether to re-collect the lost clones.

- Does anyone remember cross C2022-03? The cross book skips that number.

##### George

- Load from the tag list. Re-label the starred trees in the yard, and 0192, 0214, 0215, 0222, 0284, 0523, 0548, 0549 and 0632 elsewhere.

- Take cuttings from 0222 soon. Pull 0016, 0398 and 0648. Please retire old tags instead of hanging them again.

- Check two records: was 0438 moved to Oxon Run with 0437 and 0439? And when were CV-04 and CV-05 planted? Six are dated up to four weeks before the agreement says they shipped.

##### Silvia

- Confirm or overrule the three trial calls above (2021, early deaths, 2025 pots). The SOP is silent on the first two.

- Take DNA from 0866–0870 and 0885–0887, which rest on their parent trees’ results; from 0222 and 0523, which rest on one sample each; and from PET-073 and PET-074.

- Test 0775, 0778 and 0779 before they are loaded. Their cross had a torn pollen bag, and one of four seedlings tested has an unknown father (not one of ours).

- Test the 35 living grafts that never have been. Seven of the 32 tested are now rootstock.

## elms.sqlite

[Open the file](output/elms.sqlite) · SQLite database, 2.4 MB

**Table: build\_info** (1 rows)

- fingerprint
- 327efc7d9d8438d1cbccaaddd26c5836d2aec265e7da0fe2c88c73ce8da933cc

**Table: person** (4 rows)

| initials | name | role |
|---|---|---|
| GA | George Armstrong | nursery |
| SG | Silvia Guzman | trials |
| TF | T. Fowler (Tyler) | started the workbook, 2017 |
| YD | Yuki Drummond | database |

**Table: document** (7 rows)

| file | title | full\_text |
|---|---|---|
| MTA\_2003\_Shenandoah.pdf | Agreement 2003-07 | Shenandoah Valley Elm Improvement Cooperative<br>Material Transfer Agreement No. 2003-07<br>Between the Shenandoah Valley Elm Improvement Cooperative, Woodstock, Virginia (the "Cooperative")<br>and Potomac Elm Trust, Washington, DC (the "Recipient"). Effective March 12, 2003.<br>1. What is … |
| MTA\_2021\_Champlain.pdf | Agreement CVES-21-02 | Champlain Valley Elm Study<br>Plant Material Transfer Agreement CVES-21-02<br>Provider: Champlain Valley Elm Study, Burlington, Vermont ("CVES"). Recipient: Potomac Elm Trust,<br>Washington, DC. Signed March 2, 2021; Schedule B extended November 8, 2022.<br>A. Plants covered<br>"Covered Plants" are … |
| SV-02\_release.eml | Consent for SV-02 | From: Jeanette Rice &lt;jeanette@potomacelm.org&gt;<br>To: Yuki Drummond &lt;yuki@potomacelm.org&gt;<br>Subject: Fwd: SV-02<br>Date: Mon, 05 Oct 2026 08:52:10 -0400<br>Message-ID: &lt;4006492143@potomacelm.org&gt;<br>Content-Type: text/plain; charset="utf-8"<br>Content-Transfer-Encoding: … |
| RE\_nursery\_records.eml | G. Armstrong on tags, the log and Langdon | From: George Armstrong &lt;george@potomacelm.org&gt;<br>To: Yuki Drummond &lt;yuki@potomacelm.org&gt;<br>Subject: RE: nursery records<br>Date: Fri, 09 Oct 2026 16:37:44 -0400<br>Message-ID: &lt;4714349923@potomacelm.org&gt;<br>Content-Type: text/plain; charset="utf-8"<br>Content-Transfer-Encoding: … |
| SOP-07\_DED\_inoculation\_v2.docx | SOP-07 version 2 | SOP-07  Inoculating and rating elms for Dutch elm disease<br>Potomac Elm Trust    Version 2    Effective January 1, 2021    Owner: Silvia Guzman<br>Replaces version 1 (March 2018)<br>1. Purpose<br>How we inoculate, how we rate, and what we call a tolerant clone.<br>2. Trees<br>Ramets of each clone, … |
| BlueHeron\_run\_report.pdf | Blue Heron run summary 2022-2026 | Blue Heron Genomics<br>Run summary, Potomac Elm Trust, 2022 to 2026<br>Prepared by Igor Delgado, June 8, 2026. Accompanies export ssr\_blueheron\_2022-2026.txt.<br>Ten Ulmus SSR loci amplified in three multiplexes with the primer sequences supplied by the Trust.<br>Fragments separated on our … |
| PET\_nursery\_workbook.xlsx / READ ME | Workbook notes and codes | PET nursery workbook - T. Fowler, started Feb 2017, last cleaned up Oct 9 2026 (G.A.)<br>Accessions = one line per source tree / cultivar / co-op selection. Number never changes.<br>Trees = one line per tag. If it has a tag it is on this sheet.<br>Moves = whenever a tagged tree changes site. "Site" … |

**Table: source\_file** (12 rows)

| file | sha256 | rows\_read | goes\_into |
|---|---|---|---|
| PET\_nursery\_workbook.xlsx | aed0be26474e29d60e3ef04c4a7af58d6a0a31148169255b8e11883a157b37de | 1188 | accession, source\_tree, tree, move, cross\_book, document |
| removals\_log.csv | d1cc8299d042e33e52e64e7cd560876aa64964ee850fbda10f692718ceaa28d7 | 222 | removal (and tree, for tags that were later re-used) |
| MTA\_2003\_Shenandoah.pdf | 2c3245991f64d92fcebff469e4448d0cef6a86a95d1f955f069ec154a2c98681 |   | agreement, agreement\_selection, document |
| MTA\_2021\_Champlain.pdf | a18cf8d200e2ba141fc5ddff276c977e84ae4705e95185a410b563390fcfcf30 |   | agreement, agreement\_selection, document |
| SV-02\_release.eml | a22a3a8fce106ba24bdd164a4d41a7c1302fd3dfe332e25178c4f313345c3139 |   | agreement\_selection.released\_on, document |
| RE\_nursery\_records.eml | 55ca85d6a74692c11610dd1281122a72e0adde75a9abbcc6d77b5f44e1712666 |   | document |
| SOP-07\_DED\_inoculation\_v2.docx | e2d188acd1b75ab832ad488581e8cdb0326c6558e67dd8a1522e3aab3732b50a |   | document |
| BlueHeron\_run\_report.pdf | 100b8af5a7b8a00ada385e904f1dc878d1362079372dd21f64d4ff0e522e35d7 | 14 | dna\_plate, document |
| DED\_trials\_2019-2025.xlsx | c240e5f1476ce83aa7fda0859a65855f7564a77c90e2487570bc282856439c26 | 319 | trial, trial\_tree, rating |
| dna\_samples.csv | 8270b474a547a09857d640dd5a9542d0331f54352e625d7a78e18d87c479a049 | 428 | dna\_sample |
| ssr\_patuxent\_2018-2021.csv | cc7a773c78ccad428313471ebc726d3c4acc4d7d8d524b807ea4bbb48dcd4791 | 178 | dna\_peak, dna\_allele |
| ssr\_blueheron\_2022-2026.txt | f358987c3da347a172dac34eba19d41c39b3709150ee6219bffc6e936dc19b53 | 2860 | dna\_peak, dna\_allele |

**Table: decision** (14 rows)

| decision\_id | topic | what\_we\_did | why | effect |
|---|---|---|---|---|
| 1 | Re-used tags | A log entry that does not match the tree now on the workbook line became its own tree. tree\_id is the tag plus .1, .2 for first and second use. | Old lines were typed over. | 22 dead trees recovered, with their trials, moves and DNA. |
| 2 | Workbook against log | The log wins. | George: if a tree is in my log it is gone. | Tags 0013, 0040, 0277, 0360, 0691 and 0898 are 'alive' in the workbook but gone. |
| 3 | Standing dead | Not counted as living from the day found dead. | George: found dead means dead and still standing. | Tags 0016, 0398 and 0648. |
| 4 | Trees pulled in October 2026 | Counted as living on September 30. | The log gives the day pulled, not the day of death. | Tags 0019, 0147, 0257 and 0396. |
| 5 | Season-only planting dates | Spring = April 15, fall = October 15. Wording kept. | Needed for sorting. | No answer changes. |
| 6 | Two labs, one scale | Blue Heron sizes were shifted to Patuxent's scale with the two standard trees, separately for each primer lot and locus. | The labs differ by up to 4 bp, and three loci shifted again when the dyes changed in 2024. | Corrected peaks land within 0.3 bp of a whole allele. |
| 7 | Same clone | Samples differing at 0-2 of 10 loci are one clone. | No two samples differ at 3, 4 or 5 loci. | Five survivor accessions turned out to be second copies. |
| 8 | What a tree is | Its own newest DNA; else the DNA of the tree it was cut from; else its label. | A cutting is the same plant as its parent. | Labels of 22 trees overruled (7 of them rootstock). |
| 9 | Failed trial | 2021 is kept but not counted. | Controls averaged 6% dieback against 79-94% in other years. | Counting it would pass PET-019 and SV-06. |
| 10 | Killed before the reading | A ramet removed for DED before the one-year reading scores 100%. Ramets lost to storm or mower have no result. | Leaving out the dead flatters the clone. | Otherwise PET-038 would pass at 12%. |
| 11 | Old classes | Converted to the middle of the class. The class itself is kept. | SOP-07 Appendix A gives ranges. | No pass or fail changes at either end of the ranges. |
| 12 | 2025 pot trial | Counted. | The controls fell sick (91%). | Half dose and only one full growing season in pots. Jefferson would not qualify without it. |
| 13 | Crosses C2021-02 and C2021-03 | Pollen parents exchanged. | DNA of all 5 and all 6 sampled seedlings. | C2021-03 is covered by agreement 2003-07; C2021-02 is not. |
| 14 | Inoculated trees | Held off the city list. | They were given live Dutch elm disease in May 2025. | 18 trees that no agreement restricts. |

**Table: to\_do** (15 rows)

| to\_do\_id | who | what | why |
|---|---|---|---|
| 1 | George | Use the q4\_city\_trees list, not the tags or labels. | Several labels in the yard are wrong. |
| 2 | George | Pull and log 0016, 0398 and 0648. | Standing dead. |
| 3 | George | Correct 0013, 0040, 0277, 0360, 0691 and 0898 in the workbook. | Log says gone, workbook says alive. |
| 4 | George | Re-label 0860/0861, 0214/0215 with 0866-0870 and 0885-0887, 0523, 0222, and the rootstock trees. | DNA does not match the labels. |
| 5 | George | Was 0438 moved from Kenilworth to Oxon Run with 0437 and 0439? | No move recorded. |
| 6 | George | When were CV-04 and CV-05 really planted? | Six are dated October 20 to November 8, 2022; the agreement says they shipped November 15. |
| 7 | George | Stop re-hanging old tags. | It erased 22 trees. |
| 8 | Silvia | Confirm how to treat the 2021 trial, trees killed before the reading, and the 2025 pots, and add rules to SOP-07. | The SOP is silent. |
| 9 | Silvia | Re-sample 0222, 0523, 0866-0870, 0885-0887 and 0775, 0778, 0779; first samples of PET-073 and PET-074. | Single or indirect evidence. |
| 10 | Silvia | Sample the living grafts never tested. | 7 trees have already turned out to be rootstock. |
| 11 | Silvia | One more PET-060 ramet, and a second year of CV-02. | Both are close to qualifying. |
| 12 | Jeanette | Ask the 11 owners whose location permission is blank. | Treated as no. |
| 13 | Jeanette | Tell the Cooperative about C2021-03. | 15 living seedlings we thought were free need its consent. |
| 14 | Jeanette | Decide on re-collecting PET-006, 018, 029, 037, 048 and 050. | No living tree left. PET-062 is also gone, and so is its source tree. |
| 15 | Anyone | What was cross C2022-03? | The number is skipped in the cross book. |

**Table: report\_date** (2 rows)

| label | on\_date |
|---|---|
| grant\_start | 2023-12-31 |
| as\_of | 2026-09-30 |

**Table: setting** (5 rows)

| key | value | source |
|---|---|---|
| tolerant\_max\_dieback | 25 | SOP-07 v2 s.5: average one-year dieback at or below this percentage |
| tolerant\_min\_ramets | 8 | SOP-07 v2 s.5: inoculated ramets with a one-year result |
| tolerant\_min\_years | 2 | SOP-07 v2 s.5: trial years |
| control\_min\_dieback | 50 | OUR DECISION, not in the SOP: a trial year counts only if the susceptible controls averaged at least this one-year dieback |
| dead\_of\_DED\_counts\_as | 100 | OUR DECISION, not in the SOP: a ramet killed by DED before the one-year reading is scored as this dieback |

**Table: site** (5 rows)

| site\_code | name | closed\_on |
|---|---|---|
| KCY | Kenilworth container yard |   |
| FLP | Fort Lincoln plot |   |
| ORC | Oxon Run clone bank |   |
| BLB | Beltsville lease block (trials) |   |
| LNG | Langdon nursery | 2024-02-29 |

**Table: clone** (85 rows)

| clone\_id | dna\_confirmed |
|---|---|
| CV-01 | 1 |
| CV-02 | 1 |
| CV-03 | 1 |
| CV-04 | 1 |
| CV-05 | 1 |
| Delaware #2 | 1 |
| Jefferson | 1 |
| New Harmony | 1 |
| PET-001 | 1 |
| PET-002 | 1 |
| PET-003 | 1 |
| PET-004 | 1 |
| PET-005 | 1 |
| PET-006 | 1 |
| PET-007 | 1 |

… (70 more rows in the original file)

**Table: accession** (91 rows)

| accession\_id | kind | name | received\_on | ploidy | notes | clone\_id |
|---|---|---|---|---|---|---|
| Princeton | cultivar | commercial liners, bought in | 2001-10-09 | 4x |   | Princeton |
| Valley Forge | cultivar | commercial liners, bought in | 2001-10-09 | 4x |   | Valley Forge |
| New Harmony | cultivar | commercial liners, bought in | 2002-04-16 | 4x |   | New Harmony |
| Delaware #2 | cultivar | commercial liners, bought in | 2002-04-16 | 4x |   | Delaware #2 |
| Jefferson | cultivar | commercial liners, bought in | 2006-04-11 | 3x |   | Jefferson |
| SV-01 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-01 |
| SV-02 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-02 |
| SV-03 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-03 |
| SV-04 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-04 |
| SV-05 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-05 |
| SV-06 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-06 |
| PET-001 | survivor |   | 2001-02-23 | 4x | first one in the book. 48 in. DBH then | PET-001 |
| PET-002 | survivor |   | 2001-02-26 | 4x | good form | PET-002 |
| PET-003 | survivor |   | 2001-03-17 |   |   | PET-003 |
| PET-004 | survivor |   | 2001-03-23 | 4x | two stems | PET-004 |

… (76 more rows in the original file)

**Table: source\_tree** (74 rows)

| accession\_id | place | lat | lon | owner\_phone | ok\_to\_share\_location |
|---|---|---|---|---|---|
| PET-001 | 1272 Tannery Place NE | 38.9471 | -76.9915 | 202-555-0132 |   |
| PET-002 | 4128 Ellicott Row NW | 38.896 | -76.9793 | 202-555-0141 | N |
| PET-003 | 3570 Larkspur Terrace NW | 38.8856 | -77.0332 | 202-555-0125 |   |
| PET-004 | Langdon Row triangle | 38.8882 | -77.0482 |   | Y |
| PET-005 | 2595 Foxhall Steps NW | 38.9297 | -76.9706 | 202-555-0130 |   |
| PET-006 | 4344 Larkspur Terrace NW | 38.9135 | -76.996 | 202-555-0124 | N |
| PET-007 | 2312 Fenwick Alley NE | 38.8739 | -77.0492 | 202-555-0114 | Y |
| PET-008 | 1775 Brightwater Street NE | 38.9499 | -77.046 | 202-555-0137 | N |
| PET-009 | Poplar Reach rec center | 38.9004 | -76.9513 |   | Y |
| PET-010 | 3634 Mill Brook Road NW | 38.9004 | -76.9484 | 202-555-0160 |   |
| PET-011 | 4451 Sedgwick Walk NW | 38.9496 | -76.939 | 202-555-0171 |   |
| PET-012 | St. Brendan churchyard (parish office ok w/ it) | 38.9705 | -76.9659 |   | Y |
| PET-013 | Poplar Reach rec center | 38.9224 | -77.0148 |   | Y |
| PET-014 | Poplar Reach rec center | 38.969 | -76.9516 |   | Y |
| PET-015 | 3020 Carroll Mews SE | 38.8865 | -77.0202 | 202-555-0178 | N |

… (59 more rows in the original file)

**Table: agreement** (2 rows)

| agreement\_id | provider | title | signed\_on | covers\_first\_generation\_seedlings | terms | credit |
|---|---|---|---|---|---|---|
| 2003-07 | Shenandoah Valley Elm Improvement Cooperative | Material Transfer Agreement No. 2003-07 | 2003-03-12 | 1 | Covers the six selections, everything propagated from them, and first-generation seedlings with one of them as either parent (1.1, 1.2). Later seed generations are free (1.3). No transfer to anyone without written consent, selection by selection (3.1); a plant that is covered through two selections … | Results may be published with acknowledgment of the Cooperative (2.1). |
| CVES-21-02 | Champlain Valley Elm Study | Plant Material Transfer Agreement CVES-21-02 | 2021-03-02 | 0 | Covers the five selections and anything propagated from them without passing through seed (A). Seedlings belong to the Trust. No transfer to anyone, city agencies included, for five years from each selection's shipment date; after that the restriction lapses by itself (B). | The Trust may publish; the Study asks to be sent the numbers (B). |

**Table: agreement\_selection** (11 rows)

| accession\_id | agreement\_id | shipped\_on | supplied\_as | origin | held\_until | released\_on | release\_note |
|---|---|---|---|---|---|---|---|
| SV-01 | 2003-07 | 2003-03-12 | dormant scions, 12 | Mt. Jackson ridge tree |   |   |   |
| SV-02 | 2003-07 | 2003-03-12 | dormant scions, 12 | Luray mill |   | 2024-05-01 | Written consent under 3.1: the selection, anything propagated from it and any seedlings out of it may go to anyone. |
| SV-03 | 2003-07 | 2003-03-12 | dormant scions, 12 | Edinburg 7 |   |   |   |
| SV-04 | 2003-07 | 2003-03-12 | dormant scions, 12 | Stony Creek |   |   |   |
| SV-05 | 2003-07 | 2003-03-12 | dormant scions, 12 | Woodstock courthouse |   |   |   |
| SV-06 | 2003-07 | 2003-03-12 | dormant scions, 12 | Toms Brook 2 |   |   |   |
| CV-01 | CVES-21-02 | 2021-03-16 | budwood |   | 2026-03-16 |   |   |
| CV-02 | CVES-21-02 | 2021-03-16 | budwood |   | 2026-03-16 |   |   |
| CV-03 | CVES-21-02 | 2021-03-16 | budwood |   | 2026-03-16 |   |   |
| CV-04 | CVES-21-02 | 2022-11-15 | dormant budwood with flower buds |   | 2027-11-15 |   |   |
| CV-05 | CVES-21-02 | 2022-11-15 | dormant budwood with flower buds |   | 2027-11-15 |   |   |

**Table: cross\_book** (15 rows)

| cross\_id | seed\_parent\_recorded | pollen\_parent\_recorded | seed\_parent\_tree | spring | seed\_collected | seedlings\_kept | notes | seed\_parent\_clone | pollen\_parent\_clone | parent\_basis |
|---|---|---|---|---|---|---|---|---|---|---|
| C2004-01 | PET-001 | PET-004 |   | 2004 | 81 | 12 |   | PET-001 | PET-004 | cross book |
| C2004-02 | SV-01 | PET-002 |   | 2004 | 55 | 12 |   | SV-01 | PET-002 | cross book, DNA agrees for 1 of 1 sampled |
| C2016-01 | PET-008 | Valley Forge |   | 2016 | 201 | 15 |   | PET-008 | Valley Forge | cross book |
| C2018-01 | New Harmony | PET-012 |   | 2018 | 112 | 18 |   | New Harmony | PET-012 | cross book, DNA agrees for 4 of 4 sampled |
| C2019-01 | PET-026 | Princeton |   | 2019 | 91 | 16 | seed spread to dry on the office windowsill | PET-026 | Princeton | cross book, DNA agrees for 4 of 4 sampled |
| C2019-02 | PET-010 | OP |   | 2019 | 54 | 10 | open pollinated, seed swept up under the tree | PET-010 |   | cross book |
| C2021-01 | Princeton | Valley Forge |   | 2021 | 241 | 14 | bagged 2/24 | Princeton | Valley Forge | cross book, DNA agrees for 4 of 4 sampled |
| C2021-02 | PET-007 | SV-04 |   | 2021 | 125 | 9 | bagged 3/2, two trees same morning | PET-007 | Princeton | DNA of 5 seedlings: pollen was Princeton, not SV-04 |
| C2021-03 | PET-022 | Princeton |   | 2021 | 49 | 16 | bagged 3/2 | PET-022 | SV-04 | DNA of 6 seedlings: pollen was SV-04, not Princeton |
| C2022-01 | SV-05 | Princeton |   | 2022 | 194 | 13 |   | SV-05 | Princeton | cross book, DNA agrees for 3 of 3 sampled |
| C2022-02 | SV-02 | Valley Forge |   | 2022 | 111 | 11 | poor set, rain | SV-02 | Valley Forge | cross book, DNA agrees for 3 of 3 sampled |
| C2022-04 | SV-02 | SV-06 |   | 2022 | 77 | 7 |   | SV-02 | SV-06 | cross book |
| C2023-01 | tree 0037 (C2004-02 #5) | New Harmony | 0037.1 | 2023 | 143 | 12 | first flowers on the 2004 seedlings! |   | New Harmony | cross book, DNA agrees for 3 of 3 sampled |
| C2023-02 | PET-034 | CV-04 |   | 2023 | 62 | 8 | pollen forced from the Nov 2022 budwood | PET-034 | CV-04 | cross book, DNA agrees for 2 of 2 sampled |
| C2023-03 | PET-031 | New Harmony |   | 2023 | 210 | 11 | bag on the north branch torn, replaced same day. Seed tree is the old one at 2442 Tannery Place NE | PET-031 | New Harmony | cross book, DNA agrees for 3 of 4 sampled |

**Table: tree** (915 rows)

| tree\_id | tag | tag\_use | accession\_id | cross\_id | seedling\_no | method | rootstock | propagated\_from | planted\_as\_written | planted\_on | planted\_is\_approximate | first\_site | workbook\_site | plot\_row | plot\_pos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0001.1 | 0001 | 1 | PET-002 |   |   | C |   |   | 2001-04-23 | 2001-04-23 | 0 | FLP | FLP | A | 1 |
| 0002.1 | 0002 | 1 | PET-001 |   |   | G | U. pumila sdlg |   | 2001-05-17 | 2001-05-17 | 0 | LNG | ORC | A | 1 |
| 0003.1 | 0003 | 1 | PET-004 |   |   | C |   |   | 2001-05-21 | 2001-05-21 | 0 | FLP | FLP | A | 2 |
| 0004.1 | 0004 | 1 | Princeton |   |   | C |   |   | 2001-10-08 | 2001-10-08 | 0 | FLP | FLP | A | 3 |
| 0005.1 | 0005 | 1 | PET-003 |   |   | C |   |   | 2001-10-08 | 2001-10-08 | 0 | FLP | FLP | A | 4 |
| 0006.1 | 0006 | 1 | Valley Forge |   |   | G | U. pumila sdlg |   | 2001-10-16 | 2001-10-16 | 0 | FLP | FLP | A | 5 |
| 0007.1 | 0007 | 1 | Princeton |   |   | G | U. pumila sdlg |   | 2001-11-19 | 2001-11-19 | 0 | FLP | FLP | A | 6 |
| 0008.1 | 0008 | 1 | Princeton |   |   | TC |   |   | 2002-04-15 | 2002-04-15 | 0 | LNG | ORC | A | 2 |
| 0009.1 | 0009 | 1 | PET-005 |   |   | G | U. pumila sdlg |   | 2002-10-18 | 2002-10-18 | 0 | FLP | FLP | A | 7 |
| 0010.1 | 0010 | 1 | PET-006 |   |   | C |   |   | 2002-10-21 | 2002-10-21 | 0 | FLP | FLP | A | 8 |
| 0011.1 | 0011 | 1 | PET-005 |   |   | C |   |   | 2002-10-24 | 2002-10-24 | 0 | FLP | FLP | A | 9 |
| 0012.1 | 0012 | 1 | Delaware #2 |   |   | C |   |   | 2002-10-28 | 2002-10-28 | 0 | LNG | ORC | A | 3 |
| 0013.1 | 0013 | 1 | Delaware #2 |   |   | TC |   |   | 2002-11-04 | 2002-11-04 | 0 | LNG | FLP | A | 10 |
| 0014.1 | 0014 | 1 | New Harmony |   |   | C |   |   | 2002-11-05 | 2002-11-05 | 0 | FLP | FLP | A | 11 |
| 0015.1 | 0015 | 1 | PET-007 |   |   | C |   |   | 2002-11-07 | 2002-11-07 | 0 | FLP | FLP | A | 12 |

… (900 more rows and more columns in the original file)

**Table: move** (189 rows)

| move\_id | tree\_id | moved\_on | from\_site | to\_site | done\_by |
|---|---|---|---|---|---|
| 1 | 0280.1 | 2017-04-12 | KCY | FLP | GA |
| 2 | 0221.1 | 2017-10-16 | KCY | ORC | GA |
| 3 | 0252.1 | 2018-04-13 | KCY | FLP | GA |
| 4 | 0310.1 | 2018-05-10 | KCY | FLP | GA |
| 5 | 0278.1 | 2018-05-21 | KCY | FLP | GA |
| 6 | 0302.1 | 2018-11-12 | KCY | ORC | GA |
| 7 | 0354.1 | 2019-04-09 | KCY | ORC | GA |
| 8 | 0355.1 | 2019-04-12 | KCY | ORC | TF |
| 9 | 0300.1 | 2019-04-18 | KCY | ORC | GA |
| 10 | 0287.1 | 2019-05-07 | KCY | FLP | GA |
| 11 | 0297.1 | 2019-10-11 | KCY | ORC | TF |
| 12 | 0296.1 | 2019-10-14 | KCY | ORC | GA |
| 13 | 0284.1 | 2019-10-15 | KCY | ORC | GA |
| 14 | 0367.1 | 2019-10-17 | KCY | FLP | TF |
| 15 | 0283.1 | 2019-10-23 | KCY | FLP | GA |

… (174 more rows in the original file)

**Table: removal** (222 rows)

| tree\_id | removed\_on | site\_code | cause | remarks | done\_by |
|---|---|---|---|---|---|
| 0010.1 | 2021-05-24 | FLP | winter kill | stump ground | GA |
| 0013.1 | 2026-08-15 | FLP | storm |   | GA |
| 0017.1 | 2019-09-24 | LNG | DED |   | GA |
| 0019.1 | 2026-10-02 | FLP | storm | roots circling | GA |
| 0034.1 | 2013-10-11 | FLP | mower |   | GA |
| 0039.1 | 2019-11-28 | FLP | culled |   | GA |
| 0040.1 | 2024-12-02 | FLP | storm |   | GA |
| 0042.1 | 2014-09-09 | FLP | voles | pulled, chipped | GA |
| 0044.1 | 2014-05-13 | FLP | DED |   | GA |
| 0046.1 | 2013-06-24 | FLP | mower | pulled, chipped | GA |
| 0048.1 | 2024-12-26 | FLP | DED | roots circling | GA |
| 0051.1 | 2022-05-02 | FLP | mower |   | GA |
| 0052.1 | 2020-12-21 | FLP | DED | stump ground | GA |
| 0053.1 | 2016-10-28 | FLP | transplant failure | stump ground | GA |
| 0056.1 | 2016-05-14 | FLP | culled |   | GA |

… (207 more rows in the original file)

**Table: trial** (7 rows)

| trial\_year | inoculated\_on | inoculum | read\_4wk\_on | read\_1yr\_on | control\_dieback | counts | why | lead |
|---|---|---|---|---|---|---|---|---|
| 2019 | 2019-05-28 | 3 isolates mixed, 2 x 10^6 spores/ml, 0.2 ml |   |   | 78.6 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |
| 2020 | 2020-06-02 | same mix as 2019 | 2020-06-30 | 2021-06-08 | 93.1 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |
| 2021 | 2021-07-27 | first spore prep contaminated, re-made. 2 x 10^6/ml | 2021-08-24 | 2022-06-14 | 6.2 | 0 | susceptible controls stayed healthy, so the infection did not take and nobody was tested | S. Guzman |
| 2022 | 2022-05-31 | isolates H327-type + MD-11, 2 x 10^6/ml | 2022-06-28 | 2023-06-06 | 93.8 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |
| 2023 | 2023-05-30 | as 2022 | 2023-06-27 | 2024-06-04 | 92.5 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |
| 2024 | 2024-05-28 | as 2022 | 2024-06-25 | 2025-06-03 | 92.5 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |
| 2025 | 2025-05-27 | as 2022, 0.1 ml (small stems). In pots at KCY | 2025-06-24 | 2026-06-02 | 90.8 | 1 | susceptible controls fell sick, so the infection worked | S. Guzman |

**Table: trial\_tree** (319 rows)

| trial\_year | tree\_id | sheet\_row | block | treatment | clone\_as\_written | caliper | caliper\_unit | caliper\_cm | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 2019 | 0275.1 | 6 | 1 | fungus | PET 03 | 1.4 | in | 3.6 |   |
| 2019 | 0266.1 | 7 | 2 | fungus | PET 52 | 1 | in | 2.5 |   |
| 2019 | 0303.1 | 8 | 3 | fungus | seedling | 1 | in | 2.5 |   |
| 2019 | 0242.1 | 9 | 4 | fungus | V. Forge | 0.7 | in | 1.8 |   |
| 2019 | 0304.1 | 10 | 1 | fungus | seedling | 1.3 | in | 3.3 |   |
| 2019 | 0276.1 | 11 | 2 | fungus | PET 03 | 0.7 | in | 1.8 |   |
| 2019 | 0274.1 | 12 | 3 | fungus | PET 03 | 1 | in | 2.5 |   |
| 2019 | 0243.1 | 13 | 4 | water | V. Forge | 1.4 | in | 3.6 |   |
| 2019 | 0253.1 | 14 | 1 | fungus | PET 14 | 1.4 | in | 3.6 |   |
| 2019 | 0247.1 | 15 | 2 | fungus | Princeton | 0.8 | in | 2 |   |
| 2019 | 0270.1 | 16 | 3 | water | PET 52 | 0.9 | in | 2.3 |   |
| 2019 | 0250.1 | 17 | 4 | water | Princeton | 1.3 | in | 3.3 |   |
| 2019 | 0306.1 | 18 | 1 | fungus | seedling | 1.4 | in | 3.6 |   |
| 2019 | 0256.1 | 19 | 2 | fungus | PET 14 | 1.5 | in | 3.8 |   |
| 2019 | 0265.1 | 20 | 3 | fungus | PET 52 | 0.7 | in | 1.8 |   |

… (304 more rows in the original file)

## elms\_partner.sqlite

[Open the file](output/elms_partner.sqlite) · SQLite database, 2.4 MB

**Table: about** (7 rows)

| topic | text |
|---|---|
| What this is | The elm records of the Potomac Elm Trust: trees, sources, crosses, moves, removals, Dutch elm disease trials and DNA results, 2001 to October 9, 2026. |
| What was left out | Owner phone numbers; addresses, coordinates and notes for every survivor tree whose owner has not agreed to share its location; staff names and initials; correspondence and internal notes. 'withheld' marks a location or remark that was removed. |
| Please do not | try to work out or visit withheld source trees. |
| Restricted material | Being listed here is not an offer. Some clones and seedlings may not be passed on: see selection\_status and tree\_restriction. |
| Credit | SV selections were supplied by the Shenandoah Valley Elm Improvement Cooperative under agreement 2003-07. CV selections were supplied by the Champlain Valley Elm Study under agreement CVES-21-02. |
| Trial ratings | Use 'percent'. The 2021 trial did not infect its controls and is not counted. |
| Start with | the views q1\_ to q4\_, then tree, tree\_identity and clone. |

**Table: report\_date** (2 rows)

| label | on\_date |
|---|---|
| grant\_start | 2023-12-31 |
| as\_of | 2026-09-30 |

**Table: setting** (5 rows)

| key | value | source |
|---|---|---|
| tolerant\_max\_dieback | 25 | SOP-07 v2 s.5: average one-year dieback at or below this percentage |
| tolerant\_min\_ramets | 8 | SOP-07 v2 s.5: inoculated ramets with a one-year result |
| tolerant\_min\_years | 2 | SOP-07 v2 s.5: trial years |
| control\_min\_dieback | 50 | OUR DECISION, not in the SOP: a trial year counts only if the susceptible controls averaged at least this one-year dieback |
| dead\_of\_DED\_counts\_as | 100 | OUR DECISION, not in the SOP: a ramet killed by DED before the one-year reading is scored as this dieback |

**Table: site** (5 rows)

| site\_code | name | closed\_on |
|---|---|---|
| KCY | Kenilworth container yard |   |
| FLP | Fort Lincoln plot |   |
| ORC | Oxon Run clone bank |   |
| BLB | Beltsville lease block (trials) |   |
| LNG | Langdon nursery | 2024-02-29 |

**Table: clone** (85 rows)

| clone\_id | dna\_confirmed |
|---|---|
| CV-01 | 1 |
| CV-02 | 1 |
| CV-03 | 1 |
| CV-04 | 1 |
| CV-05 | 1 |
| Delaware #2 | 1 |
| Jefferson | 1 |
| New Harmony | 1 |
| PET-001 | 1 |
| PET-002 | 1 |
| PET-003 | 1 |
| PET-004 | 1 |
| PET-005 | 1 |
| PET-006 | 1 |
| PET-007 | 1 |

… (70 more rows in the original file)

**Table: accession** (91 rows)

| accession\_id | kind | name | received\_on | ploidy | notes | clone\_id |
|---|---|---|---|---|---|---|
| Princeton | cultivar | commercial liners, bought in | 2001-10-09 | 4x |   | Princeton |
| Valley Forge | cultivar | commercial liners, bought in | 2001-10-09 | 4x |   | Valley Forge |
| New Harmony | cultivar | commercial liners, bought in | 2002-04-16 | 4x |   | New Harmony |
| Delaware #2 | cultivar | commercial liners, bought in | 2002-04-16 | 4x |   | Delaware #2 |
| Jefferson | cultivar | commercial liners, bought in | 2006-04-11 | 3x |   | Jefferson |
| SV-01 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-01 |
| SV-02 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-02 |
| SV-03 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-03 |
| SV-04 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-04 |
| SV-05 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-05 |
| SV-06 | co-op selection | Shenandoah Valley Elm Improvement Cooperative | 2003-03-12 | 4x | MTA on file (2003) | SV-06 |
| PET-001 | survivor |   | 2001-02-23 | 4x | withheld | PET-001 |
| PET-002 | survivor |   | 2001-02-26 | 4x | withheld | PET-002 |
| PET-003 | survivor |   | 2001-03-17 |   |   | PET-003 |
| PET-004 | survivor |   | 2001-03-23 | 4x | two stems | PET-004 |

… (76 more rows in the original file)

**Table: source\_tree** (74 rows)

| accession\_id | place | lat | lon | ok\_to\_share\_location |
|---|---|---|---|---|
| PET-001 | withheld |   |   |   |
| PET-002 | withheld |   |   | N |
| PET-003 | withheld |   |   |   |
| PET-004 | Langdon Row triangle | 38.8882 | -77.0482 | Y |
| PET-005 | withheld |   |   |   |
| PET-006 | withheld |   |   | N |
| PET-007 | 2312 Fenwick Alley NE | 38.8739 | -77.0492 | Y |
| PET-008 | withheld |   |   | N |
| PET-009 | Poplar Reach rec center | 38.9004 | -76.9513 | Y |
| PET-010 | withheld |   |   |   |
| PET-011 | withheld |   |   |   |
| PET-012 | St. Brendan churchyard (parish office ok w/ it) | 38.9705 | -76.9659 | Y |
| PET-013 | Poplar Reach rec center | 38.9224 | -77.0148 | Y |
| PET-014 | Poplar Reach rec center | 38.969 | -76.9516 | Y |
| PET-015 | withheld |   |   | N |

… (59 more rows in the original file)

**Table: agreement** (2 rows)

| agreement\_id | provider | title | signed\_on | covers\_first\_generation\_seedlings | terms | credit |
|---|---|---|---|---|---|---|
| 2003-07 | Shenandoah Valley Elm Improvement Cooperative | Material Transfer Agreement No. 2003-07 | 2003-03-12 | 1 | Covers the six selections, everything propagated from them, and first-generation seedlings with one of them as either parent (1.1, 1.2). Later seed generations are free (1.3). No transfer to anyone without written consent, selection by selection (3.1); a plant that is covered through two selections … | Results may be published with acknowledgment of the Cooperative (2.1). |
| CVES-21-02 | Champlain Valley Elm Study | Plant Material Transfer Agreement CVES-21-02 | 2021-03-02 | 0 | Covers the five selections and anything propagated from them without passing through seed (A). Seedlings belong to the Trust. No transfer to anyone, city agencies included, for five years from each selection's shipment date; after that the restriction lapses by itself (B). | The Trust may publish; the Study asks to be sent the numbers (B). |

**Table: agreement\_selection** (11 rows)

| accession\_id | agreement\_id | shipped\_on | supplied\_as | held\_until | released\_on | release\_note |
|---|---|---|---|---|---|---|
| SV-01 | 2003-07 | 2003-03-12 | dormant scions, 12 |   |   |   |
| SV-02 | 2003-07 | 2003-03-12 | dormant scions, 12 |   | 2024-05-01 | Written consent under 3.1: the selection, anything propagated from it and any seedlings out of it may go to anyone. |
| SV-03 | 2003-07 | 2003-03-12 | dormant scions, 12 |   |   |   |
| SV-04 | 2003-07 | 2003-03-12 | dormant scions, 12 |   |   |   |
| SV-05 | 2003-07 | 2003-03-12 | dormant scions, 12 |   |   |   |
| SV-06 | 2003-07 | 2003-03-12 | dormant scions, 12 |   |   |   |
| CV-01 | CVES-21-02 | 2021-03-16 | budwood | 2026-03-16 |   |   |
| CV-02 | CVES-21-02 | 2021-03-16 | budwood | 2026-03-16 |   |   |
| CV-03 | CVES-21-02 | 2021-03-16 | budwood | 2026-03-16 |   |   |
| CV-04 | CVES-21-02 | 2022-11-15 | dormant budwood with flower buds | 2027-11-15 |   |   |
| CV-05 | CVES-21-02 | 2022-11-15 | dormant budwood with flower buds | 2027-11-15 |   |   |

**Table: cross\_book** (15 rows)

| cross\_id | seed\_parent\_recorded | pollen\_parent\_recorded | seed\_parent\_tree | spring | seed\_collected | seedlings\_kept | notes | seed\_parent\_clone | pollen\_parent\_clone | parent\_basis |
|---|---|---|---|---|---|---|---|---|---|---|
| C2004-01 | PET-001 | PET-004 |   | 2004 | 81 | 12 |   | PET-001 | PET-004 | cross book |
| C2004-02 | SV-01 | PET-002 |   | 2004 | 55 | 12 |   | SV-01 | PET-002 | cross book, DNA agrees for 1 of 1 sampled |
| C2016-01 | PET-008 | Valley Forge |   | 2016 | 201 | 15 |   | PET-008 | Valley Forge | cross book |
| C2018-01 | New Harmony | PET-012 |   | 2018 | 112 | 18 |   | New Harmony | PET-012 | cross book, DNA agrees for 4 of 4 sampled |
| C2019-01 | PET-026 | Princeton |   | 2019 | 91 | 16 | seed spread to dry on the office windowsill | PET-026 | Princeton | cross book, DNA agrees for 4 of 4 sampled |
| C2019-02 | PET-010 | OP |   | 2019 | 54 | 10 | open pollinated, seed swept up under the tree | PET-010 |   | cross book |
| C2021-01 | Princeton | Valley Forge |   | 2021 | 241 | 14 | bagged 2/24 | Princeton | Valley Forge | cross book, DNA agrees for 4 of 4 sampled |
| C2021-02 | PET-007 | SV-04 |   | 2021 | 125 | 9 | bagged 3/2, two trees same morning | PET-007 | Princeton | DNA of 5 seedlings: pollen was Princeton, not SV-04 |
| C2021-03 | PET-022 | Princeton |   | 2021 | 49 | 16 | bagged 3/2 | PET-022 | SV-04 | DNA of 6 seedlings: pollen was SV-04, not Princeton |
| C2022-01 | SV-05 | Princeton |   | 2022 | 194 | 13 |   | SV-05 | Princeton | cross book, DNA agrees for 3 of 3 sampled |
| C2022-02 | SV-02 | Valley Forge |   | 2022 | 111 | 11 | poor set, rain | SV-02 | Valley Forge | cross book, DNA agrees for 3 of 3 sampled |
| C2022-04 | SV-02 | SV-06 |   | 2022 | 77 | 7 |   | SV-02 | SV-06 | cross book |
| C2023-01 | tree 0037 (C2004-02 #5) | New Harmony | 0037.1 | 2023 | 143 | 12 | first flowers on the 2004 seedlings! |   | New Harmony | cross book, DNA agrees for 3 of 3 sampled |
| C2023-02 | PET-034 | CV-04 |   | 2023 | 62 | 8 | pollen forced from the Nov 2022 budwood | PET-034 | CV-04 | cross book, DNA agrees for 2 of 2 sampled |
| C2023-03 | PET-031 | New Harmony |   | 2023 | 210 | 11 | bag on the north branch torn, replaced same day \[rest withheld\] | PET-031 | New Harmony | cross book, DNA agrees for 3 of 4 sampled |

**Table: tree** (915 rows)

| tree\_id | tag | tag\_use | accession\_id | cross\_id | seedling\_no | method | rootstock | propagated\_from | planted\_as\_written | planted\_on | planted\_is\_approximate | first\_site | workbook\_site | plot\_row | plot\_pos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0001.1 | 0001 | 1 | PET-002 |   |   | C |   |   | 2001-04-23 | 2001-04-23 | 0 | FLP | FLP | A | 1 |
| 0002.1 | 0002 | 1 | PET-001 |   |   | G | U. pumila sdlg |   | 2001-05-17 | 2001-05-17 | 0 | LNG | ORC | A | 1 |
| 0003.1 | 0003 | 1 | PET-004 |   |   | C |   |   | 2001-05-21 | 2001-05-21 | 0 | FLP | FLP | A | 2 |
| 0004.1 | 0004 | 1 | Princeton |   |   | C |   |   | 2001-10-08 | 2001-10-08 | 0 | FLP | FLP | A | 3 |
| 0005.1 | 0005 | 1 | PET-003 |   |   | C |   |   | 2001-10-08 | 2001-10-08 | 0 | FLP | FLP | A | 4 |
| 0006.1 | 0006 | 1 | Valley Forge |   |   | G | U. pumila sdlg |   | 2001-10-16 | 2001-10-16 | 0 | FLP | FLP | A | 5 |
| 0007.1 | 0007 | 1 | Princeton |   |   | G | U. pumila sdlg |   | 2001-11-19 | 2001-11-19 | 0 | FLP | FLP | A | 6 |
| 0008.1 | 0008 | 1 | Princeton |   |   | TC |   |   | 2002-04-15 | 2002-04-15 | 0 | LNG | ORC | A | 2 |
| 0009.1 | 0009 | 1 | PET-005 |   |   | G | U. pumila sdlg |   | 2002-10-18 | 2002-10-18 | 0 | FLP | FLP | A | 7 |
| 0010.1 | 0010 | 1 | PET-006 |   |   | C |   |   | 2002-10-21 | 2002-10-21 | 0 | FLP | FLP | A | 8 |
| 0011.1 | 0011 | 1 | PET-005 |   |   | C |   |   | 2002-10-24 | 2002-10-24 | 0 | FLP | FLP | A | 9 |
| 0012.1 | 0012 | 1 | Delaware #2 |   |   | C |   |   | 2002-10-28 | 2002-10-28 | 0 | LNG | ORC | A | 3 |
| 0013.1 | 0013 | 1 | Delaware #2 |   |   | TC |   |   | 2002-11-04 | 2002-11-04 | 0 | LNG | FLP | A | 10 |
| 0014.1 | 0014 | 1 | New Harmony |   |   | C |   |   | 2002-11-05 | 2002-11-05 | 0 | FLP | FLP | A | 11 |
| 0015.1 | 0015 | 1 | PET-007 |   |   | C |   |   | 2002-11-07 | 2002-11-07 | 0 | FLP | FLP | A | 12 |

… (900 more rows and more columns in the original file)

**Table: move** (189 rows)

| move\_id | tree\_id | moved\_on | from\_site | to\_site |
|---|---|---|---|---|
| 1 | 0280.1 | 2017-04-12 | KCY | FLP |
| 2 | 0221.1 | 2017-10-16 | KCY | ORC |
| 3 | 0252.1 | 2018-04-13 | KCY | FLP |
| 4 | 0310.1 | 2018-05-10 | KCY | FLP |
| 5 | 0278.1 | 2018-05-21 | KCY | FLP |
| 6 | 0302.1 | 2018-11-12 | KCY | ORC |
| 7 | 0354.1 | 2019-04-09 | KCY | ORC |
| 8 | 0355.1 | 2019-04-12 | KCY | ORC |
| 9 | 0300.1 | 2019-04-18 | KCY | ORC |
| 10 | 0287.1 | 2019-05-07 | KCY | FLP |
| 11 | 0297.1 | 2019-10-11 | KCY | ORC |
| 12 | 0296.1 | 2019-10-14 | KCY | ORC |
| 13 | 0284.1 | 2019-10-15 | KCY | ORC |
| 14 | 0367.1 | 2019-10-17 | KCY | FLP |
| 15 | 0283.1 | 2019-10-23 | KCY | FLP |

… (174 more rows in the original file)

**Table: removal** (222 rows)

| tree\_id | removed\_on | site\_code | cause | remarks |
|---|---|---|---|---|
| 0010.1 | 2021-05-24 | FLP | winter kill | stump ground |
| 0013.1 | 2026-08-15 | FLP | storm |   |
| 0017.1 | 2019-09-24 | LNG | DED |   |
| 0019.1 | 2026-10-02 | FLP | storm | roots circling |
| 0034.1 | 2013-10-11 | FLP | mower |   |
| 0039.1 | 2019-11-28 | FLP | culled |   |
| 0040.1 | 2024-12-02 | FLP | storm |   |
| 0042.1 | 2014-09-09 | FLP | voles | pulled, chipped |
| 0044.1 | 2014-05-13 | FLP | DED |   |
| 0046.1 | 2013-06-24 | FLP | mower | pulled, chipped |
| 0048.1 | 2024-12-26 | FLP | DED | roots circling |
| 0051.1 | 2022-05-02 | FLP | mower |   |
| 0052.1 | 2020-12-21 | FLP | DED | stump ground |
| 0053.1 | 2016-10-28 | FLP | transplant failure | stump ground |
| 0056.1 | 2016-05-14 | FLP | culled |   |

… (207 more rows in the original file)

**Table: trial** (7 rows)

| trial\_year | inoculated\_on | inoculum | read\_4wk\_on | read\_1yr\_on | control\_dieback | counts | why |
|---|---|---|---|---|---|---|---|
| 2019 | 2019-05-28 | 3 isolates mixed, 2 x 10^6 spores/ml, 0.2 ml |   |   | 78.6 | 1 | susceptible controls fell sick, so the infection worked |
| 2020 | 2020-06-02 | same mix as 2019 | 2020-06-30 | 2021-06-08 | 93.1 | 1 | susceptible controls fell sick, so the infection worked |
| 2021 | 2021-07-27 | first spore prep contaminated, re-made. 2 x 10^6/ml | 2021-08-24 | 2022-06-14 | 6.2 | 0 | susceptible controls stayed healthy, so the infection did not take and nobody was tested |
| 2022 | 2022-05-31 | isolates H327-type + MD-11, 2 x 10^6/ml | 2022-06-28 | 2023-06-06 | 93.8 | 1 | susceptible controls fell sick, so the infection worked |
| 2023 | 2023-05-30 | as 2022 | 2023-06-27 | 2024-06-04 | 92.5 | 1 | susceptible controls fell sick, so the infection worked |
| 2024 | 2024-05-28 | as 2022 | 2024-06-25 | 2025-06-03 | 92.5 | 1 | susceptible controls fell sick, so the infection worked |
| 2025 | 2025-05-27 | as 2022, 0.1 ml (small stems). In pots at KCY | 2025-06-24 | 2026-06-02 | 90.8 | 1 | susceptible controls fell sick, so the infection worked |

**Table: trial\_tree** (319 rows)

| trial\_year | tree\_id | sheet\_row | block | treatment | clone\_as\_written | caliper | caliper\_unit | caliper\_cm | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 2019 | 0275.1 | 6 | 1 | fungus | PET 03 | 1.4 | in | 3.6 |   |
| 2019 | 0266.1 | 7 | 2 | fungus | PET 52 | 1 | in | 2.5 |   |
| 2019 | 0303.1 | 8 | 3 | fungus | seedling | 1 | in | 2.5 |   |
| 2019 | 0242.1 | 9 | 4 | fungus | V. Forge | 0.7 | in | 1.8 |   |
| 2019 | 0304.1 | 10 | 1 | fungus | seedling | 1.3 | in | 3.3 |   |
| 2019 | 0276.1 | 11 | 2 | fungus | PET 03 | 0.7 | in | 1.8 |   |
| 2019 | 0274.1 | 12 | 3 | fungus | PET 03 | 1 | in | 2.5 |   |
| 2019 | 0243.1 | 13 | 4 | water | V. Forge | 1.4 | in | 3.6 |   |
| 2019 | 0253.1 | 14 | 1 | fungus | PET 14 | 1.4 | in | 3.6 |   |
| 2019 | 0247.1 | 15 | 2 | fungus | Princeton | 0.8 | in | 2 |   |
| 2019 | 0270.1 | 16 | 3 | water | PET 52 | 0.9 | in | 2.3 |   |
| 2019 | 0250.1 | 17 | 4 | water | Princeton | 1.3 | in | 3.3 |   |
| 2019 | 0306.1 | 18 | 1 | fungus | seedling | 1.4 | in | 3.6 |   |
| 2019 | 0256.1 | 19 | 2 | fungus | PET 14 | 1.5 | in | 3.8 |   |
| 2019 | 0265.1 | 20 | 3 | fungus | PET 52 | 0.7 | in | 1.8 |   |

… (304 more rows in the original file)

**Table: rating** (638 rows)

| trial\_year | tree\_id | reading | value\_as\_written | scale | percent | percent\_low | percent\_high | basis |
|---|---|---|---|---|---|---|---|---|
| 2019 | 0275.1 | 4 weeks | 5 | version 1 class | 88 | 76 | 100 | read |
| 2019 | 0275.1 | 1 year | 5 | version 1 class | 88 | 76 | 100 | read |
| 2019 | 0266.1 | 4 weeks | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0266.1 | 1 year | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0303.1 | 4 weeks | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0303.1 | 1 year | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0242.1 | 4 weeks | 0 | version 1 class | 0 | 0 | 0 | read |
| 2019 | 0242.1 | 1 year | 1 | version 1 class | 5.5 | 1 | 10 | read |
| 2019 | 0304.1 | 4 weeks | 5 | version 1 class | 88 | 76 | 100 | read |
| 2019 | 0304.1 | 1 year | 5 | version 1 class | 88 | 76 | 100 | read |
| 2019 | 0276.1 | 4 weeks | 5 | version 1 class | 88 | 76 | 100 | read |
| 2019 | 0276.1 | 1 year |   | version 1 class | 100 | 100 | 100 | killed by DED before the reading |
| 2019 | 0274.1 | 4 weeks | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0274.1 | 1 year | 4 | version 1 class | 63 | 51 | 75 | read |
| 2019 | 0243.1 | 4 weeks | 0 | version 1 class | 0 | 0 | 0 | read |

… (623 more rows in the original file)

**Table: lab** (2 rows)

| lab | note |
|---|---|
| Patuxent Genotyping Core | Project PGC-0418, 2018-2021. Whole-number allele lengths as called. -9 = failed after two attempts |
| Blue Heron Genomics | 2022-2026. Unrounded fragment sizes. NP = no peaks on the original and one repeat |

**Table: dna\_plate** (14 rows)

| plate | lab | run\_date | trust\_samples | primer\_lot |
|---|---|---|---|---|
| P01 | Blue Heron Genomics | 2022-05-27 | 22 | BH-2203 |
| P02 | Blue Heron Genomics | 2022-05-28 | 22 | BH-2203 |
| P03 | Blue Heron Genomics | 2022-05-29 | 22 | BH-2203 |
| P04 | Blue Heron Genomics | 2022-05-30 | 11 | BH-2203 |
| P05 | Blue Heron Genomics | 2023-05-26 | 22 | BH-2203 |
| P06 | Blue Heron Genomics | 2023-05-27 | 22 | BH-2203 |
| P07 | Blue Heron Genomics | 2023-05-28 | 22 | BH-2203 |
| P08 | Blue Heron Genomics | 2024-05-10 | 22 | BH-2407 |
| P09 | Blue Heron Genomics | 2024-05-11 | 22 | BH-2407 |
| P10 | Blue Heron Genomics | 2024-05-12 | 6 | BH-2407 |
| P11 | Blue Heron Genomics | 2025-05-23 | 22 | BH-2407 |
| P12 | Blue Heron Genomics | 2025-05-24 | 22 | BH-2407 |
| P13 | Blue Heron Genomics | 2025-05-25 | 9 | BH-2407 |
| P14 | Blue Heron Genomics | 2026-05-29 | 12 | BH-2407 |

**Table: dna\_sample** (428 rows)

| sample\_id | tree\_id | tag\_as\_written | collected\_on | tissue | lab | comment |
|---|---|---|---|---|---|---|
| A18-001 | 0073.1 | 0073 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-002 | 0065.1 | 0065 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-003 | 0076.1 | 0076 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-004 | 0006.1 | 0006 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-005 | 0021.1 | 0021 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-006 |   |   | 2018-06-12 | leaf | Patuxent Genotyping Core | U. pumila rootstock lot, for reference |
| A18-007 | 0087.1 | 0087 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-008 | 0191.1 | 0191 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-009 | 0003.1 | 0003 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-010 | 0010.1 | 0010 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-011 | 0331.1 | 0331 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-012 | 0210.1 | 0210 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-013 | 0333.1 | 0333 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-014 | 0134.1 | 0134 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |
| A18-015 | 0078.1 | 0078 | 2018-06-12 | leaf | Patuxent Genotyping Core |   |

… (413 more rows in the original file)

**Table: dna\_peak** (15,534 rows)

| lab | sample\_name | run\_date | plate | well | locus | dye | peak\_no | size | height | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-02 |   | 1 | 156 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-02 |   | 2 | 166 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-02 |   | 3 | 168 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-03 |   | 1 | 201 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-03 |   | 2 | 203 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-03 |   | 3 | 217 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-05 |   | 1 | 232 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-05 |   | 2 | 234 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-05 |   | 3 | 242 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-07 |   | 1 | 122 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-07 |   | 2 | 137 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-07 |   | 3 | 140 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-07 |   | 4 | 149 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-09 |   | 1 | 266 |   |   |
| Patuxent Genotyping Core | STD-Princeton | 2018-07-06 |   |   | Uam-09 |   | 2 | 268 |   |   |

… (15,519 more rows in the original file)
