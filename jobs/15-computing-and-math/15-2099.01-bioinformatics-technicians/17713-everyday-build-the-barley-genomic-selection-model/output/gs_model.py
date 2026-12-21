"""
Genomic selection for the preliminary yield trial (PYT)
=======================================================

HOW TO RUN
  1. Install Python 3.10 or newer, then once only, at a command prompt:
         pip install numpy pandas openpyxl
  2. Put this script in the same folder as the data files.
  3. Check the SETTINGS below. For a new year change SELECTION_YEAR and the file names.
  4. Close last run's workbook if it is open in Excel, then in that folder run:
         python gs_model.py
     It takes under a minute. It prints what it did and writes the workbook.
     A line starting "CHECK" is something to look at. "STOPPED" means nothing was written.

FOR A NEW YEAR
  - Trial workbook: add one sheet per harvest, named with the year (2027), with the same
    column headings. Add the newly trialled lines to the Lines sheet. Any new plot code
    goes on the Codes sheet with Yes or No under "Use yield and protein?".
  - Heading can be a date or a day of year.
  - TRAINING_VCFS must hold the DNA of every line that has been in the trials. In June 2027
    that means last year's plates as well as the older file:
         TRAINING_VCFS = ["training_lines_2022-2024_crosses.vcf.gz",
                          "candidates_2025_crosses.vcf.gz"]
    Lines in those files that were never trialled, and plate controls, are ignored.

WHAT IT DOES (GS_house_rules.docx, P. Campbell, 12 June 2025)
  Markers    Those in every file. Samples over the missing limit go first, then markers.
  Field      Plots coded "No" lose yield and protein; heading is kept on every plot.
             Line means are adjusted for site-year, rep and block (all fixed) and put on
             the scale of the average plot in the trials.
  Model      GBLUP, one trait at a time. Each line counts in proportion to its plots.
             Variances by REML.
  Check      Leaves out one whole cross at a time and predicts it from the rest.
  Decision   In index order: Late, Short seed, Cross full, PYT. After the last slot is
             filled, lines that pass heading and seed are Hold.
"""

# ------------------------------------------------------------------ SETTINGS
SELECTION_YEAR = 2026        # the latest harvest, and the fall the trial is planted

DATA_FOLDER    = ""          # "" = the folder this script is in
TRIALS_FILE    = "yield_trials_2024-2026.xlsx"
TRAINING_VCFS  = ["training_lines_2022-2024_crosses.vcf.gz"]
CANDIDATE_VCF  = "candidates_2025_crosses.vcf.gz"
CANDIDATE_FILE = "candidates_2026.xlsx"
OUTPUT_FILE    = f"GS{SELECTION_YEAR}_predictions.xlsx"
SIGNED         = ""          # name and date for the top of the workbook, if wanted

MAX_SAMPLE_MISSING = 0.20    # drop samples with more than this share of missing calls
MAX_MARKER_MISSING = 0.20    # then drop markers with more than this
MIN_ALLELE_FREQ    = 0.05    # and markers with a minor allele frequency below this

YIELD_WEIGHT   = 2           # index = 2 x standardized yield - 1 x standardized protein
PROTEIN_WEIGHT = -1
TRIAL_SLOTS    = 60
HEADING_CHECK  = "Avalon"
MAX_DAYS_LATER = 3.0         # predicted heading, days after the check's adjusted mean
MIN_SEED_G     = 3 * 2 * 105 # sites x reps x grams a plot = 630 g
MAX_PER_CROSS  = 10
# ---------------------------------------------------------------- END SETTINGS

import datetime as dt
import gzip
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

TRAITS = ["Yield", "Protein", "Heading"]
FOLDER = Path(DATA_FOLDER) if DATA_FOLDER else Path(__file__).resolve().parent


def stop(message):
    sys.exit(f"\nSTOPPED: {message}\nNo workbook was written.")


def check(message):
    print(f"CHECK  {message}")


def names(items, most=12):
    items = [str(i) for i in items]
    return ", ".join(items[:most]) + (f" and {len(items) - most} more" if len(items) > most else "")


def path_to(name):
    p = FOLDER / name
    if not p.exists():
        stop(f"cannot find {p}. Check the file names in SETTINGS.")
    return p


