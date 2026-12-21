#!/usr/bin/env python3
"""
kaspgrid - turn KASP genotyping exports into something a breeder can open.

Reads the long-format CSV that comes back from the genotyping service (one row
per well per marker, with a few header sections on top) and writes:

    grid    sample x marker table of calls, markers in panel order
    qc      call rate per marker and per DNA sample
    mabc    backcross selection workbook: picks, all plants, picture, markers

Usage
    python kaspgrid.py grid RESULTS.csv --panel PANEL.csv --out GRID.csv
    python kaspgrid.py qc   RESULTS.csv --panel PANEL.csv --out PREFIX
    python kaspgrid.py mabc RESULTS.csv --panel PANEL.csv --config PROJECT.toml
                            --plants GREENHOUSE.xlsx --out WORKBOOK.xlsx

See README.md for the file formats.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

import pandas as pd

__version__ = "1.5.0"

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


# ---------------------------------------------------------- mabc: inputs ---

# What a project config has to hold, and of which type
CONFIG_KEYS = {
    "parents": {"recurrent": str, "donor": str},
    "targets": {"name": str, "left_flank": str, "peak": str,
                "right_flank": str},
    "cutoffs": {"min_marker_call_pct": float, "offtype_donor_calls": int,
                "max_missing_pct": float, "min_recurrent_pct": float},
    "picks": {"number": int, "max_per_mother": int},
}
PLANT_COLUMNS = ["Plant", "Tray", "Cell", "DNA plate", "DNA well", "Status",
                 "Note"]

# A plant's genotype at a marker, seen from the parents
REC, HET, DON, MISS = "R", "H", "D", "-"
# Share of recurrent genome at a marker; an interval is the mean of its ends
REC_SHARE = {REC: 1.0, HET: 0.5, DON: 0.0}

STATUSES = ["Candidate", "Re-run", "No target", "Off-type", "Dead"]


def warn(text):
    print(f"warning: {text}", file=sys.stderr)


def read_config(path):
    """Project TOML -> dict. Missing, misspelt or mistyped keys are errors."""
    import tomllib
    with open(path, "rb") as fh:
        try:
            cfg = tomllib.load(fh)
        except (tomllib.TOMLDecodeError, UnicodeDecodeError) as err:
            raise InputError(f"{path}: {err}") from None

    def check(table, keys, where):
        if not isinstance(table, dict):
            raise InputError(f"{path}: {where} should be a section")
        for key in keys.keys() - table.keys():
            raise InputError(f"{path}: {where} lacks '{key}'")
        for key in table.keys() - keys.keys():
            raise InputError(f"{path}: {where} has unknown setting '{key}'")
        for key, kind in keys.items():
            value = table[key]
            if kind is str:
                good = isinstance(value, str) and value.strip()
            elif kind in (int, float):
                good = (isinstance(value, (int, kind))
                        and not isinstance(value, bool) and value >= 0
                        and (value <= 100 or not key.endswith("_pct")))
            else:
                good = isinstance(value, kind)
            if not good:
                raise InputError(f"{path}: {where}: bad value for '{key}': "
                                 f"{value!r}")

    check(cfg, {"project": str, "parents": dict, "targets": list,
                "cutoffs": dict, "picks": dict}, "config")
    for section in ("parents", "cutoffs", "picks"):
        check(cfg[section], CONFIG_KEYS[section], f"[{section}]")
    if not cfg["targets"]:
        raise InputError(f"{path}: no [[targets]]")
    for target in cfg["targets"]:
        check(target, CONFIG_KEYS["targets"], "[[targets]]")
    names = [t["name"] for t in cfg["targets"]]
    if len(set(names)) < len(names):
        raise InputError(f"{path}: two [[targets]] with the same name")
    if cfg["cutoffs"]["offtype_donor_calls"] < 1:
        raise InputError(f"{path}: offtype_donor_calls must be 1 or more")
    return cfg


def read_plants(path):
    """Greenhouse list -> (DataFrame indexed by plant, name of mother column).

    The header is the row that starts with 'Plant'; anything above it is a
    title. The mother column is the one whose name ends in 'mother'.
    """
    import openpyxl
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except FileNotFoundError:
        raise
    except Exception as err:
        raise InputError(f"{path}: can't open as .xlsx ({err})") from None
    rows = [["" if v is None else str(v).strip() for v in row]
            for row in book.worksheets[0].iter_rows(values_only=True)]
    start = next((i for i, row in enumerate(rows) if row[0] == "Plant"), None)
    if start is None:
        raise InputError(f"{path}: no header row starting with 'Plant'")
    plants = pd.DataFrame(rows[start + 1:], columns=rows[start])
    plants = plants[plants["Plant"] != ""]

    missing = [c for c in PLANT_COLUMNS if c not in plants.columns]
    if missing:
        raise InputError(f"{path}: greenhouse list lacks {', '.join(missing)}")
    mother = [c for c in plants.columns if c.lower().endswith("mother")]
    if len(mother) != 1:
        raise InputError(f"{path}: need one column ending in 'mother', "
                         f"found {len(mother)}")
    plants = plants[["Plant", mother[0], *PLANT_COLUMNS[1:]]]

    dup = plants.loc[plants["Plant"].duplicated(), "Plant"]
    if len(dup):
        raise InputError(f"{path}: plant listed twice: {', '.join(dup)}")
    orphans = plants.loc[plants[mother[0]] == "", "Plant"]
    if len(orphans):
        raise InputError(f"{path}: no mother for {', '.join(orphans)}")
    odd = plants.loc[~plants["Status"].str.lower().isin(["ok", "dead"]), "Plant"]
    if len(odd):
        raise InputError(f"{path}: status is neither OK nor Dead for "
                         f"{', '.join(odd)}")
    return plants.set_index("Plant"), mother[0]


def match_plants(grid, plants):
    """Genotypes of the greenhouse plants, in list order, plates checked."""
    geno = plants_only(grid).reset_index()
    name = geno["SubjectID"]
    if name.duplicated().any():
        raise InputError("plant in more than one DNA well: "
                         + ", ".join(name[name.duplicated()].unique()))
    extra = sorted(set(name) - set(plants.index))
    if extra:
        raise InputError("in the export but not on the greenhouse list: "
                         + ", ".join(extra))
    geno = geno.set_index("SubjectID")
    moved = [p for p in geno.index
             if (geno.at[p, "MasterPlate"], _well_key(geno.at[p, "MasterWell"]))
             != (plants.at[p, "DNA plate"], _well_key(plants.at[p, "DNA well"]))]
    if moved:
        raise InputError("DNA well differs between export and greenhouse "
                         "list: " + ", ".join(moved))
    absent = [p for p in plants.index if p not in geno.index]
    if absent:
        warn(f"on the greenhouse list but not in the export: "
             f"{', '.join(absent)}")
    return geno.drop(columns=["MasterPlate", "MasterWell"]).reindex(plants.index)


# --------------------------------------------------------- mabc: scoring ---

def _chr_label(value):
    """Chromosome as text. Blanks on the panel make pandas read 4 as 4.0."""
    if pd.isna(value):
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


def _chr_key(label):
    """Sorts 2 before 10, with or without a prefix such as Cp."""
    return [(0, int(s), "") if s.isdigit() else (1, 0, s)
            for s in re.split(r"(\d+)", label) if s]


def parent_calls(grid, prefix, name):
    """The calls one parent gave at each marker, as a list per marker."""
    wells = [s for s in grid.index.get_level_values("SubjectID")
             if s.upper().startswith(prefix)]
    other = sorted({s for s in wells if s.upper() != f"{prefix}{name}".upper()})
    if other:
        raise InputError(f"config says {prefix}{name}, export has "
                         f"{', '.join(other)}")
    if not wells:
        raise InputError(f"no {prefix}{name} wells in the export")
    rows = grid[grid.index.get_level_values("SubjectID").isin(wells)]
    return {m: list(rows[m].dropna()) for m in rows.columns}, len(wells)


def _clean_homozygote(calls):
    """The genotype if all called wells agree on one homozygote, else None."""
    if len(set(calls)) != 1:
        return None
    a, b = calls[0].split(":")
    return calls[0] if a == b else None


def judge_markers(grid, panel, cfg):
    """One row per panel marker: parents, call rate, used or not, why not."""
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    rp_calls, rp_wells = parent_calls(grid, "RP_", rp)
    dp_calls, dp_wells = parent_calls(grid, "DP_", dp)
    rates = marker_call_rates(grid)
    floor = cfg["cutoffs"]["min_marker_call_pct"]
    roles = {}
    for t in cfg["targets"]:
        roles[t["peak"]] = f"{t['name']} peak"
        roles[t["left_flank"]] = f"{t['name']} left flank"
        roles[t["right_flank"]] = f"{t['name']} right flank"

    rows = []
    for p in panel.itertuples():
        chrom = _chr_label(p.chr)
        r, d = rp_calls.get(p.marker, []), dp_calls.get(p.marker, [])
        r_geno, d_geno = _clean_homozygote(r), _clean_homozygote(d)
        why = []
        if not chrom or pd.isna(p.cM):
            why.append("not on the map")
        if p.marker not in rates.index:
            why.append("not in the export")
        else:
            if rates[p.marker] < floor / 100:
                why.append(f"call rate under {floor:g}%")
            for name, calls, geno in ((rp, r, r_geno), (dp, d, d_geno)):
                if not calls:
                    why.append(f"{name} did not call")
                elif not geno:
                    why.append(f"{name} not a clean homozygote")
            if r_geno and r_geno == d_geno:
                why.append("parents the same")
        rows.append({
            "marker": p.marker, "chr": chrom, "cM": p.cM, "type": p.type,
            "note": "" if pd.isna(p.note) else p.note,
            "role": roles.get(p.marker, ""),
            "rp_call": " / ".join(sorted(set(r))) or MISS,
            "rp_wells": f"{len(r)} of {rp_wells}",
            "dp_call": " / ".join(sorted(set(d))) or MISS,
            "dp_wells": f"{len(d)} of {dp_wells}",
            "rp_geno": r_geno, "dp_geno": d_geno,
            "call_rate": rates.get(p.marker), "used": not why,
            "why": "; ".join(why)})
    return pd.DataFrame(rows).set_index("marker")


def check_targets(markers, cfg):
    """Stop on a target we can't score. Returns warnings about flanks."""
    notes = []
    for t in cfg["targets"]:
        for key in ("left_flank", "peak", "right_flank"):
            if t[key] not in markers.index:
                raise InputError(f"{t['name']}: {t[key]} is not on the panel")
        left, peak, right = (markers.loc[t[k]] for k in
                             ("left_flank", "peak", "right_flank"))
        if not (left["chr"] == peak["chr"] == right["chr"]
                and left["cM"] < peak["cM"] < right["cM"]):
            raise InputError(f"{t['name']}: the panel does not have the flanks "
                             "on either side of the peak")
        if not peak["used"]:
            raise InputError(f"{t['name']}: peak marker {t['peak']} can't be "
                             f"used: {peak['why']}")
        for flank in (left, right):
            if not flank["used"]:
                notes.append(f"{t['name']} flank {flank.name} can't be used "
                             f"({flank['why']}), shown as ? for every plant")
    return notes


