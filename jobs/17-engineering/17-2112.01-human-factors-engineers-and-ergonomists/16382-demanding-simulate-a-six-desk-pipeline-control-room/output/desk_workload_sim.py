#!/usr/bin/env python3
"""
DESK WORKLOAD SIMULATION - San Antonio control center
=====================================================
Runs the two workload tests in Section 6.4 of the Control Room Management Plan (Rev 4) on any
assignment of segments to desks, and counts alarm rates for Section 6.6.

TO RERUN
    1. Put the logs, the time study and the segments workbook in one folder, names as delivered.
    2. Edit desk_splits.csv (one row per desk, segments separated by spaces). Add as many splits
       as you like; each needs its own name in the first column.
    3. python desk_workload_sim.py --inputs <folder>
       Results go to desk_sim_results.xlsx and to the screen. About a minute for 200 runs.

    Other switches
       --runs 200        number of simulated ten-week runs
       --seed 2026       same seed, same answer
       --splits FILE     another split file
       --out FILE        another results workbook
       --search          also try every possible split, over 300,000 of them (see search(); adds some minutes)
       --sensitivity     also rerun with the main assumptions changed, and allow for
                         the size of the time study
       --selftest        check the queue rules on small made-up cases, then stop

    Needs Python 3.10+, numpy, pandas, openpyxl. Nothing else.

HOW IT WORKS
    The logged work is replayed at the minute it actually arose, so anything that happened at the
    same moment on two segments happens at the same moment in the model. Each run then draws a
    fresh handling time for every task, from a lognormal with the mean the May study found for
    that task on that shift. One controller per desk works the queue by the rules in 6.3.
    Random numbers belong to the segment, not the desk, so two splits are compared on identical work.

WHAT WAS DONE TO THE DATA
    - Nueces Bend times are UTC and are converted to San Antonio time (clocks changed 8 March).
    - Priority comes from the alarm type (Table 6-2), never from the seller's SEV column.
    - Maintenance-mode alarms are removed before upsets are formed (6.3). Shift notes are not counted.
    - An upset ends when a segment has had five quiet minutes (6.2).
    - Our alarm server kept no history from 24 to 25 March. All desks' hours from 00:00 on 24 March
      to 21:00 on 25 March are left out of the scoring.
    - Standard times are by task AND shift. The study's "nights are no slower" compares all tasks
      lumped together; task by task, nights take about 30% longer.
    - Nueces Bend calls were not supplied. Each run gives each Nueces Bend segment the call record
      of one of our fifteen segments, picked at random and moved by whole weeks.
"""
import argparse, heapq, itertools, sys, time
from pathlib import Path
import numpy as np
import pandas as pd

TZ = "America/Chicago"
F_ALARM, F_OPS = "OCP_alarm_log_16Feb-27Apr2026.csv", "OCP_operations_log.csv"
F_NBALARM, F_NBOPS = "NuecesBend_alarm_journal.csv", "NuecesBend_operator_journal.csv"
F_STUDY, F_SEGS = "Handling_time_study_May2026.xlsx", "Segments_and_desks.xlsx"

START, END = "2026-02-16 06:00", "2026-04-27 06:00"            # San Antonio time
OUTAGE = ("2026-03-24 00:00", "2026-03-25 21:00")              # whole clock hours not scored
QUIET_MIN = 5.0                                                # 6.2
ROUND_MIN, HANDOVER_MIN, HANDOVER_HOURS = 2.0, 15.0, (5, 17)   # 6.3; handover starts at minute 45
LIMIT_BUSY_MIN, LIMIT_A, LIMIT_START_MIN, LIMIT_B = 42.0, 7.0, 3.0, 95.0   # 6.4
MAX_SEGMENTS = 5                                               # 6.5
SETS_BY_CUTOVER = 3                                            # K. Turner, 3 June: three sets by 28 August
NB_PRIORITY = {"EMERG_SD": 1, "HH_PRESS": 1, "LEAK_CALC": 1,   # Table 6-2
               "PMP_TRIP": 2, "LL_SUCT": 2, "TK_HH": 2,
               "RTU_FAIL": 3, "FLOW_DV": 3, "TEMP_HI": 3}
# Order of work (6.3). The plan does not say where handover ranks; it is put straight after P1
# because it is tied to the clock. This cannot change Test A or Test B (see PROOF in search()).
RANK = {"P1": 0, "HANDOVER": 1, "P2": 2, "BATCH": 3, "PUMP": 3, "CALL": 3, "P3": 4, "ROUND": 5}
TASKS = ["P1", "P2", "P3", "BATCH", "PUMP", "CALL"]


