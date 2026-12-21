# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/analysis.py

[Open the file](output/code/analysis.py) · Python code, 35 KB

```
#!/usr/bin/env python3
"""
analysis.py  -  JAHLE-2026-0117, revision 1
Produces every number, table and figure in the revised paper, the online appendix
and the response to referees.

Usage (from any directory, on a Strathmoor machine):
    python analysis.py --panel  rn_unit_quarter_panel_2020Q3_2025Q3.csv \
                       --workbook SPP_program_workbook.xlsx \
                       --out results  [--reps 1999]

Needs Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl. No other packages.
Random seed is fixed; a full run takes a few minutes on one core.

The panel and workbook may not leave Strathmoor systems (terms DG-24-112, para. 4).
This program and the files it writes to --out contain aggregates only. No hospital is
named and no hospital-level estimate is written (para. 2).
"""
import argparse, json, os
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--panel", required=True); ap.add_argument("--workbook", required=True)
ap.add_argument("--out", default="results"); ap.add_argument("--reps", type=int, default=1999)
A = ap.parse_args()
os.makedirs(A.out, exist_ok=True)
SEED = 20260521
R = {}                                   # every scalar quoted in the text goes here

# Inputs that are not in the panel or workbook (Corporate Finance memo, Oct 8, 2025)
COST_EXTERNAL, COST_INTERNAL = 56300, 8400
TAX = 1.0765
OLD_DIFF, NEW_DIFF = 3.0, 8.0

# =============================================================== 1. load and check
p = pd.read_csv(A.panel)
w = pd.read_excel(A.workbook, sheet_name="Units")
w.columns = ["unit_id", "h_", "s_", "scope", "dep22", "hc22", "rate22", "rank", "group",
             "planned", "actual", "note"]
p = p.merge(w, on="unit_id", how="left", validate="m:1")
quarters = sorted(p.quarter.unique()); T = len(quarters)
p["t"] = p.quarter.map({q: i for i, q in enumerate(quarters)})
p["g"] = p.unit_id.map(p[p.spp_live == 1].groupby("unit_id").t.min()).fillna(99).astype(int)
p["sep"] = p.vol_resign + p.invol + p.retire           # left Strathmoor
p["other"] = p.invol + p.retire
p["S"] = 100 * p.departures / p.hc_avg
p["R22"] = 100 * p.dep22 / p.hc22
p = p.sort_values(["unit_id", "t"]).reset_index(drop=True)

assert len(p) == 3887 and p.unit_id.nunique() == 186
assert (p.hc_start + p.hires + p.xfer_in - p.departures == p.hc_end).all()
assert (p.sep + p.xfer_out == p.departures).all()
assert (p.h_ == p.hospital).all() and (p.s_ == p.service_line).all()
_d22 = p[p.quarter.str.startswith("2022")].groupby("unit_id").agg(d=("departures", "sum"), h=("hc_avg", "mean"))
_chk = w.set_index("unit_id").join(_d22)
assert (_chk.d == _chk.dep22).all()                                    # workbook ranking data = panel
_o = _chk[_chk.scope == "Yes"].sort_values("rank")
assert ((100 * _o.d / _o.h).diff().dropna() <= 1e-9).all()             # rank is exactly the 2022 rate
_g = w.set_index("unit_id").actual.dropna()
assert (p.groupby("unit_id").g.first().loc[_g.index].map(lambda i: quarters[i]) ==
        pd.PeriodIndex(_g, freq="Q").astype(str)).all()                # go-live dates agree
R["rank_is_2022_rate"] = True
R["corr_rank_rate"] = float(_o["rank"].corr(_o["rate22"], method="spearman"))

# unit-level vectors and unit x quarter matrices
U = p.drop_duplicates("unit_id").set_index("unit_id").sort_index()
g, grp, hosp, R22 = U.g.values, U.group.values, U.hospital.values, U.R22.values
N = len(U); tt = np.arange(T)
OOS, NF, TR = grp == "Out of scope", grp == "Not funded", g < 99
closed = U.note.fillna("").str.contains("closed").values
late = U.note.fillna("").str.contains("late").values
SEL = (tt >= quarters.index("2022Q1")) & (tt <= quarters.index("2022Q4"))   # the selection year
NONE = np.zeros(T, bool); t23 = quarters.index("2023Q1")
piv = lambda v: p.pivot(index="unit_id", columns="t", values=v).sort_index().fillna(0).values.astype(float)
H = piv("hc_avg")
OUT = {"departures": "All departures from the unit", "xfer_out": "Transfers to another Strathmoor unit",
       "sep": "All separations from Strathmoor", "vol_resign": "Voluntary resignations",
       "other": "Dismissals and retirements"}
Y = {v: piv(v) for v in list(OUT) + ["xfer_in", "hires"]}
WAVES = ["Wave 1", "Wave 2", "Wave 3"]
pct = lambda b: 100 * (np.exp(b) - 1)

# =============================================================== 2. estimators
def path(y, wt, ctrl, tol=1e-10):
    """Poisson unit + quarter effects with headcount exposure, comparison units only.
    Returns the log quarter effects (first quarter = 0)."""
    c = ctrl & (wt > 0); yy, hh, ww = y[c], H[c], wt[c][:, None]
    l = np.zeros(T)
    for _ in range(1000):
        a = yy.sum(1) / (hh @ np.exp(l))
        n = np.log((ww * yy).sum(0) / (ww * hh * a[:, None]).sum(0)); n -= n[0]
        if np.abs(n - l).max() < tol: return n
        l = n
    return l

def counterfactual(y, wt, ctrl, drop, start=None, pre=None):
    """Expected events without the program: unit's own baseline rate x comparison path."""
    start = g if start is None else start
    e = np.exp(path(y, wt, ctrl))
    if pre is None: pre = (tt[None, :] < start[:, None])
    pre = np.broadcast_to(pre, (N, T)) & ~drop[None, :]
    den = (H * pre) @ e
    a = np.divide((y * pre).sum(1), den, out=np.zeros(N), where=den > 0)
    return H * e[None, :] * a[:, None]

def att(y, wt, ctrl, treat, drop=SEL, start=None, post=None, pre=None):
    start = g if start is None else start
    y0 = counterfactual(y, wt, ctrl, drop, start, pre)
    if post is None: post = tt[None, :] >= start[:, None]
    W = wt[:, None] * treat[:, None] * post
    return np.log((y * W).sum() / (y0 * W).sum())

one = np.ones(N)
strata = [np.where(grp == s)[0] for s in np.unique(grp)]
def draws(reps, seed=SEED):
    """Unit block bootstrap, resampling within wave / not funded / out of scope."""
    rng = np.random.default_rng(seed); W = np.zeros((reps, N))
    for b in range(reps):
        for s in strata: W[b] += np.bincount(rng.choice(s, len(s)), minlength=N)
    return W
BW = draws(A.reps)
def infer(f, reps=None):
    """Point estimate, unit-bootstrap s.e., and leave-one-hospital-out jackknife (CV3) s.e."""
    b = f(one); B = np.array([f(x) for x in BW[:reps]])
    J = []
    for h in np.unique(hosp):
        J.append(f((hosp != h).astype(float)))
    J = np.array(J); ok = np.isfinite(J); G = ok.sum(); J = J[ok]
    cv3 = np.sqrt((G - 1) / G * ((J - b) ** 2).sum())
    se = B[np.isfinite(B)].std(ddof=1); tc = stats.t.ppf(.975, G - 1)
    return dict(b=b, se=se, lo=b - 1.96 * se, hi=b + 1.96 * se, p=2 * stats.norm.sf(abs(b / se)),
                se_h=cv3, lo_h=b - tc * cv3, hi_h=b + tc * cv3, p_h=2 * stats.t.sf(abs(b / cv3), G - 1),
                G=int(G), pct=pct(b), pct_lo=pct(b - 1.96 * se), pct_hi=pct(b + 1.96 * se),
                pct_lo_h=pct(b - tc * cv3), pct_hi_h=pct(b + tc * cv3)), B

# regression versions (dummies; used for replication and for single-indicator checks)
def D(ids, dropfirst=False):
    u, ix = np.unique(ids, return_inverse=True); M = np.zeros((len(ix), len(u))); M[np.arange(len(ix)), ix] = 1
    return M[:, 1:] if dropfirst else M
def sandwich(Binv, scores, cl):
    S = pd.DataFrame(scores).groupby(np.asarray(cl)).sum().values; G = len(S)
    return Binv @ (S.T @ S) @ Binv * G / (G - 1), G
def wls(d, y, regs, fe, wt=None, cl="unit_id", dof=True):
    X = np.hstack([d[regs].values.astype(float), D(d.unit_id)] + [D(d[f], True) for f in fe])
    v = np.ones(len(d)) if wt is None else d[wt].values; yy = d[y].values
    I = np.linalg.pinv(X.T @ (X * v[:, None])); b = I @ (X.T @ (v * yy)); e = yy - X @ b
    V, G = sandwich(I, X * (v * e)[:, None], d[cl])
    nested = d.unit_id.nunique() if cl in ("unit_id", "hospital") else 0    # unit effects nested in clusters
    if dof: V = V * (len(d) - 1) / (len(d) - (np.linalg.matrix_rank(X) - nested + 1))
    k = len(regs); return b[:k], np.sqrt(np.diag(V))[:k], V[:k, :k], len(d), G

… (the rest is in the original file)
```

## code/README.md

[Open the file](output/code/README.md) · text, 2 KB

# Code for JAHLE-2026-0117, revision 1

`analysis.py` produces every number, table, and figure in the revised paper, the online
appendix, and the response to referees.

## Run it

    python analysis.py --panel rn_unit_quarter_panel_2020Q3_2025Q3.csv \
                       --workbook SPP_program_workbook.xlsx --out results

Python 3.10 or later with numpy, pandas, scipy, matplotlib, and openpyxl. A full run takes
3 to 10 minutes. The seed is fixed, so results repeat exactly. `--reps 200` gives a quick run
with slightly different standard errors.

The panel and workbook are not included. They may not leave Strathmoor systems (terms of use
DG-24-112). Outside researchers may apply to the Strathmoor Health Data Governance Office for
supervised on-site access. Replacement costs (\$56,300 and \$8,400) come from the Corporate
Finance memo of October 8, 2025, and are set at the top of the program.

