"""
line_loading_v3_0.py      Weekly Line Loading Model (LLM), version 3.0

Assigns the coming week's bottle requirement to packaging Lines 1-4 at
least cost.  Reads the weekly input workbook, writes the plan workbook.

    python line_loading_v3_0.py line_loading_inputs_2026W06.xlsx
    python line_loading_v3_0.py line_loading_inputs_2026W06.xlsx --v1

The second form is verification test V1 of OR-STD-04: it sets changeover
hours to zero, restores EFF from the Params sheet and prints the objective,
which must match version 2.3.  It writes no plan.

Needs numpy, pandas, openpyxl, scipy 1.9 or later (HiGHS).

What changed from 2.3
  Line hours = standard run hours / eff_run + changeover hours.
  Changeovers are counted, not averaged: each bulk code set up on a line
  costs one major changeover, each further item of that bulk code on the
  same line one minor changeover.  The three times come from the LineTimes
  sheet.  EFF on the Params sheet is no longer used, except by --v1.

Change history
  1.0  2019-08  C. Zhou   first release, Lines 1-3
  2.0  2022-03  C. Zhou   Line 4 added; overtime and short variables added
  2.1  2022-04  C. Zhou   EFF set to 0.65 from Jan-Mar 2022 line reports
  2.2  2023-10  C. Zhou   PM hours taken out of available time
  2.3  2024-06  C. Zhou   class penalties moved to Params sheet
  3.0  2026-01  J. Evans  changeovers modelled (binary variables); eff_run and
                          changeover hours on new LineTimes sheet; input
                          checks; plan recomputed outside the solver
                          PENDING APPROVAL - see validation record
"""
import os
import sys
import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from scipy.optimize import Bounds, LinearConstraint, milp

VERSION = "3.0"
LINES = ["L1", "L2", "L3", "L4"]
CLASSES = ["A", "B", "C"]
TIME_LIMIT = 300          # seconds; W06 and every week of Q4 2025 solve in under 10


# ---------------------------------------------------------------- inputs

class InputError(Exception):
    pass


