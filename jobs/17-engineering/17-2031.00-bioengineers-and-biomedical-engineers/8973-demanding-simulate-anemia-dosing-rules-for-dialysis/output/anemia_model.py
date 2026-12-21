#!/usr/bin/env python3
"""
Patient model and epoetin order simulator for the 36-patient anemia cohort.

    python anemia_model.py INPUT_FOLDER [--out RESULTS_FOLDER] [--reps 200]

Reads the roster, labs, treatment log and fluid check from INPUT_FOLDER. Writes
    anemia_results.xlsx     the workbook
    fig1_options.png, fig2_east_valley.png, fig3_pilot.png
    results.json            the headline numbers

Needs numpy, pandas, scipy, openpyxl, matplotlib. Runs in about three minutes.

The model is MN-07 Rev B (marrow release on days 6-12 after a dose, age-based
red cell survival, D50 = 8,000 units, CV = 0.20, 0.070 L/kg) with these additions:
  1. Fluid. Blood volume before treatment = 0.070 x dry weight + f x (pre-treatment
     weight - dry weight). f is measured from the November 2025 fluid check, using the
     60-minute sample (the end-of-treatment sample is still rebounding).
  2. Attendance. Only doses logged as given count. No-shows and inpatient days are zero.
  3. Events. A bleed removes a fitted fraction of circulating cells; each PRBC unit adds
     55 g of hemoglobin.
  4. Change in response. Every patient is scanned for a lasting step in drug response S.
     It is kept only where it is large and clearly improves the fit.
  5. The dosing loop: draw, rule, rounding, new order on the following Monday.
"""
import argparse, json, math, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from scipy.signal import fftconvolve
from scipy.stats import norm

# ------------------------------------------------------------------ constants
D50, CV, BV = 8000.0, 0.20, 0.070          # MN-07 section 5
LAG0, LAG1 = 6, 12                         # release days after a dose
PRBC_G = 55.0                              # hemoglobin in one PRBC unit, g (assumed)
LAB_SD = 0.25                              # options draft, "Lab variation"
L_PRIOR = (75.0, 20.0)                     # weak prior on lifespan, days
BASE_PRIOR = (5.0, 2.5)                    # weak prior on no-drug Hgb, g/dL
FIT_SD = 0.30                              # residual SD used to weight the priors
L_GRID = np.arange(40, 131)
STEP_RATIO, STEP_GAIN = 0.70, 10.0         # keep a response step: ratio, gain in -2logL

ORIGIN = pd.Timestamp("2023-12-04")        # day 0, a Monday
NDAY = 1600
LOG0 = pd.Timestamp("2025-01-06")          # first day of the log, draw-week 0
START = pd.Timestamp("2026-02-02")         # options start
HAB0 = pd.Timestamp("2025-02-03")          # habits replayed from here, 52 weeks
EV_MOVE = pd.Timestamp("2025-09-08")       # ops note: draw day moves in East Valley
NAGE = 320
LIMITS = dict(in_range=60.0, below10=15.0, above12=3.0, changes=4.0)


def day(x):
    return int((pd.Timestamp(x) - ORIGIN).days)


def r_dose(d):
    d = np.asarray(d, float)
    return d / (d + D50)


# ---------------------------------------------------------------------- input
def load(folder):
    folder = Path(folder)

    def one(pattern):
        hits = sorted(folder.glob(pattern))
        if not hits:
            sys.exit(f"Missing input: no file like {pattern} in {folder}")
        return hits[-1]

    roster_file = one("cohort_roster*.xlsx")
    ros = pd.read_excel(roster_file, sheet_name="Roster")
    ros.columns = ["pid", "clinic", "area", "sched", "sex", "age", "since", "access",
                   "dry", "order", "hold", "before_hold"]
    ros = ros.set_index("pid")
    esa = pd.read_excel(roster_file, sheet_name="ESA 2024H2")
    esa.columns = ["pid", "period", "n_sched", "n_att", "units"]
    ev = pd.read_excel(roster_file, sheet_name="Events")
    ev.columns = ["date", "pid", "clinic", "type", "note"]
    labs = pd.read_csv(one("labs*.csv"), parse_dates=["draw_date"])
    log = pd.read_csv(one("treatment_log*.csv"), parse_dates=["treatment_date"])
    fl = pd.read_excel(one("fluid_hgb_check*.xlsx"), header=4)
    fl.columns = ["pid", "date", "pre", "post", "dry", "h1", "h2", "h3"]
    labs["day"] = (labs.draw_date - ORIGIN).dt.days
    log["day"] = (log.treatment_date - ORIGIN).dt.days
    labs["wk"] = (labs.draw_date - LOG0).dt.days // 7
    log["wk"] = (log.treatment_date - LOG0).dt.days // 7
    log["area"] = log.patient_id.map(ros.area)
    labs["area"] = labs.patient_id.map(ros.area)
    if log.duplicated(["patient_id", "day"]).any() or labs.duplicated(["patient_id", "day"]).any():
        sys.exit("Duplicate rows in the labs or the log")
    return dict(ros=ros, esa=esa, ev=ev, labs=labs, log=log, fluid=fl)


def fluid_fraction(fl):
    """Share of excess fluid that sits in the blood, from mass balance.
    h1 (BV dry + f a) = h (BV dry + f b), a and b = kg above dry weight before and after."""
    out = {}
    for s in ("h3", "h2"):
        a, b, v = fl.pre - fl.dry, fl.post - fl.dry, BV * fl.dry
        f = (fl[s] - fl.h1) * v / (fl.h1 * a - fl[s] * b)
        grid = np.arange(0, 0.8, 0.0005)
        sse = [(((fl.h1 * (v + g * a) / (v + g * b)) - fl[s]) ** 2).sum() for g in grid]
        out[s] = (float(grid[int(np.argmin(sse))]), f)
    return out


# -------------------------------------------------------------- patient model
def survival(L):
    a = np.arange(1, NAGE + 1)
    return 1 - norm.cdf((a - 0.5 - L) / (CV * L))


_Q = {}


def Q(L):
    L = float(L)
    if L not in _Q:
        q = survival(L)
        g = np.zeros(NDAY)                              # mass n days after a dose of S*r = 1
        for j in range(LAG0, LAG1 + 1):
            g[j + 1:j + 1 + NAGE] += q / 7.0
        rs = np.cumsum(q[::-1])[::-1]                   # survival of cells of mixed age
        _Q[L] = (q, g, rs / rs[0])
    return _Q[L]


class Patient:
    """Everything fixed about one patient: schedule, dose history, labs, weights, events."""

    def __init__(self, pid, D, f):
        r = D["ros"].loc[pid]
        self.pid, self.r, self.dry, self.f = pid, r, float(r.dry), f
        self.dows = [0, 2, 4] if r.sched == "MWF" else [1, 3, 5]
        self.log = D["log"][D["log"].patient_id == pid].sort_values("day")
        self.labs = D["labs"][D["labs"].patient_id == pid].sort_values("day")
        wt = self.log.set_index("day").pre_wt_kg
        self.t = self.labs.day.values
        self.y = self.labs.hgb_g_dl.values
        self.wt = wt.reindex(self.t).values
        self.V = self.vol(self.wt)
        self.x = self._dose_signal(D["esa"][D["esa"].pid == pid])
        # events: bleeds and transfusions, read from the charge nurse notes
        self.bleed, self.prbc = None, (None, 0)
        for _, e in D["ev"][D["ev"].pid == pid].iterrows():
            m = re.search(r"(\d+) units? PRBC", str(e.note))
            if "bleed" in str(e.type).lower() or m:
                self.bleed = day(e.date)
                if m:
                    self.prbc = (day(e.date) + 1, int(m.group(1)))

    def vol(self, wt):
        return BV * self.dry + self.f * (np.asarray(wt, float) - self.dry)

    def _dose_signal(self, esa):
        """Average-per-treatment r(D) on every day to 1 Feb 2026. Before the log, monthly
        totals are spread over that month's scheduled treatments. Before July 2024 the
        July 2024 level is assumed."""
        x = np.zeros(NDAY)
        dates = ORIGIN + pd.to_timedelta(np.arange(NDAY), unit="D")
        sch = np.isin(dates.dayofweek, self.dows) & (dates < LOG0)
        ym = dates.strftime("%Y-%m")
        first = None
        for _, e in esa.iterrows():
            k = sch & (ym == e.period[:7])
            if k.sum() != e.n_sched:
                sys.exit(f"{self.pid} {e.period}: schedule does not match roster count")
            v = r_dose(e.units / e.n_att) * e.n_att / e.n_sched if e.n_att else 0.0
            x[k] = v
            first = v if first is None else first
        x[sch & (dates < pd.Timestamp("2024-07-01"))] = first
        x[self.log.day.values] = r_dose(self.log.epoetin_given_units.values)
        return x

    # mass from a dose signal or from constant production, with the bleed applied
    def _mass(self, P, L, lost):
        q = Q(L)[0]
        m = np.concatenate([[0.0], fftconvolve(P, q)])[:NDAY]
        if self.bleed is not None and lost > 0:
            i = np.arange(NDAY)
            old = np.concatenate([[0.0], fftconvolve(P * (i <= self.bleed), q)])[:NDAY]
            m = m - np.where(i > self.bleed, lost * old, 0.0)
        return m

    def parts(self, L, lost=0.0, step=None, x=None):
        """Mass over time from: constant production (per g/day), doses before the step,
        doses after it (per g of S), and transfused cells (g)."""
        x = self.x if x is None else x
        i = np.arange(NDAY)
        ker = np.zeros(LAG1 + 1)
        ker[LAG0:] = 1 / 7.0
        rel = lambda z: np.convolve(z, ker)[:NDAY]
        one = self._mass(np.ones(NDAY), L, lost)
        # production long before ORIGIN is at steady state
        one[:NAGE] = np.where(i[:NAGE] < NAGE, Q(L)[0].sum(), one[:NAGE])
        cols = [one]
        if step is None:
            cols.append(self._mass(rel(x), L, lost))
        else:
            cols += [self._mass(rel(x * (i < step)), L, lost), self._mass(rel(x * (i >= step)), L, lost)]
        tr = np.zeros(NDAY)
        d, n = self.prbc
        if n:
            rs = Q(L)[2]
            m = min(NAGE, NDAY - d - 1)
            tr[d + 1:d + 1 + m] = n * PRBC_G * rs[:m]
        return cols, tr

    def solve(self, L, lost=0.0, step=None, use=None):
        """Best E0 and S for one lifespan. Penalised least squares, both non-negative."""
        cols, tr = self.parts(L, lost, step)
        use = np.ones(len(self.t), bool) if use is None else use
        sc = 10 * self.V
        X = np.stack([c[self.t] for c in cols], 1) / sc[:, None]
        y = self.y - tr[self.t] / sc
        ss = Q(L)[0].sum() / (10 * BV * self.dry)           # no-drug Hgb per unit E0
        pr = np.zeros(X.shape[1])
        pr[0] = ss * FIT_SD / BASE_PRIOR[1]
        A = np.vstack([X[use], pr])
        b = np.append(y[use], BASE_PRIOR[0] * FIT_SD / BASE_PRIOR[1])
        beta, rn = nnls(A, b)
        J = rn ** 2 + FIT_SD ** 2 * ((L - L_PRIOR[0]) / L_PRIOR[1]) ** 2
        return J, beta, y - X @ beta, A, b

    def fit(self, step=None, grid=L_GRID, use=None):
        losts = np.arange(0, 0.5, 0.02) if self.bleed is not None else [0.0]
        best = None
        if self.bleed is not None:                          # coarse pass, then fine
            c = min(((self.solve(L, k, step, use)[0], L, k) for L in grid[::6] for k in losts[::2]))
            g2 = grid[np.abs(grid - c[1]) <= 6]
            k2 = [k for k in losts if abs(k - c[2]) <= 0.05]
        else:
            g2, k2 = grid, losts
        prof = {}
        for L in g2:
            for k in k2:
                J, beta, res, *_ = self.solve(L, k, step, use)
                prof[L] = min(prof.get(L, np.inf), J)
                if best is None or J < best["J"]:
                    best = dict(J=J, L=float(L), lost=float(k), beta=beta, res=res, step=step)
        best["E0"] = best["beta"][0]
        best["S1"] = best["beta"][1]
        best["S"] = best["beta"][-1]
        return best