The program stops if the data fail any check in section 1: the headcount identity, the
departure types summing to the total, the workbook's 2022 rates and ranks matching the panel,
and go-live dates matching.

## Where each result comes from

| Exhibit | Output file | Section of analysis.py |
|---|---|---|
| Table 1 | `table1_characteristics.csv` | 11 |
| Figure 1 | `figure1_selection.png` | 4, 12 |
| Table 2 | `table2_effects_all_designs.csv` | 5 |
| Figure 2 | `figure2_event_study.png`, `event_study_*.csv` | 6, 12 |
| Table 3, panel A | `table3_elasticity.csv` | 9 |
| Table 4 | `table4_cost.csv` | 10 |
| Tables A1, A2, A4 | `appendix_robustness.csv`, `table2_effects_all_designs.csv`, `results.json` | 5, 8 |
| Table A3 | `results.json` (`main`, `pooled`) | 5, 7 |
| Tables A5, A6 | `results.json` (`lines`, `placebo`, `rd`) | 4, 8 |
| Table A7 | `results.json` (`main`) | 5 |
| Figures A1, A2 | `figureA1_by_wave.png`, `figureA2_transfers.png` | 6, 12 |
| Submitted estimates and bridge to the new ones | `results.json` (`replication`, `submitted_event`) | 3 |
| Other numbers quoted in the text | `results.json` | all |

Table 3, panel B, is taken from published papers and is not computed.

## Confidentiality

The output holds aggregates only. No hospital-level estimate is written, and the program stops
if any point in Figure 2 or Figure A1 rests on fewer than 10 events.

## code/results/appendix\_robustness.csv

[Open the file](output/code/results/appendix_robustness.csv) · CSV table, 7 KB

| outcome | check | b | se | se\_hospital |
|---|---|---|---|---|
| vol\_resign | Headline | -0.12852638954434184 | 0.06766537160207367 | 0.05918414795437739 |
| vol\_resign | Baseline 2020Q3-2021Q4 only | -0.12345163363207712 | 0.07383423527770744 | 0.05731939112418542 |
| vol\_resign | Baseline 2020Q3-2021Q2 only | -0.09697544313101354 | 0.08275600718083179 | 0.1112857632122471 |
| vol\_resign | Waves 2 and 3 only, baseline from 2023Q1 | -0.13898832316674417 | 0.09837993582684729 | 0.11923784012217678 |
| vol\_resign | Matched on 2022 rate, 2022 kept | -0.16474300192575655 | 0.08262334959478143 | 0.18740738747976024 |
| vol\_resign | Not-funded units as comparison | -0.1318330677081181 | 0.07419245205785037 | 0.07879967027740087 |
| vol\_resign | All non-program units as comparison | -0.12937324962485322 | 0.061346403724458605 | 0.06367473785411391 |
| vol\_resign | Omit first four quarters | -0.1786011256853665 | 0.08307976956814886 | 0.05621615519352072 |
| vol\_resign | Omit units that closed | -0.12859307385654742 | 0.06686390546925224 | 0.05918792643512521 |
| vol\_resign | Omit three late-start units | -0.13141362407411844 | 0.06804400781533791 | 0.05881210075805988 |
| vol\_resign | Omit quarter of go-live | -0.1438883593866288 | 0.07093367497089012 | 0.062172683657378075 |
| vol\_resign | Single program indicator | -0.14335970901277947 | 0.05902685146198827 |   |
| vol\_resign | Service line by quarter effects | -0.13981905625576888 | 0.061291930012808325 |   |
| vol\_resign | Adds vacancy, overtime, agency hours | -0.07839175895231233 | 0.05676882783836496 |   |
| vol\_resign | Hospital by quarter effects, 2022 included | -0.26772945307608204 | 0.05735363825660781 |   |
| vol\_resign | Hospital by quarter effects, 2022 excluded | -0.13594697514326515 | 0.062453152651973404 |   |
| vol\_resign | Six hospitals, 2022 included | -0.280847459864337 | 0.058673249303481355 |   |
| vol\_resign | Six hospitals, 2022 excluded | -0.15513810256571214 | 0.06309311326745555 |   |
| vol\_resign | Linear model, per 100 nurses | -0.5747613653209956 | 0.2666572832498907 |   |
| sep | Headline | -0.08636628097041321 | 0.06031666989098748 | 0.05276595094575103 |
| sep | Baseline 2020Q3-2021Q4 only | -0.08390815709090711 | 0.06808419225815467 | 0.051414851948498 |
| sep | Baseline 2020Q3-2021Q2 only | -0.04692164386182624 | 0.07650715774512298 | 0.10488005736446503 |
| sep | Waves 2 and 3 only, baseline from 2023Q1 | -0.08119667145897011 | 0.08308271688718084 | 0.08023501371643435 |
| sep | Matched on 2022 rate, 2022 kept | -0.11020214196120404 | 0.08182277960092303 | 0.1664162032427895 |
| sep | Not-funded units as comparison | -0.10997233607558123 | 0.06751325247459536 | 0.062270155985706545 |
| sep | All non-program units as comparison | -0.09540033300641487 | 0.05441316581682571 | 0.05464004845513166 |
| sep | Omit first four quarters | -0.1503298693184874 | 0.07491764869203645 | 0.06031071187957291 |
| sep | Omit units that closed | -0.08727715316333971 | 0.0607950514498167 | 0.052848241304448 |
| sep | Omit three late-start units | -0.08917146035174771 | 0.06175382229562536 | 0.052744834834223285 |
| sep | Omit quarter of go-live | -0.09554600267465088 | 0.06445570552796524 | 0.05781469646811463 |
| sep | Single program indicator | -0.0956118424856626 | 0.05244828892649931 |   |
| sep | Service line by quarter effects | -0.09225654230260552 | 0.054851396723573774 |   |
| sep | Adds vacancy, overtime, agency hours | -0.031776640333148254 | 0.05004554433524772 |   |
| sep | Hospital by quarter effects, 2022 included | -0.23904109453658404 | 0.053540207032697455 |   |
| sep | Hospital by quarter effects, 2022 excluded | -0.10399986057010516 | 0.056934853811622284 |   |
| sep | Six hospitals, 2022 included | -0.24919363504859754 | 0.054091709142350806 |   |
| sep | Six hospitals, 2022 excluded | -0.11949895201251337 | 0.056445315972663244 |   |
| sep | Linear model, per 100 nurses | -0.4543242152481051 | 0.28576052401176966 |   |
| xfer\_out | Headline | -0.3588167243995787 | 0.09084235672390593 | 0.10805447499386563 |
| xfer\_out | Baseline 2020Q3-2021Q4 only | -0.3074868595485864 | 0.09916546536202249 | 0.10728405975355676 |
| xfer\_out | Baseline 2020Q3-2021Q2 only | -0.3691223794198345 | 0.11479399916177942 | 0.11106142219272569 |
| xfer\_out | Waves 2 and 3 only, baseline from 2023Q1 | -0.6238524698903551 | 0.141262249167803 | 0.2580619845309197 |
| xfer\_out | Matched on 2022 rate, 2022 kept | -0.41289387649501075 | 0.10486806969648116 | 0.13877488145798908 |
| xfer\_out | Not-funded units as comparison | -0.9771340655474399 | 0.08920083718526242 | 0.0955917399056247 |
| xfer\_out | All non-program units as comparison | -0.6371594619598706 | 0.07963083413115449 | 0.14550438764905027 |
| xfer\_out | Omit first four quarters | -0.3323428232687863 | 0.11109946070767648 | 0.12955765808871433 |
| xfer\_out | Omit units that closed | -0.3656192390586124 | 0.09241088007767274 | 0.10893094669114971 |
| xfer\_out | Omit three late-start units | -0.3754691574258241 | 0.09313068812165429 | 0.10540589768104111 |
| xfer\_out | Omit quarter of go-live | -0.36861617485778375 | 0.09604658548850199 | 0.1056216986694404 |
| xfer\_out | Single program indicator | -0.43827616711116557 | 0.08992291535795925 |   |
| xfer\_out | Service line by quarter effects | -0.4232300708041962 | 0.09493123973501419 |   |
| xfer\_out | Adds vacancy, overtime, agency hours | -0.38267707354112357 | 0.08899984237009383 |   |
| xfer\_out | Hospital by quarter effects, 2022 included | -1.1268664000887072 | 0.08131360027444152 |   |
| xfer\_out | Hospital by quarter effects, 2022 excluded | -0.9426018567951276 | 0.08814522357810856 |   |
| xfer\_out | Six hospitals, 2022 included | -1.111131884192923 | 0.08262008253353403 |   |
| xfer\_out | Six hospitals, 2022 excluded | -0.912198684230457 | 0.08803390888572304 |   |
| xfer\_out | Linear model, per 100 nurses | -0.8071550629736212 | 0.18686621729717773 |   |
| departures | Headline | -0.1571603767866632 | 0.05695441473235342 | 0.06324084519714515 |
| departures | Baseline 2020Q3-2021Q4 only | -0.1405711359697012 | 0.06460700980410058 | 0.06476545564833597 |

… (17 more rows in the original file)

## code/results/event\_study\_departures.csv

[Open the file](output/code/results/event_study_departures.csv) · CSV table, 2 KB

