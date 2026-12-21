"""
01_main_models.py   A. Gardner, last run 28 May 2026
Village early voting and turnout: Table 1, Table 2 and Figure 1 in MS-26-0417.
Needs community_panel_v3.csv in the same folder.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("community_panel_v3.csv")
df["ever_site"] = df["first_site_year"].notna().astype(int)
assert len(df) == 140 * 9

# ---- Table 1 -------------------------------------------------------------
t1 = df.groupby("ever_site").agg(
    communities=("community_id", "nunique"),
    vap=("vap_est", "mean"),
    registered=("registered", "mean"),
    hub_miles=("hub_miles", "mean"),
    ballots=("ballots", "mean"),
    turnout=("turnout", "mean"),
)
print(t1.round(1).T, "\n")

# ---- Table 2: two-way fixed effects, robust (HC1) standard errors ---------
F = "turnout ~ site + C(community_id) + C(year)"

def show(label, res, n):
    print(f"{label:<28s} b = {res.params['site']:6.2f}   se = {res.bse['site']:.2f}   n = {n}")

m1 = smf.ols(F, data=df).fit(cov_type="HC1")
show("(1) baseline", m1, len(df))

no20 = df[df["year"] != 2020]
m2 = smf.ols(F, data=no20).fit(cov_type="HC1")
show("(2) without 2020", m2, len(no20))

m3 = smf.wls(F, data=df, weights=df["registered"]).fit(cov_type="HC1")
show("(3) weighted by registered", m3, len(df))

# ---- Figure 1 ------------------------------------------------------------
g = df.groupby(["year", "ever_site"])["turnout"].mean().unstack()
print("\n", g.round(1))
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.plot(g.index, g[0], "o-", color="0.55", label="Never had a site (100)")
ax.plot(g.index, g[1], "s-", color="black", label="Site opened 2016-2022 (40)")
ax.set_ylabel("Turnout (%)")
ax.set_ylim(25, 65)
ax.set_xticks(g.index)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig("figure1.png", dpi=200)
