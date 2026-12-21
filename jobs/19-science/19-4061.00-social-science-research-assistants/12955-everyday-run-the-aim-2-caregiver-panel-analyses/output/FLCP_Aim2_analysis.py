"""
Finger Lakes Caregiver Panel (FLCP), Aim 2 analyses
Follows FLCP_Aim2_analysis_plan_v1.2 (November 4, 2026), in the plan's order.

Reads the locked release v3 CSV, makes every recode here, runs every analysis,
and writes the results workbook. Nothing in the workbook is typed by hand: the
numbers in the Summary sentences are taken from the same objects as the tables.

To run (both arguments are optional; defaults are the two file names below,
looked for in the current folder):

    python FLCP_Aim2_analysis.py FLCP_W1W2_analysis_v3.csv FLCP_Aim2_results.xlsx

Needs Python 3.10 or later with pandas, numpy, scipy, statsmodels and openpyxl.
Versions used are printed when the script runs.

Contents
  1  Read the file and confirm it against README_v3.txt
  2  Recodes and scale scores (codebook v3)
  3  Analytic sample
  4  Analyses, Tables 1 to 7
  5  Workbook
"""
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.pagebreak import Break

CSV = sys.argv[1] if len(sys.argv) > 1 else "FLCP_W1W2_analysis_v3.csv"
XLSX = sys.argv[2] if len(sys.argv) > 2 else "FLCP_Aim2_results.xlsx"
ALPHA = .05


# =============================================================================
# 1  READ THE FILE AND CONFIRM IT AGAINST README_v3.txt
# =============================================================================
d = pd.read_csv(CSV)
assert d.shape == (314, 49) and d.caseid.is_unique
assert round(d.cg_age.mean(), 2) == 62.67
assert round(d.behav.mean(), 2) == 7.68
assert round(d.ads_days.mean(), 2) == 1.23 and (d.ads_days == 0).sum() == 129
assert d.w2stat.value_counts().to_dict() == {1: 249, 2: 23, 3: 20, 4: 22}


# =============================================================================
# 2  RECODES AND SCALE SCORES
# =============================================================================
def valid(col):
    """Negative numbers are missing codes in every field."""
    return d[col].where(d[col] >= 0).astype(float)


def indicator(col, codes):
    """1 if the value is in codes, 0 if not, missing if col is missing."""
    v = valid(col)
    return v.isin(codes).astype(float).where(v.notna())


def items(cols, reverse, constant):
    """Item answers with missing codes blanked and the named items reversed."""
    x = d[cols].where(d[cols] >= 0).astype(float)
    for c in reverse:
        x[c] = constant - x[c]
    return x


# CES-D-10: reverse items 5 and 8 (3 minus value). Score if 8 or more of 10
# items are answered: mean of answered items x 10, not rounded. 0-30, higher =
# more depressive symptoms.
cesd_items = {w: items([f"cd{w}_{i}" for i in range(1, 11)],
                       [f"cd{w}_5", f"cd{w}_8"], 3) for w in (1, 2)}
for w in (1, 2):
    n_ans = cesd_items[w].notna().sum(axis=1)
    d[f"cesd{w}"] = (cesd_items[w].sum(axis=1) * 10 / n_ans).where(n_ans >= 8)
    d[f"cesd{w}_10"] = (d[f"cesd{w}"] >= 10).astype(float).where(d[f"cesd{w}"].notna())

# Perceived support: reverse item 4 (5 minus value). Score if 5 or more of 6
# items are answered: mean of answered items. 1-4, higher = more support.
ss_items = items([f"ss{i}" for i in range(1, 7)], ["ss4"], 5)
n_ans = ss_items.notna().sum(axis=1)
d["support"] = (ss_items.sum(axis=1) / n_ans).where(n_ans >= 5)

d["age"] = valid("cg_age")
d["female"] = indicator("cg_sex", [2])
d["white"] = indicator("cg_race", [1])
d["black"] = indicator("cg_race", [2])
d["hisp_other"] = indicator("cg_race", [3, 4])
d["ba"] = indicator("cg_educ", [4, 5])
d["spouse"] = indicator("relation", [1])
d["child"] = indicator("relation", [2])
d["other_rel"] = indicator("relation", [3])
d["employed"] = indicator("cg_employ", [1, 2])
d["coresident"] = indicator("coreside", [1])
d["hours"] = valid("carehrs")
d["hours10"] = d.hours / 10
d["dementia"] = indicator("cr_dem", [1])
d["adl_n"] = valid("adl")
d["behavior"] = valid("behav")
d["days"] = valid("ads_days")
d["race3"] = valid("cg_race").map({1: 1, 2: 2, 3: 3, 4: 3})
d["rel3"] = valid("relation")
d["income5"] = valid("hhinc").replace({6: 5})      # top two categories combined
d["health"] = valid("srhealth")


# =============================================================================
# 3  ANALYTIC SAMPLE (plan section 2)
# =============================================================================
# Predictors in Model 4, as (label, source variable used to judge missingness)
PRED = [("W1 CES-D-10", "cesd1"), ("Age", "age"), ("Female", "female"),
        ("Race/ethnicity", "race3"), ("Bachelor's degree or higher", "ba"),
        ("Relationship to care recipient", "rel3"), ("Employed", "employed"),
        ("Lives with care recipient", "coresident"), ("Hours of care", "hours"),
        ("Dementia", "dementia"), ("ADL help", "adl_n"),
        ("Behavior problems", "behavior"), ("Perceived support", "support"),
        ("Adult day services", "days")]

interviewed = d.w2stat == 1
has_w2 = interviewed & d.cesd2.notna()
flow, keep = [], has_w2.copy()                     # sequential losses
for label, var in PRED:
    drop = keep & d[var].isna()
    if drop.sum():
        flow.append((label, int(drop.sum()), int(keep.sum() - drop.sum())))
    keep &= ~drop
a = d[keep].copy()
N = len(a)

BEH_MEAN, BEH_SD = a.behavior.mean(), a.behavior.std()
DAY_MEAN = a.days.mean()
a["behavior_c"] = a.behavior - BEH_MEAN
a["days_c"] = a.days - DAY_MEAN
a["product"] = a.behavior_c * a.days_c
a["use"] = a.days > 0