def code_genotypes(geno, used):
    """Plants x used markers in R / H / D / -, columns in map order."""
    out = {}
    for m in used.itertuples():
        r, d = m.rp_geno, m.dp_geno
        het = ":".join(sorted([r.split(":")[0], d.split(":")[0]]))
        code = {r: REC, d: DON, het: HET}
        calls = geno[m.Index]
        odd = sorted(set(calls.dropna()) - set(code))
        if odd:
            raise InputError(f"{m.Index}: plants called {', '.join(odd)}, "
                             f"parents are {r} and {d}")
        out[m.Index] = calls.map(code).fillna(MISS)
    return pd.DataFrame(out, index=geno.index)


def recurrent_pct(chroms):
    """Recurrent parent % by map length over [(cM, code), ...] lists."""
    recurrent = covered = 0.0
    for markers in chroms:
        called = [(cm, REC_SHARE[c]) for cm, c in markers if c != MISS]
        for (cm1, s1), (cm2, s2) in zip(called, called[1:]):
            covered += cm2 - cm1
            recurrent += (cm2 - cm1) * (s1 + s2) / 2
    # rounded so that equal plants tie whatever order the cM were added in
    return round(100 * recurrent / covered, 9) if covered else None


def donor_segment(markers, peak_cm):
    """cM of unbroken donor stretch around the peak, None if not carried.

    Ends halfway to the first recurrent marker, or at the last called marker
    when the stretch runs out to the end of the chromosome.
    """
    called = [(cm, c) for cm, c in markers if c != MISS]
    if not any(cm == peak_cm and c in (HET, DON) for cm, c in called):
        return None
    ends = []
    for side in ([x for x in reversed(called) if x[0] <= peak_cm],
                 [x for x in called if x[0] >= peak_cm]):
        end = peak_cm
        for cm, c in side:
            if c == REC:
                end = (end + cm) / 2
                break
            end = cm
        ends.append(end)
    return ends[1] - ends[0]