def read_inputs(path):
    """Read and check the weekly workbook.  Returns the data and a list of warnings.
    The planners fill the workbook by hand, so anything that would quietly
    change the plan stops the run with a message saying where to look."""
    err, warn = [], []
    x = pd.ExcelFile(path)
    missing = [s for s in ("Params", "Items", "Rates", "Calendar", "Requirements", "LineTimes")
               if s not in x.sheet_names]
    if missing:
        raise InputError("Sheet missing from the workbook: " + ", ".join(missing))

    def table(sheet, key):
        d = x.parse(sheet)
        d.columns = [str(c).strip() for c in d.columns]
        d = d[d[key].notna()].copy()
        d[key] = d[key].astype(str).str.strip()
        for k in d.loc[d[key].duplicated(), key]:
            err.append("%s: %s is listed twice" % (sheet, k))
        return d.drop_duplicates(key).set_index(key)

    def number(d, sheet, col, blank=None, low=0.0, high=None, above=False):
        """Column as numbers.  blank=None makes an empty cell an error."""
        v = pd.to_numeric(d[col], errors="coerce")
        for k in d.index:
            raw = d.loc[k, col]
            if pd.isna(raw):
                if blank is None:
                    err.append("%s: %s has no %s" % (sheet, k, col))
            elif pd.isna(v[k]):
                err.append("%s: %s, %s is not a number (%r)" % (sheet, k, col, raw))
            elif v[k] < low or (above and v[k] <= low) or (high is not None and v[k] > high):
                err.append("%s: %s, %s is out of range (%s)" % (sheet, k, col, raw))
        return v if blank is None else v.fillna(blank)

    # Params
    p = table("Params", "parameter")["value"]
    par = {"PLAN_WEEK": str(p.get("PLAN_WEEK", "")).strip()}
    for name in ["EFF", "OT_MULT"] + ["PEN_" + c for c in CLASSES]:
        v = pd.to_numeric(p.get(name), errors="coerce")
        if v is None or pd.isna(v) or v <= 0:
            err.append("Params: %s is missing or is not a positive number" % name)
        par[name] = v
    if par["PLAN_WEEK"].replace("-", "") not in os.path.basename(path).replace("-", ""):
        warn.append("PLAN_WEEK on the Params sheet (%s) does not match the file name" % par["PLAN_WEEK"])

    # Items, Rates
    items = table("Items", "item")
    for c in ("bulk_code", "class"):
        items[c] = items[c].where(items[c].isna(), items[c].astype(str).str.strip())
    rates = table("Rates", "item")
    rates = pd.DataFrame({l: number(rates, "Rates", l, blank=0.0) for l in LINES})

    # Calendar, LineTimes
    cal, tim = table("Calendar", "line"), table("LineTimes", "line")
    for d, sheet in ((cal, "Calendar"), (tim, "LineTimes")):
        for l in LINES:
            if l not in d.index:
                err.append("%s: no row for %s" % (sheet, l))
    cal = pd.DataFrame({c: number(cal, "Calendar", c)
                        for c in ("sched_hrs", "pm_hrs", "max_ot_hrs", "cost_per_hr")})
    for l in cal.index[cal.pm_hrs > cal.sched_hrs]:
        err.append("Calendar: %s has more PM hours than scheduled hours" % l)
    tim = pd.DataFrame({"eff_run": number(tim, "LineTimes", "eff_run", above=True, high=1.0),
                        "co_major_hrs": number(tim, "LineTimes", "co_major_hrs"),
                        "co_minor_hrs": number(tim, "LineTimes", "co_minor_hrs")})
    for l in tim.index[tim.co_minor_hrs > tim.co_major_hrs]:
        err.append("LineTimes: %s has a minor changeover longer than a major" % l)

    # Requirements.  total_req is a formula; recompute it so that a workbook
    # saved without calculated values, or a typed-over total, is not missed.
    q = table("Requirements", "item")
    add = number(q, "Requirements", "new_orders", blank=0.0) \
        + number(q, "Requirements", "past_due", blank=0.0)
    tot = pd.to_numeric(q["total_req"], errors="coerce")
    for i in q.index:
        if pd.notna(tot[i]) and abs(tot[i] - add[i]) > 0.5:
            err.append("Requirements: %s, total_req %s is not new_orders + past_due (%s)"
                       % (i, tot[i], add[i]))
    req = add
    for i in req.index[req > 0]:
        if i not in items.index:
            err.append("Requirements: %s is not on the Items sheet" % i)
            continue
        if pd.isna(items.loc[i, "bulk_code"]) or items.loc[i, "bulk_code"] == "":
            err.append("Items: %s has no bulk_code (needed to count changeovers)" % i)
        if items.loc[i, "class"] not in CLASSES:
            err.append("Items: %s, class must be A, B or C" % i)
        if i not in rates.index or not (rates.loc[i] > 0).any():
            warn.append("%s has no qualified line on the Rates sheet; all of it will be short" % i)

    if err:
        raise InputError("\n".join(err))
    rates = rates.reindex(rates.index.union(req.index)).fillna(0.0)
    return par, items, rates, cal.loc[LINES], req, tim.loc[LINES], warn


# ---------------------------------------------------------------- model