# =============================================================================
# 4  ANALYSES
# =============================================================================
# ---- Table 1: Cronbach's alpha, cases with every item answered --------------
def cronbach(x):
    x = x.dropna()
    k = x.shape[1]
    return len(x), k / (k - 1) * (1 - x.var().sum() / x.sum(axis=1).var())


alpha_w1, alpha_w2, alpha_ss = map(cronbach, (cesd_items[1], cesd_items[2], ss_items))


# ---- Tables 2 and 3: group comparisons --------------------------------------
def welch(x1, x2):
    """Welch t test, group 1 minus group 2, and Cohen's d with the pooled SD."""
    x1, x2 = x1.dropna(), x2.dropna()
    t = stats.ttest_ind(x1, x2, equal_var=False)
    n1, n2 = len(x1), len(x2)
    sp = np.sqrt(((n1 - 1) * x1.var() + (n2 - 1) * x2.var()) / (n1 + n2 - 2))
    return dict(test="Welch t", stat=t.statistic, df=t.df, p=t.pvalue,
                es="d", esv=(x1.mean() - x2.mean()) / sp)


def chisq(var, group):
    """Pearson chi-square, no continuity correction, and Cramer's V."""
    tab = pd.crosstab(var, group)
    c = stats.chi2_contingency(tab, correction=False)
    v = np.sqrt(c.statistic / (tab.values.sum() * (min(tab.shape) - 1)))
    return dict(test="Chi-square", stat=c.statistic, df=c.dof, p=c.pvalue,
                es="V", esv=v, min_exp=c.expected_freq.min())


g2 = interviewed
attr = {v: welch(d.loc[g2, v], d.loc[~g2, v])
        for v in ("cesd1", "age", "hours", "adl_n", "behavior", "support", "days")}
attr |= {v: chisq(d[v], g2) for v in
         ("female", "race3", "ba", "rel3", "employed", "coresident", "dementia")}
# Same comparisons without the 22 cases not eligible for W2 (w2stat = 4)
elig = d.w2stat != 4
attr_elig = {v: (welch(d.loc[g2, v], d.loc[~g2 & elig, v]) if r["test"] == "Welch t"
                 else chisq(d.loc[elig, v], g2[elig])) for v, r in attr.items()}

u = a.use
desc = {v: welch(a.loc[u, v], a.loc[~u, v])
        for v in ("cesd1", "cesd2", "age", "hours", "adl_n", "behavior", "support")}
desc |= {v: chisq(a[v], u) for v in
         ("cesd1_10", "cesd2_10", "female", "race3", "ba", "rel3", "employed",
          "coresident", "dementia", "income5", "health")}

# ---- Table 4: Pearson correlations ------------------------------------------
CORR = [("W2 CES-D-10", "cesd2"), ("W1 CES-D-10", "cesd1"),
        ("Adult day services, days per week", "days"), ("Behavior problems", "behavior"),
        ("ADL help", "adl_n"), ("Hours of care per week", "hours"),
        ("Perceived support", "support"), ("Caregiver age", "age")]
r_mat = {(i, j): stats.pearsonr(a[CORR[i][1]], a[CORR[j][1]])
         for i in range(len(CORR)) for j in range(i)}

# ---- Table 5: OLS, Models 1 to 4 --------------------------------------------
BLOCKS = [["cesd1", "age", "female", "black", "hisp_other", "ba", "child", "other_rel", "employed"],
          ["coresident", "hours10", "dementia", "adl_n", "behavior_c"],
          ["support", "days_c"], ["product"]]
CONTINUOUS = ["cesd1", "age", "hours10", "adl_n", "behavior_c", "support", "days_c"]
ols, change, terms = [], [], []
for block in BLOCKS:
    terms = terms + block
    m = sm.OLS(a.cesd2, sm.add_constant(a[terms])).fit()
    r2_prev, df_prev = (ols[-1].rsquared, ols[-1].df_resid) if ols else (0., N - 1)
    dr2, df1 = m.rsquared - r2_prev, df_prev - m.df_resid
    F = (dr2 / df1) / ((1 - m.rsquared) / m.df_resid)
    change.append(dict(dr2=dr2, F=F, df1=int(df1), df2=int(m.df_resid),
                       p=stats.f.sf(F, df1, m.df_resid)))
    ols.append(m)
m1, m2, m3, m4 = ols
X4 = sm.add_constant(a[terms])


def beta(m, v):
    return m.params[v] * a[v].std() / a.cesd2.std()


# ---- Table 6: simple slopes and checks on Model 4 ---------------------------
slopes = {}
if m4.pvalues["product"] < ALPHA:
    for k in (-1, 0, 1):
        c = np.zeros(len(X4.columns))
        c[X4.columns.get_loc("days_c")] = 1
        c[X4.columns.get_loc("product")] = k * BEH_SD
        t = m4.t_test(c)
        lo, hi = t.conf_int()[0]
        slopes[k] = dict(b=t.effect[0], se=t.sd[0][0], lo=lo, hi=hi,
                         t=t.tvalue[0][0], p=float(t.pvalue))

vif = {v: variance_inflation_factor(X4.values, i)
       for i, v in enumerate(X4.columns) if v != "const"}
bp_lm, bp_p, _, _ = het_breuschpagan(m4.resid, X4)          # Koenker form, n x R2
sw = stats.shapiro(m4.resid)
infl = m4.get_influence()
stud = infl.resid_studentized_external
cooks = infl.cooks_distance[0]
hc3 = m4.get_robustcov_results("HC3", use_t=True)
hc3_tab = pd.DataFrame(dict(se=hc3.bse, lo=hc3.conf_int()[:, 0],
                            hi=hc3.conf_int()[:, 1], p=hc3.pvalues), index=X4.columns)
kept = cooks <= 4 / N
N_REMOVED, N_KEPT = int((~kept).sum()), int(kept.sum())
trim = sm.OLS(a.cesd2[kept], X4[kept]).fit()                # original centering

# ---- Table 7: logistic regression -------------------------------------------
LOGIT = ["cesd1", "age", "female", "child", "other_rel", "behavior", "support", "days"]
XL = sm.add_constant(a[LOGIT])
lg = sm.Logit(a.cesd2_10, XL).fit(disp=0)
assert lg.mle_retvals["converged"]
EVENTS = int(a.cesd2_10.sum())
cox_snell = 1 - np.exp(2 * (lg.llnull - lg.llf) / N)
nagelkerke = cox_snell / (1 - np.exp(2 * lg.llnull / N))