def score_plants(codes, plants, used, cfg):
    """Status, flanks, percentages and segments, one row per plant."""
    cut = cfg["cutoffs"]
    chroms = {c: list(g.index) for c, g in used.groupby("chr", sort=False)}
    carriers = {used.at[t["peak"], "chr"] for t in cfg["targets"]}

    rows = []
    for plant, raw in codes.iterrows():
        n_donor = int((raw == DON).sum())
        off_type = n_donor >= cut["offtype_donor_calls"]
        # One or two donor homozygotes are bad calls: no-calls from here on
        code = raw if off_type else raw.where(raw != DON, MISS)
        n_miss = int((code == MISS).sum())
        by_chr = {c: [(used.at[m, "cM"], code[m]) for m in ms]
                  for c, ms in chroms.items()}
        peaks = [code[t["peak"]] for t in cfg["targets"]]
        flanks = [code.get(t[k], MISS) for t in cfg["targets"]
                  for k in ("left_flank", "right_flank")]

        too_many = 100 * n_miss > cut["max_missing_pct"] * len(code)
        dead = plants.at[plant, "Status"].lower() == "dead"
        lost = [t["name"] for t, c in zip(cfg["targets"], peaks) if c == REC]
        blank = [t["name"] for t, c in zip(cfg["targets"], peaks) if c == MISS]
        if dead:
            status, why = "Dead", ""
        elif off_type:
            status, why = "Off-type", f"{n_donor} homozygous donor calls"
        elif lost:
            status, why = "No target", ", ".join(f"no {q}" for q in lost)
        elif blank or too_many:
            status = "Re-run"
            why = "; ".join([f"{q} no call" for q in blank]
                            + ["too many missing"] * too_many)
        else:
            status, why = "Candidate", ""

        rows.append({
            "plant": plant, "status": status, "why": why,
            "peaks": peaks, "flanks": flanks, "clean": flanks.count(REC),
            "segments": [donor_segment(by_chr[used.at[t["peak"], "chr"]],
                                       used.at[t["peak"], "cM"])
                         for t in cfg["targets"]],
            "rp_all": recurrent_pct(by_chr.values()),
            "rp_carrier": recurrent_pct(v for c, v in by_chr.items()
                                        if c in carriers),
            "rp_rest": recurrent_pct(v for c, v in by_chr.items()
                                     if c not in carriers),
            "other_chr": ", ".join(c for c, v in by_chr.items()
                                   if c not in carriers
                                   and any(x in (HET, DON) for _, x in v)),
            "n_donor": n_donor, "missing": 100 * n_miss / len(code)})
    return pd.DataFrame(rows).set_index("plant")


