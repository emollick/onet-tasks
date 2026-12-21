# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_seed\_lab.py

[Open the file](output/load_seed_lab.py) · Python code, 46 KB

```
#!/usr/bin/env python3
"""
load_seed_lab.py - build and load the Seed Lab subject area of obs_wh

Reads the four cumulative LIMS extracts, creates the seed lab tables and views
if they are not there yet, and loads new and changed rows. One transaction: if
any check fails, nothing is kept.

TO RUN:  put this script, obs_wh.db and the extracts in one folder, then
             python load_seed_lab.py
NEXT MONTH: change the four file names below and run it again. Everything in
this block can also be given on the command line (python load_seed_lab.py -h).

Grain
  fact_seed_test_replicate   one row per replicate of a count test (SG, CT, AA, TZ)
  fact_seed_purity_test      one row per purity test (PU)

Rules that shape the result
  - Pending tests are skipped and come in once the lab has read them.
  - Void tests and tests replaced by a retest are loaded. is_void = 1 marks the
    void ones; is_reportable = 0 marks both.
  - The event date is the read date. A result joins to the version of the lot's
    variety in effect on that date.
  - Retired test codes (WG, CD) and site codes (NPA, PRM, CLD, LAB) are mapped
    to the current ones. The code as received is kept.
  - A blank treatment is Unknown (-1), not Untreated.
  - A lot with a result but no row in dim_seed_lot is added as an inferred lot.

The load stops, and rolls back, when the files break the layout, when a test,
site, sample type or status code is not in the lists below, when a total does
not agree, or when a row already in the warehouse is missing from the files
(the extracts are cumulative, so that means an old or partial file). New
analyst initials and treatment codes do not stop it: they are added with the
name "Not in code list". Add them to the lists below and the next run fills
them in.

Needs Python 3.8 or later. openpyxl is used only to read the lab's control
totals; without it, or without that workbook, the load runs and the log says
the lab's totals were not checked.
"""

# ---------------------------------------------------------------------------
# FILE NAMES - the only thing to change each month
# ---------------------------------------------------------------------------
SAMPLES_FILE = "lims_samples_20261106.csv"
TESTS_FILE   = "lims_tests_20261106.csv"
REPS_FILE    = "lims_reps_20261106.csv"
PURITY_FILE  = "lims_purity_20261106.csv"

DATABASE     = "obs_wh.db"
LAYOUT_FILE  = "lims_layout_codes.xlsx"   # optional: sheet "Control totals"
# ---------------------------------------------------------------------------

import argparse
import csv
import math
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

SUBJECT = "Seed Lab"
UNKNOWN, NOT_APPLICABLE = -1, -2

# ---------------------------------------------------------------------------
# CODE LISTS, from lims_layout_codes.xlsx
# ---------------------------------------------------------------------------
# code: (name, class, what the "normal" count or main weight holds, method)
TEST_TYPES = {
    "SG": ("Standard germination", "Germination", "Normal seedlings",
           "AOSA Rules. Sweet corn 7 days, bean 8, onion 10, carrot 14."),
    "CT": ("Cold test", "Vigor", "Normal seedlings",
           "7 days at 10 C in soil, then 4 days at 25 C."),
    "AA": ("Accelerated aging", "Vigor", "Normal seedlings",
           "72 hours at 41 C, then a standard germination."),
    "TZ": ("Tetrazolium", "Viability", "Viable seeds",
           "Stain test, 2 x 100. Scored viable or nonviable."),
    "PU": ("Physical purity", "Purity", "Pure seed weight",
           "AOSA Rules. Separation by weight."),
}
RETIRED_TEST_CODES = {"WG": "SG", "CD": "CT"}
PURITY_CODE = "PU"

# code: (name, active ingredients, fungicide, insecticide)
TREATMENTS = {
    "UNT": ("Untreated", None, 0, 0),
    "T10": ("Thiram", "thiram", 1, 0),
    "T22": ("Standard fungicide", "fludioxonil + mefenoxam", 1, 0),
    "T31": ("Fungicide plus insecticide",
            "fludioxonil + mefenoxam + thiamethoxam", 1, 1),
    "T40": ("Film coat only", "polymer and colorant", 0, 0),
}
ANALYSTS = {
    "CK": "Charlotte Kaplan",
    "RW": "Regina Wood",
    "DJ": "Dmitri Jimenez",
    "MM": "Maria McCoy",
}
# LIMS site: warehouse facility_code. The last four were retired 16 Jan 2024.
SITES = {"NAM": "10", "PAR": "20", "CAL": "30", "BOI": "40",
         "NPA": "10", "PRM": "20", "CLD": "30", "LAB": "40"}
SAMPLE_TYPES = {"INT": "Intake", "CND": "Conditioned", "TRT": "Treated",
                "CAR": "Carryover", "QC": "Lab check"}
QC = "QC"
LOT_TYPES = {"N": "Production", "P": "Production", "B": "Blend", "S": "Stock"}

# ---------------------------------------------------------------------------
# TABLES, INDEXES AND VIEWS
# ---------------------------------------------------------------------------
DDL = [
"""CREATE TABLE IF NOT EXISTS dim_seed_test_type (
  test_type_key    INTEGER PRIMARY KEY,
  test_code        TEXT NOT NULL UNIQUE,
  test_name        TEXT NOT NULL,
  test_class       TEXT NOT NULL,
  result_measure   TEXT NOT NULL,
  method           TEXT,
  load_id          INTEGER NOT NULL
)""",
"""CREATE TABLE IF NOT EXISTS dim_seed_treatment (
  treatment_key       INTEGER PRIMARY KEY,
  treatment_code      TEXT NOT NULL UNIQUE,
  treatment_name      TEXT NOT NULL,
  active_ingredients  TEXT,
  has_fungicide       INTEGER CHECK (has_fungicide IN (0, 1)),
  has_insecticide     INTEGER CHECK (has_insecticide IN (0, 1)),
  load_id             INTEGER NOT NULL
)""",
"""CREATE TABLE IF NOT EXISTS dim_lab_analyst (
  analyst_key       INTEGER PRIMARY KEY,
  analyst_initials  TEXT NOT NULL UNIQUE,
  analyst_name      TEXT NOT NULL,
  load_id           INTEGER NOT NULL
)""",
"""CREATE TABLE IF NOT EXISTS dim_lab_sample (
  sample_key             INTEGER PRIMARY KEY,
  sample_no              TEXT NOT NULL UNIQUE,
  received_date          TEXT,
  sample_type_code       TEXT NOT NULL,
  sample_type_name       TEXT NOT NULL,
  crop_code              TEXT,
  crop_name              TEXT NOT NULL,
  lot_no_received        TEXT,
  variety_code_received  TEXT,
  site_code_received     TEXT,
  seed_size              TEXT,
  submitted_g            INTEGER,
  load_id                INTEGER NOT NULL
)""",
"""CREATE TABLE IF NOT EXISTS fact_seed_test_replicate (
  test_no             TEXT NOT NULL,
  replicate_no        INTEGER NOT NULL,
  read_date_key       INTEGER NOT NULL REFERENCES dim_date (date_key),
  login_date_key      INTEGER NOT NULL REFERENCES dim_date (date_key),
  plant_date_key      INTEGER NOT NULL REFERENCES dim_date (date_key),
  test_type_key       INTEGER NOT NULL REFERENCES dim_seed_test_type (test_type_key),
  lot_key             INTEGER NOT NULL REFERENCES dim_seed_lot (lot_key),
  variety_key         INTEGER NOT NULL REFERENCES dim_variety (variety_key),
  sample_key          INTEGER NOT NULL REFERENCES dim_lab_sample (sample_key),
  facility_key        INTEGER NOT NULL REFERENCES dim_facility (facility_key),
  treatment_key       INTEGER NOT NULL REFERENCES dim_seed_treatment (treatment_key),
  analyst_key         INTEGER NOT NULL REFERENCES dim_lab_analyst (analyst_key),
  is_void             INTEGER NOT NULL CHECK (is_void IN (0, 1)),
  is_reportable       INTEGER NOT NULL CHECK (is_reportable IN (0, 1)),
  seeds_planted       INTEGER NOT NULL CHECK (seeds_planted > 0),
  normal_seeds        INTEGER NOT NULL CHECK (normal_seeds >= 0),
  abnormal_seeds      INTEGER NOT NULL CHECK (abnormal_seeds >= 0),
  hard_seeds          INTEGER NOT NULL CHECK (hard_seeds >= 0),
  fresh_seeds         INTEGER NOT NULL CHECK (fresh_seeds >= 0),
  dead_seeds          INTEGER NOT NULL CHECK (dead_seeds >= 0),
  test_code_received  TEXT NOT NULL,
  retest_of_test_no   TEXT,
  lab_comment         TEXT,
  load_id             INTEGER NOT NULL,
  PRIMARY KEY (test_no, replicate_no),
  CHECK (normal_seeds + abnormal_seeds + hard_seeds + fresh_seeds + dead_seeds
         = seeds_planted),
  CHECK (NOT (is_void = 1 AND is_reportable = 1))
) WITHOUT ROWID""",
"""CREATE TABLE IF NOT EXISTS fact_seed_purity_test (
  test_no             TEXT NOT NULL PRIMARY KEY,
  read_date_key       INTEGER NOT NULL REFERENCES dim_date (date_key),
  login_date_key      INTEGER NOT NULL REFERENCES dim_date (date_key),
  plant_date_key      INTEGER NOT NULL REFERENCES dim_date (date_key),
  lot_key             INTEGER NOT NULL REFERENCES dim_seed_lot (lot_key),
  variety_key         INTEGER NOT NULL REFERENCES dim_variety (variety_key),
  sample_key          INTEGER NOT NULL REFERENCES dim_lab_sample (sample_key),
  facility_key        INTEGER NOT NULL REFERENCES dim_facility (facility_key),
  treatment_key       INTEGER NOT NULL REFERENCES dim_seed_treatment (treatment_key),
  analyst_key         INTEGER NOT NULL REFERENCES dim_lab_analyst (analyst_key),
  is_void             INTEGER NOT NULL CHECK (is_void IN (0, 1)),
  is_reportable       INTEGER NOT NULL CHECK (is_reportable IN (0, 1)),
  initial_weight_g    REAL NOT NULL CHECK (initial_weight_g > 0),
  pure_seed_g         REAL NOT NULL CHECK (pure_seed_g >= 0),
  other_crop_g        REAL NOT NULL CHECK (other_crop_g >= 0),
  inert_matter_g      REAL NOT NULL CHECK (inert_matter_g >= 0),
  weed_seed_g         REAL NOT NULL CHECK (weed_seed_g >= 0),
  retest_of_test_no   TEXT,
  lab_comment         TEXT,
  load_id             INTEGER NOT NULL,
  CHECK (pure_seed_g + other_crop_g + inert_matter_g + weed_seed_g > 0),
  CHECK (NOT (is_void = 1 AND is_reportable = 1))
)""",
"CREATE INDEX IF NOT EXISTS ix_seed_test_replicate_lot ON fact_seed_test_replicate (lot_key)",
"CREATE INDEX IF NOT EXISTS ix_seed_test_replicate_read_date ON fact_seed_test_replicate (read_date_key)",
"CREATE INDEX IF NOT EXISTS ix_seed_purity_test_lot ON fact_seed_purity_test (lot_key)",
"CREATE INDEX IF NOT EXISTS ix_seed_purity_test_read_date ON fact_seed_purity_test (read_date_key)",

# One row per replicate. Void and superseded tests are in, with the flags.
"""CREATE VIEW IF NOT EXISTS vw_seed_test_replicate AS
SELECT r.test_no, r.replicate_no, s.sample_no,
       rd.full_date AS read_date, rd.fiscal_year,
       t.test_code, t.test_name, t.test_class, t.result_measure,
       l.lot_no, l.crop_year, l.lot_type,
       v.variety_id, v.variety_code, v.variety_name, s.crop_name, v.stage,
       s.sample_type_name, f.facility_name, tr.treatment_code, tr.treatment_name,
       s.seed_size, a.analyst_name, r.is_void, r.is_reportable,
       r.seeds_planted, r.normal_seeds, r.abnormal_seeds, r.hard_seeds,
       r.fresh_seeds, r.dead_seeds,
       100.0 * r.normal_seeds / r.seeds_planted AS normal_pct
FROM fact_seed_test_replicate r
JOIN dim_date rd            ON rd.date_key = r.read_date_key
JOIN dim_seed_test_type t   ON t.test_type_key = r.test_type_key
JOIN dim_seed_lot l         ON l.lot_key = r.lot_key
JOIN dim_variety v          ON v.variety_key = r.variety_key
JOIN dim_lab_sample s       ON s.sample_key = r.sample_key
JOIN dim_facility f         ON f.facility_key = r.facility_key
JOIN dim_seed_treatment tr  ON tr.treatment_key = r.treatment_key
JOIN dim_lab_analyst a      ON a.analyst_key = r.analyst_key""",

# One row per count test. Void and superseded tests are in, with the flags.
# The key and flag columns are the same on every replicate of a test (checked
# at each load), so grouping by them does not split a test.
"""CREATE VIEW IF NOT EXISTS vw_seed_test AS
WITH test AS (
  SELECT test_no, read_date_key, login_date_key, plant_date_key, test_type_key,
         lot_key, variety_key, sample_key, facility_key, treatment_key,
         analyst_key, is_void, is_reportable, test_code_received,
         retest_of_test_no, lab_comment,
         COUNT(*)            AS replicate_count,
         SUM(seeds_planted)  AS seeds_planted,
         SUM(normal_seeds)   AS normal_seeds,
         SUM(abnormal_seeds) AS abnormal_seeds,
         SUM(hard_seeds)     AS hard_seeds,
         SUM(fresh_seeds)    AS fresh_seeds,
         SUM(dead_seeds)     AS dead_seeds,
         MAX(100.0 * normal_seeds / seeds_planted) AS high_replicate_normal_pct,
         MIN(100.0 * normal_seeds / seeds_planted) AS low_replicate_normal_pct
  FROM fact_seed_test_replicate
  GROUP BY test_no, read_date_key, login_date_key, plant_date_key, test_type_key,
         lot_key, variety_key, sample_key, facility_key, treatment_key,
         analyst_key, is_void, is_reportable, test_code_received,
         retest_of_test_no, lab_comment
)
SELECT x.test_no, s.sample_no,
       rd.full_date AS read_date, rd.fiscal_year,
       ld.full_date AS login_date, pd.full_date AS plant_date,
       t.test_code, x.test_code_received, t.test_name, t.test_class, t.result_measure,
       l.lot_no, l.crop_year, l.lot_type,
       v.variety_id, v.variety_code, v.variety_name, s.crop_name, v.stage,
       s.sample_type_name, f.facility_name, tr.treatment_code, tr.treatment_name,
       s.seed_size, a.analyst_name,
       x.is_void, x.is_reportable, x.retest_of_test_no, x.lab_comment,
       x.replicate_count, x.seeds_planted, x.normal_seeds, x.abnormal_seeds,
       x.hard_seeds, x.fresh_seeds, x.dead_seeds,
       100.0 * x.normal_seeds   / x.seeds_planted AS normal_pct,
       100.0 * x.abnormal_seeds / x.seeds_planted AS abnormal_pct,
       100.0 * x.hard_seeds     / x.seeds_planted AS hard_pct,
       100.0 * x.fresh_seeds    / x.seeds_planted AS fresh_pct,
       100.0 * x.dead_seeds     / x.seeds_planted AS dead_pct,
       x.high_replicate_normal_pct, x.low_replicate_normal_pct,
       x.high_replicate_normal_pct - x.low_replicate_normal_pct AS normal_spread_pct
FROM test x
JOIN dim_date rd            ON rd.date_key = x.read_date_key
JOIN dim_date ld            ON ld.date_key = x.login_date_key
JOIN dim_date pd            ON pd.date_key = x.plant_date_key
JOIN dim_seed_test_type t   ON t.test_type_key = x.test_type_key
JOIN dim_seed_lot l         ON l.lot_key = x.lot_key
JOIN dim_variety v          ON v.variety_key = x.variety_key
JOIN dim_lab_sample s       ON s.sample_key = x.sample_key
JOIN dim_facility f         ON f.facility_key = x.facility_key
JOIN dim_seed_treatment tr  ON tr.treatment_key = x.treatment_key
JOIN dim_lab_analyst a      ON a.analyst_key = x.analyst_key""",

# One row per purity test. Percentages are on the sum of the four components,
# not on the initial weight (AOSA).
"""CREATE VIEW IF NOT EXISTS vw_seed_purity_test AS
WITH test AS (
  SELECT p.*, p.pure_seed_g + p.other_crop_g + p.inert_matter_g + p.weed_seed_g
         AS component_total_g
  FROM fact_seed_purity_test p
)
SELECT x.test_no, s.sample_no,
       rd.full_date AS read_date, rd.fiscal_year,
       ld.full_date AS login_date, pd.full_date AS plant_date,
       l.lot_no, l.crop_year, l.lot_type,
       v.variety_id, v.variety_code, v.variety_name, s.crop_name, v.stage,
       s.sample_type_name, f.facility_name, tr.treatment_code, tr.treatment_name,
       s.seed_size, a.analyst_name,
       x.is_void, x.is_reportable, x.retest_of_test_no, x.lab_comment,
       x.initial_weight_g, x.pure_seed_g, x.other_crop_g, x.inert_matter_g,
       x.weed_seed_g, x.component_total_g,
       100.0 * x.pure_seed_g    / x.component_total_g AS pure_seed_pct,
       100.0 * x.other_crop_g   / x.component_total_g AS other_crop_pct,
       100.0 * x.inert_matter_g / x.component_total_g AS inert_matter_pct,
       100.0 * x.weed_seed_g    / x.component_total_g AS weed_seed_pct
FROM test x
JOIN dim_date rd            ON rd.date_key = x.read_date_key
JOIN dim_date ld            ON ld.date_key = x.login_date_key
JOIN dim_date pd            ON pd.date_key = x.plant_date_key
JOIN dim_seed_lot l         ON l.lot_key = x.lot_key
JOIN dim_variety v          ON v.variety_key = x.variety_key
JOIN dim_lab_sample s       ON s.sample_key = x.sample_key
JOIN dim_facility f         ON f.facility_key = x.facility_key
JOIN dim_seed_treatment tr  ON tr.treatment_key = x.treatment_key
JOIN dim_lab_analyst a      ON a.analyst_key = x.analyst_key""",

# One row per lot on hand at the latest month-end in fact_inventory_month.
# Void and superseded tests are left out. If two reportable germs share a read
# date, the one planted later wins, then the higher test number.
"""CREATE VIEW IF NOT EXISTS vw_lot_on_hand_germination AS
WITH on_hand AS (
  SELECT month_end_date_key, lot_key, MAX(variety_key) AS variety_key,
         SUM(on_hand_lbs) AS on_hand_lbs
  FROM fact_inventory_month
  WHERE month_end_date_key = (SELECT MAX(month_end_date_key) FROM fact_inventory_month)
  GROUP BY month_end_date_key, lot_key
  HAVING SUM(on_hand_lbs) > 0
),
germination AS (
  SELECT r.lot_key, r.test_no, r.read_date_key, r.sample_key, r.treatment_key,
         SUM(r.seeds_planted) AS seeds_planted,
         SUM(r.normal_seeds)  AS normal_seeds,
         ROW_NUMBER() OVER (PARTITION BY r.lot_key
                            ORDER BY r.read_date_key DESC, r.plant_date_key DESC,
                                     r.test_no DESC) AS recency
  FROM fact_seed_test_replicate r
  JOIN dim_seed_test_type t ON t.test_type_key = r.test_type_key
  WHERE t.test_code = 'SG' AND r.is_void = 0 AND r.is_reportable = 1
    AND r.lot_key > 0
  GROUP BY r.lot_key, r.test_no, r.read_date_key, r.plant_date_key,
           r.sample_key, r.treatment_key
)
SELECT d.full_date AS month_end_date,
       l.lot_no, l.crop_year, l.lot_type,
       v.variety_id, v.variety_code, v.variety_name, v.crop_name, v.stage,
       o.on_hand_lbs,
       ROUND(100.0 * g.normal_seeds / g.seeds_planted, 2) AS standard_germination_pct,
       gd.full_date AS germination_read_date,
       g.test_no AS germination_test_no,
       g.seeds_planted AS germination_seeds_planted,
       s.sample_type_name, tr.treatment_name, s.seed_size
FROM on_hand o
JOIN dim_date d                  ON d.date_key = o.month_end_date_key
JOIN dim_seed_lot l              ON l.lot_key = o.lot_key
JOIN dim_variety v               ON v.variety_key = o.variety_key
LEFT JOIN germination g          ON g.lot_key = o.lot_key AND g.recency = 1
LEFT JOIN dim_date gd            ON gd.date_key = g.read_date_key
LEFT JOIN dim_lab_sample s       ON s.sample_key = g.sample_key
LEFT JOIN dim_seed_treatment tr  ON tr.treatment_key = g.treatment_key""",
]

FIELDS = {
    "samples": ["sample_no", "recv_date", "samp_type", "crop", "variety_code",
                "lot_no", "site", "trt_code", "seed_size", "sample_g"],
    "tests": ["test_no", "sample_no", "test_code", "login_date", "plant_date",
              "read_date", "analyst", "status", "reportable", "retest_of", "comment"],
    "reps": ["test_no", "rep", "seeds", "normal", "abnormal", "hard", "fresh", "dead"],
    "purity": ["test_no", "init_wt_g", "pure_g", "othercrop_g", "inert_g", "weed_g"],
}
FILE_KEYS = {"samples": ["sample_no"], "tests": ["test_no"],
             "reps": ["test_no", "rep"], "purity": ["test_no"]}


class LoadError(Exception):
    """A check failed. The load is rolled back."""


class Problems:
    """Collects every problem found, so one run reports them all."""
    def __init__(self):
        self.items = []

    def add(self, text):
        self.items.append(text)

    def stop_if_any(self):
        if self.items:
            shown = self.items[:40]
            more = len(self.items) - len(shown)
            raise LoadError("\n  - ".join(["Load stopped:"] + shown)
                            + (f"\n  ... and {more} more" if more else ""))


# ---------------------------------------------------------------------------
# READ AND CHECK THE FILES
# ---------------------------------------------------------------------------
def read_file(path, kind, problems):
    if not path.is_file():
        raise LoadError(f"File not found: {path}")
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if sorted(reader.fieldnames or []) != sorted(FIELDS[kind]):
            raise LoadError(f"{path.name}: columns are {reader.fieldnames}, "
                            f"expected {FIELDS[kind]}")
        rows = []
        for line, row in enumerate(reader, start=2):
            if None in row or None in row.values():
                problems.add(f"{path.name} line {line}: wrong number of fields")
                continue
            rows.append({k: v.strip() for k, v in row.items()})
    counts = Counter(tuple(r[k] for k in FILE_KEYS[kind]) for r in rows)
    for key, n in counts.items():
        if n > 1:
            problems.add(f"{path.name}: key {' / '.join(key)} appears {n} times")
    return rows


def to_date(text, where, problems):
    """MM/DD/YYYY to a date, or None if blank."""
    if not text:
        return None
    try:
        return datetime.strptime(text, "%m/%d/%Y").date()
    except ValueError:
        problems.add(f"{where}: '{text}' is not a MM/DD/YYYY date")
        return None


def to_number(text, kind, where, problems):
    try:
        value = kind(text)
        if not math.isfinite(value):
            raise ValueError
        return value
    except ValueError:
        problems.add(f"{where}: '{text}' is not a number")
        return kind(0)


def date_key(day):
    return UNKNOWN if day is None else int(day.strftime("%Y%m%d"))


def convert_and_check(data, names, problems):
    """Turn text into dates and numbers in place. Check codes and links."""
    samples = {}
    for s in data["samples"]:
        where = f"{names['samples']} sample {s['sample_no']}"
        s["recv"] = to_date(s["recv_date"], where, problems)
        s["sample_g"] = (to_number(s["sample_g"], int, where, problems)
                         if s["sample_g"] else None)
        if s["recv"] is None:
            problems.add(f"{where}: no received date")
        if s["samp_type"] not in SAMPLE_TYPES:
            problems.add(f"{where}: sample type '{s['samp_type']}' is not in SAMPLE_TYPES")
        if s["site"] not in SITES:
            problems.add(f"{where}: site '{s['site']}' is not in SITES")
        s["lot"] = s["lot_no"].replace("-", "")
        if s["lot"] and not re.fullmatch(r"[NPBS]\d{6}", s["lot"]):
            problems.add(f"{where}: lot number '{s['lot_no']}' is not in the "
                         "expected form (N24-0105)")
        samples[s["sample_no"]] = s

    tests = {}
    for t in data["tests"]:
        where = f"{names['tests']} test {t['test_no']}"
        t["code"] = RETIRED_TEST_CODES.get(t["test_code"], t["test_code"])
        if t["code"] not in TEST_TYPES:
            problems.add(f"{where}: test code '{t['test_code']}' is not in TEST_TYPES")
        if t["status"] not in ("F", "V", "P"):
            problems.add(f"{where}: status '{t['status']}' is not F, V or P")
        if t["reportable"] not in ("Y", "N"):
            problems.add(f"{where}: reportable '{t['reportable']}' is not Y or N")
        if t["status"] == "V" and t["reportable"] == "Y":
            problems.add(f"{where}: void but marked reportable")
        if t["sample_no"] not in samples:
            problems.add(f"{where}: sample {t['sample_no']} is not in {names['samples']}")
        for field in ("login", "plant", "read"):
            t[field] = to_date(t[field + "_date"], where, problems)
        if t["status"] in ("F", "V") and t["read"] is None:
            problems.add(f"{where}: status {t['status']} but no read date")
        tests[t["test_no"]] = t
    for t in data["tests"]:
        if t["retest_of"] and t["retest_of"] not in tests:
            problems.add(f"{names['tests']} test {t['test_no']}: retest_of "
                         f"{t['retest_of']} is not in the file")

    with_results = {"reps": set(), "purity": set()}
    for kind, fields, cast in (("reps", FIELDS["reps"][1:], int),
                               ("purity", FIELDS["purity"][1:], float)):
        for row in data[kind]:
            where = f"{names[kind]} test {row['test_no']}"
            for field in fields:
                row[field] = to_number(row[field], cast, where, problems)
            test = tests.get(row["test_no"])
            if test is None:
                problems.add(f"{where}: not in {names['tests']}")
            elif (test["code"] == PURITY_CODE) != (kind == "purity"):
                problems.add(f"{where}: test code {test['test_code']} does not "
                             "belong in this file")
            with_results[kind].add(row["test_no"])
            if kind == "reps" and row["seeds"] != sum(
                    row[f] for f in ("normal", "abnormal", "hard", "fresh", "dead")):
                problems.add(f"{where} rep {row['rep']}: counts do not add to seeds")

    for t in data["tests"]:
        kind = "purity" if t["code"] == PURITY_CODE else "reps"
        if t["status"] in ("F", "V") and t["test_no"] not in with_results[kind]:
            problems.add(f"{names['tests']} test {t['test_no']}: status {t['status']} "
                         f"but no rows in {names[kind]}")
    return samples, tests


def check_lab_totals(path, raw, names, problems):
    """Compare the files with the lab's Control totals sheet. Returns, for each
    file, the sentence that goes in the load log."""
    missing = {k: "Lab control totals not checked: none given for this file." for k in names}
    if path is None or not path.is_file():
        return missing
    try:
        from openpyxl import load_workbook
    except ImportError:
        return {k: "Lab control totals not checked: openpyxl is not installed." for k in names}
    book = load_workbook(path, read_only=True, data_only=True)
    if "Control totals" not in book.sheetnames:
        return missing
    rows = [r[:3] for r in book["Control totals"].iter_rows(min_row=2, values_only=True)
            if r and r[0]]
    book.close()
    result = dict(missing)
    for kind, name in names.items():
        checked = 0
        for _, measure, expected in (r for r in rows if r[0] == name):
            data = raw[kind]
            if measure == "rows":
                found = len(data)
            elif measure.startswith("status "):
                found = sum(r["status"] == measure[7:] for r in data)
            elif measure.startswith("sum of ") and measure[7:] in FIELDS[kind]:
                found = math.fsum(r[measure[7:]] for r in data)
            else:
                problems.add(f"{path.name}: do not know how to check '{measure}'")
                continue
            checked += 1
            if abs(found - expected) > 0.0005:
                problems.add(f"{name}: {measure} is {found:g}, the lab says {expected:g}")
        if checked:
            result[kind] = f"Lab control totals checked and agreed: {checked}."
    return result


# ---------------------------------------------------------------------------
# WRITE
# ---------------------------------------------------------------------------
def merge(db, table, key_columns, columns, rows, load_id, surrogate=None):
    """Insert new business keys, update rows that changed, leave the rest alone.

    rows: {business key tuple: value tuple}, in the order of key_columns and
    columns. Returns (inserted keys, {updated key: names of changed columns}).
    """
    names = key_columns + columns
    held = {r[:len(key_columns)]: r[len(key_columns):]
            for r in db.execute(f"SELECT {', '.join(names)} FROM {table}")}
    new = [k for k in rows if k not in held]
    changed = {}
    for key, values in rows.items():
        if key in held and held[key] != values:
            changed[key] = {c for c, a, b in zip(columns, held[key], values) if a != b}

    next_key = None
    if surrogate:
        top = db.execute(f"SELECT COALESCE(MAX({surrogate}), 0) FROM {table}").fetchone()[0]
        next_key = max(top, 0) + 1
    insert_names = ([surrogate] if surrogate else []) + names + ["load_id"]
    marks = ", ".join("?" * len(insert_names))
    records = []
    for offset, key in enumerate(new):
        lead = (next_key + offset,) if surrogate else ()
        records.append(lead + key + rows[key] + (load_id,))
    db.executemany(f"INSERT INTO {table} ({', '.join(insert_names)}) VALUES ({marks})", records)
    db.executemany(
        f"UPDATE {table} SET {', '.join(c + ' = ?' for c in columns)}, load_id = ? "
        f"WHERE {' AND '.join(c + ' = ?' for c in key_columns)}",
        [rows[k] + (load_id,) + k for k in changed])
    return new, changed


def add_reserved(db, table, key_column, columns, load_id):
    """Rows -1 Unknown and -2 Not applicable. columns: {name: 'code', 'name' or None}"""
    for key, label in ((NOT_APPLICABLE, "Not applicable"), (UNKNOWN, "Unknown")):
        values = [{"code": str(key), "name": label, None: None}[v] for v in columns.values()]
        db.execute(
            f"INSERT OR IGNORE INTO {table} ({key_column}, {', '.join(columns)}, load_id) "
            f"VALUES ({', '.join('?' * (len(values) + 2))})", [key] + values + [load_id])


def lookup(db, table, code_column, key_column):
    return dict(db.execute(f"SELECT {code_column}, {key_column} FROM {table}"))


def check_nothing_missing(db, table, key_columns, rows, what, problems):
    held = set(db.execute(f"SELECT {', '.join(key_columns)} FROM {table}"))
    gone = sorted(held - set(rows))
    if gone:
        listed = ", ".join(" rep ".join(map(str, k)) for k in gone[:10])
        problems.add(f"{len(gone)} {what} already in {table} not in these files, or now "
                     f"pending: {listed}{' ...' if len(gone) > 10 else ''}. The extracts are "
                     "cumulative, so check for an old or partial file")


def load(db, data, samples, tests, names, lab_notes, run_at):
    problems, warnings = Problems(), []
    load_id = db.execute("SELECT COALESCE(MAX(load_id), 0) + 1 FROM etl_load_log").fetchone()[0]
    log = []

    def write_log(source, target, read, inserted, updated, skipped, control, note):
        log.append((load_id, run_at, SUBJECT, source, target, read, inserted, updated,
                    skipped, *control, note or None))

    for statement in DDL:
        db.execute(statement)

    # --- reserved rows and code lists ---------------------------------------
    add_reserved(db, "dim_seed_test_type", "test_type_key",
                 {"test_code": "code", "test_name": "name", "test_class": "name",
                  "result_measure": "name"}, load_id)
    add_reserved(db, "dim_seed_treatment", "treatment_key",
                 {"treatment_code": "code", "treatment_name": "name"}, load_id)
    add_reserved(db, "dim_lab_analyst", "analyst_key",
                 {"analyst_initials": "code", "analyst_name": "name"}, load_id)
    add_reserved(db, "dim_lab_sample", "sample_key",
                 {"sample_no": "code", "sample_type_code": "code",
                  "sample_type_name": "name", "crop_name": "name"}, load_id)

    loaded = {n: t for n, t in tests.items() if t["status"] in ("F", "V")}
    pending = {n: t for n, t in tests.items() if t["status"] == "P"}

    treatments = {(c,): v for c, v in TREATMENTS.items()}
    analysts = {(c,): (n,) for c, n in ANALYSTS.items()}
    new_treatments = sorted({s["trt_code"] for s in samples.values()}
                            - set(TREATMENTS) - {""})
    new_analysts = sorted({t["analyst"] for t in loaded.values()} - set(ANALYSTS) - {""})
    for code in new_treatments:
        treatments[(code,)] = ("Not in code list", None, None, None)
        warnings.append(f"Treatment {code} is not in TREATMENTS; added as 'Not in code list'.")
    for code in new_analysts:
        analysts[(code,)] = ("Not in code list",)
        warnings.append(f"Analyst {code} is not in ANALYSTS; added as 'Not in code list'.")

    for table, key, code, columns, rows, extra in (
            ("dim_seed_test_type", "test_type_key", "test_code",
             ["test_name", "test_class", "result_measure", "method"],
             {(c,): v for c, v in TEST_TYPES.items()}, []),
            ("dim_seed_treatment", "treatment_key", "treatment_code",
             ["treatment_name", "active_ingredients", "has_fungicide", "has_insecticide"],
             treatments, new_treatments),
            ("dim_lab_analyst", "analyst_key", "analyst_initials",
             ["analyst_name"], analysts, new_analysts)):
        new, changed = merge(db, table, [code], columns, rows, load_id, key)
        held = db.execute(f"SELECT COUNT(*) FROM {table} WHERE {key} > 0 AND {code} IN "
                          f"({', '.join('?' * len(rows))})", [k[0] for k in rows]).fetchone()[0]
        note = "Code list in the script, from lims_layout_codes.xlsx. Counts leave out the 2 reserved rows."
        if extra:
            note += f" Not in code list: {', '.join(extra)}."
        write_log(Path(__file__).name, table, len(rows), len(new), len(changed), 0,
                  ("codes", len(rows), held), note)

    # --- dim_lab_sample -----------------------------------------------------
    crops = dict(db.execute("SELECT DISTINCT crop_code, crop_name FROM dim_variety "
                            "WHERE crop_code IS NOT NULL"))
    for s in samples.values():
        if s["crop"] not in crops:
            problems.add(f"{names['samples']} sample {s['sample_no']}: crop '{s['crop']}' "
                         "is not in dim_variety")
    problems.stop_if_any()
    rows = {(s["sample_no"],): (
        s["recv"].isoformat(), s["samp_type"], SAMPLE_TYPES[s["samp_type"]],
        s["crop"], crops[s["crop"]], s["lot_no"] or None, s["variety_code"] or None,
        s["site"], s["seed_size"] or None, s["sample_g"]) for s in samples.values()}
    new, changed = merge(db, "dim_lab_sample", ["sample_no"],
                         ["received_date", "sample_type_code", "sample_type_name",
                          "crop_code", "crop_name", "lot_no_received", "variety_code_received",
                          "site_code_received", "seed_size", "submitted_g"],
                         rows, load_id, "sample_key")
    reserved = {("-1",): None, ("-2",): None}
    check_nothing_missing(db, "dim_lab_sample", ["sample_no"], {**rows, **reserved},
                          "sample(s)", problems)
    write_log(names["samples"], "dim_lab_sample", len(rows), len(new), len(changed), 0,
              ("sample_g", sum(s["sample_g"] or 0 for s in samples.values()),
               db.execute("SELECT SUM(submitted_g) FROM dim_lab_sample").fetchone()[0]),
              lab_notes["samples"] + " Counts leave out the 2 reserved rows.")

    # --- varieties: which version is in effect on a date ---------------------
    versions_by_id, versions_by_code = defaultdict(list), defaultdict(list)
    for key, vid, code, start, end in db.execute(
            "SELECT variety_key, variety_id, variety_code, eff_from, eff_to FROM dim_variety"):
        versions_by_id[vid].append((start, end, key))
        versions_by_code[code].append((start, end, vid))

    def in_effect(versions, day):
        hits = [x for start, end, x in versions if start <= day.isoformat() <= end]
        return hits[0] if len(hits) == 1 else None

    # --- dim_seed_lot: inferred lots only. Existing rows are never touched. ---
    lots = {no: (key, vid) for no, key, vid in
            db.execute("SELECT lot_no, lot_key, variety_id FROM dim_seed_lot")}
    used = {t["sample_no"] for t in loaded.values()}
    inferred, waiting = {}, set()
    for s in sorted(samples.values(), key=lambda x: (x["recv"], x["sample_no"])):
        if not s["lot"] or s["lot"] in lots or s["lot"] in inferred:
            continue
        if s["sample_no"] not in used:
            waiting.add(s["lot"])          # pending only: no fact row yet
            continue
        vid = in_effect(versions_by_code[s["variety_code"]], s["recv"])
        if vid is None:
            warnings.append(f"Inferred lot {s['lot']}: variety code '{s['variety_code']}' "
                            "not found; variety set to Unknown.")
        inferred[s["lot"]] = (vid or str(UNKNOWN), 2000 + int(s["lot"][1:3]),
                              LOT_TYPES[s["lot"][0]])
    waiting -= set(inferred)
    top = db.execute("SELECT MAX(lot_key) FROM dim_seed_lot").fetchone()[0]
    for lot_key, (lot_no, (vid, year, kind)) in enumerate(sorted(inferred.items()), top + 1):
        db.execute("INSERT INTO dim_seed_lot (lot_key, lot_no, variety_id, crop_year, lot_type, "
                   "production_system, first_receipt_date, is_inferred, load_id) "
                   "VALUES (?, ?, ?, ?, ?, 'Unknown', NULL, 1, ?)",
                   (lot_key, lot_no, vid, year, kind, load_id))
        lots[lot_no] = (lot_key, vid)
    no_lot = sum(not s["lot"] for s in samples.values())
    held_back = sum(s["lot"] in waiting for s in samples.values())
    tested = {samples[n]["lot"] for n in used} - {""}
    note = "Inferred lots only. "
    note += f"Added: {', '.join(sorted(inferred))}. " if inferred else "None added. "
    note += f"Skipped {no_lot + held_back} samples: {no_lot} with no lot number"
    note += (f", {held_back} with pending tests only on a lot not in the dimension "
             f"({', '.join(sorted(waiting))})." if waiting else ".")
    write_log(names["samples"], "dim_seed_lot", len(samples), len(inferred), 0,
              no_lot + held_back, ("lots_with_results", len(tested),
                                   sum(lot in lots for lot in tested)), note)

    # --- keys shared by every row of a test ----------------------------------
    sample_keys = lookup(db, "dim_lab_sample", "sample_no", "sample_key")
    type_keys = lookup(db, "dim_seed_test_type", "test_code", "test_type_key")
    treatment_keys = lookup(db, "dim_seed_treatment", "treatment_code", "treatment_key")
    analyst_keys = lookup(db, "dim_lab_analyst", "analyst_initials", "analyst_key")
    facility_keys = lookup(db, "dim_facility", "facility_code", "facility_key")
    known_dates = {r[0] for r in db.execute("SELECT date_key FROM dim_date")}

    header = {}
    disagree = set()
    for no, t in loaded.items():
        s = samples[t["sample_no"]]
        if s["lot"]:
            lot_key, vid = lots[s["lot"]]
            variety_key = in_effect(versions_by_id[vid], t["read"])
            if variety_key is None:
                warnings.append(f"Test {no}: no single version of variety {vid} in effect on "
                                f"{t['read']}; variety set to Unknown.")
                variety_key = UNKNOWN
            if in_effect(versions_by_code[s["variety_code"]], s["recv"]) != vid:
                disagree.add(s["sample_no"])
        else:
            lot_key = variety_key = NOT_APPLICABLE if s["samp_type"] == QC else UNKNOWN
        days = [date_key(t[d]) for d in ("read", "login", "plant")]
        for day in days:
            if day not in known_dates:
                problems.add(f"Test {no}: date {day} is not in dim_date")
        header[no] = {
            "read_date_key": days[0], "login_date_key": days[1], "plant_date_key": days[2],
            "test_type_key": type_keys[t["code"]],
            "lot_key": lot_key, "variety_key": variety_key,
            "sample_key": sample_keys[s["sample_no"]],
            "facility_key": facility_keys[SITES[s["site"]]],
            "treatment_key": treatment_keys[s["trt_code"]] if s["trt_code"] else UNKNOWN,
            "analyst_key": analyst_keys[t["analyst"]] if t["analyst"] else UNKNOWN,
            "is_void": int(t["status"] == "V"),
            "is_reportable": int(t["reportable"] == "Y"),
            "test_code_received": t["test_code"],
            "retest_of_test_no": t["retest_of"] or None,
            "lab_comment": t["comment"] or None,
        }
    if disagree:
        warnings.append(f"{len(disagree)} sample(s) carry a variety code that is not the lot's "
                        f"variety; the lot's variety was used: {', '.join(sorted(disagree)[:20])}")
    problems.stop_if_any()

    # --- the two facts --------------------------------------------------------
    all_head = list(next(iter(header.values()))) if header else []
    facts = (

… (the rest is in the original file)
```

