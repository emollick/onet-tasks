"""Reproduces every estimate in math7_three_measures_results.xlsx.

Run:   python math7_three_measures_reproduce.py  path/to/g7_math_sources_2526.csv
Needs: Python 3, numpy, pandas, scipy, statsmodels. Prints each table; no files are written.
Conventions: RE-07 rev. 4. State = Smarter Balanced Grade 7 math scale score.
"""
import sys
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.multitest import multipletests

SITES = {412: "Gavilan", 415: "Magnolia Row", 418: "Mockingbird Canyon", 421: "Pachappa", 424: "Prenda",
         427: "Quail Run", 430: "Sycamore Canyon", 433: "Tequesquite", 436: "Washington Grove"}
GROUPS = ["EO/IFEP", "EL", "RFEP"]                # comparison group first
MARKS = dict(A=4, B=3, C=2, D=1, F=0)             # P, I, NM are not marks
TEST_WEIGHT = [65, 50, 90, 80, 80, 80, 70, 50, 70]  # grading survey, site order as above
CUT = {"bmk": 500, "mark": 3}                     # the two lines in SM-12: 500, and B


def load(path):
    d = pd.read_csv(path)
    d["mark"] = d.s1_mark.map(MARKS)
    d["bmk"], d["state"] = d.bmk_scale, d.state_scale
    d["site"] = d.site_code.map(SITES)
    d["grp"] = d.lang_status.replace({"EO": "EO/IFEP", "IFEP": "EO/IFEP"})
    d["xb"], d["xm"] = d.bmk - CUT["bmk"], d.mark - CUT["mark"]
    d["used"] = d[["bmk", "mark", "state"]].notna().all(axis=1)
    return d


def fit(f, df):
    return smf.ols(f, df).fit(cov_type="HC3", use_t=True)


def ftest(m, R):
    t = m.f_test(R)
    return dict(F=float(t.fvalue), df1=int(t.df_num), df2=int(t.df_denom), p=float(t.pvalue))


def lines(df, by, levels, x):
    """One straight line per group: state = a_g + b_g * (x - cut). a_g = expected state score AT the line.
    Sites are contrasted with the plain average of all sites; language groups with EO/IFEP."""
    k = len(levels)
    df = df.assign(_g=pd.Categorical(df[by], categories=levels))
    m = fit(f"state ~ 0 + C(_g) + C(_g):{x}", df)
    P, V = m.params.to_numpy(), m.cov_params().to_numpy()
    C = np.eye(k) - 1 / k if by == "site" else np.eye(k)[1:] - np.eye(k)[0]
    J, Z = np.eye(k)[1:] - np.eye(k)[0], np.zeros((k - 1, k))
    omni = dict(both=ftest(m, np.vstack([np.hstack([J, Z]), np.hstack([Z, J])])),
                level=ftest(m, np.hstack([J, Z])), slope=ftest(m, np.hstack([Z, J])))
    out = pd.DataFrame(index=levels)
    out["n"] = df._g.value_counts().reindex(levels)
    out["r"] = [df[df._g == g][x].corr(df[df._g == g].state) for g in levels]
    for nm, s in (("at", slice(0, k)), ("slope", slice(k, 2 * k))):
        e, W = P[s], V[s, s]
        out[nm], out[nm + "_se"] = e, np.sqrt(np.diag(W))
        d, se = C @ e, np.sqrt(np.diag(C @ W @ C.T))
        p = 2 * stats.t.sf(abs(d / se), m.df_resid)
        ix = levels if by == "site" else levels[1:]
        t = stats.t.ppf(.975, m.df_resid)
        for c, v in zip(("d", "se", "lo", "hi", "p", "holm"),
                        (d, se, d - t * se, d + t * se, p, multipletests(p, method="holm")[1])):
            out.loc[ix, f"{nm}_{c}" if c != "se" else f"{nm}_dse"] = v
    return out, omni, int(m.df_resid)