def rank_and_pick(table, mothers, cfg):
    """Add 'rank' (candidates), 'pick' (1..n) and 'passed' (why not picked).

    Plants equal on clean flanks and recurrent parent % stay in list order.
    """
    cand = table[table["status"] == "Candidate"].sort_values(
        ["clean", "rp_all"], ascending=False, kind="stable")
    rank, pick, passed, per_mother = {}, {}, {}, {}
    floor = cfg["cutoffs"]["min_recurrent_pct"]
    for i, (plant, row) in enumerate(cand.iterrows(), start=1):
        rank[plant] = i
        mother = mothers[plant]
        if not row["rp_all"] >= floor:
            passed[plant] = f"under {floor:g}% recurrent"
        elif len(pick) >= cfg["picks"]["number"]:
            passed[plant] = "ranked below the last pick"
        elif per_mother.get(mother, 0) >= cfg["picks"]["max_per_mother"]:
            passed[plant] = (f"already {cfg['picks']['max_per_mother']} "
                             f"from {mother}")
        else:
            pick[plant] = len(pick) + 1
            per_mother[mother] = per_mother.get(mother, 0) + 1
    for name, values in (("rank", rank), ("pick", pick), ("passed", passed)):
        table[name] = pd.Series({p: values.get(p) for p in table.index},
                                dtype=object)
    return table


# -------------------------------------------------------- mabc: workbook ---

FILLS = {REC: "8CC98A", HET: "FFE066", DON: "E0463C", MISS: "D0D0D0"}
CODE_NAMES = {REC: "recurrent", HET: "het", DON: "donor homozygous",
              MISS: "no call"}
FLANK_WORDS = {REC: "clean", HET: "het", DON: "donor", MISS: "?"}
HEAD_FILL, PEAK_FILL, FLANK_FILL = "DCE6DD", "2F5D50", "A9C7BC"