def average_probability(days):
    """Mean predicted probability with days fixed, and its gradient."""
    x = XL.assign(days=float(days))
    p = lg.predict(x)
    return p.mean(), (x.mul(p * (1 - p), axis=0)).mean().values


def delta(est, grad):
    se = np.sqrt(grad @ lg.cov_params().values @ grad)
    return dict(est=est, se=se, lo=est - stats.norm.ppf(.975) * se,
                hi=est + stats.norm.ppf(.975) * se)


(p0, gr0), (p3, gr3) = average_probability(0), average_probability(3)
pp0, pp3, ppd = delta(p0, gr0), delta(p3, gr3), delta(p3 - p0, gr3 - gr0)

# Not in the plan: OLS on the total score with the Table 7 predictors, to see
# whether the shorter predictor list explains why Tables 5 and 7 differ.
short = sm.OLS(a.cesd2, XL).fit()


# =============================================================================
# 5  WORKBOOK
# =============================================================================
# ---- Number formats (plan section 5) ----------------------------------------
F0, F1, F2, F3 = "0", "0.0", "0.00", "0.000"
R3 = ".000"                                # r, beta, R2, alpha, probabilities
PF = '[<0.001]"< .001";.000'               # p


def txt(x, k=2, lead=True):
    """Number as text, rounded the way Excel displays it."""
    s = str(Decimal(repr(round(float(x), 12))).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))
    return s if lead else s.replace("0.", ".", 1)


def ptxt(p):
    return "p < .001" if p < .001 else "p = " + txt(p, 3, False)


def ci(lo, hi, k=2):
    return f"95% CI {txt(lo, k)} to {txt(hi, k)}"


FONT = "Calibri"
thin, med = Side(style="thin", color="808080"), Side(style="medium", color="000000")
SHADE = PatternFill("solid", fgColor="E7ECF2")
wb = Workbook()
wb.remove(wb.active)


class Sheet:
    """Writes one table to one sheet, row by row."""

    def __init__(self, name, title, sample, widths, landscape=True):
        self.ws = wb.create_sheet(name)
        self.ncol, self.r, self.widths = len(widths), 1, widths
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        ws = self.ws
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape" if landscape else "portrait"
        ws.page_setup.paperSize = 1
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_margins.left = ws.page_margins.right = .5
        ws.page_margins.top, ws.page_margins.bottom, ws.page_margins.footer = .5, .75, .35
        ws.oddFooter.center.text = "&A, page &P of &N"
        self.text(title, bold=True, size=13)
        if sample:
            self.text(sample)
            self.r += 1

    def text(self, s, bold=False, size=10, italic=False, first=1):
        """Text across the full width, wrapped, with the row height set to fit."""
        ws, r = self.ws, self.r
        ws.merge_cells(start_row=r, start_column=first, end_row=r, end_column=self.ncol)
        c = ws.cell(r, first, s)
        c.font = Font(name=FONT, size=size, bold=bold, italic=italic)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        per_line = sum(self.widths[first - 1:]) * 1.12 * 10 / size
        ws.row_dimensions[r].height = (size * 1.42) * max(1, int(np.ceil(len(s) / per_line)))
        self.r += 1

    def panel(self, s):
        if self.r > 4:
            self.r += 1
        self.text(s, bold=True, size=11)

    def head(self, cells, spans=None, lines=1):
        """Column heads. spans: [(first, last, text)] for a row of group heads."""
        ws = self.ws
        if spans:
            for c in range(1, self.ncol + 1):
                ws.cell(self.r, c).fill = SHADE
                ws.cell(self.r, c).border = Border(top=med)
            for a_, b_, s in spans:
                ws.merge_cells(start_row=self.r, start_column=a_, end_row=self.r, end_column=b_)
                ws.cell(self.r, a_, s).font = Font(name=FONT, size=10, bold=True)
                ws.cell(self.r, a_).alignment = Alignment(horizontal="center", vertical="center")
                for c in range(a_, b_ + 1):
                    ws.cell(self.r, c).border = Border(top=med, bottom=thin)
            self.r += 1
        for c in range(1, self.ncol + 1):
            cell = ws.cell(self.r, c, cells[c - 1] if c <= len(cells) else None)
            cell.font = Font(name=FONT, size=10, bold=True)
            cell.fill = SHADE
            cell.alignment = Alignment(horizontal="left" if c == 1 else "center",
                                       vertical="center", wrap_text=True)
            cell.border = Border(top=None if spans else med, bottom=thin)
        ws.row_dimensions[self.r].height = 14.5 * lines
        self.r += 1

    def row(self, label, cells=(), indent=0, bold=False):
        """cells: values, or (value, number format) pairs."""
        ws = self.ws
        c = ws.cell(self.r, 1, label)
        c.font = Font(name=FONT, size=10, bold=bold)
        c.alignment = Alignment(horizontal="left", indent=indent, wrap_text=True, vertical="center")
        if len(label) + 2 * indent > self.widths[0] * 1.2:
            ws.row_dimensions[self.r].height = 28
        for i, v in enumerate(cells, 2):
            v, f = v if isinstance(v, tuple) else (v, None)
            if v is None:
                continue
            if isinstance(v, (np.floating, np.integer)):
                v = v.item()
            x = ws.cell(self.r, i, v)
            x.font = Font(name=FONT, size=10, bold=bold)
            x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            if f:
                x.number_format = f
        self.r += 1

    def rule(self):
        for c in range(1, self.ncol + 1):
            cell = self.ws.cell(self.r - 1, c)
            cell.border = Border(top=cell.border.top, bottom=med)

    def notes(self, *lines):
        self.rule()
        self.r += 1
        for i, s in enumerate(lines):
            self.text(("Note. " if i == 0 else "") + s, size=9)


# The Summary is filled in last but comes first in the workbook.
S = Sheet("Summary", "FLCP Aim 2: adult day services and caregivers' depressive symptoms at six months",
          None, [5, 100, 13], landscape=False)
S.ws.page_setup.fitToHeight = 1