|   | b | se | n\_units |
|---|---|---|---|
| clean-15 | 0.0014946208041074426 | 0.13931885748774725 | 24 |
| clean-14 | 0.024459909418184322 | 0.1284837757995854 | 24 |
| clean-13 | 0.04208086743330522 | 0.11117956249591643 | 27 |
| clean-12 | -0.015357907834100334 | 0.08612044534819514 | 52 |
| clean-11 | 0.04734051695953238 | 0.08309433839674124 | 52 |
| clean-10 | -0.06285517601261413 | 0.06481482393806093 | 80 |
| clean-9 | -0.18158488975458412 | 0.1007007186910754 | 56 |
| clean-8 | -0.05024122465752338 | 0.0850798164207266 | 56 |
| clean-7 | 0.01893782188653746 | 0.07616505142760847 | 53 |
| clean-6 | 0.16345311124709083 | 0.087355525051931 | 28 |
| clean-5 | -0.1761501512490344 | 0.07074409323434001 | 52 |
| clean-4 | 0.05232572160913098 | 0.1198477857487328 | 24 |
| clean-3 | 0.26647322407053314 | 0.11422508885813365 | 27 |
| clean-2 | 0.10240410821984361 | 0.08660300578879339 | 52 |
| clean-1 | 0.04104763623458527 | 0.07869346031544758 | 52 |
| clean+0 | -0.08607279495961867 | 0.08728114709162998 | 80 |
| clean+1 | -0.15585364652016118 | 0.08436734135966463 | 80 |
| clean+2 | -0.26451015338578343 | 0.10378607977985971 | 80 |
| clean+3 | -0.17341547059376708 | 0.09676508719840851 | 80 |
| clean+4 | -0.23715083784913704 | 0.094497266341955 | 80 |
| clean+5 | -0.11358294251985042 | 0.09001365338642996 | 80 |
| clean+6 | -0.11653171133484258 | 0.1259381791638429 | 56 |
| clean+7 | -0.07188034902012994 | 0.10111630066353965 | 56 |
| clean+8 | -0.13749742913559482 | 0.11811999946948198 | 53 |
| clean+9 | -0.04335068815696455 | 0.14493614356462375 | 28 |
| clean+10 | -0.3187558261632449 | 0.1486728530480564 | 28 |
| sel-9 | -0.3080100336519879 | 0.13671178676153323 | 24 |
| sel-8 | -0.013673723538467145 | 0.15259854409205997 | 24 |
| sel-7 | -0.07869730598469375 | 0.11783009874509784 | 27 |
| sel-6 | 0.062390194242214585 | 0.08121847661152892 | 52 |
| sel-5 | 0.12984114424159596 | 0.1249959639007876 | 28 |
| sel-4 | 0.20411211584954395 | 0.0947548644687298 | 56 |
| sel-3 | 0.35756460187217326 | 0.09212616115527898 | 53 |
| sel-2 | 0.3423203624708786 | 0.1171707787658949 | 28 |
| sel-1 | 0.3206385340572122 | 0.12312899966073913 | 28 |

## code/results/event\_study\_sep.csv

[Open the file](output/code/results/event_study_sep.csv) · CSV table, 2 KB

|   | b | se | n\_units |
|---|---|---|---|
| clean-15 | 0.02507169524009085 | 0.17794740463808192 | 24 |
| clean-14 | -0.07708260714252203 | 0.14480715024335766 | 24 |
| clean-13 | 0.04759585626481702 | 0.1381113161846027 | 27 |
| clean-12 | -0.010457106049435965 | 0.09002089520624648 | 52 |
| clean-11 | 0.13961979966037444 | 0.10457706023276649 | 52 |
| clean-10 | -0.04446190543535458 | 0.07544647449437733 | 80 |
| clean-9 | -0.22378711365382625 | 0.1176639245645564 | 56 |
| clean-8 | -0.09959236160290386 | 0.10773901833094396 | 56 |
| clean-7 | 0.05507092720117279 | 0.08834624415186919 | 53 |
| clean-6 | 0.30777952238912815 | 0.10348135695364086 | 28 |
| clean-5 | -0.18223203447421352 | 0.08943672813358047 | 52 |
| clean-4 | 0.14643224609498795 | 0.13351643282995884 | 24 |
| clean-3 | 0.19784234865982706 | 0.13069512845341658 | 27 |
| clean-2 | 0.04030491592468948 | 0.09862311690058796 | 52 |
| clean-1 | -0.06482405026315828 | 0.10034600112975739 | 52 |
| clean+0 | -0.01973411300294997 | 0.09446179233114854 | 80 |
| clean+1 | -0.10163637804761225 | 0.09378086231169376 | 80 |
| clean+2 | -0.14772538700748883 | 0.10597701378517924 | 80 |
| clean+3 | -0.0655196577127166 | 0.11362077958694759 | 80 |
| clean+4 | -0.14857654762937011 | 0.10291405876285908 | 80 |
| clean+5 | -0.08376683146818913 | 0.09886020248544955 | 80 |
| clean+6 | -0.006529737188991328 | 0.12579075648204324 | 56 |
| clean+7 | -0.024897374614661193 | 0.11745004564718252 | 56 |
| clean+8 | -0.1683389365776394 | 0.1272059506670236 | 53 |
| clean+9 | 0.08659025877857045 | 0.170219529155296 | 28 |
| clean+10 | -0.2441318733773623 | 0.1791263998650351 | 28 |
| sel-9 | -0.24035805157993484 | 0.19436637458564163 | 24 |
| sel-8 | -0.010908268434699876 | 0.16116324098462037 | 24 |
| sel-7 | -0.05110596805030561 | 0.13520317879651114 | 27 |
| sel-6 | 0.1486750240118769 | 0.09073039823577447 | 52 |
| sel-5 | 0.04926538700913444 | 0.14272246738052247 | 28 |
| sel-4 | 0.15855215676978754 | 0.10824091049598758 | 56 |
| sel-3 | 0.2241244942299961 | 0.09895453652780699 | 53 |
| sel-2 | 0.35685660788716284 | 0.13280963603854296 | 28 |
| sel-1 | 0.2661075240100202 | 0.1435916137569069 | 28 |

## code/results/event\_study\_vol\_resign.csv

[Open the file](output/code/results/event_study_vol_resign.csv) · CSV table, 2 KB

|   | b | se | n\_units |
|---|---|---|---|
| clean-15 | 0.0441054982728384 | 0.19789008572627054 | 24 |
| clean-14 | -0.03550318086219099 | 0.1591562171243235 | 24 |
| clean-13 | -0.0001612476909906785 | 0.175774998027012 | 27 |
| clean-12 | 0.023297293765164186 | 0.1066230873803223 | 52 |
| clean-11 | 0.12546060167483825 | 0.11326648394420391 | 52 |
| clean-10 | -0.08129039084815931 | 0.08169279586825105 | 80 |
| clean-9 | -0.17370634636367954 | 0.12328982575413241 | 56 |
| clean-8 | -0.12460731128334349 | 0.11582926177712143 | 56 |
| clean-7 | 0.06894841785151956 | 0.096648822973054 | 53 |
| clean-6 | 0.2649690329112924 | 0.10689340225715463 | 28 |
| clean-5 | -0.1913996211279679 | 0.09439682000776449 | 52 |
| clean-4 | 0.18930699584669547 | 0.14161260641089532 | 24 |
| clean-3 | 0.19624748679354545 | 0.14230729840432133 | 27 |
| clean-2 | 0.023213020681074226 | 0.11023902044058626 | 52 |
| clean-1 | -0.031010038293272174 | 0.11416895383798224 | 52 |
| clean+0 | -0.01748306373188302 | 0.10129280196138046 | 80 |
| clean+1 | -0.16269824487636073 | 0.09964329780467748 | 80 |
| clean+2 | -0.21240206114386903 | 0.10642335535231287 | 80 |
| clean+3 | -0.11389085852985188 | 0.13242155971421138 | 80 |
| clean+4 | -0.2031366807698726 | 0.11390690154773653 | 80 |
| clean+5 | -0.1484394235492989 | 0.10738076333749216 | 80 |
| clean+6 | -0.06547272823738653 | 0.13883876730793127 | 56 |
| clean+7 | -0.08927914514593185 | 0.12240569795145115 | 56 |
| clean+8 | -0.20128185541035876 | 0.146971357120019 | 53 |
| clean+9 | 0.07856639423067044 | 0.18283144868871876 | 28 |
| clean+10 | -0.185110597910006 | 0.19915999405157503 | 28 |
| sel-9 | -0.20343387508407107 | 0.19458571203191305 | 24 |
| sel-8 | 0.07036632462263244 | 0.17431006209964783 | 24 |
| sel-7 | -0.049342925805477715 | 0.14427701647292518 | 27 |
| sel-6 | 0.17985159565604522 | 0.09984295596288457 | 52 |
| sel-5 | 0.03711335025688492 | 0.17216615031079768 | 28 |
| sel-4 | 0.07181192116497456 | 0.12550811365851114 | 56 |
| sel-3 | 0.1904341292399206 | 0.11627048004483642 | 53 |
| sel-2 | 0.37498929730650793 | 0.13715611489193502 | 28 |
| sel-1 | 0.2600162802806273 | 0.16394688103964447 | 28 |

## code/results/event\_study\_xfer\_out.csv

[Open the file](output/code/results/event_study_xfer_out.csv) · CSV table, 2 KB

|   | b | se | n\_units |
|---|---|---|---|
| clean-15 | -0.05628438503690328 | 0.21333961927939563 | 24 |
| clean-14 | 0.2272236910904488 | 0.24236191608323154 | 24 |
| clean-13 | 0.022446691422819392 | 0.1847038660155875 | 27 |
| clean-12 | -0.021271043192697507 | 0.16381172990978715 | 52 |
| clean-11 | -0.21326142157341116 | 0.14868943317789096 | 52 |
| clean-10 | -0.11091673602652503 | 0.10993736299899923 | 80 |
| clean-9 | -0.07084815720747352 | 0.157476971798818 | 56 |
| clean-8 | 0.06055963765375183 | 0.13238542166096 | 56 |
| clean-7 | -0.07204582888981065 | 0.14604996908827364 | 53 |
| clean-6 | -0.2115032023038642 | 0.18769176725897613 | 28 |
| clean-5 | -0.15934700433480659 | 0.14021534657016083 | 52 |
| clean-4 | -0.19507910106349854 | 0.24022436307682218 | 24 |
| clean-3 | 0.42091079826072575 | 0.21652162112449763 | 27 |
| clean-2 | 0.2576408465109848 | 0.14915240246083752 | 52 |
| clean-1 | 0.27105955725467346 | 0.1561099254130618 | 52 |
| clean+0 | -0.28274260207778174 | 0.16044064680582992 | 80 |
| clean+1 | -0.31202968325774655 | 0.16372686609807982 | 80 |
| clean+2 | -0.6389814052046097 | 0.2079328535461473 | 80 |
| clean+3 | -0.5132736367981092 | 0.1857689310207097 | 80 |
| clean+4 | -0.5000800653235438 | 0.17859381774525157 | 80 |
| clean+5 | -0.18946198112607646 | 0.17069332569160478 | 80 |
| clean+6 | -0.4546131552328168 | 0.23838135314050726 | 56 |
| clean+7 | -0.1926827248033678 | 0.18890239889023833 | 56 |
| clean+8 | -0.07184319541577883 | 0.20430818510573062 | 53 |
| clean+9 | -0.3816210982408242 | 0.24793498104429626 | 28 |
| clean+10 | -0.5218383738954379 | 0.27141605850212147 | 28 |
| sel-9 | -0.4635500384257694 | 0.23795638783696202 | 24 |
| sel-8 | 0.004194761159632296 | 0.25775831878151173 | 24 |
| sel-7 | -0.13711412885679583 | 0.21024485380533123 | 27 |
| sel-6 | -0.1570730555263219 | 0.16580250568927565 | 52 |
| sel-5 | 0.3506663103390108 | 0.2503281163384408 | 28 |
| sel-4 | 0.29418516454316407 | 0.1678151213740663 | 56 |
| sel-3 | 0.675567575683899 | 0.17494098700743224 | 53 |
| sel-2 | 0.3090519049339082 | 0.2065584772619948 | 28 |
| sel-1 | 0.4592504484255625 | 0.22303230198226456 | 28 |

