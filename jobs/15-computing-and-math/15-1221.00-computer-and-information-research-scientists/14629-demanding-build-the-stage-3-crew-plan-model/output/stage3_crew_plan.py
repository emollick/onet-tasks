#!/usr/bin/env python3
"""
Stage 3 crew plan: cheapest posted plan for an outage week, solved to proven optimality.

WHAT IT DOES
  1. Reads the train plan (TrainSim csv), the crew board / borrow list (xlsx) and the cost sheet (xlsx).
  2. Finds the cheapest plan that puts exactly one legal turn on every train (or annuls it where
     marketing allows), plans the reliefs, and gives every Billings turn at least one job.
  3. Solves it again for the number of borrowed crews already approved, for comparison.
  4. Audits both plans with separate code that goes back to the raw input files.
  5. Tests the plans against late trains, using the on-duty history.
  6. Writes the Excel workbook and a json file with everything in it.

HOW TO RUN
  python3 stage3_crew_plan.py --inputs inputs --output output
  python3 stage3_crew_plan.py --inputs inputs --output output --approved 4     (compare with 4 crews)
  python3 stage3_crew_plan.py --inputs inputs --output output --only 5         (just the plan with exactly 5 crews)
  python3 stage3_crew_plan.py --help                                           (all switches)
  Needs Python 3.10+, numpy, scipy 1.11+ (its built-in HiGHS solver does the LPs and MIPs) and openpyxl.
  About 10 minutes on one core.  No commercial solver needed.

WHEN THE TRAIN PLAN MOVES
  Replace the csv, keep the file names below (or edit FILES) and rerun.  The plan week is read from the
  csv header.  Rates come from the cost sheet.  Rule numbers are all in class Rules.  If the board or the
  sheet layouts change, only read_inputs() and audit() need to change.

Model notation (d = duty, k = turn, c = count of days in a row) follows the write-up, sections 2 to 5.
"""
import argparse, csv, heapq, itertools, json, math, os, re, sys, time
from collections import Counter, defaultdict
from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np
import openpyxl
from scipy.optimize import Bounds, LinearConstraint, linprog, milp, minimize
from scipy.sparse import csc_matrix, vstack
from scipy.stats import norm

FILES = dict(trains="TrainSim_crew_starts_wk44.csv", board="Crew_board_projection_wk44.xlsx",
             rates="Outage_cost_rates_FY26.xlsx", history="On_duty_history_May-Sep_2026.csv")
OUTAGE_WEEKS = [("2026-06-08", "2026-06-13"), ("2026-08-17", "2026-08-22")]   # stages 1 and 2
HOME = "Billings"
AWAY = {"East": "Glendive", "South": "Sheridan"}
TZ = ZoneInfo("America/Denver")
UTC = timezone.utc


@dataclass
class Rules:
    """Every rule number in one place.  All times in minutes."""
    duty_max: int = 720          # 49 USC 21103(a)(2): 12 h on duty
    rest: int = 600              # 21103(a)(3): 10 h off duty, undisturbed (21103(e))
    call: int = 120              # Art. 9(a): called at least 2 h before on duty; the call cannot fall inside the 10 h
    long6: int = 2880            # 21103(a)(4): 48 h at home after 6 days in a row
    long7: int = 4320            # ... 72 h at home after 7
    class_hours: float = None    # hours a rules class or exam mark-off puts on the employee's month; None = 12 h for each day of it
    class_rest: bool = True      # a turn needs its 10 h + 2 h call after a rules class or exam before it goes on duty
    long_call: int = 0           # set to 120 if HOS wants the call to fall after the 48 / 72 h as well
    month_cap: int = 276 * 60    # 21103(a)(1), per employee per calendar month
    limbo_cap: int = 30 * 60     # 21103(c)(1), limbo past 12 h on duty, per employee per calendar month
    split_month: bool = True     # tours crossing month end: True = split at midnight, False = all to the month they start
    relief_lead: int = 180       # CP-14 3.3
    relief_tail: int = 60        # CP-14 3.3
    van_after: int = 120         # CP-14 3.2
    van_hours: tuple = (2, 8, 14, 20)                                  # CP-14 4.1
    van_time: dict = field(default_factory=lambda: {"Glendive": 240, "Sheridan": 150})
    free_away: int = 960         # Art. 11(a): 16 h free
    pad: dict = field(default_factory=dict)      # optional extra minutes after a train, e.g. {"East": 60}
    reserve: dict = field(default_factory=dict)  # optional month hours to hold back, e.g. {"BY10": 960}


# ----------------------------------------------------------------------------------------------------------
# 1. Input
# ----------------------------------------------------------------------------------------------------------
class Obj:
    def __init__(self, **k):
        self.__dict__.update(k)


class Clock:
    """Local clock time <-> elapsed minutes since the plan week opened.  Everything inside the model is in
    elapsed minutes, so the hour gained when daylight saving ends on Sunday is counted correctly."""
    def __init__(self, week_start):
        self.w0 = week_start                                             # naive local midnight, Monday
        self._z = week_start.replace(tzinfo=TZ).astimezone(UTC)
        self.end = self.m(week_start + timedelta(days=7))                # midnight Sunday night
        nm = (week_start.replace(day=1) + timedelta(days=32)).replace(day=1)
        self.month_end = self.m(nm)
        self.month_name, self.next_name = week_start.strftime("%B"), nm.strftime("%B")

    def m(self, dt):
        return round((dt.replace(tzinfo=TZ).astimezone(UTC) - self._z).total_seconds() / 60)

    def local(self, m):
        return (self._z + timedelta(minutes=m)).astimezone(TZ)

    def day(self, m):
        return (self.local(m).date() - self.w0.date()).days


def _dt(v):
    return datetime.strptime(v, "%Y-%m-%d %H:%M") if isinstance(v, str) else v


def _hm(v):
    if isinstance(v, str):
        a, b = v.split(":")[:2]
        return int(a) * 60 + int(b)
    if isinstance(v, timedelta):
        return round(v.total_seconds() / 60)
    return v.hour * 60 + v.minute


def read_inputs(folder, R):
    path = {k: os.path.join(folder, f) for k, f in FILES.items()}
    with open(path["trains"], encoding="utf-8-sig") as f:
        lines = f.readlines()
    week = re.search(r"plan week \w+ (\d{4}-\d\d-\d\d)", "".join(l for l in lines if l.startswith("#"))).group(1)
    ck = Clock(datetime.strptime(week, "%Y-%m-%d"))

    rate = {}
    ws = openpyxl.load_workbook(path["rates"], data_only=True).active
    for r in ws.iter_rows(min_row=3, values_only=True):
        if r[0] and isinstance(r[2], (int, float)):
            rate[r[0]] = float(r[2])
    pick = lambda *w: next(v for k, v in rate.items() if all(x in k for x in w))
    rates = dict(Mandan=pick("Borrowed", "Mandan"), Casper=pick("Borrowed", "Casper"),
                 Glendive=pick("Deadhead", "Glendive"), Sheridan=pick("Deadhead", "Sheridan"),
                 held=pick("Held away"), relief=pick("Relief"),
                 annul={k.split()[1]: v for k, v in rate.items() if k.startswith("Annul")})

    trains = []
    for r in csv.DictReader(l for l in lines if not l.startswith("#")):
        sym = re.match(r"(.+?)\d-\d\d$", r["train"]).group(1)
        ok = r["annul_ok"].strip().upper() == "Y"
        trains.append(Obj(line=int(r["line"]), name=r["train"], pool=r["pool"], fr=r["from"], to=r["to"],
                          s=ck.m(_dt(r["crew_on_duty"])), off=ck.m(_dt(r["off_train"])), t=ck.m(_dt(r["tie_up"])),
                          annul=rates["annul"][sym] if ok else None, remark=r["remark"]))

    wb = openpyxl.load_workbook(path["board"], data_only=True)
    emp = defaultdict(list)
    for sh in ("Billings hours Oct", "Borrow list hours Oct"):
        for r in wb[sh].iter_rows(min_row=3, values_only=True):
            if r[0]:
                emp[r[0]].append(Obj(craft=r[1], id=r[2], on=_hm(r[3]), limbo=_hm(r[4]), other=_hm(r[5]),
                                     l12=_hm(r[6]), mtd=_hm(r[3]) + _hm(r[4]) + _hm(r[5])))
    turns = {}
    for r in wb["Billings turns"].iter_rows(min_row=3, values_only=True):
        if not r[0]:
            continue
        on, tie = ck.m(_dt(r[3])), ck.m(_dt(r[5]))
        # needed rest includes one extra minute for every minute past 12 h from on duty to tie-up
        turns[r[0]] = Obj(n=r[0], qual={q.strip() for q in r[1].split(",")}, loc=r[2], tie=tie, on=on,
                          ready=tie + R.rest + max(0, tie - on - R.duty_max) + R.call,
                          count=int(r[6]), day=-1, borrowed=False, pool=None, cost=0.0, off=[], show=[], klass={})
    for r in wb["Borrow list"].iter_rows(min_row=3, values_only=True):
        if not r[0]:
            continue
        a = ck.m(_dt(r[3]))
        turns[r[0]] = Obj(n=r[0], qual={q.strip() for q in r[2].split(",")}, loc=HOME, tie=None, on=None, ready=a,
                          count=int(r[4]), day=-1, borrowed=True, pool=r[1], cost=rates[r[1]], off=[], show=[], klass={})
    for r in wb["Mark-offs"].iter_rows(min_row=2, values_only=True):
        if r[0]:
            a, b = ck.m(_dt(r[3])), ck.m(_dt(r[4]))
            if b > 0 and a < ck.end:                                      # only those that touch the plan week
                k = turns[r[0]]
                k.show.append((a, b))
                if re.search(r"class|exam", str(r[5]), re.I):             # a class is service for the carrier: it goes on the
                    h = 720 * (ck.day(b) - ck.day(a) + 1) if R.class_hours is None else round(60 * R.class_hours)  # month; rest starts when it ends
                    h = min(h, b - a)
                    k.klass[r[2]] = k.klass.get(r[2], 0) + h
                    if R.class_rest: b += R.rest + R.call
                k.off.append((a, b))
    for k in turns.values():
        k.emp = emp[k.n]
        for e in k.emp:
            e.klass = k.klass.get(e.id, 0)
        k.room = R.month_cap - max(e.mtd + e.klass for e in k.emp) - R.reserve.get(k.n, R.reserve.get("ALL", 0))  # the tighter of the two people
    return Obj(ck=ck, trains=trains, turns=turns, rates=rates, R=R)


# ----------------------------------------------------------------------------------------------------------
# 2. Duties: trains, reliefs, deadheads
# ----------------------------------------------------------------------------------------------------------
def build_duties(I):
    R, ck, D = I.R, I.ck, []

    def add(**k):
        d = Obj(**k)
        d.excess = max(0, d.t - d.s - R.duty_max)
        d.gap = R.rest + R.call + d.excess + (R.pad.get(d.pool, 0) if d.kind != "DH" and not d.relieved else 0)
        d.day = ck.day(d.s)
        if R.split_month:
            d.hrs = max(0, min(d.t, ck.month_end) - d.s)
        else:
            d.hrs = d.t - d.s if d.s < ck.month_end else 0
        D.append(d)

    for x in I.trains:
        if x.off - x.s > R.duty_max:                                      # CP-14 3: needs a relief
            up = x.s + R.duty_max
            add(kind="TRAIN", job=("T", x.line), name=x.name, pool=x.pool, fr=x.fr, to=x.to, s=x.s, off=up,
                t=up + R.van_after, cost=0.0, relieved=True, line=x.line, run=x.off - x.s)
            add(kind="RELIEF", job=("R", x.line), name=x.name, pool=x.pool, fr=HOME, to=x.to, s=up - R.relief_lead,
                off=x.t + R.relief_tail, t=x.t + R.relief_tail, cost=I.rates["relief"], relieved=False, line=x.line, run=x.off - x.s)
        else:
            add(kind="TRAIN", job=("T", x.line), name=x.name, pool=x.pool, fr=x.fr, to=x.to, s=x.s, off=x.off, t=x.t,
                cost=0.0, relieved=False, line=x.line, run=x.off - x.s)
    for g in range(7):
        for h in R.van_hours:
            s = ck.m(ck.w0 + timedelta(days=g, hours=h))
            for pool, a in AWAY.items():
                for f, to in ((HOME, a), (a, HOME)):
                    add(kind="DH", job=None, name=f"Van {f} to {to}", pool=pool, fr=f, to=to, s=s, off=s,
                        t=s + R.van_time[a], cost=I.rates[a], relieved=False, line=None)
    D.sort(key=lambda d: (d.s, d.kind, d.name))
    for i, d in enumerate(D):
        d.i = i
    return D


