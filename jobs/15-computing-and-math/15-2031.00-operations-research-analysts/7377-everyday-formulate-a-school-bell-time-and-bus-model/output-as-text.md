# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bell\_time\_model.py

[Open the file](output/bell_time_model.py) · Python code, 21 KB

```
#!/usr/bin/env python3
"""
Salmon Creek CSD bell-time model (job 26-017).

For each cap on total vehicles (large + lift), finds the bell schedule with the
fewest student-minutes of bell movement; among equals, the cheapest fleet.
Runs twice: high school free inside its window, then held to 8:00 or later.

The numbers R1 to R17 in the comments are the restriction numbers in the
companion Word document, "Salmon Creek bell-time model: formulation and results".

Needs   Python 3.9+, openpyxl, numpy, scipy 1.9+   (pip install openpyxl scipy)
Solver  HiGHS, free and open source (MIT license); it comes inside scipy.

Use     python bell_time_model.py SalmonCreek_runs_2025-26.xlsx
        python bell_time_model.py SalmonCreek_runs_2025-26.xlsx --out results
        python bell_time_model.py SalmonCreek_runs_2025-26.xlsx --check

  --out DIR   also writes results.csv (the table) and chains.csv (which runs
              each vehicle does, for every different answer)
  --check     also tries every allowed bell schedule one by one, without the
              solver, and compares the answers
"""
import argparse
import csv
import itertools
import os
import sys
import time

import numpy as np
import openpyxl
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def hm(h, m=0):
    """Clock time as minutes after midnight."""
    return 60 * h + m


# ---------------------------------------------------------------- rule constants
# Everything that is not in the workbook. Source in the comment on each line.
STEP = 5                                             # bell marks, min    (notes, Bells)
WINDOW = {                                           # start windows      (notes, Bells)
    "SCHS": (hm(7, 30), hm(8, 15)),
    "SCMS": (hm(7, 45), hm(8, 55)),
    "NFE": (hm(7, 50), hm(9, 20)),
    "RRE": (hm(7, 50), hm(9, 20)),
    "WHE": (hm(7, 50), hm(9, 20)),
    "TLE": (hm(7, 50), hm(9, 20)),
}
ELEMENTARY = ["NFE", "RRE", "WHE", "TLE"]            #                    (resolution, limit 2)
MAX_ELEM_STARTS = 2                                  # different times    (resolution, limit 2)
MAX_MOVE = 45                                        # min                (resolution, limit 1)
LATEST_DISMISSAL = {"SCHS": hm(15, 0)}               #                    (notes, Bells)
SHARED_LOOP = ("SCHS", "SCMS")                       #                    (notes, Bells)
LOOP_GAP = 25                                        # min                (notes, Bells)
UNLOAD = {"L": 4, "W": 9}                            # min, AM            (notes, How a bus...)
CUSHION = 5                                          # min per hand-over  (notes, How a bus...)
EARLIEST_PICKUP = hm(6, 30)                          #                    (notes, Clock limits)
LATEST_DROP = hm(16, 30)                             #                    (notes, Clock limits)
RATE = {"L": 71850, "W": 83400}                      # $/vehicle-year     (Schedule B, B-1, B-2, 2026-27)
TODAY = {"L": 34, "W": 8}                            # in service now     (notes, What the study is)
HS, HS_HELD = "SCHS", hm(8, 0)                       # second pass        (resolution, aim c)

TYPES = {"L": "large", "W": "lift"}
HALVES = ("AM", "PM")


def clock(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


# --------------------------------------------------------------- read the workbook
class Data:
    """Schools, runs and empty drives, straight from the workbook."""

    def __init__(self, path):
        wb = openpyxl.load_workbook(path, data_only=True, read_only=False)

        def minutes(v):
            return None if v is None else hm(v.hour, v.minute)

        self.name, self.kind, self.enroll = {}, {}, {}
        self.bell, self.day, self.lead, self.lag = {}, {}, {}, {}
        for r in wb["Schools"].iter_rows(min_row=4, max_col=10, values_only=True):
            if not r[0]:
                continue
            s = r[0]
            self.name[s], self.kind[s], self.enroll[s] = r[1], r[3], r[4] or 0
            self.bell[s], self.day[s], self.lead[s], self.lag[s] = minutes(r[5]), r[7], r[8], r[9]
            if r[6] is not None and minutes(r[5]) + r[7] != minutes(r[6]):
                sys.exit(f"Schools tab: {s} start + day length does not give its dismissal bell")
        self.schools = list(self.name)
        self.public = [s for s in self.schools if self.kind[s] == "Public"]

        head, *rows = [r for r in wb["Deadhead"].iter_rows(min_row=3, values_only=True)]
        self.drive = {}
        for r in rows:
            if r[0] not in self.name:
                break                                      # zone names start below the table
            for zone, v in zip(head[1:], r[1:]):
                if zone:
                    self.drive[r[0], zone] = v

        # runs[half][type] = list of dicts(id, school, zone, minutes)
        self.runs = {h: {k: [] for k in TYPES} for h in HALVES}
        for h in HALVES:
            for r in wb["Runs_" + h].iter_rows(min_row=4, max_col=10, values_only=True):
                if not r[0]:
                    continue
                run = dict(id=r[0], school=r[1], zone=r[3], minutes=r[7])
                s = run["school"]
                # The listed clock times must agree with the rules, or the rules are misread.
                if h == "AM":
                    b = self.bell[s] - self.lead[s]
                    a = b - run["minutes"]
                else:
                    a = self.bell[s] + self.day[s] + self.lag[s]
                    b = a + run["minutes"]
                if (a, b) != (minutes(r[8]), minutes(r[9])):
                    sys.exit(f"Runs_{h}: times listed for {r[0]} do not match its school's bell")
                self.runs[h][r[2]].append(run)


# ---------------------------------------------------- rules that involve one school
def allowed_starts(d, hs_held):
    """T_s: start bells each school may have. Applies R1 (marks), R2 to R6, R9, R10, R17."""
    out = {}
    for s in d.schools:
        if s not in d.public:
            out[s] = [d.bell[s]]                                                     # R2
            continue
        lo, hi = WINDOW[s]                                                           # R3
        lo, hi = max(lo, d.bell[s] - MAX_MOVE), min(hi, d.bell[s] + MAX_MOVE)        # R4
        if s in LATEST_DISMISSAL:
            hi = min(hi, LATEST_DISMISSAL[s] - d.day[s])                             # R5, R6
        for k in TYPES:
            for i in d.runs["AM"][k]:
                if i["school"] == s:
                    lo = max(lo, EARLIEST_PICKUP + i["minutes"] + d.lead[s])         # R9
            for i in d.runs["PM"][k]:
                if i["school"] == s:
                    hi = min(hi, LATEST_DROP - i["minutes"] - d.lag[s] - d.day[s])   # R10
        if hs_held and s == HS:
            lo = max(lo, HS_HELD)                                                    # R17
        out[s] = [t for t in range(0, 1440, STEP) if lo <= t <= hi]                  # R1
        if not out[s]:
            sys.exit(f"No start bell for {s} meets its own limits")
    return out


# ------------------------------------------------------------------- hand-over gaps
def needed_gap(d, half, k, i, j):
    """c_ij: minutes by which the start bell of j's school must follow the start
    bell of i's school for one vehicle to do run i and then run j (R11, R12)."""
    p, q = i["school"], j["school"]
    if half == "AM":   # i at loop + unload + empty drive + cushion <= first pickup of j
        return (-d.lead[p] + UNLOAD[k] + d.drive[p, j["zone"]] + CUSHION
                + j["minutes"] + d.lead[q])
    # PM: last drop of i + empty drive + cushion <= dismissal bell of j's school
    return (d.day[p] + d.lag[p] + i["minutes"] + d.drive[q, i["zone"]] + CUSHION
            - d.day[q])


# ------------------------------------------------------------------ build the model
class Model:
    def __init__(self, d, hs_held):
        self.d, self.hs_held, self.T = d, hs_held, allowed_starts(d, hs_held)
        self.var, self.rows = {}, []
        T = self.T
        inf = np.inf
        x = lambda s, t: self.v("x", s, t)
        start = lambda s, m=1: {x(s, t): m * t for t in T[s]}      # b_s, the start bell

        # R1: one start bell per school
        for s in d.schools:
            self.add({x(s, t): 1 for t in T[s]}, 1, 1)

        # R7: shared campus loop. u = 1 when the first of the pair rings first.
        a, b = SHARED_LOOP
        u = self.v("u")
        for extra in (0, d.day[b] - d.day[a]):                     # start bells, then dismissals
            # if u = 1:  b rings at least LOOP_GAP after a
            big = max(0, LOOP_GAP - extra + T[a][-1] - T[b][0])
            self.add({**start(b), **start(a, -1), u: -big}, LOOP_GAP - extra - big, inf)
            # if u = 0:  a rings at least LOOP_GAP after b
            big = max(0, LOOP_GAP + extra + T[b][-1] - T[a][0])
            self.add({**start(a), **start(b, -1), u: big}, LOOP_GAP + extra, inf)

        # R8: at most two different elementary start bells
        marks = sorted({t for e in ELEMENTARY for t in T[e]})
        for e in ELEMENTARY:
            for t in T[e]:
                self.add({x(e, t): 1, self.v("z", t): -1}, -inf, 0)
        self.add({self.v("z", t): 1 for t in marks}, 0, MAX_ELEM_STARTS)

        # Hand-overs. Only same half-day, same type pairs get a variable (R13).
        self.links = 0
        for h in HALVES:
            for k in TYPES:
                runs = d.runs[h][k]
                after = {i["id"]: [] for i in runs}
                before = {i["id"]: [] for i in runs}
                for i, j in itertools.permutations(runs, 2):
                    p, q, c = i["school"], j["school"], needed_gap(d, h, k, i, j)
                    if p == q or T[q][-1] - T[p][0] < c:
                        continue                                   # no allowed bells permit it
                    y = self.v("y", h, k, i["id"], j["id"])
                    self.links += 1
                    after[i["id"]].append(y)
                    before[j["id"]].append(y)
                    # R11 (AM), R12 (PM): if j follows i and p starts at tau or later,
                    # then q cannot start before tau + c
                    for tau in T[p]:
                        early = [t for t in T[q] if t < tau + c]
                        if early:
                            self.add({**{x(p, t): 1 for t in T[p] if t >= tau},
                                      **{x(q, t): 1 for t in early}, y: 1}, -inf, 2)
                for group in (after, before):                      # R14: one next, one before
                    for ys in group.values():
                        if ys:
                            self.add({y: 1 for y in ys}, 0, 1)
                # R15: vehicles of this type >= runs - hand-overs, in each half-day
                every = {y: 1 for ys in after.values() for y in ys}
                self.add({self.v("n", k): 1, **every}, len(runs), inf)

        n = len(self.var)
        self.move, self.cost, self.fleet = np.zeros(n), np.zeros(n), np.zeros(n)
        for s in d.public:
            for t in T[s]:
                self.move[x(s, t)] = d.enroll[s] * abs(t - d.bell[s])
        for k in TYPES:
            self.cost[self.v("n", k)] = RATE[k]
            self.fleet[self.v("n", k)] = 1
        r, c, val, lo, hi = [], [], [], [], []
        for m, (terms, l, h) in enumerate(self.rows):
            for col, coef in terms.items():
                r.append(m); c.append(col); val.append(coef)
            lo.append(l); hi.append(h)
        self.main = LinearConstraint(coo_matrix((val, (r, c)), (len(self.rows), n)).tocsr(), lo, hi)
        self.ub = np.ones(n)
        for k in TYPES:
            self.ub[self.v("n", k)] = max(len(d.runs[h][k]) for h in HALVES)

    def v(self, *key):
        return self.var.setdefault(key, len(self.var))

    def add(self, terms, lo, hi):
        self.rows.append((terms, lo, hi))

    def _solve(self, objective, extra):
        res = milp(objective, constraints=[self.main] + extra, bounds=Bounds(0, self.ub),
                   integrality=np.ones(len(self.var)), options=dict(mip_rel_gap=0))
        if res.status == 2:
            return None                                            # proved: nothing works
        if res.status != 0:
            sys.exit("Solver stopped without an answer: " + res.message)
        return np.round(res.x)

    def solve(self, cap):
        """Least movement under the cap (R16), then the cheapest fleet at that movement."""
        capped = LinearConstraint(self.fleet[None, :], 0, cap)
        best = self._solve(self.move, [capped])
        if best is None:
            return None
        least = float(self.move @ best)
        tied = LinearConstraint(self.move[None, :], least - 0.5, least + 0.5)
        sol = self._solve(self.cost, [capped, tied])
        bells = {s: t for s in self.d.schools for t in self.T[s] if sol[self.v("x", s, t)]}
        n = {k: int(sol[self.v("n", k)]) for k in TYPES}
        links = [key[1:] for key, col in self.var.items() if key[0] == "y" and sol[col]]
        ans = dict(move=int(round(self.move @ sol)), bells=bells, n=n, total=sum(n.values()),
                   cost=sum(RATE[k] * n[k] for k in TYPES))
        ans["chains"] = chains(self.d, links)
        replay(self.d, ans, cap, self.hs_held)
        return ans


# ------------------------------------------------- vehicle chains and a clock replay
def chains(d, links):
    out = {}
    for h in HALVES:
        for k in TYPES:
            nxt = {i: j for (hh, kk, i, j) in links if (hh, kk) == (h, k)}
            firsts = [r["id"] for r in d.runs[h][k] if r["id"] not in nxt.values()]
            out[h, k] = []
            for f in firsts:
                c = [f]
                while c[-1] in nxt:
                    c.append(nxt[c[-1]])
                out[h, k].append(c)
    return out


def replay(d, ans, cap, hs_held):
    """Walk every vehicle through its day by the clock and recheck the bell rules,
    without using anything from the model. Stops the script if a rule is broken."""
    b = ans["bells"]
    off = {s: b[s] + d.day[s] for s in b if d.day[s]}
    ok = all(b[s] == d.bell[s] for s in d.schools if s not in d.public)
    ok &= ans["total"] <= cap and (not hs_held or b[HS] >= HS_HELD)
    for s in d.public:
        ok &= b[s] % STEP == 0 and WINDOW[s][0] <= b[s] <= WINDOW[s][1]
        ok &= abs(b[s] - d.bell[s]) <= MAX_MOVE
    ok &= all(off[s] <= t for s, t in LATEST_DISMISSAL.items())
    p, q = SHARED_LOOP
    ok &= abs(b[p] - b[q]) >= LOOP_GAP and abs(off[p] - off[q]) >= LOOP_GAP
    ok &= len({b[e] for e in ELEMENTARY}) <= MAX_ELEM_STARTS
    ok &= ans["move"] == sum(d.enroll[s] * abs(b[s] - d.bell[s]) for s in d.public)
    for (h, k), cs in ans["chains"].items():
        info = {r["id"]: r for r in d.runs[h][k]}
        ok &= sorted(i for c in cs for i in c) == sorted(info) and len(cs) <= ans["n"][k]
        for c in cs:
            free, at = None, None                # when the vehicle is empty, and where
            for rid in c:
                r, s = info[rid], info[rid]["school"]
                if h == "AM":
                    loop = b[s] - d.lead[s]
                    pickup = loop - r["minutes"]
                    ok &= pickup >= EARLIEST_PICKUP
                    ok &= free is None or free + d.drive[at, r["zone"]] + CUSHION <= pickup
                    free, at = loop + UNLOAD[k], s
                else:
                    drop = off[s] + d.lag[s] + r["minutes"]
                    ok &= drop <= LATEST_DROP
                    ok &= free is None or free + d.drive[s, at] + CUSHION <= off[s]
                    free, at = drop, r["zone"]
    if not ok:
        sys.exit("Replay failed: the answer breaks a rule. Do not use it.")


# ------------------------------------------------------------- one pass over the caps
def run_pass(d, hs_held, top):
    m = Model(d, hs_held)
    print(f"  model: {len(m.var):,} variables, {len(m.rows):,} rows, {m.links:,} possible hand-overs",
          flush=True)
    out, cap = [], top
    while True:
        t0 = time.time()
        ans = m.solve(cap)
        if ans is None:
            print(f"  cap {cap}: no schedule works ({time.time() - t0:.0f} s)", flush=True)
            return out, cap
        print(f"  cap {cap}: {ans['move']:,} student-minutes with {ans['total']} vehicles "
              f"({time.time() - t0:.0f} s)", flush=True)
        # This answer uses ans['total'] vehicles, so it is also best at every cap
        # between that number and this one. No need to solve those again.
        for c in range(cap, ans["total"] - 1, -1):
            out.append((c, ans))
        cap = ans["total"] - 1


# ----------------------------------------------------- --check: try every schedule
def enumerate_all(d, hs_held):
    T = allowed_starts(d, hs_held)
    sets = []
    for h in HALVES:
        for k in TYPES:
            runs = d.runs[h][k]
            gap = np.array([[needed_gap(d, h, k, i, j) for j in runs] for i in runs])
            sets.append((k, gap, [i["school"] for i in runs]))
    p, q = SHARED_LOOP
    best, count = {}, 0
    for combo in itertools.product(*[T[s] for s in d.public]):
        b = {**d.bell, **dict(zip(d.public, combo))}
        if abs(b[p] - b[q]) < LOOP_GAP or abs(b[p] + d.day[p] - b[q] - d.day[q]) < LOOP_GAP:
            continue
        if len({b[e] for e in ELEMENTARY}) > MAX_ELEM_STARTS:
            continue
        count += 1
        n = dict.fromkeys(TYPES, 0)
        for k, gap, school in sets:
            t = np.array([b[s] for s in school])
            can = csr_matrix((t[None, :] - t[:, None]) >= gap)
            pairs = int((maximum_bipartite_matching(can, perm_type="column") >= 0).sum())
            n[k] = max(n[k], len(school) - pairs)
        total = sum(n.values())
        key = (sum(d.enroll[s] * abs(b[s] - d.bell[s]) for s in d.public),
               sum(RATE[k] * n[k] for k in TYPES))
        if total not in best or key < best[total][0]:
            best[total] = (key, [combo])
        elif key == best[total][0]:
            best[total][1].append(combo)
    return best, count


def check_pass(d, hs_held, rows, fails_at):
    best, count = enumerate_all(d, hs_held)
    good = min(best) == fails_at + 1
    for cap, ans in rows:
        key = min(v[0] for t, v in best.items() if t <= cap)
        winners = [c for t, v in best.items() if t <= cap and v[0] == key for c in v[1]]
        good &= key == (ans["move"], ans["cost"])
        good &= winners == [tuple(ans["bells"][s] for s in d.public)]   # and no other schedule ties
    print(f"  check: {count:,} bell schedules tried one by one: "
          + ("every line agrees, and no other schedule ties" if good else "DISAGREES WITH THE TABLE"))
    return good


# ------------------------------------------------------------------------- output
def main():
    ap = argparse.ArgumentParser(description="Salmon Creek bell-time model")
    ap.add_argument("workbook", nargs="?", default="SalmonCreek_runs_2025-26.xlsx")
    ap.add_argument("--out", metavar="DIR", help="also write results.csv and chains.csv here")
    ap.add_argument("--check", action="store_true", help="also try every schedule without the solver")
    a = ap.parse_args()
    if not os.path.exists(a.workbook):
        sys.exit(f"Workbook not found: {a.workbook}. Give its path as the first argument.")
    d = Data(a.workbook)
    top = sum(TODAY.values())
    table, chain_rows, good = [], [], True
    for hs_held, title in ((False, "High school free in its window"),
                           (True, f"High school at {clock(HS_HELD)} or later")):
        print(f"\n{title}")
        rows, fails_at = run_pass(d, hs_held, top)
        if a.check:
            good &= check_pass(d, hs_held, rows, fails_at)
        print(f"\n  {'Cap':>3} {'Stud-min':>9}  " + " ".join(f"{s:>5}" for s in d.public)
              + f"  {'Large':>5} {'Lift':>4} {'Total':>5} {'Yearly cost':>12}")
        for cap, r in rows:
            print(f"  {cap:>3} {r['move']:>9,}  "
                  + " ".join(f"{clock(r['bells'][s]):>5}" for s in d.public)
                  + f"  {r['n']['L']:>5} {r['n']['W']:>4} {r['total']:>5} {'$' + format(r['cost'], ','):>12}")
            table.append([title, cap, r["move"], *[clock(r["bells"][s]) for s in d.public],
                          r["n"]["L"], r["n"]["W"], r["total"], r["cost"]])
        print(f"  {fails_at:>3} and below: no schedule works")
        done = set()
        for cap, r in rows:
            if r["total"] in done:
                continue
            done.add(r["total"])
            for (h, k), cs in r["chains"].items():
                for m, c in enumerate(cs, 1):
                    chain_rows.append([title, r["total"], h, TYPES[k], m, " > ".join(c)])
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, "results.csv"), "w", newline="") as f:
            csv.writer(f).writerows([["Pass", "Cap", "Student-minutes", *d.public, "Large", "Lift",
                                      "Total", "Yearly cost"], *table])
        with open(os.path.join(a.out, "chains.csv"), "w", newline="") as f:
            csv.writer(f).writerows([["Pass", "Fleet", "Half-day", "Type", "Vehicle", "Runs in order"],
                                     *chain_rows])
        print(f"\nWrote results.csv and chains.csv in {a.out}")
    if not good:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

## SalmonCreek\_bell\_model.docx

[Open the file](output/SalmonCreek_bell_model.docx) · Word document, 155 KB

Cobbs Hill Pupil Transportation Advisors

Salmon Creek bell-time model: formulation and results

Salmon Creek Central School District, job 26-017. June 2026. Bells for September 2027.

This document defines the model that finds new school bells for Salmon Creek, and reports what it finds. The companion script, bell_time_model.py, solves exactly this model from the district’s run workbook.

- **Marisol Ruiz:** the right-hand column of Table 5 states every rule in plain words. Table 6 and the list after it show what the rules add up to and how we read them. Please check those.

- **Pedro Nunez:** Sections 1 to 6 are the build specification, and Section 7 covers the script. The symbols in Sections 1 to 3 are used unchanged throughout.

- **Results** are in Section 9, at the back. This document makes no recommendation.

The model decides two things together: the start bell of each public school, and which runs each vehicle does one after another. Bells matter because a vehicle can do a second run only if the two schools’ bells are far enough apart. The runs themselves stay as they are in 2025-26: same stops, same minutes. Midday runs, late buses, athletics and field trips are out.

All clock times in the math are minutes after midnight, so 7:30 am is 450 and 3:00 pm is 900. All durations are minutes.

Sources are cited short. **Notes** are the kickoff notes of June 4, 2026. **Resolution** is Board Resolution 2026-058 of May 19, 2026. **Workbook** is SalmonCreek_runs_2025-26.xlsx. **Schedule B** is the Shoreline rate schedule for 2026-27.

#### 1. Sets

Table 1. Sets

| **Symbol**          | **Meaning**                                     | **Salmon Creek**                                                | **Source**                    |
|---------------------|-------------------------------------------------|-----------------------------------------------------------------|-------------------------------|
| \$S\$                 | Schools whose runs are carried                  | 9: the six in \$P\$ and the three in \$F\$                          | Workbook, Schools             |
| \$P \subset S\$       | Public schools, whose bells can move            | SCHS, SCMS, NFE, RRE, WHE, TLE                                  | Workbook, Schools             |
| \$E \subset P\$       | Elementary schools                              | NFE, RRE, WHE, TLE                                              | Resolution, limit 2           |
| \$F = S\backslash P\$ | Schools that set their own bells                | STC (St. Casimir), LCA (Lakeside Christian), CTE (BOCES center) | Notes, Bells                  |
| \$K\$                 | Vehicle types                                   | L (large bus), W (lift vehicle)                                 | Workbook, Codes               |
| \$H\$                 | Half-days                                       | AM, PM                                                          | Workbook, Runs tabs           |
| \$R_{h,k}\$           | Runs in half-day \$h\$ that need vehicle type \$k\$ | AM: 52 large, 9 lift. PM: 48 large, 9 lift. 118 in all          | Workbook, Runs_AM and Runs_PM |
| \$Z\$                 | Stop zones                                      | Z01 to Z14, and HSC (the HS/MS campus loop)                     | Workbook, Deadhead            |
| \$T\$                 | Possible bell marks                             | Every five minutes                                              | Notes, Bells                  |

For a run \$i\$, \$s(i)\$ is its school and \$z(i)\$ is its stop zone: the zone of the first stop in the morning, of the last stop in the afternoon. The indexes are \$s\$ for a school, \$t\$ or \$\tau\$ for a bell mark, \$i\$ and \$j\$ for runs, \$h\$ for a half-day and \$k\$ for a vehicle type. HS and MS in a subscript mean SCHS and SCMS.

#### 2. Constants

Table 2. Constants that are the same for every school or run

[TABLE]

Table 3. Constants by school

| **Code** | **School**               | **Enrollment** | **Start bell** | **Dismissal** | **Day length** | **Arrival lead** | **Departure lag** |
|----------|--------------------------|----------------|----------------|---------------|----------------|------------------|-------------------|
|          |                          | \$e_{s}\$        | \$\beta_{s}\$    |               | \$L_{s}\$        | \$a_{s}\$          | \$g_{s}\$           |
| SCHS     | Salmon Creek High        | 968            | 7:35 (455)     | 2:25          | 410            | 20               | 8                 |
| SCMS     | Salmon Creek Middle      | 742            | 8:10 (490)     | 2:55          | 405            | 15               | 8                 |
| NFE      | Northfield Elementary    | 418            | 8:55 (535)     | 3:25          | 390            | 15               | 7                 |
| RRE      | Ridge Road Elementary    | 386            | 8:55 (535)     | 3:25          | 390            | 15               | 7                 |
| WHE      | Walnut Hill Elementary   | 441            | 9:10 (550)     | 3:40          | 390            | 15               | 7                 |
| TLE      | Town Line Elementary     | 352            | 9:10 (550)     | 3:40          | 390            | 15               | 7                 |
| STC      | St. Casimir              | not counted    | 8:00 (480)     | 2:35          | 395            | 10               | 5                 |
| LCA      | Lakeside Christian       | not counted    | 8:30 (510)     | 3:10          | 400            | 10               | 5                 |
| CTE      | BOCES Career & Technical | not counted    | 8:50 (530)     | –             | –              | 5                | –                 |

Source: workbook, Schools tab. Enrollment is BEDS day, October 2025. The lead is how long before the start bell morning runs reach the loop. The lag is how long after dismissal afternoon runs leave it. BOCES has only the morning shuttle, and its students are already counted at the high school.

Two more constants have a value for every run or every school and zone. They are listed in full in Section 8:

- \$r_{i}\$ is the run minutes of run \$i\$. Source: Runs_AM and Runs_PM. Marisol checked these against GPS in March.

- \$\delta_{s,z}\$ is the empty drive between school \$s\$’s loop and zone \$z\$, the same in either direction. Source: Deadhead tab.

#### 3. Decisions

Table 4. Decisions and the quantities that follow from them

| **Symbol**                             | **Values**   | **Meaning**                                                              |
|----------------------------------------|--------------|--------------------------------------------------------------------------|
| \$x_{s,t}\$                              | 0 or 1       | 1 if school \$s\$ starts at mark \$t\$                                       |
| \$y_{i,j}\$                              | 0 or 1       | 1 if the vehicle that does run \$i\$ goes on to run \$j\$ next (a hand-over) |
| \$n_{k}\$                                | whole number | Vehicles of type \$k\$ needed each school day                              |
| \$v_{t}\$                                | 0 or 1       | 1 if mark \$t\$ is one of the elementary start times                       |
| \$u\$                                    | 0 or 1       | 1 if the high school’s bells come before the middle school’s, 0 if after |
| **Follow from the decisions**          |              |                                                                          |
| \$b_{s} = \sum_{t \in T}^{}t\, x_{s,t}\$ | minutes      | Start bell of school \$s\$                                                 |
| \$d_{s} = b_{s} + L_{s}\$                | minutes      | Dismissal bell of school \$s\$                                             |

#### 4. Restrictions

Each row of Table 5 is one rule. The math and the plain sentence beside it say the same thing.

Table 5. Restrictions

[TABLE]

**Why R15 counts vehicles.** With no hand-overs, every run needs its own vehicle. Each hand-over saves one. Runs minus hand-overs is therefore the number of vehicles out in that half-day. Garage trips at either end do not count (notes), and hand-overs cannot form a loop because each one moves the clock forward.

##### What the one-school rules leave

R1 to R6, R9 and R10 each involve one school at a time. Together they leave the start bells below. Call this list \$T_{s}\$. For a school in \$F\$, \$T_{s}\$ holds only today’s bell. Any mark not in \$T_{s}\$ has \$x_{s,t} = 0\$.

Table 6. Start bells still possible, school by school

| **School** | **Today** | **Earliest** | **Set by**                                                        | **Latest** | **Set by**                                      |
|------------|-----------|--------------|-------------------------------------------------------------------|------------|-------------------------------------------------|
| SCHS       | 7:35      | 7:30         | Window (R3). H02A, a 40-minute run, then picks up at exactly 6:30 | 8:10       | 3:00 dismissal (R6), not the 8:15 window        |
| SCMS       | 8:10      | 7:45         | Window (R3)                                                       | 8:55       | Window (R3) and 45 minutes (R4)                 |
| NFE        | 8:55      | 8:10         | 45 minutes (R4)                                                   | 9:15       | 4:30 last drop-off (R10): N03P takes 34 minutes |
| RRE        | 8:55      | 8:10         | 45 minutes (R4)                                                   | 9:20       | Window (R3)                                     |
| WHE, TLE   | 9:10      | 8:25         | 45 minutes (R4)                                                   | 9:20       | Window (R3)                                     |

##### Points for Marisol to check

- **The high school can never start at 8:15.** Its day is 6 hours 50 minutes, so a 3:00 dismissal means 8:10 at the latest.

- **If the high school goes first, the middle school must start 30 minutes later, not 25.** The high school day is 5 minutes longer, so starts 25 apart would leave dismissals only 20 apart. If the middle school goes first, 25 is enough.

- **Bell movement counts start bells only, at the six public schools,** and counts every enrolled student whether or not they ride. This is the resolution’s wording, aim (b). St. Casimir, Lakeside Christian and BOCES do not move, so they add nothing.

- **The 5-minute cushion applies to the CTE shuttle too,** like any other morning run.

#### 5. Hand-overs in linear form

R11 and R12 are written as “if” rules so they can be checked against the clock. A solver needs them as straight inequalities. For each pair of runs, first work out the gap \$G_{i,j}\$: how many minutes the start bell of \$j\$’s school must fall after the start bell of \$i\$’s school. It contains only constants.

Morning, from R11:

\$G_{i,j} = - a_{s(i)} + U_{k} + \delta_{s(i),z(j)} + C + r_{j} + a_{s(j)}\$ (1)

Afternoon, from R12 with \$d_{s} = b_{s} + L_{s}\$:

\$G_{i,j} = L_{s(i)} + g_{s(i)} + r_{i} + \delta_{s(j),z(i)} + C - L_{s(j)}\$ (2)

Then R11 and R12 both become:

\$y_{i,j} + \sum_{t \in T_{s(i)}:\ t \geq \tau}^{}x_{s(i),t} + \sum_{t \in T_{s(j)}:\ t < \tau + G_{i,j}}^{}x_{s(j),t} \leq 2\quad\text{for every }\tau \in T_{s(i)}\$ (3)

In words: if the vehicle goes from \$i\$ to \$j\$, and \$i\$’s school starts at \$\tau\$ or later, then \$j\$’s school cannot start before \$\tau + G_{i,j}\$. All three terms cannot be 1 at once. Leave out any pair whose gap no allowed bells can meet. That includes every pair at the same school.

The textbook alternative, \$b_{s(j)} - b_{s(i)} \geq G_{i,j} - M_{i,j}\left( 1 - y_{i,j} \right)\$, gives the same answers but solves far more slowly: in a trial it had not settled a cap of 30 after more than four minutes. Form (3) is worth the extra rows.

**Two hand-overs to test a build against, at today’s bells:**

- **Morning, M09A then B01A** (large bus 128 does this today). \$G = - 15 + 4 + 0 + 5 + 25 + 5 = 24\$. The bells are 8:10 and 8:50, 40 minutes apart, so it works. By the clock: at the loop 7:55, unloaded 7:59, no drive, cushion to 8:04, and the shuttle leaves at 8:20.

- **Afternoon, H81P then W81P** (two different lift vehicles today). \$G = 410 + 8 + 40 + 19 + 5 - 390 = 92\$. The start bells are 7:35 and 9:10, 95 minutes apart, so it works. By the clock: last drop-off 3:13, at Walnut Hill 3:32, cushion to 3:37, dismissal bell 3:40.

#### 6. Objectives and order of solving

The board’s three aims stay separate. Nothing is weighted against anything else.

- **Fewer vehicles, aim (a),** is handled by the cap \$N\$ in R16, tightened one vehicle at a time.

- **Least bell movement, aim (b),** is what each solve minimizes.

- **High school at 8:00 or later, aim (c),** is handled by running everything twice, without R17 and then with it.

Bell movement in student-minutes, with each school’s enrollment times the minutes its start bell moves:

\$D = \sum_{s \in P}^{}e_{s}\sum_{t \in T}^{}\left| t - \beta_{s} \right|\, x_{s,t}\$ (4)

**For each pass, start at a cap of 42 and repeat:**

**Step 1. Least movement.** Find

\$D^{*}(N) = \min D\quad\text{subject to R1 to R16 (and R17 in the second pass)}\$ (5)

If nothing meets the restrictions, stop: the last cap that worked is the fewest vehicles possible.

**Step 2. Cheapest fleet among ties.** Keep the same restrictions, hold movement at that least value, and find

\$\min\ c_{\text{L}}n_{\text{L}} + c_{\text{W}}n_{\text{W}}\quad\text{subject to the same restrictions and }D = D^{*}(N)\$ (6)

**Step 3. Next cap.** Lower \$N\$ by one. If Step 2 used fewer vehicles than \$N\$, its answer is also the best at every cap down to the number it used, so the script fills in those rows and moves straight to the next lower cap.

Step 2 is not optional. Step 1 alone may report spare vehicles: at a cap of 42 it has no reason to notice that 40 will do.

#### 7. The script

bell_time_model.py is one Python file. It needs Python 3.9 or later with openpyxl, numpy and scipy 1.9 or later. The solver is HiGHS, which is free, open source (MIT license) and comes inside scipy. To run it:

> pip install openpyxl scipy  
> python bell_time_model.py SalmonCreek_runs_2025-26.xlsx

- It reads schools, runs, bells and empty drives from the workbook. Rules and rates that are not in the workbook sit in one block at the top, each with its source.

- Comments in the code carry the numbers R1 to R17. The one-school rules are applied by building \$T_{s}\$ first, which is the same as adding them as rows.

- Size in the first pass: 2,442 variables, 25,883 rows and 2,344 possible hand-overs. A full run took about 8 minutes on a single processor core.

- Every answer is replayed by the clock, vehicle by vehicle, and checked against the rules. The script stops if one is broken.

- **--out results** also writes the results table and the runs each vehicle does, as CSV files.

- **--check** tries every allowed bell schedule one at a time, without the solver: 70,299 in the first pass and 15,408 in the second. This check agreed with every line of Tables 10 and 11.

#### 8. Run and drive data

The script reads these from the workbook. They are repeated here so the model is complete on paper. The first letter of a run number gives its school: H SCHS, M SCMS, N NFE, R RRE, W WHE, T TLE, C STC, L LCA, B CTE. Numbers in the 80s are lift runs (\$k\$ = W), and all others are large (\$k\$ = L).

Table 7. Morning runs: zone of the first stop and run minutes (r)

| **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** |
|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|
| H01A    | Z01      | 39      | H12A    | Z14      | 30      | M09A    | Z13      | 32      | R03A    | Z04      | 21      | T03A    | Z12      | 28      | N81A    | Z02      | 26      |
| H02A    | Z02      | 40      | H13A    | Z06      | 24      | M10A    | Z14      | 28      | R04A    | Z07      | 20      | T04A    | Z12      | 21      | R81A    | Z07      | 25      |
| H03A    | Z03      | 37      | H14A    | Z12      | 35      | M11A    | Z11      | 23      | R05A    | Z08      | 28      | T05A    | Z14      | 22      | R82A    | Z04      | 25      |
| H04A    | Z04      | 38      | M01A    | Z01      | 37      | N01A    | Z01      | 20      | W01A    | Z09      | 24      | C01A    | Z06      | 29      | W81A    | Z10      | 26      |
| H05A    | Z05      | 30      | M02A    | Z02      | 32      | N02A    | Z01      | 25      | W02A    | Z09      | 27      | C02A    | Z14      | 36      | T81A    | Z12      | 27      |
| H06A    | Z08      | 34      | M03A    | Z03      | 31      | N03A    | Z02      | 28      | W03A    | Z10      | 22      | L01A    | Z02      | 36      | B01A    | HSC      | 25      |
| H07A    | Z09      | 33      | M04A    | Z04      | 36      | N04A    | Z03      | 33      | W04A    | Z13      | 25      | L02A    | Z13      | 32      |         |          |         |
| H08A    | Z10      | 28      | M05A    | Z05      | 26      | N05A    | Z05      | 26      | W05A    | Z13      | 22      | H81A    | Z03      | 39      |         |          |         |
| H09A    | Z11      | 33      | M06A    | Z08      | 31      | N06A    | Z06      | 25      | W06A    | Z14      | 31      | H82A    | Z11      | 38      |         |          |         |
| H10A    | Z12      | 35      | M07A    | Z09      | 33      | R01A    | Z03      | 26      | T01A    | Z08      | 27      | M81A    | Z05      | 37      |         |          |         |
| H11A    | Z13      | 35      | M08A    | Z12      | 35      | R02A    | Z04      | 21      | T02A    | Z11      | 20      | M82A    | Z12      | 44      |         |          |         |

Table 8. Afternoon runs: zone of the last stop and run minutes (r)

| **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** | **Run** | **Zone** | **Min** |
|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|---------|----------|---------|
| H01P    | Z01      | 31      | H11P    | Z14      | 33      | M09P    | Z13      | 36      | R03P    | Z04      | 18      | T02P    | Z11      | 22      | M81P    | Z05      | 33      |
| H02P    | Z02      | 36      | H12P    | Z12      | 31      | M10P    | Z14      | 29      | R04P    | Z07      | 18      | T03P    | Z12      | 24      | M82P    | Z12      | 34      |
| H03P    | Z03      | 29      | M01P    | Z01      | 36      | M11P    | Z11      | 23      | R05P    | Z08      | 20      | T04P    | Z12      | 23      | N81P    | Z02      | 31      |
| H04P    | Z04      | 31      | M02P    | Z02      | 34      | N01P    | Z01      | 18      | W01P    | Z09      | 23      | T05P    | Z14      | 20      | R81P    | Z07      | 22      |
| H05P    | Z05      | 24      | M03P    | Z03      | 34      | N02P    | Z02      | 21      | W02P    | Z09      | 27      | C01P    | Z06      | 31      | R82P    | Z04      | 25      |
| H06P    | Z08      | 31      | M04P    | Z04      | 28      | N03P    | Z03      | 34      | W03P    | Z10      | 22      | C02P    | Z14      | 30      | W81P    | Z10      | 26      |
| H07P    | Z09      | 32      | M05P    | Z05      | 31      | N04P    | Z05      | 25      | W04P    | Z13      | 27      | L01P    | Z02      | 33      | T81P    | Z12      | 30      |
| H08P    | Z10      | 28      | M06P    | Z08      | 34      | N05P    | Z06      | 28      | W05P    | Z13      | 23      | L02P    | Z13      | 36      |         |          |         |
| H09P    | Z11      | 32      | M07P    | Z09      | 31      | R01P    | Z03      | 27      | W06P    | Z14      | 23      | H81P    | Z03      | 40      |         |          |         |
| H10P    | Z13      | 33      | M08P    | Z12      | 37      | R02P    | Z04      | 23      | T01P    | Z08      | 26      | H82P    | Z11      | 33      |         |          |         |

Table 9. Empty drive minutes between school loop and stop zone

|      | **Z01** | **Z02** | **Z03** | **Z04** | **Z05** | **Z06** | **Z07** | **Z08** | **Z09** | **Z10** | **Z11** | **Z12** | **Z13** | **Z14** | **HSC** |
|------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| SCHS | 15      | 14      | 12      | 13      | 9       | 5       | 7       | 12      | 12      | 5       | 9       | 15      | 14      | 11      | 0       |
| SCMS | 14      | 13      | 12      | 13      | 9       | 6       | 6       | 11      | 12      | 6       | 7       | 14      | 13      | 11      | 0       |
| NFE  | 5       | 6       | 12      | 16      | 5       | 7       | 13      | 19      | 12      | 13      | 16      | 23      | 18      | 20      | 11      |
| RRE  | 18      | 14      | 8       | 5       | 16      | 10      | 4       | 7       | 20      | 14      | 10      | 15      | 20      | 16      | 10      |
| WHE  | 17      | 19      | 19      | 22      | 11      | 12      | 14      | 18      | 8       | 5       | 11      | 16      | 6       | 9       | 9       |
| TLE  | 25      | 22      | 19      | 15      | 19      | 15      | 10      | 9       | 19      | 10      | 5       | 6       | 14      | 7       | 10      |
| STC  | 18      | 16      | 14      | 12      | 12      | 8       | 7       | 11      | 13      | 7       | 5       | 12      | 13      | 10      | 5       |
| LCA  | 10      | 12      | 15      | 20      | 5       | 9       | 14      | 22      | 6       | 10      | 15      | 22      | 11      | 17      | 12      |
| CTE  | 26      | 22      | 17      | 12      | 23      | 17      | 11      | 6       | 25      | 18      | 11      | 9       | 21      | 15      | 16      |

#### 9. Results

Each row gives the least bell movement possible within its cap, and the bells and fleet that achieve it. Bells in **bold** differ from today’s. Grey rows repeat the answer above them, which already used fewer vehicles than its cap. Cost is vehicles needed times the 2026-27 contract rates (large \$71,850, lift \$83,400 a year), with no escalation.

Table 10. High school free inside its window

| **Cap**                                 | **Student-minutes** | **SCHS** | **SCMS** | **NFE**  | **RRE**  | **WHE**  | **TLE**  | **Large** | **Lift** | **Total** | **Yearly cost** |
|-----------------------------------------|---------------------|----------|----------|----------|----------|----------|----------|-----------|----------|-----------|-----------------|
| Today                                   | 0                   | 7:35     | 8:10     | 8:55     | 8:55     | 9:10     | 9:10     | 34        | 8        | 42        | \$3,110,100     |
| 42                                      | 0                   | 7:35     | 8:10     | 8:55     | 8:55     | 9:10     | 9:10     | 33        | 7        | 40        | \$2,954,850     |
| 41                                      | 0                   | 7:35     | 8:10     | 8:55     | 8:55     | 9:10     | 9:10     | 33        | 7        | 40        | \$2,954,850     |
| 40                                      | 0                   | 7:35     | 8:10     | 8:55     | 8:55     | 9:10     | 9:10     | 33        | 7        | 40        | \$2,954,850     |
| 39                                      | 3,710               | 7:35     | **8:05** | 8:55     | 8:55     | 9:10     | 9:10     | 32        | 7        | 39        | \$2,883,000     |
| 38                                      | 7,675               | 7:35     | **8:05** | 8:55     | 8:55     | **9:15** | **9:15** | 29        | 6        | 35        | \$2,584,050     |
| 37                                      | 7,675               | 7:35     | 8:05     | 8:55     | 8:55     | 9:15     | 9:15     | 29        | 6        | 35        | \$2,584,050     |
| 36                                      | 7,675               | 7:35     | 8:05     | 8:55     | 8:55     | 9:15     | 9:15     | 29        | 6        | 35        | \$2,584,050     |
| 35                                      | 7,675               | 7:35     | 8:05     | 8:55     | 8:55     | 9:15     | 9:15     | 29        | 6        | 35        | \$2,584,050     |
| 34                                      | 11,640              | 7:35     | **8:05** | 8:55     | 8:55     | **9:20** | **9:20** | 27        | 6        | 33        | \$2,440,350     |
| 33                                      | 11,640              | 7:35     | 8:05     | 8:55     | 8:55     | 9:20     | 9:20     | 27        | 6        | 33        | \$2,440,350     |
| 32                                      | 15,660              | 7:35     | **8:05** | **9:00** | **9:00** | **9:20** | **9:20** | 27        | 5        | 32        | \$2,356,950     |
| 31                                      | 62,040              | 7:35     | **8:45** | **8:20** | **8:20** | **9:20** | **9:20** | 25        | 5        | 30        | \$2,213,250     |
| 30                                      | 62,040              | 7:35     | 8:45     | 8:20     | 8:20     | 9:20     | 9:20     | 25        | 5        | 30        | \$2,213,250     |
| **29 or fewer:** no set of bells works. |                     |          |          |          |          |          |          |           |          |           |                 |

Table 11. High school held to 8:00 or later

| **Cap**                                 | **Student-minutes** | **SCHS** | **SCMS** | **NFE** | **RRE**  | **WHE**  | **TLE**  | **Large** | **Lift** | **Total** | **Yearly cost** | **Added by 8:00 rule** |
|-----------------------------------------|---------------------|----------|----------|---------|----------|----------|----------|-----------|----------|-----------|-----------------|------------------------|
| 42                                      | 52,430              | **8:10** | **7:45** | 8:55    | 8:55     | 9:10     | 9:10     | 35        | 7        | 42        | \$3,098,550     | 52,430                 |
| 41                                      | 60,360              | **8:10** | **7:45** | 8:55    | 8:55     | **9:20** | **9:20** | 31        | 7        | 38        | \$2,811,150     | 60,360                 |
| 40                                      | 60,360              | 8:10     | 7:45     | 8:55    | 8:55     | 9:20     | 9:20     | 31        | 7        | 38        | \$2,811,150     | 60,360                 |
| 39                                      | 60,360              | 8:10     | 7:45     | 8:55    | 8:55     | 9:20     | 9:20     | 31        | 7        | 38        | \$2,811,150     | 56,650                 |
| 38                                      | 60,360              | 8:10     | 7:45     | 8:55    | 8:55     | 9:20     | 9:20     | 31        | 7        | 38        | \$2,811,150     | 52,685                 |
| 37                                      | 70,010              | **8:10** | **7:45** | 8:55    | **9:20** | **9:20** | **9:20** | 29        | 7        | 36        | \$2,667,450     | 62,335                 |
| 36                                      | 70,010              | 8:10     | 7:45     | 8:55    | 9:20     | 9:20     | 9:20     | 29        | 7        | 36        | \$2,667,450     | 62,335                 |
| **35 or fewer:** no set of bells works. |                     |          |          |         |          |          |          |           |          |           |                 |                        |

“Today” is the present dispatch, 34 large and 8 lift, priced at the 2026-27 rates. The last column of Table 11 is the movement beyond Table 10 at the same cap.

Table 12. What each vehicle taken off the road costs in moved bells

| **Vehicles**                           | **Taken off** | **Added student-minutes** | **Per vehicle** | **Less yearly cost** |
|----------------------------------------|---------------|---------------------------|-----------------|----------------------|
| **High school free inside its window** |               |                           |                 |                      |
| 42 today to 40                         | 2             | 0                         | 0               | \$155,250            |
| 40 to 39                               | 1             | 3,710                     | 3,710           | \$71,850             |
| 39 to 35                               | 4             | 3,965                     | 991             | \$298,950            |
| 35 to 33                               | 2             | 3,965                     | 1,983           | \$143,700            |
| 33 to 32                               | 1             | 4,020                     | 4,020           | \$83,400             |
| 32 to 30                               | 2             | 46,380                    | 23,190          | \$143,700            |
| **High school held to 8:00 or later**  |               |                           |                 |                      |
| 42 to 38                               | 4             | 7,930                     | 1,983           | \$287,400            |
| 38 to 36                               | 2             | 9,650                     | 4,825           | \$143,700            |

Figure 1. Bell movement against vehicles

(picture: Line chart of least student-minutes of bell movement at each vehicle cap from 42 to 30, with the high school free in its window and with it held to 8:00 or later. Values are in the two results tables.)

Large dots are the distinct answers, placed at the number of vehicles they need. Small dots repeat them at looser caps.

##### Reading the tables

- **Today’s bells need 40 vehicles under these rules, not 42.** The first two come off with no bell moved, only by pairing afternoon runs differently: 33 large instead of 34, and 7 lift instead of 8. Two pairings the rules allow today are H04P (bus 128) then R05P (bus 132), and H81P (lift 43) then W81P (lift 44). If Shoreline has a reason not to pair such runs, the model is missing a rule and every count here could be too low.

- **With the high school at 8:00 or later, every row puts it at 8:10, with the middle school first at 7:45.** 8:10 is the latest bell the rules allow the high school, and 7:45 the earliest they allow the middle school. The notes allow either order. A side run that kept the high school first gave 8:00 and at least 57,155 student-minutes at a cap of 42, and 79,715 at 36.

- **The 42-vehicle row of Table 11 needs 35 large buses,** one more than today, and 7 lift.

- **No other schedule ties with any row.** The cheaper-fleet rule settles only how many vehicles to count, never which bells.

- **Cost covers vehicles only.** Monitors are billed by the hour (item B-3) and are left out. Run minutes do not change with the bells.

## SalmonCreek\_bell\_model\_copy.pdf

[Open the file](output/SalmonCreek_bell_model_copy.pdf) · PDF, 647 KB

```
--- page 1 of 9 ---
Cobbs Hill Pupil Transportation Advisors
Salmon Creek bell-time model: formulation and results
Salmon Creek Central School District, job 26-017. June 2026. Bells for September 2027.
This document defines the model that finds new school bells for Salmon Creek, and reports what it finds. The 
companion script, bell_time_model.py, solves exactly this model from the district’s run workbook.

