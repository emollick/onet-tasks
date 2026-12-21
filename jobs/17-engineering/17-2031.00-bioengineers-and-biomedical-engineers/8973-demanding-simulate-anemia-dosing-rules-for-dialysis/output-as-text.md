# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## anemia\_model.py

[Open the file](output/anemia_model.py) · Python code, 72 KB

```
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

… (the rest is in the original file)
```

## anemia\_results.xlsx

[Open the file](output/anemia_results.xlsx) · Excel workbook, 155 KB

**Sheet: Start here**

| Epoetin standing order simulation: 36 cohort patients |   |
|---|---|
| Take | Option C with two changes: (1) when it calls for a change, move at least 1,000 units; (2) after a change, wait 12 weeks before the next one. It meets four of the five limits. The miss is draws below 10.0: 23% against a limit of 15% (Option A: 34%). |
| As drafted | None of A to D meets all five. D keeps the most draws in range (65%) but misses the other four limits. B is the worst (28% in range, 31% above 12.0). C leaves orders under 5,000 stuck, because a 10% change rounds back to the same order. |
| To meet all five | Also stop lowering until the average is above 11.5, and move East Valley draws back to the second treatment: 77% in range, 14% below 10.0, 2.3% above 12.0. |
| East Valley | Not spreading resistance. Of the rise of 4,181 units, 52% is the September move of the draw to the first treatment, 33% is two patients with a known cause (DM-3281, DM-8508), 15% is ordinary swings. |
| 12 week pilot | No. At 12 weeks the recommended order and Option A look the same, and a split pilot picks the right one 47% of the time. Read weeks 27 to 52 of a 12 month run. |
| Model against 2025 | Typical error 0.30 g/dL over 983 labs (lab variation alone is 0.25). Left to run 2025 by itself, it gives 60% in range and 14,005 units a week; actual 61% and 14,210. |
| Options | The four options and the changed versions against the limits, the nurse steps, and other changes tried. |
| What if | The same table under other assumptions, year one, and a bleed test. |
| Patient values | Each patient's fitted values, ranges and habits. |
| Model check | Match to the 2025 labs, forward test, free run of 2025, by patient. |
| East Valley | What the increase is made of, the test for resistance, by patient. |
| 12 week pilot | What each order looks like over time, and what length of trial would tell. |
| Options by patient | Every option for every patient. |
| Method and assumptions | What was assumed where the files did not say. |

**Sheet: Options**

| Options against the committee's limits |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 53 to 104 from 2 February 2026, all 36 patients and draws pooled, mean of 200 repeats. Green meets the limit, red does not. |   |   |   |   |   |   |   |   |   |   |   |
| The drug limit is Option A over the same weeks with draws as they are taken today. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Draws 10.0 to 11.5 (%) | Draws below 10.0 (%) | Draws above 12.0 (%) | Epoetin (units per patient per week) | Order changes per patient per year | Limits met (of 5) | Draws below 9.0 (%) | Draws above 12.5 (%) | Mean Hgb (g/dL) | Epoetin against A | Repeat-to-repeat SD, % in range |
| A. Current order (SO-112) | 54.7027 | 33.7245 | 5.9457 | 17301.4 | 7.7 | 1 | 11.3777 | 2.8821 | 10.2964 | 0 | 2.3129 |
| B. Fast response | 28.463 | 33.3804 | 30.6859 | 27927.9 | 13.6781 | 0 | 15.437 | 23.9967 | 11.1054 | 0.6142 | 1.768 |
| C. Small steps | 52.4359 | 45.7033 | 0.481 | 15593.5 | 1.0637 | 3 | 16.3408 | 0.0554 | 9.8795 | -0.0987 | 2.4412 |
| D. Look ahead | 64.9946 | 22.3696 | 4.9728 | 18107 | 6.5982 | 1 | 3.7478 | 1.9071 | 10.6031 | 0.0466 | 1.8155 |
| C with change 1 only (move at least 1,000) | 60.7658 | 27.0255 | 5.5766 | 17068 | 5.4922 | 2 | 5.0549 | 2.125 | 10.4762 | -0.0135 | 1.6288 |
| C with changes 1 and 2 (then wait 12 weeks) | 72.169 | 22.575 | 1.856 | 16942.5 | 2.1842 | 4 | 2.1543 | 0.5652 | 10.4332 | -0.0207 | 1.4335 |
| C with changes 1 and 2, and no lowering until above 11.5 | 76.531 | 16.0707 | 2.2429 | 17829.5 | 1.2618 | 3 | 1.6962 | 0.613 | 10.6206 | 0.0305 | 1.2931 |
| Committee limit | at least 60 | no more than 15 | no more than 3 | no more than A | no more than 4 |   |   |   |   |   |   |
| With East Valley draws moved back to the second treatment of the week |   |   |   |   |   |   |   |   |   |   |   |
| Option | Draws 10.0 to 11.5 (%) | Draws below 10.0 (%) | Draws above 12.0 (%) | Epoetin (units per patient per week) | Order changes per patient per year | Limits met (of 5) | Draws below 9.0 (%) | Draws above 12.5 (%) | Mean Hgb (g/dL) | Epoetin against A | Repeat-to-repeat SD, % in range |
| A. Current order (SO-112) | 56.1898 | 32.4612 | 5.75 | 16429.9 | 7.7636 | 1 | 11.2336 | 2.6214 | 10.307 | -0.0504 | 2.4619 |
| B. Fast response | 30.7653 | 31.2812 | 30.2194 | 26510 | 13.6717 | 0 | 14.3769 | 23.6236 | 11.1207 | 0.5322 | 2.1162 |
| C. Small steps | 54.5487 | 43.8556 | 0.3583 | 14838.9 | 0.8744 | 3 | 15.8228 | 0.0438 | 9.9147 | -0.1423 | 2.8814 |
| D. Look ahead | 66.6411 | 20.6548 | 4.8518 | 17205.2 | 6.5029 | 2 | 3.5361 | 1.7298 | 10.6231 | -0.0056 | 1.7008 |
| C with change 1 only (move at least 1,000) | 62.0274 | 26.3266 | 5.1882 | 16229.4 | 5.524 | 2 | 4.953 | 1.9606 | 10.4724 | -0.062 | 1.7601 |
| C with changes 1 and 2 (then wait 12 weeks) | 72.6067 | 22.1619 | 1.6783 | 16099.4 | 2.189 | 4 | 2.6461 | 0.3321 | 10.4309 | -0.0695 | 1.3909 |
| C with changes 1 and 2, and no lowering until above 11.5 | 77.1559 | 14.4825 | 2.3293 | 16942.5 | 1.2731 | 5 | 1.7112 | 0.4032 | 10.6455 | -0.0207 | 1.224 |
| Here epoetin is still compared with Option A as it runs today. Against Option A with the same draw move, the last row would be +3.1% and the recommended row -2.0%. |   |   |   |   |   |   |   |   |   |   |   |
| Recommended row against Option A: in range +17 points (90% range +14 to +21), below 10.0 -11 points (-13 to -9). Range: redrawing the 36 patients at random. |   |   |   |   |   |   |   |   |   |   |   |
| The recommended order, as a nurse would use it |   |   |   |   |   |   |   |   |   |   |   |
| 1. At each review draw, average that Hgb with the one two weeks before. If one is missing, use the other. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Was the order changed at either of the last two reviews? If yes, leave it alone, unless the average is above 12.5. |   |   |   |   |   |   |   |   |   |   |   |
| 3. Below 10.0: raise 10%.   10.0 to 11.0: no change.   Above 11.0, up to 11.5: lower 10%.   Above 11.5: lower 25%. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Round to the nearest 1,000. If rounding puts you back where you started, move 1,000 (never under 2,000 or over 20,000). |   |   |   |   |   |   |   |   |   |   |   |
| Other small changes tried (same weeks, draws as today). A waiting rule helps every option. Option A with a wait also meets four limits, with more draws below 10.0 than the recommended order. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Draws 10.0 to 11.5 (%) | Draws below 10.0 (%) | Draws above 12.0 (%) | Epoetin (units per patient per week) | Order changes per patient per year | Limits met (of 5) | Draws below 9.0 (%) | Draws above 12.5 (%) | Mean Hgb (g/dL) | Epoetin against A | Repeat-to-repeat SD, % in range |
| A, wait 8 weeks after a change | 64.6723 | 29.2027 | 1.7826 | 16808 | 3.8332 | 4 | 6.8549 | 0.4109 | 10.3027 | -0.0285 | 1.8687 |
| A, wait 12 weeks after a change | 65.6451 | 29.4533 | 1.2641 | 16665 | 2.9533 | 4 | 6.3804 | 0.2049 | 10.2871 | -0.0368 | 1.861 |
| B, wait 8 weeks after a change | 63.4337 | 17.1315 | 6.9625 | 19498.1 | 4.644 | 1 | 4.8467 | 2.3266 | 10.7897 | 0.127 | 1.6942 |
| B, wait 12 weeks after a change | 64.9451 | 17.3565 | 5.631 | 19201.9 | 3.4275 | 2 | 4.2543 | 1.3772 | 10.767 | 0.1098 | 1.7954 |
| D, wait 8 weeks after a change | 66.7929 | 20.9353 | 4.4408 | 18061.9 | 4.1076 | 1 | 2.6516 | 1.544 | 10.6179 | 0.044 | 1.8818 |
| D, wait 12 weeks after a change | 64.3359 | 22.0098 | 5.4652 | 18068.7 | 3.1408 | 2 | 3.0239 | 1.9734 | 10.62 | 0.0443 | 2.0828 |
| C, wait 12 weeks only (orders under 5,000 still stuck) | 59.2826 | 39.0185 | 0.4435 | 15986.1 | 0.6878 | 3 | 9.3391 | 0.0783 | 10.0521 | -0.076 | 2.0363 |
| C, at least 1,000, wait 8 weeks | 70.387 | 22.8995 | 2.3598 | 16969.5 | 2.8382 | 4 | 2.2978 | 0.7212 | 10.4543 | -0.0192 | 1.3844 |
| C, at least 1,000, wait 12 weeks with no exception above 12.5 | 71.8418 | 22.3109 | 2.4098 | 16977.2 | 2.1768 | 4 | 1.8065 | 1.0125 | 10.4527 | -0.0187 | 1.4439 |
| C, at least 1,000, no lowering until above 11.5, no wait | 66.6424 | 18.8853 | 6.8212 | 18049 | 3.3672 | 2 | 2.5522 | 2.9636 | 10.6885 | 0.0432 | 1.8011 |
| C, at least 1,000, no lowering until above 11.5, wait 8 weeks | 73.6989 | 16.8049 | 3.5853 | 17906.5 | 1.7567 | 2 | 1.6288 | 1.2245 | 10.6417 | 0.035 | 1.4277 |