def next_count(R, c, at_home, tie, day, gap, j):
    """Days-in-a-row count after starting duty j, or None if the turn may not start it.
    c, tie, day, gap describe the turn's last tour."""
    if c >= 6:
        if at_home:
            need = max(gap, (R.long6 if c == 6 else R.long7) + R.long_call)
            return 1 if j.s >= tie + need else None
        return 7 if c == 6 and j.day == day + 1 and j.s >= tie + gap else None   # day 7 only to get home
    if j.s < tie + gap:
        return None
    if c == 0:
        return 1
    return c if j.day == day else c + 1 if j.day == day + 1 else 1


# ----------------------------------------------------------------------------------------------------------
# 3. One turn's network, pricing by labels, and full listing of near-optimal weeks
# ----------------------------------------------------------------------------------------------------------
class Network:
    def __init__(self, I, D):
        self.I, self.D, self.R = I, D, I.R
        self.net = {n: self._build(k) for n, k in I.turns.items()}

    def held(self, tie, until):
        return max(0, until - tie - self.R.free_away) * self.I.rates["held"] / 60.0

    def _clear(self, k, tie, home, s):
        """rest from tie to s: if a mark-off starts in it, the turn must be at home and not start before it ends"""
        return all(not (tie <= b and s > a) or (home and tie <= a and s >= b) for a, b in k.off)

    def _build(self, k):
        R, end = self.R, self.I.ck.end
        N = [d for d in self.D if d.pool in k.qual and d.hrs <= k.room
             and all((d.t <= a and d.to == HOME) or d.t < a or d.s >= b for a, b in k.off)]
        pos = {d.i: n for n, d in enumerate(N)}
        start, pred, fin = [], [], []
        for j in N:
            st = None
            if j.fr == k.loc:
                if k.borrowed:
                    st = (1, 0.0) if j.s >= k.ready else None
                else:
                    home = k.loc == HOME
                    c = next_count(R, k.count, home, k.tie, k.day, k.ready - k.tie, j)
                    if c and self._clear(k, k.tie, home, j.s):
                        st = (c, 0.0 if home else self.held(k.tie, j.s))
            start.append(st)
            pr = []
            for i in N:
                if i.s >= j.s:
                    break
                if i.to == j.fr and j.s >= i.t + i.gap and self._clear(k, i.t, i.to == HOME, j.s):
                    step = tuple(next_count(R, c, i.to == HOME, i.t, i.day, i.gap, j) for c in range(8))
                    pr.append((pos[i.i], 0.0 if i.to == HOME else self.held(i.t, j.s), step))
            pred.append(pr)
        for j in N:
            home = j.to == HOME
            bad = any(a >= j.t and not home for a, b in k.off)
            fin.append(None if bad else 0.0 if home else self.held(j.t, end))
        succ = [[] for _ in N]
        for n in range(len(N)):
            for p, h, step in pred[n]:
                succ[p].append((n, h, step))
        return N, start, pred, fin, succ

    def cost(self, k, week):
        """Cost of one turn's week, from scratch."""
        c, tie, loc = k.cost, k.tie, k.loc
        for i in week:
            d = self.D[i]
            if loc != HOME:
                c += self.held(tie, d.s)
            c += d.cost
            tie, loc = d.t, d.to
        return c + (self.held(tie, self.I.ck.end) if loc != HOME else 0.0)

    def price(self, k, pi, keep=8):
        """Cheapest weeks for turn k at job values pi.  Labels (cost, month minutes, count); a label is dropped
        only if another at the same duty is no worse on all three, which is exact here."""
        N, start, pred, fin, _ = self.net[k.n]
        room, lab, out = k.room, [], []
        for n, j in enumerate(N):
            w = j.cost - (pi[j.job] if j.job else 0.0)
            cand = []
            if start[n]:
                cand.append((start[n][1] + w, j.hrs, start[n][0], ()))
            most = room - j.hrs
            for p, h, step in pred[n]:
                h += w
                for L in lab[p]:
                    c = step[L[2]]
                    if c is not None and L[1] <= most:
                        cand.append((L[0] + h, L[1] + j.hrs, c, (p, L)))
            cand.sort()
            good, floor = [], [math.inf] * 9                              # floor[c]: fewest minutes kept with count <= c
            for a in cand:
                if a[1] < floor[a[2]]:
                    good.append(a)
                    for c in range(a[2], 9):
                        if a[1] < floor[c]: floor[c] = a[1]
            lab.append(good)
            if good and fin[n] is not None:
                out.append((good[0][0] + fin[n], n, good[0]))
        out.sort(key=lambda a: a[0])
        res = []
        for rc, n, L in out[:keep]:
            wk, q = [], (n, L)
            while q:
                wk.append(N[q[0]].i)
                q = q[1][3]
            res.append((rc + k.cost, tuple(reversed(wk))))
        return res

    def list_all(self, k, pi, mu, gap, limit):
        """Every legal week of turn k with reduced cost <= gap.  None if there are more than limit."""
        N, start, _, fin, succ = self.net[k.n]
        m = len(N)
        w = [j.cost - (pi[j.job] if j.job else 0.0) for j in N]
        togo = [math.inf] * m                                             # cheapest finish, ignoring day count and hours
        for n in range(m - 1, -1, -1):
            togo[n] = min([fin[n] if fin[n] is not None else math.inf] + [h + w[q] + togo[q] for q, h, _ in succ[n]])
        out = []

        def go(n, c, hrs, cnt, wk):
            if fin[n] is not None and c + fin[n] <= gap and any(self.D[i].job for i in wk):  # deadheads alone are not a week's work
                out.append(tuple(wk))
                if len(out) > limit:
                    raise OverflowError
            for q, h, step in succ[n]:
                c2 = c + h + w[q]
                if c2 + togo[q] > gap or hrs + N[q].hrs > k.room:
                    continue
                s = step[cnt]
                if s is not None:
                    wk.append(N[q].i)
                    go(q, c2, hrs + N[q].hrs, s, wk)
                    wk.pop()
        try:
            for n in range(m):
                if start[n]:
                    c = k.cost - mu + start[n][1] + w[n]
                    if c + togo[n] <= gap:
                        go(n, c, N[n].hrs, start[n][0], [N[n].i])
        except OverflowError:
            return None
        return out


# ----------------------------------------------------------------------------------------------------------
# 4. Master problem and the exact search
# ----------------------------------------------------------------------------------------------------------
LEAF_SECONDS = 600   # most time for one MIP; if it runs out the search branches instead, so the proof still stands
BIG = 30000.0     # price of an uncovered row in the LP; raised to 1,000,000 if the LP ever wants to pay it