Marisol Ruiz: the right-hand column of Table 5 states every rule in plain words. Table 6 and the list after it show 
what the rules add up to and how we read them. Please check those.

Pedro Nunez: Sections 1 to 6 are the build specification, and Section 7 covers the script. The symbols in Sections 1
to 3 are used unchanged throughout.

Results are in Section 9, at the back. This document makes no recommendation.
The model decides two things together: the start bell of each public school, and which runs each vehicle does one 
after another. Bells matter because a vehicle can do a second run only if the two schools’ bells are far enough apart. 
The runs themselves stay as they are in 2025-26: same stops, same minutes. Midday runs, late buses, athletics and 
field trips are out.
All clock times in the math are minutes after midnight, so 7:30 am is 450 and 3:00 pm is 900. All durations are 
minutes.
Sources are cited short. Notes are the kickoff notes of June 4, 2026. Resolution is Board Resolution 2026-058 of May 
19, 2026. Workbook is SalmonCreek_runs_2025-26.xlsx. Schedule B is the Shoreline rate schedule for 2026-27.
1. Sets
Table 1. Sets
Symbol
Meaning
Salmon Creek
Source
Schools whose runs are carried
9: the six in 
 and the three in 
Workbook, Schools
Public schools, whose bells can move
SCHS, SCMS, NFE, RRE, WHE, TLE
Workbook, Schools
Elementary schools
NFE, RRE, WHE, TLE
Resolution, limit 2
Schools that set their own bells
STC (St. Casimir), LCA (Lakeside Christian), CTE 
(BOCES center)
Notes, Bells
Vehicle types
L (large bus), W (lift vehicle)
Workbook, Codes
Half-days
AM, PM
Workbook, Runs tabs
Runs in half-day  that need vehicle 
type 
AM: 52 large, 9 lift. PM: 48 large, 9 lift. 118 in all
Workbook, Runs_AM and
Runs_PM
Stop zones
Z01 to Z14, and HSC (the HS/MS campus loop)
Workbook, Deadhead
Possible bell marks
Every five minutes
Notes, Bells
For a run , 
 is its school and 
 is its stop zone: the zone of the first stop in the morning, of the last stop in 
