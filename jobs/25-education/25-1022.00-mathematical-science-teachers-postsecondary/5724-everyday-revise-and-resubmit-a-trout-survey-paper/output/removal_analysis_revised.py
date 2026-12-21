"""
removal_analysis.py
Two-pass and three-pass removal estimates, trout survey of summer 2025.
Produces Tables 1-4, Figure 1 and the figures quoted in the text of
Bishop, Castillo and Martinez (LFB-26-0138).

T. Castillo, Sourwood Field Institute
Version used for the revision of 31 August 2026

Changes since the version of 11 May 2026
  se_N        second term of the denominator is (k p)^2 q^(k-1), not k p^2 q^(k-1)
  profile_ci  95% profile likelihood intervals replace N +/- 1.96 SE
  p_fail      exact probability that c2 >= c1 replaces the simulation in Table 3
  new         SE of p, goodness of fit, age classes, density

Usage:  python removal_analysis.py trout_catches_2025.xlsx
Needs:  numpy, pandas, openpyxl, scipy, matplotlib
"""
import sys
from math import lgamma, log, log1p

import numpy as np
import pandas as pd
from scipy.stats import binom, chi2

CUT = 3.84                 # 95% point of chi-square on 1 df, as used in the paper
NS = (20, 30, 50, 75, 100)
PS = (0.3, 0.4, 0.5, 0.6, 0.7)
CV_TARGET = 0.25


def read_catches(path):
    d = pd.read_excel(path, sheet_name="catches")
    for j in (1, 2, 3):                       # age classes combined
        d[f"c{j}"] = d[f"p{j}_yoy"] + d[f"p{j}_adult"]
    return d


# ---------------------------------------------------------------- estimators
def two_pass(c1, c2):
    """Seber and Le Cren (1967), equation (2). (nan, nan) if c2 >= c1."""
    if c2 >= c1:
        return np.nan, np.nan
    return c1**2 / (c1 - c2), 1 - c2 / c1


def three_pass(c1, c2, c3):
    """Explicit solution of Zippin's equations for k = 3, equation (3)."""
    T = c1 + c2 + c3
    X = 2 * c1 + c2
    if c3 >= c1:
        return np.nan, np.nan
    root = np.sqrt(T**2 + 6 * X * T - 3 * X**2)
    N = (6 * X**2 - 3 * X * T - T**2 + T * root) / (18 * (X - T))
    return N, T / (3 * N - X)


def se_N(N, p, k):
    """Asymptotic standard error of N after k passes, equation (4)."""
    q = 1 - p
    num = N * (1 - q**k) * q**k
    den = (1 - q**k) ** 2 - (k * p) ** 2 * q ** (k - 1)
    return np.sqrt(num / den)


def se_p(N, p, k):
    """Asymptotic standard error of p after k passes, equation (5)."""
    q = 1 - p
    num = (p * q) ** 2 * (1 - q**k)
    den = N * (q * (1 - q**k) ** 2 - (k * p) ** 2 * q**k)
    return np.sqrt(num / den)


def profile_ci(catches, cut=CUT, nmax=20000):
    """Profile likelihood interval for N over the whole numbers N >= T.

    Returns (lower, upper); upper is inf when the log-likelihood levels off
    within cut/2 of its maximum. Terms free of N and p are left out.
    """
    k = len(catches)
    T = sum(catches)
    X = sum((k - i) * c for i, c in enumerate(catches, start=1))

    def loglik(N):
        p = T / (k * N - X)
        e = k * N - X - T
        return (lgamma(N + 1) - lgamma(N - T + 1) + T * log(p)
                + (e * log1p(-p) if e > 0 else 0.0))

    L = np.array([loglik(N) for N in range(T, nmax + 1)])
    limit = T * log(T / k) - T                # value as N grows without bound
    top = max(L.max(), limit)
    inside = np.flatnonzero(2 * (top - L) <= cut)
    lower = T + int(inside[0])
    upper = np.inf if 2 * (top - limit) <= cut else T + int(inside[-1])
    if np.isfinite(upper) and upper >= nmax:
        raise ValueError("increase nmax")
    return lower, upper


def chisq(catches):
    """Goodness of fit of constant p over three passes. Returns (chi2, E)."""
    N, p = three_pass(*catches)
    E = np.array([N * p * (1 - p) ** j for j in range(3)])
    return float(((np.array(catches) - E) ** 2 / E).sum()), E


# ------------------------------------------------------ probability of failure
def p_fail(N, p):
    """P(c2 >= c1) for given N and p, equation (6); a finite sum."""
    a = np.arange(N + 1)
    return float((binom.pmf(a, N, p) * binom.sf(a - 1, N - a, p)).sum())


def smallest_N(p, level=0.05, nmax=1000):
    """Smallest N from which p_fail stays below level (checked to nmax)."""
    f = np.array([p_fail(N, p) for N in range(1, nmax + 1)])
    first = int(np.argmax(f < level)) + 1
    assert (f[first - 1:] < level).all()
    return first


def N_for_cv(p, k, cv=CV_TARGET):
    """Smallest N for which SE(N)/N from equation (4) is at most cv."""
    return int(np.ceil(se_N(1.0, p, k) ** 2 / cv**2 - 1e-9))