class Solver:
    """Column generation at each node.  Branch on how many crews first.  Then list every week with reduced cost within a
    gap of the node's LP and let the MIP pick; only if that does not settle it, branch on an annulment or on who does a job."""

    def __init__(self, I, log=print):
        self.I, self.log, self.R = I, log, I.R
        self.D = build_duties(I)
        self.N = Network(I, self.D)
        self.jobs = [d.job for d in self.D if d.job]
        self.row = {j: r for r, j in enumerate(self.jobs)}
        self.ks = list(I.turns)
        self.krow = {k: len(self.jobs) + r for r, k in enumerate(self.ks)}
        self.ann = {("T", x.line): x.annul for x in I.trains if x.annul is not None}
        self.bor = [k for k in self.ks if I.turns[k].borrowed]
        self.cols, self.seen, self.big = [], set(), BIG
        self.stats = dict(lps=0, nodes=0, leaves=0)

    def add(self, k, wk):
        if (k, wk) in self.seen:
            return 0
        self.seen.add((k, wk))
        self.cols.append((k, wk, self.N.cost(self.I.turns[k], wk)))
        return 1

    def _matrix(self, cols, node, art):
        r, c, v, cost, lo, hi = [], [], [], [], [], []
        nr = len(self.jobs) + len(self.ks)                                # last row counts borrowed crews
        for n, (k, wk, cc) in enumerate(cols):
            rows = [self.row[self.D[i].job] for i in wk if self.D[i].job] + [self.krow[k]]
            if self.I.turns[k].borrowed:
                rows.append(nr)
            r += rows; c += [n] * len(rows); v += [1.0] * len(rows)
            cost.append(cc); lo.append(0.0); hi.append(1.0)
        n, meta = len(cols), []
        for j, a in self.ann.items():
            for q in (j, ("R", j[1])):                                    # an annulled train needs no relief either
                if q in self.row: r.append(self.row[q]); c.append(n); v.append(1.0)
            cost.append(a); n += 1
            b = node["ann"].get(j); lo.append(float(b or 0)); hi.append(1.0 if b is None else float(b))
            meta.append(("annul", j))
        for k in self.bor:
            r.append(self.krow[k]); c.append(n); v.append(1.0); cost.append(0.0); n += 1
            lo.append(0.0); hi.append(1.0)
            meta.append(("idle", k))
        if art:
            for q in range(nr + 1):
                r.append(q); c.append(n); v.append(1.0); cost.append(self.big); n += 1
                lo.append(0.0); hi.append(np.inf); meta.append(("art", q))
        return csc_matrix((v, (r, c)), shape=(nr + 1, n)), np.array(cost), np.array(lo), np.array(hi), meta

    def _may(self, node, k, wk):
        return not node["who"] or all(k in node["who"].get(self.D[i].job, (k,)) for i in wk)

    def _values(self, node, k, pi):
        """Job values for turn k, with jobs the branching gave to somebody else priced out."""
        ban = [j for j, ks in node["who"].items() if k not in ks]
        return {**pi, **{j: -1e7 for j in ban}} if ban else pi

    def lp(self, node, cutoff=math.inf):
        """LP optimum over ALL legal weeks at this node.  Returns None once the node is proved >= cutoff."""
        T, best, use = self.I.turns, -math.inf, self.ks
        live = [q for q in self.cols if self._may(node, q[0], q[1])]
        while True:
            A, c, lo, hi, meta = self._matrix(live, node, True)
            res = linprog(c, A_ub=vstack([A[-1], -A[-1]]), b_ub=[node["K"][1], -node["K"][0]], A_eq=A[:-1],
                          b_eq=np.ones(A.shape[0] - 1), bounds=np.column_stack([lo, hi]), method="highs-ds")
            self.stats["lps"] += 1
            if res.status != 0:
                raise RuntimeError(res.message)
            y = res.eqlin.marginals
            pb = res.ineqlin.marginals[0] - res.ineqlin.marginals[1]
            pi = {j: y[r] for j, r in self.row.items()}
            mu = {k: y[self.krow[k]] + (pb if T[k].borrowed else 0.0) for k in self.ks}
            new, bound = 0, res.fun
            for k in use:
                got = self.N.price(T[k], self._values(node, k, pi))
                if got and got[0][0] - mu[k] < -1e-6:
                    bound += got[0][0] - mu[k]
                    for rc, wk in got:
                        if rc - mu[k] < -1e-6:
                            self.add(k, wk); live.append((k, wk, self.N.cost(T[k], wk))); new += 1
            best = max(best, bound)
            if best >= cutoff - 1e-6:
                return None
            if not new:
                break
        n = A.shape[1] - len(meta)
        x = res.x
        out = Obj(z=res.fun, pi=pi, mu=mu, ann={}, use={}, art=0.0, part=defaultdict(float),
                  weeks=[(x[q], live[q][0], live[q][1]) for q in range(n) if x[q] > 1e-9])
        for q in range(n):                                                # how much of each job each turn does
            if x[q] > 1e-9:
                for i in live[q][1]:
                    if self.D[i].job: out.part[self.D[i].job, live[q][0]] += x[q]
        for q, (kind, key) in enumerate(meta):
            if kind == "annul": out.ann[key] = x[n + q]
            elif kind == "idle": out.use[key] = 1.0 - x[n + q]
            else: out.art += x[n + q]
        if out.art > 1e-6:                                                # an uncovered train: is it real?
            if self.big < 1e6:
                self.big = 1e6
                again = self.lp(node, cutoff)
                self.big = BIG
                return again
            return None                                                   # no legal plan below this node
        return out

    def near(self, node, L, gap, limit=60000):
        """Every legal week whose reduced cost at this node is within gap: no plan that costs less than
        L.z + gap can use any other week."""
        cols = []
        for k in self.ks:
            g = self.N.list_all(self.I.turns[k], self._values(node, k, L.pi), L.mu[k], gap, limit)
            if g is None: return None
            cols += [(k, wk, self.N.cost(self.I.turns[k], wk)) for wk in g]
        return cols if len(cols) <= limit else None

    def leaf(self, node, L, ub, most=6400.0):
        """Widen the gap until the MIP answer lies inside it (then nothing at this node is cheaper), or until the
        gap reaches ub (nothing here beats what we have), or most.  Returns (plan or None, proved bound)."""
        gap, done, best = 100.0, L.z, None
        while True:
            gap = min(gap, ub - L.z + 1e-4)
            cols = self.near(node, L, gap)
            if cols is None: return best, done
            s = self.mip(cols, node, seconds=LEAF_SECONDS)
            self.log(f"      {len(cols)} weeks within ${gap:,.2f} of the bound: " + (f"plan ${s.z:,.2f}" if s and s.plan else "no plan")
                     + ("" if s is None or s.proved else " (time limit)"))
            done = L.z + gap
            if s and not s.proved:                                        # only what the MIP has proved counts as a bound
                done = min(done, max(L.z, s.low))
                if s.z < ub - 0.005:
                    s.lp, s.listed, s.gap, s.L, s.node = L.z, len(cols), gap, L, node
                    best = s
                return best, done
            if s and s.z < ub - 0.005:
                s.lp, s.listed, s.gap, s.L, s.node = L.z, len(cols), gap, L, node
                best, ub = s, s.z
            if done >= ub - 0.005:
                if best: best.listed, best.gap = len(cols), gap           # the list that closes the proof
                return best, ub
            if gap >= most: return best, done
            gap *= 2

    def dive(self, node, L, ub):
        """A quick good plan: keep fixing the weeks the LP likes best, re-solving as it goes."""
        while True:
            todo = sorted((a for a in L.weeks if a[0] < 1 - 1e-6), key=lambda a: (-a[0], a[1], a[2]))
            if not todo:
                s = self.mip([q for q in self.cols if self._may(node, q[0], q[1]) and any(self.D[i].job for i in q[1])], node, seconds=20)
                if s: s.lp, s.listed, s.gap, s.L, s.node = L.z, 0, 0.0, L, node
                return s
            who = dict(node["who"])
            for v, k, wk in [a for a in L.weeks if a[0] >= 1 - 1e-6] + ([a for a in todo if a[0] > 0.8] or todo[:1]):
                who.update({self.D[i].job: frozenset([k]) for i in wk if self.D[i].job and k in who.get(self.D[i].job, (k,))})
            node = dict(node, who=who)
            L = self.lp(node, ub)
            if L is None: return None

    def mip(self, cols, node, score=None, zmax=None, seconds=None):
        """Pick one week per turn.  With score: best total score among plans costing no more than zmax.
        .proved is False if the time limit stopped it; .low is then the solver's own lower bound."""
        A, c, lo, hi, meta = self._matrix(cols, node, False)
        one = np.ones(A.shape[0]); l1, h1 = one.copy(), one.copy()
        l1[-1], h1[-1] = node["K"]
        cons, obj = [LinearConstraint(A, l1, h1)], c
        if score is not None:
            obj = np.concatenate([score, np.zeros(len(c) - len(cols))])
            cons.append(LinearConstraint(csc_matrix(c), -np.inf, zmax))
        r = milp(obj, constraints=cons, integrality=np.ones(len(c)), bounds=Bounds(lo, hi), options=dict(mip_rel_gap=0.0, **({} if seconds is None else dict(time_limit=float(seconds)))))
        if r.status not in (0, 1, 2):
            raise RuntimeError(r.message)
        if r.x is None:
            return None if r.status == 2 or score is not None or seconds == 20 else Obj(z=math.inf, plan=None, ann=[], proved=False, low=r.mip_dual_bound or -math.inf)
        on = np.flatnonzero(r.x > 0.5)
        plan = {cols[n][0]: cols[n][1] for n in on if n < len(cols)}
        ann = [meta[n - len(cols)][1] for n in on if n >= len(cols) and meta[n - len(cols)][0] == "annul"]
        return Obj(z=float(c[on].sum()), plan=plan, ann=ann, score=float(r.fun) if score is not None else None,
                   proved=r.status == 0, low=float(r.mip_dual_bound) if score is None else None)

    def solve(self, kmin=0, kmax=None, ub=math.inf, limit=None):
        """Cheapest plan with between kmin and kmax borrowed crews.  best.bound is the proved lower bound."""
        t0, tick = time.time(), itertools.count()
        kmax = len(self.bor) if kmax is None else kmax
        heap, best, tree = [(0.0, next(tick), dict(K=(kmin, kmax), ann={}, who={}), "root")], None, []
        dived = -99
        while heap:
            low = heap[0][0]
            if limit and time.time() - t0 > limit: break
            lb, _, node, label = heapq.heappop(heap)
            if lb >= ub - 0.005:
                tree.append((label, lb, "bound")); continue
            L = self.lp(node, ub)
            self.stats["nodes"] += 1
            if L is None or L.z >= ub - 0.005:
                tree.append((label, None if L is None else L.z, "cut off")); continue
            frac = lambda v: abs(v - round(v)) > 1e-6
            K = sum(L.use.values())
            self.log(f"   {label}: LP ${L.z:,.2f}, crews {K:.2f}, annulled {sum(L.ann.values()):.2f}, {time.time() - t0:.0f}s"
                     + (f"  [best ${ub:,.2f}, bound ${max(low, lb):,.2f}]" if best else ""))
            tree.append((label, L.z, "LP"))
            kids, floor = [], L.z
            fa = [(abs(v - 0.5), j) for j, v in L.ann.items() if frac(v)]
            if frac(K):
                a = math.floor(K)
                kids = [(dict(node, K=(a + 1, node["K"][1])), f"crews>={a + 1}"), (dict(node, K=(node["K"][0], a)), f"crews<={a}")]
            else:
                s, floor = self.leaf(node, L, ub)
                if s and s.z < ub - 0.005:
                    ub, best = s.z, s
                    self.log(f"      best so far ${s.z:,.2f}")
                if floor < ub - 0.005 and fa:                             # not settled: branch on an annulment
                    j = min(fa)[1]
                    nm = next(x.name for x in self.I.trains if x.line == j[1])
                    kids = [(dict(node, ann={**node["ann"], j: b}), f"{nm} {'annulled' if b else 'runs'}") for b in (1, 0)]
                elif floor < ub - 0.005:                                  # or on who does a job
                    part = [(abs(v - 0.5), j, k) for (j, k), v in L.part.items() if 1e-6 < v < 1 - 1e-6]
                    if part:
                        _, j, k = min(part)
                        nm = next(x.name for x in self.I.trains if x.line == j[1]) + (" relief" if j[0] == "R" else "")
                        rest = frozenset(node["who"].get(j, self.ks)) - {k}
                        kids = [(dict(node, who={**node["who"], j: w}), f"{k} {'on' if len(w) == 1 else 'not on'} {nm}") for w in (frozenset([k]), rest)]
            if kids and not frac(K) and self.stats["nodes"] - dived >= 12:     # now and then, look for a good plan
                s, dived = self.dive(node, L, ub), self.stats["nodes"]
                if s and s.z < ub - 0.005:
                    ub, best = s.z, s
                    self.log(f"      dive: best so far ${s.z:,.2f}")
            for nd, nm in kids:
                heapq.heappush(heap, (max(floor, lb), next(tick), nd, nm if label == "root" else label + ", " + nm))
        if best:
            best.tree, best.seconds = tree, time.time() - t0
            best.bound = min([best.z] + [h[0] for h in heap])             # equals best.z when the search is finished
            best.root = next(z for l, z, w in tree if l == "root")
        return best

    # ---- second pass: among the cheapest plans, take the one least likely to come apart -------------------
    def steadiest(self, s, late, slack=0.0):
        """Same cost (plus slack), fewest expected broken connections, and preferring weeks that also pass the
        stricter readings of the rules (2 h call after the 48 h rest; a tour over month end counted whole)."""
        cols = self.near(s.node, s.L, s.z - s.L.z + slack + 1e-4, 40000)
        if cols is None and slack:                                        # the list for the extra money is too long: use the shorter one
            cols = self.near(s.node, s.L, s.z - s.L.z + 1e-4, 40000)
        if cols is None or s.bound < s.z - 0.005:                         # too many to list, or search stopped early
            s.ties = 0
            return s
        score = np.array([self.fragility(self.I.turns[k], wk, late) for k, wk, _ in cols])
        q = self.mip(cols, s.node, score, s.z + slack + 1e-6, seconds=LEAF_SECONDS)
        if q is None: s.ties = 0; return s
        if q.ann != s.ann: self.log("   note: tie-break changed the annulments")
        q.lp, q.listed, q.gap, q.L, q.node, q.tree, q.seconds, q.root, q.bound, q.ties = s.lp, s.listed, s.gap, s.L, s.node, s.tree, s.seconds, s.root, s.bound, len(cols)
        return q

    def fragility(self, k, wk, late, strict=20.0):
        """Expected number of places this week comes apart: the next job starts before the turn is legal again, or
        the month runs past 276 h.  Plus a penalty for each place a stricter reading of a rule would fail."""
        R, I, tot = self.R, self.I, 0.0
        for a, b in zip(wk, wk[1:]):
            i, j = self.D[a], self.D[b]
            if i.kind != "DH" and not i.relieved:                         # 2.5: the history is in 5-minute steps
                m, sd = lateness(late, i.pool, i.run)
                tot += norm.sf((j.s - i.t - i.gap + 2.5 - m) / sd)
        oct_ = [self.D[i] for i in wk if self.D[i].t <= I.ck.month_end]
        ms = [lateness(late, d.pool, d.off - d.s) for d in oct_ if d.kind == "TRAIN" and not d.relieved]
        left = k.room - sum(self.D[i].hrs for i in wk)
        if ms:
            tot += norm.sf((left + 2.5 - sum(m for m, _ in ms)) / math.sqrt(sum(v * v for _, v in ms)))
        for r in week_rows(I, self.D, k, wk):
            if r.long and r.rest < r.long + 120: tot += strict
        if sum(self.D[i].t - self.D[i].s for i in wk if self.D[i].s < I.ck.month_end) > k.room: tot += strict
        return tot


