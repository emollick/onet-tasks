"""Analysis code for the paper. Python 3; needs numpy, pandas, scipy, statsmodels, openpyxl.

Usage: python analysis_code.py <folder with the study data> <results.json>

Reads the study data file (v4.3), the as-applied records and the trial file and
writes every estimate used in the tables and figures. All nitrogen estimates are
made in lb N per acre and yields in bu per acre; conversion to SI is at the end.
Statistics resting on fewer than ten growers are not written out.
"""
import sys, json
import numpy as np, pandas as pd, scipy.stats as st
from scipy.optimize import curve_fit

LB_AC = 0.45359237 / 0.40468564224      # lb/ac -> kg/ha
BU_AC = 25.40117272 / 0.40468564224 / 1000  # bu/ac corn (56 lb) -> Mg/ha
AC_HA = 0.40468564224
GWP, EF_DEFAULT, MIN_GROWERS = 273, 0.01, 10
SEASONS = range(2019, 2026)


def load(folder):
    x = pd.read_excel(f"{folder}/nsteward_study_data_v4.3.xlsx", sheet_name=None)
    a = pd.read_csv(f"{folder}/as_applied_records_2019-2025.csv")
    d = x["field_seasons"].merge(x["growers"], on="grower_id").merge(
        a.drop(columns=["grower_id", "record_source"]), on=["field_id", "season"], how="left")
    d = d.rename(columns={"reported_n_lb_ac": "rep", "as_applied_n_lb_ac": "app", "yield_bu_ac": "yld",
                          "preplant_starter_n_lb_ac": "pre", "sidedress_n_lb_ac": "side",
                          "fertigation_n_lb_ac": "fert", "contract_corn_acres": "acres"})
    d = d[d.crop == "corn"].copy()
    d["sub"] = d.grower_id.isin(a.grower_id)          # as-applied subsample
    d["soy"] = (d.previous_crop == "soybean") * 1.0
    d["coh"] = d.enrolment_season.fillna(0)
    d["post"] = ((d.coh > 0) & (d.season >= d.coh)) * 1.0   # first contract season onward
    d["off"] = ((d.post == 1) & (d.season >= d.withdrawal_season)) * 1.0
    d["on"] = d.post - d.off
    d["ev"] = np.where(d.coh > 0, d.season - d.coh, np.nan)
    d["gap"] = d.rep - d.app
    return d, x["growers"], x["payments"], x["program_costs"], \
        pd.read_excel(f"{folder}/n2o_trial_2023-2024.xlsx", sheet_name="Plots")


def ols(df, y, D, cluster="grower_id", weight=None, controls=("soy",), season_by=None):
    """OLS with field and season fixed effects; CR1 clustered standard errors."""
    df = df.dropna(subset=[y]); n = len(df)
    per = df.season if season_by is None else df.season.astype(str) + df[season_by]
    F = pd.get_dummies(df.field_id, dtype=float).values
    S = pd.get_dummies(per, dtype=float).values[:, 1:]
    sw = np.sqrt(np.ones(n) if weight is None else df[weight].values.astype(float))[:, None]
    u, s, _ = np.linalg.svd(np.hstack([F, S]) * sw, full_matrices=False)
    Q = u[:, s > 1e-8 * s[0]]
    res = lambda m: m - Q @ (Q.T @ m)
    X = res(df[list(D) + list(controls)].values.astype(float) * sw); Y = res(df[y].values * sw[:, 0])
    A = np.linalg.pinv(X.T @ X); b = A @ X.T @ Y; e = Y - X @ b
    codes = pd.factorize(df[cluster])[0]; G = codes.max() + 1
    sc = np.zeros((G, X.shape[1])); np.add.at(sc, codes, X * e[:, None])
    k = X.shape[1] + S.shape[1] + 1
    V = A @ sc.T @ sc @ A * G / (G - 1) * (n - 1) / (n - k)
    return dict(b=b, V=V, n=n, G=G, t=st.t.ppf(.975, G - 1))


def ci(r, w=0):
    if np.isscalar(w): w = np.eye(len(r["b"]))[w]
    b, se = float(w @ r["b"]), float(np.sqrt(w @ r["V"] @ w))
    return dict(est=b, se=se, lo=b - r["t"] * se, hi=b + r["t"] * se, n=int(r["n"]), growers=int(r["G"]))


