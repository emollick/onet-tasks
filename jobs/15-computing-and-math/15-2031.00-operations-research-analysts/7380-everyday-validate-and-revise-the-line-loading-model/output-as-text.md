# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## line\_loading\_inputs\_2026W06.xlsx

[Open the file](output/line_loading_inputs_2026W06.xlsx) · Excel workbook, 16 KB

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

**Sheet: LineTimes**

| line | eff\_run | co\_major\_hrs | co\_minor\_hrs | New in v3.0. Set by Operations Research at validation; not part of the weekly fill-in. |
|---|---|---|---|---|
| L1 | 0.814 | 5.19 | 1.73 | eff\_run: standard run hours / (running + unplanned stop hours). Changeovers are not included. |
| L2 | 0.822 | 5.59 | 1.73 | co\_major\_hrs: hours per major changeover (different bulk code, or first item of the week). |
| L3 | 0.802 | 6.37 | 1.73 | co\_minor\_hrs: hours per minor changeover (same bulk code, other count or label). One value; none was seen on L2 or L4. |
| L4 | 0.839 | 5.32 | 1.73 | Source: packaging event log, 2025-W40 to W48. EFF on the Params sheet is not used by v3.0 except in its --v1 check. |

## line\_loading\_plan\_v3\_0\_2026W06.xlsx

[Open the file](output/line_loading_plan_v3_0_2026W06.xlsx) · Excel workbook, 12 KB

**Sheet: Summary**

| Packaging line plan, 2026-W06 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line Loading Model v3.0. Input: line\_loading\_inputs\_2026W06.xlsx |   |   |   |   |   |   |   |   |   |   |   |   |
| Overtime (Saturday): L3 1.3 h; L4 2.2 h |   |   |   |   |   |   |   |   |   |   |   |   |
| Items short: none |   |   |   |   |   |   |   |   |   |   |   |   |
| Checks: all passed |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Items | Bottles | Run hrs, stops included | Major changeovers | Minor changeovers | Changeover hrs | Total hrs | Regular hrs | Overtime hrs | Regular limit | Overtime limit | Crew cost \$ |
| L1 | 4 | 498000 | 91.1789 | 4 | 0 | 20.76 | 111.939 | 111.939 | 0 | 116 | 24 | 46118.8 |
| L2 | 5 | 352000 | 82.1843 | 3 | 2 | 20.23 | 102.414 | 102.414 | 0 | 116 | 24 | 40556.1 |
| L3 | 7 | 254800 | 86.6685 | 4 | 3 | 30.67 | 117.338 | 116 | 1.3385 | 116 | 24 | 37998.5 |
| L4 | 6 | 179200 | 89.8576 | 5 | 1 | 28.33 | 118.188 | 116 | 2.1876 | 116 | 24 | 35545.8 |
| All | 22 | 1284000 | 349.889 | 16 | 6 | 99.99 | 449.879 | 446.353 | 3.5261 | 464 | 96 | 160219 |
| Hours are expected values. In the 52 line-weeks of Q4 2025 half came within 1.8 h of the model and nine in ten within 3.7 h. |   |   |   |   |   |   |   |   |   |   |   |   |
| A line planned close to its regular limit can therefore run a few hours into Saturday, or finish before it. |   |   |   |   |   |   |   |   |   |   |   |   |
| Regular limit is scheduled hours less PM. Overtime is Saturday 06:00 to Sunday 06:00. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plan**

| Line | Bulk code | Item | Description | Bottles | Changeover | Changeover hrs | Run hrs | Total hrs |
|---|---|---|---|---|---|---|---|---|
| L1 | B1032 | FP-10321 | Lisinopril Tab 20 mg 90 ct | 157100 | Major | 5.19 | 28.7199 | 33.9099 |
| L1 | B1105 | FP-11050 | Amlodipine Tab 5 mg 90 ct | 96300 | Major | 5.19 | 17.6049 | 22.7949 |
| L1 | B1106 | FP-11060 | Amlodipine Tab 10 mg 90 ct | 160700 | Major | 5.19 | 29.378 | 34.568 |
| L1 | B1330 | FP-13301 | Gabapentin Cap 300 mg 100 ct | 83900 | Major | 5.19 | 15.4762 | 20.6662 |
| L1 total |   | 4 items | 111.9 regular, 0.0 overtime | 498000 | 4 maj, 0 min | 20.76 | 91.1789 | 111.939 |
| L2 | B1031 | FP-10311 | Lisinopril Tab 10 mg 90 ct | 77700 | Major | 5.59 | 16.0758 | 21.6658 |
| L2 | B1031 | FP-10312 | Lisinopril Tab 10 mg 90 ct PL-G | 65900 | Minor | 1.73 | 13.6344 | 15.3644 |
| L2 | B1205 | FP-12051 | Metformin Tab 500 mg 100 ct | 120900 | Major | 5.59 | 25.8036 | 31.3936 |
| L2 | B1210 | FP-12101 | Metformin Tab 1000 mg 100 ct | 47600 | Major | 5.59 | 10.4905 | 16.0805 |
| L2 | B1210 | FP-12105 | Metformin Tab 1000 mg 500 ct | 39900 | Minor | 1.73 | 16.18 | 17.91 |
| L2 total |   | 5 items | 102.4 regular, 0.0 overtime | 352000 | 3 maj, 2 min | 20.23 | 82.1843 | 102.414 |
| L3 | B1607 | FP-16075 | Methocarbamol Tab 750 mg 500 ct | 30900 | Major | 6.37 | 13.9597 | 20.3297 |
| L3 | B1801 | FP-18011 | Folic Acid Tab 1 mg 100 ct | 37800 | Major | 6.37 | 10.071 | 16.441 |
| L3 | B1801 | FP-18018 | Folic Acid Tab 1 mg 1000 ct | 15900 | Minor | 1.73 | 11.0141 | 12.7441 |
| L3 | B1915 | FP-19151 | Meloxicam Tab 15 mg 100 ct | 49200 | Major | 6.37 | 13.1083 | 19.4783 |
| L3 | B1915 | FP-19155 | Meloxicam Tab 15 mg 500 ct | 20100 | Minor | 1.73 | 8.7022 | 10.4322 |
| L3 | B2005 | FP-20051 | Trazodone Tab 50 mg 100 ct | 83300 | Major | 6.37 | 22.1934 | 28.5634 |
| L3 | B2005 | FP-20055 | Trazodone Tab 50 mg 500 ct | 17600 | Minor | 1.73 | 7.6198 | 9.3498 |
| L3 total |   | 7 items | 116.0 regular, 1.3 overtime | 254800 | 4 maj, 3 min | 30.67 | 86.6685 | 117.338 |
| L4 | B1031 | FP-10318 | Lisinopril Tab 10 mg 1000 ct | 10800 | Major | 5.32 | 6.7044 | 12.0244 |
| L4 | B1205 | FP-12055 | Metformin Tab 500 mg 500 ct | 65200 | Major | 5.32 | 30.8379 | 36.1579 |
| L4 | B1205 | FP-12056 | Metformin Tab 500 mg 500 ct PL-G | 42500 | Minor | 1.73 | 20.1014 | 21.8314 |
| L4 | B1330 | FP-13305 | Gabapentin Cap 300 mg 500 ct | 24000 | Major | 5.32 | 10.8354 | 16.1554 |
| L4 | B1404 | FP-14048 | Furosemide Tab 40 mg 1000 ct | 27200 | Major | 5.32 | 16.8852 | 22.2052 |
| L4 | B1510 | FP-15105 | Prednisone Tab 10 mg 500 ct | 9500 | Major | 5.32 | 4.4933 | 9.8133 |
| L4 total |   | 6 items | 116.0 regular, 2.2 overtime | 179200 | 5 maj, 1 min | 28.33 | 89.8576 | 118.188 |
| All lines |   | 22 runs | 446.4 regular, 3.5 overtime | 1284000 | 16 maj, 6 min | 99.99 | 349.889 | 449.879 |
| Keep items of the same bulk code together on a line: the first takes the major changeover, the rest a minor one. The model does not set the order of bulk codes or of items within one. |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Plan recomputed from bottles, outside the solver (OR-STD-04, V2 and V3) |   |   |   |
|---|---|---|---|
| Test | Check | Found | Result |
| V2 | Requirement balance: required = planned + short, every item | largest difference 0 bottles | Pass |
| V2 | Line hours within regular + overtime limit, every line | least room 21.8 h | Pass |
| V2 | Every item is on a line with a standard speed on the Rates sheet | 22 of 22 rows | Pass |
| V2 | Cost recomputed from bottles agrees with the solver objective | \$160219.24 against \$160219.24 | Pass |
| V3 | Solver status | Optimization terminated successfully. (HiGHS Status 7: Optimal) | Pass |
| V3 | Optimality gap | 0.0000% | Pass |

