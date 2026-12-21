"""
replicate.py    MS-26-0417 (revision)
Produces every number, table and figure in the manuscript, the online supplement and the
response letter.

    python replicate.py --data PATH_TO_DATA --out PATH_FOR_RESULTS

PATH_TO_DATA must hold these four files, which are NOT part of any deposit:
    community_panel_v3.csv  voter_history_by_community.csv
    site_roster_2015-2022.xlsx  sovc_district_summary.xlsx

Needs Python 3.10+, numpy, pandas, scipy, matplotlib, openpyxl. Runs in under a minute.

Disclosure rules: cell() stops the run if an estimate or a row of group means would rest on fewer
than five communities, and event_study() withholds any point that does. No community code is written to any output.
The four communities whose sites opened in 2022 are never reported alone, and no result is
printed from which theirs could be worked out by subtraction (see BY OPENING YEAR).
"""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--data", default=".")
ap.add_argument("--out", default="results")
a = ap.parse_args()
D, OUT = Path(a.data), Path(a.out)
OUT.mkdir(parents=True, exist_ok=True)

LOG, R = [], {}
MIN_GROUP = 5
SEED = 417


def say(text=""):
    print(text)
    LOG.append(str(text))


def put(key, value, where, fmt="{:.2f}"):
    """Store a number, print it, and say where it is used."""
    R[key] = float(value)
    say(f"{key:<46s}{fmt.format(value):>12s}   {where}")


def cell(n):
    if n < MIN_GROUP:
        raise RuntimeError(f"Disclosure rule: group of {n} communities")
    return n


def head(t):
    say("\n" + "=" * 96 + f"\n{t}\n" + "=" * 96)


# =========================================================================================
# 1. LOAD, CHECK, MERGE
# =========================================================================================
YEARS = list(range(2008, 2025, 2))
FIRST = {2015: 2016, 2017: 2018, 2021: 2022}          # offer round -> first election served

panel = pd.read_csv(D / "community_panel_v3.csv")
hist = pd.read_csv(D / "voter_history_by_community.csv").rename(columns={"election_year": "year"})
roster = pd.read_excel(D / "site_roster_2015-2022.xlsx", sheet_name="Offers")
raw = pd.read_excel(D / "sovc_district_summary.xlsx", header=None)
top = raw.index[raw[0] == "Election"][0]
sovc = raw.loc[top + 1:].copy()
sovc.columns = ["election", "district", "line", "precincts", "ballots"]
sovc["year"] = pd.to_datetime(sovc["election"]).dt.year
sovc["line"] = sovc["line"].str.split(" - ").str[1]
sovc["ballots"] = sovc["ballots"].astype(int)

METHODS = ["voted_election_day", "voted_early_in_person", "voted_absentee_mail", "voted_question"]
hist["voted_all"] = hist[METHODS].sum(axis=1)

assert len(panel) == 140 * 9 and panel.notna().drop(columns="first_site_year").all().all()
assert not hist.duplicated(["community_id", "year"]).any()
df = panel.merge(hist.drop(columns="district"), on=["community_id", "year"], how="left", validate="1:1")
assert df["voted_all"].notna().all()

ro = roster.set_index("community_id")
df["round"] = df["community_id"].map(ro["round"])
df["group"] = np.where(df["round"].isna(), "never offered",
                       np.where(df["community_id"].map(ro["status"]) == "Opened", "opened", "fell through"))
assert (df["site"] == (df["year"] >= df["first_site_year"]).astype(int)).all()
assert ((df["group"] == "opened") == df["first_site_year"].notna()).all()

# Outcomes, in percent
df["row_reg"] = 100 * df["ballots"] / df["registered"]          # as submitted
df["row_vap"] = 100 * df["ballots"] / df["vap_est"]
df["all_reg"] = 100 * df["voted_all"] / df["registered"]
df["all_vap"] = 100 * df["voted_all"] / df["vap_est"]           # main outcome
df["ed_vap"] = 100 * df["voted_election_day"] / df["vap_est"]
df["early_vap"] = 100 * df["voted_early_in_person"] / df["vap_est"]
df["mail_vap"] = 100 * df["voted_absentee_mail"] / df["vap_est"]
df["q_vap"] = 100 * df["voted_question"] / df["vap_est"]
df["reg_vap"] = 100 * df["registered"] / df["vap_est"]

