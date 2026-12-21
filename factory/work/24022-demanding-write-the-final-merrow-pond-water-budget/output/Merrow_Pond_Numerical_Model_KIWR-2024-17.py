"""Merrow Pond, KIWR-2024-17. Numerical check on question 3 (report Appendix G; workbook sheet Num_Model).

Two-dimensional finite-difference model of drawdown around IW-1, with the pond held at constant level.
It tests the shape of the shore and the arithmetic. It does not test the sand: T, S and daily pumping
are the same as in the Glover calculation (workbook sheet Q3_Well).

Run:    python Merrow_Pond_Numerical_Model_KIWR-2024-17.py [workbook.xlsx]
Needs:  Python 3 with numpy, scipy, matplotlib and openpyxl. Run time about 10 seconds.
Inputs: all read from the workbook, which must be in the same folder unless its path is given.
          Inputs B28, B29, B30   transmissivity, specific yield, distance from IW-1 to the nearest shore
          Inputs B6, B11         square feet per acre, pond acres
          Q3_Well A, C           pumping day and rate, June 24 to September 13, 2025
          Shoreline A19:B199     mapped shoreline, UTM metres
          Num_Model B28:C167     boundary of the delta sub-basin SB-C, UTM metres

Equation:   T (d2s/dx2 + d2s/dy2) = S ds/dt - pumping, s = drawdown, five-point grid, fully implicit.
Grid:       square cells aligned with UTM north; IW-1 is the center of the middle cell;
            10,000 ft from IW-1 to the outer edge on each side; outer edge closed to flow.
Pond:       s = 0 in every cell whose center is inside the mapped shoreline.
Time step:  half a day, June 24 to October 1, 2025.
Result:     (water pumped - water removed from storage), October 1 less July 1, as inches over the pond.
"""
import os
import sys
from datetime import datetime

import numpy as np
import openpyxl
from matplotlib.path import Path
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import splu

WORKBOOK = "Merrow_Pond_Workbook_KIWR-2024-17.xlsx"
IW1_E, IW1_N = 557320.0, 4960440.0      # UTM zone 19N, NAD83, metres (survey of IW-1)
FT = 0.3048                             # metres per foot
EXTENT = 10000.0                        # feet from IW-1 to the outer edge
DT = 0.5                                # days
START, END = datetime(2025, 7, 1), datetime(2025, 10, 1)


def read_inputs(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    i, q, sh, nm = wb["Inputs"], wb["Q3_Well"], wb["Shoreline"], wb["Num_Model"]

    def polygon(ws, rows, e, n):
        p = np.array([[ws.cell(r, e).value, ws.cell(r, n).value] for r in rows], float)
        return (p - [IW1_E, IW1_N]) / FT    # feet from IW-1

    return dict(
        T=i["B28"].value, S=i["B29"].value, a=i["B30"].value,
        to_inches=12.0 / i["B6"].value / i["B11"].value,
        days=[q.cell(r, 1).value for r in range(14, 96)],
        rate=np.array([q.cell(r, 3).value for r in range(14, 96)], float),   # ft3/day
        pond=polygon(sh, range(19, 200), 1, 2),
        delta=polygon(nm, range(28, 168), 2, 3))


def run(d, cell, case):
    """case: 'straight' shore, 'open' (pond as mapped, sand continues), 'delta' (sand ends at SB-C)."""
    T, S = d["T"], d["S"]
    n = int(EXTENT // cell)
    c = np.arange(-n, n + 1) * cell
    x, y = np.meshgrid(c, c)
    centers = np.c_[x.ravel(), y.ravel()]
    if case == "straight":
        pond = centers[:, 0] >= d["a"]          # shore falls on the 2,000-ft column of cells
        sand = ~pond
    else:
        pond = Path(d["pond"]).contains_points(centers)
        sand = ~pond
        if case == "delta":
            sand &= Path(d["delta"]).contains_points(centers)

    number = -np.ones(len(centers), int)
    number[sand] = np.arange(sand.sum())
    grid = np.arange((2 * n + 1) ** 2).reshape(2 * n + 1, -1)
    diagonal = np.zeros(sand.sum())
    rows, cols = [], []
    for a, b in ((grid[:, :-1], grid[:, 1:]), (grid[:-1], grid[1:])):
        for p, o in ((a.ravel(), b.ravel()), (b.ravel(), a.ravel())):
            linked = sand[p] & (sand[o] | pond[o])      # faces against anything else are closed
            np.add.at(diagonal, number[p[linked]], T)
            inner = linked & sand[o]
            rows.append(number[p[inner]])
            cols.append(number[o[inner]])
    rows, cols = np.concatenate(rows), np.concatenate(cols)
    storage = S * cell ** 2
    size = (len(diagonal),) * 2
    matrix = diags(diagonal + storage / DT) - coo_matrix((np.full(len(rows), float(T)), (rows, cols)), shape=size)
    solve = splu(matrix.tocsc()).solve

    s = np.zeros(len(diagonal))
    well = number[grid[n, n]]
    pumped, taken = 0.0, {d["days"][0]: 0.0}
    for k in range((END - d["days"][0]).days):
        rate = d["rate"][k] if k < len(d["rate"]) else 0.0
        for _ in range(int(round(1 / DT))):
            rhs = storage / DT * s
            rhs[well] += rate
            s = solve(rhs)
        pumped += rate
        taken[d["days"][0] + (k + 1) * (d["days"][1] - d["days"][0])] = pumped - storage * s.sum()
    return (taken[END] - taken[START]) * d["to_inches"]


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    data = read_inputs(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, WORKBOOK))
    print("Pond lowering, July 1 to September 30, 2025, inches over the pond (workbook sheet Num_Model)")
    print(f"{'Case':<62}{'200-ft cells':>14}{'100-ft cells':>14}")
    for name, case in (("Pond as mapped; sand ends at the delta basin boundary", "delta"),
                       ("Straight shore 2,000 ft from the well; unlimited sand", "straight"),
                       ("Pond as mapped; sand continues beyond the shore ends", "open")):
        print(f"{name:<62}" + "".join(f"{run(data, h, case):>14.3f}" for h in (200.0, 100.0)))
