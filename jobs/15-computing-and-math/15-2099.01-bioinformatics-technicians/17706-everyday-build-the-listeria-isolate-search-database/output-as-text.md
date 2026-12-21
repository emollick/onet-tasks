# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Listeria\_isolate\_search.html

[Open the file](output/Listeria_isolate_search.html) · web page, 205 KB

```
Listeria isolate search 

   Listeria isolate search

    Isolates  Strains by plant  

  This page needs JavaScript. Open it in Microsoft Edge.

      Isolate ID or LIMS sample  

      Plant   

      Site or product contains  

      Collected from  

      Collected to  

      Zone   

      Sample type   

      Species   

      ST   

      CC   

      Gene (any hit)   

      QAC marker   

     Clear filters 
     Save list as CSV 

      Plant   

     Click a row to list its isolates. The same ST at two plants is not always the same strain.
    Open an isolate and look at its related isolates to be sure.
```

## Listeria\_isolates.sqlite

[Open the file](output/Listeria_isolates.sqlite) · SQLite database, 476 KB

**Table: plants** (6 rows)

| plant\_code | plant\_name | state | products | also\_logged\_as |
|---|---|---|---|---|
| STL | St. Louis (Broadway) | MO | Sliced deli meats | Broadway; St Louis |
| STJ | St. Joseph | MO | Hot dogs, cooked sausage | St Joe; St. Joseph |
| QCY | Quincy | IL | Sliced turkey, deli logs | Quincy; QUI |
| SGF | Springfield | MO | Process and natural cheese | Springfield |
| CGI | Cape Girardeau | MO | Frozen entrees, vegetables | Cape; Cape Girardeau |
| DBQ | Dubuque | IA | Cooked chicken, strips | Dubuque |

**Table: st\_lookup** (15 rows)

| st | cc | lineage | serogroup |
|---|---|---|---|
| 1 | CC1 | I | IVb |
| 2 | CC2 | I | IVb |
| 3 | CC3 | I | IIb |
| 4 | CC4 | I | IVb |
| 5 | CC5 | I | IIb |
| 6 | CC6 | I | IVb |
| 7 | CC7 | II | IIa |
| 8 | CC8 | II | IIa |
| 9 | CC9 | II | IIc |
| 35 | CC9 | II | IIa |
| 37 | CC37 | II | IIa |
| 87 | CC87 | I | IIb |
| 121 | CC121 | II | IIa |
| 155 | CC155 | II | IIa |
| 451 | CC11 | II | IIa |

**Table: isolates** (210 rows)

| isolate\_id | lims\_sample | date\_collected | plant\_code | sample\_type | site\_id | site\_description | area | zone | species | seq\_run\_logged | entered\_by | comments | capa\_no | log\_sheet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BFL-24-0001 | EM24-01148 | 2024-01-18 | STL | Env swab | STL-024 | Condensate pan, AHU-7 | Slicing 1 | 3 | Listeria welshimeri |   | LY |   |   | 2024 |
| BFL-24-0002 | EM24-01456 | 2024-01-23 | STJ | Env swab | STJ-004 | Peeler 2 discharge chute | Peeling | 1 | Listeria innocua |   | LY | 2 colony types off one swab, see BFL-24-0005 |   | 2024 |
| BFL-24-0003 | EM24-02278 | 2024-02-05 | STL | Env swab | STL-008 | Drain, slicing room 2 | Slicing 2 | 3 | Listeria monocytogenes | LM2601 | JCa | Vector swab |   | 2024 |
| BFL-24-0004 | EM24-02359 | 2024-02-07 | SGF | Raw material |   | Raw milk filter sock |   |   | Listeria monocytogenes | LM2601 | LY |   |   | 2024 |
| BFL-24-0005 | EM24-01456 | 2024-01-23 | STJ | Env swab | STJ-004 | Peeler 2 discharge chute | Peeling | 1 | Listeria monocytogenes | LM2601, LM2602 | JCo | Low coverage on LM2601, re-sequenced |   | 2024 |
| BFL-24-0006 | EM24-03215 | 2024-02-21 | DBQ | Env swab | DBQ-005 | Fryer exit drain | Cook | 3 | Listeria welshimeri |   | JCa |   |   | 2024 |
| BFL-24-0007 | EM24-03261 | 2024-02-21 | QCY | Env swab | QCY-035 | Maintenance cart | Corridor B | 4 | Listeria innocua |   | LY |   |   | 2024 |
| BFL-24-0008 | EM24-03531 | 2024-02-26 | STL | Env swab | STL-038 | Squeegee, slicing 2 | Slicing 2 | 3 | Listeria monocytogenes | LM2601 | MP |   |   | 2024 |
| BFL-24-0009 | EM24-04004 | 2024-03-05 | SGF | Env swab | SGF-028 | Stacker guide rail | Cut and wrap | 2 | Listeria welshimeri |   | JCa |   |   | 2024 |
| BFL-24-0010 | EM24-04186 | 2024-03-07 | STJ | Raw material |   | Raw pork trim, combo |   |   | Listeria monocytogenes | LM2601 | LY |   |   | 2024 |
| BFL-24-0011 | EM24-05096 | 2024-03-22 | CGI | Env swab | CGI-029 | Ladder, freezer 1 | Freezer 1 | 3 | Listeria monocytogenes | LM2601 | LY |   |   | 2024 |
| BFL-24-0012 | EM24-05296 | 2024-03-26 | SGF | Env swab | SGF-011 | Drain, shred room E | Shred | 3 | Listeria monocytogenes | LM2601 | MP |   |   | 2024 |
| BFL-24-0013 | EM24-05664 | 2024-04-01 | STL | Env swab | STL-016 | Log peeler table leg | Slicing 1 | 2 | Listeria monocytogenes | LM2601 | LY |   |   | 2024 |
| BFL-24-0014 | EM24-05949 | 2024-04-05 | DBQ | Raw material |   | Raw boneless breast, combo |   |   | Listeria innocua |   | JCa |   |   | 2024 |
| BFL-24-0015 | EM24-06088 | 2024-04-08 | STL | Env swab | STL-035 | Forklift tires, dock 2 | Dock | 4 | Listeria monocytogenes | LM2601 | JCo |   |   | 2024 |

… (195 more rows in the original file)

**Table: runs** (2 rows)

| run | amrfinder\_format | control\_sample | control\_st | control\_ok |
|---|---|---|---|---|
| LM2601 | 3.12 | CTRL-EGDe\_LM2601 | 35 | 1 |
| LM2602 | 4.0 | CTRL-EGDe\_LM2602 | 35 | 1 |

**Table: sequences** (165 rows)