## code/results/figure1\_selection.png

[Open the file](output/code/results/figure1_selection.png) · picture, 234 KB

Picture, 2160 x 930 pixels (234 KB).

## code/results/figure2\_event\_study.png

[Open the file](output/code/results/figure2_event_study.png) · picture, 182 KB

Picture, 1980 x 1680 pixels (182 KB).

## code/results/figureA1\_by\_wave.png

[Open the file](output/code/results/figureA1_by_wave.png) · picture, 123 KB

Picture, 1860 x 1980 pixels (123 KB).

## code/results/figureA2\_transfers.png

[Open the file](output/code/results/figureA2_transfers.png) · picture, 170 KB

Picture, 2160 x 900 pixels (170 KB).

## code/results/results.json

[Open the file](output/code/results/results.json) · JSON data, 81 KB

```
{
 "rank_is_2022_rate": true,
 "corr_rank_rate": -0.9999795161020486,
 "replication": {
  "col1": {
   "b": -0.4032326885823567,
   "se": 0.04605853636577382,
   "n": 3887
  },
  "col2": {
   "b": -0.3691475250584606,
   "se": 0.044090070117160055,
   "n": 3887
  },
  "col3": {
   "b": -0.37306382920039205,
   "se": 0.04564330095509444,
   "n": 3887
  },
  "col4": {
   "b": -0.31979466742406415,
   "se": 0.044655102056428066,
   "n": 3679
  }
 },
 "submitted_se_hospital": 0.06687307492392532,
 "ln1p_per_nurse": -0.024562072799914195,
 "ln1p_per_1000": -0.5265789480605507,
 "zeros": 208,
 "submitted_event": {
  "L4": [
   0.04355654483898372,
   0.07615760895152911
  ],
  "L3": [
   0.15479089690976805,
   0.07667693470522792
  ],
  "L2": [
   0.024917296055200044,
   0.09153097775335498
  ],
  "L5": [
   -0.18830524032691742,
   0.06691390600817523
  ],
  "F0": [
   -0.36515309148282965,
   0.0975727148235195
  ],
  "F1": [
   -0.38384462699104915,
   0.09718851273407426
  ],
  "F2": [
   -0.5698235403139271,
   0.10396339862503151
  ],
  "F3": [
   -0.4590339560486084,
   0.10045338357559956
  ],
  "F4": [
   -0.5367827602093207,
   0.09960477725809037
  ],
  "F5": [
   -0.3927069871963549,
   0.095765417909702
  ],
  "F6": [
   -0.5090358050045702,
   0.12065293841408392
  ],
  "F7": [
   -0.42636653509359723,
   0.10789560434043861
  ],
  "F8": [
   -0.4871610720826962,
   0.09600890109829326
  ]
 },
 "twfe_neg_weight_share": 0.0,
 "twfe_neg_weight_sum": 0.0,
 "placebo_units": [
  12,
  24,
  34
 ],
 "placebo_submitted_spec": [
  -0.2243443458105761,
  0.06055562570765691
 ],
 "placebo": {
  "departures": {
   "with2022": [
    -0.2189384798609131,
    0.06719209352471295
   ],
   "without2022": [
    -0.11687667842614943,
    0.07998506048021731
   ]
  },
  "xfer_out": {
   "with2022": [
    -0.29436641829176863,
    0.09643177220139776
   ],
   "without2022": [
    -0.20957299343079133,
    0.11829273011451809
   ]
  },
  "sep": {
   "with2022": [
    -0.19002541472176215,
    0.07282418100943767
   ],
   "without2022": [
    -0.08170129185596188,
    0.08424253998771374
   ]
  },
  "vol_resign": {
   "with2022": [
    -0.19267845252590388,
    0.07756303399006853
   ],
   "without2022": [
    -0.0699142716646421,
    0.08870810180167674
   ]
  },
  "other": {
   "with2022": [
    -0.17092590376082506,
    0.1675441320205584
   ],
   "without2022": [
    -0.14862901832921724,
    0.18188306635344195
   ]
  }
 },
 "main": {
  "departures": {
   "all_with2022": {
    "b": -0.3680092655883117,
    "se": 0.04419011079493231,
    "lo": -0.45462188274637905,
    "hi": -0.28139664843024437,
    "p": 8.231348184194009e-17,
    "se_h": 0.08581075762164724,
    "lo_h": -0.5658892275088326,
    "hi_h": -0.1701293036677908,
    "p_h": 0.002656344123480351,
    "G": 9,
    "pct": -30.788923115442913,
    "pct_lo": -36.53120909684928,
    "pct_hi": -24.5271085937407,
    "pct_lo_h": -43.21450300780229,
    "pct_hi_h": -15.64442653062913
   },
   "nf_with2022": {
    "b": -0.5566520511333585,
    "se": 0.04955302309494521,
    "lo": -0.6537759763994511,
    "hi": -0.4595281258672659,
    "p": 2.79312352173043e-29,
    "se_h": 0.06308956050905103,
    "lo_h": -0.7021368385554436,
    "hi_h": -0.4111672637112734,
    "p_h": 2.143608213944906e-05,
    "G": 9,
    "pct": -42.68753525645845,
    "pct_lo": -47.99217387875926,
    "pct_hi": -36.84183977768364,
    "pct_lo_h": -50.44746859150291,
    "pct_hi_h": -33.712395278025284
   },
   "oos_with2022": {
    "b": -0.23923705926812805,
    "se": 0.05016835791231863,
    "lo": -0.33756704077627253,
    "hi": -0.14090707775998354,
    "p": 1.8543301166470059e-06,
    "se_h": 0.06809238571045949,
    "lo_h": -0.39625838229236465,
    "hi_h": -0.08221573624389142,
    "p_h": 0.00792183562958904,
    "G": 9,
    "pct": -21.27717594995736,
    "pct_lo": -28.649586076831103,
    "pct_hi": -13.14299825804387,
    "pct_lo_h": -32.71671746119837,
    "pct_hi_h": -7.892677161818639
   },
   "headline": {
    "b": -0.1571603767866632,
    "se": 0.05695441473235342,
    "lo": -0.2687910296620759,
    "hi": -0.045529723911250486,
    "p": 0.005790647187763484,
    "se_h": 0.06324084519714515,
    "lo_h": -0.3029940273250864,
    "hi_h": -0.011326726248239966,
    "p_h": 0.03780937324288491,
    "G": 9,
    "pct": -14.54330048816045,
    "pct_lo": -23.569704439174966,
    "pct_hi": -4.450879878580871,
    "pct_lo_h": -26.139649220404937,
    "pct_hi_h": -1.1262820393434958
   },
   "nf_no2022": {
    "b": -0.3724502604272727,
    "se": 0.055985910887,
    "lo": -0.48218264576579273,
    "hi": -0.26271787508875266,
    "p": 2.8801633556322162e-11,
    "se_h": 0.06697104173934372,
    "lo_h": -0.5268857596171301,
    "hi_h": -0.21801476123741528,
    "p_h": 0.0005338163556621835,
    "G": 9,
    "pct": -31.095607654411793,
    "pct_lo": -38.2565720291433,
    "pct_hi": -23.10411908526111,
    "pct_lo_h": -40.9559115699587,
    "pct_hi_h": -19.588642813238977
   },
   "all_no2022": {
    "b": -0.24675230095336276,
    "se": 0.049653406948093025,
    "lo": -0.3440729785716251,
    "hi": -0.14943162333510043,
    "p": 6.712789632749867e-07,
    "se_h": 0.07204088217029082,
    "lo_h": -0.4128788731418095,
    "hi_h": -0.08062572876491605,
    "p_h": 0.009018866437099052,
    "G": 9,
    "pct": -21.866579469819513,
    "pct_lo": -29.112280668325564,
    "pct_hi": -13.880267819277481,
    "pct_lo_h": -33.82575672445931,
    "pct_hi_h": -7.746109338548413
   },
   "Wave 1": {
    "b": -0.17746088888884073,
    "se": 0.07896039655107367,
    "lo": -0.33222326612894515,
    "hi": -0.022698511648736347,
    "p": 0.024610194590137878,
    "se_h": 0.11731567360219308,
    "lo_h": -0.44799131733976016,
    "hi_h": 0.09306953956207872,
    "p_h": 0.1688155040717553,
    "G": 9,
    "pct": -16.260624990466553,
    "pct_lo": -28.267284988145892,
    "pct_hi": -2.244283855302742,
    "pct_lo_h": -36.10897685517036,
    "pct_hi_h": 9.75380549301379
   },
   "Wave 2": {
    "b": -0.07165048500157278,
    "se": 0.07565532138383416,
    "lo": -0.21993491491388772,
    "hi": 0.07663394491074216,
    "p": 0.34360580595949186,
    "se_h": 0.10161464104273393,
    "lo_h": -0.30597426744340417,
    "hi_h": 0.1626732974402586,
    "p_h": 0.5007466377910491,
    "G": 9,
    "pct": -6.914381284041726,
    "pct_lo": -19.74289683326502,
    "pct_hi": 7.9646793845931985,
    "pct_lo_h": -26.359443118973168,
    "pct_hi_h": 17.665221159744426
   },
   "Wave 3": {
    "b": -0.2569435158903971,
    "se": 0.08373908698507956,
    "lo": -0.42107212638115304,
    "hi": -0.09281490539964116,
    "p": 0.00215221232252427,
    "se_h": 0.06271162823709028,
    "lo_h": -0.40155678993051364,
    "hi_h": -0.11233024185028057,
    "p_h": 0.0034509732095033266,
    "G": 9,
    "pct": -22.658810198587986,
    "pct_lo": -34.3657239926168,
    "pct_hi": -8.863782709735979,
    "pct_lo_h": -33.07226895914908,
    "pct_hi_h": -10.625094458274841
   },
   "first4": {
    "b": -0.16755795645779292,
    "se": 0.06309578327067948,
    "lo": -0.2912256916683247,
    "hi": -0.043890221247261135,
    "p": 0.007916450190110546,
    "se_h": 0.07408965915644809,
    "lo_h": -0.3384090168484294,
    "hi_h": 0.003293103932843572,
    "p_h": 0.05359201719708,
    "G": 9,
    "pct": -15.427239950754434,
    "pct_lo": -25.265301100581006,
    "pct_hi": -4.294098354855713,
    "pct_lo_h": -28.70963613418961,
    "pct_hi_h": 0.3298532156532641
   },
   "after4": {
    "b": -0.14856112542403538,
    "se": 0.06844147591514055,
    "lo": -0.28270641821771086,
    "hi": -0.014415832630359893,
    "p": 0.02995914741800674,
    "se_h": 0.06281805418625633,
    "lo_h": -0.29341981814302187,
    "hi_h": -0.0037024327050489136,
    "p_h": 0.04560497596243395,
    "G": 9,
    "pct": -13.805268133513804,
    "pct_lo": -24.62589599817604,
    "pct_hi": -1.431242202817229,
    "pct_lo_h": -25.429098719955423,
    "pct_hi_h": -0.36955871520869543
   },
   "year2022": {
    "b": 0.1747014984655543,

… (the rest is in the original file)
```

