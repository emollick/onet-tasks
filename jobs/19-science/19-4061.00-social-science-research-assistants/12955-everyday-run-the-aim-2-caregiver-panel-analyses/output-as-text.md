# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FLCP\_Aim2\_analysis.py

[Open the file](output/FLCP_Aim2_analysis.py) · Python code, 44 KB

```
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

… (the rest is in the original file)
```

## FLCP\_Aim2\_results.xlsx

[Open the file](output/FLCP_Aim2_results.xlsx) · Excel workbook, 39 KB

**Sheet: Summary**

| FLCP Aim 2: adult day services and caregivers' depressive symptoms at six months |   |   |
|---|---|---|
| Analysis plan v1.2; data release v3. Analytic sample N = 231 of 314 caregivers. CES-D-10: 0–30, higher = more depressive symptoms. |   |   |
| What the results say about adult day services |   |   |
| 1 | With W1 symptoms and the other predictors held constant, caregivers whose relative attended adult day services more often had fewer depressive symptoms at W2: each additional day per week went with a CES-D-10 score 0.70 points lower (Model 3: b = -0.70, 95% CI -1.15 to -0.24, p = .003), which … | Table 5 |
| 2 | The association was stronger where behavior problems were more frequent, which supports H2 (product term b = -0.118, 95% CI -0.217 to -0.019, p = .019): the slope per day was -1.19 points at one SD above the mean of behavior problems (p &lt; .001) and -0.66 at the mean (p = .004), but only -0.12 at … | Tables 5, 6 |
| 3 | The unadjusted results do not line up with this: W2 scores were similar for users and non-users (means 9.76 and 9.38, p = .621) and unrelated to days of use (r = -.060, p = .366), largely because caregivers with more days also faced more behavior problems (r = .318), which went with higher W2 … | Tables 3, 4 |
| 4 | Tables 3 and 4 also differ on starting symptoms: users began with higher W1 scores than non-users (means 11.15 and 8.98, p = .006), but W1 score was unrelated to the number of days (r = .046, p = .490), so "any use" and "more days" should not be treated as the same thing in the text. | Tables 3, 4 |
| 5 | The logistic regression points the same way but is not significant (odds ratio for a W2 score of 10 or above 0.80 per day, 95% CI 0.60 to 1.05, p = .110; average predicted probability .526 at 0 days and .415 at 3 days), so the results support saying that scores were lower, not that fewer caregivers … | Table 7 |
| 6 | These are associations and not effects: use of day services was not assigned, days were counted over the same months in which symptoms could change, and the 65 caregivers not interviewed at W2 had relatives needing more ADL help (means 3.34 and 2.78, p = .016) and had less support (2.62 and 2.83, p … | Table 2 |
| Decisions the plan does not settle |   |   |
| 1 | Attrition group. The codebook says the 22 cases whose care recipient died or moved to a nursing facility were not eligible for W2, but the plan compares cases interviewed with cases not interviewed. I kept them among the 65 not interviewed. Leaving them out changes one result: ADL help no longer … | Table 2 |
| 2 | Self-rated health. The plan does not say whether to treat it as a score or as categories. I used its five categories and a chi-square test. | Table 3 |
| 3 | Household income. Percentages and the test use the 215 cases that reported income; the 16 that did not are counted in the note, not shown as a category. | Table 3 |
| 4 | Correlations. The plan asks for the correlations only. I added a panel of two-sided p values. | Table 4 |
| 5 | Standardized coefficients. β is b times the SD of the predictor over the SD of the outcome, both in the analytic sample. In Model 4, β for day services and for behavior problems comes from the centered variables. | Table 5 |
| 6 | Test for heteroscedasticity. The plan does not name one. I used the Breusch–Pagan test in Koenker's form, which does not assume normal residuals. | Table 6 |
| 7 | Check of the residuals. The plan does not say which. I report the Shapiro–Wilk test, skewness, kurtosis, the largest studentized residual and the largest Cook's distance. | Table 6 |
| 8 | Intervals for the predicted probabilities. The plan asks only for the probabilities at 0 and 3 days. I added their difference and 95% confidence intervals by the delta method. | Table 7 |
| 9 | One analysis is not in the plan. To find out why Tables 5 and 7 differ, I ran the ordinary regression again with the eight predictors of Table 7. It is in the note to Table 7 and nowhere else; drop it if you prefer. | Table 7 |

**Sheet: Table 1**

| Table 1. Sample flow and reliability |   |   |   |
|---|---|---|---|
| Released file N = 314; analytic sample N = 231. |   |   |   |
| A. From the released file to the analytic sample |   |   |   |
| Step | Cases lost | Cases remaining |   |
| Cases in the released file (v3) |   | 314 |   |
| Not interviewed at W2 | 65 | 249 |   |
| Refused | 23 |   |   |
| Not located | 20 |   |   |
| Care recipient died or moved to a nursing facility | 22 |   |   |
| Interviewed, but W2 CES-D-10 could not be scored (fewer than 8 of 10 items answered) | 3 | 246 |   |
| Missing on a predictor in Model 4 | 15 | 231 |   |
| W1 CES-D-10 | 1 |   |   |
| Race/ethnicity | 2 |   |   |
| Bachelor's degree or higher | 3 |   |   |
| Hours of care | 6 |   |   |
| Perceived support | 3 |   |   |
| Analytic sample (Tables 3 to 7) |   | 231 |   |
| B. Cases missing on each predictor in Model 4 |   |   |   |
| Predictor | All cases<br>(N = 314) | Interviewed at W2<br>(N = 249) | Valid W2 CES-D-10<br>(N = 246) |
| W1 CES-D-10 | 1 | 1 | 1 |
| Age | 0 | 0 | 0 |
| Female | 0 | 0 | 0 |
| Race/ethnicity | 2 | 2 | 2 |
| Bachelor's degree or higher | 3 | 3 | 3 |
| Relationship to care recipient | 0 | 0 | 0 |
| Employed | 0 | 0 | 0 |
| Lives with care recipient | 0 | 0 | 0 |
| Hours of care | 10 | 6 | 6 |
| Dementia | 0 | 0 | 0 |
| ADL help | 0 | 0 | 0 |
| Behavior problems | 0 | 0 | 0 |
| Perceived support | 3 | 3 | 3 |
| Adult day services | 0 | 0 | 0 |
| Missing on one or more | 19 | 15 | 15 |
| C. Internal consistency (Cronbach's alpha), all cases with every item answered |   |   |   |
| Scale | Items | n | Cronbach's alpha |
| CES-D-10, W1 | 10 | 283 | 0.8501 |
| CES-D-10, W2 | 10 | 234 | 0.8353 |
| Perceived support, W1 | 6 | 286 | 0.814 |
| Note. W1 = Wave 1; W2 = Wave 2. CES-D-10 = 10-item Center for Epidemiologic Studies Depression Scale. Items 5 and 8 of the CES-D-10 and item 4 of the support scale were reversed before scoring and before alpha was computed. |   |   |   |
| The three cases without a W2 CES-D-10 score are the three interviews that broke off during the scale. No case in the valid-W2 column of Panel B is missing on more than one predictor, so the losses in Panel A do not depend on the order in which predictors are checked. |   |   |   |
| In the analytic sample the W2 interview came 176 to 230 days after the W1 interview (median 188 days). |   |   |   |

**Sheet: Table 2**

| Table 2. Attrition: W1 characteristics of cases interviewed and not interviewed at W2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N = 314: 249 interviewed at W2, 65 not interviewed. Available cases; the valid n is shown for each characteristic. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Interviewed at W2 (n = 249) |   |   | Not interviewed (n = 65) |   |   | Comparison |   |   |   |   |   |
| W1 characteristic | Valid n | Mean or n | SD or % | Valid n | Mean or n | SD or % | Test | Statistic | df | p | Effect size | Value |
| W1 CES-D-10, 0–30: mean, SD | 248 | 10.3051 | 5.7888 | 65 | 11.7897 | 5.9896 | Welch t | -1.7911 | 97.6559 | 0.0764 | d | -0.2546 |
| Caregiver age, years: mean, SD | 249 | 62.8554 | 13.0422 | 65 | 61.9538 | 12.5005 | Welch t | 0.5131 | 103.386 | 0.609 | d | 0.0697 |
| Female: n, % | 249 | 199 | 79.9197 | 65 | 51 | 78.4615 | Chi-square | 0.0675 | 1 | 0.795 | V | 0.0147 |
| Race/ethnicity: n, % | 247 |   |   | 65 |   |   | Chi-square | 3.1414 | 2 | 0.2079 | V | 0.1003 |
| White, non-Hispanic |   | 158 | 63.9676 |   | 49 | 75.3846 |   |   |   |   |   |   |
| Black, non-Hispanic |   | 55 | 22.2672 |   | 9 | 13.8462 |   |   |   |   |   |   |
| Hispanic or other |   | 34 | 13.7652 |   | 7 | 10.7692 |   |   |   |   |   |   |
| Bachelor's degree or higher: n, % | 246 | 87 | 35.3659 | 65 | 20 | 30.7692 | Chi-square | 0.4814 | 1 | 0.4878 | V | 0.0393 |
| Relationship to care recipient: n, % | 249 |   |   | 65 |   |   | Chi-square | 2.4356 | 2 | 0.2959 | V | 0.0881 |
| Spouse or partner |   | 87 | 34.9398 |   | 17 | 26.1538 |   |   |   |   |   |   |
| Adult child |   | 123 | 49.3976 |   | 39 | 60 |   |   |   |   |   |   |
| Other relative or friend |   | 39 | 15.6627 |   | 9 | 13.8462 |   |   |   |   |   |   |
| Employed full or part time: n, % | 249 | 95 | 38.1526 | 65 | 25 | 38.4615 | Chi-square | 0.0021 | 1 | 0.9636 | V | 0.0026 |
| Lives with care recipient: n, % | 249 | 156 | 62.6506 | 65 | 37 | 56.9231 | Chi-square | 0.7139 | 1 | 0.3982 | V | 0.0477 |
| Hours of care per week: mean, SD | 243 | 49.9095 | 39.8503 | 61 | 42.4918 | 29.1945 | Welch t | 1.638 | 122.602 | 0.104 | d | 0.1953 |
| Care recipient has dementia: n, % | 249 | 149 | 59.8394 | 65 | 41 | 63.0769 | Chi-square | 0.2261 | 1 | 0.6344 | V | 0.0268 |
| ADL help, 0–6 ADLs: mean, SD | 249 | 2.7751 | 1.5259 | 65 | 3.3385 | 1.6796 | Welch t | -2.4528 | 93.4271 | 0.016 | d | -0.3614 |
| Behavior problems, 0–24: mean, SD | 249 | 7.5261 | 4.4749 | 65 | 8.2923 | 5.27 | Welch t | -1.0753 | 89.5405 | 0.2851 | d | -0.1648 |
| Perceived support, 1–4: mean, SD | 246 | 2.8282 | 0.6039 | 65 | 2.6185 | 0.5967 | Welch t | 2.5138 | 101.387 | 0.0135 | d | 0.3481 |
| Adult day services, days per week: mean, SD | 249 | 1.2442 | 1.2932 | 65 | 1.1585 | 1.2858 | Welch t | 0.478 | 100.454 | 0.6337 | d | 0.0664 |
| Note. Percentages are of valid cases. Welch t = Welch's t test, with Cohen's d (pooled SD). Chi-square = Pearson chi-square without continuity correction, with Cramér's V. t and d are interviewed minus not interviewed. Higher scores mean more depressive symptoms, more ADL help needed, more behavior … |   |   |   |   |   |   |   |   |   |   |   |   |
| Adult day services is the mean days per week from W1 to W2. For cases not interviewed at W2 it runs only to the date the case left the panel. |   |   |   |   |   |   |   |   |   |   |   |   |
| The 65 cases not interviewed include 22 whose care recipient died or moved to a nursing facility; the protocol did not count them as eligible for the W2 interview. With those 22 left out (n = 43 not interviewed), ADL help no longer differs (p = .383), perceived support still does (p = .017), and no … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 3**

| Table 3. Description of the analytic sample, by use of adult day services |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N = 231: 95 with no use (0 days), 136 with any use (more than 0 days) between W1 and W2. |   |   |   |   |   |   |   |   |   |   |   |   |
|   | All cases (N = 231) |   | No use (n = 95) |   | Any use (n = 136) |   | Any use compared with no use |   |   |   |   |   |
| Characteristic | Mean or n | SD or % | Mean or n | SD or % | Mean or n | SD or % | Test | Statistic | df | p | Effect size | Value |
| W1 CES-D-10, 0–30: mean, SD | 10.2588 | 5.8765 | 8.9848 | 5.9688 | 11.1487 | 5.6647 | Welch t | 2.7684 | 195.586 | 0.0062 | d | 0.3736 |
| W1 CES-D-10 of 10 or above: n, % | 115 | 49.7835 | 39 | 41.0526 | 76 | 55.8824 | Chi-square | 4.9202 | 1 | 0.0265 | V | 0.1459 |
| W2 CES-D-10, 0–30: mean, SD | 9.608 | 5.719 | 9.3848 | 5.7379 | 9.7639 | 5.7218 | Welch t | 0.4947 | 202.06 | 0.6214 | d | 0.0662 |
| W2 CES-D-10 of 10 or above: n, % | 111 | 48.0519 | 42 | 44.2105 | 69 | 50.7353 | Chi-square | 0.9539 | 1 | 0.3287 | V | 0.0643 |
| Caregiver age, years: mean, SD | 62.974 | 13.1225 | 63.4526 | 13.4811 | 62.6397 | 12.9057 | Welch t | -0.4589 | 196.736 | 0.6468 | d | -0.0618 |
| Female: n, % | 185 | 80.0866 | 78 | 82.1053 | 107 | 78.6765 | Chi-square | 0.4123 | 1 | 0.5208 | V | 0.0422 |
| Race/ethnicity: n, % |   |   |   |   |   |   | Chi-square | 2.0005 | 2 | 0.3678 | V | 0.0931 |
| White, non-Hispanic | 149 | 64.5022 | 57 | 60 | 92 | 67.6471 |   |   |   |   |   |   |
| Black, non-Hispanic | 51 | 22.0779 | 22 | 23.1579 | 29 | 21.3235 |   |   |   |   |   |   |
| Hispanic or other | 31 | 13.4199 | 16 | 16.8421 | 15 | 11.0294 |   |   |   |   |   |   |
| Bachelor's degree or higher: n, % | 83 | 35.9307 | 41 | 43.1579 | 42 | 30.8824 | Chi-square | 3.6611 | 1 | 0.0557 | V | 0.1259 |
| Relationship to care recipient: n, % |   |   |   |   |   |   | Chi-square | 0.317 | 2 | 0.8534 | V | 0.037 |
| Spouse or partner | 81 | 35.0649 | 35 | 36.8421 | 46 | 33.8235 |   |   |   |   |   |   |
| Adult child | 112 | 48.4848 | 44 | 46.3158 | 68 | 50 |   |   |   |   |   |   |
| Other relative or friend | 38 | 16.4502 | 16 | 16.8421 | 22 | 16.1765 |   |   |   |   |   |   |
| Employed full or part time: n, % | 85 | 36.7965 | 29 | 30.5263 | 56 | 41.1765 | Chi-square | 2.7278 | 1 | 0.0986 | V | 0.1087 |
| Lives with care recipient: n, % | 148 | 64.0693 | 60 | 63.1579 | 88 | 64.7059 | Chi-square | 0.0582 | 1 | 0.8093 | V | 0.0159 |
| Hours of care per week: mean, SD | 50.8831 | 40.3298 | 48.9684 | 39.6521 | 52.2206 | 40.889 | Welch t | 0.6055 | 206.266 | 0.5455 | d | 0.0805 |
| Care recipient has dementia: n, % | 138 | 59.7403 | 39 | 41.0526 | 99 | 72.7941 | Chi-square | 23.4297 | 1 | 0 | V | 0.3185 |
| ADL help, 0–6 ADLs: mean, SD | 2.7576 | 1.4955 | 2.6737 | 1.4325 | 2.8162 | 1.5406 | Welch t | 0.7211 | 211.24 | 0.4717 | d | 0.0952 |
| Behavior problems, 0–24: mean, SD | 7.4805 | 4.528 | 5.7368 | 4.4104 | 8.6985 | 4.2134 | Welch t | 5.1148 | 196.462 | 0 | d | 0.6895 |
| Perceived support, 1–4: mean, SD | 2.8418 | 0.6053 | 2.8382 | 0.6561 | 2.8444 | 0.5697 | Welch t | 0.0735 | 183.615 | 0.9415 | d | 0.0101 |
| Adult day services, days per week: mean, SD | 1.2009 | 1.2716 | 0 | 0 | 2.0397 | 1.0154 | Not tested |   |   |   |   |   |
| Household income last year (n = 215; 90 no use, 125 any use): n, % |   |   |   |   |   |   | Chi-square | 12.8246 | 4 | 0.0122 | V | 0.2442 |
| Under \$25,000 | 32 | 14.8837 | 19 | 21.1111 | 13 | 10.4 |   |   |   |   |   |   |
| \$25,000–49,999 | 59 | 27.4419 | 15 | 16.6667 | 44 | 35.2 |   |   |   |   |   |   |
| \$50,000–74,999 | 58 | 26.9767 | 26 | 28.8889 | 32 | 25.6 |   |   |   |   |   |   |
| \$75,000–99,999 | 49 | 22.7907 | 20 | 22.2222 | 29 | 23.2 |   |   |   |   |   |   |
| \$100,000 or more | 17 | 7.907 | 10 | 11.1111 | 7 | 5.6 |   |   |   |   |   |   |
| Self-rated health: n, % |   |   |   |   |   |   | Chi-square | 4.2253 | 4 | 0.3764 | V | 0.1352 |
| Excellent | 13 | 5.6277 | 8 | 8.4211 | 5 | 3.6765 |   |   |   |   |   |   |
| Very good | 60 | 25.974 | 27 | 28.4211 | 33 | 24.2647 |   |   |   |   |   |   |
| Good | 88 | 38.0952 | 31 | 32.6316 | 57 | 41.9118 |   |   |   |   |   |   |
| Fair | 53 | 22.9437 | 23 | 24.2105 | 30 | 22.0588 |   |   |   |   |   |   |
| Poor | 17 | 7.3593 | 6 | 6.3158 | 11 | 8.0882 |   |   |   |   |   |   |
| Note. All characteristics were measured at W1 except the W2 CES-D-10 and adult day services (mean days per week from W1 to W2, from attendance records). Welch t = Welch's t test, with Cohen's d (pooled SD). Chi-square = Pearson chi-square without continuity correction, with Cramér's V. t and d are … |   |   |   |   |   |   |   |   |   |   |   |   |
| Income was refused or not known for 16 of the 231 cases; income percentages and the test use the 215 who reported it. The top two income categories are combined. The smallest expected count in any chi-square test is 5.3. |   |   |   |   |   |   |   |   |   |   |   |   |
| Days per week was not tested because it defines the two groups. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 4**

| Table 4. Pearson correlations in the analytic sample |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| N = 231 for every correlation. |   |   |   |   |   |   |   |   |
| A. Pearson correlation (r) |   |   |   |   |   |   |   |   |
| Variable | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 1. W2 CES-D-10 | — |   |   |   |   |   |   |   |
| 2. W1 CES-D-10 | 0.6563 | — |   |   |   |   |   |   |
| 3. Adult day services, days per week | -0.0598 | 0.0456 | — |   |   |   |   |   |
| 4. Behavior problems | 0.4402 | 0.3821 | 0.3178 | — |   |   |   |   |
| 5. ADL help | 0.3007 | 0.2479 | 0.0191 | 0.2619 | — |   |   |   |
| 6. Hours of care per week | 0.0677 | 0.1523 | 0.0009 | 0.1704 | 0.2691 | — |   |   |
| 7. Perceived support | -0.2668 | -0.212 | 0.0581 | 0.112 | 0.0212 | -0.0276 | — |   |
| 8. Caregiver age | 0.0729 | 0.08 | -0.0997 | 0.0833 | 0.0187 | 0.2458 | -0.131 | — |
| B. Two-sided p value |   |   |   |   |   |   |   |   |
| Variable | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 1. W2 CES-D-10 | — |   |   |   |   |   |   |   |
| 2. W1 CES-D-10 | 0 | — |   |   |   |   |   |   |
| 3. Adult day services, days per week | 0.3657 | 0.4904 | — |   |   |   |   |   |
| 4. Behavior problems | 0 | 0 | 0 | — |   |   |   |   |
| 5. ADL help | 0 | 0.0001 | 0.7729 | 0.0001 | — |   |   |   |
| 6. Hours of care per week | 0.3057 | 0.0206 | 0.9887 | 0.0095 | 0 | — |   |   |
| 7. Perceived support | 0 | 0.0012 | 0.3796 | 0.0895 | 0.7488 | 0.6762 | — |   |
| 8. Caregiver age | 0.2697 | 0.226 | 0.1308 | 0.2074 | 0.7771 | 0.0002 | 0.0467 | — |
| Note. Column numbers refer to the numbered rows. Each p value is from the t test of r = 0 with 229 degrees of freedom. Correlations are not adjusted for other variables. Higher scores mean more depressive symptoms, more behavior problems, more ADL help needed and more support. |   |   |   |   |   |   |   |   |

**Sheet: Table 5**

| Table 5. Ordinary least squares regression of W2 CES-D-10, Models 1 to 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N = 231 in every model. Outcome: W2 CES-D-10 total, 0–30 points; higher = more depressive symptoms. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Models 1 and 2 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Model 1 (N = 231) |   |   |   |   |   | Model 2 (N = 231) |   |   |   |   |   |
| Predictor | b | SE | 95% CI lower | 95% CI upper | p | β | b | SE | 95% CI lower | 95% CI upper | p | β |
| Block 1: starting symptoms and background |   |   |   |   |   |   |   |   |   |   |   |   |
| W1 CES-D-10 (points) | 0.6458 | 0.0499 | 0.5475 | 0.7442 | 0 | 0.6636 | 0.5511 | 0.0518 | 0.4491 | 0.6531 | 0 | 0.5663 |
| Caregiver age (years) | 0.0078 | 0.0351 | -0.0613 | 0.0769 | 0.8239 | 0.0179 | 0.0048 | 0.0337 | -0.0616 | 0.0712 | 0.8874 | 0.011 |
| Female | 0.4492 | 0.7326 | -0.9946 | 1.8929 | 0.5404 | — | 0.201 | 0.7021 | -1.1828 | 1.5848 | 0.7749 | — |
| Black, non-Hispanic (vs. White) | 0.2773 | 0.7083 | -1.1187 | 1.6732 | 0.6959 | — | 0.3893 | 0.6813 | -0.9536 | 1.7322 | 0.5683 | — |
| Hispanic or other (vs. White) | 0.0812 | 0.8627 | -1.6189 | 1.7813 | 0.9251 | — | 0.0677 | 0.8287 | -1.5658 | 1.7011 | 0.935 | — |
| Bachelor's degree or higher | 1.0358 | 0.604 | -0.1546 | 2.2262 | 0.0878 | — | 0.9106 | 0.5798 | -0.2322 | 2.0534 | 0.1177 | — |
| Adult child (vs. spouse or partner) | 0.9213 | 0.9192 | -0.8902 | 2.7329 | 0.3173 | — | 0.5086 | 0.9286 | -1.3217 | 2.3389 | 0.5845 | — |
| Other relative or friend (vs. spouse or partner) | 0.1861 | 1.0707 | -1.924 | 2.2961 | 0.8622 | — | -0.2269 | 1.0731 | -2.3421 | 1.8882 | 0.8327 | — |
| Employed full or part time | -0.8292 | 0.7279 | -2.2637 | 0.6053 | 0.2559 | — | -0.9548 | 0.711 | -2.3563 | 0.4466 | 0.1807 | — |
| Block 2: caregiving situation |   |   |   |   |   |   |   |   |   |   |   |   |
| Lives with care recipient |   |   |   |   |   |   | -0.6151 | 0.7455 | -2.0844 | 0.8542 | 0.4102 | — |
| Hours of care (per 10 hours per week) |   |   |   |   |   |   | -0.0934 | 0.0837 | -0.2583 | 0.0715 | 0.2655 | -0.0659 |
| Care recipient has dementia |   |   |   |   |   |   | -0.6997 | 0.6665 | -2.0133 | 0.6139 | 0.295 | — |
| ADL help (number of ADLs, 0–6) |   |   |   |   |   |   | 0.4382 | 0.2022 | 0.0396 | 0.8367 | 0.0313 | 0.1146 |
| Behavior problems (points, centered) |   |   |   |   |   |   | 0.3031 | 0.0778 | 0.1499 | 0.4564 | 0.0001 | 0.24 |
| Intercept | 1.5144 | 2.8497 | -4.1016 | 7.1304 | 0.5957 | — | 3.2918 | 2.875 | -2.3749 | 8.9585 | 0.2535 | — |
| B. Models 3 and 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Model 3 (N = 231) |   |   |   |   |   | Model 4 (N = 231) |   |   |   |   |   |
| Predictor | b | SE | 95% CI lower | 95% CI upper | p | β | b | SE | 95% CI lower | 95% CI upper | p | β |
| Block 1: starting symptoms and background |   |   |   |   |   |   |   |   |   |   |   |   |
| W1 CES-D-10 (points) | 0.4848 | 0.0515 | 0.3833 | 0.5863 | 0 | 0.4981 | 0.4808 | 0.051 | 0.3804 | 0.5813 | 0 | 0.4941 |
| Caregiver age (years) | 0.0018 | 0.0321 | -0.0616 | 0.0651 | 0.956 | 0.0041 | 0.0014 | 0.0318 | -0.0613 | 0.0641 | 0.9655 | 0.0032 |
| Female | 0.1714 | 0.6734 | -1.1559 | 1.4988 | 0.7993 | — | 0.1485 | 0.6664 | -1.1651 | 1.4622 | 0.8239 | — |
| Black, non-Hispanic (vs. White) | 0.2523 | 0.6497 | -1.0283 | 1.5329 | 0.6981 | — | 0.2014 | 0.6433 | -1.0666 | 1.4694 | 0.7545 | — |
| Hispanic or other (vs. White) | -0.1319 | 0.7922 | -1.6934 | 1.4296 | 0.8679 | — | -0.361 | 0.7899 | -1.9182 | 1.1961 | 0.6481 | — |
| Bachelor's degree or higher | 0.6618 | 0.5613 | -0.4446 | 1.7682 | 0.2397 | — | 0.4938 | 0.56 | -0.6101 | 1.5976 | 0.3789 | — |
| Adult child (vs. spouse or partner) | 0.6358 | 0.8858 | -1.1103 | 2.3818 | 0.4737 | — | 0.7884 | 0.879 | -0.9442 | 2.5209 | 0.3708 | — |
| Other relative or friend (vs. spouse or partner) | 0.121 | 1.0247 | -1.8987 | 2.1407 | 0.9061 | — | 0.225 | 1.0149 | -1.7755 | 2.2256 | 0.8248 | — |
| Employed full or part time | -0.3598 | 0.6911 | -1.722 | 1.0024 | 0.6031 | — | -0.3631 | 0.6839 | -1.7111 | 0.9848 | 0.5959 | — |
| Block 2: caregiving situation |   |   |   |   |   |   |   |   |   |   |   |   |
| Lives with care recipient | -0.421 | 0.7112 | -1.8228 | 0.9809 | 0.5545 | — | -0.2131 | 0.7093 | -1.6113 | 1.185 | 0.7641 | — |
| Hours of care (per 10 hours per week) | -0.1006 | 0.0797 | -0.2578 | 0.0565 | 0.2083 | -0.071 | -0.1006 | 0.0789 | -0.2561 | 0.0549 | 0.2037 | -0.0709 |
| Care recipient has dementia | -0.385 | 0.6408 | -1.6481 | 0.8781 | 0.5486 | — | -0.6793 | 0.6463 | -1.9533 | 0.5947 | 0.2945 | — |
| ADL help (number of ADLs, 0–6) | 0.4638 | 0.1929 | 0.0836 | 0.8439 | 0.017 | 0.1213 | 0.4812 | 0.191 | 0.1047 | 0.8576 | 0.0125 | 0.1258 |
| Behavior problems (points, centered) | 0.4066 | 0.0773 | 0.2542 | 0.5589 | 0 | 0.3219 | 0.4195 | 0.0767 | 0.2683 | 0.5706 | 0 | 0.3321 |
| Block 3: support and day services |   |   |   |   |   |   |   |   |   |   |   |   |
| Perceived support (points, 1–4) | -1.8054 | 0.4581 | -2.7083 | -0.9025 | 0.0001 | -0.1911 | -1.8518 | 0.4537 | -2.7462 | -0.9574 | 0.0001 | -0.196 |
| Adult day services (days per week, centered) | -0.6981 | 0.2303 | -1.1521 | -0.244 | 0.0027 | -0.1552 | -0.6574 | 0.2286 | -1.108 | -0.2068 | 0.0044 | -0.1462 |
| Block 4: interaction |   |   |   |   |   |   |   |   |   |   |   |   |
| Day services × behavior problems |   |   |   |   |   |   | -0.1179 | 0.0501 | -0.2167 | -0.0192 | 0.0195 | — |
| Intercept | 8.7776 | 3.0905 | 2.686 | 14.8693 | 0.0049 | — | 9.2151 | 3.0638 | 3.1758 | 15.2544 | 0.0029 | — |
| C. Model fit and F test of the change |   |   |   |   |   |   |   |   |   |   |   |   |
| Model | N | R² | Adjusted R² | Change in R² | F for change | df 1 | df 2 | p |   |   |   |   |
| Model 1: Block 1 | 231 | 0.4467 | 0.4241 | 0.4467 | 19.8231 | 9 | 221 | 0 |   |   |   |   |
| Model 2: adds Block 2 | 231 | 0.5102 | 0.4784 | 0.0635 | 5.5973 | 5 | 216 | 0.0001 |   |   |   |   |
| Model 3: adds Block 3 | 231 | 0.5597 | 0.5267 | 0.0495 | 12.032 | 2 | 214 | 0 |   |   |   |   |
| Model 4: adds Block 4 | 231 | 0.5708 | 0.5366 | 0.0112 | 5.5411 | 1 | 213 | 0.0195 |   |   |   |   |
| Note. b = unstandardized coefficient, in CES-D-10 points per unit of the predictor; SE = standard error; CI = confidence interval; β = standardized coefficient, given for continuous predictors other than the product term. p values are from two-sided t tests of b = 0. Change for Model 1 is from a … |   |   |   |   |   |   |   |   |   |   |   |   |
| Behavior problems and adult day services are centered at their means in the analytic sample (7.48 points and 1.20 days per week). In Model 4 the coefficient for day services is therefore the slope for a caregiver at the mean level of behavior problems, not an overall effect, and the coefficient for … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 6**

| Table 6. Interaction of adult day services with behavior problems, and checks on Model 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N = 231, except where cases with high influence are removed (n = 216). Outcome: W2 CES-D-10 total, 0–30 points. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Slope of adult day services at three levels of behavior problems (Model 4) |   |   |   |   |   |   |   |   |   |   |   |   |
| Level of behavior problems | Score | b | SE | 95% CI lower | 95% CI upper | t | df | p |   |   |   |   |
| One SD below the mean | 2.9525 | -0.1234 | 0.334 | -0.7818 | 0.5349 | -0.3695 | 213 | 0.7121 |   |   |   |   |
| At the mean | 7.4805 | -0.6574 | 0.2286 | -1.108 | -0.2068 | -2.876 | 213 | 0.0044 |   |   |   |   |
| One SD above the mean | 12.0085 | -1.1914 | 0.3096 | -1.8018 | -0.5811 | -3.8477 | 213 | 0.0002 |   |   |   |   |
| B. Model 4 with ordinary standard errors, with HC3 standard errors, and without cases of high influence |   |   |   |   |   |   |   |   |   |   |   |   |
|   | As in Table 5 (N = 231) |   |   | HC3 (N = 231; b as at left) |   |   |   | Cook's distance &gt; 4/N removed (n = 216) |   |   |   |   |
| Predictor | b | SE | p | SE | 95% CI lower | 95% CI upper | p | b | SE | 95% CI lower | 95% CI upper | p |
| W1 CES-D-10 (points) | 0.4808 | 0.051 | 0 | 0.0572 | 0.3681 | 0.5936 | 0 | 0.5369 | 0.0472 | 0.4439 | 0.6299 | 0 |
| Caregiver age (years) | 0.0014 | 0.0318 | 0.9655 | 0.0311 | -0.0598 | 0.0626 | 0.9647 | 0.0175 | 0.0285 | -0.0386 | 0.0736 | 0.5395 |
| Female | 0.1485 | 0.6664 | 0.8239 | 0.6927 | -1.217 | 1.514 | 0.8304 | 0.4267 | 0.6082 | -0.7728 | 1.6262 | 0.4838 |
| Black, non-Hispanic (vs. White) | 0.2014 | 0.6433 | 0.7545 | 0.6697 | -1.1186 | 1.5215 | 0.7639 | -0.6699 | 0.5838 | -1.8212 | 0.4815 | 0.2526 |
| Hispanic or other (vs. White) | -0.361 | 0.7899 | 0.6481 | 0.8936 | -2.1225 | 1.4004 | 0.6866 | -0.9884 | 0.7411 | -2.4499 | 0.4732 | 0.1839 |
| Bachelor's degree or higher | 0.4938 | 0.56 | 0.3789 | 0.5835 | -0.6564 | 1.6439 | 0.3984 | -0.1254 | 0.5047 | -1.1207 | 0.8698 | 0.804 |
| Adult child (vs. spouse or partner) | 0.7884 | 0.879 | 0.3708 | 1.0088 | -1.2002 | 2.7769 | 0.4354 | 1.4841 | 0.8142 | -0.1215 | 3.0896 | 0.0698 |
| Other relative or friend (vs. spouse or partner) | 0.225 | 1.0149 | 0.8248 | 1.0732 | -1.8905 | 2.3406 | 0.8341 | 0.3628 | 0.9288 | -1.4688 | 2.1945 | 0.6965 |
| Employed full or part time | -0.3631 | 0.6839 | 0.5959 | 0.6662 | -1.6763 | 0.9501 | 0.5863 | -0.6083 | 0.6083 | -1.808 | 0.5913 | 0.3185 |
| Lives with care recipient | -0.2131 | 0.7093 | 0.7641 | 0.7776 | -1.746 | 1.3197 | 0.7843 | -0.5954 | 0.6441 | -1.8655 | 0.6747 | 0.3564 |
| Hours of care (per 10 hours per week) | -0.1006 | 0.0789 | 0.2037 | 0.0905 | -0.279 | 0.0778 | 0.2677 | 0.0062 | 0.0748 | -0.1412 | 0.1536 | 0.9341 |
| Care recipient has dementia | -0.6793 | 0.6463 | 0.2945 | 0.7054 | -2.0698 | 0.7113 | 0.3367 | -0.4109 | 0.5908 | -1.576 | 0.7542 | 0.4876 |
| ADL help (number of ADLs, 0–6) | 0.4812 | 0.191 | 0.0125 | 0.2063 | 0.0744 | 0.8879 | 0.0206 | 0.4891 | 0.1771 | 0.1399 | 0.8383 | 0.0063 |
| Behavior problems (points, centered) | 0.4195 | 0.0767 | 0 | 0.0806 | 0.2607 | 0.5783 | 0 | 0.3492 | 0.0694 | 0.2124 | 0.486 | 0 |
| Perceived support (points, 1–4) | -1.8518 | 0.4537 | 0.0001 | 0.5416 | -2.9193 | -0.7843 | 0.0008 | -1.8983 | 0.4138 | -2.7142 | -1.0823 | 0 |
| Adult day services (days per week, centered) | -0.6574 | 0.2286 | 0.0044 | 0.2232 | -1.0974 | -0.2174 | 0.0036 | -0.7767 | 0.2054 | -1.1817 | -0.3716 | 0.0002 |
| Day services × behavior problems | -0.1179 | 0.0501 | 0.0195 | 0.0499 | -0.2163 | -0.0195 | 0.019 | -0.1419 | 0.0458 | -0.2322 | -0.0515 | 0.0022 |
| Intercept | 9.2151 | 3.0638 | 0.0029 | 3.3296 | 2.652 | 15.7783 | 0.0061 | 7.2138 | 2.7843 | 1.7231 | 12.7046 | 0.0103 |
| C. Tests and residual checks (Model 4) |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Value | df | p | Reading |   |   |   |   |   |   |   |   |
| Breusch–Pagan test (Koenker's form), chi-square | 18.5793 | 17 | 0.3532 | No evidence of heteroscedasticity |   |   |   |   |   |   |   |   |
| Shapiro–Wilk test of the residuals, W | 0.9895 |   | 0.0914 | No significant departure from a normal distribution |   |   |   |   |   |   |   |   |
| Skewness of the residuals | 0.2695 |   |   | 0 = symmetric |   |   |   |   |   |   |   |   |
| Excess kurtosis of the residuals | -0.3839 |   |   | 0 = normal distribution |   |   |   |   |   |   |   |   |
| Largest studentized residual, absolute value | 2.7429 |   |   | 0 cases above 3 |   |   |   |   |   |   |   |   |
| Largest Cook's distance | 0.0509 |   |   | Cutoff 4/N = 0.017 |   |   |   |   |   |   |   |   |
| Cases with Cook's distance above 4/N | 15 |   |   | Removed in the last columns of Panel B, leaving n = 216 |   |   |   |   |   |   |   |   |
| D. Variance inflation factors (Model 4) |   |   |   |   |   |   |   |   |   |   |   |   |
| Predictor | VIF |   |   |   |   |   |   |   |   |   |   |   |
| W1 CES-D-10 (points) | 1.362 |   |   |   |   |   |   |   |   |   |   |   |
| Caregiver age (years) | 2.6429 |   |   |   |   |   |   |   |   |   |   |   |
| Female | 1.0795 |   |   |   |   |   |   |   |   |   |   |   |
| Black, non-Hispanic (vs. White) | 1.0849 |   |   |   |   |   |   |   |   |   |   |   |
| Hispanic or other (vs. White) | 1.105 |   |   |   |   |   |   |   |   |   |   |   |
| Bachelor's degree or higher | 1.1002 |   |   |   |   |   |   |   |   |   |   |   |
| Adult child (vs. spouse or partner) | 2.9408 |   |   |   |   |   |   |   |   |   |   |   |
| Other relative or friend (vs. spouse or partner) | 2.1576 |   |   |   |   |   |   |   |   |   |   |   |
| Employed full or part time | 1.6575 |   |   |   |   |   |   |   |   |   |   |   |
| Lives with care recipient | 1.765 |   |   |   |   |   |   |   |   |   |   |   |
| Hours of care (per 10 hours per week) | 1.536 |   |   |   |   |   |   |   |   |   |   |   |
| Care recipient has dementia | 1.5312 |   |   |   |   |   |   |   |   |   |   |   |
| ADL help (number of ADLs, 0–6) | 1.2379 |   |   |   |   |   |   |   |   |   |   |   |
| Behavior problems (points, centered) | 1.829 |   |   |   |   |   |   |   |   |   |   |   |
| Perceived support (points, 1–4) | 1.1447 |   |   |   |   |   |   |   |   |   |   |   |
| Adult day services (days per week, centered) | 1.282 |   |   |   |   |   |   |   |   |   |   |   |
| Day services × behavior problems | 1.1079 |   |   |   |   |   |   |   |   |   |   |   |
| Note. One SD of behavior problems is 4.53 points in the analytic sample (mean 7.48). Slopes are CES-D-10 points per additional day per week of day services, tested with two-sided t tests. SE = standard error; CI = confidence interval; HC3 = heteroscedasticity-consistent standard errors, type 3; VIF … |   |   |   |   |   |   |   |   |   |   |   |   |
| The model without cases of high influence keeps the centering used for all 231 cases. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Table 7**

| Table 7. Logistic regression of W2 CES-D-10 at 10 or above |   |   |   |   |
|---|---|---|---|---|
| N = 231; 111 events (W2 CES-D-10 of 10 or above) and 120 non-events. |   |   |   |   |
| A. Odds ratios |   |   |   |   |
| Predictor | Odds ratio | 95% CI lower | 95% CI upper | p |
| W1 CES-D-10 (points) | 1.2221 | 1.1405 | 1.3096 | 0 |
| Caregiver age (years) | 1.0055 | 0.9698 | 1.0426 | 0.7649 |
| Female | 1.473 | 0.6537 | 3.3192 | 0.3501 |
| Adult child (vs. spouse or partner) | 1.5698 | 0.5613 | 4.3901 | 0.3901 |
| Other relative or friend (vs. spouse or partner) | 1.1846 | 0.3716 | 3.7761 | 0.7746 |
| Behavior problems (points, 0–24) | 1.1454 | 1.0509 | 1.2484 | 0.002 |
| Perceived support (points, 1–4) | 0.5165 | 0.2905 | 0.9184 | 0.0245 |
| Adult day services (days per week) | 0.7981 | 0.605 | 1.0527 | 0.1104 |
| B. Model fit |   |   |   |   |
| Measure | Value |   |   |   |
| N | 231 |   |   |   |
| Number of events | 111 |   |   |   |
| Events per predictor (8 predictors) | 13.875 |   |   |   |
| −2 log likelihood | 232.475 |   |   |   |
| Nagelkerke R² | 0.4203 |   |   |   |
| C. Average predicted probability of a W2 CES-D-10 of 10 or above |   |   |   |   |
| Day services set for every case to | Probability | 95% CI lower | 95% CI upper |   |
| 0 days per week | 0.5259 | 0.4505 | 0.6012 |   |
| 3 days per week | 0.4146 | 0.3206 | 0.5085 |   |
| Difference, 3 days minus 0 days | -0.1113 | -0.2442 | 0.0215 |   |
| Note. Odds ratios are per one unit of the predictor, shown in parentheses. Female, adult child and other relative or friend are coded 1 = yes, 0 = no. CI = confidence interval. p values are from two-sided Wald tests. The intercept is -1.88 on the log-odds scale. Scores were compared with the cut … |   |   |   |   |
| Predicted probabilities average over all cases with the other predictors as observed; their confidence intervals use the delta method. The model has no product term, so it does not test whether the association differs by behavior problems. |   |   |   |   |
| Not in the plan: an ordinary least squares regression of the W2 CES-D-10 total on these same eight predictors (N = 231) gives b = -0.82 for day services (95% CI -1.26 to -0.39, p &lt; .001). The shorter list of predictors is therefore not why this table and Table 5 differ. |   |   |   |   |