def solve(par, items, rates, cal, req, tim):
    """Mixed-integer program.  Columns, in order:
         x[i,l]  1,000 bottles of item i on line l
         y[i,l]  1 if item i is run on line l
         z[b,l]  1 if bulk code b is set up on line l
         s[i]    1,000 bottles short
         r[l], o[l]  regular and overtime hours used
    """
    I = [i for i in req.index if req[i] > 0]
    bulk = items["bulk_code"].to_dict()
    arcs = [(i, l) for i in I for l in LINES if rates.loc[i, l] > 0]
    sets = sorted({(bulk[i], l) for i, l in arcs})
    h = {(i, l): 1000.0 / (rates.loc[i, l] * 60 * tim.loc[l, "eff_run"]) for i, l in arcs}
    reg_max = {l: cal.loc[l, "sched_hrs"] - cal.loc[l, "pm_hrs"] for l in LINES}

    na, nb, ni, nl = len(arcs), len(sets), len(I), len(LINES)
    Y, Z, S = na, 2 * na, 2 * na + nb
    REG, OT = S + ni, S + ni + nl
    n = OT + nl

    cost, lb, ub, integer = np.zeros(n), np.zeros(n), np.full(n, np.inf), np.zeros(n)
    integer[Y:S] = 1
    ub[Y:S] = 1
    for k, i in enumerate(I):
        cost[S + k] = par["PEN_" + items.loc[i, "class"]]
    for k, l in enumerate(LINES):
        cost[REG + k] = cal.loc[l, "cost_per_hr"]
        cost[OT + k] = cal.loc[l, "cost_per_hr"] * par["OT_MULT"]
        ub[REG + k] = reg_max[l]
        ub[OT + k] = cal.loc[l, "max_ot_hrs"]

    A, lo, hi = [], [], []

    def row(entries, low, high):
        a = np.zeros(n)
        for col, v in entries:
            a[col] += v
        A.append(a)
        lo.append(low)
        hi.append(high)

    # requirement: made + short = required
    for k, i in enumerate(I):
        row([(j, 1.0) for j, a in enumerate(arcs) if a[0] == i] + [(S + k, 1.0)],
            req[i] / 1000.0, req[i] / 1000.0)
    # line hours: running + major per bulk code + minor per further item = r + o
    for k, l in enumerate(LINES):
        mj, mn = tim.loc[l, "co_major_hrs"], tim.loc[l, "co_minor_hrs"]
        e = [(REG + k, -1.0), (OT + k, -1.0)]
        for j, (i, a) in enumerate(arcs):
            if a == l:
                e += [(j, h[i, l]), (Y + j, mn)]
        e += [(Z + f, mj - mn) for f, (b, a) in enumerate(sets) if a == l]
        row(e, 0.0, 0.0)
    # bottles only where the item is set up; item only where its bulk code is set up
    for j, (i, l) in enumerate(arcs):
        most = min(req[i] / 1000.0, (reg_max[l] + cal.loc[l, "max_ot_hrs"]) / h[i, l])
        row([(j, 1.0), (Y + j, -most)], -np.inf, 0.0)
        row([(Y + j, 1.0), (Z + sets.index((bulk[i], l)), -1.0)], -np.inf, 0.0)

    sol = milp(cost, constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(lb, ub),
               integrality=integer, options={"mip_rel_gap": 0.0, "time_limit": TIME_LIMIT})
    if sol.x is None:
        raise RuntimeError("solver status: " + sol.message)
    v = sol.x

    plan = pd.DataFrame([(l, bulk[i], i, 1000 * v[j]) for j, (i, l) in enumerate(arcs)
                         if 1000 * v[j] >= 0.5], columns=["line", "bulk_code", "item", "bottles"])
    short = {i: 1000 * v[S + k] for k, i in enumerate(I) if 1000 * v[S + k] >= 0.5}
    # whole bottles, with the rounding of a split item put on its largest run
    plan["bottles"] = plan["bottles"].round().astype(int)
    short = {i: int(round(q)) for i, q in short.items()}
    for i in I:
        m = plan[plan["item"] == i]
        if len(m):
            plan.loc[m["bottles"].idxmax(), "bottles"] += \
                int(round(req[i])) - m["bottles"].sum() - short.get(i, 0)
    status = {"objective": float(sol.fun), "message": sol.message, "optimal": sol.status == 0,
              "gap": float(sol.mip_gap or 0.0), "nodes": int(sol.mip_node_count or 0)}
    return plan, short, status


# ---------------------------------------------------------------- recompute outside the solver