| run | sample\_name | isolate\_id | replicate | is\_control | is\_current | st\_reported | st | abcZ | bglA | cat | dapE | dat | ldh | lhkA | qac\_marker |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LM2601 | BFL-24-0003 | BFL-24-0003 | 1 | 0 | 1 | 9 | 9 | 6 | 5 | 6 | 4 | 1 | 4 | 1 | Partial |
| LM2601 | BFL-24-0004 | BFL-24-0004 | 1 | 0 | 1 | 4 | 4 | 1 | 2 | 12 | 3 | 2 | 5 | 3 | No |
| LM2601 | BFL-24-0005 | BFL-24-0005 | 1 | 0 | 0 | - | Incomplete | 7 | 10 | 16 | 7 | 5 | - | 1? | No |
| LM2601 | BFL-24-0008 | BFL-24-0008 | 1 | 0 | 1 | 9 | 9 | 6 | 5 | 6 | 4 | 1 | 4 | 1 | Yes |
| LM2601 | BFL-24-0010 | BFL-24-0010 | 1 | 0 | 1 | 87 | 87 | 12 | 1 | 4 | 14 | 3 | 39 | 4 | No |
| LM2601 | BFL-24-0011 | BFL-24-0011 | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 11 | 11 | 2 | 1 | 5 | No |
| LM2601 | BFL-24-0012 | BFL-24-0012 | 1 | 0 | 1 | 8 | 8 | 5 | 6 | 2 | 9 | 5 | 3 | 1 | No |
| LM2601 | BFL-24-0013 | BFL-24-0013 | 1 | 0 | 1 | 3 | 3 | 4 | 4 | 4 | 3 | 2 | 1 | 5 | No |
| LM2601 | BFL-24-0015 | BFL-24-0015 | 1 | 0 | 1 | - | Novel | 5 | 7 | \~3 | 5 | 1 | 8 | 6 | No |
| LM2601 | BFL-24-0017 | BFL-24-0017 | 1 | 0 | 1 | 451 | 451 | 7 | 5 | 10 | 21 | 1 | 4 | 1 | No |
| LM2601 | BFL-24-0018 | BFL-24-0018 | 1 | 0 | 1 | 6 | 6 | 3 | 9 | 9 | 3 | 3 | 1 | 5 | No |
| LM2601 | BFL-24-0020 | BFL-24-0020 | 1 | 0 | 1 | 451 | 451 | 7 | 5 | 10 | 21 | 1 | 4 | 1 | No |
| LM2601 | BFL-24-0022 | BFL-24-0022 | 1 | 0 | 1 | 155 | 155 | 7 | 10 | 16 | 7 | 5 | 2 | 1 | No |
| LM2601 | BFL-24-0023 | BFL-24-0023 | 1 | 0 | 1 | 8 | 8 | 5 | 6 | 2 | 9 | 5 | 3 | 1 | No |
| LM2601 | BFL-24-0024 | BFL-24-0024 | 1 | 0 | 0 | - | Incomplete | - | 6 | - | 8 | 6 | 37 | 1 | Partial |

… (150 more rows in the original file)

**Table: gene\_hits** (614 rows)

| run | sample\_name | gene | gene\_name | scope | element\_type | element\_subtype | class | subclass | method | is\_complete | coverage\_pct | identity\_pct | contig | start | stop |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LM2601 | BFL-24-0003 | lin | lincomycin resistance ABC-F type ribosomal protection protein | core | AMR | AMR | LINCOSAMIDE | LINCOSAMIDE | EXACTX | 1 | 100 | 100 | contig00001 | 232930 | 234534 |
| LM2601 | BFL-24-0003 | fosX | fosfomycin resistance hydrolase FosX | core | AMR | AMR | FOSFOMYCIN | FOSFOMYCIN | BLASTX | 1 | 100 | 99.25 | contig00002 | 135914 | 136312 |
| LM2601 | BFL-24-0003 | bcrB | quaternary ammonium compound efflux SMR transporter BcrB | plus | STRESS | BIOCIDE | QUATERNARY AMMONIUM | QUATERNARY AMMONIUM | BLASTX | 1 | 100 | 99.25 | contig00014 | 22926 | 23270 |
| LM2601 | BFL-24-0003 | bcrC | quaternary ammonium compound efflux SMR transporter BcrC | plus | STRESS | BIOCIDE | QUATERNARY AMMONIUM | QUATERNARY AMMONIUM | PARTIAL\_CONTIG\_ENDX | 0 | 76.32 | 100 | contig00014 | 23272 | 23532 |
| LM2601 | BFL-24-0003 | cadC | cadmium resistance transcriptional regulator CadC | plus | STRESS | METAL | CADMIUM | CADMIUM | BLASTX | 1 | 100 | 98.5 | contig00014 | 26926 | 27282 |
| LM2601 | BFL-24-0003 | cadA | cadmium-translocating P-type ATPase CadA | plus | STRESS | METAL | CADMIUM | CADMIUM | EXACTX | 1 | 100 | 100 | contig00014 | 27288 | 29420 |
| LM2601 | BFL-24-0004 | lin | lincomycin resistance ABC-F type ribosomal protection protein | core | AMR | AMR | LINCOSAMIDE | LINCOSAMIDE | BLASTX | 1 | 100 | 99.25 | contig00001 | 2209 | 3813 |
| LM2601 | BFL-24-0004 | fosX | fosfomycin resistance hydrolase FosX | core | AMR | AMR | FOSFOMYCIN | FOSFOMYCIN | BLASTX | 1 | 100 | 99.12 | contig00002 | 80004 | 80402 |
| LM2601 | BFL-24-0004 | arsD | arsenite efflux transporter metallochaperone ArsD | plus | STRESS | METAL | ARSENIC | ARSENITE | EXACTX | 1 | 100 | 100 | contig00007 | 95999 | 96361 |
| LM2601 | BFL-24-0004 | arsA | arsenical pump-driving ATPase ArsA | plus | STRESS | METAL | ARSENIC | ARSENIC | BLASTX | 1 | 100 | 99.12 | contig00007 | 96399 | 98126 |
| LM2601 | BFL-24-0004 | cadC | cadmium resistance transcriptional regulator CadC | plus | STRESS | METAL | CADMIUM | CADMIUM | BLASTX | 1 | 100 | 99.12 | contig00009 | 9999 | 10355 |
| LM2601 | BFL-24-0004 | cadA | cadmium-translocating P-type ATPase CadA | plus | STRESS | METAL | CADMIUM | CADMIUM | EXACTX | 1 | 100 | 100 | contig00009 | 10361 | 12493 |
| LM2601 | BFL-24-0005 | lin | lincomycin resistance ABC-F type ribosomal protection protein | core | AMR | AMR | LINCOSAMIDE | LINCOSAMIDE | PARTIALX | 0 | 62.8 | 99.12 | contig00004 | 397602 | 398609 |
| LM2601 | BFL-24-0005 | fosX | fosfomycin resistance hydrolase FosX | core | AMR | AMR | FOSFOMYCIN | FOSFOMYCIN | BLASTX | 1 | 100 | 99.25 | contig00006 | 58221 | 58619 |
| LM2601 | BFL-24-0008 | lin | lincomycin resistance ABC-F type ribosomal protection protein | core | AMR | AMR | LINCOSAMIDE | LINCOSAMIDE | BLASTX | 1 | 100 | 99.12 | contig00001 | 466796 | 468400 |

… (599 more rows and more columns in the original file)

**Table: snp\_pairs** (2,160 rows)

