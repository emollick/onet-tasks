#!/usr/bin/env python3
"""
RSV Transmission and Bed Census Model v3.0 (BEM-SPEC-014): weekly production run.

Reads the weekly RSV episode extract, the season fixed-inputs workbook and the blank v3.0
layout; fits the model; projects six MMWR weeks; writes RSV_model_run_YYYY-WW.xlsx.

Weekly use (one command; nothing in the code needs editing from week to week):

  python rsv_model_v3_run.py \
      --extract rsv_episodes_extract_20261209.csv \
      --notes   extract_notes_20261209.txt \
      --inputs  RSV_model_fixed_inputs_2026-27.xlsx \
      --layout  RSV_run_workbook_v3_layout.xlsx \
      --outdir  .

Optional: --draws (default 20000; the specification minimum is 4000), --seed (default 20261205),
          --prepared-by "Name", --run-date YYYY-MM-DD (default today),
          --add-note "text" (analyst comment for this week, appended to Run notes).

The fixed-inputs workbook must hold kappa(w) and c(w) for all six projection weeks. The script
stops with a message if it does not.

Requires Python >= 3.10, numpy, scipy, pandas, openpyxl. Section numbers in comments refer to
BEM-SPEC-014 v3.0.
"""
import argparse
import copy
import datetime as dt
import platform
import re
import sys
import time
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import scipy
from scipy.optimize import minimize
from scipy.stats import nbinom, norm

# --------------------------------------------------------------------------- constants
SPEC = "BEM-SPEC-014 v3.0"
TIME_ZERO = pd.Timestamp("2026-09-06")                # section 2; change once per season
AGES = ["<12 mo", "1-4 y", ">=5 y"]
CAMPUSES = ["KWD", "PMN", "SFL"]
LEVELS = {"KWD": (42, 56, 72), "PMN": (30, 46, 58), "SFL": (10, 16, 22)}   # CCC-PLN-007 Table 1
CASE_WINDOW = (-7, 3)                                 # specimen date minus admission date, days
HORIZON_WEEKS = 6
SHARE_WEEKS = 4
SCENARIOS = ["BASE", "NOBREAK"]
WINTER_BREAK_LABEL = "winter"                         # matched in Calendar, column School break
PCTS = [2.5, 10, 50, 90, 97.5]
STEPS_PER_DAY = 4                                     # RK4 step 0.25 day
PAR_NAMES = ["beta", "I0", "h1", "h2", "h3", "k"]
# Starting points for the optimizer, natural scale: beta, I0, h1, h2, h3, k (section 4)
STARTS = [(0.080, 3000, 0.030, 0.0050, 0.00030, 20),
          (0.110, 1000, 0.100, 0.0150, 0.00060, 60),
          (0.065, 8000, 0.015, 0.0030, 0.00010, 10),
          (0.095, 1500, 0.060, 0.0090, 0.00030, 150)]


def stop(msg):
    sys.exit(f"STOPPED: {msg}")


def pctl(x, axis=0):
    """Percentiles across draws. The inverted-CDF definition returns a simulated integer count, so
    'median at or above a level' and 'P(at or above the level) > 0.5' always agree."""
    return np.percentile(x, PCTS, axis=axis, method="inverted_cdf")


