# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## math7\_three\_measures\_memo.docx

[Open the file](output/math7_three_measures_memo.docx) · Word document, 262 KB

**To:** Secondary Math Placement group

**From:** Research and Evaluation

**Date:** September 25, 2026, for the September 29 meeting

#### The short answer

- **500 on the benchmark: nearly, but not for English learners.** It means about the same thing at all nine schools and for reclassified students. English learners who score 500 go on to score about 23 points lower on the state test than English-only students who score 500.

- **“B or better”: no.** At a B, state scores run 39 points above average at the highest school and 58 below at the lowest. For English learners they run 72 points lower.

- **The benchmark is the closer match to the state score,** overall and at every school. The gap is real, not noise.

So Kevin is right about the B. Richard is right about the 500 for English learners, though not for reclassified students. Donna’s survey fits Kevin’s point at the extremes, less so in the middle.

#### How to read the numbers

For each school and group we asked: **what state score do we expect from a student right at the line,** with a 500 or with a B? If a line works for everybody, the answers should match. Gaps are in state math points. Our office’s working line is 15 points. Below that, we do not recommend changing a cut score. We used the 3,230 students with all three measures and left out 239 who were missing one or more.

#### Across the nine schools

(picture: Two-panel chart of state score gaps from the nine-school average. At a benchmark of 500 every school is within 15 points. At a B, Mockingbird Canyon is 39 above, Prenda 37 above, Sycamore Canyon 22 above, Magnolia Row 39 below and Tequesquite 58 below.)

Chart 1. Expected state score at each line, compared with the average of the nine schools. Shaded: within 15 points. Bars: 95% confidence intervals. Orange: gap of 15 points or more.

**At 500, no school is 15 points or more from average.** Two schools do differ by more than chance: Prenda is 11 points above (4 to 18) and Tequesquite is 12 below (5 to 20). The numbers in parentheses are 95% confidence intervals. Both gaps are under our 15-point line, though the intervals run a little past it.

**At a B, the line breaks at four schools for certain.** Mockingbird Canyon (+39) and Prenda (+37) are well above average. Magnolia Row (−39) and Tequesquite (−58) are well below. Sycamore Canyon (+22) is borderline, because other ways of measuring it give 13 to 17. The other four show no clear difference from average.

To put that in letters: students with an A at Tequesquite averaged 2527 on the state test, and students with a C at Mockingbird Canyon averaged 2543. Meeting the state standard takes 2567.

**What the grading survey adds.** The two schools where tests count for 50% of the mark are the two lowest. The highest, Mockingbird Canyon, is at 90%, and Prenda is at 80%. But Pachappa and Quail Run are also at 80% and sit near the average. With nine schools and several practices that go together, this is a pattern, not proof of a cause.

#### English learners, reclassified and English-only students

English-only here includes students who were fluent when they enrolled (IFEP), as is our usual practice.

[TABLE]

Table 1. Gap in expected state score, in points, with 95% confidence intervals.

**For English learners, both lines break.** The gap at 500 is the smaller one, and it hardly changes when we compare students at the same school (20 points). On the benchmark’s own scale it is worth about 10 points. The gap at a B is more than twice as large. Part of it comes from which schools English learners attend, but 53 points remain between students at the same school with the same mark. That gap also varies by school, from about 19 points to 73.

We can’t say which test is off. If the state test itself understates what English learners know in math, some of these gaps belong to the state test. Some of the 23 points may also be ordinary test error, which makes any lower-scoring group look a little lower. Our files can’t tell us how much.

#### Which one is the closer match?

(picture: Chart of correlation with the state score. All nine schools: mark 0.52, benchmark 0.82. The benchmark is between 0.79 and 0.83 at every school. The mark is between 0.55 and 0.62 at seven schools, 0.38 at Tequesquite and 0.36 at Magnolia Row.)

Chart 2. How closely each measure tracks the state score (correlation).

**The benchmark, everywhere.** Overall it is 0.82 against 0.52 for the mark, a gap of 0.30 (0.28 to 0.33). In points, a state score predicted from the benchmark typically misses by 57. Predicted from the mark, it misses by 86, or 29 more (27 to 31). The gap is well beyond noise at all nine schools (p\<0.001 at each). It is widest at Magnolia Row and Tequesquite, where the mark tracks the state score least.

The mark is not empty, though. Among students at the same school with the same benchmark score, each letter higher still goes with about 13 more state points (11 to 15).

#### What this looks like under the current rule

Last year 730 of the 3,230 students scored below 500 but had a B or better, so the mark alone would keep them out of Support. Of those, 23% met the state standard. By school, it runs from 12% at Tequesquite to 46% at Prenda (only 39 students there). Among students at 500 or above, 74% met it.

#### Keep in mind

- **Teachers.** Our files don’t identify teachers, so we could not account for students sharing one. True uncertainty is somewhat wider than shown, mostly for marks. That could matter for Sycamore Canyon. It is unlikely to change the four largest gaps.

- **Students with disabilities.** You didn’t ask, but “everybody” includes them. At the same mark, school and language group they score 32 points lower than other students (23 to 41). At the same benchmark score there is no clear difference (4 lower; 10 lower to 2 higher).

- **One year.** This is one class of seventh graders. Tequesquite plans to raise its test weight to 60% this year, so its marks may line up differently next time.

Full results, checks and methods are in the workbook, math7_three_measures_results.xlsx.

## math7\_three\_measures\_reproduce.py

[Open the file](output/math7_three_measures_reproduce.py) · Python code, 15 KB

```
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
```

## math7\_three\_measures\_results.xlsx

[Open the file](output/math7_three_measures_results.xlsx) · Excel workbook, 49 KB

**Sheet: Bottom line**