def find_column(df, start, where):
    """The column whose heading starts with `start`, whatever follows it."""
    hits = [c for c in df.columns if str(c).strip().lower().startswith(start.lower())]
    if not hits:
        stop(f"no column starting '{start}' in {where}.")
    return hits[0]


def tidy(series):
    """Text with stray spaces removed; blanks stay blank."""
    return series.map(lambda v: None if pd.isna(v) or not str(v).strip() else str(v).strip())


# ------------------------------------------------------------------ FIELD DATA
def day_of_year(value, year, where):
    if pd.isna(value):
        return np.nan
    if isinstance(value, (dt.datetime, dt.date)):
        if value.year != year:
            stop(f"heading date {value:%Y-%m-%d} is not in {year} ({where}).")
        return float(value.timetuple().tm_yday)
    try:
        return float(value)
    except (TypeError, ValueError):
        stop(f"cannot read heading '{value}' ({where}).")


def read_trials():
    book = pd.read_excel(path_to(TRIALS_FILE), sheet_name=None)
    for sheet in ("Lines", "Codes"):
        if sheet not in book:
            stop(f"no '{sheet}' sheet in {TRIALS_FILE}.")

    lines = book["Lines"].copy()
    lines["Line"], lines["Cross"] = tidy(lines["Line"]), tidy(lines["Cross"])
    lines = lines[lines["Line"].notna()]
    if lines["Line"].duplicated().any():
        stop(f"listed twice on the Lines sheet: {names(lines.Line[lines.Line.duplicated()])}.")
    lines = lines.set_index("Line")

    # The code list ends at the first blank row; notes follow it.
    codes = {}
    for code, answer in zip(tidy(book["Codes"].iloc[:, 0]), tidy(book["Codes"].iloc[:, 2])):
        if pd.isna(code):
            break
        if str(answer).lower() not in ("yes", "no"):
            stop(f"code {code} needs Yes or No on the Codes sheet.")
        codes[code.upper()] = answer.lower() == "yes"

    years = sorted(s for s in book if re.fullmatch(r"\d{4}", s.strip()))
    if not years or int(years[-1]) != SELECTION_YEAR:
        stop(f"SELECTION_YEAR is {SELECTION_YEAR} but the harvest sheets are {names(years)}.")

    parts = []
    for sheet in years:
        raw, where = book[sheet], f"sheet {sheet}"
        raw = raw[raw[find_column(raw, "Line", where)].notna()]
        d = pd.DataFrame({k: raw[find_column(raw, k, where)]
                          for k in ("Year", "Loc", "Rep", "Block", "Plot", "Line", "Yield", "Protein", "Code")})
        d["Heading"] = [day_of_year(v, int(sheet), f"{where}, plot {p}")
                        for v, p in zip(raw[find_column(raw, "Heading", where)], d.Plot)]
        for c in ("Yield", "Protein"):
            d[c] = pd.to_numeric(d[c], errors="coerce")
        if (d.Year != int(sheet)).any():
            stop(f"a Year on sheet {sheet} is not {sheet}.")
        parts.append(d)
    plots = pd.concat(parts, ignore_index=True)
    plots["Line"], plots["Loc"], plots["Code"] = tidy(plots.Line), tidy(plots.Loc), tidy(plots.Code)

    if plots.duplicated(["Year", "Loc", "Plot"]).any():
        stop("the same plot number appears twice at one site in one year.")
    unknown = sorted(set(plots.Line) - set(lines.index))
    if unknown:
        stop(f"in the trials but not on the Lines sheet: {names(unknown)}.")

    plots["Use"] = True
    for i, text in plots.Code[plots.Code.notna()].items():
        for code in re.split(r"[\s,;/+]+", text.upper()):
            if code and code not in codes:
                stop(f"plot code '{code}' ({plots.Year[i]} {plots.Loc[i]} plot {plots.Plot[i]}) "
                     "is not on the Codes sheet.")
            if code and not codes[code]:
                plots.loc[i, "Use"] = False
    plots.loc[~plots.Use, ["Yield", "Protein"]] = np.nan

    for trait, low, high in (("Yield", 10, 250), ("Protein", 5, 20), ("Heading", 60, 200)):
        odd = plots[trait].notna() & ~plots[trait].between(low, high)
        for _, r in plots[odd].iterrows():
            check(f"{trait} {r[trait]} looks wrong: {r.Year} {r.Loc} plot {r.Plot}, {r.Line}.")

    plots["Site"] = plots.Loc + " " + plots.Year.astype(str)
    plots["BlockID"] = plots.Site + " r" + plots.Rep.astype(str) + " b" + plots.Block.astype(str)
    return plots, lines, years