def fit_all(D, f):
    pats, fits, scan = {}, {}, []
    for pid in D["ros"].index:
        p = Patient(pid, D, f)
        b0 = p.fit()
        # scan for a lasting step in response, dose dates 7 Apr to 1 Dec 2025
        cand = [p.fit(step=s, grid=L_GRID[::5]) for s in range(day("2025-04-07"), day("2025-12-02"), 7)]
        c = min(cand, key=lambda z: z["J"])
        gain = (b0["J"] - c["J"]) / FIT_SD ** 2
        ratio = c["S"] / c["S1"] if c["S1"] > 0 else np.nan
        keep = gain > STEP_GAIN and not (STEP_RATIO < ratio < 1 / STEP_RATIO)
        if keep:
            b = p.fit(step=c["step"])
            b["ratio"] = b["S"] / b["S1"]
        else:
            b = b0
            b["ratio"] = 1.0
        # same test at one common date, for the East/West comparison
        s = p.fit(step=day(EV_MOVE), grid=L_GRID[::3])
        scan.append(dict(pid=pid, area=p.r.area, best_date=ORIGIN + pd.Timedelta(days=c["step"]),
                         best_ratio=ratio, gain=gain, kept=keep,
                         sep_ratio=s["S"] / s["S1"] if s["S1"] > 0 else np.nan))
        pats[pid], fits[pid] = p, b
    return pats, fits, pd.DataFrame(scan).set_index("pid")


def posterior(p, b, n, rng):
    """Draws of (L, E0, S1, S) around the fit: grid over L, normal for the rest."""
    Ls, w, mom = L_GRID[::3], [], []
    for L in Ls:
        J, beta, _, A, y = p.solve(L, b["lost"], b["step"])
        C = np.linalg.inv(A.T @ A) * FIT_SD ** 2
        w.append(-J / (2 * FIT_SD ** 2) + 0.5 * np.linalg.slogdet(C)[1])
        mom.append((np.linalg.lstsq(A, y, rcond=None)[0], np.linalg.cholesky(C), beta))
    w = np.exp(np.array(w) - max(w))
    idx = rng.choice(len(Ls), n, p=w / w.sum())
    out = []
    for i in idx:
        m, c, beta = mom[i]
        for _ in range(200):
            z = m + c @ rng.standard_normal(len(m))
            if (z >= 0).all():
                break
        else:
            z = beta
        out.append((float(Ls[i]), z))
    return out


# ------------------------------------------------------------- order options
def round_order(x):
    """Nearest 1,000, halves up, kept between 2,000 and 20,000."""
    return np.clip(np.floor(np.asarray(x, float) / 1000 + 0.5 + 1e-9) * 1000, 2000, 20000)


class State:
    """One patient, n repeats. Hgb is held in tenths so limits compare exactly."""

    def __init__(self, n, order, before, hist):
        self.o = np.full(n, float(order))
        self.before = np.full(n, float(before) if before == before and before else np.nan)
        self.first = self.o == 0                    # on hold at the start: 11.0 restart
        self.h = {k: np.full(n, np.nan if v != v else round(v * 10)) for k, v in hist.items()}


def _scale(o, factor, minstep=False):
    new = round_order(o * factor)
    if minstep:                                     # a change always moves at least 1,000
        new = np.where((factor > 1) & (new <= o), o + 1000, new)
        new = np.where((factor < 1) & (new >= o), o - 1000, new)
        new = np.clip(new, 2000, 20000)
    return np.where(factor == 1, o, new)


def _hold_restart(s, h, new, hold_at, restart):
    """Hold above hold_at; on hold, restart at 75% of the order before the hold."""
    on = s.o == 0
    if hold_at is not None:
        go = ~on & (h > hold_at)
        s.before = np.where(go, s.o, s.before)
        new = np.where(go, 0, new)
    lim = np.where(s.first, 110, restart if restart is not None else 110)
    back = on & (h < lim)
    new = np.where(on, np.where(back, round_order(0.75 * np.nan_to_num(s.before)), 0), new)
    s.first = s.first & ~back
    return new


def option_A(s, w, h, review):
    prev = s.h.get(w - 2)
    f = np.ones(len(h))
    if review:
        f = np.where(h < 100, 1.25, np.where(h > 110, 0.75, 1.0))
    if prev is not None:
        f = np.where((h >= 100) & (h - prev > 10), 0.75, f)
    return _hold_restart(s, h, _scale(s.o, f), 120, 110)


def option_B(s, w, h, review):
    f = np.where(h < 105, 1.25, np.where(h > 115, 0.75, 1.0))
    return _hold_restart(s, h, _scale(s.o, f), 125, 115)


def pair_average(s, w, h):
    """This draw and the one two weeks before. If one is missing, the other."""
    prev = s.h.get(w - 2, np.full(len(h), np.nan))
    return np.where(np.isnan(prev), h, np.where(np.isnan(h), prev, (h + prev) / 2))


def option_C(s, w, h, review, minstep=False, lo=100, hi=110, hi2=115, up=1.10, dn=0.90, dn2=0.75):
    f = np.ones(len(h))
    if review:
        avg = pair_average(s, w, h)
        f = np.where(avg < lo, up, np.where(avg > hi2, dn2, np.where(avg > hi, dn, 1.0)))
    return _hold_restart(s, h, _scale(s.o, f, minstep), None, 110)


def option_D(s, w, h, review):
    f = np.ones(len(h))
    if review:
        prev = s.h.get(w - 4, np.full(len(h), np.nan))
        pj = np.where(np.isnan(prev), h, 2 * h - prev)
        f = np.select([np.isnan(pj), pj < 90, pj < 100, pj <= 115, pj <= 125], [1.0, 1.5, 1.25, 1.0, 0.75], 0.5)
    return _hold_restart(s, h, _scale(s.o, f), None, 110)


# ------------------------------------------------------------------ simulator
def calendar(p, start, weeks, source, inpatient_as_attended=True):
    """Scheduled treatments for `weeks` weeks: day, week, attended, pre-treatment weight.
    source(week) gives the log week whose habits are copied."""
    lg = p.log
    med = lg[lg.status == "DONE"].groupby(lg.day % 7).pre_wt_kg.median()
    by = {(int(w), int(d % 7)): (s, wt) for w, d, s, wt in zip(lg.wk, lg.day, lg.status, lg.pre_wt_kg)}
    rows = []
    for w in range(weeks):
        for d in p.dows:
            st, wt = by[(source(w), d)]
            if st == "INPATIENT" and inpatient_as_attended:
                st, wt = "DONE", med[d]
            rows.append((day(start) + 7 * w + d, w, st == "DONE", wt))
    return pd.DataFrame(rows, columns=["day", "w", "att", "wt"])


def draw_index(c, w, pos):
    """Row of the draw in week w: treatment number `pos` (1 or 2), else the next attended."""
    k = [i for i in np.flatnonzero(c.w.values == w)[pos - 1:] if c.att.values[i]]
    return k[0] if k else None