| Can 500 and "B or better" each stand as one line for everybody? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 500: close to it for the nine schools and for reclassified students. Not for English learners, whose state scores run about 23 points lower at the same benchmark score. |   |   |   |   |   |   |   |   |
| B or better: no. The same B goes with state scores that differ by 96 points between the highest and lowest school, and by 72 points between English learners and EO/IFEP students. |   |   |   |   |   |   |   |   |
| All gaps are in Smarter Balanced Grade 7 math scale points. 15 points is the RE-07 working line. Gaps, intervals and readings below are linked to the Q1 and Q2 tabs. |   |   |   |   |   |   |   |   |
| Gap in expected state score at each line |   |   |   |   |   |   |   |   |
| "Real" means Holm-adjusted p under 0.05. "Same, within 15" means the gap is not significant and its whole 95% interval is inside 15 points either way. |   |   |   |   |   |   |   |   |
| Group | At 500: gap | 95% CI low | 95% CI high | Reading | At a B: gap | 95% CI low | 95% CI high | Reading |
| Gavilan | -2.8535 | -9.2514 | 3.5445 | Same, within 15 | -0.5105 | -10.4312 | 9.4102 | Same, within 15 |
| Magnolia Row | -3.432 | -9.9694 | 3.1054 | Same, within 15 | -38.6778 | -48.1374 | -29.2181 | Real, 15 or more |
| Mockingbird Canyon | 0.8897 | -4.4871 | 6.2665 | Same, within 15 | 38.7992 | 30.5242 | 47.0742 | Real, 15 or more |
| Pachappa | 0.7051 | -5.899 | 7.3092 | Same, within 15 | -7.5028 | -17.1696 | 2.164 | No clear difference |
| Prenda | 11.0442 | 4.4389 | 17.6495 | Real, under 15 | 37.2184 | 27.5668 | 46.8701 | Real, 15 or more |
| Quail Run | -0.4684 | -5.6594 | 4.7226 | Same, within 15 | 8.5192 | 0.436 | 16.6024 | No clear difference |
| Sycamore Canyon | 6.0866 | 0.3392 | 11.8339 | Same, within 15 | 22.1895 | 14.1078 | 30.2712 | Real, 15 or more |
| Tequesquite | -12.2775 | -19.9017 | -4.6533 | Real, under 15 | -57.5661 | -67.9713 | -47.1609 | Real, 15 or more |
| Washington Grove | 0.3058 | -5.4823 | 6.094 | Same, within 15 | -2.4692 | -11.0001 | 6.0618 | Same, within 15 |
| EL (vs. EO/IFEP) | -23.0984 | -30.6927 | -15.504 | Real, 15 or more | -72.2386 | -82.5575 | -61.9196 | Real, 15 or more |
| RFEP (vs. EO/IFEP) | -0.6794 | -5.5341 | 4.1753 | Same, within 15 | -7.6976 | -15.791 | 0.3959 | No clear difference |
| Schools are compared with the plain average of the nine schools; language groups with EO and IFEP together. |   |   |   |   |   |   |   |   |
| Sycamore Canyon at a B: borderline. Other ways of measuring it give +13 to +17 (Q2 blocks B and G). |   |   |   |   |   |   |   |   |
| Size on the benchmark scale: an English learner's expected state score reaches the EO/IFEP score at 500 about 10 benchmark points higher, near 510. This shows size only. It is not a proposed cut. |   |   |   |   |   |   |   |   |
| Of the students each line passes, what share met the state standard (2567 or above)? |   |   |   |   |   |   |   |   |
| Descriptive. 95% intervals are Wilson intervals. "Below 500 but B or better" are the students kept out of Support by the mark alone. |   |   |   |   |   |   |   |   |
| Group | 500 or above: n | Met standard | 95% CI | B or better: n | Met standard | 95% CI | Below 500 but B or better: n | Met standard and 95% CI |
| All nine schools | 1133 | 0.7405 | 71% to 77% | 1561 | 0.5298 | 50% to 55% | 730 | 23% (20% to 26%) |
| Gavilan | 101 | 0.7426 | 65% to 82% | 152 | 0.5329 | 45% to 61% | 71 | 23% (14% to 34%) |
| Magnolia Row | 101 | 0.6634 | 57% to 75% | 208 | 0.351 | 29% to 42% | 128 | 16% (10% to 23%) |
| Mockingbird Canyon | 213 | 0.8122 | 75% to 86% | 195 | 0.7333 | 67% to 79% | 46 | 26% (16% to 40%) |
| Pachappa | 91 | 0.6593 | 56% to 75% | 150 | 0.48 | 40% to 56% | 89 | 29% (21% to 39%) |
| Prenda | 116 | 0.8017 | 72% to 86% | 115 | 0.7217 | 63% to 80% | 39 | 46% (32% to 61%) |
| Quail Run | 163 | 0.7117 | 64% to 78% | 199 | 0.5477 | 48% to 62% | 82 | 18% (11% to 28%) |
| Sycamore Canyon | 174 | 0.7471 | 68% to 81% | 206 | 0.6311 | 56% to 69% | 73 | 32% (22% to 43%) |
| Tequesquite | 65 | 0.6462 | 52% to 75% | 162 | 0.284 | 22% to 36% | 114 | 12% (7% to 20%) |
| Washington Grove | 109 | 0.7615 | 67% to 83% | 174 | 0.5172 | 44% to 59% | 88 | 26% (18% to 36%) |
| EO/IFEP | 786 | 0.7455 | 71% to 77% | 998 | 0.5802 | 55% to 61% | 421 | 27% (23% to 31%) |
| EL | 83 | 0.6265 | 52% to 72% | 199 | 0.2814 | 22% to 35% | 138 | 12% (7% to 18%) |
| RFEP | 264 | 0.7614 | 71% to 81% | 364 | 0.5275 | 48% to 58% | 171 | 23% (17% to 30%) |

**Sheet: Q1 Benchmark**