**Sheet: Balance**

| Item | Description | Required | Planned | Short | Difference |
|---|---|---|---|---|---|
| FP-10311 | Lisinopril Tab 10 mg 90 ct | 77700 | 77700 | 0 | 0 |
| FP-10312 | Lisinopril Tab 10 mg 90 ct PL-G | 65900 | 65900 | 0 | 0 |
| FP-10318 | Lisinopril Tab 10 mg 1000 ct | 10800 | 10800 | 0 | 0 |
| FP-10321 | Lisinopril Tab 20 mg 90 ct | 157100 | 157100 | 0 | 0 |
| FP-11050 | Amlodipine Tab 5 mg 90 ct | 96300 | 96300 | 0 | 0 |
| FP-11060 | Amlodipine Tab 10 mg 90 ct | 160700 | 160700 | 0 | 0 |
| FP-12051 | Metformin Tab 500 mg 100 ct | 120900 | 120900 | 0 | 0 |
| FP-12055 | Metformin Tab 500 mg 500 ct | 65200 | 65200 | 0 | 0 |
| FP-12056 | Metformin Tab 500 mg 500 ct PL-G | 42500 | 42500 | 0 | 0 |
| FP-12101 | Metformin Tab 1000 mg 100 ct | 47600 | 47600 | 0 | 0 |
| FP-12105 | Metformin Tab 1000 mg 500 ct | 39900 | 39900 | 0 | 0 |
| FP-13301 | Gabapentin Cap 300 mg 100 ct | 83900 | 83900 | 0 | 0 |
| FP-13305 | Gabapentin Cap 300 mg 500 ct | 24000 | 24000 | 0 | 0 |
| FP-14048 | Furosemide Tab 40 mg 1000 ct | 27200 | 27200 | 0 | 0 |
| FP-15105 | Prednisone Tab 10 mg 500 ct | 9500 | 9500 | 0 | 0 |
| FP-16075 | Methocarbamol Tab 750 mg 500 ct | 30900 | 30900 | 0 | 0 |
| FP-18011 | Folic Acid Tab 1 mg 100 ct | 37800 | 37800 | 0 | 0 |
| FP-18018 | Folic Acid Tab 1 mg 1000 ct | 15900 | 15900 | 0 | 0 |
| FP-19151 | Meloxicam Tab 15 mg 100 ct | 49200 | 49200 | 0 | 0 |
| FP-19155 | Meloxicam Tab 15 mg 500 ct | 20100 | 20100 | 0 | 0 |
| FP-20051 | Trazodone Tab 50 mg 100 ct | 83300 | 83300 | 0 | 0 |
| FP-20055 | Trazodone Tab 50 mg 500 ct | 17600 | 17600 | 0 | 0 |
| All |   | 1284000 | 1284000 | 0 | 0 |

## line\_loading\_v3\_0.py

[Open the file](output/line_loading_v3_0.py) · Python code, 23 KB

```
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
```

## validation\_record\_LLM\_v2\_3\_v3\_0.docx

[Open the file](output/validation_record_LLM_v2_3_v3_0.docx) · Word document, 119 KB

Versions 2.3 and 3.0, tested under OR-STD-04 Rev 3 on fourth-quarter 2025 data (2025-W40 to W52). January 27, 2026.

#### 1. Result

**Version 2.3 fails the standard. The revised model, version 3.0, passes all four tests. Recommended disposition: approve version 3.0, withdraw version 2.3, and freeze week 2026-W06 from the version 3.0 plan.**

[TABLE]

**The model caused the fourth-quarter overtime.** It allows for changeovers only through a flat 65% efficiency, set in 2022 when lines averaged 3.3 items a week. They now average 5.4, and the model does not see the extra changeovers. It understated line hours by about 11.5 hours per line-week, so it filled Lines 1 and 3 past their limits and reported no overtime. With version 3.0 hours, the same frozen plans need 315 hours of Saturday work; 294 were worked. In those 11 weeks Lines 2 and 4 stood idle for 1,048 hours.

**It caused most of the holiday shortfall, but not all of it.** The W48 plan needed 305 hours and only 272 were available; W52 overfilled Lines 1 and 3. Re-planned with version 3.0, W52 fits in full. W48 would still have been about 15,700 bottles short, against 148,800 actually short, because the closure left too few hours.

**Week 2026-W06.** The version 2.3 plan shows no overtime but would need about 27 hours of it (Line 2, 9 hours; Line 3, 18 hours). The version 3.0 plan meets every requirement with 3.5 hours (Line 3, 1.3; Line 4, 2.2) and costs \$14,200 less, 8%, on the same basis. If version 3.0 is not approved by Thursday, January 29, the version 2.3 plan should be frozen only with Saturday crews booked on Lines 2 and 3.

**Main caution.** Version 3.0 moves work to Lines 2 and 4, and W06 loads Line 4 more heavily than in any week of the quarter. Its hours there are less certain; section 7 gives the size.

#### 2. Data