head("1. DATA CHECKS")
first = df.drop_duplicates("community_id").set_index("community_id")
G, RND = first["group"], first["round"]
for k in ["opened", "fell through", "never offered"]:
    put(f"n communities: {k}", (G == k).sum(), "text; Table 1; S2", "{:.0f}")
for r, g in FIRST.items():
    put(f"n opened for {g}", ((RND == r) & (G == "opened")).sum(), "text (counts only)", "{:.0f}")
    put(f"n offers fell through, round {r}", ((RND == r) & (G == "fell through")).sum(), "text (counts only)", "{:.0f}")

# The precinct rows hold Election Day ballots only; everything else is on district lines.
p = sovc.pivot_table(index=["year", "district"], columns="line", values="ballots")
assert (p["Precinct rows, subtotal"] == panel.groupby(["year", "district"])["ballots"].sum()).all()
assert (p[["Precinct rows, subtotal", "Absentee", "Early voting", "Question"]].sum(axis=1) == p["District total"]).all()
y = p.groupby("year").sum()
h = hist.groupby("year")[METHODS + ["voted_all"]].sum()
s2 = pd.DataFrame({
    "Precinct rows": y["Precinct rows, subtotal"], "Credited, Election Day": h["voted_election_day"],
    "Early voting line": y["Early voting"], "Credited, early": h["voted_early_in_person"],
    "Absentee line": y["Absentee"], "Credited, by mail": h["voted_absentee_mail"],
    "Question line": y["Question"], "Credited, question": h["voted_question"],
    "District totals": y["District total"], "Credited, all": h["voted_all"],
    "Credited / certified (%)": 100 * h["voted_all"] / y["District total"],
    "Ballots not in a precinct row (%)": 100 * (1 - y["Precinct rows, subtotal"] / y["District total"])})
say("\nTable S1. Certified counts and voter-file counts, four districts (incl. six by-mail precincts)")
say(s2.round(1).T.to_string())
s2.round(4).to_csv(OUT / "table_S1.csv")
dc = 100 * hist.groupby(["year", "district"])["voted_all"].sum() / p["District total"]
put("coverage, lowest district-year (%)", dc.min(), "S text", "{:.1f}")
put("coverage, highest district-year (%)", dc.max(), "S text", "{:.1f}")
put("ballots outside precinct rows, 2008-14 (%)", 100 * (1 - y.loc[:2014, "Precinct rows, subtotal"].sum() / y.loc[:2014, "District total"].sum()), "text", "{:.1f}")
put("ballots outside precinct rows, 2018-24 (%)", 100 * (1 - y.loc[2018:, "Precinct rows, subtotal"].sum() / y.loc[2018:, "District total"].sum()), "text", "{:.1f}")
put("ballots outside precinct rows, 2020 (%)", s2.loc[2020, "Ballots not in a precinct row (%)"], "text", "{:.1f}")
for k, lab in [("opened", "site open"), ("never", "no site open")]:
    m = (df["site"] == 1) if k == "opened" else (df["site"] == 0)
    put(f"Election Day credit / precinct row, {lab} (%)", 100 * df.loc[m, "voted_election_day"].sum() / df.loc[m, "ballots"].sum(), "S text", "{:.1f}")

# The offer rule, rebuilt from the voter file.
W = df.pivot(index="community_id", columns="year", values="all_vap")
for r in FIRST:
    L = r - 1
    drop = W[L] - W[[L - 6, L - 4, L - 2]].mean(axis=1)
    earlier = set(roster.loc[roster["round"] < r, "community_id"])
    order = drop[~drop.index.isin(earlier)].sort_values().index
    got = list(roster.loc[roster["round"] == r, "community_id"])
    assert list(order[:len(got)]) == got
say("Offer rule reproduced from the voter file: all 71 offers, in rank order, in all three rounds.")

# =========================================================================================
# 2. ESTIMATORS
# =========================================================================================