def adjusted_means(plots, trait):
    """Least squares: plot = line + block within rep within site-year, all fixed.
    A block effect already holds its rep and site-year, so one set of block terms does all three.
    Returns the adjusted means and the number of plots behind each."""
    d = plots[plots[trait].notna()]
    L = pd.get_dummies(d.Line, dtype=float)
    B = pd.get_dummies(d.BlockID, dtype=float)
    y = d[trait].to_numpy()
    coef, _, rank, _ = np.linalg.lstsq(np.hstack([L, B]), y, rcond=None)
    if rank < L.shape[1] + B.shape[1] - 1:
        stop(f"{trait}: some blocks share no lines with the rest, so line means cannot be compared.")
    line_effect, block_effect = coef[:L.shape[1]], coef[L.shape[1]:]
    at_block = B.to_numpy() @ block_effect

    resid = y - L.to_numpy() @ line_effect - at_block
    sd = np.sqrt(resid @ resid / (len(y) - rank))
    for k in np.flatnonzero(np.abs(resid) > 4 * sd):
        r = d.iloc[k]
        check(f"{trait} {r[trait]:g} is far from what its line and block suggest: "
              f"{r.Site} plot {r.Plot}, {r.Line}. It was used.")
    return pd.Series(line_effect + at_block.mean(), index=L.columns), L.sum()


# --------------------------------------------------------------------- MARKERS
CALLS = {"00": 0.0, "01": 1.0, "10": 1.0, "11": 2.0}


def read_vcf(name):
    """Markers in rows (named chromosome:position), samples in columns, values 0, 1, 2 or missing."""
    p, rows, keys, alleles, samples = path_to(name), [], [], [], None
    with (gzip.open if p.suffix == ".gz" else open)(p, "rt") as f:
        for line in f:
            if line.startswith("##"):
                continue
            x = line.rstrip("\r\n").split("\t")
            if line.startswith("#"):
                samples = x[9:]
                continue
            if "," in x[4] or len(x) < 10:
                continue                                  # two-allele markers only
            gt = x[8].split(":").index("GT")
            calls = [v.split(":")[gt] for v in x[9:]]
            rows.append([CALLS.get(c[:1] + c[2:3], np.nan) for c in calls])
            keys.append(f"{x[0]}:{x[1]}")
            alleles.append((x[3], x[4]))
    if not rows:
        stop(f"no markers read from {name}.")
    if len(set(samples)) < len(samples):
        stop(f"a sample name appears twice in {name}.")
    g = pd.DataFrame(rows, index=keys, columns=samples)
    a = pd.Series(alleles, index=keys)
    once = ~g.index.duplicated(keep=False)
    return g[once], a[once]


def read_markers(line_names, candidates):
    """Genotypes of trial lines and candidates at the markers all files share."""
    files = [read_vcf(f) for f in TRAINING_VCFS] + [read_vcf(CANDIDATE_VCF)]
    shared = files[0][0].index
    for g, _ in files[1:]:
        shared = shared[shared.isin(g.index)]
    if len(shared) == 0:
        stop("the marker files have no markers in common.")

    ref = files[0][1][shared]
    keep, aligned = pd.Series(True, index=shared), []
    for g, a in files:
        g, a = g.loc[shared].copy(), a[shared]
        same = np.array([x == y for x, y in zip(ref, a)])
        swapped = np.array([x == y[::-1] for x, y in zip(ref, a)])
        g.loc[swapped] = 2 - g.loc[swapped]               # REF and ALT exchanged
        keep &= same | swapped
        if swapped.any():
            check(f"{swapped.sum()} markers had REF and ALT exchanged between files; recoded.")
        aligned.append(g)
    if (~keep).any():
        check(f"{(~keep).sum()} markers have different alleles between files; left out.")
    aligned = [g[keep] for g in aligned]
    new = aligned.pop()

    old = {}
    for g in aligned:
        for s in g.columns.intersection([n for n in line_names if n not in candidates]):
            if s not in old or g[s].isna().mean() < old[s].isna().mean():
                old[s] = g[s]                             # in two files: keep the fuller one
    old = pd.DataFrame(old)
    controls = check_controls(old, new)
    return old, new[[c for c in candidates if c in new]], len(shared), controls


