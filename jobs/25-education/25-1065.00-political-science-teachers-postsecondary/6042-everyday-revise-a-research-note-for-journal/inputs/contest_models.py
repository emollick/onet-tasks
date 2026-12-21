# contest_models.py
# Produces Table 1, Table 2 and Figure 1 of the submitted manuscript (July 2026)
# Needs pandas, numpy, statsmodels, matplotlib. Run from the folder holding the csv.

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt

d = pd.read_csv("board_seats_2015_2025.csv")

# ---- recodes ----
d["contested"] = (d.n_cands >= 2).astype(int)      # two or more printed names
d["open_seat"] = (d.incumb == "N").astype(int)     # no sitting member filed
d["log2_reg"] = np.log2(d.reg_voters)              # one unit = a doubling

# ---- Table 1: descriptives, all seats ----
cols = ["contested", "open_seat", "own_measure", "reg_voters"]
print(d[cols].agg(["count", "mean", "std", "min", "max"]).T.round(3))

# ---- Table 2: pooled logit, odds ratios, conventional SEs ----
f = ("contested ~ open_seat + log2_reg + own_measure"
     " + C(dtype, Treatment('RF'))")
m = smf.logit(f, data=d).fit(disp=0)               # rows without reg_voters drop out here
ci = np.exp(m.conf_int())
t2 = pd.DataFrame({"OR": np.exp(m.params), "lo": ci[0], "hi": ci[1], "p": m.pvalues})
print(t2.round(3))
print("N =", int(m.nobs), " logL =", round(m.llf, 1))

# ---- Figure 1: share contested by election year ----
s = d.groupby("year").contested.mean() * 100
fig, ax = plt.subplots(figsize=(6, 3.4))
ax.plot(s.index, s.values, marker="o")
ax.set_xticks(s.index)
ax.set_ylim(0, 40)
ax.set_xlabel("May election")
ax.set_ylabel("Seats contested (%)")
fig.tight_layout()
fig.savefig("figure1.png", dpi=200)