| **File**                                            | **Used for**                                                |
|-----------------------------------------------------|-------------------------------------------------------------|
| packaging_event_log_2025Q4.csv, event_log_codes.txt | Actual hours, changeovers and good bottles by line and week |
| plan_vs_actual_2025Q4.xlsx                          | Frozen plans, line calendar, overtime worked                |
| line_loading_inputs_2026W06.xlsx                    | Standard speeds, bulk codes, crew costs, W06 requirement    |
| OR-MD-011, line_loading_v2_3.py                     | Formulation and code of the model in use                    |

**Line-weeks.** All 52 were used (4 lines, 13 weeks). W40 to W48 are the 36 calibration line-weeks; W49 to W52 are the 16 test line-weeks. None was removed as an outlier, and the two holiday weeks are included.

**Left out, as section 2 of the standard requires.** PM (192 h), idle time (1,136 h) and three engineering trials (27.5 h).

**Checks.** The log’s 1,958 rows have no gaps, overlaps or duplicates. Its good bottles match the planning file for every item, line and week. Changeover hours were added over continuation rows, and changeovers were counted on new rows only. The 280 counted equal the bulk codes and items actually run, so restarts after stops are not in the count. Standard speeds and crew costs were taken as given.

#### 3. Model in use: version 2.3

| **Full quarter** | **T1 all lines** | **T2 L1**   | **T2 L2**    | **T2 L3**    | **T2 L4**    | **T3**      | **T4 slope** | **T4 p-value** |
|------------------|------------------|-------------|--------------|--------------|--------------|-------------|--------------|----------------|
| Limit            | ±3%              | ±5%         | ±5%          | ±5%          | ±5%          | 8%          |              | 0.05           |
| v2.3             | **−12.8% ✗**     | **−5.4% ✗** | **−12.0% ✗** | **−15.9% ✗** | **−22.9% ✗** | **15.6% ✗** | +1.69 h      | **0.0003 ✗**   |

Version 2.3 fails every test. Actual hours exceeded its prediction in 50 of 52 line-weeks, by 11.5 hours on average and 29 at most, and the gap grows by 1.7 hours with each changeover.

(picture)

**Why.** In the quarter 30% of commercial line hours were changeovers. A major took 5.7 hours and a minor 1.7, whatever the run length. Lines turned out standard hours at about 81% of running and stopped time, not 65%. Version 2.3 therefore overcharges running and charges nothing for a changeover. On a full line the two errors cancel at about four major changeovers; Lines 1 and 3 had six to eight changeovers in every full week. Because changeovers look free, the model also spreads items across lines without restraint.

**Other causes considered.** Efficiency while running held between 80% and 83% in every week, so the lines did not slow down. Unplanned stops were 4.5% of commercial hours. The three trials fell on Lines 2 and 4 in weeks when those lines worked no overtime. The holiday hours were entered correctly in the calendar. None of these explains the overtime.

**Pattern of overtime.** Overtime was worked in 24 line-weeks. Version 3.0 hours put the frozen plan over its regular limit in 23 of them; the exception is 0.1 hour on Line 2 in W46. In nine line-weeks they exceed even the full overtime limit, or the holiday hours. Those are the same nine in which items were left unrun and rolled to the next week. Re-planning the same requirements with version 3.0 gives 11 hours of overtime for the quarter and 9% lower crew cost over the 11 full weeks. That is a best case: it assumes bulk and components were ready on the new lines.

#### 4. Revision: version 3.0

Changeovers become decisions of the model. Two sets of yes/no variables are added, so the model is now a mixed-integer program and the first digit of the version rises (section 6 of the standard).

| **Added or changed**                                                                      | **Meaning**                                                                                                                   |
|-------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| y(i,l), z(b,l)                                                                            | 1 if item i is run on line l; 1 if bulk code b is set up on line l                                                            |
| h(i,l) = 1000 / (60 · v(i,l) · E(l))                                                      | E(l), run efficiency: standard run hours / (running + unplanned stop hours). Replaces EFF                                     |
| Σ_(i) h(i,l)·x(i,l) + M(l)·Σ_(b) z(b,l) + m·\[Σ_(i) y(i,l) − Σ_(b) z(b,l)\] = r(l) + o(l) | Line hours. Each bulk code on a line costs one major changeover, M(l); each further item of that bulk code costs one minor, m |
| x(i,l) ≤ U(i,l)·y(i,l); y(i,l) ≤ z(b(i),l)                                                | No bottles without a set-up. U is the smaller of the requirement and what the line can make in its full hours                 |

The objective, the requirement rows and the hour limits are unchanged. Planners fill in the same five sheets as before; the new values sit on one added sheet, LineTimes.

Parameters, from calibration weeks only, with 95% intervals

| **Parameter**            | **L1**        | **L2**        | **L3**        | **L4**        | **Basis**             |
|--------------------------|---------------|---------------|---------------|---------------|-----------------------|
| Run efficiency E(l)      | 0.814 ± 0.009 | 0.822 ± 0.013 | 0.802 ± 0.009 | 0.839 ± 0.017 | 9 weeks per line      |
| Major changeover M(l), h | 5.19 ± 0.28   | 5.59 ± 0.37   | 6.37 ± 0.36   | 5.32 ± 0.37   | 44, 45, 50, 33 events |
| Minor changeover m, h    | 1.73 ± 0.16   | 1.73\*        | 1.73 ± 0.16   | 1.73\*        | 26 events, L1 and L3  |

Each is a direct ratio from the event log: hours divided by hours, or changeover hours divided by changeovers counted. (\*) No minor changeover was recorded on Lines 2 or 4, so the Line 1 and 3 average is used there.

Alternatives, tested on the test weeks

| **Form tried**                              | **Calibration error, h** | **T1**    | **T2 worst line** | **T3**      | **T4 p** | **Test weeks** |
|---------------------------------------------|--------------------------|-----------|-------------------|-------------|----------|----------------|
| A. v2.3 with EFF re-estimated, 0.572        | 7.7                      | −3.0%     | **−11.3% (L4) ✗** | **13.9% ✗** | 0.89     | **Fail**       |
| B. v2.3 with one EFF per line               | 5.8                      | −2.7%     | **−7.1% (L3) ✗**  | **12.0% ✗** | 0.32     | **Fail**       |
| C. Changeovers; same values on all lines    | 4.1                      | −0.1%     | **−5.4% (L3) ✗**  | 4.0%        | 0.21     | **Fail**       |
| D. C with major changeover by line          | 2.8                      | +0.1%     | −1.8% (L3)        | 2.8%        | 0.32     | Pass           |
| **E. D with run efficiency by line (v3.0)** | **2.7**                  | **+0.1%** | **−2.6% (L4)**    | **2.8%**    | **0.77** | **Pass**       |
| F. E with minor changeover by line          | 2.7                      | 0.0%      | −2.6% (L4)        | 2.8%        | 0.71     | Pass           |