# ---- Table 1 ----------------------------------------------------------------
T = Sheet("Table 1", "Table 1. Sample flow and reliability",
          f"Released file N = {len(d)}; analytic sample N = {N}.", [58, 17, 19, 20], landscape=False)
T.ws.page_setup.fitToHeight = 1
T.panel("A. From the released file to the analytic sample")
T.head(["Step", "Cases lost", "Cases remaining"])
T.row("Cases in the released file (v3)", [None, len(d)])
T.row("Not interviewed at W2", [int((~interviewed).sum()), int(interviewed.sum())])
for code, s in ((2, "Refused"), (3, "Not located"), (4, "Care recipient died or moved to a nursing facility")):
    T.row(s, [int((d.w2stat == code).sum())], indent=2)
T.row("Interviewed, but W2 CES-D-10 could not be scored (fewer than 8 of 10 items answered)",
      [int((interviewed & ~has_w2).sum()), int(has_w2.sum())])
T.row("Missing on a predictor in Model 4", [int(has_w2.sum()) - N, N])
for label, lost, left in flow:
    T.row(label, [lost], indent=2)
T.row("Analytic sample (Tables 3 to 7)", [None, N], bold=True)
T.rule()

T.panel("B. Cases missing on each predictor in Model 4")
T.head(["Predictor", f"All cases\n(N = {len(d)})", f"Interviewed at W2\n(N = {interviewed.sum()})",
        f"Valid W2 CES-D-10\n(N = {has_w2.sum()})"], lines=2)
bases = (d, d[interviewed], d[has_w2])
for label, var in PRED:
    T.row(label, [int(b[var].isna().sum()) for b in bases])
T.row("Missing on one or more", [int(b[[v for _, v in PRED]].isna().any(axis=1).sum()) for b in bases], bold=True)
T.rule()

T.panel("C. Internal consistency (Cronbach's alpha), all cases with every item answered")
T.head(["Scale", "Items", "n", "Cronbach's alpha"])
for s, k, (n_, al) in (("CES-D-10, W1", 10, alpha_w1), ("CES-D-10, W2", 10, alpha_w2),
                       ("Perceived support, W1", 6, alpha_ss)):
    T.row(s, [k, n_, (al, R3)])
gap = (pd.to_datetime(a.w2date) - pd.to_datetime(a.w1date)).dt.days
no_overlap = sum(x[1] for x in flow) == sum(int(d.loc[has_w2, v].isna().sum()) for _, v in PRED)
T.notes("W1 = Wave 1; W2 = Wave 2. CES-D-10 = 10-item Center for Epidemiologic Studies Depression Scale. "
        "Items 5 and 8 of the CES-D-10 and item 4 of the support scale were reversed before scoring and before alpha was computed.",
        f"The three cases without a W2 CES-D-10 score are the three interviews that broke off during the scale. "
        + ("No case in the valid-W2 column of Panel B is missing on more than one predictor, so the losses in Panel A do not depend on the order in which predictors are checked."
           if no_overlap else "Losses in Panel A are taken in the order listed."),
        f"In the analytic sample the W2 interview came {int(gap.min())} to {int(gap.max())} days after the W1 interview (median {int(gap.median())} days).")


# ---- Tables 2 and 3: row writers --------------------------------------------
def test_cells(t):
    return [t["test"], (t["stat"], F2), (t["df"], F1 if t["test"] == "Welch t" else F0),
            (t["p"], PF), t["es"], (t["esv"], F2)]


def mean_cells(x, with_n):
    x = x.dropna()
    return ([len(x)] if with_n else []) + [(x.mean(), F2), (x.std(), F2)]


def count_cells(x, code, with_n):
    x = x.dropna()
    return ([len(x)] if with_n else []) + [int((x == code).sum()), ((x == code).mean() * 100, F1)]


def compare(T, frame, groups, tests, rows, with_n):
    """rows: (kind, label, variable, codes). kind is mean, yes or cats."""
    for kind, label, v, cats in rows:
        xs = [frame.loc[g, v] for g in groups]
        if kind == "mean":
            T.row(label, sum((mean_cells(x, with_n) for x in xs), []) + test_cells(tests[v]))
        elif kind == "yes":
            T.row(label, sum((count_cells(x, 1, with_n) for x in xs), []) + test_cells(tests[v]))
        else:
            blank = sum(([int(x.notna().sum()), None, None] if with_n else [None, None] for x in xs), [])
            T.row(label, blank + test_cells(tests[v]))
            for code, s in cats:
                T.row(s, sum((([None] if with_n else []) + count_cells(x, code, False) for x in xs), []), indent=2)


RACE = [(1, "White, non-Hispanic"), (2, "Black, non-Hispanic"), (3, "Hispanic or other")]
REL = [(1, "Spouse or partner"), (2, "Adult child"), (3, "Other relative or friend")]
PRED_ROWS = [("mean", "Caregiver age, years: mean, SD", "age", None),
             ("yes", "Female: n, %", "female", None),
             ("cats", "Race/ethnicity: n, %", "race3", RACE),
             ("yes", "Bachelor's degree or higher: n, %", "ba", None),
             ("cats", "Relationship to care recipient: n, %", "rel3", REL),
             ("yes", "Employed full or part time: n, %", "employed", None),
             ("yes", "Lives with care recipient: n, %", "coresident", None),
             ("mean", "Hours of care per week: mean, SD", "hours", None),
             ("yes", "Care recipient has dementia: n, %", "dementia", None),
             ("mean", "ADL help, 0–6 ADLs: mean, SD", "adl_n", None),
             ("mean", "Behavior problems, 0–24: mean, SD", "behavior", None),
             ("mean", "Perceived support, 1–4: mean, SD", "support", None)]

# ---- Table 2 ----------------------------------------------------------------
n_in, n_out = int(g2.sum()), int((~g2).sum())
T = Sheet("Table 2", "Table 2. Attrition: W1 characteristics of cases interviewed and not interviewed at W2",
          f"N = {len(d)}: {n_in} interviewed at W2, {n_out} not interviewed. Available cases; the valid n is shown for each characteristic.",
          [42, 8, 10, 9, 8, 10, 9, 12, 9, 8, 9, 7, 8])