| Q1. Does the winter benchmark line up with the state score the same way everywhere? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Schools: nearly. A 500 means about the same at seven schools. Prenda is 11 points above average and Tequesquite 12 below; both are real but under the 15-point line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Language groups: not for English learners, 23 points lower at 500. No difference shown for RFEP. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Correlation and slope are about the same in every school and group. Only the level differs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Overall tests, run first |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heteroscedasticity-robust (HC3) F tests from the student-level regression. The last row is a chi-square test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | Statistic | df 1 | df 2 | p | Result |   |   |   |   |   |   |   |   |   |   |
| Schools: same expected state score at a benchmark of 500? | 2.9211 | 8 | 3212 | 0.003 | Differs |   |   |   |   |   |   |   |   |   |   |
| Schools: same slope? | 0.8402 | 8 | 3212 | 0.567 | No difference shown |   |   |   |   |   |   |   |   |   |   |
| Schools: same line altogether? | 2.4955 | 16 | 3212 | 0.0008 | Differs |   |   |   |   |   |   |   |   |   |   |
| Language groups: same expected state score at a benchmark of 500? | 18.1476 | 2 | 3224 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| Language groups: same slope? | 0.2146 | 2 | 3224 | 0.8069 | No difference shown |   |   |   |   |   |   |   |   |   |   |
| Language groups: same line altogether? | 14.6985 | 4 | 3224 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| EL gap the same at all nine schools? (block D) | 9.8206 | 8 | n/a | 0.2778 | No difference shown |   |   |   |   |   |   |   |   |   |   |
| B. Schools: expected state score at a benchmark of 500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compared with the plain average of the nine schools, each counted once. Holm family: nine schools. Last three columns: same gap with language group held equal (parallel lines, one model). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| School | n | Correlation with state | Slope: state points per benchmark point | SE of slope | Expected state score at a benchmark of 500 | SE | Compared with | Gap (state points) | SE of gap | 95% CI low | 95% CI high | p, raw | p, Holm | Reading | Gap, language group held equal |
| Gavilan | 318 | 0.8077 | 2.6717 | 0.1055 | 2555.85 | 3.4724 | 2558.7 | -2.8535 | 3.2631 | -9.2514 | 3.5445 | 0.3819 | 1 | Same, within 15 | -5.0636 |
| Magnolia Row | 372 | 0.8278 | 2.6138 | 0.0854 | 2555.27 | 3.5582 | 2558.7 | -3.432 | 3.3342 | -9.9694 | 3.1054 | 0.3034 | 1 | Same, within 15 | -4.7537 |
| Mockingbird Canyon | 403 | 0.8174 | 2.5119 | 0.0872 | 2559.59 | 2.8348 | 2558.7 | 0.8897 | 2.7423 | -4.4871 | 6.2665 | 0.7456 | 1 | Same, within 15 | 0.4063 |
| Pachappa | 347 | 0.7974 | 2.5134 | 0.0984 | 2559.41 | 3.5991 | 2558.7 | 0.7051 | 3.3682 | -5.899 | 7.3092 | 0.8342 | 1 | Same, within 15 | 1.4523 |
| Prenda | 288 | 0.7852 | 2.397 | 0.118 | 2569.75 | 3.5999 | 2558.7 | 11.0442 | 3.3689 | 4.4389 | 17.6495 | 0.0011 | 0.0095 | Real, under 15 | 11.2717 |
| Quail Run | 426 | 0.8208 | 2.4273 | 0.0827 | 2558.23 | 2.7165 | 2558.7 | -0.4684 | 2.6475 | -5.6594 | 4.7226 | 0.8596 | 1 | Same, within 15 | 0.6637 |
| Sycamore Canyon | 384 | 0.7865 | 2.4286 | 0.093 | 2564.79 | 3.0684 | 2558.7 | 6.0866 | 2.9313 | 0.3392 | 11.8339 | 0.0379 | 0.2655 | Same, within 15 | 5.6771 |
| Tequesquite | 331 | 0.8071 | 2.4627 | 0.0975 | 2546.43 | 4.22 | 2558.7 | -12.2775 | 3.8885 | -19.9017 | -4.6533 | 0.0016 | 0.0129 | Real, under 15 | -10.1378 |
| Washington Grove | 361 | 0.8336 | 2.5 | 0.0859 | 2559.01 | 3.0939 | 2558.7 | 0.3058 | 2.9521 | -5.4823 | 6.094 | 0.9175 | 1 | Same, within 15 | 0.484 |
| C. Language groups: expected state score at a benchmark of 500 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compared with EO and IFEP together. Holm family: two comparisons. Last three columns: same gap with school held equal (parallel lines, one model). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Language group | n | Correlation with state | Slope: state points per benchmark point | SE of slope | Expected state score at a benchmark of 500 | SE | Compared with | Gap (state points) | SE of gap | 95% CI low | 95% CI high | p, raw | p, Holm | Reading | Gap, same school |
| EO/IFEP | 1948 | 0.8002 | 2.4711 | 0.0408 | 2561.9 | 1.3389 | (reference) |   |   |   |   |   |   |   |   |
| EL | 567 | 0.7973 | 2.4133 | 0.0783 | 2538.8 | 3.6345 | 2561.9 | -23.0984 | 3.8733 | -30.6927 | -15.504 | 0 | 0 | Real, 15 or more | -20.1603 |
| RFEP | 715 | 0.8134 | 2.4599 | 0.062 | 2561.22 | 2.0827 | 2561.9 | -0.6794 | 2.476 | -5.5341 | 4.1753 | 0.7838 | 0.7838 | Same, within 15 | 0.7115 |
| D. EL gap inside each school (EL minus EO/IFEP at the same score) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One model per school, parallel lines. Groups are small, so intervals are wide. The overall test found no difference between schools, so no school-by-school tests were run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| School | n, EL | n, EO/IFEP | Gap (state points) | SE | 95% CI low | 95% CI high |   |   |   |   |   |   |   |   |   |
| Gavilan | 55 | 193 | -23.7446 | 9.5355 | -42.5267 | -4.9625 |   |   |   |   |   |   |   |   |   |
| Magnolia Row | 89 | 180 | -23.4934 | 7.8757 | -39 | -7.9868 |   |   |   |   |   |   |   |   |   |
| Mockingbird Canyon | 36 | 320 | -23.7804 | 10.4735 | -44.3787 | -3.1821 |   |   |   |   |   |   |   |   |   |
| Pachappa | 83 | 159 | -7.0669 | 8.4077 | -23.6297 | 9.4958 |   |   |   |   |   |   |   |   |   |
| Prenda | 35 | 192 | -40.7855 | 13.8252 | -68.0297 | -13.5414 |   |   |   |   |   |   |   |   |   |
| Quail Run | 75 | 260 | -23.2303 | 7.4569 | -37.899 | -8.5615 |   |   |   |   |   |   |   |   |   |
| Sycamore Canyon | 38 | 287 | -32.2237 | 9.3769 | -50.6714 | -13.776 |   |   |   |   |   |   |   |   |   |
| Tequesquite | 90 | 144 | -14.1649 | 8.72 | -31.3458 | 3.0159 |   |   |   |   |   |   |   |   |   |
| Washington Grove | 66 | 213 | -7.4743 | 8.1205 | -23.4602 | 8.5116 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Q2 Semester 1 mark**