def power_gof(N, ps, cut=CUT):
    """Exact probability that the goodness-of-fit statistic exceeds cut in a
    reach of N fish with capture probabilities ps on the three passes."""
    out = 0.0
    for a in range(1, N + 1):
        for b in range(N - a + 1):
            w = binom.pmf(a, N, ps[0]) * binom.pmf(b, N - a, ps[1])
            if w < 1e-10:
                continue
            M = N - a - b
            for c in range(min(M, a - 1) + 1):
                if b + c > 0 and chisq((a, b, c))[0] > cut:
                    out += w * binom.pmf(c, M, ps[2])
    return out


# --------------------------------------------------------------------- tables
def table2(d):
    rows = []
    for r in d.itertuples():
        c = (r.c1, r.c2, r.c3)
        N2, p2 = two_pass(*c[:2])
        N3, p3 = three_pass(*c)
        lo2, hi2 = profile_ci(c[:2])
        lo3, hi3 = profile_ci(c)
        x, E = chisq(c)
        rows.append(dict(reach=r.reach, T=sum(c),
                         N2=N2, p2=p2, se2=se_N(N2, p2, 2), lo2=lo2, hi2=hi2,
                         N3=N3, p3=p3, se3=se_N(N3, p3, 3), lo3=lo3, hi3=hi3,
                         density=100 * N3 / (r.length_m * r.width_m),
                         chi2=x, E3=E[2]))
    return pd.DataFrame(rows)


def table3():
    t = pd.DataFrame({p: [100 * p_fail(N, p) for N in NS] for p in PS}, index=NS)
    return t, {p: smallest_N(p) for p in PS}


def table4(d):
    rows = []
    for name in ("yoy", "adult", "combined"):
        c = [int(d[f"c{j}" if name == "combined" else f"p{j}_{name}"].sum())
             for j in (1, 2, 3)]
        N, p = three_pass(*c)
        rows.append(dict(cls=name, c1=c[0], c2=c[1], c3=c[2], T=sum(c),
                         N=N, seN=se_N(N, p, 3), p=p, sep=se_p(N, p, 3)))
    return pd.DataFrame(rows).set_index("cls")


def classes_by_reach(d):
    """Sum over reaches of the three-pass estimates for each class."""
    return {a: sum(three_pass(*(getattr(r, f"p{j}_{a}") for j in (1, 2, 3)))[0]
                   for r in d.itertuples()) for a in ("yoy", "adult")}


# --------------------------------------------------------------------- figure
def figure1(t2, path="figure1.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 9,
                         "font.serif": ["Times New Roman", "Liberation Serif",
                                        "DejaVu Serif"]})
    mm = 1 / 25.4
    X0, X1, Y0, Y1 = 25, 110, 18, 220
    fig, (ax, lo) = plt.subplots(
        2, 1, sharex=True, figsize=(175 * mm, 145 * mm),
        gridspec_kw=dict(height_ratios=[10, 1.3], hspace=0.04))
    ax.plot([X0, X1], [X0, X1], color="0.6", lw=0.9, zorder=1)
    bar = dict(color="0.3", lw=0.8, zorder=2)
    arrow = dict(arrowstyle="-|>", color="0.3", lw=0.8, shrinkA=0, shrinkB=0,
                 mutation_scale=8)
    row = {"R08": 1, "R12": 0}                # rows of the lower strip
    for r in t2.itertuples():
        ok = np.isfinite(r.N2)
        a, y = (ax, r.N2) if ok else (lo, row[r.reach])
        if r.hi3 > X1:                        # three-pass interval
            a.plot([r.lo3, X1 - 2], [y, y], ls="-", **bar)
            a.annotate("", (X1, y), (X1 - 3, y), arrowprops=arrow)
        else:
            a.plot([r.lo3, r.hi3], [y, y], ls="-", **bar)
        ls = "-" if ok else (0, (4, 2))
        if r.hi2 > Y1:                        # two-pass interval
            ax.plot([r.N3, r.N3], [r.lo2, Y1 - 5], ls=ls, **bar)
            ax.annotate("", (r.N3, Y1), (r.N3, Y1 - 6), arrowprops=arrow)
            right = r.reach == "R16"          # keep R16 and R08 apart
            ax.annotate(r.reach, (r.N3, Y1), (1 if right else 0, 2),
                        textcoords="offset points", fontsize=8,
                        ha="right" if right else
                        "left" if r.reach == "R08" else "center")
        else:
            ax.plot([r.N3, r.N3], [r.lo2, r.hi2], ls=ls, **bar)
        if ok:
            ax.plot(r.N3, r.N2, "o", ms=4.8, mfc="white", mec="black", mew=0.9,
                    zorder=3)
        else:
            lo.plot(r.N3, y, "^", ms=6, mfc="black", mec="black", zorder=3)
    t = t2.set_index("reach")
    for name, dx, dy, ha in (("R09", 4, 8, "left"), ("R17", -5, -8, "right")):
        ax.annotate(name, (t.N3[name], t.N2[name]), (dx, dy),
                    textcoords="offset points", fontsize=8, ha=ha, zorder=4)
    ax.set_xlim(X0, X1)
    ax.set_ylim(Y0, Y1)
    ax.set_yticks(range(25, 201, 25))
    ax.set_ylabel("Two-pass estimate (trout per reach)")
    ax.tick_params(axis="x", length=0)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    lo.set_ylim(-0.7, 1.7)
    lo.set_yticks([1, 0], ["R08", "R12"])
    lo.tick_params(axis="y", length=0)
    lo.text(X0 + 1, 0.5, "No two-pass\nestimate", fontsize=8, va="center")
    lo.axhline(1.7, color="0.6", lw=0.8)
    lo.spines[["top", "right"]].set_visible(False)
    lo.set_xlabel("Three-pass estimate (trout per reach)")
    fig.subplots_adjust(left=0.085, right=0.985, top=0.965, bottom=0.085)
    fig.savefig(path, dpi=600)
    plt.close(fig)