the afternoon. The indexes are  for a school,  or  for a bell mark,  and  for runs,  for a half-day and  for a 
vehicle type. HS and MS in a subscript mean SCHS and SCMS.
Salmon Creek bell-time model, job 26-017
Page 1

--- page 2 of 9 ---
2. Constants
Table 2. Constants that are the same for every school or run
Symbol
Meaning
Value
Source
Unloading time at the loop, AM
Large 4 min, lift 9 min
Notes, How a bus gets from one 
run to the next
Cushion at every hand-over, AM and PM
5 min
Same
Earliest and latest start bell
SCHS 7:30 to 8:15 (450 to 495)
SCMS 7:45 to 8:55 (465 to 535)
Elementaries 7:50 to 9:20 (470 to 560)
Notes, Bells
Largest move of a start bell
45 min
Resolution, limit 1
Smallest gap between SCHS and SCMS bells 25 min
Notes, Bells
Most different elementary start times
2
Resolution, limit 2
Latest SCHS dismissal
3:00 pm (900)
Notes, Bells
Earliest first pickup
6:30 am (390)
Notes, Clock limits
Latest last drop-off
4:30 pm (990)
Notes, Clock limits
Earliest SCHS start in the second pass
8:00 am (480)
Resolution, aim (c)
Yearly rate per vehicle in daily service, 
2026-27
Large $71,850, lift $83,400
Shoreline Schedule B, items B-1 
and B-2
Cap on total vehicles
42, then 41, 40 and so on
42 today (34 large, 8 lift): notes, 
What the study is
Switch constant, used only in R7
110 min
Worked out: 25 + (8:55 − 7:30). 
The gap can never fall short by 
more
Table 3. Constants by school
Code
School
Enrollment
Start bell
Dismissal
Day length
Arrival lead
Departure
lag
SCHS
Salmon Creek High
968
7:35 (455)
2:25
410
20
8
SCMS
Salmon Creek Middle
742
8:10 (490)
2:55
405
15
8
NFE
Northfield Elementary
418
8:55 (535)
3:25
390
15
7
RRE
Ridge Road Elementary
386
8:55 (535)
3:25
390
15
7
WHE
Walnut Hill Elementary
441
9:10 (550)
3:40
390
15
7
TLE
Town Line Elementary
352
9:10 (550)
3:40
390
15
7
STC
St. Casimir
not counted
8:00 (480)
2:35
395
10
5
LCA
Lakeside Christian
not counted
8:30 (510)
3:10
400
10
5
CTE
BOCES Career & Technical
not counted
8:50 (530)
–
–
5
–
Source: workbook, Schools tab. Enrollment is BEDS day, October 2025. The lead is how long before the start bell morning runs 
reach the loop. The lag is how long after dismissal afternoon runs leave it. BOCES has only the morning shuttle, and its students 
are already counted at the high school.
Two more constants have a value for every run or every school and zone. They are listed in full in Section 8:

 is the run minutes of run . Source: Runs_AM and Runs_PM. Marisol checked these against GPS in March.

 is the empty drive between school ’s loop and zone , the same in either direction. Source: Deadhead tab.