| Q2. Does the Semester 1 mark line up with the state score the same way everywhere? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Schools: no. At a B, Mockingbird Canyon and Prenda run about 38 points above average, Magnolia Row 39 below and Tequesquite 58 below. Sycamore Canyon is 22 above here, but 13 to 17 in the checks, so treat it as borderline. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Language groups: not for English learners, 72 points lower at a B, or 53 compared with students at the same school. No clear difference for RFEP. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marks are scored A=4, B=3, C=2, D=1, F=0. "At a B" is the point on each school's or group's straight line where the mark is 3. Blocks F and G check this against actual means. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Overall tests, run first |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heteroscedasticity-robust (HC3) F tests from the student-level regression. The last row is a chi-square test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Question | Statistic | df 1 | df 2 | p | Result |   |   |   |   |   |   |   |   |   |   |
| Schools: same expected state score at a B? | 39.2188 | 8 | 3212 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| Schools: same slope? | 4.438 | 8 | 3212 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| Schools: same line altogether? | 20.9904 | 16 | 3212 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| Language groups: same expected state score at a B? | 94.5819 | 2 | 3224 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| Language groups: same slope? | 3.7747 | 2 | 3224 | 0.023 | Differs |   |   |   |   |   |   |   |   |   |   |
| Language groups: same line altogether? | 66.8275 | 4 | 3224 | 0 | Differs |   |   |   |   |   |   |   |   |   |   |
| EL gap the same at all nine schools? (block E) | 22.1084 | 8 | n/a | 0.0047 | Differs |   |   |   |   |   |   |   |   |   |   |
| B. Schools: expected state score at a B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compared with the plain average of the nine schools, each counted once. Holm family: nine schools. Last three columns: same gap with language group held equal (parallel lines, one model). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| School | n | Correlation with state | Slope: state points per letter | SE of slope | Expected state score at a B | SE | Compared with | Gap (state points) | SE of gap | 95% CI low | 95% CI high | p, raw | p, Holm | Reading | Gap, language group held equal |
| Gavilan | 318 | 0.6039 | 53.5983 | 3.9083 | 2554.17 | 5.4231 | 2554.68 | -0.5105 | 5.0598 | -10.4312 | 9.4102 | 0.9196 | 1 | Same, within 15 | -4.525 |
| Magnolia Row | 372 | 0.3596 | 34.1402 | 4.7095 | 2516.01 | 5.1402 | 2554.68 | -38.6778 | 4.8246 | -48.1374 | -29.2181 | 0 | 0 | Real, 15 or more | -29.4484 |
| Mockingbird Canyon | 403 | 0.6183 | 56.4214 | 3.6607 | 2593.48 | 4.4041 | 2554.68 | 38.7992 | 4.2204 | 30.5242 | 47.0742 | 0 | 0 | Real, 15 or more | 30.2703 |
| Pachappa | 347 | 0.5638 | 49.188 | 3.8857 | 2547.18 | 5.2676 | 2554.68 | -7.5028 | 4.9303 | -17.1696 | 2.164 | 0.1282 | 0.3845 | No clear difference | -5.955 |
| Prenda | 288 | 0.5996 | 52.9847 | 3.9857 | 2591.9 | 5.2583 | 2554.68 | 37.2184 | 4.9225 | 27.5668 | 46.8701 | 0 | 0 | Real, 15 or more | 30.1126 |
| Quail Run | 426 | 0.5488 | 47.4297 | 3.4996 | 2563.2 | 4.2833 | 2554.68 | 8.5192 | 4.1226 | 0.436 | 16.6024 | 0.0389 | 0.1555 | No clear difference | 8.835 |
| Sycamore Canyon | 384 | 0.6035 | 53.5043 | 3.7372 | 2576.87 | 4.2823 | 2554.68 | 22.1895 | 4.1219 | 14.1078 | 30.2712 | 0 | 0 | Real, 15 or more | 16.1117 |
| Tequesquite | 331 | 0.3784 | 31.4659 | 4.1771 | 2497.12 | 5.7187 | 2554.68 | -57.5661 | 5.3069 | -67.9713 | -47.1609 | 0 | 0 | Real, 15 or more | -43.1467 |
| Washington Grove | 361 | 0.5805 | 47.6671 | 3.5834 | 2552.21 | 4.5645 | 2554.68 | -2.4692 | 4.351 | -11.0001 | 6.0618 | 0.5704 | 1 | Same, within 15 | -2.2543 |
| C. Language groups: expected state score at a B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compared with EO and IFEP together. Holm family: two comparisons. Last three columns: same gap with school held equal (parallel lines, one model). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Language group | n | Correlation with state | Slope: state points per letter | SE of slope | Expected state score at a B | SE | Compared with | Gap (state points) | SE of gap | 95% CI low | 95% CI high | p, raw | p, Holm | Reading | Gap, same school |
| EO/IFEP | 1948 | 0.5183 | 46.1988 | 1.7265 | 2566.4 | 2.0748 | (reference) |   |   |   |   |   |   |   |   |
| EL | 567 | 0.4676 | 37.5849 | 2.9451 | 2494.16 | 4.8367 | 2566.4 | -72.2386 | 5.2629 | -82.5575 | -61.9196 | 0 | 0 | Real, 15 or more | -53.3236 |
| RFEP | 715 | 0.4691 | 40.4926 | 2.8562 | 2558.7 | 3.5685 | 2566.4 | -7.6976 | 4.1278 | -15.791 | 0.3959 | 0.0623 | 0.0623 | No clear difference | 4.129 |
| D. Slopes: how many state points is one letter worth? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run one by one because the overall slope tests in block A were significant. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Slope | Compared with | Gap in slope | SE of gap | 95% CI low | 95% CI high | p, raw | p, Holm |   |   |   |   |   |   |   |
| Gavilan | 53.5983 | 47.3777 | 6.2205 | 3.6863 | -1.0071 | 13.4482 | 0.0916 | 0.5045 |   |   |   |   |   |   |   |
| Magnolia Row | 34.1402 | 47.3777 | -13.2375 | 4.3541 | -21.7747 | -4.7004 | 0.0024 | 0.0191 |   |   |   |   |   |   |   |
| Mockingbird Canyon | 56.4214 | 47.3777 | 9.0437 | 3.4829 | 2.2147 | 15.8726 | 0.0095 | 0.0662 |   |   |   |   |   |   |   |
| Pachappa | 49.188 | 47.3777 | 1.8103 | 3.6676 | -5.3809 | 9.0014 | 0.6216 | 1 |   |   |   |   |   |   |   |
| Prenda | 52.9847 | 47.3777 | 5.607 | 3.7502 | -1.7459 | 12.96 | 0.135 | 0.5399 |   |   |   |   |   |   |   |
| Quail Run | 47.4297 | 47.3777 | 0.0519 | 3.3517 | -6.5197 | 6.6235 | 0.9876 | 1 |   |   |   |   |   |   |   |
| Sycamore Canyon | 53.5043 | 47.3777 | 6.1266 | 3.5455 | -0.8251 | 13.0783 | 0.0841 | 0.5045 |   |   |   |   |   |   |   |
| Tequesquite | 31.4659 | 47.3777 | -15.9119 | 3.9088 | -23.5759 | -8.2479 | 0 | 0.0004 |   |   |   |   |   |   |   |
| Washington Grove | 47.6671 | 47.3777 | 0.2894 | 3.4198 | -6.4159 | 6.9946 | 0.9326 | 1 |   |   |   |   |   |   |   |
| EL (vs. EO/IFEP) | 37.5849 | 46.1988 | -8.6139 | 3.4138 | -15.3074 | -1.9204 | 0.0117 | 0.0234 |   |   |   |   |   |   |   |
| RFEP (vs. EO/IFEP) | 40.4926 | 46.1988 | -5.7062 | 3.3375 | -12.25 | 0.8376 | 0.0874 | 0.0874 |   |   |   |   |   |   |   |
| E. EL gap inside each school (EL minus EO/IFEP at the same mark) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One model per school, parallel lines. Groups are small, so intervals are wide. The overall test says the gap is not the same size everywhere; no school-by-school tests were run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| School | n, EL | n, EO/IFEP | Gap (state points) | SE | 95% CI low | 95% CI high |   |   |   |   |   |   |   |   |   |
| Gavilan | 55 | 193 | -59.6789 | 11.7662 | -82.8547 | -36.5032 |   |   |   |   |   |   |   |   |   |
| Magnolia Row | 89 | 180 | -72.0211 | 11.8656 | -95.3835 | -48.6587 |   |   |   |   |   |   |   |   |   |
| Mockingbird Canyon | 36 | 320 | -62.562 | 12.2539 | -86.6618 | -38.4623 |   |   |   |   |   |   |   |   |   |
| Pachappa | 83 | 159 | -31.6443 | 10.7628 | -52.8465 | -10.4422 |   |   |   |   |   |   |   |   |   |
| Prenda | 35 | 192 | -73.3582 | 14.5791 | -102.088 | -44.6284 |   |   |   |   |   |   |   |   |   |
| Quail Run | 75 | 260 | -56.4789 | 10.5321 | -77.197 | -35.7607 |   |   |   |   |   |   |   |   |   |
| Sycamore Canyon | 38 | 287 | -33.2288 | 14.3483 | -61.457 | -5.0006 |   |   |   |   |   |   |   |   |   |
| Tequesquite | 90 | 144 | -70.926 | 12.0847 | -94.7363 | -47.1156 |   |   |   |   |   |   |   |   |   |
| Washington Grove | 66 | 213 | -19.0856 | 11.6107 | -41.9424 | 3.7713 |   |   |   |   |   |   |   |   |   |
| F. Actual mean state score by letter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No straight-line assumption. This is what the students with each letter really scored. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (25 more rows and more columns in the original file)

