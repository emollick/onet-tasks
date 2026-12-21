# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## dcc\_blend\_planner.py

[Open the file](output/dcc_blend_planner.py) · Python code, 53 KB

```
#!/usr/bin/env python3
"""
Deep Creek Clay Company: eight-week blend, campaign and haulage planning model.

Reads the planning workbook, solves the base case and every case listed on the
"Case ..." sheets as a mixed-integer linear program, checks each plan with
separate code, and writes a results workbook.

    python dcc_blend_planner.py DCC_planning_data_2026-11-02.xlsx
    python dcc_blend_planner.py DATA.xlsx -o RESULTS.xlsx

Needs Python 3.10 or later, and:   pip install ortools openpyxl
(The solver is SCIP, which comes inside the ortools package. No licence needed.)

Equation numbers in the comments and in the constraint names, e.g. "eq08", are
those of the formulation document (Deep Creek Clay blend planning model,
formulation, project 26-114).

Exit codes: 0  every case solved and checked
            1  the workbook could not be read, or has an error in it
            2  at least one case has no solution, or none was found in time
            3  a plan was written but failed a check or missed the required gap
"""
import argparse
import datetime as dt
import math
import os
import re
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass, field

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from ortools.linear_solver import pywraplp

# ---- Solver settings (these are settings, not client data) -------------------
TARGET_GAP = 0.000001    # relative gap at which the solver stops (0.0001%)
REQUIRED_GAP = 0.0001    # largest gap accepted without a warning (0.01%, MS-03)
TIME_LIMIT_S = 270       # per case, so that two cases finish within 10 minutes
DIAGNOSE_LIMIT_S = 60    # for finding out why a case has no solution
CHECK_TOL = 0.001        # violations up to this size are solver rounding


class DataError(Exception):
    """Something in the client workbook is missing or contradictory."""


# ==============================================================================
# 1. Reading the client workbook
# ==============================================================================
@dataclass
class Case:
    code: str
    title: str
    haul_limit: dict                  # (crude, week) -> wet t


@dataclass
class Data:
    path: str
    crudes: dict = field(default_factory=dict)    # code  -> dict of properties
    grades: dict = field(default_factory=dict)    # grade -> dict of properties
    plant: dict = field(default_factory=dict)
    weeks: list = field(default_factory=list)     # 1 .. n
    monday: dict = field(default_factory=dict)    # week -> date
    line_hours: dict = field(default_factory=dict)
    fleet: dict = field(default_factory=dict)
    week_note: dict = field(default_factory=dict)
    orders: list = field(default_factory=list)    # firm orders, with due week
    cases: list = field(default_factory=list)
    notices: list = field(default_factory=list)


# Columns are found by how the heading starts, because some headings contain a
# date that changes every week ("Pad stock Sun 1 Nov, wet t").
# name: (start of heading, kind)     kind: t text, n number, b number or blank,
#                                          d date, r remark (may be blank)
CRUDE_COLS = {
    "name": ("Pit", "t"), "bright": ("GE brightness", "n"),
    "fines": ("Fines", "n"), "visc": ("Brookfield viscosity", "n"),
    "recovery": ("Wash recovery", "n"), "moist_pct": ("Moisture", "n"),
    "stock0": ("Pad stock", "n"), "stock_end": ("Minimum pad stock", "n"),
    "haul_max": ("Haul limit", "n"), "cost": ("Mining + haul cost", "n")}
GRADE_COLS = {
    "name": ("Description", "t"), "bright_min": ("Brightness, min", "b"),
    "fines_min": ("Fines, min", "b"), "fines_max": ("Fines, max", "b"),
    "visc_max": ("Viscosity, max", "b"), "leach_max": ("Leach limit", "n"),
    "rate": ("Plant rate", "n"), "proc_cost": ("Processing cost", "n"),
    "silo0": ("Silo stock", "n"), "silo_cap": ("Silo capacity", "n"),
    "silo_end": ("Minimum silo stock", "n"),
    "silo_cost": ("Silo holding cost", "n"), "late_cost": ("Late charge", "n")}
CAL_COLS = {"monday": ("Monday", "d"), "hours": ("Line hours", "n"),
            "fleet": ("Truck fleet limit", "n"), "note": ("Remark", "r")}
ORDER_COLS = {"customer": ("Customer", "t"), "grade": ("Grade", "t"),
              "ship_by": ("Ship by", "d"), "tons": ("Tons", "n"),
              "status": ("Status", "t"), "mode": ("Mode", "r")}
CASE_COLS = {"crude": ("Crude", "t"), "week": ("Week", "n"),
             "monday": ("Monday", "d"), "limit": ("Haul limit", "n")}
# name: (item on the Plant sheet, unit expected there)
PLANT_ITEMS = {
    "hoppers": ("Crude hoppers on the blunger", "crudes per campaign"),
    "share_min_pct": ("Smallest share of a crude in a blend", "% of dry feed"),
    "wash_hours": ("Wash-down at the start of a campaign", "hours"),
    "wash_cost": ("Wash-down cost", "$ per campaign"),
    "camp_min": ("Smallest campaign", "product t"),
    "pad_cap": ("Pad capacity", "wet t"),
    "pad_cost": ("Pad holding cost", "$ per wet t per week"),
    "leach_cost": ("Leach chemical (sodium hydrosulfite)", "$ per lb"),
    "width1": ("Leach, first step: width", "lb per product t"),
    "gain1": ("Leach, first step: brightness gain", "points per lb per t"),
    "width2": ("Leach, second step: width", "lb per product t"),
    "gain2": ("Leach, second step: brightness gain", "points per lb per t")}


def read_table(book, sheet, key_heading, columns):
    """Return (list of row dicts, title). A row counts as data if at least
    three cells are filled; the notes under a table have only one."""
    if sheet not in book.sheetnames:
        raise DataError(f'Sheet "{sheet}" is missing.')
    ws = book[sheet]
    rows = list(ws.iter_rows(values_only=True))
    title = str(rows[0][0] or sheet) if rows else sheet
    top = next((k for k, r in enumerate(rows)
                if str(r[0] or "").strip().lower() == key_heading.lower()), None)
    if top is None:
        raise DataError(f'Sheet "{sheet}": no heading "{key_heading}" in column A.')
    heads = [" ".join(str(h or "").split()).lower() for h in rows[top]]
    where = {}
    for name, (start, _) in columns.items():
        hits = [c for c, h in enumerate(heads) if c and h.startswith(start.lower())]
        if len(hits) != 1:
            raise DataError(f'Sheet "{sheet}": expected one column starting with '
                            f'"{start}", found {len(hits)}.')
        where[name] = hits[0]
    out, seen = [], set()
    for k, r in enumerate(rows[top + 1:], start=top + 2):
        if sum(v not in (None, "") for v in r) < 3:
            continue
        key = str(r[0]).strip() if r[0] not in (None, "") else ""
        if not key:
            raise DataError(f'Sheet "{sheet}", row {k}: column A is empty.')
        rec = {"key": key, "row": k}
        for name, (start, kind) in columns.items():
            rec[name] = convert(r[where[name]], kind, f'Sheet "{sheet}", row {k}, "{start}"')
        out.append(rec)
        if sheet in ("Crudes", "Grades", "Calendar", "Orders") and key in seen:
            raise DataError(f'Sheet "{sheet}", row {k}: {key} is listed twice.')
        seen.add(key)
    return out, title


def convert(v, kind, place):
    blank = v is None or (isinstance(v, str) and not v.strip())
    if kind in "rb" and blank:
        return None if kind == "b" else ""
    if blank:
        raise DataError(f"{place}: the cell is empty.")
    if kind in "tr":
        return str(v).strip()
    if kind == "d":
        if isinstance(v, dt.datetime):
            return v.date()
        if isinstance(v, dt.date):
            return v
        raise DataError(f'{place}: "{v}" is not a date.')
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        raise DataError(f'{place}: "{v}" is not a number.')
    if v < 0:
        raise DataError(f"{place}: {v} is negative.")
    return float(v)


def read_workbook(path):
    try:
        book = openpyxl.load_workbook(path, data_only=True)
    except Exception as exc:
        raise DataError(f"Cannot open {path}: {exc}")
    data = Data(path)

    # Crudes and Grades
    for r in read_table(book, "Crudes", "Code", CRUDE_COLS)[0]:
        if not 0 < r["recovery"] <= 1:
            raise DataError(f'Crudes, {r["key"]}: recovery must be above 0 and at most 1.')
        if not r["moist_pct"] < 100:
            raise DataError(f'Crudes, {r["key"]}: moisture must be below 100%.')
        if r["visc"] <= 0:
            raise DataError(f'Crudes, {r["key"]}: viscosity must be above 0.')
        data.crudes[r["key"]] = r
    for r in read_table(book, "Grades", "Grade", GRADE_COLS)[0]:
        if r["rate"] <= 0:
            raise DataError(f'Grades, {r["key"]}: plant rate must be above 0.')
        if r["visc_max"] is not None and r["visc_max"] <= 0:
            raise DataError(f'Grades, {r["key"]}: viscosity limit must be above 0.')
        data.grades[r["key"]] = r
    if not data.crudes or not data.grades:
        raise DataError("The Crudes or the Grades sheet has no rows.")

    # Plant
    items = {}
    for r in read_table(book, "Plant", "Item", {"unit": ("Unit", "t"), "value": ("Value", "n")})[0]:
        items[r["key"].lower()] = r
    for name, (item, unit) in PLANT_ITEMS.items():
        r = items.get(item.lower())
        if r is None:
            raise DataError(f'Plant: item "{item}" is missing.')
        if r["unit"].lower() != unit.lower():
            raise DataError(f'Plant, "{item}": unit is "{r["unit"]}", the program expects "{unit}".')
        data.plant[name] = r["value"]
    if data.plant["gain2"] > data.plant["gain1"]:
        raise DataError("Plant: the second leach step gains more per lb than the first. "
                        "The linear form (eq09, eq13) is not valid then.")

    # Calendar
    cal = read_table(book, "Calendar", "Week", CAL_COLS)[0]
    for n, r in enumerate(cal, start=1):
        if r["key"] not in (str(n), f"{n}.0"):
            raise DataError(f'Calendar, row {r["row"]}: week {n} expected, found {r["key"]}.')
        if r["monday"].weekday() != 0:
            raise DataError(f'Calendar, week {n}: {r["monday"]} is not a Monday.')
        if n > 1 and (r["monday"] - cal[n - 2]["monday"]).days != 7:
            raise DataError(f"Calendar, week {n}: Monday is not 7 days after week {n - 1}.")
        data.weeks.append(n)
        data.monday[n], data.line_hours[n] = r["monday"], r["hours"]
        data.fleet[n], data.week_note[n] = r["fleet"], r["note"]
    if not data.weeks:
        raise DataError("The Calendar sheet has no weeks.")
    start, n_weeks = data.monday[1], len(data.weeks)

    # Orders
    cancelled = 0
    for r in read_table(book, "Orders", "Order", ORDER_COLS)[0]:
        status = r["status"].upper()
        if status == "CANC":
            cancelled += 1
            continue
        if status != "FIRM":
            raise DataError(f'Orders, {r["key"]}: status "{r["status"]}" is neither FIRM nor CANC.')
        if r["grade"] not in data.grades:
            raise DataError(f'Orders, {r["key"]}: grade {r["grade"]} is not on the Grades sheet.')
        r["due"] = (r["ship_by"] - start).days // 7 + 1
        if r["due"] < 1:
            data.notices.append(f'{r["key"]} was due {r["ship_by"]}, before the first week. It is '
                                "treated as due in week 1.")
            r["due"] = 1
        if r["due"] > n_weeks:
            data.notices.append(f'{r["key"]} is due {r["ship_by"]}, after the last week. Left out.')
            continue
        data.orders.append(r)
    if cancelled:
        data.notices.append(f"{cancelled} cancelled order(s) (CANC) left out.")

    # Cases. The base case has the haul limits of the Crudes sheet in every week.
    base = {(i, t): c["haul_max"] for i, c in data.crudes.items() for t in data.weeks}
    data.cases.append(Case("BASE", "Base case", base))
    week_of = {m: t for t, m in data.monday.items()}
    for sheet in (s for s in book.sheetnames if re.match(r"case\b", s.strip(), re.I)):
        rows, title = read_table(book, sheet, "Case", CASE_COLS)
        if not rows:
            data.notices.append(f'Sheet "{sheet}" has no rows; no case is solved for it.')
        for r in rows:
            place = f'Sheet "{sheet}", row {r["row"]}'
            if r["crude"] not in data.crudes:
                raise DataError(f'{place}: crude {r["crude"]} is not on the Crudes sheet.')
            t = week_of.get(r["monday"])
            if t is None:
                data.notices.append(f'{place}: Monday {r["monday"]} is outside the horizon. Left out.')
            elif t != r["week"]:
                raise DataError(f'{place}: week {r["week"]:g} does not match Monday {r["monday"]}, '
                                f"which is week {t} on the Calendar sheet.")
            case = next((c for c in data.cases if c.code == r["key"]), None)
            if case is None:
                case = Case(r["key"], title, dict(base))
                data.cases.append(case)
            if t is not None:
                case.haul_limit[r["crude"], t] = r["limit"]
    return data


# ==============================================================================
# 2. The optimization model (formulation document, section 3)
# ==============================================================================
@dataclass
class Plan:
    """What the plant has to do, and nothing else. Everything in the report and
    in the checks is recalculated from these numbers."""
    campaigns: list        # dicts: week, grade, feed {crude: wet t}, leach (lb/t)
    haul: dict             # (crude, week) -> wet t
    ship: dict             # (order number, week) -> t


@dataclass
class Solution:
    case: Case
    status: str            # "ok", "infeasible", "timeout"
    plan: Plan = None
    objective: float = None
    bound: float = None
    gap: float = None
    seconds: float = 0.0
    size: dict = None
    nodes: int = 0
    shortfalls: list = None
    solver: str = ""


def solve_case(data, case, gap=TARGET_GAP, time_limit=TIME_LIMIT_S, elastic=False):
    """Build and solve the model for one case.

    elastic=True is used only after a case proved to have no solution. It lets
    the plan miss the stock limits and the last shipping week at a penalty, so
    that the program can say which of them cannot be met."""
    I, G, T = data.crudes, data.grades, data.weeks
    pl, n, K = data.plant, data.weeks[-1], (1, 2)
    width = {1: pl["width1"], 2: pl["width2"]}
    gain = {1: pl["gain1"], 2: pl["gain2"]}
    alpha = pl["share_min_pct"] / 100

    # Derived data
    demand = Counter()                                         # d_gt
    for o in data.orders:
        demand[o["grade"], o["due"]] += o["tons"]
    dry = {i: 1 / c["recovery"] for i, c in I.items()}         # dry feed per product t
    wet = {i: dry[i] / (1 - c["moist_pct"] / 100) for i, c in I.items()}

    # Big-M values
    p_max, x_max, f_max = {}, {}, {}
    for g, q in G.items():
        for t in T:
            due_so_far = sum(demand[g, u] for u in T if u <= t)
            p_max[g, t] = max(0.0, min(q["rate"] * (data.line_hours[t] - pl["wash_hours"]),
                                       q["silo_cap"] - q["silo0"] + due_so_far))
            f_max[g, t] = p_max[g, t] * max(dry.values())
            for i, c in I.items():
                on_pad = c["stock0"] + sum(case.haul_limit[i, u] for u in T if u < t)
                x_max[i, g, t] = min(p_max[g, t], on_pad / wet[i])
    if elastic:     # stock limits may be broken then, so only line hours bound a campaign
        for g, t in p_max:
            p_max[g, t] = max(0.0, G[g]["rate"] * (data.line_hours[t] - pl["wash_hours"]))
            f_max[g, t] = p_max[g, t] * max(dry.values())
            for i in I:
                x_max[i, g, t] = p_max[g, t]

    s = pywraplp.Solver.CreateSolver("SCIP")
    if s is None:
        raise RuntimeError("SCIP is not available in this ortools installation.")
    inf, total = s.infinity(), s.Sum
    GT = [(g, t) for g in G for t in T]
    IT = [(i, t) for i in I for t in T]
    IGT = [(i, g, t) for i in I for g in G for t in T]

    # Variables, eq26 and eq27 (haul limit eq15 is the bound on H)
    X = {k: s.NumVar(0, inf, f"X{k}") for k in IGT}
    P = {k: s.NumVar(0, inf, f"P{k}") for k in GT}
    L = {(k, g, t): s.NumVar(0, inf, f"L{k, g, t}") for k in K for g, t in GT}
    D = {k: s.NumVar(0, inf, f"D{k}") for k in GT}
    Q = {k: s.NumVar(0, inf, f"Q{k}") for k in GT}
    B = {k: s.NumVar(0, inf, f"B{k}") for k in GT}
    H = {k: s.NumVar(0, case.haul_limit[k], f"H{k}") for k in IT}          # eq15
    S = {k: s.NumVar(0, inf, f"S{k}") for k in IT}
    Y = {k: s.BoolVar(f"Y{k}") for k in GT}
    Z = {k: s.BoolVar(f"Z{k}") for k in IGT}

    miss = {}                                  # only used when elastic
    def slack(what, unit):
        if not elastic:
            return 0
        miss[what, unit] = s.NumVar(0, inf, "miss")
        return miss[what, unit]

    for t in T:
        # eq03: wash-downs and running time fit in the line hours
        s.Add(total([pl["wash_hours"] * Y[g, t] + P[g, t] * (1 / G[g]["rate"]) for g in G])
              <= data.line_hours[t], f"eq03_{t}")
        # eq16: truck fleet
        s.Add(total([H[i, t] for i in I]) <= data.fleet[t], f"eq16_{t}")
        # eq19: pad capacity at week end
        s.Add(total([S[i, t] for i in I]) <= pl["pad_cap"]
              + slack(f"pad over capacity, end of week {t}", "wet t"), f"eq19_{t}")

    for g, t in GT:
        q, at = G[g], f"{g}_{t}"
        # eq02: product is the sum of the washed crudes
        s.Add(P[g, t] == total([X[i, g, t] for i in I]), f"eq02_{at}")
        # eq04, eq05: smallest campaign; no product without a campaign
        s.Add(P[g, t] >= pl["camp_min"] * Y[g, t], f"eq04_{at}")
        s.Add(P[g, t] <= p_max[g, t] * Y[g, t], f"eq05_{at}")
        # eq06: hoppers
        s.Add(total([Z[i, g, t] for i in I]) <= pl["hoppers"] * Y[g, t], f"eq06_{at}")
        feed = total([dry[i] * X[i, g, t] for i in I])
        for i in I:
            # eq07, eq08: a crude is left out or has at least the smallest share
            s.Add(X[i, g, t] <= x_max[i, g, t] * Z[i, g, t], f"eq07_{i}_{at}")
            s.Add(dry[i] * X[i, g, t] >= alpha * feed - alpha * f_max[g, t] * (1 - Z[i, g, t]),
                  f"eq08_{i}_{at}")
        # eq09: brightness, with the gain from leaching
        if q["bright_min"] is not None:
            s.Add(total([(I[i]["bright"] - q["bright_min"]) * X[i, g, t] for i in I])
                  + total([gain[k] * L[k, g, t] for k in K]) >= 0, f"eq09_{at}")
        # eq10, eq11: fines
        if q["fines_min"] is not None:
            s.Add(total([(I[i]["fines"] - q["fines_min"]) * X[i, g, t] for i in I]) >= 0, f"eq10_{at}")
        if q["fines_max"] is not None:
            s.Add(total([(I[i]["fines"] - q["fines_max"]) * X[i, g, t] for i in I]) <= 0, f"eq11_{at}")
        # eq12: viscosity; the logarithm of viscosity averages by weight
        if q["visc_max"] is not None:
            s.Add(total([math.log(I[i]["visc"] / q["visc_max"]) * X[i, g, t] for i in I]) <= 0,
                  f"eq12_{at}")
        # eq13, eq14: width of the leach steps; leach limit of the grade
        for k in K:
            s.Add(L[k, g, t] <= width[k] * P[g, t], f"eq13_{k}_{at}")
        s.Add(total([L[k, g, t] for k in K]) <= q["leach_max"] * P[g, t], f"eq14_{at}")
        # eq21, eq22: silo balance and capacity
        before = Q[g, t - 1] if t > 1 else q["silo0"]
        s.Add(Q[g, t] == before + P[g, t] - D[g, t], f"eq21_{at}")
        s.Add(Q[g, t] <= q["silo_cap"] + slack(f"{g} silo over capacity, end of week {t}", "t"),
              f"eq22_{at}")
        # eq24: late tons. B >= 0 also prevents early shipment.
        late_before = B[g, t - 1] if t > 1 else 0
        s.Add(B[g, t] == late_before + demand[g, t] - D[g, t], f"eq24_{at}")

    for i, t in IT:
        used = total([wet[i] * X[i, g, t] for g in G])
        before = S[i, t - 1] if t > 1 else I[i]["stock0"]
        s.Add(used <= before, f"eq17_{i}_{t}")                 # eq17: drained crude only
        s.Add(S[i, t] == before + H[i, t] - used, f"eq18_{i}_{t}")     # eq18: pad balance
    for i in I:                                                # eq20: last week, pad
        s.Add(S[i, n] >= I[i]["stock_end"]
              - slack(f"{i} below minimum pad stock, end of week {n}", "wet t"), f"eq20_{i}")
    for g in G:
        s.Add(Q[g, n] >= G[g]["silo_end"]                      # eq23: last week, silo
              - slack(f"{g} below minimum silo stock, end of week {n}", "t"), f"eq23_{g}")
        s.Add(B[g, n] <= slack(f"{g} orders not shipped by the end of week {n}", "t"),
              f"eq25_{g}")                                     # eq25: everything shipped

    # eq01: total cost
    if elastic:
        s.Minimize(total(list(miss.values())))
    else:
        s.Minimize(total([I[i]["cost"] * H[i, t] + pl["pad_cost"] * S[i, t] for i, t in IT])
                   + total([G[g]["proc_cost"] * P[g, t] + pl["wash_cost"] * Y[g, t]
                            + G[g]["silo_cost"] * Q[g, t] + G[g]["late_cost"] * B[g, t]
                            for g, t in GT])
                   + total([pl["leach_cost"] * L[k] for k in L]))

    s.SetSolverSpecificParametersAsString("numerics/feastol = 1e-08\n")
    par = pywraplp.MPSolverParameters()
    par.SetDoubleParam(par.RELATIVE_MIP_GAP, gap)
    s.SetTimeLimit(int(time_limit * 1000))
    clock = time.time()
    code = s.Solve(par)
    sol = Solution(case, "ok", seconds=time.time() - clock, solver=s.SolverVersion())
    sol.size = {"variables": s.NumVariables(), "binary": len(Y) + len(Z),
                "constraints": s.NumConstraints()}
    if code == pywraplp.Solver.INFEASIBLE:
        sol.status = "infeasible"
        return sol
    if code not in (pywraplp.Solver.OPTIMAL, pywraplp.Solver.FEASIBLE):
        sol.status = "timeout"
        return sol
    if elastic:
        sol.shortfalls = [(what, unit, v.solution_value()) for (what, unit), v in miss.items()
                          if v.solution_value() > 0.5]
        return sol
    sol.nodes = s.nodes()
    sol.objective, sol.bound = s.Objective().Value(), s.Objective().BestBound()
    sol.gap = max(0.0, sol.objective - sol.bound) / abs(sol.objective) if sol.objective else 0.0

    # Turn the variables into a plan
    campaigns = []
    for t in T:
        for g in G:
            if Y[g, t].solution_value() > 0.5:
                product = P[g, t].solution_value()
                campaigns.append({
                    "week": t, "grade": g,
                    "feed": {i: wet[i] * X[i, g, t].solution_value()
                             for i in I if Z[i, g, t].solution_value() > 0.5},
                    "leach": max(0.0, sum(L[k, g, t].solution_value() for k in K) / product)})
                if campaigns[-1]["leach"] < 1e-6:
                    campaigns[-1]["leach"] = 0.0
    haul = {k: (v.solution_value() if v.solution_value() > 1e-6 else 0.0) for k, v in H.items()}
    shipped = {k: v.solution_value() for k, v in D.items()}
    sol.plan = Plan(campaigns, haul, allocate_shipments(data, shipped))
    return sol


def allocate_shipments(data, shipped):
    """The model ships tons of a grade. Share them out over the orders, oldest
    ship-by date first. The late charge is per grade, so this costs nothing."""
    ship, left = {}, {o["key"]: o["tons"] for o in data.orders}
    for g in data.grades:
        book = sorted((o for o in data.orders if o["grade"] == g),
                      key=lambda o: (o["due"], o["ship_by"], o["key"]))
        for t in data.weeks:
            tons = shipped[g, t]
            for o in book:
                take = min(tons, left[o["key"]])
                if o["due"] <= t and take > 1e-6:
                    ship[o["key"], t] = take
                    left[o["key"]] -= take
                    tons -= take
    return ship


# ==============================================================================
# 3. Recalculation and checks. This part does not use the model above: it starts
#    from the plan (wet tons fed, leach rate, wet tons hauled, orders shipped)
#    and applies the client's rules in the form in which the client states them.
# ==============================================================================
def recalculate(data, plan):
    """Follow the plan through the weeks and return everything that results."""
    I, G, T, pl = data.crudes, data.grades, data.weeks, data.plant
    r = {"camp": [], "cost": Counter(), "pad": {}, "fed": Counter(), "silo": {}, "made": Counter(),
         "shipped": Counter(), "late": Counter(), "hours": Counter(), "order_late": defaultdict(float)}
    for c in plan.campaigns:
        g, t = c["grade"], c["week"]
        dry = {i: w * (100 - I[i]["moist_pct"]) / 100 for i, w in c["feed"].items()}
        washed = {i: d * I[i]["recovery"] for i, d in dry.items()}
        product, rate = sum(washed.values()), c["leach"]
        # leach response as the laboratory states it: first step, second step, nothing above
        gained = (pl["gain1"] * min(rate, pl["width1"])
                  + pl["gain2"] * min(max(rate - pl["width1"], 0), pl["width2"]))
        viscosity = 1.0                        # weighted geometric mean
        for i, w in washed.items():
            viscosity *= I[i]["visc"] ** (w / product)
        run = product / G[g]["rate"]
        r["camp"].append({
            "week": t, "grade": g, "product": product, "wash_h": pl["wash_hours"], "run_h": run,
            "feed": c["feed"], "share": {i: 100 * d / sum(dry.values()) for i, d in dry.items()},
            "leach": rate, "leach_lb": rate * product,
            "bright": sum(I[i]["bright"] * w for i, w in washed.items()) / product + gained,
            "fines": sum(I[i]["fines"] * w for i, w in washed.items()) / product,
            "visc": viscosity})
        r["made"][g, t] += product
        r["hours"][t] += pl["wash_hours"] + run
        for i, w in c["feed"].items():
            r["fed"][i, t] += w
        r["cost"]["Processing"] += G[g]["proc_cost"] * product
        r["cost"]["Leach chemical"] += pl["leach_cost"] * rate * product
        r["cost"]["Wash-downs"] += pl["wash_cost"]
    for i in I:
        stock = I[i]["stock0"]
        for t in T:
            stock += plan.haul[i, t] - r["fed"][i, t]
            r["pad"][i, t] = stock
            r["cost"]["Mining and haulage"] += I[i]["cost"] * plan.haul[i, t]
            r["cost"]["Pad holding"] += pl["pad_cost"] * stock
    for o in data.orders:
        for t in T:
            r["shipped"][o["grade"], t] += plan.ship.get((o["key"], t), 0)
            if t >= o["due"]:
                waiting = o["tons"] - sum(plan.ship.get((o["key"], u), 0) for u in T if u <= t)
                r["late"][o["grade"], t] += waiting
                r["order_late"][o["key"]] += waiting * G[o["grade"]]["late_cost"]
        r["cost"]["Late charges"] += r["order_late"][o["key"]]
    for g in G:
        stock = G[g]["silo0"]
        for t in T:
            stock += r["made"][g, t] - r["shipped"][g, t]
            r["silo"][g, t] = stock
            r["cost"]["Silo holding"] += G[g]["silo_cost"] * stock
    r["total"] = sum(r["cost"].values())
    return r


COST_ITEMS = ["Mining and haulage", "Processing", "Leach chemical", "Wash-downs",
              "Pad holding", "Silo holding", "Late charges"]


def check_plan(data, sol, r):
    """Largest violation of every type of rule. Returns a list of dicts."""
    I, G, T, pl, n = data.crudes, data.grades, data.weeks, data.plant, data.weeks[-1]
    plan, found, order = sol.plan, {}, []

    def test(rule, eq, unit, value, limit, sense, place):
        """sense '<': value may not be above limit; '>': not below it."""
        if rule not in found:
            found[rule] = {"rule": rule, "eq": eq, "unit": unit, "n": 0, "over": -math.inf}
            order.append(rule)
        e = found[rule]
        e["n"] += 1
        over = value - limit if sense == "<" else limit - value
        if over > e["over"]:
            e.update(over=over, value=value, limit=limit, sense=sense, place=place)

    for (g, t), count in Counter((c["grade"], c["week"]) for c in r["camp"]).items():
        test("One campaign per grade and week", "-", "campaigns", count, 1, "<", f"{g}, week {t}")
    for t in T:
        test("Line hours", "3", "hours", r["hours"][t], data.line_hours[t], "<", f"week {t}")
    for c in r["camp"]:
        q, at = G[c["grade"]], f'{c["grade"]}, week {c["week"]}'
        test("Smallest campaign", "4", "product t", c["product"], pl["camp_min"], ">", at)
        test("Hoppers", "6", "crudes", len(c["feed"]), pl["hoppers"], "<", at)
        for i, share in c["share"].items():
            test("Smallest share of a crude", "8", "% of dry feed", share, pl["share_min_pct"], ">",
                 f"{i} in {at}")
        if q["bright_min"] is not None:
            test("Brightness, min", "9", "points", c["bright"], q["bright_min"], ">", at)
        if q["fines_min"] is not None:
            test("Fines, min", "10", "% < 2 micron", c["fines"], q["fines_min"], ">", at)
        if q["fines_max"] is not None:
            test("Fines, max", "11", "% < 2 micron", c["fines"], q["fines_max"], "<", at)
        if q["visc_max"] is not None:
            test("Viscosity, max", "12", "cP", c["visc"], q["visc_max"], "<", at)
        test("Leach limit", "14", "lb per product t", c["leach"], q["leach_max"], "<", at)
    for i in I:
        for t in T:
            at = f"{i}, week {t}"
            test("Haul limit of the pit", "15", "wet t", plan.haul[i, t], sol.case.haul_limit[i, t], "<", at)
            before = r["pad"][i, t - 1] if t > 1 else I[i]["stock0"]
            test("Feed from last week's pad stock only", "17", "wet t", r["fed"][i, t], before, "<", at)
            test("Pad stock not negative", "26", "wet t", r["pad"][i, t], 0, ">", at)
    for t in T:
        test("Truck fleet limit", "16", "wet t", sum(plan.haul[i, t] for i in I), data.fleet[t], "<", f"week {t}")
        test("Pad capacity", "19", "wet t", sum(r["pad"][i, t] for i in I), pl["pad_cap"], "<", f"week {t}")
    for i in I:
        test("Minimum pad stock, last week", "20", "wet t", r["pad"][i, n], I[i]["stock_end"], ">", i)
    for g in G:
        for t in T:
            test("Silo stock not negative", "26", "t", r["silo"][g, t], 0, ">", f"{g}, week {t}")
            test("Silo capacity", "22", "t", r["silo"][g, t], G[g]["silo_cap"], "<", f"{g}, week {t}")
        test("Minimum silo stock, last week", "23", "t", r["silo"][g, n], G[g]["silo_end"], ">", g)
    for o in data.orders:
        early = sum(v for (k, t), v in plan.ship.items() if k == o["key"] and t < o["due"])
        sent = sum(v for (k, t), v in plan.ship.items() if k == o["key"])
        test("No order shipped early", "24", "t", early, 0, "<", o["key"])
        test("Every order shipped in full", "25", "t", sent, o["tons"], ">", o["key"])
        test("No order shipped more than ordered", "24", "t", sent, o["tons"], "<", o["key"])
    test("Cost recalculated = cost in the solver", "1", "$", abs(r["total"] - sol.objective), 0, "<", "total")
    out = [found[k] for k in order]
    for e in out:
        e["violation"] = max(0.0, e["over"])
        tol = 1.0 if e["unit"] == "$" else CHECK_TOL
        e["ok"] = e["violation"] <= tol
    return out


# ==============================================================================
# 4. Results workbook
# ==============================================================================
BLUE, GREY, AMBER = "1F3864", "E7EBF2", "FFE9B8"
GREEN, RED = "DDEFD9", "F6C6C0"


def font(**style):
    return Font(name="Calibri", **{"size": 11, **style})


LINE = Side(style="thin", color="BFC5D0")
T0, T1, T2, T3, USD = "#,##0", "#,##0.0", "0.00", "0.000", '#,##0;-#,##0;0'


class Sheet:
    """Small helper: writes rows one after another on a worksheet."""

    def __init__(self, book, name, title, notes=(), widths=(), portrait=False, pages=1):
        self.ws, self.r = book.create_sheet(name), 1
        self.ws.sheet_view.showGridLines = False
        self.ws.cell(1, 1, title).font = font(bold=True, size=14, color=BLUE)
        self.r = 2
        for note in notes:
            self.ws.cell(self.r, 1, note).font = font(color="444444", italic=True)
            self.r += 1
        self.r += 1
        for c, w in enumerate(widths, start=1):
            self.ws.column_dimensions[get_column_letter(c)].width = w
        ps = self.ws.page_setup
        ps.orientation, ps.fitToWidth = ("portrait" if portrait else "landscape"), 1
        ps.fitToHeight = pages                           # 0 = as many as needed
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def block(self, text):
        self.ws.cell(self.r, 1, text).font = font(bold=True, size=12, color=BLUE)
        self.r += 1

    def head(self, values):
        for c, v in enumerate(values, start=1):
            x = self.ws.cell(self.r, c, v)
            x.font, x.fill = font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=BLUE)
            x.alignment = Alignment(wrap_text=True, vertical="center",
                                    horizontal="left" if c == 1 else "center")
        self.r += 1
        return self.r - 1

    def row(self, values, fmt=None, bold=False, fill=None, left=(1,), marks=()):
        """fmt: one number format, or a list with one per column."""
        for c, v in enumerate(values, start=1):
            if isinstance(v, float) and abs(v) < 5e-7:
                v = 0.0                                  # no "-0" in the sheets
            x = self.ws.cell(self.r, c, v)
            x.border = Border(bottom=LINE)
            f = fmt[c - 1] if isinstance(fmt, (list, tuple)) else fmt
            if f and isinstance(v, (int, float)):
                x.number_format = f
            if isinstance(v, dt.date):
                x.number_format = "ddd d mmm"
            x.font = font(bold=bold)
            x.alignment = Alignment(vertical="center", horizontal="left" if c in left else "right",
                                    indent=1 if c in left and c > 1 else 0)
            colour = AMBER if c in marks else fill
            if colour:
                x.fill = PatternFill("solid", fgColor=colour)
        self.r += 1

    def gap(self, rows=1):
        self.r += rows


def short(case):
    """Case name as used on the sheet tabs (Excel allows 31 characters)."""
    return "Base" if case.code == "BASE" else re.sub(r"[\[\]:*?/\\]", "-", case.code)[:18]


def write_results(data, solved, unsolved, path):
    book = openpyxl.Workbook()
    book.remove(book.active)
    write_compare(book, data, solved, unsolved)
    for sol, r, checks in solved:
        write_campaigns(book, data, sol, r)
        write_weeks(book, data, sol, r)
        write_orders(book, data, sol, r)
        write_checks(book, data, sol, r, checks)
    book.save(path)


def horizon(data):
    end = data.monday[data.weeks[-1]] + dt.timedelta(days=6)
    return f"Deep Creek Clay Company. {len(data.weeks)} weeks, {data.monday[1]:%a} {data.monday[1].day} " \
           f"{data.monday[1]:%b %Y} to {end:%a} {end.day} {end:%b %Y}. Short tons. Data: {os.path.basename(data.path)}"


def write_compare(book, data, solved, unsolved):
    cases = [s.case for s, _, _ in solved]
    recs = [r for _, r, _ in solved]
    sh = Sheet(book, "Compare", "Comparison of the cases", [horizon(data)],
               [46] + [16] * max(10, 3 * len(cases)), portrait=True, pages=0)
    for sol in unsolved:
        sh.row([f"{sol.case.title} ({sol.case.code}): " + ("NO PLAN IS POSSIBLE. See the program's message."
               if sol.status == "infeasible" else "no plan found within the time limit.")], bold=True, fill=RED)
    based = cases[0].code == "BASE"
    heads = [c.title if c.code == "BASE" else f"{c.title} ({c.code})" for c in cases]
    diff = [f"Difference, {c.code} less base" for c in cases[1:]] if based else []

    def line(label, values, fmt, bold=False, fill=None):
        extra = [v - values[0] for v in values[1:]] if based else []
        sh.row([label] + values + extra, fmt, bold, fill)

    sh.block("Cost over the horizon, $")
    sh.ws.row_dimensions[sh.head(["Cost item"] + heads + diff)].height = 62
    for item in COST_ITEMS:
        line(item, [r["cost"][item] for r in recs], USD)
    line("Total cost", [r["total"] for r in recs], USD, True, GREY)
    sh.gap()

    I, G, T, n = data.crudes, data.grades, data.weeks, data.weeks[-1]
    sh.block("Main quantities")
    sh.ws.row_dimensions[sh.head(["Quantity"] + heads + diff)].height = 62
    line("Campaigns", [len(r["camp"]) for r in recs], T0)
    line("Line hours used (wash-down and running)", [sum(r["hours"].values()) for r in recs], T0)
    line("Product made, t", [sum(r["made"].values()) for r in recs], T0)
    line("Leach chemical, lb", [sum(c["leach_lb"] for c in r["camp"]) for r in recs], T0)
    line("Crude hauled, wet t", [sum(s.plan.haul.values()) for s, _, _ in solved], T0)
    for i in I:
        if any(h > 0 for h in (s.plan.haul[i, t] for s, _, _ in solved for t in T)):
            line(f"   {i}  {I[i]['name']}", [sum(s.plan.haul[i, t] for t in T) for s, _, _ in solved], T0)
    line("Late tons, added over the week ends (ton-weeks)", [sum(r["late"].values()) for r in recs], T0)
    for g in G:
        line(f"   {g}", [sum(r["late"][g, t] for t in T) for r in recs], T0)
    line("Largest pad stock at a week end, wet t", [max(sum(r["pad"][i, t] for i in I) for t in T) for r in recs], T0)
    line(f"Pad stock at the end of week {n}, wet t", [sum(r["pad"][i, n] for i in I) for r in recs], T0)
    line(f"Silo stock at the end of week {n}, t", [sum(r["silo"][g, n] for g in G) for r in recs], T0)
    sh.gap()

    if len(cases) > 1:
        # Campaigns side by side; each case gets a merged block of columns
        sh.block("Campaigns side by side (share of each crude in % of dry feed; leach in lb per product t)")
        wide, col = 3, lambda k: 2 + k * 3
        def blocks(values, height, **style):
            for k, v in enumerate(values):
                sh.ws.merge_cells(start_row=sh.r - 1, end_row=sh.r - 1, start_column=col(k), end_column=col(k) + wide - 1)
                x = sh.ws.cell(sh.r - 1, col(k), v)
                x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
            sh.ws.row_dimensions[sh.r - 1].height = height
        sh.head(["Week and grade"] + [""] * (wide * len(cases)))
        blocks(heads, 31)
        for t in T:
            for g in G:
                found = [next((c for c in r["camp"] if (c["week"], c["grade"]) == (t, g)), None) for r in recs]
                if any(found):
                    sh.row([f"Week {t}  {g}"] + [""] * (wide * len(cases)), fill=GREY if t % 2 == 0 else None)
                    blocks(["no campaign" if c is None else f'{c["product"]:,.0f} t, leach {c["leach"]:.1f}\n' + ", ".join(
                        f"{i} {c['share'][i]:.0f}" for i in sorted(c["share"], key=c["share"].get, reverse=True))
                        for c in found], 31)
        sh.gap()

    if based and len(cases) > 1:
        wk = [f"Wk {t}\n{data.monday[t].day} {data.monday[t]:%b}" for t in T]
        for (s, r, _), c in list(zip(solved, cases))[1:]:
            base, rb = solved[0][0], solved[0][1]
            sh.block(f"What changes week by week: {c.code} less base (0 = no change, marked = 10 t or more)")
            for what, rows in (
                    ("Crude hauled, wet t", {i: [s.plan.haul[i, t] - base.plan.haul[i, t] for t in T] for i in I}),
                    ("Product made, t", {g: [r["made"][g, t] - rb["made"][g, t] for t in T] for g in G}),
                    ("Late at week end, t", {g: [r["late"][g, t] - rb["late"][g, t] for t in T] for g in G})):

… (the rest is in the original file)
```