def did(outcome, control="fell", base="last", drop=(), rounds=tuple(FIRST), exclude=(), weight=None, leads=False):
    """Group-time effects of Callaway and Sant'Anna (2021), no covariates, with influence functions.

    control  'never'  every community that never had a site (the software default)
             'fell'   communities offered a site in the same round whose offer fell through
    base     'last'   last general election before opening (the software default)
             'all'    mean of all elections before opening
             'three'  mean of the three elections before the last one
    Standard errors cluster by community; each arm's variance uses n - 1.
    """
    w = df.pivot(index="community_id", columns="year", values=outcome)
    ids, yrs = w.index, [t for t in YEARS if t not in drop]
    g_, r_ = G.reindex(ids), RND.reindex(ids)
    keep = ~ids.isin(exclude)
    rows, IF = [], []
    for r in rounds:
        g = FIRST[r]
        T = ((r_ == r) & (g_ == "opened")).values & keep
        C = {"never": g_ != "opened", "fell": (r_ == r) & (g_ == "fell through")}[control].values & keep
        pre = [t for t in yrs if t < g]
        b = {"last": pre[-1:], "all": pre, "three": pre[-4:-1]}[base]
        ww = np.ones(len(ids)) if weight is None else df[df["year"] == pre[-1]].set_index("community_id")[weight].reindex(ids).values
        for t in yrs:
            if not leads and t < g:
                continue
            d = (w[t] - w[b].mean(axis=1)).values
            f, est = np.zeros(len(ids)), 0.0
            for arm, sign in [(T, 1), (C, -1)]:
                v = ww[arm] / ww[arm].sum()
                mu = v @ d[arm]
                f[arm] += sign * v * (d[arm] - mu) * np.sqrt(arm.sum() / (arm.sum() - 1))
                est += sign * mu
            rows.append((g, t, (t - g) // 2, est, T.sum(), C.sum()))
            IF.append(f)
    return pd.DataFrame(rows, columns=["g", "t", "e", "att", "nT", "nC"]), np.array(IF)


def overall(outcome, **kw):
    """Average effect over all community-elections with a site open ('simple' aggregation)."""
    tab, IF = did(outcome, **kw)
    cell(tab.drop_duplicates("g")["nT"].sum())
    if kw.get("control", "fell") == "fell":
        cell(tab.drop_duplicates("g")["nC"].sum())
    v = (tab["nT"] / tab["nT"].sum()).values
    b, se = v @ tab["att"], np.sqrt(((v @ IF) ** 2).sum())
    return b, se


def event_study(outcome, control):
    tab, IF = did(outcome, control=control, leads=True)
    out, F = [], []
    for e, s in tab.groupby("e"):
        nT = s["nT"].sum()
        nC = s["nC"].sum() if control == "fell" else s["nC"].max()
        if e == -1 or nT < MIN_GROUP or nC < MIN_GROUP:
            continue
        v = (s["nT"] / nT).values
        out.append((e, v @ s["att"], nT, nC))
        F.append(v @ IF[s.index])
    es, F = pd.DataFrame(out, columns=["e", "b", "nT", "nC"]), np.array(F)
    V = F @ F.T
    es["se"] = np.sqrt(np.diag(V))
    rng = np.random.default_rng(SEED)                     # sup-t band, multiplier bootstrap
    draws = rng.choice([-1.0, 1.0], size=(9999, F.shape[1])) @ F.T
    es.attrs["crit"] = np.quantile(np.abs(draws / es["se"].values).max(axis=1), 0.95)
    L = (es["e"] < -1).values
    es.attrs["V"], es.attrs["leads"] = V[np.ix_(L, L)], es.loc[L, "b"].values
    x = es.attrs["leads"] @ np.linalg.solve(es.attrs["V"], es.attrs["leads"])
    es.attrs["wald"], es.attrs["k"], es.attrs["p"] = x, L.sum(), stats.chi2.sf(x, L.sum())
    return es


def ols(outcome, data, fe, x=("site",), weight=None, cluster=True):
    """Least squares with fixed effects. Clustered by community, or HC1 as first submitted."""
    cols = [pd.get_dummies(data[f].astype(str), dtype=float).values for f in fe]
    X = np.column_stack([data[list(x)].values.astype(float)] + cols)
    yv = data[outcome].values.astype(float)
    sw = np.ones(len(data)) if weight is None else np.sqrt(data[weight].values.astype(float))
    X, yv = X * sw[:, None], yv * sw
    inv = np.linalg.pinv(X.T @ X)
    b = inv @ X.T @ yv
    u, n, k = yv - X @ b, len(yv), np.linalg.matrix_rank(X)
    if cluster:
        S = pd.DataFrame(X * u[:, None]).groupby(data["community_id"].values).sum().values
        m = len(S)
        V = inv @ (S.T @ S) @ inv * m / (m - 1) * (n - 1) / (n - k)
    else:
        V = inv @ ((X * u[:, None]).T @ (X * u[:, None])) @ inv * n / (n - k)
    return b[0], np.sqrt(V[0, 0])


def report(key, est, where):
    b, se = est
    R[key + "|b"], R[key + "|se"], R[key + "|lo"], R[key + "|hi"] = map(float, (b, se, b - 1.96 * se, b + 1.96 * se))
    say(f"{key:<58s}{b:7.2f}  ({se:.2f})  [{b - 1.96 * se:6.2f}, {b + 1.96 * se:5.2f}]   {where}")


# =========================================================================================
# 3. THE SUBMITTED RESULT, REPRODUCED
# =========================================================================================
head("2. THE RESULT AS FIRST SUBMITTED")
FE = ["community_id", "year"]
report("submitted (1) baseline, HC1", ols("turnout", df, FE, cluster=False), "letter; Table 2")
report("submitted (2) without 2020, HC1", ols("turnout", df[df.year != 2020], FE, cluster=False), "check")
report("submitted (3) weighted by registered, HC1", ols("turnout", df, FE, weight="registered", cluster=False), "check")
report("submitted (1), clustered by community", ols("turnout", df, FE), "Table 2; letter 2.2")

early, late = df["year"] <= 2016, df["year"] > 2016
for v, lab in [("row_reg", "precinct row / registered"), ("row_vap", "precinct row / VAP"), ("all_reg", "all ballots / registered"), ("all_vap", "all ballots / VAP"), ("reg_vap", "registered / VAP")]:
    put(f"mean 2008-16: {lab}", df.loc[early, v].mean(), "text; letter 1.4", "{:.1f}")
    put(f"mean 2018-24: {lab}", df.loc[late, v].mean(), "text; letter 1.4", "{:.1f}")
put("registered / VAP 2016", df.loc[df.year == 2016, "reg_vap"].mean(), "text", "{:.1f}")
put("registered / VAP 2018", df.loc[df.year == 2018, "reg_vap"].mean(), "text", "{:.1f}")
put("communities with registered > VAP, 2016", (df.registered > df.vap_est)[df.year == 2016].sum(), "S text (count)", "{:.0f}")
put("communities with registered > VAP, 2024", (df.registered > df.vap_est)[df.year == 2024].sum(), "text (count)", "{:.0f}")

# =========================================================================================
# 4. TABLES
# =========================================================================================
head("3. HOW PEOPLE VOTE (Table 1) AND WHO WAS OFFERED A SITE (Table S2)")
off = df[df["group"] != "never offered"].copy()
off["after"] = off["year"] >= off["round"].map(FIRST)
rows = {"ed_vap": "Election Day", "early_vap": "Early in person", "mail_vap": "By mail", "q_vap": "Question", "all_vap": "All ballots"}
t1 = off.groupby(["group", "after"])[list(rows)].mean().T.rename(index=rows)[[("opened", False), ("opened", True), ("fell through", False), ("fell through", True)]]
t1.loc["Community-elections"] = [int(((off.group == g) & (off.after == f)).sum()) for g, f in t1.columns]
say(t1.round(1).to_string())
t1.round(2).to_csv(OUT / "table_1.csv")
for c in t1.columns:
    for i in t1.index:
        R[f"T1|{c[0]}|{c[1]}|{i}"] = float(t1.loc[i, c])
o1 = off[(off.group == "opened") & off.after]
put("early as share of all ballots, site open (%)", 100 * o1["voted_early_in_person"].sum() / o1["voted_all"].sum(), "text", "{:.1f}")
o0 = off[(off.group == "opened") & ~off.after]
put("early as share of all ballots, before opening (%)", 100 * o0["voted_early_in_person"].sum() / o0["voted_all"].sum(), "text", "{:.1f}")

s1 = {}
for k in ["opened", "fell through", "never offered"]:
    m = df.group == k
    cell(df.loc[m, "community_id"].nunique())
    s1[k] = {"Communities": df.loc[m, "community_id"].nunique(),
             "Voting-age population, mean": df.loc[m, "vap_est"].mean(),
             "Registered voters, mean": df.loc[m, "registered"].mean(),
             "Miles to nearest hub, mean": df.loc[m, "hub_miles"].mean(),
             "Turnout 2008-2014, all ballots / VAP (%)": df.loc[m & (df.year <= 2014), "all_vap"].mean(),
             "Turnout 2018-2024, all ballots / VAP (%)": df.loc[m & (df.year >= 2018), "all_vap"].mean()}
s1 = pd.DataFrame(s1)
say("\n" + s1.round(1).to_string())
s1.round(2).to_csv(OUT / "table_S2.csv")
for c in s1:
    for i in s1.index:
        R[f"S1|{c}|{i}"] = float(s1.loc[i, c])
put("median miles to hub", first["hub_miles"].median(), "text", "{:.0f}")
put("mean voting-age population, all communities", df["vap_est"].mean(), "text", "{:.0f}")
for k in ["opened", "fell through"]:
    s = roster[roster.status == ("Opened" if k == "opened" else "Did not open")]
    put(f"mean drop used for ranking: {k}", s["change_pts"].mean(), "text; S2", "{:.1f}")
s = {"official": "official|Official|applicant", "space": "declined to host|lost heat|Phone line", "trainer": "Trainer", "council": "Council"}
fell = roster[roster.status == "Did not open"]
tot = 0
for k, pat in s.items():
    n = fell["note"].str.contains(pat).sum()
    tot += n
    put(f"offers fell through, reason: {k}", n, "S text (count)", "{:.0f}")
assert tot == len(fell)

head("4. MAIN ESTIMATES (Table 2)")
OUTC = {"row_reg": "Precinct row / registered", "row_vap": "Precinct row / VAP", "all_reg": "All ballots / registered", "all_vap": "All ballots / VAP"}
for v, lab in OUTC.items():
    report(f"TWFE, never had a site | {v}", ols(v, df, FE), "Table 2 row 1")
for v in OUTC:
    report(f"CS, never had a site | {v}", overall(v, control="never"), "Table 2 row 2")
for v in OUTC:
    report(f"CS, offers fell through | {v}", overall(v), "Table 2 row 3" + ("  <-- HEADLINE" if v == "all_vap" else ""))
for v in OUTC:
    report(f"CS, offers fell through, no 2020 | {v}", overall(v, drop=(2020,)), "Table 2 row 4")
say()
for v, lab in [("ed_vap", "Election Day"), ("early_vap", "early"), ("mail_vap", "mail"), ("q_vap", "question")]:
    report(f"component: {lab}", overall(v), "Table 2 panel B")
    report(f"component: {lab}, no 2020", overall(v, drop=(2020,)), "S5; letter 2.6")

# Permutation test: shuffle 'opened' among the communities offered a site in the same round.
w = df.pivot(index="community_id", columns="year", values="all_vap")
rng = np.random.default_rng(SEED)
blocks = []
for r, g in FIRST.items():
    ids = RND.index[RND == r]
    post = [t for t in YEARS if t >= g]
    blocks.append(((w.loc[ids, post].sub(w.loc[ids, g - 2], axis=0)).sum(axis=1).values, (G.loc[ids] == "opened").values, len(post)))
den = sum(o.sum() * n for _, o, n in blocks)
stat = lambda perm: sum(o.sum() * (d[q].mean() - d[~q].mean()) for (d, o, n), q in zip(blocks, perm)) / den
obs = stat([o for _, o, _ in blocks])
assert abs(obs - R["CS, offers fell through | all_vap|b"]) < 1e-8
sim = np.array([stat([rng.permutation(o) for _, o, _ in blocks]) for _ in range(9999)])
put("permutation p, headline", (1 + (np.abs(sim) >= abs(obs)).sum()) / 10000, "text; S5")
put("p, headline (normal)", 2 * stats.norm.sf(abs(obs / R["CS, offers fell through | all_vap|se"])), "S5")
put("smallest effect detectable, 80% power", 2.8 * R["CS, offers fell through | all_vap|se"], "text", "{:.1f}")

head("5. WHY THE COMPARISON GROUP MATTERS (Table S3)")
for c in ["never", "fell"]:
    for b in ["last", "all", "three"]:
        report(f"base {b}, control {c} | all_vap", overall("all_vap", control=c, base=b), "S3; text")
        report(f"base {b}, control {c} | row_reg", overall("row_reg", control=c, base=b), "S3")

head("6. EVENT STUDIES (Figure 2, Table S4)")
ES = {}
for c in ["fell", "never"]:
    es = event_study("all_vap", c)
    ES[c] = es
    say(f"\ncontrol = {c}; reference is the last election before opening; leads -6 and -7 rest on four communities and are withheld")
    say(es[["e", "b", "se", "nT", "nC"]].round(2).to_string(index=False))
    put(f"joint test of leads, chi2({es.attrs['k']}), {c}", es.attrs["wald"], "text; S4")
    put(f"joint test of leads, p, {c}", es.attrs["p"], "text; S4", "{:.4f}")
    put(f"simultaneous 95% critical value, {c}", es.attrs["crit"], "S4")
    es.round(3).to_csv(OUT / f"table_S4_{c}.csv", index=False)
    for _, r in es.iterrows():
        for q in ["b", "se", "nT", "nC"]:
            R[f"ES|{c}|{int(r.e)}|{q}"] = float(r[q])
# what the pre-test could miss: a steady divergence of gamma points per election
es = ES["fell"]
k, Vi = es.attrs["k"], np.linalg.inv(es.attrs["V"])
shape = es.loc[es.e < -1, "e"].values + 1.0
power = lambda g: stats.ncx2.sf(stats.chi2.ppf(.95, k), k, (g * shape) @ Vi @ (g * shape))
gam = np.linspace(0.01, 8, 8000)
g50, g80 = [gam[np.argmax(power_ >= q)] for power_ in [np.array([power(x) for x in gam])] for q in (.5, .8)]
tab, _ = did("all_vap")
bias = (tab["nT"] * (tab["e"] + 1)).sum() / tab["nT"].sum()
put("pre-test: slope found with 50% power (pts/election)", g50, "S4")
put("pre-test: slope found with 80% power (pts/election)", g80, "S4")
put("implied bias of headline at 50%-power slope", g50 * bias, "S4; letter 2.4")
put("implied bias of headline at 80%-power slope", g80 * bias, "S4")

need = (R["CS, offers fell through | all_vap|b"] - R["submitted (1) baseline, HC1|b"]) / bias
put("pre-test: power against drift hiding a 7.4-point loss", power(need), "S4", "{:.4f}")

head("7. FURTHER CHECKS ON THE HEADLINE (Table S5)")
report("all prior elections as base, no 2020", overall("all_vap", base="all", drop=(2020,)), "S5")
report("weighted by voting-age population", overall("all_vap", weight="vap_est"), "S5")
choice = fell.loc[fell["note"].str.contains("Council|declined to host"), "community_id"]
cell(len(choice))
put("n offers put off or turned down locally", len(choice), "S5 (count)", "{:.0f}")
report("without offers put off or turned down locally", overall("all_vap", exclude=tuple(choice)), "S5")
off["round_year"] = off["round"].astype(int).astype(str) + "_" + off["year"].astype(str)
F2 = ["community_id", "round_year"]
report("fixed effects, round x election", ols("all_vap", off, F2), "S5")
prior = off[~off["after"]].groupby("community_id").agg(v=("vap_est", "mean"), q=("reg_vap", "mean"))
off["lv0"], off["rr0"] = off["community_id"].map(np.log(prior["v"])), off["community_id"].map(prior["q"])
X = ["site"]
for t in YEARS[1:]:
    for v in ["lv0", "rr0", "hub_miles"]:
        off[f"{v}_{t}"] = (off[v] - off[v].mean()) / off[v].std() * (off["year"] == t)
        X.append(f"{v}_{t}")
report("... plus pre-opening covariates x election", ols("all_vap", off, F2, X), "S5; letter 2.3")
off["lreg"] = np.log(off["registered"])
off["share"] = 100 * (off["voted_early_in_person"] + off["voted_absentee_mail"]) / off["voted_all"]
report("... plus log registration (reviewer 2.3)", ols("all_vap", off, F2, ["site", "lreg"]), "S5; letter 2.3")
report("... plus log registration, pre-Election Day share", ols("all_vap", off, F2, ["site", "lreg", "share"]), "S5; letter 2.3")
report("effect of a site on pre-Election Day share", ols("share", off, F2), "S5; letter 2.3")
report("effect of a site on registered / VAP", overall("reg_vap"), "S5; letter 2.5")

report("registered as denominator, all prior elections as base", overall("all_reg", base="all"), "text; S5; letter 2.5")

say("\nBY OPENING YEAR. The 2022 openings (four communities) are pooled with 2018. The 2018 result is not")
say("given alone, because 2022 could then be recovered from it and the overall estimate.")
report("sites opened 2016 (22 v 18)", overall("all_vap", rounds=(2015,)), "S5; letter 1.3")
report("sites opened 2018 or 2022 (18 v 13)", overall("all_vap", rounds=(2017, 2021)), "S5; letter 1.3")

# =========================================================================================
# 5. FIGURES
# =========================================================================================
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5})
STY = {"opened": ("s-", "black", "Site opened (40)"), "fell through": ("o--", "0.35", "Offered, not opened (31)"), "never offered": ("^:", "0.6", "Never offered (69)")}
fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.0), sharey=True)
f1 = {}
for ax, v, ttl in [(axs[0], "row_reg", "A. Precinct-row ballots /\nregistered voters"), (axs[1], "all_vap", "B. All ballots, any method /\nvoting-age population")]:
    g = df.groupby(["year", "group"])[v].mean().unstack()
    f1[v] = g
    for k, (m, c, lab) in STY.items():
        ax.plot(g.index, g[k], m, color=c, label=lab, ms=4, lw=1.3)
    ax.set_title(ttl, fontsize=8.5, loc="left")
    ax.set_xticks(YEARS)
    ax.set_xticklabels([str(t) if i % 2 == 0 else "" for i, t in enumerate(YEARS)])
    ax.set_ylim(30, 65)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("Turnout (%)")