Salmon Creek bell-time model, job 26-017
Page 2

--- page 3 of 9 ---
3. Decisions
Table 4. Decisions and the quantities that follow from them
Symbol
Values
Meaning
0 or 1
1 if school  starts at mark 
0 or 1
1 if the vehicle that does run  goes on to run  next (a hand-over)
whole number
Vehicles of type  needed each school day
0 or 1
1 if mark  is one of the elementary start times
0 or 1
1 if the high school’s bells come before the middle school’s, 0 if after
Follow from the decisions
minutes
Start bell of school 
minutes
Dismissal bell of school 
4. Restrictions
Each row of Table 5 is one rule. The math and the plain sentence beside it say the same thing.
Table 5. Restrictions
No.
Math
In plain words, and where the rule comes from
Bells
R1
for every 
Every school has one start bell, on a five-minute mark.
Notes, Bells
R2
for every 
St. Casimir, Lakeside Christian and the BOCES center keep 
today’s start bells: 8:00, 8:30 and 8:50.
Notes, Bells
R3
for every 
The high school starts between 7:30 and 8:15, the middle 
school between 7:45 and 8:55, and each elementary between 
7:50 and 9:20.
Notes, Bells
R4
for every 
No public school’s start bell moves more than 45 minutes from 
today’s, earlier or later.
Resolution, limit 1
R5
for every 
 that has PM runs