# --------------------------------------------------------------------------- inputs
def read_inputs(path):
    """Fixed inputs. County rows are summed here so that cached formula results are not relied on."""
    wb = openpyxl.load_workbook(path, data_only=True)
    pop = [r for r in wb["Population"].iter_rows(min_row=2, max_col=4, values_only=True)
           if r[0] and "total" not in str(r[0]).lower()]
    N = np.array([sum(r[j] for r in pop) for j in (1, 2, 3)], float)
    C = np.array([[wb["Contacts"].cell(r, c).value for c in (2, 3, 4)] for r in (4, 5, 6)], float)
    age = np.array([[wb["Age_Params"].cell(r, c).value for c in (2, 3, 4)] for r in (2, 3, 4)], float)
    fx = {r[0]: r[2] for r in wb["Fixed_Params"].iter_rows(min_row=2, values_only=True) if r[0]}
    imm = {r[0]: r for r in wb["Immunization"].iter_rows(min_row=2, values_only=True)
           if r[0] and re.fullmatch(r"\d{4}-\d{2}", str(r[0]))}
    weeks = []
    for wk, start, end, brk, kappa in wb["Calendar"].iter_rows(min_row=2, max_col=5, values_only=True):
        if not wk:
            continue
        start = pd.Timestamp(start)
        if wk not in imm or imm[wk][4] is None:
            stop(f"Immunization sheet has no protected share for week {wk}.")
        if start != TIME_ZERO + pd.Timedelta(days=7 * len(weeks)) or pd.Timestamp(imm[wk][1]) != start:
            stop(f"Calendar or Immunization dates are out of sequence at week {wk}.")
        is_break = bool(brk and str(brk).strip())
        if abs(kappa - (fx["kappa_break"] if is_break else 1.0)) > 1e-9:
            stop(f"kappa for {wk} does not agree with Fixed_Params.")
        weeks.append(dict(week=wk, start=start, end=start + pd.Timedelta(days=6), brk=str(brk or ""),
                          kappa=float(kappa), c=float(imm[wk][4]) / 100.0, status=imm[wk][5]))
    if abs(age[:, 2].sum() - 1) > 1e-9:
        stop("Seeding shares q do not sum to 1.")
    return dict(N=N, C=C, s=age[:, 0], iota=age[:, 1], q=age[:, 2], sigma=1 / fx["1/sigma"],
                gamma=1 / fx["1/gamma"], delta=1 / fx["1/delta"], VE=fx["VE"],
                weeks=pd.DataFrame(weeks))


def read_extract(path, notes_path):
    """One record per episode, with the case definition applied (section 2)."""
    txt = Path(notes_path).read_text(encoding="utf-8")
    m = re.search(r"Data complete through:\s*(\d{4}-\d{2}-\d{2})", txt)
    if not m:
        stop("Extract notes do not give 'Data complete through'.")
    complete = pd.Timestamp(m.group(1))
    d = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")
    rows, episodes = len(d), d.EPISODE_ID.nunique()
    for label, val in (("Rows", rows), ("Distinct episodes", episodes)):
        mm = re.search(rf"^\s*{label}\s+([\d,]+)\s*$", txt, re.M)
        if not mm or int(mm.group(1).replace(",", "")) != val:
            stop(f"{label}: extract has {val}; the control total in the notes is missing or differs.")
    for col in ("ADMIT_DTTM", "DISCH_DTTM", "SPEC_COLL_DTTM"):
        d[col] = pd.to_datetime(d[col].where(d[col] != ""), format="%Y-%m-%d %H:%M").dt.normalize()
    d["AGE_MOS"] = d.AGE_MOS.astype(int)
    if not set(d.CAMPUS) <= set(CAMPUSES):
        stop(f"Unknown campus code in extract: {set(d.CAMPUS) - set(CAMPUSES)}")
    fixed = ["CAMPUS", "PT_CLASS", "AGE_MOS", "ADMIT_DTTM", "DISCH_DTTM"]
    if (d.groupby("EPISODE_ID")[fixed].nunique(dropna=False) > 1).any().any():
        stop("An episode has conflicting values on its specimen rows.")
    if d.ADMIT_DTTM.isna().any() or d.SPEC_COLL_DTTM.isna().any() or (d.DISCH_DTTM < d.ADMIT_DTTM).any():
        stop("Missing admission or specimen date, or a discharge before admission.")
    if max(d.ADMIT_DTTM.max(), d.DISCH_DTTM.max()) > complete or d.ADMIT_DTTM.min() < TIME_ZERO:
        stop("An admission or discharge lies outside the period the extract covers.")
    ep = d.sort_values("SPEC_COLL_DTTM", kind="stable").drop_duplicates("EPISODE_ID")[
        ["EPISODE_ID", "SPEC_COLL_DTTM"] + fixed].copy()           # earliest positive specimen
    lag = (ep.SPEC_COLL_DTTM - ep.ADMIT_DTTM).dt.days
    ep["case"] = lag.between(*CASE_WINDOW)
    ep["age"] = np.select([ep.AGE_MOS < 12, ep.AGE_MOS < 60], [0, 1], 2)
    ep["wk"] = (ep.ADMIT_DTTM - TIME_ZERO).dt.days // 7
    return ep, rows, episodes, complete