# ------------------------------------------------------- figures in the text
def summary(d, t2):
    ok = t2.dropna(subset=["N2"])
    rel = 100 * (ok.N2 / ok.N3 - 1)
    cv2, cv3 = 100 * ok.se2 / ok.N2, 100 * t2.se3 / t2.N3

    def names(mask, t):
        return " ".join(t.reach[mask])

    s = {}
    s["reaches with a two-pass estimate"] = len(ok)
    s["relative difference: mean"] = rel.mean()
    s["  min, max"] = (rel.min(), rel.max())
    s["  mean absolute"] = rel.abs().mean()
    s["  max absolute where p3 >= 0.60 (2 d.p.)"] = rel.abs()[ok.p3.round(2) >= 0.6].max()
    s["  reaches with p3 >= 0.60 (2 d.p.)"] = names(t2.p3.round(2) >= 0.6, t2)
    s["two-pass estimate below three-pass catch"] = names(ok.N2 < ok["T"], ok)
    s["SE ratio: median"] = (ok.se2 / ok.se3).median()
    s["  two-pass SE the smaller"] = names(ok.se2 < ok.se3, ok)
    s["CV two passes: median"] = cv2.median()
    s["  two passes above target"] = names(cv2 > 25, ok)
    s["CV three passes: median of 18"] = cv3.median()
    s["  median of the same 16"] = cv3[ok.index].median()
    s["  three passes above target"] = names(cv3 > 25, t2)
    s["two-pass interval contains three-pass estimate"] = int(((ok.lo2 <= ok.N3) & (ok.N3 <= ok.hi2)).sum())
    s["two-pass upper limit > twice the estimate"] = names(ok.hi2 > 2 * ok.N2, ok)
    s["three-pass upper limit > twice the estimate"] = names(t2.hi3 > 2 * t2.N3, t2)
    s["density: min, median, max"] = (t2.density.min(), t2.density.median(), t2.density.max())
    s["chi-square: sum, P on 18 df"] = (t2.chi2.sum(), chi2.sf(t2.chi2.sum(), len(t2)))
    s["  above 3.84"] = names(t2.chi2 > 3.84, t2)
    s["  expected third catch below 5"] = names(t2.E3 < 5, t2)
    f = [p_fail(round(r.N3), r.p3) for r in t2.itertuples()]
    s["failure > 5% at the three-pass estimates"] = names(np.array(f) > 0.05, t2)
    s["N for CV <= 25%, two passes"] = [N_for_cv(p, 2) for p in PS]
    s["N for CV <= 25%, three passes"] = [N_for_cv(p, 3) for p in PS]
    s["sum of three-pass estimates"] = t2.N3.sum()
    s["  classes separately, by reach"] = classes_by_reach(d)
    return s


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "trout_catches_2025.xlsx"
    pd.set_option("display.width", 200, "display.max_columns", 30)
    d = read_catches(path)
    print("\nTable 1")
    print(d[["reach", "stream", "date", "length_m", "width_m", "c1", "c2", "c3"]].to_string(index=False))
    t2 = table2(d)
    print("\nTable 2")
    print(t2.round(2).to_string(index=False))
    t3, nmin = table3()
    print("\nTable 3: percentage of reaches with c2 >= c1, exact")
    print(t3.round(1).to_string())
    print("smallest N with failure below 5%:", nmin)
    print("\nTable 4")
    print(table4(d).round(3).to_string())
    print("\nFigures quoted in the text")
    for key, v in summary(d, t2).items():
        print(f"  {key}: {v}")
    print("\nPower of the goodness-of-fit test at 5%, 50 fish")
    for ps in ((0.6, 0.6, 0.6), (0.6, 0.4, 0.4), (0.6, 0.5, 0.4)):
        Ex = [50 * ps[0], 50 * (1 - ps[0]) * ps[1], 50 * (1 - ps[0]) * (1 - ps[1]) * ps[2]]
        print(f"  {ps}: {100 * power_gof(50, ps):.1f}%;"
              f" N fitted to expected catches {100 * (three_pass(*Ex)[0] / 50 - 1):+.1f}%")
    figure1(t2)