def recompute(plan, short, par, items, rates, cal, req, tim):
    """Hours, cost and checks from the bottles alone (V2 of OR-STD-04).
    Nothing here uses a solver value other than bottles."""
    p = plan.sort_values(["line", "bulk_code", "item"]).reset_index(drop=True)
    p["description"] = p["item"].map(items["description"])
    p["speed"] = [rates.loc[i, l] for i, l in zip(p["item"], p["line"])]
    p["run_hrs"] = p["bottles"] / (60 * p["speed"] * p["line"].map(tim["eff_run"]))
    first = ~p.duplicated(["line", "bulk_code"])
    p["changeover"] = np.where(first, "Major", "Minor")
    p["co_hrs"] = np.where(first, p["line"].map(tim["co_major_hrs"]), p["line"].map(tim["co_minor_hrs"]))
    p["total_hrs"] = p["run_hrs"] + p["co_hrs"]

    g = p.groupby("line")
    load = pd.DataFrame({
        "items": g.size(), "bottles": g["bottles"].sum(), "run_hrs": g["run_hrs"].sum(),
        "majors": g["changeover"].apply(lambda c: (c == "Major").sum()),
        "minors": g["changeover"].apply(lambda c: (c == "Minor").sum()),
        "co_hrs": g["co_hrs"].sum(), "total_hrs": g["total_hrs"].sum()}).reindex(LINES).fillna(0)
    load["reg_max"] = cal["sched_hrs"] - cal["pm_hrs"]
    load["ot_max"] = cal["max_ot_hrs"]
    load["reg_hrs"] = np.minimum(load["total_hrs"], load["reg_max"])
    load["ot_hrs"] = load["total_hrs"] - load["reg_hrs"]
    load.loc[load["ot_hrs"] < 0.005, "ot_hrs"] = 0.0
    load["reg_cost"] = load["reg_hrs"] * cal["cost_per_hr"]
    load["ot_cost"] = load["ot_hrs"] * cal["cost_per_hr"] * par["OT_MULT"]

    bal = pd.DataFrame({"required": req[req > 0]})
    bal["planned"] = p.groupby("item")["bottles"].sum().reindex(bal.index).fillna(0)
    bal["short"] = pd.Series(short, dtype=float).reindex(bal.index).fillna(0)
    bal["difference"] = bal["required"] - bal["planned"] - bal["short"]
    pen = sum(q / 1000.0 * par["PEN_" + items.loc[i, "class"]] for i, q in short.items())
    return p, load, bal, pen


def checks(p, load, bal, pen, status):
    total = load["reg_cost"].sum() + load["ot_cost"].sum() + pen
    return [
        ("V2", "Requirement balance: required = planned + short, every item",
         "largest difference %.0f bottles" % bal["difference"].abs().max(),
         bal["difference"].abs().max() < 0.5),
        ("V2", "Line hours within regular + overtime limit, every line",
         "least room %.1f h" % (load["reg_max"] + load["ot_max"] - load["total_hrs"]).min(),
         bool((load["total_hrs"] <= load["reg_max"] + load["ot_max"] + 0.02).all())),
        ("V2", "Every item is on a line with a standard speed on the Rates sheet",
         "%d of %d rows" % ((p["speed"] > 0).sum(), len(p)), bool((p["speed"] > 0).all())),
        ("V2", "Cost recomputed from bottles agrees with the solver objective",
         "$%.2f against $%.2f" % (total, status["objective"]),
         abs(total - status["objective"]) <= 1 + 1e-4 * abs(status["objective"])),
        ("V3", "Solver status", status["message"], status["optimal"]),
        ("V3", "Optimality gap", "%.4f%%" % (100 * status["gap"]), status["gap"] <= 1e-4)]


# ---------------------------------------------------------------- plan workbook

HEAD = PatternFill("solid", fgColor="1F4E5F")
BAND = PatternFill("solid", fgColor="E4EDF0")
AMBER = PatternFill("solid", fgColor="FCE8C5")
RED = PatternFill("solid", fgColor="F6C9C4")
RULE = Border(bottom=Side(style="thin", color="D0D0D0"))


def put(ws, r, values, fmt=None, bold=False, fill=None, head=False):
    for c, v in enumerate(values, 1):
        if isinstance(v, np.generic):
            v = v.item()
        k = ws.cell(r, c, v)
        k.font = Font(name="Calibri", size=10, bold=bold or head, color="FFFFFF" if head else "000000")
        k.border = RULE
        if head:
            k.fill = HEAD
            k.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        else:
            if fill:
                k.fill = fill
            if v in ("Major", "Minor") or (isinstance(v, str) and " maj, " in v):
                k.alignment = Alignment(horizontal="center")
            if fmt and fmt[c - 1] and isinstance(v, (int, float)):
                k.number_format = fmt[c - 1]


def text(ws, r, s, size=10, bold=False, italic=False):
    ws.cell(r, 1, s).font = Font(name="Calibri", size=size, bold=bold, italic=italic)


def finish(ws, widths, freeze=None, title_row=None):
    for k, w in zip("ABCDEFGHIJKLMNOP", widths):
        ws.column_dimensions[k].width = w
    ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = 1
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.5
    ws.sheet_view.showGridLines = False
    if title_row:
        ws.print_title_rows = "%d:%d" % (title_row, title_row)


