"""2024 Cow-Calf Operator Survey (WR-2024-03): models and prevalence for the manuscript.

Usage: python analysis_code_for_checking.py cowcalf_survey_locked.xlsx sample_dispositions.xlsx
Follows analysis plan v2, sections 3-6. Taylor linearization for a stratified design, no finite
population correction. Proportion CIs: logit scale, t on n - strata df. PR CIs: log scale, t on
n - strata - (coefficients - 1) df, the default in svyglm of the R survey package.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

survey, sample = sys.argv[1:3]

# Response rate (AAPOR RR3), unweighted, whole sample
c = pd.read_excel(sample, "sample", dtype={"disposition": str}).disposition.value_counts()
eligible = c[["1.1", "1.2", "2.1"]].sum()
unknown = c[["3.1", "3.2"]].sum()
e = eligible / (eligible + c[["4.1", "4.2", "4.3"]].sum())
print(f"RR3 = {c['1.1'] / (eligible + e * unknown):.4f}  (e = {e:.4f})")

# Analysis file: completes only (partials carry no weight)
d = pd.read_excel(survey, "respondents").merge(pd.read_excel(survey, "injuries"), on="op_id", how="left")
d = d[d.wt.notna()].reset_index(drop=True)
d["alone2"] = np.where(d.alone.isna(), np.nan, d.alone >= 4)
d["aggr2"] = d.aggr.replace(8, np.nan)                       # "not sure" = missing
d["days3"] = pd.cut(d.hand_days, [0, 9, 24, np.inf], labels=False)
d["herd3"] = pd.cut(d.cows, [0, 49, 99, np.inf], labels=False)
d["age3"] = pd.cut(d.age, [0, 44, 64, np.inf], labels=False)
d["male"] = np.where(d.sex.isna(), np.nan, d.sex == "M")
d["treated"] = d.care.isin([1, 2, 3]).astype(float)
wt, strata = d.wt.to_numpy(), d.stratum.to_numpy()
df_design = len(d) - len(np.unique(strata))


def design_var(u):
    """Variance of the column totals of u (n x k weighted influence values)."""
    total = 0
    for h in np.unique(strata):
        x = u[strata == h]
        x = x - x.mean(axis=0)
        total = total + len(x) / (len(x) - 1) * x.T @ x
    return total


def prevalence(y, domain, label):
    y, w = np.asarray(y, float), wt * domain
    p = (w * y).sum() / w.sum()
    se = np.sqrt(design_var((w * (y - p) / w.sum())[:, None])[0, 0])
    half = stats.t.ppf(0.975, df_design) * se / (p * (1 - p))
    lo, hi = (1 / (1 + np.exp(-(np.log(p / (1 - p)) + s * half))) for s in (-1, 1))
    print(f"  {label:34s}{int(y[domain].sum()):4d}/{domain.sum():<4d}{100*p:6.1f} ({100*lo:.1f}-{100*hi:.1f})")


def poisson(y, columns, use, w=wt):
    """Weighted log-link Poisson; returns coefficients and design-based covariance."""
    X = np.column_stack([np.ones(len(d))] + columns).astype(float) * use[:, None]
    y, w = np.asarray(y, float), w * use
    b = np.zeros(X.shape[1])
    b[0] = np.log((w * y).sum() / w.sum())
    for _ in range(100):
        mu = np.exp(X @ b)
        bread = np.linalg.inv((X * (w * mu)[:, None]).T @ X)
        step = bread @ X.T @ (w * (y - mu))
        b = b + step
        if np.abs(step).max() < 1e-12:
            break
    return b, design_var((X * (w * (y - np.exp(X @ b)))[:, None]) @ bread)


def show(label, fit, names):
    b, V = fit
    t = stats.t.ppf(0.975, df_design - len(b) + 1)
    for k, name in enumerate(names, 1):                      # exposures come first after the intercept
        s = t * np.sqrt(V[k, k])
        print(f"  {label:28s}{name:12s}{np.exp(b[k]):.2f} ({np.exp(b[k]-s):.2f}-{np.exp(b[k]+s):.2f})")


is_ = lambda v, level: (d[v] == level).to_numpy(float)
restraint = [is_("chute", 1), is_("chute", 3)]               # reference: manual
alone = [is_("alone2", 1)]
covariates = [is_("days3", 1), is_("days3", 2), is_("herd3", 1), is_("herd3", 2),
              is_("age3", 1), is_("age3", 2), is_("male", 1), is_("aggr2", 1)]
cc = d[["chute", "alone2", "days3", "herd3", "age3", "male", "aggr2"]].notna().all(axis=1).to_numpy()
injured, treated = d.injured.to_numpy(), d.treated.to_numpy()

for name, y in (("Cattle-related injury", injured), ("Medically treated injury", treated)):
    print(f"{name}: injured/total, weighted % (95% CI)")
    prevalence(y, np.ones(len(d), bool), "All")
    for lab, v, k in (("No chute or head gate", "chute", 1), ("Manual", "chute", 2), ("Hydraulic", "chute", 3),
                      ("Not usually alone", "alone2", 0), ("Usually alone", "alone2", 1)):
        prevalence(y, (d[v] == k).to_numpy(), lab)
print("Figure 1 groups")
for k, lab in ((1, "No chute"), (2, "Manual"), (3, "Hydraulic")):
    for a in (0, 1):
        prevalence(injured, ((d.chute == k) & (d.alone2 == a)).to_numpy(), f"{lab}, usually alone = {a}")

print(f"Prevalence ratios (95% CI); n = {cc.sum()}, left out = {(~cc).sum()}, "
      f"injured = {int(injured[cc].sum())}, treated = {int(treated[cc].sum())}")
three = ["no chute", "hydraulic", "alone"]
full = restraint + alone + covariates
show("Crude, restraint", poisson(injured, restraint, cc), three[:2])
show("Crude, working alone", poisson(injured, alone, cc), three[2:])
show("Adjusted", poisson(injured, full, cc), three)
show("Adjusted, treated injury", poisson(treated, full, cc), three)
show("Adjusted, unweighted", poisson(injured, full, cc, np.ones(len(d))), three)

b, V = poisson(injured, full + [restraint[0] * alone[0], restraint[1] * alone[0]], cc)
F = b[-2:] @ np.linalg.solve(V[-2:, -2:], b[-2:]) / 2
ddf = df_design - len(b) + 1
print(f"Interaction, joint Wald: F(2, {ddf}) = {F:.3f}, P = {stats.f.sf(F, 2, ddf):.3f}")