**Sheet: Q3 Closer match**

| Q3. Which one is the closer match to the state score? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The benchmark, overall and at every one of the nine schools. Correlation 0.82 against 0.52. The gap is far outside noise. |   |   |   |   |   |   |   |   |   |   |   |   |
| In state points: predicting the state score from the benchmark misses by about 57 points for a typical student; from the mark, about 86. |   |   |   |   |   |   |   |   |   |   |   |   |
| The benchmark is about equally good everywhere. The mark is not: it is much weaker at Magnolia Row (0.36) and Tequesquite (0.38), so the gap is widest there. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Correlation with the state score |   |   |   |   |   |   |   |   |   |   |   |   |
| Same students for both, so the two correlations are compared with the Williams t test (df = n - 3). Gap interval: Zou (2007). Holm family: nine schools. The overall row uses one line for all students. |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | n | Benchmark | 95% CI | Mark | 95% CI | Benchmark with mark | Gap | 95% CI low | 95% CI high | Williams t | p, raw | p, Holm |
| All nine schools | 3230 | 0.8215 | 0.81 to 0.83 | 0.5178 | 0.49 to 0.54 | 0.5179 | 0.3037 | 0.2798 | 0.3283 | 29.7936 | 0 | one test |
| Gavilan | 318 | 0.8077 | 0.77 to 0.84 | 0.6039 | 0.53 to 0.67 | 0.6146 | 0.2038 | 0.1412 | 0.273 | 6.946 | 0 | 0 |
| Magnolia Row | 372 | 0.8278 | 0.79 to 0.86 | 0.3596 | 0.27 to 0.45 | 0.3782 | 0.4682 | 0.3838 | 0.5579 | 13.4156 | 0 | 0 |
| Mockingbird Canyon | 403 | 0.8174 | 0.78 to 0.85 | 0.6183 | 0.55 to 0.68 | 0.6108 | 0.1991 | 0.1444 | 0.259 | 7.8179 | 0 | 0 |
| Pachappa | 347 | 0.7974 | 0.76 to 0.83 | 0.5638 | 0.49 to 0.63 | 0.5579 | 0.2336 | 0.1673 | 0.3059 | 7.549 | 0 | 0 |
| Prenda | 288 | 0.7852 | 0.74 to 0.83 | 0.5996 | 0.52 to 0.67 | 0.6309 | 0.1856 | 0.1197 | 0.2581 | 5.8742 | 0 | 0 |
| Quail Run | 426 | 0.8208 | 0.79 to 0.85 | 0.5488 | 0.48 to 0.61 | 0.553 | 0.272 | 0.2113 | 0.3381 | 10.0961 | 0 | 0 |
| Sycamore Canyon | 384 | 0.7865 | 0.75 to 0.82 | 0.6035 | 0.54 to 0.66 | 0.5785 | 0.183 | 0.1233 | 0.2474 | 6.35 | 0 | 0 |
| Tequesquite | 331 | 0.8071 | 0.77 to 0.84 | 0.3784 | 0.28 to 0.47 | 0.35 | 0.4287 | 0.3386 | 0.5244 | 10.8668 | 0 | 0 |
| Washington Grove | 361 | 0.8336 | 0.80 to 0.86 | 0.5805 | 0.51 to 0.65 | 0.5744 | 0.2531 | 0.1912 | 0.3216 | 9.2011 | 0 | 0 |
| B. Is the match equally close at all nine schools? |   |   |   |   |   |   |   |   |   |   |   |   |
| Chi-square tests, run on Fisher z values for the two correlations and on the gap itself. |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Chi-square | df | p | Result |   |   |   |   |   |   |   |   |
| Benchmark | 6.9982 | 8 | 0.5368 | No difference |   |   |   |   |   |   |   |   |
| Mark | 48.6272 | 8 | 0 | Differs |   |   |   |   |   |   |   |   |
| Gap | 52.2117 | 8 | 0 | Differs |   |   |   |   |   |   |   |   |
| C. The same comparison in state points: the typical miss |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual standard deviation around the group's own straight line. Gap = mark minus benchmark, so a positive gap favors the benchmark. Interval: paired delta method. |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | n | Benchmark: typical miss | Mark: typical miss | Gap (state points) | SE | 95% CI low | 95% CI high | 500 agrees with "met standard" | B agrees with "met standard" |   |   |   |
| All nine schools | 3230 | 57.1585 | 85.7615 | 28.6031 | 1.0675 | 26.5108 | 30.6953 | 0.8183 | 0.6783 |   |   |   |
| Gavilan | 318 | 57.4668 | 77.6902 | 20.2235 | 3.1287 | 14.0913 | 26.3557 | 0.8365 | 0.7138 |   |   |   |
| Magnolia Row | 372 | 57.2936 | 95.2939 | 38.0003 | 3.1569 | 31.8128 | 44.1879 | 0.8118 | 0.5565 |   |   |   |
| Mockingbird Canyon | 403 | 56.6789 | 77.3323 | 20.6534 | 2.5661 | 15.6237 | 25.683 | 0.8263 | 0.7221 |   |   |   |
| Pachappa | 347 | 59.1913 | 81.0109 | 21.8196 | 2.821 | 16.2904 | 27.3488 | 0.7954 | 0.6945 |   |   |   |
| Prenda | 288 | 59.9088 | 77.424 | 17.5152 | 3.1265 | 11.3873 | 23.6431 | 0.7847 | 0.7188 |   |   |   |
| Quail Run | 426 | 54.2153 | 79.3373 | 25.1219 | 2.5155 | 20.1916 | 30.0523 | 0.8146 | 0.6972 |   |   |   |
| Sycamore Canyon | 384 | 58.8855 | 76.0237 | 17.1382 | 2.7243 | 11.7985 | 22.4778 | 0.7865 | 0.7031 |   |   |   |
| Tequesquite | 331 | 56.6754 | 88.8604 | 32.185 | 3.2031 | 25.907 | 38.463 | 0.8701 | 0.6012 |   |   |   |
| Washington Grove | 361 | 52.8119 | 77.8537 | 25.0418 | 2.9678 | 19.225 | 30.8587 | 0.8393 | 0.6981 |   |   |   |
| Last two columns: share of students where being at or above the line, or below it, matches meeting or not meeting the state standard. |   |   |   |   |   |   |   |   |   |   |   |   |
| D. Is it a fair comparison? |   |   |   |   |   |   |   |   |   |   |   |   |
| Check | Benchmark | Mark | What it shows |   |   |   |   |   |   |   |   |   |
| Benchmark cut to five groups | 0.7882 | 0.5178 | A letter has only five values. Cutting the benchmark into five groups the same sizes as the five letters hardly changes the result. |   |   |   |   |   |   |   |   |   |
| Within-school only | 0.8101 | 0.538 | With school differences taken out of all three measures. Most of the mark's shortfall is between students in the same school. |   |   |   |   |   |   |   |   |   |
| Bootstrap of the gap | n/a | n/a | 2,000 resamples, seed 2026: 95% interval 0.28 to 0.33, same as Zou. |   |   |   |   |   |   |   |   |   |
| Share of variation explained | 0.6749 | 0.6866 | R-squared: benchmark alone, then benchmark plus mark (second column). |   |   |   |   |   |   |   |   |   |
| with school in the model | 0.6785 | 0.6925 | The mark still adds a little: 13 points per letter (11 to 15) among students with the same benchmark score at the same school. |   |   |   |   |   |   |   |   |   |