## DCC\_formulation.docx

[Open the file](output/DCC_formulation.docx) · Word document, 113 KB

Formulation document. Deep Creek Clay Company, Gordon, GA. Planning horizon Monday 2 November to Sunday 27 December 2026.

#### 1. Problem

Deep Creek mines kaolin from several pits, stores the crude on a pad, and makes four washed grades on one line. The model decides, for each of eight weeks:

- how many wet tons to haul from each pit;

- which grades to run, and how many tons of each (a run of one grade is a campaign);

- which crudes go into each campaign, in what shares, and how much leach chemical is used;

- how many tons of each grade to ship, and so which orders are late.

It minimizes the total cost of mining and haulage, processing, leach chemical, wash-downs, stock holding and late charges. The time step is one calendar week. All limits of the site visit record (SV-26-114-01, Rev B) hold in every plan; only late shipment is allowed at a price.

The model is solved twice: the **base case**, and **Case 2**, in which the bridge on Lavender Road is closed from 16 November through 6 December. The cases differ only in the haul limits *hit* of equation (15).

The model is a mixed-integer linear program. The blending and leaching rules are written without approximation (section 4). The one relation that rests on a fit is the viscosity rule (section 5).

#### 2. Sets, data and variables

**Table 1. Sets**

| **Symbol**     | **Meaning**                 | **Members in this run**                          |
|----------------|-----------------------------|--------------------------------------------------|
| *i*, *j* ∈ *I* | Crude clays                 | LVE, LVW, MYR, BRN, STK, HAR, OP6 (Crudes sheet) |
| *g* ∈ *G*      | Product grades              | DC-88, DC-86, DC-84C, DC-82 (Grades sheet)       |
| *t*, *u* ∈ *T* | Weeks, *T* = {1, …, *n*}    | 1 to 8, so *n* = 8 (Calendar sheet)              |
| *k* ∈ *K*      | Steps of the leach response | 1 = first step, 2 = second step (Plant sheet)    |

