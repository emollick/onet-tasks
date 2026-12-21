"""Read the exports. Files are recognized by their column headings, not by name."""
import csv
import datetime as dt
import re
from pathlib import Path

import openpyxl
import pandas as pd

from . import config as cfg
from .genotype import CallError, to_cdna


class StopBuild(Exception):
    """Something is wrong enough that yesterday's page is safer than today's."""


COLUMNS = {
    "donations": ["din", "donor_id", "collect_date", "procedure", "site"],
    "donors": ["donor_id", "abo", "rh", "status", "deferred_until", "deferral_code"],
    "merges": ["entry_no", "entry_date", "action", "retired_id", "surviving_id"],
    "inventory": ["din", "container", "product", "abo", "rh", "collected", "expires",
                  "irradiated", "volume_ml", "status", "location"],
    "serology": ["result_id", "din", "test_date", "antigen", "method", "result"],
}
ARRAY_2X = ["Plate", "RunDate", "Well", "SampleID"]
ARRAY_3X = ["plate_id", "run_date", "well", "sample_barcode"]


def clean_din(text):
    """Any way a DIN is written -> 13 characters, or None.

    Handles the text form, the spaced form with flag digits, and the raw
    ISBT 128 scan (=W8127 26 123456 00).
    """
    t = re.sub(r"[\s-]", "", str(text)).upper().lstrip("=")
    m = re.fullmatch(r"([A-Z]\d{12})(\d{2})?([0-9A-Z*])?", t)
    return m.group(1) if m else None


def to_date(text):
    text = str(text).strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date().isoformat()
        except ValueError:
            pass
    raise StopBuild(f"date '{text}' is neither YYYY-MM-DD nor MM/DD/YYYY")


def _read(path, skip=0):
    df = pd.read_csv(path, dtype=str, keep_default_na=False, skiprows=skip, encoding="utf-8-sig")
    df.columns = [c.strip() for c in df.columns]
    for c in df.columns:
        df[c] = df[c].str.strip()
    return df


def find_files(folder):
    """Sort the folder's CSV files into what they are."""
    found = {k: [] for k in COLUMNS}
    arrays, ignored = [], []
    for path in sorted(Path(folder).glob("*.csv")):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            lines = [fh.readline() for _ in range(30)]
        comments = []
        while lines and lines[0].startswith("#"):
            comments.append(lines.pop(0).strip())
        head = [c.strip() for c in next(csv.reader([lines[0]]), [])] if lines else []
        if head[:4] == ARRAY_2X and not comments:
            arrays.append((path, 2, 0))
        elif head[:4] == ARRAY_3X:
            version = re.search(r"Analysis Suite (\d+)\.(\d+)", " ".join(comments))
            if not version or version.groups() != ("3", "0"):
                raise StopBuild(f"{path.name}: the header does not say Analysis Suite 3.0. The suite version "
                                "decides which DNA strand is reported, so check the release notes first")
            arrays.append((path, 3, len(comments)))
        elif any(c.startswith("HT24-") for c in head):
            raise StopBuild(f"{path.name}: looks like an array export, but in a layout this application "
                            "has no rule for")
        else:
            kind = next((k for k, cols in COLUMNS.items() if set(cols) <= set(head)), None)
            if kind:
                found[kind].append(path)
            else:
                ignored.append(path.name)
    for kind in COLUMNS:
        if not found[kind]:
            raise StopBuild(f"no {kind} export found in {folder}")
        if kind != "inventory" and len(found[kind]) > 1:
            raise StopBuild(f"more than one {kind} export: " + ", ".join(p.name for p in found[kind]))
    if not arrays:
        raise StopBuild(f"no array export found in {folder}")

    def stamp(p):
        m = re.search(r"(\d{4}-\d{2}-\d{2})", p.name)
        return m.group(1) if m else ""
    newest = max(found["inventory"], key=stamp)
    if len(found["inventory"]) > 1 and not all(stamp(p) for p in found["inventory"]):
        raise StopBuild("several inventory files and not all have a date in the name")
    return found, arrays, newest, stamp(newest), ignored


def check_manifest(folder):
    """The marker table in config.py must still match the manufacturer's manifest."""
    for path in sorted(Path(folder).glob("*anifest*.xlsx")):
        book = openpyxl.load_workbook(path, read_only=True, data_only=True)
        seen = {}
        for row in book.worksheets[0].iter_rows(values_only=True):
            if row and str(row[0]).startswith("HT24-"):
                seen[row[0]] = (row[1], row[3])
        if seen and seen != cfg.MARKERS:
            diff = sorted(m for m in set(seen) | set(cfg.MARKERS) if seen.get(m) != cfg.MARKERS.get(m))
            raise StopBuild(f"{path.name} does not match finder/config.py at {', '.join(diff)}")
        return path.name
    return None


def read_arrays(arrays):
    """-> list of wells: plate, date, well, sample, din, suite, raw{}, calls{}"""
    wells, seen = [], set()
    for path, suite, skip in arrays:
        df = _read(path, skip)
        plate, date, well, sample = ARRAY_2X if suite == 2 else ARRAY_3X
        missing = [m for m in cfg.MARKERS if m not in df.columns]
        if missing:
            raise StopBuild(f"{path.name}: no column for {', '.join(missing)}")
        for row in df.to_dict("records"):
            key = (row[plate], row[well])
            if key in seen:
                raise StopBuild(f"{path.name}: plate {key[0]} well {key[1]} appears twice")
            seen.add(key)
            raw = {m: row[m] for m in cfg.MARKERS}
            try:
                calls = {m: to_cdna(m, raw[m], suite) for m in cfg.MARKERS}
            except CallError as err:
                raise StopBuild(f"{path.name} plate {key[0]} well {key[1]}: {err}")
            wells.append(dict(plate=row[plate], date=to_date(row[date]), well=row[well],
                              sample=row[sample], din=clean_din(row[sample]), suite=suite,
                              file=path.name, raw=raw, calls=calls))
    return wells


def resolve_merges(df):
    """Replay the merge log in date order. Returns (lookup function, undone list)."""
    parent, opened, undone = {}, {}, []
    df = df.sort_values(["entry_date", "entry_no"], kind="stable")
    for r in df.to_dict("records"):
        old, new = r["retired_id"], r["surviving_id"]
        if r["action"] == "MERGE":
            if old in parent:
                raise StopBuild(f"{r['entry_no']}: {old} is already merged")
            parent[old] = new
            opened[old] = r
        elif r["action"] == "UNMERGE":
            if parent.get(old) != new:
                raise StopBuild(f"{r['entry_no']}: undoes a merge that is not in the log")
            del parent[old]
            undone.append((opened.pop(old), r))
        else:
            raise StopBuild(f"{r['entry_no']}: unknown action '{r['action']}'")

    def current(donor):
        path = {donor}
        while donor in parent:
            donor = parent[donor]
            if donor in path:
                raise StopBuild(f"the merge log sends {donor} round in a circle")
            path.add(donor)
        return donor
    return current, undone