def check_controls(old, new):
    """Do the check varieties on the new plates match their DNA in the training file?"""
    book = pd.read_excel(path_to(CANDIDATE_FILE), sheet_name=None)
    if "Plate controls" not in book:
        check("no 'Plate controls' sheet, so the plates were not checked against known DNA.")
        return None
    match = {}
    for s in tidy(book["Plate controls"]["Sample"]).dropna():
        line = re.sub(r"_P\d+$", "", s)
        if s not in new or line not in old:
            check(f"plate control {s} could not be compared.")
            continue
        ok = new[s].notna() & old[line].notna()
        match[s] = (new[s] == old[line])[ok].mean() if ok.any() else 0.0
        if match[s] < 0.95:
            check(f"plate control {s} matches {line} at only {match[s]:.0%} of markers. "
                  "Plates may be mixed up or coded differently.")
    return match


def check_parents(old, new, cand):
    """Where both parents carry the same allele the line should too. Flags likely sample swaps."""
    for r in cand.itertuples():
        if r.Line in new and r.Female in old and r.Male in old:
            f, m, g = old[r.Female], old[r.Male], new[r.Line]
            ok = (f == m) & (f != 1) & g.notna() & (g != 1)
            if ok.sum() >= 50 and (g != f)[ok].mean() > 0.05:
                check(f"{r.Line} does not fit its parents {r.Female} x {r.Male} "
                      f"({(g != f)[ok].mean():.0%} of markers disagree).")


def filter_markers(old, new):
    both = pd.concat([old, new], axis=1)
    bad = both.columns[both.isna().mean() > MAX_SAMPLE_MISSING]
    both = both.drop(columns=bad)
    freq = both.mean(axis=1) / 2
    keep = ((both.isna().mean(axis=1) <= MAX_MARKER_MISSING)
            & (np.minimum(freq, 1 - freq) >= MIN_ALLELE_FREQ))
    return both[keep], bad


def relationship(markers):
    """VanRaden genomic relationship matrix; a missing call takes the marker mean."""
    p = markers.mean(axis=1).to_numpy() / 2
    Z = np.nan_to_num(markers.to_numpy() - 2 * p[:, None])
    return pd.DataFrame(Z.T @ Z / (2 * np.sum(p * (1 - p))), markers.columns, markers.columns)


# ----------------------------------------------------------------------- MODEL
def gblup(means, plots_behind, K, train, predict):
    """Mean + genomic value + error, with error variance / number of plots."""
    y, w = means[train].to_numpy(), np.sqrt(plots_behind[train].to_numpy())
    # Scale by sqrt(plots) so errors are equal, then one eigen split makes each REML try cheap.
    d, U = np.linalg.eigh(K.loc[train, train].to_numpy() * np.outer(w, w))
    d, yt, xt = np.clip(d, 0, None), U.T @ (y * w), U.T @ w

    def fit(log_ratio):                                   # ratio = error / genetic variance
        v = d + np.exp(log_ratio)
        mu = np.sum(xt * yt / v) / np.sum(xt * xt / v)
        r = yt - xt * mu
        loss = ((len(y) - 1) * np.log(np.sum(r * r / v)) + np.sum(np.log(v))
                + np.log(np.sum(xt * xt / v)))
        return loss, mu, r / v

    grid = np.linspace(-7, 9, 33)
    for _ in range(5):                                    # narrow in on the best ratio
        best = grid[np.argmin([fit(g)[0] for g in grid])]
        step = grid[1] - grid[0]
        grid = np.linspace(best - step, best + step, 33)
    _, mu, a = fit(best)
    return pd.Series(mu + K.loc[predict, train].to_numpy() @ (w * (U @ a)), index=predict)