**Sheet: Who is counted**

| Who is counted |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Same students for all three measures: a valid benchmark score, a letter mark of A to F, and a valid state score. |   |   |   |   |   |   |   |
| From the file to the analysis |   |   |   |   |   |   |   |
| Step | Students |   |   |   |   |   |   |
| Rows in g7\_math\_sources\_2526.csv | 3469 |   |   |   |   |   |   |
| Left out, total | 239 |   |   |   |   |   |   |
| No valid benchmark (ABS, INV) | 71 |   |   |   |   |   |   |
| No letter mark (NM, P, I) | 63 |   |   |   |   |   |   |
| No valid state score (EXM, ABS, INV) | 111 |   |   |   |   |   |   |
| Used in every comparison | 3230 |   |   |   |   |   |   |
| The three reasons add to slightly more than the total because a few students are missing more than one measure. |   |   |   |   |   |   |   |
| By school and language group, students used |   |   |   |   |   |   |   |
| Group | In file | Used | Left out | Mean benchmark | Mean mark (0 to 4) | Mean state score | Percent EL (of used) |
| All nine schools | 3469 | 3230 | 239 | 487.444 | 2.4142 | 2527.03 | 0.1755 |
| Gavilan | 338 | 318 | 20 | 486.503 | 2.3585 | 2519.79 | 0.173 |
| Magnolia Row | 402 | 372 | 30 | 479.922 | 2.6129 | 2502.79 | 0.2392 |
| Mockingbird Canyon | 436 | 403 | 33 | 501.509 | 2.4665 | 2563.38 | 0.0893 |
| Pachappa | 371 | 347 | 24 | 480.81 | 2.268 | 2511.18 | 0.2392 |
| Prenda | 309 | 288 | 21 | 493.125 | 2.2708 | 2553.27 | 0.1215 |
| Quail Run | 447 | 426 | 21 | 490.58 | 2.4131 | 2535.37 | 0.1761 |
| Sycamore Canyon | 418 | 384 | 34 | 494.477 | 2.5234 | 2551.38 | 0.099 |
| Tequesquite | 355 | 331 | 24 | 472.529 | 2.4169 | 2478.77 | 0.2719 |
| Washington Grove | 393 | 361 | 32 | 484.659 | 2.338 | 2520.66 | 0.1828 |
| EO/IFEP | 2085 | 1948 | 137 | 492.233 | 2.4872 | 2542.71 |   |
| EL | 609 | 567 | 42 | 466.175 | 2.0159 | 2457.17 |   |
| RFEP | 775 | 715 | 60 | 491.263 | 2.5315 | 2539.73 |   |
| Are the students left out different? |   |   |   |   |   |   |   |
| Mean of whatever each student does have. Differences are small next to the spread between students (SD about 100 on the state test). |   |   |   |   |   |   |   |
| Measure | Used: mean | Left out: n with a score | Left out: mean | Difference | 95% CI low | 95% CI high |   |
| Benchmark | 487.444 | 168 | 490.292 | 2.848 | -2.5217 | 8.2178 |   |
| Mark (0 to 4) | 2.4142 | 176 | 2.5568 | 0.1426 | -0.0294 | 0.3146 |   |
| State score | 2527.03 | 128 | 2534.04 | 7.0056 | -12.1246 | 26.1358 |   |

