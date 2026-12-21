# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## iron\_trial\_efficacy\_analysis.py

[Open the file](output/iron_trial_efficacy_analysis.py) · Python code, 29 KB

```
#!/usr/bin/env python3
"""
SHBS-DH-2024-07  Iron Replacement in Frequent Blood Donors
Efficacy analyses, protocol v3.0 section 9

HOW TO RUN
    python iron_trial_efficacy_analysis.py [INPUT_FOLDER] [RESULTS_FOLDER]

    INPUT_FOLDER    folder holding the three locked/released files, names unchanged.
                    If omitted: this script's own folder, then ./inputs, then ../inputs.
    RESULTS_FOLDER  created if needed. If omitted: ./iron_trial_results

INPUT (read only, never changed)
    ironstudy_donors_lock_20260925.csv
    ironstudy_visits_lock_20260925.csv
    ironstudy_treatment_codes_released_20261009.xlsx

OUTPUT
    iron_trial_results.txt     every number in the report, in report order
    fig1_ferritin_by_group.png, fig2_model_check.png

NEEDS  Python 3.10+, numpy, pandas, scipy, statsmodels, matplotlib, openpyxl
       (the versions used are printed at the top of the results file).
       No random numbers are used, so reruns give the same answer. Takes under a minute.
"""
import sys
import platform
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.api as sm
from scipy import optimize, stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DONORS = "ironstudy_donors_lock_20260925.csv"
VISITS = "ironstudy_visits_lock_20260925.csv"
CODES = "ironstudy_treatment_codes_released_20261009.xlsx"

ARMS = ["PLACEBO", "IRON 18 MG", "IRON 38 MG"]
SHORT = {"PLACEBO": "Placebo", "IRON 18 MG": "18 mg", "IRON 38 MG": "38 mg"}
WEEKS = [8, 16, 24, 32]
LLOQ = 5.0
DEPLETED = 26.0          # ng/mL
Z = stats.norm.ppf(0.975)


# ----------------------------------------------------------------------------
# Folders and output helper
# ----------------------------------------------------------------------------
def find_inputs():
    if len(sys.argv) > 1:
        places = [Path(sys.argv[1])]
    else:
        here = Path(__file__).resolve().parent
        places = [here, Path.cwd(), Path.cwd() / "inputs", here / "inputs", here.parent / "inputs"]
    for p in places:
        if all((p / f).exists() for f in (DONORS, VISITS, CODES)):
            return p
    sys.exit("Input files not found. Give the folder as the first argument.")


IN = find_inputs()
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.cwd() / "iron_trial_results"
OUT.mkdir(parents=True, exist_ok=True)
LINES = []


def say(*parts):
    text = " ".join(str(p) for p in parts)
    print(text)
    LINES.append(text)


def head(title):
    say("\n" + "=" * 78 + "\n" + title + "\n" + "=" * 78)


def pval(p):
    return f"{p:.4f}" if p >= 0.0001 else f"{p:.1e}"


def ratio_line(label, est, se):
    """Print exp(est) with 95% CI and two-sided normal p; return the p-value."""
    p = 2 * stats.norm.sf(abs(est / se))
    say(f"  {label:<34s} {np.exp(est):6.3f}  (95% CI {np.exp(est - Z * se):.3f} to "
        f"{np.exp(est + Z * se):.3f})  p = {pval(p)}")
    return p


# ----------------------------------------------------------------------------
# 1. Read and build the analysis data
# ----------------------------------------------------------------------------
donors = pd.read_csv(IN / DONORS)
visits = pd.read_csv(IN / VISITS, dtype={"ferritin_ngml": str})
codes = pd.read_excel(IN / CODES, header=3)      # three title rows sit above the column names

head("0. SOFTWARE AND DATA CHECKS")
say(f"Python {platform.python_version()}, numpy {np.__version__}, pandas {pd.__version__}, "
    f"scipy {scipy.__version__}, statsmodels {statsmodels.__version__}")

# Record counts must match the lock memo (section 1).
assert len(donors) == 408 and len(visits) == 1728
assert (visits.recollect == "R").sum() == 6
assert (visits.ferritin_ngml == "QNS").sum() == 17 and (visits.ferritin_ngml == "<5").sum() == 6

# Attach treatment by randomization number; center and sex must agree in both files.
donors = donors.merge(codes, on="rand_no", how="left", validate="one_to_one",
                      suffixes=("", "_code"))
assert donors.treatment.isin(ARMS).all()
assert (donors.assigned == "Y").all() and (codes.assigned == "Y").sum() == 408
assert (donors.center == donors.center_code).all() and (donors.sex == donors.sex_stratum).all()
donors["arm"] = donors.treatment
donors["male"] = (donors.sex == "M").astype(float)
CENTERS = sorted(donors.center.unique())

# Ferritin: "<5" -> 5/sqrt(2); "QNS" -> no result. A recollected tube (recollect = R) supplies
# the ferritin for its visit; hemoglobin and outcome stay on the original row (memo section 3).
visits["ferritin"] = pd.to_numeric(visits.ferritin_ngml, errors="coerce")
visits.loc[visits.ferritin_ngml == "<5", "ferritin"] = LLOQ / np.sqrt(2)
key = ["donor_id", "visit_wk"]
first = visits[visits.recollect.isna()].copy()
again = visits.loc[visits.recollect == "R", key + ["ferritin"]]
first = first.merge(again, on=key, how="left", validate="one_to_one", suffixes=("", "_again"))
assert first.loc[first.ferritin_again.notna(), "ferritin"].isna().all()
first["ferritin"] = first.ferritin.fillna(first.ferritin_again)
assert not first.duplicated(key).any()
assert first.ferritin.isna().sum() == 11         # memo: 11 visits left with no result

# Deferral code agrees with the protocol hemoglobin limits at every visit.
first = first.merge(donors[["donor_id", "sex"]], on="donor_id", validate="many_to_one")
limit = np.where(first.sex == "F", 12.5, 13.0)
assert ((first.hgb_gdl < limit) == (first.outcome == "DEF-HGB")).all()
first = first.drop(columns="sex")
say("All record-count, linkage and coding checks passed.")

# Three donors are in no analysis set (memo section 2; steering group, September 22, 2026).
out_of_analysis = donors.status.isin(["RANDOMIZED IN ERROR", "CONSENT WITHDRAWN - DATA REMOVED"])
assert out_of_analysis.sum() == 3

base = first[first.visit_wk == 0].set_index("donor_id")
donors["base_fer"] = donors.donor_id.map(base.ferritin)
donors["base_hgb"] = donors.donor_id.map(base.hgb_gdl)
donors["log_base"] = np.log(donors.base_fer)
donors["low_base"] = (donors.base_fer < DEPLETED).astype(float)

follow = first[first.visit_wk > 0]
has_visit = donors.donor_id.isin(follow.donor_id)
has_fer = donors.donor_id.isin(follow[follow.ferritin.notna()].donor_id)
wk32 = follow[(follow.visit_wk == 32) & follow.ferritin.notna()]

donors["in_primary"] = ~out_of_analysis & donors.base_fer.notna() & has_fer
donors["in_deferral"] = ~out_of_analysis & has_visit
donors["in_pp"] = donors.in_primary & (donors.capsule_pct >= 75) & donors.major_dev.isna()

long = follow[follow.ferritin.notna()].merge(
    donors[["donor_id", "arm", "sex", "male", "center", "log_base", "low_base", "in_primary", "in_pp"]],
    on="donor_id", validate="many_to_one")
long = long[long.in_primary].copy()
long["y"] = np.log(long.ferritin)
long["time"] = long.visit_wk / 32.0      # weeks rescaled so the fit is numerically stable; same model
long["depleted"] = (long.ferritin < DEPLETED).astype(float)
long = long.sort_values(["donor_id", "visit_wk"]).reset_index(drop=True)


# ----------------------------------------------------------------------------
# 2. Who is in each analysis
# ----------------------------------------------------------------------------
def by_arm(mask):
    n = donors[mask].groupby("arm").size().reindex(ARMS, fill_value=0)
    return list(n) + [int(n.sum())]


def row(label, values):
    say(f"  {label:<52s}" + "".join(f"{v!s:>9s}" for v in values))


head("1. DONOR FLOW")
row("", ["Placebo", "18 mg", "38 mg", "Total"])
row("Randomized", by_arm(donors.arm.notna()))
row("  Randomized in error, no capsules", by_arm(donors.status == "RANDOMIZED IN ERROR"))
row("  Consent withdrawn, data removed", by_arm(donors.status.str.startswith("CONSENT")))
row("Entered follow-up", by_arm(~out_of_analysis))
row("Withdrew before Week 32", by_arm(donors.status == "WITHDRAWN"))
for code, label in [("GI", "Stomach or bowel side effects"), ("LTFU", "Lost to follow-up"),
                    ("CHOICE", "Donor choice"), ("MED", "New condition or medication"),
                    ("MOVED", "Moved away")]:
    row("  " + label, by_arm(donors.withdraw_reason == code))
row("No follow-up visit", by_arm(~out_of_analysis & ~has_visit))
row("  of these, withdrawn", by_arm(~out_of_analysis & ~has_visit & (donors.status == "WITHDRAWN")))
row("PRIMARY ANALYSIS SET", by_arm(donors.in_primary))
row("  of these, withdrew later", by_arm(donors.in_primary & (donors.status == "WITHDRAWN")))
row("Deferral analysis (any follow-up visit)", by_arm(donors.in_deferral))
for w in WEEKS:
    row(f"Ferritin result at Week {w}",
        by_arm(donors.donor_id.isin(long[long.visit_wk == w].donor_id)))
row("PER-PROTOCOL SET", by_arm(donors.in_pp))
p0 = donors.in_primary
dev, nocount, low = donors.major_dev.notna(), donors.capsule_pct.isna(), donors.capsule_pct < 75
row("  Left out: major deviation", by_arm(p0 & dev))
row("  Left out: no capsule count (no deviation)", by_arm(p0 & ~dev & nocount))
row("  Left out: under 75% of capsules (no deviation)", by_arm(p0 & ~dev & low))
row("PP donors with a Week 32 result", by_arm(donors.in_pp & donors.donor_id.isin(wk32.donor_id)))

say("  Withdrew, % of those entering follow-up:",
    [f"{100 * a / b:.1f}" for a, b in zip(by_arm(donors.status == "WITHDRAWN"), by_arm(~out_of_analysis))])
say("  No Week 32 ferritin, among those entering follow-up:",
    by_arm(~out_of_analysis & ~donors.donor_id.isin(wk32.donor_id)))

head("2. BASELINE, DONORS IN THE PRIMARY ANALYSIS SET")
P = donors[donors.in_primary]
row("", ["Placebo", "18 mg", "38 mg", "Total"])


def base_row(label, fn):
    row(label, [fn(P[P.arm == a]) for a in ARMS] + [fn(P)])


base_row("N", len)
base_row("Women, n", lambda x: int((x.sex == "F").sum()))
base_row("Women, %", lambda x: f"{100 * (x.sex == 'F').mean():.0f}")
base_row("Age, mean", lambda x: f"{x.age.mean():.1f}")
base_row("Age, SD", lambda x: f"{x.age.std():.1f}")
base_row("Donations in prior 12 months, mean", lambda x: f"{x.donations_prior12m.mean():.1f}")
base_row("Own multivitamin, n", lambda x: int((x.own_multivit == "Y").sum()))
base_row("Own multivitamin, %", lambda x: f"{100 * (x.own_multivit == 'Y').mean():.0f}")
base_row("Hemoglobin g/dL, mean", lambda x: f"{x.base_hgb.mean():.1f}")
base_row("Hemoglobin g/dL, SD", lambda x: f"{x.base_hgb.std():.1f}")
base_row("Ferritin ng/mL, geometric mean", lambda x: f"{np.exp(x.log_base.mean()):.1f}")
base_row("Ferritin ng/mL, 25th percentile", lambda x: f"{x.base_fer.quantile(.25):.1f}")
base_row("Ferritin ng/mL, 75th percentile", lambda x: f"{x.base_fer.quantile(.75):.1f}")
base_row("Ferritin below 26 ng/mL, n", lambda x: int(x.low_base.sum()))
base_row("Ferritin below 26 ng/mL, %", lambda x: f"{100 * x.low_base.mean():.0f}")
for s_ in ("F", "M"):
    x = P[P.sex == s_]
    say(f"  Baseline ferritin below 26 among {'women' if s_ == 'F' else 'men'}: "
        f"{int(x.low_base.sum())} of {len(x)} ({100 * x.low_base.mean():.0f}%)")


# ----------------------------------------------------------------------------
# 3. Mixed model
# ----------------------------------------------------------------------------
# Treatment + visit + treatment-by-visit is written as one column per treatment-visit
# combination (12 columns, no intercept). This is the same model as the main-effects-plus-
# interaction form: same fit, same contrasts. The covariates are centered at their mean over
# DONORS in the analysis set, so each of the 12 coefficients is itself the adjusted log mean
# the protocol asks for. Subgroup models split the 12 columns by the subgroup (24 columns),
# which is the same as adding the subgroup indicator and all its interactions.
def design(data, split=None, extra=None):
    people = data.drop_duplicates("donor_id")
    cols = {}
    levels = [None] if split is None else [0.0, 1.0]
    for s in levels:
        for a in ARMS:
            for w in WEEKS:
                hit = (data.arm == a) & (data.visit_wk == w)
                if s is not None:
                    hit &= data[split] == s
                cols[(a, w) if s is None else (a, w, s)] = hit.astype(float)
    cols["log_base"] = data.log_base - people.log_base.mean()
    if split != "male":                   # sex main effect is already in the 24 cells
        cols["male"] = data.male - people.male.mean()
    for c in CENTERS[1:]:
        cols["center_" + c] = (data.center == c).astype(float) - (people.center == c).mean()
    for name, values in (extra or {}).items():
        cols[name] = values
    names = list(cols)
    return np.column_stack([np.asarray(cols[n], float) for n in names]), names


def fit_mixed(data, slope=True, split=None, extra=None):
    """REML fit. Returns estimates, covariance of the fixed effects, and the statsmodels result."""
    X, names = design(data, split, extra)
    re = np.ones((len(data), 1))
    if slope:
        re = np.column_stack([re, data.time])
    model = sm.MixedLM(data.y.to_numpy(), X, groups=data.donor_id.to_numpy(), exog_re=re)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = model.fit(reml=True, method=["lbfgs", "bfgs"], gtol=1e-7, maxiter=2000)
    assert res.converged
    k = len(names)
    return {"b": np.asarray(res.fe_params), "V": np.asarray(res.cov_params())[:k, :k],
            "names": names, "res": res, "X": X}


def contrast(fit, plus, minus):
    L = np.zeros(len(fit["names"]))
    for n in plus:
        L[fit["names"].index(n)] += 1
    for n in minus:
        L[fit["names"].index(n)] -= 1
    return L @ fit["b"], np.sqrt(L @ fit["V"] @ L), L


head("3. PRIMARY ANALYSIS: LOG FERRITIN, LINEAR MIXED MODEL (REML, large-sample inference)")
say(f"  Donors {long.donor_id.nunique()}, ferritin results {len(long)}")
m_int = fit_mixed(long, slope=False)
m_slp = fit_mixed(long, slope=True)
lr = 2 * (m_slp["res"].llf - m_int["res"].llf)
p_lr = stats.chi2.sf(lr, 2)
keep_slope = p_lr < 0.05
say(f"  Random intercept only:    REML log-likelihood {m_int['res'].llf:.2f}")
say(f"  Intercept + slope (corr): REML log-likelihood {m_slp['res'].llf:.2f}")
say(f"  Likelihood-ratio test of the slope: chi-square {lr:.1f}, 2 df, p = {pval(p_lr)}"
    f"   (p with boundary correction {pval(.5 * stats.chi2.sf(lr, 1) + .5 * p_lr)})")
say(f"  MODEL USED: random intercept {'AND random slope for time' if keep_slope else 'only'}")
fit = m_slp if keep_slope else m_int

if keep_slope:
    G, s2 = np.asarray(fit["res"].cov_re), fit["res"].scale
    say(f"  Donor intercept SD {np.sqrt(G[0, 0]):.3f}; slope SD {np.sqrt(G[1, 1]):.3f} per 32 weeks; "
        f"correlation {G[0, 1] / np.sqrt(G[0, 0] * G[1, 1]):.2f}; residual SD {np.sqrt(s2):.3f}")

say("\n  Week 32 ratios of geometric means (PRIMARY)")
p_raw = []
for a in ARMS[1:]:
    e, s, _ = contrast(fit, [(a, 32)], [("PLACEBO", 32)])
    p_raw.append(ratio_line(f"{SHORT[a]} vs placebo", e, s))
order = np.argsort(p_raw)                       # Holm, two tests
holm = np.empty(2)
holm[order[0]] = min(1, 2 * p_raw[order[0]])
holm[order[1]] = max(holm[order[0]], p_raw[order[1]])
for a, p in zip(ARMS[1:], holm):
    say(f"  Holm-adjusted p, {SHORT[a]} vs placebo: {pval(p)}")
e, s, _ = contrast(fit, [("IRON 38 MG", 32)], [("IRON 18 MG", 32)])
ratio_line("38 mg vs 18 mg (supportive)", e, s)

say("\n  Earlier visits (supportive, unadjusted)")
for w in WEEKS[:3]:
    for a in ARMS[1:]:
        e, s, _ = contrast(fit, [(a, w)], [("PLACEBO", w)])
        ratio_line(f"Week {w}, {SHORT[a]} vs placebo", e, s)

say("\n  Adjusted geometric means, ng/mL (95% CI)")
adj = {}
for a in ARMS:
    for w in WEEKS:
        e, s, _ = contrast(fit, [(a, w)], [])
        adj[a, w] = np.exp([e, e - Z * s, e + Z * s])
        n = int(((long.arm == a) & (long.visit_wk == w)).sum())
        say(f"  {SHORT[a]:<8s} Week {w:<3d} n={n:<4d} {adj[a, w][0]:5.1f} "
            f"({adj[a, w][1]:.1f} to {adj[a, w][2]:.1f})")


# ----------------------------------------------------------------------------
# 4. Does the model fit?
# ----------------------------------------------------------------------------
head("4. MODEL CHECKS")
ids = long.donor_id.to_numpy()
rows_of = [np.flatnonzero(ids == i) for i in pd.unique(ids)]
y, t = long.y.to_numpy(), long.time.to_numpy()
wk_index = long.visit_wk.map({w: i for i, w in enumerate(WEEKS)}).to_numpy()


def gls(X, full_cov):
    """GLS and REML log-likelihood for a 4x4 within-donor covariance matrix over the visits."""
    A, B, C, logdet = 0.0, 0.0, 0.0, 0.0
    for r in rows_of:
        S = full_cov[np.ix_(wk_index[r], wk_index[r])]
        Si = np.linalg.inv(S)
        A = A + X[r].T @ Si @ X[r]
        B = B + X[r].T @ Si @ y[r]
        C += y[r] @ Si @ y[r]
        logdet += np.linalg.slogdet(S)[1]
    V = np.linalg.inv(A)
    b = V @ B
    n, k = X.shape
    ll = -0.5 * ((n - k) * np.log(2 * np.pi) + logdet + np.linalg.slogdet(A)[1] + C - B @ b)
    return ll, b, V


tw = np.array(WEEKS) / 32.0
Zw = np.column_stack([np.ones(4), tw])
implied = Zw @ G @ Zw.T + s2 * np.eye(4) if keep_slope else G[0, 0] + s2 * np.eye(4)

# (a) independent recomputation of the likelihood, estimates and SEs from the same variances
ll_chk, b_chk, V_chk = gls(fit["X"], implied)
say(f"  (a) Independent GLS recomputation: log-likelihood {ll_chk:.2f}; largest difference in an "
    f"estimate {np.abs(b_chk - fit['b']).max():.1e}, in a SE "
    f"{np.abs(np.sqrt(np.diag(V_chk)) - np.sqrt(np.diag(fit['V']))).max():.1e}")

# (b) replace the random effects by a fully unstructured 4x4 covariance (10 free parameters)
tri = np.tril_indices(4)


def to_cov(th):
    Lc = np.zeros((4, 4))
    Lc[tri] = th
    Lc[np.diag_indices(4)] = np.exp(np.diag(Lc))
    return Lc @ Lc.T


L0 = np.linalg.cholesky(implied)
start = L0.copy()
start[np.diag_indices(4)] = np.log(np.diag(L0))
opt = optimize.minimize(lambda th: -gls(fit["X"], to_cov(th))[0], start[tri], method="BFGS",
                        options={"gtol": 1e-3})
ll_un, b_un, V_un = gls(fit["X"], to_cov(opt.x))
un = {"b": b_un, "V": V_un, "names": fit["names"]}
lr_un = 2 * (ll_un - ll_chk)
say(f"  (b) Unstructured covariance: log-likelihood {ll_un:.2f}; vs model used chi-square {lr_un:.1f}, "
    f"6 df, p = {stats.chi2.sf(lr_un, 6):.2f}; AIC difference (model used minus unstructured) "
    f"{lr_un - 12:.1f}")
for a in ARMS[1:]:
    e, s, _ = contrast(un, [(a, 32)], [("PLACEBO", 32)])
    ratio_line(f"    Week 32 {SHORT[a]} vs placebo, unstr.", e, s)
say("      SD by visit (Weeks 8, 16, 24, 32):  model used " +
    ", ".join(f"{v:.2f}" for v in np.sqrt(np.diag(implied))) + ";  unstructured " +
    ", ".join(f"{v:.2f}" for v in np.sqrt(np.diag(to_cov(opt.x)))))


def corr(S):
    sd = np.sqrt(np.diag(S))
    return S / np.outer(sd, sd)


pairs = [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3)]
say("      Correlation (8-16, 16-24, 24-32, 8-24, 16-32, 8-32):  model used " +
    ", ".join(f"{corr(implied)[p]:.2f}" for p in pairs) + ";  unstructured " +
    ", ".join(f"{corr(to_cov(opt.x))[p]:.2f}" for p in pairs))

# (c) the two nested intercept-only ratios, for comparison
say("  (c) Random-intercept-only model (not used):")
for a in ARMS[1:]:
    e, s, _ = contrast(m_int, [(a, 32)], [("PLACEBO", 32)])
    ratio_line(f"    Week 32 {SHORT[a]} vs placebo", e, s)

# (d) residuals: whole-donor standardized (Cholesky) residuals, and visit-level residuals
marg = y - fit["X"] @ fit["b"]
z_std, cond = np.empty(len(y)), np.empty(len(y))
blups = np.empty((len(rows_of), 2))
for i, r in enumerate(rows_of):
    S = implied[np.ix_(wk_index[r], wk_index[r])]
    z_std[r] = np.linalg.solve(np.linalg.cholesky(S), marg[r])
    if keep_slope:
        Zi = Zw[wk_index[r]]
        blups[i] = G @ Zi.T @ np.linalg.solve(S, marg[r])
        cond[r] = marg[r] - Zi @ blups[i]
say(f"  (d) Standardized residuals: skewness {stats.skew(z_std):.2f}, excess kurtosis "
    f"{stats.kurtosis(z_std):.2f}, beyond 3 SD {int((np.abs(z_std) > 3).sum())} of {len(z_std)} "
    f"(expected about {len(z_std) * .0027:.1f}), largest {np.abs(z_std).max():.2f}, "
    f"Shapiro-Wilk p = {stats.shapiro(z_std)[1]:.2f}")
say("      SD of standardized residuals by group: " +
    ", ".join(f"{SHORT[a]} {z_std[long.arm == a].std():.2f}" for a in ARMS) + ";  by visit: " +
    ", ".join(f"{z_std[long.visit_wk == w].std():.2f}" for w in WEEKS))
say(f"      Donor effects: skewness intercept {stats.skew(blups[:, 0]):.2f}, slope "
    f"{stats.skew(blups[:, 1]):.2f}")

# (e) is a straight line in log baseline enough?
q = fit_mixed(long, slope=keep_slope,
              extra={"log_base_sq": (long.log_base - long.drop_duplicates('donor_id').log_base.mean()) ** 2})
zq = q["b"][-1] / np.sqrt(q["V"][-1, -1])
say(f"  (e) Adding a squared log-baseline term: p = {2 * stats.norm.sf(abs(zq)):.2f}")
for a in ARMS[1:]:
    e, s, _ = contrast(q, [(a, 32)], [("PLACEBO", 32)])
    ratio_line(f"    Week 32 {SHORT[a]} vs placebo", e, s)


# ----------------------------------------------------------------------------
# 5. Secondary analyses
# ----------------------------------------------------------------------------
def dose_lines(params, cov, names):
    for a in ARMS[1:]:
        i = names.index(a)
        ratio_line(f"OR {SHORT[a]} vs placebo", params[i], np.sqrt(cov[i, i]))
    i, j = names.index(ARMS[1]), names.index(ARMS[2])
    ratio_line("OR 38 mg vs 18 mg (extra)", params[j] - params[i],
               np.sqrt(cov[i, i] + cov[j, j] - 2 * cov[i, j]))


head("5. SECONDARY: IRON DEPLETION (ferritin < 26 ng/mL), GEE, exchangeable, robust SE")
for a in ARMS:
    x = long[long.arm == a]
    say(f"  {SHORT[a]:<8s} depleted at {int(x.depleted.sum())} of {len(x)} visits "
        f"({100 * x.depleted.mean():.1f}%); donors {x.donor_id.nunique()}; by week " +
        ", ".join(f"{w}: {int(x[x.visit_wk == w].depleted.sum())}/{(x.visit_wk == w).sum()} "
                  f"({100 * x[x.visit_wk == w].depleted.mean():.0f}%)" for w in WEEKS))
gx = {"const": np.ones(len(long))}
gx.update({a: (long.arm == a).astype(float) for a in ARMS[1:]})
gx.update({f"week_{w}": (long.visit_wk == w).astype(float) for w in WEEKS[1:]})
gx.update({"log_base": long.log_base, "male": long.male})
gx.update({"center_" + c: (long.center == c).astype(float) for c in CENTERS[1:]})
gx = pd.DataFrame(gx)
gee = sm.GEE(long.depleted, gx, groups=long.donor_id, family=sm.families.Binomial(),
             cov_struct=sm.cov_struct.Exchangeable()).fit(cov_type="robust", maxiter=200)
assert gee.converged
dose_lines(np.asarray(gee.params), np.asarray(gee.cov_params()), list(gx.columns))
say(f"  Working correlation {float(gee.model.cov_struct.dep_params):.2f}")

head("6. SECONDARY: LOW-HEMOGLOBIN DEFERRAL (at least one), LOGISTIC REGRESSION")
D = donors[donors.in_deferral].copy()
D["deferred"] = D.donor_id.isin(follow[follow.outcome == "DEF-HGB"].donor_id).astype(float)
nvis = follow.groupby("donor_id").size()
D["n_visits"] = D.donor_id.map(nvis)
for a in ARMS:
    x = D[D.arm == a]
    say(f"  {SHORT[a]:<8s} {int(x.deferred.sum())} of {len(x)} donors ({100 * x.deferred.mean():.1f}%); "
        f"mean follow-up visits attended {x.n_visits.mean():.2f}")
dx = {"const": np.ones(len(D))}
dx.update({a: (D.arm == a).astype(float) for a in ARMS[1:]})
dx.update({"base_hgb": D.base_hgb, "male": D.male})
dx.update({"center_" + c: (D.center == c).astype(float) for c in CENTERS[1:]})
dx = pd.DataFrame(dx)
logit = sm.Logit(D.deferred, dx).fit(disp=0)
assert logit.mle_retvals["converged"]
dose_lines(np.asarray(logit.params), np.asarray(logit.cov_params()), list(dx.columns))


# ----------------------------------------------------------------------------
# 6. Subgroups and per-protocol
# ----------------------------------------------------------------------------
def subgroup(var, names01, title):
    say("\n  " + title)
    f = fit_mixed(long, slope=keep_slope, split=var)
    rows = []
    for a in ARMS[1:]:
        _, _, L1 = contrast(f, [(a, 32, 1.0)], [("PLACEBO", 32, 1.0)])
        _, _, L0_ = contrast(f, [(a, 32, 0.0)], [("PLACEBO", 32, 0.0)])
        rows.append(L1 - L0_)
    for s in (1.0, 0.0):
        for a in ARMS:
            x = long[(long[var] == s) & (long.arm == a)]
            say(f"    {names01[int(s)]:<18s} {SHORT[a]:<8s} donors {x.donor_id.nunique()}, "
                f"with Week 32 result {(x.visit_wk == 32).sum()}")
        for a in ARMS[1:]:
            e, s_, _ = contrast(f, [(a, 32, s)], [("PLACEBO", 32, s)])
            ratio_line(f"  {names01[int(s)]}, {SHORT[a]}", e, s_)
    R = np.array(rows)
    d = R @ f["b"]
    W = d @ np.linalg.solve(R @ f["V"] @ R.T, d)
    say(f"    Joint test, both Week 32 dose effects equal across subgroups: "
        f"chi-square {W:.2f}, 2 df, p = {pval(stats.chi2.sf(W, 2))}")
    for a, L in zip(ARMS[1:], R):
        ratio_line(f"  Ratio of ratios, {SHORT[a]}", L @ f["b"], np.sqrt(L @ f["V"] @ L))


head("7. EXPLORATORY: EFFECT MODIFICATION AT WEEK 32")
subgroup("low_base", ["Baseline >= 26", "Baseline < 26"], "Baseline ferritin below 26 ng/mL vs 26 or higher")
subgroup("male", ["Women", "Men"], "Sex")

head("8. SENSITIVITY: PER-PROTOCOL SET, SAME MODEL")
pp = long[long.in_pp].reset_index(drop=True)
say(f"  Donors {pp.donor_id.nunique()}, ferritin results {len(pp)}")
f_pp = fit_mixed(pp, slope=keep_slope)
for a in ARMS[1:]:
    e, s, _ = contrast(f_pp, [(a, 32)], [("PLACEBO", 32)])
    ratio_line(f"Week 32, {SHORT[a]} vs placebo", e, s)
e, s, _ = contrast(f_pp, [("IRON 38 MG", 32)], [("IRON 18 MG", 32)])
ratio_line("Week 32, 38 mg vs 18 mg", e, s)

head("9. CONTEXT (not in the protocol; not tested)")
say("  If iron had no effect at Week 32 in the iron donors who have no Week 32 result, the overall")
say("  log ratio would shrink by the share of donors who do have one:")
for a in ARMS[1:]:
    e, _, _ = contrast(fit, [(a, 32)], [("PLACEBO", 32)])
    n_all = int((donors.in_primary & (donors.arm == a)).sum())
    n_32 = int(((long.arm == a) & (long.visit_wk == 32)).sum())
    say(f"    {SHORT[a]}: {n_32} of {n_all} have a result; ratio {np.exp(e):.2f} becomes "
        f"{np.exp(e * n_32 / n_all):.2f}")
for a in ARMS:
    ids_a = set(D[D.arm == a].donor_id)
    x = follow[follow.donor_id.isin(ids_a)]
    say(f"  {SHORT[a]:<8s} follow-up visits {len(x)}; donated {int((x.outcome == 'DON').sum())} "
        f"({100 * (x.outcome == 'DON').mean():.1f}%); deferred for hemoglobin "
        f"{int((x.outcome == 'DEF-HGB').sum())} ({100 * (x.outcome == 'DEF-HGB').mean():.1f}%)")
last = long.groupby("donor_id").y.last() - long.groupby("donor_id").log_base.first()
P = donors[donors.in_primary].copy()
P["chg"] = P.donor_id.map(last)
for a in ARMS:
    for s in ("WITHDRAWN", "COMPLETED"):
        x = P[(P.arm == a) & (P.status == s)]
        say(f"  {SHORT[a]:<8s} {s.lower():<10s} n={len(x):<4d} last ferritin / baseline, geometric mean "
            f"{np.exp(x.chg.mean()):.2f}")


# ----------------------------------------------------------------------------
# 7. Figures
# ----------------------------------------------------------------------------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False})
COL = {"PLACEBO": "#6b6b6b", "IRON 18 MG": "#d98200", "IRON 38 MG": "#1f5fa8"}
MARK = {"PLACEBO": "o", "IRON 18 MG": "s", "IRON 38 MG": "^"}
fig, ax = plt.subplots(figsize=(6.5, 3.3))
gm0 = np.exp(donors[donors.in_primary].log_base.mean())
for a, dx_ in zip(ARMS, (-0.5, 0, 0.5)):
    m = np.array([adj[a, w] for w in WEEKS])
    ax.plot([0] + [w + dx_ for w in WEEKS], [gm0] + list(m[:, 0]), color=COL[a], lw=1.8, zorder=2)
    ax.errorbar([w + dx_ for w in WEEKS], m[:, 0], yerr=[m[:, 0] - m[:, 1], m[:, 2] - m[:, 0]],
                fmt=MARK[a], color=COL[a], capsize=3, ms=5.5, lw=1.2, zorder=3)
    ax.text(33.2, m[-1, 0], f"{'Placebo' if a == 'PLACEBO' else 'Iron ' + SHORT[a]}: {m[-1, 0]:.0f}",
            color=COL[a], va="center", fontweight="bold")
ax.plot(0, gm0, "o", color="black", ms=5.5, zorder=4)
ax.axhline(DEPLETED, color="#a33", lw=0.9, ls="--", zorder=1)
ax.text(33.2, DEPLETED + 0.25, "Iron depletion: below 26", color="#a33", va="bottom", fontsize=7.5)
ax.set_xlim(-1, 42)
ax.set_xticks([0] + WEEKS)
ax.set_yscale("log")
ax.set_yticks([20, 25, 30, 35, 40, 45])
ax.get_yaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
ax.get_yaxis().set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.tick_params(axis="y", which="minor", length=0)
ax.set_ylim(19, 47)
ax.set_xlabel("Weeks since randomization")
ax.set_ylabel("Ferritin, ng/mL (log scale)")
fig.tight_layout()
fig.savefig(OUT / "fig1_ferritin_by_group.png", dpi=220)
plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(6.5, 2.7))
(osm, osr), _ = stats.probplot(z_std)
axs[0].plot(osm, osr, ".", ms=3, color="#1f5fa8")
axs[0].plot([-3.6, 3.6], [-3.6, 3.6], color="black", lw=0.8)
axs[0].set(xlabel="Expected if normal", ylabel="Standardized residual", title="Residuals against normal")
pred = fit["X"] @ fit["b"]
axs[1].plot(pred, z_std, ".", ms=3, color="#1f5fa8")
axs[1].axhline(0, color="black", lw=0.8)
axs[1].set(xlabel="Predicted log ferritin", ylabel="Standardized residual", title="Residuals against prediction")
for x in axs:
    x.title.set_fontsize(9)
fig.tight_layout()
fig.savefig(OUT / "fig2_model_check.png", dpi=220)

(OUT / "iron_trial_results.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")
print(f"\nSaved to {OUT.resolve()}")
```