def simulate(p, theta, cal, rule, order, before, hist, w0, noise, draw_pos, x_hist):
    """Run one patient. theta = list of (L, beta); one entry, or one per repeat.
    w0 = draw-week number of simulated week 0 (parity sets draw and review weeks).
    Returns labs, orders and doses by week, each (repeats x weeks)."""
    n = noise.shape[0]
    weeks = int(cal.w.max()) + 1
    noise = noise[:, :weeks]
    cd, cw, ca, cwt = cal.day.values, cal.w.values, cal.att.values, cal.wt.values
    i = np.arange(NDAY)
    start = cd[0] - cd[0] % 7
    dr = {w: draw_index(cal, w, draw_pos(w) if callable(draw_pos) else draw_pos)
          for w in range(weeks) if (w + w0) % 2 == 0}
    # background mass: everything already dosed, plus constant production for ever
    base, G, S, memo = [], [], [], {}
    for L, beta in theta:
        if L not in memo:
            memo[L] = p.parts(L, p._lost, p._step, x=np.where(i < start, x_hist, 0.0))
        cols, tr = memo[L]
        base.append(sum(b * c for b, c in zip(beta, cols)) + tr)
        G.append(Q(L)[1])
        S.append(beta)
    base, G, S = np.array(base), np.array(G), np.array(S)
    Sd = np.stack([np.where(cd >= p._step, b[-1], b[1]) if p._step is not None else np.full(len(cd), b[-1]) for b in S])
    rep = np.arange(n) % len(theta)
    st = State(n, order, before, hist)
    lab = np.full((n, weeks), np.nan)
    ords = np.zeros((n, weeks))
    dose = np.zeros((n, len(cd)))
    sig = np.zeros((n, len(cd)))
    true = np.full((n, weeks), np.nan)
    for w in range(weeks):
        ords[:, w] = st.o
        k = np.flatnonzero((cw == w) & ca)
        dose[:, k] = st.o[:, None]
        sig[:, k] = r_dose(st.o)[:, None]
        if w in dr:
            review = (w + w0) % 4 == 0
            if dr[w] is None:
                h = np.full(n, np.nan)
            else:
                j = dr[w]
                t = cd[j]
                past = cd < t
                lagk = t - cd[past]
                M = base[rep, t] + (sig[:, past] * Sd[rep][:, past] * G[:, lagk][rep]).sum(1)
                if p.bleed is not None and start <= p.bleed < t and p._lost > 0:    # bleed inside this run
                    q = Q(theta[0][0])[0]
                    old = np.zeros(past.sum())
                    for jj in range(LAG0, LAG1 + 1):
                        u = cd[past] + jj
                        ok = (u <= p.bleed) & (t - u >= 1)
                        old[ok] += q[np.clip(t - u[ok] - 1, 0, NAGE - 1)] / 7
                    M = M - p._lost * (sig[:, past] * Sd[rep][:, past] * old).sum(1)
                true[:, w] = M / (10 * p.vol(cwt[j]))
                h = np.floor(np.round((true[:, w] + noise[:, w]) * 10, 6) + 0.5)
                lab[:, w] = h / 10
            st.o = np.asarray(rule(st, w, h, review), float)     # no draw: h is blank, rules leave the order
            st.h[w] = h
    return dict(lab=lab, true=true, order=ords, final=st.o, dose=dose, day=cd, w=cw)


def with_wait(rule, weeks, cap=None):
    """Same rule, but after any order change leave the order alone for `weeks` weeks.
    Holds and restarts are never blocked. With cap, neither is a change made when the
    two-draw average is above it (tenths of a g/dL)."""
    def f(s, w, h, review):
        if not hasattr(s, "last"):
            s.last = np.full(len(h), -999)
        was = s.o.copy()
        new = rule(s, w, h, review)
        block = (w - s.last < weeks) & (new != 0) & (was != 0)
        if cap is not None:
            block &= ~(pair_average(s, w, h) > cap)
        new = np.where(block, was, new)
        s.last = np.where(new != was, w, s.last)
        return new
    return f


def _C(**k):
    return lambda s, w, h, review: option_C(s, w, h, review, **k)


OPTIONS = {
    "A": ("A. Current order (SO-112)", option_A),
    "B": ("B. Fast response", option_B),
    "C": ("C. Small steps", option_C),
    "D": ("D. Look ahead", option_D),
    "C1": ("C with change 1 only (move at least 1,000)", _C(minstep=True)),
    "C2": ("C with changes 1 and 2 (then wait 12 weeks)", with_wait(_C(minstep=True), 12, cap=125)),
    "C3": ("C with changes 1 and 2, and no lowering until above 11.5",
           with_wait(_C(minstep=True, hi=115), 12, cap=125)),
}
VARIANTS = {
    "A, wait 8 weeks after a change": with_wait(option_A, 8),
    "A, wait 12 weeks after a change": with_wait(option_A, 12),
    "B, wait 8 weeks after a change": with_wait(option_B, 8),
    "B, wait 12 weeks after a change": with_wait(option_B, 12),
    "D, wait 8 weeks after a change": with_wait(option_D, 8),
    "D, wait 12 weeks after a change": with_wait(option_D, 12),
    "C, wait 12 weeks only (orders under 5,000 still stuck)": with_wait(option_C, 12, cap=125),
    "C, at least 1,000, wait 8 weeks": with_wait(_C(minstep=True), 8, cap=125),
    "C, at least 1,000, wait 12 weeks with no exception above 12.5": with_wait(_C(minstep=True), 12),
    "C, at least 1,000, no lowering until above 11.5, no wait": _C(minstep=True, hi=115),
    "C, at least 1,000, no lowering until above 11.5, wait 8 weeks": with_wait(_C(minstep=True, hi=115), 8, cap=125),
}


# ---------------------------------------------------------------- experiments
EAST, WEST = "East Valley", "West Valley"


def point(b):
    return [(b["L"], b["beta"])]


def noise_for(pats, n, weeks, seed=2026, drift=0.0):
    """Lab error, the same for every option. drift adds a slow wander (SD, g/dL)."""
    rng, out = np.random.default_rng(seed), {}
    for k in pats:
        e = rng.normal(0, LAB_SD, (n, weeks))
        if drift:
            z = np.zeros((n, weeks))
            z[:, 0] = rng.normal(0, drift, n)
            for w in range(1, weeks):
                z[:, w] = 0.9 * z[:, w - 1] + rng.normal(0, drift * math.sqrt(1 - 0.81), n)
            e = e + z
        out[k] = e
    return out


def run_options(pats, fits, rule, noise, ev_pos=1, theta=None, weeks=104, bleed=None):
    """All patients from 2 Feb 2026. West Valley draws at treatment 2, East at ev_pos."""
    out = {}
    for k, p in pats.items():
        if bleed and p.bleed is not None:
            continue
        lw = p.labs.set_index("wk").hgb_g_dl
        hist = {-2: lw.get(54, np.nan), -4: lw.get(52, np.nan)}
        cal = calendar(p, START, weeks, lambda w: 4 + w % 52)
        save = p.bleed, p._lost
        if bleed:
            p.bleed, p._lost = bleed
        out[k] = simulate(p, theta[k] if theta else point(fits[k]), cal, rule, p.r.order,
                          p.r.before_hold, hist, 0, noise[k], ev_pos if p.r.area == EAST else 2, p.x)
        p.bleed, p._lost = save
    return out


def score(out, a=52, b=104, keep=None):
    """Pooled measures over weeks a..b-1 (0-based). Returns means and repeat-to-repeat SD."""
    ks = [k for k in out if keep is None or k in keep]
    v = np.stack([np.round(out[k]["lab"][:, a:b] * 10) for k in ks], 1)
    ok = ~np.isnan(v)
    n = ok.sum((1, 2))
    share = lambda m: 100 * (m & ok).sum((1, 2)) / n
    dose = np.mean([out[k]["dose"][:, (out[k]["w"] >= a) & (out[k]["w"] < b)].sum(1) for k in ks], 0) / (b - a)
    od = np.stack([np.c_[out[k]["order"], out[k]["final"]][:, a:b + 1] for k in ks], 1)
    chg = (np.diff(od, axis=2) != 0).sum(2).mean(1) * 52 / (b - a)
    m = dict(in_range=share((v >= 100) & (v <= 115)), below10=share(v < 100), above12=share(v > 120),
             dose=dose, changes=chg, below9=share(v < 90), above125=share(v > 125),
             mean_hgb=np.nansum(v, (1, 2)) / n / 10)
    r = {k: float(x.mean()) for k, x in m.items()}
    r["sd"] = {k: float(x.std()) for k, x in m.items()}
    return r


def passes(s, dose_a):
    return [s["in_range"] >= LIMITS["in_range"], s["below10"] <= LIMITS["below10"],
            s["above12"] <= LIMITS["above12"], s["dose"] <= dose_a + 0.5, s["changes"] <= LIMITS["changes"]]


def check_rules(pats):
    """Replay the 2025 labs through Option A and compare with the orders actually written."""
    bad = n = 0
    for p in pats.values():
        wo = p.log.groupby("wk").epoetin_ordered_units.first().to_dict()
        wo[56] = p.r.order
        lw = p.labs.set_index("wk").hgb_g_dl
        s = State(1, wo[0], np.nan, {})
        for w in range(0, 56, 2):
            s.o = np.array([float(wo[w])])
            if wo[w] > 0:
                s.before = s.o.copy()
            s.first[:] = False
            h = np.array([round(lw[w] * 10) if w in lw.index else np.nan], float)
            new = option_A(s, w, h, w % 4 == 0)
            s.h[w] = h
            n += 1
            bad += new[0] != wo[w + 1]
    return n, bad


def check_fit(D, pats, fits, f):
    """In-sample error, error of MN-07 as issued, and a forward test on labs not used in the fit."""
    rows, held = [], []
    cut = (EV_MOVE - LOG0).days // 7
    for k, p in pats.items():
        b = fits[k]
        old = Patient(k, D, 0.0)                        # MN-07 Rev B: dry weight, orders taken as given
        old.bleed, old.prbc = None, (None, 0)
        old.x[old.log.day.values] = r_dose(old.log.epoetin_ordered_units.values)
        o = old.fit()
        use = (p.labs.wk.values < cut)
        hres = None
        if b["step"] is None:
            h = p.fit(use=use)
            hres = h["res"][~use]
            held.append((p.r.area, hres, p.y[~use] - p.y[use][-1]))
        rows.append(dict(pid=k, n=len(p.y), rmse=math.sqrt(np.mean(b["res"] ** 2)), bias=b["res"].mean(),
                         within05=100 * np.mean(np.abs(b["res"]) <= 0.5 + 1e-9), worst=np.abs(b["res"]).max(),
                         rmse_mn07=math.sqrt(np.mean(o["res"] ** 2)),
                         rmse_forward=math.sqrt(np.mean(hres ** 2)) if hres is not None else np.nan))
    t = pd.DataFrame(rows).set_index("pid")
    res = np.concatenate([b["res"] for b in fits.values()])
    y = np.concatenate([p.y for p in pats.values()])
    w = t.n / t.n.sum()
    fw = np.concatenate([h[1] for h in held])
    nv = np.concatenate([h[2] for h in held])
    s = dict(labs=len(y), rmse=math.sqrt(np.mean(res ** 2)), bias=res.mean(),
             r2=1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum(), within05=100 * np.mean(np.abs(res) <= 0.5 + 1e-9),
             rmse_mn07=math.sqrt((w * t.rmse_mn07 ** 2).sum()), forward_rmse=math.sqrt(np.mean(fw ** 2)),
             forward_bias=fw.mean(), forward_n=len(fw), forward_carry=math.sqrt(np.mean(nv ** 2)))
    for a in (EAST, WEST):
        r = np.concatenate([fits[k]["res"] for k in pats if pats[k].r.area == a])
        s["rmse_" + a] = math.sqrt(np.mean(r ** 2))
    return t, s