def by_cohort_season(df, y):
    """Separate effect for each enrolment season and calendar season, averaged over enrolled growers."""
    df = df.copy(); D = []; w = []
    for c in (2022, 2023, 2024):
        for s in range(c, 2026):
            df[f"d{c}{s}"] = ((df.coh == c) & (df.season == s)) * 1.0
            D.append(f"d{c}{s}"); w.append(df[df.coh == c].grower_id.nunique())
    return ci(ols(df, y, D), np.append(np.array(w) / sum(w), 0))


def event_study(df, y, ref):
    df = df.copy(); out = []; D = []
    bins = [-4, -3, -2, -1, 0, 1, 2, 3]
    for e in bins:
        df[f"e{e}"] = ((df.ev <= -4) if e == -4 else (df.ev == e)) * 1.0
        assert df[(df[f"e{e}"] == 1) & df[y].notna()].grower_id.nunique() >= MIN_GROWERS
        if e != ref: D.append(f"e{e}")
    r = ols(df, y, D)
    for e in bins:
        out.append(dict(event=e, **(ci(r, D.index(f"e{e}")) if e != ref else dict(est=0, se=0, lo=0, hi=0))))
    if ref == -2:   # joint test that the earlier differences are zero
        i = [D.index("e-4"), D.index("e-3")]
        W = r["b"][i] @ np.linalg.inv(r["V"][np.ix_(i, i)]) @ r["b"][i] / 2
        out.append(dict(event="joint_p_le-3", est=float(st.f.sf(W, 2, r["G"] - 1))))
    return out


def safe_mean(df, y):
    assert df.dropna(subset=[y]).grower_id.nunique() >= MIN_GROWERS, "fewer than ten growers"
    return float(df[y].mean())


def curve(N, a, b, c): return a + b * (np.exp(c * N) - 1)


def fit_curve(t):
    return curve_fit(curve, t.n_rate_kg_ha, t.n2o_n_kg_ha, p0=[1, 1, .006], maxfev=20000)[0]