## code/results/table1\_characteristics.csv

[Open the file](output/code/results/table1_characteristics.csv) · CSV table, 1 KB

|   | Program | Not funded | Out of scope |
|---|---|---|---|
| Units | 80.000 | 50.000 | 56.000 |
| Unit-quarters, 2020Q3-2025Q3 | 1680.000 | 1040.000 | 1167.000 |
| Average nurse headcount | 46.040 (11.706) | 44.888 (11.273) | 48.821 (10.846) |
| Base hourly rate (\$) | 40.762 (1.000) | 40.722 (1.138) | 40.827 (0.917) |
| Night and weekend share of hours | 0.419 (0.047) | 0.412 (0.047) | 0.421 (0.039) |
| departures 2020Q3-2021Q4 | 8.058 (2.549) | 6.670 (1.859) | 8.474 (3.290) |
| departures 2022 | 9.692 (2.692) | 4.884 (1.089) | 8.558 (2.792) |
| departures 2023Q1-2025Q3 | 6.621 (1.715) | 7.219 (1.942) | 7.628 (1.963) |
| vol\_resign 2020Q3-2021Q4 | 4.833 (1.865) | 4.165 (1.468) | 5.113 (2.216) |
| vol\_resign 2022 | 5.779 (1.770) | 3.131 (1.175) | 5.326 (2.167) |
| vol\_resign 2023Q1-2025Q3 | 4.064 (1.165) | 3.684 (1.423) | 4.706 (1.411) |
| xfer\_out 2020Q3-2021Q4 | 2.358 (1.307) | 1.712 (0.939) | 2.480 (1.258) |
| xfer\_out 2022 | 2.974 (1.630) | 1.158 (0.754) | 2.415 (1.169) |
| xfer\_out 2023Q1-2025Q3 | 1.672 (0.728) | 2.704 (1.001) | 2.079 (0.829) |
| Medical-surgical (share of units) | 0.375 | 0.420 | 0.536 |
| Intensive care (share of units) | 0.200 | 0.180 | 0.161 |

## code/results/table2\_effects\_all\_designs.csv

[Open the file](output/code/results/table2_effects_all_designs.csv) · CSV table, 19 KB

| spec | outcome | b | se | lo | hi | se\_hospital | lo\_hospital | hi\_hospital | pct | pct\_lo | pct\_hi | p | p\_hospital |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all\_with2022 | departures | -0.3680092655883117 | 0.04419011079493231 | -0.45462188274637905 | -0.28139664843024437 | 0.08581075762164724 | -0.5658892275088326 | -0.1701293036677908 | -30.788923115442913 | -36.53120909684928 | -24.5271085937407 | 8.231348184194009e-17 | 0.002656344123480351 |
| nf\_with2022 | departures | -0.5566520511333585 | 0.04955302309494521 | -0.6537759763994511 | -0.4595281258672659 | 0.06308956050905103 | -0.7021368385554436 | -0.4111672637112734 | -42.68753525645845 | -47.99217387875926 | -36.84183977768364 | 2.79312352173043e-29 | 2.143608213944906e-05 |
| oos\_with2022 | departures | -0.23923705926812805 | 0.05016835791231863 | -0.33756704077627253 | -0.14090707775998354 | 0.06809238571045949 | -0.39625838229236465 | -0.08221573624389142 | -21.27717594995736 | -28.649586076831103 | -13.14299825804387 | 1.8543301166470059e-06 | 0.00792183562958904 |
| headline | departures | -0.1571603767866632 | 0.05695441473235342 | -0.2687910296620759 | -0.045529723911250486 | 0.06324084519714515 | -0.3029940273250864 | -0.011326726248239966 | -14.54330048816045 | -23.569704439174966 | -4.450879878580871 | 0.005790647187763484 | 0.03780937324288491 |
| nf\_no2022 | departures | -0.3724502604272727 | 0.055985910887 | -0.48218264576579273 | -0.26271787508875266 | 0.06697104173934372 | -0.5268857596171301 | -0.21801476123741528 | -31.095607654411793 | -38.2565720291433 | -23.10411908526111 | 2.8801633556322162e-11 | 0.0005338163556621835 |
| all\_no2022 | departures | -0.24675230095336276 | 0.049653406948093025 | -0.3440729785716251 | -0.14943162333510043 | 0.07204088217029082 | -0.4128788731418095 | -0.08062572876491605 | -21.866579469819513 | -29.112280668325564 | -13.880267819277481 | 6.712789632749867e-07 | 0.009018866437099052 |
| Wave 1 | departures | -0.17746088888884073 | 0.07896039655107367 | -0.33222326612894515 | -0.022698511648736347 | 0.11731567360219308 | -0.44799131733976016 | 0.09306953956207872 | -16.260624990466553 | -28.267284988145892 | -2.244283855302742 | 0.024610194590137878 | 0.1688155040717553 |
| Wave 2 | departures | -0.07165048500157278 | 0.07565532138383416 | -0.21993491491388772 | 0.07663394491074216 | 0.10161464104273393 | -0.30597426744340417 | 0.1626732974402586 | -6.914381284041726 | -19.74289683326502 | 7.9646793845931985 | 0.34360580595949186 | 0.5007466377910491 |
| Wave 3 | departures | -0.2569435158903971 | 0.08373908698507956 | -0.42107212638115304 | -0.09281490539964116 | 0.06271162823709028 | -0.40155678993051364 | -0.11233024185028057 | -22.658810198587986 | -34.3657239926168 | -8.863782709735979 | 0.00215221232252427 | 0.0034509732095033266 |
| first4 | departures | -0.16755795645779292 | 0.06309578327067948 | -0.2912256916683247 | -0.043890221247261135 | 0.07408965915644809 | -0.3384090168484294 | 0.003293103932843572 | -15.427239950754434 | -25.265301100581006 | -4.294098354855713 | 0.007916450190110546 | 0.05359201719708 |
| after4 | departures | -0.14856112542403538 | 0.06844147591514055 | -0.28270641821771086 | -0.014415832630359893 | 0.06281805418625633 | -0.29341981814302187 | -0.0037024327050489136 | -13.805268133513804 | -24.62589599817604 | -1.431242202817229 | 0.02995914741800674 | 0.04560497596243395 |
| year2022 | departures | 0.1747014984655543 | 0.06743561342137898 | 0.04252769615965152 | 0.3068753007714571 | 0.03801782493392483 | 0.0870322369564556 | 0.262370759974653 | 19.089068085542117 | 4.3444955391552575 | 35.917146987030236 | 0.009579723047347144 | 0.001766385025091247 |
| waiting2023 | departures | 0.06116767803308412 | 0.07965829208039076 | -0.09496257444448175 | 0.21729793051065 | 0.07526196462327833 | -0.11238672361178534 | 0.23472207967795358 | 6.307715392952051 | -9.059303110764816 | 24.271428949283248 | 0.4425609515192286 | 0.4398866978575741 |
| notfunded | departures | 0.17953242014425871 | 0.06414616435348623 | 0.05380593801142569 | 0.30525890227709174 | 0.05872708344545202 | 0.04410752287056624 | 0.3149573174179512 | 19.665769925384268 | 5.527979258779503 | 35.697628178013694 | 0.005129256174633037 | 0.015652224687079216 |
| inscope | departures | 0.0033132454418331636 | 0.05642239880928868 | -0.10727465622437266 | 0.11390114710803897 | 0.049210060636179095 | -0.11016535787884357 | 0.11679184876250989 | 0.3318740306447854 | -10.172107879103242 | 12.064134077119192 | 0.9531734042693258 | 0.9479723954587752 |
| all\_with2022 | xfer\_out | -0.793819592173758 | 0.07165679994698551 | -0.9342669200698496 | -0.6533722642776664 | 0.17803020825349467 | -1.2043579885975755 | -0.38328119574994046 | -54.78854003214859 | -60.71262321347818 | -47.97117345014787 | 1.6027685099648466e-28 | 0.0021141389415510804 |
| nf\_with2022 | xfer\_out | -1.2157323655247474 | 0.08058386083097001 | -1.3736767327534487 | -1.057787998296046 | 0.10407453599754653 | -1.4557286759045445 | -0.9757360551449503 | -70.35072063391105 | -74.68256083761763 | -65.2776980606096 | 1.9855938326349658e-51 | 2.6311872345126108e-06 |
| oos\_with2022 | xfer\_out | -0.46869339174100966 | 0.07967064348037707 | -0.6248478529625487 | -0.31253893051947057 | 0.13548030564778843 | -0.7811115368035341 | -0.15627524667848525 | -37.41805648494414 | -46.465712684477566 | -26.841285267544013 | 4.031712323578018e-09 | 0.00857415943734919 |
| headline | xfer\_out | -0.3588167243995787 | 0.09084235672390593 | -0.5368677435784344 | -0.18076570522072305 | 0.10805447499386563 | -0.607990790562748 | -0.10964265823640942 | -30.149764193996877 | -41.54235690029326 | -16.536911455146974 | 7.818924617716068e-05 | 0.010529065362708616 |
| nf\_no2022 | xfer\_out | -0.9771340655474399 | 0.08920083718526242 | -1.1519677064305542 | -0.8023004246643255 | 0.0955917399056247 | -1.1975690130611716 | -0.7566991180337083 | -62.36117413425526 | -68.39856662420843 | -55.17034953113517 | 6.335590283672972e-28 | 7.203329954104108e-06 |
| all\_no2022 | xfer\_out | -0.6371594619598706 | 0.07963083413115449 | -0.7932358968569334 | -0.4810830270628078 | 0.14550438764905027 | -0.9726931815689305 | -0.30162574235081074 | -47.12076524818715 | -54.76214261142259 | -38.1886404583923 | 1.2299608526016209e-15 | 0.0023520291135643136 |
| Wave 1 | xfer\_out | -0.35734672557304586 | 0.11961874680782872 | -0.5917994693163902 | -0.12289398182970157 | 0.1367291903706275 | -0.6726448039708305 | -0.042048647175261245 | -30.04700892276857 | -44.666931326292925 | -11.564258445394094 | 0.002813791673226588 | 0.03095974099954881 |
| Wave 2 | xfer\_out | -0.23370698141897522 | 0.14764214924195057 | -0.5230855939331983 | 0.055671631095247864 | 0.2071378498520919 | -0.7113677197351987 | 0.2439537568972483 | -20.840626641160796 | -40.731107375212495 | 5.725045855563038 | 0.11343773793615149 | 0.29190396251282247 |
| Wave 3 | xfer\_out | -0.5439894266079884 | 0.1438618222853192 | -0.8259585982872141 | -0.2620202549287628 | 0.23368243060180602 | -1.0828620779003137 | -0.005116775315663236 | -41.9571947798372 | -56.218489756314064 | -23.05045625255421 | 0.00015599097748892683 | 0.048319803279509195 |
| first4 | xfer\_out | -0.425984409172382 | 0.10987239885972941 | -0.6413343109374516 | -0.21063450740731238 | 0.11068292929746401 | -0.6812197018288444 | -0.17074911651591967 | -34.68734751756417 | -47.34106788223495 | -18.99299126021704 | 0.00010571630444608903 | 0.004886588277032577 |
| after4 | xfer\_out | -0.30854759832576817 | 0.10521790213904968 | -0.5147746865183055 | -0.10232051013323082 | 0.11819811581912178 | -0.5811129421780039 | -0.03598225447353243 | -26.548701022146805 | -40.23647652749285 | -9.72598320753515 | 0.0033628505861459422 | 0.031109640856930833 |