Re-estimating alone (A, B) does not pass, so the standard requires a change of structure. Form B passes all four tests on the calibration weeks and fails only on the test weeks. The choice among D, E and F rests on calibration weeks only. Calibration error is the root-mean-square miss when each week is predicted from the other eight. Major changeovers and run efficiency both differ by line (F-tests, p \< 0.001). F adds nothing and would need minor changeover times for Lines 2 and 4 that do not exist.

#### 5. Tests of the revision

| **Test weeks, W49 to W52** | **T1 all lines** | **T2 L1**   | **T2 L2**    | **T2 L3**    | **T2 L4**    | **T3**      | **T4 slope** | **T4 p-value** |
|----------------------------|------------------|-------------|--------------|--------------|--------------|-------------|--------------|----------------|
| Limit                      | ±3%              | ±5%         | ±5%          | ±5%          | ±5%          | 8%          |              | 0.05           |
| v2.3                       | **−14.7% ✗**     | **−6.9% ✗** | **−11.1% ✗** | **−20.2% ✗** | **−22.0% ✗** | **18.3% ✗** | +1.97 h      | **0.023 ✗**    |
| v3.0                       | +0.1%            | +1.7%       | +1.1%        | −0.8%        | −2.6%        | 2.8%        | +0.08 h      | 0.77           |

T4 rests on 16 line-weeks, a small sample, but the same 16 are enough to fail version 2.3. Over all 52 line-weeks version 3.0 gives T1 0.0%, T3 2.5% and T4 p = 0.60; 36 of those were used to estimate it.

| **Verification**                      | **Finding**                                                                                                                                                                   | **Result** |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| V1 Old model recovered                | Changeover hours zero and 0.65 on every line: \$154,860.57, against \$154,860.57 from v2.3 on the W06 workbook. Difference 0.000% (limit 0.1%). Also equal on all 13 Q4 weeks | Pass       |
| V2 Plan recomputed outside the solver | All 22 items balance to the bottle; every line is within regular plus overtime limits (least room 21.8 h); all 22 runs are on qualified lines; cost agrees to the cent        | Pass       |
| V3 Solver                             | Status optimal (HiGHS). Optimality gap 0.0000%. Under 2 seconds                                                                                                               | Recorded   |

The script repeats V2 and V3 on every weekly run and marks the plan “do not freeze” if any check fails.

#### 6. Effect on the plan: week 2026-W06

Requirement: 22 items, 1,284,000 bottles. The fair comparison is between the last two columns, which charge both plans the same version 3.0 hours.

[TABLE]

Items by line (item numbers without the FP- prefix)

| **Line** | **v2.3 plan: item (1,000 bottles)**                                                             | **v3.0 plan: item (1,000 bottles)**                                                              |
|----------|-------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| L1       | 10311 (77.7), 10312 (65.9), 10321 (157.1), 11050 (45.3), 11060 (160.7)                          | 10321 (157.1), 11050 (96.3), 11060 (160.7), 13301 (83.9)                                         |
| L2       | 11050 (51.0), 12051 (120.9), 12101 (47.6), 13301 (80.2), 19151 (49.2), 20051 (83.3)             | 10311 (77.7), 10312 (65.9), 12051 (120.9), 12101 (47.6), 12105 (39.9)                            |
| L3       | 12055 (65.2), 12056 (35.0), 12105 (39.9), 13301 (3.7), 16075 (30.9), 18011 (37.8), 20055 (17.6) | 16075 (30.9), 18011 (37.8), 18018 (15.9), 19151 (49.2), 19155 (20.1), 20051 (83.3), 20055 (17.6) |
| L4       | 10318 (10.8), 12056 (7.5), 13305 (24.0), 14048 (27.2), 15105 (9.5), 18018 (15.9), 19155 (20.1)  | 10318 (10.8), 12055 (65.2), 12056 (42.5), 13305 (24.0), 14048 (27.2), 15105 (9.5)                |

Version 3.0 keeps items of one bulk code together and splits no item across lines. **A plan with no Saturday work costs \$395 more (\$160,615).** To get it, set max_ot_hrs to 0 for all lines on the Calendar sheet and run again. It splits FP-12056 between Lines 2 and 4 and leaves Line 4 at exactly 116.0 hours, so a small overrun there is still likely.

#### 7. Limits

- **Lines 2 and 4 at high load.** Line 4 ran at most 91 commercial hours in a fourth-quarter week; W06 plans 118. If its run efficiency falls to the all-line average of 0.815, its W06 overtime is 4.8 hours, not 2.2.

- **Minor changeovers on Lines 2 and 4.** None was recorded in the quarter; W06 has two on Line 2 and one on Line 4. Each hour over 1.73 adds an hour to the line.

- **Pairings not run in the quarter.** W06 puts FP-10311, FP-10312 and FP-12105 on Line 2 and FP-18018 on Line 3. All are qualified on the Rates sheet. Planning should confirm format parts and crews before the freeze.

- **Single weeks.** Hours are expected values. Half of the line-weeks came within 1.8 hours and nine in ten within 3.7; the largest miss was 6.0. If every changeover ran 10% long, W06 would need about 9 hours of overtime.

- **Not modelled.** The order of bulk codes, late bulk or components, a minimum Saturday call-out or run size, and engineering trials. For a week with a trial, take its hours off sched_hrs for that line.

- **Holiday weeks.** Only eight of the 52 line-weeks fell in a short week, four of them in the test weeks.

**Next review:** January 2027, on fourth-quarter 2026 data, or earlier if the structure changes. An interim check after the first full quarter of use is advised, because Lines 2 and 4 will by then have run at the new loads. OR-MD-011 must be reissued to describe version 3.0.

#### 8. Sign-off

| **Role**                      | **Name**                           | **Signature** | **Date** |
|-------------------------------|------------------------------------|---------------|----------|
| Prepared by                   | Jeremy Evans, Operations Research  |               |          |
| Reviewed by (Director, OR)    | Leticia Rivera                     |               |          |
| Accepted by (model user)      | Pedro Kowalski, Packaging Planning |               |          |
| Approved by (VP Supply Chain) | Aisha Holmes                       |               |          |

## validation\_workings\_2025Q4.xlsx

[Open the file](output/validation_workings_2025Q4.xlsx) · Excel workbook, 34 KB

**Sheet: Tests**

| OR-STD-04 acceptance tests, computed from the LineWeeks sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Test | Limit | v2.3, full quarter | v2.3, test weeks | v3.0, test weeks | v3.0, full quarter (36 of 52 line-weeks used for estimation) |
| T1 bias, all lines | ±3% | -0.1277 | -0.1467 | 0.0006 | 0.0003 |
| T2 bias, L1 | ±5% | -0.0545 | -0.0689 | 0.0171 | 0.0065 |
| T2 bias, L2 | ±5% | -0.1205 | -0.1106 | 0.011 | 0.0021 |
| T2 bias, L3 | ±5% | -0.1586 | -0.2021 | -0.0077 | -0.0033 |
| T2 bias, L4 | ±5% | -0.2293 | -0.2197 | -0.0256 | -0.008 |
| T3 accuracy | 8% or less | 0.1564 | 0.1829 | 0.0284 | 0.0254 |
| T4 slope, h per changeover |   | 1.6907 | 1.9682 | 0.079 | -0.0868 |
| T4 standard error of slope |   | 0.4311 | 0.7727 | 0.2642 | 0.1639 |
| T4 p-value | 0.05 or more | 0.0003 | 0.0233 | 0.7693 | 0.5989 |
| Result | all four | FAIL | FAIL | PASS | PASS |