def main(folder, outfile):
    d, g, pay, costs, trial = load(folder); s = d[d["sub"]]; both = s.dropna(subset=["rep", "app"]); R = {}
    rng = np.random.default_rng(20261015)

    # ---- Nitrogen and yield effects
    m = {}
    m["reg_field"] = ci(ols(d, "rep", ["post"], "field_id"))
    m["reg_grower"] = ci(ols(d, "rep", ["post"]))
    m["rep_sub"] = ci(ols(s, "rep", ["post"]))
    m["main"] = ci(ols(s, "app", ["post"]))
    m["main_field"] = ci(ols(s, "app", ["post"], "field_id"))
    m["rep_both"] = ci(ols(both, "rep", ["post"])); m["app_both"] = ci(ols(both, "app", ["post"]))
    m["gap_both"] = ci(ols(both, "gap", ["post"]))
    m["main_cohort"] = by_cohort_season(s, "app"); m["rep_cohort"] = by_cohort_season(d, "rep")
    m["main_noprev"] = ci(ols(s[s.ev != -1], "app", ["post"])); m["rep_noprev"] = ci(ols(d[d.ev != -1], "rep", ["post"]))
    m["main_acre"] = ci(ols(s, "app", ["post"], weight="acres"))
    m["main_county"] = ci(ols(s, "app", ["post"], season_by="county"))
    m["main_nosoy"] = ci(ols(s, "app", ["post"], controls=()))
    m["main_c22"] = ci(ols(s[s.coh.isin([0, 2022])], "app", ["post"]))
    m["main_c2324"] = ci(ols(s[s.coh != 2022], "app", ["post"]))
    for k in ("pre", "side", "fert"): m["part_" + k] = ci(ols(s, k, ["post"]))
    m["yld"] = ci(ols(d, "yld", ["post"])); m["yld_field"] = ci(ols(d, "yld", ["post"], "field_id"))
    m["yld_sub"] = ci(ols(s, "yld", ["post"])); m["yld_cohort"] = by_cohort_season(d, "yld")
    m["yld_on"] = ci(ols(d, "yld", ["on", "off"]))

    # Reports for all growers, corrected by the gap seen in the subsample (bootstrap over growers)
    strata = g.assign(sub=g.grower_id.isin(s.grower_id), coh=g.enrolment_season.fillna(0))
    groups = {k: v for k, v in d.groupby("grower_id")}
    def corrected(df):
        q = df[df["sub"]]; b = lambda z, y: ols(z, y, ["post"], "gid" if "gid" in z else "grower_id")["b"][0]
        return b(df, "rep") - (b(q, "rep") - b(q, "app")), b(q, "app")
    point = corrected(d)[0]; draws = []
    for _ in range(500):
        parts = []
        for _, z in strata.groupby(["sub", "coh"]):
            for j, gid in enumerate(rng.choice(z.grower_id.values, len(z))):
                q = groups[gid].copy(); tag = f"{gid}_{j}"; q["gid"] = tag; q["field_id"] = q.field_id + tag; parts.append(q)
        draws.append(corrected(pd.concat(parts)))
    draws = np.array(draws); lo, hi = np.percentile(draws, [2.5, 97.5], axis=0)
    m["corrected"] = dict(est=point, se=float(draws[:, 0].std(ddof=1)), lo=lo[0], hi=hi[0],
                          n=int(d.rep.notna().sum()), growers=int(d.grower_id.nunique()))
    m["main_boot"] = dict(m["main"], se=float(draws[:, 1].std(ddof=1)), lo=lo[1], hi=hi[1])
    R["effects"] = m
    R["event"] = {f"{n}_ref{ref}": event_study(df, y, ref) for ref in (-2, -1)
                  for n, df, y in (("rep_sub", s, "rep"), ("app_sub", s, "app"), ("rep_all", d, "rep"), ("yld", d, "yld"))}

    # ---- Agreement between reports and records
    per = {"comparison": both.coh == 0, "early": both.ev < -1, "base": both.ev == -1, "contract": both.post == 1,
           "enrolled_all": both.coh > 0, "all": both.coh >= 0}
    ag = {}
    for k, c in per.items():
        z = both[c]
        gm = z.groupby("grower_id").gap.agg(["sum", "size"]); N = len(z); mu = z.gap.mean(); G = len(gm)
        se = np.sqrt(G / (G - 1) * ((gm["sum"] - mu * gm["size"]) ** 2).sum()) / N
        tt = st.t.ppf(.975, G - 1)
        ag[k] = dict(n=N, growers=G, rep=z.rep.mean(), app=z.app.mean(), gap=mu, lo=mu - tt * se, hi=mu + tt * se,
                     within5=float((z.gap.abs() <= .05 * z.app).mean()), within10=float((z.gap.abs() <= .10 * z.app).mean()),
                     r=float(z.rep.corr(z.app)), fert=z.fert.mean())
        assert G >= MIN_GROWERS
    con = both[both.post == 1]; ag["corr_gap_fert_contract"] = float(con.gap.corr(con.fert))
    R["agreement"] = ag

    # ---- Season means (same field-seasons for both sources)
    R["means"] = [dict(group=n, season=int(y), rep=safe_mean(both[c & (both.season == y)], "rep"), app=safe_mean(both[c & (both.season == y)], "app"),
                       yld=safe_mean(d[cd & (d.season == y)], "yld"))
                  for n, c, cd in (("Comparison", both.coh == 0, d.coh == 0), ("Enrolled 2022", both.coh == 2022, d.coh == 2022),
                                   ("Enrolled 2023 or 2024", both.coh >= 2023, d.coh >= 2023)) for y in SEASONS]
    R["means_level"] = dict(app_post=safe_mean(s[s.post == 1], "app"), rep_post=safe_mean(d[d.post == 1], "rep"), yld_post=safe_mean(d[d.post == 1], "yld"))

    # ---- Program arithmetic
    P = pay.dropna(subset=["season_rate_adj_lb_ac"]); cut = P.baseline_rate_lb_ac - P.season_rate_adj_lb_ac
    s2 = s.dropna(subset=["app"]).assign(adj=lambda z: z.app + 40 * z.soy)
    ra = s2.groupby(["grower_id", "season"])[["adj", "field_acres"]].apply(lambda z: np.average(z.adj, weights=z.field_acres)).rename("ra").reset_index()
    b0 = g.dropna(subset=["enrolment_season"]).assign(season=lambda z: z.enrolment_season - 1).merge(ra, on=["grower_id", "season"])[["grower_id", "ra"]].rename(columns={"ra": "ba"})
    u = P.merge(ra, on=["grower_id", "season"]).merge(b0, on="grower_id"); red = 1 - u.ra / u.ba
    due = np.select([red < .05, red < .15], [4, 10], 18) * u.paid_acres
    R["program"] = dict(acre_seasons=int(pay.contract_corn_acres.sum()), payments=int(pay.payment_usd.sum()), other_costs=int(costs[costs.year.astype(int) >= 2022].amount_usd.sum()),
                        design_2021=int(costs[costs.year.astype(int) == 2021].amount_usd.sum()), other_by_item={k: int(v) for k, v in costs[costs.year.astype(int) >= 2022].assign(item=lambda z: z.item.str.replace(r" \(.*", "", regex=True)).groupby("item").amount_usd.sum().items()},
                        acres_since_enrol=int(((2026 - g.enrolment_season) * g.contract_corn_acres).sum()), cut_all=float(np.average(cut, weights=P.contract_corn_acres)), cut_all_pct=float((cut * P.contract_corn_acres).sum() / (P.baseline_rate_lb_ac * P.contract_corn_acres).sum()),
                        cut_sub_rep=float(np.average(u.baseline_rate_lb_ac - u.season_rate_adj_lb_ac, weights=u.contract_corn_acres)), cut_sub_app=float(np.average(u.ba - u.ra, weights=u.contract_corn_acres)),
                        sub_growers=int(u.grower_id.nunique()), sub_seasons=len(u), sub_paid=float(u.payment_usd.sum()), sub_due=float(due.sum()))

    # ---- Trial: exponential response, slope over the range of rates in question
    n1 = R["means_level"]["app_post"] * LB_AC; dn = -m["main"]["est"] * LB_AC; n0 = n1 + dn
    slope = lambda p, a=n1, b=n0: (curve(b, *p) - curve(a, *p)) / (b - a)
    p = fit_curve(trial); trial["sy"] = trial.site + trial.year.astype(str); boot = []
    for _ in range(2000):
        z = pd.concat([q[q.block == k] for _, q in trial.groupby("sy") for k in rng.choice(q.block.unique(), 4)]); boot.append(fit_curve(z))
    boot = np.array(boot); sl = np.array([slope(q) for q in boot])
    N, y = trial.n_rate_kg_ha.values, trial.n2o_n_kg_ha.values; mid = (n0 + n1) / 2
    quad = np.polyfit(N, y, 2); mean = trial.groupby("n_rate_lb_ac").n2o_n_kg_ha.agg(["mean", "sem", "size"]); rate = trial.groupby("n_rate_lb_ac").n_rate_kg_ha.first(); my = trial.groupby("n_rate_lb_ac").yield_bu_ac.agg(["mean", "sem"])
    grid = np.arange(0, 281, 5.); band = np.percentile([curve(grid, *q) for q in boot], [2.5, 97.5], axis=0)
    R["trial"] = dict(params=p.tolist(), n0=n0, n1=n1, slope=float(slope(p)), slope_lo=float(np.percentile(sl, 2.5)), slope_hi=float(np.percentile(sl, 97.5)), slope_se=float(sl.std(ddof=1)),
                      slope_quad=float(2 * quad[0] * mid + quad[1]), slope_linear=float(np.polyfit(N, y, 1)[0]), slope_150_200=float((mean["mean"][200] - mean["mean"][150]) / (rate[200] - rate[150])), avg_200=float((mean["mean"][200] - mean["mean"][0]) / rate[200]),
                      site_year={k: float(slope(fit_curve(q))) for k, q in trial.groupby("sy")}, table=[dict(lb=int(k), kg=float(rate[k]), n=int(mean["size"][k]), n2o=float(mean["mean"][k]), se=float(mean["sem"][k]), yld=float(my["mean"][k]), yld_se=float(my["sem"][k])) for k in mean.index],
                      grid=grid.tolist(), fit=curve(grid, *p).tolist(), band_lo=band[0].tolist(), band_hi=band[1].tolist())
    qp = lambda N, a, b, c: np.where(N < -b / 2 / c, a + b * N + c * N * N, a - b * b / 4 / c)
    Y = trial.yield_bu_ac.values; q = curve_fit(qp, N, Y, p0=[124, 1, -.003])[0]; R["trial"]["yield_loss_pred"] = float(qp(n0, *q) - qp(n1, *q)); qq = np.polyfit(N, Y, 2); R["trial"]["yield_loss_pred_quad"] = float(np.polyval(qq, n0) - np.polyval(qq, n1))

    # ---- Avoided emissions and cost; 95% intervals combine both sources of sampling error
    ha = R["program"]["acre_seasons"] * AC_HA; pay_usd = R["program"]["payments"]; tot = pay_usd + R["program"]["other_costs"]
    B = 200000; bz = rng.choice(sl, B); nz = rng.standard_t(69, B)
    def emis(eff, ef, area=ha, ef_draw=None):
        x = -eff["est"] * LB_AC; xd = x + nz * eff["se"] * LB_AC; e = ef if ef_draw is None else ef_draw
        f = lambda dn, k: dn * area / 1000 * k * 44 / 28 * GWP
        T = f(x, ef); lo, hi = np.percentile(f(xd, e), [2.5, 97.5])
        return dict(dn_kg=x, t_n=x * area / 1000, ef=ef, area_ha=area, t=T, t_lo=lo, t_hi=hi, pay=pay_usd / T, pay_lo=pay_usd / hi, pay_hi=pay_usd / lo, all=tot / T, all_lo=tot / hi, all_hi=tot / lo)
    k = R["trial"]["slope"]; E = {}
    E["main"] = emis(m["main"], k, ef_draw=bz); E["main_ipcc"] = emis(m["main"], EF_DEFAULT)
    E["reg"] = emis(m["reg_grower"], k, ef_draw=bz); E["reg_ipcc"] = emis(m["reg_grower"], EF_DEFAULT)
    E["cohort"] = emis(m["main_cohort"], k, ef_draw=bz); E["acre"] = emis(m["main_acre"], k, ef_draw=bz); E["corrected"] = emis(m["corrected"], k, ef_draw=bz)
    E["all_acres"] = emis(m["main"], k, R["program"]["acres_since_enrol"] * AC_HA, bz)
    for n_, v in (("avg200", R["trial"]["avg_200"]), ("quad", R["trial"]["slope_quad"]), ("linear", R["trial"]["slope_linear"]), ("local", R["trial"]["slope_150_200"])): E[n_] = emis(m["main"], v)
    E["indirect"] = emis(m["main"], k + .00374, ef_draw=bz + .00374)
    E["program"] = emis(dict(est=-R["program"]["cut_all"], se=0), k); E["program_ipcc"] = emis(dict(est=-R["program"]["cut_all"], se=0), EF_DEFAULT)
    R["emissions"] = E

    # ---- Participants
    def desc(z, f):
        assert len(z) >= MIN_GROWERS
        q = f[f.grower_id.isin(z.grower_id)]; pre = q[q.season <= 2021]
        o = dict(growers=len(z), fields=int(z.study_fields.sum()), corn_field_seasons=len(q))
        for c, v in (("corn_ac", z.contract_corn_acres), ("op_ac", z.operated_acres), ("rent", z.rented_share_pct), ("pivot", z.pivot_share_pct), ("years", z.years_operating)): o[c] = float(v.mean()); o[c + "_sd"] = float(v.std())
        for c in ("rep", "yld", "soy"): o["pre_" + c] = float(pre[c].mean()); o["pre_" + c + "_sd"] = float(pre[c].std())
        return o
    area = {"Adams": "West and south", "Buffalo": "West and south", "Hall": "Center and north", "Howard": "Center and north", "Hamilton": "East", "Merrick": "East"}
    ga = g.assign(area=g.county.map(area)); sub = ga[ga.grower_id.isin(s.grower_id)]; T = {}
    for n_, z in (("comparison", ga[ga.group == "comparison"]), ("enrolled", ga[ga.group == "enrolled"]), ("comparison_sub", sub[sub.group == "comparison"]), ("enrolled_sub", sub[sub.group == "enrolled"])): T[n_] = desc(z, d)
    ct = pd.crosstab(ga.area, ga.group); assert ct.values.min() >= MIN_GROWERS; T["area"] = ct.to_dict()
    T["cohorts"] = {"2022": int((g.enrolment_season == 2022).sum()), "2023-24": int((g.enrolment_season > 2022).sum())}; T["withdrew"] = int(g.withdrawal_season.notna().sum())
    T["counts"] = dict(corn=len(d), rep=int(d.rep.notna().sum()), sub_corn=len(s), app=int(s.app.notna().sum()), both=len(both))
    R["participants"] = T
    json.dump(R, open(outfile, "w"), indent=1, default=float)


if __name__ == "__main__":
    main(*sys.argv[1:3])