def adjusted(df, x):
    """Schools and language groups in one model, parallel lines: gap at the same score AND same school/group."""
    m = fit(f"state ~ {x} + C(site, Sum) + C(grp, Treatment('EO/IFEP'))", df)
    S = list(SITES.values()); names = list(m.params.index); rows = []
    for g in GROUPS[1:]:
        R = np.zeros(len(names)); R[[i for i, n in enumerate(names) if n.endswith(f"[T.{g}]")]] = 1
        rows.append((f"{g} minus EO/IFEP, same school", R))
    idx = {n.split("[S.")[1][:-1]: i for i, n in enumerate(names) if "[S." in n}
    for s in S:
        R = np.zeros(len(names))
        if s in idx: R[idx[s]] = 1
        else: R[list(idx.values())] = -1          # sum coding: last site = minus the sum of the others
        rows.append((s, R))
    out = []
    for nm, R in rows:
        t = m.t_test(R); lo, hi = np.ravel(t.conf_int())
        out.append((nm, float(np.squeeze(t.effect)), float(np.squeeze(t.sd)), lo, hi, float(np.squeeze(t.pvalue))))
    o = pd.DataFrame(out, columns=["row", "d", "se", "lo", "hi", "p"]).set_index("row")
    o["holm"] = np.r_[multipletests(o.p[:2], method="holm")[1], multipletests(o.p[2:], method="holm")[1]]
    return o, int(m.df_resid)


def el_gap_by_site(df, x):
    """EL minus EO/IFEP at the line inside each school, plus the test that the gap is the same at all nine."""
    e = df[df.grp != "RFEP"]; res = []
    for s in SITES.values():
        q = e[e.site == s].assign(el=lambda z: (z.grp == "EL") * 1.0)
        m = fit(f"state ~ {x} + el", q); lo, hi = m.conf_int().loc["el"]
        res.append((s, int(q.el.sum()), int((1 - q.el).sum()), m.params["el"], m.bse["el"], lo, hi))
    r = pd.DataFrame(res, columns=["site", "n_el", "n_eo", "d", "se", "lo", "hi"]).set_index("site")
    w = 1 / r.se ** 2; Q = float((w * (r.d - (w * r.d).sum() / w.sum()) ** 2).sum())
    return r, dict(Q=Q, df=8, p=float(stats.chi2.sf(Q, 8)))


def compare(q):
    """Benchmark vs mark as a match to the state score, same students. Williams t (df n-3), Zou (2007) CI,
    and the typical miss (residual SD around the group's own line) with a paired delta-method SE."""
    n = len(q); rb, rm, rbm = q.bmk.corr(q.state), q.mark.corr(q.state), q.bmk.corr(q.mark)
    det = 1 - rb**2 - rm**2 - rbm**2 + 2 * rb * rm * rbm
    t = (rb - rm) * np.sqrt((n - 1) * (1 + rbm) / (2 * (n - 1) / (n - 3) * det + ((rb + rm) / 2) ** 2 * (1 - rbm) ** 3))
    z = 1.959964 / np.sqrt(n - 3)
    lb, ub, lm, um = [np.tanh(np.arctanh(r) + s * z) for r in (rb, rm) for s in (-1, 1)]
    c = ((rbm - .5 * rb * rm) * (1 - rb**2 - rm**2 - rbm**2) + rbm**3) / ((1 - rb**2) * (1 - rm**2))
    lo = rb - rm - np.sqrt((rb - lb)**2 + (um - rm)**2 - 2 * c * (rb - lb) * (um - rm))
    hi = rb - rm + np.sqrt((ub - rb)**2 + (rm - lm)**2 - 2 * c * (ub - rb) * (rm - lm))
    e = {v: q.state - np.polyval(np.polyfit(q[v], q.state, 1), q[v]) for v in ("bmk", "mark")}
    s = {v: np.sqrt((e[v]**2).sum() / (n - 2)) for v in e}
    inf = e["mark"]**2 / (2 * s["mark"]) - e["bmk"]**2 / (2 * s["bmk"])
    md, mse = s["mark"] - s["bmk"], inf.std(ddof=1) / np.sqrt(n)
    met = q.state >= 2567
    # variance of the gap (used only to test whether the gap differs between schools)
    vb, vm = (1 - rb**2)**2 / n, (1 - rm**2)**2 / n
    return dict(n=n, r_bmk=rb, r_bmk_lo=lb, r_bmk_hi=ub, r_mark=rm, r_mark_lo=lm, r_mark_hi=um, r_bmk_mark=rbm, gap=rb - rm,
                gap_lo=lo, gap_hi=hi, t=t, df=n - 3, p=2 * stats.t.sf(abs(t), n - 3), miss_bmk=s["bmk"],
                miss_mark=s["mark"], miss_gap=md, miss_se=mse, miss_lo=md - 1.959964 * mse, miss_hi=md + 1.959964 * mse,
                agree_bmk=((q.bmk >= 500) == met).mean(), agree_mark=((q.mark >= 3) == met).mean(),
                gap_var=vb + vm - 2 * c * np.sqrt(vb * vm))