… (the rest is in the original file)

## code/results/table3\_elasticity.csv

[Open the file](output/code/results/table3_elasticity.csv) · CSV table, 1 KB

| outcome | point | sep\_elasticity | supply\_elasticity | markdown\_pct | wage\_share\_pct |
|---|---|---|---|---|---|
| vol\_resign | b | -2.828845390511635 | 5.65769078102327 | 15.020222970558308 | 84.97977702944169 |
| vol\_resign | lo | -5.747881360132326 | 11.495762720264652 | 8.00271277861477 | 91.99728722138522 |
| vol\_resign | hi | 0.09019057910905719 | -0.18038115821811437 | 100.0 | 0.0 |
| vol\_resign | lo\_h | -5.8327240493990375 | 11.665448098798075 | 7.895496410386759 | 92.10450358961323 |
| vol\_resign | hi\_h | 0.17503326837576855 | -0.3500665367515371 | 100.0 | 0.0 |
| sep | b | -1.9009081067705271 | 3.8018162135410543 | 20.825453443636892 | 79.17454655636311 |
| sep | lo | -4.502926315063853 | 9.005852630127706 | 9.99415079319669 | 90.00584920680332 |
| sep | hi | 0.7011101015227985 | -1.402220203045597 | 100.0 | 0.0 |
| sep | lo\_h | -4.579032561379964 | 9.158065122759927 | 9.844394458147576 | 90.15560554185242 |
| sep | hi\_h | 0.7772163478389091 | -1.5544326956778183 | 100.0 | 0.0 |

## code/results/table4\_cost.csv

[Open the file](output/code/results/table4_cost.csv) · CSV table, 1 KB

|   | vol\_resign | sep | submitted |
|---|---|---|---|
| observed | 1293.0 | 1582.0 | 2063.0 |
| avoided | 177.33679873571668 | 142.70522240064048 | 921.1315280879337 |
| xfer\_avoided | 207.61614345282064 | 207.61614345282064 |   |
| xfer\_extra | 303.6937985566782 | 303.6937985566782 |   |
| sav\_ext | 9984061.76882085 | 8034304.021156059 |   |
| sav\_x | 1743975.6050036934 | 1743975.6050036934 |   |
| cost\_x | -2551027.9078760967 | -2551027.9078760967 |   |
| total | 9177009.465948448 | 7227251.718283655 |   |
| net | -24101660.534051552 | -26051418.281716347 | 18581035.031350665 |
| ratio | 0.27576250691354093 | 0.2171736946904325 |   |
| ratio\_lo | -0.05707904947617321 | -0.13426171494174 |   |
| ratio\_hi | 0.6086040633032551 | 0.5686091043226049 |   |
| ratio\_ext | 0.3000138457703042 | 0.2414250335471958 |   |
| per\_retained | 187658.00576785466 | 233198.68355322813 |   |
| breakeven\_n | 591.0953818827709 | 591.0953818827709 |   |
| breakeven\_b | -0.37648270240924253 | -0.3174627250671098 |   |
| p\_breakeven | 0.0 | 0.0 |   |
| se\_net | 717920.4192339248 | 717920.4192339248 |   |
| breakeven\_pct | -31.372901158119237 | -27.2006183810784 |   |
| saving |   |   | 51859705.031350665 |

## Hernandez\_JAHLE-2026-0117\_online\_appendix.docx

[Open the file](output/Hernandez_JAHLE-2026-0117_online_appendix.docx) · Word document, 293 KB

**Online Appendix to “Paying for Nights: Shift Premiums and Nurse Retention in a Large Hospital System”**

Shirley Hernandez, Thomas Guerrero, Rachel Lopez, and Emeka Fox

This appendix reports supporting results. The notation is that of the paper. Effects are changes in log rates unless stated otherwise, and exp(*θ*) − 1 gives the proportional change. “Excluding 2022” means that the four quarters used to rank units are left out of the baseline.

#### A. Alternative samples, baselines, and comparison groups

Table A1 varies one element of the preferred design at a time. Estimates for resignations lie between −0.10 and −0.18. They are smallest when the baseline consists of the earliest four quarters and largest when those quarters are dropped. Using unfunded units as the comparison leaves the resignation estimate unchanged but nearly triples the transfer estimate, because the unfunded units lose nurses to program units.

**Table A1.** Robustness of the main estimates

|                                                                 | Voluntary resignations | All separations | Transfers      | All departures |
|-----------------------------------------------------------------|------------------------|-----------------|----------------|----------------|
| Preferred design (Table 2, row D)                               | −0.129 (0.068)         | −0.086 (0.060)  | −0.359 (0.091) | −0.157 (0.057) |
| Baseline 2020Q3–2021Q4 only                                     | −0.123 (0.074)         | −0.084 (0.068)  | −0.307 (0.099) | −0.141 (0.065) |
| Baseline 2020Q3–2021Q2 only                                     | −0.097 (0.083)         | −0.047 (0.077)  | −0.369 (0.115) | −0.132 (0.073) |
| Omit 2020Q3–2021Q2                                              | −0.179 (0.083)         | −0.150 (0.075)  | −0.332 (0.111) | −0.193 (0.065) |
| Waves 2 and 3 only, baseline after selection (from 2023Q1)      | −0.139 (0.098)         | −0.081 (0.083)  | −0.624 (0.141) | −0.227 (0.071) |
| Comparison units reweighted to each wave’s 2022 rate; 2022 kept | −0.165 (0.083)         | −0.110 (0.082)  | −0.413 (0.105) | −0.190 (0.075) |
| Not-funded units as comparison                                  | −0.132 (0.074)         | −0.110 (0.068)  | −0.977 (0.089) | −0.372 (0.056) |
| All non-program units as comparison                             | −0.129 (0.061)         | −0.095 (0.054)  | −0.637 (0.080) | −0.247 (0.050) |
| Omit three units that closed                                    | −0.129 (0.067)         | −0.087 (0.061)  | −0.366 (0.092) | −0.160 (0.058) |
| Omit three late-starting units                                  | −0.131 (0.068)         | −0.089 (0.062)  | −0.375 (0.093) | −0.164 (0.059) |
| Omit quarter of go-live                                         | −0.144 (0.071)         | −0.096 (0.064)  | −0.369 (0.096) | −0.167 (0.061) |
| Single program indicator (Poisson regression)                   | −0.143 (0.059)         | −0.096 (0.052)  | −0.438 (0.090) | −0.186 (0.050) |
| with service-line-by-quarter effects                            | −0.140 (0.061)         | −0.092 (0.055)  | −0.423 (0.095) | −0.178 (0.053) |
| Linear model, departures per 100 nurses                         | −0.57 (0.27)           | −0.45 (0.29)    | −0.81 (0.19)   | −1.26 (0.38)   |
| Baseline mean per 100 nurses, program units                     | 4.76                   | 5.63            | 2.39           | 8.02           |