**Sheet: What if**

| Do the results hold under other assumptions? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Weeks 53 to 104 unless the case says otherwise. 60 repeats. Same five measures. |   |   |   |   |   |   |
| Case | Option | Draws 10.0 to 11.5 (%) | Draws below 10.0 (%) | Draws above 12.0 (%) | Epoetin (units per patient per week) | Order changes per patient per year |
| Base case (fewer repeats) | A. Current order (SO-112) | 54.5163 | 33.8569 | 5.9928 | 17312.6 | 7.7472 |
| Base case (fewer repeats) | B. Fast response | 28.3949 | 33.4438 | 30.6395 | 27882.4 | 13.6764 |
| Base case (fewer repeats) | C. Small steps | 52.2844 | 45.9493 | 0.4366 | 15583.5 | 1.0449 |
| Base case (fewer repeats) | D. Look ahead | 65.1576 | 22.2554 | 4.913 | 18093.5 | 6.6032 |
| Base case (fewer repeats) | C with changes 1 and 2 (then wait 12 weeks) | 72.1214 | 22.5453 | 1.8877 | 16959.6 | 2.1778 |
| Base case (fewer repeats) | C with changes 1 and 2, and no lowering until above 11.5 | 76.5634 | 16.0851 | 2.2482 | 17853.7 | 1.2463 |
| East Valley draws moved back to the second treatment | A. Current order (SO-112) | 56.1907 | 32.6258 | 5.6273 | 16432.3 | 7.7866 |
| East Valley draws moved back to the second treatment | B. Fast response | 30.1276 | 31.7305 | 30.434 | 26568.6 | 13.7718 |
| East Valley draws moved back to the second treatment | C. Small steps | 54.1448 | 44.3344 | 0.3319 | 14836 | 0.8819 |
| East Valley draws moved back to the second treatment | D. Look ahead | 66.849 | 20.5215 | 4.8742 | 17176.8 | 6.5269 |
| East Valley draws moved back to the second treatment | C with changes 1 and 2 (then wait 12 weeks) | 72.4289 | 22.221 | 1.7524 | 16117.3 | 2.2093 |
| East Valley draws moved back to the second treatment | C with changes 1 and 2, and no lowering until above 11.5 | 77.128 | 14.3964 | 2.3997 | 16970.9 | 1.2796 |
| Patient values drawn from their uncertainty, not best fit | A. Current order (SO-112) | 55.4402 | 33.2971 | 5.904 | 17415.7 | 7.6394 |
| Patient values drawn from their uncertainty, not best fit | B. Fast response | 29.442 | 33.0344 | 29.9783 | 27953.9 | 13.5796 |
| Patient values drawn from their uncertainty, not best fit | C. Small steps | 52.0851 | 46.2989 | 0.4076 | 15681.3 | 0.9981 |
| Patient values drawn from their uncertainty, not best fit | D. Look ahead | 65.3913 | 22.1685 | 4.8243 | 18189.7 | 6.5611 |
| Patient values drawn from their uncertainty, not best fit | C with changes 1 and 2 (then wait 12 weeks) | 72.125 | 22.4094 | 1.962 | 17045.8 | 2.213 |
| Patient values drawn from their uncertainty, not best fit | C with changes 1 and 2, and no lowering until above 11.5 | 76.6649 | 15.8913 | 2.3678 | 17909.6 | 1.2648 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | A. Current order (SO-112) | 52.9511 | 35.0272 | 6.1178 | 17358.1 | 8.1083 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | B. Fast response | 28.0543 | 33.7083 | 30.7717 | 28183.8 | 13.7273 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | C. Small steps | 49.1033 | 48.9076 | 0.4656 | 15476.2 | 1.2574 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | D. Look ahead | 63.2772 | 23.2337 | 5.2953 | 18084 | 6.7981 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | C with changes 1 and 2 (then wait 12 weeks) | 69.5761 | 24.308 | 2.1322 | 16945.9 | 2.4282 |
| Hgb also wanders slowly (SD 0.2 g/dL, lasting months) | C with changes 1 and 2, and no lowering until above 11.5 | 73.7301 | 17.5725 | 2.6123 | 17749 | 1.4843 |
| Three patients with lost response left out | A. Current order (SO-112) | 56.1778 | 31.1302 | 6.5479 | 14270 | 8.3449 |
| Three patients with lost response left out | B. Fast response | 27.694 | 30.9541 | 33.4541 | 25538.5 | 14.7121 |
| Three patients with lost response left out | C. Small steps | 53.4521 | 44.618 | 0.477 | 12375.6 | 1.1263 |
| Three patients with lost response left out | D. Look ahead | 67.5693 | 18.747 | 5.3662 | 14992 | 7.0616 |
| Three patients with lost response left out | C with changes 1 and 2 (then wait 12 weeks) | 75.2197 | 18.9529 | 2.0625 | 13904.1 | 2.3596 |
| Three patients with lost response left out | C with changes 1 and 2, and no lowering until above 11.5 | 80.0713 | 11.8963 | 2.4565 | 14876.9 | 1.3465 |
| Three patients regain their earlier response | A. Current order (SO-112) | 54.654 | 31.4601 | 7.7011 | 14747.6 | 8.6134 |
| Three patients regain their earlier response | B. Fast response | 28.1703 | 30.6649 | 33.0217 | 25773.4 | 14.5523 |
| Three patients regain their earlier response | C. Small steps | 53.6739 | 44.5127 | 0.4366 | 12551.4 | 1.1694 |
| Three patients regain their earlier response | D. Look ahead | 68.2699 | 18.3388 | 5.163 | 15169.2 | 7.0278 |
| Three patients regain their earlier response | C with changes 1 and 2 (then wait 12 weeks) | 76.3261 | 18.0652 | 1.9348 | 14085.1 | 2.2856 |
| Three patients regain their earlier response | C with changes 1 and 2, and no lowering until above 11.5 | 81.1975 | 11.1141 | 2.3116 | 15055.3 | 1.2639 |
| D50 = 5,000 units, patients refitted | A. Current order (SO-112) | 55.5308 | 33.6993 | 5.4728 | 17628.8 | 7.6324 |
| D50 = 5,000 units, patients refitted | B. Fast response | 31.0272 | 34.8351 | 25.8768 | 29559.8 | 13.7597 |
| D50 = 5,000 units, patients refitted | C. Small steps | 52.5815 | 45.6957 | 0.4982 | 15700.2 | 1.0722 |
| D50 = 5,000 units, patients refitted | D. Look ahead | 66.1649 | 21.9583 | 4.4438 | 18396 | 6.4463 |
| D50 = 5,000 units, patients refitted | C with changes 1 and 2 (then wait 12 weeks) | 71.0851 | 23.0453 | 2.2446 | 17018.2 | 2.2449 |
| D50 = 5,000 units, patients refitted | C with changes 1 and 2, and no lowering until above 11.5 | 75.4094 | 16.9674 | 2.4746 | 17911.8 | 1.3588 |
| D50 = 12,000 units, patients refitted | A. Current order (SO-112) | 55.5199 | 33.1975 | 5.6612 | 17061.2 | 7.681 |
| D50 = 12,000 units, patients refitted | B. Fast response | 27.0109 | 32.6159 | 33.3696 | 26585.7 | 13.7435 |
| D50 = 12,000 units, patients refitted | C. Small steps | 52.4728 | 45.8297 | 0.3714 | 15529.4 | 0.987 |
| D50 = 12,000 units, patients refitted | D. Look ahead | 65.0598 | 22.2228 | 5.1721 | 17904.6 | 6.6532 |
| D50 = 12,000 units, patients refitted | C with changes 1 and 2 (then wait 12 weeks) | 72.8714 | 22.1014 | 1.5652 | 16928 | 2.1398 |
| D50 = 12,000 units, patients refitted | C with changes 1 and 2, and no lowering until above 11.5 | 77.5924 | 15.2844 | 1.9656 | 17775 | 1.1792 |
| Year one instead (weeks 1 to 52) | A. Current order (SO-112) | 55.0362 | 34.2699 | 5.038 | 17222.9 | 7.9412 |
| Year one instead (weeks 1 to 52) | B. Fast response | 42.8406 | 28.3859 | 19.3696 | 22844.4 | 14.2755 |
| Year one instead (weeks 1 to 52) | C. Small steps | 57.0018 | 36.6159 | 2.8605 | 16324.3 | 2.1968 |
| Year one instead (weeks 1 to 52) | D. Look ahead | 62.7736 | 23.5435 | 5.9928 | 18177.2 | 6.6227 |
| Year one instead (weeks 1 to 52) | C with changes 1 and 2 (then wait 12 weeks) | 64.1214 | 27.0851 | 4.0851 | 17030.2 | 2.8287 |
| Year one instead (weeks 1 to 52) | C with changes 1 and 2, and no lowering until above 11.5 | 67.5797 | 21.8062 | 4.5127 | 17663.9 | 2.019 |
| No bleed, weeks 57 to 80, 32 patients without a 2025 bleed | A. Current order (SO-112) | 54.4872 | 34.412 | 5.5438 | 17076 | 7.6522 |
| No bleed, weeks 57 to 80, 32 patients without a 2025 bleed | C with changes 1 and 2 (then wait 12 weeks) | 69.9779 | 25.2387 | 1.0433 | 16555.3 | 2.3326 |
| No bleed, weeks 57 to 80, 32 patients without a 2025 bleed | C with changes 1 and 2, and no lowering until above 11.5 | 74.527 | 18.4218 | 1.6048 | 17340.7 | 1.3767 |