def free_run_2025(pats, fits, noise):
    """Start every patient on 6 Jan 2025 and let Option A write the orders for the year,
    from lab 1 on. Compare with what happened."""
    out = {}
    for k, p in pats.items():
        wo = p.log.groupby("wk").epoetin_ordered_units.first()
        move = (EV_MOVE - LOG0).days // 7
        pos = (lambda w: 1 if w >= move else 2) if p.r.area == EAST else 2
        cal = calendar(p, LOG0, 56, lambda w: w, inpatient_as_attended=False)
        out[k] = simulate(p, point(fits[k]), cal, option_A, wo.iloc[0], np.nan, {}, 0, noise[k], pos, p.x)
    act = {}
    for k, p in pats.items():
        lab, w = np.full((1, 56), np.nan), p.labs.wk.values
        lab[0, w] = p.y
        wo = p.log.groupby("wk").epoetin_ordered_units.first()
        act[k] = dict(lab=lab, order=wo.values[None, :].astype(float), final=np.array([float(p.r.order)]),
                      dose=p.log.epoetin_given_units.values[None, :].astype(float), w=p.log.wk.values)
    return score(out, 0, 56), score(act, 0, 56)


def mean_dose(days, dose, a, b):
    k = (days >= day(a)) & (days <= day(b))
    return dose[:, k].sum(1) / (day(b) - day(a) + 1) * 7


def east_valley(D, pats, fits, theta):
    """Rerun Sept 2025 to Jan 2026 patient by patient with (1) the draw day left at the second
    treatment and/or (2) drug response left at its earlier level. Each patient keeps the lab
    residuals actually seen, so with neither change the rerun returns the real labs and orders."""
    s0 = (EV_MOVE - LOG0).days // 7
    per = [("2025-06-01", "2025-08-31"), ("2025-11-01", "2026-01-31")]
    nth = len(next(iter(theta.values())))
    res, check = {}, 0
    for k, p in pats.items():
        lg, b = p.log, fits[k]
        wo = lg.groupby("wk").epoetin_ordered_units.first()
        prev = wo[(wo.index < s0) & (wo > 0)]
        lw = p.labs.set_index("wk").hgb_g_dl
        hist = {w - s0: lw.get(w, np.nan) for w in range(s0 - 6, s0)}
        cal = calendar(p, LOG0 + pd.Timedelta(weeks=s0), 56 - s0, lambda w: w + s0, inpatient_as_attended=False)
        ths = point(b) + theta[k]
        e = np.zeros((len(ths), 56 - s0))
        for i, (L, beta) in enumerate(ths):
            cols, tr = p.parts(L, b["lost"], b["step"])
            r = p.y - (sum(c * x for c, x in zip(beta, cols)) + tr)[p.t] / (10 * p.V)
            for w, v in zip(p.labs.wk, r):
                if w >= s0:
                    e[i, w - s0] = v
        d = {}
        for moved in (1, 0):
            for drop in (1, 0):
                th = ths if drop or b["step"] is None else [(L, np.r_[x[:-1], x[1]]) for L, x in ths]
                o = simulate(p, th, cal, option_A, wo[s0], prev.iloc[-1], hist, s0 % 4, e,
                             1 if (moved and p.r.area == EAST) else 2, p.x)
                d[moved, drop] = mean_dose(o["day"], o["dose"], *per[1])
                if moved and drop:
                    check += int((o["order"][0] != wo[s0:].values).sum())
        giv = lg.epoetin_given_units.values[None, :].astype(float)
        res[k] = dict(area=p.r.area, base=mean_dose(lg.day.values, giv, *per[0])[0],
                      late=mean_dose(lg.day.values, giv, *per[1])[0], d=d)
    out = {}
    for a in (EAST, WEST):
        ks = [k for k in res if res[k]["area"] == a]
        base, late = (np.mean([res[k][x] for k in ks]) for x in ("base", "late"))
        g = {c: np.mean([res[k]["d"][c] for k in ks], 0) for c in [(1, 1), (1, 0), (0, 1), (0, 0)]}
        draw = ((g[1, 1] - g[0, 1]) + (g[1, 0] - g[0, 0])) / 2       # average over both orders
        resp = ((g[1, 1] - g[1, 0]) + (g[0, 1] - g[0, 0])) / 2
        rest = g[0, 0] - base
        q = lambda x: (float(x[0]), float(np.percentile(x[1:], 5)), float(np.percentile(x[1:], 95)))
        out[a] = dict(base=base, late=late, rise=late - base, draw=q(draw), resp=q(resp), rest=q(rest),
                      corners={f"{c[0]}{c[1]}": float(g[c][0]) for c in g})
    # what the draw day does to the number itself
    wt = []
    for k, p in pats.items():
        if p.r.area != EAST:
            continue
        done = p.log[p.log.status == "DONE"]
        m = [p.vol(done[done.day % 7 == d].pre_wt_kg.mean()) for d in p.dows[:2]]
        H = p.y[p.labs.wk.values >= s0].mean()
        wt.append((H * (m[0] / m[1] - 1), done[done.day % 7 == p.dows[0]].pre_wt_kg.mean() - done[done.day % 7 == p.dows[1]].pre_wt_kg.mean()))
    out["reading_gap"], out["weight_gap"] = map(float, np.mean(wt, 0))
    # the same labs, as reported and corrected to dry weight
    corr = []
    for k, p in pats.items():
        for (a, b_), nm in zip(per, ("Jun-Aug 2025", "Nov 2025-Jan 2026")):
            i = (p.t >= day(a)) & (p.t <= day(b_))
            corr.append(dict(pid=k, area=p.r.area, step=fits[k]["step"] is not None, per=nm,
                             reported=p.y[i].mean(), dry=(p.y * p.V / (BV * p.dry))[i].mean()))
    out["corrected"] = pd.DataFrame(corr)
    out["patients"], out["order_mismatches"], out["n_theta"] = res, check, nth
    log, labs = D["log"], D["labs"]
    ym = log.treatment_date.dt.strftime("%Y-%m")
    dim = log.treatment_date.dt.days_in_month.groupby(ym).first()
    t = log.groupby([ym, "area"]).epoetin_given_units.sum().unstack().div(18).div(dim / 7, axis=0)
    h = labs.groupby([labs.draw_date.dt.strftime("%Y-%m"), "area"]).hgb_g_dl.mean().unstack()
    out["monthly"] = t.join(h, rsuffix=" Hgb")
    return out


def after(rule, weeks):
    """Option A until `weeks`, then the new rule (pilot starts 2 March 2026)."""
    return lambda s, w, h, review: (option_A if w < weeks else rule)(s, w, h, review)


def pilot(pats, fits, noise, seed=7):
    """What a pilot starting 2 March 2026 would show, and how often it would pick correctly."""
    t0 = 4
    runs = {k: run_options(pats, fits, after(OPTIONS[k][1], t0), noise) for k in ("A", "B", "C", "D", "C2")}
    win = [(0, 12), (12, 24), (24, 36), (36, 48), (48, 60), (60, 72), (72, 84), (84, 96)]
    path = {k: [score(o, t0 + a, t0 + b) for a, b in win] for k, o in runs.items()}
    rng = np.random.default_rng(seed)
    ks = list(pats)

    def counts(o, a, b):
        v = np.round(np.stack([o[k]["lab"][:, t0 + a:t0 + b] for k in ks]) * 10)
        return ((v >= 100) & (v <= 115)).sum(2), (~np.isnan(v)).sum(2)

    R = noise[ks[0]].shape[0]
    rows = []
    for other in ("A", "B"):
        for a, b in [(0, 12), (0, 26), (0, 52), (26, 52), (52, 78)]:
            X, Y = counts(runs["C2"], a, b), counts(runs[other], a, b)
            for n in (18, 36, 54, 72):
                diff, clear = [], 0
                for _ in range(2000):
                    if n == 18:
                        pm = rng.permutation(36)
                        i, j = pm[:18], pm[18:]
                    else:                                   # a bigger pilot drawn from patients like these
                        i, j = rng.integers(36, size=n), rng.integers(36, size=n)
                    r, q = rng.integers(R, size=n), rng.integers(R, size=n)
                    x, y = X[0][i, r] / np.maximum(X[1][i, r], 1), Y[0][j, q] / np.maximum(Y[1][j, q], 1)
                    d = x.mean() - y.mean()
                    diff.append(100 * d)
                    clear += d / math.sqrt(x.var(ddof=1) / n + y.var(ddof=1) / n) > 1.96
                rows.append(dict(versus=other, first=a + 1, last=b, per_arm=n, diff=np.mean(diff), sd=np.std(diff),
                                 right=100 * np.mean(np.array(diff) > 0), clear=100 * clear / 2000))
    return win, path, pd.DataFrame(rows)


def patient_ci(x, y, key, n=4000, seed=11):
    """90% interval for the difference in a pooled measure if other patients like these were drawn."""
    ks = list(x)
    def tab(o):
        v = np.round(np.stack([o[k]["lab"][:, 52:104] for k in ks]) * 10)
        m = {"in_range": (v >= 100) & (v <= 115), "below10": v < 100}[key]
        return m.sum((1, 2)), (~np.isnan(v)).sum((1, 2))
    a, b = tab(x), tab(y)
    i = np.random.default_rng(seed).integers(len(ks), size=(n, len(ks)))
    d = 100 * (a[0][i].sum(1) / a[1][i].sum(1) - b[0][i].sum(1) / b[1][i].sum(1))
    return [float(v) for v in np.percentile(d, [5, 95])]