**Sheet: Checks**

| Do the answers hold up if the analysis is done another way? |   |   |   |   |
|---|---|---|---|---|
| Yes for the main findings. The EL gap on the benchmark is the one to watch: it is 19 to 24 points by every direct method, but part of it could be ordinary test error (last rows). The EL gap on the mark stays near 50 or more. |   |   |   |   |
| Rows marked "Not asked" were run because the question said "everybody". |   |   |   |   |
| Check | Gap (state points) | 95% CI low | 95% CI high | What was changed |
| Benchmark: EL minus EO only at the line | -23.3841 | -31.0102 | -15.7579 | EO without IFEP as the comparison group |
| Benchmark: EL minus EO/IFEP, all students valid on this pair (n=3,289) | -23.918 | -31.3487 | -16.4873 | Adds back students missing only the other measure |
| Benchmark: Prenda minus site average, all students valid on this pair | 10.5703 | 4.0609 | 17.0797 | Adds back students missing only the other measure |
| Benchmark: Tequesquite minus site average, all students valid on this pair | -12.0636 | -19.5563 | -4.5709 | Adds back students missing only the other measure |
| Benchmark: EL gap, same school, disability and SED held equal | -19.9705 | -25.794 | -14.1471 | All in one model, parallel lines |
| Benchmark: students with disabilities minus others | -3.9143 | -10.1652 | 2.3365 | Not asked. Same school and language group |
| Benchmark: SED minus not SED | -0.2243 | -4.6465 | 4.1978 | Not asked. Same school and language group |
| Mark: EL minus EO only at the line | -72.6828 | -83.0694 | -62.2962 | EO without IFEP as the comparison group |
| Mark: EL minus EO/IFEP, all students valid on this pair (n=3,295) | -71.7011 | -81.9063 | -61.4958 | Adds back students missing only the other measure |
| Mark: Magnolia Row minus site average, all students valid on this pair | -38.4964 | -47.8123 | -29.1806 | Adds back students missing only the other measure |
| Mark: Mockingbird Canyon minus site average, all students valid on this pair | 38.5957 | 30.4248 | 46.7665 | Adds back students missing only the other measure |
| Mark: Prenda minus site average, all students valid on this pair | 37.549 | 27.9268 | 47.1713 | Adds back students missing only the other measure |
| Mark: Sycamore Canyon minus site average, all students valid on this pair | 22.2924 | 14.3089 | 30.2759 | Adds back students missing only the other measure |
| Mark: Tequesquite minus site average, all students valid on this pair | -57.6659 | -67.9915 | -47.3403 | Adds back students missing only the other measure |
| Mark: EL gap, same school, disability and SED held equal | -49.444 | -57.4844 | -41.4036 | All in one model, parallel lines |
| Mark: students with disabilities minus others | -32.1922 | -40.9373 | -23.4471 | Not asked. Same school and language group |
| Mark: SED minus not SED | -6.5958 | -12.8501 | -0.3416 | Not asked. Same school and language group |
| Benchmark: EL minus EO/IFEP, actual means, scores 490 to 509 (n=80 and 488) | -18.9047 | -33.6787 | -4.1307 | No straight-line assumption |
| Benchmark: EL gap if reliability were 0.95 | -18.1058 | n/a | n/a | What-if, reliability is assumed; not in the files |
| Benchmark: EL gap if reliability were 0.90 | -14.3597 | n/a | n/a | What-if, reliability is assumed; not in the files |
| Benchmark: EL gap if reliability were 0.85 | -10.173 | n/a | n/a | What-if, reliability is assumed; not in the files |
| Mark: EL gap if reliability were 0.80 | -60.08 | n/a | n/a | What-if, reliability is assumed; not in the files |
| Mark: EL gap if reliability were 0.60 | -51.5951 | n/a | n/a | What-if, reliability is assumed; not in the files |
| Reliability rows: any test has some error, and that error alone makes a lower-scoring group look lower at the same observed score. The file has no reliability for the benchmark. |   |   |   |   |
| If it were 0.90, about 9 of the 23 points could come from this and 14 would remain. For placement, the 23 is still what a student at 500 can be expected to show. |   |   |   |   |