def write_workbook(path, cfg, header, plants, mother_col, markers, used,
                   codes, table, notes):
    import openpyxl
    book = openpyxl.Workbook()
    book.remove(book.active)
    listed = plants.join(table)
    _sheet_picks(book.create_sheet("Picks"), cfg, header, listed, mother_col,
                 used, notes)
    _sheet_all(book.create_sheet("All plants"), cfg, listed, mother_col, used)
    _sheet_picture(book.create_sheet("Picture"), cfg, listed, used, codes)
    _sheet_markers(book.create_sheet("Markers"), cfg, markers)
    book.save(path)


def _put(ws, row, col, value, fill=None, bold=False, size=11, color="000000",
         align="center", wrap=False, rotate=0, fmt=None, edge=True):
    """Write one formatted cell."""
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    cell = ws.cell(row, col, None if value is None or value == ""
                   or pd.isna(value) else value)
    cell.font = Font(name="Calibri", size=size, bold=bold, color=color)
    cell.alignment = Alignment(horizontal=align, vertical="center",
                               wrap_text=wrap, text_rotation=rotate)
    if fill:
        cell.fill = PatternFill("solid", start_color=fill)
    if edge:
        side = Side(style="thin", color="BFBFBF")
        cell.border = Border(left=side, right=side, top=side, bottom=side)
    if fmt:
        cell.number_format = fmt
    return cell


def _widths(ws, widths):
    from openpyxl.utils import get_column_letter
    for i, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width


def _landscape(ws, pages_tall):
    """Letter, landscape, one page wide. pages_tall 0 = as many as it takes."""
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, pages_tall
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = 0.4
    ws.page_margins.bottom = 0.75
    ws.print_options.horizontalCentered = True
    ws.oddFooter.left.text = "&A"
    ws.oddFooter.right.text = "Page &P of &N"


def _carrier_names(cfg, used):
    chroms = dict.fromkeys(used.at[t["peak"], "chr"] for t in cfg["targets"])
    return _chr_title(", ".join(chroms))


def _chr_title(label):
    """'Chr 4', but just 'Cp04' when the name is more than a number."""
    return f"Chr {label}" if label[0].isdigit() else label