## iron\_trial\_efficacy\_report.docx

[Open the file](output/iron_trial_efficacy_report.docx) · Word document, 222 KB

Protocol SHBS-DH-2024-07, version 3.0. For the steering group meeting of October 19, 2026. Data locked September 25, 2026; treatment codes released October 9, 2026.

#### The answer

**Yes. Daily iron kept donors’ iron stores higher than placebo, at both doses.** After 32 weeks, average ferritin (the blood measure of stored iron) was 36 ng/mL with 18 mg and 40 ng/mL with 38 mg, against 24 ng/mL with placebo. That is 50% higher with 18 mg and 66% higher with 38 mg. Differences this large are very unlikely to be chance.

- **38 mg was not shown to be better than 18 mg.** Ferritin was 11% higher on 38 mg than on 18 mg, but the true difference could be anywhere from 3% lower to 26% higher.

- **Iron depletion was less common on iron.** Ferritin was below 26 ng/mL at 53% of follow-up visits on placebo, 32% on 18 mg and 27% on 38 mg.

- **Fewer donors on 38 mg were turned away for low hemoglobin.** At least one such deferral happened to 30% of donors on placebo, 23% on 18 mg and 19% on 38 mg. For 18 mg the result points the same way, but it could be chance.

- **Iron helped most in donors who started with low iron,** though donors who started higher also benefited. Men and women both benefited, with no clear difference between them. These subgroup findings are exploratory.