def sensitivity(D, f, pats, fits, reps, rng):
    """The options again under other assumptions. Each row: case, option, score."""
    keys, rows = ("A", "B", "C", "D", "C2", "C3"), []
    nz = noise_for(pats, reps, 104, seed=99)

    def add(case, keys=keys, keep=None, a=52, b=104, **kw):
        for k in keys:
            rows.append((case, k, score(run_options(kw.get("p", pats), kw.get("f", fits), OPTIONS[k][1], kw.get("n", nz),
                                                    ev_pos=kw.get("pos", 1), theta=kw.get("theta"),
                                                    bleed=kw.get("bleed")), a, b, keep)))
    add("Base case (fewer repeats)")
    add("East Valley draws moved back to the second treatment", pos=2)
    th = {k: posterior(p, fits[k], reps, rng) for k, p in pats.items()}
    add("Patient values drawn from their uncertainty, not best fit", theta=th)
    add("Hgb also wanders slowly (SD 0.2 g/dL, lasting months)", n=noise_for(pats, reps, 104, 98, drift=0.2))
    lost = {k for k in fits if fits[k]["step"] is not None}
    add("Three patients with lost response left out", keep=set(pats) - lost)
    ok = {k: dict(b, beta=np.r_[b["beta"][:-1], b["beta"][1]]) if k in lost else b for k, b in fits.items()}
    add("Three patients regain their earlier response", f=ok)
    global D50
    for v in (5000.0, 12000.0):
        D50 = v
        p2 = {k: Patient(k, D, f) for k in pats}
        f2 = {}
        for k, p in p2.items():
            f2[k] = p.fit(step=fits[k]["step"])
            p._lost, p._step = f2[k]["lost"], f2[k]["step"]
        add(f"D50 = {v:,.0f} units, patients refitted", p=p2, f=f2)
        D50 = 8000.0
    add("Year one instead (weeks 1 to 52)", a=0, b=52)
    tb = (day(START) + 7 * 56, 0.15)
    none = {k: p for k, p in pats.items() if p.bleed is None}
    add("No bleed, weeks 57 to 80, 32 patients without a 2025 bleed", keys=("A", "C2", "C3"), a=56, b=80, p=none)
    add("Same weeks, every patient loses 15% of red cells at week 57", keys=("A", "C2", "C3"), a=56, b=80, p=none, bleed=tb)
    return rows


# -------------------------------------------------------------------- figures
INK, GREY, RED, BLUE, TEAL, GOLD = "#222222", "#8a8f98", "#b5432a", "#2f6db3", "#1b7f79", "#c58a1a"


