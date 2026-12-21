# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OR-MD-011\_line\_loading\_model\_v2\_3.docx

[Open the file](inputs/OR-MD-011_line_loading_model_v2_3.docx) · Word document, 38 KB

Model description, version 2.3. Document OR-MD-011, issued 18 June 2024. Author: Charles Zhou, Operations Research. Franklinton Pharmaceuticals, Inc., Columbus, OH.

#### 1. Purpose

The model assigns each week's bottle requirement to the four packaging lines at the Alum Creek Drive site at least cost. Packaging Planning runs it on Wednesday and freezes the plan on Thursday for the week starting the following Monday. The plan sets crew schedules, the Saturday overtime call and the bulk release list.

#### 2. How the lines are run

- Lines run three shifts from Monday 06:00 to Saturday 06:00, 120 hours. Crews relieve each other at breaks, so breaks do not stop the line. Each line gives up 4 hours a week to planned maintenance (PM). Overtime runs from Saturday 06:00 to Sunday 06:00, at most 24 hours per line.

- An item is one bulk product in one bottle count with one label. Items with the same bulk code share tablets or capsules.

- Going to a different bulk code is a major changeover: full strip, clean, line clearance and QA release. Going to another count or label of the same bulk code is a minor changeover.

- Lines are stripped and cleaned at the close of each week. The first item on a line each week therefore always takes a major changeover.

- Planning sequences items of the same bulk code together, so each bulk code is set up once per line per week. An item may be split across lines.

- The line crew does its own changeovers. A changeover hour costs the same as a running hour.

#### 3. Formulation

The model is a linear program for one week, solved with HiGHS.

| **Symbol**   | **Meaning**                                                                    | **Source**              |
|--------------|--------------------------------------------------------------------------------|-------------------------|
| i, l         | item; line (L1 to L4)                                                          | Items, Calendar sheets  |
| D(i)         | bottles required, new orders plus past due, in 1,000s                          | Requirements sheet      |
| v(i,l)       | standard speed, good bottles per minute; blank where the line is not qualified | Rates sheet             |
| EFF          | standard run hours divided by occupied line hours; one value for all lines     | Params sheet            |
| h(i,l)       | line hours per 1,000 bottles = 1000 / (60 · v(i,l) · EFF)                      | calculated              |
| R(l), O(l)   | regular hours available (scheduled less PM); overtime limit                    | Calendar sheet          |
| c(l), m      | crew cost per line hour; overtime multiplier                                   | Calendar, Params sheets |
| p(i)         | penalty per 1,000 bottles short, by service class                              | Params sheet            |
| x(i,l), s(i) | decision: 1,000s of bottles of i on l; 1,000s short                            | ≥ 0                     |
| r(l), o(l)   | decision: regular and overtime hours used                                      | 0 ≤ r ≤ R, 0 ≤ o ≤ O    |

Minimize Σ_l c(l)·\[ r(l) + m·o(l) \] + Σ_i p(i)·s(i)

Subject to Σ_l x(i,l) + s(i) = D(i) for every item i

Σ_i h(i,l)·x(i,l) = r(l) + o(l) for every line l

#### 4. Calibration

EFF is 0.65. It was set in April 2022 as total standard run hours divided by total occupied line hours on all lines, from the January to March 2022 line reports. Lines averaged 3.3 items a week in that quarter. The value has not been changed since.

#### 5. Assumptions

| **No.** | **Assumption**                                                                                                            |
|---------|---------------------------------------------------------------------------------------------------------------------------|
| A1      | Standard speeds in the Rates sheet are engineering values held by Packaging Engineering. The model takes them as given.   |
| A2      | Speed losses, unplanned stops and changeovers are all covered by EFF. Occupied time is proportional to standard run time. |
| A3      | One EFF value applies to every line.                                                                                      |
| A4      | Bulk, components and QA release are available when a run is due to start.                                                 |
| A5      | Unmet requirement rolls to next week as past due.                                                                         |

#### 6. Change history

| **Version** | **Date** | **Change**                                       |
|-------------|----------|--------------------------------------------------|
| 1.0         | Aug 2019 | First release, Lines 1 to 3                      |
| 2.0         | Mar 2022 | Line 4 added; overtime and short variables added |
| 2.1         | Apr 2022 | EFF set to 0.65                                  |
| 2.2         | Oct 2023 | PM hours taken out of available time             |
| 2.3         | Jun 2024 | Class penalties moved to the Params sheet        |

## OR-STD-04\_model\_validation\_rev3.pdf