… (3 more rows in the original file)

**Sheet: Patient values**

| Fitted values and habits, by patient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E0 = hemoglobin made per day without drug. S = most hemoglobin one dose can release. L = mean red cell life. Ranges are 5th to 95th percentile. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S, E0 and L trade off against each other in some patients, so read the ranges, not only the best value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient | Clinic | Area | Schedule | Dry weight (kg) | E0 (g/day) | E0 range | S before (g) | S now (g) | S now range | L (days) | L range | Hgb with no drug (g/dL) | Treatments missed (%) | Fluid at 1st treatment (kg over dry) | Fluid at 2nd treatment (kg over dry) |
| DM-2329 | Mesa Dobson | East Valley | TTS | 82.1 | 4.8234 | 3.6 to 6.0 | 25.3148 | 25.3148 | 20 to 30 | 84 | 73 to 97 | 7.0501 | 14.2857 | 3.0857 | 2.0708 |
| DM-4515 | Mesa Dobson | East Valley | TTS | 64.1 | 3.5036 | 3.1 to 4.5 | 7.1866 | 7.1866 | 5 to 10 | 106 | 88 to 118 | 8.2769 | 3.5714 | 3.0574 | 2.2278 |
| DM-6075 | Mesa Dobson | East Valley | MWF | 54.6 | 2.4808 | 1.8 to 3.4 | 35.5779 | 35.5779 | 31 to 41 | 75 | 64 to 85 | 4.8681 | 16.0714 | 5.3205 | 5.2312 |
| DM-6279 | Mesa Dobson | East Valley | MWF | 75.2 | 3.7867 | 2.4 to 5.6 | 20.7365 | 20.7365 | 17 to 26 | 86 | 64 to 106 | 6.1865 | 1.1905 | 3.5836 | 2.6291 |
| DM-6315 | Mesa Dobson | East Valley | TTS | 95.7 | 5.3838 | 4.3 to 6.8 | 32.683 | 32.683 | 28 to 39 | 73 | 61 to 82 | 5.8668 | 5.3571 | 4.0963 | 2.8593 |
| DM-7617 | Mesa Dobson | East Valley | MWF | 94.9 | 5.9483 | 5.3 to 7.1 | 72.4972 | 72.4972 | 63 to 82 | 60 | 55 to 64 | 5.3725 | 19.0476 | 4.7111 | 3.5311 |
| DM-7781 | Mesa Dobson | East Valley | MWF | 59.5 | 2.3154 | 1.7 to 3.0 | 30.0571 | 30.0571 | 27 to 33 | 87 | 79 to 94 | 4.8366 | 1.1905 | 1.8964 | 1.3444 |
| DM-8508 | Mesa Dobson | East Valley | TTS | 75.7 | 3.1984 | 2.4 to 4.1 | 38.6511 | 16.9658 | 13 to 21 | 84 | 76 to 94 | 5.0701 | 0.5952 | 3.7218 | 2.8054 |
| DM-8684 | Mesa Dobson | East Valley | TTS | 78.4 | 1.7354 | 0.7 to 2.7 | 53.8065 | 53.8065 | 48 to 60 | 69 | 64 to 76 | 2.1818 | 5.9524 | 3.1538 | 2.3173 |
| DM-3281 | Gilbert Val Vista | East Valley | MWF | 65.5 | 3.0773 | 2.0 to 4.5 | 25.1536 | 14.0794 | 10 to 18 | 69 | 58 to 79 | 4.6311 | 1.1905 | 2.9268 | 1.9852 |
| DM-3492 | Gilbert Val Vista | East Valley | TTS | 76.1 | 2.5248 | 1.9 to 3.2 | 29.341 | 29.341 | 24 to 34 | 90 | 79 to 103 | 4.2656 | 16.0714 | 2.9222 | 2.2878 |
| DM-3955 | Gilbert Val Vista | East Valley | TTS | 97.5 | 6.9918 | 5.5 to 9.6 | 35.6006 | 35.6006 | 28 to 45 | 61 | 52 to 70 | 6.2491 | 2.9762 | 4.5302 | 3.3389 |
| DM-5547 | Gilbert Val Vista | East Valley | MWF | 90.5 | 4.2343 | 2.4 to 7.8 | 25.8313 | 25.8313 | 19 to 36 | 87 | 58 to 109 | 5.8151 | 1.7857 | 3.4679 | 2.2944 |
| DM-7297 | Gilbert Val Vista | East Valley | MWF | 81.1 | 2.8675 | 1.4 to 4.6 | 46.1429 | 46.1429 | 34 to 59 | 84 | 73 to 91 | 4.243 | 5.9524 | 3.5833 | 2.5679 |
| DM-7697 | Gilbert Val Vista | East Valley | MWF | 78.4 | 3.1207 | 1.9 to 5.0 | 29.3195 | 29.3195 | 22 to 39 | 67 | 49 to 82 | 3.8099 | 2.9762 | 3.3148 | 2.3727 |
| DM-8722 | Gilbert Val Vista | East Valley | TTS | 66.5 | 3.9552 | 3.4 to 4.7 | 30.3872 | 30.3872 | 26 to 35 | 76 | 67 to 82 | 6.4575 | 15.4762 | 3.1543 | 2.626 |
| DM-9216 | Gilbert Val Vista | East Valley | TTS | 90.2 | 4.0716 | 3.0 to 5.5 | 70.338 | 70.338 | 60 to 80 | 65 | 58 to 70 | 4.1916 | 17.8571 | 4.6356 | 3.6833 |
| DM-9452 | Gilbert Val Vista | East Valley | MWF | 69.4 | 5.3258 | 4.1 to 6.7 | 22.3135 | 22.3135 | 18 to 27 | 65 | 55 to 76 | 7.1259 | 5.9524 | 3.2471 | 2.3941 |
| DM-2334 | Glendale Northern | West Valley | MWF | 84.9 | 4.1677 | 3.3 to 5.1 | 43.807 | 43.807 | 37 to 48 | 64 | 61 to 70 | 4.4882 | 20.8333 | 3.4822 | 2.475 |
| DM-2437 | Glendale Northern | West Valley | MWF | 78.5 | 4.7792 | 4.0 to 5.4 | 45.3275 | 45.3275 | 42 to 49 | 62 | 61 to 64 | 5.3924 | 8.3333 | 3.1306 | 2.4706 |
| DM-2902 | Glendale Northern | West Valley | MWF | 80.7 | 4.3802 | 3.7 to 5.1 | 30.4586 | 30.4586 | 28 to 33 | 77 | 73 to 82 | 5.9705 | 1.1905 | 3.3786 | 2.4436 |
| DM-3940 | Glendale Northern | West Valley | TTS | 81.2 | 6.2803 | 5.0 to 8.2 | 27.1552 | 27.1552 | 17 to 34 | 63 | 52 to 79 | 6.961 | 2.9762 | 3.4453 | 2.4096 |
| DM-5554 | Glendale Northern | West Valley | TTS | 72 | 3.0763 | 2.6 to 3.9 | 13.4971 | 13.4971 | 11 to 17 | 107 | 85 to 124 | 6.531 | 8.3333 | 5.168 | 4.638 |
| DM-7203 | Glendale Northern | West Valley | MWF | 68.3 | 2.7024 | 1.9 to 3.5 | 47.2156 | 47.2156 | 42 to 52 | 86 | 79 to 94 | 4.8611 | 17.2619 | 4.7933 | 4.317 |
| DM-9210 | Glendale Northern | West Valley | MWF | 92.1 | 3.3903 | 2.1 to 5.3 | 50.0319 | 50.0319 | 41 to 59 | 62 | 55 to 70 | 3.2604 | 4.1667 | 4.7212 | 3.52 |
| DM-9231 | Glendale Northern | West Valley | MWF | 82.9 | 4.9185 | 4.2 to 5.9 | 24.1632 | 24.1632 | 22 to 27 | 73 | 67 to 82 | 6.1873 | 14.881 | 3.8556 | 3.0404 |
| DM-9416 | Glendale Northern | West Valley | MWF | 80.8 | 7.8132 | 6.3 to 9.9 | 39.2785 | 39.2785 | 29 to 49 | 50 | 40 to 61 | 6.907 | 2.381 | 3.1407 | 2.14 |
| DM-2543 | Maryvale | West Valley | TTS | 87.7 | 4.5287 | 3.5 to 5.5 | 24.3059 | 24.3059 | 21 to 27 | 89 | 79 to 100 | 6.5655 | 1.7857 | 4.0518 | 2.8327 |
| DM-3127 | Maryvale | West Valley | TTS | 73.7 | 3.6791 | 3.2 to 4.4 | 52.8856 | 52.8856 | 48 to 58 | 72 | 67 to 76 | 5.1346 | 13.6905 | 3.5234 | 2.634 |
| DM-4786 | Maryvale | West Valley | TTS | 110.7 | 5.8177 | 4.2 to 7.4 | 57.0292 | 57.0292 | 50 to 67 | 80 | 70 to 91 | 6.0062 | 1.7857 | 3.7132 | 2.7089 |
| DM-5773 | Maryvale | West Valley | TTS | 82.4 | 2.5674 | 1.9 to 3.2 | 35.9974 | 35.9974 | 32 to 40 | 110 | 100 to 121 | 4.8962 | 14.881 | 3.4714 | 2.4327 |
| DM-6565 | Maryvale | West Valley | MWF | 91.5 | 1.1077 | 0.4 to 2.8 | 32.6053 | 32.6053 | 26 to 38 | 115 | 100 to 127 | 1.9888 | 5.3571 | 3.3788 | 2.5647 |
| DM-7188 | Maryvale | West Valley | MWF | 77.5 | 5.6331 | 4.5 to 7.3 | 14.5261 | 5.5849 | 2 to 9 | 75 | 64 to 88 | 7.7877 | 7.1429 | 2.4981 | 1.8804 |
| DM-7999 | Maryvale | West Valley | TTS | 81.1 | 5.5715 | 4.7 to 6.9 | 51.145 | 51.145 | 45 to 57 | 54 | 49 to 58 | 5.2997 | 18.4524 | 4.5167 | 3.687 |
| DM-8152 | Maryvale | West Valley | TTS | 90.4 | 2.877 | 2.0 to 3.8 | 25.9822 | 25.9822 | 21 to 33 | 93 | 82 to 109 | 4.2283 | 3.5714 | 4.4291 | 2.9961 |
| DM-9348 | Maryvale | West Valley | MWF | 68.9 | 0.8404 | 0.1 to 2.1 | 35.6272 | 35.6272 | 28 to 42 | 85 | 70 to 100 | 1.4812 | 1.1905 | 1.9273 | 1.3891 |

