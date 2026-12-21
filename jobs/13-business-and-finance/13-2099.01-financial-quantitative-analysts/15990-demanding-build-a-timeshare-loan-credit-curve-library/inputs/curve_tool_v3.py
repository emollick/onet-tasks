# curve_tool_v3.py
# Static default curves by FICO band, plus lifetime number for a pool.
# R. Kelly  2021-03   ported from the Excel macro (Curves_v2.xlsm)
#           2022-08   v3: added no-score band, 180 mo notes
#           2026-07   re-run for Q2 book, no logic changes
#
# usage: python curve_tool_v3.py loan_tape_20260731.csv pool_2026B_cutoff.csv
import sys
import numpy as np
import pandas as pd

MAXM = 180
BANDS = [(0, 1, "No score"), (1, 650, "<650"), (650, 700, "650-699"),
         (700, 750, "700-749"), (750, 999, "750+")]


def mnum(s):
    d = pd.to_datetime(s)
    return d.dt.year * 12 + d.dt.month


def band(f):
    for lo, hi, nm in BANDS:
        if lo <= f < hi:
            return nm


def main(tape_path, pool_path):
    t = pd.read_csv(tape_path)
    asof = 2026 * 12 + 7
    t["m0"] = mnum(t.ORIG_DT)
    t["mend"] = mnum(t.LIQ_DT).fillna(asof)
    t["age"] = (t.mend - t.m0).astype(int)          # months on book at exit or today
    t["band"] = t.FICO_ORIG.map(band)
    t["def"] = t.LIQ_CD == "CO"

    curves = {}
    for _, _, b in BANDS:
        x = t[t.band == b]
        surv, s = [1.0], 1.0
        for m in range(1, MAXM + 1):
            n = (x.age >= m).sum()
            d = ((x.age == m) & x["def"]).sum()
            s *= 1 - (d / n if n else 0)
            surv.append(s)
        curves[b] = surv
    c = pd.DataFrame(curves)
    c.index.name = "MOB"

    p = pd.read_csv(pool_path).merge(t[["LOAN_ID", "band", "age", "TERM_MOS"]], on="LOAN_ID")
    s0 = [c.at[a, b] for a, b in zip(p.age, p.band)]
    s1 = [c.at[min(n, MAXM), b] for n, b in zip(p.TERM_MOS, p.band)]
    p["life_pd"] = 1 - np.array(s1) / np.array(s0)
    p["exp_def"] = p.life_pd * p.CUTOFF_BAL
    return 1 - c, p


if __name__ == "__main__":
    cum, p = main(sys.argv[1], sys.argv[2])
    print((100 * cum.loc[[12, 24, 36, 48, 60, 84, 120, 180]]).round(2))
    g = p.groupby("DEV_CD")[["CUTOFF_BAL", "exp_def"]].sum()
    g.loc["Total"] = g.sum()
    g["pct"] = 100 * g.exp_def / g.CUTOFF_BAL
    print(g.round(2))