## obs\_wh.db

[Open the file](output/obs_wh.db) · SQLite database, 2.2 MB

**Table: dim\_date** (4,020 rows)

| date\_key | full\_date | calendar\_year | calendar\_qtr | month\_no | month\_name | iso\_week | is\_month\_end | fiscal\_year | day\_name |
|---|---|---|---|---|---|---|---|---|---|
| -2 |   |   |   |   | Not applicable |   |   |   | Not applicable |
| -1 |   |   |   |   | Unknown |   |   |   | Unknown |
| 20200101 | 2020-01-01 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Wed |
| 20200102 | 2020-01-02 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Thu |
| 20200103 | 2020-01-03 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Fri |
| 20200104 | 2020-01-04 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Sat |
| 20200105 | 2020-01-05 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Sun |
| 20200106 | 2020-01-06 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Mon |
| 20200107 | 2020-01-07 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Tue |
| 20200108 | 2020-01-08 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Wed |
| 20200109 | 2020-01-09 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Thu |
| 20200110 | 2020-01-10 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Fri |
| 20200111 | 2020-01-11 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Sat |
| 20200112 | 2020-01-12 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Sun |
| 20200113 | 2020-01-13 | 2020 | 1 | 1 | Jan | 3 | 0 | 2020 | Mon |