# --------------------------------------------------------------------------- transmission model (section 3)
def simulate(theta, fx, kappa, c, with_reff=True):
    """Solve equations 1-7 for a batch of natural-scale parameter sets.

    theta: (n, >=5) columns beta, I0, h1, h2, h3. kappa, c: one value per week to simulate.
    Returns weekly admissions (n, weeks, 3), Reff at each week start (n, weeks), and the state
    S, E, I, R, P, cumulative admissions at each week end (n, weeks, 6, 3).
    """
    theta = np.atleast_2d(theta)
    n, W = len(theta), len(kappa)
    beta, I0, h = theta[:, 0:1], theta[:, 1:2], theta[:, 2:5]
    N, C, iota, sg, gm, de = fx["N"], fx["C"], fx["iota"], fx["sigma"], fx["gamma"], fx["delta"]
    protect = np.ones((W, 3))
    protect[:, 0] = 1 - fx["VE"] * np.asarray(c)                   # equation 7
    y = np.zeros((6, n, 3))
    y[0] = fx["s"] * N
    y[2] = fx["q"] * I0
    y[1] = y[2] * gm / sg
    y[3] = N - y[0] - y[1] - y[2]
    y[4] = h * protect[0] * sg * y[1] / de
    adm, reff, states = np.empty((n, W, 3)), np.empty((n, W)), np.empty((n, W, 6, 3))
    step = 1.0 / STEPS_PER_DAY
    for w in range(W):
        bk, hw = beta * kappa[w], h * protect[w]
        if with_reff:
            K = bk[:, :, None] * y[0][:, :, None] * C[None] * (iota / N)[None, None] / gm
            reff[:, w] = np.abs(np.linalg.eigvals(K)).max(axis=1)

        def deriv(y):
            inf = bk * ((y[2] * iota / N) @ C.T) * y[0]
            onset, admit = sg * y[1], de * y[4]
            return np.stack([-inf, inf - onset, onset - gm * y[2], gm * y[2], hw * onset - admit, admit])

        before = y[5].copy()
        for _ in range(7 * STEPS_PER_DAY):
            k1 = deriv(y)
            k2 = deriv(y + step / 2 * k1)
            k3 = deriv(y + step / 2 * k2)
            k4 = deriv(y + step * k3)
            y = y + step / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        adm[:, w] = y[5] - before
        states[:, w] = y.transpose(1, 0, 2)
    return adm, reff, states