T.head(["W1 characteristic", "Valid n", "Mean or n", "SD or %", "Valid n", "Mean or n", "SD or %",
        "Test", "Statistic", "df", "p", "Effect size", "Value"],
       [(2, 4, f"Interviewed at W2 (n = {n_in})"), (5, 7, f"Not interviewed (n = {n_out})"),
        (8, 13, "Comparison")], lines=2)
T.ws.freeze_panes = T.ws.cell(T.r, 2)
compare(T, d, [g2, ~g2], attr,
        [("mean", "W1 CES-D-10, 0–30: mean, SD", "cesd1", None)] + PRED_ROWS
        + [("mean", "Adult day services, days per week: mean, SD", "days", None)], True)
sig_all = [v for v in attr if attr[v]["p"] < ALPHA]
sig_el = [v for v in attr if attr_elig[v]["p"] < ALPHA]
assert sorted(sig_all) == ["adl_n", "support"] and sig_el == ["support"]    # the last note says this
T.notes("Percentages are of valid cases. Welch t = Welch's t test, with Cohen's d (pooled SD). Chi-square = Pearson chi-square without continuity correction, with Cramér's V. "
        "t and d are interviewed minus not interviewed. Higher scores mean more depressive symptoms, more ADL help needed, more behavior problems and more support. "
        "For race/ethnicity and relationship, one test covers all three groups.",
        "Adult day services is the mean days per week from W1 to W2. For cases not interviewed at W2 it runs only to the date the case left the panel.",
        f"The {n_out} cases not interviewed include {int((~elig).sum())} whose care recipient died or moved to a nursing facility; the protocol did not count them as eligible for the W2 interview. "
        f"With those {int((~elig).sum())} left out (n = {int((~g2 & elig).sum())} not interviewed), ADL help no longer differs ({ptxt(attr_elig['adl_n']['p'])}), "
        f"perceived support still does ({ptxt(attr_elig['support']['p'])}), and no other characteristic reaches p < .05.")

# ---- Table 3 ----------------------------------------------------------------
n_no, n_any = int((~u).sum()), int(u.sum())
T = Sheet("Table 3", "Table 3. Description of the analytic sample, by use of adult day services",
          f"N = {N}: {n_no} with no use (0 days), {n_any} with any use (more than 0 days) between W1 and W2.",
          [44, 10, 9, 10, 9, 10, 9, 12, 9, 8, 9, 7, 8])
T.ws.page_setup.fitToHeight = 1
T.head(["Characteristic", "Mean or n", "SD or %", "Mean or n", "SD or %", "Mean or n", "SD or %",
        "Test", "Statistic", "df", "p", "Effect size", "Value"],
       [(2, 3, f"All cases (N = {N})"), (4, 5, f"No use (n = {n_no})"), (6, 7, f"Any use (n = {n_any})"),
        (8, 13, "Any use compared with no use")], lines=2)
T.ws.freeze_panes = T.ws.cell(T.r, 2)
everyone = pd.Series(True, index=a.index)
gs = [everyone, ~u, u]
compare(T, a, gs, desc,
        [("mean", "W1 CES-D-10, 0–30: mean, SD", "cesd1", None),
         ("yes", "W1 CES-D-10 of 10 or above: n, %", "cesd1_10", None),
         ("mean", "W2 CES-D-10, 0–30: mean, SD", "cesd2", None),
         ("yes", "W2 CES-D-10 of 10 or above: n, %", "cesd2_10", None)] + PRED_ROWS, False)
T.row("Adult day services, days per week: mean, SD",
      [(a.days.mean(), F2), (a.days.std(), F2), (0., F2), (0., F2),
       (a.days[u].mean(), F2), (a.days[u].std(), F2), "Not tested"])
inc_n = [int(a.income5[g].notna().sum()) for g in gs]
compare(T, a, gs, desc,
        [("cats", f"Household income last year (n = {inc_n[0]}; {inc_n[1]} no use, {inc_n[2]} any use): n, %", "income5",
          [(1, "Under $25,000"), (2, "$25,000–49,999"), (3, "$50,000–74,999"),
           (4, "$75,000–99,999"), (5, "$100,000 or more")]),
         ("cats", "Self-rated health: n, %", "health",
          [(1, "Excellent"), (2, "Very good"), (3, "Good"), (4, "Fair"), (5, "Poor")])], False)
min_exp = min(t["min_exp"] for t in desc.values() if "min_exp" in t)
T.notes("All characteristics were measured at W1 except the W2 CES-D-10 and adult day services (mean days per week from W1 to W2, from attendance records). "
        "Welch t = Welch's t test, with Cohen's d (pooled SD). Chi-square = Pearson chi-square without continuity correction, with Cramér's V. t and d are any use minus no use. "
        "Higher scores mean more depressive symptoms, more ADL help needed, more behavior problems and more support. For characteristics with several categories, one test covers all categories.",
        f"Income was refused or not known for {N - inc_n[0]} of the {N} cases; income percentages and the test use the {inc_n[0]} who reported it. The top two income categories are combined. "
        f"The smallest expected count in any chi-square test is {txt(min_exp, 1)}.",
        "Days per week was not tested because it defines the two groups.")

# ---- Table 4 ----------------------------------------------------------------
k = len(CORR)
T = Sheet("Table 4", "Table 4. Pearson correlations in the analytic sample", f"N = {N} for every correlation.",
          [40] + [10] * k)
for panel, idx, fmt in (("A. Pearson correlation (r)", 0, R3), ("B. Two-sided p value", 1, PF)):
    T.panel(panel)
    T.head(["Variable"] + [str(i + 1) for i in range(k)])
    for i, (label, _) in enumerate(CORR):
        T.row(f"{i + 1}. {label}", [(r_mat[i, j][idx], fmt) for j in range(i)] + ["—"])
    if idx == 0:
        T.rule()
T.notes("Column numbers refer to the numbered rows. Each p value is from the t test of r = 0 with "
        f"{N - 2} degrees of freedom. Correlations are not adjusted for other variables. "
        "Higher scores mean more depressive symptoms, more behavior problems, more ADL help needed and more support.")