… (4,005 more rows in the original file)

**Table: dim\_facility** (6 rows)

| facility\_key | facility\_code | facility\_name | facility\_type | city | state | load\_id |
|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable | Not applicable | Not applicable |   | 2001 |
| -1 | -1 | Unknown | Unknown | Unknown |   | 2001 |
| 1 | 10 | Nampa Conditioning Plant | Conditioning | Nampa | ID | 2001 |
| 2 | 20 | Parma Receiving and Conditioning | Conditioning | Parma | ID | 2001 |
| 3 | 30 | Caldwell Cold Storage | Storage | Caldwell | ID | 2001 |
| 4 | 40 | Boise Research and Seed Lab | Laboratory | Boise | ID | 2001 |

**Table: dim\_grower** (38 rows)

| grower\_key | grower\_no | grower\_name | county | state | load\_id |
|---|---|---|---|---|---|
| -2 | -2 | Not applicable |   |   | 2001 |
| -1 | -1 | Unknown |   |   | 2001 |
| 1 | G1007 | Sand Hollow Farms | Ada | ID | 2001 |
| 2 | G1014 | Deer Flat Ag | Owyhee | ID | 2001 |
| 3 | G1021 | Roswell Bench Farms | Payette | ID | 2001 |
| 4 | G1028 | Apple Valley Farming | Canyon | ID | 2001 |
| 5 | G1035 | Big Bend Seed Growers | Malheur | OR | 2001 |
| 6 | G1042 | Nyssa Ridge Farms | Malheur | OR | 2001 |
| 7 | G1049 | Ten Davis Farms | Payette | ID | 2001 |
| 8 | G1056 | Lower Boise Ag Partners | Owyhee | ID | 2001 |
| 9 | G1063 | Arena Valley Farms | Payette | ID | 2001 |
| 10 | G1070 | Notus Bottoms LLC | Canyon | ID | 2001 |
| 11 | G1077 | Greenleaf Seed Farms | Payette | ID | 2001 |
| 12 | G1084 | Sunny Slope Produce | Payette | ID | 2001 |
| 13 | G1091 | Snake Bend Farms | Canyon | ID | 2001 |

