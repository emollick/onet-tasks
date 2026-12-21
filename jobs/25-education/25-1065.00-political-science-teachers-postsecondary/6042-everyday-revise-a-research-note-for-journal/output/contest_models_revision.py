# contest_models_revision.py
# Produces Table 1, Table 2, Figure 1 and the in-text figures of the revised manuscript.
# Replaces contest_models.py (July 2026). Same data file, codebook v2.1.
# Needs pandas, numpy, scipy, statsmodels, matplotlib.
# Run from the folder holding board_seats_2015_2025.csv, or pass its path as an argument.

import sys
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import norm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "board_seats_2015_2025.csv")

# ---- recodes ----
d["contested"] = (d.n_cands >= 2).astype(int)      # two or more printed names
d["no_cand"] = (d.n_cands == 0).astype(int)        # no printed name
d["one_cand"] = (d.n_cands == 1).astype(int)
d["open_seat"] = (d.incumb == "N").astype(int)     # E and A both count as sitting members
d["log2_reg"] = np.log2(d.reg_voters)              # one unit = a doubling
CLASSES = ["RF", "CM", "WS", "PR", "HD", "LB"]
pct = lambda s: (100 * s).round(1)

# ---- Table 1: class of district by what was on the ballot, all 1,514 seats ----
shares = ["no_cand", "one_cand", "contested", "open_seat"]
t1 = d.groupby("dtype")[shares].mean().loc[CLASSES]
t1.loc["All"] = d[shares].mean()
t1 = pct(t1)
t1.insert(0, "seats", d.groupby("dtype").size().reindex(CLASSES + ["All"]).fillna(len(d)).astype(int))
t1.insert(0, "districts", d.groupby("dtype").district_id.nunique().reindex(CLASSES + ["All"])
          .fillna(d.district_id.nunique()).astype(int))
print("TABLE 1\n", t1, "\n")

# ---- Table 2: logits, average marginal effects, SEs clustered by district ----
BASE = "contested ~ open_seat + log2_reg + own_measure + C(dtype, Treatment('RF'))"
FULL = BASE + " + unexpired + C(year) + C(county)"


def fit(formula, data):
    # cluster-robust covariance with statsmodels' default small-sample factor
    return smf.logit(formula, data).fit(disp=0, maxiter=200, cov_type="cluster",
                                        cov_kwds={"groups": data.district_id})


def design(m, **to):
    """The estimation sample's design matrix, with the named variables changed for every seat."""
    X = pd.DataFrame(m.model.exog, columns=m.params.index)
    for var, value in to.items():
        if var == "dtype":          # move the whole class variable: clear every class, then set one
            for c in CLASSES[1:]:
                X[f"C(dtype, Treatment('RF'))[T.{c}]"] = float(c == value)
        else:
            X[var] = value
    return X.values


def mean_p(m, **to):
    """Average predicted probability over the seats, and its gradient in the coefficients."""
    X = design(m, **to)
    p = 1 / (1 + np.exp(-X @ m.params.values))
    return p.mean(), (X * (p * (1 - p))[:, None]).mean(0)


def contrast(m, var, hi, lo):
    """Discrete change: every seat set to hi, minus every seat set to lo, others as observed."""
    p1, g1 = mean_p(m, **{var: hi})
    p0, g0 = mean_p(m, **{var: lo})
    return p1 - p0, np.sqrt((g1 - g0) @ m.cov_params().values @ (g1 - g0))


def slope(m, var):
    """Average derivative of the probability in a continuous variable."""
    X = design(m)
    b = m.params.values
    k = list(m.params.index).index(var)
    p = 1 / (1 + np.exp(-X @ b))
    w = p * (1 - p)
    g = (X * (w * (1 - 2 * p) * b[k])[:, None]).mean(0)
    g[k] += w.mean()
    return w.mean() * b[k], np.sqrt(g @ m.cov_params().values @ g)


def ames(m):
    lr = m.model.exog[:, list(m.params.index).index("log2_reg")]
    r = {"open_seat": contrast(m, "open_seat", 1, 0),
         "log2_reg": slope(m, "log2_reg"),
         "log2_reg (+1 exactly)": contrast(m, "log2_reg", lr + 1, lr),
         "own_measure": contrast(m, "own_measure", 1, 0)}
    if "unexpired" in m.params.index:
        r["unexpired"] = contrast(m, "unexpired", 1, 0)
    for c in CLASSES[1:]:       # whole class variable moves, from rural fire to class c
        r[c] = contrast(m, "dtype", c, "RF")
    t = pd.DataFrame(r, index=["ame", "se"]).T
    t["p"] = 2 * norm.sf((t.ame / t.se).abs())
    t["lo"], t["hi"] = t.ame - norm.ppf(.975) * t.se, t.ame + norm.ppf(.975) * t.se
    return t