… (more columns in the original file)

**Sheet: Model check**

| How well the model matches the 2025 labs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Check | Result | Unit |   |   |   |   |
| Labs matched | 983 | labs |   |   |   |   |
| Typical error (RMS), this model | 0.3032 | g/dL |   |   |   |   |
| East Valley | 0.3117 | g/dL |   |   |   |   |
| West Valley | 0.2946 | g/dL |   |   |   |   |
| Typical error, MN-07 Rev B as issued (dry weight, orders as given, no events), refitted | 0.5419 | g/dL |   |   |   |   |
| Lab variation alone (options draft) | 0.25 | g/dL |   |   |   |   |
| Average error | -0.0003 | g/dL |   |   |   |   |
| Labs within 0.5 g/dL | 90.6409 | % |   |   |   |   |
| Share of lab variance explained | 87.6065 | % |   |   |   |   |
| Forward test: fit to labs before 8 Sept 2025, predict the next 322 labs (33 patients, real doses given) | 0.4551 | g/dL |   |   |   |   |
| Same test, assuming each patient stays at the last lab | 1.262 | g/dL |   |   |   |   |
| Order decisions in 2025 reproduced by the rule code for Option A | 1,008 of 1,008 | decisions |   |   |   |   |
| Share of fluid over dry weight that sits in the blood, from the Nov 2025 check (60 minute sample) | 0.2155 | L per kg |   |   |   |   |
| Same, from the 2025 labs alone | 0.2324 | L per kg |   |   |   |   |
| If the end-of-treatment sample were used instead (not used: still rebounding) | 0.366 | L per kg |   |   |   |   |
| Free run of 2025: each patient starts on 6 January 2025 and the model, with Option A, writes every lab and order for 56 weeks |   |   |   |   |   |   |
|   | Draws 10.0 to 11.5 (%) | Draws below 10.0 (%) | Draws above 12.0 (%) | Epoetin (units/patient/week) | Order changes per patient per year | Mean Hgb (g/dL) |
| What happened | 60.8342 | 31.4344 | 2.0346 | 14210.3 | 7.2738 | 10.3421 |
| Model | 59.9568 | 32.4883 | 2.3042 | 14005.1 | 7.4522 | 10.293 |
| By patient (g/dL) |   |   |   |   |   |   |
| Patient | Labs | Typical error | Average error | Largest error | Typical error, MN-07 as issued | Typical error, forward test |
| DM-2329 | 25 | 0.2725 | 0.0036 | 0.5038 | 0.4203 | 0.303 |
| DM-4515 | 28 | 0.3489 | -0.0013 | 1.0272 | 0.5645 | 0.5881 |
| DM-6075 | 28 | 0.3501 | -0.0003 | 0.9426 | 0.4487 | 0.5144 |
| DM-6279 | 28 | 0.2934 | 0.0003 | 0.5977 | 0.4168 | 0.5292 |
| DM-6315 | 28 | 0.2521 | 0 | 0.5963 | 0.4025 | 0.276 |
| DM-7617 | 24 | 0.3865 | -0.0011 | 0.7572 | 0.6627 | 0.5021 |
| DM-7781 | 28 | 0.3995 | 0.002 | 0.7228 | 0.3677 | 0.6365 |
| DM-8508 | 28 | 0.2797 | -0.001 | 0.7291 | 0.9545 |   |
| DM-8684 | 28 | 0.3253 | -0.001 | 0.7564 | 0.6093 | 0.4475 |
| DM-3281 | 28 | 0.2313 | 0.0005 | 0.4546 | 0.7835 |   |
| DM-3492 | 25 | 0.2425 | -0.0074 | 0.7055 | 0.7 | 0.317 |
| DM-3955 | 28 | 0.3506 | 0 | 0.7321 | 0.498 | 0.3145 |
| DM-5547 | 28 | 0.2694 | 0.0008 | 0.5174 | 0.3842 | 0.232 |
| DM-7297 | 27 | 0.292 | 0.0003 | 0.7324 | 0.362 | 0.3117 |
| DM-7697 | 28 | 0.3633 | 0.0034 | 0.8056 | 0.3564 | 0.6686 |
| DM-8722 | 25 | 0.3188 | 0.0016 | 0.71 | 0.5295 | 0.5891 |
| DM-9216 | 27 | 0.3064 | -0.0045 | 0.983 | 0.6137 | 0.2069 |
| DM-9452 | 28 | 0.2606 | -0.0024 | 0.7329 | 0.638 | 0.498 |
| DM-2334 | 26 | 0.2854 | 0.0013 | 0.9573 | 0.6641 | 0.3529 |
| DM-2437 | 28 | 0.3406 | -0.0064 | 0.766 | 0.7308 | 0.45 |
| DM-2902 | 28 | 0.3901 | 0.0012 | 0.7895 | 0.4133 | 0.6808 |
| DM-3940 | 27 | 0.2441 | 0.0003 | 0.6483 | 0.3963 | 0.2965 |
| DM-5554 | 28 | 0.3209 | 0.0021 | 0.6884 | 0.394 | 0.5733 |
| DM-7203 | 28 | 0.2944 | 0.0025 | 0.5556 | 0.6126 | 0.4488 |
| DM-9210 | 28 | 0.2434 | -0.0026 | 0.6927 | 0.3953 | 0.3596 |
| DM-9231 | 27 | 0.3094 | 0.0033 | 0.6329 | 0.5261 | 0.4428 |
| DM-9416 | 28 | 0.29 | -0.0004 | 0.6003 | 0.5111 | 0.5155 |
| DM-2543 | 28 | 0.2347 | -0.0002 | 0.5905 | 0.3406 | 0.3793 |
| DM-3127 | 26 | 0.2811 | -0.0029 | 0.4968 | 0.5875 | 0.3553 |
| DM-4786 | 28 | 0.3412 | -0.0016 | 0.8001 | 0.4493 | 0.6471 |
| DM-5773 | 26 | 0.1848 | 0.0014 | 0.3792 | 0.4133 | 0.2274 |
| DM-6565 | 27 | 0.2737 | -0.0041 | 0.5595 | 0.4775 | 0.5401 |
| DM-7188 | 28 | 0.3592 | 0.0034 | 0.665 | 0.6524 |   |
| DM-7999 | 28 | 0.3172 | -0.0005 | 0.7987 | 0.6963 | 0.4589 |
| DM-8152 | 27 | 0.2717 | 0.0011 | 0.5833 | 0.4154 | 0.4044 |
| DM-9348 | 28 | 0.2352 | -0.0022 | 0.5655 | 0.4529 | 0.234 |