**Sheet: Parameters**

| Released parameters (rounded) and their estimates from the calibration weeks, W40 to W48 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| line | eff\_run released | co\_major\_hrs released | co\_minor\_hrs released | eff\_run estimate | co\_major estimate | co\_minor estimate (all lines) | majors | minors | eff\_run, full quarter | co\_major, full quarter |
| L1 | 0.814 | 5.19 | 1.73 | 0.8145 | 5.193 | 1.7277 | 44 | 13 | 0.8178 | 5.2065 |
| L2 | 0.822 | 5.59 | 1.73 | 0.8217 | 5.59 | 1.7277 | 45 | 0 | 0.8194 | 5.5112 |
| L3 | 0.802 | 6.37 | 1.73 | 0.8025 | 6.371 | 1.7277 | 50 | 13 | 0.7986 | 6.3251 |
| L4 | 0.839 | 5.32 | 1.73 | 0.8394 | 5.3215 | 1.7277 | 33 | 0 | 0.8426 | 5.4621 |
| v2.3 EFF | 0.65 |   |   |   |   |   |   |   |   |   |
| eff\_run = standard run hours / (run + unplanned stop hours). co hours = changeover hours over N and Y rows / changeovers counted on N rows. |   |   |   |   |   |   |   |   |   |   |

**Sheet: LineWeeks**

