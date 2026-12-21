#!/usr/bin/env python3
"""
kaspgrid - turn KASP genotyping exports into something a breeder can open.

Reads the long-format CSV that comes back from the genotyping service (one row
per well per marker, with a few header sections on top) and writes:

    grid    sample x marker table of calls, markers in panel order
    qc      call rate per marker and per DNA sample

Usage
    python kaspgrid.py grid RESULTS.csv --panel PANEL.csv --out GRID.csv
    python kaspgrid.py qc   RESULTS.csv --panel PANEL.csv --out PREFIX

See README.md for the file formats.
"""
import argparse
import csv
import sys
from pathlib import Path

import pandas as pd

__version__ = "1.4.2"

# Anything the service writes in the Call column that is not a genotype
NO_CALLS = {"", "?", "UNCALLABLE", "BAD", "MISSING", "OVER", "SHORT",
            "UNUSED", "DUPE", "NTC"}

# SubjectIDs that start with one of these are control wells, not plants
CONTROL_PREFIXES = ("RP_", "DP_", "F1_", "NTC")

# Markers below this call rate (plants only, controls left out) are failed
MIN_MARKER_CALL = 0.80

PANEL_COLUMNS = ["marker", "chr", "pos_bp", "cM", "allele_x", "allele_y",
                 "type", "note"]
DATA_COLUMNS = ["DaughterPlate", "MasterPlate", "MasterWell", "Call", "X", "Y",
                "SNPID", "SubjectID", "Norm", "DaughterWell"]


class InputError(Exception):
    """Something is wrong with a file the user gave us."""


# ---------------------------------------------------------------- reading ---

def read_export(path):
    """Split a service export into (header dict, data DataFrame).

    The export is several CSV blocks in one file. A block starts with a line
    holding just its name (SNPs, Data). Lines above the first block are
    key,value pairs.
    """
    header, blocks, current = {}, {}, None
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.reader(fh):
            cells = [c.strip() for c in row]
            if not any(cells):
                continue
            if len([c for c in cells if c]) == 1 and cells[0] in ("SNPs", "Data"):
                current = cells[0]
                blocks[current] = []
            elif current is None:
                header[cells[0]] = cells[1] if len(cells) > 1 else ""
            else:
                blocks[current].append(cells)

    if not blocks.get("Data"):
        raise InputError(f"{path}: no Data section, is this a service export?")

    cols, rows = blocks["Data"][0], blocks["Data"][1:]
    missing = [c for c in DATA_COLUMNS if c not in cols]
    if missing:
        raise InputError(f"{path}: Data section lacks {', '.join(missing)}")
    data = pd.DataFrame(rows, columns=cols)
    data["geno"] = data["Call"].map(clean_call)
    return header, data


def clean_call(call):
    """'G:A' -> 'A:G', no-call codes -> None. Alleles come out sorted."""
    call = call.strip().upper()
    if call in NO_CALLS:
        return None
    alleles = call.split(":")
    if len(alleles) != 2:
        raise InputError(f"unexpected call '{call}'")
    return ":".join(sorted(alleles))


def read_panel(path):
    """Panel CSV. Unplaced markers have chr and cM empty (NaN)."""
    panel = pd.read_csv(path, comment="#", dtype={"marker": str, "note": str})
    missing = [c for c in PANEL_COLUMNS if c not in panel.columns]
    if missing:
        raise InputError(f"{path}: panel file lacks {', '.join(missing)}")
    dup = panel.loc[panel["marker"].duplicated(), "marker"]
    if len(dup):
        raise InputError(f"{path}: marker listed twice: {', '.join(dup)}")
    return panel


def is_control(subject_id):
    return subject_id.upper().startswith(CONTROL_PREFIXES)


# ---------------------------------------------------------------- tables ---

def build_grid(data, panel):
    """One row per DNA well, one column per panel marker, cells 'A:G' or None.

    Controls sit in several wells under the same SubjectID, so the index is
    (MasterPlate, MasterWell, SubjectID) and not SubjectID alone.
    """
    unknown = sorted(set(data["SNPID"]) - set(panel["marker"]))
    if unknown:
        print(f"warning: {len(unknown)} marker(s) not on the panel, skipped: "
              f"{', '.join(unknown)}", file=sys.stderr)
        data = data[~data["SNPID"].isin(unknown)]

    keys = ["MasterPlate", "MasterWell", "SubjectID"]
    if data.duplicated(keys + ["SNPID"]).any():
        raise InputError("same well and marker appear twice in the export")

    grid = data.set_index(keys + ["SNPID"])["geno"].unstack("SNPID")
    order = [m for m in panel["marker"] if m in grid.columns]
    grid = grid[order]
    grid.columns.name = None
    # plate, then down the columns: A01, B01 ... H01, A02
    return grid.sort_index(key=lambda lv: lv.map(_well_key)
                           if lv.name == "MasterWell" else lv)


def _well_key(well):
    return int(well[1:]) * 100 + ord(well[0].upper())


def plants_only(grid):
    keep = [not is_control(s) for s in grid.index.get_level_values("SubjectID")]
    return grid[keep]


def marker_call_rates(grid):
    """Share of plants with a call, per marker."""
    return plants_only(grid).notna().mean(axis=0)


def sample_call_rates(grid):
    """Share of markers with a call, per well."""
    return grid.notna().mean(axis=1)


# -------------------------------------------------------------- commands ---

def cmd_grid(args):
    _, data = read_export(args.results)
    grid = build_grid(data, read_panel(args.panel))
    grid.to_csv(args.out, na_rep="-")
    print(f"{args.out}: {grid.shape[0]} wells x {grid.shape[1]} markers")


def cmd_qc(args):
    _, data = read_export(args.results)
    panel = read_panel(args.panel)
    grid = build_grid(data, panel)

    markers = marker_call_rates(grid).rename("call_rate").to_frame()
    markers["status"] = ["ok" if r >= MIN_MARKER_CALL else "FAILED"
                         for r in markers["call_rate"]]
    markers.index.name = "marker"
    samples = sample_call_rates(grid).rename("call_rate").to_frame()

    m_out, s_out = Path(f"{args.out}_markers.csv"), Path(f"{args.out}_samples.csv")
    markers.round(3).to_csv(m_out)
    samples.round(3).to_csv(s_out)
    n_bad = (markers["status"] == "FAILED").sum()
    print(f"{m_out}: {len(markers)} markers, {n_bad} failed")
    print(f"{s_out}: {len(samples)} wells")


def build_parser():
    p = argparse.ArgumentParser(prog="kaspgrid", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(dest="command", required=True)

    g = sub.add_parser("grid", help="sample x marker table")
    g.add_argument("results")
    g.add_argument("--panel", required=True)
    g.add_argument("--out", required=True, help="CSV to write")
    g.set_defaults(func=cmd_grid)

    q = sub.add_parser("qc", help="call rates per marker and per sample")
    q.add_argument("results")
    q.add_argument("--panel", required=True)
    q.add_argument("--out", required=True, help="prefix for the two CSVs")
    q.set_defaults(func=cmd_qc)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except (InputError, FileNotFoundError) as err:
        print(f"kaspgrid: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