def _sheet_picks(ws, cfg, header, listed, mother_col, used, notes):
    """The clipboard page: the picks in rank order on one landscape page."""
    picks = listed[listed["pick"].notna()].sort_values("pick")
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    carriers = _carrier_names(cfg, used)

    # with 20 chromosomes the donor list gets long: wider column, taller rows
    longest = max((len(x) for x in picks["other_chr"]), default=0)
    donor_wide = min(28, max(11, longest * 0.6))

    # (group heading, column heading, width)
    cols = [("", "Pick", 6), ("", "Plant", 17), ("", mother_col, 14),
            ("", "Tray", 7), ("", "Cell", 7)]
    for t in cfg["targets"]:
        cols += [(t["name"], f"Left flank {t['left_flank']}", 11.5),
                 (t["name"], f"Right flank {t['right_flank']}", 11.5),
                 (t["name"], "Donor segment cM", 11)]
    cols += [("", "Clean flanks", 8),
             (f"{rp} %", "All chr", 8),
             (f"{rp} %", carriers, 8), (f"{rp} %", "Other chr", 8),
             ("", "Other chr with donor", donor_wide),
             ("", "Greenhouse note", 17)]
    _widths(ws, [c[2] for c in cols])
    last = len(cols)

    _put(ws, 1, 1, f"{cfg['project']} picks, {dp} into {rp}", bold=True,
         size=18, align="left", edge=False)
    counts = listed["status"].value_counts()
    _put(ws, 2, 1, f"{len(picks)} of {counts.get('Candidate', 0)} candidates, "
         f"{len(listed)} plants. Ranked by clean flanks, then {rp} % over all "
         f"chromosomes. At most {cfg['picks']['max_per_mother']} per mother, "
         f"none under {cfg['cutoffs']['min_recurrent_pct']:g}%.",
         align="left", edge=False)
    ws.row_dimensions[1].height, ws.row_dimensions[2].height = 27, 20

    for c, (group, title, _) in enumerate(cols, start=1):
        _put(ws, 3, c, group or title, HEAD_FILL, bold=True, wrap=True)
        _put(ws, 4, c, title if group else None, HEAD_FILL, wrap=True, size=10)
    c = 1
    while c <= last:
        group = cols[c - 1][0]
        wide = sum(x[0] == group for x in cols) if group else 1
        ws.merge_cells(start_row=3, end_row=3 if group else 4,
                       start_column=c, end_column=c + wide - 1)
        c += wide
    ws.row_dimensions[3].height, ws.row_dimensions[4].height = 19, 34

    row = 4
    for plant, p in picks.iterrows():
        row += 1
        donor_lines = 1 + int(len(p["other_chr"]) * 1.15 / donor_wide)
        ws.row_dimensions[row].height = max(33, 17 * donor_lines)
        values = [int(p["pick"]), plant, p[mother_col], p["Tray"], p["Cell"]]
        for c, value in enumerate(values, start=1):
            _put(ws, row, c, value, bold=c != 3, size=12 if c == 3 else 14)
        c = len(values) + 1
        for i, segment in enumerate(p["segments"]):
            for flank in p["flanks"][2 * i:2 * i + 2]:
                _put(ws, row, c, FLANK_WORDS[flank], FILLS[flank], size=12)
                c += 1
            _put(ws, row, c, segment, size=12, fmt="0.0")
            c += 1
        _put(ws, row, c, int(p["clean"]), size=12)
        _put(ws, row, c + 1, p["rp_all"], bold=True, size=12, fmt="0.0")
        _put(ws, row, c + 2, p["rp_carrier"], size=12, fmt="0.0")
        _put(ws, row, c + 3, p["rp_rest"], size=12, fmt="0.0")
        _put(ws, row, c + 4, p["other_chr"] or "none", size=12, wrap=True)
        _put(ws, row, c + 5, p["Note"], size=11, wrap=True)

    lines = []
    if len(picks) < cfg["picks"]["number"]:
        lines.append(f"Only {len(picks)} plants qualify, "
                     f"{cfg['picks']['number']} were asked for.")
    above = listed[listed["passed"].notna()
                   & (listed["passed"] != "ranked below the last pick")]
    above = above[above["rank"] < (picks["rank"].max() if len(picks) else 0)]
    if len(above):
        reasons = [f"{why}: " + ", ".join(
                       f"{plant} (rank {p['rank']})" for plant, p in g.iterrows())
                   for why, g in above.sort_values("rank").groupby(
                       "passed", sort=False)]
        lines.append("Skipped on the way down: " + "; ".join(reasons) + ".")
    lines += [f"Note: {n}." for n in notes]
    lines.append("Flanks: clean = homozygous recurrent, het = still carries "
                 "donor, ? = did not call. Genotypes: order "
                 f"{header.get('Order number', '?')}, reported "
                 f"{header.get('Date reported', '?')}.")
    for i, line in enumerate(lines, start=row + 1):
        _put(ws, i, 1, line, align="left", wrap=True, size=10, edge=False)
        ws.merge_cells(start_row=i, end_row=i, start_column=1, end_column=last)
        chars = sum(c[2] for c in cols) * 1.05
        ws.row_dimensions[i].height = 15 * (1 + int(len(line) / chars)) + 3

    ws.freeze_panes = "C5"
    _landscape(ws, pages_tall=1)
    ws.print_area = f"A1:{ws.cell(row + len(lines), last).coordinate}"