# --------------------------------------------------------------------------- estimation (section 4)
def fit(obs, fx, kappa, c):
    """Maximum likelihood on the log scale; observed information by central differences."""
    def nll(X):                                                    # batch: one value per row of X
        X = np.atleast_2d(X)
        th = np.exp(np.clip(X, -40, 40))
        with np.errstate(all="ignore"):
            mu = simulate(th, fx, kappa, c, with_reff=False)[0]
            k = th[:, 5][:, None, None]
            v = -nbinom.logpmf(obs[None], k, k / (k + mu)).sum(axis=(1, 2))
        return np.where(np.isfinite(v), v, 1e8)

    def value_and_grad(x, e=1e-5):
        v = nll(np.vstack([x, x + e * np.eye(6), x - e * np.eye(6)]))
        return v[0], (v[1:7] - v[7:13]) / (2 * e)

    runs = []
    for s in STARTS:
        x = np.log(s)
        box = [(v - 2, v + 2) for v in x]                          # wide box keeps early steps sane
        x = minimize(value_and_grad, x, jac=True, method="L-BFGS-B", bounds=box,
                     options=dict(maxiter=500, ftol=1e-14, gtol=1e-6)).x
        x = minimize(value_and_grad, x, jac=True, method="BFGS", options=dict(gtol=1e-5)).x
        runs.append((s, x, nll(x)[0]))
    best = min(runs, key=lambda r: r[2])[1]
    h, I = 5e-3, np.eye(6)
    pts = np.array([best + h * (a * I[i] + b * I[j]) for i in range(6) for j in range(6)
                    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
    f = nll(pts).reshape(6, 6, 4)
    H = (f[..., 0] - f[..., 1] - f[..., 2] + f[..., 3]) / (4 * h * h)
    H = (H + H.T) / 2
    if np.linalg.eigvalsh(H).min() <= 0:
        stop("The observed information matrix is not positive definite.")
    return best, np.linalg.inv(H), runs, np.abs(value_and_grad(best)[1]).max()


# --------------------------------------------------------------------------- length of stay (section 6)
def km_cdf(cases, complete):
    """F(u) = P(stay <= u), u = 0..longest observed, by Kaplan-Meier. A patient still in house
    with u days stayed has stay > u, so is at risk at u and censored after it."""
    out = {}
    for cam in CAMPUSES:
        x = cases[cases.CAMPUS == cam]
        seen = x.DISCH_DTTM.notna().to_numpy()
        u = (x.DISCH_DTTM.fillna(complete) - x.ADMIT_DTTM).dt.days.to_numpy()
        grid = np.arange(u.max() + 1)
        at_risk = np.array([(u >= g).sum() for g in grid])
        events = np.array([((u == g) & seen).sum() for g in grid])
        S = np.cumprod(1 - events / at_risk)
        S[-1] = 0.0                                                # zero beyond the longest stay
        out[cam] = 1 - S
    return out


# --------------------------------------------------------------------------- projection (sections 5 and 6)
def project(theta, fx, kappa, c, n_fit, shares, cdf, start_patients, seed):
    """Weekly admissions and daily midnight census for every draw.

    Each random quantity has its own stream derived from the seed, and the i-th admission of a
    given draw and week uses the same random numbers in every scenario. Scenario differences are
    therefore not blurred by simulation noise."""
    n, H = len(theta), 7 * HORIZON_WEEKS
    adm, reff, _ = simulate(theta, fx, kappa, c)
    mu, k = adm[:, n_fit:], theta[:, 5][:, None, None]
    stream = lambda *key: np.random.default_rng(np.random.SeedSequence(seed, spawn_key=key))
    by_age = nbinom.ppf(stream(1).random(mu.shape), k, k / (k + mu)).astype(int)      # step 2
    total = by_age.sum(axis=2)
    by_campus = np.zeros((n, HORIZON_WEEKS, 3), int)
    flow = np.zeros((n, 3, H + 2), int)                            # +1 at admission, -1 at discharge
    rows, cut = np.arange(n), np.cumsum(shares)[:-1]
    for w in range(HORIZON_WEEKS):                                 # step 3
        rng = stream(2, w)
        for i in range(total[:, w].max()):
            u = rng.random((3, n))
            r = rows[total[:, w] > i]
            u = u[:, r]
            day = 7 * w + 1 + (u[0] * 7).astype(int)
            cam = np.searchsorted(cut, u[1], side="right")
            los = np.empty(len(r), int)
            for j, name in enumerate(CAMPUSES):
                m = cam == j
                los[m] = np.searchsorted(cdf[name], u[2][m], side="right")
            by_campus[r, w, cam] += 1
            flow[r, cam, day] += 1
            flow[r, cam, np.minimum(day + los, H + 1)] -= 1
    census = np.cumsum(flow, axis=2)[:, :, 1:H + 1]
    rng = stream(3)                                                # patients in house on day 0
    days = np.arange(1, H + 1)
    for name, u0 in start_patients:
        F = cdf[name]
        p0 = F[u0] if u0 < len(F) else 1.0
        u = rng.random(n)
        if p0 >= 1:                                                # already past the longest stay
            continue
        left = np.searchsorted(F, p0 + u * (1 - p0), side="right") - u0
        census[:, CAMPUSES.index(name)] += left[:, None] > days
    return dict(by_age=by_age, total=total, by_campus=by_campus, census=census, reff=reff)


# --------------------------------------------------------------------------- workbook (section 9)
def put(ws, row, col, value, fmt=None, like=None):
    cell = ws.cell(row, col)
    cell.value = value
    if like is not None:
        for a in ("font", "fill", "border", "alignment", "number_format", "protection"):
            setattr(cell, a, copy.copy(getattr(like, a)))
    if fmt:
        cell.number_format = fmt


def fill_table(ws, rows, fmts):
    """Write all rows from row 2, carrying the layout's row-2 style, and clear anything left over."""
    style = [ws.cell(2, j + 1) for j in range(len(fmts))]
    for i, r in enumerate(rows, start=2):
        for j, v in enumerate(r):
            put(ws, i, j + 1, v, fmts[j], style[j])
    for i in range(len(rows) + 2, ws.max_row + 1):
        for j in range(1, ws.max_column + 1):
            ws.cell(i, j).value = None


def main():
    t0 = time.time()
    ap = argparse.ArgumentParser(description="RSV model v3.0 weekly run")
    for a in ("extract", "notes", "inputs", "layout"):
        ap.add_argument(f"--{a}", required=True)
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--draws", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=20261205)
    ap.add_argument("--run-date", default=dt.date.today().isoformat())
    ap.add_argument("--prepared-by", default="[to be completed by the responsible analyst]")
    ap.add_argument("--add-note", default="")
    a = ap.parse_args()
    if a.draws < 4000:
        stop("The specification requires at least 4,000 draws.")

    # ---- data
    fx = read_inputs(a.inputs)
    ep, n_rows, n_ep, complete = read_extract(a.extract, a.notes)
    cases = ep[ep.case]
    n_fit = ((complete - TIME_ZERO).days + 1) // 7                 # complete Sunday-Saturday weeks
    n_all = n_fit + HORIZON_WEEKS
    wk = fx["weeks"]
    if len(wk) < n_all:
        need = (TIME_ZERO + pd.Timedelta(days=7 * (n_all - 1))).date()
        stop(f"Calendar and Immunization must run to the week starting {need}; add the missing "
             "week(s) to the fixed-inputs workbook.")
    wk = wk.iloc[:n_all]
    day0, first_day, last_day = wk.end[n_fit - 1], wk.start[n_fit], wk.end[n_all - 1]
    last_wk, next_wk = wk.week[n_fit - 1], wk.week[n_fit]
    obs = np.zeros((n_fit, 3), int)
    in_fit = cases[cases.wk < n_fit]
    np.add.at(obs, (in_fit.wk.to_numpy(), in_fit.age.to_numpy()), 1)

    # ---- fit and checks
    kappa, c = wk.kappa.to_numpy(), wk.c.to_numpy()
    xhat, cov, runs, grad = fit(obs, fx, kappa[:n_fit], c[:n_fit])
    est, se = np.exp(xhat), np.sqrt(np.diag(cov))
    adm, reff_hat, state = simulate(est, fx, kappa, c)
    mu_fit = adm[0, :n_fit]
    resid = (obs - mu_fit) / np.sqrt(mu_fit + mu_fit ** 2 / est[5])
    gap_N = np.abs(state[0, :, :4].sum(axis=1) - fx["N"]).max()
    NC = fx["N"][:, None] * fx["C"]
    gap_C = np.abs(NC / NC.T - 1).max()
    nlls = np.array([r[2] for r in runs])
    if gap_N > 0.01 or np.ptp(nlls) > 0.01 or gap_C > 0.01:
        print("WARNING: a section 8 check failed; see Run_Info.", file=sys.stderr)

    # ---- projection inputs
    recent = cases[(cases.wk >= n_fit - SHARE_WEEKS) & (cases.wk < n_fit)]
    share_n = recent.CAMPUS.value_counts().reindex(CAMPUSES, fill_value=0)
    shares = (share_n / share_n.sum()).to_numpy()
    cdf = km_cdf(cases, complete)
    present = lambda df, d: df[(df.ADMIT_DTTM <= d) & ~(df.DISCH_DTTM <= d)]
    counts = lambda df: df.CAMPUS.value_counts().reindex(CAMPUSES, fill_value=0)
    house = present(cases, day0)
    start_patients = [(r.CAMPUS, (day0 - r.ADMIT_DTTM).days) for r in house.itertuples()]
    obs0 = counts(house)

    print(f"Fitted in {time.time() - t0:.0f} s; projecting {a.draws:,} draws", flush=True)
    z = np.random.default_rng(np.random.SeedSequence(a.seed, spawn_key=(0,))).standard_normal((a.draws, 6))
    draws = np.exp(xhat + z @ np.linalg.cholesky(cov).T)           # step 1
    k_nobreak = np.where(wk.brk.str.lower().str.contains(WINTER_BREAK_LABEL), 1.0, kappa)
    out = {s: project(draws, fx, kp, c, n_fit, shares, cdf, start_patients, a.seed)
           for s, kp in zip(SCENARIOS, (kappa, k_nobreak))}
    reff_nb = simulate(est, fx, k_nobreak, c)[1][0]

    # ---- workbook
    wb = openpyxl.load_workbook(a.layout)
    D = "yyyy-mm-dd"
    py = lambda t: pd.Timestamp(t).to_pydatetime()
    dates = [first_day + pd.Timedelta(days=i) for i in range(7 * HORIZON_WEEKS)]

    fill_table(wb["Fit_Weekly"], [
        (wk.week[w], py(wk.end[w]), AGES[g], int(obs[w, g]), round(mu_fit[w, g], 1), round(resid[w, g], 2))
        for w in range(n_fit) for g in range(3)], (None, D, None, "0", "0.0", "0.00"))

    lo, hi = np.percentile(out["BASE"]["reff"], [2.5, 97.5], axis=0)
    fill_table(wb["Reff_Weekly"], [
        (wk.week[w], py(wk.start[w]), kappa[w], round(reff_hat[0, w], 2), round(lo[w], 2), round(hi[w], 2))
        for w in range(n_all)], (None, D, "0.00", "0.00", "0.00", "0.00"))

    z95 = norm.ppf(0.975)
    ws = wb["Parameters"]
    for i, f in enumerate(("0.0000", "#,##0", "0.0000", "0.00000", "0.000000", "0.0")):
        for j, (v, ff) in enumerate(((est[i], f), (se[i], "0.000"), (est[i] * np.exp(-z95 * se[i]), f),
                                     (est[i] * np.exp(z95 * se[i]), f))):
            put(ws, i + 2, j + 3, float(v), ff)
    for j, v in enumerate((round(reff_hat[0, 0], 2), "n/a", round(lo[0], 2), round(hi[0], 2))):
        put(ws, 8, j + 3, v, None if v == "n/a" else "0.00")
    ws.cell(8, 4).alignment = openpyxl.styles.Alignment(horizontal="right")

    rows = []
    for s in SCENARIOS:
        o = out[s]
        for w in range(HORIZON_WEEKS):
            strata = [("SYSTEM", o["total"][:, w])] + [(AGES[g], o["by_age"][:, w, g]) for g in range(3)] \
                + [(CAMPUSES[j], o["by_campus"][:, w, j]) for j in range(3)]
            rows += [(s, wk.week[n_fit + w], py(wk.end[n_fit + w]), nm, *map(int, pctl(x))) for nm, x in strata]
    fill_table(wb["Proj_Weekly"], rows, (None, None, D, None) + ("0",) * 5)

    rows, summ, med = [], [], {}
    for s in SCENARIOS:
        cen = out[s]["census"]
        q = {cam: pctl(cen[:, j]) for j, cam in enumerate(CAMPUSES)}
        q["SYSTEM"] = pctl(cen.sum(axis=1))
        med[s] = {cam: q[cam][2] for cam in q}
        for i, d in enumerate(dates):
            for j, cam in enumerate(CAMPUSES + ["SYSTEM"]):
                p = ["n/a"] * 3 if cam == "SYSTEM" else \
                    [round(float((cen[:, j, i] >= L).mean()), 2) for L in LEVELS[cam]]
                rows.append((s, py(d), cam, *map(int, q[cam][:, i]), *p))
        for j, cam in enumerate(CAMPUSES):
            m, peak = med[s][cam], cen[:, j].max(axis=1)
            first = []
            for L in LEVELS[cam]:
                hit = np.flatnonzero(m >= L)
                first.append("In force" if obs0[cam] >= L else py(dates[hit[0]]) if len(hit) else "None")
            on = 0 if first[0] == "In force" else (dates.index(pd.Timestamp(first[0])) if first[0] != "None" else None)
            off = [] if on is None else on + np.flatnonzero(m[on:] < LEVELS[cam][0])
            summ.append((s, cam, int(obs0[cam]), int(m.max()), py(dates[int(m.argmax())]), *first,
                         *(round(float((peak >= L).mean()), 2) for L in LEVELS[cam][1:]),
                         py(dates[off[0]]) if len(off) else "None"))
    fill_table(wb["Census_Daily"], rows, (None, D, None) + ("0",) * 5 + ("0.00",) * 3)
    for i in range(2, len(rows) + 2):                              # keep n/a visually right-aligned
        for j in (9, 10, 11):
            wb["Census_Daily"].cell(i, j).alignment = openpyxl.styles.Alignment(horizontal="right")

    ws = wb["Summary"]
    ws["C1"] = f"RSV census {day0:%Y-%m-%d} (observed)"
    foot = ws["A10"].value
    foot = re.sub(r"Horizon \S+ to [\d-]+", f"Horizon {first_day:%Y-%m-%d} to {last_day:%Y-%m-%d}", foot)
    ws["A10"] = re.sub(r"observed census on [\d-]+", f"observed census on {day0:%Y-%m-%d}", foot)
    for i, r in enumerate(summ, start=2):
        for j, v in enumerate(r):
            put(ws, i, j + 1, v, D if isinstance(v, dt.datetime) else "0.00" if j in (8, 9) else None)
            if j >= 2:
                ws.cell(i, j + 1).alignment = openpyxl.styles.Alignment(horizontal="right")

    # ---- Run_Info
    flag = np.argwhere(np.abs(resid) > 2)
    n_next = int((cases.wk == n_fit).sum())
    med_next = int(pctl(out["BASE"]["total"][:, 0])[2])
    later = [day0 + pd.Timedelta(days=i) for i in range(1, (complete - day0).days + 1)]
    listed = lambda cnt: "/".join(str(int(cnt[x])) for x in CAMPUSES)
    other = ep[~ep.case]
    n_days = f"{(complete - first_day).days + 1} of 7 days, {first_day:%Y-%m-%d} to {complete:%Y-%m-%d}"
    br = [w for w in range(n_fit, n_all) if k_nobreak[w] != kappa[w]]
    corr = cov[0, 2] / (se[0] * se[2])
    notes = []
    if later:
        notes.append(
            "Census after the fit window (KWD/PMN/SFL), from the extract, model case definition: "
            + "; ".join(f"{d:%d %b} {listed(counts(present(cases, d)))}" for d in later)
            + ". These are minimum counts because some results were pending. They are not used in the projection "
              "(spec 6). Projected medians for the same dates: "
            + "; ".join(f"{d:%d %b} " + "/".join(str(int(med['BASE'][x][i])) for x in CAMPUSES)
                        for i, d in enumerate(later[:len(dates)])) + ".")
    notes.append("Patients outside the case definition (mostly hospital-onset) are not in any census in this workbook. They "
                 "would add " + "; ".join(f"{listed(counts(present(other, d)))} on {d:%d %b}" for d in sorted({day0, complete}))
                 + " (KWD/PMN/SFL). Allow for them when comparing with the actual bedside census.")
    flat = []
    for x in CAMPUSES:
        near = np.flatnonzero(med["BASE"][x] >= med["BASE"][x].max() - 1)
        flat.append(f"{x} {dates[near[0]]:%d %b} to {dates[near[-1]]:%d %b}")
    notes.append("The peak is a plateau, so read the peak date loosely. BASE P50 is within 1 patient of its peak: "
                 + "; ".join(flat) + ".")
    notes.append("Campus shares from the last four fit weeks: " + ", ".join(
        f"{x} {v:.3f} ({int(m)})" for x, v, m in zip(CAMPUSES, shares, share_n)) + ". Mean stay (KM), days: "
        + ", ".join(f"{x} {(1 - cdf[x]).sum():.2f}" for x in CAMPUSES) + ".")
    if br:
        notes.append("Reff_Weekly is BASE. NOBREAK Reff: " + ", ".join(
            f"{wk.week[w]} {reff_nb[w]:.2f}" for w in range(br[0], n_all)) + ".")
    notes.append("Intervals cover parameter, weekly count, day, campus and stay variation. They do not cover error in the "
                 "fixed inputs, campus shares, stay distribution or equal-day assumption, so true uncertainty is wider.")
    notes.append(f"beta and the h values are strongly correlated (beta-h1 {corr:.2f}). Projections use the joint "
                 "distribution; do not interpret h as a hospitalization risk.")
    notes.append(f"Protected share c(w) is the Program's planning figure from {wk.week[wk.status == 'PROJ'].min()}."
                 if (wk.status == "PROJ").any() else "Protected share c(w) is actual for all weeks.")
    notes.append("Percentiles are inverted-CDF (whole counts). Summary dates use the P50 in Census_Daily. Reff(0) has no "
                 "SE because its interval comes from the draws.")
    if a.add_note:
        notes.append(a.add_note)

    entries = {
        2: f"RSV_model_run_{last_wk}", 3: SPEC, 4: f"{last_wk} / {day0:%Y-%m-%d}",
        5: Path(a.extract).name, 6: a.run_date, 7: a.prepared_by,
        8: f"Python {platform.python_version()}; numpy {np.__version__}; scipy {scipy.__version__}; "
           f"pandas {pd.__version__}; openpyxl {openpyxl.__version__}",
        9: Path(__file__).name, 10: f"{a.seed} / {a.draws:,}",
        12: n_rows, 13: n_ep, 14: int((~ep.case).sum()), 15: len(cases), 16: int(obs.sum()),
        18: f"{'Pass' if gap_N <= 0.01 else 'FAIL'}. Largest |S+E+I+R - N| at any week end, any age group: {gap_N:.1e} persons",
        19: f"{'Pass' if gap_C <= 0.01 else 'FAIL'}. Largest difference between NaCab and NbCba: {100 * gap_C:.2f}%",
        20: f"{'Pass' if np.ptp(nlls) <= 0.01 else 'FAIL'}. {len(runs)} starts; minimum NLL "
            + ", ".join(f"{v:.4f}" for v in nlls) + f". Range {np.ptp(nlls):.1e}. Largest gradient {grad:.1e}",
        21: f"{len(flag)} of {resid.size}" + (": " + "; ".join(
            f"{wk.week[w]} {AGES[g]} ({resid[w, g]:+.2f}, observed {obs[w, g]}, fitted {mu_fit[w, g]:.1f})"
            for w, g in flag) if len(flag) else ""),
        22: (f"{n_next} cases admitted in {n_days} (some results pending); modeled median for the full week "
             f"{med_next}. Information only") if n_next or later else
            f"No days after the fit window in this extract; modeled median for the full week {med_next}",
        23: "\n".join(f"{i}. {t}" for i, t in enumerate(notes, 1)),
    }
    ws = wb["Run_Info"]
    ws["A16"] = f"Episodes in fit (weeks {wk.week[0]} to {last_wk})"
    ws["A22"] = f"8.5 Week {next_wk} to date"
    for r, v in entries.items():
        ws.cell(r, 2).value = v
        ws.cell(r, 2).alignment = openpyxl.styles.Alignment(wrap_text=True, vertical="top", horizontal="left")
        ws.cell(r, 1).alignment = openpyxl.styles.Alignment(wrap_text=True, vertical="top")
        lines = sum(1 + (len(p) - 1) // 82 for p in str(v).split("\n"))
        if lines > 1:
            ws.row_dimensions[r].height = min(409, 15 * lines + 3)
    for s in wb:                                                   # printing only
        s.page_setup.orientation = "landscape"
        s.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
        s.page_setup.fitToWidth, s.page_setup.fitToHeight = 1, 0
        s.print_title_rows = "1:1"
    wb.active = 0
    dest = Path(a.outdir) / f"RSV_model_run_{last_wk}.xlsx"
    wb.save(dest)

    # ---- console log
    print(f"Wrote {dest} in {time.time() - t0:.0f} s")
    print(f"Rows {n_rows}, episodes {n_ep}, cases {len(cases)}, in fit {int(obs.sum())}")
    print("Estimates:", ", ".join(f"{n}={v:.5g} (SE log {e:.3f})" for n, v, e in zip(PAR_NAMES, est, se)))
    for r in summ:
        print("  ", *(x.date() if isinstance(x, dt.datetime) else x for x in r))


if __name__ == "__main__":
    main()