**Table 2. Data**

| **Symbol**                   | **Meaning**                              | **Unit**                     | **Sheet and column**                                          |
|------------------------------|------------------------------------------|------------------------------|---------------------------------------------------------------|
| **Crudes**                   |                                          |                              |                                                               |
| *bi*                         | Brightness of the washed, unleached clay | GE points                    | Crudes, GE brightness                                         |
| *fi*                         | Fines                                    | % minus 2 micron             | Crudes, Fines                                                 |
| *μi*                         | Brookfield viscosity at 70% solids       | cP                           | Crudes, Brookfield viscosity                                  |
| *ri*                         | Wash recovery                            | dry product t per dry feed t | Crudes, Wash recovery                                         |
| *mi*                         | Moisture, as a fraction of wet weight    | wet t water per wet t        | Crudes, Moisture (% divided by 100)                           |
| *si*0                        | Pad stock before week 1                  | wet t                        | Crudes, Pad stock                                             |
| *si*min                      | Minimum pad stock, end of last week      | wet t                        | Crudes, Minimum pad stock                                     |
| *hit*                        | Haul limit of the pit                    | wet t per week               | Crudes, Haul limit; in Case 2 replaced by Case 2, Haul limit  |
| *ci*                         | Mining and haulage cost                  | \$ per wet t                 | Crudes, Mining + haul cost                                    |
| **Grades**                   |                                          |                              |                                                               |
| *bg*min                      | Lowest brightness                        | GE points                    | Grades, Brightness, min                                       |
| *fg*min, *fg*max             | Lowest and highest fines                 | % minus 2 micron             | Grades, Fines, min and Fines, max                             |
| *μg*max                      | Highest viscosity                        | cP                           | Grades, Viscosity, max                                        |
| *λg*                         | Leach limit                              | lb per product t             | Grades, Leach limit                                           |
| *ρg*                         | Plant rate                               | product t per hour           | Grades, Plant rate                                            |
| *pg*                         | Processing cost                          | \$ per product t             | Grades, Processing cost                                       |
| *qg*0                        | Silo stock before week 1                 | t                            | Grades, Silo stock                                            |
| *qg*max                      | Silo capacity                            | t                            | Grades, Silo capacity                                         |
| *qg*min                      | Minimum silo stock, end of last week     | t                            | Grades, Minimum silo stock                                    |
| *eg*                         | Silo holding cost                        | \$ per t per week            | Grades, Silo holding cost                                     |
| *ag*                         | Late charge                              | \$ per t per week            | Grades, Late charge                                           |
| **Plant (column Value)**     |                                          |                              |                                                               |
| *η*                          | Most crudes in a campaign                | crudes                       | Plant, Crude hoppers                                          |
| *α*                          | Smallest share of a crude that is used   | fraction of dry feed         | Plant, Smallest share (% divided by 100)                      |
| *w*                          | Wash-down time                           | hours per campaign           | Plant, Wash-down at the start                                 |
| *c*wash                      | Wash-down cost                           | \$ per campaign              | Plant, Wash-down cost                                         |
| *x*min                       | Smallest campaign                        | product t                    | Plant, Smallest campaign                                      |
| *s*max                       | Pad capacity                             | wet t                        | Plant, Pad capacity                                           |
| *e*pad                       | Pad holding cost                         | \$ per wet t per week        | Plant, Pad holding cost                                       |
| *c*leach                     | Leach chemical cost                      | \$ per lb                    | Plant, Leach chemical                                         |
| *ωk*                         | Width of leach step *k*                  | lb per product t             | Plant, Leach, step: width                                     |
| *γk*                         | Brightness gain in leach step *k*        | points per lb per t          | Plant, Leach, step: brightness gain                           |
| **Calendar and orders**      |                                          |                              |                                                               |
| *ut*                         | Line hours available                     | hours                        | Calendar, Line hours available                                |
| *vt*                         | Truck fleet limit, all pits together     | wet t per week               | Calendar, Truck fleet limit                                   |
| *dgt*                        | Tons of grade *g* due in week *t*        | t                            | Orders, Tons: sum of FIRM orders by Grade and week of Ship by |
| **Calculated from the data** |                                          |                              |                                                               |
| *δi* = 1/*ri*                | Dry feed for one ton of product          | dry t per product t          | Crudes                                                        |
| *θi* = 1/(*ri *(1 − *mi*))   | Wet feed for one ton of product          | wet t per product t          | Crudes                                                        |
| *πgt*, *σigt*, *ψgt*         | Big-M values                             | product t; product t; dry t  | Formulas in section 4.5                                       |

**Table 3. Continuous variables (all zero or more)**

| **Symbol** | **Meaning**                                                                  | **Unit**  |
|------------|------------------------------------------------------------------------------|-----------|
| *Xigt*     | Product of grade *g* in week *t* that comes from crude *i* (washed clay)     | product t |
| *Pgt*      | Product of grade *g* made in week *t*                                        | product t |
| *Lkgt*     | Leach chemical in step *k* for the campaign of grade *g* in week *t*         | lb        |
| *Dgt*      | Grade *g* shipped in week *t*                                                | t         |
| *Qgt*      | Silo stock of grade *g* at the end of week *t*                               | t         |
| *Bgt*      | Late tons: due in week *t* or earlier and not shipped by the end of week *t* | t         |
| *Hit*      | Crude *i* hauled in week *t*                                                 | wet t     |
| *Sit*      | Pad stock of crude *i* at the end of week *t*                                | wet t     |

**Table 4. Binary variables**

| **Symbol** | **Meaning**                                                     | **Unit** |
|------------|-----------------------------------------------------------------|----------|
| *Ygt*      | 1 if there is a campaign of grade *g* in week *t*, else 0       | none     |
| *Zigt*     | 1 if crude *i* is in the blend of grade *g* in week *t*, else 0 | none     |

#### 3. Objective and constraints

Each constraint holds for every index shown beside it. For week 1 the stock of the week before is the opening stock: *Si*0 = *si*0 and *Qg*0 = *qg*0. Late tons before week 1 are zero: *Bg*0 = 0. In the program, every constraint name starts with the equation number, for example eq08.

##### Objective

[TABLE]

##### Campaigns and line time

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Blend

[TABLE]

[TABLE]

[TABLE]

##### Quality

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Haulage and pad

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Silos and orders

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

##### Domains

[TABLE]

[TABLE]

#### 4. Linearizations and bounds

##### 4.1 Blend averages: equations (9) to (12)

The client states a limit on an average, for example for fines:

> (Σ*i*∈*I fi Xigt*)/*Pgt* ≥ *fg*min

Multiplying both sides by *Pgt* gives equation (10), which is linear. The two agree exactly whenever *Pgt* \> 0. Without a campaign both sides are zero. The step works because a grade has at most one campaign in a week, so *Xigt*/*Pgt* is the one blend of that campaign. The weights are dry tons of washed clay, as the laboratory uses them, and not tons of feed. The 10% rule of equation (8) is on dry feed, so it carries the factor *δi*.