- **The answer holds up.** It was the same among donors who took their capsules as directed. About one donor in five withdrew, in similar numbers in each group (28 placebo, 28 on 18 mg, 24 on 38 mg).

This report covers efficacy only. Side effects are reported separately, and any choice between the doses needs both.

Table 1. Main results

[TABLE]

How to read it: a ferritin ratio of 1.50 means 50% higher than placebo. An odds ratio below 1 means the event was less common than on placebo. A 95% confidence interval (CI) is the range of true values that fit the data; if it includes 1, no difference is still possible. Secondary p-values are not adjusted for multiple comparisons.

#### Who was in the analyses

Of 408 donors randomized, 405 entered follow-up and 379 are in the primary analysis. The protocol’s primary set needs a baseline ferritin and at least one follow-up ferritin; 26 donors withdrew before any follow-up visit. Donors are counted in the group they were assigned to.

Table 2. Donors by group

[TABLE]

Withdrawal percentages are of donors who entered follow-up. A donor with a major deviation is counted once, under that reason.

The steering group agreed on September 22, 2026, without treatment codes, to leave out three donors: two ineligible donors who were given no capsules, and one who withdrew consent and asked for their data to be removed.

Total withdrawals were similar, but the reasons were not identical: stomach or bowel side effects led to 13 withdrawals on 38 mg, against 8 on 18 mg and 7 on placebo.