# ---------------------------------------------------------------- reading and preparing the data
def read_data(folder, quiet=QUIET_MIN):
    f = Path(folder)
    a = pd.read_csv(f / F_ALARM)
    a = pd.DataFrame({"seg": a.segment, "t": pd.to_datetime(a.alarm_time).dt.tz_localize(TZ),
                      "code": a.alarm_code, "pri": a.pri, "maint": a["mode"].eq("M")})
    n = pd.read_csv(f / F_NBALARM)
    n = pd.DataFrame({"seg": n.LINE, "t": pd.to_datetime(n.TS_UTC, utc=True).dt.tz_convert(TZ),
                      "code": n.ALM_TYPE, "pri": n.ALM_TYPE.map(NB_PRIORITY), "maint": n.STATE.eq("MAINT")})
    alarms = pd.concat([a, n], ignore_index=True).sort_values(["seg", "t"], kind="stable")
    if alarms.pri.isna().any():
        sys.exit("Alarm type missing from Table 6-2: %s" % alarms[alarms.pri.isna()].code.unique())
    o = pd.read_csv(f / F_OPS)
    o = pd.DataFrame({"seg": o.segment, "t": pd.to_datetime(o.time).dt.tz_localize(TZ), "kind": o.code})
    p = pd.read_csv(f / F_NBOPS)
    p = pd.DataFrame({"seg": p.LINE, "t": pd.to_datetime(p.TS_UTC, utc=True).dt.tz_convert(TZ), "kind": p.ENTRY_TYPE})
    ops = pd.concat([o, p], ignore_index=True)
    ops = ops[ops.kind.isin(["BATCH", "PUMP", "CALL"])]

    live = alarms[~alarms.maint].copy()
    gap = live.groupby("seg").t.diff().dt.total_seconds() / 60
    live["upset"] = (gap.isna() | (gap >= quiet)).cumsum()
    up = live.groupby("upset").agg(seg=("seg", "first"), t=("t", "first"), last=("t", "last"),
                                   pri=("pri", "min"), alarms=("pri", "size")).reset_index(drop=True)
    up["kind"] = "P" + up.pri.astype(int).astype(str)
    return alarms, live, up, ops


def read_study(folder):
    s = pd.read_excel(Path(folder) / F_STUDY, sheet_name="Observations")
    s.columns = ["obs", "start", "shift", "seg", "task", "elapsed", "interrupted", "observer"]
    s["kind"] = s.task.str.replace(" upset", "")
    s["net"] = s.elapsed - s.interrupted.fillna(0)
    t = s.groupby(["kind", "shift"]).net.agg(["size", "mean", "std"])
    cv = float(np.exp(np.log((t["std"] / t["mean"]).to_numpy()).mean()))     # one spread for all tasks
    mean = {(k, sh): float(t.loc[(k, sh), "mean"]) for k in TASKS for sh in ("Day", "Night")}
    return s, mean, cv


