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
                sh.ws.row_dimensions[sh.head([what] + wk + ["Sum"])].height = 32
                for name, v in rows.items():
                    sh.row([name] + v + [sum(v)], "+#,##0;-#,##0;0",
                           marks=[k + 2 for k, x in enumerate(v) if abs(x) >= 10])
                sh.gap()

    sh.block("Solution quality")
    sh.ws.row_dimensions[sh.head(["Item"] + heads)].height = 62
    sh.row(["Objective, $"] + [s.objective for s, _, _ in solved], "#,##0.00")
    sh.row(["Lower bound on the cost of any plan, $"] + [s.bound for s, _, _ in solved], "#,##0.00")
    sh.row(["Relative gap"] + [s.gap for s, _, _ in solved], "0.0000%")
    sh.row(["Required gap reached"] + ["yes" if s.gap <= REQUIRED_GAP else "NO" for s, _, _ in solved])
    sh.row(["All checks passed"] + ["yes" if all(e["ok"] for e in c) else "NO" for _, _, c in solved])
    sh.row(["Solve time, seconds"] + [s.seconds for s, _, _ in solved], T0)
    if based:
        for s, _, _ in solved[1:]:
            low, high = s.bound - solved[0][0].objective, s.objective - solved[0][0].bound
            sh.gap()
            text = (f"With these gaps, the true cost of {s.case.code} over the base case lies between "
                    f"${low:,.0f} and ${high:,.0f}." if high - low >= 1 else
                    f"The gaps are so small that the cost of {s.case.code} over the base case, "
                    f"${s.objective - solved[0][0].objective:,.0f}, is exact to the dollar.")
            sh.ws.cell(sh.r, 1, text).font = font()
            sh.r += 1
    if data.notices:
        sh.gap()
        sh.block("Notes from reading the data")
        for note in data.notices:
            sh.ws.cell(sh.r, 1, note).font = font()
            sh.r += 1
    sh.ws.freeze_panes = "B4"


def write_campaigns(book, data, sol, r):
    I, G, hop = data.crudes, data.grades, int(data.plant["hoppers"])
    sh = Sheet(book, f"{short(sol.case)} campaigns", f"{sol.case.title}: campaigns, blends and leach rates",
               [horizon(data), "Share = % of dry feed. Load = wet tons taken from the pile over the whole campaign. "
                "Order of campaigns within a week is free."],
               [6, 14, 10, 11, 11] + [8, 9, 10] * hop + [10, 11, 11, 11, 11, 11, 11])
    heads = ["Week", "Monday", "Grade", "Product, t", "Line hours incl. wash-down"]
    for h in range(1, hop + 1):
        heads += [f"Crude {h}", "Share, %", "Load, wet t"]
    heads += ["Leach, lb per product t", "Leach chemical, lb", "Expected brightness", "Expected fines, %",
              "Expected viscosity, cP", "Brightness / fines limits", "Viscosity limit, cP"]
    sh.ws.row_dimensions[sh.head(heads)].height = 48
    fmt = [T0, None, None, T0, T1] + [None, T1, T0] * hop + [T2, T0, T1, T1, T0, None, T0]
    total = {}
    for k, t in enumerate(data.weeks):
        camps = [c for c in r["camp"] if c["week"] == t]
        for c in camps:
            q = G[c["grade"]]
            row = [t, data.monday[t], c["grade"], c["product"], c["wash_h"] + c["run_h"]]
            blend = sorted(c["share"], key=c["share"].get, reverse=True)
            for h in range(hop):
                row += [blend[h], c["share"][blend[h]], c["feed"][blend[h]]] if h < len(blend) else ["", "", ""]
            lim = [f'{q["bright_min"]:g}' if q["bright_min"] is not None else "-"]
            lo, hi = q["fines_min"], q["fines_max"]
            lim.append(f"{lo:g}-{hi:g}" if lo is not None and hi is not None else
                       f"{lo:g}+" if lo is not None else f"max {hi:g}" if hi is not None else "-")
            row += [c["leach"], c["leach_lb"], c["bright"], c["fines"], c["visc"], " / ".join(lim),
                    q["visc_max"] if q["visc_max"] is not None else "-"]
            sh.row(row, fmt, fill=GREY if k % 2 else None, left=(1, 2, 3))
        if not camps:
            sh.row([t, data.monday[t], "no campaign"], fill=GREY if k % 2 else None, left=(1, 2, 3))
    sh.row(["", "", "Total", sum(c["product"] for c in r["camp"]), sum(r["hours"].values())]
           + ["", "", ""] * hop + ["", sum(c["leach_lb"] for c in r["camp"])] + [""] * 5,
           fmt, bold=True, left=(1, 2, 3))
    sh.ws.freeze_panes = sh.ws.cell(5, 4)
    sh.gap()
    sh.ws.cell(sh.r, 1, "Crudes: " + ", ".join(f'{i} = {c["name"]}' for i, c in I.items())).font = font()