# ---- Table 5 ----------------------------------------------------------------
NAME = {"cesd1": "W1 CES-D-10 (points)", "age": "Caregiver age (years)", "female": "Female",
        "black": "Black, non-Hispanic (vs. White)", "hisp_other": "Hispanic or other (vs. White)",
        "ba": "Bachelor's degree or higher", "child": "Adult child (vs. spouse or partner)",
        "other_rel": "Other relative or friend (vs. spouse or partner)", "employed": "Employed full or part time",
        "coresident": "Lives with care recipient", "hours10": "Hours of care (per 10 hours per week)",
        "dementia": "Care recipient has dementia", "adl_n": "ADL help (number of ADLs, 0–6)",
        "behavior_c": "Behavior problems (points, centered)", "support": "Perceived support (points, 1–4)",
        "days_c": "Adult day services (days per week, centered)",
        "product": "Day services × behavior problems", "const": "Intercept",
        "behavior": "Behavior problems (points, 0–24)", "days": "Adult day services (days per week)"}
T = Sheet("Table 5", "Table 5. Ordinary least squares regression of W2 CES-D-10, Models 1 to 4",
          f"N = {N} in every model. Outcome: W2 CES-D-10 total, 0–30 points; higher = more depressive symptoms.",
          [60] + [8.5] * 12)
ORDER = sum(BLOCKS, [])


def coef_cells(m, v):
    if v not in m.params:
        return [None] * 6
    f = F3 if v == "product" else F2
    lo, hi = m.conf_int().loc[v]
    b = (beta(m, v), R3) if v in CONTINUOUS else "—"
    return [(m.params[v], f), (m.bse[v], f), (lo, f), (hi, f), (m.pvalues[v], PF), b]


BLOCK_HEAD = ["Block 1: starting symptoms and background", "Block 2: caregiving situation",
              "Block 3: support and day services", "Block 4: interaction"]
for panel, left, right in (("A. Models 1 and 2", 0, 1), ("B. Models 3 and 4", 2, 3)):
    if left:
        T.ws.row_breaks.append(Break(id=T.r - 1))
    T.panel(panel)
    T.head(["Predictor"] + ["b", "SE", "95% CI lower", "95% CI upper", "p", "β"] * 2,
           [(2, 7, f"Model {left + 1} (N = {N})"), (8, 13, f"Model {right + 1} (N = {N})")], lines=2)
    for bi in range(right + 1):
        T.row(BLOCK_HEAD[bi], bold=True)
        for v in BLOCKS[bi]:
            T.row(NAME[v], coef_cells(ols[left], v) + coef_cells(ols[right], v), indent=1)
    T.row("Intercept", coef_cells(ols[left], "const") + coef_cells(ols[right], "const"))
    T.rule()
T.panel("C. Model fit and F test of the change")
T.head(["Model", "N", "R²", "Adjusted R²", "Change in R²", "F for change", "df 1", "df 2", "p"], lines=2)
for i, (m, c) in enumerate(zip(ols, change)):
    T.row(f"Model {i + 1}: " + ["Block 1", "adds Block 2", "adds Block 3", "adds Block 4"][i],
          [int(m.nobs), (m.rsquared, R3), (m.rsquared_adj, R3), (c["dr2"], R3), (c["F"], F2), c["df1"], c["df2"], (c["p"], PF)])
T.notes("b = unstandardized coefficient, in CES-D-10 points per unit of the predictor; SE = standard error; CI = confidence interval; β = standardized coefficient, given for continuous predictors other than the product term. "
        "p values are from two-sided t tests of b = 0. Change for Model 1 is from a model with the intercept only. Yes/no predictors are coded 1 = yes, 0 = no.",
        f"Behavior problems and adult day services are centered at their means in the analytic sample ({txt(BEH_MEAN)} points and {txt(DAY_MEAN)} days per week). "
        "In Model 4 the coefficient for day services is therefore the slope for a caregiver at the mean level of behavior problems, not an overall effect, and the coefficient for behavior problems is the slope at the mean days of day services.")

# ---- Table 6 ----------------------------------------------------------------
T = Sheet("Table 6", "Table 6. Interaction of adult day services with behavior problems, and checks on Model 4",
          f"N = {N}, except where cases with high influence are removed (n = {N_KEPT}). Outcome: W2 CES-D-10 total, 0–30 points.",
          [45] + [9] * 12)
T.panel("A. Slope of adult day services at three levels of behavior problems (Model 4)")
T.head(["Level of behavior problems", "Score", "b", "SE", "95% CI lower", "95% CI upper", "t", "df", "p"], lines=2)
for q, s in ((-1, "One SD below the mean"), (0, "At the mean"), (1, "One SD above the mean")):
    if q in slopes:
        x = slopes[q]
        T.row(s, [(BEH_MEAN + q * BEH_SD, F2), (x["b"], F2), (x["se"], F2), (x["lo"], F2), (x["hi"], F2),
                  (x["t"], F2), int(m4.df_resid), (x["p"], PF)])
T.rule()
T.panel("B. Model 4 with ordinary standard errors, with HC3 standard errors, and without cases of high influence")
T.head(["Predictor", "b", "SE", "p", "SE", "95% CI lower", "95% CI upper", "p", "b", "SE", "95% CI lower", "95% CI upper", "p"],
       [(2, 4, f"As in Table 5 (N = {N})"), (5, 8, f"HC3 (N = {N}; b as at left)"),
        (9, 13, f"Cook's distance > 4/N removed (n = {N_KEPT})")], lines=2)
for v in ORDER + ["const"]:
    f, h, c = (F3 if v == "product" else F2), hc3_tab.loc[v], trim.conf_int().loc[v]
    T.row(NAME[v], [(m4.params[v], f), (m4.bse[v], f), (m4.pvalues[v], PF),
                    (h.se, f), (h.lo, f), (h.hi, f), (h.p, PF),
                    (trim.params[v], f), (trim.bse[v], f), (c[0], f), (c[1], f), (trim.pvalues[v], PF)])
T.rule()
T.ws.row_breaks.append(Break(id=T.r - 1))
T.panel("C. Tests and residual checks (Model 4)")
T.head(["Check", "Value", "df", "p", "Reading"])
bp_ok, sw_ok = bp_p >= ALPHA, sw.pvalue >= ALPHA


def check(label, cells, reading):
    T.row(label, cells)
    r = T.r - 1
    T.ws.merge_cells(start_row=r, start_column=5, end_row=r, end_column=13)
    c = T.ws.cell(r, 5, reading)
    c.font, c.alignment = Font(name=FONT, size=10), Alignment(vertical="center", wrap_text=True)


