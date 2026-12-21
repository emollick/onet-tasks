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