def week_rows(I, D, k, wk):
    """The turn's week in order, with rest, day count and held-away worked out."""
    R, ck, rows = I.R, I.ck, []
    tie, loc, day, cnt, gap = k.tie, k.loc, k.day, k.count, (k.ready - k.tie if k.tie is not None else None)
    for i in wk:
        d = D[i]
        r = Obj(d=d, rest=None if tie is None else d.s - tie, need=gap, long=0, held=0, count=1)
        if tie is not None:
            r.count = next_count(R, cnt, loc == HOME, tie, day, gap, d)
            if cnt >= 6 and loc == HOME: r.long = R.long6 if cnt == 6 else R.long7
            if loc != HOME: r.held = max(0, d.s - tie - R.free_away)
        rows.append(r)
        tie, loc, day, cnt, gap = d.t, d.to, d.day, r.count, d.gap
    rows[-1].tail = max(0, ck.end - tie - R.free_away) if loc != HOME else 0
    return rows


# ----------------------------------------------------------------------------------------------------------
# 5. Late trains: what the history says, and a week-long replay of a plan with trains running late
# ----------------------------------------------------------------------------------------------------------
def fit_history(folder):
    """Minutes over plan for the first crew, outage weeks only.  A crew relieved at 12 h is a train that ran AT
    LEAST that long (censored), so the fit is by maximum likelihood with those records censored.
    Average lateness = mean + slope x (planned hours - 10); longer trains run later still."""
    rows = []
    with open(os.path.join(folder, FILES["history"]), encoding="utf-8-sig") as f:
        for r in csv.DictReader(l for l in f if not l.startswith("#")):
            p, a = _hm(r["planned_on_duty"]), _hm(r["actual_on_duty"])
            stage = next((n + 1 for n, (x, y) in enumerate(OUTAGE_WEEKS) if x <= r["date"] <= y), 0)
            rows.append((r["pool"], stage, p, a, r["recrew"].strip()))
    out = {}

    def fit(sel):
        d = np.array([(720 - p if c else a - p) for _, _, p, a, c in sel], float)
        cen = np.array([bool(c) for *_, c in sel])
        p = np.array([q for _, _, q, _, _ in sel], float)
        mu = lambda th: th[0] + th[2] * (p - 600)
        f = lambda th: -(norm.logpdf(d[~cen], mu(th)[~cen], math.exp(th[1])).sum() + norm.logsf(d[cen], mu(th)[cen], math.exp(th[1])).sum())
        r = minimize(f, [10.0, 3.5, 0.0], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-7, maxiter=9000))
        a, sd, b = float(r.x[0]), float(math.exp(r.x[1])), float(r.x[2])
        late = norm.sf((720 - p - a - b * (p - 600)) / sd)
        return dict(n=len(sel), mean=a, sd=sd, slope=60 * b, fitted12=float(late[p <= 720].sum()), over12=int(sum(c == "U" for *_, c in sel)),
                    planned_relief=int(sum(c == "P" for *_, c in sel)))
    for pool in AWAY:
        out[pool] = fit([r for r in rows if r[0] == pool and r[1]])
        out[pool + " normal"] = fit([r for r in rows if r[0] == pool and not r[1]])
        for g in range(1, len(OUTAGE_WEEKS) + 1):
            out[f"{pool} stage {g}"] = fit([r for r in rows if r[0] == pool and r[1] == g])
    return out


def lateness(late, pool, planned):
    """(average minutes over plan, standard deviation) for a first crew planned this many minutes on duty"""
    a, b, sd = late[pool]
    return a + b / 60 * (planned - 600), sd


def replay(I, D, plan, annulled, spares, late, weeks=1000, seed=26117):
    """Run the plan 'weeks' times with random lateness and a simple dispatcher.

    Dispatcher, in order: (1) the planned turn if it is legal; (2) swap the rest of the week with another turn at
    the same terminal that is legal now; (3) a legal turn with nothing else to do, or whose next job still fits;
    (4) hold the train up to 4 h for its own turn; (5) take any legal turn and leave that turn's next job open;
    (6) hold the train until somebody at the terminal is legal.  A train that passes 12 h is relieved from Billings
    the way CP-14 section 3 describes.  Nobody deadheads off plan, nothing more is annulled, no extra board."""
    R, ck, rng = replace(I.R, long_call=0), I.ck, np.random.default_rng(seed)     # every plan judged by the same rules
    trains = {x.line: x for x in I.trains}
    by_job = {d.job: d for d in D if d.job}
    gone = {a[1] for a in annulled}
    res = []
    for w in range(weeks):
        z = {x.line: rng.standard_normal() for x in I.trains}             # same draw for every plan compared
        dur = {}
        for x in I.trains:
            p = x.off - x.s
            m, sd = lateness(late, x.pool, p)
            dur[x.line] = max(0.6 * p, 5 * round((p + m + sd * z[x.line]) / 5))
        st = {}
        for n in list(plan) + list(spares):
            k = I.turns[n]
            st[n] = Obj(k=k, loc=k.loc, tie=k.tie, day=k.day, cnt=k.count, gap=None if k.tie is None else k.ready - k.tie,
                        ready=k.ready, used=0, q=[Obj(**D[i].__dict__) for i in plan.get(n, ())])
        for n, s in st.items():
            for d in s.q: d.own = n
        ev, tick = [], itertools.count()
        for s in st.values():
            for d in s.q: heapq.heappush(ev, (d.s, next(tick), d, d.s))
        out = Obj(over12=0, nobody=0, held=0, held_h=0.0, first=None, stuck=0)

        def legal(n, d, t):
            """may turn n go on duty for d at time t"""
            s = st[n]
            if d.pool not in s.k.qual or s.loc != d.fr or t < s.ready: return False
            length = d.t - d.s
            if s.used + max(0, min(t + length, ck.month_end) - t) > s.k.room: return False
            own = s.q and s.q[0] is d                                     # planned jobs already respect the mark-offs
            for a, b in s.k.off:                                          # off plan: home in time, or a day in hand to get home
                if not (t >= b or (t + length <= a and d.to == HOME) or t + length <= a - (0 if own else 1440)): return False
            if s.tie is None: return True
            j = Obj(s=t, day=ck.day(t))
            return next_count(R, s.cnt, s.loc == HOME, s.tie, s.day, s.gap, j) is not None

        def fits(n, d, t):
            q = st[n].q
            return not q or (q[0].fr == d.to and q[0].s >= t + (d.t - d.s) + d.gap)

        def book(n, d, t, tie, off_gap):
            s = st[n]
            j = Obj(s=t, day=ck.day(t))
            s.cnt = 1 if s.tie is None else next_count(R, s.cnt, s.loc == HOME, s.tie, s.day, s.gap, j)
            s.used += max(0, min(tie, ck.month_end) - t)
            s.day, s.tie, s.loc = j.day, tie, d.to
            s.gap = R.rest + R.call + off_gap
            s.ready = tie + s.gap
            while s.q and s.q[0].fr != s.loc:                             # jobs this turn can no longer reach
                s.q.pop(0).own = None

        def note(t):
            if out.first is None: out.first = ck.day(min(t, ck.end - 1))

        while ev:
            t, _, d, due = heapq.heappop(ev)
            o = d.own
            if o and (not st[o].q or st[o].q[0] is not d): o = None
            who = o if o and legal(o, d, t) else None
            if d.kind == "DH":
                if who is None:
                    if o:                                                 # next van the turn is legal for
                        later = t + 360
                        if later < ck.end: heapq.heappush(ev, (later, next(tick), d, due))
                    continue
                st[who].q.pop(0)
                book(who, d, t, t + d.t - d.s, 0)
                continue
            here = [n for n in st if n != o and legal(n, d, t)]
            if who is None and o and st[o].loc == d.fr and d.kind != "EXTRA":
                sw = [n for n in here if not st[n].q or (st[n].q[0].fr == d.fr and st[n].q[0].s >= st[o].ready
                                                          and all(e.pool in st[o].k.qual for e in st[n].q))]
                sw = [n for n in sw if all(e.pool in st[n].k.qual for e in st[o].q)]
                if sw:
                    n = min(sw, key=lambda n: (st[n].q[0].s if st[n].q else 1e9, n))
                    st[o].q, st[n].q = st[n].q, st[o].q
                    for m in (o, n):
                        for e in st[m].q: e.own = m
                    o = who = n
            if who is None:
                free = [n for n in here if fits(n, d, t)]
                if free:
                    who = min(free, key=lambda n: (bool(st[n].q), st[n].ready, n))
            if who is None and o and st[o].loc == d.fr and st[o].ready - t <= 240 and st[o].ready > t:
                heapq.heappush(ev, (st[o].ready, next(tick), d, due)); continue
            if who is None and here:
                who = max(here, key=lambda n: (st[n].q[0].s, n))
            if who is None:
                if d.kind == "EXTRA" and t == due: out.nobody += 1; note(t)
                if t - due < 1440: heapq.heappush(ev, (t + 60, next(tick), d, due))
                else: out.stuck += 1; note(due)
                continue
            if o and who != o and st[o].q and st[o].q[0] is d: st[o].q.pop(0)
            elif who == o: st[o].q.pop(0)
            if d.kind == "TRAIN" and t - due >= 60 or d.kind == "EXTRA" and t > due:
                out.held += 1; note(due)
            if d.kind in ("TRAIN", "EXTRA") and t > due: out.held_h += (t - due) / 60
            x = trains[d.line]
            if d.kind == "TRAIN":
                if dur[d.line] > R.duty_max or d.relieved:
                    up = t + R.duty_max
                    book(who, d, t, up + R.van_after, R.van_after)
                    if not d.relieved:
                        out.over12 += 1
                        tail = t + dur[d.line] + R.relief_tail
                        e = Obj(kind="EXTRA", line=d.line, pool=d.pool, fr=HOME, to=d.to, s=up - R.relief_lead, t=tail,
                                gap=R.rest + R.call, job=None, own=None)
                        heapq.heappush(ev, (e.s, next(tick), e, e.s))
                else:
                    van = x.t - x.off
                    tie = t + dur[d.line] + van
                    book(who, d, t, tie, max(0, tie - t - R.duty_max))
            elif d.kind == "RELIEF":
                tie = max(t + R.relief_lead, x.s + dur[d.line] + (x.t - x.off)) + R.relief_tail
                book(who, d, t, tie, max(0, tie - t - R.duty_max))
            else:
                book(who, d, t, t + d.t - d.s, 0)
        res.append(out)
    f = lambda a: float(np.mean([getattr(r, a) for r in res]))
    days = Counter(r.first for r in res if r.first is not None)
    q = lambda a, p: float(np.percentile([getattr(r, a) for r in res], p))
    return dict(over12=f("over12"), over12_lo=q("over12", 10), over12_hi=q("over12", 90), nobody=f("nobody"), held=f("held"), held_h=f("held_h"), stuck=f("stuck"),
                clean=float(np.mean([r.held == 0 and r.stuck == 0 for r in res])),
                le2=float(np.mean([r.held + r.stuck <= 2 for r in res])),
                first_by={g: sum(v for a, v in days.items() if a <= g) / weeks for g in range(7)}, weeks=weeks)


# ----------------------------------------------------------------------------------------------------------
# 6. Workbook
# ----------------------------------------------------------------------------------------------------------
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L_