def figures(out, win, path, ev, pats, fits, runs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": GREY, "text.color": INK})
    # 1. pilot window against the long run
    fig, ax = plt.subplots(figsize=(4.5, 3.1))
    x = np.arange(len(win))
    ax.axvspan(-0.5, 0.5, color="#f1e6cf", lw=0)
    ax.text(0, 90, "12 week\npilot", ha="center", va="top", fontsize=7, color="#7a5a12")
    ax.axhline(60, color=GREY, lw=0.8, ls=":")
    ax.text(9.65, 60.8, "limit 60%", fontsize=7, color=GREY, ha="right")
    sty = {"C2": (TEAL, 2.6, "C, two changes"), "D": (BLUE, 1.4, "D"), "A": (INK, 1.4, "A (current)"),
           "C": (GOLD, 1.4, "C as drafted"), "B": (RED, 2.0, "B")}
    for k, (c, lw, lab) in sty.items():
        y = [s["in_range"] for s in path[k]]
        ax.plot(x, y, color=c, lw=lw, marker="o", ms=3)
        ax.text(7.12, y[-1], lab, color=c, va="center", fontsize=8, fontweight="bold" if k == "C2" else "normal")
    ax.set_xlim(-0.5, 9.7)
    ax.set_ylim(15, 92)
    ax.set_xticks(x, [f"{a + 1}-{b}" for a, b in win], fontsize=7)
    ax.set_xlabel("Weeks since the switch on 2 March 2026", fontsize=8, x=0.4)
    ax.set_ylabel("Draws from 10.0 to 11.5 (%)", fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "fig1_options_over_time.png", dpi=220)
    plt.close(fig)
    # 2. East Valley
    e = ev[EAST]
    fig, ax = plt.subplots(figsize=(4.1, 3.1))
    parts = [("Jun-Aug\n2025", e["base"], 0, GREY), ("Draw day\nmoved", e["draw"][0], e["base"], GOLD),
             ("2 patients\nlost response", e["resp"][0], e["base"] + e["draw"][0], RED),
             ("Other", e["rest"][0], e["base"] + e["draw"][0] + e["resp"][0], BLUE),
             ("Nov-Jan\n2025-26", e["late"], 0, GREY)]
    for i, (n, h, b, c) in enumerate(parts):
        ax.bar(i, h, bottom=b, color=c, width=0.68)
        t = f"{h:,.0f}" if b == 0 else f"+{h:,.0f}\n({100 * h / e['rise']:.0f}%)"
        ax.text(i, b + h + 120, t, ha="center", va="bottom", fontsize=8)
    ax.set_xticks(range(5), [p[0] for p in parts], fontsize=7.5)
    ax.set_ylim(10000, 18300)
    ax.set_yticks([10000, 12000, 14000, 16000, 18000], ["10,000", "12,000", "14,000", "16,000", "18,000"], fontsize=7.5)
    ax.set_ylabel("Epoetin, units/patient/week\n(axis starts at 10,000)", fontsize=7.5)
    fig.tight_layout()
    fig.savefig(out / "fig2_east_valley.png", dpi=220)
    plt.close(fig)
    # 3. model against labs
    show = ["DM-2902", "DM-7617", "DM-9348", "DM-8508"]
    fig, axs = plt.subplots(2, 2, figsize=(9, 5.2), sharex=True)
    for k, ax in zip(show, axs.flat):
        p, b = pats[k], fits[k]
        d = ORIGIN + pd.to_timedelta(p.t, unit="D")
        ax.plot(d, p.y, "o", color=INK, ms=4, label="lab")
        ax.plot(d, p.y - b["res"], "-", color=TEAL, lw=1.8, label="model")
        ax.set_title(f"{k}   typical error {math.sqrt(np.mean(b['res'] ** 2)):.2f} g/dL", fontsize=9)
        ax.set_ylim(7.5, 13)
        ax.tick_params(axis="x", labelrotation=30, labelsize=7.5)
    axs[0, 0].legend(frameon=False, fontsize=8)
    axs[0, 0].set_ylabel("Hgb, g/dL")
    axs[1, 0].set_ylabel("Hgb, g/dL")
    fig.tight_layout()
    fig.savefig(out / "fig3_model_vs_labs.png", dpi=130)
    plt.close(fig)


# ------------------------------------------------------------------- workbook
def workbook(path_out, R):
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    from functools import partial
    Font = partial(Font, name="Calibri")
    wb = Workbook()
    H = dict(font=Font(bold=True, color="FFFFFF"), fill=PatternFill("solid", fgColor="2E5D62"),
             align=Alignment(wrap_text=True, vertical="center", horizontal="center"))
    OKF, NOF, HI = (PatternFill("solid", fgColor=c) for c in ("DDEFD9", "F6D5CC", "E3F1F0"))
    line = Border(bottom=Side(style="thin", color="D9DDE2"))

    def sheet(name, title, note, widths):
        ws = wb.create_sheet(name)
        ws["A1"] = title
        ws["A1"].font = Font(bold=True, size=14)
        for i, n in enumerate(note):
            ws.cell(2 + i, 1, n).font = Font(color="555555")
        for i, w in enumerate(widths):
            ws.column_dimensions[get_column_letter(i + 1)].width = w
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        return ws, len(note) + 3

    def table(ws, r, head, rows, fmt, fills=None, bold=(), freeze=False):
        for j, h in enumerate(head):
            c = ws.cell(r, j + 1, h)
            c.font, c.fill, c.alignment = H["font"], H["fill"], H["align"]
        ws.row_dimensions[r].height = 48
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if isinstance(v, (float, np.floating)):
                    v = None if v != v else float(v)
                elif isinstance(v, np.integer):
                    v = int(v)
                c = ws.cell(r + 1 + i, j + 1, v)
                c.border = line
                if fmt[j]:
                    c.number_format = fmt[j]
                num = fmt[j] and not isinstance(v, str)
                c.font = Font()
                c.alignment = Alignment(horizontal="right" if num else "center" if fmt[j] else "left", vertical="top",
                                        wrap_text=not num, indent=0 if num or not j or fmt[j] else 1)
                if fills and fills.get((i, j)) is not None:
                    c.fill = OKF if fills[i, j] else NOF
                if i in bold:
                    c.font = Font(bold=True)
                    if not (fills and (i, j) in fills):
                        c.fill = HI
        if freeze:
            ws.freeze_panes = ws.cell(r + 1, 2)
        return r + len(rows) + 2

    def text(ws, r, s, bold=False, span=8, h=None):
        c = ws.cell(r, 1, s)
        c.font = Font(bold=bold)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(bold=bold)
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=span)
        if h:
            ws.row_dimensions[r].height = h
        return r + 1

    wb.remove(wb.active)
    S, ev, pats, fits, da = R["scores"], R["ev"], R["pats"], R["fits"], R["scores"]["A"]["dose"]
    e, wv = ev[EAST], ev[WEST]

    # 1 -------------------------------------------------- read me
    ws, r = sheet("Start here", "Epoetin standing order simulation: 36 cohort patients", [], [26, 110])
    for a, b in R["summary"]:
        ws.cell(r, 1, a).font = Font(bold=True)
        ws.cell(r, 1).alignment = Alignment(vertical="top", wrap_text=True)
        c = ws.cell(r, 2, b)
        c.font = Font()
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[r].height = 15.5 * max(1, math.ceil(len(b) / 112), math.ceil(len(a) / 24)) + 3
        r += 1

    # 2 -------------------------------------------------- options
    ws, r = sheet("Options", "Options against the committee's limits",
                  [f"Weeks 53 to 104 from 2 February 2026, all 36 patients and draws pooled, mean of {R['reps']} repeats. Green meets the limit, red does not.",
                   "The drug limit is Option A over the same weeks with draws as they are taken today."],
                  [58, 13, 14, 13, 15, 14, 11, 12, 12, 12, 15, 15])
    head = ["Option", "Draws 10.0 to 11.5 (%)", "Draws below 10.0 (%)", "Draws above 12.0 (%)", "Epoetin (units per patient per week)",
            "Order changes per patient per year", "Limits met (of 5)", "Draws below 9.0 (%)", "Draws above 12.5 (%)", "Mean Hgb (g/dL)",
            "Epoetin against A", "Repeat-to-repeat SD, % in range"]
    fmt = [None, "0.0", "0.0", "0.0", "#,##0", "0.0", "0", "0.0", "0.0", "0.00", "+0.0%;-0.0%;0.0%", "0.0"]

    def rows_for(items):
        rows, fills = [], {}
        for i, (n, s) in enumerate(items):
            ok = passes(s, da)
            rows.append([n, s["in_range"], s["below10"], s["above12"], s["dose"], s["changes"], sum(ok), s["below9"],
                         s["above125"], s["mean_hgb"], s["dose"] / da - 1, s["sd"]["in_range"]])
            fills.update({(i, j + 1): v for j, v in enumerate(ok)})
        return rows, fills
    lim = ["Committee limit", "at least 60", "no more than 15", "no more than 3", "no more than A", "no more than 4"] + [None] * 6
    items = [(OPTIONS[k][0], S[k]) for k in OPTIONS]
    rows, fills = rows_for(items)
    r0 = r
    r = table(ws, r, head, rows + [lim], fmt, fills, bold=[5], freeze=True)
    r = text(ws, r, "With East Valley draws moved back to the second treatment of the week", True)
    rows, fills = rows_for([(OPTIONS[k][0], R["scores_ev2"][k]) for k in OPTIONS])
    r = table(ws, r, head, rows, fmt, fills, bold=[5])
    r = text(ws, r, "Here epoetin is still compared with Option A as it runs today. Against Option A with the same draw move, the last row would be "
             f"{R['scores_ev2']['C3']['dose'] / R['scores_ev2']['A']['dose'] - 1:+.1%} and the recommended row {R['scores_ev2']['C2']['dose'] / R['scores_ev2']['A']['dose'] - 1:+.1%}.", span=12, h=18)
    ci = R["ci"]
    r = text(ws, r, f"Recommended row against Option A: in range {S['C2']['in_range'] - S['A']['in_range']:+.0f} points (90% range {ci['in_range'][0]:+.0f} to {ci['in_range'][1]:+.0f}), "
             f"below 10.0 {S['C2']['below10'] - S['A']['below10']:+.0f} points ({ci['below10'][0]:+.0f} to {ci['below10'][1]:+.0f}). Range: redrawing the 36 patients at random.", span=12, h=18)
    r = text(ws, r + 1, "The recommended order, as a nurse would use it", True)
    for t in R["nurse"]:
        r = text(ws, r, t, span=10, h=18)
    r = text(ws, r + 1, "Other small changes tried (same weeks, draws as today). A waiting rule helps every option. Option A with a wait also meets four limits, with more draws below 10.0 than the recommended order.", True, 12)
    rows, fills = rows_for(list(R["variants"].items()))
    r = table(ws, r, head, rows, fmt, fills)

    # 3 -------------------------------------------------- what if
    ws, r = sheet("What if", "Do the results hold under other assumptions?",
                  [f"Weeks 53 to 104 unless the case says otherwise. {R['sens_reps']} repeats. Same five measures."], [58, 56, 13, 13, 13, 15, 14])
    rows = []
    for c, k, s in R["sens"]:
        rows.append([c, OPTIONS[k][0], s["in_range"], s["below10"], s["above12"], s["dose"], s["changes"]])
    table(ws, r, ["Case", "Option"] + head[1:6], rows, [None, None, "0.0", "0.0", "0.0", "#,##0", "0.0"], freeze=True)

    # 4 -------------------------------------------------- patients
    ws, r = sheet("Patient values", "Fitted values and habits, by patient",
                  ["E0 = hemoglobin made per day without drug. S = most hemoglobin one dose can release. L = mean red cell life. Ranges are 5th to 95th percentile.",
                   "S, E0 and L trade off against each other in some patients, so read the ranges, not only the best value."],
                  [11, 18, 12, 10, 9, 9, 13, 9, 9, 13, 11, 12, 12, 11, 11, 12, 12, 12, 46])
    rows = []
    for k, p in pats.items():
        b, q, lg = fits[k], R["post"][k], p.log
        done = lg[lg.status == "DONE"]
        g = (done.pre_wt_kg - p.dry).groupby(done.day % 7).mean()
        rng = lambda i, f: f"{np.percentile(q[:, i], 5):{f}} to {np.percentile(q[:, i], 95):{f}}"
        rows.append([k, p.r.clinic, p.r.area, p.r.sched, p.dry, b["E0"], rng(1, ".1f"), b["S1"], b["S"], rng(3, ".0f"), b["L"], rng(0, ".0f"),
                     Q(b["L"])[0].sum() * b["E0"] / (10 * BV * p.dry), 100 * (lg.status == "MISSED").mean(), g[p.dows[0]], g[p.dows[1]],
                     None if b["step"] is None else (ORIGIN + pd.Timedelta(days=b["step"])).to_pydatetime(),
                     100 * b["lost"] if p.bleed else None, R["remarks"].get(k)])
    table(ws, r, ["Patient", "Clinic", "Area", "Schedule", "Dry weight (kg)", "E0 (g/day)", "E0 range", "S before (g)", "S now (g)", "S now range",
                  "L (days)", "L range", "Hgb with no drug (g/dL)", "Treatments missed (%)", "Fluid at 1st treatment (kg over dry)",
                  "Fluid at 2nd treatment (kg over dry)", "Response fell from", "Red cells lost in bleed (%)", "Remark"],
          rows, [None, None, None, None, "0.0", "0.00", None, "0.0", "0.0", None, "0", None, "0.0", "0.0", "0.0", "0.0", "d mmm yyyy", "0", None], freeze=True)

    # 5 -------------------------------------------------- model check
    m, t = R["fit"], R["fit_table"]
    ws, r = sheet("Model check", "How well the model matches the 2025 labs", [], [58, 16, 16, 16, 16, 16, 18])
    r = table(ws, r, ["Check", "Result", "Unit"],
              [["Labs matched", str(m["labs"]), "labs"], ["Typical error (RMS), this model", m["rmse"], "g/dL"],
               ["   East Valley", m["rmse_" + EAST], "g/dL"], ["   West Valley", m["rmse_" + WEST], "g/dL"],
               ["Typical error, MN-07 Rev B as issued (dry weight, orders as given, no events), refitted", m["rmse_mn07"], "g/dL"],
               ["Lab variation alone (options draft)", LAB_SD, "g/dL"], ["Average error", m["bias"], "g/dL"],
               ["Labs within 0.5 g/dL", m["within05"], "%"], ["Share of lab variance explained", 100 * m["r2"], "%"],
               [f"Forward test: fit to labs before 8 Sept 2025, predict the next {m['forward_n']} labs (33 patients, real doses given)", m["forward_rmse"], "g/dL"],
               ["   Same test, assuming each patient stays at the last lab", m["forward_carry"], "g/dL"],
               ["Order decisions in 2025 reproduced by the rule code for Option A", f"{R['rules'][0] - R['rules'][1]:,} of {R['rules'][0]:,}", "decisions"],
               ["Share of fluid over dry weight that sits in the blood, from the Nov 2025 check (60 minute sample)", R["f"], "L per kg"],
               ["   Same, from the 2025 labs alone", R["f_labs"], "L per kg"],
               ["   If the end-of-treatment sample were used instead (not used: still rebounding)", R["f_end"], "L per kg"]],
              [None, "0.00", None])
    r = text(ws, r, "Free run of 2025: each patient starts on 6 January 2025 and the model, with Option A, writes every lab and order for 56 weeks", True, 7)
    fr, ac = R["free"]
    r = table(ws, r, ["", "Draws 10.0 to 11.5 (%)", "Draws below 10.0 (%)", "Draws above 12.0 (%)", "Epoetin (units/patient/week)", "Order changes per patient per year", "Mean Hgb (g/dL)"],
              [[n] + [s[x] for x in ("in_range", "below10", "above12", "dose", "changes", "mean_hgb")] for n, s in (("What happened", ac), ("Model", fr))],
              [None, "0.0", "0.0", "0.0", "#,##0", "0.0", "0.00"])
    r = text(ws, r, "By patient (g/dL)", True, 7)
    r = table(ws, r, ["Patient", "Labs", "Typical error", "Average error", "Largest error", "Typical error, MN-07 as issued", "Typical error, forward test"],
              [[k, int(a.n), a.rmse, a.bias, a.worst, a.rmse_mn07, a.rmse_forward] for k, a in t.iterrows()],
              [None, "0", "0.00", "+0.00;-0.00;0.00", "0.00", "0.00", "0.00"])
    img = Image(str(R["out"] / "fig3_model_vs_labs.png"))
    img.width, img.height = 780, 450
    ws.add_image(img, "I4")

    # 6 -------------------------------------------------- East Valley
    ws, r = sheet("East Valley", "Why East Valley epoetin rose",
                  ["November to January against June to August. Units per patient per week, 18 patients in each area."], [52, 17, 17, 17, 17, 17, 17, 17])
    r = table(ws, r, ["Part of the increase", "East Valley (units)", "Share of rise (%)", "Range (units)", "West Valley (units)"],
              [["June to August 2025", e["base"], None, None, wv["base"]],
               ["Draw day moved to the first treatment (from 8 Sept 2025)", e["draw"][0], 100 * e["draw"][0] / e["rise"], f"{e['draw'][1]:,.0f} to {e['draw'][2]:,.0f}", 0],
               ["Lost drug response: DM-3281 and DM-8508 (East), DM-7188 (West)", e["resp"][0], 100 * e["resp"][0] / e["rise"], f"{e['resp'][1]:,.0f} to {e['resp'][2]:,.0f}", wv["resp"][0]],
               ["Everything else (ordinary swings of the dosing loop)", e["rest"][0], 100 * e["rest"][0] / e["rise"], f"{e['rest'][1]:,.0f} to {e['rest'][2]:,.0f}", wv["rest"][0]],
               ["November 2025 to January 2026", e["late"], 100, None, wv["late"]],
               ["Rise (%)", 100 * e["rise"] / e["base"], None, None, 100 * wv["rise"] / wv["base"]]],
              [None, "#,##0", "0", None, "#,##0"])
    r = text(ws, r, "How it was split: September to January was rerun for each patient with the draw day left at the second treatment, with the earlier drug response kept, and with both. "
             "Every other lab deviation was kept as it happened, so the rerun with neither change returns the actual labs and orders exactly. The order in which the two causes are removed matters a little, "
             "so each share is the average of both orders. Range: patient values redrawn from their uncertainty (5th to 95th percentile).", span=8, h=66)
    c = e["corners"]
    r = table(ws, r + 1, ["Rerun, November to January", "East Valley (units)", "West Valley (units)"],
              [["As it happened", c["11"], wv["corners"]["11"]], ["Draw day not moved", c["01"], wv["corners"]["01"]],
               ["No loss of response", c["10"], wv["corners"]["10"]], ["Neither", c["00"], wv["corners"]["00"]]], [None, "#,##0", "#,##0"])
    r = text(ws, r, f"What the draw day does to the lab: East Valley patients arrive {ev['weight_gap']:.1f} kg heavier at the first treatment than at the second, which makes the same blood read about {ev['reading_gap']:.1f} g/dL lower.", span=8, h=32)
    g = ev["corrected"].groupby(["area", "step", "per"])[["reported", "dry"]].mean().reset_index()
    r = text(ws, r + 1, "Average Hgb as reported, and the same labs corrected to dry weight (g/dL)", True)
    r = table(ws, r, ["Patients", "Period", "As reported", "At dry weight"],
              [[f"{a.area}, {'lost response' if a.step else 'all others'}", a.per, a.reported, a.dry] for a in g.itertuples()], [None, None, "0.0", "0.0"])
    r = text(ws, r, "Test for resistance: best-fitting lasting step in drug response for every patient, April to December 2025", True)
    r = text(ws, r, f"Kept only if response changed by more than 30% and the fit improved clearly (gain above {STEP_GAIN:.0f}). Three of 36 qualify. In the other 33 the response after September is 0.82 to 1.11 of what it was, in both areas alike.".replace("0.82 to 1.11", R["ratio_span"]), span=8, h=32)
    sc = R["scan"].sort_values("best_ratio")
    lab = D_last(R)
    r = table(ws, r, ["Patient", "Area", "Best date", "Response after / before", "Gain in fit", "Kept?", "Response after / before 8 Sept", "TSAT % / ferritin, latest"],
              [[k, a.area, a.best_date.to_pydatetime(), a.best_ratio, a.gain, "yes" if a.kept else "no", a.sep_ratio, lab.get(k)] for k, a in sc.iterrows()],
              [None, None, "d mmm yyyy", "0.00", "0", None, "0.00", None], bold=[i for i, v in enumerate(sc.kept) if v])
    r = text(ws, r, "By patient: units per week", True)
    P = ev["patients"]
    r = table(ws, r, ["Patient", "Area", "Jun to Aug", "Nov to Jan", "Change", "Nov to Jan, draw day not moved", "Nov to Jan, response not lost"],
              [[k, v["area"], v["base"], v["late"], v["late"] - v["base"], v["d"][0, 1][0], v["d"][1, 0][0]] for k, v in P.items()],
              [None, None] + ["#,##0"] * 5)
    r = text(ws, r, "Monthly figures recomputed from the log and labs (they match the pharmacy email of 5 February)", True)
    mo = ev["monthly"].round(2)
    table(ws, r, ["Month", "Epoetin, East Valley", "Epoetin, West Valley", "Hgb, East Valley", "Hgb, West Valley"],
          [[i] + list(a) for i, a in zip(mo.index, mo[[EAST, WEST, EAST + " Hgb", WEST + " Hgb"]].values)], [None, "#,##0", "#,##0", "0.0", "0.0"])

    # 7 -------------------------------------------------- pilot
    pl = R["pilot"]
    g = lambda o, a, n, c: pl[(pl.versus == o) & (pl["first"] == a[0]) & (pl["last"] == a[1]) & (pl.per_arm == n)][c].iloc[0]
    ws, r = sheet("12 week pilot", "Will 12 weeks tell us if we picked right? No.",
                  ["Switch on 2 March 2026. All 36 patients simulated under each order."], [46, 12, 12, 12, 12, 12, 12, 12, 12])
    for key, nm in (("in_range", "Draws from 10.0 to 11.5 (%)"), ("below10", "Draws below 10.0 (%)"), ("above12", "Draws above 12.0 (%)")):
        r = text(ws, r, nm + ", by weeks since the switch", True)
        r = table(ws, r, ["Order"] + [f"{a + 1}-{b}" for a, b in R["win"]],
                  [[OPTIONS[k][0]] + [s[key] for s in R["path"][k]] for k in ("A", "B", "C", "D", "C2")], [None] + ["0"] * 8, bold=[4])
    r = text(ws, r, "How often would a side-by-side pilot point the right way?", True)
    r = text(ws, r, "Half the patients on the recommended order, half on the other one, patients assigned at random, 2,000 tries. 18 per group is this cohort split in two; larger groups assume more patients like these.", span=9, h=32)
    r = table(ws, r, ["Recommended order against", "Weeks read", "Patients per group", "True gap in range (points)", "Spread of one pilot (SD)", "Points the right way (%)", "Clear-cut result (%)"],
              [[OPTIONS[x.versus][0], f"{x.first}-{x.last}", x.per_arm, x.diff, x.sd, x.right, x.clear] for x in pl.rename(columns={"first": "first", "last": "last"}).itertuples()],
              [None, None, "0", "+0.0;-0.0", "0.0", "0", "0"])
    r = text(ws, r, "Clear-cut = the recommended order ahead by more than 1.96 standard errors.", span=9)
    for t_ in R["pilot_text"]:
        r = text(ws, r, t_, span=9, h=32)

    # 8 -------------------------------------------------- by patient results
    ws, r = sheet("Options by patient", "Each option, patient by patient", ["Weeks 53 to 104, draws as taken today. Share of draws in 10.0 to 11.5, share below 10.0, share above 12.0 (%), and units per week."],
                  [12, 14] + [10] * 20)
    ks = ("A", "B", "C", "D", "C2")
    hd = ["Patient", "Area"] + [f"{'C, two changes' if k == 'C2' else k}: {n}" for k in ks for n in ("in range", "below 10", "above 12", "units")]
    rows = [[k, p.r.area] + [R["bypat"][o][k][x] for o in ks for x in ("in_range", "below10", "above12", "dose")] for k, p in pats.items()]
    table(ws, r, hd, rows, [None, None] + ["0", "0", "0", "#,##0"] * 5, freeze=True)

    # 9 -------------------------------------------------- assumptions
    ws, r = sheet("Method and assumptions", "Method and assumptions", [], [30, 115])
    for a, b in R["assume"]:
        ws.cell(r, 1, a).font = Font(bold=True)
        ws.cell(r, 1).alignment = Alignment(vertical="top", wrap_text=True)
        ws.cell(r, 2, b).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(r, 2).font = Font()
        ws.row_dimensions[r].height = 15.5 * max(1, math.ceil(len(b) / 115)) + 3
        r += 1
    wb.save(path_out)