##### 4.2 Viscosity: equation (12)

The rule chosen in section 5 is a weighted geometric mean. Written out, it reads:

> exp(Σ*i*∈*I *(*Xigt*/*Pgt*) ln *μi*) ≤ *μg*max

The logarithm is an increasing function, so taking it on both sides does not change which blends pass. Multiplying by *Pgt* then gives equation (12). The two agree exactly.

##### 4.3 Leaching: equations (9), (13) and (14)

Let *τ* be the leach rate of the campaign in lb per product ton. The laboratory’s rule for the gain in brightness is

> *γ*1 min(*τ*, *ω*1) + *γ*2 min(max(*τ* − *ω*1, 0),  *ω*2)

In the model *τ* = (*L*1*gt* + *L*2*gt*)/*Pgt*. The linear form would overstate the gain only if it could use step 2 to get more than step 1 gives. It cannot, because *γ*1 ≥ *γ*2: for a given *τ* the largest gain the model can claim is reached by filling step 1 first, and that is the laboratory’s figure. A solution that filled step 2 first would claim less than the true gain, so it would still meet the limit. No binary variable is needed. The program stops if the workbook ever has *γ*2 \> *γ*1.

##### 4.4 A crude is left out or makes up at least 10%: equations (7) and (8)

The rule is “*Xigt* = 0, or *δi Xigt* ≥ *α*Σ*j δj Xjgt*”. With *Zigt* = 0, equation (7) forces the first and equation (8) has no effect. With *Zigt* = 1, equation (8) is the second and equation (7) has no effect. The two forms agree exactly. Equations (4) and (5) do the same for “no campaign, or at least 450 tons”.

##### 4.5 Big-M values

| **Value** | **Used in** | **Formula**                                                          | **Why it cuts off no valid plan**                                                                                                                          |
|-----------|-------------|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *πgt*     | \(5\)       | min{*ρg *(*ut* − *w*),  *qg*max − *qg*0 + Σ*u*≤*t dgu*}, not below 0 | First term: the whole week on this grade. Second term: what does not fit in the silo must be shipped, and no more than the tons due so far can be shipped. |
| *σigt*    | \(7\)       | min{*πgt*,  (*si*0 + Σ*u*\<*t hiu*)/*θi*}                            | Second term: the product from all crude that can be on the pad by then.                                                                                    |
| *ψgt*     | \(8\)       | *α* *πgt* max*j*∈*I δj*                                              | Dry feed is at most *πgt* times the largest feed per ton of product.                                                                                       |

##### 4.6 Orders are added up by grade

The late charge depends only on the grade, so the model needs only the late tons of each grade, *Bgt*. The charge *ag Bgt* at each week end equals the sum over single orders. After the solve, the program assigns the shipped tons to orders, oldest ship-by date first. Any other assignment within a grade costs the same.

#### 5. Fitted or chosen relations

##### 5.1 Viscosity of a blend

Data: DCC_lab_trial_blends.csv, 26 trials of 14 to 28 September 2026. The fit uses the 21 valid blends of two or three crudes, including TB-22, the repeat of TB-11. TB-23 is left out because its slurry was made up too thin (remark in the file; W. Ellis, 14 October). TB-01 to TB-04 are single crudes, on which all rules agree. The viscosities of the crudes are the averages of the Crudes sheet, as the laboratory asked, so no rule has a free parameter.

Four rules of the same family were compared. In each, *xi* is the share of crude *i* in the dry washed clay.

**Table 5. Candidate rules and their error: (calculated − measured) / measured**

| **Rule**                                | **Calculated viscosity** | **Mean error** | **Mean size of error** | **Largest error** |
|-----------------------------------------|--------------------------|----------------|------------------------|-------------------|
| Weighted average (client’s spreadsheet) | Σ*i xi μi*               | +32.6%         | 32.6%                  | 75.1%             |
| Cube root                               | (Σ*i xi μi*1/3)3         | +9.8%          | 9.8%                   | 23.9%             |
| **Logarithm (chosen)**                  | exp(Σ*i xi *ln *μi*)     | +0.2%          | 1.3%                   | 3.5%              |
| Reciprocal                              | 1/(Σ*i xi*/*μi*)         | −18.1%         | 18.1%                  | 41.8%             |

The logarithmic rule is chosen. Its mean error size of 1.3% is below the 3 to 4% within which a repeat of the same blend comes, and it shows no bias. The weighted average overstates every blend, by 32.6% on average, which explains why the present spreadsheet turns down blends that run well. All three rules not chosen lie clearly outside the repeatability of the reading.

The choice matters for cost. With the weighted average in place of the logarithm in equation (12), the base case would cost \$1,701,513, which is \$18,231 more.

(picture)

Figure 1. Calculated against measured viscosity for the valid blends. A perfect rule lies on the line.

**Table 6. Trial blends: measured and calculated viscosity, cP**

| **Trial** | **Blend, % of dry washed clay** | **Measured** | **Weighted average** | **Cube root** | **Logarithm** | **Reciprocal** | **Error of logarithm** |
|-----------|---------------------------------|--------------|----------------------|---------------|---------------|----------------|------------------------|
| TB-05     | LVE 75, BRN 25                  | 310          | 366                  | 330           | 315           | 284            | +1.7%                  |
| TB-06     | LVE 50, BRN 50                  | 415          | 498                  | 447           | 423           | 359            | +1.8%                  |
| TB-07     | LVE 60, MYR 40                  | 290          | 299                  | 292           | 289           | 280            | −0.3%                  |
| TB-08     | LVW 50, BRN 50                  | 390          | 482                  | 424           | 395           | 323            | +1.2%                  |
| TB-09     | LVW 70, STK 30                  | 365          | 558                  | 416           | 363           | 275            | −0.5%                  |
| TB-10     | STK 20, HAR 80                  | 255          | 404                  | 284           | 246           | 194            | −3.5%                  |
| TB-11     | STK 40, HAR 60                  | 375          | 648                  | 458           | 379           | 248            | +1.0%                  |
| TB-12     | STK 60, HAR 40                  | 585          | 892                  | 694           | 583           | 341            | −0.4%                  |
| TB-13     | LVW 50, MYR 50                  | 275          | 300                  | 290           | 285           | 270            | +3.5%                  |
| TB-14     | STK 50, OP6 50                  | 650          | 845                  | 717           | 654           | 506            | +0.6%                  |
| TB-15     | HAR 40, OP6 60                  | 235          | 250                  | 242           | 238           | 225            | +1.3%                  |
| TB-16     | LVE 60, LVW 20, BRN 20          | 290          | 334                  | 302           | 289           | 264            | −0.3%                  |
| TB-17     | LVE 40, LVW 30, BRN 30          | 320          | 384                  | 339           | 321           | 281            | +0.2%                  |
| TB-18     | LVE 50, MYR 30, BRN 20          | 340          | 388                  | 360           | 347           | 317            | +2.1%                  |
| TB-19     | LVW 50, MYR 35, BRN 15          | 320          | 355                  | 326           | 314           | 284            | −1.9%                  |
| TB-20     | STK 30, HAR 35, OP6 35          | 395          | 578                  | 441           | 385           | 283            | −2.5%                  |
| TB-21     | STK 35, HAR 50, OP6 15          | 375          | 610                  | 444           | 376           | 259            | +0.2%                  |
| TB-22     | STK 40, HAR 60                  | 370          | 648                  | 458           | 379           | 248            | +2.4%                  |
| TB-24     | MYR 65, STK 35                  | 625          | 740                  | 651           | 612           | 527            | −2.1%                  |
| TB-25     | LVE 30, STK 30, HAR 40          | 345          | 548                  | 399           | 343           | 250            | −0.7%                  |
| TB-26     | LVE 65, BRN 20, HAR 15          | 280          | 329                  | 294           | 281           | 252            | +0.2%                  |

Brightness and fines of the same trials agree with the weighted average: the largest differences are 0.2 brightness points and 0.7% fines. Equations (9) to (11) therefore need no other rule.

##### 5.2 Leach response

The two-step response on the Plant sheet is the laboratory’s own: 0.42 points per lb up to 4 lb per ton, then 0.18 per lb up to 8 lb, and nothing above. It was measured on LVE, LVW, MYR and BRN in September. The single test readings were not in the project folder, so no error can be given here. The laboratory asked that the same figures be used for the other crudes.

#### 6. Assumptions

1.  The logarithmic viscosity rule applies to every blend the model may choose, at 70% solids and the standard dispersant dose. Source: section 5.1.

2.  The planning limits already include the allowance for laboratory and process variation. The model plans right up to them and adds no margin. Source: Grades sheet, note; W. Ellis, 14 October.

3.  All crudes respond alike to leaching, including STK, HAR and OP6, which were not tested. Leaching does not change fines or viscosity. Source: W. Ellis, 14 October.

4.  Crude hauled in a week can be fed in the next week at the earliest. The pad stock of 1 November can be fed in week 1. Source: site visit record, section 2.

5.  A crude has the same moisture when it is hauled, stored and fed. Draining is not booked as a loss of wet tons. Source: our assumption; the workbook gives one moisture per crude.

6.  Silo capacity applies to the stock at week end, as the pad capacity does. Within a week the stock may be higher for a time, depending on the order of production and shipment. Source: our assumption; the record states the time only for the pad. **Please confirm.**

7.  The haul limits of the single pits are the same in the holiday weeks. Only the fleet limit and the line hours are lower. Source: Crudes and Calendar sheets.

8.  An order is due in the calendar week of its ship-by date and may be shipped at any time in that week. Source: site visit record, section 5; Orders sheet, note.

9.  Lateness is a matter of cost only. No customer is protected from late shipment, so the model ships late when that is cheaper than another wash-down. Source: site visit record, sections 5 and 6.

10. Cancelled orders (CANC) are left out. Source: site visit record, section 5.

11. In Case 2 the closure dates are known from week 1, and everything else is as in the base case. Source: site visit record, section 7; Case 2 sheet.

12. Stock on hand on 1 November carries no purchase cost. The pad stock of that date is a projection from the survey of 16 October. Source: site visit record, section 6; Crudes sheet, note.

13. In later weekly runs, an order whose ship-by date lies before week 1 is treated as due in week 1: it is charged at the end of week 1 if it is still open then. Orders due after the last week are left out. The program lists both. Source: our assumption; no order was overdue on 1 November.

#### 7. Size and solution

**Table 7. Size, solution and gap**

| **Item**                                            | **Base case**     | **Case 2: bridge closed** |
|-----------------------------------------------------|-------------------|---------------------------|
| Variables, of which binary                          | 784, of which 256 | 784, of which 256         |
| Constraints (equation (15) is entered as 56 bounds) | 1,023             | 1,023                     |
| Objective, \$                                       | 1,683,281.88      | 1,692,085.03              |
| Lower bound, \$                                     | 1,683,281.88      | 1,692,085.03              |
| Relative gap (0.01% required)                       | 0.0000%           | 0.0000%                   |
| Branch-and-bound nodes                              | 114               | 360                       |
| Run time, seconds                                   | 4                 | 5                         |

Solver: SCIP 10.0.0 with SoPlex 8.0.0, called from Python through OR-Tools 9.15. Both are open source. The run times are for one processor core under Linux. The program stops at a gap of 0.0001% or after 270 seconds per case, so two cases finish within 10 minutes. It prints a warning if the gap is above 0.01% at that point.

The closure costs **\$8,803** more than the base case over the eight weeks. Both cases end with the same stocks, so the difference is not distorted by crude or product used up.

Two tests were made outside the program. A second version of the model, written separately and solved with HiGHS, gave the same two costs to the cent. The costs and limits were also recalculated from the cells of the results workbook, with the same result.

Other plans cost almost the same. In Case 2, for instance, the 540 tons of DC-82 that are late at the end of week 5 could be shipped on time for \$34 more in total cost, with the late tons of the base case and no others. That plan has one more campaign and slightly different blends. Small differences between the two plans should therefore not be read as effects of the closure.

#### 8. Weekly use

Install Python 3.10 or later and run pip install ortools openpyxl once. Then run:

python dcc_blend_planner.py DCC_planning_data_2026-11-02.xlsx

- The results go to DCC_results\_\<first Monday\>.xlsx in the folder of the planning workbook, unless -o names another file.

- Crudes, grades, weeks, orders and case rows may be added or removed. Sheet names, headings and the items and units on the Plant sheet must stay as they are. Dates inside headings may change.

- When the horizon moves on, the Week column of the Case 2 sheet has to move with it. The program compares Week with Monday and stops if they disagree. If the sheet has no rows, only the base case is solved.

- If a cell is empty, is not a number or contradicts another sheet, the program names the place and stops.

- If a case has no solution, the program says so, writes no plan for that case, and lists the limits that the nearest plan would still miss.

## DCC\_results\_2026-11-02.xlsx

[Open the file](output/DCC_results_2026-11-02.xlsx) · Excel workbook, 44 KB

**Sheet: Compare**

| Comparison of the cases |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |
| Cost over the horizon, \$ |   |   |   |   |   |   |   |   |   |
| Cost item | Base case | Case 2: Lavender Road bridge closure (LAV-CLOSED) | Difference, LAV-CLOSED less base |   |   |   |   |   |   |
| Mining and haulage | 422237 | 404321 | -17916.6 |   |   |   |   |   |   |
| Processing | 1159235 | 1159235 | 0 |   |   |   |   |   |   |
| Leach chemical | 21737.1 | 47323.9 | 25586.7 |   |   |   |   |   |   |
| Wash-downs | 65450 | 61600 | -3850 |   |   |   |   |   |   |
| Pad holding | 5031.17 | 5990.96 | 959.793 |   |   |   |   |   |   |
| Silo holding | 7511.29 | 7696.18 | 184.893 |   |   |   |   |   |   |
| Late charges | 2080 | 5918.29 | 3838.29 |   |   |   |   |   |   |
| Total cost | 1,683,281.88 | 1,692,085.03 | 8803.15 |   |   |   |   |   |   |
| Main quantities |   |   |   |   |   |   |   |   |   |
| Quantity | Base case | Case 2: Lavender Road bridge closure (LAV-CLOSED) | Difference, LAV-CLOSED less base |   |   |   |   |   |   |
| Campaigns | 17 | 16 | -1 |   |   |   |   |   |   |
| Line hours used (wash-down and running) | 1026.24 | 1017.24 | -9 |   |   |   |   |   |   |
| Product made, t | 27950 | 27950 | 0 |   |   |   |   |   |   |
| Leach chemical, lb | 19408.2 | 42253.5 | 22845.3 |   |   |   |   |   |   |
| Crude hauled, wet t | 39529 | 39276.3 | -252.726 |   |   |   |   |   |   |
| LVE  Lavender East | 14948.4 | 8648.41 | -6300 |   |   |   |   |   |   |
| LVW  Lavender West | 3287.99 | 5937.52 | 2649.53 |   |   |   |   |   |   |
| MYR  Myers Tract | 0 | 14.3425 | 14.3425 |   |   |   |   |   |   |
| BRN  Brannen | 4752.75 | 7506.62 | 2753.87 |   |   |   |   |   |   |
| STK  Stuckey Hill | 6395.82 | 6395.82 | 0 |   |   |   |   |   |   |
| HAR  Harrell | 10144 | 10773.6 | 629.536 |   |   |   |   |   |   |
| Late tons, added over the week ends (ton-weeks) | 220 | 859.714 | 639.714 |   |   |   |   |   |   |
| DC-88 | 20 | 20 | 0 |   |   |   |   |   |   |
| DC-86 | 0 | 0 | 0 |   |   |   |   |   |   |
| DC-84C | 200 | 200 | 0 |   |   |   |   |   |   |
| DC-82 | 0 | 639.714 | 639.714 |   |   |   |   |   |   |
| Largest pad stock at a week end, wet t | 10660.8 | 14500 | 3839.17 |   |   |   |   |   |   |
| Pad stock at the end of week 8, wet t | 5300 | 5300 | 0 |   |   |   |   |   |   |
| Silo stock at the end of week 8, t | 1300 | 1300 | 0 |   |   |   |   |   |   |
| Campaigns side by side (share of each crude in % of dry feed; leach in lb per product t) |   |   |   |   |   |   |   |   |   |
| Week and grade | Base case |   |   | Case 2: Lavender Road bridge closure (LAV-CLOSED) |   |   |   |   |   |
| Week 1  DC-88 | 450 t, leach 0.7<br>LVE 59, MYR 31, BRN 10 |   |   | 450 t, leach 3.5<br>LVE 53, BRN 29, LVW 18 |   |   |   |   |   |
| Week 1  DC-86 | 1,530 t, leach 0.0<br>LVE 68, BRN 17, LVW 15 |   |   | 1,566 t, leach 0.9<br>LVW 56, MYR 30, BRN 14 |   |   |   |   |   |
| Week 1  DC-82 | 1,590 t, leach 0.0<br>OP6 36, STK 33, HAR 31 |   |   | 2,166 t, leach 0.0<br>OP6 36, STK 33, HAR 31 |   |   |   |   |   |
| Week 2  DC-88 | 1,651 t, leach 1.4<br>LVE 66, MYR 19, BRN 16 |   |   | 1,450 t, leach 2.4<br>LVE 75, BRN 25 |   |   |   |   |   |
| Week 2  DC-84C | 1,710 t, leach 0.0<br>HAR 78, STK 22 |   |   | 1,710 t, leach 0.0<br>HAR 78, STK 22 |   |   |   |   |   |
| Week 3  DC-86 | 2,440 t, leach 0.2<br>LVE 63, LVW 19, BRN 18 |   |   | 2,404 t, leach 3.6<br>LVW 59, BRN 41 |   |   |   |   |   |
| Week 3  DC-82 | 2,194 t, leach 0.0<br>OP6 34, STK 33, HAR 33 |   |   | 2,084 t, leach 0.0<br>HAR 38, STK 36, OP6 26 |   |   |   |   |   |
| Week 4  DC-88 | 1,759 t, leach 2.4<br>LVE 75, BRN 25 |   |   | 1,960 t, leach 4.0<br>LVE 43, BRN 32, LVW 26 |   |   |   |   |   |
| Week 4  DC-82 | 1,006 t, leach 0.0<br>HAR 57, STK 43 |   |   | no campaign |   |   |   |   |   |
| Week 5  DC-86 | 2,740 t, leach 1.0<br>LVE 46, LVW 32, BRN 22 |   |   | 2,740 t, leach 2.9<br>BRN 45, LVE 41, HAR 14 |   |   |   |   |   |
| Week 5  DC-84C | 1,220 t, leach 0.0<br>HAR 78, STK 22 |   |   | 1,220 t, leach 0.0<br>HAR 78, STK 22 |   |   |   |   |   |
| Week 6  DC-88 | 1,760 t, leach 3.1<br>LVE 63, BRN 27, LVW 10 |   |   | 1,760 t, leach 4.0<br>LVE 46, BRN 34, LVW 20 |   |   |   |   |   |
| Week 6  DC-82 | 2,340 t, leach 0.0<br>HAR 57, STK 43 |   |   | 2,780 t, leach 0.0<br>HAR 57, STK 43 |   |   |   |   |   |
| Week 7  DC-86 | 2,590 t, leach 0.7<br>LVE 54, LVW 26, BRN 20 |   |   | 2,590 t, leach 0.9<br>LVE 48, LVW 30, BRN 21 |   |   |   |   |   |
| Week 7  DC-84C | 1,110 t, leach 0.0<br>HAR 78, STK 22 |   |   | 1,110 t, leach 0.0<br>HAR 78, STK 22 |   |   |   |   |   |
| Week 8  DC-88 | 820 t, leach 2.4<br>LVE 75, BRN 25 |   |   | 820 t, leach 2.4<br>LVE 75, BRN 25 |   |   |   |   |   |
| Week 8  DC-82 | 1,040 t, leach 0.0<br>HAR 57, STK 43 |   |   | 1,140 t, leach 0.0<br>HAR 57, STK 43 |   |   |   |   |   |
| What changes week by week: LAV-CLOSED less base (0 = no change, marked = 10 t or more) |   |   |   |   |   |   |   |   |   |
| Crude hauled, wet t | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| LVE | 0 | 0 | -2100 | -2100 | -2100 | 0 | -800 | 800 | -6300 |
| LVW | 1800 | 1800 | -835.065 | 0 | -300.485 | 185.075 | -636.749 | 636.749 | 2649.53 |
| MYR | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14.3425 | 14.3425 |
| BRN | 100 | 931.756 | 51.7828 | 1418.26 | 204.401 | 47.6699 | 900 | -900 | 2753.87 |
| STK | 1066.02 | -718.727 | -749.505 | 327.944 | 0 | 0 | 625.363 | -551.091 | 0 |
| HAR | 369.243 | 168.893 | 0 | 0 | 0 | 0 | 91.4008 | 0 | 629.536 |

… (22 more rows in the original file)

**Sheet: Base campaigns**

| Base case: campaigns, blends and leach rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share = % of dry feed. Load = wet tons taken from the pile over the whole campaign. Order of campaigns within a week is free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week | Monday | Grade | Product, t | Line hours incl. wash-down | Crude 1 | Share, % | Load, wet t | Crude 2 | Share, % | Load, wet t | Crude 3 | Share, % | Load, wet t | Leach, lb per product t | Leach chemical, lb |
| 1 | 2026-11-02 | DC-88 | 450 | 25.0714 | LVE | 59.1727 | 468.563 | MYR | 30.8273 | 250.287 | BRN | 10 | 82.2312 | 0.6812 | 306.555 |
| 1 | 2026-11-02 | DC-86 | 1530 | 58.3548 | LVE | 67.5611 | 1756.05 | BRN | 17.4624 | 471.341 | LVW | 14.9765 | 394.138 | 0 | 0 |
| 1 | 2026-11-02 | DC-82 | 1590 | 51.973 | OP6 | 35.855 | 934.009 | STK | 32.6841 | 917.75 | HAR | 31.4609 | 829.538 | 0 | 0 |
| 2 | 2026-11-09 | DC-88 | 1651.49 | 67.9819 | LVE | 65.517 | 1876.98 | MYR | 18.7142 | 549.713 | BRN | 15.7688 | 469.132 | 1.3891 | 2294.01 |
| 2 | 2026-11-09 | DC-84C | 1710 | 60.8182 | HAR | 77.8689 | 2201.22 | STK | 22.1311 | 666.234 |   |   |   | 0 | 0 |
| 3 | 2026-11-16 | DC-86 | 2440 | 87.7097 | LVE | 62.88 | 2600.06 | LVW | 18.691 | 782.526 | BRN | 18.429 | 791.338 | 0.2247 | 548.294 |
| 3 | 2026-11-16 | DC-82 | 2193.74 | 68.2903 | OP6 | 33.8817 | 1215.99 | STK | 33.2672 | 1286.97 | HAR | 32.851 | 1193.38 | 0 | 0 |
| 4 | 2026-11-23 | DC-88 | 1758.51 | 71.8038 | LVE | 75.3187 | 2248.34 | BRN | 24.6813 | 765.101 |   |   |   | 2.444 | 4297.75 |
| 4 | 2026-11-23 | DC-82 | 1006.26 | 36.1962 | HAR | 56.7201 | 922.363 | STK | 43.2799 | 749.505 |   |   |   | 0 | 0 |
| 5 | 2026-11-30 | DC-86 | 2740 | 97.3871 | LVE | 45.6355 | 2100 | LVW | 32.3747 | 1508.4 | BRN | 21.9897 | 1050.82 | 1.0431 | 2858.01 |
| 5 | 2026-11-30 | DC-84C | 1220 | 45.9697 | HAR | 77.8689 | 1570.46 | STK | 22.1311 | 475.325 |   |   |   | 0 | 0 |
| 6 | 2026-12-07 | DC-88 | 1760 | 71.8571 | LVE | 62.6419 | 1859.06 | BRN | 27.3581 | 843.146 | LVW | 10 | 300.485 | 3.052 | 5371.46 |
| 6 | 2026-12-07 | DC-82 | 2340 | 72.2432 | HAR | 56.7201 | 2144.91 | STK | 43.2799 | 1742.93 |   |   |   | 0 | 0 |
| 7 | 2026-12-14 | DC-86 | 2590 | 92.5484 | LVE | 53.5948 | 2340.94 | LVW | 26.0589 | 1152.44 | BRN | 20.3462 | 922.875 | 0.6672 | 1728.01 |
| 7 | 2026-12-14 | DC-84C | 1110 | 42.6364 | HAR | 77.8689 | 1428.86 | STK | 22.1311 | 432.467 |   |   |   | 0 | 0 |
| 8 | 2026-12-21 | DC-88 | 820 | 38.2857 | LVE | 75.3187 | 1048.41 | BRN | 24.6813 | 356.77 |   |   |   | 2.444 | 2004.06 |
| 8 | 2026-12-21 | DC-82 | 1040 | 37.1081 | HAR | 56.7201 | 953.292 | STK | 43.2799 | 774.637 |   |   |   | 0 | 0 |
|   |   | Total | 27950 | 1026.24 |   |   |   |   |   |   |   |   |   |   | 19408.2 |
| Crudes: LVE = Lavender East, LVW = Lavender West, MYR = Myers Tract, BRN = Brannen, STK = Stuckey Hill, HAR = Harrell, OP6 = Old Pit 6 (pad only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Base weekly**

| Base case: haulage, stocks and late tons by week |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |   |
| Week 4: Thanksgiving: line down Thu and Fri, no hauling Thu to Sun |   |   |   |   |   |   |   |   |   |   |
| Week 8: Christmas: line down Fri to Sun, no hauling after Tue |   |   |   |   |   |   |   |   |   |   |
| Haul, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| LVE  Lavender East |   | 2100 | 2100 | 2100 | 2100 | 2100 | 2100 | 1848.41 | 500 | 14948.4 |
| LVW  Lavender West |   | 0 | 0 | 835.065 | 0 | 300.485 | 1152.44 | 1000 | 0 | 3287.99 |
| MYR  Myers Tract |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BRN  Brannen |   | 0 | 0 | 1548.22 | 181.741 | 843.146 | 922.875 | 356.77 | 900 | 4752.75 |
| STK  Stuckey Hill |   | 333.984 | 1286.97 | 749.505 | 818.259 | 1400 | 432.467 | 774.637 | 600 | 6395.82 |
| HAR  Harrell |   | 1130.76 | 1331.11 | 1500 | 1500 | 1500 | 1428.86 | 953.292 | 800 | 10144 |
| OP6  Old Pit 6 (pad only) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All pits |   | 3564.74 | 4718.08 | 6732.79 | 4600 | 6143.63 | 6036.65 | 4933.11 | 2800 | 39529 |
| Truck fleet limit |   | 6900 | 6900 | 6900 | 4600 | 6900 | 6900 | 6900 | 2800 |   |
| Feed from pad to plant, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| LVE  Lavender East |   | 2224.62 | 1876.98 | 2600.06 | 2248.34 | 2100 | 1859.06 | 2340.94 | 1048.41 | 16298.4 |
| LVW  Lavender West |   | 394.138 | 0 | 782.526 | 0 | 1508.4 | 300.485 | 1152.44 | 0 | 4137.99 |
| MYR  Myers Tract |   | 250.287 | 549.713 | 0 | 0 | 0 | 0 | 0 | 0 | 800 |
| BRN  Brannen |   | 553.572 | 469.132 | 791.338 | 765.101 | 1050.82 | 843.146 | 922.875 | 356.77 | 5752.75 |
| STK  Stuckey Hill |   | 917.75 | 666.234 | 1286.97 | 749.505 | 475.325 | 1742.93 | 432.467 | 774.637 | 7045.82 |
| HAR  Harrell |   | 829.538 | 2201.22 | 1193.38 | 922.363 | 1570.46 | 2144.91 | 1428.86 | 953.292 | 11244 |
| OP6  Old Pit 6 (pad only) |   | 934.009 | 0 | 1215.99 | 0 | 0 | 0 | 0 | 0 | 2150 |
| All crudes |   | 6103.91 | 5763.28 | 7870.26 | 4685.31 | 6705 | 6890.53 | 6277.59 | 3133.11 | 47429 |
| Pad stock at week end, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude | Opening | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Minimum, last week |
| LVE  Lavender East | 2650 | 2525.38 | 2748.4 | 2248.34 | 2100 | 2100 | 2340.94 | 1848.41 | 1300 | 1300 |
| LVW  Lavender West | 1850 | 1455.86 | 1455.86 | 1508.4 | 1508.4 | 300.485 | 1152.44 | 1000 | 1000 | 1000 |
| MYR  Myers Tract | 1500 | 1249.71 | 700 | 700 | 700 | 700 | 700 | 700 | 700 | 700 |
| BRN  Brannen | 1900 | 1346.43 | 877.296 | 1634.18 | 1050.82 | 843.146 | 922.875 | 356.77 | 900 | 900 |
| STK  Stuckey Hill | 1250 | 666.234 | 1286.97 | 749.505 | 818.259 | 1742.93 | 432.467 | 774.637 | 600 | 600 |
| HAR  Harrell | 1900 | 2201.22 | 1331.11 | 1637.73 | 2215.37 | 2144.91 | 1428.86 | 953.292 | 800 | 800 |
| OP6  Old Pit 6 (pad only) | 2150 | 1215.99 | 1215.99 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All crudes | 13200 | 10660.8 | 9615.63 | 8478.15 | 8392.84 | 7831.47 | 6977.59 | 5633.11 | 5300 | 5300 |
| Pad capacity |   | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 |   |
| Product made, t |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 450 | 1651.49 | 0 | 1758.51 | 0 | 1760 | 0 | 820 | 6440 |
| DC-86  No. 2 coating clay |   | 1530 | 0 | 2440 | 0 | 2740 | 0 | 2590 | 0 | 9300 |
| DC-84C  Ceramic casting clay |   | 0 | 1710 | 0 | 0 | 1220 | 0 | 1110 | 0 | 4040 |
| DC-82  Paper filler clay |   | 1590 | 0 | 2193.74 | 1006.26 | 0 | 2340 | 0 | 1040 | 8170 |
| All grades |   | 3570 | 3361.49 | 4633.74 | 2764.77 | 3960 | 4100 | 3700 | 1860 | 27950 |
| Product shipped, t |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 780 | 900 | 640 | 860 | 1100 | 1000 | 760 | 520 | 6560 |
| DC-86  No. 2 coating clay |   | 1180 | 960 | 1340 | 1100 | 1480 | 1260 | 1390 | 800 | 9510 |
| DC-84C  Ceramic casting clay |   | 260 | 810 | 380 | 520 | 740 | 480 | 610 | 300 | 4100 |
| DC-82  Paper filler clay |   | 1150 | 980 | 1060 | 900 | 1240 | 1330 | 1010 | 640 | 8310 |
| All grades |   | 3370 | 3650 | 3420 | 3380 | 4560 | 4070 | 3770 | 2260 | 28480 |
| Late at week end, t (each ton is charged once per week end) |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 20 |
| DC-86  No. 2 coating clay |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DC-84C  Ceramic casting clay |   | 160 | 0 | 0 | 40 | 0 | 0 | 0 | 0 | 200 |
| DC-82  Paper filler clay |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All grades |   | 160 | 0 | 0 | 40 | 20 | 0 | 0 | 0 | 220 |
| Silo stock at week end, t |   |   |   |   |   |   |   |   |   |   |
| Grade | Opening | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Minimum, last week |
| DC-88  No. 1 coating clay  (capacity 1,100) | 420 | 90 | 841.493 | 201.493 | 1100 | 0 | 760 | 0 | 300 | 300 |

… (7 more rows in the original file)

**Sheet: Base orders**

| Base case: shipments by order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |
| Tons of a grade go to the oldest ship-by date first. Orders with late tons are marked. Cancelled orders are not shown. |   |   |   |   |   |   |   |   |   |
| Order | Customer | Grade | Ship by | Tons | Due in week | Shipped in due week, t | Shipped late, t | Late tons shipped in | Late charge, \$ |
| SO-26411 | Ohio Valley Tile | DC-84C | 2026-11-02 | 420 | 1 | 260 | 160 | week 2: 160 t | 1440 |
| SO-26413 | Great Lakes Coated | DC-86 | 2026-11-03 | 600 | 1 | 600 | 0 |   | 0 |
| SO-26416 | Tri-Rivers Board | DC-88 | 2026-11-03 | 310 | 1 | 310 | 0 |   | 0 |
| SO-26417 | Great Lakes Coated | DC-82 | 2026-11-05 | 580 | 1 | 580 | 0 |   | 0 |
| SO-26418 | Altamaha Fine Paper | DC-82 | 2026-11-06 | 570 | 1 | 570 | 0 |   | 0 |
| SO-26419 | Coosa Coated Papers | DC-86 | 2026-11-06 | 580 | 1 | 580 | 0 |   | 0 |
| SO-26423 | Altamaha Fine Paper | DC-88 | 2026-11-06 | 470 | 1 | 470 | 0 |   | 0 |
| SO-26424 | Ohio Valley Tile | DC-84C | 2026-11-09 | 340 | 2 | 340 | 0 |   | 0 |
| SO-26427 | Etowah Sanitaryware | DC-84C | 2026-11-11 | 310 | 2 | 310 | 0 |   | 0 |
| SO-26431 | Tri-Rivers Board | DC-88 | 2026-11-11 | 370 | 2 | 370 | 0 |   | 0 |
| SO-26433 | Tri-Rivers Board | DC-86 | 2026-11-12 | 420 | 2 | 420 | 0 |   | 0 |
| SO-26435 | Altamaha Fine Paper | DC-82 | 2026-11-13 | 570 | 2 | 570 | 0 |   | 0 |
| SO-26439 | Great Lakes Coated | DC-82 | 2026-11-13 | 410 | 2 | 410 | 0 |   | 0 |
| SO-26443 | Great Lakes Coated | DC-86 | 2026-11-13 | 540 | 2 | 540 | 0 |   | 0 |
| SO-26445 | Coosa Coated Papers | DC-88 | 2026-11-13 | 530 | 2 | 530 | 0 |   | 0 |
| SO-26449 | Altamaha Fine Paper | DC-88 | 2026-11-16 | 310 | 3 | 310 | 0 |   | 0 |
| SO-26452 | Coosa Coated Papers | DC-86 | 2026-11-17 | 580 | 3 | 580 | 0 |   | 0 |
| SO-26455 | Ohio Valley Tile | DC-84C | 2026-11-18 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26459 | Chattahoochee Packaging | DC-86 | 2026-11-18 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26461 | Chattahoochee Packaging | DC-82 | 2026-11-19 | 510 | 3 | 510 | 0 |   | 0 |
| SO-26466 | Altamaha Fine Paper | DC-82 | 2026-11-20 | 550 | 3 | 550 | 0 |   | 0 |
| SO-26470 | Great Lakes Coated | DC-86 | 2026-11-20 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26473 | Tri-Rivers Board | DC-88 | 2026-11-20 | 330 | 3 | 330 | 0 |   | 0 |
| SO-26477 | Etowah Sanitaryware | DC-84C | 2026-11-23 | 270 | 4 | 270 | 0 |   | 0 |
| SO-26481 | Coosa Coated Papers | DC-88 | 2026-11-23 | 500 | 4 | 500 | 0 |   | 0 |
| SO-26485 | Great Lakes Coated | DC-82 | 2026-11-24 | 380 | 4 | 380 | 0 |   | 0 |
| SO-26487 | Ohio Valley Tile | DC-84C | 2026-11-24 | 290 | 4 | 250 | 40 | week 5: 40 t | 360 |
| SO-26488 | Tri-Rivers Board | DC-86 | 2026-11-24 | 590 | 4 | 590 | 0 |   | 0 |
| SO-26491 | Chattahoochee Packaging | DC-82 | 2026-11-25 | 520 | 4 | 520 | 0 |   | 0 |
| SO-26494 | Chattahoochee Packaging | DC-86 | 2026-11-25 | 510 | 4 | 510 | 0 |   | 0 |
| SO-26497 | Tri-Rivers Board | DC-88 | 2026-11-25 | 360 | 4 | 360 | 0 |   | 0 |
| SO-26498 | Coosa Coated Papers | DC-86 | 2026-11-30 | 480 | 5 | 480 | 0 |   | 0 |
| SO-26500 | Coosa Coated Papers | DC-88 | 2026-11-30 | 460 | 5 | 460 | 0 |   | 0 |
| SO-26501 | Great Lakes Coated | DC-82 | 2026-12-01 | 470 | 5 | 470 | 0 |   | 0 |
| SO-26504 | Great Lakes Coated | DC-86 | 2026-12-01 | 370 | 5 | 370 | 0 |   | 0 |
| SO-26508 | Altamaha Fine Paper | DC-82 | 2026-12-02 | 310 | 5 | 310 | 0 |   | 0 |
| SO-26509 | Chattahoochee Packaging | DC-82 | 2026-12-02 | 460 | 5 | 460 | 0 |   | 0 |
| SO-26510 | Tri-Rivers Board | DC-88 | 2026-12-02 | 660 | 5 | 640 | 20 | week 6: 20 t | 280 |
| SO-26513 | Ohio Valley Tile | DC-84C | 2026-12-03 | 420 | 5 | 420 | 0 |   | 0 |
| SO-26515 | Chattahoochee Packaging | DC-86 | 2026-12-03 | 630 | 5 | 630 | 0 |   | 0 |
| SO-26517 | Etowah Sanitaryware | DC-84C | 2026-12-04 | 280 | 5 | 280 | 0 |   | 0 |
| SO-26521 | Altamaha Fine Paper | DC-82 | 2026-12-07 | 490 | 6 | 490 | 0 |   | 0 |
| SO-26524 | Great Lakes Coated | DC-82 | 2026-12-07 | 390 | 6 | 390 | 0 |   | 0 |
| SO-26527 | Coosa Coated Papers | DC-86 | 2026-12-07 | 480 | 6 | 480 | 0 |   | 0 |
| SO-26530 | Chattahoochee Packaging | DC-82 | 2026-12-08 | 450 | 6 | 450 | 0 |   | 0 |
| SO-26534 | Etowah Sanitaryware | DC-84C | 2026-12-09 | 480 | 6 | 480 | 0 |   | 0 |
| SO-26537 | Great Lakes Coated | DC-86 | 2026-12-10 | 400 | 6 | 400 | 0 |   | 0 |
| SO-26538 | Coosa Coated Papers | DC-88 | 2026-12-10 | 540 | 6 | 540 | 0 |   | 0 |
| SO-26540 | Chattahoochee Packaging | DC-86 | 2026-12-11 | 380 | 6 | 380 | 0 |   | 0 |
| SO-26544 | Altamaha Fine Paper | DC-88 | 2026-12-11 | 440 | 6 | 440 | 0 |   | 0 |
| SO-26545 | Chattahoochee Packaging | DC-82 | 2026-12-14 | 630 | 7 | 630 | 0 |   | 0 |
| SO-26546 | Coosa Coated Papers | DC-86 | 2026-12-14 | 660 | 7 | 660 | 0 |   | 0 |
| SO-26547 | Tri-Rivers Board | DC-88 | 2026-12-14 | 450 | 7 | 450 | 0 |   | 0 |
| SO-26552 | Ohio Valley Tile | DC-84C | 2026-12-15 | 370 | 7 | 370 | 0 |   | 0 |
| SO-26555 | Altamaha Fine Paper | DC-88 | 2026-12-15 | 310 | 7 | 310 | 0 |   | 0 |
| SO-26558 | Chattahoochee Packaging | DC-86 | 2026-12-16 | 360 | 7 | 360 | 0 |   | 0 |

… (11 more rows in the original file)

**Sheet: Base check**

| Base case: check of the plan against the rules |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |
| Recalculated from the plan (wet tons fed and hauled, leach rates, shipments) by code separate from the model. Viscosity and leach gain are in their original, nonlinear form. |   |   |   |   |   |   |   |   |
| Violations up to 0.001 units (cost: \$1) are rounding in the solver. |   |   |   |   |   |   |   |   |
| Rule | Equation | Unit | Places checked | Largest violation | Value at the tightest place | Limit there | Tightest place | Result |
| One campaign per grade and week | - | campaigns | 17 | 0 | 1 | 1 | DC-88, week 1 | OK |
| Line hours | 3 | hours | 8 | 0 | 108 | 108 | week 4 | OK |
| Smallest campaign | 4 | product t | 17 | 0 | 450 | 450 | DC-88, week 1 | OK |
| Hoppers | 6 | crudes | 17 | 0 | 3 | 3 | DC-88, week 1 | OK |
| Smallest share of a crude | 8 | % of dry feed | 43 | 0 | 10 | 10 | BRN in DC-88, week 1 | OK |
| Brightness, min | 9 | points | 17 | 0 | 84 | 84 | DC-84C, week 5 | OK |
| Fines, min | 10 | % &lt; 2 micron | 17 | 0 | 79 | 79 | DC-88, week 4 | OK |
| Viscosity, max | 12 | cP | 17 | 0 | 430 | 430 | DC-82, week 4 | OK |
| Leach limit | 14 | lb per product t | 17 | 0 | 0 | 0 | DC-84C, week 2 | OK |
| Fines, max | 11 | % &lt; 2 micron | 3 | 0 | 69.68 | 74 | DC-84C, week 2 | OK |
| Haul limit of the pit | 15 | wet t | 56 | 0 | 2100 | 2100 | LVE, week 1 | OK |
| Feed from last week's pad stock only | 17 | wet t | 56 | 0 | 1428.86 | 1428.86 | HAR, week 7 | OK |
| Pad stock not negative | 26 | wet t | 56 | 0 | 0 | 0 | OP6, week 3 | OK |
| Truck fleet limit | 16 | wet t | 8 | 0 | 4600 | 4600 | week 4 | OK |
| Pad capacity | 19 | wet t | 8 | 0 | 10660.8 | 14500 | week 1 | OK |
| Minimum pad stock, last week | 20 | wet t | 7 | 0 | 800 | 800 | HAR | OK |
| Silo stock not negative | 26 | t | 32 | 0 | 0 | 0 | DC-86, week 4 | OK |
| Silo capacity | 22 | t | 32 | 0 | 1100 | 1100 | DC-88, week 4 | OK |
| Minimum silo stock, last week | 23 | t | 4 | 0 | 400 | 400 | DC-86 | OK |
| No order shipped early | 24 | t | 66 | 0 | 0 | 0 | SO-26411 | OK |
| Every order shipped in full | 25 | t | 66 | 0 | 280 | 280 | SO-26517 | OK |
| No order shipped more than ordered | 24 | t | 66 | 0 | 420 | 420 | SO-26411 | OK |
| Cost recalculated = cost in the solver | 1 | \$ | 1 | 0 | 0 | 0 | total | OK |
| Cost recalculated from the plan, \$ |   |   |   |   |   |   |   |   |
| Cost item | \$ |   |   |   |   |   |   |   |
| Mining and haulage | 422237 |   |   |   |   |   |   |   |
| Processing | 1159235 |   |   |   |   |   |   |   |
| Leach chemical | 21737.1 |   |   |   |   |   |   |   |
| Wash-downs | 65450 |   |   |   |   |   |   |   |
| Pad holding | 5031.17 |   |   |   |   |   |   |   |
| Silo holding | 7511.29 |   |   |   |   |   |   |   |
| Late charges | 2080 |   |   |   |   |   |   |   |
| Total | 1,683,281.88 |   |   |   |   |   |   |   |
| Objective reported by the solver | 1,683,281.88 |   |   |   |   |   |   |   |

**Sheet: LAV-CLOSED campaigns**

| Case 2: Lavender Road bridge closure: campaigns, blends and leach rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share = % of dry feed. Load = wet tons taken from the pile over the whole campaign. Order of campaigns within a week is free. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week | Monday | Grade | Product, t | Line hours incl. wash-down | Crude 1 | Share, % | Load, wet t | Crude 2 | Share, % | Load, wet t | Crude 3 | Share, % | Load, wet t | Leach, lb per product t | Leach chemical, lb |
| 1 | 2026-11-02 | DC-88 | 450 | 25.0714 | LVE | 53.0629 | 400.626 | BRN | 29.3807 | 230.356 | LVW | 17.5564 | 134.208 | 3.506 | 1577.72 |
| 1 | 2026-11-02 | DC-86 | 1565.57 | 59.5022 | LVW | 55.9564 | 1516.65 | MYR | 29.6693 | 814.342 | BRN | 14.3743 | 399.592 | 0.884 | 1383.89 |
| 1 | 2026-11-02 | DC-82 | 2165.62 | 67.5303 | OP6 | 35.855 | 1272.14 | STK | 32.6841 | 1250 | HAR | 31.4609 | 1129.85 | 0 | 0 |
| 2 | 2026-11-09 | DC-88 | 1450 | 60.7857 | LVE | 75.3187 | 1853.9 | BRN | 24.6813 | 630.874 |   |   |   | 2.444 | 3543.77 |
| 2 | 2026-11-09 | DC-84C | 1710 | 60.8182 | HAR | 77.8689 | 2201.22 | STK | 22.1311 | 666.234 |   |   |   | 0 | 0 |
| 3 | 2026-11-16 | DC-86 | 2404.43 | 86.5623 | LVW | 59.4282 | 2361.9 | BRN | 40.5718 | 1653.82 |   |   |   | 3.5598 | 8559.18 |
| 3 | 2026-11-16 | DC-82 | 2084.38 | 65.3345 | HAR | 38.4788 | 1320.45 | STK | 35.628 | 1302.01 | OP6 | 25.8933 | 877.855 | 0 | 0 |
| 4 | 2026-11-23 | DC-88 | 1960 | 79 | LVE | 42.5327 | 1391.01 | BRN | 31.6042 | 1073.35 | LVW | 25.8632 | 856.417 | 4 | 7840 |
| 5 | 2026-11-30 | DC-86 | 2740 | 97.3871 | BRN | 45.3517 | 2143.76 | LVE | 40.6473 | 1850.22 | HAR | 14.001 | 629.536 | 2.8897 | 7917.75 |
| 5 | 2026-11-30 | DC-84C | 1220 | 45.9697 | HAR | 77.8689 | 1570.46 | STK | 22.1311 | 475.325 |   |   |   | 0 | 0 |
| 6 | 2026-12-07 | DC-88 | 1760 | 71.8571 | LVE | 46.1154 | 1354.25 | BRN | 34.3504 | 1047.55 | LVW | 19.5342 | 580.82 | 4 | 7040 |
| 6 | 2026-12-07 | DC-82 | 2780.29 | 84.1429 | HAR | 56.7201 | 2548.48 | STK | 43.2799 | 2070.88 |   |   |   | 0 | 0 |
| 7 | 2026-12-14 | DC-86 | 2590 | 92.5484 | LVE | 48.2137 | 2100 | LVW | 30.3289 | 1337.52 | BRN | 21.4574 | 970.544 | 0.9217 | 2387.08 |
| 7 | 2026-12-14 | DC-84C | 1110 | 42.6364 | HAR | 77.8689 | 1428.86 | STK | 22.1311 | 432.467 |   |   |   | 0 | 0 |
| 8 | 2026-12-21 | DC-88 | 820 | 38.2857 | LVE | 75.3187 | 1048.41 | BRN | 24.6813 | 356.77 |   |   |   | 2.444 | 2004.06 |
| 8 | 2026-12-21 | DC-82 | 1139.71 | 39.8031 | HAR | 56.7201 | 1044.69 | STK | 43.2799 | 848.909 |   |   |   | 0 | 0 |
|   |   | Total | 27950 | 1017.24 |   |   |   |   |   |   |   |   |   |   | 42253.5 |
| Crudes: LVE = Lavender East, LVW = Lavender West, MYR = Myers Tract, BRN = Brannen, STK = Stuckey Hill, HAR = Harrell, OP6 = Old Pit 6 (pad only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: LAV-CLOSED weekly**

| Case 2: Lavender Road bridge closure: haulage, stocks and late tons by week |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |   |
| Week 4: Thanksgiving: line down Thu and Fri, no hauling Thu to Sun |   |   |   |   |   |   |   |   |   |   |
| Week 8: Christmas: line down Fri to Sun, no hauling after Tue |   |   |   |   |   |   |   |   |   |   |
| Haul, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| LVE  Lavender East |   | 2100 | 2100 | 0 | 0 | 0 | 2100 | 1048.41 | 1300 | 8648.41 |
| LVW  Lavender West |   | 1800 | 1800 | 0 | 0 | 0 | 1337.52 | 363.252 | 636.749 | 5937.52 |
| MYR  Myers Tract |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14.3425 | 14.3425 |
| BRN  Brannen |   | 100 | 931.756 | 1600 | 1600 | 1047.55 | 970.544 | 1256.77 | 0 | 7506.62 |
| STK  Stuckey Hill |   | 1400 | 568.244 | 0 | 1146.2 | 1400 | 432.467 | 1400 | 48.909 | 6395.82 |
| HAR  Harrell |   | 1500 | 1500 | 1500 | 1500 | 1500 | 1428.86 | 1044.69 | 800 | 10773.6 |
| OP6  Old Pit 6 (pad only) |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All pits |   | 6900 | 6900 | 3100 | 4246.2 | 3947.55 | 6269.39 | 5113.12 | 2800 | 39276.3 |
| Truck fleet limit |   | 6900 | 6900 | 6900 | 4600 | 6900 | 6900 | 6900 | 2800 |   |
| LVE: haul limit changed in this case: week 3: 0, week 4: 0, week 5: 0 |   |   |   |   |   |   |   |   |   |   |
| LVW: haul limit changed in this case: week 3: 0, week 4: 0, week 5: 0 |   |   |   |   |   |   |   |   |   |   |
| Feed from pad to plant, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| LVE  Lavender East |   | 400.626 | 1853.9 | 0 | 1391.01 | 1850.22 | 1354.25 | 2100 | 1048.41 | 9998.41 |
| LVW  Lavender West |   | 1650.86 | 0 | 2361.9 | 856.417 | 0 | 580.82 | 1337.52 | 0 | 6787.52 |
| MYR  Myers Tract |   | 814.342 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 814.342 |
| BRN  Brannen |   | 629.949 | 630.874 | 1653.82 | 1073.35 | 2143.76 | 1047.55 | 970.544 | 356.77 | 8506.62 |
| STK  Stuckey Hill |   | 1250 | 666.234 | 1302.01 | 0 | 475.325 | 2070.88 | 432.467 | 848.909 | 7045.82 |
| HAR  Harrell |   | 1129.85 | 2201.22 | 1320.45 | 0 | 2200 | 2548.48 | 1428.86 | 1044.69 | 11873.6 |
| OP6  Old Pit 6 (pad only) |   | 1272.14 | 0 | 877.855 | 0 | 0 | 0 | 0 | 0 | 2150 |
| All crudes |   | 7147.78 | 5352.22 | 7516.04 | 3320.79 | 6669.3 | 7601.98 | 6269.39 | 3298.78 | 47176.3 |
| Pad stock at week end, wet t |   |   |   |   |   |   |   |   |   |   |
| Crude | Opening | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Minimum, last week |
| LVE  Lavender East | 2650 | 4349.37 | 4595.48 | 4595.48 | 3204.46 | 1354.25 | 2100 | 1048.41 | 1300 | 1300 |
| LVW  Lavender West | 1850 | 1999.14 | 3799.14 | 1437.24 | 580.82 | 580.82 | 1337.52 | 363.252 | 1000 | 1000 |
| MYR  Myers Tract | 1500 | 685.658 | 685.658 | 685.658 | 685.658 | 685.658 | 685.658 | 685.658 | 700 | 700 |
| BRN  Brannen | 1900 | 1370.05 | 1670.93 | 1617.11 | 2143.76 | 1047.55 | 970.544 | 1256.77 | 900 | 900 |
| STK  Stuckey Hill | 1250 | 1400 | 1302.01 | 0 | 1146.2 | 2070.88 | 432.467 | 1400 | 600 | 600 |
| HAR  Harrell | 1900 | 2270.15 | 1568.93 | 1748.48 | 3248.48 | 2548.48 | 1428.86 | 1044.69 | 800 | 800 |
| OP6  Old Pit 6 (pad only) | 2150 | 877.855 | 877.855 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All crudes | 13200 | 12952.2 | 14500 | 10084 | 11009.4 | 8287.63 | 6955.05 | 5798.78 | 5300 | 5300 |
| Pad capacity |   | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 | 14500 |   |
| Product made, t |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 450 | 1450 | 0 | 1960 | 0 | 1760 | 0 | 820 | 6440 |
| DC-86  No. 2 coating clay |   | 1565.57 | 0 | 2404.43 | 0 | 2740 | 0 | 2590 | 0 | 9300 |
| DC-84C  Ceramic casting clay |   | 0 | 1710 | 0 | 0 | 1220 | 0 | 1110 | 0 | 4040 |
| DC-82  Paper filler clay |   | 2165.62 | 0 | 2084.38 | 0 | 0 | 2780.29 | 0 | 1139.71 | 8170 |
| All grades |   | 4181.19 | 3160 | 4488.81 | 1960 | 3960 | 4540.29 | 3700 | 1959.71 | 27950 |
| Product shipped, t |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 780 | 900 | 640 | 860 | 1100 | 1000 | 760 | 520 | 6560 |
| DC-86  No. 2 coating clay |   | 1180 | 960 | 1340 | 1100 | 1480 | 1260 | 1390 | 800 | 9510 |
| DC-84C  Ceramic casting clay |   | 260 | 810 | 380 | 520 | 740 | 480 | 610 | 300 | 4100 |
| DC-82  Paper filler clay |   | 1150 | 980 | 1060 | 900 | 700 | 1870 | 910.286 | 739.714 | 8310 |
| All grades |   | 3370 | 3650 | 3420 | 3380 | 4020 | 4610 | 3670.29 | 2359.71 | 28480 |
| Late at week end, t (each ton is charged once per week end) |   |   |   |   |   |   |   |   |   |   |
| Grade |   | Wk 1<br>2 Nov | Wk 2<br>9 Nov | Wk 3<br>16 Nov | Wk 4<br>23 Nov | Wk 5<br>30 Nov | Wk 6<br>7 Dec | Wk 7<br>14 Dec | Wk 8<br>21 Dec | Sum |
| DC-88  No. 1 coating clay |   | 0 | 0 | 0 | 0 | 20 | 0 | 0 | 0 | 20 |
| DC-86  No. 2 coating clay |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DC-84C  Ceramic casting clay |   | 160 | 0 | 0 | 40 | 0 | 0 | 0 | 0 | 200 |
| DC-82  Paper filler clay |   | 0 | 0 | 0 | 0 | 540 | 0 | 99.7143 | 0 | 639.714 |
| All grades |   | 160 | 0 | 0 | 40 | 560 | 0 | 99.7143 | 0 | 859.714 |
| Silo stock at week end, t |   |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: LAV-CLOSED orders**

| Case 2: Lavender Road bridge closure: shipments by order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |   |
| Tons of a grade go to the oldest ship-by date first. Orders with late tons are marked. Cancelled orders are not shown. |   |   |   |   |   |   |   |   |   |
| Order | Customer | Grade | Ship by | Tons | Due in week | Shipped in due week, t | Shipped late, t | Late tons shipped in | Late charge, \$ |
| SO-26411 | Ohio Valley Tile | DC-84C | 2026-11-02 | 420 | 1 | 260 | 160 | week 2: 160 t | 1440 |
| SO-26413 | Great Lakes Coated | DC-86 | 2026-11-03 | 600 | 1 | 600 | 0 |   | 0 |
| SO-26416 | Tri-Rivers Board | DC-88 | 2026-11-03 | 310 | 1 | 310 | 0 |   | 0 |
| SO-26417 | Great Lakes Coated | DC-82 | 2026-11-05 | 580 | 1 | 580 | 0 |   | 0 |
| SO-26418 | Altamaha Fine Paper | DC-82 | 2026-11-06 | 570 | 1 | 570 | 0 |   | 0 |
| SO-26419 | Coosa Coated Papers | DC-86 | 2026-11-06 | 580 | 1 | 580 | 0 |   | 0 |
| SO-26423 | Altamaha Fine Paper | DC-88 | 2026-11-06 | 470 | 1 | 470 | 0 |   | 0 |
| SO-26424 | Ohio Valley Tile | DC-84C | 2026-11-09 | 340 | 2 | 340 | 0 |   | 0 |
| SO-26427 | Etowah Sanitaryware | DC-84C | 2026-11-11 | 310 | 2 | 310 | 0 |   | 0 |
| SO-26431 | Tri-Rivers Board | DC-88 | 2026-11-11 | 370 | 2 | 370 | 0 |   | 0 |
| SO-26433 | Tri-Rivers Board | DC-86 | 2026-11-12 | 420 | 2 | 420 | 0 |   | 0 |
| SO-26435 | Altamaha Fine Paper | DC-82 | 2026-11-13 | 570 | 2 | 570 | 0 |   | 0 |
| SO-26439 | Great Lakes Coated | DC-82 | 2026-11-13 | 410 | 2 | 410 | 0 |   | 0 |
| SO-26443 | Great Lakes Coated | DC-86 | 2026-11-13 | 540 | 2 | 540 | 0 |   | 0 |
| SO-26445 | Coosa Coated Papers | DC-88 | 2026-11-13 | 530 | 2 | 530 | 0 |   | 0 |
| SO-26449 | Altamaha Fine Paper | DC-88 | 2026-11-16 | 310 | 3 | 310 | 0 |   | 0 |
| SO-26452 | Coosa Coated Papers | DC-86 | 2026-11-17 | 580 | 3 | 580 | 0 |   | 0 |
| SO-26455 | Ohio Valley Tile | DC-84C | 2026-11-18 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26459 | Chattahoochee Packaging | DC-86 | 2026-11-18 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26461 | Chattahoochee Packaging | DC-82 | 2026-11-19 | 510 | 3 | 510 | 0 |   | 0 |
| SO-26466 | Altamaha Fine Paper | DC-82 | 2026-11-20 | 550 | 3 | 550 | 0 |   | 0 |
| SO-26470 | Great Lakes Coated | DC-86 | 2026-11-20 | 380 | 3 | 380 | 0 |   | 0 |
| SO-26473 | Tri-Rivers Board | DC-88 | 2026-11-20 | 330 | 3 | 330 | 0 |   | 0 |
| SO-26477 | Etowah Sanitaryware | DC-84C | 2026-11-23 | 270 | 4 | 270 | 0 |   | 0 |
| SO-26481 | Coosa Coated Papers | DC-88 | 2026-11-23 | 500 | 4 | 500 | 0 |   | 0 |
| SO-26485 | Great Lakes Coated | DC-82 | 2026-11-24 | 380 | 4 | 380 | 0 |   | 0 |
| SO-26487 | Ohio Valley Tile | DC-84C | 2026-11-24 | 290 | 4 | 250 | 40 | week 5: 40 t | 360 |
| SO-26488 | Tri-Rivers Board | DC-86 | 2026-11-24 | 590 | 4 | 590 | 0 |   | 0 |
| SO-26491 | Chattahoochee Packaging | DC-82 | 2026-11-25 | 520 | 4 | 520 | 0 |   | 0 |
| SO-26494 | Chattahoochee Packaging | DC-86 | 2026-11-25 | 510 | 4 | 510 | 0 |   | 0 |
| SO-26497 | Tri-Rivers Board | DC-88 | 2026-11-25 | 360 | 4 | 360 | 0 |   | 0 |
| SO-26498 | Coosa Coated Papers | DC-86 | 2026-11-30 | 480 | 5 | 480 | 0 |   | 0 |
| SO-26500 | Coosa Coated Papers | DC-88 | 2026-11-30 | 460 | 5 | 460 | 0 |   | 0 |
| SO-26501 | Great Lakes Coated | DC-82 | 2026-12-01 | 470 | 5 | 470 | 0 |   | 0 |
| SO-26504 | Great Lakes Coated | DC-86 | 2026-12-01 | 370 | 5 | 370 | 0 |   | 0 |
| SO-26508 | Altamaha Fine Paper | DC-82 | 2026-12-02 | 310 | 5 | 230 | 80 | week 6: 80 t | 480 |
| SO-26509 | Chattahoochee Packaging | DC-82 | 2026-12-02 | 460 | 5 | 0 | 460 | week 6: 460 t | 2760 |
| SO-26510 | Tri-Rivers Board | DC-88 | 2026-12-02 | 660 | 5 | 640 | 20 | week 6: 20 t | 280 |
| SO-26513 | Ohio Valley Tile | DC-84C | 2026-12-03 | 420 | 5 | 420 | 0 |   | 0 |
| SO-26515 | Chattahoochee Packaging | DC-86 | 2026-12-03 | 630 | 5 | 630 | 0 |   | 0 |
| SO-26517 | Etowah Sanitaryware | DC-84C | 2026-12-04 | 280 | 5 | 280 | 0 |   | 0 |
| SO-26521 | Altamaha Fine Paper | DC-82 | 2026-12-07 | 490 | 6 | 490 | 0 |   | 0 |
| SO-26524 | Great Lakes Coated | DC-82 | 2026-12-07 | 390 | 6 | 390 | 0 |   | 0 |
| SO-26527 | Coosa Coated Papers | DC-86 | 2026-12-07 | 480 | 6 | 480 | 0 |   | 0 |
| SO-26530 | Chattahoochee Packaging | DC-82 | 2026-12-08 | 450 | 6 | 450 | 0 |   | 0 |
| SO-26534 | Etowah Sanitaryware | DC-84C | 2026-12-09 | 480 | 6 | 480 | 0 |   | 0 |
| SO-26537 | Great Lakes Coated | DC-86 | 2026-12-10 | 400 | 6 | 400 | 0 |   | 0 |
| SO-26538 | Coosa Coated Papers | DC-88 | 2026-12-10 | 540 | 6 | 540 | 0 |   | 0 |
| SO-26540 | Chattahoochee Packaging | DC-86 | 2026-12-11 | 380 | 6 | 380 | 0 |   | 0 |
| SO-26544 | Altamaha Fine Paper | DC-88 | 2026-12-11 | 440 | 6 | 440 | 0 |   | 0 |
| SO-26545 | Chattahoochee Packaging | DC-82 | 2026-12-14 | 630 | 7 | 630 | 0 |   | 0 |
| SO-26546 | Coosa Coated Papers | DC-86 | 2026-12-14 | 660 | 7 | 660 | 0 |   | 0 |
| SO-26547 | Tri-Rivers Board | DC-88 | 2026-12-14 | 450 | 7 | 450 | 0 |   | 0 |
| SO-26552 | Ohio Valley Tile | DC-84C | 2026-12-15 | 370 | 7 | 370 | 0 |   | 0 |
| SO-26555 | Altamaha Fine Paper | DC-88 | 2026-12-15 | 310 | 7 | 310 | 0 |   | 0 |
| SO-26558 | Chattahoochee Packaging | DC-86 | 2026-12-16 | 360 | 7 | 360 | 0 |   | 0 |

… (11 more rows in the original file)

**Sheet: LAV-CLOSED check**

| Case 2: Lavender Road bridge closure: check of the plan against the rules |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Deep Creek Clay Company. 8 weeks, Mon 2 Nov 2026 to Sun 27 Dec 2026. Short tons. Data: DCC\_planning\_data\_2026-11-02.xlsx |   |   |   |   |   |   |   |   |
| Recalculated from the plan (wet tons fed and hauled, leach rates, shipments) by code separate from the model. Viscosity and leach gain are in their original, nonlinear form. |   |   |   |   |   |   |   |   |
| Violations up to 0.001 units (cost: \$1) are rounding in the solver. |   |   |   |   |   |   |   |   |
| Rule | Equation | Unit | Places checked | Largest violation | Value at the tightest place | Limit there | Tightest place | Result |
| One campaign per grade and week | - | campaigns | 16 | 0 | 1 | 1 | DC-88, week 1 | OK |
| Line hours | 3 | hours | 8 | 0 | 156 | 156 | week 6 | OK |
| Smallest campaign | 4 | product t | 16 | 0 | 450 | 450 | DC-88, week 1 | OK |
| Hoppers | 6 | crudes | 16 | 0 | 3 | 3 | DC-88, week 1 | OK |
| Smallest share of a crude | 8 | % of dry feed | 40 | 0 | 14.001 | 10 | HAR in DC-86, week 5 | OK |
| Brightness, min | 9 | points | 16 | 0 | 82.5 | 82.5 | DC-82, week 1 | OK |
| Fines, min | 10 | % &lt; 2 micron | 16 | 0 | 79 | 79 | DC-88, week 4 | OK |
| Viscosity, max | 12 | cP | 16 | 0 | 430 | 430 | DC-82, week 8 | OK |
| Leach limit | 14 | lb per product t | 16 | 0 | 0 | 0 | DC-84C, week 2 | OK |
| Fines, max | 11 | % &lt; 2 micron | 3 | 0 | 69.68 | 74 | DC-84C, week 7 | OK |
| Haul limit of the pit | 15 | wet t | 56 | 0 | 1600 | 1600 | BRN, week 3 | OK |
| Feed from last week's pad stock only | 17 | wet t | 56 | 0 | 580.82 | 580.82 | LVW, week 6 | OK |
| Pad stock not negative | 26 | wet t | 56 | 0 | 0 | 0 | STK, week 3 | OK |
| Truck fleet limit | 16 | wet t | 8 | 0 | 6900 | 6900 | week 1 | OK |
| Pad capacity | 19 | wet t | 8 | 0 | 14500 | 14500 | week 2 | OK |
| Minimum pad stock, last week | 20 | wet t | 7 | 0 | 1000 | 1000 | LVW | OK |
| Silo stock not negative | 26 | t | 32 | 0 | 0 | 0 | DC-82, week 5 | OK |
| Silo capacity | 22 | t | 32 | 0 | 1100 | 1100 | DC-88, week 4 | OK |
| Minimum silo stock, last week | 23 | t | 4 | 0 | 400 | 400 | DC-82 | OK |
| No order shipped early | 24 | t | 66 | 0 | 0 | 0 | SO-26411 | OK |
| Every order shipped in full | 25 | t | 66 | 0 | 420 | 420 | SO-26411 | OK |
| No order shipped more than ordered | 24 | t | 66 | 0 | 420 | 420 | SO-26411 | OK |
| Cost recalculated = cost in the solver | 1 | \$ | 1 | 0 | 0 | 0 | total | OK |
| Cost recalculated from the plan, \$ |   |   |   |   |   |   |   |   |
| Cost item | \$ |   |   |   |   |   |   |   |
| Mining and haulage | 404321 |   |   |   |   |   |   |   |
| Processing | 1159235 |   |   |   |   |   |   |   |
| Leach chemical | 47323.9 |   |   |   |   |   |   |   |
| Wash-downs | 61600 |   |   |   |   |   |   |   |
| Pad holding | 5990.96 |   |   |   |   |   |   |   |
| Silo holding | 7696.18 |   |   |   |   |   |   |   |
| Late charges | 5918.29 |   |   |   |   |   |   |   |
| Total | 1,692,085.03 |   |   |   |   |   |   |   |
| Objective reported by the solver | 1,692,085.03 |   |   |   |   |   |   |   |