… (23 more rows in the original file)

**Table: dim\_variety** (121 rows)

| variety\_key | variety\_id | variety\_code | variety\_name | crop\_code | crop\_name | species | stage | maturity\_type | eff\_from | eff\_to | is\_current | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable | Not applicable |   | Not applicable |   | Not applicable |   | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| -1 | -1 | Unknown | Unknown |   | Unknown |   | Unknown |   | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 1 | V0303 | SC4303 | Silver Butte | SC | Sweet corn | Zea mays | Commercial | Early | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 2 | V0306 | XSC-18306 | XSC-18306 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-03-12 | 0 | 2001 |
| 3 | V0310 | SC4310 | Honey Bench | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 4 | V0314 | SC4314 | Table Rock | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 5 | V0315 | XSC-19315 | XSC-19315 | SC | Sweet corn | Zea mays | Precommercial | Full | 1900-01-01 | 2025-11-02 | 0 | 2001 |
| 6 | V0318 | SC4318 | Kestrel | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 7 | V0319 | SC4319 | Sagebrush Sweet | SC | Sweet corn | Zea mays | Commercial | Mid | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 8 | V0323 | XSC-21323 | XSC-21323 | SC | Sweet corn | Zea mays | Precommercial | Full | 1900-01-01 | 2024-02-11 | 0 | 2001 |
| 9 | V0326 | XSC-19326 | XSC-19326 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-02-16 | 0 | 2001 |
| 10 | V0330 | SC4330 | Trestle | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 11 | V0331 | SC4331 | Bannock | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 12 | V0334 | XSC-21334 | XSC-21334 | SC | Sweet corn | Zea mays | Precommercial | Mid | 1900-01-01 | 2024-07-22 | 0 | 2001 |
| 13 | V0336 | XSC-18336 | XSC-18336 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-09-05 | 0 | 2001 |