**Sheet: East Valley**

| Why East Valley epoetin rose |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| November to January against June to August. Units per patient per week, 18 patients in each area. |   |   |   |   |   |   |   |
| Part of the increase | East Valley (units) | Share of rise (%) | Range (units) | West Valley (units) |   |   |   |
| June to August 2025 | 12440.2 |   |   | 14418.5 |   |   |   |
| Draw day moved to the first treatment (from 8 Sept 2025) | 2193.84 | 52.4772 | 1,921 to 2,242 | 0 |   |   |   |
| Lost drug response: DM-3281 and DM-8508 (East), DM-7188 (West) | 1378.02 | 32.9626 | 1,355 to 1,446 | 1416.06 |   |   |   |
| Everything else (ordinary swings of the dosing loop) | 608.696 | 14.5602 | 516 to 864 | -604.469 |   |   |   |
| November 2025 to January 2026 | 16620.8 | 100 |   | 15230.1 |   |   |   |
| Rise (%) | 33.6052 |   |   | 5.6288 |   |   |   |
| How it was split: September to January was rerun for each patient with the draw day left at the second treatment, with the earlier drug response kept, and with both. Every other lab deviation was kept as it happened, so the rerun with neither change returns the actual labs and orders exactly. The … |   |   |   |   |   |   |   |
| Rerun, November to January | East Valley (units) | West Valley (units) |   |   |   |   |   |
| As it happened | 16620.8 | 15230.1 |   |   |   |   |   |
| Draw day not moved | 14164.9 | 15230.1 |   |   |   |   |   |
| No loss of response | 14980.7 | 13814 |   |   |   |   |   |
| Neither | 13048.9 | 13814 |   |   |   |   |   |
| What the draw day does to the lab: East Valley patients arrive 0.9 kg heavier at the first treatment than at the second, which makes the same blood read about 0.3 g/dL lower. |   |   |   |   |   |   |   |
| Average Hgb as reported, and the same labs corrected to dry weight (g/dL) |   |   |   |   |   |   |   |
| Patients | Period | As reported | At dry weight |   |   |   |   |
| East Valley, all others | Jun-Aug 2025 | 10.5369 | 11.7141 |   |   |   |   |
| East Valley, all others | Nov 2025-Jan 2026 | 10.394 | 11.9468 |   |   |   |   |
| East Valley, lost response | Jun-Aug 2025 | 10.4167 | 11.6491 |   |   |   |   |
| East Valley, lost response | Nov 2025-Jan 2026 | 8.7083 | 9.9329 |   |   |   |   |
| West Valley, all others | Jun-Aug 2025 | 10.4088 | 11.6342 |   |   |   |   |
| West Valley, all others | Nov 2025-Jan 2026 | 10.4398 | 11.5787 |   |   |   |   |
| West Valley, lost response | Jun-Aug 2025 | 10.3333 | 11.1496 |   |   |   |   |
| West Valley, lost response | Nov 2025-Jan 2026 | 9.1 | 9.7202 |   |   |   |   |
| Test for resistance: best-fitting lasting step in drug response for every patient, April to December 2025 |   |   |   |   |   |   |   |
| Kept only if response changed by more than 30% and the fit improved clearly (gain above 10). Three of 36 qualify. In the other 33 the response after September is 0.82 to 1.11 of what it was, in both areas alike. |   |   |   |   |   |   |   |
| Patient | Area | Best date | Response after / before | Gain in fit | Kept? | Response after / before 8 Sept | TSAT % / ferritin, latest |
| DM-7188 | West Valley | 2025-09-08 | 0.3845 | 116.603 | yes | 0.3835 | 13 / 82 |
| DM-8508 | East Valley | 2025-09-08 | 0.4404 | 195.344 | yes | 0.4404 | 15 / 815 |
| DM-3281 | East Valley | 2025-10-06 | 0.5596 | 150.26 | yes | 0.5814 | 11 / 44 |
| DM-7297 | East Valley | 2025-12-01 | 0.8403 | 4.9892 | no | 0.9743 | 26 / 492 |
| DM-8722 | East Valley | 2025-10-06 | 0.8407 | 11.1879 | no | 0.8817 | 25 / 837 |
| DM-4515 | East Valley | 2025-08-04 | 0.8482 | 15.8898 | no | 0.8204 | 34 / 318 |
| DM-9452 | East Valley | 2025-06-30 | 0.9054 | 10.7615 | no | 0.9098 | 38 / 878 |
| DM-9416 | West Valley | 2025-07-07 | 0.9078 | 10.1643 | no | 0.9036 | 29 / 967 |
| DM-4786 | West Valley | 2025-04-14 | 0.9126 | 13.6719 | no | 1.0288 | 24 / 445 |
| DM-6279 | East Valley | 2025-05-05 | 0.9188 | 11.5849 | no | 0.9287 | 28 / 472 |
| DM-7203 | West Valley | 2025-06-23 | 0.9386 | 10.2349 | no | 0.9463 | 32 / 290 |
| DM-9216 | East Valley | 2025-04-07 | 0.9401 | 8.563 | no | 0.989 | 33 / 560 |
| DM-3127 | West Valley | 2025-05-05 | 0.9413 | 6.3007 | no | 0.9282 | 31 / 619 |
| DM-2334 | West Valley | 2025-04-07 | 0.9418 | 8.6251 | no | 0.9434 | 37 / 703 |
| DM-3492 | East Valley | 2025-09-08 | 0.9539 | 2.6864 | no | 0.9539 | 29 / 464 |
| DM-6315 | East Valley | 2025-04-21 | 0.9562 | 2.8245 | no | 0.9862 | 32 / 416 |
| DM-3940 | West Valley | 2025-06-23 | 0.962 | 1.2449 | no | 0.9984 | 27 / 497 |
| DM-5773 | West Valley | 2025-12-01 | 0.9666 | 0.1403 | no | 0.9935 | 24 / 755 |
| DM-9348 | West Valley | 2025-04-07 | 0.9754 | 0.8979 | no | 0.9872 | 30 / 1072 |
| DM-9210 | West Valley | 2025-09-22 | 0.9773 | 1.0191 | no | 0.9815 | 35 / 680 |
| DM-5547 | East Valley | 2025-05-12 | 1.0243 | 0.8995 | no | 0.9786 | 29 / 252 |
| DM-2329 | East Valley | 2025-08-11 | 1.0664 | 3.8259 | no | 1.074 | 36 / 349 |
| DM-8152 | West Valley | 2025-08-18 | 1.0699 | 2.6668 | no | 1.0518 | 35 / 705 |
| DM-8684 | East Valley | 2025-09-22 | 1.0724 | 11.3286 | no | 1.0638 | 32 / 1088 |
| DM-2543 | West Valley | 2025-07-28 | 1.0822 | 4.5288 | no | 1.0846 | 23 / 608 |
| DM-7999 | West Valley | 2025-09-08 | 1.0824 | 10.7122 | no | 1.0868 | 30 / 573 |
| DM-3955 | East Valley | 2025-04-07 | 1.0849 | 9.5218 | no | 1 | 30 / 358 |
| DM-7781 | East Valley | 2025-04-07 | 1.0926 | 23.8355 | no | 1.109 | 27 / 483 |
| DM-5554 | West Valley | 2025-06-30 | 1.0944 | 6.2671 | no | 1.0129 | 24 / 557 |
| DM-7697 | East Valley | 2025-08-04 | 1.1021 | 24.0029 | no | 1.1037 | 34 / 634 |
| DM-6075 | East Valley | 2025-04-07 | 1.1022 | 7.6506 | no | 1.0591 | 35 / 1078 |

… (58 more rows in the original file)

**Sheet: 12 week pilot**