| isolate\_1 | isolate\_2 | distance |
|---|---|---|
| BFL-24-0003 | BFL-24-0008 | 3 |
| BFL-24-0003 | BFL-24-0030 | 3 |
| BFL-24-0003 | BFL-24-0031 | 3 |
| BFL-24-0003 | BFL-24-0046 | 4 |
| BFL-24-0003 | BFL-24-0057 | 4 |
| BFL-24-0003 | BFL-24-0059 | 4 |
| BFL-24-0003 | BFL-25-0014 | 5 |
| BFL-24-0003 | BFL-25-0015 | 3 |
| BFL-24-0003 | BFL-25-0020 | 3 |
| BFL-24-0003 | BFL-25-0025 | 4 |
| BFL-24-0003 | BFL-25-0026 | 4 |
| BFL-24-0003 | BFL-25-0028 | 4 |
| BFL-24-0003 | BFL-25-0029 | 4 |
| BFL-24-0003 | BFL-25-0031 | 3 |
| BFL-24-0008 | BFL-24-0030 | 4 |

… (2,145 more rows in the original file)

**Table: load\_checks** (0 rows)

| topic | message |
|---|---|

## load\_listeria.py

[Open the file](output/load_listeria.py) · Python code, 57 KB

```
"""
LOAD A LISTERIA SEQUENCING RUN
==============================
Updates Listeria_isolates.sqlite and rebuilds Listeria_isolate_search.html.

TO LOAD A NEW RUN (example: LM2603)

  1. Keep this script and Listeria_isolates.sqlite together in one folder.
     Copy these into the same folder, replacing any older copies:
         Listeria_isolate_log.xlsx       the full, current log (save and close it)
         snp_pairs_cumulative.tsv        Igor's latest full list
         LM2603_mlst.tsv
         LM2603_amrfinder.tsv
  2. Open that folder in File Explorer, type  cmd  in the address bar, press Enter.
  3. Type this and press Enter:

         python load_listeria.py

  4. Read what it prints. It ends with one of these three:
         LOADED       Finished. Anything under "PLEASE CHECK" is worth fixing or
                      passing on, but the database and page are up to date.
         NOT LOADED   It says why. The database and page were left as they were.
                      Fix the problem and run the same command again.
         PAGE NOT UPDATED   The database is loaded but the page was open somewhere.
                      Close it and run the same command again.
  5. Copy Listeria_isolate_search.html to the shared drive over the old one.

Good to know
  - It loads every <run>_mlst.tsv / <run>_amrfinder.tsv pair it finds in the folder.
    Loading a run again replaces that run, so nothing is ever doubled.
  - Runs already in the database stay there. Their files do not need to be in the
    folder again.
  - After a correction in the log, or a sample added to it, put the new log in the
    folder and run the same command.
  - Files somewhere else?   python load_listeria.py --data "S:\\path\\to\\files"
    The database and page are always written next to this script unless you add
    --out "some folder".

Needs Python 3.11 or later with openpyxl. No internet.
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

LOG_FILE = "Listeria_isolate_log.xlsx"
SNP_FILE = "snp_pairs_cumulative.tsv"
DB_FILE = "Listeria_isolates.sqlite"
PAGE_FILE = "Listeria_isolate_search.html"

RELATED_SNPS = 20          # "related" = this many SNPs or fewer
CONTROL_PREFIX = "CTRL"    # CTRL-EGDe_<run>
CONTROL_ST = "35"
MLST_SCHEME = "listeria_2"
LOCI = ["abcZ", "bglA", "cat", "dapE", "dat", "ldh", "lhkA"]
QAC_GENES = {"qacH", "emrC", "bcrB", "bcrC"}

# Species as typed in the log (lower case, no dots) -> full name.
SPECIES = {
    "lm": "Listeria monocytogenes",
    "mono": "Listeria monocytogenes",
    "monocytogenes": "Listeria monocytogenes",
    "innocua": "Listeria innocua",
    "welshimeri": "Listeria welshimeri",
    "seeligeri": "Listeria seeligeri",
    "ivanovii": "Listeria ivanovii",
    "grayi": "Listeria grayi",
    "marthii": "Listeria marthii",
}
SAMPLE_TYPES = {"env swab": "Env swab", "product": "Product", "raw material": "Raw material"}

# Log column heading -> database column.
LOG_COLUMNS = {
    "isolate id": "isolate_id",
    "lims sample": "lims_sample",
    "date collected": "date_collected",
    "plant": "plant_code",
    "sample type": "sample_type",
    "site id": "site_id",
    "site / product description": "site_description",
    "area": "area",
    "zone": "zone",
    "species": "species",
    "seq run": "seq_run_logged",
    "entered by": "entered_by",
    "comments": "comments",
    "capa #": "capa_no",
}
OPTIONAL_LOG_COLUMNS = {"capa #"}   # only on the sheets from 2026 on

# AMRFinderPlus 3.12 heading, 4.0 heading -> database column.
AMR_COLUMNS = [
    ("Name", "Name", "sample_name"),
    ("Contig id", "Contig id", "contig"),
    ("Start", "Start", "start"),
    ("Stop", "Stop", "stop"),
    ("Strand", "Strand", "strand"),
    ("Gene symbol", "Element symbol", "gene"),
    ("Sequence name", "Element name", "gene_name"),
    ("Scope", "Scope", "scope"),
    ("Element type", "Type", "element_type"),
    ("Element subtype", "Subtype", "element_subtype"),
    ("Class", "Class", "class"),
    ("Subclass", "Subclass", "subclass"),
    ("Method", "Method", "method"),
    ("Target length", "Target length", "target_length"),
    ("Reference sequence length", "Reference sequence length", "reference_length"),
    ("% Coverage of reference sequence", "% Coverage of reference", "coverage_pct"),
    ("% Identity to reference sequence", "% Identity to reference", "identity_pct"),
    ("Accession of closest sequence", "Closest reference accession", "closest_accession"),
]


class LoadError(Exception):
    """A problem that must be fixed before anything is loaded."""


class PageError(Exception):
    """The database is loaded but the page file could not be replaced."""


CHECKS = []     # (topic, message) shown under PLEASE CHECK


def check(topic, message):
    CHECKS.append((topic, message))


def listing(items, limit=40):
    items = sorted(items)
    text = ", ".join(items[:limit])
    return text + (" and %d more" % (len(items) - limit) if len(items) > limit else "")


# ---------------------------------------------------------------- small helpers

def text(value):
    """Cell value as trimmed text, or None when blank."""
    if value is None:
        return None
    if isinstance(value, (dt.datetime, dt.date)):
        return value.strftime("%Y-%m-%d")
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    value = re.sub(r"\s+", " ", str(value)).strip()
    return value or None


def key(value):
    """For comparing spellings: lower case, no dots, single spaces."""
    return re.sub(r"\s+", " ", (text(value) or "").replace(".", " ")).strip().lower()


def natural(value):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", value or "")]


def base_id(sample_name):
    """BFL-24-0005_R2 -> BFL-24-0005"""
    return re.sub(r"_R\d+$", "", sample_name.strip(), flags=re.I).upper()


def replicate(sample_name):
    m = re.search(r"_R(\d+)$", sample_name.strip(), flags=re.I)
    return int(m.group(1)) if m else 1


def is_control(sample_name):
    return sample_name.upper().startswith(CONTROL_PREFIX)


def parse_date(value):
    if isinstance(value, dt.datetime):
        return value.date().isoformat()
    if isinstance(value, dt.date):
        return value.isoformat()
    if isinstance(value, (int, float)) and 36526 < value < 73051:    # Excel day number
        return (dt.date(1899, 12, 30) + dt.timedelta(days=int(value))).isoformat()
    for fmt in ("%m/%d/%y", "%m/%d/%Y", "%Y-%m-%d", "%m-%d-%Y", "%m-%d-%y"):
        try:
            return dt.datetime.strptime(text(value) or "", fmt).date().isoformat()
        except ValueError:
            pass
    return None


def open_text(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            return fh.read().splitlines()
    except PermissionError:
        raise LoadError("Could not open %s. Close it in Excel and try again." % os.path.basename(path))
    except UnicodeDecodeError:
        raise LoadError("%s is not a plain text file. Get a fresh copy." % os.path.basename(path))


# -------------------------------------------------------------- reading the log

def read_log(path):
    try:
        import openpyxl
    except ImportError:
        raise LoadError("openpyxl is not installed for this Python. Run:  python -m pip install openpyxl")
    name = os.path.basename(path)
    if not os.path.exists(path):
        raise LoadError("%s is not in %s" % (name, os.path.dirname(path)))
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except PermissionError:
        raise LoadError("Could not open %s. Close it in Excel and try again." % name)
    except Exception as err:
        raise LoadError("Could not read %s (%s). Get a fresh copy." % (name, err))

    def table(sheet, need):
        rows = list(book[sheet].iter_rows(values_only=True))
        heads = [key(h) for h in rows[0]] if rows else []
        missing = [n for n in need if n not in heads]
        if missing:
            raise LoadError("Sheet '%s' of %s has no column headed: %s"
                            % (sheet, name, ", ".join(missing)))
        return heads, [(n, r) for n, r in enumerate(rows[1:], 2) if any(text(c) for c in r)]

    sheets = {key(s): s for s in book.sheetnames}
    for need in ("plants", "st lookup"):
        if need not in sheets:
            raise LoadError("%s has no '%s' sheet." % (name, need))

    # Plants and every other spelling of them
    heads, rows = table(sheets["plants"], ["code", "plant", "state", "products", "also logged as"])
    plants, spelling = [], {}
    for _, r in rows:
        d = dict(zip(heads, r))
        code = text(d["code"]).upper()
        full = text(d["plant"])
        plants.append((code, full, text(d["state"]), text(d["products"]), text(d["also logged as"])))
        names = [code, full, re.sub(r"\(.*?\)", "", full)] + (text(d["also logged as"]) or "").split(";")
        for n in names:
            if key(n):
                spelling[key(n)] = code

    # ST lookup
    heads, rows = table(sheets["st lookup"], ["st", "cc", "lineage", "pcr serogroup"])
    sts = []
    for _, r in rows:
        d = dict(zip(heads, r))
        sts.append((text(d["st"]), text(d["cc"]), text(d["lineage"]), text(d["pcr serogroup"])))

    # One sheet per year
    years = [s for s in book.sheetnames if re.fullmatch(r"\s*\d{4}\s*", s)]
    if not years:
        raise LoadError("%s has no year sheets (2024, 2025, ...)." % name)
    need = [c for c in LOG_COLUMNS if c not in OPTIONAL_LOG_COLUMNS]
    isolates = {}
    for sheet in years:
        heads, rows = table(sheet, need)
        extra = [h for h in heads if h and h not in LOG_COLUMNS]
        if extra:
            check("Log", "Sheet %s has a column this script does not know, so it was not loaded: %s"
                  % (sheet, ", ".join(extra)))
        for rownum, r in rows:
            d = {LOG_COLUMNS[h]: v for h, v in zip(heads, r) if h in LOG_COLUMNS}
            where = "sheet %s row %d" % (sheet.strip(), rownum)
            iid = (text(d["isolate_id"]) or "").upper()
            if not iid:
                check("Log", "No isolate ID on %s. Row not loaded." % where)
                continue
            if iid in isolates:
                check("Log", "%s is in the log twice (second time on %s). The first entry was used." % (iid, where))
                continue
            rec = {c: text(d.get(c)) for c in LOG_COLUMNS.values()}
            rec["isolate_id"] = iid
            rec["log_sheet"] = sheet.strip()
            if rec["site_id"]:
                rec["site_id"] = rec["site_id"].upper()

            rec["date_collected"] = parse_date(d["date_collected"])
            if not rec["date_collected"]:
                check("Log", "%s: cannot read the collection date '%s'. Left blank." % (iid, text(d["date_collected"]) or ""))
            elif rec["date_collected"][:4] != rec["log_sheet"]:
                check("Log", "%s: collected %s but is on the %s sheet." % (iid, rec["date_collected"], rec["log_sheet"]))

            rec["plant_code"] = spelling.get(key(d["plant_code"]))
            if not rec["plant_code"]:
                check("Log", "%s: plant '%s' is not on the Plants sheet. Plant left blank. Add the spelling to "
                      "'Also logged as' and load again." % (iid, text(d["plant_code"]) or ""))
            elif rec["site_id"] and rec["site_id"].split("-")[0] != rec["plant_code"]:
                check("Log", "%s: plant is %s but site ID is %s." % (iid, rec["plant_code"], rec["site_id"]))

            stype = SAMPLE_TYPES.get(key(d["sample_type"]))
            if not stype:
                check("Log", "%s: sample type '%s' is new. Loaded as typed." % (iid, rec["sample_type"] or ""))
            else:
                rec["sample_type"] = stype

            rec["zone"] = None
            if stype in ("Product", "Raw material"):
                rec["site_id"] = None                     # these have no zone or site
            else:
                m = re.fullmatch(r"(?:z|zone)?\s*([1-4])", key(d["zone"]))
                if m:
                    rec["zone"] = int(m.group(1))
                else:
                    check("Log", "%s: zone '%s' is not 1 to 4. Left blank." % (iid, text(d["zone"]) or ""))

            word = re.sub(r"^(l|listeria) ", "", key(d["species"]))
            if word in SPECIES:
                rec["species"] = SPECIES[word]
            else:
                check("Log", "%s: species '%s' is not one this script knows. Loaded as typed." % (iid, rec["species"] or ""))
            isolates[iid] = rec
    return plants, sts, isolates


# -------------------------------------------------------------- reading the runs

def find_runs(folder):
    found = defaultdict(dict)
    for f in os.listdir(folder):
        m = re.fullmatch(r"(LM\d+)_(mlst|amrfinder)\.tsv", f, flags=re.I)
        if m:
            found[m.group(1).upper()][m.group(2).lower()] = os.path.join(folder, f)
        elif re.match(r"LM\d+.*(mlst|amrfinder)", f, flags=re.I):
            check("Files", "%s was not loaded. Run files must be named like LM2603_mlst.tsv and "
                  "LM2603_amrfinder.tsv." % f)
    for run, files in sorted(found.items()):
        for kind in ("mlst", "amrfinder"):
            if kind not in files:
                raise LoadError("%s_%s.tsv is missing. Both files for %s are needed." % (run, kind, run))
    return dict(sorted(found.items(), key=lambda kv: natural(kv[0])))


def read_mlst(path, run):
    name = os.path.basename(path)
    samples = {}
    for n, line in enumerate(open_text(path), 1):
        if not line.strip():
            continue
        cells = line.split("\t")
        if len(cells) != 3 + len(LOCI):
            raise LoadError("%s line %d does not look like mlst output (%d columns, expected %d)."
                            % (name, n, len(cells), 3 + len(LOCI)))
        path_cell = cells[0].replace("\\", "/")
        other = [p for p in path_cell.split("/")[:-1] if re.fullmatch(r"LM\d+", p, flags=re.I) and p.upper() != run]
        if other:
            raise LoadError("%s holds results from %s (line %d). Is it the wrong file?" % (name, other[0], n))
        sample = re.sub(r"(\.contigs)?\.(fa|fna|fasta)(\.gz)?$", "", path_cell.split("/")[-1], flags=re.I)
        if cells[1] != MLST_SCHEME:
            check(run, "%s was typed with scheme '%s', not %s." % (sample, cells[1], MLST_SCHEME))
        alleles = {}
        for c in cells[3:]:
            m = re.fullmatch(r"(\w+)\((.*)\)", c.strip())
            if not m or m.group(1) not in LOCI:
                raise LoadError("%s line %d: cannot read allele call '%s'." % (name, n, c))
            alleles[m.group(1)] = m.group(2)
        if sample in samples:
            check(run, "%s is in %s twice. The first line was used." % (sample, name))
            continue
        samples[sample] = (cells[2].strip(), alleles)
    if not samples:
        raise LoadError("%s is empty." % name)
    return samples


def read_amr(path, run):
    name = os.path.basename(path)
    lines = open_text(path)
    if not lines:
        raise LoadError("%s is empty." % name)
    heads = lines[0].split("\t")
    style = "4.0" if "Element symbol" in heads else "3.12"
    where = {}
    for old, new, column in AMR_COLUMNS:
        head = new if style == "4.0" else old
        if head not in heads:
            raise LoadError("%s has no '%s' column. AMRFinder may have renamed its columns again; "
                            "AMR_COLUMNS in this script needs the new name." % (name, head))
        where[column] = heads.index(head)
    hits = []
    for n, cells in enumerate(csv.reader(lines[1:], delimiter="\t", quoting=csv.QUOTE_NONE), 2):
        if not any(c.strip() for c in cells):
            continue
        if len(cells) != len(heads):
            raise LoadError("%s line %d is cut short. Get a fresh copy." % (name, n))
        hit = {c: cells[i].strip() for c, i in where.items()}
        try:
            for c in ("start", "stop", "target_length", "reference_length"):
                hit[c] = int(hit[c])
            for c in ("coverage_pct", "identity_pct"):
                hit[c] = float(hit[c])
        except ValueError:
            raise LoadError("%s line %d has text where a number should be." % (name, n))
        if is_control(hit["sample_name"]) and not hit["sample_name"].upper().endswith(run):
            raise LoadError("%s holds the control from another run (%s). Is it the wrong file?"
                            % (name, hit["sample_name"]))
        hits.append(hit)
    return style, hits


# ------------------------------------------------------------------- the rules

def st_result(reported, alleles):
    """ST number, 'Incomplete' (a gene missing or partial) or 'Novel'."""
    if reported not in ("-", ""):
        return reported
    calls = [alleles.get(g, "-") for g in LOCI]
    return "Incomplete" if any(c in ("-", "") or "?" in c for c in calls) else "Novel"


def is_complete(method):
    return not (method.upper().startswith("PARTIAL") or method.upper().startswith("INTERNAL_STOP"))


def qac_result(hits):
    have = {h["gene"] for h in hits} & QAC_GENES
    whole = {h["gene"] for h in hits if is_complete(h["method"])} & QAC_GENES
    if "qacH" in whole or "emrC" in whole or {"bcrB", "bcrC"} <= whole:
        return "Yes"
    return "Partial" if have else "No"


# ---------------------------------------------------------------- the database

SCHEMA = """
CREATE TABLE IF NOT EXISTS plants (
    plant_code TEXT PRIMARY KEY, plant_name TEXT NOT NULL, state TEXT, products TEXT, also_logged_as TEXT);
CREATE TABLE IF NOT EXISTS st_lookup (
    st TEXT PRIMARY KEY, cc TEXT, lineage TEXT, serogroup TEXT);
CREATE TABLE IF NOT EXISTS isolates (
    isolate_id TEXT PRIMARY KEY, lims_sample TEXT, date_collected TEXT,
    plant_code TEXT REFERENCES plants(plant_code), sample_type TEXT, site_id TEXT, site_description TEXT,
    area TEXT, zone INTEGER CHECK (zone BETWEEN 1 AND 4), species TEXT, seq_run_logged TEXT,
    entered_by TEXT, comments TEXT, capa_no TEXT, log_sheet TEXT);
CREATE INDEX IF NOT EXISTS ix_isolates_lims ON isolates(lims_sample);
CREATE TABLE IF NOT EXISTS runs (
    run TEXT PRIMARY KEY, amrfinder_format TEXT, control_sample TEXT, control_st TEXT,
    control_ok INTEGER NOT NULL);
-- One row per assembly, controls and superseded results included.
-- isolate_id is not a foreign key: a sample can be sequenced before it is in the log.
CREATE TABLE IF NOT EXISTS sequences (
    run TEXT NOT NULL REFERENCES runs(run) ON DELETE CASCADE, sample_name TEXT NOT NULL,
    isolate_id TEXT, replicate INTEGER NOT NULL, is_control INTEGER NOT NULL,
    is_current INTEGER NOT NULL DEFAULT 0,
    st_reported TEXT, st TEXT NOT NULL,
    abcZ TEXT, bglA TEXT, cat TEXT, dapE TEXT, dat TEXT, ldh TEXT, lhkA TEXT,
    qac_marker TEXT NOT NULL CHECK (qac_marker IN ('Yes','Partial','No')),
    PRIMARY KEY (run, sample_name));
CREATE INDEX IF NOT EXISTS ix_sequences_isolate ON sequences(isolate_id);
CREATE TABLE IF NOT EXISTS gene_hits (
    run TEXT NOT NULL, sample_name TEXT NOT NULL, gene TEXT NOT NULL, gene_name TEXT, scope TEXT,
    element_type TEXT, element_subtype TEXT, class TEXT, subclass TEXT, method TEXT,
    is_complete INTEGER NOT NULL, coverage_pct REAL, identity_pct REAL,
    contig TEXT, start INTEGER, stop INTEGER, strand TEXT,
    target_length INTEGER, reference_length INTEGER, closest_accession TEXT,
    FOREIGN KEY (run, sample_name) REFERENCES sequences(run, sample_name) ON DELETE CASCADE);
CREATE INDEX IF NOT EXISTS ix_hits_sample ON gene_hits(run, sample_name);
CREATE INDEX IF NOT EXISTS ix_hits_gene ON gene_hits(gene);
CREATE TABLE IF NOT EXISTS snp_pairs (
    isolate_1 TEXT NOT NULL, isolate_2 TEXT NOT NULL, distance INTEGER NOT NULL,
    PRIMARY KEY (isolate_1, isolate_2), CHECK (isolate_1 < isolate_2));
CREATE INDEX IF NOT EXISTS ix_snp_2 ON snp_pairs(isolate_2);
-- What the last load listed under PLEASE CHECK.
CREATE TABLE IF NOT EXISTS load_checks (topic TEXT, message TEXT);

-- Every logged isolate with its current result. The search page is built from this.
DROP VIEW IF EXISTS isolate_results;
CREATE VIEW isolate_results AS
SELECT i.*, s.run AS result_run, s.sample_name AS result_sample,
       s.st, l.cc, l.lineage, l.serogroup, COALESCE(s.qac_marker, 'Not sequenced') AS qac_marker,
       s.abcZ, s.bglA, s.cat, s.dapE, s.dat, s.ldh, s.lhkA
FROM isolates i
LEFT JOIN sequences s ON s.isolate_id = i.isolate_id AND s.is_current = 1 AND s.is_control = 0
LEFT JOIN st_lookup l ON l.st = s.st;

DROP VIEW IF EXISTS strains_by_plant;
CREATE VIEW strains_by_plant AS
SELECT plant_code, st, cc, COUNT(*) AS isolates, COUNT(DISTINCT site_id) AS site_ids,
       SUM(qac_marker = 'Yes') AS qac_yes, MIN(date_collected) AS first_collected, MAX(date_collected) AS last_collected
FROM isolate_results
WHERE st IS NOT NULL AND st NOT IN ('Novel', 'Incomplete')
GROUP BY plant_code, st;

DROP VIEW IF EXISTS related_isolates;
CREATE VIEW related_isolates AS
SELECT p.a AS isolate_id, p.b AS related_id, p.distance
FROM (SELECT isolate_1 AS a, isolate_2 AS b, distance FROM snp_pairs
      UNION ALL SELECT isolate_2, isolate_1, distance FROM snp_pairs) p
JOIN isolates x ON x.isolate_id = p.a
JOIN isolates y ON y.isolate_id = p.b
WHERE p.distance <= %d;
""" % RELATED_SNPS


def insert(db, table, rows):
    rows = list(rows)
    if rows:
        cols = list(rows[0])
        db.executemany("INSERT INTO %s (%s) VALUES (%s)" % (table, ",".join(cols), ",".join("?" * len(cols))),
                       [[r[c] for c in cols] for r in rows])


def load_log(db, plants, sts, isolates):
    before = {r[0] for r in db.execute("SELECT isolate_id FROM isolates")}
    gone = before - set(isolates)
    if gone:
        check("Log", "%d isolate(s) in the last log are not in this one. Is it the latest copy? %s"
              % (len(gone), listing(gone)))
    db.execute("DELETE FROM isolates")
    db.execute("DELETE FROM plants")
    db.execute("DELETE FROM st_lookup")
    db.executemany("INSERT INTO plants VALUES (?,?,?,?,?)", plants)
    db.executemany("INSERT INTO st_lookup VALUES (?,?,?,?)", sts)
    insert(db, "isolates", isolates.values())
    return len(set(isolates) - before)


def load_run(db, run, files):
    samples = read_mlst(files["mlst"], run)
    style, hits = read_amr(files["amrfinder"], run)
    by_sample = defaultdict(list)
    for h in hits:
        by_sample[h["sample_name"]].append(h)

    no_mlst = set(by_sample) - set(samples)
    if no_mlst:
        check(run, "In the AMRFinder file but not the MLST file (ST shown as Incomplete): " + listing(no_mlst))
        for s in no_mlst:
            samples[s] = ("", {})
    no_amr = set(samples) - set(by_sample)
    if no_amr:
        check(run, "In the MLST file with no gene hits at all in the AMRFinder file. Their QAC marker shows No. "
              "Every L. monocytogenes should have at least fosX, so ask Igor: " + listing(no_amr))

    controls = [s for s in samples if is_control(s)]
    control = controls[0] if controls else None
    control_st = st_result(*samples[control]) if control else None
    good = control_st == CONTROL_ST
    if not control:
        check(run, "*** NO RUN CONTROL *** CTRL-EGDe_%s is not in the files. Ask Igor before using this run." % run)
    elif not good:
        check(run, "*** RUN CONTROL FAILED *** %s typed as %s. It should be ST%s. Ask Igor before using this run."
              % (control, "ST" + control_st if control_st.isdigit() else control_st, CONTROL_ST))

    db.execute("DELETE FROM runs WHERE run = ?", (run,))         # cascades to its sequences and hits
    db.execute("INSERT INTO runs VALUES (?,?,?,?,?)", (run, style, control, control_st, int(good)))
    insert(db, "sequences", [dict(
        {g: alleles.get(g) for g in LOCI},
        run=run, sample_name=s, isolate_id=None if is_control(s) else base_id(s), replicate=replicate(s),
        is_control=int(is_control(s)), st_reported=reported or None, st=st_result(reported, alleles),
        qac_marker=qac_result(by_sample[s])) for s, (reported, alleles) in samples.items()])
    insert(db, "gene_hits", [dict(h, run=run, is_complete=int(is_complete(h["method"]))) for h in hits])
    return len(samples) - len(controls), style, control_st


def set_current(db):
    """Latest run wins; within a run the highest _R number."""
    db.execute("UPDATE sequences SET is_current = 0")
    groups = defaultdict(list)
    for r in db.execute("SELECT run, sample_name, isolate_id, replicate, st FROM sequences WHERE is_control = 0"):
        groups[r["isolate_id"]].append(r)
    for iid, rows in sorted(groups.items()):
        rows.sort(key=lambda r: (natural(r["run"]), r["replicate"]))
        last = rows[-1]
        db.execute("UPDATE sequences SET is_current = 1 WHERE run = ? AND sample_name = ?",
                   (last["run"], last["sample_name"]))
        if last["st"] == "Incomplete" and any(r["st"].isdigit() for r in rows):
            check(last["run"], "%s: the repeat came back Incomplete although an earlier run gave an ST. "
                  "The repeat is what the page shows." % iid)
    return groups


def load_snps(db, path):
    if not os.path.exists(path):
        have = db.execute("SELECT COUNT(*) FROM snp_pairs").fetchone()[0]
        check("SNP pairs", "%s is not in the folder. %s" % (SNP_FILE, "The pairs from the last load were kept."
              if have else "No related isolates can be shown."))
        return have
    rows = [line.split("\t") for line in open_text(path) if line.strip()]
    if not rows or [c.strip() for c in rows[0]] != ["Seq1", "Seq2", "Distance"]:
        raise LoadError("%s should start with the headings Seq1, Seq2, Distance." % SNP_FILE)
    pairs, clash = {}, set()
    for n, r in enumerate(rows[1:], 2):
        try:
            a, b, d = base_id(r[0]), base_id(r[1]), int(r[2])
        except (IndexError, ValueError):
            raise LoadError("%s line %d cannot be read. Get a fresh copy." % (SNP_FILE, n))
        if is_control(a) or is_control(b) or a == b:
            continue
        pair = (a, b) if a < b else (b, a)
        if pair in pairs and pairs[pair] != d:
            clash.add("%s / %s" % pair)
            d = min(d, pairs[pair])
        pairs[pair] = d
    if clash:
        check("SNP pairs", "Listed twice with different distances (the smaller was used): " + listing(clash))
    db.execute("DELETE FROM snp_pairs")
    db.executemany("INSERT INTO snp_pairs VALUES (?,?,?)", [p + (d,) for p, d in pairs.items()])
    return len(pairs)


def cross_checks(db, groups):
    """Things that only show once everything is in. Returns runs with no SNP distances yet."""
    logged = {r[0]: r[1] or "" for r in db.execute("SELECT isolate_id, seq_run_logged FROM isolates")}
    orphans = defaultdict(list)
    for iid, rows in groups.items():
        if iid not in logged:
            for r in rows:
                orphans[r["run"]].append(r["sample_name"])
    for run, names in sorted(orphans.items()):
        check(run, "SEQUENCED BUT NOT IN THE LOG (%d). Kept in the database, not on the search page. Add to the log "
              "or correct the ID, then load again: %s" % (len(names), listing(names)))

    runs = [r[0] for r in db.execute("SELECT run FROM runs")]
    for run in sorted(runs, key=natural):
        absent = [i for i, txt in logged.items() if run in re.findall(r"LM\d+", txt.upper())
                  and not any(r["run"] == run for r in groups.get(i, []))]
        if absent:
            check(run, "The log says these were on %s but they are not in its files: %s" % (run, listing(absent)))

    not_loaded = {r for txt in logged.values() for r in re.findall(r"LM\d+", txt.upper())} - set(runs)
    if not_loaded:
        check("Files", "The log lists isolates on %s but that run is not in the database. They show as Not sequenced."
              % ", ".join(sorted(not_loaded, key=natural)))

    in_snps = {r[0] for r in db.execute("SELECT isolate_1 FROM snp_pairs UNION SELECT isolate_2 FROM snp_pairs")}
    unknown = in_snps - set(logged) - set(groups)
    if unknown:
        check("SNP pairs", "In the SNP file but in neither the log nor any loaded run: " + listing(unknown))
    first_seen = defaultdict(set)
    for iid, rows in groups.items():
        if iid in logged:
            first_seen[rows[0]["run"]].add(iid)
    waiting = [run for run, ids in first_seen.items() if not ids & in_snps]
    for run in waiting:
        check("SNP pairs", "No new isolate from %s is in %s. If that file is older than the run, the page cannot show "
              "their related isolates. Get the latest file from Igor and load again." % (run, SNP_FILE))
    no_lookup = [r[0] for r in db.execute(
        "SELECT DISTINCT st FROM sequences WHERE is_control = 0 AND is_current = 1 AND st NOT IN "
        "('Novel','Incomplete') AND st NOT IN (SELECT st FROM st_lookup)")]
    if no_lookup:
        check("ST lookup", "Not on the ST lookup sheet, so CC, lineage and serogroup are blank: "
              + ", ".join("ST" + s for s in sorted(no_lookup, key=natural)))
    return {iid for run in waiting for iid in first_seen[run]}


# --------------------------------------------------------------------- the page

def build_page(db, no_snps_yet):
    hits = defaultdict(list)
    for h in db.execute(
            "SELECT s.isolate_id, g.* FROM gene_hits g JOIN sequences s USING (run, sample_name) "
            "WHERE s.is_current = 1 AND s.is_control = 0 ORDER BY g.element_type, g.gene COLLATE NOCASE"):
        hits[h["isolate_id"]].append([h["gene"], h["gene_name"], h["element_subtype"],
                                      None if h["class"] == "NA" else h["class"], h["method"],
                                      h["coverage_pct"], h["identity_pct"], h["is_complete"]])
    related = defaultdict(list)
    for r in db.execute("SELECT * FROM related_isolates"):
        related[r["isolate_id"]].append([r["related_id"], r["distance"]])
    older = defaultdict(list)
    for r in db.execute("SELECT isolate_id, run FROM sequences WHERE is_current = 0 AND is_control = 0 ORDER BY run"):
        older[r["isolate_id"]].append(r["run"])
    isolates = []
    for r in db.execute("SELECT * FROM isolate_results ORDER BY date_collected DESC, isolate_id DESC"):
        isolates.append({
            "id": r["isolate_id"], "lims": r["lims_sample"], "date": r["date_collected"], "plant": r["plant_code"],
            "type": r["sample_type"], "site": r["site_id"], "desc": r["site_description"], "area": r["area"],
            "zone": r["zone"], "species": r["species"], "logrun": r["seq_run_logged"], "by": r["entered_by"],
            "comments": r["comments"], "capa": r["capa_no"], "run": r["result_run"], "st": r["st"], "cc": r["cc"],
            "lineage": r["lineage"], "sero": r["serogroup"], "qac": r["qac_marker"],
            "alleles": [r[g] for g in LOCI] if r["result_run"] else None,
            "genes": hits[r["isolate_id"]], "related": related[r["isolate_id"]], "older": older[r["isolate_id"]],
            "nosnp": r["isolate_id"] in no_snps_yet})
    data = {
        "isolates": isolates, "loci": LOCI, "snps": RELATED_SNPS,
        "plants": {r["plant_code"]: r["plant_name"] for r in db.execute("SELECT * FROM plants")},
        "strains": [dict(r) for r in db.execute("SELECT * FROM strains_by_plant")],
        "runs": sorted((r[0] for r in db.execute("SELECT run FROM runs")), key=natural)}
    blob = json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
    return PAGE.replace("/*DATA*/null", blob)


PAGE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Listeria isolate search</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:16px/1.4 "Segoe UI",Arial,sans-serif;color:#111;background:#fff}
header{background:#14324a;color:#fff;padding:8px 20px 0;display:flex;flex-wrap:wrap;align-items:flex-end;gap:4px 28px}
h1{font-size:22px;margin:0 0 8px;font-weight:600}
.asof{margin:0 0 10px auto;font-size:15px}
nav{display:flex;gap:4px}
nav button{font:600 17px "Segoe UI",Arial,sans-serif;border:0;border-radius:5px 5px 0 0;padding:8px 18px;background:#2d5573;color:#fff;cursor:pointer}
nav button[aria-current=page]{background:#fff;color:#14324a}
main{padding:12px 20px 40px}
[hidden]{display:none!important}
.filters{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:8px 12px;align-items:end}
.filters label,.pick label{display:block;font-size:14px;font-weight:600;color:#333}
.w2{grid-column:span 2}
input,select{width:100%;font:16px "Segoe UI",Arial,sans-serif;padding:5px 6px;height:36px;border:1px solid #767676;border-radius:4px;background:#fff;color:#111;margin-top:2px}
.on{border:2px solid #0b5cad;background:#e8f1fb}
.btn{font:600 16px "Segoe UI",Arial,sans-serif;height:36px;padding:0 14px;border:1px solid #14324a;border-radius:4px;background:#fff;color:#14324a;cursor:pointer;white-space:nowrap}
.btn:hover{background:#e8f1fb}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #e08a00;outline-offset:1px}
.bar{display:flex;align-items:center;gap:14px;margin:12px 0 8px;flex-wrap:wrap}
.count{font-size:20px;font-weight:700}
.hint{color:#333}
.push{margin-left:auto}
table{border-collapse:collapse;width:100%}
th{background:#e3e9ee;text-align:left;padding:0;border-bottom:2px solid #14324a;vertical-align:bottom}
thead th{position:sticky;top:0;z-index:1}
th.plain,.kv th{padding:6px 8px}
th button{font:600 15px "Segoe UI",Arial,sans-serif;width:100%;text-align:inherit;border:0;background:none;color:#111;padding:7px 8px;cursor:pointer}
th button:hover{background:#cfdae3}
td{padding:6px 8px;border-bottom:1px solid #ccd3d9;vertical-align:top}
.rows tbody tr{cursor:pointer}
.rows tbody tr:hover{background:#eef5fc}
.num{text-align:right;font-variant-numeric:tabular-nums}
.nw{white-space:nowrap}
#strains .num{padding-right:28px}#strains th.num{padding-right:20px}
a{color:#0b5cad;font-weight:600}
.q{display:inline-block;padding:0 8px;border-radius:4px;font-weight:700;white-space:nowrap;border:2px solid transparent}
.q-Yes{background:#a12a00;color:#fff;border-color:#a12a00}
.q-Partial{border-color:#a12a00;color:#8a2400;background:#fff}
.q-No,.q-Not{border:0;font-weight:400;padding:0}
.q-Not{color:#555;font-style:italic}
h2{font-size:24px;margin:12px 0 2px}
h3{font-size:19px;margin:24px 0 6px;color:#14324a}
.sub{font-size:18px;margin:0 0 12px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 36px;align-items:start}
.kv th{background:none;border-bottom:1px solid #ccd3d9;width:190px;font-weight:600;vertical-align:top}
.alleles th,.alleles td{text-align:center;border:1px solid #aab4bc}
.note{margin:6px 0;max-width:1000px}
.where{font-size:18px;margin:4px 0 10px}
.where b{white-space:nowrap}
.pick{display:flex;gap:14px;align-items:end;flex-wrap:wrap;margin-bottom:6px}
.pick div{min-width:260px}
@media(max-width:1000px){.filters{grid-template-columns:repeat(4,minmax(0,1fr))}.two{grid-template-columns:1fr}}
@media print{header nav,.filters,.btn{display:none}thead th{position:static}}
</style>
</head>
<body>
<header>
  <h1>Listeria isolate search</h1>
  <nav><button id="tabList">Isolates</button><button id="tabStrains">Strains by plant</button></nav>
  <p class="asof" id="asof"></p>
</header>
<main>
<noscript><p>This page needs JavaScript. Open it in Microsoft Edge.</p></noscript>

<section id="viewList" hidden>
  <div class="filters" id="filters">
    <div class="w2"><label for="fId">Isolate ID or LIMS sample</label><input id="fId" autocomplete="off" spellcheck="false" placeholder="BFL-25-0065 or EM25-12544"></div>
    <div><label for="fPlant">Plant</label><select id="fPlant"></select></div>
    <div class="w2"><label for="fSite">Site or product contains</label><input id="fSite" autocomplete="off" placeholder="drain, slicer, QCY-003"></div>
    <div><label for="fFrom">Collected from</label><input id="fFrom" type="date"></div>
    <div><label for="fTo">Collected to</label><input id="fTo" type="date"></div>
    <div><label for="fZone">Zone</label><select id="fZone"></select></div>
    <div><label for="fType">Sample type</label><select id="fType"></select></div>
    <div><label for="fSpecies">Species</label><select id="fSpecies"></select></div>
    <div><label for="fSt">ST</label><select id="fSt"></select></div>
    <div><label for="fCc">CC</label><select id="fCc"></select></div>
    <div><label for="fGene">Gene (any hit)</label><select id="fGene"></select></div>
    <div><label for="fQac">QAC marker</label><select id="fQac"></select></div>
  </div>
  <div class="bar">
    <span class="count" id="count" role="status"></span><span class="hint" id="hint"></span>
    <button class="btn push" id="clear">Clear filters</button>
    <button class="btn" id="csv">Save list as CSV</button>
  </div>
  <table class="rows" id="list"><thead></thead><tbody></tbody></table>
</section>

<section id="viewStrains" hidden>
  <div class="pick">
    <div><label for="sPlant">Plant</label><select id="sPlant"></select></div>
    <p class="note" style="margin:0 0 4px">Click a row to list its isolates. The same ST at two plants is not always the same strain.
    Open an isolate and look at its related isolates to be sure.</p>
  </div>
  <table class="rows" id="strains"><thead></thead><tbody></tbody></table>
  <p class="note" id="strainNote"></p>
</section>

<section id="viewOne" hidden></section>
</main>

<script>
"use strict";
const DATA = /*DATA*/null;
const $ = id => document.getElementById(id);
const ISO = DATA.isolates, BY = new Map(ISO.map(i => [i.id, i]));
const esc = v => v == null ? "" : String(v).replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
const usDate = d => d ? d.slice(5, 7) + "/" + d.slice(8) + "/" + d.slice(0, 4) : "";
const plantName = c => c ? (DATA.plants[c] || c) : "Plant not known";
const plantFull = c => c ? plantName(c) + (plantName(c).includes("(") ? ", " + c : " (" + c + ")") : "Plant not known";
const siteText = i => [i.site, i.desc].filter(Boolean).join("  ");
const qacTag = q => '<span class="q q-' + q.split(" ")[0] + '">' + esc(q) + "</span>";
const plural = (n, one, many) => n + " " + (n === 1 ? one : many);
const isNum = s => /^\d+$/.test(s);
const stLabel = s => isNum(s) ? "ST" + s : s;

// Numbers in number order, then words, blanks always last.
function cmp(a, b, dir) {
  const ea = a == null || a === "", eb = b == null || b === "";
  if (ea || eb) return ea - eb;
  return dir * String(a).localeCompare(String(b), "en", {numeric: true, sensitivity: "base"});
}
const QORDER = ["Yes", "Partial", "No", "Not sequenced"];

const COLS = [
  ["Isolate ID", i => i.id, i => '<a href="#/isolate/' + encodeURIComponent(i.id) + '">' + esc(i.id) + "</a>", "nw"],
  ["Date collected", i => i.date, i => usDate(i.date), "nw"],
  ["Plant", i => i.plant, i => '<span title="' + esc(plantName(i.plant)) + '">' + esc(i.plant || "?") + "</span>"],
  ["Site or product", i => siteText(i), i => i.site ? '<span class="nw">' + esc(i.site) + "</span> " + esc(i.desc) : esc(i.desc)],
  ["Zone", i => i.zone, i => esc(i.zone)],
  ["Sample type", i => i.type, i => esc(i.type), "nw"],
  ["Species", i => i.species, i => "<i>" + esc(i.species) + "</i>", "nw"],
  ["ST", i => i.st, i => esc(i.st)],
  ["CC", i => i.cc, i => esc(i.cc)],
  ["QAC marker", i => QORDER.indexOf(i.qac), i => qacTag(i.qac), "nw"]
];
const SCOLS = [
  ["Plant", s => plantName(s.plant_code), s => esc(plantFull(s.plant_code))],
  ["ST", s => s.st, s => '<a href="#/list">' + esc(s.st) + "</a>"],
  ["CC", s => s.cc, s => esc(s.cc)],
  ["Isolates", s => s.isolates, s => s.isolates, "num"],
  ["Different site IDs", s => s.site_ids, s => s.site_ids, "num"],

… (the rest is in the original file)
```