Every school keeps today’s length of day, so its dismissal bell 
moves exactly as much as its start bell.
Resolution, limit 3; notes, Bells
R6
The high school lets out no later than 3:00 pm.
Notes, Bells
R7
The high school and middle school start bells are at least 25 
minutes apart, and so are their dismissal bells. Either school 
may go first.
Notes, Bells
R8
for every 
The four elementary schools have no more than two different 
start times among them.
Resolution, limit 2
Salmon Creek bell-time model, job 26-017
Page 3

--- page 4 of 9 ---
No.
Math
In plain words, and where the rule comes from
Clock limits
R9
for every AM run 
No run, large or lift, makes its first pickup before 6:30 am.
Notes, Clock limits
R10
for every PM run 
No run, large or lift, makes its last drop-off after 4:30 pm.
Notes, Clock limits
Vehicles
R11
If 
, then
for every 
 in 
, 
In the morning, a vehicle may go on to another run only if it has
time to unload after reaching the first school (4 minutes large, 
9 lift), drive empty to the next run’s first stop, and be there 5 
minutes before that first pickup.
Notes, How a bus gets from one run to the next
R12
If 
, then
for every 
 in 
, 
In the afternoon, a vehicle may go on to another run only if, 
after its last drop-off, it can drive empty to the next school and 
be in that loop 5 minutes before that school’s dismissal bell.
Notes, How a bus gets from one run to the next
R13
unless  and  are in the same 
Large runs are done by large buses and lift runs by lift vehicles. 
They never swap.
Notes, How a bus gets from one run to the next
R14
 for every run 
 for every run 