def write_plan(out, src, week, p, load, bal, pen, items, chk, warn):
    wb = Workbook()
    wb.properties.creator = "Line Loading Model v" + VERSION
    ok = all(c[3] for c in chk)

    # ---- Summary
    ws = wb.active
    ws.title = "Summary"
    text(ws, 1, "Packaging line plan, %s" % week, 14, bold=True)
    text(ws, 2, "Line Loading Model v%s. Input: %s" % (VERSION, os.path.basename(src)), italic=True)
    crew = load["reg_cost"].sum() + load["ot_cost"].sum()
    n_short = int((bal["short"] > 0).sum())
    ot = load[load["ot_hrs"] > 0]["ot_hrs"]
    text(ws, 4, "Overtime (Saturday): " + ("; ".join("%s %.1f h" % (l, h) for l, h in ot.items())
                                           if len(ot) else "none"), 11, bold=True)
    text(ws, 5, "Items short: " + ("none" if not n_short else
                                  "%d items, %s bottles, listed below" % (n_short, format(int(bal["short"].sum()), ","))),
         11, bold=True)
    text(ws, 6, "Checks: " + ("all passed" if ok else "FAILED, see Checks sheet. Do not freeze this plan."), 11, bold=True)
    put(ws, 8, ["Line", "Items", "Bottles", "Run hrs, stops included", "Major changeovers", "Minor changeovers",
                "Changeover hrs", "Total hrs", "Regular hrs", "Overtime hrs", "Regular limit", "Overtime limit",
                "Crew cost $"], head=True)
    ws.row_dimensions[8].height = 44
    f = [None, "0", "#,##0", "0.0", "0", "0", "0.0", "0.0", "0.0", "0.0", "0", "0", "#,##0"]
    cols = ["items", "bottles", "run_hrs", "majors", "minors", "co_hrs", "total_hrs", "reg_hrs", "ot_hrs",
            "reg_max", "ot_max"]
    r = 9
    for l in LINES:
        d = load.loc[l]
        put(ws, r, [l] + [int(d[c]) if c in ("items", "bottles", "majors", "minors") else float(d[c]) for c in cols]
            + [d["reg_cost"] + d["ot_cost"]], f)
        if d["ot_hrs"] > 0:
            ws.cell(r, 10).fill = AMBER
        r += 1
    put(ws, r, ["All"] + [load[c].sum() for c in cols] + [crew], f, bold=True, fill=BAND)
    r += 2
    if n_short:
        text(ws, r, "Items short", 11, bold=True)
        put(ws, r + 1, ["Item", "Class", "Bottles short"], head=True)
        r += 2
        for i, q in bal.loc[bal["short"] > 0, "short"].items():
            put(ws, r, [i, items.loc[i, "class"], int(q)], [None, None, "#,##0"], fill=AMBER)
            r += 1
        text(ws, r, "Penalty for short bottles in the objective: $%s" % format(int(round(pen)), ","))
        r += 2
    for s in warn:
        text(ws, r, "Input warning: " + s, bold=True)
        r += 1
    for s in ["Hours are expected values. In the 52 line-weeks of Q4 2025 half came within 1.8 h of the model and nine in ten "
              "within 3.7 h.",
              "A line planned close to its regular limit can therefore run a few hours into Saturday, or finish before it.",
              "Regular limit is scheduled hours less PM. Overtime is Saturday 06:00 to Sunday 06:00."]:
        text(ws, r, s, 9, italic=True)
        r += 1
    finish(ws, [9, 8, 12, 12, 12, 12, 12, 10, 10, 10, 10, 10, 12])

    # ---- Plan
    ws = wb.create_sheet("Plan")
    put(ws, 1, ["Line", "Bulk code", "Item", "Description", "Bottles", "Changeover", "Changeover hrs", "Run hrs",
                "Total hrs"], head=True)
    ws.row_dimensions[1].height = 30
    f = [None, None, None, None, "#,##0", None, "0.00", "0.00", "0.00"]
    r = 2
    for l in LINES:
        for _, d in p[p["line"] == l].iterrows():
            put(ws, r, [l, d["bulk_code"], d["item"], d["description"], int(d["bottles"]), d["changeover"],
                        float(d["co_hrs"]), float(d["run_hrs"]), float(d["total_hrs"])], f)
            r += 1
        d = load.loc[l]
        put(ws, r, ["%s total" % l, None, "%d items" % d["items"],
                    "%.1f regular, %.1f overtime" % (d["reg_hrs"], d["ot_hrs"]), int(d["bottles"]),
                    "%d maj, %d min" % (d["majors"], d["minors"]), float(d["co_hrs"]), float(d["run_hrs"]),
                    float(d["total_hrs"])], f, bold=True, fill=BAND)
        r += 1
    put(ws, r, ["All lines", None, "%d runs" % len(p), "%.1f regular, %.1f overtime"
                % (load["reg_hrs"].sum(), load["ot_hrs"].sum()), int(p["bottles"].sum()),
                "%d maj, %d min" % (load["majors"].sum(), load["minors"].sum()), load["co_hrs"].sum(),
                load["run_hrs"].sum(), load["total_hrs"].sum()], f, bold=True, fill=BAND)
    text(ws, r + 2, "Keep items of the same bulk code together on a line: the first takes the major changeover, the rest a "
                    "minor one. The model does not set the order of bulk codes or of items within one.", 9, italic=True)
    finish(ws, [10, 10, 11, 35, 11, 14, 12, 10, 10], "A2", 1)

    # ---- Checks
    ws = wb.create_sheet("Checks")
    text(ws, 1, "Plan recomputed from bottles, outside the solver (OR-STD-04, V2 and V3)", 12, bold=True)
    put(ws, 3, ["Test", "Check", "Found", "Result"], head=True)
    r = 4
    for t, what, found, good in chk:
        put(ws, r, [t, what, found, "Pass" if good else "FAIL"], fill=None if good else RED)
        r += 1
    finish(ws, [8, 66, 56, 10])

    # ---- Balance
    ws = wb.create_sheet("Balance")
    put(ws, 1, ["Item", "Description", "Required", "Planned", "Short", "Difference"], head=True)
    f = [None, None] + ["#,##0"] * 4
    cols = ("required", "planned", "short", "difference")
    r = 2
    for i, d in bal.iterrows():
        put(ws, r, [i, items.loc[i, "description"]] + [int(d[c]) for c in cols], f,
            fill=AMBER if d["short"] > 0 else None)
        r += 1
    put(ws, r, ["All", None] + [int(bal[c].sum()) for c in cols], f, bold=True, fill=BAND)
    finish(ws, [11, 35, 12, 12, 12, 12], "A2", 1)
    wb.save(out)