… (106 more rows in the original file)

**Table: dim\_seed\_lot** (607 rows)

| lot\_key | lot\_no | variety\_id | crop\_year | lot\_type | production\_system | first\_receipt\_date | is\_inferred | load\_id |
|---|---|---|---|---|---|---|---|---|
| -2 | -2 | -2 |   | Not applicable |   |   | 0 | 2001 |
| -1 | -1 | -1 |   | Unknown |   |   | 0 | 2001 |
| 1 | N210015 | V0387 | 2021 | Production | Conventional | 2021-07-30 | 0 | 2001 |
| 2 | N210016 | V0398 | 2021 | Production | Conventional | 2021-08-04 | 0 | 2001 |
| 3 | P210025 | V0434 | 2021 | Production | Conventional | 2021-08-18 | 0 | 2001 |
| 4 | N210020 | V0493 | 2021 | Production | Conventional | 2021-08-25 | 0 | 2001 |
| 5 | N210023 | V0470 | 2021 | Production | Organic | 2021-08-30 | 0 | 2001 |
| 6 | N210026 | V0434 | 2021 | Production | Conventional | 2021-08-30 | 0 | 2001 |
| 7 | N210032 | V0487 | 2021 | Production | Conventional | 2021-09-06 | 0 | 2001 |
| 8 | N210033 | V0491 | 2021 | Production | Conventional | 2021-09-13 | 0 | 2001 |
| 9 | P210031 | V0440 | 2021 | Production | Conventional | 2021-09-13 | 0 | 2001 |
| 10 | N210035 | V0446 | 2021 | Production | Conventional | 2021-09-15 | 0 | 2001 |
| 11 | N210039 | V0315 | 2021 | Production | Conventional | 2021-09-16 | 0 | 2001 |
| 12 | N210044 | V0457 | 2021 | Production | Conventional | 2021-09-16 | 0 | 2001 |
| 13 | P210036 | V0464 | 2021 | Production | Conventional | 2021-09-20 | 0 | 2001 |

… (592 more rows in the original file)

**Table: fact\_seed\_receipt** (860 rows)

| receipt\_no | receipt\_date\_key | lot\_key | variety\_key | grower\_key | facility\_key | gross\_lbs | tare\_lbs | field\_moisture\_pct | load\_id |
|---|---|---|---|---|---|---|---|---|---|
| R50219 | 20210730 | 1 | 33 | 9 | 1 | 16774 | 14125 | 8.5 | 2001 |
| R50222 | 20210804 | 2 | 36 | 5 | 1 | 16093 | 14384 | 10.5 | 2001 |
| R50224 | 20210818 | 3 | 49 | 17 | 2 | 15728 | 14656 | 10.3 | 2001 |
| R50227 | 20210825 | 4 | 74 | 14 | 1 | 27590 | 14733 | 13.2 | 2001 |
| R50229 | 20210825 | 4 | 74 | 14 | 1 | 26700 | 13748 | 12.2 | 2001 |
| R50231 | 20210830 | 5 | 66 | 24 | 1 | 33192 | 14544 | 15.7 | 2001 |
| R50233 | 20210830 | 5 | 66 | 24 | 1 | 33265 | 14320 | 13.5 | 2001 |
| R50234 | 20210830 | 6 | 49 | 6 | 1 | 15275 | 13480 | 8.7 | 2001 |
| R50236 | 20210906 | 7 | 72 | 22 | 1 | 31076 | 14640 | 12.3 | 2001 |
| R50239 | 20210906 | 7 | 72 | 22 | 1 | 31536 | 15023 | 15.1 | 2001 |
| R50242 | 20210906 | 7 | 72 | 22 | 1 | 30602 | 13855 | 15 | 2001 |
| R50244 | 20210913 | 8 | 73 | 22 | 1 | 27481 | 14439 | 11 | 2001 |
| R50247 | 20210913 | 8 | 73 | 22 | 1 | 27833 | 13059 | 13.4 | 2001 |
| R50249 | 20210913 | 9 | 51 | 2 | 2 | 17453 | 13423 | 8.2 | 2001 |
| R50251 | 20210915 | 10 | 53 | 16 | 1 | 15784 | 13154 | 9.1 | 2001 |

… (845 more rows in the original file)

**Table: fact\_inventory\_month** (11,991 rows)

| month\_end\_date\_key | lot\_key | facility\_key | variety\_key | on\_hand\_lbs | load\_id |
|---|---|---|---|---|---|
| 20230731 | 1 | 1 | 33 | 248 | 2004 |
| 20230731 | 1 | 3 | 33 | 462 | 2004 |
| 20230731 | 2 | 3 | 36 | 433 | 2004 |
| 20230731 | 3 | 3 | 49 | 41 | 2004 |
| 20230731 | 5 | 1 | 66 | 3891 | 2004 |
| 20230731 | 6 | 1 | 49 | 179 | 2004 |
| 20230731 | 6 | 3 | 49 | 333 | 2004 |
| 20230731 | 7 | 1 | 72 | 5145 | 2004 |
| 20230731 | 10 | 3 | 53 | 239 | 2004 |
| 20230731 | 16 | 3 | 49 | 164 | 2004 |
| 20230731 | 17 | 1 | 66 | 6018 | 2004 |
| 20230731 | 19 | 2 | 7 | 3652 | 2004 |
| 20230731 | 19 | 3 | 7 | 1965 | 2004 |
| 20230731 | 20 | 2 | 20 | 2025 | 2004 |
| 20230731 | 21 | 1 | 10 | 8800 | 2004 |