| week | line | set | bottles | standard run hrs | run hrs | unplanned stop hrs | major hrs | minor hrs | majors | minors | actual hrs | changeovers | v2.3 predicted | v2.3 residual | v3.0 predicted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-W40 | L1 | calibration | 502725 | 75.3593 | 86.06 | 6.15 | 35.28 | 1.38 | 6 | 1 | 128.87 | 7 | 115.937 | 12.9326 | 125.449 |
| 2025-W40 | L2 | calibration | 168093 | 29.7057 | 34.31 | 2.99 | 16.79 | 0 | 3 | 0 | 54.09 | 3 | 45.7011 | 8.3889 | 52.9083 |
| 2025-W40 | L3 | calibration | 253950 | 75.599 | 89.08 | 7.39 | 34.61 | 3.08 | 6 | 2 | 134.16 | 8 | 116.306 | 17.8538 | 135.943 |
| 2025-W40 | L4 | calibration | 16830 | 8.7656 | 9.55 | 0.54 | 9.23 | 0 | 2 | 0 | 19.32 | 2 | 13.4855 | 5.8345 | 21.0877 |
| 2025-W41 | L1 | calibration | 503437 | 75.0442 | 86.8 | 6.5 | 25.07 | 1.1 | 5 | 1 | 119.47 | 6 | 115.453 | 4.0174 | 119.872 |
| 2025-W41 | L2 | calibration | 346379 | 60.972 | 68.13 | 4.25 | 27.24 | 0 | 5 | 0 | 99.62 | 5 | 93.8031 | 5.8169 | 102.125 |
| 2025-W41 | L3 | calibration | 255528 | 75.5242 | 87.87 | 4.93 | 39.63 | 1.57 | 6 | 1 | 134 | 7 | 116.191 | 17.8089 | 134.12 |
| 2025-W41 | L4 | calibration | 115333 | 48.7355 | 55.46 | 2.8 | 29.08 | 0 | 5 | 0 | 87.34 | 5 | 74.9777 | 12.3623 | 84.6876 |
| 2025-W42 | L1 | calibration | 504581 | 75.4663 | 86.67 | 7.11 | 25.03 | 1.22 | 5 | 1 | 120.03 | 6 | 116.102 | 3.928 | 120.39 |
| 2025-W42 | L2 | calibration | 431063 | 75.2797 | 87.46 | 4.76 | 41.19 | 0 | 7 | 0 | 133.41 | 7 | 115.815 | 17.5951 | 130.711 |
| 2025-W42 | L3 | calibration | 246162 | 75.4248 | 86.75 | 7.03 | 34.61 | 3.49 | 5 | 2 | 131.88 | 7 | 116.038 | 15.8418 | 129.356 |
| 2025-W42 | L4 | calibration | 39918 | 19.8503 | 22.65 | 1.43 | 22.23 | 0 | 4 | 0 | 46.31 | 4 | 30.5389 | 15.7711 | 44.9395 |
| 2025-W43 | L1 | calibration | 505422 | 75.612 | 88.97 | 5.44 | 29.87 | 1.55 | 6 | 1 | 125.83 | 7 | 116.326 | 9.5038 | 125.759 |
| 2025-W43 | L2 | calibration | 239764 | 42.5797 | 47.47 | 4.79 | 20.11 | 0 | 4 | 0 | 72.37 | 4 | 65.5072 | 6.8628 | 74.1601 |
| 2025-W43 | L3 | calibration | 242652 | 75.4949 | 87.75 | 5.69 | 33.19 | 3.19 | 6 | 2 | 129.82 | 8 | 116.146 | 13.674 | 135.813 |
| 2025-W43 | L4 | calibration | 39152 | 16.2658 | 18.7 | 1.35 | 11.53 | 0 | 2 | 0 | 31.58 | 2 | 25.0243 | 6.5557 | 30.0271 |
| 2025-W44 | L1 | calibration | 504287 | 75.7303 | 84.31 | 7.31 | 28.65 | 3.41 | 5 | 2 | 123.68 | 7 | 116.508 | 7.1718 | 122.445 |
| 2025-W44 | L2 | calibration | 170655 | 29.9395 | 35.36 | 2.18 | 17.48 | 0 | 3 | 0 | 55.02 | 3 | 46.0608 | 8.9592 | 53.1927 |
| 2025-W44 | L3 | calibration | 262895 | 70.299 | 80.64 | 5.66 | 48.9 | 0 | 7 | 0 | 135.2 | 7 | 108.152 | 27.0477 | 132.245 |
| 2025-W44 | L4 | calibration | 32181 | 16.4786 | 18.69 | 1.54 | 17.25 | 0 | 3 | 0 | 37.48 | 3 | 25.3517 | 12.1283 | 35.6008 |
| 2025-W45 | L1 | calibration | 505164 | 75.4609 | 86.23 | 6.61 | 26.36 | 1.87 | 5 | 1 | 121.07 | 6 | 116.094 | 4.9763 | 120.384 |
| 2025-W45 | L2 | calibration | 427607 | 75.1655 | 85.57 | 5.4 | 35.05 | 0 | 7 | 0 | 126.02 | 7 | 115.639 | 10.3808 | 130.572 |
| 2025-W45 | L3 | calibration | 265058 | 72.3575 | 85.82 | 6.78 | 43.18 | 2.63 | 7 | 1 | 138.41 | 8 | 111.319 | 27.0908 | 136.541 |
| 2025-W45 | L4 | calibration | 109385 | 48.2826 | 54.63 | 2.78 | 33.73 | 0 | 7 | 0 | 91.14 | 7 | 74.2809 | 16.8591 | 94.7878 |
| 2025-W46 | L1 | calibration | 506698 | 75.4015 | 84.25 | 6.81 | 19.09 | 3.58 | 4 | 2 | 113.73 | 6 | 116.002 | -2.2723 | 116.851 |
| 2025-W46 | L2 | calibration | 386762 | 67.7893 | 77.35 | 6.12 | 32.65 | 0 | 6 | 0 | 116.12 | 6 | 104.291 | 11.8288 | 116.009 |
| 2025-W46 | L3 | calibration | 226277 | 75.6869 | 88.42 | 5.11 | 39.52 | 4.66 | 6 | 2 | 137.71 | 8 | 116.441 | 21.2686 | 136.053 |
| 2025-W46 | L4 | calibration | 26377 | 13.738 | 14.36 | 1.33 | 11.36 | 0 | 2 | 0 | 27.05 | 2 | 21.1354 | 5.9146 | 27.0143 |
| 2025-W47 | L1 | calibration | 505987 | 75.6099 | 86.65 | 4.52 | 25.44 | 3.11 | 5 | 2 | 119.72 | 7 | 116.323 | 3.3971 | 122.297 |
| 2025-W47 | L2 | calibration | 299561 | 52.6774 | 59.25 | 3.49 | 37.01 | 0 | 6 | 0 | 99.75 | 6 | 81.0422 | 18.7078 | 97.6244 |
| 2025-W47 | L3 | calibration | 237430 | 75.5792 | 87.38 | 6.65 | 28.34 | 2.35 | 5 | 1 | 124.72 | 6 | 116.276 | 8.4443 | 127.818 |
| 2025-W47 | L4 | calibration | 37977 | 19.4752 | 21.59 | 1.29 | 16.26 | 0 | 3 | 0 | 39.14 | 3 | 29.9618 | 9.1782 | 39.1724 |
| 2025-W48 | L1 | calibration | 237461 | 35.3365 | 41.74 | 2.47 | 13.7 | 3.17 | 3 | 2 | 61.08 | 5 | 54.3638 | 6.7162 | 62.4409 |
| 2025-W48 | L2 | calibration | 193218 | 33.9097 | 38.55 | 2.15 | 24.03 | 0 | 4 | 0 | 64.73 | 4 | 52.1688 | 12.5612 | 63.6127 |
| 2025-W48 | L3 | calibration | 114460 | 33.6177 | 38.45 | 3.16 | 16.57 | 3.56 | 2 | 2 | 61.74 | 4 | 51.7195 | 10.0205 | 58.1173 |
| 2025-W48 | L4 | calibration | 53046 | 23.4804 | 25.47 | 2.06 | 24.94 | 0 | 5 | 0 | 52.47 | 5 | 36.1237 | 16.3463 | 54.5862 |
| 2025-W49 | L1 | test | 509489 | 75.8977 | 86.87 | 6.36 | 25.2 | 4.31 | 5 | 3 | 122.74 | 8 | 116.766 | 5.9743 | 124.38 |
| 2025-W49 | L2 | test | 365570 | 64.1836 | 75.97 | 4.69 | 32.23 | 0 | 6 | 0 | 112.89 | 6 | 98.744 | 14.146 | 111.622 |
| 2025-W49 | L3 | test | 232937 | 71.2 | 84.86 | 6.14 | 41.33 | 1.55 | 7 | 1 | 133.88 | 8 | 109.538 | 24.3415 | 135.098 |
| 2025-W49 | L4 | test | 71778 | 33.1073 | 35.44 | 2.61 | 33.07 | 0 | 5 | 0 | 71.12 | 5 | 50.9343 | 20.1857 | 66.0604 |
| 2025-W50 | L1 | test | 503865 | 75.3719 | 84.15 | 7 | 29.32 | 2.15 | 6 | 2 | 122.62 | 8 | 115.957 | 6.6632 | 127.195 |
| 2025-W50 | L2 | test | 166138 | 28.4897 | 31.15 | 2.72 | 9.43 | 0 | 2 | 0 | 43.3 | 2 | 43.8303 | -0.5303 | 45.839 |
| 2025-W50 | L3 | test | 262365 | 75.7817 | 89.68 | 7.03 | 38.06 | 4.02 | 6 | 2 | 138.79 | 8 | 116.587 | 22.2028 | 136.171 |
| 2025-W50 | L4 | test | 95677 | 40.9581 | 45.73 | 3.24 | 19.8 | 0 | 4 | 0 | 68.77 | 4 | 63.0125 | 5.7575 | 70.0978 |
| 2025-W51 | L1 | test | 498993 | 74.3824 | 84.86 | 4.49 | 28.65 | 2.5 | 5 | 2 | 120.5 | 7 | 114.434 | 6.0655 | 120.789 |
| 2025-W51 | L2 | test | 155742 | 27.3232 | 31.9 | 1.58 | 8.98 | 0 | 2 | 0 | 42.46 | 2 | 42.0357 | 0.4243 | 44.4199 |
| 2025-W51 | L3 | test | 254882 | 71.6206 | 84.26 | 5.39 | 47.62 | 2.1 | 7 | 1 | 139.37 | 8 | 110.186 | 29.1845 | 135.623 |
| 2025-W51 | L4 | test | 37693 | 16.1345 | 17.77 | 1.48 | 10.98 | 0 | 2 | 0 | 30.23 | 2 | 24.8223 | 5.4077 | 29.8706 |
| 2025-W52 | L1 | test | 153661 | 23.0869 | 25.47 | 1.7 | 16.35 | 1.6 | 3 | 1 | 45.12 | 4 | 35.5183 | 9.6017 | 45.6623 |
| 2025-W52 | L2 | test | 34478 | 6.0488 | 6.79 | 0.63 | 11.95 | 0 | 2 | 0 | 19.37 | 2 | 9.3058 | 10.0642 | 18.5386 |
| 2025-W52 | L3 | test | 52605 | 16.847 | 19.97 | 1.35 | 16.17 | 4.45 | 3 | 2 | 41.94 | 5 | 25.9185 | 16.0215 | 43.5762 |
| 2025-W52 | L4 | test | 27271 | 11.9248 | 13.22 | 0.76 | 17.26 | 0 | 3 | 0 | 31.24 | 3 | 18.3458 | 12.8942 | 30.1731 |

… (more columns in the original file)

**Sheet: Q4 replan**