def _sheet_all(ws, cfg, listed, mother_col, used):
    """Every plant, one header row, ready for the filter."""
    rp = cfg["parents"]["recurrent"]
    carriers = _carrier_names(cfg, used)
    cols = [("Plant", 14), (mother_col, 13), ("Tray", 6), ("Cell", 6),
            ("Status", 11), ("Why", 32), ("Rank", 7), ("Pick", 7),
            ("Not picked because", 26)]
    for t in cfg["targets"]:
        cols += [(f"{t['name']} peak", 10), (f"{t['name']} left flank", 10),
                 (f"{t['name']} right flank", 10),
                 (f"{t['name']} donor segment cM", 11)]
    cols += [("Clean flanks", 8), (f"{rp} % All chr", 9),
             (f"{rp} % {carriers}", 9), (f"{rp} % Other chr", 9),
             ("Other chr with donor", 13), ("Missing %", 9),
             ("Donor homozygous calls", 12), ("DNA plate", 13),
             ("DNA well", 8), ("Greenhouse note", 24)]
    _widths(ws, [w for _, w in cols])
    for c, (title, _) in enumerate(cols, start=1):
        _put(ws, 1, c, title, HEAD_FILL, bold=True, wrap=True)
    ws.row_dimensions[1].height = 62

    peak_words = {REC: "recurrent", HET: "het", DON: "donor", MISS: "?"}
    shade = {"Candidate": "DDF0DC", "Re-run": "FFF2B3", "No target": None,
             "Off-type": "F6C9C5", "Dead": "D0D0D0"}
    for r, (plant, p) in enumerate(listed.iterrows(), start=2):
        values = [plant, p[mother_col], p["Tray"], p["Cell"], p["status"],
                  p["why"], p["rank"], p["pick"], p["passed"]]
        for i, t in enumerate(cfg["targets"]):
            values += [peak_words[p["peaks"][i]],
                       FLANK_WORDS[p["flanks"][2 * i]],
                       FLANK_WORDS[p["flanks"][2 * i + 1]], p["segments"][i]]
        values += [p["clean"], p["rp_all"], p["rp_carrier"], p["rp_rest"],
                   p["other_chr"] or "none", p["missing"], p["n_donor"],
                   p["DNA plate"], p["DNA well"], p["Note"]]
        for c, ((title, _), value) in enumerate(zip(cols, values), start=1):
            left = title in ("Why", "Not picked because", "Greenhouse note")
            decimals = "%" in title or title.endswith("cM")
            _put(ws, r, c, value, shade[p["status"]] if title == "Status"
                 else None, bold=title == "Plant" and pd.notna(p["pick"]),
                 align="left" if left else "center",
                 fmt="0.0" if decimals else None)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    ws.print_title_rows = "1:1"
    _landscape(ws, pages_tall=0)


def _sheet_picture(ws, cfg, listed, used, codes):
    """Graphical genotype, candidates x used markers in map order."""
    from openpyxl.styles import Border, Side
    cand = listed[listed["status"] == "Candidate"].sort_values("rank")
    left = [("Rank", 6), ("Pick", 6), ("Plant", 14), ("All chr %", 8)]
    first, last = 6, len(cand) + 5          # rows of the body
    widths = [w for _, w in left]

    _put(ws, 1, 1, f"{cfg['project']} candidates, best at the top", bold=True,
         size=14, align="left", edge=False)
    for c, (title, _) in enumerate(left, start=1):
        for row in range(2, 6):
            _put(ws, row, c, title if row == 2 else None, HEAD_FILL, bold=True,
                 wrap=True)
        ws.merge_cells(start_row=2, end_row=5, start_column=c, end_column=c)
    for r, (plant, p) in enumerate(cand.iterrows(), start=first):
        picked = pd.notna(p["pick"])
        for c, value in enumerate([p["rank"], p["pick"], plant, p["rp_all"]],
                                  start=1):
            _put(ws, r, c, value, bold=picked, fmt="0.0" if c == 4 else None)

    thick, thin = Side(style="medium"), Side(style="thin", color="FFFFFF")
    col, spots = len(left), []
    for chrom, group in used.groupby("chr", sort=False):
        widths.append(1.2)                  # gap before each chromosome
        col += 1
        start = col + 1
        for m in group.itertuples():
            col += 1
            spots.append(col)
            widths.append(3)
            peak, flank = m.role.endswith(" peak"), m.role.endswith(" flank")
            fill = PEAK_FILL if peak else FLANK_FILL if flank else None
            ink = "FFFFFF" if peak else "000000"
            role = m.role if peak else "flank" if flank else None
            _put(ws, 2, col, _chr_title(chrom) if col == start else None,
                 HEAD_FILL, bold=True)
            for row, value, fmt in ((3, role, None), (4, m.Index, None),
                                    (5, m.cM, "0.0")):
                _put(ws, row, col, value, fill, rotate=90, size=10, color=ink,
                     bold=peak, fmt=fmt, edge=row > 3 or bool(role))
            for r, plant in enumerate(cand.index, start=first):
                code = codes.at[plant, m.Index]
                cell = _put(ws, r, col, code, FILLS[code], size=8,
                            color="FFFFFF" if code == DON else "6B6B6B",
                            bold=code == DON)
                cell.border = Border(
                    left=thick if peak else thin, right=thick if peak else thin,
                    bottom=thick if peak and r == last else thin, top=thin)
        if col > start:
            ws.merge_cells(start_row=2, end_row=2, start_column=start,
                           end_column=col)
    _widths(ws, widths)

    # colour key on the title row, each swatch followed by its name
    for i, (code, name) in enumerate(CODE_NAMES.items()):
        at = spots[8 + 7 * i] if len(spots) > 29 else len(left) + 9 + 8 * i
        _put(ws, 1, at, code, FILLS[code], size=8, bold=True,
             color="FFFFFF" if code == DON else "6B6B6B")
        _put(ws, 1, at + 1, name, align="left", size=10, edge=False)
    for row, height in ((1, 22), (2, 18), (3, 62), (4, 74), (5, 34)):
        ws.row_dimensions[row].height = height
    ws.freeze_panes = ws.cell(first, len(left) + 1)
    ws.print_title_rows = "1:5"
    _landscape(ws, pages_tall=0)