| Will 12 weeks tell us if we picked right? No. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Switch on 2 March 2026. All 36 patients simulated under each order. |   |   |   |   |   |   |   |   |
| Draws from 10.0 to 11.5 (%), by weeks since the switch |   |   |   |   |   |   |   |   |
| Order | 1-12 | 13-24 | 25-36 | 37-48 | 49-60 | 61-72 | 73-84 | 85-96 |
| A. Current order (SO-112) | 55.2453 | 55.5188 | 54.0307 | 55.7123 | 55.338 | 55.0943 | 53.9269 | 53.9052 |
| B. Fast response | 57.5802 | 42.8709 | 38.2264 | 33.0896 | 30.8169 | 28.3042 | 26.8868 | 28.3673 |
| C. Small steps | 53.2618 | 59.0587 | 55.6108 | 55.1085 | 54.1948 | 50.3986 | 50.316 | 50.6351 |
| D. Look ahead | 60.1533 | 63.9554 | 64.5967 | 62.9599 | 64.1808 | 63.7052 | 66.1604 | 64.3768 |
| C with changes 1 and 2 (then wait 12 weeks) | 53.9623 | 59.7324 | 68.967 | 71.7807 | 75.0822 | 69.7264 | 71.2311 | 72.1848 |
| Draws below 10.0 (%), by weeks since the switch |   |   |   |   |   |   |   |   |
| Order | 1-12 | 13-24 | 25-36 | 37-48 | 49-60 | 61-72 | 73-84 | 85-96 |
| A. Current order (SO-112) | 34.6934 | 33.9038 | 33.7358 | 34.1392 | 33.2136 | 33.7547 | 34.1675 | 34.3057 |
| B. Fast response | 27.1156 | 21.9131 | 33.3491 | 31.1698 | 32.331 | 36.2995 | 32.6816 | 34.3744 |
| C. Small steps | 35.0212 | 31.2418 | 39.7712 | 41.8396 | 44.3991 | 47.1958 | 47.1108 | 48.4384 |
| D. Look ahead | 29.0165 | 20.1573 | 22.592 | 23.2028 | 22.3146 | 23.5896 | 21.1627 | 22.2867 |
| C with changes 1 and 2 (then wait 12 weeks) | 33.8915 | 23.4155 | 24.5283 | 21.8679 | 20.3333 | 26.0943 | 24.1816 | 18.9597 |
| Draws above 12.0 (%), by weeks since the switch |   |   |   |   |   |   |   |   |
| Order | 1-12 | 13-24 | 25-36 | 37-48 | 49-60 | 61-72 | 73-84 | 85-96 |
| A. Current order (SO-112) | 4.7925 | 4.6338 | 6.0142 | 4.8019 | 5.9038 | 5.9717 | 5.9646 | 6.1351 |
| B. Fast response | 7.8491 | 22.385 | 19.783 | 27.2854 | 28.4225 | 28.1675 | 33.0189 | 30.2299 |
| C. Small steps | 6.0307 | 5.1761 | 1.3373 | 1.6462 | 0.3192 | 0.9764 | 0.5307 | 0.3294 |
| D. Look ahead | 5.2052 | 7.4108 | 5.467 | 4.8868 | 5.8662 | 4.9552 | 5.2759 | 5.0095 |
| C with changes 1 and 2 (then wait 12 weeks) | 6.6014 | 10.2113 | 2.2099 | 2.6722 | 0.8521 | 1.4222 | 1.6722 | 4.0379 |
| How often would a side-by-side pilot point the right way? |   |   |   |   |   |   |   |   |
| Half the patients on the recommended order, half on the other one, patients assigned at random, 2,000 tries. 18 per group is this cohort split in two; larger groups assume more patients like these. |   |   |   |   |   |   |   |   |
| Recommended order against | Weeks read | Patients per group | True gap in range (points) | Spread of one pilot (SD) | Points the right way (%) | Clear-cut result (%) |   |   |
| A. Current order (SO-112) | 1-12 | 18 | -0.8274 | 10.4638 | 47.35 | 2.25 |   |   |
| A. Current order (SO-112) | 1-12 | 36 | -1.209 | 7.3998 | 43.05 | 2.2 |   |   |
| A. Current order (SO-112) | 1-12 | 54 | -1.3276 | 5.9201 | 40.3 | 1.55 |   |   |
| A. Current order (SO-112) | 1-12 | 72 | -1.4775 | 5.3283 | 38.75 | 1.6 |   |   |
| A. Current order (SO-112) | 1-26 | 18 | 2.3901 | 9.1186 | 59.85 | 5.4 |   |   |
| A. Current order (SO-112) | 1-26 | 36 | 2.0625 | 6.5535 | 61.75 | 6.35 |   |   |
| A. Current order (SO-112) | 1-26 | 54 | 2.178 | 5.1835 | 66.25 | 6.3 |   |   |
| A. Current order (SO-112) | 1-26 | 72 | 2.2407 | 4.5939 | 68 | 7.35 |   |   |
| A. Current order (SO-112) | 1-52 | 18 | 9.424 | 7.9286 | 88.45 | 22 |   |   |
| A. Current order (SO-112) | 1-52 | 36 | 9.3771 | 5.6149 | 94.95 | 38.45 |   |   |
| A. Current order (SO-112) | 1-52 | 54 | 9.3386 | 4.4383 | 98.2 | 52.65 |   |   |
| A. Current order (SO-112) | 1-52 | 72 | 9.2503 | 3.9504 | 99.1 | 62.65 |   |   |
| A. Current order (SO-112) | 27-52 | 18 | 16.5701 | 8.4801 | 97.25 | 46.95 |   |   |
| A. Current order (SO-112) | 27-52 | 36 | 16.4159 | 6.1735 | 99.7 | 74.95 |   |   |
| A. Current order (SO-112) | 27-52 | 54 | 16.5503 | 4.9799 | 100 | 90.65 |   |   |
| A. Current order (SO-112) | 27-52 | 72 | 16.3669 | 4.3088 | 100 | 96.05 |   |   |
| A. Current order (SO-112) | 53-78 | 18 | 16.5017 | 9.0606 | 95.9 | 42.75 |   |   |
| A. Current order (SO-112) | 53-78 | 36 | 16.4702 | 6.4815 | 99.45 | 71.35 |   |   |
| A. Current order (SO-112) | 53-78 | 54 | 16.6754 | 5.3133 | 99.9 | 87.4 |   |   |
| A. Current order (SO-112) | 53-78 | 72 | 16.5008 | 4.6115 | 100 | 94.65 |   |   |
| B. Fast response | 1-12 | 18 | -4.1389 | 10.2697 | 34.55 | 0.9 |   |   |
| B. Fast response | 1-12 | 36 | -3.7257 | 7.5075 | 31.45 | 0.8 |   |   |
| B. Fast response | 1-12 | 54 | -3.9301 | 5.9323 | 24.85 | 0.5 |   |   |
| B. Fast response | 1-12 | 72 | -3.7686 | 5.3575 | 24.5 | 0.55 |   |   |
| B. Fast response | 1-26 | 18 | 8.1285 | 8.6556 | 83.2 | 14.25 |   |   |
| B. Fast response | 1-26 | 36 | 8.2668 | 6.3303 | 90.9 | 26.2 |   |   |
| B. Fast response | 1-26 | 54 | 8.4373 | 5.173 | 94.6 | 36.55 |   |   |
| B. Fast response | 1-26 | 72 | 8.0996 | 4.4459 | 96.75 | 45.45 |   |   |
| B. Fast response | 1-52 | 18 | 22.1051 | 7.3886 | 99.9 | 79.65 |   |   |
| B. Fast response | 1-52 | 36 | 22.3308 | 5.3078 | 100 | 98.15 |   |   |
| B. Fast response | 1-52 | 54 | 22.2674 | 4.4117 | 100 | 99.75 |   |   |
| B. Fast response | 1-52 | 72 | 22.2997 | 3.8712 | 100 | 100 |   |   |
| B. Fast response | 27-52 | 18 | 36.2554 | 7.4159 | 100 | 99.25 |   |   |
| B. Fast response | 27-52 | 36 | 36.0895 | 5.6243 | 100 | 100 |   |   |

… (9 more rows in the original file)

**Sheet: Options by patient**