def leave_one_cross_out(means, counts, K, train, cross):
    """Correlations of predicted with adjusted mean. Checks stay in training throughout."""
    groups = cross[train][~cross[train].str.lower().isin(["check", "parent"])]
    out = []
    for c in groups.unique():
        left_out = list(groups.index[groups == c])
        rest = [t for t in train if t not in set(left_out)]
        out.append(pd.DataFrame({"Pred": gblup(means, counts, K, rest, left_out),
                                 "Adj": means[left_out], "Cross": c}))
    out = pd.concat(out)
    within = out.groupby("Cross")[["Pred", "Adj"]].apply(
        lambda g: g.Pred.corr(g.Adj) if len(g) >= 3 else np.nan)
    return out.Pred.corr(out.Adj), within.mean(), len(out), within


# ------------------------------------------------------------------- SELECTION
def decide(table, heading_limit):
    """Adds Index, Rank and Decision; best index first, lines without a genotype last."""
    t = table.copy()
    z = lambda s: (s - s.mean()) / s.std()
    t["Index"] = YIELD_WEIGHT * z(t.Yield) + PROTEIN_WEIGHT * z(t.Protein)
    t = t.sort_values(["Index", "Line"], ascending=[False, True], na_position="last").reset_index(drop=True)
    t["Rank"] = [i + 1 if pd.notna(x) else None for i, x in enumerate(t.Index)]
    taken, per_cross, decision = 0, {}, []
    for r in t.itertuples():
        if pd.isna(r.Rank):
            decision.append("No genotype")
        elif r.Heading > heading_limit:
            decision.append("Late")
        elif not r.Seed >= MIN_SEED_G:
            decision.append("Short seed")
        elif taken >= TRIAL_SLOTS:
            decision.append("Hold")
        elif per_cross.get(r.Cross, 0) >= MAX_PER_CROSS:
            decision.append("Cross full")
        else:
            decision.append("PYT")
            taken += 1
            per_cross[r.Cross] = per_cross.get(r.Cross, 0) + 1
    t["Decision"] = decision
    if taken < TRIAL_SLOTS:
        check(f"only {taken} lines pass the rules; {TRIAL_SLOTS - taken} trial slots are empty.")
    return t


# -------------------------------------------------------------------- WORKBOOK
HEAD_FILL, PYT_FILL = PatternFill("solid", fgColor="3F5B45"), PatternFill("solid", fgColor="E3EFDC")
HEAD_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")


def put_table(ws, top, headings, rows, formats, widths):
    for j, (h, width) in enumerate(zip(headings, widths), 1):
        c = ws.cell(top, j, h)
        c.font, c.fill = HEAD_FONT, HEAD_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[c.column_letter].width = width
    for i, row in enumerate(rows, top + 1):
        for j, (value, fmt) in enumerate(zip(row, formats), 1):
            c = ws.cell(i, j, None if pd.isna(value) else value)
            c.number_format = fmt
            if headings[j - 1] in ("Rank", "No."):
                c.alignment = Alignment(horizontal="center")
            elif headings[j - 1] == "Decision":
                c.alignment = Alignment(horizontal="left", indent=1)
            if row[-1] == "PYT":
                c.fill = PYT_FILL
    ws.freeze_panes = ws.cell(top + 1, 1)
    ws.auto_filter.ref = f"A{top}:{ws.cell(top, len(headings)).column_letter}{top + len(rows)}"
    ws.print_title_rows = f"{top}:{top}"


def page(ws, landscape=False, one_page=False):
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 1 if one_page else 0
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.oddFooter.center.text = "&A, page &P of &N"