FACE = "Calibri"
HEAD, BAND = PatternFill("solid", fgColor="1F3A5F"), PatternFill("solid", fgColor="EEF2F7")
COL = dict(East=PatternFill("solid", fgColor="DCE8F5"), South=PatternFill("solid", fgColor="E6F0DC"),
           RELIEF=PatternFill("solid", fgColor="F9DDB8"), DH=PatternFill("solid", fgColor="E3E3E3"),
           OFF=PatternFill("solid", fgColor="F3D3D3"), BAD=PatternFill("solid", fgColor="F4B6B6"))
THIN = Border(bottom=Side(style="thin", color="D0D5DC"))
WHEN, HM, USD = "ddd mm/dd hh:mm", "[h]:mm", '"$"#,##0.00'


def put_table(ws, r0, heads, rows, fmts=None, widths=None, wrap=(), mid=()):
    for c, h in enumerate(heads, 1):
        x = ws.cell(r0, c, h)
        x.font, x.fill = Font(name=FACE, bold=True, color="FFFFFF"), HEAD
        num = bool(fmts) and c in fmts and fmts[c] != WHEN
        x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center" if c in mid else "right" if num else None, indent=0 if c in mid or num or c == 1 else 1)
    for r, row in enumerate(rows, r0 + 1):
        for c, v in enumerate(row, 1):
            x = ws.cell(r, c, v)
            x.border = THIN
            x.alignment = Alignment(vertical="top", wrap_text=c in wrap, horizontal="center" if c in mid else None,
                                    indent=1 if isinstance(v, str) and c > 1 and c not in mid and not v.startswith("=") else 0)
            if fmts and c in fmts and v is not None: x.number_format = fmts[c]
    for c, w in (widths or {}).items(): ws.column_dimensions[L_(c)].width = w
    return r0 + len(rows)


def page(ws, title, sub=None, freeze=None, repeat=None, land=True):
    ws["A1"] = title; ws["A1"].font = Font(name=FACE, bold=True, size=14, color="1F3A5F")
    if sub: ws["A2"] = sub; ws["A2"].font = Font(name=FACE, italic=True, color="555555")
    if freeze: ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape" if land else "portrait"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    if repeat: ws.print_title_rows = repeat
    ws.sheet_view.showGridLines = False


WHAT = {"TRAIN": "Train", "RELIEF": "Relief", "DH": "Deadhead"}
WEEK_HEADS = ["Turn", "Order", "Job", "Train or van", "From", "To", "Call no earlier than", "Call no later than", "On duty",
              "Off train", "Tie-up", "On duty, h:mm", "Limbo, h:mm", "Other service, h:mm", "Day in a row",
              "Rest before, h:mm", "Rest needed incl. 2 h call", "Spare, h:mm", "Held-away hours paid", "Held-away pay", "Note"]


def week_table(I, D, plan):
    R, ck, rows = I.R, I.ck, []
    nv = lambda m: ck.local(m).replace(tzinfo=None)
    order = sorted(plan, key=lambda n: (I.turns[n].borrowed, n))
    for n in order:
        k = I.turns[n]
        wr = week_rows(I, D, k, plan[n])
        for q, r in enumerate(wr, 1):
            d = r.d
            note = []
            if d.relieved: note.append(f"Hours up at {nv(d.off):%a %H:%M}; relieved, van to {d.to}")
            if d.kind == "RELIEF": note.append("Relief: drives out from Billings and brings the train in")
            if r.rest is None: note.append(f"Available from {nv(k.ready):%a %H:%M}")
            if r.long: note.append(f"{r.long // 60} h at home after day {6 if r.long == R.long6 else 7} in a row")
            if r.count == 7: note.append("7th day in a row, allowed because day 6 ended away; 72 h at home next")
            if d.excess and not d.relieved: note.append(f"{d.excess} min past 12 h to tie-up, added to rest")
            need = None if r.rest is None else max(r.need, r.long + (R.long_call if r.long else 0))
            # the call may not break the undisturbed rest
            ce = d.s - 180 if r.rest is None else max(d.s - 180, d.s - r.rest + r.need - R.call)
            on = d.off - d.s if d.kind != "DH" else 0
            row = [n, q, "Train, relieved" if d.relieved else WHAT[d.kind], d.name, d.fr, d.to, nv(ce), nv(d.s - R.call), nv(d.s),
                   nv(d.off) if d.kind != "DH" else None, nv(d.t), on / 1440, (d.t - d.off) / 1440 if d.kind != "DH" else 0,
                   (d.t - d.s) / 1440 if d.kind == "DH" else 0, r.count, None if r.rest is None else r.rest / 1440,
                   None if need is None else need / 1440, None if need is None else (r.rest - need) / 1440,
                   r.held / 60, None, "; ".join(note)]
            rows.append((row, d, k))
        if wr[-1].tail:
            rows.append(([n, len(wr) + 1, "Held away", "to the end of the plan week", wr[-1].d.to, None, None, None, None, None, None,
                          0, 0, 0, None, None, None, None, wr[-1].tail / 60, None, "Still away at midnight Sunday"], None, k))
        elif not wr[-1].long and wr[-1].count >= 6:
            rows[-1][0][-1] = "; ".join(x for x in (rows[-1][0][-1], "Needs %d h at Billings before the next start" % (48 if wr[-1].count == 6 else 72)
                                        if wr[-1].d.to == HOME else "6 days in a row, away: may work home next day only") if x)
    return rows


def write_weeks(wb, name, I, D, sol, title, rate_ref):
    ws = wb.create_sheet(name)
    page(ws, title, "Each turn's week in order. All clock times are local; hours are elapsed, so Sunday's extra hour is counted.", "E5", "4:4")
    rows = week_table(I, D, sol.plan)
    body = []
    for n, (row, d, k) in enumerate(rows, 5):
        row = list(row); row[19] = f"=S{n}*{rate_ref}"
        body.append(row)
    f = {7: WHEN, 8: WHEN, 9: WHEN, 10: WHEN, 11: WHEN, 12: HM, 13: HM, 14: HM, 16: HM, 17: HM, 18: HM, 19: "0.00", 20: USD}
    last = put_table(ws, 4, WEEK_HEADS, body, f, {1: 8, 2: 6, 3: 14, 4: 26, 5: 10, 6: 10, 7: 15, 8: 15, 9: 15, 10: 15, 11: 15, 12: 9, 13: 9,
                     14: 9, 15: 7, 16: 10, 17: 11, 18: 9, 19: 10, 20: 11, 21: 58}, mid=(2, 15))
    prev = None
    for n, (row, d, k) in enumerate(rows, 5):
        if d is not None:
            fill = COL["RELIEF"] if d.kind == "RELIEF" else COL["DH"] if d.kind == "DH" else COL[d.pool]
            for c in (3, 4): ws.cell(n, c).fill = fill
        if prev and prev != row[0]:
            for c in range(1, 22): ws.cell(n, c).border = Border(top=Side(style="medium", color="1F3A5F"), bottom=Side(style="thin", color="D0D5DC"))
        ws.cell(n, 1).font = Font(name=FACE, bold=True)
        prev = row[0]
    ws.auto_filter.ref = f"A4:U{last}"
    return ws, last, rows


def write_trains(wb, name, I, D, sol, title):
    ws = wb.create_sheet(name)
    who = {D[i].job: n for n, wk in sol.plan.items() for i in wk if D[i].job}
    gone = {j[1] for j in sol.ann}
    nv = lambda m: I.ck.local(m).replace(tzinfo=None)
    rel = {d.line: d for d in D if d.kind == "RELIEF"}
    rows = []
    for x in I.trains:
        k = who.get(("T", x.line)); r = None if x.line in gone else rel.get(x.line)
        rows.append([x.line, x.name, x.pool, x.fr, x.to, nv(x.s), nv(x.off), nv(x.t), (x.off - x.s) / 1440,
                     "ANNULLED" if x.line in gone else k, who.get(("R", x.line)), nv(r.s) if r else None, nv(r.t) if r else None,
                     "Annulled: call the customer" if x.line in gone else
                     f"Over 12 h: first crew's hours up {nv(x.s + 720):%a %H:%M}" if r else x.remark or None])
    page(ws, title, "Order of the TrainSim export. Off train and tie-up are the export's planned times.", "C5", "4:4")
    f = {6: WHEN, 7: WHEN, 8: WHEN, 9: HM, 12: WHEN, 13: WHEN}
    last = put_table(ws, 4, ["Line", "Train", "Pool", "From", "To", "On duty", "Off train", "Tie-up", "On duty to off train, h:mm", "Turn",
                             "Relief turn", "Relief on duty", "Relief tie-up", "Note"], rows, f,
                     {1: 6, 2: 16, 3: 8, 4: 10, 5: 10, 6: 16, 7: 16, 8: 16, 9: 12, 10: 11, 11: 9, 12: 16, 13: 16, 14: 48}, mid=(1, 9, 10, 11))
    for n, r in enumerate(rows, 5):
        ws.cell(n, 10).font = Font(name=FACE, bold=True); ws.cell(n, 3).fill = COL[r[2]]
        if r[10]: ws.cell(n, 11).fill = COL["RELIEF"]; ws.cell(n, 11).font = Font(name=FACE, bold=True)
        if r[9] == "ANNULLED": ws.cell(n, 10).fill = COL["BAD"]
    ws.auto_filter.ref = f"A4:N{last}"
    return ws


def cost_lines(I, D, sol):
    c = Counter()
    for n, wk in sol.plan.items():
        k = I.turns[n]
        if k.borrowed: c["crew", k.pool] += 1
        for r in week_rows(I, D, k, wk):
            c["held"] += r.held
            if r.d.kind == "DH": c["dh", r.d.pool] += 1
            if r.d.kind == "RELIEF": c["relief"] += 1
            last = r
        c["held"] += last.tail
    out = [(f"Borrowed crews, {p}", "crew, whole week", c["crew", p], I.rates[p]) for p in ("Mandan", "Casper")]
    out += [(f"Deadheads by van, Billings-{AWAY[p]}", "crew per trip", c["dh", p], I.rates[AWAY[p]]) for p in AWAY]
    out += [("Held away past 16 h", "crew-hour", c["held"] / 60, I.rates["held"]), ("Relief crews, planned", "each", c["relief"], I.rates["relief"])]
    nm = {("T", x.line): x for x in I.trains}
    for s, a in sorted(I.rates["annul"].items()):
        q = sum(nm[j].name.startswith(s) for j in sol.ann)
        out.append((f"Annulled trains, {s}", "train", q, a))
    return out