axs[0].legend(frameon=False, loc="lower left", fontsize=7.5)
fig.tight_layout()
fig.savefig(OUT / "figure_1.png", dpi=300, metadata={"Software": None})
head("8. FIGURE 1, PLOTTED VALUES")
for v, g in f1.items():
    say(f"{OUTC[v]}\n{g.round(1).to_string()}\n")
    g.round(2).to_csv(OUT / f"figure_1_{v}.csv")

fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.0), sharey=True)
for ax, c, ttl in [(axs[0], "fell", "A. Compared with offers\nthat fell through"), (axs[1], "never", "B. Compared with every community\nthat never had a site")]:
    es = ES[c]
    ax.axhline(0, color="0.6", lw=.8)
    ax.axvline(-0.5, color="0.6", lw=.8, ls=":")
    ax.errorbar(es.e, es.b, yerr=1.96 * es.se, fmt="o", color="black", ms=4, lw=1.1, capsize=2)
    ax.plot([-1], [0], "o", mfc="white", mec="black", ms=4)
    ax.set_title(ttl, fontsize=8.5, loc="left")
    ax.set_xticks(range(-5, 5))
    ax.set_xlabel("General elections since the site opened")
    ax.spines[["top", "right"]].set_visible(False)
axs[0].set_ylabel("Difference in turnout (points)")
fig.tight_layout()
fig.savefig(OUT / "figure_2.png", dpi=300, metadata={"Software": None})

(OUT / "results_log.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
