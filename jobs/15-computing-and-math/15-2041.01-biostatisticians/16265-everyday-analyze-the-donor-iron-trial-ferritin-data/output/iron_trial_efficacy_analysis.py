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