| Q4 frozen plans: hours v2.3 planned, hours v3.0 gives the same plan, and v3.0's own plan for the same requirement |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| week | line | regular limit | overtime limit | v2.3 planned hrs | v2.3 plan at v3.0 hours | overtime implied, up to limit | hours over all limits | overtime worked | v3.0 re-plan hrs | v3.0 re-plan overtime |
| 2025-W40 | L1 | 116 | 24 | 116 | 125.5 | 9.5 | 0 | 12.9 | 118.15 | 2.15 |
| 2025-W40 | L2 | 116 | 24 | 45.6 | 52.803 | 0 | 0 | 0 | 26.05 | 0 |
| 2025-W40 | L3 | 116 | 24 | 116 | 135.694 | 19.694 | 0 | 18.1 | 116.111 | 0.111 |
| 2025-W40 | L4 | 116 | 24 | 13.3 | 20.945 | 0 | 0 | 0 | 62.687 | 0 |
| 2025-W41 | L1 | 116 | 24 | 116 | 120.305 | 4.305 | 0 | 3.5 | 110.679 | 0 |
| 2025-W41 | L2 | 116 | 24 | 93.8 | 102.088 | 0 | 0 | 0 | 103.456 | 0 |
| 2025-W41 | L3 | 116 | 24 | 116 | 133.974 | 17.974 | 0 | 18 | 98.036 | 0 |
| 2025-W41 | L4 | 116 | 24 | 74.8 | 84.528 | 0 | 0 | 0 | 110.007 | 0 |
| 2025-W42 | L1 | 116 | 24 | 116 | 120.302 | 4.302 | 0 | 4 | 115.537 | 0 |
| 2025-W42 | L2 | 116 | 24 | 116 | 130.868 | 14.868 | 0 | 17.4 | 93.227 | 0 |
| 2025-W42 | L3 | 116 | 24 | 116 | 129.324 | 13.324 | 0 | 15.9 | 115.64 | 0 |
| 2025-W42 | L4 | 116 | 24 | 30.6 | 44.977 | 0 | 0 | 0 | 86.048 | 0 |
| 2025-W43 | L1 | 116 | 24 | 116 | 125.501 | 9.501 | 0 | 9.8 | 111.047 | 0 |
| 2025-W43 | L2 | 116 | 24 | 65.5 | 74.164 | 0 | 0 | 0 | 74.657 | 0 |
| 2025-W43 | L3 | 116 | 24 | 116 | 135.701 | 19.701 | 0 | 13.8 | 112.885 | 0 |
| 2025-W43 | L4 | 116 | 24 | 25 | 30.003 | 0 | 0 | 0 | 51.627 | 0 |
| 2025-W44 | L1 | 116 | 24 | 116 | 122.036 | 6.036 | 0 | 7.7 | 101.48 | 0 |
| 2025-W44 | L2 | 116 | 24 | 46 | 53.117 | 0 | 0 | 0 | 82.683 | 0 |
| 2025-W44 | L3 | 116 | 24 | 116 | 144.983 | 24 | 4.983 | 19.2 | 99.539 | 0 |
| 2025-W44 | L4 | 116 | 24 | 25.3 | 35.551 | 0 | 0 | 0 | 45.844 | 0 |
| 2025-W45 | L1 | 116 | 24 | 116 | 120.316 | 4.316 | 0 | 5 | 114.743 | 0 |
| 2025-W45 | L2 | 116 | 24 | 116 | 130.85 | 14.85 | 0 | 10 | 116.679 | 0.679 |
| 2025-W45 | L3 | 116 | 24 | 116 | 146.689 | 24 | 6.689 | 22.4 | 115.913 | 0 |
| 2025-W45 | L4 | 116 | 24 | 74.5 | 94.943 | 0 | 0 | 0 | 117.961 | 1.961 |
| 2025-W46 | L1 | 116 | 24 | 116 | 116.851 | 0.851 | 0 | 0 | 114.104 | 0 |
| 2025-W46 | L2 | 116 | 24 | 103.9 | 115.694 | 0 | 0 | 0.1 | 78.479 | 0 |
| 2025-W46 | L3 | 116 | 24 | 116 | 135.703 | 19.703 | 0 | 21.7 | 115.764 | 0 |
| 2025-W46 | L4 | 116 | 24 | 21 | 26.904 | 0 | 0 | 0 | 76.598 | 0 |
| 2025-W47 | L1 | 116 | 24 | 116 | 122.041 | 6.041 | 0 | 3.7 | 109.663 | 0 |
| 2025-W47 | L2 | 116 | 24 | 81.1 | 97.682 | 0 | 0 | 0 | 83.442 | 0 |
| 2025-W47 | L3 | 116 | 24 | 116 | 127.584 | 11.584 | 0 | 8.8 | 108.309 | 0 |
| 2025-W47 | L4 | 116 | 24 | 30 | 39.188 | 0 | 0 | 0 | 71.195 | 0 |
| 2025-W48 | L1 | 68 | 0 | 68 | 78.515 | 0 | 10.515 | 0 | 66.744 | 0 |
| 2025-W48 | L2 | 68 | 0 | 68 | 87.309 | 0 | 19.309 | 0 | 66.158 | 0 |
| 2025-W48 | L3 | 68 | 0 | 68 | 84.072 | 0 | 16.072 | 0 | 67.396 | 0 |
| 2025-W48 | L4 | 68 | 0 | 36.2 | 54.644 | 0 | 0 | 0 | 68 | 0 |
| 2025-W49 | L1 | 116 | 24 | 116 | 123.762 | 7.762 | 0 | 6.7 | 115.766 | 0 |
| 2025-W49 | L2 | 116 | 24 | 98.3 | 111.279 | 0 | 0 | 0 | 111.2 | 0 |
| 2025-W49 | L3 | 116 | 24 | 116 | 146.689 | 24 | 6.689 | 17.9 | 111.899 | 0 |
| 2025-W49 | L4 | 116 | 24 | 50.7 | 65.865 | 0 | 0 | 0 | 84.327 | 0 |
| 2025-W50 | L1 | 116 | 24 | 116 | 127.22 | 11.22 | 0 | 6.6 | 113.811 | 0 |
| 2025-W50 | L2 | 116 | 24 | 43.5 | 45.559 | 0 | 0 | 0 | 20.381 | 0 |
| 2025-W50 | L3 | 116 | 24 | 116 | 135.71 | 19.71 | 0 | 22.8 | 121.724 | 5.724 |
| 2025-W50 | L4 | 116 | 24 | 62.7 | 69.806 | 0 | 0 | 0 | 114.878 | 0 |
| 2025-W51 | L1 | 116 | 24 | 113.6 | 120.094 | 4.094 | 0 | 4.5 | 97.564 | 0 |
| 2025-W51 | L2 | 116 | 24 | 41.9 | 44.283 | 0 | 0 | 0 | 44.283 | 0 |
| 2025-W51 | L3 | 116 | 24 | 116 | 146.709 | 24 | 6.709 | 23.4 | 109.81 | 0 |
| 2025-W51 | L4 | 116 | 24 | 25 | 29.986 | 0 | 0 | 0 | 86.805 | 0 |
| 2025-W52 | L1 | 48 | 0 | 39.2 | 53.765 | 0 | 5.765 | 0 | 41.029 | 0 |
| 2025-W52 | L2 | 48 | 0 | 9.3 | 18.522 | 0 | 0 | 0 | 46.048 | 0 |
| 2025-W52 | L3 | 48 | 0 | 48 | 86.935 | 0 | 38.935 | 0 | 47.88 | 0 |
| 2025-W52 | L4 | 48 | 0 | 18.2 | 30.091 | 0 | 0 | 0 | 43.974 | 0 |
| All |   |   |   | 4189 | 4857.62 | 315.336 | 115.666 | 293.9 | 4637.92 | 10.625 |
| Requirement for the re-plan is the sum of planned bottles by item; v2.3 planned no shorts. Re-plan of W48 leaves 15,700 bottles short (FP-11058 3,700; FP-14048 6,800; FP-17038 5,200). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changeovers**