After a run, a vehicle goes on to one next run at most, and no 
two vehicles do the same run. A vehicle can do as many runs in 
a row as the clock allows.
Notes, How a bus gets from one run to the next
R15
for every 
Every run on the list is driven. The same vehicles work morning 
and afternoon, so the number needed of each type is the larger
of its morning count and its afternoon count.
Notes, How a bus gets from one run to the next; Schedule B, billing 
note
R16
Large and lift vehicles together do not exceed the cap being 
tested: 42, then 41, 40 and so on.
Resolution, aim (a); memo of June 9, 2026
Second pass only
R17
The high school starts at 8:00 or later.
Resolution, aim (c)
Why R15 counts vehicles. With no hand-overs, every run needs its own vehicle. Each hand-over saves one. Runs 
minus hand-overs is therefore the number of vehicles out in that half-day. Garage trips at either end do not count 
(notes), and hand-overs cannot form a loop because each one moves the clock forward.
What the one-school rules leave
R1 to R6, R9 and R10 each involve one school at a time. Together they leave the start bells below. Call this list 
. For
a school in 
, 
 holds only today’s bell. Any mark not in 
 has 
.
Salmon Creek bell-time model, job 26-017
Page 4

--- page 5 of 9 ---
Table 6. Start bells still possible, school by school
School
Today
Earliest
Set by
Latest
Set by
SCHS
7:35
7:30
Window (R3). H02A, a 40-minute run, 
then picks up at exactly 6:30
8:10
3:00 dismissal (R6), not the 8:15 
window
SCMS
8:10
7:45
Window (R3)
8:55
Window (R3) and 45 minutes (R4)
NFE
8:55
8:10
45 minutes (R4)
9:15
4:30 last drop-off (R10): N03P takes 34 
minutes
RRE
8:55
8:10
45 minutes (R4)
9:20
Window (R3)
WHE, TLE
9:10
8:25
45 minutes (R4)
9:20
Window (R3)
Points for Marisol to check