*Note:* Standard errors clustered by unit in parentheses (136 units, except 130 in the not-funded row, 186 in the all-units row, 108 for Waves 2 and 3, 135 without closed units, and 133 without late starters). Rows above the line use equation (2) with a block bootstrap. Rows below it are regressions with unit and quarter effects on the preferred sample. In the reweighted row, entropy weights match the mean and variance of the 2022 rate wave by wave; the effective number of comparison units is 7, 20, and 8 for Waves 1 to 3, so this row is less reliable than its standard error suggests.

#### B. Effects by wave

**Table A2.** Effects by wave and time since go-live

|                     | Voluntary resignations | All separations | Transfers      | All departures |
|---------------------|------------------------|-----------------|----------------|----------------|
| Wave 1              | −0.149 (0.098)         | −0.111 (0.086)  | −0.357 (0.120) | −0.177 (0.079) |
| Wave 2              | −0.049 (0.088)         | −0.022 (0.079)  | −0.234 (0.148) | −0.072 (0.076) |
| Wave 3              | −0.230 (0.097)         | −0.144 (0.090)  | −0.544 (0.144) | −0.257 (0.084) |
| First four quarters | −0.125 (0.072)         | −0.083 (0.066)  | −0.426 (0.110) | −0.168 (0.063) |
| After four quarters | −0.132 (0.081)         | −0.089 (0.073)  | −0.309 (0.105) | −0.149 (0.068) |

*Note:* Preferred design. Standard errors clustered by unit in parentheses (block bootstrap; 84, 84, and 80 units by wave, 136 in the last two rows). Baseline means for program units are in Table A1.

**Figure A1.** Voluntary resignations by wave and calendar quarter

(picture: Three panels, one per wave, of quarterly log ratios with confidence intervals.)

*Note:* Log ratio of actual to expected resignations with 95 percent confidence intervals, clustered by unit (block bootstrap; 84, 84, and 80 units). The shaded year was used to rank units and is not in the baseline. The dashed line marks go-live. Transfers by wave and quarter are not shown because some of the underlying counts fall below the limit set by the data terms.

#### C. Pre-program leads

We test whether the 15 solid leads in Figure 2 are jointly zero. With 80 treated units, the usual chi-square reference is badly sized: in simulated data with no effect and no pre-trend it rejects at the 5 percent level 26 percent of the time. We therefore simulate the reference distribution by drawing Poisson counts from the fitted no-effect model (199 draws). The resulting *p*-values are 0.03 for resignations and 0.12 for transfers. A linear trend through the leads has a slope of 0.005 per quarter (standard error 0.009) for resignations and 0.013 (0.015) for transfers, with standard errors clustered by unit.

#### D. Inference with nine hospitals

**Table A3.** Inference by unit and by hospital

|                                            | Voluntary resignations | All separations | Transfers | All departures |
|--------------------------------------------|------------------------|-----------------|-----------|----------------|
| Preferred estimate                         | −0.129                 | −0.086          | −0.359    | −0.157         |
| *p*, clustered by unit                     | 0.058                  | 0.152           | \<0.001   | 0.006          |
| *p*, clustered by hospital, jackknife      | 0.062                  | 0.140           | 0.011     | 0.038          |
| Single program indicator                   | −0.143                 | −0.096          | −0.438    | −0.186         |
| Standard error, by unit                    | 0.059                  | 0.052           | 0.090     | 0.050          |
| Standard error, by hospital (conventional) | 0.037                  | 0.031           | 0.112     | 0.047          |
| *p*, by hospital, wild score bootstrap     | 0.004                  | 0.016           | 0.012     | 0.008          |

*Note:* 136 units and 9 hospitals. The jackknife omits one hospital at a time and uses the *t* distribution with 8 degrees of freedom. The wild score bootstrap imposes no effect and uses all 512 sign patterns. Conventional standard errors clustered by hospital are often smaller than those clustered by unit, which is the known downward bias with few clusters and not a gain in precision. Baseline means are in Table A1.


… (the rest is in the original file)

## Hernandez\_JAHLE-2026-0117\_response\_to\_referees.docx

[Open the file](output/Hernandez_JAHLE-2026-0117_response_to_referees.docx) · Word document, 45 KB

May 2026

Dr. Beatriz Crabtree

Co-editor, *Journal of Applied Health and Labor Economics*

**Re: JAHLE-2026-0117, revised.** New title: “Paying for Nights: Shift Premiums and Nurse Retention in a Large Hospital System”

Dear Dr. Crabtree,

Thank you for the invitation to revise and for two careful reports. Our main findings have changed, and we want to say so at the start.

The submitted paper reported that the program cut separations by 31 percent and saved \$18.6 million more than it cost. The revised paper reports that voluntary resignations fell by 12 percent, with a 95 percent confidence interval from −23 percent to zero. Avoided turnover returned about 28 cents per dollar of premium. The program did not pay for itself.

Four corrections account for the change. The first three are ours and were not raised by the referees.

> **1. How units were chosen.** The submitted paper said that the order of entry was unrelated to turnover. That was wrong. After we submitted, we received the program memo and workbook. They show that units were ranked on their 2022 departure rate and funded from the top down. We can reproduce the ranking exactly. Turnover in units chosen this way falls without any program. When we apply the same rule to hospitals where no unit was funded, the submitted regression gives a false effect of −20 percent. We now leave 2022 out of the baseline and use the three out-of-scope hospitals, whose units were not ranked, as the comparison group (Sections 2 and 4.2, Figure 1).
>
> **2. What was counted.** The submitted outcome included transfers to other units in the same system, although the text described it as resignations, retirements, and dismissals. Transfers were 30 percent of departures from program units. They responded more to the program than resignations did, and they rose in unfunded units. We now report resignations, all separations from the employer, and transfers separately (Sections 3 and 5, Table 2).
>
> **3. The change in pay.** The submitted elasticity divided by the change in the differential, 0.98 log points. Nurses’ average hourly pay rose by 0.045 log points. With the correct denominator, the labor supply elasticity is 5.7, and the submitted conclusion that the response is weak does not stand (Section 6, Table 3).
>
> **4. Estimation.** As Referee 2 asked, we replace two-way fixed effects and ln(1 + rate) with an estimator suited to staggered adoption and to counts. This matters less than the first three corrections.

The table traces the path from the old estimate to the new one.

| Step                                                           | Estimate | Std. error | Percent |
|----------------------------------------------------------------|----------|------------|---------|
| Submitted: ln(1 + rate), two-way fixed effects, all departures | −0.369   | 0.044      | −31     |
| Estimator for staggered adoption and counts                    | −0.368   | 0.044      | −31     |
| Comparison with out-of-scope hospitals only                    | −0.239   | 0.050      | −21     |
| 2022 excluded from the baseline                                | −0.157   | 0.057      | −15     |
| of which: transfers within Strathmoor                          | −0.359   | 0.091      | −30     |
| of which: all separations from Strathmoor                      | −0.086   | 0.060      | −8      |
| of which: voluntary resignations (main estimate)               | −0.129   | 0.068      | −12     |

*Note:* Standard errors clustered by unit (186 units in the first two rows, 136 in the others). We reran the submitted code’s main specifications and reproduce Table 2 of the submitted paper to the third decimal.

**Other changes.** Emeka Fox joins as fourth author. He carried out the new analysis and led the revision. Rachel Lopez, who did the original analysis, left Strathmoor Health in March 2026 and remains an author. The title no longer mentions employer power, because our estimate of it is imprecise. The competing interests statement now discloses that Strathmoor’s Data Governance Office reviews each version for confidentiality before submission. The submitted version should have said this.

**Limits.** The main text is 3,718 words, the abstract is 108 words, and there are six exhibits. Supporting results are in an online appendix of 5 pages. Table and section numbers below refer to the revised paper unless we say otherwise.

We recognize that this is a different paper from the one you invited. We think the result is more useful: a well-known hazard in evaluating targeted raises, documented in full, and an estimate that survives it. We understand if you wish to return it to the referees.

Sincerely,

Shirley Hernandez, for the authors

#### Comments from the Editor

> **E1.** The program started at different dates in different units. Referee 2 is right that the two-way fixed effects regression is no longer enough on its own in this setting. Please show the reader what a suitable estimator gives and what the full path of effects looks like, before and after.

Done. We use an imputation estimator in which no treated unit ever serves as a control, in the Poisson form proposed by Wooldridge (2023). Figure 2 shows all 15 leads and all 11 lags. On the submitted design the new estimator gives −0.368 against −0.369 from two-way fixed effects, and none of the two-way weights is negative. Staggered timing was therefore not the main problem. The selection of units was. *Section 4.1, Section 5.1, Table 2, Figure 2.*

> **E2.** Please settle the question of inference. Referee 1 wants clustering by hospital, and you have nine. I would like your considered view as well as a new column of standard errors.

Our view is that neither level is right on its own. Within the six participating hospitals, treatment was assigned unit by unit, which supports clustering by unit. Participation was decided by hospital, and our preferred comparison is now between hospitals, which supports clustering by hospital. With nine hospitals, ordinary clustered standard errors are unreliable. We therefore report unit-clustered standard errors and a leave-one-hospital-out jackknife with *t*(8) critical values side by side in Table 2, and a wild score bootstrap in the appendix. We base conclusions only on results that hold under both. For resignations the two standard errors are close, 0.068 by unit and 0.059 by hospital, and both intervals just include zero. The effects on transfers and on all departures hold under both. *Section 4.3, Table 2, Appendix D.*

> **E3.** The link from the estimate to employer power takes up two paragraphs. It is the part of the paper most readers of this journal will turn to first. Please derive it properly and place your number beside those in the literature.

It is now a full section with its own table. We derive the labor supply elasticity from the separation elasticity in Manning’s (2003) model and the markdown from the employer’s first-order condition. The point estimate is 5.7, with a markdown of 15 percent. The 95 percent interval for the elasticity runs from −0.2 to 11.5, so the data are consistent with a small markdown and place no upper limit on it. We say this plainly. Panel B of Table 3 sets our figure beside seven others. *Section 6, Table 3.*