def workbook(path, I, D, sol, alt, approved, late, sims, res):
    R, ck = I.R, I.ck
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    S0 = wb.create_sheet("Summary")
    write_trains(wb, "Trains", I, D, sol, "Who is on every train")
    W, wl, rows = write_weeks(wb, "Turn weeks", I, D, sol, "Each turn's week in order", "Costs!$D$9")

    # ---- week at a glance
    ws = wb.create_sheet("Week at a glance")
    page(ws, "Week at a glance", "Job shown on the day the turn goes on duty. Blue = East train, green = South train, orange = relief, gray = deadhead, pink = marked off.", "B5", "4:4")
    heads = ["Turn"] + [f"{ck.w0 + timedelta(days=g):%a %m/%d}" for g in range(7)] + ["Starts"]
    body, fills = [], {}
    for n in sorted(sol.plan, key=lambda n: (I.turns[n].borrowed, n)):
        cells = defaultdict(list)
        for i in sol.plan[n]:
            d = D[i]; t = ck.local(d.s)
            tag = f"{t:%H:%M} {d.name}" + (" (relief)" if d.kind == "RELIEF" else " (relieved)" if d.relieved else "")
            cells[d.day].append(tag); fills[len(body) + 5, d.day + 2] = COL["RELIEF"] if d.kind == "RELIEF" else COL["DH"] if d.kind == "DH" else COL[d.pool]
        for a, b in I.turns[n].show:
            for g in range(7):
                s, e = ck.m(ck.w0 + timedelta(days=g)), ck.m(ck.w0 + timedelta(days=g + 1))
                if a < e and b > s and not cells[g]: cells[g].append("marked off"); fills[len(body) + 5, g + 2] = COL["OFF"]
        body.append([n] + ["\n".join(cells[g]) or None for g in range(7)] + [len(sol.plan[n])])
    put_table(ws, 4, heads, body, None, {1: 8, **{c: 27 for c in range(2, 9)}, 9: 8}, wrap=range(2, 9))
    for (r, c), f in fills.items(): ws.cell(r, c).fill = f

    # ---- hours
    ws = wb.create_sheet("Hours")
    page(ws, "Hours by employee", f"{ck.month_name} total = on duty + limbo + other service, limit 276:00. Tours that cross midnight {ck.local(ck.month_end) - timedelta(days=1):%b %d} are split there.", "D5", "4:4")
    heads = ["Turn", "Craft", "Employee", "On duty, to date", "Limbo, to date", "Other service, to date", "On duty, plan", "Limbo, plan", "Other service, plan",
             f"{ck.month_name} total", "Room left under 276:00", "Limbo past 12 h, to date", "Limbo past 12 h, plan", "Limbo past 12 h, total (limit 30:00)",
             f"{ck.next_name} hours, plan", "Starts", "Total if month-end tours count whole", "Note"]
    body = []
    for n in sorted(sol.plan, key=lambda n: (I.turns[n].borrowed, n)):
        k = I.turns[n]; a = Counter()
        for i in sol.plan[n]:
            d = D[i]; cut = lambda s, e: max(0, min(e, ck.month_end) - s)
            if d.kind == "DH": a["o"] += cut(d.s, d.t)
            else: a["on"] += cut(d.s, d.off); a["li"] += cut(d.off, d.t) if d.off < ck.month_end else 0
            a["l12"] += max(0, min(d.t, ck.month_end) - max(d.off, d.s + R.duty_max)) if d.off < ck.month_end else 0
            a["nov"] += d.t - d.s - cut(d.s, d.t)
            a["whole"] += d.t - d.s if d.s < ck.month_end else 0
        for e in sorted(k.emp, key=lambda e: e.craft != "Engineer"):
            r = len(body) + 5
            body.append([n, e.craft, e.id, e.on / 1440, e.limbo / 1440, e.other / 1440, a["on"] / 1440, a["li"] / 1440, (a["o"] + e.klass) / 1440, f"=SUM(D{r}:I{r})",
                         f"=276/24-J{r}", e.l12 / 1440, a["l12"] / 1440, f"=L{r}+M{r}", a["nov"] / 1440, len(sol.plan[n]), (e.mtd + e.klass + a["whole"]) / 1440,
                         f"Includes {e.klass / 60:g} h set aside for the rules class and exam; the board does not give the hours" if e.klass else None])
    last = put_table(ws, 4, heads, body, {c: HM for c in (*range(4, 16), 17)}, {1: 8, 2: 11, 3: 10, **{c: 11 for c in range(4, 18)}, 18: 60}, mid=(3, 16), wrap=(18,))
    for r in range(5, last + 1): ws.cell(r, 10).font = Font(name=FACE, bold=True)
    from openpyxl.formatting.rule import CellIsRule
    ws.conditional_formatting.add(f"K5:K{last}", CellIsRule(operator="lessThan", formula=["5/24"], fill=COL["RELIEF"]))
    ws.conditional_formatting.add(f"K5:K{last}", CellIsRule(operator="lessThan", formula=["0"], fill=COL["BAD"]))

    # ---- costs
    ws = wb.create_sheet("Costs")
    page(ws, "Costs", "Rates from Outage_cost_rates_FY26.xlsx. Regular trip pay is left out (CP-14 8.1). Change a rate here and the totals follow; the plan itself does not re-solve.")
    main, other = cost_lines(I, D, sol), cost_lines(I, D, alt) if alt else []
    n3 = sum(I.turns[n].borrowed for n in alt.plan) if alt else approved
    nb = sum(I.turns[n].borrowed for n in sol.plan)
    body = []
    for q, (a, u, qty, rate) in enumerate(main):
        r = q + 5
        qty = f"=SUM('Turn weeks'!S5:S{wl})" if a.startswith("Held") else qty
        body.append([a, u, qty, rate, f"=C{r}*D{r}"] + ([other[q][2], f"=F{r}*D{r}", f"=G{r}-E{r}"] if alt else []))
    last = put_table(ws, 4, ["Item", "Unit", f"Quantity, {nb} crews", "Rate", f"Cost, {nb} crews"] + ([f"Quantity, {n3} crews", f"Cost, {n3} crews", "Difference"] if alt else []),
                     body, {3: "0.##", 4: USD, 5: USD, 6: "0.##", 7: USD, 8: USD}, {1: 40, 2: 18, 3: 14, 4: 13, 5: 15, 6: 14, 7: 15, 8: 15})
    for r in range(5, last + 1):
        if "Held" in ws.cell(r, 1).value:
            ws.cell(r, 3).number_format = "0.00"; ws.cell(r, 6).number_format = "0.00"
    r = last + 1; ws.cell(r, 1, "Total")
    for c in "EGH" if alt else "E": ws[f"{c}{r}"] = f"=SUM({c}5:{c}{last})"; ws[f"{c}{r}"].number_format = USD
    for c in range(1, 9): ws.cell(r, c).font = Font(name=FACE, bold=True); ws.cell(r, c).fill = BAND
    tot = r
    r += 2; ws.cell(r, 1, "Cost by turn").font = Font(name=FACE, bold=True, size=12, color="1F3A5F"); r += 1
    body = []
    for q, n in enumerate(sorted(sol.plan, key=lambda n: (I.turns[n].borrowed, n))):
        k = I.turns[n]; wk = [D[i] for i in sol.plan[n]]
        e = r + 1 + q
        body.append([n, k.cost, sum(d.cost for d in wk if d.kind == "DH"), f"=SUMIFS('Turn weeks'!T5:T{wl},'Turn weeks'!A5:A{wl},A{e})",
                     sum(d.cost for d in wk if d.kind == "RELIEF"), f"=SUM(B{e}:E{e})"])
    end = put_table(ws, r, ["Turn", "Borrowing", "Deadheads", "Held away", "Reliefs", "Total"], body, {c: USD for c in range(2, 7)})
    ws.cell(end + 1, 1, "Total, plus any annulments")
    for c in "BCDEF": ws[f"{c}{end + 1}"] = f"=SUM({c}{r + 1}:{c}{end})"; ws[f"{c}{end + 1}"].number_format = USD
    for c in range(1, 7): ws.cell(end + 1, c).font = Font(name=FACE, bold=True); ws.cell(end + 1, c).fill = BAND

    if alt:
        write_trains(wb, f"{n3} crews - trains", I, D, alt, f"For comparison: who is on every train with {n3} borrowed crews")
        write_weeks(wb, f"{n3} crews - weeks", I, D, alt, f"For comparison: each turn's week with {n3} borrowed crews", "Costs!$D$9")

    # ---- late trains
    ws = wb.create_sheet("Late trains")
    page(ws, "How the plan holds up when trains run late", f"{sims[0]['weeks']:,} simulated weeks per line, same lateness for every line. Lateness from stages 1 and 2. See the write-up, section 6.")
    r = put_table(ws, 4, ["Plan", "Borrowed crews", "Cost of the plan", "Trains per week that run out of hours unplanned", "Low week (1 in 10)", "High week (1 in 10)", "Of those, nobody legal at Billings when called",
                          "Trains per week held 1 h or more, or short a relief", "Weeks with no train held", "Weeks with two or fewer held", "Weeks with a train held, or short a relief, by end of Thursday"],
                  [[s["label"], s["crews"], s["cost"], s["over12"], s["over12_lo"], s["over12_hi"], s["nobody"], s["held"] + s["stuck"], s["clean"], s["le2"], s["first_by"][3]] for s in sims],
                  {3: USD, 4: "0.0", 5: "0", 6: "0", 7: "0.0", 8: "0.0", 9: "0%", 10: "0%", 11: "0%"}, {1: 46, **{c: 18 for c in range(2, 12)}}, wrap=(1,))
    r += 2; ws.cell(r, 1, "Minutes over plan, from the on-duty history").font = Font(name=FACE, bold=True, size=12, color="1F3A5F")
    put_table(ws, r + 1, ["Trains", "First crews", "Average, min", "Standard deviation, min", "Ran out of hours unplanned", "Relief planned ahead"],
              [[a + ("" if "stage" in a or "normal" in a else " outage weeks"), v["n"], v["mean"], v["sd"], v["over12"], v["planned_relief"]] for a, v in late.items()],
              {3: "0.0", 4: "0.0"})
    wb.create_sheet("Checks"); wb.create_sheet("Assumptions")

    ws = S0
    page(ws, f"Stage 3 crew plan, {ck.w0:%a %b %d} to {ck.w0 + timedelta(days=6):%a %b %d, %Y}", land=False)
    crews = sorted(n for n in sol.plan if I.turns[n].borrowed)
    lines = [("Borrowed crews", nb, None), ("Which", ", ".join(crews), None), ("Cost of the plan", f"=Costs!E{tot}", USD),
             ("Trains covered", f"{len(I.trains) - len(sol.ann)} of {len(I.trains)}", None), ("Trains annulled", len(sol.ann), None),
             ("Planned reliefs", sum(D[i].kind == "RELIEF" for w in sol.plan.values() for i in w), None),
             ("Deadheads", sum(D[i].kind == "DH" for w in sol.plan.values() for i in w), None),
             ("Billings turns in the plan", f"{sum(not I.turns[n].borrowed for n in sol.plan)} of {sum(not k.borrowed for k in I.turns.values())}", None)]
    if alt:
        nm = {("T", x.line): x.name for x in I.trains}
        a3 = sorted(n for n in alt.plan if I.turns[n].borrowed)
        lines += [None, (f"With {n3} crews instead", ", ".join(a3), None), (f"Cost with {n3}", f"=Costs!G{tot}", USD), (f"Extra cost of stopping at {n3}", f"=Costs!H{tot}", USD),
                  (f"Trains annulled with {n3}", ", ".join(nm[j] for j in alt.ann) or "none", None)]
    first = min(D[w[0]].s for w in sol.plan.values())
    lines += [None, ("First job in the plan goes on duty", f"{ck.local(first):%a %b %d, %H:%M}", None),
              ("So the plan must be posted by", f"{ck.local(first - 2880):%a %b %d, %H:%M} (Article 14(b), 48 h)", None),
              ("Lowest possible cost under these rules", sol.bound, USD), ("Audit", "see Checks", None)]
    for n, l in enumerate(lines, 3):
        if l is None: continue
        ws.cell(n, 1, l[0]).font = Font(name=FACE, bold=True); x = ws.cell(n, 2, l[1]); x.alignment = Alignment(horizontal="left", wrap_text=True, vertical="top")
        ws.cell(n, 1).alignment = Alignment(vertical="top", wrap_text=True)
        if l[2]: x.number_format = l[2]
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 46, 62
    n = len(lines) + 4
    ws.cell(n, 1, "Sheets").font = Font(name=FACE, bold=True, size=12, color="1F3A5F")
    guide = [("Trains", "Every train: turn, relief turn"), ("Turn weeks", "Each turn's jobs in order, with call times, rest and spare time"), ("Week at a glance", "One line per turn, one column per day"),
             ("Hours", "Each employee against the 276-hour and 30-hour limits"), ("Costs", "Line by line, and by turn")]
    if alt: guide += [(f"{n3} crews - trains / weeks", f"The cheapest plan with {n3}, for comparison")]
    guide += [("Late trains", "Simulated weeks"), ("Checks", "Audit against the input files"), ("Assumptions", "Where a rule could go two ways")]
    for q, (a, b) in enumerate(guide, n + 1): ws.cell(q, 1, a); ws.cell(q, 2, b)
    wb.save(path)