The high school can never start at 8:15. Its day is 6 hours 50 minutes, so a 3:00 dismissal means 8:10 at the 
latest.

If the high school goes first, the middle school must start 30 minutes later, not 25. The high school day is 5 
minutes longer, so starts 25 apart would leave dismissals only 20 apart. If the middle school goes first, 25 is 
enough.

Bell movement counts start bells only, at the six public schools, and counts every enrolled student whether or 
not they ride. This is the resolution’s wording, aim (b). St. Casimir, Lakeside Christian and BOCES do not move, so 
they add nothing.

The 5-minute cushion applies to the CTE shuttle too, like any other morning run.
5. Hand-overs in linear form
R11 and R12 are written as “if” rules so they can be checked against the clock. A solver needs them as straight 
inequalities. For each pair of runs, first work out the gap 
: how many minutes the start bell of ’s school must fall
after the start bell of ’s school. It contains only constants.
Morning, from R11:
(1)
Afternoon, from R12 with 
:
(2)
Then R11 and R12 both become:
(3)
In words: if the vehicle goes from  to , and ’s school starts at  or later, then ’s school cannot start before
. All three terms cannot be 1 at once. Leave out any pair whose gap no allowed bells can meet. That includes
every pair at the same school.
The textbook alternative, 
, gives the same answers but solves far more 
slowly: in a trial it had not settled a cap of 30 after more than four minutes. Form (3) is worth the extra rows.
Two hand-overs to test a build against, at today’s bells:

Morning, M09A then B01A (large bus 128 does this today). 
. The bells 
are 8:10 and 8:50, 40 minutes apart, so it works. By the clock: at the loop 7:55, unloaded 7:59, no drive, cushion 
to 8:04, and the shuttle leaves at 8:20.
Salmon Creek bell-time model, job 26-017
Page 5

--- page 6 of 9 ---

Afternoon, H81P then W81P (two different lift vehicles today). 
. 
The start bells are 7:35 and 9:10, 95 minutes apart, so it works. By the clock: last drop-off 3:13, at Walnut Hill 
3:32, cushion to 3:37, dismissal bell 3:40.
6. Objectives and order of solving
The board’s three aims stay separate. Nothing is weighted against anything else.

Fewer vehicles, aim (a), is handled by the cap 
 in R16, tightened one vehicle at a time.

Least bell movement, aim (b), is what each solve minimizes.

High school at 8:00 or later, aim (c), is handled by running everything twice, without R17 and then with it.
Bell movement in student-minutes, with each school’s enrollment times the minutes its start bell moves:
(4)
For each pass, start at a cap of 42 and repeat:
Step 1. Least movement. Find
(5)
If nothing meets the restrictions, stop: the last cap that worked is the fewest vehicles possible.
Step 2. Cheapest fleet among ties. Keep the same restrictions, hold movement at that least value, and find
(6)
Step 3. Next cap. Lower 
 by one. If Step 2 used fewer vehicles than 
, its answer is also the best at every cap 
down to the number it used, so the script fills in those rows and moves straight to the next lower cap.
Step 2 is not optional. Step 1 alone may report spare vehicles: at a cap of 42 it has no reason to notice that 40 will do.
7. The script
bell_time_model.py is one Python file. It needs Python 3.9 or later with openpyxl, numpy and scipy 1.9 or later. The 
solver is HiGHS, which is free, open source (MIT license) and comes inside scipy. To run it:
pip install openpyxl scipy
python bell_time_model.py SalmonCreek_runs_2025-26.xlsx

It reads schools, runs, bells and empty drives from the workbook. Rules and rates that are not in the workbook sit
in one block at the top, each with its source.

Comments in the code carry the numbers R1 to R17. The one-school rules are applied by building 
 first, which 
is the same as adding them as rows.

Size in the first pass: 2,442 variables, 25,883 rows and 2,344 possible hand-overs. A full run took about 8 minutes 
on a single processor core.

Every answer is replayed by the clock, vehicle by vehicle, and checked against the rules. The script stops if one is 
broken.

--out results also writes the results table and the runs each vehicle does, as CSV files.

--check tries every allowed bell schedule one at a time, without the solver: 70,299 in the first pass and 15,408 in 
the second. This check agreed with every line of Tables 10 and 11.
Salmon Creek bell-time model, job 26-017
Page 6