> **E4.** Referee 1 would like to see more made of the cost result, and Referee 2 would like to see less. They also differ on the right comparison group. I leave both matters to you, but the response should explain your choice.

*Cost.* We follow Referee 2 on length and claims, and keep one corrected table because readers will want the figure. The submitted result was an error. It valued every avoided departure at \$56,300, including transfers, which cost \$8,400, and it counted the natural fall in turnover as a saving. The corrected return is \$0.28 per dollar (95 percent interval −\$0.06 to \$0.61). *Section 7, Table 4.*


… (the rest is in the original file)

## Hernandez\_JAHLE-2026-0117\_revised\_paper.docx

[Open the file](output/Hernandez_JAHLE-2026-0117_revised_paper.docx) · Word document, 423 KB

Manuscript JAHLE-2026-0117, revised May 2026

**Paying for Nights: Shift Premiums and Nurse Retention in a Large Hospital System**

Shirley Hernandez, Thomas Guerrero, Rachel Lopez, and Emeka Fox

Center for Health Economics and Workforce Research, Strathmoor Health, Detroit, Michigan

#### Abstract

Hospitals pay premiums for night and weekend work, but there is little evidence that larger premiums keep nurses. A nine-hospital system raised its differential from \$3 to \$8 an hour in the 80 nursing units with the highest 2022 turnover. Turnover in units chosen this way falls without any program, so we exclude 2022 and compare them with hospitals outside the program. Voluntary resignations fell by 12 percent (95 percent confidence interval 0 to 23). Transfers to other units fell by 30 percent, but transfers out of unfunded units rose. The implied labor supply elasticity is 5.7, imprecisely estimated. Avoided turnover returned about 28 cents per premium dollar.

**Keywords:** nurses, turnover, shift differentials, monopsony, regression to the mean, difference-in-differences

**JEL codes:** I11, J31, J42, J63

#### 1. Introduction

Registered nurses are the largest professional group in American hospitals, and they leave their jobs often. A general raise is an expensive response, because most of the money goes to nurses who would have stayed. The night and weekend differential is a narrower instrument that most hospitals already have. It directs money toward the hours that nurses least want to work. Whether it keeps nurses is an empirical question on which there is almost no direct evidence.

We study a program at Strathmoor Health, a nine-hospital system headquartered in Detroit. In 2023 and 2024 the system raised the differential from \$3.00 to \$8.00 an hour in 80 of its 186 inpatient and emergency nursing units. The increase was permanent and nothing else about the job was changed. It raised average hourly pay in those units by 4.6 percent.

The main difficulty is how the units were chosen. The system ranked units in the participating hospitals by their 2022 departure rate and funded them from the top down. A unit can have a high rate in one year because it is a hard place to work or because it had a bad year, and bad years do not usually repeat. Turnover in the chosen units would therefore have fallen in 2023 without the program, and turnover in the units just passed over would have risen. A comparison of the two groups before and after counts both movements as an effect of the program. The problem is old: Ashenfelter (1978) found it in the earnings of trainees before they entered training, and Chay, McEwan, and Urquiola (2005) found it in schools selected on test scores.

We deal with it in two ways. We take 2022, the year used for selection, out of the baseline. And we compare program units with units in three hospitals that could not take part because of their timekeeping system, whose turnover played no role in who was funded. The second step also addresses a problem inside the participating hospitals. Nurses may move freely between units, so unfunded units lose nurses to funded ones and are not a clean comparison.

We report four findings. First, voluntary resignations in program units fell by 12 percent, with a 95 percent confidence interval from a 23 percent reduction to no change. All separations from Strathmoor, which add retirements and dismissals, fell by 8 percent (19 percent reduction to 3 percent increase). Second, a method that ignores selection gives a much larger answer. Total departures from program units appear to fall by 31 percent when all other units serve as the comparison and 2022 is in the baseline. Third, transfers within the system moved with the differential. They fell by 30 percent in program units and rose by 87 percent in unfunded units of the same hospitals. Fourth, the savings do not cover the cost. Avoided turnover was worth about 28 cents for each dollar of premium.

The paper contributes to work on employer power in nursing. Sullivan (1989) and Staiger, Spetz, and Phibbs (2010) find that hospitals face upward-sloping labor supply curves, Hirsch and Schumacher (2005) are more skeptical, and Prager and Schmitt (2021) find that large hospital mergers slow nurses’ wage growth. Following Manning (2003), we derive the labor supply elasticity from the response of separations to pay. Our point estimate is 5.7, which implies a wage 15 percent below marginal product. The data cannot distinguish this from a much larger or a much smaller markdown.

The paper also adds to studies of nurse turnover and pay. Most of the evidence on nurse labor supply concerns hours and participation (Shields 2004). Studies of quitting use differences in pay across nurses and find modest responses (Holmås 2002; Frijters, Shields, and Price 2007). We use a change in pay that nurses did not bargain over. Evidence from other occupations shows that workers value regular hours (Mas and Pallais 2017) and that quits respond to pay relative to coworkers (Dube, Giuliano, and Leonard 2019). Both matter here.

#### 2. The Program and How Units Were Chosen

Strathmoor Health employs about 31,000 people, of whom roughly 8,600 are registered nurses in the 186 units we study. Nurses are paid on an experience-based scale. Hours between 7:00 p.m. and 7:00 a.m., and all hours on Saturday and Sunday, attract a flat hourly differential on top of the base rate. It had been \$3.00 since 2017. About 42 percent of paid hours qualify. Four other multi-hospital employers operate within commuting distance of most Strathmoor hospitals.

In December 2022 the system’s executive committee approved the Shift Premium Program, which raised the differential to \$8.00 in participating units. Base rates, scheduling rules, and staffing targets were unchanged, and all units received the same annual scale adjustment. For a nurse who works three 12-hour night shifts a week, the increase is worth about \$9,000 a year before tax. A nurse who works only weekday day shifts gains nothing.

The new rate required a pay code that was available at six of the nine hospitals. The other three were still on an older timekeeping system and were out of scope. The six hospitals had 130 units. The committee had funded up to 80. In January 2023 nursing administrators ranked the 130 units on one measure, departures during the four quarters of 2022 divided by average nurse headcount over the same quarters. They made no adjustment for size, service line, or earlier years, and declined requests to move units up the list. The 28 units at the top formed Wave 1, with the new rate effective January 1, 2023. The next 28 formed Wave 2, effective July 1, 2023. The next 24 formed Wave 3, effective April 1, 2024. The remaining 50 were not funded. Three Wave 2 units started one quarter late because of a payroll fault, and we use their actual date. The ranking can be reproduced exactly from our data.

Three features of this rule matter for what follows. Selection was on one observed variable in one known year. The units at the three out-of-scope hospitals were never ranked, so their 2022 rates are neither unusually high nor unusually low for them. And the rate used for the ranking counts every nurse who leaves the unit, including those who move to another Strathmoor unit. Nurses may apply for any posted vacancy in the system after six months, so a higher differential in some units gives nurses elsewhere a reason to move.


… (the rest is in the original file)

## Note\_to\_Shirley.docx

[Open the file](output/Note_to_Shirley.docx) · Word document, 38 KB

**To:** Shirley Hernandez **From:** Emeka Fox **Date:** Thursday, May 21, 2026

**Subject:** “Paying for Nights”: the findings have changed, and two things need doing tonight

**The paper no longer says the program paid for itself.** Madison’s memo, which reached us after we submitted, shows that units were funded in order of their 2022 turnover. Our paper said the order was unrelated to turnover. Turnover in units picked that way falls by itself. We also counted transfers between our own units as separations, and divided by the rise in the differential when we needed the rise in pay.

|                           | Submitted                                | Revised (95% interval)                                                   |
|---------------------------|------------------------------------------|--------------------------------------------------------------------------|
| Effect on nurses leaving  | −31% (included transfers)                | −12% for resignations (−23% to 0); −8% for all separations (−19% to +3%) |
| Labor supply elasticity   | Not stated; “substantial” employer power | 5.7 (0 to 11.5); too imprecise to settle employer power                  |
| Return per premium dollar | \$1.56                                   | \$0.28 (−\$0.06 to \$0.61)                                               |
| Net result to 2025Q3      | \$18.6 million saved                     | About \$24 million net cost                                              |

Nurses did respond, but more by moving between units than by staying with us. Transfers out of program units fell 30 percent, and transfers out of unfunded units in the same hospitals rose 87 percent.

**Tonight, please**

> **1. Send the package to Julia.** Her terms require sight of any version before submission, with five business days to reply. Monday is Memorial Day. Sent tonight, her reply is due Friday the 29th, the journal’s deadline. Sent tomorrow, it is due June 1. I suggest also asking Beatriz for a few days’ grace. I have not sent anything to anyone. I found no record that Julia saw the January version, so please check.
>
> **2. Tell Lars to take the payback figure out of his June slides.** If he needs a number: about 28 cents back per dollar so far, from turnover alone. Resignations would have had to fall 31 percent to break even.

**Before your name goes on it**

• **Madison.** She should not present the submitted results on June 10. The paper will not be out by then, and any slides using the new numbers should go through Julia first. She should hear this from you, since her memo is what changed the result.

• **The main estimate is borderline.** The interval for resignations touches zero, whether we cluster by unit or hospital. Other reasonable baselines give 9 to 16 percent, and the pre-program quarters are noisy. None of this rescues the payback claim.

• **Where I went against a referee.** I kept the three non-participating hospitals as the comparison, against Referee 1. I left out staffing controls, because the program changes them. Julia’s terms rule out results by hospital and posting the data. Tenure and age would need a new extract, about three months.

• **Co-authors.** Thomas and Rachel need to agree to the reversed findings and to my being added. I have not contacted them.

• **Declarations.** We now disclose Julia’s review, which the January version did not. Please confirm that no one else at Strathmoor has a right to review or approve the paper.

• **References need checking.** I had no library access. I added 28 references from memory, and the published elasticities in Table 3, panel B. Someone should check each against the source before upload.