def q3(df):
    sites = pd.DataFrame({s: compare(df[df.site == s]) for s in SITES.values()}).T
    sites["holm"] = multipletests(sites.p, method="holm")[1]
    def Q(est, w):
        q = float((w * (est - (w * est).sum() / w.sum())**2).sum()); return dict(Q=q, df=8, p=float(stats.chi2.sf(q, 8)))
    het = dict(r_bmk=Q(np.arctanh(sites.r_bmk), sites.n - 3), r_mark=Q(np.arctanh(sites.r_mark), sites.n - 3),
               gap=Q(sites.gap, 1 / sites.gap_var))
    return compare(df), sites, het


def met_standard(df):
    """Share of students who met the state standard (2567 or above), for the students each line passes."""
    sel = {"500 or above": df.bmk >= 500, "B or better": df.mark >= 3,
           "Below 500 but B or better": (df.bmk < 500) & (df.mark >= 3)}
    who = [("All nine schools", df.site.notna())] + [(s, df.site == s) for s in SITES.values()] + [(g, df.grp == g) for g in GROUPS]
    rows = []
    for nm, w in who:
        for lab, q in sel.items():
            z = df[w & q]; n, k = len(z), int((z.state >= 2567).sum())
            ci = stats.binomtest(k, n).proportion_ci(method="wilson")
            rows.append((nm, lab, int(w.sum()), n, k / n, ci.low, ci.high, z.state.mean()))
    return pd.DataFrame(rows, columns=["who", "line", "n_all", "n", "met", "lo", "hi", "mean_state"])


def mark_means(df):
    """Actual mean state score by letter (no straight-line assumption), and B / C gaps from the plain site average."""
    by = {k: df.pivot_table(index=k, columns="s1_mark", values="state", aggfunc=["mean", "count"]).reindex(v)
          for k, v in (("site", list(SITES.values())), ("grp", GROUPS))}
    gaps = {}
    for L in "BC":
        g = df[df.s1_mark == L].groupby("site").state.agg(["mean", "var", "count"]).reindex(SITES.values())
        C = np.eye(9) - 1 / 9; d = C @ g["mean"]; se = np.sqrt((C**2) @ (g["var"] / g["count"]))
        gaps[L] = pd.DataFrame(dict(n=g["count"], mean=g["mean"], d=d, lo=d - 1.96 * se, hi=d + 1.96 * se), index=list(SITES.values()))
    return by, gaps