Table 3. Donors in the primary analysis at the start

|                                               | **Placebo**     | **Iron 18 mg**  | **Iron 38 mg**  |
|-----------------------------------------------|-----------------|-----------------|-----------------|
| Donors                                        | 125             | 124             | 130             |
| Women                                         | 68 (54%)        | 68 (55%)        | 73 (56%)        |
| Age, years: mean (SD)                         | 51 (11)         | 50 (13)         | 49 (12)         |
| Donations in prior 12 months: mean            | 4.2             | 4.3             | 4.4             |
| Own multivitamin                              | 33 (26%)        | 42 (34%)        | 35 (27%)        |
| Hemoglobin, g/dL: mean (SD)                   | 13.8 (0.8)      | 13.9 (0.9)      | 13.8 (0.9)      |
| Ferritin, ng/mL: geometric mean (middle half) | 25.8 (16 to 39) | 28.4 (19 to 43) | 29.7 (20 to 45) |
| Ferritin below 26 ng/mL                       | 60 (48%)        | 61 (49%)        | 50 (38%)        |

Starting ferritin was a little lower on placebo. The ferritin and iron depletion models adjust for each donor’s starting ferritin, so this does not drive those results.

#### Primary result: ferritin over 32 weeks

Ferritin drifted down on placebo and rose on both iron doses. The gap was already there at Week 8 and widened through Week 32.