--- page 7 of 9 ---
8. Run and drive data
The script reads these from the workbook. They are repeated here so the model is complete on paper. The first letter 
of a run number gives its school: H SCHS, M SCMS, N NFE, R RRE, W WHE, T TLE, C STC, L LCA, B CTE. Numbers in the 
80s are lift runs ( = W), and all others are large ( = L).
Table 7. Morning runs: zone of the first stop and run minutes (r)
Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min
H01A
Z01
39 H12A
Z14
30 M09A
Z13
32 R03A
Z04
21 T03A
Z12
28 N81A
Z02
26
H02A
Z02
40 H13A
Z06
24 M10A
Z14
28 R04A
Z07
20 T04A
Z12
21 R81A
Z07
25
H03A
Z03
37 H14A
Z12
35 M11A
Z11
23 R05A
Z08
28 T05A
Z14
22 R82A
Z04
25
H04A
Z04
38 M01A
Z01
37 N01A
Z01
20 W01A
Z09
24 C01A
Z06
29 W81A
Z10
26
H05A
Z05
30 M02A
Z02
32 N02A
Z01
25 W02A
Z09
27 C02A
Z14
36 T81A
Z12
27
H06A
Z08
34 M03A
Z03
31 N03A
Z02
28 W03A
Z10
22 L01A
Z02
36 B01A
HSC
25
H07A
Z09
33 M04A
Z04
36 N04A
Z03
33 W04A
Z13
25 L02A
Z13
32
H08A
Z10
28 M05A
Z05
26 N05A
Z05
26 W05A
Z13
22 H81A
Z03
39
H09A
Z11
33 M06A
Z08
31 N06A
Z06
25 W06A
Z14
31 H82A
Z11
38
H10A
Z12
35 M07A
Z09
33 R01A
Z03
26 T01A
Z08
27 M81A
Z05
37
H11A
Z13
35 M08A
Z12
35 R02A
Z04
21 T02A
Z11
20 M82A
Z12
44
Table 8. Afternoon runs: zone of the last stop and run minutes (r)
Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min Run
Zone
Min
H01P
Z01
31 H11P
Z14
33 M09P
Z13
36 R03P
Z04
18 T02P
Z11
22 M81P
Z05
33
H02P
Z02
36 H12P
Z12
31 M10P
Z14
29 R04P
Z07
18 T03P
Z12
24 M82P
Z12
34
H03P
Z03
29 M01P
Z01
36 M11P
Z11
23 R05P
Z08
20 T04P
Z12
23 N81P
Z02
31
H04P
Z04
31 M02P
Z02
34 N01P
Z01
18 W01P
Z09
23 T05P
Z14
20 R81P
Z07
22
H05P
Z05
24 M03P
Z03
34 N02P
Z02
21 W02P
Z09
27 C01P
Z06
31 R82P
Z04
25
H06P
Z08
31 M04P
Z04
28 N03P
Z03
34 W03P
Z10
22 C02P
Z14
30 W81P
Z10
26
H07P
Z09
32 M05P
Z05
31 N04P
Z05
25 W04P
Z13
27 L01P
Z02
33 T81P
Z12
30
H08P
Z10
28 M06P
Z08
34 N05P
Z06
28 W05P
Z13
23 L02P
Z13
36
H09P
Z11
32 M07P
Z09
31 R01P
Z03
27 W06P
Z14
23 H81P
Z03
40
H10P
Z13
33 M08P
Z12
37 R02P
Z04
23 T01P
Z08
26 H82P
Z11
33
Table 9. Empty drive minutes between school loop and stop zone
Z01
Z02
Z03
Z04
Z05
Z06
Z07
Z08
Z09
Z10
Z11
Z12
Z13
Z14
HSC
SCHS
15
14
12
13
9
5
7
12
12
5
9
15
14
11
0
SCMS
14
13
12
13
9
6
6
11
12
6
7
14
13
11
0
NFE
5
6
12
16
5
7
13
19
12
13
16
23
18
20
11
RRE
18
14
8
5
16
10
4
7
20
14
10
15
20
16
10
WHE
17
19
19
22
11
12
14
18
8
5
11
16
6
9
9
TLE
25
22
19
15
19
15
10
9
19
10
5
6
14
7
10
STC
18
16
14
12
12
8
7
11
13
7
5
12
13
10
5
LCA
10
12
15
20
5
9
14
22
6
10
15
22
11
17
12
CTE
26
22
17
12
23
17
11
6
25
18
11
9
21
15
16
Salmon Creek bell-time model, job 26-017
Page 7

--- page 8 of 9 ---
9. Results
Each row gives the least bell movement possible within its cap, and the bells and fleet that achieve it. Bells in bold 
differ from today’s. Grey rows repeat the answer above them, which already used fewer vehicles than its cap. Cost is 
vehicles needed times the 2026-27 contract rates (large $71,850, lift $83,400 a year), with no escalation.
Table 10. High school free inside its window
Cap
Student-
minutes
SCHS
SCMS
NFE
RRE
WHE
TLE
Large
Lift
Total
Yearly cost
Today
0
7:35
8:10
8:55
8:55
9:10
9:10
34
8
42
$3,110,100
42
0
7:35
8:10
8:55
8:55
9:10
9:10
33
7
40
$2,954,850
41
0
7:35
8:10
8:55
8:55
9:10
9:10
33
7
40
$2,954,850
40
0
7:35
8:10
8:55
8:55
9:10
9:10
33
7
40
$2,954,850
39
3,710
7:35
8:05
8:55
8:55
9:10
9:10
32
7
39
$2,883,000
38
7,675
7:35
8:05
8:55
8:55
9:15
9:15
29
6
35
$2,584,050
37
7,675
7:35
8:05
8:55
8:55
9:15
9:15
29
6
35
$2,584,050
36
7,675
7:35
8:05
8:55
8:55
9:15
9:15
29
6
35
$2,584,050
35
7,675
7:35
8:05
8:55
8:55
9:15
9:15
29
6
35
$2,584,050
34
11,640
7:35
8:05
8:55
8:55
9:20
9:20
27
6
33
$2,440,350
33
11,640
7:35
8:05
8:55
8:55
9:20
9:20
27
6
33
$2,440,350
32
15,660
7:35
8:05
9:00
9:00
9:20
9:20
27
5
32
$2,356,950
31
62,040
7:35
8:45
8:20
8:20
9:20
9:20
25
5
30
$2,213,250
30
62,040
7:35
8:45
8:20
8:20
9:20
9:20
25
5
30
$2,213,250
29 or fewer: no set of bells works.
Table 11. High school held to 8:00 or later
Cap
Student-
minutes
SCHS
SCMS
NFE
RRE
WHE
TLE
Large
Lift
Total
Yearly cost
Added by
8:00 rule
42
52,430
8:10
7:45
8:55
8:55
9:10
9:10
35
7
42
$3,098,550
52,430
41
60,360
8:10
7:45
8:55
8:55
9:20
9:20
31
7
38
$2,811,150
60,360
40
60,360
8:10
7:45
8:55
8:55
9:20
9:20
31
7
38
$2,811,150
60,360
39
60,360
8:10
7:45
8:55
8:55
9:20
9:20
31
7
38
$2,811,150
56,650
38
60,360
8:10
7:45
8:55
8:55
9:20
9:20
31
7
38
$2,811,150
52,685
37
70,010
8:10
7:45
8:55
9:20
9:20
9:20
29
7
36
$2,667,450
62,335
36
70,010
8:10
7:45
8:55
9:20
9:20
9:20
29
7
36
$2,667,450
62,335
35 or fewer: no set of bells works.
“Today” is the present dispatch, 34 large and 8 lift, priced at the 2026-27 rates. The last column of Table 11 is the movement 
beyond Table 10 at the same cap.
Table 12. What each vehicle taken off the road costs in moved bells
Vehicles
Taken off
Added student-minutes
Per vehicle
Less yearly cost
High school free inside its window
42 today to 40
2
0
0
$155,250
40 to 39
1
3,710
3,710
$71,850
39 to 35
4
3,965
991
$298,950
35 to 33
2
3,965
1,983
$143,700
33 to 32
1
4,020
4,020
$83,400
32 to 30
2
46,380
23,190
$143,700
High school held to 8:00 or later
42 to 38
4
7,930
1,983
$287,400
38 to 36
2
9,650
4,825
$143,700
Salmon Creek bell-time model, job 26-017
Page 8

--- page 9 of 9 ---
Figure 1. Bell movement against vehicles
Large dots are the distinct answers, placed at the number of vehicles they need. Small dots repeat them at looser caps.
Reading the tables

Today’s bells need 40 vehicles under these rules, not 42. The first two come off with no bell moved, only by 
pairing afternoon runs differently: 33 large instead of 34, and 7 lift instead of 8. Two pairings the rules allow today
are H04P (bus 128) then R05P (bus 132), and H81P (lift 43) then W81P (lift 44). If Shoreline has a reason not to 
pair such runs, the model is missing a rule and every count here could be too low.

With the high school at 8:00 or later, every row puts it at 8:10, with the middle school first at 7:45. 8:10 is the 
latest bell the rules allow the high school, and 7:45 the earliest they allow the middle school. The notes allow 
either order. A side run that kept the high school first gave 8:00 and at least 57,155 student-minutes at a cap of 
42, and 79,715 at 36.

The 42-vehicle row of Table 11 needs 35 large buses, one more than today, and 7 lift.

No other schedule ties with any row. The cheaper-fleet rule settles only how many vehicles to count, never 
which bells.

Cost covers vehicles only. Monitors are billed by the hour (item B-3) and are left out. Run minutes do not change 
with the bells.
Salmon Creek bell-time model, job 26-017
Page 9
```