def write_workbook(result, info, loco, notes, harvests):
    wb = Workbook()
    title = Font(name="Calibri", size=13, bold=True)

    ws = wb.active
    ws.title = "Predictions"
    ws["A1"] = (f"Genomic selection, {SELECTION_YEAR - 1} crosses: "
                f"predictions for {len(result)} candidate lines")
    ws["A1"].font = title
    ws["A2"] = f"Trained on {harvests} harvests." + (f" {SIGNED}" if SIGNED else "")
    r = result.copy()
    for c in TRAITS + ["Index"]:
        r[c] = r[c].round(2)
    put_table(ws, 4, ["Rank", "Line", "Cross", "Female", "Male", "Yield GEBV bu/ac", "Protein GEBV %",
                      "Heading GEBV day", "Index", "Seed on hand g", "Decision"],
              r[["Rank", "Line", "Cross", "Female", "Male", "Yield", "Protein", "Heading",
                 "Index", "Seed", "Decision"]].values.tolist(),
              ["0", "General", "General", "General", "General", "0.0", "0.00", "0.0", "0.00", "0", "General"],
              [7, 13, 9, 13, 13, 10, 10, 10, 8, 10, 14])
    ws.row_dimensions[4].height = 32
    page(ws)

    pyt = r[r.Decision == "PYT"].sort_values("Line")
    ws = wb.create_sheet("PYT list")
    ws["A1"] = f"Preliminary yield trial, planting fall {SELECTION_YEAR}: {len(pyt)} lines"
    ws["A1"].font = title
    ws["A2"] = "For seed packing, in line order"
    put_table(ws, 4, ["No.", "Line", "Cross", "Index", "Seed on hand g"],
              [[i, *row] for i, row in enumerate(pyt[["Line", "Cross", "Index", "Seed"]].values.tolist(), 1)],
              ["0", "General", "General", "0.00", "0"], [7, 13, 9, 9, 16])
    page(ws, one_page=True)

    ws = wb.create_sheet("Model")
    ws["A1"] = "Model and check"
    ws["A1"].font = title
    row = 3
    wrap = Alignment(horizontal="left", vertical="top", wrap_text=True)

    def pairs(items, row):
        for label, value in items:
            ws.cell(row, 1, label).alignment = Alignment(vertical="top")
            ws.cell(row, 2, value).alignment = wrap
            ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=6)
            ws.row_dimensions[row].height = 15 * (1 + len(str(value)) // 72)
            if isinstance(value, float):
                ws.cell(row, 2).number_format = "0.0"
            row += 1
        return row

    row = pairs(info, row) + 1
    for j, h in enumerate(["Leave-one-cross-out check", *TRAITS], 1):
        c = ws.cell(row, j, h)
        c.font, c.fill = HEAD_FONT, HEAD_FILL
        c.alignment = Alignment(horizontal="left" if j == 1 else "right")
    for k, label in enumerate(["Correlation, all lines together", "Average correlation within a cross",
                               "Lines predicted"]):
        row += 1
        ws.cell(row, 1, label)
        for j, t in enumerate(TRAITS, 2):
            c = ws.cell(row, j, round(loco[t][k], 2))
            c.number_format = "0" if k == 2 else "0.00"
    row += 2
    ws.cell(row, 1, "Notes on this run").font = Font(name="Calibri", size=11, bold=True)
    pairs(notes, row + 1)
    for col, width in zip("ABCDEF", [36, 14, 14, 14, 14, 14]):
        ws.column_dimensions[col].width = width
    page(ws)

    try:
        wb.save(FOLDER / OUTPUT_FILE)
    except PermissionError:
        stop(f"{OUTPUT_FILE} is open in Excel. Close it and run again.")


# ------------------------------------------------------------------------- RUN
def and_list(items):
    items = [str(i) for i in items]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def read_candidates():
    raw = pd.read_excel(path_to(CANDIDATE_FILE), sheet_name=0)
    cand = pd.DataFrame({k: raw[find_column(raw, k, CANDIDATE_FILE)]
                         for k in ("Line", "Cross", "Female", "Male", "Seed")})
    for c in ("Line", "Cross", "Female", "Male"):
        cand[c] = tidy(cand[c])
    cand = cand[cand.Line.notna()].reset_index(drop=True)
    if cand.Line.duplicated().any():
        stop(f"listed twice in {CANDIDATE_FILE}: {names(cand.Line[cand.Line.duplicated()])}.")
    cand["Seed"] = pd.to_numeric(cand.Seed, errors="coerce")
    if cand.Seed.isna().any():
        check(f"no seed weight, so counted as Short seed: {names(cand.Line[cand.Seed.isna()])}.")
    return cand


def main():
    plots, lines, years = read_trials()
    sites = plots.Site.nunique()
    left_out = plots.Code[~plots.Use].str.upper().value_counts()
    print(f"Field data: {len(plots)} plots, {sites} site-years, harvests {and_list(years)}; "
          f"{(~plots.Use).sum()} plots without usable yield and protein.")

    cand = read_candidates()
    both = sorted(set(cand.Line) & set(plots.Line))
    if both:
        stop(f"these candidates already have trial data: {names(both)}.")

    old, new, n_shared, controls = read_markers(list(lines.index), list(cand.Line))
    check_parents(old, new, cand)
    markers, dropped = filter_markers(old, new)
    K = relationship(markers)
    print(f"Markers: {n_shared} shared, {len(markers)} after filtering. "
          f"Samples dropped: {names(dropped) or 'none'}.")

    means, counts, loco, gebv, train = {}, {}, {}, {}, {}
    have_dna = [c for c in cand.Line if c in K]
    for t in TRAITS:
        means[t], counts[t] = adjusted_means(plots, t)
        train[t] = [x for x in means[t].index if x in K]
        gebv[t] = gblup(means[t], counts[t], K, train[t], have_dna)
        loco[t] = leave_one_cross_out(means[t], counts[t], K, train[t], lines.Cross)
        print(f"{t}: trained on {len(train[t])} lines. Leave-one-cross-out correlation "
              f"{loco[t][0]:.2f} together, {loco[t][1]:.2f} within a cross.")

    if HEADING_CHECK not in means["Heading"]:
        stop(f"{HEADING_CHECK} is not in the trials.")
    check_day = float(means["Heading"][HEADING_CHECK])
    table = cand.join(pd.DataFrame(gebv), on="Line")
    result = decide(table, check_day + MAX_DAYS_LATER)

    no_dna = sorted(set(plots.Line) - set(K.index))
    if no_dna:
        check(f"in the trials but not used, no usable genotype: {names(no_dna)}.")
    sizes = [len(train[t]) for t in TRAITS]
    tally = result.Decision.value_counts()
    info = [
        ("Method", "Two steps: line means adjusted for site-year, rep and block, then GBLUP on the "
                   f"adjusted means, weighted by plots per line (Python, {Path(__file__).name})"),
        ("Field data", f"Harvests {and_list(years)}, {sites} site-years"),
        ("Lines used to train", sizes[0] if len(set(sizes)) == 1 else
         ", ".join(f"{t} {n}" for t, n in zip(TRAITS, sizes))),
        ("Markers after filtering", len(markers)),
        ("Candidates predicted", len(have_dna)),
        ("No usable genotype", ", ".join(result.Line[result.Decision == "No genotype"]) or "None"),
        (f"{HEADING_CHECK}, adjusted heading day", round(check_day, 1)),
    ]
    notes = [
        ("Decisions", ", ".join(f"{d} {tally[d]}" for d in
                                ("PYT", "Late", "Short seed", "Cross full", "Hold", "No genotype") if d in tally)),
        ("Heading limit", f"Day {check_day + MAX_DAYS_LATER:.2f} ({HEADING_CHECK} {check_day:.2f} "
                          f"+ {MAX_DAYS_LATER:g} days)"),
        ("Within 0.1 day of that limit", ", ".join(
            f"{r.Line} ({r.Heading - check_day - MAX_DAYS_LATER:+.3f}, {r.Decision})"
            for r in result.itertuples() if abs(r.Heading - check_day - MAX_DAYS_LATER) < 0.1) or "None"),
        ("Plots without yield and protein", f"{(~plots.Use).sum()} of {len(plots)} by plot code ("
         + ", ".join(f"{c} {n}" for c, n in left_out.items()) + "). Their heading was used."),
        ("Trial lines without DNA", (", ".join(no_dna) + ". In the field adjustment, not in the model.")
         if no_dna else "None"),
        ("Markers in every file", n_shared),
    ]
    if controls:
        notes.append(("Plate controls", f"{sum(v >= 0.95 for v in controls.values())} of {len(controls)} match "
                      f"their training-file DNA; lowest agreement {min(controls.values()):.1%}"))
    write_workbook(result, info, loco, notes, and_list(years))
    print("Decisions: " + notes[0][1])
    print(f"Wrote {FOLDER / OUTPUT_FILE}")
    return result, means, counts, K, loco, train, lines, plots


if __name__ == "__main__":
    main()