# ---------------------------------------------------------------- run

def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    src = argv[0]
    try:
        par, items, rates, cal, req, tim, warn = read_inputs(src)
    except InputError as e:
        print("The input workbook needs correcting. No plan was written.\n" + str(e))
        return 1
    for w in warn:
        print("Warning: " + w)

    if "--v1" in argv[1:]:
        tim = tim.assign(eff_run=par["EFF"], co_major_hrs=0.0, co_minor_hrs=0.0)
        print("V1: changeover hours zero, EFF %.3f on every line" % par["EFF"])
        print("Objective $%.2f" % solve(par, items, rates, cal, req, tim)[2]["objective"])
        return 0

    plan, short, status = solve(par, items, rates, cal, req, tim)
    p, load, bal, pen = recompute(plan, short, par, items, rates, cal, req, tim)
    chk = checks(p, load, bal, pen, status)
    base = os.path.splitext(os.path.basename(src))[0]
    tag = "plan_v" + VERSION.replace(".", "_")
    out = (base.replace("inputs", tag) if "inputs" in base else base + "_" + tag) + ".xlsx"
    write_plan(out, src, par["PLAN_WEEK"], p, load, bal, pen, items, chk, warn)

    print("Objective $%.2f   gap %.4f%%   %s" % (status["objective"], 100 * status["gap"], status["message"]))
    print(load[["items", "bottles", "majors", "minors", "run_hrs", "co_hrs", "reg_hrs", "ot_hrs"]].round(1).to_string())
    print("Items short:", int((bal["short"] > 0).sum()))
    print("Checks:", "all passed" if all(c[3] for c in chk) else "FAILED - do not freeze this plan")
    print("Plan written to", out)
    return 0 if all(c[3] for c in chk) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