x = d.dropna(subset=["log2_reg"]).copy()           # 19 seats without a voter count drop out
y = x[x.n_cands > 0].copy()                        # column 3: seats with a printed name
m1, m2, m3 = fit(BASE, x), fit(FULL, x), fit(FULL, y)
for name, m, data in [("1", m1, x), ("2 (main)", m2, x), ("3", m3, y)]:
    print(f"TABLE 2, COLUMN {name}:  N = {int(m.nobs)}, clusters = {data.district_id.nunique()},"
          f" logL = {m.llf:.1f}, pseudo R2 = {m.prsquared:.3f},"
          f" mean contested = {data.contested.mean():.3f}")
    print(ames(m).round(4), "\n")


def joint(m, stem):
    k = [i for i, n in enumerate(m.params.index) if n.startswith(stem)]
    w = m.wald_test(np.eye(len(m.params))[k], scalar=True)
    return f"chi2({len(k)}) = {float(w.statistic):.2f}, p = {float(w.pvalue):.3f}"


print("Column 2 joint tests: class", joint(m2, "C(dtype"), "| year", joint(m2, "C(year"),
      "| county", joint(m2, "C(county"), "\n")

# ---- Figure 1: predicted probability by registered voters, column 2 ----
grid = np.geomspace(100, 10000, 60)


def curve(open_seat, voters):
    out = []
    for v in voters:
        p, g = mean_p(m2, open_seat=open_seat, log2_reg=np.log2(v))
        se = np.sqrt(g @ m2.cov_params().values @ g) / (p * (1 - p))   # delta method, logit scale
        L = np.log(p / (1 - p))
        out.append([v, p] + [1 / (1 + np.exp(-(L + s * norm.ppf(.975) * se))) for s in (-1, 1)])
    return pd.DataFrame(out, columns=["voters", "p", "lo", "hi"])


op, inc = curve(1, grid), curve(0, grid)
plt.rcParams.update({"font.family": "serif", "font.serif": ["Liberation Serif", "Times New Roman"],
                     "font.size": 11})
fig, ax = plt.subplots(figsize=(6, 3.7))
for c, col, ls, mk, shade in [(op, "black", "-", "o", "0.80"), (inc, "0.35", "--", "s", "0.88")]:
    ax.fill_between(c.voters, 100 * c.lo, 100 * c.hi, color=shade, lw=0)
    ax.plot(c.voters, 100 * c.p, color=col, ls=ls, lw=1.8, marker=mk, markevery=(4, 10), ms=5)
ax.set_xscale("log")
ticks = [100, 200, 500, 1000, 2000, 5000, 10000]
ax.set_xticks(ticks, [f"{t:,}" for t in ticks])
ax.minorticks_off()
ax.set_xlim(100, 10000)
ax.set_ylim(0, 80)
ax.set_xlabel("Registered voters in the district (log scale)")
ax.set_ylabel("Predicted probability\nof a contest (%)")
ax.text(1050, 48, "Open seat", ha="right")
ax.text(3000, 7.5, "Sitting member filed", ha="left")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("figure1_revised.png", dpi=600, metadata={"Software": None})
key = [100, 200, 500, 1000, 5000, 10000]
print("FIGURE 1 open\n", curve(1, key).round(3), "\nFIGURE 1 sitting member\n", curve(0, key).round(3), "\n")

# ---- figures quoted in the text ----
tab = lambda by, data=d: data.groupby(by, observed=False)[["no_cand", "one_cand", "contested"]].agg(["sum", "mean"]).round(3).assign(seats=data.groupby(by, observed=False).size())
d["size"] = pd.cut(d.reg_voters, [0, 499, 1999, 4999, np.inf],
                   labels=["<500", "500-1,999", "2,000-4,999", "5,000+"])
for by in ["year", "open_seat", "incumb", "unexpired", "own_measure", "size"]:
    print(tab(by), "\n")
print("OPEN SEATS BY SIZE\n", tab("size", d[d.open_seat == 1]), "\n")
print("OPEN SEATS BY CLASS\n", tab("dtype", d[d.open_seat == 1]), "\n")
print("OUTCOME BY PRINTED NAMES (B ballot, W write-in, V appointed)\n", pd.crosstab(d.n_cands, d.outcome), "\n")
print("SEATS WITH NO CANDIDATE: districts", d[d.no_cand == 1].district_id.nunique(), "\n")
print("OPEN, BY UNEXPIRED\n", d.groupby("unexpired").open_seat.agg(["sum", "mean"]).round(3), "\n")
print("19 DROPPED SEATS\n", d[d.reg_voters.isna()][["contested", "no_cand", "open_seat"]].sum(), "\n")
print("REGISTERED VOTERS\n", d.reg_voters.describe().round(1))