… (11,976 more rows in the original file)

**Table: etl\_load\_log** (66 rows)

| log\_id | load\_id | run\_at | subject\_area | source\_file | target\_table | rows\_read | rows\_inserted | rows\_updated | rows\_skipped | control\_name | control\_source | control\_loaded | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2001 | 2023-07-05 06:10:02 | Receiving | erp\_receipts\_init.csv | fact\_seed\_receipt | 172 | 172 | 0 | 0 | net\_lbs | 2191386 | 2191386 | Initial history load |
| 2 | 2004 | 2023-08-01 06:13:40 | Inventory | erp\_inventory\_202307.csv | fact\_inventory\_month | 127 | 127 | 0 | 0 | on\_hand\_lbs | 614330 | 614330 |   |
| 3 | 2004 | 2023-08-01 06:13:40 | Receiving | erp\_receipts\_202307.csv | fact\_seed\_receipt | 5 | 5 | 0 | 0 | net\_lbs | 29884 | 29884 |   |
| 4 | 2007 | 2023-09-01 06:13:41 | Inventory | erp\_inventory\_202308.csv | fact\_inventory\_month | 160 | 160 | 0 | 0 | on\_hand\_lbs | 711134 | 711134 |   |
| 5 | 2007 | 2023-09-01 06:13:41 | Receiving | erp\_receipts\_202308.csv | fact\_seed\_receipt | 36 | 36 | 0 | 0 | net\_lbs | 173786 | 173786 |   |
| 6 | 2010 | 2023-10-02 06:11:32 | Inventory | erp\_inventory\_202309.csv | fact\_inventory\_month | 209 | 209 | 0 | 0 | on\_hand\_lbs | 1849755 | 1849755 |   |
| 7 | 2010 | 2023-10-02 06:11:32 | Receiving | erp\_receipts\_202309.csv | fact\_seed\_receipt | 93 | 93 | 0 | 0 | net\_lbs | 1386059 | 1386059 |   |
| 8 | 2013 | 2023-11-01 06:12:41 | Inventory | erp\_inventory\_202310.csv | fact\_inventory\_month | 225 | 225 | 0 | 0 | on\_hand\_lbs | 2200962 | 2200962 |   |
| 9 | 2013 | 2023-11-01 06:12:41 | Receiving | erp\_receipts\_202310.csv | fact\_seed\_receipt | 29 | 29 | 0 | 0 | net\_lbs | 456417 | 456417 |   |
| 10 | 2016 | 2023-12-01 06:13:54 | Inventory | erp\_inventory\_202311.csv | fact\_inventory\_month | 232 | 232 | 0 | 0 | on\_hand\_lbs | 2226142 | 2226142 |   |
| 11 | 2019 | 2024-01-02 06:13:59 | Inventory | erp\_inventory\_202312.csv | fact\_inventory\_month | 242 | 242 | 0 | 0 | on\_hand\_lbs | 2120120 | 2120120 |   |
| 12 | 2022 | 2024-02-01 06:10:57 | Inventory | erp\_inventory\_202401.csv | fact\_inventory\_month | 244 | 244 | 0 | 0 | on\_hand\_lbs | 1963813 | 1963813 |   |
| 13 | 2025 | 2024-03-01 06:13:55 | Inventory | erp\_inventory\_202402.csv | fact\_inventory\_month | 241 | 241 | 0 | 0 | on\_hand\_lbs | 1715505 | 1715505 |   |
| 14 | 2028 | 2024-04-01 06:13:19 | Inventory | erp\_inventory\_202403.csv | fact\_inventory\_month | 235 | 235 | 0 | 0 | on\_hand\_lbs | 1521211 | 1521211 |   |
| 15 | 2031 | 2024-05-01 06:11:31 | Inventory | erp\_inventory\_202404.csv | fact\_inventory\_month | 233 | 233 | 0 | 0 | on\_hand\_lbs | 1371761 | 1371761 |   |

… (51 more rows in the original file)

**Table: dim\_seed\_test\_type** (7 rows)

| test\_type\_key | test\_code | test\_name | test\_class | result\_measure | method | load\_id |
|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable | Not applicable | Not applicable |   | 2122 |
| -1 | -1 | Unknown | Unknown | Unknown |   | 2122 |
| 1 | SG | Standard germination | Germination | Normal seedlings | AOSA Rules. Sweet corn 7 days, bean 8, onion 10, carrot 14. | 2122 |
| 2 | CT | Cold test | Vigor | Normal seedlings | 7 days at 10 C in soil, then 4 days at 25 C. | 2122 |
| 3 | AA | Accelerated aging | Vigor | Normal seedlings | 72 hours at 41 C, then a standard germination. | 2122 |
| 4 | TZ | Tetrazolium | Viability | Viable seeds | Stain test, 2 x 100. Scored viable or nonviable. | 2122 |
| 5 | PU | Physical purity | Purity | Pure seed weight | AOSA Rules. Separation by weight. | 2122 |

**Table: dim\_seed\_treatment** (7 rows)

| treatment\_key | treatment\_code | treatment\_name | active\_ingredients | has\_fungicide | has\_insecticide | load\_id |
|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable |   |   |   | 2122 |
| -1 | -1 | Unknown |   |   |   | 2122 |
| 1 | UNT | Untreated |   | 0 | 0 | 2122 |
| 2 | T10 | Thiram | thiram | 1 | 0 | 2122 |
| 3 | T22 | Standard fungicide | fludioxonil + mefenoxam | 1 | 0 | 2122 |
| 4 | T31 | Fungicide plus insecticide | fludioxonil + mefenoxam + thiamethoxam | 1 | 1 | 2122 |
| 5 | T40 | Film coat only | polymer and colorant | 0 | 0 | 2122 |

**Table: dim\_lab\_analyst** (6 rows)

| analyst\_key | analyst\_initials | analyst\_name | load\_id |
|---|---|---|---|
| -2 | -2 | Not applicable | 2122 |
| -1 | -1 | Unknown | 2122 |
| 1 | CK | Charlotte Kaplan | 2122 |
| 2 | RW | Regina Wood | 2122 |
| 3 | DJ | Dmitri Jimenez | 2122 |
| 4 | MM | Maria McCoy | 2122 |

**Table: dim\_lab\_sample** (1,895 rows)

| sample\_key | sample\_no | received\_date | sample\_type\_code | sample\_type\_name | crop\_code | crop\_name | lot\_no\_received | variety\_code\_received | site\_code\_received | seed\_size | submitted\_g | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -2 | -2 |   | -2 | Not applicable |   | Not applicable |   |   |   |   |   | 2122 |
| -1 | -1 |   | -1 | Unknown |   | Unknown |   |   |   |   |   | 2122 |
| 1 | 23-00387 | 2023-07-03 | CAR | Carryover | SC | Sweet corn | P21-0044 | XSC-18351 | PRM | LR | 2000 | 2122 |
| 2 | 23-00388 | 2023-07-03 | CAR | Carryover | ON | Onion | P22-0018 | XON-21398 | CLD |   | 500 | 2122 |
| 3 | 23-00389 | 2023-07-06 | CAR | Carryover | BN | Garden bean | P22-0057 | XBN-20470 | PRM |   | 1500 | 2122 |
| 4 | 23-00390 | 2023-07-10 | QC | Lab check | SC | Sweet corn |   |   | LAB |   | 1500 | 2122 |
| 5 | 23-00391 | 2023-07-10 | QC | Lab check | ON | Onion |   |   | LAB |   | 1000 | 2122 |
| 6 | 23-00392 | 2023-07-12 | CAR | Carryover | SC | Sweet corn | N22-0179 | SC4331 | NPA | LF | 2000 | 2122 |
| 7 | 23-00393 | 2023-07-13 | CAR | Carryover | CR | Carrot | N21-0026 | XCR-21434 | CLD |   | 1000 | 2122 |
| 8 | 23-00394 | 2023-07-14 | CAR | Carryover | BN | Garden bean | P22-0053 | BN4472 | PRM |   | 1500 | 2122 |
| 9 | 23-00395 | 2023-07-17 | CAR | Carryover | ON | Onion | P22-0048 | ON4412 | CLD |   | 1000 | 2122 |
| 10 | 23-00396 | 2023-07-17 | CAR | Carryover | CR | Carrot | N22-0096 | CR4430 | CLD |   | 1000 | 2122 |
| 11 | 23-00397 | 2023-07-18 | CAR | Carryover | ON | Onion | S22-0016 | ON4387 | CLD |   | 500 | 2122 |
| 12 | 23-00398 | 2023-07-19 | CAR | Carryover | SC | Sweet corn | N21-0064 | SC4330 | NPA | MR | 1500 | 2122 |
| 13 | 23-00399 | 2023-07-19 | CAR | Carryover | ON | Onion | N22-0065 | XON-22403 | CLD |   | 500 | 2122 |

… (1,880 more rows in the original file)

**Table: fact\_seed\_test\_replicate** (10,518 rows)

| test\_no | replicate\_no | read\_date\_key | login\_date\_key | plant\_date\_key | test\_type\_key | lot\_key | variety\_key | sample\_key | facility\_key | treatment\_key | analyst\_key | is\_void | is\_reportable | seeds\_planted | normal\_seeds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T041807 | 1 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 45 |
| T041807 | 2 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 47 |
| T041807 | 3 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 46 |
| T041807 | 4 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 48 |
| T041807 | 5 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 47 |
| T041807 | 6 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 48 |
| T041807 | 7 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 46 |
| T041807 | 8 | 20230712 | 20230703 | 20230705 | 1 | 20 | 20 | 1 | 2 | -1 | 2 | 0 | 1 | 50 | 45 |
| T041808 | 1 | 20230718 | 20230703 | 20230707 | 2 | 20 | 20 | 1 | 2 | -1 | 1 | 0 | 1 | 50 | 36 |
| T041808 | 2 | 20230718 | 20230703 | 20230707 | 2 | 20 | 20 | 1 | 2 | -1 | 1 | 0 | 1 | 50 | 42 |
| T041808 | 3 | 20230718 | 20230703 | 20230707 | 2 | 20 | 20 | 1 | 2 | -1 | 1 | 0 | 1 | 50 | 39 |
| T041808 | 4 | 20230718 | 20230703 | 20230707 | 2 | 20 | 20 | 1 | 2 | -1 | 1 | 0 | 1 | 50 | 39 |
| T041809 | 1 | 20230717 | 20230703 | 20230707 | 1 | 29 | 36 | 2 | 3 | -1 | 1 | 0 | 1 | 100 | 86 |
| T041809 | 2 | 20230717 | 20230703 | 20230707 | 1 | 29 | 36 | 2 | 3 | -1 | 1 | 0 | 1 | 100 | 89 |
| T041809 | 3 | 20230717 | 20230703 | 20230707 | 1 | 29 | 36 | 2 | 3 | -1 | 1 | 0 | 1 | 100 | 89 |