[Open the file](inputs/OR-STD-04_model_validation_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
OR-STD-04 Rev 3   Franklinton Pharmaceuticals, Inc.   Internal
Page 1
OR-STD-04: Validation of Decision Models
Revision
Effective
Owner
Approved
3
3 March 2025
Leticia Rivera, Director, Operations Research
Aisha Holmes, VP Supply
Chain
1. Scope
This standard covers every model whose output is used to commit crews, equipment or inventory. Each
model is validated once a year on the most recent full quarter, and again whenever its structure changes.
2. Terms
Term
Meaning
Line-week
One packaging line in one ISO week. The unit of observation for all line-hour tests.
Actual hours
Line hours occupied by commercial work: running, unplanned stops and changeovers.
PM, idle time and engineering trials are left out.
Predicted hours
Hours the model would charge for the bottles actually made, item by item, on the line that
made them. Use actual good bottles, not planned bottles, so that the test measures the
model and not schedule changes.
Residual
Actual hours less predicted hours.
Calibration weeks
The first nine weeks of a 13-week quarter. Parameters are estimated on these weeks
only.
Test weeks
The last four weeks of the quarter. Not used for estimation.
3. Acceptance tests for line-hour models
Test
Measure
Accept if
T1 Bias, all lines
(total predicted hours / total actual hours) - 1
within ±3%
T2 Bias, each line
the same, for each line
within ±5% on every
line
T3 Accuracy
mean over line-weeks of |residual| / actual hours
8% or less
T4 Structure
ordinary least squares of residual on number of changeovers
(major plus minor) in the line-week, with intercept; two-sided
t-test on the slope
p-value 0.05 or more
The model in use is tested on the full quarter. A model passes only if it meets all four tests.
4. When a model fails
The analyst finds the cause of the failure and revises the model. Re-estimating existing parameters is
enough only if the re-estimated model passes all four tests. If it does not, the structure is changed. A
revised model is tested on the test weeks, and the model in use is also reported on the test weeks for
comparison.
5. Verification of a revised model
Validation shows that the model fits the plant. Verification shows that the code does what the formulation
says. Before release:

--- page 2 of 2 ---
OR-STD-04 Rev 3   Franklinton Pharmaceuticals, Inc.   Internal
Page 2
V1. With new terms set to zero and old parameters restored, the revised model returns the previous
version's objective on the current input workbook, within 0.1%.
V2. The plan is recomputed outside the solver: requirement balance for each item, hours for each line
against its limits, and line qualification.
V3. Solver status and optimality gap are recorded.
6. Version numbers
A change to parameter values raises the second digit. A change to variables, constraints or objective
raises the first digit.
7. Validation record
The record is a Word document of three to five pages. It holds, in this order:
Section
Content
1. Result
Pass or fail for the model in use and for any revision, and the recommended
disposition
2. Data
Files, period, line-weeks used and anything left out
3. Model in use
T1 to T4 with values and limits; what the residuals show
4. Revision
Revised formulation, parameter estimates and how they were obtained, alternatives
tried
5. Tests of the revision
T1 to T4 on the test weeks, model in use beside revision; V1 to V3
6. Effect on the plan
Current week's plan under both versions, with line hours, overtime and cost on the
same basis
7. Limits
Where the revised model should not be relied on; next review date
8. Sign-off
Prepared by, reviewed by (Director, OR), accepted by (model user), approved by (VP
Supply Chain). Leave unsigned.
```

## event\_log\_codes.txt

[Open the file](inputs/event_log_codes.txt) · text, 2 KB

```
PACKAGING EVENT LOG - FIELDS AND CODES
Packaging Engineering, S. Perez, rev. 14 Nov 2025
Extract: packaging_event_log_2025Q4.csv, Lines 1-4, 2025-W40 to 2025-W52

FIELDS
event_id      MES sequence number
week          ISO week. A week runs Mon 06:00 to the following Mon 06:00
line          L1 L2 L3 L4
event_date    calendar date of start
shift         1 = 06-14   2 = 14-22   3 = 22-06
event_code    see below
cont          N = new event
              Y = continuation. MES closes every open event at shift change and
              at PM and reopens it on a new row. Count events on N rows only;
              add hours over N and Y rows.
item          item running, or item being changed over TO
start, end    local time, to the minute
hours         end minus start
good_bottles  RUN rows only, net of rejects

CODES
RUN       line running the item, short stops under 5 min included
DN-MECH   unplanned stop, mechanical
DN-MATL   unplanned stop, waiting on bulk or components
DN-QA     unplanned stop, waiting on QA
CO-MAJ    major changeover (different bulk code, or first item of the week)
CO-MIN    minor changeover (same bulk code, different count or label)
PM        planned maintenance
IDLE      scheduled time, no work assigned
ENG       engineering trial. Item shows the trial number. Not commercial work,
          no bottles booked. Includes its own setup.

After a DN event the line restarts on the same item and MES opens a new RUN row
with cont = N. That is a restart, not a new changeover.

Saturday overtime has no code of its own. It is any row starting Sat 06:00 or later.
```

## line\_loading\_inputs\_2026W06.xlsx

[Open the file](inputs/line_loading_inputs_2026W06.xlsx) · Excel workbook, 15 KB

**Sheet: Params**

| parameter | value | unit | note |
|---|---|---|---|
| PLAN\_WEEK | 2026-W06 |   | Mon 2 Feb 2026 06:00 start |
| EFF | 0.65 |   | standard run hours / occupied line hours, all lines |
| OT\_MULT | 1.5 |   | overtime crew rate / regular crew rate |
| PEN\_A | 6000 | \$ per 1,000 bottles short | service class A |
| PEN\_B | 3500 | \$ per 1,000 bottles short | service class B |
| PEN\_C | 2000 | \$ per 1,000 bottles short | service class C |

**Sheet: Items**

| item | description | bulk\_code | count | label | class |
|---|---|---|---|---|---|
| FP-10311 | Lisinopril Tab 10 mg 90 ct | B1031 | 90 | House | A |
| FP-10312 | Lisinopril Tab 10 mg 90 ct PL-G | B1031 | 90 | PL-G | B |
| FP-10318 | Lisinopril Tab 10 mg 1000 ct | B1031 | 1000 | House | B |
| FP-10321 | Lisinopril Tab 20 mg 90 ct | B1032 | 90 | House | A |
| FP-10322 | Lisinopril Tab 20 mg 90 ct PL-G | B1032 | 90 | PL-G | B |
| FP-11050 | Amlodipine Tab 5 mg 90 ct | B1105 | 90 | House | A |
| FP-11053 | Amlodipine Tab 5 mg 90 ct PL-M | B1105 | 90 | PL-M | B |
| FP-11058 | Amlodipine Tab 5 mg 1000 ct | B1105 | 1000 | House | C |
| FP-11060 | Amlodipine Tab 10 mg 90 ct | B1106 | 90 | House | A |
| FP-12051 | Metformin Tab 500 mg 100 ct | B1205 | 100 | House | A |
| FP-12055 | Metformin Tab 500 mg 500 ct | B1205 | 500 | House | A |
| FP-12056 | Metformin Tab 500 mg 500 ct PL-G | B1205 | 500 | PL-G | B |
| FP-12101 | Metformin Tab 1000 mg 100 ct | B1210 | 100 | House | A |
| FP-12105 | Metformin Tab 1000 mg 500 ct | B1210 | 500 | House | B |
| FP-13301 | Gabapentin Cap 300 mg 100 ct | B1330 | 100 | House | A |
| FP-13305 | Gabapentin Cap 300 mg 500 ct | B1330 | 500 | House | A |
| FP-14041 | Furosemide Tab 40 mg 100 ct | B1404 | 100 | House | B |
| FP-14048 | Furosemide Tab 40 mg 1000 ct | B1404 | 1000 | House | B |
| FP-15101 | Prednisone Tab 10 mg 100 ct | B1510 | 100 | House | B |
| FP-15105 | Prednisone Tab 10 mg 500 ct | B1510 | 500 | House | C |
| FP-16071 | Methocarbamol Tab 750 mg 100 ct | B1607 | 100 | House | B |
| FP-16075 | Methocarbamol Tab 750 mg 500 ct | B1607 | 500 | House | C |
| FP-17031 | Lithium Carb Cap 300 mg 100 ct | B1703 | 100 | House | B |
| FP-17038 | Lithium Carb Cap 300 mg 1000 ct | B1703 | 1000 | House | C |
| FP-18011 | Folic Acid Tab 1 mg 100 ct | B1801 | 100 | House | C |
| FP-18018 | Folic Acid Tab 1 mg 1000 ct | B1801 | 1000 | House | C |
| FP-19151 | Meloxicam Tab 15 mg 100 ct | B1915 | 100 | House | B |
| FP-19155 | Meloxicam Tab 15 mg 500 ct | B1915 | 500 | House | C |
| FP-20051 | Trazodone Tab 50 mg 100 ct | B2005 | 100 | House | B |
| FP-20055 | Trazodone Tab 50 mg 500 ct | B2005 | 500 | House | B |

**Sheet: Rates**

| item | L1 | L2 | L3 | L4 | Standard speed, good bottles per minute. Blank = line not qualified for the item. |
|---|---|---|---|---|---|
| FP-10311 | 112 | 98 | 80 |   |   |
| FP-10312 | 112 | 98 | 80 |   |   |
| FP-10318 |   |   | 30 | 32 |   |
| FP-10321 | 112 | 98 |   |   |   |
| FP-10322 | 112 | 98 |   |   |   |
| FP-11050 | 112 | 98 | 80 |   |   |
| FP-11053 | 112 | 98 | 80 |   |   |
| FP-11058 |   |   | 30 | 32 |   |
| FP-11060 | 112 |   | 80 |   |   |
| FP-12051 | 108 | 95 | 78 |   |   |
| FP-12055 |   | 52 | 48 | 42 |   |
| FP-12056 |   | 52 | 48 | 42 |   |
| FP-12101 |   | 92 | 75 |   |   |
| FP-12105 |   | 50 | 46 | 40 |   |
| FP-13301 | 111 | 98 | 81 |   |   |
| FP-13305 |   |   | 50 | 44 |   |
| FP-14041 |   | 95 | 78 |   |   |
| FP-14048 |   |   | 30 | 32 |   |
| FP-15101 |   | 95 | 78 |   |   |
| FP-15105 |   |   | 48 | 42 |   |
| FP-16071 |   |   | 75 |   |   |
| FP-16075 |   |   | 46 | 40 |   |
| FP-17031 |   |   | 81 |   |   |
| FP-17038 |   |   | 32 | 34 |   |
| FP-18011 |   |   | 78 |   |   |
| FP-18018 |   |   | 30 | 32 |   |
| FP-19151 |   | 95 | 78 |   |   |
| FP-19155 |   |   | 48 | 42 |   |
| FP-20051 |   | 95 | 78 |   |   |
| FP-20055 |   |   | 48 | 42 |   |

**Sheet: Calendar**

| line | sched\_hrs | pm\_hrs | max\_ot\_hrs | cost\_per\_hr |
|---|---|---|---|---|
| L1 | 120 | 4 | 24 | 412 |
| L2 | 120 | 4 | 24 | 396 |
| L3 | 120 | 4 | 24 | 322 |
| L4 | 120 | 4 | 24 | 298 |

**Sheet: Requirements**

| item | new\_orders | past\_due | total\_req |
|---|---|---|---|
| FP-10311 | 70100 | 7600 | 77700 |
| FP-10312 | 65900 | 0 | 65900 |
| FP-10318 | 10800 | 0 | 10800 |
| FP-10321 | 157100 | 0 | 157100 |
| FP-10322 | 0 | 0 | 0 |
| FP-11050 | 96300 | 0 | 96300 |
| FP-11053 | 0 | 0 | 0 |
| FP-11058 | 0 | 0 | 0 |
| FP-11060 | 154400 | 6300 | 160700 |
| FP-12051 | 120900 | 0 | 120900 |
| FP-12055 | 65200 | 0 | 65200 |
| FP-12056 | 42500 | 0 | 42500 |
| FP-12101 | 47600 | 0 | 47600 |
| FP-12105 | 39900 | 0 | 39900 |
| FP-13301 | 83900 | 0 | 83900 |
| FP-13305 | 24000 | 0 | 24000 |
| FP-14041 | 0 | 0 | 0 |
| FP-14048 | 18900 | 8300 | 27200 |
| FP-15101 | 0 | 0 | 0 |
| FP-15105 | 9500 | 0 | 9500 |
| FP-16071 | 0 | 0 | 0 |
| FP-16075 | 30900 | 0 | 30900 |
| FP-17031 | 0 | 0 | 0 |
| FP-17038 | 0 | 0 | 0 |
| FP-18011 | 37800 | 0 | 37800 |
| FP-18018 | 12300 | 3600 | 15900 |
| FP-19151 | 49200 | 0 | 49200 |
| FP-19155 | 20100 | 0 | 20100 |
| FP-20051 | 83300 | 0 | 83300 |
| FP-20055 | 17600 | 0 | 17600 |

## line\_loading\_v2\_3.py

[Open the file](inputs/line_loading_v2_3.py) · Python code, 4 KB

```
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
```

## packaging\_event\_log\_2025Q4.csv

[Open the file](inputs/packaging_event_log_2025Q4.csv) · CSV table, 172 KB

| event\_id | week | line | event\_date | shift | event\_code | cont | item | start | end | hours | good\_bottles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 418803 | 2025-W40 | L1 | 2025-09-29 | 1 | CO-MAJ | N | FP-10311 | 2025-09-29 06:00 | 2025-09-29 12:07 | 6.12 |   |
| 418804 | 2025-W40 | L1 | 2025-09-29 | 1 | RUN | N | FP-10311 | 2025-09-29 12:07 | 2025-09-29 14:00 | 1.88 | 10964 |
| 418805 | 2025-W40 | L1 | 2025-09-29 | 2 | RUN | Y | FP-10311 | 2025-09-29 14:00 | 2025-09-29 22:00 | 8.00 | 46748 |
| 418806 | 2025-W40 | L1 | 2025-09-29 | 3 | RUN | Y | FP-10311 | 2025-09-29 22:00 | 2025-09-30 00:23 | 2.38 | 13889 |
| 418807 | 2025-W40 | L1 | 2025-09-30 | 3 | DN-MATL | N | FP-10311 | 2025-09-30 00:23 | 2025-09-30 01:08 | 0.75 |   |
| 418808 | 2025-W40 | L1 | 2025-09-30 | 3 | RUN | N | FP-10311 | 2025-09-30 01:08 | 2025-09-30 04:25 | 3.28 | 19161 |
| 418809 | 2025-W40 | L1 | 2025-09-30 | 3 | CO-MIN | N | FP-10312 | 2025-09-30 04:25 | 2025-09-30 05:48 | 1.38 |   |
| 418810 | 2025-W40 | L1 | 2025-09-30 | 3 | RUN | N | FP-10312 | 2025-09-30 05:48 | 2025-09-30 06:00 | 0.20 | 1127 |
| 418811 | 2025-W40 | L1 | 2025-09-30 | 1 | PM | N |   | 2025-09-30 06:00 | 2025-09-30 10:00 | 4.00 |   |
| 418812 | 2025-W40 | L1 | 2025-09-30 | 1 | RUN | Y | FP-10312 | 2025-09-30 10:00 | 2025-09-30 11:05 | 1.08 | 6208 |
| 418813 | 2025-W40 | L1 | 2025-09-30 | 1 | DN-MECH | N | FP-10312 | 2025-09-30 11:05 | 2025-09-30 11:25 | 0.33 |   |
| 418814 | 2025-W40 | L1 | 2025-09-30 | 1 | RUN | N | FP-10312 | 2025-09-30 11:25 | 2025-09-30 14:00 | 2.58 | 14706 |
| 418815 | 2025-W40 | L1 | 2025-09-30 | 2 | RUN | Y | FP-10312 | 2025-09-30 14:00 | 2025-09-30 15:34 | 1.57 | 8944 |
| 418816 | 2025-W40 | L1 | 2025-09-30 | 2 | CO-MAJ | N | FP-11050 | 2025-09-30 15:34 | 2025-09-30 20:03 | 4.48 |   |
| 418817 | 2025-W40 | L1 | 2025-09-30 | 2 | RUN | N | FP-11050 | 2025-09-30 20:03 | 2025-09-30 22:00 | 1.95 | 10969 |
| 418818 | 2025-W40 | L1 | 2025-09-30 | 3 | RUN | Y | FP-11050 | 2025-09-30 22:00 | 2025-10-01 00:44 | 2.73 | 15393 |
| 418819 | 2025-W40 | L1 | 2025-10-01 | 3 | DN-MECH | N | FP-11050 | 2025-10-01 00:44 | 2025-10-01 01:57 | 1.22 |   |
| 418820 | 2025-W40 | L1 | 2025-10-01 | 3 | RUN | N | FP-11050 | 2025-10-01 01:57 | 2025-10-01 06:00 | 4.05 | 22856 |
| 418821 | 2025-W40 | L1 | 2025-10-01 | 1 | RUN | Y | FP-11050 | 2025-10-01 06:00 | 2025-10-01 08:18 | 2.30 | 12982 |
| 418822 | 2025-W40 | L1 | 2025-10-01 | 1 | DN-MATL | N | FP-11050 | 2025-10-01 08:18 | 2025-10-01 08:51 | 0.55 |   |
| 418823 | 2025-W40 | L1 | 2025-10-01 | 1 | RUN | N | FP-11050 | 2025-10-01 08:51 | 2025-10-01 14:00 | 5.15 | 29049 |
| 418824 | 2025-W40 | L1 | 2025-10-01 | 2 | RUN | Y | FP-11050 | 2025-10-01 14:00 | 2025-10-01 19:01 | 5.02 | 28302 |
| 418825 | 2025-W40 | L1 | 2025-10-01 | 2 | CO-MAJ | N | FP-12051 | 2025-10-01 19:01 | 2025-10-01 22:00 | 2.98 |   |
| 418826 | 2025-W40 | L1 | 2025-10-01 | 3 | CO-MAJ | Y | FP-12051 | 2025-10-01 22:00 | 2025-10-02 00:51 | 2.85 |   |
| 418827 | 2025-W40 | L1 | 2025-10-02 | 3 | RUN | N | FP-12051 | 2025-10-02 00:51 | 2025-10-02 05:07 | 4.27 | 26198 |
| 418828 | 2025-W40 | L1 | 2025-10-02 | 3 | DN-QA | N | FP-12051 | 2025-10-02 05:07 | 2025-10-02 06:00 | 0.88 |   |
| 418829 | 2025-W40 | L1 | 2025-10-02 | 1 | DN-QA | Y | FP-12051 | 2025-10-02 06:00 | 2025-10-02 06:37 | 0.62 |   |
| 418830 | 2025-W40 | L1 | 2025-10-02 | 1 | RUN | N | FP-12051 | 2025-10-02 06:37 | 2025-10-02 14:00 | 7.38 | 45344 |
| 418831 | 2025-W40 | L1 | 2025-10-02 | 2 | RUN | Y | FP-12051 | 2025-10-02 14:00 | 2025-10-02 17:02 | 3.03 | 18653 |
| 418832 | 2025-W40 | L1 | 2025-10-02 | 2 | CO-MAJ | N | FP-11060 | 2025-10-02 17:02 | 2025-10-02 22:00 | 4.97 |   |
| 418833 | 2025-W40 | L1 | 2025-10-02 | 3 | CO-MAJ | Y | FP-11060 | 2025-10-02 22:00 | 2025-10-02 23:18 | 1.30 |   |
| 418834 | 2025-W40 | L1 | 2025-10-02 | 3 | RUN | N | FP-11060 | 2025-10-02 23:18 | 2025-10-03 06:00 | 6.70 | 39033 |
| 418835 | 2025-W40 | L1 | 2025-10-03 | 1 | RUN | Y | FP-11060 | 2025-10-03 06:00 | 2025-10-03 07:12 | 1.20 | 7040 |
| 418836 | 2025-W40 | L1 | 2025-10-03 | 1 | DN-QA | N | FP-11060 | 2025-10-03 07:12 | 2025-10-03 08:15 | 1.05 |   |
| 418837 | 2025-W40 | L1 | 2025-10-03 | 1 | RUN | N | FP-11060 | 2025-10-03 08:15 | 2025-10-03 12:03 | 3.80 | 22074 |
| 418838 | 2025-W40 | L1 | 2025-10-03 | 1 | CO-MAJ | N | FP-10321 | 2025-10-03 12:03 | 2025-10-03 14:00 | 1.95 |   |
| 418839 | 2025-W40 | L1 | 2025-10-03 | 2 | CO-MAJ | Y | FP-10321 | 2025-10-03 14:00 | 2025-10-03 18:12 | 4.20 |   |
| 418840 | 2025-W40 | L1 | 2025-10-03 | 2 | RUN | N | FP-10321 | 2025-10-03 18:12 | 2025-10-03 22:00 | 3.80 | 21803 |
| 418841 | 2025-W40 | L1 | 2025-10-03 | 3 | RUN | Y | FP-10321 | 2025-10-03 22:00 | 2025-10-03 23:21 | 1.35 | 7706 |
| 418842 | 2025-W40 | L1 | 2025-10-03 | 3 | DN-MECH | N | FP-10321 | 2025-10-03 23:21 | 2025-10-03 23:44 | 0.38 |   |
| 418843 | 2025-W40 | L1 | 2025-10-03 | 3 | RUN | N | FP-10321 | 2025-10-03 23:44 | 2025-10-04 05:48 | 6.07 | 34807 |
| 418844 | 2025-W40 | L1 | 2025-10-04 | 3 | CO-MAJ | N | FP-13301 | 2025-10-04 05:48 | 2025-10-04 06:00 | 0.20 |   |
| 418845 | 2025-W40 | L1 | 2025-10-04 | 1 | CO-MAJ | Y | FP-13301 | 2025-10-04 06:00 | 2025-10-04 12:14 | 6.23 |   |
| 418846 | 2025-W40 | L1 | 2025-10-04 | 1 | RUN | N | FP-13301 | 2025-10-04 12:14 | 2025-10-04 14:00 | 1.77 | 10918 |
| 418847 | 2025-W40 | L1 | 2025-10-04 | 2 | RUN | Y | FP-13301 | 2025-10-04 14:00 | 2025-10-04 16:07 | 2.12 | 13061 |
| 418848 | 2025-W40 | L1 | 2025-10-04 | 2 | DN-MECH | N | FP-13301 | 2025-10-04 16:07 | 2025-10-04 16:29 | 0.37 |   |
| 418849 | 2025-W40 | L1 | 2025-10-04 | 2 | RUN | N | FP-13301 | 2025-10-04 16:29 | 2025-10-04 18:53 | 2.40 | 14790 |
| 418850 | 2025-W40 | L2 | 2025-09-29 | 1 | CO-MAJ | N | FP-12101 | 2025-09-29 06:00 | 2025-09-29 10:37 | 4.62 |   |
| 418851 | 2025-W40 | L2 | 2025-09-29 | 1 | RUN | N | FP-12101 | 2025-09-29 10:37 | 2025-09-29 14:00 | 3.38 | 16147 |
| 418852 | 2025-W40 | L2 | 2025-09-29 | 2 | RUN | Y | FP-12101 | 2025-09-29 14:00 | 2025-09-29 14:16 | 0.27 | 1297 |
| 418853 | 2025-W40 | L2 | 2025-09-29 | 2 | DN-MECH | N | FP-12101 | 2025-09-29 14:16 | 2025-09-29 15:00 | 0.73 |   |
| 418854 | 2025-W40 | L2 | 2025-09-29 | 2 | RUN | N | FP-12101 | 2025-09-29 15:00 | 2025-09-29 19:15 | 4.25 | 20255 |
| 418855 | 2025-W40 | L2 | 2025-09-29 | 2 | CO-MAJ | N | FP-20051 | 2025-09-29 19:15 | 2025-09-29 22:00 | 2.75 |   |
| 418856 | 2025-W40 | L2 | 2025-09-29 | 3 | CO-MAJ | Y | FP-20051 | 2025-09-29 22:00 | 2025-09-30 00:29 | 2.48 |   |
| 418857 | 2025-W40 | L2 | 2025-09-30 | 3 | RUN | N | FP-20051 | 2025-09-30 00:29 | 2025-09-30 06:00 | 5.52 | 28525 |
| 418858 | 2025-W40 | L2 | 2025-09-30 | 1 | RUN | Y | FP-20051 | 2025-09-30 06:00 | 2025-09-30 06:31 | 0.52 | 2638 |
| 418859 | 2025-W40 | L2 | 2025-09-30 | 1 | DN-MECH | N | FP-20051 | 2025-09-30 06:31 | 2025-09-30 08:00 | 1.48 |   |
| 418860 | 2025-W40 | L2 | 2025-09-30 | 1 | RUN | N | FP-20051 | 2025-09-30 08:00 | 2025-09-30 14:00 | 6.00 | 31022 |
| 418861 | 2025-W40 | L2 | 2025-09-30 | 2 | PM | N |   | 2025-09-30 14:00 | 2025-09-30 18:00 | 4.00 |   |

… (1,899 more rows in the original file)

## plan\_vs\_actual\_2025Q4.xlsx

[Open the file](inputs/plan_vs_actual_2025Q4.xlsx) · Excel workbook, 22 KB

**Sheet: Plan vs actual**

| Packaging plan vs actual, Q4 2025 (W40-W52) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Plan: LLM v2.3 as frozen, rounded to 100 bottles. Actual: good bottles per MES. Issued by Packaging Planning, 9 Jan 2026 |   |   |   |   |   |   |   |   |
| week | week\_start | line | item | description | planned\_bottles | planned\_hours | actual\_bottles | note |
| 2025-W40 | 2025-09-29 | L1 | FP-10311 | Lisinopril Tab 10 mg 90 ct | 90500 | 20.72 | 90762 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-10312 | Lisinopril Tab 10 mg 90 ct PL-G | 31000 | 7.1 | 30985 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-11050 | Amlodipine Tab 5 mg 90 ct | 120500 | 27.59 | 119551 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-12051 | Metformin Tab 500 mg 100 ct | 90400 | 21.46 | 90195 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-11060 | Amlodipine Tab 10 mg 90 ct | 67900 | 15.54 | 68147 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-10321 | Lisinopril Tab 20 mg 90 ct | 64200 | 14.7 | 64316 |   |
| 2025-W40 | 2025-09-29 | L1 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 38500 | 8.89 | 38769 |   |
| 2025-W40 | 2025-09-29 | L2 | FP-12101 | Metformin Tab 1000 mg 100 ct | 37700 | 10.51 | 37699 |   |
| 2025-W40 | 2025-09-29 | L2 | FP-20051 | Trazodone Tab 50 mg 100 ct | 70700 | 19.08 | 70862 |   |
| 2025-W40 | 2025-09-29 | L2 | FP-15101 | Prednisone Tab 10 mg 100 ct | 59200 | 15.98 | 59532 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 81200 | 25.71 | 81430 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-13305 | Gabapentin Cap 300 mg 500 ct | 32700 | 16.77 | 32465 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-12055 | Metformin Tab 500 mg 500 ct | 30700 | 16.4 | 31071 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-20055 | Trazodone Tab 50 mg 500 ct | 26300 | 14.05 | 26164 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-20051 | Trazodone Tab 50 mg 100 ct | 11200 | 3.68 | 11218 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-12105 | Metformin Tab 1000 mg 500 ct | 25700 | 14.33 | 25824 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-16075 | Methocarbamol Tab 750 mg 500 ct | 32900 | 18.34 | 33135 |   |
| 2025-W40 | 2025-09-29 | L3 | FP-15105 | Prednisone Tab 10 mg 500 ct | 12600 | 6.73 | 12643 |   |
| 2025-W40 | 2025-09-29 | L4 | FP-18018 | Folic Acid Tab 1 mg 1000 ct | 10600 | 8.49 | 10778 |   |
| 2025-W40 | 2025-09-29 | L4 | FP-11058 | Amlodipine Tab 5 mg 1000 ct | 6000 | 4.81 | 6052 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-10321 | Lisinopril Tab 20 mg 90 ct | 153100 | 35.05 | 151216 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-11050 | Amlodipine Tab 5 mg 90 ct | 94700 | 21.68 | 94376 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-11053 | Amlodipine Tab 5 mg 90 ct PL-M | 47700 | 10.92 | 47692 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-10311 | Lisinopril Tab 10 mg 90 ct | 101800 | 23.31 | 102237 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-11060 | Amlodipine Tab 10 mg 90 ct | 85100 | 19.48 | 84703 |   |
| 2025-W41 | 2025-10-06 | L1 | FP-12051 | Metformin Tab 500 mg 100 ct | 23400 | 5.56 | 23213 |   |
| 2025-W41 | 2025-10-06 | L2 | FP-12101 | Metformin Tab 1000 mg 100 ct | 106800 | 29.77 | 106540 |   |
| 2025-W41 | 2025-10-06 | L2 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 75700 | 19.81 | 75549 |   |
| 2025-W41 | 2025-10-06 | L2 | FP-12051 | Metformin Tab 500 mg 100 ct | 48700 | 13.14 | 48457 |   |
| 2025-W41 | 2025-10-06 | L2 | FP-19151 | Meloxicam Tab 15 mg 100 ct | 57800 | 15.6 | 58224 |   |
| 2025-W41 | 2025-10-06 | L2 | FP-20051 | Trazodone Tab 50 mg 100 ct | 57200 | 15.44 | 57609 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-12055 | Metformin Tab 500 mg 500 ct | 44100 | 23.55 | 44015 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-12056 | Metformin Tab 500 mg 500 ct PL-G | 30600 | 16.35 | 30594 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-17031 | Lithium Carb Cap 300 mg 100 ct | 57100 | 18.08 | 57333 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-12105 | Metformin Tab 1000 mg 500 ct | 39200 | 21.85 | 39310 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-20055 | Trazodone Tab 50 mg 500 ct | 22600 | 12.07 | 22653 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-18011 | Folic Acid Tab 1 mg 100 ct | 42300 | 13.91 | 42561 |   |
| 2025-W41 | 2025-10-06 | L3 | FP-15105 | Prednisone Tab 10 mg 500 ct | 19100 | 10.2 | 19062 |   |
| 2025-W41 | 2025-10-06 | L4 | FP-13305 | Gabapentin Cap 300 mg 500 ct | 54200 | 31.59 | 54398 |   |
| 2025-W41 | 2025-10-06 | L4 | FP-12055 | Metformin Tab 500 mg 500 ct | 26100 | 15.95 | 26181 |   |
| 2025-W41 | 2025-10-06 | L4 | FP-10318 | Lisinopril Tab 10 mg 1000 ct | 14400 | 11.54 | 14342 |   |
| 2025-W41 | 2025-10-06 | L4 | FP-14048 | Furosemide Tab 40 mg 1000 ct | 8600 | 6.89 | 8658 |   |
| 2025-W41 | 2025-10-06 | L4 | FP-17038 | Lithium Carb Cap 300 mg 1000 ct | 11700 | 8.82 | 11754 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-11050 | Amlodipine Tab 5 mg 90 ct | 132100 | 30.24 | 131653 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-11053 | Amlodipine Tab 5 mg 90 ct PL-M | 46000 | 10.53 | 46270 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-10311 | Lisinopril Tab 10 mg 90 ct | 89700 | 20.54 | 89979 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-11060 | Amlodipine Tab 10 mg 90 ct | 85100 | 19.48 | 84888 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-10321 | Lisinopril Tab 20 mg 90 ct | 82300 | 18.84 | 82867 |   |
| 2025-W42 | 2025-10-13 | L1 | FP-12051 | Metformin Tab 500 mg 100 ct | 68900 | 16.37 | 68924 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 94000 | 24.59 | 94003 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-12051 | Metformin Tab 500 mg 100 ct | 81600 | 22.01 | 81846 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-12101 | Metformin Tab 1000 mg 100 ct | 27800 | 7.75 | 27869 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-20051 | Trazodone Tab 50 mg 100 ct | 84800 | 22.89 | 84585 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-15101 | Prednisone Tab 10 mg 100 ct | 55900 | 15.09 | 55282 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-14041 | Furosemide Tab 40 mg 100 ct | 51400 | 13.87 | 51284 |   |
| 2025-W42 | 2025-10-13 | L2 | FP-19151 | Meloxicam Tab 15 mg 100 ct | 36300 | 9.8 | 36194 |   |
| 2025-W42 | 2025-10-13 | L3 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 41300 | 13.08 | 41172 |   |

… (237 more rows in the original file)

**Sheet: Line weeks**

| Line calendar and overtime, Q4 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Overtime is Saturday 06:00 to Sunday 06:00. Site closed from Thu 06:00 in W48 (Thanksgiving) and from Wed 06:00 in W52 (Christmas). |   |   |   |   |   |   |   |   |
| week | week\_start | line | sched\_hrs | pm\_hrs | max\_ot\_hrs | planned\_reg\_hrs | planned\_ot\_hrs | actual\_ot\_hrs |
| 2025-W40 | 2025-09-29 | L1 | 120 | 4 | 24 | 116 | 0 | 12.9 |
| 2025-W40 | 2025-09-29 | L2 | 120 | 4 | 24 | 45.6 | 0 | 0 |
| 2025-W40 | 2025-09-29 | L3 | 120 | 4 | 24 | 116 | 0 | 18.1 |
| 2025-W40 | 2025-09-29 | L4 | 120 | 4 | 24 | 13.3 | 0 | 0 |
| 2025-W41 | 2025-10-06 | L1 | 120 | 4 | 24 | 116 | 0 | 3.5 |
| 2025-W41 | 2025-10-06 | L2 | 120 | 4 | 24 | 93.8 | 0 | 0 |
| 2025-W41 | 2025-10-06 | L3 | 120 | 4 | 24 | 116 | 0 | 18 |
| 2025-W41 | 2025-10-06 | L4 | 120 | 4 | 24 | 74.8 | 0 | 0 |
| 2025-W42 | 2025-10-13 | L1 | 120 | 4 | 24 | 116 | 0 | 4 |
| 2025-W42 | 2025-10-13 | L2 | 120 | 4 | 24 | 116 | 0 | 17.4 |
| 2025-W42 | 2025-10-13 | L3 | 120 | 4 | 24 | 116 | 0 | 15.9 |
| 2025-W42 | 2025-10-13 | L4 | 120 | 4 | 24 | 30.6 | 0 | 0 |
| 2025-W43 | 2025-10-20 | L1 | 120 | 4 | 24 | 116 | 0 | 9.8 |
| 2025-W43 | 2025-10-20 | L2 | 120 | 4 | 24 | 65.5 | 0 | 0 |
| 2025-W43 | 2025-10-20 | L3 | 120 | 4 | 24 | 116 | 0 | 13.8 |
| 2025-W43 | 2025-10-20 | L4 | 120 | 4 | 24 | 25 | 0 | 0 |
| 2025-W44 | 2025-10-27 | L1 | 120 | 4 | 24 | 116 | 0 | 7.7 |
| 2025-W44 | 2025-10-27 | L2 | 120 | 4 | 24 | 46 | 0 | 0 |
| 2025-W44 | 2025-10-27 | L3 | 120 | 4 | 24 | 116 | 0 | 19.2 |
| 2025-W44 | 2025-10-27 | L4 | 120 | 4 | 24 | 25.3 | 0 | 0 |
| 2025-W45 | 2025-11-03 | L1 | 120 | 4 | 24 | 116 | 0 | 5 |
| 2025-W45 | 2025-11-03 | L2 | 120 | 4 | 24 | 116 | 0 | 10 |
| 2025-W45 | 2025-11-03 | L3 | 120 | 4 | 24 | 116 | 0 | 22.4 |
| 2025-W45 | 2025-11-03 | L4 | 120 | 4 | 24 | 74.5 | 0 | 0 |
| 2025-W46 | 2025-11-10 | L1 | 120 | 4 | 24 | 116 | 0 | 0 |
| 2025-W46 | 2025-11-10 | L2 | 120 | 4 | 24 | 103.9 | 0 | 0.1 |
| 2025-W46 | 2025-11-10 | L3 | 120 | 4 | 24 | 116 | 0 | 21.7 |
| 2025-W46 | 2025-11-10 | L4 | 120 | 4 | 24 | 21 | 0 | 0 |
| 2025-W47 | 2025-11-17 | L1 | 120 | 4 | 24 | 116 | 0 | 3.7 |
| 2025-W47 | 2025-11-17 | L2 | 120 | 4 | 24 | 81.1 | 0 | 0 |
| 2025-W47 | 2025-11-17 | L3 | 120 | 4 | 24 | 116 | 0 | 8.8 |
| 2025-W47 | 2025-11-17 | L4 | 120 | 4 | 24 | 30 | 0 | 0 |
| 2025-W48 | 2025-11-24 | L1 | 72 | 4 | 0 | 68 | 0 | 0 |
| 2025-W48 | 2025-11-24 | L2 | 72 | 4 | 0 | 68 | 0 | 0 |
| 2025-W48 | 2025-11-24 | L3 | 72 | 4 | 0 | 68 | 0 | 0 |
| 2025-W48 | 2025-11-24 | L4 | 72 | 4 | 0 | 36.2 | 0 | 0 |
| 2025-W49 | 2025-12-01 | L1 | 120 | 4 | 24 | 116 | 0 | 6.7 |
| 2025-W49 | 2025-12-01 | L2 | 120 | 4 | 24 | 98.3 | 0 | 0 |
| 2025-W49 | 2025-12-01 | L3 | 120 | 4 | 24 | 116 | 0 | 17.9 |
| 2025-W49 | 2025-12-01 | L4 | 120 | 4 | 24 | 50.7 | 0 | 0 |
| 2025-W50 | 2025-12-08 | L1 | 120 | 4 | 24 | 116 | 0 | 6.6 |
| 2025-W50 | 2025-12-08 | L2 | 120 | 4 | 24 | 43.5 | 0 | 0 |
| 2025-W50 | 2025-12-08 | L3 | 120 | 4 | 24 | 116 | 0 | 22.8 |
| 2025-W50 | 2025-12-08 | L4 | 120 | 4 | 24 | 62.7 | 0 | 0 |
| 2025-W51 | 2025-12-15 | L1 | 120 | 4 | 24 | 113.6 | 0 | 4.5 |
| 2025-W51 | 2025-12-15 | L2 | 120 | 4 | 24 | 41.9 | 0 | 0 |
| 2025-W51 | 2025-12-15 | L3 | 120 | 4 | 24 | 116 | 0 | 23.4 |
| 2025-W51 | 2025-12-15 | L4 | 120 | 4 | 24 | 25 | 0 | 0 |
| 2025-W52 | 2025-12-22 | L1 | 48 | 0 | 0 | 39.2 | 0 | 0 |
| 2025-W52 | 2025-12-22 | L2 | 48 | 0 | 0 | 9.3 | 0 | 0 |
| 2025-W52 | 2025-12-22 | L3 | 48 | 0 | 0 | 48 | 0 | 0 |
| 2025-W52 | 2025-12-22 | L4 | 48 | 0 | 0 | 18.2 | 0 | 0 |