**Sheet: Grading survey**

| Grading practices next to the mark gap |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Schools where tests count for more tend to have marks that go with higher state scores (correlation 0.87 across nine schools, p = 0.002; rank correlation 0.75, p = 0.019). |   |   |   |   |   |   |   |
| It fits best at the ends. The two 50% schools are lowest, and Mockingbird Canyon (90%) and Prenda (80%) are highest. Pachappa and Quail Run are also at 80% and sit within 15 points of average. |   |   |   |   |   |   |   |
| This is nine schools and what chairs reported, not audited. The 50% schools also share no retakes and a 50% minimum, so the survey cannot say which practice matters. It shows a pattern, not a cause. |   |   |   |   |   |   |   |
| School | Gap at a B (state points) | Tests and quizzes | Homework and classwork | Participation, notebook | Retakes on tests | Missing work | Chair's comment |
| Mockingbird Canyon | 38.7992 | 0.9 | 0.1 | 0 | One per unit, after tutoring | Zero, can be made up | Common unit tests across all Math 7 sections. |
| Prenda | 37.2184 | 0.8 | 0.2 | 0 | One per unit | Incomplete until done | Common unit tests. Marks run a little tough, parents have asked. |
| Sycamore Canyon | 22.1895 | 0.7 | 0.3 | 0 | One per unit | 50% minimum | Two of five teachers trying standards-based marks, converted to letters at the end. |
| Quail Run | 8.5192 | 0.8 | 0.15 | 0.05 | One per unit | Zero | Weights agreed in 2023, no change. |
| Gavilan | -0.5105 | 0.65 | 0.25 | 0.1 | One per unit | Zero | One teacher new in October, kept the same weights. |
| Washington Grove | -2.4692 | 0.7 | 0.25 | 0.05 | One per unit | Zero | (none) |
| Pachappa | -7.5028 | 0.8 | 0.15 | 0.05 | One per semester | Zero | Homework checked for accuracy on odd weeks. |
| Magnolia Row | -38.6778 | 0.5 | 0.35 | 0.15 | None | 50% minimum | Homework graded on completion. Extra credit up to 3%. |
| Tequesquite | -57.5661 | 0.5 | 0.3 | 0.2 | None | 50% minimum | Team wants to reward effort. Test weight going to 60% in 2026-27. |

**Sheet: Notes**

| Notes: what was run and what to keep in mind |   |
|---|---|
| Request | Secondary Math Placement group, notes of 9/15/2026, for the 9/29/2026 meeting. |
| Data | g7\_math\_sources\_2526.csv, pulled 9/11/2026 by J. Powell, one row per student. Not changed. Row counts by school, the three counts of missing scores, score ranges, duplicate keys and state levels were checked against the layout file and all agree. |
| To reproduce | Run math7\_three\_measures\_reproduce.py on the CSV. It prints every estimate in this workbook. Gaps from the average, intervals, p-values, Holm p-values, Williams t and readings on the Q tabs are live formulas. Estimates, standard errors and F statistics are pasted from the script. |
| Who is counted | 3,230 of 3,469 students: valid on all three measures. 239 left out. Marks P, I and NM are not scored. IFEP is reported with EO, so "English-only kids" in the request means EO and IFEP together here. EO alone gives the same answer (Checks). |
| Q1 and Q2 model | Ordinary least squares, HC3 standard errors. State score = a separate intercept and slope for each school (or language group), with the measure centered at its line: benchmark minus 500, mark minus 3. The intercept is then the expected state score of a student right at the line. |
| Two kinds of "line up" | Closeness (correlation, slope) and level (expected state score at the line). The rule depends on level, so level is the main result. |
| Comparisons | Each school against the plain average of the nine; EL and RFEP each against EO/IFEP. Overall test first. Holm within each question: nine schools is one family, two language comparisons is one family. 95% intervals are not adjusted for multiple comparisons. |
| Held-equal columns | One model with the measure, school (sum coded) and language group. "Same school" takes out which schools English learners attend. Language group held equal takes out how many English learners a school has. The main columns do not adjust, because the rule treats every student alike. |
| Q3 | Williams t for two correlations that share the state score; Zou interval for the gap; typical miss compared on the same students. |
| 15-point line | RE-07 working line on the state scale. Below it the office does not recommend changing a placement or cut score, whatever the p-value. Nothing here recommends a change either way. |
| Teachers and sections | Teacher and section IDs are not released in research files, so grouping by teacher could not be accounted for. Students who share a teacher tend to be alike, so true uncertainty is somewhat wider than shown, most of all for marks by school. The largest mark gaps are big enough that this is unlikely … |
| The state test is the yardstick | The state score is treated as the reference, not as the truth. If the state test itself understates what English learners know in math, some of the EL gap belongs to the state test. These data cannot separate the two. |
| Straight line for marks | Scoring marks 4 to 0 assumes each letter is an equal step. A curve did not fit better (p = 0.60). The benchmark has a very slight curve (p = 0.04) that moves the expected score at 500 by about one point. Actual B and C means are on the Q2 tab. Two schools depend on the method. Sycamore Canyon is … |
| Language status | Status is as of 5/1/2026, after the mark and the benchmark. Students reclassified during the winter or spring count as RFEP. |
| Test dates | Schools tested in different weeks of January. Nearly all of Tequesquite tested in the last week (1/26 to 1/29), up to two weeks after others, so date and school cannot be separated there. Any effect on its 12-point benchmark gap is unknown. |
| Who is not in the file | Students who changed schools between August and May (187), alternate-assessment students (36), Math 7 Accelerated, K-8 sites and the virtual academy. The results do not speak for them. |
| One year | One class of seventh graders, 2025-26. Tequesquite plans to raise its test weight to 60% in 2026-27, so its marks may line up differently next year. |
| Privacy | Schools are named because this goes to principals and district staff. Code them before anything goes to the Board or the public. No result is based on fewer than 11 students. |