… (10,503 more rows and more columns in the original file)

**Table: fact\_seed\_purity\_test** (549 rows)

| test\_no | read\_date\_key | login\_date\_key | plant\_date\_key | lot\_key | variety\_key | sample\_key | facility\_key | treatment\_key | analyst\_key | is\_void | is\_reportable | initial\_weight\_g | pure\_seed\_g | other\_crop\_g | inert\_matter\_g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T041832 | 20230804 | 20230801 | 20230804 | 116 | 40 | 23 | 1 | -1 | 2 | 0 | 1 | 7.146 | 7.12 | 0 | 0.013 |
| T041836 | 20230804 | 20230802 | 20230804 | 118 | 35 | 26 | 2 | -1 | 1 | 0 | 1 | 7.058 | 7.048 | 0 | 0.004 |
| T041851 | 20230809 | 20230809 | 20230809 | 122 | 29 | 39 | 1 | -1 | 3 | 0 | 1 | 7.015 | 6.966 | 0 | 0.033 |
| T041854 | 20230814 | 20230810 | 20230814 | 123 | 30 | 41 | 1 | -1 | 2 | 0 | 1 | 7.163 | 7.137 | 0 | 0.015 |
| T041859 | 20230814 | 20230811 | 20230814 | 124 | 38 | 45 | 2 | -1 | 3 | 0 | 1 | 7.028 | 7.011 | 0 | 0.008 |
| T041863 | 20230817 | 20230814 | 20230817 | 130 | 40 | 48 | 2 | -1 | 1 | 0 | 1 | 7.081 | 7.047 | 0 | 0.029 |
| T041865 | 20230815 | 20230814 | 20230815 | 133 | 35 | 49 | 1 | -1 | 3 | 0 | 1 | 7.198 | 7.187 | 0.004 | 0.003 |
| T041875 | 20230821 | 20230817 | 20230821 | 131 | 29 | 58 | 2 | -1 | 2 | 0 | 1 | 7.16 | 7.119 | 0 | 0.029 |
| T041877 | 20230817 | 20230817 | 20230817 | 132 | 40 | 59 | 2 | -1 | 1 | 0 | 1 | 7.184 | 7.143 | 0 | 0.033 |
| T041886 | 20230822 | 20230821 | 20230822 | 136 | 37 | 66 | 2 | -1 | 3 | 0 | 1 | 7.001 | 6.975 | 0 | 0.012 |
| T041890 | 20230822 | 20230822 | 20230822 | 135 | 31 | 69 | 2 | -1 | 1 | 0 | 1 | 7.011 | 6.99 | 0.001 | 0.015 |
| T041896 | 20230829 | 20230828 | 20230829 | 138 | 44 | 73 | 1 | -1 | 1 | 0 | 1 | 7.094 | 7.088 | 0.001 | 0.002 |
| T041901 | 20230901 | 20230829 | 20230901 | 142 | 28 | 77 | 1 | -1 | 3 | 0 | 1 | 7.259 | 7.235 | 0.001 | 0.008 |
| T041909 | 20230906 | 20230904 | 20230906 | 143 | 67 | 83 | 1 | -1 | 3 | 0 | 1 | 505.3 | 503.9 | 0.1 | 0.3 |
| T041912 | 20230904 | 20230904 | 20230904 | 147 | 38 | 85 | 2 | -1 | 3 | 0 | 1 | 7.027 | 7.003 | 0 | 0.011 |

… (534 more rows and more columns in the original file)

## wh\_data\_dictionary.xlsx

[Open the file](output/wh_data_dictionary.xlsx) · Excel workbook, 31 KB

**Sheet: Tables**

| object\_name | object\_type | subject\_area | grain (one row per) | description | history | load\_method | source | row\_count | counted\_on |
|---|---|---|---|---|---|---|---|---|---|
| dim\_date | Dimension | Shared | Calendar day, 2020 through 2030 | Calendar and fiscal dates. Fiscal year runs July to June and is named for the year it ends. | None | Built once | Generated | 4020 | 2026-11-02 |
| dim\_facility | Dimension | Shared | Company facility | Plants, storage and the Boise lab. | Type 1 | Insert or update on facility\_code | ERP facility list | 6 | 2026-11-02 |
| dim\_grower | Dimension | Shared | Contract grower | Growers with a production contract since 2021. | Type 1 | Insert or update on grower\_no | ERP vendor master | 38 | 2026-11-02 |
| dim\_variety | Dimension | Shared | Version of a variety | Varieties and experimental lines. A new version is added when the code, name or stage changes. | Type 2 | New version on change, keyed on variety\_id | ERP item master | 121 | 2026-11-02 |
| dim\_seed\_lot | Dimension | Shared | Seed lot | Production, blend and stock seed lots. | Type 1 | Insert or update on lot\_no | ERP lot master | 607 | 2026-11-09 |
| fact\_seed\_receipt | Fact | Receiving | Scale ticket | Seed delivered to a plant from the field. |   | Insert or update on receipt\_no | erp\_receipts\_yyyymm.csv | 860 | 2026-11-02 |
| fact\_inventory\_month | Fact | Inventory | Month-end, lot and facility | Clean and field-run pounds on hand at month-end. Semi-additive: do not sum across months. |   | Insert or update on month-end, lot, facility | erp\_inventory\_yyyymm.csv | 11991 | 2026-11-02 |
| etl\_load\_log | Control | Control | Source file loaded into a target table in one load | Row counts and control totals for every load. |   | Insert only | Load scripts | 66 | 2026-11-09 |
| vw\_seed\_receipt | View | Receiving | Scale ticket | fact\_seed\_receipt with dimension attributes and net pounds. |   |   | fact\_seed\_receipt and dimensions | 860 | 2026-11-02 |
| vw\_inventory\_month | View | Inventory | Month-end, lot and facility | fact\_inventory\_month with dimension attributes. |   |   | fact\_inventory\_month and dimensions | 11991 | 2026-11-02 |
| dim\_seed\_test\_type | Dimension | Seed Lab | Lab test type | Lab tests under their current codes, with class and method. Retired codes WG and CD are mapped to SG and CT. | Type 1 | Insert or update on test\_code | lims\_layout\_codes.xlsx, Test codes. List kept in load\_seed\_lab.py | 7 | 2026-11-09 |
| dim\_seed\_treatment | Dimension | Seed Lab | Seed treatment | Treatments on lab samples, with active ingredients. -1 Unknown covers every sample before 16 January 2024, when the LIMS did not capture treatment. | Type 1 | Insert or update on treatment\_code | lims\_layout\_codes.xlsx, Treatments. List kept in load\_seed\_lab.py | 7 | 2026-11-09 |
| dim\_lab\_analyst | Dimension | Seed Lab | Seed lab analyst | People who read the tests. | Type 1 | Insert or update on analyst\_initials | lims\_layout\_codes.xlsx, Analysts. List kept in load\_seed\_lab.py | 6 | 2026-11-09 |
| dim\_lab\_sample | Dimension | Seed Lab | Sample logged in at the seed lab | Sample type, crop, size and the lot, variety and site codes as received. Includes samples whose tests are all pending. Use the facts for the lot, variety and facility keys. | Type 1 | Insert or update on sample\_no | lims\_samples\_yyyymmdd.csv | 1895 | 2026-11-09 |
| fact\_seed\_test\_replicate | Fact | Seed Lab | Replicate of a count test | Seed counts from standard germination, cold test, accelerated aging and tetrazolium, at the level the lab reads them. Holds void and superseded tests: filter on is\_reportable = 1. Pending tests are not loaded until read. |   | Insert or update on test\_no, replicate\_no | lims\_reps\_yyyymmdd.csv, with lims\_tests\_yyyymmdd.csv and lims\_samples\_yyyymmdd.csv | 10518 | 2026-11-09 |
| fact\_seed\_purity\_test | Fact | Seed Lab | Purity test | Component weights from physical purity tests. Holds void and superseded tests: filter on is\_reportable = 1. Pending tests are not loaded until read. |   | Insert or update on test\_no | lims\_purity\_yyyymmdd.csv, with lims\_tests\_yyyymmdd.csv and lims\_samples\_yyyymmdd.csv | 549 | 2026-11-09 |
| vw\_seed\_test\_replicate | View | Seed Lab | Replicate of a count test | fact\_seed\_test\_replicate with dimension attributes and percent normal for the replicate. Void and superseded tests are included and carry is\_void and is\_reportable. |   |   | fact\_seed\_test\_replicate and dimensions | 10518 | 2026-11-09 |
| vw\_seed\_test | View | Seed Lab | Count test | Counts summed over replicates, percentages from the summed counts, and the spread between the high and low replicate in percent normal. Void and superseded tests are included and carry is\_void and is\_reportable. |   |   | fact\_seed\_test\_replicate and dimensions | 2560 | 2026-11-09 |
| vw\_seed\_purity\_test | View | Seed Lab | Purity test | fact\_seed\_purity\_test with dimension attributes and component percentages. Void and superseded tests are included and carry is\_void and is\_reportable. |   |   | fact\_seed\_purity\_test and dimensions | 549 | 2026-11-09 |
| vw\_lot\_on\_hand\_germination | View | Seed Lab | Lot on hand at the latest month-end | Total pounds over all facilities at the latest month-end in fact\_inventory\_month, with the most recent reportable standard germination. Void and superseded tests are left out. The germination may have been read after the month-end. Blank if the lot has none. |   |   | fact\_inventory\_month, fact\_seed\_test\_replicate and dimensions | 380 | 2026-11-09 |

**Sheet: Columns**