def D_last(R):
    l = R["labs"].dropna(subset=["tsat_pct"]).sort_values("day").groupby("patient_id").tail(1)
    return {a.patient_id: f"{a.tsat_pct:.0f} / {a.ferritin_ng_ml:.0f}" for a in l.itertuples()}


REMARKS = {
    "DM-8508": "Response down since September. Catheter exit site infections (10 Sept, 2 Dec), TSAT 12 to 17, ferritin up to about 850: inflammation, not missing drug.",
    "DM-3281": "Response down since October. Heavy menses since August, ferritin 758 to 42: iron lost with blood.",
    "DM-7188": "Response down since September. IV iron order lapsed 22 Aug, ferritin 629 to 82.",
    "DM-4515": "GI bleed 11 Apr 2025, 2 units. Responds little to dose: S is low all year.",
    "DM-8152": "Hip fracture 14 May 2025, 1 unit.",
    "DM-6565": "GI bleed 10 June 2025, 2 units.",
    "DM-9348": "Access bleed 29 July 2025, not transfused.",
    "DM-2437": "On hold 2 Feb 2026. Restarts at 75% of 5,000.",
    "DM-7999": "On hold 2 Feb 2026. Restarts at 75% of 8,000.",
    "DM-6075": "Leaves treatment about 2.5 kg over dry weight.",
    "DM-5554": "Leaves treatment about 1 kg over dry weight.",
    "DM-7203": "Leaves treatment about 1 kg over dry weight.",
}
NURSE = [
    "1. At each review draw, average that Hgb with the one two weeks before. If one is missing, use the other.",
    "2. Was the order changed at either of the last two reviews? If yes, leave it alone, unless the average is above 12.5.",
    "3. Below 10.0: raise 10%.   10.0 to 11.0: no change.   Above 11.0, up to 11.5: lower 10%.   Above 11.5: lower 25%.",
    "4. Round to the nearest 1,000. If rounding puts you back where you started, move 1,000 (never under 2,000 or over 20,000).",
]