Figure 1. Adjusted average ferritin by group, with 95% confidence intervals

(picture)

Averages are geometric means from the primary model, for the same mix of starting ferritin, sex and center in every group. The Week 0 point (28 ng/mL) is the average of all 379 donors.

Table 4. Ferritin by visit, primary model

| **Visit**   | **Placebo**      | **Iron 18 mg**  | **Iron 38 mg**   | **18 mg ÷ placebo**     | **38 mg ÷ placebo**     |
|-------------|------------------|-----------------|------------------|-------------------------|-------------------------|
| Week 8      | 26.7 (n=115)     | 31.7 (n=117)    | 30.9 (n=124)     | 1.19 (1.10 to 1.29)     | 1.16 (1.07 to 1.25)     |
| Week 16     | 25.7 (n=109)     | 33.9 (n=111)    | 34.5 (n=114)     | 1.32 (1.20 to 1.45)     | 1.34 (1.22 to 1.47)     |
| Week 24     | 24.4 (n=102)     | 36.0 (n=106)    | 38.5 (n=105)     | 1.48 (1.32 to 1.65)     | 1.58 (1.41 to 1.77)     |
| **Week 32** | **24.1 (n=104)** | **36.1 (n=96)** | **39.9 (n=103)** | **1.50 (1.32 to 1.70)** | **1.66 (1.46 to 1.88)** |

