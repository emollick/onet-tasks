#!/usr/bin/env python3
"""
Labrador hip evaluation (GE-04): BLUP/REML evaluation of PennHIP distraction index.

Builds the release workbook from the pedigree and film exports. Replaces the ASReml run.
Needs Python 3.10+ with numpy, scipy, pandas and openpyxl. Takes under a minute.

FEBRUARY 2026 RUN
  python lab_hip_evaluation.py --release 2026-02 --cutoff 2026-01-31 \
      --pedigree labs_pedigree_2026-02-03.csv --films labs_hip_screens_2026-02-03.csv \
      --previous LAB_hip_evaluation_2025-11_release.xlsx \
      --breeding spring_2026_breeding_list.xlsx --outdir output

MAY 2026 RUN (no breeding list in May or November)
  python lab_hip_evaluation.py --release 2026-05 --cutoff 2026-04-30 \
      --pedigree labs_pedigree_<date>.csv --films labs_hip_screens_<date>.csv \
      --previous LAB_hip_evaluation_2026-02_release.xlsx --outdir output

OPTIONS
  --model auto     (default) keep or drop the litter term on the REML likelihood ratio test (GE-04 s.2)
  --model litter   force the litter term in;  --model animal  force it out
  --released DATE  release date to print under the EBVs title

WHAT IT DOES
  1. Checks the two exports and stops on anything that would corrupt the run.
  2. Re-runs the previous release from today's files, at its own cut-off and with its own model, and
     reports any difference from what was published. A difference means old records were edited since.
  3. Fits the model with and without a random litter effect, same records and fixed effects, and tests it.
  4. Publishes from the chosen model. On Movers each change is split in order:
        new data  = previous release -> previous model on today's data (variances re-estimated)
        new model = previous model on today's data -> chosen model on today's data
  5. Writes the workbook. The "Main reason" text on Movers is drafted from the numbers; read it before release.

METHOD
  V = s2a*ZAZ' + s2l*WW' + s2e*I, A from the full pedigree including inbreeding. Average-information REML.
  EBV and PEV are computed for every dog in the pedigree, with the fixed effects estimated (not known).
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from scipy.stats import chi2

# ---- GE-04 settings (Revision 6, 12 May 2025) ------------------------------------------------------
MIN_GROUP = 5                # smallest contemporary group
BASE_YEARS = (2017, 2019)    # birth years of the base dogs
MOVER_POINTS = 4.0           # RBV change that puts an active breeder on Movers
COI_LIMIT = 0.0625           # above this is over the limit; exactly this is allowed
ALPHA = 0.05                 # significance level for adding or dropping a random term (GE-04 gives none)
UNKNOWN = {"", "UNK"}
ANIMAL, LITTER = ("animal",), ("animal", "litter")


# ==== Data ==========================================================================================
def stop(msg):
    sys.exit("STOPPED: " + msg)


def read_pedigree(path):
    p = pd.read_csv(path, dtype=str, keep_default_na=False).apply(lambda c: c.str.strip())
    p["born"] = pd.to_datetime(p.dob)
    ids = set(p.reg_id)
    if p.reg_id.duplicated().any():
        stop(f"duplicate reg_id in pedigree: {p.reg_id[p.reg_id.duplicated()].tolist()}")
    sex, born = dict(zip(p.reg_id, p.sex)), dict(zip(p.reg_id, p.born))
    for col, want in (("sire_id", "M"), ("dam_id", "F")):
        for dog, par in zip(p.reg_id, p[col]):
            if par in UNKNOWN:
                continue
            if par not in ids:
                stop(f"{dog}: {col} {par} is not in the pedigree")
            if sex[par] != want:
                stop(f"{dog}: {col} {par} has sex {sex[par]}")
            if born[par] >= born[dog]:
                stop(f"{dog}: {col} {par} is not older than the dog")
    if not p.sex.isin(["M", "F"]).all():
        stop("sex other than M or F in pedigree")
    return p


def read_films(path, ids):
    s = pd.read_csv(path, dtype=str, keep_default_na=False).apply(lambda c: c.str.strip())
    unknown = sorted(set(s.reg_id) - ids)
    if unknown:
        stop(f"films on dogs not in the pedigree: {unknown}")
    s["film_date"] = pd.to_datetime(s.film_date)
    for c in ("di_left", "di_right", "age_mo"):
        s[c] = pd.to_numeric(s[c].replace("", np.nan))
    s["di"] = s[["di_left", "di_right"]].max(axis=1)          # worse hip, or the only one read
    if not s.di.dropna().between(0, 1.5).all() or s.age_mo.isna().any():
        stop("a DI outside 0 to 1.5, or a missing age at film")
    return s


def select_records(films, cutoff):
    """One record per dog (latest film to the cut-off), with its contemporary group."""
    s = films[(films.film_date <= cutoff) & films.di.notna()]
    used = (s.sort_values(["reg_id", "film_date", "screen_no"])
             .drop_duplicates("reg_id", keep="last").reset_index(drop=True))
    used["year"] = used.film_date.dt.year
    label = {}
    for school, g in used.groupby("screen_school"):
        groups = []                                           # [years, dogs], earliest first
        for year, n in g.year.value_counts().sort_index().items():
            first_is_small = len(groups) == 1 and groups[0][1] < MIN_GROUP
            if groups and (n < MIN_GROUP or first_is_small):
                groups[-1][0].append(year)
                groups[-1][1] += n
            else:
                groups.append([[year], n])
        for years, _ in groups:
            for y in years:
                label[school, y] = f"{school} {years[0]}" + (f"-{years[-1]}" if len(years) > 1 else "")
    used["group"] = [label[k] for k in zip(used.screen_school, used.year)]
    return used, len(s)


def relationship_matrix(p):
    """Numerator relationship matrix, tabular method. Unknown parents are unrelated founders."""
    n, ix = len(p), {r: i for i, r in enumerate(p.reg_id)}
    sire = [ix.get(x, -1) for x in p.sire_id]
    dam = [ix.get(x, -1) for x in p.dam_id]
    A = np.zeros((n, n))
    for i in np.argsort(p.born.values, kind="stable"):
        s, d = sire[i], dam[i]
        row = np.zeros(n)
        if s >= 0:
            row += 0.5 * A[s]
        if d >= 0:
            row += 0.5 * A[d]
        A[i], A[:, i] = row, row
        A[i, i] = 1 + (0.5 * A[s, d] if s >= 0 and d >= 0 else 0)
    return A, ix


# ==== Model =========================================================================================
class Data:
    """Records, design matrices and covariance structures for one set of dogs and films."""

    def __init__(self, ped, films, cutoff, drop_school=None):
        self.ped = ped[pd.to_datetime(ped.registered) <= cutoff].reset_index(drop=True)
        for col in ("sire_id", "dam_id"):
            late = set(self.ped[col]) - UNKNOWN - set(self.ped.reg_id)
            if late:
                stop(f"parents registered after the cut-off: {sorted(late)}")
        self.rec, self.n_films = select_records(films, cutoff)
        self.A, self.ix = relationship_matrix(self.ped)
        missing = set(self.rec.reg_id) - set(self.ix)
        if missing:
            stop(f"filmed before the cut-off but registered after it: {sorted(missing)}")
        self.F = np.diag(self.A) - 1
        owner = self.ped.set_index("reg_id").school
        if drop_school:
            self.rec = self.rec[self.rec.reg_id.map(owner) != drop_school].reset_index(drop=True)
        r, q = self.rec, self.ped.set_index("reg_id")
        self.y = r.di.values
        self.zi = np.array([self.ix[x] for x in r.reg_id])
        self.groups = sorted(r.group.unique())
        self.litter = np.array([q.litter_id[x] or "own:" + x for x in r.reg_id], dtype=object)
        self.X = np.column_stack([
            (r.group.to_numpy(object)[:, None] == np.array(self.groups, dtype=object)[None, :]).astype(float),
            (q.sex[r.reg_id] == "F").values.astype(float),
            r.age_mo.values - r.age_mo.mean()])
        self.K = {"animal": self.A[np.ix_(self.zi, self.zi)],
                  "litter": (self.litter[:, None] == self.litter[None, :]).astype(float),
                  "residual": np.eye(len(r))}
        born = self.ped.born.dt.year
        self.base = (self.ped.reg_id.isin(r.reg_id) & born.between(*BASE_YEARS)).values


def projection(V, X):
    Vi = np.linalg.inv(V)
    C = np.linalg.inv(X.T @ Vi @ X)
    return Vi - Vi @ X @ C @ X.T @ Vi, Vi, C


def fit(data, terms):
    """AI-REML, then BLUP and PEV for every dog. A component driven to zero is held at zero."""
    y, X = data.y, data.X
    names = list(terms) + ["residual"]
    K = [data.K[t] for t in names]
    floor = 1e-8 * y.var()

    def state(th):
        V = sum(t * k for t, k in zip(th, K))
        P, Vi, C = projection(V, X)
        ll = -0.5 * (np.linalg.slogdet(V)[1] - np.linalg.slogdet(C)[1] + y @ P @ y)
        return ll, P, Vi, C

    th = np.full(len(K), y.var() / len(K))
    ll, P, Vi, C = state(th)
    for _ in range(200):
        Py = P @ y
        KPy = np.column_stack([k @ Py for k in K])
        grad = np.array([-0.5 * (np.sum(P * k) - Py @ KPy[:, i]) for i, k in enumerate(K)])
        AI = 0.5 * KPy.T @ P @ KPy
        free = ~((th <= floor * 1.01) & (grad < 0))
        step = np.zeros(len(th))
        step[free] = np.linalg.solve(AI[np.ix_(free, free)], grad[free])
        if np.abs(step).max() < 1e-9:
            break
        size = 1.0
        while True:
            new = np.maximum(th + size * step, floor)
            trial = state(new)
            if trial[0] >= ll - 1e-9 or size < 1e-6:
                break
            size /= 2
        th, (ll, P, Vi, C) = new, trial
    else:
        stop(f"REML did not converge for {names}")

    cov = np.zeros((len(th), len(th)))
    cov[np.ix_(free, free)] = np.linalg.inv(AI[np.ix_(free, free)])
    th = np.where(free, th, 0.0)
    total = th.sum()
    share, share_se = th / total, []
    for i in range(len(th)):
        g = -th[i] / total ** 2 * np.ones(len(th))
        g[i] += 1 / total
        share_se.append(np.sqrt(g @ cov @ g))

    AZ = data.A[:, data.zi]
    u = th[0] * AZ @ (P @ y)
    pev = th[0] * np.diag(data.A) - th[0] ** 2 * np.einsum("ij,ij->i", AZ @ P, AZ)
    ebv = u - u[data.base].mean()
    sd = ebv[data.base].std(ddof=1)
    return dict(terms=tuple(terms), names=names, ll=ll, total=total, b=C @ X.T @ Vi @ y, C=C,
                var=dict(zip(names, th)), var_se=dict(zip(names, np.sqrt(np.diag(cov)))),
                share=dict(zip(names, share)), share_se=dict(zip(names, share_se)),
                ebv=ebv, sd=sd, rbv=100 - 10 * ebv / sd,
                acc=np.sqrt(np.clip(1 - pev / ((1 + data.F) * th[0]), 0, 1)))


def lrt(with_litter, without):
    x = max(0.0, 2 * (with_litter["ll"] - without["ll"]))
    return x, (chi2.sf(x, 1) / 2 if x > 1e-6 else 1.0), chi2.sf(x, 1)


# ==== Previous release ==============================================================================
def read_previous(path):
    wb = load_workbook(path, data_only=True)
    rows = list(wb["EBVs"].iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r[0] == "Reg ID")
    ebvs = pd.DataFrame(rows[h + 1:], columns=rows[h]).dropna(subset=["Reg ID"]).set_index("Reg ID")
    model = {}
    for r in wb["Model"].iter_rows(values_only=True):
        if r[0] and r[1] is not None:
            model.setdefault(str(r[0]), r[1])                 # first use of a label is the summary row
    name = re.search(r"release (\d{4}-\d{2})", rows[0][0]).group(1)
    return dict(name=name, ebvs=ebvs, model=model, cutoff=pd.Timestamp(model["Film cut-off"]),
                terms=LITTER if "litter" in str(model["Model"]) else ANIMAL)


# ==== Reasons for movers ============================================================================
def reason_text(dog, data, prev, old, new, d_data, d_model):
    """Draft the main reason from the numbers.

    Model part. Given the estimated litter effects l, the new EBVs are exactly B(y - l), so each litter's
    share of a dog's change is known. What is left is the change of scale: lower heritability and a
    smaller SD among the base dogs.
    Data part. The change when a set of new films is left out, variances held.
    """
    i, q = data.ix[dog], data.ped.set_index("reg_id")
    him, his = ("him", "his") if q.sex[dog] == "M" else ("her", "her")
    progeny = set(data.ped.reg_id[(data.ped.sire_id == dog) | (data.ped.dam_id == dog)])
    rec = data.rec
    is_progeny = rec.reg_id.isin(progeny).values
    out = []

    if old["terms"] == ANIMAL and new["terms"] == LITTER:
        v = new["var"]
        P_full = projection(sum(v[t] * data.K[t] for t in v), data.X)[0]
        l_hat = v["litter"] * data.K["litter"] @ P_full @ data.y
        P_red = projection(v["animal"] * data.K["animal"] + v["residual"] * data.K["residual"], data.X)[0]
        B = v["animal"] * data.A[:, data.zi] @ P_red
        points = 10 * (B[i] - B[data.base].mean(axis=0)) * l_hat / new["sd"]
        is_own = data.litter == (q.litter_id[dog] or "own:" + dog)
        own, prog = points[is_own].sum(), points[is_progeny].sum()
        other = points.sum() - own - prog
        own, prog, other = round(own, 1), round(prog, 1), round(other, 1)
        scale = round(d_model - own - prog - other, 1)

        def lit(mask):
            names = sorted(set(data.litter[mask]), key=lambda n: -abs(points[data.litter == n].sum()))
            n = names[0]
            m = data.litter == n
            return n, int(m.sum()), "looser" if l_hat[m][0] > 0 else "tighter"

        litters = own + prog + other
        if abs(litters) >= abs(scale):
            name, n, how = lit(is_own) if abs(own) >= abs(prog) else lit(is_progeny)
            whose = "Own litter" if abs(own) >= abs(prog) else his.capitalize() + " progeny litter"
            out.append(f"New model. {whose} {name} ({n} filmed) came up {how} than its parents explain; "
                       f"that now goes to the litter, not to {him}.")
        else:
            out.append(f"New model, mostly the RBV scale: base dogs' EBVs are less spread out, "
                       f"so {him.replace('him', 'he').replace('her', 'she')} sits further from 100.")
        parts = [("own litter", own), ("progeny litters", prog), ("other litters", other), ("scale", scale)]
        out.append("Model points: " + ", ".join(f"{k} {x:+.1f}" for k, x in parts if x) + ".")
    elif old["terms"] != new["terms"]:
        out.append("New model: litter effect dropped.")

    is_new = (rec.film_date > prev["cutoff"]).values
    own_new, prog_new = (rec.reg_id == dog).values, is_progeny & is_new
    V = sum(old["var"][t] * data.K[t] for t in old["var"])

    def ebv_without(mask):
        k = np.flatnonzero(~mask)
        X = data.X[k][:, data.X[k].any(axis=0)]
        P = projection(V[np.ix_(k, k)], X)[0]
        u = old["var"]["animal"] * data.A[:, data.zi[k]] @ P @ data.y[k]
        return u[i] - u[data.base].mean()

    full = ebv_without(np.zeros(len(rec), bool))
    if (own_new & is_new).any():
        r = rec[own_new].iloc[0]
        seen = prev["ebvs"]["Own film"].get(dog) == "Y"
        out.append(f"Data: {'repeat' if seen else 'first'} own film {r.film_date:%Y-%m-%d} (worse hip {r.di:.2f}).")
    elif prog_new.any():
        g = rec[prog_new]
        names = ", ".join(sorted(set(data.litter[prog_new])))
        worst = g.loc[g.di.idxmax()]
        out.append(f"Data: {len(g)} progeny newly filmed (litter {names}, worst {worst.di:.2f}).")
    elif abs(d_data) >= 1.0:
        by_school = {}
        for s in sorted(set(rec.screen_school[is_new])):
            m = is_new & (rec.screen_school == s).values
            by_school[s] = (-10 * (full - ebv_without(m)) / old["sd"], int(m.sum()))
        big = sorted(by_school.items(), key=lambda kv: -abs(kv[1][0]))[:2]
        txt = " and ".join(f"{n} at {s} ({x:+.1f})" for s, (x, n) in big if abs(x) >= 0.4)
        out.append(f"Data: no new film on {him} or {his} progeny; mainly new films on other dogs, {txt}."
                   if txt else f"Data: no new film on {him} or {his} progeny.")
    return " ".join(out)


# ==== Pairings ======================================================================================
def shared_ancestors(ped, dam, sire):
    """Nearest shared ancestors: those reached from dam and sire through two different offspring."""
    par = {r: [x for x in (s, d) if x not in UNKNOWN] for r, s, d in zip(ped.reg_id, ped.sire_id, ped.dam_id)}

    def lines(dog):
        seen, todo = {dog: {dog}}, [dog]                      # ancestor -> offspring it was reached through
        while todo:
            x = todo.pop()
            for a in par[x]:
                if a not in seen:
                    seen[a] = set()
                    todo.append(a)
                seen[a].add(x)
        return seen
    L, R = lines(dam), lines(sire)
    return [a for a in L if a in R and any(x != y for x in L[a] for y in R[a])]


# ==== Workbook ======================================================================================
BLUE, GREY = "2F4B5C", "666666"
HEAD = dict(font=Font(name="Calibri", bold=True, color="FFFFFF"), fill=PatternFill("solid", fgColor=BLUE),
            alignment=Alignment(wrap_text=True, vertical="center"))
LINE = Border(bottom=Side(style="thin", color="BFC7CC"))
RED, AMBER = PatternFill("solid", fgColor="F4C7C3"), PatternFill("solid", fgColor="FFF2CC")
FMT = {"DOB": "yyyy-mm-dd", "F": "0.0000", "EBV (DI)": "+0.000;-0.000;0.000", "Accuracy": "0.00", "RBV": "0.0",
       "Mean EBV (DI)": "+0.000;-0.000;0.000", "Mean RBV": "0.0", "Change": "+0.0;-0.0;0.0",
       "From new data": "+0.0;-0.0;0.0", "From new model": "+0.0;-0.0;0.0", "Dam RBV": "0.0", "Sire RBV": "0.0",
       "Litter EBV (DI)": "+0.000;-0.000;0.000", "Litter RBV": "0.0", "Litter COI": "0.00%",
       "Estimate (DI)": "+0.000;-0.000;0.000", "SE": "0.000"}


def title(ws, text, *notes):
    ws["A1"] = text
    ws["A1"].font = Font(name="Calibri", size=14, bold=True, color=BLUE)
    for i, n in enumerate(notes):
        ws.cell(2 + i, 1, n).font = Font(name="Calibri", italic=True, color=GREY)


def header(ws, row, cols):
    for j, c in enumerate(cols, 1):
        x = ws.cell(row, j, c)
        x.font, x.fill, x.alignment = HEAD["font"], HEAD["fill"], HEAD["alignment"]


def table(ws, df, widths, row=4, wrap=()):
    header(ws, row, df.columns)
    for i, rec in enumerate(df.itertuples(index=False), row + 1):
        for j, (c, v) in enumerate(zip(df.columns, rec), 1):
            if isinstance(v, pd.Timestamp):
                v = v.to_pydatetime()
            elif isinstance(v, np.generic):
                v = v.item()
            if v is None or v == "" or (not isinstance(v, str) and pd.isna(v)):
                v = None
            x = ws.cell(i, j, v)
            x.border = LINE
            x.number_format = FMT.get(c, "0.0" if str(c).startswith("RBV ") else "General")
            left = isinstance(v, str) or c in ("DOB", "Rank")
            x.alignment = Alignment(wrap_text=c in wrap, vertical="top", horizontal="left" if left else "right",
                                    indent=1 if left else 0)
            if i == row + 1:                                  # headings line up with their columns
                ws.cell(row, j).alignment = Alignment(wrap_text=True, vertical="center",
                                                      horizontal="left" if left or v is None else "right",
                                                      indent=1 if left or v is None else 0)
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(row + 1, 3)
    ws.print_title_rows = f"{row}:{row}"


def page(ws, landscape=True):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1 if ws.max_row <= 60 else 0  # short sheets on one page
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.oddFooter.center.text = "&A, page &P of &N"


def rnd(x, k):
    return np.round(x, k) + 0.0                               # no negative zeros


def main():
    ap = argparse.ArgumentParser(description="Labrador hip evaluation, GE-04")
    ap.add_argument("--release", required=True, help="YYYY-MM")
    ap.add_argument("--cutoff", required=True, help="last film and registration date used, YYYY-MM-DD")
    ap.add_argument("--pedigree", required=True)
    ap.add_argument("--films", required=True)
    ap.add_argument("--previous", required=True, help="previous release workbook")
    ap.add_argument("--breeding", help="breeding list workbook (February and August)")
    ap.add_argument("--model", choices=["auto", "litter", "animal"], default="auto")
    ap.add_argument("--released", help="release date to print, YYYY-MM-DD")
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args()
    if a.release[-2:] in ("02", "08") and not a.breeding:
        stop("February and August releases need --breeding")

    cutoff = pd.Timestamp(a.cutoff)
    ped = read_pedigree(a.pedigree)
    films = read_films(a.films, set(ped.reg_id))
    prev = read_previous(a.previous)
    data = Data(ped, films, cutoff)
    p, n_late = data.ped, int((films.film_date > cutoff).sum())
    print(f"{len(p)} dogs, {len(data.rec)} with a film used, {len(data.groups)} contemporary groups"
          + (f"; {n_late} films after the cut-off left out" if n_late else ""))

    # ---- previous release, rerun from today's files
    then = Data(ped, films, prev["cutoff"])
    again = fit(then, prev["terms"])
    pub = prev["ebvs"].reindex(then.ped.reg_id)
    off = ((np.abs(again["ebv"] - pub["EBV (DI)"].astype(float)) > 0.00051)
           | (np.abs(again["rbv"] - pub["RBV"].astype(float)) > 0.051)
           | (np.abs(again["acc"] - pub["Accuracy"].astype(float)) > 0.0051)).values | pub["RBV"].isna().values
    gone = len(set(prev["ebvs"].index) - set(then.ped.reg_id))
    backcheck = (f"All {len(pub):,} dogs match the published EBV, accuracy and RBV" if not off.any() and not gone else
                 f"{int(off.sum())} of {len(pub):,} dogs differ from what was published, {gone} missing: "
                 "old records have changed")
    print(f"Rerun of {prev['name']}: {backcheck}")

    # ---- with and without litter
    fits = {t: fit(data, t) for t in (ANIMAL, LITTER)}
    x, p_val, p_chi1 = lrt(fits[LITTER], fits[ANIMAL])
    chosen = {"auto": LITTER if p_val < ALPHA else ANIMAL, "litter": LITTER, "animal": ANIMAL}[a.model]
    new, old, other = fits[chosen], fits[prev["terms"]], fits[ANIMAL if chosen == LITTER else LITTER]
    switched = chosen != prev["terms"]
    print(f"Litter effect: LR {x:.2f}, p = {p_val:.2g}; publishing the model "
          f"{'with' if chosen == LITTER else 'without'} litter{' (changed)' if switched else ' (no change)'}")
    without_school = []
    for s in sorted(ped.school.unique()):
        d = Data(ped, films, cutoff, drop_school=s)
        fl, fa = fit(d, LITTER), fit(d, ANIMAL)
        without_school.append((s, len(d.y), fl["share"]["litter"]) + lrt(fl, fa)[:2])

    # ---- published figures
    ebvs = pd.DataFrame({
        "Reg ID": p.reg_id, "Name": p.call_name, "School": p.school, "Sex": p.sex, "DOB": p.born, "Status": p.status,
        "Own film": np.where(p.reg_id.isin(data.rec.reg_id), "Y", "N"), "F": rnd(data.F, 6),
        "EBV (DI)": rnd(new["ebv"], 3), "Accuracy": rnd(new["acc"], 2), "RBV": rnd(new["rbv"], 1)})
    by_id = ebvs.set_index("Reg ID")

    wb = Workbook()
    wb.properties.creator, wb.properties.title = "", f"Labrador hip evaluation {a.release}"

    # EBVs
    ws = wb.active
    ws.title = "EBVs"
    when = f"Released {a.released}. " if a.released else ""
    title(ws, f"Labrador hip evaluation, PennHIP DI: release {a.release}",
          f"{when}EBV in DI units, lower is better. RBV higher is better, base = 100. Accuracy 0 to 1.",
          "The model now includes a litter effect; see Model and Movers before comparing with "
          f"{prev['name']}." if switched and chosen == LITTER else "")
    table(ws, ebvs, [12, 13, 10, 8, 12, 16, 10, 10, 11, 11, 10])
    ws.freeze_panes, ws.auto_filter.ref = "C5", f"A4:K{4 + len(ebvs)}"

    # Movers: all on published figures, so each row adds up as printed
    was = prev["ebvs"]["RBV"].astype(float)
    mv = ebvs[(ebvs.Status == "Active breeder") & ebvs["Reg ID"].isin(was.index)].copy()
    mv["was"] = mv["Reg ID"].map(was)
    mv["old"] = rnd(old["rbv"], 1)[mv.index]
    mv["Change"] = rnd(mv.RBV - mv.was, 1)
    exact = pd.Series(new["rbv"], p.reg_id).sub(pd.Series(again["rbv"], then.ped.reg_id))
    mv["exact"] = mv["Reg ID"].map(exact)
    near = mv[(mv.Change.abs() >= MOVER_POINTS - 1e-9) != (mv.exact.abs() >= MOVER_POINTS)]
    n_active = len(mv)
    mv = mv[mv.Change.abs() >= MOVER_POINTS - 1e-9]
    mv["From new data"], mv["From new model"] = rnd(mv.old - mv.was, 1), rnd(mv.RBV - mv.old, 1)
    mv["Main reason"] = [reason_text(d, data, prev, old, new, dd, dm)
                         for d, dd, dm in zip(mv["Reg ID"], mv["From new data"], mv["From new model"])]
    mv = mv.rename(columns={"was": f"RBV {prev['name']}", "RBV": f"RBV {a.release}"})
    mv = mv[["Reg ID", "Name", "School", f"RBV {prev['name']}", f"RBV {a.release}", "Change",
             "From new data", "From new model", "Main reason"]]
    ws = wb.create_sheet("Movers")
    title(ws, f"Active breeders whose RBV moved {MOVER_POINTS:.1f} points or more since release {prev['name']}",
          f"{len(mv)} of {n_active} active breeders. Change = from new data + from new model, on the published "
          "one-decimal RBVs.")
    table(ws, mv, [11, 11, 9, 12, 12, 10, 10, 11, 92], wrap=("Main reason",))
    for r in range(5, 5 + len(mv)):
        ws.row_dimensions[r].height = 15.5 * (1 + len(ws.cell(r, 9).value) // 98)
    notes = [f"From new data: {prev['name']} model, {prev['name']} data to today's data "
             "(new films, new dogs, variances re-estimated)."]
    if switched:
        notes += ["From new model: today's data, model without the litter effect to model with it." if chosen == LITTER
                  else "From new model: today's data, model with the litter effect to model without it."]
    if switched and chosen == LITTER:
        notes += [
            "Scale: RBV is counted in SDs of the base dogs' EBVs. That SD is "
            f"{new['sd']:.4f} under the new model and {old['sd']:.4f} under the old one, so dogs above 100 drift up and "
            "dogs below 100 drift down. It is not a change in the dog.",
            "Other litters: litter effects of relatives and of dogs they were filmed alongside."]
    else:
        notes += ["" if switched else "The model has not changed since the last release."]
    for m in near.itertuples():
        notes.append(f"{m.Name} ({m[1]}) moved {abs(m.Change):.1f} on the published figures, {abs(m.exact):.2f} before "
                     f"rounding: {'listed' if abs(m.Change) >= MOVER_POINTS - 1e-9 else 'not listed'}.")
    for k, n in enumerate(notes):
        ws.cell(6 + len(mv) + k, 1, n).font = Font(name="Calibri", italic=True, color=GREY)

    # Model
    ws = wb.create_sheet("Model")
    title(ws, f"Model and variance components, release {a.release}")
    ws.column_dimensions["A"].width = 34
    for c in "BCD":
        ws.column_dimensions[c].width = 38
    ws.column_dimensions["E"].width = 12

    def formula(t):
        return ("DI = sex + contemporary group + age at film + animal + "
                + ("litter + " if t == LITTER else "") + "residual")

    def column(f):
        L = f["terms"] == LITTER
        lits = set(data.litter)
        nd = sum(v.startswith("own:") for v in lits)
        est = lambda v, s, k: f"{v:.{k}f} ({s:.{k}f})"
        return [
            ("Trait", "PennHIP distraction index, worse hip"), ("Model", formula(f["terms"])),
            ("Random terms", ", ".join(f["names"])),
            ("Film cut-off", a.cutoff), ("Pedigree cut-off", f"Dogs registered by {a.cutoff}"),
            ("Dogs in pedigree", len(p)), ("Films to the cut-off", data.n_films),
            ("Repeat films: earlier ones set aside", data.n_films - len(data.rec)),
            ("Dogs with a film used", len(data.rec)), ("Contemporary groups", len(data.groups)),
            ("Litters with a film used", f"{len(lits) - nd} litters, plus {nd} donated dogs each as own litter"
             if L else "Not in model"),
            ("Additive variance (SE)", est(f["var"]["animal"], f["var_se"]["animal"], 5)),
            ("Litter variance (SE)", est(f["var"]["litter"], f["var_se"]["litter"], 5) if L else "Not in model"),
            ("Residual variance (SE)", est(f["var"]["residual"], f["var_se"]["residual"], 5)),
            ("Phenotypic variance", f"{f['total']:.5f}"),
            ("Heritability (SE)", est(f["share"]["animal"], f["share_se"]["animal"], 2)),
            ("Litter share of variance (SE)", est(f["share"]["litter"], f["share_se"]["litter"], 2)
             if L else "Not in model"),
            ("Female minus male (SE)", f"{f['b'][-2]:+.3f} ({np.sqrt(f['C'][-2, -2]):.3f})"),
            ("Age, per month (SE)", f"{f['b'][-1]:+.4f} ({np.sqrt(f['C'][-1, -1]):.4f})"),
            ("Base dogs", int(data.base.sum())), ("SD of base EBVs", f"{f['sd']:.4f}"),
            ("REML log-likelihood", f"{f['ll']:.3f}")]

    header(ws, 4, ["", f"Release {a.release} (published)",
                   f"{a.release} data, {'without' if chosen == LITTER else 'with'} litter (not published)",
                   f"Release {prev['name']} (as published)"])
    r = 5
    for (label, v1), (_, v2) in zip(column(new), column(other)):
        ws.cell(r, 1, label).font = Font(name="Calibri", bold=True)
        for j, v in enumerate((v1, v2, prev["model"].get(label) or "Not reported"), 2):
            ws.cell(r, j, v).alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        ws.cell(r, 1).alignment = Alignment(vertical="top")
        r += 1

    def section(text, note=None):
        nonlocal r
        r += 1
        ws.cell(r, 1, text).font = Font(name="Calibri", size=12, bold=True, color=BLUE)
        r += 1
        if note:
            ws.cell(r, 1, note).font = Font(name="Calibri", italic=True, color=GREY)
            r += 1

    section("Test for the litter effect", "REML likelihood ratio test, same records and fixed effects in both models.")
    verdict = ("Litter effect kept in" if chosen == LITTER and not switched else "Litter effect added"
               if chosen == LITTER else "Litter effect dropped" if switched else "Litter effect not added")
    for label, v in [
            ("Log-likelihood, without / with", f"{fits[ANIMAL]['ll']:.3f} / {fits[LITTER]['ll']:.3f}"),
            ("Likelihood ratio, 1 df", f"{x:.2f}"),
            ("p value", f"{p_val:.1e} (a variance cannot be negative, so half the chi-square tail; "
                        f"full tail {p_chi1:.1e})"),
            ("Decision", f"{verdict}" + (f" (p {'<' if p_val < ALPHA else '>='} {ALPHA})"
                                        if a.model == "auto" else " (set by hand with --model)")),
            (f"Rerun of {prev['name']}", backcheck)]:
        ws.cell(r, 1, label).font = Font(name="Calibri", bold=True)
        ws.cell(r, 2, v).alignment = Alignment(horizontal="left")
        r += 1

    section("Same test leaving out one school's dogs at a time",
            "Shows whether the result depends on any one school.")
    header(ws, r, ["School left out", "Dogs with a film", "Litter share of variance", "Likelihood ratio (p)"])
    for s, n, sh, xx, pp in without_school:
        r += 1
        for j, v in enumerate((s, n, f"{sh:.2f}", f"{xx:.1f} ({pp:.1e})"), 1):
            ws.cell(r, j, v).alignment = Alignment(horizontal="left")
            ws.cell(r, j).border = LINE
    r += 1

    section("Contemporary groups", "Estimate is the difference in DI from the average dog's group, after sex, age and "
            "breeding value. Years with fewer than five dogs are joined as in GE-04.")
    count = data.rec.group.value_counts()
    w = np.array([count[g] for g in data.groups]) / len(data.rec)
    k = len(data.groups)
    T = np.eye(k) - np.outer(np.ones(k), w)
    est, se = T @ new["b"][:k], np.sqrt(np.diag(T @ new["C"][:k, :k] @ T.T))
    header(ws, r, ["School and year of film", "Dogs", "Estimate (DI)", "SE"])
    for g, e, s in zip(data.groups, est, se):
        r += 1
        for j, (v, f) in enumerate(((g, "General"), (int(count[g]), "General"),
                                    (float(rnd(e, 3)), FMT["Estimate (DI)"]), (float(rnd(s, 3)), "0.000")), 1):
            c = ws.cell(r, j, v)
            c.number_format, c.border, c.alignment = f, LINE, Alignment(horizontal="left")
    r += 1

    # Trend
    g = pd.DataFrame({"y": p.born.dt.year, "e": new["ebv"], "r": new["rbv"]}).groupby("y")
    trend = pd.DataFrame({"Birth year": list(g.groups), "Dogs": g.size().values,
                          "Mean EBV (DI)": rnd(g.e.mean().values, 3), "Mean RBV": rnd(g.r.mean().values, 1)})
    ws = wb.create_sheet("Trend")
    title(ws, "Mean EBV by birth year", "All dogs in the pedigree")
    table(ws, trend, [12, 12, 15, 12])
    ws.freeze_panes = "A5"

    # Breeding list and pairings
    if a.breeding:
        cand = pd.read_excel(a.breeding, sheet_name="Candidates", header=3)
        plan = pd.read_excel(a.breeding, sheet_name="Proposed pairings", header=3)
        for d, nm in ([(x["Reg ID"], x["Name"]) for _, x in cand.iterrows()]
                      + [(x["Dam ID"], x["Dam"]) for _, x in plan.iterrows()]
                      + [(x["Sire ID"], x["Sire"]) for _, x in plan.iterrows()]):
            if d not in by_id.index or by_id.Name[d] != nm:
                stop(f"breeding list: {d} {nm} does not match the pedigree")
        for c, sx in (("Dam ID", "F"), ("Sire ID", "M")):
            if not (by_id.Sex[plan[c]] == sx).all():
                stop(f"breeding list: wrong sex under {c}")

        bl = cand[["Reg ID", "In season", "Notes"]].merge(ebvs, on="Reg ID")
        bl["exact"] = [new["rbv"][data.ix[d]] for d in bl["Reg ID"]]
        bl = bl.sort_values(["Sex", "exact"], ascending=[True, False])
        bl["Rank"] = bl.groupby("Sex").RBV.rank(ascending=False, method="min").astype(int)
        bl = bl[["Sex", "Rank", "Reg ID", "Name", "School", "DOB", "Status", "Own film", "EBV (DI)", "Accuracy", "RBV",
                 "In season", "Notes"]].rename(columns={"Notes": "Breeding list notes"})
        ws = wb.create_sheet("Breeding list")
        title(ws, "Breeding list, ranked by RBV within sex, best first",
              f"{(bl.Sex == 'F').sum()} females, then {(bl.Sex == 'M').sum()} males. Own film N: judged on relatives "
              "only, so expect a bigger move once filmed.")
        table(ws, bl, [7, 7, 11, 11, 9, 12, 15, 9, 10, 10, 8, 12, 50])
        for rr in range(5, 5 + len(bl)):
            if ws.cell(rr, 8).value == "N":
                ws.cell(rr, 8).fill = AMBER
            if ws.cell(rr, 1).value == "M" and ws.cell(rr - 1, 1).value == "F":
                for j in range(1, 14):
                    ws.cell(rr, j).border = Border(top=Side(style="medium", color=BLUE), bottom=LINE.bottom)
        ws.freeze_panes = "E5"

        rows = []
        for _, m in plan.iterrows():
            i, j = data.ix[m["Dam ID"]], data.ix[m["Sire ID"]]
            coi = data.A[i, j] / 2
            over, at = coi > COI_LIMIT + 1e-9, abs(coi - COI_LIMIT) <= 1e-9
            shared = shared_ancestors(p, m["Dam ID"], m["Sire ID"]) if coi > 0 else []
            rows.append({
                "Plan no.": m["Plan no."], "Dam school": m["Dam school"], "Dam ID": m["Dam ID"], "Dam": m["Dam"],
                "Dam RBV": by_id.RBV[m["Dam ID"]], "Sire ID": m["Sire ID"], "Sire": m["Sire"],
                "Sire school": m["Sire school"], "Sire RBV": by_id.RBV[m["Sire ID"]],
                "Litter EBV (DI)": rnd((new["ebv"][i] + new["ebv"][j]) / 2, 3),
                "Litter RBV": rnd((new["rbv"][i] + new["rbv"][j]) / 2, 1), "Litter COI": rnd(coi, 8),
                "COI limit": "OVER LIMIT" if over else "At limit, allowed" if at else "OK",
                "Nearest shared ancestors": ", ".join(f"{by_id.Name[q]} ({q})" for q in sorted(shared)) or "None recorded",
                "Window": m["Window"], "Method": m["Method"], "Breeding list notes": m["Notes"]})
        pr = pd.DataFrame(rows)
        n_over = int((pr["COI limit"] == "OVER LIMIT").sum())
        ws = wb.create_sheet("Pairings")
        title(ws, f"Proposed pairings: {n_over} of {len(pr)} over the {COI_LIMIT:.2%} COI limit",
              "Litter EBV and RBV are the mean of the parents, from unrounded figures. COI from the full recorded "
              "pedigree. Exactly 6.25% is allowed.")
        table(ws, pr, [10, 10, 10, 10, 9, 10, 10, 10, 9, 11, 9, 9, 14, 35, 12, 10, 34],
              wrap=("Nearest shared ancestors", "COI limit", "Breeding list notes"))
        for rr, v in enumerate(pr["COI limit"], 5):
            ws.row_dimensions[rr].height = 15.5 * max(1, -(-len(pr["Nearest shared ancestors"][rr - 5]) // 32),
                                                      2 if v.startswith("At") else 1)
            if v != "OK":
                for j in (range(1, 18) if v == "OVER LIMIT" else (12, 13)):
                    ws.cell(rr, j).fill = RED if v == "OVER LIMIT" else AMBER
                ws.cell(rr, 13).font = Font(name="Calibri", bold=v == "OVER LIMIT")
        ws.freeze_panes = "E5"
        print(f"{n_over} pairings over the COI limit: "
              + ", ".join(pr["Plan no."][pr["COI limit"] == "OVER LIMIT"]))

    for ws in wb:
        page(ws, landscape=ws.title not in ("EBVs", "Trend"))
    Path(a.outdir).mkdir(parents=True, exist_ok=True)
    out = Path(a.outdir) / f"LAB_hip_evaluation_{a.release}_release.xlsx"
    wb.save(out)
    print(f"{len(mv)} movers. Wrote {out}")


if __name__ == "__main__":
    main()