| object\_name | position | column\_name | data\_type | nullable | key | references | description | allowed values / notes | source | source\_field | rule |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dim\_date | 1 | date\_key | INTEGER | N | PK |   | Date as yyyymmdd | -1, -2 reserved | Generated |   |   |
| dim\_date | 2 | full\_date | TEXT | Y |   |   | Calendar date, ISO |   | Generated |   |   |
| dim\_date | 3 | calendar\_year | INTEGER | Y |   |   | Calendar year |   | Generated |   |   |
| dim\_date | 4 | calendar\_qtr | INTEGER | Y |   |   | Calendar quarter | 1-4 | Generated |   |   |
| dim\_date | 5 | month\_no | INTEGER | Y |   |   | Month number | 1-12 | Generated |   |   |
| dim\_date | 6 | month\_name | TEXT | N |   |   | Month, three letters |   | Generated |   |   |
| dim\_date | 7 | iso\_week | INTEGER | Y |   |   | ISO week number | 1-53 | Generated |   |   |
| dim\_date | 8 | is\_month\_end | INTEGER | Y |   |   | Last day of month flag | 0, 1 | Generated |   |   |
| dim\_date | 9 | fiscal\_year | INTEGER | Y |   |   | Fiscal year, July to June, named for ending year |   | Generated |   |   |
| dim\_date | 10 | day\_name | TEXT | N |   |   | Day of week, three letters |   | Generated |   |   |
| dim\_facility | 1 | facility\_key | INTEGER | N | PK |   | Facility surrogate key |   | Assigned |   |   |
| dim\_facility | 2 | facility\_code | TEXT | N | AK |   | Facility code | 10, 20, 30, 40 | ERP facility list | FAC\_CD |   |
| dim\_facility | 3 | facility\_name | TEXT | N |   |   | Facility name |   | ERP facility list | FAC\_NM |   |
| dim\_facility | 4 | facility\_type | TEXT | N |   |   | Main use | Conditioning, Storage, Laboratory | ERP facility list | FAC\_TYPE |   |
| dim\_facility | 5 | city | TEXT | Y |   |   | City |   | ERP facility list | CITY |   |
| dim\_facility | 6 | state | TEXT | Y |   |   | State | ID, OR | ERP facility list | STATE |   |
| dim\_facility | 7 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_grower | 1 | grower\_key | INTEGER | N | PK |   | Grower surrogate key |   | Assigned |   |   |
| dim\_grower | 2 | grower\_no | TEXT | N | AK |   | Grower number |   | ERP vendor master | VEND\_NO |   |
| dim\_grower | 3 | grower\_name | TEXT | N |   |   | Grower business name |   | ERP vendor master | VEND\_NM |   |
| dim\_grower | 4 | county | TEXT | Y |   |   | County of main farm |   | ERP vendor master | COUNTY |   |
| dim\_grower | 5 | state | TEXT | Y |   |   | State | ID, OR | ERP vendor master | STATE |   |
| dim\_grower | 6 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_variety | 1 | variety\_key | INTEGER | N | PK |   | Variety version surrogate key |   | Assigned |   |   |
| dim\_variety | 2 | variety\_id | TEXT | N | AK |   | Permanent variety identifier, same on every version |   | ERP item master | ITEM\_BASE |   |
| dim\_variety | 3 | variety\_code | TEXT | N |   |   | Variety code. Experimental codes start with X; released varieties get a new code |   | ERP item master | ITEM\_CD |   |
| dim\_variety | 4 | variety\_name | TEXT | N |   |   | Commercial name, or the code if not named |   | ERP item master | ITEM\_NM |   |
| dim\_variety | 5 | crop\_code | TEXT | Y |   |   | Crop code | SC, ON, CR, BN | ERP item master | CROP |   |
| dim\_variety | 6 | crop\_name | TEXT | N |   |   | Crop name |   | ERP item master | CROP | Decode crop code |
| dim\_variety | 7 | species | TEXT | Y |   |   | Scientific name |   | ERP item master | CROP |   |
| dim\_variety | 8 | stage | TEXT | N |   |   | Development stage | Experimental, Precommercial, Commercial, Discontinued | ERP item master | STAGE |   |
| dim\_variety | 9 | maturity\_type | TEXT | Y |   |   | Maturity or type class within crop |   | ERP item master | MAT\_CLASS |   |
| dim\_variety | 10 | eff\_from | TEXT | N | AK |   | First day the version applies |   | Load script |   |   |
| dim\_variety | 11 | eff\_to | TEXT | N |   |   | Last day the version applies, inclusive | 9999-12-31 if current | Load script |   |   |
| dim\_variety | 12 | is\_current | INTEGER | N |   |   | Current version flag | 0, 1 | Load script |   |   |
| dim\_variety | 13 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_seed\_lot | 1 | lot\_key | INTEGER | N | PK |   | Seed lot surrogate key |   | Assigned |   |   |
| dim\_seed\_lot | 2 | lot\_no | TEXT | N | AK |   | Lot number, no hyphen | Prefix N Nampa, P Parma, B blend, S stock; then 2-digit crop year; then sequence | ERP lot master | LOT\_NO |   |
| dim\_seed\_lot | 3 | variety\_id | TEXT | N |   |   | Permanent variety identifier, same on every version |   | ERP lot master | ITEM\_BASE |   |
| dim\_seed\_lot | 4 | crop\_year | INTEGER | Y |   |   | Harvest year |   | ERP lot master | CROP\_YR |   |
| dim\_seed\_lot | 5 | lot\_type | TEXT | N |   |   | Lot type | Production, Blend, Stock | ERP lot master | LOT\_TYPE |   |
| dim\_seed\_lot | 6 | production\_system | TEXT | Y |   |   | Production system | Conventional, Organic | ERP lot master | ORG\_FLAG |   |
| dim\_seed\_lot | 7 | first\_receipt\_date | TEXT | Y |   |   | Date the lot was first received or blended |   | ERP lot master | RCV\_DT |   |
| dim\_seed\_lot | 8 | is\_inferred | INTEGER | N |   |   | Lot was first seen in a fact source and is waiting for the lot master | 0, 1 | Load script |   |   |
| dim\_seed\_lot | 9 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| fact\_seed\_receipt | 1 | receipt\_no | TEXT | N | PK |   | Scale ticket number |   | erp\_receipts\_yyyymm.csv | TICKET |   |
| fact\_seed\_receipt | 2 | receipt\_date\_key | INTEGER | N | FK | dim\_date.date\_key | Date weighed in |   | erp\_receipts\_yyyymm.csv | TICKET\_DT | Convert to yyyymmdd |
| fact\_seed\_receipt | 3 | lot\_key | INTEGER | N | FK | dim\_seed\_lot.lot\_key | Seed lot surrogate key |   | erp\_receipts\_yyyymm.csv | LOT\_NO | Look up on lot\_no |
| fact\_seed\_receipt | 4 | variety\_key | INTEGER | N | FK | dim\_variety.variety\_key | Variety version surrogate key |   | erp\_receipts\_yyyymm.csv | LOT\_NO | Version of the lot's variety in effect on the event date |
| fact\_seed\_receipt | 5 | grower\_key | INTEGER | N | FK | dim\_grower.grower\_key | Grower surrogate key |   | erp\_receipts\_yyyymm.csv | VEND\_NO | Look up on grower\_no |
| fact\_seed\_receipt | 6 | facility\_key | INTEGER | N | FK | dim\_facility.facility\_key | Facility surrogate key |   | erp\_receipts\_yyyymm.csv | FAC\_CD | Look up on facility\_code |
| fact\_seed\_receipt | 7 | gross\_lbs | INTEGER | N |   |   | Gross truck weight, lb |   | erp\_receipts\_yyyymm.csv | GROSS |   |
| fact\_seed\_receipt | 8 | tare\_lbs | INTEGER | N |   |   | Empty truck weight, lb |   | erp\_receipts\_yyyymm.csv | TARE |   |
| fact\_seed\_receipt | 9 | field\_moisture\_pct | REAL | Y |   |   | Moisture meter reading at the scale, percent |   | erp\_receipts\_yyyymm.csv | MOIST |   |
| fact\_seed\_receipt | 10 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| fact\_inventory\_month | 1 | month\_end\_date\_key | INTEGER | N | PK FK | dim\_date.date\_key | Month-end date |   | erp\_inventory\_yyyymm.csv | PERIOD\_END | Convert to yyyymmdd |
| fact\_inventory\_month | 2 | lot\_key | INTEGER | N | PK FK | dim\_seed\_lot.lot\_key | Seed lot surrogate key |   | erp\_inventory\_yyyymm.csv | LOT\_NO | Look up on lot\_no |
| fact\_inventory\_month | 3 | facility\_key | INTEGER | N | PK FK | dim\_facility.facility\_key | Facility surrogate key |   | erp\_inventory\_yyyymm.csv | FAC\_CD | Look up on facility\_code |
| fact\_inventory\_month | 4 | variety\_key | INTEGER | N | FK | dim\_variety.variety\_key | Variety version surrogate key |   | erp\_inventory\_yyyymm.csv | LOT\_NO | Version of the lot's variety in effect on the event date |

… (249 more rows in the original file)

**Sheet: Change log**

| date | changed\_by | change |
|---|---|---|
| 2023-07-05 | Julia Nakamura | First version. Receiving and Inventory subject areas. |
| 2024-02-14 | Julia Nakamura | dim\_seed\_lot: added is\_inferred. |
| 2025-03-10 | Malia Alvarado | etl\_load\_log: added rows\_skipped and note. |
| 2026-02-02 | Julia Nakamura | Columns sheet: split source into source and source\_field, added rule. |
| 2026-11-02 | Malia Alvarado | Row counts updated after the October load. |
| 2026-11-09 | Malia Alvarado | Seed Lab subject area added, loaded by load\_seed\_lab.py: dim\_seed\_test\_type, dim\_seed\_treatment, dim\_lab\_analyst, dim\_lab\_sample, fact\_seed\_test\_replicate, fact\_seed\_purity\_test, vw\_seed\_test\_replicate, vw\_seed\_test, vw\_seed\_purity\_test, vw\_lot\_on\_hand\_germination. Every field in the four LIMS … |
| 2026-11-09 | Malia Alvarado | dim\_seed\_lot: 9 inferred lots added from lab results (B260041, B260042, B260044, S240004, S240006, S250009, S250011, S250012, S260007). production\_system is Unknown on them until the lot master load. Row counts updated for dim\_seed\_lot and etl\_load\_log. |