| Each option, patient by patient |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weeks 53 to 104, draws as taken today. Share of draws in 10.0 to 11.5, share below 10.0, share above 12.0 (%), and units per week. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patient | Area | A: in range | A: below 10 | A: above 12 | A: units | B: in range | B: below 10 | B: above 12 | B: units | C: in range | C: below 10 | C: above 12 | C: units | D: in range | D: below 10 |
| DM-2329 | East Valley | 65.0417 | 30.4167 | 0.4792 | 10300.3 | 36 | 26.5625 | 24.25 | 17813.8 | 80.375 | 19.4792 | 0 | 10461.5 | 68.25 | 23.8125 |
| DM-4515 | East Valley | 91.0577 | 8.5962 | 0 | 26867.3 | 86.1731 | 2.0962 | 0.7885 | 38402.9 | 95.0769 | 4.5962 | 0 | 28048.1 | 95.0192 | 2.8846 |
| DM-6075 | East Valley | 38.4231 | 41.4808 | 10.5385 | 11921.5 | 18.6538 | 37.5 | 39.5 | 25461.1 | 13.1923 | 86.3077 | 0 | 7304.04 | 35.6154 | 37.7692 |
| DM-6279 | East Valley | 83.7885 | 13 | 0.4808 | 16939.5 | 33.4038 | 29.4038 | 28.0192 | 29862.7 | 84.4423 | 15.2308 | 0 | 16143.5 | 89.9038 | 4.0769 |
| DM-6315 | East Valley | 66.5385 | 25.7308 | 2.1154 | 16314.8 | 24.2692 | 33.0769 | 34.3654 | 31541.8 | 78.7308 | 17.8654 | 0.1154 | 16144.6 | 65.7692 | 21.3077 |
| DM-7617 | East Valley | 54.4167 | 34.4583 | 3.8125 | 8549.04 | 17.5833 | 38.9167 | 38.5 | 17448.6 | 31.2917 | 67.3542 | 0.0417 | 6914.9 | 51.6875 | 26.8125 |
| DM-7781 | East Valley | 26.0385 | 44.0962 | 21.0962 | 9470.19 | 14.4808 | 24.8462 | 56.4808 | 21169.5 | 0.3462 | 99.6538 | 0 | 5923.08 | 66.9231 | 17.2115 |
| DM-8508 | East Valley | 87.5385 | 11.9615 | 0 | 37894.8 | 85.7308 | 3.5385 | 0.4231 | 46351.4 | 94.9808 | 5 | 0 | 37939.3 | 94.3462 | 4.2115 |
| DM-8684 | East Valley | 30.5 | 47.0192 | 11.2885 | 12726.6 | 8.8269 | 44.5577 | 42.6923 | 27681.9 | 59.7115 | 40.2885 | 0 | 11307.7 | 43.3462 | 35.4231 |
| DM-3281 | East Valley | 22.25 | 77.75 | 0 | 59059.4 | 22.75 | 77.25 | 0 | 59230.8 | 22.75 | 77.25 | 0 | 59230.8 | 22.7115 | 77.2885 |
| DM-3492 | East Valley | 36.4348 | 46.1739 | 10.6087 | 16883 | 21.8043 | 40.0217 | 32.3913 | 28555 | 36.6739 | 43.4565 | 7.1522 | 14301.2 | 56.5217 | 26.6087 |
| DM-3955 | East Valley | 85.4615 | 12.4615 | 0.1923 | 17731 | 36.6923 | 29.0769 | 23.3269 | 27233.6 | 92.9615 | 6.7308 | 0 | 17732.8 | 85.4231 | 8.3077 |
| DM-5547 | East Valley | 85.2692 | 12.3654 | 0.4038 | 15860.4 | 45.6538 | 24.0962 | 18.1538 | 24323.1 | 90.3077 | 9.3269 | 0.0192 | 15467.3 | 92.2308 | 3.6923 |
| DM-7297 | East Valley | 25.9038 | 48.4231 | 16.4808 | 9521.63 | 11.0385 | 29.8077 | 54.5577 | 21485.7 | 80 | 19.9615 | 0 | 8480.77 | 40.2692 | 30 |
| DM-7697 | East Valley | 80.6923 | 17.2692 | 0.0577 | 27620.9 | 28.5577 | 37.9038 | 22.5 | 36401.3 | 92.6731 | 7.1538 | 0 | 27458.5 | 84.8077 | 10.5192 |
| DM-8722 | East Valley | 62.2917 | 30.0833 | 1.4167 | 9245 | 26.3542 | 25.9792 | 39.4375 | 18659.2 | 64.0208 | 34.3333 | 0.0833 | 8233.17 | 67.8333 | 20.4583 |
| DM-9216 | East Valley | 42.0962 | 40.8269 | 9.0192 | 9085.19 | 10.7692 | 38.4808 | 46.9615 | 22439.7 | 0 | 100 | 0 | 5038.46 | 61.3077 | 21.1923 |
| DM-9452 | East Valley | 72.2308 | 23.5 | 0.8269 | 16001.5 | 28.8269 | 31.9231 | 28.4231 | 28935.6 | 31.3846 | 68 | 0 | 11922.4 | 67.6731 | 21.2885 |
| DM-2334 | West Valley | 49.6458 | 37.5208 | 4.2083 | 15580 | 28.5417 | 36.625 | 26.2917 | 24231.9 | 51.2708 | 36.7292 | 4.4583 | 14823.6 | 59.5833 | 26.4792 |
| DM-2437 | West Valley | 34.2692 | 43.1346 | 14.0962 | 10327.6 | 15.75 | 34.9423 | 43.4231 | 23716.2 | 47.6154 | 52.2308 | 0 | 7855.19 | 58.7115 | 27.25 |
| DM-2902 | West Valley | 72.7885 | 22.6923 | 0.4231 | 10959.2 | 22.3462 | 28.75 | 41.6923 | 26490.4 | 0 | 100 | 0 | 5923.08 | 79.0577 | 12.5577 |
| DM-3940 | West Valley | 85.0962 | 14.3654 | 0.0192 | 12647.5 | 41.1346 | 23.3654 | 24.7115 | 22585.3 | 80.8846 | 19.1154 | 0 | 11692.3 | 91.6731 | 5.7308 |
| DM-5554 | West Valley | 80.1538 | 16.6731 | 0.3654 | 27708.2 | 74 | 7.3654 | 4.3846 | 33840.9 | 86.75 | 12.4423 | 0.0192 | 26776.4 | 86.6346 | 8.6923 |
| DM-7203 | West Valley | 28.8846 | 40.8654 | 22.1154 | 7741.44 | 14.4038 | 31.1154 | 50.9231 | 19383 | 57.5385 | 31.5769 | 2.2885 | 6587.69 | 56.3654 | 15.8654 |
| DM-9210 | West Valley | 50.4038 | 35.3269 | 4 | 17301 | 16.9231 | 46.1923 | 32.4038 | 32370.6 | 74.5 | 20.75 | 0.3077 | 17163.8 | 66.0385 | 19.4423 |
| DM-9231 | West Valley | 61.32 | 30.84 | 2.1 | 21278.3 | 36.88 | 31.32 | 17.36 | 30334.4 | 58.72 | 31.14 | 3.6 | 20707.1 | 66.6 | 19.4 |
| DM-9416 | West Valley | 73.3846 | 24.1731 | 0.2115 | 10052.1 | 29.4808 | 29.6154 | 31.5192 | 19809.7 | 65.1731 | 34.8269 | 0 | 8769.23 | 74.25 | 16.7692 |
| DM-2543 | West Valley | 83.4038 | 13.9808 | 0.6346 | 11864.2 | 34.1538 | 23.1154 | 33.4038 | 25031 | 76.3269 | 23.0385 | 0 | 11226 | 88.5 | 6.5 |
| DM-3127 | West Valley | 32.6667 | 44.6667 | 13.5417 | 6937.4 | 11.125 | 34.125 | 49.5625 | 17754.3 | 18.875 | 81.125 | 0 | 5115.38 | 43.9167 | 22.6458 |
| DM-4786 | West Valley | 31.0577 | 42.9423 | 17.1346 | 7768.75 | 18.4808 | 29.6731 | 46.1346 | 16500.8 | 77.0769 | 22.9231 | 0 | 5884.62 | 80.9231 | 3.5 |
| DM-5773 | West Valley | 39.2917 | 38.6042 | 12.5625 | 8071.63 | 24.0625 | 26.8542 | 41 | 13746.1 | 1.1042 | 98.8958 | 0 | 5128.17 | 64.9792 | 22.8333 |
| DM-6565 | West Valley | 42.25 | 37.9808 | 11.4231 | 17438.3 | 25.3846 | 36.7115 | 31.0769 | 33678.6 | 0 | 100 | 0 | 8538.46 | 55.0577 | 27.0385 |
| DM-7188 | West Valley | 1.4231 | 98.5769 | 0 | 55295.9 | 1.4231 | 98.5769 | 0 | 55384.6 | 1.4231 | 98.5769 | 0 | 55384.6 | 1.4231 | 98.5769 |
| DM-7999 | West Valley | 35.2308 | 42.7308 | 11.8077 | 13451.2 | 24.4808 | 35.6346 | 33.7885 | 26993.1 | 27.9231 | 71.6923 | 0.2308 | 9348.94 | 39.2308 | 39.7308 |
| DM-8152 | West Valley | 66.5192 | 25.6731 | 2.1731 | 21865.8 | 33.0769 | 33.8846 | 23.2692 | 31476.3 | 86.4038 | 12.75 | 0.0192 | 20541.6 | 75.7115 | 14.6154 |
| DM-9348 | West Valley | 41.7692 | 40.0769 | 8.8269 | 14571.5 | 12.9231 | 38.6154 | 45.3462 | 29080.8 | 20.4038 | 79.5962 | 0 | 11846.2 | 58 | 25.8654 |

… (more columns in the original file)

**Sheet: Method and assumptions**