def write_weeks(book, data, sol, r):
    I, G, T, pl = data.crudes, data.grades, data.weeks, data.plant
    notes = [horizon(data)] + [f"Week {t}: {data.week_note[t]}" for t in T if data.week_note[t]]
    sh = Sheet(book, f"{short(sol.case)} weekly", f"{sol.case.title}: haulage, stocks and late tons by week",
               notes, [36, 11] + [10] * len(T) + [12], portrait=True)
    wk = [f"Wk {t}\n{data.monday[t].day} {data.monday[t]:%b}" for t in T]

    def table(title, first, names, value, total=None, limit=None, limit_name=None, opening=None, last=None,
              summed=True):
        sh.block(title)
        heads = [first, "Opening" if opening else ""] + wk + ["Sum" if summed else "Minimum, last week" if last else ""]
        sh.ws.row_dimensions[sh.head(heads)].height = 32
        for k, name in names.items():
            v = [value(k, t) for t in T]
            end = sum(v) if summed else last[k] if last else ""
            sh.row([name, opening[k] if opening else ""] + v + [end], T0)
        if total:
            v = [sum(value(k, t) for k in names) for t in T]
            sh.row([total, sum(opening.values()) if opening else ""] + v
                   + [sum(v) if summed else sum(last.values()) if last else ""], T0, True, GREY)
        if limit:
            sh.row([limit_name, ""] + [limit[t] for t in T] + [""], T0)
        sh.gap()

    crude = {i: f'{i}  {c["name"]}' for i, c in I.items()}
    grade = {g: f'{g}  {c["name"]}' for g, c in G.items()}
    table("Haul, wet t", "Crude", crude, lambda i, t: sol.plan.haul[i, t], "All pits", data.fleet, "Truck fleet limit")
    if sol.case.code != "BASE":
        changed = [(i, t) for (i, t), v in sol.case.haul_limit.items() if v != I[i]["haul_max"]]
        sh.r -= 1
        for i in dict.fromkeys(i for i, _ in changed):
            sh.ws.cell(sh.r, 1, f"{i}: haul limit changed in this case: " + ", ".join(
                f"week {t}: {sol.case.haul_limit[i, t]:,.0f}" for j, t in changed if j == i)).font = font(italic=True)
            sh.r += 1
        sh.gap()
    table("Feed from pad to plant, wet t", "Crude", crude, lambda i, t: r["fed"][i, t], "All crudes")
    table("Pad stock at week end, wet t", "Crude", crude, lambda i, t: r["pad"][i, t], "All crudes",
          {t: pl["pad_cap"] for t in T}, "Pad capacity", {i: c["stock0"] for i, c in I.items()},
          {i: c["stock_end"] for i, c in I.items()}, False)
    table("Product made, t", "Grade", grade, lambda g, t: r["made"][g, t], "All grades")
    table("Product shipped, t", "Grade", grade, lambda g, t: r["shipped"][g, t], "All grades")
    table("Late at week end, t (each ton is charged once per week end)", "Grade", grade,
          lambda g, t: r["late"][g, t], "All grades")
    table("Silo stock at week end, t", "Grade", {g: f'{v}  (capacity {G[g]["silo_cap"]:,.0f})' for g, v in grade.items()},
          lambda g, t: r["silo"][g, t], None, None, None, {g: c["silo0"] for g, c in G.items()},
          {g: c["silo_end"] for g, c in G.items()}, False)
    table("Line hours", "", {"x": "Hours used (wash-down and running)"}, lambda _, t: r["hours"][t], None,
          data.line_hours, "Hours available")
    sh.ws.freeze_panes = "B4"


def write_orders(book, data, sol, r):
    sh = Sheet(book, f"{short(sol.case)} orders", f"{sol.case.title}: shipments by order",
               [horizon(data), "Tons of a grade go to the oldest ship-by date first. Orders with late tons are marked. "
                "Cancelled orders are not shown."], [12, 26, 10, 12, 10, 10, 13, 12, 26, 13], portrait=True)
    sh.ws.row_dimensions[sh.head(["Order", "Customer", "Grade", "Ship by", "Tons", "Due in week", "Shipped in due week, t",
                                  "Shipped late, t", "Late tons shipped in", "Late charge, $"])].height = 34
    sums = [0, 0, 0, 0]
    for o in sorted(data.orders, key=lambda o: (o["due"], o["ship_by"], o["key"])):
        parts = {t: v for (k, t), v in plan_items(sol, o["key"])}
        late = {t: v for t, v in parts.items() if t > o["due"]}
        row = [o["tons"], parts.get(o["due"], 0), sum(late.values()), r["order_late"][o["key"]]]
        sums = [a + b for a, b in zip(sums, row)]
        sh.row([o["key"], o["customer"], o["grade"], o["ship_by"], row[0], o["due"], row[1], row[2],
                ", ".join(f"week {t}: {v:,.0f} t" for t, v in sorted(late.items())), row[3]],
               T0, left=(1, 2, 3), fill=AMBER if row[2] > 0.5 else None)
    sh.row(["Total", "", "", "", sums[0], "", sums[1], sums[2], "", sums[3]], T0, True, GREY)
    sh.ws.freeze_panes = "B5"


