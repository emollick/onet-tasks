"""
line_loading_v2_3.py      Weekly Line Loading Model (LLM), version 2.3

Assigns the coming week's bottle requirement to packaging Lines 1-4 at
least cost.  Reads the weekly input workbook, writes the plan workbook.

    python line_loading_v2_3.py line_loading_inputs_2026W06.xlsx

Needs numpy, pandas, openpyxl, scipy (HiGHS).

Change history
  1.0  2019-08  C. Zhou   first release, Lines 1-3
  2.0  2022-03  C. Zhou   Line 4 added; overtime and short variables added
  2.1  2022-04  C. Zhou   EFF set to 0.65 from Jan-Mar 2022 line reports
  2.2  2023-10  C. Zhou   PM hours taken out of available time
  2.3  2024-06  C. Zhou   class penalties moved to Params sheet
"""
import os
import sys
import numpy as np
import pandas as pd
from scipy.optimize import linprog

LINES = ["L1", "L2", "L3", "L4"]


def read_inputs(path):
    x = pd.ExcelFile(path)
    par = x.parse("Params").set_index("parameter")["value"].to_dict()
    items = x.parse("Items").set_index("item")
    rates = x.parse("Rates").set_index("item")[LINES]
    cal = x.parse("Calendar").set_index("line")
    req = x.parse("Requirements").set_index("item")["total_req"]
    return par, items, rates, cal, req


def solve(par, items, rates, cal, req):
    eff = float(par["EFF"])
    otm = float(par["OT_MULT"])
    pen = {c: float(par["PEN_" + c]) for c in "ABC"}      # $ per 1,000 bottles short

    I = [i for i in req.index if req[i] > 0]
    arcs = [(i, l) for i in I for l in LINES if rates.loc[i, l] > 0]
    # line hours per 1,000 bottles
    h = {(i, l): 1000.0 / (rates.loc[i, l] * 60 * eff) for i, l in arcs}

    # columns: x[i,l] (1,000 bottles), short[i] (1,000 bottles), reg[l] (h), ot[l] (h)
    nx, ni, nl = len(arcs), len(I), len(LINES)
    n = nx + ni + 2 * nl
    S, REG, OT = nx, nx + ni, nx + ni + nl

    cost = np.zeros(n)
    bounds = [(0, None)] * n
    for k, i in enumerate(I):
        cost[S + k] = pen[items.loc[i, "class"]]
    for k, l in enumerate(LINES):
        cost[REG + k] = cal.loc[l, "cost_per_hr"]
        cost[OT + k] = cal.loc[l, "cost_per_hr"] * otm
        bounds[REG + k] = (0, cal.loc[l, "sched_hrs"] - cal.loc[l, "pm_hrs"])
        bounds[OT + k] = (0, cal.loc[l, "max_ot_hrs"])

    A = np.zeros((ni + nl, n))
    b = np.zeros(ni + nl)
    for j, (i, l) in enumerate(arcs):
        A[I.index(i), j] = 1.0                            # requirement rows
        A[ni + LINES.index(l), j] = h[i, l]               # line-hour rows
    for k, i in enumerate(I):
        A[k, S + k] = 1.0
        b[k] = req[i] / 1000.0
    for k in range(nl):
        A[ni + k, REG + k] = -1.0
        A[ni + k, OT + k] = -1.0

    sol = linprog(cost, A_eq=A, b_eq=b, bounds=bounds, method="highs")
    if not sol.success:
        raise RuntimeError("solver status: " + sol.message)
    v = sol.x

    plan = pd.DataFrame(
        [(l, i, items.loc[i, "description"], round(1000 * v[j]), round(h[i, l] * v[j], 2))
         for j, (i, l) in enumerate(arcs) if v[j] > 1e-6],
        columns=["line", "item", "description", "bottles", "hours"]).sort_values(["line", "item"])
    load = pd.DataFrame(
        [(l, round(v[REG + k], 1), round(v[OT + k], 1)) for k, l in enumerate(LINES)],
        columns=["line", "reg_hrs", "ot_hrs"])
    short = pd.DataFrame(
        [(i, items.loc[i, "description"], round(1000 * v[S + k]))
         for k, i in enumerate(I) if v[S + k] > 1e-6],
        columns=["item", "description", "bottles_short"])
    return sol.fun, plan, load, short


if __name__ == "__main__":
    src = sys.argv[1]
    cost, plan, load, short = solve(*read_inputs(src))
    out = os.path.basename(src).replace("inputs", "plan_v2_3")
    with pd.ExcelWriter(out) as w:
        plan.to_excel(w, sheet_name="Plan", index=False)
        load.to_excel(w, sheet_name="LineLoad", index=False)
        short.to_excel(w, sheet_name="Short", index=False)
    print("Objective $%.2f" % cost)
    print(load.to_string(index=False))
    print("Items short:", len(short))
    print("Plan written to", out)