def checks(d, u):
    rows = []
    def add(what, est, lo, hi, note): rows.append((what, est, lo, hi, note))
    def coef(f, df, k, what, note):
        m = fit(f, df); lo, hi = m.conf_int().loc[k]; add(what, m.params[k], lo, hi, note)
    for x, nm in (("xb", "Benchmark"), ("xm", "Mark")):
        v = "bmk" if x == "xb" else "mark"
        eo = u[u.lang_status.isin(["EO", "EL"])].assign(el=lambda z: (z.grp == "EL") * 1.0)
        coef(f"state ~ {x} * el", eo, "el", f"{nm}: EL minus EO only at the line", "EO without IFEP as the comparison group")
        av = d[d[v].notna() & d.state.notna()]
        o, _, _ = lines(av, "grp", GROUPS, x)
        add(f"{nm}: EL minus EO/IFEP, all students valid on this pair (n={len(av):,})", *o.loc["EL", ["at_d", "at_lo", "at_hi"]], "Adds back students missing only the other measure")
        o, _, _ = lines(av, "site", list(SITES.values()), x)
        for s in (("Prenda", "Tequesquite") if x == "xb" else ("Magnolia Row", "Mockingbird Canyon", "Prenda", "Sycamore Canyon", "Tequesquite")):
            add(f"{nm}: {s} minus site average, all students valid on this pair", *o.loc[s, ["at_d", "at_lo", "at_hi"]], "Adds back students missing only the other measure")
        z = u.assign(el=(u.grp == "EL") * 1.0, rf=(u.grp == "RFEP") * 1.0, sw=(u.swd == "Y") * 1.0, sd=(u.sed == "Y") * 1.0)
        coef(f"state ~ {x} + el + rf + sw + sd + C(site)", z, "el", f"{nm}: EL gap, same school, disability and SED held equal", "All in one model, parallel lines")
        coef(f"state ~ {x} + sw + el + rf + C(site)", z, "sw", f"{nm}: students with disabilities minus others", "Not asked. Same school and language group")
        coef(f"state ~ {x} + sd + el + rf + C(site)", z, "sd", f"{nm}: SED minus not SED", "Not asked. Same school and language group")
    near = u[u.bmk.between(490, 509)]
    a, b = near[near.grp == "EL"].state, near[near.grp == "EO/IFEP"].state
    se = np.sqrt(a.var() / len(a) + b.var() / len(b)); df_ = a.mean() - b.mean()
    add(f"Benchmark: EL minus EO/IFEP, actual means, scores 490 to 509 (n={len(a)} and {len(b)})", df_, df_ - 1.96 * se, df_ + 1.96 * se, "No straight-line assumption")
    # measurement error: what is left of the EL gap if the benchmark had reliability rho within groups
    g = u.groupby("grp")[["bmk", "mark", "state"]].mean(); dd = g.loc["EL"] - g.loc["EO/IFEP"]
    for v, rhos in (("bmk", (.95, .90, .85)), ("mark", (.80, .60))):
        w = u[[v, "state"]] - u.groupby("grp")[[v, "state"]].transform("mean"); slope = (w[v] * w.state).sum() / (w[v]**2).sum()
        for r in rhos:
            add(f"{'Benchmark' if v == 'bmk' else 'Mark'}: EL gap if reliability were {r:.2f}", dd.state - slope / r * dd[v], np.nan, np.nan, "What-if, reliability is assumed; not in the files")
    return pd.DataFrame(rows, columns=["check", "est", "lo", "hi", "note"])


