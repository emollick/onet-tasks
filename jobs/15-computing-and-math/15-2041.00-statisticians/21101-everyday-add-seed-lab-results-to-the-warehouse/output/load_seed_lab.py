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
        ("reps", "fact_seed_test_replicate", ["test_no", "replicate_no"], all_head,
         ["seeds_planted", "normal_seeds", "abnormal_seeds", "hard_seeds",
          "fresh_seeds", "dead_seeds"],
         ["seeds", "normal", "abnormal", "hard", "fresh", "dead"], "seeds_planted"),
        ("purity", "fact_seed_purity_test", ["test_no"],
         [c for c in all_head if c not in ("test_type_key", "test_code_received")],
         ["initial_weight_g", "pure_seed_g", "other_crop_g", "inert_matter_g", "weed_seed_g"],
         ["init_wt_g", "pure_g", "othercrop_g", "inert_g", "weed_g"], "initial_weight_g"),
    )
    for kind, table, key_columns, head, measures, fields, control in facts:
        rows = {}
        source_totals = {m: 0 for m in measures}
        keep = [r for r in data[kind] if r["test_no"] in loaded]
        skipped = len(data[kind]) - len(keep)
        for r in keep:
            key = (r["test_no"], r["rep"]) if kind == "reps" else (r["test_no"],)
            h = header[r["test_no"]]
            rows[key] = tuple(h[c] for c in head) + tuple(r[f] for f in fields)
        for measure, field in zip(measures, fields):
            source_totals[measure] = math.fsum(r[field] for r in keep)
        new, changed = merge(db, table, key_columns, head + measures, rows, load_id)
        check_nothing_missing(db, table, key_columns, rows, "row(s)", problems)

        # every measure must total the same in the file and in the table
        held_totals = {m: 0 if kind == "reps" else 0.0 for m in measures}
        for record in db.execute(f"SELECT {', '.join(measures)} FROM {table}"):
            for measure, value in zip(measures, record):
                held_totals[measure] += value
        for measure in measures:
            if abs(held_totals[measure] - source_totals[measure]) > 0.0005:
                problems.add(f"{table}.{measure}: file total {source_totals[measure]:g}, "
                             f"table total {held_totals[measure]:g}")
        tidy = int if kind == "reps" else (lambda x: round(x, 3))

        # log: the tests file, counted in tests
        is_purity = kind == "purity"
        mine = [t for t in loaded.values() if (t["code"] == PURITY_CODE) == is_purity]
        wait = sum((t["code"] == PURITY_CODE) == is_purity for t in pending.values())
        other = len(tests) - len(mine) - wait
        new_tests = {k[0] for k in new}
        held_before = {t["test_no"] for t in mine} - new_tests
        changed_tests = {k[0] for k, cols in changed.items() if cols & set(head)} & held_before
        held_tests = db.execute(f"SELECT COUNT(DISTINCT test_no) FROM {table}").fetchone()[0]
        other_table = facts[0][1] if is_purity else facts[1][1]
        write_log(names["tests"], table, len(tests), len(new_tests), len(changed_tests),
                  wait + other, ("tests", len(mine), held_tests),
                  f"Counts are tests. Skipped {wait} pending and {other} that belong in "
                  f"{other_table}. Void held: {sum(t['status'] == 'V' for t in mine)}. "
                  + lab_notes["tests"])
        if held_tests != len(mine):
            problems.add(f"{table}: {held_tests} tests held, {len(mine)} in the files")
        # log: the results file, counted in rows
        write_log(names[kind], table, len(data[kind]), len(new), len(changed), skipped,
                  (control, tidy(source_totals[control]), tidy(held_totals[control])),
                  lab_notes[kind] + (f" Skipped {skipped} rows of pending tests." if skipped else ""))

    # --- checks before commit -------------------------------------------------
    broken = db.execute("PRAGMA foreign_key_check").fetchall()
    if broken:
        problems.add(f"foreign_key_check found {len(broken)} bad rows, first: {broken[0]}")
    for view, sql in (
            ("vw_seed_test_replicate", "SELECT COUNT(*) FROM fact_seed_test_replicate"),
            ("vw_seed_test", "SELECT COUNT(DISTINCT test_no) FROM fact_seed_test_replicate"),
            ("vw_seed_purity_test", "SELECT COUNT(*) FROM fact_seed_purity_test"),
            ("vw_lot_on_hand_germination",
             "SELECT COUNT(*) FROM (SELECT lot_key FROM fact_inventory_month WHERE "
             "month_end_date_key = (SELECT MAX(month_end_date_key) FROM fact_inventory_month) "
             "GROUP BY lot_key HAVING SUM(on_hand_lbs) > 0)")):
        got = db.execute(f"SELECT COUNT(*) FROM {view}").fetchone()[0]
        want = db.execute(sql).fetchone()[0]
        if got != want:
            problems.add(f"{view} returns {got} rows, expected {want}")
    for row in log:
        if row[10] is not None and row[10] != row[11]:
            problems.add(f"{row[3]} to {row[4]}: {row[9]} is {row[10]} in the source, "
                         f"{row[11]} in the table")
    problems.stop_if_any()

    db.executemany(
        "INSERT INTO etl_load_log (load_id, run_at, subject_area, source_file, target_table, "
        "rows_read, rows_inserted, rows_updated, rows_skipped, control_name, control_source, "
        "control_loaded, note) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", log)
    return load_id, log, warnings


def main():
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser(description="Build and load the Seed Lab tables in obs_wh.")
    p.add_argument("--db", default=DATABASE)
    p.add_argument("--samples", default=SAMPLES_FILE)
    p.add_argument("--tests", default=TESTS_FILE)
    p.add_argument("--reps", default=REPS_FILE)
    p.add_argument("--purity", default=PURITY_FILE)
    p.add_argument("--layout", default=LAYOUT_FILE)
    p.add_argument("--folder", default=str(here),
                   help="where the files are, if not next to this script")
    a = p.parse_args()
    folder = Path(a.folder)
    paths = {k: folder / getattr(a, k) for k in ("samples", "tests", "reps", "purity")}
    names = {k: v.name for k, v in paths.items()}
    run_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    db = None
    try:
        problems = Problems()
        data = {kind: read_file(path, kind, problems) for kind, path in paths.items()}
        problems.stop_if_any()
        samples, tests = convert_and_check(data, names, problems)
        problems.stop_if_any()
        lab_notes = check_lab_totals(folder / a.layout, data, names, problems)
        problems.stop_if_any()

        db_path = folder / a.db
        if not db_path.is_file():
            raise LoadError(f"Database not found: {db_path}")
        db = sqlite3.connect(str(db_path), isolation_level=None)   # explicit BEGIN/COMMIT
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("BEGIN IMMEDIATE")
        load_id, log, warnings = load(db, data, samples, tests, names, lab_notes, run_at)
        db.execute("COMMIT")
    except (LoadError, sqlite3.Error) as error:
        if db is not None and db.in_transaction:
            db.execute("ROLLBACK")
        print(f"{error}\nNothing was changed in the warehouse.", file=sys.stderr)
        return 1
    finally:
        if db is not None:
            db.close()

    print(f"Load {load_id} committed to {db_path}")
    print(f"{'source file':<28}{'target table':<27}{'read':>7}{'new':>7}{'changed':>9}{'skipped':>9}")
    for r in log:
        print(f"{r[3]:<28}{r[4]:<27}{r[5]:>7}{r[6]:>7}{r[7]:>9}{r[8]:>9}")
    for text in warnings:
        print(f"NOTE: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