| Method and assumptions |   |
|---|---|
| Base | MN-07 Rev B: release on days 6 to 12 after a dose, D50 8,000 units, lifespan spread 0.20, 0.070 L/kg. E0, S and L fitted per patient. |
| Fluid | Blood volume before treatment = 0.070 x dry weight + 0.215 L for each kg over dry weight. Measured from the 24-patient check with the 60 minute sample, because the end-of-treatment sample reads high until fluid refills the blood. The 983 labs on their own give 0.23. |
| Doses | Only doses logged as given. July to December 2024 monthly totals are spread evenly over that month's scheduled treatments. Before July 2024 each patient is assumed to have been on the July 2024 level. |
| Fit | Least squares on all draws, not only review draws. Weak priors stop values that make no sense (lifespan 75 +/- 20 days, Hgb without drug 5 +/- 2.5 g/dL). |
| Bleeds and transfusions | A bleed removes a fitted share of red cells. Each PRBC unit adds 55 g hemoglobin (assumed, typical value). Four patients. |
| Loss of response | Every patient was searched for one lasting step in S between April and December 2025. Three qualify. The step is dated from the labs, then checked against the charge nurse notes and iron labs. |
| Start of the simulation | 2 February 2026, with the red cells each patient has by the model, the roster orders, and the real January draws for rules that look back. Patients with lost response stay that way unless the case says otherwise. |
| Habits | Attendance and pre-treatment weights from 3 Feb 2025 to 1 Feb 2026, played twice. Inpatient days count as attended at the median weight for that weekday. No new bleeds, transfusions or admissions. |
| Draws | Every second week from 2 February. West Valley at the second treatment, East Valley at the first, next attended treatment if missed. New order starts the next Monday. Lab error SD 0.25 g/dL, rounded to one decimal. Every option sees the same lab errors. |
| Option C, missing review draw | The draft says to use the other draw if one is missing, so the order can change on the draw two weeks before. Options A, B and D make no change without a draw. |
| Holds in Options C and D | Neither has a hold in the draft, so none was added. The two patients on hold on 2 February restart at 75% of the earlier order at the first draw below 11.0. |
| Wait rule (change 2) | Counts from the last change made after 2 February 2026. It does not stop a restart. If the two-draw average is above 12.5 the order is lowered without waiting. |
| Order changes | Counted when the order is actually different from the week before. A rounded change that lands on the same order does not count. |
| Not in the model | Iron stores, infection and transfusion decisions are not simulated. Neither is any harm from high Hgb or high dose. New events will happen in real patients and will cost some of the gain under every option. |

## Memo\_epoetin\_standing\_order\_2026.docx

[Open the file](output/Memo_epoetin_standing_order_2026.docx) · Word document, 179 KB

**2026 epoetin standing order: take Option C with two changes**

**To:** Sophia Diaz, MD, Chair, Anemia Committee **From:** Jason Rahman **Date:** 12 February 2026  
**Cc:** Jacqueline Jordan, Joe Weaver, Alejandra Morris

##### Recommendation

Take Option C with two changes. **(1) When the order calls for a change, move at least 1,000 units. (2) After a change, wait 12 weeks before the next one.** Simulated on your 36 patients, it keeps 72% of draws from 10.0 to 11.5, against 55% under the current order, with 2% less epoetin. It meets four of your five limits. It misses draws below 10.0: 23%, against a limit of 15% and 34% under the current order. None of the four options as drafted meets all five.

Whichever order you take, **move the East Valley draw back to the second treatment of the week** (reason on page 2).

| **Share of draws, weeks 53 to 104**    | **10.0 to 11.5** | **Below 10.0** | **Above 12.0** | **Epoetin, units per patient per week** | **Order changes per patient per year** |
|----------------------------------------|------------------|----------------|----------------|-----------------------------------------|----------------------------------------|
| Committee limit                        | 60% or more      | 15% or less    | 3% or less     | no more than A                          | 4 or fewer                             |
| A. Current order                       | 55% ✗            | 34% ✗          | 5.9% ✗         | 17,301                                  | 7.7 ✗                                  |
| B. Fast response                       | 28% ✗            | 33% ✗          | 30.7% ✗        | 27,928 ✗                                | 13.7 ✗                                 |
| C. Small steps, as drafted             | 52% ✗            | 46% ✗          | 0.5%           | 15,593                                  | 1.1                                    |
| D. Look ahead                          | 65%              | 22% ✗          | 5.0% ✗         | 18,107 ✗                                | 6.6 ✗                                  |
| **C with two changes (recommended)**   | **72%**          | **23% ✗**      | **1.9%**       | **16,942**                              | **2.2**                                |
| same, East Valley draw moved back      | 73%              | 22% ✗          | 1.7%           | 16,099                                  | 2.2                                    |
| same, and no lowering until above 11.5 | 77%              | 14%            | 2.3%           | 16,942                                  | 1.3                                    |

Green meets the limit; red with ✗ misses it. Each option starts on 2 February with your patients’ real orders, no-shows and fluid. Epoetin is judged against Option A with draws as taken today.

##### Why these two changes

Red cells in these patients live about 11 weeks, so a dose change takes about three months to show in full. A and B change the dose again before that, and Hgb swings. B swings most: 31% of draws above 12.0 and 33% below 10.0. B can also raise the dose every two weeks; the US label says no more often than every four.

Option C fails as drafted because of rounding. A 10% raise on 4,000 units is 4,400, which rounds back to 4,000. Fifteen of the 36 patients are on orders that small, so they would never be raised.

##### What the charge nurse does at each review draw

1.  Average this Hgb with the one two weeks before. If one is missing, use the other.

2.  If the order changed at either of the last two reviews, leave it, unless the average is above 12.5.

3.  Below 10.0, raise 10%. From 10.0 to 11.0, no change. Above 11.0 up to 11.5, lower 10%. Above 11.5, lower 25%.

4.  Round to the nearest 1,000. If that gives the same order, move 1,000. Stay between 2,000 and 20,000.

5.  On hold now (DM-2437, DM-7999): restart at 75% of the earlier order at the first draw below 11.0, as Alejandra's draft says.

##### What you need to decide

**Is 23% below 10.0 acceptable?** If not, also stop lowering until the average is above 11.5. With the East Valley draw moved back, that version meets all five limits (last row), though 14% against 15% is a narrow pass. I did not recommend it because it leaves Hgb between 11.0 and 11.5 alone and uses 5% more epoetin. That is a clinical call. Treating the causes in two patients who no longer respond (DM-7188 and DM-3281, next page) could remove about 5 of the 23 points.

**Expect no gain in the first three months.** If the order starts on 2 March, about 10% of draws in months four to six will be above 12.0 (5% under the current order), as doses already raised this winter take effect. Option C has no hold. I suggest nurses call the nephrologist for any draw above 12.5 or below 9.0.

##### East Valley: not resistance spreading

East Valley epoetin rose 4,181 units per patient per week from June-August to November-January, or 34%. **About half came from the draw day.** In September the draw moved to the first treatment of the week, after the long gap. Patients then carry 0.9 kg more fluid, the same blood reads about 0.3 g/dL lower, and the order raises the dose. A third came from two patients who did lose response, each with a cause. The rest is the ordinary swing of the current order. The other 16 patients respond about as they did before September. Moving to Option B would add epoetin without fixing either cause.

Moving the draw back should not slow the order down: new orders start the following Monday either way, and West Valley already draws at the second treatment. East Valley moved it to have results for Thursday rounds, so rounds would need another arrangement.

| (picture)                                   | (picture)                                            |
|---------------------------------------------------------|------------------------------------------------------------------|
| **Figure 1. What the East Valley increase is made of.** | **Figure 2. All options look alike at 12 weeks, then separate.** |

##### Three patients need treatment, not more epoetin

- **DM-7188 (Maryvale):** IV iron order lapsed 22 August. January ferritin 82, TSAT 13%. Already at 20,000 units.

- **DM-3281 (Gilbert):** heavy menses since August. January ferritin 44, TSAT 11%.

- **DM-8508 (Mesa):** two catheter exit site infections, still on the catheter in January. TSAT 15%, ferritin 815.

If all three regained their earlier response, cohort epoetin would fall about 17% and draws below 10.0 would fall to 18%.

##### A 12 week pilot will not show whether you picked right

At 12 weeks the recommended order looks the same as the current one, and B looks better than both. A pilot with half of these 36 patients on each of those two orders would favor the better one 47% of the time, no better than a coin toss. Run it for 12 months and judge weeks 27 to 52. Splitting these 36 would then point the right way 97% of the time; a clear-cut answer needs about 54 patients per group. Use the 12 week slot to check that nurses can follow the steps and that draws fall on the right day.

##### How far to trust this

The model matches the 983 labs from 2025 to within 0.30 g/dL (typical error); lab variation alone is 0.25. Left to run 2025 on its own, it put 60% of draws in range and 32% below 10.0; the real figures were 61% and 31%. The recommended order stayed ahead of A to D on draws in range under every assumption I varied. It does not simulate new bleeds, infections or iron loss, so real results will be somewhat worse under any option.