def assumptions(R):
    return [
        ("Base", "MN-07 Rev B: release on days 6 to 12 after a dose, D50 8,000 units, lifespan spread 0.20, 0.070 L/kg. E0, S and L fitted per patient."),
        ("Fluid", f"Blood volume before treatment = 0.070 x dry weight + {R['f']:.3f} L for each kg over dry weight. Measured from the 24-patient check with the 60 minute sample, because the end-of-treatment sample reads high until fluid refills the blood. The 983 labs on their own give {R['f_labs']:.2f}."),
        ("Doses", "Only doses logged as given. July to December 2024 monthly totals are spread evenly over that month's scheduled treatments. Before July 2024 each patient is assumed to have been on the July 2024 level."),
        ("Fit", "Least squares on all draws, not only review draws. Weak priors stop values that make no sense (lifespan 75 +/- 20 days, Hgb without drug 5 +/- 2.5 g/dL)."),
        ("Bleeds and transfusions", f"A bleed removes a fitted share of red cells. Each PRBC unit adds {PRBC_G:.0f} g hemoglobin (assumed, typical value). Four patients."),
        ("Loss of response", "Every patient was searched for one lasting step in S between April and December 2025. Three qualify. The step is dated from the labs, then checked against the charge nurse notes and iron labs."),
        ("Start of the simulation", "2 February 2026, with the red cells each patient has by the model, the roster orders, and the real January draws for rules that look back. Patients with lost response stay that way unless the case says otherwise."),
        ("Habits", "Attendance and pre-treatment weights from 3 Feb 2025 to 1 Feb 2026, played twice. Inpatient days count as attended at the median weight for that weekday. No new bleeds, transfusions or admissions."),
        ("Draws", "Every second week from 2 February. West Valley at the second treatment, East Valley at the first, next attended treatment if missed. New order starts the next Monday. Lab error SD 0.25 g/dL, rounded to one decimal. Every option sees the same lab errors."),
        ("Option C, missing review draw", "The draft says to use the other draw if one is missing, so the order can change on the draw two weeks before. Options A, B and D make no change without a draw."),
        ("Holds in Options C and D", "Neither has a hold in the draft, so none was added. The two patients on hold on 2 February restart at 75% of the earlier order at the first draw below 11.0."),
        ("Wait rule (change 2)", "Counts from the last change made after 2 February 2026. It does not stop a restart. If the two-draw average is above 12.5 the order is lowered without waiting."),
        ("Order changes", "Counted when the order is actually different from the week before. A rounded change that lands on the same order does not count."),
        ("Not in the model", "Iron stores, infection and transfusion decisions are not simulated. Neither is any harm from high Hgb or high dose. New events will happen in real patients and will cost some of the gain under every option."),
    ]


# ----------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Patient model and epoetin order simulator")
    ap.add_argument("inputs", help="folder with the input files")
    ap.add_argument("--out", default="anemia_results", help="folder for the results")
    ap.add_argument("--reps", type=int, default=200, help="repeats for the main options table (at least 20)")
    a = ap.parse_args()
    if a.reps < 20:
        sys.exit("The options draft asks for at least 20 repeats")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    D = load(a.inputs)
    ff = fluid_fraction(D["fluid"])
    f = ff["h3"][0]
    print(f"Fluid share in blood {f:.3f} L/kg. Fitting {len(D['ros'])} patients ...", flush=True)
    pats, fits, scan = fit_all(D, f)
    for k, p in pats.items():
        p._lost, p._step = fits[k]["lost"], fits[k]["step"]
    rules = check_rules(pats)
    ft, fs = check_fit(D, pats, fits, f)
    print(f"Typical error {fs['rmse']:.2f} g/dL. Rule check: {rules[1]} of {rules[0]} 2025 orders differ.", flush=True)
    grid = np.arange(0.10, 0.36, 0.02)                         # fluid share the labs alone prefer
    sse = []
    for g in grid:
        t = 0
        for k, p in pats.items():
            q = Patient(k, D, g)
            t += min(q.solve(L, fits[k]["lost"], fits[k]["step"])[0] for L in np.arange(45, 126, 10))
        sse.append(t)
    c = np.polyfit(grid, sse, 2)
    f_labs = -c[1] / (2 * c[0])

    nz = noise_for(pats, a.reps, 108)
    print("Running options ...", flush=True)
    runs = {k: run_options(pats, fits, OPTIONS[k][1], nz) for k in OPTIONS}
    S = {k: score(o) for k, o in runs.items()}
    S2 = {k: score(run_options(pats, fits, OPTIONS[k][1], nz, ev_pos=2)) for k in OPTIONS}
    V = {k: score(run_options(pats, fits, r, nz)) for k, r in VARIANTS.items()}
    bypat = {k: {p: score({p: runs[k][p]}) for p in pats} for k in ("A", "B", "C", "D", "C2")}
    ci = {m: patient_ci(runs["C2"], runs["A"], m) for m in ("in_range", "below10")}
    rng = np.random.default_rng(5)
    sens = sensitivity(D, f, pats, fits, 60, rng)
    free = free_run_2025(pats, fits, nz)
    print("East Valley and pilot ...", flush=True)
    th = {k: posterior(p, fits[k], 200, rng) for k, p in pats.items()}
    post = {k: np.array([[L, b[0], b[1], b[-1]] for L, b in v]) for k, v in th.items()}
    ev = east_valley(D, pats, fits, th)
    win, path, pl = pilot(pats, fits, nz)
    figures(out, win, path, ev, pats, fits, runs)

    s33 = scan[~scan.kept]
    get = lambda o, x, y, n, c: float(pl[(pl.versus == o) & (pl["first"] == x) & (pl["last"] == y) & (pl.per_arm == n)][c].iloc[0])
    e = ev[EAST]
    R = dict(scores=S, scores_ev2=S2, variants=V, sens=sens, sens_reps=60, reps=a.reps, pats=pats, fits=fits, post=post, scan=scan,
             fit=fs, fit_table=ft, rules=rules, f=f, f_end=ff["h2"][0], f_labs=f_labs, free=free, ev=ev, win=win, path=path, pilot=pl,
             bypat=bypat, ci=ci, out=out, nurse=NURSE, remarks=REMARKS, labs=D["labs"],
             ratio_span=f"{s33.sep_ratio.min():.2f} to {s33.sep_ratio.max():.2f}")
    R["assume"] = assumptions(R)
    R["pilot_text"] = [
        f"Twelve weeks is about the life of one generation of red cells (average L {np.mean([b['L'] for b in fits.values()]):.0f} days) and only three review draws. Most cells counted in the pilot were made under the old orders.",
        f"What would tell: run 12 months, ignore the first 6, read weeks 27 to 52. With this cohort split in two, that points the right way {get('A', 27, 52, 18, 'right'):.0f}% of the time against Option A but is clear-cut only {get('A', 27, 52, 18, 'clear'):.0f}%. With 54 patients per group it is clear-cut {get('A', 27, 52, 54, 'clear'):.0f}%.",
    ]
    R["summary"] = [
        ("Take", "Option C with two changes: (1) when it calls for a change, move at least 1,000 units; (2) after a change, wait 12 weeks before the next one. "
                 f"It meets four of the five limits. The miss is draws below 10.0: {S['C2']['below10']:.0f}% against a limit of 15% (Option A: {S['A']['below10']:.0f}%)."),
        ("As drafted", f"None of A to D meets all five. D keeps the most draws in range ({S['D']['in_range']:.0f}%) but misses the other four limits. B is the worst ({S['B']['in_range']:.0f}% in range, {S['B']['above12']:.0f}% above 12.0). "
                       "C leaves orders under 5,000 stuck, because a 10% change rounds back to the same order."),
        ("To meet all five", f"Also stop lowering until the average is above 11.5, and move East Valley draws back to the second treatment: {S2['C3']['in_range']:.0f}% in range, {S2['C3']['below10']:.0f}% below 10.0, {S2['C3']['above12']:.1f}% above 12.0."),
        ("East Valley", f"Not spreading resistance. Of the rise of {e['rise']:,.0f} units, {100 * e['draw'][0] / e['rise']:.0f}% is the September move of the draw to the first treatment, {100 * e['resp'][0] / e['rise']:.0f}% is two patients with a known cause (DM-3281, DM-8508), {100 * e['rest'][0] / e['rise']:.0f}% is ordinary swings."),
        ("12 week pilot", f"No. At 12 weeks the recommended order and Option A look the same, and a split pilot picks the right one {get('A', 1, 12, 18, 'right'):.0f}% of the time. Read weeks 27 to 52 of a 12 month run."),
        ("Model against 2025", f"Typical error {fs['rmse']:.2f} g/dL over {fs['labs']} labs (lab variation alone is 0.25). Left to run 2025 by itself, it gives {free[0]['in_range']:.0f}% in range and {free[0]['dose']:,.0f} units a week; actual {free[1]['in_range']:.0f}% and {free[1]['dose']:,.0f}."),
        ("", ""),
        ("Options", "The four options and the changed versions against the limits, the nurse steps, and other changes tried."),
        ("What if", "The same table under other assumptions, year one, and a bleed test."),
        ("Patient values", "Each patient's fitted values, ranges and habits."),
        ("Model check", "Match to the 2025 labs, forward test, free run of 2025, by patient."),
        ("East Valley", "What the increase is made of, the test for resistance, by patient."),
        ("12 week pilot", "What each order looks like over time, and what length of trial would tell."),
        ("Options by patient", "Every option for every patient."),
        ("Method and assumptions", "What was assumed where the files did not say."),
    ]
    workbook(out / "anemia_results.xlsx", R)
    js = dict(scores=S, scores_ev2=S2, variants=V, sens=[(c, k, {x: v for x, v in s.items() if x != "sd"}) for c, k, s in sens], ci=ci,
              fit={k: float(v) for k, v in fs.items()}, rules=[int(x) for x in rules], f=f, f_labs=f_labs, free=free,
              ev={k: ev[k] for k in (EAST, WEST, "reading_gap", "weight_gap", "order_mismatches")}, path=path,
              pilot=pl.to_dict("records"))
    (out / "results.json").write_text(json.dumps(js, indent=1, default=float))
    for k in OPTIONS:
        s = S[k]
        print(f"{OPTIONS[k][0]:58s} in {s['in_range']:5.1f}  <10 {s['below10']:5.1f}  >12 {s['above12']:5.1f}  {s['dose']:7,.0f} u/wk  {s['changes']:4.1f} changes/yr")
    print("Results written to", out)


if __name__ == "__main__":
    main()
