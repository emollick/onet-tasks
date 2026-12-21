"""
removal_analysis.py
Two-pass and three-pass removal estimates, trout survey of summer 2025.
Produces Tables 1-3 and Figure 1 of Bishop, Castillo and Martinez (LFB-26-0138).

T. Castillo, Sourwood Field Institute
Version used for the submission of 11 May 2026

Usage:  python removal_analysis.py trout_catches_2025.xlsx
Needs:  numpy, pandas, openpyxl, matplotlib
"""
import sys

import numpy as np
import pandas as pd

Z = 1.96
NSIM = 1000
SEED = 20260504


def read_catches(path):
    d = pd.read_excel(path, sheet_name="catches")
    for j in (1, 2, 3):                       # age classes combined
        d[f"c{j}"] = d[f"p{j}_yoy"] + d[f"p{j}_adult"]
    return d


def two_pass(c1, c2):
    """Seber and Le Cren (1967). Returns (N, p), or (nan, nan) if c2 >= c1."""
    if c2 >= c1:
        return np.nan, np.nan
    return c1**2 / (c1 - c2), 1 - c2 / c1


def three_pass(c1, c2, c3):
    """Explicit solution of Zippin's equations for k = 3 (Seber 1982)."""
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
    den = (1 - q**k) ** 2 - k * p**2 * q ** (k - 1)
    return np.sqrt(num / den)


def table2(d):
    rows = []
    for r in d.itertuples():
        N2, p2 = two_pass(r.c1, r.c2)
        N3, p3 = three_pass(r.c1, r.c2, r.c3)
        s2, s3 = se_N(N2, p2, 2), se_N(N3, p3, 3)
        rows.append(dict(reach=r.reach,
                         N2=N2, p2=p2, se2=s2, lo2=N2 - Z * s2, hi2=N2 + Z * s2,
                         N3=N3, p3=p3, se3=s3, lo3=N3 - Z * s3, hi3=N3 + Z * s3))
    return pd.DataFrame(rows)


def table3(Ns=(20, 30, 50, 75, 100), ps=(0.3, 0.4, 0.5, 0.6, 0.7)):
    """Percentage of simulated reaches in which c2 >= c1."""
    rng = np.random.default_rng(SEED)
    out = pd.DataFrame(index=Ns, columns=ps, dtype=float)
    for N in Ns:
        for p in ps:
            c1 = rng.binomial(N, p, NSIM)
            c2 = rng.binomial(N - c1, p)
            out.loc[N, p] = 100 * np.mean(c2 >= c1)
    return out


def figure1(t2, path="figure1.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "serif"
    ok = t2.dropna(subset=["N2"])
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    ax.plot([0, 100], [0, 100], color="0.5", lw=0.8)
    ax.plot(ok.N3, ok.N2, "o", ms=5, mfc="white", mec="black")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect("equal")
    ax.set_xlabel("Three-pass estimate")
    ax.set_ylabel("Two-pass estimate")
    fig.tight_layout()
    fig.savefig(path, dpi=300)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "trout_catches_2025.xlsx"
    d = read_catches(path)
    print("\nTable 1")
    print(d[["reach", "stream", "date", "length_m", "width_m", "c1", "c2", "c3"]].to_string(index=False))
    t2 = table2(d)
    print("\nTable 2")
    print(t2.round(2).to_string(index=False))
    ok = t2.dropna(subset=["N2"])
    print("\nmean relative difference, two-pass against three-pass: %.1f%%"
          % (100 * (ok.N2 / ok.N3 - 1).mean()))
    print("median ratio of standard errors: %.1f" % (ok.se2 / ok.se3).median())
    print("two-pass interval contains three-pass estimate: %d of %d"
          % (((ok.lo2 <= ok.N3) & (ok.N3 <= ok.hi2)).sum(), len(ok)))
    print("\nTable 3")
    print(table3().round(1).to_string())
    figure1(t2)