# ----------------------------------------------------------------------------------------------------------
# 7. Audit: reads the finished workbook and the raw files; shares no rule code with the model
# ----------------------------------------------------------------------------------------------------------
def audit(book, folder, weeks_sheet, trains_sheet, class_hours=None, class_rest=True):
    """Returns [(check, ok, detail)].  Works in real UTC datetimes, not in model minutes."""
    H = lambda h: timedelta(hours=h)
    utc = lambda x: _dt(x).replace(tzinfo=TZ).astimezone(UTC)
    days = lambda a: a.astimezone(TZ).date()
    raw = {}
    with open(os.path.join(folder, FILES["trains"]), encoding="utf-8-sig") as f:
        for r in csv.DictReader(l for l in f if l[0] != "#"): raw[r["train"]] = r
    B = openpyxl.load_workbook(os.path.join(folder, FILES["board"]), data_only=True)
    home = {r[0]: r for r in B["Billings turns"].iter_rows(min_row=3, values_only=True) if r[0]}
    bor = {r[0]: r for r in B["Borrow list"].iter_rows(min_row=3, values_only=True) if r[0]}
    tothm = lambda s: H(int(s.split(":")[0])) + timedelta(minutes=int(s.split(":")[1]))
    ppl = defaultdict(list)
    for sh in ("Billings hours Oct", "Borrow list hours Oct"):
        for r in B[sh].iter_rows(min_row=3, values_only=True):
            if r[0]: ppl[r[0]].append((r[2], tothm(r[3]) + tothm(r[4]) + tothm(r[5]), tothm(r[6])))
    offs, school = [], Counter()
    for r in B["Mark-offs"].iter_rows(min_row=2, values_only=True):
        if r[0]:
            a, b = utc(r[3]), utc(r[4])
            learn = "class" in r[5].lower() or "exam" in r[5].lower()
            if learn: school[r[2]] += 12 * ((days(b) - days(a)).days + 1) if class_hours is None else class_hours
            offs.append((r[0], a, b, b + H(12) if learn and class_rest else b))          # fourth: earliest start, after 10 h rest and 2 h call
    wk0 = min(utc(r["crew_on_duty"]) for r in raw.values()).astimezone(TZ).replace(hour=0, minute=0, tzinfo=None)
    wk1 = utc(wk0 + timedelta(days=7)); nov = utc((wk0.replace(day=1) + timedelta(days=32)).replace(day=1))
    wb = openpyxl.load_workbook(book)
    tours, held_rows = defaultdict(list), defaultdict(float)
    for r in wb[weeks_sheet].iter_rows(min_row=5, values_only=True):
        if not r[0]: continue
        held_rows[r[0]] += r[18] or 0
        if r[2] != "Held away": tours[r[0]].append(dict(job=r[2], name=r[3], fr=r[4], to=r[5], s=utc(r[8]), t=utc(r[10]), late_call=utc(r[7]), early=utc(r[6])))
    annulled = {r[1] for r in wb[trains_sheet].iter_rows(min_row=5, values_only=True) if r[9] == "ANNULLED"}
    bad = defaultdict(list); ntour = 0
    long12 = {n for n, r in raw.items() if utc(r["off_train"]) - utc(r["crew_on_duty"]) > H(12)}
    seen, seenr = Counter(), Counter()
    cost, rates = 0.0, {}
    for r in openpyxl.load_workbook(os.path.join(folder, FILES["rates"]), data_only=True).active.iter_rows(min_row=3, values_only=True): rates[r[0]] = r[2]
    rate = lambda *w: next(v for a, v in rates.items() if a and all(x in a for x in w))
    strict48 = []; whole_over = []; minroom = None; maxl12 = timedelta(0); minspare = None
    for n, ts in tours.items():
        if n in bor:
            cost += rate("Borrowed", bor[n][1]); qual = bor[n][2]; loc = "Billings"; last = None; run = 0; need = None; prev = None
        else:
            q = home[n]; qual = q[1]; loc = q[2]; last = utc(q[5]); run = q[6]; prev = days(utc(wk0)) - timedelta(days=1)
            need = H(12) + max(H(0), last - utc(q[3]) - H(12))
        month = timedelta(0); whole = timedelta(0); l12 = timedelta(0); held = 0.0; cur = None
        for j in ts:
            ntour += 1
            pool = None
            if j["job"] == "Deadhead":
                far = j["fr"] if j["fr"] != "Billings" else j["to"]
                pool = "East" if far == "Glendive" else "South"
                s = j["s"].astimezone(TZ)
                if (s.hour, s.minute) not in ((2, 0), (8, 0), (14, 0), (20, 0)): bad["van"].append((n, j["name"]))
                if j["t"] - j["s"] != (H(4) if pool == "East" else H(2.5)): bad["van"].append((n, j["name"]))
                cost += rate("Deadhead", far); spell = j["t"] - j["s"]
            else:
                r = raw[j["name"]]; pool = r["pool"]; a = utc(r["crew_on_duty"])
                if j["job"] == "Relief":
                    seenr[j["name"]] += 1; cost += rate("Relief")
                    if (j["fr"], j["to"], j["s"], j["t"]) != ("Billings", r["to"], a + H(9), utc(r["tie_up"]) + H(1)): bad["times"].append((n, j["name"]))
                else:
                    seen[j["name"]] += 1
                    t = a + H(14) if j["name"] in long12 else utc(r["tie_up"])
                    if (j["fr"], j["to"], j["s"], j["t"]) != (r["from"], r["to"], a, t): bad["times"].append((n, j["name"]))
                duty = min(j["t"], (a + H(12)) if j["job"] != "Relief" else j["t"], utc(r["off_train"]) if j["job"] != "Relief" else j["t"]) - j["s"]
                if duty > H(12): bad["12"].append((n, j["name"]))
                if j["s"] < nov: l12 += max(H(0), min(j["t"], nov) - max(j["s"] + duty, j["s"] + H(12)))
            if pool not in qual: bad["qual"].append((n, j["name"]))
            if j["fr"] != loc: bad["place"].append((n, j["name"]))
            if last is None:
                if j["s"] < utc(bor[n][3]): bad["avail"].append((n, j["name"]))
            else:
                gap = j["s"] - last
                if gap < need: bad["rest"].append((n, j["name"]))
                minspare = gap - need if minspare is None else min(minspare, gap - need)
                if gap < H(12) or j["late_call"] - last < need - H(2) or j["early"] - last < need - H(2): bad["call"].append((n, j["name"]))
                if loc != "Billings": held += max(0, (gap - H(16)).total_seconds() / 3600)
            d = days(j["s"])
            if run >= 6:
                if loc == "Billings":
                    if gap < (H(48) if run == 6 else H(72)): bad["six"].append((n, j["name"]))
                    elif gap < (H(50) if run == 6 else H(74)): strict48.append((n, j["name"]))
                    run = 0
                elif run > 6 or d != prev + timedelta(days=1): bad["six"].append((n, j["name"]))
            if run and d == prev: pass
            elif run and d == prev + timedelta(days=1): run += 1
            else: run = 1
            for who, a, _, b in offs:
                if who == n:
                    if j["s"] < b and j["t"] > a: bad["off"].append((n, j["name"]))
            month += max(H(0), min(j["t"], nov) - j["s"]) ; whole += j["t"] - j["s"] if j["s"] < nov else H(0)
            last, loc, prev = j["t"], j["to"], d
            need = H(12) + max(H(0), j["t"] - j["s"] - H(12))
        if loc != "Billings": held += max(0, (wk1 - last - H(16)).total_seconds() / 3600)
        for who, a, b, _ in offs:
            if who == n and a < wk1 and b > utc(wk0):                      # where is the turn when the mark-off starts?
                at = "Billings" if n in bor else home[n][2]
                for j in ts:
                    if j["t"] <= a: at = j["to"]
                if at != "Billings": bad["off"].append((n, "not home"))
        if abs(held - held_rows[n]) > 0.01: bad["held"].append((n, held, held_rows[n]))
        cost += held * rate("Held away")
        for who, mtd, l in ppl[n]:
            mtd += H(school[who])
            if mtd + month > H(276): bad["276"].append((n, who))
            if mtd + whole > H(276): whole_over.append((n, who))
            if l + l12 > H(30): bad["30"].append((n, who))
            rm = H(276) - mtd - month
            if minroom is None or rm < minroom[0]: minroom = (rm, n, who)
            maxl12 = max(maxl12, l + l12)
    for x in annulled:
        if raw[x]["annul_ok"] != "Y": bad["annul"].append(x)
        cost += next(v for a, v in rates.items() if a and a.startswith("Annul") and x.startswith(a.split()[1]))
    wrong = [x for x in raw if seen[x] != (0 if x in annulled else 1)]
    wrongr = [x for x in set(long12) | set(seenr) if seenr[x] != (1 if x in long12 and x not in annulled else 0)]
    idle = [n for n in home if not any(j["job"] != "Deadhead" for j in tours.get(n, []))]
    first = min(j["s"] for ts in tours.values() for j in ts)
    hm = lambda t: f"{int(t.total_seconds() // 3600)}:{int(t.total_seconds() % 3600 // 60):02d}"
    ok = lambda key: (not bad[key], "; ".join(map(str, bad[key])))
    out = [("Every train has exactly one turn, or is annulled", not wrong, f"{len(raw) - len(annulled)} run, {len(annulled)} annulled" if not wrong else str(wrong)),
           ("Only trains marketing marked are annulled", *ok("annul")),
           ("Every train over 12 h elapsed has one relief, no other train has", not wrongr, ", ".join(sorted(long12 - annulled)) if not wrongr else str(wrongr)),
           ("Times on every job match the train plan and CP-14 sections 3 and 4", not bad["times"] and not bad["van"], str(bad["times"] + bad["van"]) if bad["times"] or bad["van"] else f"{ntour} jobs"),
           ("Turn is qualified on every job", *ok("qual")), ("Each job starts where the last one ended", *ok("place")),
           ("No more than 12 h on duty", *ok("12")),
           ("10 h rest, plus time past 12 h, plus 2 h call", not bad["rest"], str(bad["rest"]) if bad["rest"] else f"tightest has {hm(minspare)} to spare"),
           ("Call 2 to 3 h ahead fits outside the undisturbed rest", *ok("call")),
           ("6 and 7 days in a row: 48 h and 72 h at Billings", *ok("six")),
           (f"276 h in {wk0:%B}, each employee", not bad["276"], str(bad["276"]) if bad["276"] else f"closest: {minroom[1]}, employee {minroom[2]}, {hm(minroom[0])} left"),
           ("Limbo past 12 h under 30 h, each employee", not bad["30"], str(bad["30"]) if bad["30"] else f"highest is {hm(maxl12)}"),
           ("Mark-offs: home before, nothing during, rested after a class", *ok("off")), ("Borrowed crews not used before they are available", *ok("avail")),
           ("Every Billings turn has at least one train or relief (Art. 22(a))", not idle, ", ".join(idle) or f"{len(home)} turns"),
           ("Held-away hours agree with the sheet", *ok("held"))]
    info = [("Stricter reading: 2 h call after the 48 or 72 h rest", not strict48, "also passes" if not strict48 else "would fail: " + "; ".join(f"{a} {b}" for a, b in strict48)),
            ("Stricter reading: month-end tours count whole toward the month they start in", not whole_over, "also passes" if not whole_over else "would fail: " + "; ".join(f"{a} {b}" for a, b in whole_over))]
    return Obj(rows=out, info=info, ok=all(r[1] for r in out), cost=cost, first=first)