def plan_items(sol, key):
    return [((k, t), v) for (k, t), v in sol.plan.ship.items() if k == key]


def write_checks(book, data, sol, r, checks):
    sh = Sheet(book, f"{short(sol.case)} check", f"{sol.case.title}: check of the plan against the rules",
               [horizon(data), "Recalculated from the plan (wet tons fed and hauled, leach rates, shipments) by code "
                "separate from the model. Viscosity and leach gain are in their original, nonlinear form.",
                f"Violations up to {CHECK_TOL} units (cost: $1) are rounding in the solver."],
               [40, 11, 18, 10, 14, 14, 14, 24, 10])
    sh.ws.row_dimensions[sh.head(["Rule", "Equation", "Unit", "Places checked", "Largest violation", "Value at the tightest place",
                                  "Limit there", "Tightest place", "Result"])].height = 48
    for e in checks:
        sh.row([e["rule"], e["eq"], e["unit"], e["n"], e["violation"], e["value"], e["limit"], e["place"],
                "OK" if e["ok"] else "FAILED"], [None, None, None, T0, "0.000000", "#,##0.00", "#,##0.00", None, None],
               left=(1, 2, 3, 8))
        sh.ws.cell(sh.r - 1, 9).fill = PatternFill("solid", fgColor=GREEN if e["ok"] else RED)
    sh.gap()
    sh.block("Cost recalculated from the plan, $")
    sh.head(["Cost item", "$"])
    for item in COST_ITEMS:
        sh.row([item, r["cost"][item]], USD)
    sh.row(["Total", r["total"]], USD, True, GREY)
    sh.row(["Objective reported by the solver", sol.objective], USD)
    sh.ws.freeze_panes = "B6"


# ==============================================================================
# 5. Main program
# ==============================================================================
def main():
    ap = argparse.ArgumentParser(description="Blend, campaign and haulage plan for Deep Creek Clay Company")
    ap.add_argument("workbook", help="client planning workbook (.xlsx)")
    ap.add_argument("-o", "--output", help="results workbook (default: DCC_results_<first Monday>.xlsx "
                                           "in the folder of the planning workbook)")
    ap.add_argument("--time-limit", type=float, default=TIME_LIMIT_S, help="seconds per case (default %(default)s)")
    args = ap.parse_args()

    try:
        data = read_workbook(args.workbook)
    except DataError as exc:
        print(f"ERROR in the planning workbook: {exc}\nNothing was solved and no results were written.")
        return 1
    out = args.output or os.path.join(os.path.dirname(os.path.abspath(args.workbook)),
                                      f"DCC_results_{data.monday[1]:%Y-%m-%d}.xlsx")
    print(f"Read {args.workbook}: {len(data.crudes)} crudes, {len(data.grades)} grades, {len(data.weeks)} weeks "
          f"from {data.monday[1]}, {len(data.orders)} firm orders, {len(data.cases)} case(s).")
    for note in data.notices:
        print("  Note:", note)

    solved, unsolved, code = [], [], 0
    for case in data.cases:
        print(f"\n{case.title} ({case.code}): solving ...", flush=True)
        sol = solve_case(data, case, time_limit=args.time_limit)
        if sol.status != "ok":
            unsolved.append(sol)
            code = 2
            if sol.status == "timeout":
                print(f"  NO PLAN FOUND within {args.time_limit:.0f} s. That does not prove that there is none. "
                      "Try a longer --time-limit.")
                continue
            print("  NO SOLUTION: the data do not allow a plan that keeps all limits.")
            why = solve_case(data, case, gap=0.01, time_limit=DIAGNOSE_LIMIT_S, elastic=True)
            if why.shortfalls:
                print("  The nearest plan would still miss these limits:")
                for what, unit, v in why.shortfalls:
                    print(f"    {what}: {v:,.0f} {unit}")
            continue
        r = recalculate(data, sol.plan)
        checks = check_plan(data, sol, r)
        solved.append((sol, r, checks))
        z = sol.size
        print(f"  {sol.solver}: {z['variables']} variables ({z['binary']} binary), {z['constraints']} constraints")
        print(f"  Cost ${sol.objective:,.2f}, bound ${sol.bound:,.2f}, gap {sol.gap:.4%}, "
              f"{sol.nodes} nodes, {sol.seconds:.0f} s")
        if sol.gap > REQUIRED_GAP:
            code = max(code, 3)
            print(f"  WARNING: the gap is above {REQUIRED_GAP:.2%}. The plan is usable, but a cheaper one may exist.")
        bad = [e for e in checks if not e["ok"]]
        print("  Checks: " + ("all passed" if not bad else "FAILED: " + ", ".join(e["rule"] for e in bad)))
        if bad:
            code = max(code, 3)

    if not solved:
        print("\nNo plan was written." + (f" {out} is left from an earlier run." if os.path.exists(out) else ""))
        return code
    try:
        write_results(data, solved, unsolved, out)
    except PermissionError:
        print(f"\nERROR: cannot write {out}. Is it open in Excel? Close it and run again.")
        return 1
    print(f"\nResults written to {out}")
    return code


if __name__ == "__main__":
    sys.exit(main())