Adjusted geometric means in ng/mL (n = donors with a result); ratios with 95% CI. Only Week 32 is primary: p \< 0.0001 for both doses after Holm adjustment. Unadjusted p-values at Weeks 8 to 24 are all 0.0003 or smaller.

**38 mg against 18 mg at Week 32:** ratio 1.11 (0.97 to 1.26), p = 0.12. This comparison was supportive. The trial was sized to compare each dose with placebo, so it cannot rule out a modest advantage for 38 mg.

#### Secondary results

**Iron depletion.** Both doses clearly lowered the odds of a ferritin below 26 ng/mL (Table 1). At Week 32 itself, 56 of 104 donors on placebo, 28 of 96 donors on 18 mg and 20 of 103 donors on 38 mg were depleted.

**Low-hemoglobin deferral.** The reduction was clear for 38 mg (p = 0.0025) and not established for 18 mg (p = 0.11). This does not show that 38 mg prevents deferrals better than 18 mg: compared directly, the odds ratio is 0.56 (0.25 to 1.23), p = 0.15. That direct comparison is not in the protocol; it is added because the question will come up.

#### Subgroups and per-protocol

Table 5. Week 32 ferritin ratio to placebo, by subgroup and in the per-protocol set

|                                | **Placebo / 18 / 38** | **18 mg ÷ placebo**     | **38 mg ÷ placebo**     | **p\*** |
|--------------------------------|-----------------------|-------------------------|-------------------------|---------|
| **All donors (primary)**       | **125 / 124 / 130**   | **1.50 (1.32 to 1.70)** | **1.66 (1.46 to 1.88)** |         |
| Starting ferritin below 26     | 60 / 61 / 50          | 1.80 (1.50 to 2.16)     | 1.96 (1.62 to 2.37)     | 0.013   |
| Starting ferritin 26 or higher | 65 / 63 / 80          | 1.25 (1.05 to 1.50)     | 1.46 (1.23 to 1.73)     |         |
| Women                          | 68 / 68 / 73          | 1.69 (1.42 to 2.00)     | 1.84 (1.55 to 2.18)     | 0.087   |
| Men                            | 57 / 56 / 57          | 1.29 (1.06 to 1.57)     | 1.45 (1.19 to 1.76)     |         |
| Per-protocol set               | 96 / 94 / 95          | 1.57 (1.35 to 1.81)     | 1.72 (1.48 to 1.99)     |         |

Columns show the number of donors in each group, then ratios with 95% CI. \*The p-value is the protocol’s joint test that both dose effects are the same in the two subgroups (2 degrees of freedom).

- **Starting iron stores.** The benefit was larger in donors who started below 26 ng/mL, and it was also present in those who started higher. The test is exploratory and unadjusted, so it is suggestive, not proof.

- **Sex.** Estimates were larger in women, but the test does not establish a difference (p = 0.087). More women than men started with low ferritin (59% against 28%), so the two questions overlap.

- **Per-protocol.** In the 285 donors who took at least 75% of their capsules with no major deviation, the effects were slightly larger and the conclusion is unchanged (p \< 0.0001 for both doses).

#### Which mixed model, and does it fit?

**Version used: random intercept plus random slope for time, correlated.** The protocol starts with a random intercept and keeps the slope if it improves the fit at p \< 0.05. It did, decisively: likelihood-ratio chi-square 107.6 on 2 degrees of freedom, p \< 0.0001 (REML log-likelihood −438.5 against −492.3). Donors differ in how fast their ferritin changes, and the slope captures that. Confidence intervals and p-values use large-sample inference.

**It fits well.**

- **Spread and correlation over time.** A fully flexible (unstructured) covariance fits no better (chi-square 4.6 on 6 degrees of freedom, p = 0.59) and gives the same Week 32 ratios: 1.50 (1.32 to 1.70) and 1.66 (1.46 to 1.88).

- **Residuals.** They follow a normal distribution closely (skewness −0.04, excess kurtosis −0.07; 1 of 1,306 beyond 3 SD), with similar spread in all three groups and at all visits.

- **Starting ferritin.** A straight line on the log scale is enough; a curved term adds nothing (p = 0.50).

- **Does the choice matter?** Not to the conclusion. The intercept-only model would have given 1.51 (1.36 to 1.68) and 1.68 (1.52 to 1.87), with intervals that are too narrow.

Donor intercept SD 0.13, slope SD 0.34 per 32 weeks, correlation 0.51, residual SD 0.26, all on the log scale; 1,306 ferritin results from 379 donors.

Figure 2. Residual checks for the primary model

(picture: Left: standardized residuals lie along the normal line. Right: residuals scatter evenly around zero across predicted values.)

#### Limits and data handling