# ----------------------------------------------------------------------------------------------------------
# 8. Main
# ----------------------------------------------------------------------------------------------------------
ASSUMPTIONS = [
    ("Rest between jobs", "12 h from tie-up to on duty: 10 h undisturbed (49 USC 21103(a)(3), (e)) plus the 2 h call (Art. 9(a)), because the call cannot fall inside the 10 h. Add every minute past 12 h from on duty to tie-up (21103(c)(4)).", "--call 0 shows what 10 h alone would give"),
    ("48 and 72 h rests", "The call may fall in the last 2 h of the 48 or 72 h; only the 10 h is protected from a call.", "--long-call 120 for the stricter reading"),
    ("Sixth day in a row", "Once the job started on day 6 is over, nothing more until 48 h at Billings. One exception: if day 6 ended away, the turn may start again on day 7 itself, then needs 72 h at Billings.", "rule in next_count()"),
    ("Month end", "276 h is per calendar month. Tours over midnight Oct 31 are split at midnight.", "--whole-month for the stricter reading"),
    ("Clock change", "Daylight saving ends 2:00 AM Sunday Nov 1. Durations are elapsed time, so Saturday-night trains run an hour longer than the clock shows.", "built in"),
    ("Every Billings turn used", "Article 22(a): each of the Billings turns gets at least one train or relief. A deadhead alone does not count.", "built in"),
    ("Relief crew's hours", "All on duty from sign-on at Billings to tie-up, drive out included.", "build_duties()"),
    ("First crew relieved", "12 h on duty plus 2 h limbo, so 2 h is added to the next rest.", "build_duties()"),
    ("BY10 rules class and exam", "Service for the carrier. 12 h a day, 24 h in all, go on the engineer's October total, because the board does not give the hours. The turn rests 10 h plus the 2 h call after the class ends (first start Thu 06:00). Fewer class hours only leave more room.", "--class-hours 16 for another figure; --no-class-rest to start at 18:00"),
    ("Held away before Monday", "The clock runs from the tie-up on the board, per CP-14 5.1, so a few hours before the plan week count toward the 16 free.", "built in"),
    ("Reliefs for trains that run late", "Not in the plan or its cost (CP-14 3.1). Tested separately.", "replay()"),
]


def main():
    ap = argparse.ArgumentParser(description="Cheapest posted crew plan for an outage week.")
    ap.add_argument("--inputs", default="inputs"); ap.add_argument("--output", default="output")
    ap.add_argument("--approved", type=int, default=3, help="number of borrowed crews to compare against (default 3)")
    ap.add_argument("--only", type=int, help="solve for exactly this many borrowed crews and stop")
    ap.add_argument("--call", type=int, default=120, help="minutes of call added to rest (default 120)")
    ap.add_argument("--class-hours", type=float, help="hours a rules class or exam puts on the employee's month (default: 12 for each day)")
    ap.add_argument("--no-class-rest", action="store_true", help="let a turn go on duty the minute a rules class ends")
    ap.add_argument("--long-call", type=int, default=0, help="minutes of call added to the 48 and 72 h rests (default 0)")
    ap.add_argument("--whole-month", action="store_true", help="count tours over month end whole in the month they start")
    ap.add_argument("--reserve", nargs="*", default=[], metavar="TURN=HOURS", help="hold back month hours for a turn, or ALL=1.5 for every turn")
    ap.add_argument("--pad", nargs="*", default=[], metavar="POOL=MIN", help="extra minutes after every train in a pool")
    ap.add_argument("--steady", type=float, default=0.0, metavar="DOLLARS", help="spend up to this much over the cheapest cost to loosen tight connections")
    ap.add_argument("--drop", nargs="*", default=[], metavar="CREW", help="borrowed crews that are no longer on offer")
    ap.add_argument("--no-compare", action="store_true", help="skip the plan with the approved number")
    ap.add_argument("--weeks", type=int, default=2000, help="simulated weeks (default 2000)")
    ap.add_argument("--name", default="Stage3_crew_plan", help="name of the output files")
    a = ap.parse_args()
    R = Rules(call=a.call, long_call=a.long_call, class_hours=a.class_hours, class_rest=not a.no_class_rest, split_month=not a.whole_month,
              reserve={x.split("=")[0]: round(60 * float(x.split("=")[1])) for x in a.reserve},
              pad={x.split("=")[0]: int(x.split("=")[1]) for x in a.pad})
    I = read_inputs(a.inputs, R)
    for n in a.drop:
        if not I.turns[n].borrowed: sys.exit(f"--drop is for borrowed crews only, not {n}")
        del I.turns[n]
    late = fit_history(a.inputs)
    lt = {p: (late[p]["mean"], late[p]["slope"], late[p]["sd"]) for p in AWAY}
    X = Solver(I)
    D = X.D
    say = lambda s: ", ".join(sorted(n for n in s.plan if I.turns[n].borrowed)) or "none"
    nm = {("T", x.line): x.name for x in I.trains}
    print(f"{len(I.trains)} trains, {sum(d.kind == 'RELIEF' for d in D)} planned reliefs, {len(I.turns)} turns on offer")
    lo, hi = (0, None) if a.only is None else (a.only, a.only)
    print("Cheapest plan" + ("" if a.only is None else f" with exactly {a.only} borrowed crews"))
    s = X.solve(lo, hi)
    if s is None:
        print("No legal plan exists, even with every allowed annulment."); sys.exit(2)
    cheapest, s = s.z, X.steadiest(s, lt, a.steady)
    s.bound = cheapest
    nb = sum(I.turns[n].borrowed for n in s.plan)
    print(f"OPTIMAL ${cheapest:,.2f}" + (f", steadier plan ${s.z:,.2f}" if a.steady else "") + f"  crews: {nb} ({say(s)})  annulled: {[nm[j] for j in s.ann]}  {s.seconds:.0f}s")
    pack = lambda q: None if q is None else dict(cost=q.z, crews=sorted(n for n in q.plan if I.turns[n].borrowed), annulled=[nm[j] for j in q.ann],
        root_lp=q.root, leaf_lp=q.lp, gap=q.gap, listed=q.listed, tied=q.ties, seconds=q.seconds, tree=q.tree, lines=cost_lines(I, D, q),
        plan={n: [[D[i].kind, D[i].name, f"{I.ck.local(D[i].s):%a %m/%d %H:%M}", f"{I.ck.local(D[i].t):%a %m/%d %H:%M}"] for i in w] for n, w in q.plan.items()},
        ids={n: list(map(int, w)) for n, w in q.plan.items()})
    res = dict(options=vars(a), cheapest=cheapest, best=pack(s), history=late)
    os.makedirs(a.output, exist_ok=True)
    if a.only is not None:
        js = os.path.join(a.output, a.name + ".json")
        json.dump(res, open(js, "w"), indent=1, default=float); print("wrote", js); return
    alt = None
    if not a.no_compare and a.approved != nb:
        print(f"Cheapest plan with exactly {a.approved} borrowed crews")
        alt = X.solve(a.approved, a.approved)
        if alt:
            alt = X.steadiest(alt, lt)
            print(f"OPTIMAL ${alt.z:,.2f}  crews: {say(alt)}  annulled: {[nm[j] for j in alt.ann]}  {alt.seconds:.0f}s")
        else: print("   no legal plan, even with every allowed annulment")
        res["alt"] = pack(alt)
    finish(a, R, I, D, s, alt, late, lt, res)


def finish(a, R, I, D, s, alt, late, lt, res):
    """Late-train test, workbook, audit and json for plans that are already solved."""
    nb = sum(I.turns[n].borrowed for n in s.plan)
    js = os.path.join(a.output, a.name + ".json")
    # spare crews: East-qualified (the late trains are all East), most month hours first
    sp = sorted((k for k in I.turns if I.turns[k].borrowed and k not in s.plan and "East" in I.turns[k].qual), key=lambda k: -I.turns[k].room)[:2]
    sims = []
    for lab, q, extra in [(f"{nb} crews, this plan", s, 0)] + [(f"{nb} crews plus {e} spare ({', '.join(sp[:e])})", s, e) for e in range(1, len(sp) + 1)] + \
                         ([(f"{a.approved} crews, {len(alt.ann)} trains annulled", alt, 0)] if alt else []):
        v = replay(I, D, q.plan, q.ann, sp[:extra], lt, a.weeks)
        v.update(label=lab, crews=sum(I.turns[n].borrowed for n in q.plan) + extra, cost=q.z + sum(I.turns[k].cost for k in sp[:extra]))
        sims.append(v)
        print(f"   {lab}: {v['over12']:.1f} unplanned reliefs, {v['held'] + v['stuck']:.1f} trains held, {100 * v['clean']:.0f}% of weeks with none held")
    res["late"] = sims
    book = os.path.join(a.output, a.name + ".xlsx")
    workbook(book, I, D, s, alt, a.approved, late, sims, res)
    au = [(f"{nb} crews", audit(book, a.inputs, "Turn weeks", "Trains", a.class_hours, R.class_rest), s)]
    if alt: au.append((f"{a.approved} crews", audit(book, a.inputs, f"{a.approved} crews - weeks", f"{a.approved} crews - trains", a.class_hours, R.class_rest), alt))
    wb = openpyxl.load_workbook(book)
    ws = wb["Checks"]
    page(ws, "Audit of the plan", "Separate code reads this workbook back and checks it against the raw input files in real time.", land=False)
    rows = []
    for lab, q, sol in au:
        rows += [[lab, t, "PASS" if ok else "FAIL", d] for t, ok, d in q.rows]
        same = abs(q.cost - sol.z) < 0.01
        rows += [[lab, "Cost recomputed from the jobs equals the model's cost", "PASS" if same else "FAIL", f"${q.cost:,.2f}"]]
        rows += [[lab, t, "yes" if ok else "no", d] for t, ok, d in q.info]
        q.ok = q.ok and same
    put_table(ws, 4, ["Plan", "Check", "Result", "Detail"], rows, None, {1: 10, 2: 62, 3: 9, 4: 78}, wrap=(2, 4))
    for r in range(5, 5 + len(rows)):
        ws.cell(r, 3).fill = COL["South"] if ws.cell(r, 3).value in ("PASS", "yes") else COL["BAD"] if ws.cell(r, 3).value == "FAIL" else COL["RELIEF"]
    ws = wb["Assumptions"]
    page(ws, "Where a rule could go two ways, and what this plan uses", land=False)
    used = list(ASSUMPTIONS)
    if not R.split_month:
        used[3] = ("Month end", "276 h is per calendar month. This plan counts a tour over midnight Oct 31 whole in October, the stricter reading. It also passes if the tour is split at midnight.", "--whole-month is on")
    put_table(ws, 4, ["Point", "What the plan uses", "Switch or place in the script"], used, None, {1: 30, 2: 90, 3: 46}, wrap=(1, 2, 3))
    good = all(q.ok for _, q, _ in au)
    for r in wb["Summary"].iter_rows(min_col=1, max_col=2):
        if r[0].value == "Audit": r[1].value = "All checks pass (see Checks)" if good else "SOMETHING FAILS: see Checks"
    wb.save(book)
    res["audit"] = {lab: [list(map(str, r)) for r in q.rows + q.info] for lab, q, _ in au}
    json.dump(res, open(js, "w"), indent=1, default=float)
    print("AUDIT", "all checks pass" if good else "FAILED, do not post")
    print("wrote", book, "and", js)
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