hr = T.r - 1
T.ws.merge_cells(start_row=hr, start_column=5, end_row=hr, end_column=13)
T.ws.cell(hr, 5).alignment = Alignment(horizontal="left", vertical="center")
check("Breusch–Pagan test (Koenker's form), chi-square", [(bp_lm, F2), int(m4.df_model), (bp_p, PF)],
      "No evidence of heteroscedasticity" if bp_ok else "Evidence of heteroscedasticity; rely on HC3")
check("Shapiro–Wilk test of the residuals, W", [(sw.statistic, R3), None, (sw.pvalue, PF)],
      "No significant departure from a normal distribution" if sw_ok else "Residuals depart from a normal distribution")
check("Skewness of the residuals", [(stats.skew(m4.resid), F2)], "0 = symmetric")
check("Excess kurtosis of the residuals", [(stats.kurtosis(m4.resid), F2)], "0 = normal distribution")
check("Largest studentized residual, absolute value", [(np.abs(stud).max(), F2)],
      f"{int((np.abs(stud) > 3).sum())} cases above 3")
check("Largest Cook's distance", [(cooks.max(), F3)], f"Cutoff 4/N = {txt(4 / N, 3)}")
check("Cases with Cook's distance above 4/N", [N_REMOVED], f"Removed in the last columns of Panel B, leaving n = {N_KEPT}")
T.rule()
T.panel("D. Variance inflation factors (Model 4)")
T.head(["Predictor", "VIF"])
for v in ORDER:
    T.row(NAME[v], [(vif[v], F2)])
T.notes(f"One SD of behavior problems is {txt(BEH_SD)} points in the analytic sample (mean {txt(BEH_MEAN)}). Slopes are CES-D-10 points per additional day per week of day services, tested with two-sided t tests. "
        "SE = standard error; CI = confidence interval; HC3 = heteroscedasticity-consistent standard errors, type 3; VIF = variance inflation factor.",
        f"The model without cases of high influence keeps the centering used for all {N} cases.")

# ---- Table 7 ----------------------------------------------------------------
T = Sheet("Table 7", "Table 7. Logistic regression of W2 CES-D-10 at 10 or above",
          f"N = {N}; {EVENTS} events (W2 CES-D-10 of 10 or above) and {N - EVENTS} non-events.",
          [50, 12, 12, 12, 12], landscape=False)
T.panel("A. Odds ratios")
T.head(["Predictor", "Odds ratio", "95% CI lower", "95% CI upper", "p"])
orci = np.exp(lg.conf_int())
for v in LOGIT:
    T.row(NAME[v], [(np.exp(lg.params[v]), F2), (orci.loc[v, 0], F2), (orci.loc[v, 1], F2), (lg.pvalues[v], PF)])
T.rule()
T.panel("B. Model fit")
T.head(["Measure", "Value"])
T.row("N", [N])
T.row("Number of events", [EVENTS])
T.row("Events per predictor (8 predictors)", [(EVENTS / len(LOGIT), F1)])
T.row("−2 log likelihood", [(-2 * lg.llf, F2)])
T.row("Nagelkerke R²", [(nagelkerke, R3)])
T.rule()
T.panel("C. Average predicted probability of a W2 CES-D-10 of 10 or above")
T.head(["Day services set for every case to", "Probability", "95% CI lower", "95% CI upper"])
for s, x in (("0 days per week", pp0), ("3 days per week", pp3), ("Difference, 3 days minus 0 days", ppd)):
    T.row(s, [(x["est"], R3), (x["lo"], R3), (x["hi"], R3)])
sc = short.conf_int().loc["days"]
T.notes("Odds ratios are per one unit of the predictor, shown in parentheses. Female, adult child and other relative or friend are coded 1 = yes, 0 = no. CI = confidence interval. p values are from two-sided Wald tests. "
        f"The intercept is {txt(lg.params['const'])} on the log-odds scale. Scores were compared with the cut point of 10 without rounding.",
        "Predicted probabilities average over all cases with the other predictors as observed; their confidence intervals use the delta method. The model has no product term, so it does not test whether the association differs by behavior problems.",
        f"Not in the plan: an ordinary least squares regression of the W2 CES-D-10 total on these same eight predictors (N = {N}) gives b = {txt(short.params['days'])} "
        f"for day services ({ci(sc[0], sc[1])}, {ptxt(short.pvalues['days'])}). The shorter list of predictors is therefore not why this table and Table 5 differ.")

# ---- Summary ----------------------------------------------------------------
b3, l3 = m3.params["days_c"], m3.conf_int().loc["days_c"]
lp = m4.conf_int().loc["product"]
# The wording below holds only for this pattern of results; stop if it changes.
assert b3 < 0 and m3.pvalues["days_c"] < ALPHA and m4.params["product"] < 0 and m4.pvalues["product"] < ALPHA
assert slopes[-1]["p"] >= ALPHA and max(slopes[0]["p"], slopes[1]["p"]) < ALPHA
assert hc3_tab.p["days_c"] < ALPHA and hc3_tab.p["product"] < ALPHA
assert trim.pvalues["days_c"] < ALPHA and trim.pvalues["product"] < ALPHA
assert min(trim.params["days_c"] / m4.params["days_c"], trim.params["product"] / m4.params["product"]) > 1
assert desc["cesd2"]["p"] >= ALPHA and r_mat[2, 0].pvalue >= ALPHA and lg.pvalues["days"] >= ALPHA
assert desc["cesd1"]["p"] < ALPHA and r_mat[2, 1].pvalue >= ALPHA
assert min(r_mat[3, 2].statistic, r_mat[3, 0].statistic) > .3 and np.exp(lg.params["days"]) < 1