def fairness(u, reps=2000, seed=2026):
    """Is the benchmark ahead only because a letter has five values? Cut the benchmark into five groups the same size
    as the five letters. Also: within-school correlations, bootstrap of the gap, and what the mark adds."""
    sizes = u.mark.value_counts().sort_index().cumsum().to_numpy()
    five = pd.Series(np.searchsorted(sizes, u.bmk.rank(method="first").to_numpy()), index=u.index)
    w = u[["bmk", "mark", "state"]] - u.groupby("site")[["bmk", "mark", "state"]].transform("mean")
    rng = np.random.default_rng(seed); A = u[["bmk", "mark", "state"]].to_numpy(); b = []
    for _ in range(reps):
        r = np.corrcoef(A[rng.integers(0, len(A), len(A))].T); b.append(r[0, 2] - r[1, 2])
    r2 = lambda f: smf.ols(f, u).fit().rsquared
    m = fit("state ~ xb + xm + C(site)", u); lo, hi = m.conf_int().loc["xm"]
    return dict(r_bmk5=five.corr(u.state), r_mark=u.mark.corr(u.state), within_bmk=w.bmk.corr(w.state), within_mark=w.mark.corr(w.state),
                boot_lo=np.percentile(b, 2.5), boot_hi=np.percentile(b, 97.5), r2_bmk=r2("state~xb"), r2_both=r2("state~xb+xm"),
                r2_bmk_site=r2("state~xb+C(site)"), r2_both_site=r2("state~xb+xm+C(site)"), mark_adds=m.params["xm"], mark_lo=lo, mark_hi=hi)


def extras(d, u):
    """Curvature tests; size of the EL gap on the benchmark scale; used vs left-out students."""
    out = {f"curve_p_{x}": float(fit(f"state ~ {x} + I({x}**2)", u).pvalues.iloc[2]) for x in ("xb", "xm")}
    g, _, _ = lines(u, "grp", GROUPS, "xb")
    out["EL_gap_in_benchmark_points"] = float((g.loc["EO/IFEP", "at"] - g.loc["EL", "at"]) / g.loc["EL", "slope"])
    for v in ("bmk", "mark", "state"):
        a, b = u[v], d.loc[~d.used, v].dropna(); e, se = b.mean() - a.mean(), np.sqrt(a.var() / len(a) + b.var() / len(b))
        out[f"left_out_minus_used_{v}"] = (len(b), float(e), float(e - 1.96 * se), float(e + 1.96 * se))
    return out


def run(path):
    d = load(path); u = d[d.used].copy(); S = list(SITES.values())
    R = dict(d=d, u=u)
    for x, q in (("xb", "Q1"), ("xm", "Q2")):
        R[q] = dict(site=lines(u, "site", S, x), grp=lines(u, "grp", GROUPS, x), adj=adjusted(u, x), el_site=el_gap_by_site(u, x))
    R["Q3"] = q3(u); R["met"] = met_standard(u); R["means"] = mark_means(u)
    R["checks"] = checks(d, u); R["fair"] = fairness(u); R["extras"] = extras(d, u)
    gap = R["Q2"]["site"][0].at_d
    R["survey_r"] = dict(pearson=stats.pearsonr(TEST_WEIGHT, gap), spearman=stats.spearmanr(TEST_WEIGHT, gap))
    return R


if __name__ == "__main__":
    pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200, "display.max_colwidth", 90)
    R = run(sys.argv[1])
    print("Rows", len(R["d"]), "used", len(R["u"]), "left out", len(R["d"]) - len(R["u"]))
    for q in ("Q1", "Q2"):
        for k in ("site", "grp"):
            t, o, df = R[q][k]; print(f"\n{q} by {k}, residual df {df}"); print(pd.DataFrame(o).T); print(t.round(4).T)
        print(f"\n{q} schools and groups in one model"); print(R[q]["adj"][0].round(4))
        print(f"\n{q} EL gap inside each school", R[q]["el_site"][1]); print(R[q]["el_site"][0].round(2))
    print("\nQ3 overall"); print(pd.Series(R["Q3"][0])); print(R["Q3"][1].astype(float).round(4).T); print(R["Q3"][2])
    print("\nMet standard, by line"); print(R["met"].round(3))
    for k in R["means"][0].values(): print(k.round(1))
    for L, g in R["means"][1].items(): print("Actual means, mark", L); print(g.round(1))
    print("\nChecks"); print(R["checks"].round(2)); print(R["fair"]); print(R["extras"]); print("Test weight vs mark gap", R["survey_r"])