class Clock:
    """Turns times into minutes from 06:00 on 16 February, and back into clock hours."""
    def __init__(self):
        self.t0, self.t1 = pd.Timestamp(START, tz=TZ), pd.Timestamp(END, tz=TZ)
        self.hours = pd.date_range(self.t0, self.t1, freq="h", inclusive="left")
        self.n = len(self.hours)
        h = np.array([x.hour for x in self.hours])
        self.hour_of_day, self.is_day = h, (h >= 6) & (h < 18)
        lo, hi = (pd.Timestamp(x, tz=TZ) for x in OUTAGE)
        self.scored = np.array([not (lo <= x < hi) for x in self.hours])
        self.shift_no = np.r_[0, np.cumsum(np.diff(self.is_day.astype(int)) != 0)]
        self.handover = np.array([i * 60 + 45 for i in range(self.n) if h[i] in HANDOVER_HOURS], float)

    def minutes(self, t):
        return (t - self.t0).dt.total_seconds().to_numpy() / 60

    def hour_index(self, m):
        return np.clip((np.asarray(m) // 60).astype(int), 0, self.n - 1)


class Work:
    """Logged work by segment, plus the random draws for each run."""
    def __init__(self, folder, seed=2026, quiet=QUIET_MIN, time_factor=1.0, night_times=True, nb_calls=1.0,
                 nb_time_factor=1.0, break_links=False, empirical=False):
        self.ck = Clock()
        self.alarms, self.live, self.upsets, self.ops = read_data(folder, quiet)
        self.study, self.mean, self.cv = read_study(folder)
        self.seed, self.k, self.nbk, self.nb_calls = seed, time_factor, nb_time_factor, nb_calls
        self.break_links = break_links
        if not night_times:          # the study's own summary: one time for both shifts
            for k in TASKS:
                both = self.study[self.study.kind == k].net.mean()
                self.mean[(k, "Day")] = self.mean[(k, "Night")] = float(both)
        self.emp = None
        if empirical:                # draw from the timed tasks themselves instead of a lognormal
            g = self.study.groupby(["kind", "shift"]).net
            self.emp = {key: v.to_numpy() for key, v in g}
        self.segs = sorted(set(self.upsets.seg), key=lambda s: (s[:2] != "OC", s))
        self.own = [s for s in self.segs if s.startswith("OC")]
        ev = pd.concat([self.upsets[["seg", "t", "kind"]], self.ops[["seg", "t", "kind"]]])
        ev["m"] = self.ck.minutes(ev.t)
        self.ev = {s: (g.m.to_numpy(), g.kind.to_numpy()) for s, g in ev.sort_values("m").groupby("seg")}
        c = self.ops[self.ops.kind == "CALL"]
        self.call_wall = {s: c[c.seg == s].t.dt.tz_localize(None) for s in self.own}
        self._cache = {}

    def draw(self, run, seg):
        """Arrival minute, task kind, handling minutes and P1 flag of every task on one segment in one run."""
        key = (run, seg)
        if key in self._cache:
            return self._cache[key]
        rng = np.random.default_rng([self.seed, run, self.segs.index(seg)])
        m, kind = self.ev[seg]
        if seg not in self.own and self.nb_calls > 0:
            w0, span = pd.Timestamp(START), pd.Timestamp(END) - pd.Timestamp(START)
            parts, left = [], self.nb_calls
            while left > 0:
                wall = self.call_wall[self.own[rng.integers(len(self.own))]]
                wall = w0 + (wall - w0 + pd.Timedelta(weeks=int(rng.integers(1, 10)))) % span
                if left < 1:
                    wall = wall[rng.random(len(wall)) < left]
                parts.append(self.ck.minutes(wall.dt.tz_localize(TZ, nonexistent="shift_forward")))
                left -= 1
            cm = np.concatenate(parts)
            m, kind = np.r_[m, cm], np.r_[kind, np.full(len(cm), "CALL", dtype=object)]
        day = self.ck.is_day[self.ck.hour_index(m)]
        if self.break_links:         # slide each segment by its own number of days: same work, no shared causes
            m = (m + 3 * 1440 * self.segs.index(seg)) % (self.ck.n * 60)
        mu = np.empty(len(m))
        for k in TASKS:
            q = kind == k
            mu[q & day], mu[q & ~day] = self.mean[(k, "Day")], self.mean[(k, "Night")]
        if self.emp is None:
            s2 = np.log(1 + self.cv ** 2)
            s = mu * np.exp(np.sqrt(s2) * rng.standard_normal(len(m)) - s2 / 2)
        else:
            s = np.empty(len(m))
            for k in TASKS:
                for sh, q in (("Day", (kind == k) & day), ("Night", (kind == k) & ~day)):
                    s[q] = rng.choice(self.emp[(k, sh)], q.sum())
        s = s * self.k * (1.0 if seg in self.own else self.nbk)
        self._cache[key] = (m, kind, s, kind == "P1")
        return self._cache[key]


# ---------------------------------------------------------------- the desk
def run_desk(arrive, rank, service, n_hours):
    """One controller, one queue. Returns busy minutes in each clock hour and each task's start time.
    P1 (rank 0) interrupts anything that is not P1; the interrupted task is picked up where it was
    left once no P1 is waiting. Otherwise the lowest rank goes next, oldest first, uninterrupted."""
    order = np.argsort(arrive, kind="stable")
    A, R, S = arrive[order].tolist(), rank[order].tolist(), service[order].tolist()
    n, i, t = len(A), 0, 0.0
    start = [None] * n
    queue, held = [], None            # held = (task, minutes still to do)
    cur, left = None, 0.0
    spans = []                        # worked intervals
    while True:
        if cur is None:
            if queue and (held is None or queue[0][0] == 0):
                cur = heapq.heappop(queue)[2]
                left, start[cur] = S[cur], t
            elif held is not None:
                cur, left = held
                held = None
            elif i < n:
                t = max(t, A[i])
                heapq.heappush(queue, (R[i], A[i], i)); i += 1
                while i < n and A[i] <= t:
                    heapq.heappush(queue, (R[i], A[i], i)); i += 1
                continue
            else:
                break
        finish = t + left
        if i < n and A[i] < finish:   # something arrives before this task is done
            spans.append((t, A[i])); left = finish - A[i]; t = A[i]
            heapq.heappush(queue, (R[i], A[i], i)); i += 1
            if R[i - 1] == 0 and R[cur] != 0:
                held, cur = (cur, left), None
        else:
            spans.append((t, finish)); t = finish; cur = None
    sp = np.array(spans)
    a, b = sp[:, 0], sp[:, 1]
    edges = np.arange(n_hours + 1) * 60.0
    # minutes worked up to each hour edge, then differences
    cum = np.r_[0, np.cumsum(b - a)]
    k = np.searchsorted(a, edges, side="right")
    done = cum[k]
    last = np.maximum(k - 1, 0)
    done = done - np.where(k > 0, np.maximum(b[last] - edges, 0), 0)
    st = np.empty(n); st[order] = start
    return np.diff(done), st


def desk_tasks(work, run, segs):
    ck = work.ck
    d = [work.draw(run, s) for s in segs]
    hrs = np.arange(ck.n) * 60.0
    arrive = np.concatenate([x[0] for x in d] + [hrs] * len(segs) + [ck.handover])
    kind = np.concatenate([x[1] for x in d] + [np.full(ck.n * len(segs), "ROUND", dtype=object),
                                               np.full(len(ck.handover), "HANDOVER", dtype=object)])
    serv = np.concatenate([x[2] for x in d] + [np.full(ck.n * len(segs), ROUND_MIN), np.full(len(ck.handover), HANDOVER_MIN)])
    return arrive, kind, serv


def simulate(work, segs, runs):
    """All runs of one desk. Returns a dict for each shift, and the hourly averages."""
    ck = work.ck
    over, busy = np.zeros((runs, ck.n)), np.zeros((runs, ck.n))
    n_shift = ck.shift_no.max() + 1
    p1_all, p1_ok = np.zeros((runs, n_shift)), np.zeros((runs, n_shift))
    p2w = {True: [], False: []}; p1w = {True: [], False: []}
    for r in range(runs):
        a, k, s = desk_tasks(work, r, segs)
        b, st = run_desk(a, np.array([RANK[x] for x in k]), s, ck.n)
        busy[r], over[r] = b, b > LIMIT_BUSY_MIN
        h = ck.hour_index(a); ok = ck.scored[h]
        q = (k == "P1") & ok; w = st[q] - a[q]
        np.add.at(p1_all[r], ck.shift_no[h[q]], 1)
        np.add.at(p1_ok[r], ck.shift_no[h[q]], w <= LIMIT_START_MIN)
        for day in (True, False):
            p1w[day].append(w[ck.is_day[h[q]] == day])
            q2 = (k == "P2") & ok & (ck.is_day[h] == day)
            p2w[day].append(st[q2] - a[q2])
    out = {}
    rng = np.random.default_rng(work.seed)
    o_h = over.mean(0)
    for day, name in ((True, "Day"), (False, "Night")):
        q = ck.scored & (ck.is_day == day)
        # range: resample whole shifts, to show what another ten weeks of the same traffic could give
        ids = np.unique(ck.shift_no[q])
        hrs_s = np.array([(q & (ck.shift_no == i)).sum() for i in ids]); ov_s = np.array([o_h[q & (ck.shift_no == i)].sum() for i in ids])
        al_s, okk = p1_all.mean(0)[ids], p1_ok.mean(0)[ids]
        pick = rng.integers(len(ids), size=(4000, len(ids)))
        bA = 100 * ov_s[pick].sum(1) / hrs_s[pick].sum(1); bB = 100 * okk[pick].sum(1) / np.maximum(al_s[pick].sum(1), 1e-9)
        A, B = 100 * over[:, q].mean(), 100 * okk.sum() / al_s.sum()
        w1, w2 = np.concatenate(p1w[day]), np.concatenate(p2w[day])
        out[name] = dict(busy=100 * busy[:, q].mean() / 60, A=A, A_lo=np.percentile(bA, 5), A_hi=np.percentile(bA, 95),
                         B=B, B_lo=np.percentile(bB, 5), B_hi=np.percentile(bB, 95), hours=int(q.sum()), p1=al_s.sum(),
                         p1_wait95=np.percentile(w1, 95), p2_wait=w2.mean(), p2_wait95=np.percentile(w2, 95),
                         A_pass=A <= LIMIT_A, B_pass=B >= LIMIT_B)
    return out, busy.mean(0), o_h


# ---------------------------------------------------------------- checks on a split
def read_segments(folder):
    s = pd.read_excel(Path(folder) / F_SEGS, sheet_name="Segments", header=3).dropna(subset=["Product"])
    s = s.set_index("Segment")
    c = pd.read_excel(Path(folder) / F_SEGS, sheet_name="Desk crews").set_index("Desk")
    held = {int(d): set(x.replace(" ", "").split(",")) for d, x in c["Crew holds (segments)"].items()}
    hvl = {int(d) for d, x in c["HVL endorsement"].items() if str(x).lower().startswith("y")}
    return s, held, hvl


def rules(split, info):
    """Section 6.5 rules and the training sets a split needs. split = {desk: [segments]}."""
    seg, held, hvl = info
    bad, sets = [], []
    where = {}
    for d, ss in split.items():
        if len(ss) > MAX_SEGMENTS: bad.append(f"Desk {d} has more than {MAX_SEGMENTS} segments")
        for s in ss:
            if s in where: bad.append(f"{s} is on two desks")
            where[s] = d
            if seg.loc[s, "HVL"] == "Y" and d not in hvl: bad.append(f"{s} is HVL; Desk {d} is not endorsed")
            if s not in held[d]: sets.append(f"{s} to Desk {d}")
    for m, g in seg.groupby("CPM leak model"):
        if len({where.get(s) for s in g.index}) > 1: bad.append(f"{' and '.join(g.index)} share {m} but are split")
    return bad, sets, [s for s in seg.index if s not in where]


# ---------------------------------------------------------------- alarm rates, 6.6
def alarm_rates(work, segs):
    """Alarms reaching the controller, in fixed 10-minute periods on the clock."""
    ck = work.ck
    live = work.live[work.live.seg.isin(segs)]
    m = ck.minutes(live.t)
    c = np.bincount(np.clip((m // 10).astype(int), 0, ck.n * 6 - 1), minlength=ck.n * 6)
    ok, day = np.repeat(ck.scored, 6), np.repeat(ck.is_day, 6)
    flood = np.zeros(len(c), bool); on = False        # ISA-18.2 flood: starts above 10, ends below 5
    for i, x in enumerate(c):
        on = (x > 10) if not on else (x >= 5)
        flood[i] = on
    out = {}
    for name, q in (("Day", ok & day), ("Night", ok & ~day), ("Both", ok)):
        pr = live.pri[np.isin(np.clip((m // 10).astype(int), 0, len(c) - 1), np.flatnonzero(q))]
        out[name] = dict(alarms=int(c[q].sum()), periods=int(q.sum()), per10=c[q].mean(), perday=c[q].mean() * 144,
                         over10=100 * (c[q] > 10).mean(), flood=100 * flood[q].mean(), peak=int(c[q].max()),
                         p1=100 * (pr == 1).mean(), p2=100 * (pr == 2).mean(), p3=100 * (pr == 3).mean())
    return out


# ---------------------------------------------------------------- trying every split
def quick(work, segs, runs):
    """Same tests without the queue.
    PROOF this is exact: the controller is never idle while work waits, so minutes worked in an hour
    do not depend on the order of work (Test A). Only another P1 can delay a P1, so P1 waits come
    from the P1 upsets alone (Test B). main() compares this with the full simulation every time."""
    ck, r = work.ck, []
    hrs = np.arange(ck.n) * 60.0
    for run in range(runs):
        d = [work.draw(run, x) for x in segs]
        a = np.concatenate([x[0] for x in d] + [hrs, ck.handover])
        s = np.concatenate([x[2] for x in d] + [np.full(ck.n, ROUND_MIN * len(segs)), np.full(len(ck.handover), HANDOVER_MIN)])
        o = np.argsort(a, kind="stable"); aa, ss = a[o], s[o]
        cs = np.cumsum(ss); st = cs - ss + np.maximum.accumulate(aa - (cs - ss))
        e = np.arange(ck.n + 1) * 60.0
        i = np.searchsorted(st, e, side="right") - 1; j = np.maximum(i, 0)
        done = np.where(i >= 0, (cs - ss)[j] + np.minimum(e - st[j], ss[j]), 0)
        b = np.diff(done)
        pa, ps = np.concatenate([x[0][x[3]] for x in d]), np.concatenate([x[2][x[3]] for x in d])
        o = np.argsort(pa, kind="stable"); pa, ps = pa[o], ps[o]; cs = np.cumsum(ps)
        w = cs - ps + np.maximum.accumulate(pa - (cs - ps)) - pa; h = ck.hour_index(pa)
        row = []
        for day in (True, False):
            row.append(100 * (b[ck.scored & (ck.is_day == day)] > LIMIT_BUSY_MIN).mean())
        for day in (True, False):
            row.append(100 * (w[(ck.scored & (ck.is_day == day))[h]] <= LIMIT_START_MIN).mean())
        r.append(row)
    return np.mean(r, axis=0)


def search(work, info, max_sets=4, first=12, runs=100):
    """Every split of the twenty segments over six desks that obeys 6.5 and needs no more than
    max_sets training sets, with and without a Nueces Bend segment left with the seller.
    Desks are screened on a few runs; any desk within reach of a limit is done again on many."""
    seg, held, hvl = info
    home = {s: d for d, ss in held.items() for s in ss}
    units = [tuple(g.index) for _, g in seg.groupby("CPM leak model")]
    memo = {}
    def test(ss):
        if not ss: return np.array([0, 0, 100, 100.0])
        if ss not in memo:
            v = quick(work, list(ss), first)
            if v[:2].max() < LIMIT_A + 3 and v[2:].min() > LIMIT_B - 2: v = quick(work, list(ss), runs)
            memo[ss] = v
        return memo[ss]
    rows = []
    for out in [()] + [u for u in units if u[0].startswith("NB")]:
        us = [u for u in units if u != out]
        top = min(max_sets, SETS_BY_CUTOVER) if out else max_sets     # a held segment only matters on 1 September
        for n in range(top + 1):
            for mv in itertools.combinations(us, n):
                sets = sum(len(u) for u in mv)
                if sets > top: continue
                opts = [[d for d in held if d != home[u[0]] and not (any(seg.loc[s, "HVL"] == "Y" for s in u) and d not in hvl)] for u in mv]
                for ds in itertools.product(*opts):
                    a = {s: d for s, d in home.items() if s not in out}
                    for u, d in zip(mv, ds): a.update({s: d for s in u})
                    desks = {d: tuple(sorted((s for s in a if a[s] == d), key=work.segs.index)) for d in held}
                    if max(map(len, desks.values())) > MAX_SEGMENTS: continue
                    t = np.array([test(x) for x in desks.values()])
                    A, B = t[:, :2].max(), t[:, 2:].min()
                    rows.append(dict(held_by_seller=" ".join(out) or "none", sets=sets,
                                     moves=", ".join(f"{s} to Desk {d}" for u, d in zip(mv, ds) for s in u) or "none",
                                     worst_A=A, worst_B=B, desk_shift_tests_failed=int((t[:, :2] > LIMIT_A).sum() + (t[:, 2:] < LIMIT_B).sum()),
                                     passes=bool(A <= LIMIT_A and B >= LIMIT_B),
                                     **{f"desk_{d}": " ".join(x) for d, x in desks.items()}))
    df = pd.DataFrame(rows)
    # how far past the limits, as a share of each limit; below 1 passes
    df["worst_share_of_limit"] = np.maximum(df.worst_A / LIMIT_A, (100 - df.worst_B) / (100 - LIMIT_B))
    return df.sort_values(["held_by_seller", "sets", "worst_share_of_limit"])


SENSITIVITY = [
    ("Base case", {}),
    ("Handling times 5% longer, all segments", dict(time_factor=1.05)),
    ("Handling times 6% longer, all segments", dict(time_factor=1.06)),
    ("Handling times 7% longer, all segments", dict(time_factor=1.07)),
    ("Handling times 10% longer, all segments", dict(time_factor=1.10)),
    ("Handling times 5% shorter, all segments", dict(time_factor=0.95)),
    ("Nueces Bend tasks take 10% longer than ours", dict(nb_time_factor=1.10)),
    ("Nueces Bend tasks take 12% longer than ours", dict(nb_time_factor=1.12)),
    ("Nueces Bend tasks take 15% longer than ours", dict(nb_time_factor=1.15)),
    ("Nueces Bend tasks take 20% longer than ours", dict(nb_time_factor=1.20)),
    ("Nueces Bend calls half of ours", dict(nb_calls=0.5)),
    ("Nueces Bend calls 1.5 times ours", dict(nb_calls=1.5)),
    ("Nueces Bend calls twice ours", dict(nb_calls=2.0)),
    ("Handling times drawn from the 880 timed tasks, no fitted curve", dict(empirical=True)),
    ("Upset ends after 10 quiet minutes (old Rev 2 rule)", dict(quiet=10.0)),
    ("Different random seed", dict(seed=7)),
    ("WRONG ON PURPOSE: one standard time for both shifts", dict(night_times=False)),
    ("WRONG ON PURPOSE: no Nueces Bend calls", dict(nb_calls=0.0)),
    ("WRONG ON PURPOSE: shared power trips broken apart", dict(break_links=True)),
]


def study_error(work, splits, draws=200, runs=10):
    """How much the size of the time study matters. The timed tasks are resampled within each task and
    shift, the standard times recomputed, and every split tested again on those times."""
    rng, keep = np.random.default_rng(work.seed), dict(work.mean)
    g = {k: v.to_numpy() for k, v in work.study.groupby(["kind", "shift"]).net}
    rows = []
    for i in range(draws):
        work.mean = {k: rng.choice(v, len(v)).mean() for k, v in g.items()}; work._cache.clear(); memo = {}
        for name, sp in splits.items():
            t = []
            for ss in sp.values():
                k = tuple(sorted(ss))
                if k not in memo: memo[k] = quick(work, list(k), runs)
                t.append(memo[k])
            t = np.array(t)
            rows.append(dict(split=name, draw=i + 1, worst_A=t[:, :2].max(), worst_B=t[:, 2:].min(),
                             passes=bool(t[:, :2].max() <= LIMIT_A and t[:, 2:].min() >= LIMIT_B)))
    work.mean = keep; work._cache.clear()
    d = pd.DataFrame(rows)
    return d.groupby("split", sort=False).agg(draws=("passes", "size"), passed=("passes", "sum"), worst_A_5th=("worst_A", lambda v: v.quantile(.05)),
        worst_A_median=("worst_A", "median"), worst_A_95th=("worst_A", lambda v: v.quantile(.95)), worst_B_5th=("worst_B", lambda v: v.quantile(.05)),
        worst_B_median=("worst_B", "median"), worst_B_95th=("worst_B", lambda v: v.quantile(.95))).reset_index()


def selftest():
    """Small cases with known answers."""
    def go(rows, hours=2):
        a, k, s = zip(*rows)
        return run_desk(np.array(a, float), np.array([RANK[x] for x in k]), np.array(s, float), hours)
    b, st = go([(0, "BATCH", 10), (4, "P1", 6), (5, "P2", 3)])
    assert st.tolist() == [0, 4, 16] and b[0] == 19              # P1 interrupts; batch resumes before P2
    b, st = go([(0, "P1", 9), (1, "P1", 5)]);            assert st.tolist() == [0, 9]          # P1 waits for P1
    b, st = go([(0, "CALL", 5), (1, "P3", 1), (2, "PUMP", 1), (3, "P2", 1)]); assert st.tolist() == [0, 7, 6, 5]
    b, st = go([(0, "ROUND", 2), (0, "P3", 4)]);         assert st.tolist() == [4, 0]
    b, st = go([(50, "BATCH", 30)]);                     assert b.tolist() == [10, 20]         # work runs into the next hour
    b, st = go([(0, "BATCH", 10), (2, "P1", 4), (3, "P1", 4)]); assert st.tolist() == [0, 2, 6] and b[0] == 18
    print("Self-test passed.")


# ---------------------------------------------------------------- running it
def load_splits(path):
    d = pd.read_csv(path, dtype={"segments": str})
    return {n: {int(r.desk): (r.segments.split() if isinstance(r.segments, str) else []) for r in g.itertuples()} for n, g in d.groupby("split", sort=False)}


def results_table(work, splits, runs):
    memo, rows = {}, []
    for name, sp in splits.items():
        for d, ss in sp.items():
            key = tuple(sorted(ss))
            if key not in memo: memo[key] = simulate(work, list(key), runs)
            for sh, v in memo[key][0].items():
                rows.append(dict(split=name, desk=d, segments=" ".join(ss), shift=sh, **v))
    return pd.DataFrame(rows), memo


def main():
    ap = argparse.ArgumentParser(description="Desk workload simulation, CRM Plan Section 6")
    here = Path(__file__).resolve().parent
    ap.add_argument("--inputs", default=str(here.parent / "inputs")); ap.add_argument("--splits", default=str(here / "desk_splits.csv"))
    ap.add_argument("--out", default="desk_sim_results.xlsx"); ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--seed", type=int, default=2026); ap.add_argument("--search", action="store_true")
    ap.add_argument("--sensitivity", action="store_true"); ap.add_argument("--selftest", action="store_true")
    g = ap.parse_args()
    selftest()
    if g.selftest: return
    t0 = time.time()
    work, info, splits = Work(g.inputs, g.seed), read_segments(g.inputs), load_splits(g.splits)
    unknown = {s for sp in splits.values() for ss in sp.values() for s in ss} - set(work.segs)
    if unknown: sys.exit(f"Segment names in {g.splits} that are not in the logs: {sorted(unknown)}")
    res, memo = results_table(work, splits, g.runs)
    gap = max(np.abs(quick(work, list(k), g.runs) - [v[0]["Day"]["A"], v[0]["Night"]["A"], v[0]["Day"]["B"], v[0]["Night"]["B"]]).max() for k, v in memo.items())
    print(f"Largest difference between the simulation and the direct calculation: {gap:.4f} points")
    sheets = {"Results": res}

    rule_rows = []
    for name, sp in splits.items():
        bad, sets, missing = rules(sp, info); r = res[res.split == name]
        ok = bool(r.A_pass.all() and r.B_pass.all() and not bad)
        rule_rows.append(dict(split=name, tests_and_rules="PASS" if ok else "FAIL", rule_breaks="; ".join(bad) or "none",
                              training_sets=len(sets), sets="; ".join(sets) or "none", not_on_a_desk=" ".join(missing) or "none"))
        print(f"\n{name}: {'PASS' if ok else 'FAIL'}   training sets: {'; '.join(sets) or 'none'}   not on a desk: {' '.join(missing) or 'none'}")
        for b in bad: print("   RULE BROKEN:", b)
        print(r[["desk", "segments", "shift", "busy", "A", "B"]].round(1).to_string(index=False))
    sheets["Splits"] = pd.DataFrame(rule_rows)
    sheets["Alarm rates"] = pd.DataFrame([dict(split=n, desk=d, segments=" ".join(ss), shift=sh, **v) for n, sp in splits.items()
                                          for d, ss in sp.items() for sh, v in alarm_rates(work, ss).items()])

    # whole-shift observations against the same shifts in the model
    ob = pd.read_excel(Path(g.inputs) / F_STUDY, sheet_name="Shift observations", header=2)
    ob.columns = ["start", "shift", "desk", "observed"]
    _, held, _ = info
    for i, r in ob.iterrows():
        key = tuple(sorted(held[int(r.desk)])); h = int(work.ck.hour_index((r.start.tz_localize(TZ) - work.ck.t0).total_seconds() / 60))
        if key not in memo: memo[key] = simulate(work, list(key), g.runs)
        ob.loc[i, "model"] = memo[key][1][h:h + 12].sum()
    sheets["Shift check"] = ob
    print("\nBusy minutes per 12-hour shift, observed and model:\n", ob.groupby("shift")[["observed", "model"]].mean().round(1).to_string())
    up = work.upsets.assign(shift=np.where(work.ck.is_day[work.ck.hour_index(work.ck.minutes(work.upsets.t))], "Day", "Night"))
    op = work.ops.assign(shift=np.where(work.ck.is_day[work.ck.hour_index(work.ck.minutes(work.ops.t))], "Day", "Night"))
    sheets["Arrivals"] = pd.concat([up, op]).groupby(["seg", "shift", "kind"]).size().unstack(fill_value=0)[TASKS].reset_index()
    sheets["Standard times"] = pd.DataFrame([dict(task=k, shift=s, mean_min=m, n=int(((work.study.kind == k) & (work.study["shift"] == s)).sum())) for (k, s), m in work.mean.items()])

    if g.sensitivity:
        rows = []
        for label, kw in SENSITIVITY:
            w = Work(g.inputs, **({"seed": g.seed} | kw)); m2 = {}
            for name, sp in splits.items():
                for d, ss in sp.items():
                    k = tuple(sorted(ss))
                    if k not in m2: m2[k] = quick(w, list(k), min(g.runs, 100))
                    v = m2[k]
                    rows.append(dict(case=label, split=name, desk=d, A_day=v[0], A_night=v[1], B_day=v[2], B_night=v[3],
                                     passes=bool(v[:2].max() <= LIMIT_A and v[2:].min() >= LIMIT_B)))
        sheets["Sensitivity"] = pd.DataFrame(rows)
        sheets["Study error"] = study_error(work, splits)
        print("\nAllowing for the size of the time study:\n", sheets["Study error"].round(2).to_string(index=False))
    if g.search:
        s = search(work, info); by = ["held_by_seller", "sets"]
        tot = s.groupby(by).agg(tried=("passes", "size"), passed=("passes", "sum"), closest_share_of_limit=("worst_share_of_limit", "min")).reset_index()
        sheets["Search summary"] = tot
        sheets["Search best"] = s.groupby(by).head(60)      # the sixty best of each kind
        print("\nEvery split, by training sets needed:\n", tot.round(3).to_string(index=False))
    with pd.ExcelWriter(g.out) as x:
        for n, d in sheets.items(): d.to_excel(x, sheet_name=n, index=False)
    print(f"\nWrote {g.out} in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