mean = lambda v, g: txt(a.loc[g, v].mean())
sentences = [
    (f"With W1 symptoms and the other predictors held constant, caregivers whose relative attended adult day services more often had fewer depressive symptoms at W2: "
     f"each additional day per week went with a CES-D-10 score {txt(-b3)} points lower (Model 3: b = {txt(b3)}, {ci(*l3)}, {ptxt(m3.pvalues['days_c'])}), which supports H1.",
     "Table 5"),
    (f"The association was stronger where behavior problems were more frequent, which supports H2 (product term b = {txt(m4.params['product'], 3)}, {ci(lp[0], lp[1], 3)}, {ptxt(m4.pvalues['product'])}): "
     f"the slope per day was {txt(slopes[1]['b'])} points at one SD above the mean of behavior problems ({ptxt(slopes[1]['p'])}) and {txt(slopes[0]['b'])} at the mean ({ptxt(slopes[0]['p'])}), "
     f"but only {txt(slopes[-1]['b'])} at one SD below ({ptxt(slopes[-1]['p'])}), and this pattern held with HC3 standard errors and without the {N_REMOVED} cases of high influence.",
     "Tables 5, 6"),
    (f"The unadjusted results do not line up with this: W2 scores were similar for users and non-users (means {mean('cesd2', u)} and {mean('cesd2', ~u)}, {ptxt(desc['cesd2']['p'])}) "
     f"and unrelated to days of use (r = {txt(r_mat[2, 0].statistic, 3, False)}, {ptxt(r_mat[2, 0].pvalue)}), "
     f"largely because caregivers with more days also faced more behavior problems (r = {txt(r_mat[3, 2].statistic, 3, False)}), which went with higher W2 scores (r = {txt(r_mat[3, 0].statistic, 3, False)}); "
     "the association appears only when such differences are held constant.",
     "Tables 3, 4"),
    (f"Tables 3 and 4 also differ on starting symptoms: users began with higher W1 scores than non-users (means {mean('cesd1', u)} and {mean('cesd1', ~u)}, {ptxt(desc['cesd1']['p'])}), "
     f"but W1 score was unrelated to the number of days (r = {txt(r_mat[2, 1].statistic, 3, False)}, {ptxt(r_mat[2, 1].pvalue)}), so \"any use\" and \"more days\" should not be treated as the same thing in the text.",
     "Tables 3, 4"),
    (f"The logistic regression points the same way but is not significant (odds ratio for a W2 score of 10 or above {txt(np.exp(lg.params['days']))} per day, "
     f"{ci(orci.loc['days', 0], orci.loc['days', 1])}, {ptxt(lg.pvalues['days'])}; average predicted probability {txt(p0, 3, False)} at 0 days and {txt(p3, 3, False)} at 3 days), "
     "so the results support saying that scores were lower, not that fewer caregivers were above the screening cut point.",
     "Table 7"),
    (f"These are associations and not effects: use of day services was not assigned, days were counted over the same months in which symptoms could change, "
     f"and the {n_out} caregivers not interviewed at W2 had relatives needing more ADL help (means {txt(d.adl_n[~g2].mean())} and {txt(d.adl_n[g2].mean())}, {ptxt(attr['adl_n']['p'])}) "
     f"and had less support ({txt(d.support[~g2].mean())} and {txt(d.support[g2].mean())}, {ptxt(attr['support']['p'])}) than those who were.",
     "Table 2"),
]
decisions = [
    (f"Attrition group. The codebook says the {int((~elig).sum())} cases whose care recipient died or moved to a nursing facility were not eligible for W2, but the plan compares cases interviewed with cases not interviewed. "
     f"I kept them among the {n_out} not interviewed. Leaving them out changes one result: " +
     f"ADL help no longer differs ({ptxt(attr_elig['adl_n']['p'])}), while support still does ({ptxt(attr_elig['support']['p'])}). The note to Table 2 gives this.", "Table 2"),
    ("Self-rated health. The plan does not say whether to treat it as a score or as categories. I used its five categories and a chi-square test.", "Table 3"),
    (f"Household income. Percentages and the test use the {inc_n[0]} cases that reported income; the {N - inc_n[0]} that did not are counted in the note, not shown as a category.", "Table 3"),
    ("Correlations. The plan asks for the correlations only. I added a panel of two-sided p values.", "Table 4"),
    ("Standardized coefficients. β is b times the SD of the predictor over the SD of the outcome, both in the analytic sample. In Model 4, β for day services and for behavior problems comes from the centered variables.", "Table 5"),
    ("Test for heteroscedasticity. The plan does not name one. I used the Breusch–Pagan test in Koenker's form, which does not assume normal residuals.", "Table 6"),
    ("Check of the residuals. The plan does not say which. I report the Shapiro–Wilk test, skewness, kurtosis, the largest studentized residual and the largest Cook's distance.", "Table 6"),
    ("Intervals for the predicted probabilities. The plan asks only for the probabilities at 0 and 3 days. I added their difference and 95% confidence intervals by the delta method.", "Table 7"),
    ("One analysis is not in the plan. To find out why Tables 5 and 7 differ, I ran the ordinary regression again with the eight predictors of Table 7. It is in the note to Table 7 and nowhere else; drop it if you prefer.", "Table 7"),
]


def listing(rows):
    ws = S.ws
    for i, (s, where) in enumerate(rows, 1):
        for c, v in ((1, i), (2, s), (3, where)):
            x = ws.cell(S.r, c, v)
            x.font = Font(name=FONT, size=11)
            x.alignment = Alignment(wrap_text=True, vertical="top", horizontal="center" if c == 1 else "left")
            x.border = Border(bottom=Side(style="hair", color="A0A0A0"))
        ws.row_dimensions[S.r].height = 15.5 * int(np.ceil(len(s) / 108)) + 4
        S.r += 1


S.text(f"Analysis plan v1.2; data release v3. Analytic sample N = {N} of {len(d)} caregivers. CES-D-10: 0–30, higher = more depressive symptoms.")
S.r += 1
S.text("What the results say about adult day services", bold=True, size=12)
listing([(s, w) for s, w in sentences])
S.r += 1
S.text("Decisions the plan does not settle", bold=True, size=12)
listing(decisions)

wb.active = 0
wb.properties.creator = ""
wb.properties.title = "FLCP Aim 2 results, Tables 1 to 7"
wb.save(XLSX)

print("Python", sys.version.split()[0], "| pandas", pd.__version__, "| numpy", np.__version__, "| scipy", scipy.__version__,
      "| statsmodels", statsmodels.__version__)
print(f"File read: {len(d)} cases. Interviewed at W2: {n_in}. Valid W2 CES-D-10: {has_w2.sum()}. Analytic sample: {N}.")
print("Wrote", XLSX)