def _sheet_markers(ws, cfg, markers):
    """The whole panel in panel order: parents, call rate, used or why not."""
    rp, dp = cfg["parents"]["recurrent"], cfg["parents"]["donor"]
    cols = [("Marker", 14), ("Chr", 7), ("cM", 8), ("Type", 12),
            ("Target", 18), (f"{rp} call", 11), (f"{rp} wells called", 10),
            (f"{dp} call", 11), (f"{dp} wells called", 10),
            ("Call rate %", 9), ("Used", 7), ("Why not", 42),
            ("Panel note", 30)]
    _widths(ws, [w for _, w in cols])
    for c, (title, _) in enumerate(cols, start=1):
        _put(ws, 1, c, title, HEAD_FILL, bold=True, wrap=True)
    ws.row_dimensions[1].height = 34
    for r, m in enumerate(markers.itertuples(), start=2):
        chrom = int(m.chr) if m.chr.isdigit() else m.chr
        rate = None if pd.isna(m.call_rate) else 100 * m.call_rate
        values = [m.Index, chrom, m.cM, m.type, m.role, m.rp_call, m.rp_wells,
                  m.dp_call, m.dp_wells, rate, "yes" if m.used else "no",
                  m.why, m.note]
        for c, value in enumerate(values, start=1):
            _put(ws, r, c, value, None if m.used else "EDEDED",
                 align="left" if c > 11 else "center",
                 bold=c == 1 and bool(m.role),
                 fmt="0.0" if c in (3, 10) else None)
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    ws.print_title_rows = "1:1"
    _landscape(ws, pages_tall=0)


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


def cmd_mabc(args):
    cfg = read_config(args.config)
    header, data = read_export(args.results)
    panel = read_panel(args.panel)
    plants, mother_col = read_plants(args.plants)
    if Path(args.out).suffix.lower() != ".xlsx":
        raise InputError(f"{args.out}: the workbook has to end in .xlsx")
    order_ref = header.get("Customer reference", "")
    if order_ref and order_ref != cfg["project"]:
        warn(f"config is for {cfg['project']}, export is for {order_ref}")

    grid = build_grid(data, panel)
    markers = judge_markers(grid, panel, cfg)
    notes = check_targets(markers, cfg)
    for note in notes:
        warn(note)
    used = markers[markers["used"]].sort_values("cM", kind="stable")
    used = used.sort_values("chr", kind="stable",
                            key=lambda col: col.map(_chr_key))
    codes = code_genotypes(match_plants(grid, plants), used)
    table = score_plants(codes, plants, used, cfg)
    table = rank_and_pick(table, plants[mother_col], cfg)

    try:
        write_workbook(args.out, cfg, header, plants, mother_col, markers,
                       used, codes, table, notes)
    except PermissionError:
        raise InputError(f"{args.out}: can't write, is it open in Excel?") \
            from None
    counts = table["status"].value_counts()
    print(f"{args.out}: {len(table)} plants, {len(used)} of {len(markers)} "
          "markers used")
    print("  " + ", ".join(f"{s} {counts.get(s, 0)}" for s in STATUSES))
    n_pick = table["pick"].notna().sum()
    print(f"  {n_pick} picked")
    if n_pick < cfg["picks"]["number"]:
        warn(f"asked for {cfg['picks']['number']} picks, only {n_pick} plants "
             "qualify")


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

    m = sub.add_parser("mabc", help="backcross selection workbook")
    m.add_argument("results")
    m.add_argument("--panel", required=True)
    m.add_argument("--config", required=True, help="project settings (TOML)")
    m.add_argument("--plants", required=True,
                   help="greenhouse list (.xlsx): mothers, trays, what's dead")
    m.add_argument("--out", required=True, help="workbook to write (.xlsx)")
    m.set_defaults(func=cmd_mabc)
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