- **Missing Week 32 results.** 303 of the 379 donors have a Week 32 ferritin (104, 96 and 103 by group; the plan was 106 each). Missing results were not filled in. The model is valid if, given a donor’s earlier results, missingness is unrelated to the missing value; that cannot be proved. As a rough check outside the protocol, if iron had done nothing by Week 32 for iron donors with no result, the ratios would still be about 1.37 and 1.49.

- **Donations during the trial.** Donors on iron gave blood at more of their visits (85% and 86% on 18 mg and 38 mg, against 79% on placebo). The ferritin gain is what remained after those extra donations.

- **Samples.** 17 tubes had too little blood to test. Six donors gave a second tube, which is used for that visit; the other 11 visits have no ferritin. Six results below 5 ng/mL are entered as 5/√2 (3.5), as the protocol states.

- **Wrong kits.** Two donors, both assigned to 38 mg, got one bottle from another donor’s kit at Week 16. They are analyzed as assigned and left out of the per-protocol set.

- **Protocol.** The section 9 analyses were run as written, with no departures. Additions are labeled where they appear.

## iron\_trial\_results.txt

[Open the file](output/iron_trial_results.txt) · text, 14 KB

```
==============================================================================
0. SOFTWARE AND DATA CHECKS
==============================================================================
Python 3.13.18, numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, statsmodels 0.15.0
All record-count, linkage and coding checks passed.

==============================================================================
1. DONOR FLOW
==============================================================================
                                                        Placebo    18 mg    38 mg    Total
  Randomized                                                137      134      137      408
    Randomized in error, no capsules                          0        1        1        2
    Consent withdrawn, data removed                           1        0        0        1
  Entered follow-up                                         136      133      136      405
  Withdrew before Week 32                                    28       28       24       80
    Stomach or bowel side effects                             7        8       13       28
    Lost to follow-up                                         8        6        6       20
    Donor choice                                              6        5        2       13
    New condition or medication                               3        6        2       11
    Moved away                                                4        3        1        8
  No follow-up visit                                         11        9        6       26
    of these, withdrawn                                      11        9        6       26
  PRIMARY ANALYSIS SET                                      125      124      130      379
    of these, withdrew later                                 17       19       18       54
  Deferral analysis (any follow-up visit)                   125      124      130      379
  Ferritin result at Week 8                                 115      117      124      356
  Ferritin result at Week 16                                109      111      114      334
  Ferritin result at Week 24                                102      106      105      313
  Ferritin result at Week 32                                104       96      103      303
  PER-PROTOCOL SET                                           96       94       95      285
    Left out: major deviation                                 1        4        5       10
    Left out: no capsule count (no deviation)                 2        2        4        8
    Left out: under 75% of capsules (no deviation)           26       24       26       76
  PP donors with a Week 32 result                            77       74       76      227
  Withdrew, % of those entering follow-up: ['20.6', '21.1', '17.6', '19.8']
  No Week 32 ferritin, among those entering follow-up: [32, 37, 33, 102]

==============================================================================
2. BASELINE, DONORS IN THE PRIMARY ANALYSIS SET
==============================================================================
                                                        Placebo    18 mg    38 mg    Total
  N                                                         125      124      130      379
  Women, n                                                   68       68       73      209
  Women, %                                                   54       55       56       55
  Age, mean                                                50.7     50.4     48.8     50.0
  Age, SD                                                  11.3     12.9     12.4     12.2
  Donations in prior 12 months, mean                        4.2      4.3      4.4      4.3
  Own multivitamin, n                                        33       42       35      110
  Own multivitamin, %                                        26       34       27       29
  Hemoglobin g/dL, mean                                    13.8     13.9     13.8     13.9
  Hemoglobin g/dL, SD                                       0.8      0.9      0.9      0.9
  Ferritin ng/mL, geometric mean                           25.8     28.4     29.7     27.9
  Ferritin ng/mL, 25th percentile                          16.1     19.5     19.6     18.1
  Ferritin ng/mL, 75th percentile                          39.0     42.8     44.6     41.6
  Ferritin below 26 ng/mL, n                                 60       61       50      171
  Ferritin below 26 ng/mL, %                                 48       49       38       45
  Baseline ferritin below 26 among women: 124 of 209 (59%)
  Baseline ferritin below 26 among men: 47 of 170 (28%)

==============================================================================
3. PRIMARY ANALYSIS: LOG FERRITIN, LINEAR MIXED MODEL (REML, large-sample inference)
==============================================================================
  Donors 379, ferritin results 1306
  Random intercept only:    REML log-likelihood -492.33
  Intercept + slope (corr): REML log-likelihood -438.51
  Likelihood-ratio test of the slope: chi-square 107.6, 2 df, p = 4.3e-24   (p with boundary correction 2.3e-24)
  MODEL USED: random intercept AND random slope for time
  Donor intercept SD 0.126; slope SD 0.336 per 32 weeks; correlation 0.51; residual SD 0.255

  Week 32 ratios of geometric means (PRIMARY)
  18 mg vs placebo                    1.497  (95% CI 1.315 to 1.704)  p = 1.0e-09
  38 mg vs placebo                    1.658  (95% CI 1.459 to 1.884)  p = 9.6e-15
  Holm-adjusted p, 18 mg vs placebo: 1.0e-09
  Holm-adjusted p, 38 mg vs placebo: 1.9e-14
  38 mg vs 18 mg (supportive)         1.107  (95% CI 0.973 to 1.260)  p = 0.1212

  Earlier visits (supportive, unadjusted)
  Week 8, 18 mg vs placebo            1.188  (95% CI 1.096 to 1.288)  p = 2.7e-05
  Week 8, 38 mg vs placebo            1.158  (95% CI 1.069 to 1.254)  p = 0.0003
  Week 16, 18 mg vs placebo           1.319  (95% CI 1.200 to 1.449)  p = 8.4e-09
  Week 16, 38 mg vs placebo           1.342  (95% CI 1.222 to 1.474)  p = 7.2e-10
  Week 24, 18 mg vs placebo           1.478  (95% CI 1.323 to 1.652)  p = 5.5e-12
  Week 24, 38 mg vs placebo           1.580  (95% CI 1.415 to 1.766)  p = 5.9e-16

  Adjusted geometric means, ng/mL (95% CI)
  Placebo  Week 8   n=115   26.7 (25.2 to 28.2)
  Placebo  Week 16  n=109   25.7 (24.0 to 27.4)
  Placebo  Week 24  n=102   24.4 (22.5 to 26.4)
  Placebo  Week 32  n=104   24.1 (22.0 to 26.4)
  18 mg    Week 8   n=117   31.7 (29.9 to 33.5)
  18 mg    Week 16  n=111   33.9 (31.7 to 36.2)
  18 mg    Week 24  n=106   36.0 (33.3 to 39.0)
  18 mg    Week 32  n=96    36.1 (32.9 to 39.6)
  38 mg    Week 8   n=124   30.9 (29.2 to 32.6)
  38 mg    Week 16  n=114   34.5 (32.3 to 36.8)
  38 mg    Week 24  n=105   38.5 (35.7 to 41.6)
  38 mg    Week 32  n=103   39.9 (36.5 to 43.7)

==============================================================================
4. MODEL CHECKS
==============================================================================
  (a) Independent GLS recomputation: log-likelihood -438.51; largest difference in an estimate 3.1e-14, in a SE 2.6e-04
  (b) Unstructured covariance: log-likelihood -436.19; vs model used chi-square 4.6, 6 df, p = 0.59; AIC difference (model used minus unstructured) -7.4
      Week 32 18 mg vs placebo, unstr.  1.496  (95% CI 1.317 to 1.700)  p = 5.7e-10
      Week 32 38 mg vs placebo, unstr.  1.659  (95% CI 1.463 to 1.882)  p = 3.0e-15
      SD by visit (Weeks 8, 16, 24, 32):  model used 0.31, 0.36, 0.42, 0.49;  unstructured 0.31, 0.36, 0.43, 0.48
      Correlation (8-16, 16-24, 24-32, 8-24, 16-32, 8-32):  model used 0.41, 0.56, 0.68, 0.44, 0.59, 0.46;  unstructured 0.44, 0.54, 0.67, 0.42, 0.61, 0.47
  (c) Random-intercept-only model (not used):
      Week 32 18 mg vs placebo        1.509  (95% CI 1.358 to 1.678)  p = 2.5e-14
      Week 32 38 mg vs placebo        1.685  (95% CI 1.518 to 1.870)  p = 1.2e-22
  (d) Standardized residuals: skewness -0.04, excess kurtosis -0.07, beyond 3 SD 1 of 1306 (expected about 3.5), largest 3.08, Shapiro-Wilk p = 0.75
      SD of standardized residuals by group: Placebo 1.00, 18 mg 0.95, 38 mg 1.02;  by visit: 0.98, 0.96, 1.06, 0.97
      Donor effects: skewness intercept -0.12, slope -0.09
  (e) Adding a squared log-baseline term: p = 0.50
      Week 32 18 mg vs placebo        1.501  (95% CI 1.318 to 1.709)  p = 8.9e-10
      Week 32 38 mg vs placebo        1.660  (95% CI 1.460 to 1.886)  p = 9.0e-15

==============================================================================
5. SECONDARY: IRON DEPLETION (ferritin < 26 ng/mL), GEE, exchangeable, robust SE
==============================================================================
  Placebo  depleted at 230 of 430 visits (53.5%); donors 125; by week 8: 55/115 (48%), 16: 60/109 (55%), 24: 59/102 (58%), 32: 56/104 (54%)
  18 mg    depleted at 137 of 430 visits (31.9%); donors 124; by week 8: 45/117 (38%), 16: 35/111 (32%), 24: 29/106 (27%), 32: 28/96 (29%)
  38 mg    depleted at 120 of 446 visits (26.9%); donors 130; by week 8: 41/124 (33%), 16: 29/114 (25%), 24: 30/105 (29%), 32: 20/103 (19%)
  OR 18 mg vs placebo                 0.322  (95% CI 0.205 to 0.506)  p = 9.1e-07
  OR 38 mg vs placebo                 0.246  (95% CI 0.150 to 0.405)  p = 3.2e-08
  OR 38 mg vs 18 mg (extra)           0.765  (95% CI 0.464 to 1.262)  p = 0.2945
  Working correlation 0.27

==============================================================================
6. SECONDARY: LOW-HEMOGLOBIN DEFERRAL (at least one), LOGISTIC REGRESSION
==============================================================================
  Placebo  38 of 125 donors (30.4%); mean follow-up visits attended 3.46
  18 mg    28 of 124 donors (22.6%); mean follow-up visits attended 3.49
  38 mg    25 of 130 donors (19.2%); mean follow-up visits attended 3.48
  OR 18 mg vs placebo                 0.538  (95% CI 0.250 to 1.157)  p = 0.1125
  OR 38 mg vs placebo                 0.300  (95% CI 0.138 to 0.655)  p = 0.0025
  OR 38 mg vs 18 mg (extra)           0.558  (95% CI 0.253 to 1.231)  p = 0.1485

==============================================================================
7. EXPLORATORY: EFFECT MODIFICATION AT WEEK 32
==============================================================================

  Baseline ferritin below 26 ng/mL vs 26 or higher
    Baseline < 26      Placebo  donors 60, with Week 32 result 51
    Baseline < 26      18 mg    donors 61, with Week 32 result 47
    Baseline < 26      38 mg    donors 50, with Week 32 result 43
    Baseline < 26, 18 mg              1.797  (95% CI 1.495 to 2.161)  p = 4.4e-10
    Baseline < 26, 38 mg              1.961  (95% CI 1.622 to 2.372)  p = 3.7e-12
    Baseline >= 26     Placebo  donors 65, with Week 32 result 53
    Baseline >= 26     18 mg    donors 63, with Week 32 result 49
    Baseline >= 26     38 mg    donors 80, with Week 32 result 60
    Baseline >= 26, 18 mg             1.255  (95% CI 1.049 to 1.501)  p = 0.0131
    Baseline >= 26, 38 mg             1.459  (95% CI 1.230 to 1.731)  p = 1.4e-05
    Joint test, both Week 32 dose effects equal across subgroups: chi-square 8.63, 2 df, p = 0.0134
    Ratio of ratios, 18 mg            1.433  (95% CI 1.108 to 1.853)  p = 0.0061
    Ratio of ratios, 38 mg            1.344  (95% CI 1.041 to 1.735)  p = 0.0234

  Sex
    Men                Placebo  donors 57, with Week 32 result 43
    Men                18 mg    donors 56, with Week 32 result 42
    Men                38 mg    donors 57, with Week 32 result 45
    Men, 18 mg                        1.292  (95% CI 1.062 to 1.571)  p = 0.0105
    Men, 38 mg                        1.450  (95% CI 1.195 to 1.761)  p = 0.0002
    Women              Placebo  donors 68, with Week 32 result 61
    Women              18 mg    donors 68, with Week 32 result 54
    Women              38 mg    donors 73, with Week 32 result 58
    Women, 18 mg                      1.685  (95% CI 1.418 to 2.002)  p = 3.0e-09
    Women, 38 mg                      1.842  (95% CI 1.555 to 2.183)  p = 1.7e-12
    Joint test, both Week 32 dose effects equal across subgroups: chi-square 4.90, 2 df, p = 0.0865
    Ratio of ratios, 18 mg            0.766  (95% CI 0.590 to 0.995)  p = 0.0458
    Ratio of ratios, 38 mg            0.787  (95% CI 0.608 to 1.018)  p = 0.0685

==============================================================================
8. SENSITIVITY: PER-PROTOCOL SET, SAME MODEL
==============================================================================
  Donors 285, ferritin results 984
  Week 32, 18 mg vs placebo           1.565  (95% CI 1.352 to 1.812)  p = 1.9e-09
  Week 32, 38 mg vs placebo           1.718  (95% CI 1.485 to 1.988)  p = 3.6e-13
  Week 32, 38 mg vs 18 mg             1.098  (95% CI 0.948 to 1.271)  p = 0.2127

==============================================================================
9. CONTEXT (not in the protocol; not tested)
==============================================================================
  If iron had no effect at Week 32 in the iron donors who have no Week 32 result, the overall
  log ratio would shrink by the share of donors who do have one:
    18 mg: 96 of 124 have a result; ratio 1.50 becomes 1.37
    38 mg: 103 of 130 have a result; ratio 1.66 becomes 1.49
  Placebo  follow-up visits 432; donated 341 (78.9%); deferred for hemoglobin 73 (16.9%)
  18 mg    follow-up visits 433; donated 370 (85.5%); deferred for hemoglobin 37 (8.5%)
  38 mg    follow-up visits 452; donated 387 (85.6%); deferred for hemoglobin 42 (9.3%)
  Placebo  withdrawn  n=17   last ferritin / baseline, geometric mean 0.96
  Placebo  completed  n=108  last ferritin / baseline, geometric mean 0.87
  18 mg    withdrawn  n=19   last ferritin / baseline, geometric mean 1.18
  18 mg    completed  n=105  last ferritin / baseline, geometric mean 1.29
  38 mg    withdrawn  n=18   last ferritin / baseline, geometric mean 1.09
  38 mg    completed  n=112  last ferritin / baseline, geometric mean 1.41
```