| week | line | type | item changed to | hours | log rows |
|---|---|---|---|---|---|
| 2025-W40 | L1 | CO-MAJ | FP-10311 | 6.12 | 1 |
| 2025-W40 | L1 | CO-MIN | FP-10312 | 1.38 | 1 |
| 2025-W40 | L1 | CO-MAJ | FP-11050 | 4.48 | 1 |
| 2025-W40 | L1 | CO-MAJ | FP-12051 | 5.83 | 2 |
| 2025-W40 | L1 | CO-MAJ | FP-11060 | 6.27 | 2 |
| 2025-W40 | L1 | CO-MAJ | FP-10321 | 6.15 | 2 |
| 2025-W40 | L1 | CO-MAJ | FP-13301 | 6.43 | 2 |
| 2025-W40 | L2 | CO-MAJ | FP-12101 | 4.62 | 1 |
| 2025-W40 | L2 | CO-MAJ | FP-20051 | 5.23 | 2 |
| 2025-W40 | L2 | CO-MAJ | FP-15101 | 6.94 | 2 |
| 2025-W40 | L3 | CO-MAJ | FP-13301 | 5.7 | 1 |
| 2025-W40 | L3 | CO-MIN | FP-13305 | 1.2 | 1 |
| 2025-W40 | L3 | CO-MAJ | FP-12055 | 6.4 | 2 |
| 2025-W40 | L3 | CO-MAJ | FP-20055 | 6.14 | 2 |
| 2025-W40 | L3 | CO-MIN | FP-20051 | 1.88 | 1 |
| 2025-W40 | L3 | CO-MAJ | FP-12105 | 6.05 | 1 |
| 2025-W40 | L3 | CO-MAJ | FP-16075 | 5.15 | 2 |
| 2025-W40 | L3 | CO-MAJ | FP-15105 | 5.17 | 2 |
| 2025-W40 | L4 | CO-MAJ | FP-18018 | 4.78 | 1 |
| 2025-W40 | L4 | CO-MAJ | FP-11058 | 4.45 | 1 |
| 2025-W41 | L1 | CO-MAJ | FP-10321 | 3.77 | 1 |
| 2025-W41 | L1 | CO-MAJ | FP-11050 | 6.68 | 2 |
| 2025-W41 | L1 | CO-MIN | FP-11053 | 1.1 | 1 |
| 2025-W41 | L1 | CO-MAJ | FP-10311 | 4.9 | 2 |
| 2025-W41 | L1 | CO-MAJ | FP-11060 | 4.62 | 2 |
| 2025-W41 | L1 | CO-MAJ | FP-12051 | 5.1 | 1 |
| 2025-W41 | L2 | CO-MAJ | FP-12101 | 4.05 | 1 |
| 2025-W41 | L2 | CO-MAJ | FP-13301 | 6.75 | 2 |
| 2025-W41 | L2 | CO-MAJ | FP-12051 | 5.52 | 2 |
| 2025-W41 | L2 | CO-MAJ | FP-19151 | 5.2 | 2 |
| 2025-W41 | L2 | CO-MAJ | FP-20051 | 5.72 | 2 |
| 2025-W41 | L3 | CO-MAJ | FP-12055 | 5.47 | 1 |
| 2025-W41 | L3 | CO-MIN | FP-12056 | 1.57 | 1 |
| 2025-W41 | L3 | CO-MAJ | FP-17031 | 7.13 | 1 |
| 2025-W41 | L3 | CO-MAJ | FP-12105 | 5.23 | 1 |
| 2025-W41 | L3 | CO-MAJ | FP-20055 | 6.55 | 1 |
| 2025-W41 | L3 | CO-MAJ | FP-18011 | 8.96 | 2 |
| 2025-W41 | L3 | CO-MAJ | FP-15105 | 6.29 | 2 |
| 2025-W41 | L4 | CO-MAJ | FP-13305 | 5.83 | 1 |
| 2025-W41 | L4 | CO-MAJ | FP-12055 | 8.18 | 2 |
| 2025-W41 | L4 | CO-MAJ | FP-10318 | 5.17 | 1 |
| 2025-W41 | L4 | CO-MAJ | FP-14048 | 4.87 | 2 |
| 2025-W41 | L4 | CO-MAJ | FP-17038 | 5.03 | 2 |
| 2025-W42 | L1 | CO-MAJ | FP-11050 | 5.97 | 1 |
| 2025-W42 | L1 | CO-MIN | FP-11053 | 1.22 | 1 |
| 2025-W42 | L1 | CO-MAJ | FP-10311 | 4.58 | 2 |
| 2025-W42 | L1 | CO-MAJ | FP-11060 | 4.68 | 1 |
| 2025-W42 | L1 | CO-MAJ | FP-10321 | 5.5 | 2 |
| 2025-W42 | L1 | CO-MAJ | FP-12051 | 4.3 | 1 |
| 2025-W42 | L2 | CO-MAJ | FP-13301 | 6.08 | 1 |
| 2025-W42 | L2 | CO-MAJ | FP-12051 | 5.97 | 1 |
| 2025-W42 | L2 | CO-MAJ | FP-12101 | 8.37 | 2 |
| 2025-W42 | L2 | CO-MAJ | FP-20051 | 6.13 | 2 |
| 2025-W42 | L2 | CO-MAJ | FP-15101 | 4.89 | 2 |
| 2025-W42 | L2 | CO-MAJ | FP-14041 | 4.58 | 2 |
| 2025-W42 | L2 | CO-MAJ | FP-19151 | 5.17 | 2 |
| 2025-W42 | L3 | CO-MAJ | FP-13301 | 6.97 | 1 |
| 2025-W42 | L3 | CO-MIN | FP-13305 | 1.62 | 1 |
| 2025-W42 | L3 | CO-MAJ | FP-12055 | 6.39 | 2 |

… (221 more rows in the original file)
