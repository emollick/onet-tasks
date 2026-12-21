"""
pooling.py  --  tables and figure for "Ordered pools for two-stage testing
                under dilution" (Duncan, Rahman, Mendez)

J. Mendez, Corlears Hook College of Health Sciences
last touched 2026-06-22 (version that went to the journal)

Run:  python pooling.py            (needs numpy, pandas, openpyxl, matplotlib)
Reads risk_scores.csv and assay_validation.xlsx from the same folder.
Writes table2.csv, table3.csv, table4.csv, plan_lambda1.csv, figure1.png

Notation follows the paper: p = risk, q = 1 - p, S[n] = chance that a pool of
n holding at least one infected specimen reads positive, lam = weight on a
missed case, M = largest pool the assay is validated for.
"""
import os
import sys

import numpy as np
import pandas as pd

M = 10
LAMBDAS = [0, 0.5, 1, 2]
BASE = 1


def load(folder="."):
    d = pd.read_csv(os.path.join(folder, "risk_scores.csv"))
    v = pd.read_excel(os.path.join(folder, "assay_validation.xlsx"),
                      sheet_name="summary", header=3, nrows=M)
    S = np.ones(M + 1)
    for n, s in zip(v["pool size n"], v["S_n used"]):
        S[int(n)] = s
    return d, S


# ---------------------------------------------------------------- cost model
def pool_tests(p, S):
    """expected number of tests used by one pool, eq (1)"""
    n = len(p)
    if n == 1:
        return 1.0
    return 1 + n * S[n] * (1 - np.prod(1 - p))


def pool_missed(p, S):
    """expected number of infected people missed by one pool, eq (2)"""
    n = len(p)
    if n == 1:
        return (1 - S[1]) * p.sum()
    return (1 - S[n] * S[1]) * p.sum()


def pool_cost(p, S, lam):
    return pool_tests(p, S) + lam * pool_missed(p, S)


def evaluate(p, sizes, S):
    """tests and missed cases for consecutive pools of the given sizes"""
    i, t, f = 0, 0.0, 0.0
    for n in sizes:
        t += pool_tests(p[i:i + n], S)
        f += pool_missed(p[i:i + n], S)
        i += n
    assert i == len(p)
    return t, f


# ------------------------------------------------------------------ Algorithm 1
def best_plan(p, S, lam):
    """
    Cheapest ordered plan.  p must be sorted, lowest risk first.

    V[i, m] = least cost of pooling specimens i, i+1, ..., N-1 when the pool
    just before i had size m.  By Theorem 2 the next pool is no larger than m.
    """
    N = len(p)
    cost = np.full((N, M + 1), np.inf)
    for i in range(N):
        for n in range(1, min(M, N - i) + 1):
            cost[i, n] = pool_cost(p[i:i + n], S, lam)
    V = np.full((N + 1, M + 1), np.inf)
    V[N, :] = 0
    pick = np.zeros((N, M + 1), dtype=int)
    for i in range(N - 1, -1, -1):
        for m in range(1, M + 1):
            for n in range(1, min(m, N - i) + 1):
                c = cost[i, n] + V[i + n, n]
                if c < V[i, m] - 1e-12:
                    V[i, m] = c
                    pick[i, m] = n
    sizes, i, m = [], 0, M
    while i < N:
        n = int(pick[i, m])
        sizes.append(n)
        i, m = i + n, n
    return V[0, M], sizes


def describe(sizes):
    """e.g. [10, 10, 5, 1] -> '10x2 5x1 1x1', lowest-risk pools first"""
    out = []
    for n in sizes:
        if out and out[-1][0] == n:
            out[-1][1] += 1
        else:
            out.append([n, 1])
    return " ".join(f"{n}x{k}" for n, k in out)


# ---------------------------------------------------------------------- tables
def table2(d):
    cuts = [0, .02, .05, .10, .20, .307, 1]
    lab = ["<=0.020", "0.021-0.050", "0.051-0.100", "0.101-0.200",
           "0.201-0.307", ">0.307"]
    b = pd.cut(d.risk_score, cuts, labels=lab)
    g = d.groupby(b, observed=False).risk_score
    return pd.DataFrame({"residents": g.size(), "mean risk": g.mean().round(3),
                         "expected infections": g.sum().round(1)})


def table3(p, S):
    flat = S.copy()
    flat[1:] = S[1]                      # "no dilution": S_n = S_1 for every n
    rows = []
    for lam in LAMBDAS:
        for name, s in (("none", flat), ("assay", S)):
            v, sizes = best_plan(p, s, lam)
            t, f = evaluate(p, sizes, s)
            rows.append([lam, name, round(t, 1), round(v, 1), describe(sizes)])
    return pd.DataFrame(rows, columns=["lambda", "dilution", "expected tests",
                                       "objective", "pool sizes"])


def table4(d, p, S):
    arrival = d.risk_score.to_numpy()    # file is in order of collection
    rows = []
    for n in (3, 4, 5, 6, 8, 10):
        N = len(p)
        sizes = [n] * (N // n) + ([N % n] if N % n else [])
        a = evaluate(arrival, sizes, S)
        o = evaluate(p, sizes, S)
        rows.append([n, round(a[0], 1), round(a[0] + BASE * a[1], 1),
                     round(o[0], 1), round(o[0] + BASE * o[1], 1)])
    return pd.DataFrame(rows, columns=[
        "pool size", "tests, arrival order", "objective, arrival order",
        "tests, risk order", "objective, risk order"])


def figure1(p, S, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    flat = S.copy()
    flat[1:] = S[1]
    fig, ax = plt.subplots(figsize=(6.2, 2.9), dpi=200)
    for s, c, ls, name in ((flat, "0.45", "--", "no dilution"),
                           (S, "#1f4e79", "-", "dilution as measured")):
        _, sizes = best_plan(p, s, BASE)
        ax.step(range(1, len(p) + 1), np.repeat(sizes, sizes), where="mid",
                color=c, ls=ls, lw=1.6, label=name)
    ax.set_xlabel("resident, lowest risk to highest")
    ax.set_ylabel("pool size")
    ax.set_ylim(0, 11)
    ax.legend(frameon=False, loc="lower left")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, metadata={"Software": None})


def main(folder="."):
    d, S = load(folder)
    p = np.sort(d.risk_score.to_numpy())
    print(f"N = {len(p)}, expected infections = {p.sum():.1f}")
    t2, t3, t4 = table2(d), table3(p, S), table4(d, p, S)
    for k, t in ((2, t2), (3, t3), (4, t4)):
        print(f"\nTable {k}\n" + t.to_string(index=(k == 2)))
        t.to_csv(os.path.join(folder, f"table{k}.csv"), index=(k == 2))
    _, sizes = best_plan(p, S, BASE)
    ids = d.sort_values("risk_score", kind="stable")
    pd.DataFrame({"specimen_id": ids.specimen_id.values, "risk_score": p,
                  "pool": np.repeat(range(1, len(sizes) + 1), sizes)}
                 ).to_csv(os.path.join(folder, "plan_lambda1.csv"), index=False)
    figure1(p, S, os.path.join(folder, "figure1.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
