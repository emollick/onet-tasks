#!/usr/bin/env python3
"""
Total phosphorus loads to Lake Corley: annual loads and goal comparison.

Run:   python tp_loads.py --inputs ../../inputs --out ../run [--boot 2000]
Makes: results.json, the Excel workbook and three figures in --out.
See README.md for the yearly update steps. Everything that should change from
year to year is in the SETTINGS block.

Method in brief
  1. Fill gaps in the hourly flow record from the other two gages, matched at the
     gap edges and to the surveyed or indirect peak where Field Services has one.
  2. Put all river TP on one laboratory basis (EPA 365.4). Persulfate (SM 4500-P J)
     results are raised by a TSS-dependent factor fitted to the 2019-20 splits.
  3. Regress ln(TP) on flow, season, rising/falling limb and water year, by maximum
     likelihood with results below the reporting limit treated as censored.
     At CS-1 the outfall load is an additive, known term, so the regression is for the
     nonpoint part only.
  4. Predict every hour; sum to water years (actual flows) and to the full 12-year flow
     record with each period's water-year terms (same flows).
  5. 95 percent intervals: block bootstrap (two-week blocks, drawn jointly for the three
     stations within each water year; splits redrawn too) plus prediction error.
"""
import argparse, json, os
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm

# ------------------------------------------------------------------ SETTINGS
FLOW_FILE = "flow_hourly_wy2014_2025.csv.gz"
LIMS_FILE = "river_samples_lims_export.csv"
OUTFALL_FILE = "outfall001_daily_2013_2025.xlsx"
SPLIT_FILE = "tp_split_samples_2019.xlsx"
FIRST_WY, LAST_WY = 2014, 2025
BASE, ASSESS = (2014, 2017), (2022, 2025)      # goal periods, Plan section 3.3
# One slope of ln(TP) on ln(flow) for the whole record. To let it differ by period list the
# periods here, e.g. [(2014, 2017), (2018, 2021), (2022, 2025)]; run as a check below.
SLOPE_GROUPS = [(FIRST_WY, LAST_WY)]
SEPARATE = [(FIRST_WY, 2017), (2018, 2021), (2022, LAST_WY)]   # used for the checks
LIMB_K, LIMB_H = 3.0, 2   # limb term = tanh(K * ln(flow now / flow H hours ago)); best fit of those tried
# Peaks established after an outage (gage notes): station, window, cfs, 1-sd error
PEAKS = [("CS-1", "2016-02-26 02:00", "2016-02-28 00:00", 2500.0, 0.10),
         ("CS-1", "2024-09-26 19:00", "2024-09-29 00:00", 2700.0, 0.075)]
K_RIVER, K_EFF, CFS_PER_MGD = 5.394, 8.34, 1.5472   # QP-14 section 9
SEED = 2026
STATIONS = ["CS-4", "CS-1", "PR-1"]
# ---------------------------------------------------------------------------
YEARS = list(range(FIRST_WY, LAST_WY + 1))
T0 = pd.Timestamp(f"{FIRST_WY-1}-10-01")


def wyear(t):
    t = pd.DatetimeIndex(t)
    return np.asarray(t.year + (t.month >= 10))


# ------------------------------------------------------------------ INPUT
def read_inputs(d):
    f = pd.read_csv(os.path.join(d, FLOW_FILE), parse_dates=["datetime_est"])
    Q = f.pivot(index="datetime_est", columns="station", values="flow_cfs")[STATIONS]
    full = pd.date_range(T0, f"{LAST_WY}-09-30 23:00", freq="h")
    assert Q.index.equals(full), "flow record is not a complete hourly index"
    s = pd.read_csv(os.path.join(d, LIMS_FILE), parse_dates=["collected_est"])
    assert not s.duplicated(["sample_id", "analyte"]).any()
    s = s[s.sample_type.isin(["ROUTINE", "STORM"])]          # FD and FB are QC only
    tp = s[s.analyte == "TP"].set_index("sample_id")
    tss = s[s.analyte == "TSS"].set_index("sample_id")
    w = tp[["station", "collected_est", "sample_type", "event_id", "lab"]].copy()
    w["tp"], w["cens"] = tp.result, tp.qualifier.eq("U")
    w["tss"] = tss.result
    w["wy"] = wyear(w.collected_est)
    w = w[w.wy.between(FIRST_WY, LAST_WY)]
    o = pd.read_excel(os.path.join(d, OUTFALL_FILE), header=3)
    o.columns = ["date", "mgd", "tp", "tss", "type"]
    o = o.set_index("date")
    p = pd.read_excel(os.path.join(d, SPLIT_FILE), header=3)
    p.columns = ["id", "station", "t", "type", "tss", "cswa", "qc", "bran", "qb", "rpd"]
    p = p[p.qc.isna() & p.qb.isna()].reset_index(drop=True)
    return Q, w, o, p


# ------------------------------------------------------------------ FLOW GAPS
LAGS = {"CS-1": {"CS-4": range(0, 9), "PR-1": range(0, 9)},
        "PR-1": {"CS-4": range(-2, 5), "CS-1": range(-6, 1)},
        "CS-4": {"CS-1": range(-8, 1), "PR-1": range(-4, 2)}}


def gap_groups(mask):
    k = (mask != mask.shift()).cumsum()[mask]
    return [ix for _, ix in mask[mask].groupby(k).groups.items()]


def edge_blend(p, resid, ix):
    """Predicted ln flow plus the edge residuals, interpolated across the gap."""
    a = resid.get(ix[0] - pd.Timedelta("1h"), np.nan)
    z = resid.get(ix[-1] + pd.Timedelta("1h"), np.nan)
    a = z if np.isnan(a) else a
    z = a if np.isnan(z) else z
    u = (np.arange(len(ix)) + 1) / (len(ix) + 1)
    return p[ix].values + a + (z - a) * u


def fill_gaps(Q):
    """ln flow on the other two gages (lagged 0-8 h, squared, 24-h mean), weighted toward high
    flow, then tied to the record at both gap edges and to any surveyed peak."""
    L, out, rows = np.log(Q), Q.copy(), []
    for t in STATIONS:
        c = []
        for donor, lags in LAGS[t].items():
            for l in lags:
                c.append(L[donor].shift(l).rename(f"{donor}{l}"))
            m = L[donor].rolling(3, center=True, min_periods=1).mean().shift(int(np.mean(lags)))
            c.append((m ** 2).rename(donor + "sq"))
            c.append(L[donor].rolling(24, min_periods=1).mean().rename(donor + "d"))
        X = pd.concat(c, axis=1); X["one"] = 1.0
        ok = X.notna().all(axis=1) & L[t].notna()
        wt = np.exp((L[t][ok] - L[t][ok].median()) / 2).values
        b = np.linalg.lstsq(X[ok].values * wt[:, None], L[t][ok].values * wt, rcond=None)[0]
        p = X @ b
        resid = (L[t] - p).where(ok)

        def test(ix):
            """Blank known hours ix, refill, return ln error in volume and in sum of Q^1.7,
            a stand-in for load."""
            if not ok.reindex(ix).fillna(False).astype(bool).all():
                return None
            y, q = np.exp(edge_blend(p, resid, ix)), Q[t][ix].values
            return np.log(y.sum() / q.sum()), np.log((y ** 1.7).sum() / (q ** 1.7).sum())

        hi = Q[t].quantile(0.99)
        tops = Q.index[(Q[t] == Q[t].rolling(73, center=True, min_periods=40).max()) & (Q[t] > hi)]
        storm = [test(pd.date_range(k - pd.Timedelta("14h"), k + pd.Timedelta("60h"), freq="h")) for k in tops]
        storm = np.array([e for e in storm if e])
        dry = [test(Q.index[i:i + 48]) for i in range(200, len(Q) - 300, 157)
               if Q[t].iloc[i:i + 48].max() < Q[t].quantile(0.9)]
        dry = np.array([e for e in dry if e])
        for ix in gap_groups(Q[t].isna()):
            y = edge_blend(p, resid, ix)
            reg_peak, note = np.exp(y.max()), "Regression on other two gages"
            e = storm if reg_peak > hi else dry
            for st, a, z, pk, s in PEAKS:
                if st == t and pd.Timestamp(a) in ix:
                    # scale the hump so its top equals the surveyed peak; the weight falls to
                    # zero at low flow and at the gap edges
                    tt = (ix >= a) & (ix <= z)
                    lo, top = y.min(), y[tt].max()
                    y = y + np.where(tt, np.clip((y - lo) / (top - lo), 0, 1), 0) * (np.log(pk) - top)
                    note = f"Regression, peak set to {pk:,.0f} cfs"
            out.loc[ix, t] = np.exp(y)
            rows.append(dict(station=t, start=ix[0], end=ix[-1] + pd.Timedelta("1h"), hours=len(ix),
                             peak=float(np.exp(y).max()), reg_peak=float(reg_peak), mean=float(np.exp(y).mean()),
                             sd_vol=float(e[:, 0].std()), sd_load=float(e[:, 1].std()), n_test=len(e),
                             method=note, ix=ix))
    return out, rows


# ------------------------------------------------------------------ OUTFALL
def outfall_daily(o):
    d = o.copy()
    d["tpi"] = np.exp(np.log(d.tp).interpolate().bfill())
    d["lb"] = d.mgd * d.tpi * K_EFF
    d["cfs"] = d.mgd * CFS_PER_MGD
    return d


def outfall_boot(d, rng):
    """Deviation of annual load when composite weeks are redrawn (flow is metered daily)."""
    out = {}
    for y, g in d.groupby(wyear(d.index)):
        c = g.dropna(subset=["tp"]); wk = (c.index.dayofyear // 7).values
        # blocks are drawn within thirds of the year so a mid-year upgrade stays in place
        third = (np.arange(len(c)) * 3 // len(c)); dev = 0.0
        tot = g.lb.sum()
        for k in range(3):
            cc, w = c[third == k], wk[third == k]; u = np.unique(w)
            r0 = (cc.mgd * cc.tp).sum() / cc.mgd.sum()
            pick = np.concatenate([np.flatnonzero(w == j) for j in rng.choice(u, len(u))])
            r1 = (cc.mgd.values[pick] * cc.tp.values[pick]).sum() / cc.mgd.values[pick].sum()
            dev += (r1 - r0) * g.mgd.sum() / 3 * K_EFF
        out[y] = tot + dev
    return out


# ------------------------------------------------------------------ LAB BASIS
def lab_fit(p, form="log"):
    """ln(EPA 365.4 / persulfate) as a function of TSS. Returns a function of TSS."""
    y, t = np.log(p.cswa / p.bran).values, p.tss.values.astype(float)
    if form == "none":
        return lambda s: np.zeros(len(s))
    if form == "constant":
        return lambda s, a=y.mean(): np.full(len(s), a)
    if form == "log":
        b = np.polyfit(np.log(t), y, 1)
        return lambda s: np.clip(np.polyval(b, np.log(s)), 0, None)
    if form == "linear":
        b = np.polyfit(t, y, 1)
        return lambda s: np.clip(np.polyval(b, np.clip(s, None, t.max())), 0, None)
    if form == "saturating":
        from scipy.optimize import curve_fit
        f = lambda s, a, c: a * s / (s + abs(c))
        b = curve_fit(f, t, y, p0=[.3, 80], maxfev=20000)[0]
        return lambda s: f(s, *b)
    raise ValueError(form)


# ------------------------------------------------------------------ REGRESSION
def add_flow_terms(w, Qf, out):
    """Flow at the sampling minute and LIMB_H hours earlier, from hourly means centred at :30."""
    x = np.arange(len(Qf)) + 0.5
    w = w.copy()
    h = (w.collected_est - T0).dt.total_seconds().values / 3600
    for st in STATIONS:
        i = (w.station == st).values
        lq = np.log(Qf[st].values)
        w.loc[i, "q"] = np.exp(np.interp(h[i], x, lq))
        w.loc[i, "q_before"] = np.exp(np.interp(h[i] - LIMB_H, x, lq))
    day = w.collected_est.dt.normalize()
    w["eff_lb"], w["eff_cfs"] = out.lb.reindex(day).values, out.cfs.reindex(day).values
    cs1 = w.station == "CS-1"
    w.loc[~cs1, ["eff_lb", "eff_cfs"]] = 0.0
    w["qn"] = w.q - w.eff_cfs                       # flow without plant effluent
    w["x"] = np.log(w.qn / 100)
    w["h"] = np.tanh(LIMB_K * np.log(w.q / w.q_before))   # +1 rising, -1 falling, 0 steady
    w["doy"] = w.collected_est.dt.dayofyear
    return w


def design(x, h, doy, wy, limb=True, extra=None):
    a = 2 * np.pi * np.asarray(doy) / 365.25
    c = [(wy == y) * 1.0 for y in YEARS]
    c += [((wy >= lo) & (wy <= hi)) * x for lo, hi in SLOPE_GROUPS]
    c += [x ** 2, x ** 3, np.sin(a), np.cos(a)]
    if limb:
        c += [h, h * x]
    if extra == "limb_by_period":
        c += [h * (wy > 2018)]
    return np.column_stack(c)


def fit(X, x, y, cens, q, qn, eff_lb, start=None):
    """Max. likelihood. TP = (nonpoint load + outfall load) / flow.
    ln-sd of the nonpoint part is exp(s0 + s1 x); of the outfall part exp(s2)."""
    k, n = X.shape[1], len(y); point = eff_lb.max() > 0

    def nll(p):
        b, s0, s1, s2 = p[:k], p[k], p[k + 1], p[k + 2]
        L = np.exp(np.clip(X @ b, -20, 10)) * qn * K_RIVER
        tot = L + eff_lb; fr = L / tot; mu = np.log(tot / (K_RIVER * q))
        va, ve = np.exp(2 * (s0 + s1 * x)), np.exp(2 * s2)
        v = fr ** 2 * va + (1 - fr) ** 2 * ve; sd = np.sqrt(v); z = (y - mu) / sd
        lc = norm.logcdf(z)
        ll = np.where(cens, lc, -0.5 * z * z - np.log(sd))
        m = np.exp(norm.logpdf(z) - lc)
        d_mu = np.where(cens, -m / sd, z / sd)                      # dll/dmu
        d_v = np.where(cens, -m * z, z * z - 1) / (2 * v)           # dll/dv
        dfr = fr * (1 - fr)
        g_eta = d_mu * fr + d_v * (2 * fr * va - 2 * (1 - fr) * ve) * dfr
        g = np.r_[X.T @ g_eta, (d_v * fr ** 2 * 2 * va).sum(), (d_v * fr ** 2 * 2 * va * x).sum(),
                  (d_v * (1 - fr) ** 2 * 2 * ve).sum() + (0 if point else -2 * (s2 + 2))]
        return -ll.sum() + (0 if point else (s2 + 2) ** 2), -g

    if start is None:
        start = np.r_[np.linalg.lstsq(X, y, rcond=None)[0], -1.2, 0.2, -2.0]
        if point:
            start[:k] = 0; start[:len(YEARS)] = -3.0
            start[len(YEARS):len(YEARS) + len(SLOPE_GROUPS)] = 0.6
    m = minimize(nll, start, jac=True, method="BFGS", options=dict(maxiter=600, gtol=1e-3))
    return m.x, m.fun


def fit_station(g, lab, limb=True, start=None, extra=None):
    y = np.log(g.tp.values) + np.where(g.lab.values == "CSWA", 0.0, lab(g.tss.values))
    X = design(g.x.values, g.h.values, g.doy.values, g.wy.values, limb, extra)
    return fit(X, g.x.values, y, g.cens.values, g.q.values, g.qn.values, g.eff_lb.values, start)


# ------------------------------------------------------------------ PREDICTION
class Hourly:
    """Hourly flow terms for one station, held once and reused by the bootstrap."""
    def __init__(self, st, Qf, out):
        q = Qf[st].values; day = Qf.index.normalize()
        cfs = out.cfs.reindex(day).values if st == "CS-1" else 0.0
        self.q, self.qn = q, q - cfs
        self.x = np.log(self.qn / 100)
        lq = np.log(q)
        self.h = np.tanh(LIMB_K * np.r_[np.zeros(LIMB_H), lq[LIMB_H:] - lq[:-LIMB_H]])
        self.doy = Qf.index.dayofyear.values; self.wy = wyear(Qf.index)
        self.n_yr = len(YEARS)
        # columns other than the water-year and slope columns
        a = 2 * np.pi * self.doy / 365.25
        self.Z = np.column_stack([self.x ** 2, self.x ** 3, np.sin(a), np.cos(a), self.h, self.h * self.x])
        self.slope_idx = np.array([[lo <= y <= hi for lo, hi in SLOPE_GROUPS].index(True) for y in YEARS])

    def lb(self, p, limb=True, year=None, extra=None):
        """Expected nonpoint lb per hour (mean, not median). year: use that water year's
        terms for every hour; None: each hour's own water year."""
        ny, ns = self.n_yr, len(SLOPE_GROUPS)
        k = len(p) - 3; a, s = p[:ny], p[ny:ny + ns]; r = p[ny + ns:k]
        eta = self.Z[:, :6 if limb else 4] @ r[:6 if limb else 4]
        if extra == "limb_by_period":
            late = (self.wy > 2018) if year is None else (year > 2018)
            eta = eta + r[6] * self.h * late
        j = self.wy - FIRST_WY if year is None else np.full(len(self.x), year - FIRST_WY)
        eta = eta + a[j] + s[self.slope_idx[j]] * self.x
        v = np.exp(2 * (p[k] + p[k + 1] * self.x))
        return np.exp(eta + v / 2) * self.qn * K_RIVER / 24

    def annual(self, p, **kw):
        return np.bincount(self.wy - FIRST_WY, self.lb(p, **kw), minlength=self.n_yr)

    def period(self, p, per, keep=None, **kw):
        """Average annual load with the period's terms run over one common set of flows."""
        keep = np.ones(len(self.x), bool) if keep is None else keep
        n = keep.sum() / (365.25 * 24)
        # years in a period share slopes, so the sum factors by year intercept
        tot = [self.lb(p, year=y, **kw)[keep].sum() / n for y in range(per[0], per[1] + 1)]
        return float(np.mean(tot))


def event_share(g, resid):
    """Share of residual variance common to a whole storm, from sample pairs in an event."""
    d = g.assign(z=resid)[g.event_id.notna()]; num = cnt = 0.0
    for _, e in d.groupby("event_id"):
        z = e.z.values; num += (z.sum() ** 2 - (z ** 2).sum()) / 2; cnt += len(z) * (len(z) - 1) / 2
    return float(np.clip(num / cnt / np.mean(resid ** 2), 0, 0.9))


def std_resid(g, lab, p, **kw):
    y = np.log(g.tp.values) + np.where(g.lab.values == "CSWA", 0.0, lab(g.tss.values))
    X = design(g.x.values, g.h.values, g.doy.values, g.wy.values, kw.get("limb", True), kw.get("extra"))
    k = X.shape[1]; L = np.exp(X @ p[:k]) * g.qn.values * K_RIVER; tot = L + g.eff_lb.values; fr = L / tot
    sd = np.sqrt(fr ** 2 * np.exp(2 * (p[k] + p[k + 1] * g.x.values)) + (1 - fr) ** 2 * np.exp(2 * p[k + 2]))
    return (y - np.log(tot / (K_RIVER * g.q.values))) / sd


def pct(a, b):
    return 100 * (b / a - 1)


# ------------------------------------------------------------------ POINT ESTIMATES
def estimate(w, lab, H, off, limb=True, keep=None, extra=None, starts=None):
    """All headline quantities for one data set."""
    P, ann, per = {}, {}, {}
    for st in STATIONS:
        g = w[w.station == st]
        P[st], _ = fit_station(g, lab, limb, None if starts is None else starts[st], extra)
        ann[st] = H[st].annual(P[st], limb=limb, extra=extra)
        per[st] = tuple(H[st].period(P[st], pp, keep, limb=limb, extra=extra) for pp in (BASE, ASSESS))
    o = np.array([off[y] for y in YEARS])
    ann = {"CS-4": ann["CS-4"], "CS-1": ann["CS-1"] + o, "PR-1": ann["PR-1"], "Outfall": o,
           "NP": ann["CS-1"] + ann["PR-1"], "NP CS-1": ann["CS-1"]}
    oo = tuple(np.mean([off[y] for y in range(p[0], p[1] + 1)]) for p in (BASE, ASSESS))
    per = {"Outfall": oo, "NP CS-1": per["CS-1"], "PR-1": per["PR-1"],
           "NP": tuple(per["CS-1"][i] + per["PR-1"][i] for i in (0, 1)), "CS-4": per["CS-4"]}
    per["All"] = tuple(per["NP"][i] + oo[i] for i in (0, 1))
    return P, ann, per


def ar1(n, tau, rng):
    from scipy.signal import lfilter
    r = np.exp(-1 / tau); e = rng.standard_normal(n); e[0] /= np.sqrt(1 - r * r)
    return lfilter([np.sqrt(1 - r * r)], [1, -r], e)


def bootstrap(w, splits, H, out, gaps, P0, share, n, seed=SEED, limb=True, unadjusted=False):
    rng = np.random.default_rng(seed)
    w = w.copy(); w["blk"] = ((w.collected_est - T0).dt.days // 14)
    # blocks that straddle 1 October are split so every block sits in one water year
    w["blk"] = w.blk.astype(str) + "_" + w.wy.astype(str)
    by = {b: ix for b, ix in w.groupby("blk").indices.items()}
    blocks = {y: sorted({b for b in by if b.endswith(str(y))}) for y in YEARS}
    A, R = [], []
    for it in range(n):
        idx = np.concatenate([by[b] for y in YEARS for b in rng.choice(blocks[y], len(blocks[y]))])
        wb = w.iloc[idx]; lab = lab_fit(splits.iloc[rng.integers(0, len(splits), len(splits))], "none" if unadjusted else "log")
        off = outfall_boot(out, rng)
        _P, ann, per = estimate(wb, lab, H, off, starts=P0, limb=limb)
        # prediction error of the loads that actually occurred
        for st in STATIONS:
            p = _P[st]; h = H[st]; sd = np.exp(p[-3] + p[-2] * h.x)
            c = share[st]     # storm-scale part (24-h memory) plus short-term part
            e = np.sqrt(c) * ar1(len(sd), 24, rng) + np.sqrt(1 - c) * ar1(len(sd), 1, rng)
            l = h.lb(p, limb=limb)
            f = np.exp(sd * e - sd ** 2 / 2)
            for g in gaps:
                if g["station"] == st:
                    i = int((g["ix"][0] - T0) / pd.Timedelta("1h"))
                    f[i:i + g["hours"]] *= np.exp(rng.normal(0, g["sd_load"]))
            dev = np.bincount(h.wy - FIRST_WY, l * (f - 1), minlength=len(YEARS))
            for k in {"CS-4": ["CS-4"], "CS-1": ["CS-1", "NP CS-1", "NP"], "PR-1": ["PR-1", "NP"]}[st]:
                ann[k] = ann[k] + dev
        A.append(ann); R.append(per)
        if (it + 1) % 100 == 0:
            print("  bootstrap", it + 1, flush=True)
    return A, R


def ci(v):
    return [float(a) for a in np.percentile(v, [2.5, 97.5])]


# ------------------------------------------------------------------ CHECKS
def lims_lab_check(w, lab):
    """Second line of evidence on the lab change, independent of the splits: TP at a given TSS
    in the station record before and after 1 July 2019 (CS-4 and PR-1, no effluent)."""
    import statsmodels.api as sm
    rows = []; edges = [5, 10, 20, 50, 100, 200, 500, 5000]
    for st in ("CS-4", "PR-1"):
        g = w[(w.station == st) & ~w.cens & (w.tss > edges[0])]
        t = np.log(g.tss.values / 50); B = (g.lab != "CSWA").values
        bins = pd.cut(g.tss, edges); D = [np.ones(len(g)), t, t ** 2, t ** 3]
        cats = list(bins.cat.categories)
        D += [(B & (bins == c).values) * 1.0 for c in cats]
        m = sm.OLS(np.log(g.tp.values), np.column_stack(D)).fit()
        for i, c in enumerate(cats):
            mid = float(g.tss[B & (bins == c).values].median())
            rows.append(dict(station=st, tss_range=f"{int(c.left)} to {int(c.right)}", tss_median=mid,
                             n=int((B & (bins == c).values).sum()), lims_gap=100 * (1 - np.exp(m.params[4 + i])),
                             lo=100 * (1 - np.exp(m.params[4 + i] + 1.96 * m.bse[4 + i])),
                             hi=100 * (1 - np.exp(m.params[4 + i] - 1.96 * m.bse[4 + i])),
                             split_gap=100 * (1 - np.exp(-float(lab(np.array([mid]))[0])))))
        # sampler change alone (Oct 2018 to Jun 2019, still the Authority lab)
        G = w[(w.station == st) & ~w.cens & (w.tss > edges[0]) & (w.lab == "CSWA")]
        t = np.log(G.tss.values / 50); late = (G.collected_est >= "2018-10-01").values * 1.0
        m = sm.OLS(np.log(G.tp.values), np.column_stack([np.ones(len(G)), t, t ** 2, t ** 3, late])).fit()
        rows.append(dict(station=st, tss_range="Oct 2018 to Jun 2019, same lab", tss_median=np.nan, n=int(late.sum()),
                         lims_gap=100 * (1 - np.exp(m.params[4])), lo=100 * (1 - np.exp(m.params[4] + 1.96 * m.bse[4])),
                         hi=100 * (1 - np.exp(m.params[4] - 1.96 * m.bse[4])), split_gap=0.0))
    return rows


def tss_change(w, H):
    """Same regression on TSS, which stayed in one laboratory: percent change, same flows."""
    z = w.copy(); z["tp"], z["cens"], z["eff_lb"] = z.tss, False, 0.0; out = {}
    for st in STATIONS:
        p, _ = fit_station(z[z.station == st], lambda s: np.zeros(len(s)))
        out[st] = float(pct(H[st].period(p, BASE), H[st].period(p, ASSESS)))
    return out


def scenarios(w, sp, H, Qf, out, off):
    """Percent change under other reasonable choices. Nothing here feeds the main result."""
    global SLOPE_GROUPS, LIMB_K, LIMB_H
    lab, none, res = lab_fit(sp), lab_fit(sp, "none"), []
    wy = H["CS-1"].wy

    def add(group, name, per):
        res.append(dict(group=group, name=name, **{k: [float(per[k][0]), float(per[k][1]), float(pct(*per[k]))]
                                                  for k in ("NP CS-1", "PR-1", "NP", "CS-4")}))
        print(f"  {name:62s}", {k: round(v[2], 1) for k, v in res[-1].items() if isinstance(v, list)}, flush=True)
    E = lambda **k: estimate(k.pop("w", w), k.pop("lab", lab), k.pop("H", H), off, **k)[2]
    # The bridge lets flow slope differ by period, as fitting each period alone would do.
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}
    add("bridge", "No adjustment for laboratory or sampler", E(lab=none, limb=False, H=Hs))
    add("bridge", "Laboratory adjusted only", E(limb=False, H=Hs))
    add("bridge", "Sampler timing adjusted only", E(lab=none, H=Hs))
    add("bridge", "Both adjusted", E(H=Hs))
    SLOPE_GROUPS = keep0
    add("bridge", "Both adjusted, one flow slope (reported result)", E())
    add("alt", "Laboratory factor the same at every TSS (fits splits poorly)", E(lab=lab_fit(sp, "constant")))
    add("alt", "Laboratory factor linear in TSS", E(lab=lab_fit(sp, "linear")))
    add("alt", "Laboratory factor levels off at high TSS", E(lab=lab_fit(sp, "saturating")))
    add("alt", "Limb effect allowed to differ before and after October 2018", E(extra="limb_by_period"))
    r = w[(w.h > 0) | (w.sample_type == "ROUTINE")]
    add("alt", "Rising-limb storm bottles only in all years, no limb term", E(w=r, limb=False))
    add("alt", "Same flows = baseline years only", E(keep=wy <= BASE[1]))
    add("alt", "Same flows = assessment years only", E(keep=wy >= ASSESS[0]))
    SLOPE_GROUPS = SEPARATE
    add("alt", "Flow slope allowed to differ by period", E(H=Hs))
    SLOPE_GROUPS = keep0
    k0 = LIMB_K, LIMB_H
    for LIMB_K, LIMB_H in ((8.0, 1), (5.0, 3)):
        w2 = add_flow_terms(w.drop(columns=["q", "qn"]), Qf, out)
        add("alt", f"Limb measured over {LIMB_H} hour" + ("s" if LIMB_H > 1 else ""),
            E(w=w2, H={s: Hourly(s, Qf, out) for s in STATIONS}))
    LIMB_K, LIMB_H = k0
    return res


def side_intervals(w, sp, H, Qf, out, gaps, off, share, n):
    """95 percent intervals for two bridge rows, and a test of one flow slope against three."""
    global SLOPE_GROUPS
    lab, none = lab_fit(sp), lab_fit(sp, "none")
    one = sum(fit_station(w[w.station == s], lab)[1] for s in STATIONS)
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}; res = {}
    three = sum(fit_station(w[w.station == s], lab)[1] for s in STATIONS)
    for name, kw in (("raw", dict(limb=False, unadjusted=True)), ("separate_slopes", {})):
        P0, _, _ = estimate(w, none if name == "raw" else lab, Hs, off, limb=kw.get("limb", True))
        _, R = bootstrap(w, sp, Hs, out, gaps, P0, share, n, **kw)
        res[name] = {k: ci([pct(*r[k]) for r in R]) for k in ("NP CS-1", "PR-1", "NP", "CS-4")}
    SLOPE_GROUPS = keep0
    from scipy.stats import chi2
    lr, df = 2 * (one - three), 2 * len(STATIONS)
    res["slope_test"] = dict(lr=float(lr), df=df, p=float(chi2.sf(lr, df)), aic_gain_of_one=float(2 * df - lr))
    return res


def recovery_test(w, sp, H, Hs, off, P, share, true_changes=(0.0, -20.0), n=200, seed=7):
    """Would this method have seen a 20 percent cut? Build artificial TP at the real sampling
    times with a known change in the assessment years, including the laboratory shortfall, then
    run the unadjusted (each period on its own) and adjusted analyses on it."""
    global SLOPE_GROUPS
    keep0 = SLOPE_GROUPS
    rng = np.random.default_rng(seed); lab, none = lab_fit(sp), lab_fit(sp, "none"); res = []
    resid_sd = float(np.std(np.log(sp.cswa / sp.bran) - lab(sp.tss.values)))
    for tc in true_changes:
        got = {"raw": [], "adj": []}
        for _ in range(n):
            z = w.copy()
            for st in ("CS-1", "PR-1"):
                i = (z.station == st).values; g = z[i]; p = P[st].copy(); ny = len(YEARS)
                a = p[:4].mean(); p[:ny] = a
                p[[y - FIRST_WY for y in range(ASSESS[0], ASSESS[1] + 1)]] += np.log(1 + tc / 100)
                k = len(p) - 3
                L = np.exp(design(g.x.values, g.h.values, g.doy.values, g.wy.values) @ p[:k]) * g.qn.values * K_RIVER
                ev = g.event_id.fillna("r" + g.index.to_series()).values; u, j = np.unique(ev, return_inverse=True)
                e = np.sqrt(share[st]) * rng.standard_normal(len(u))[j] + np.sqrt(1 - share[st]) * rng.standard_normal(len(g))
                tot = L * np.exp(e * np.exp(p[k] + p[k + 1] * g.x.values)) + g.eff_lb.values
                y = np.log(tot / (K_RIVER * g.q.values)) - np.where(g.lab == "CSWA", 0, lab(g.tss.values))
                lim = np.where(g.lab == "CSWA", 0.020, 0.025); c = np.exp(y)
                z.loc[i, "tp"] = np.maximum(c, lim); z.loc[i, "cens"] = c < lim
            sb = sp.copy(); sb["cswa"] = sb.bran * np.exp(lab(sb.tss.values) + rng.normal(0, resid_sd, len(sb)))
            for key, l, lm in (("raw", none, False), ("adj", lab_fit(sb), True)):
                t = [0.0, 0.0]; SLOPE_GROUPS = SEPARATE if key == "raw" else keep0
                for st in ("CS-1", "PR-1"):
                    q, _ = fit_station(z[z.station == st], l, lm)
                    for m, pp in enumerate((BASE, ASSESS)):
                        t[m] += (Hs if key == "raw" else H)[st].period(q, pp, limb=lm)
                SLOPE_GROUPS = keep0
                got[key].append(pct(*t))
        for key in got:
            res.append(dict(true=tc, method=key, mean=float(np.mean(got[key])), lo=ci(got[key])[0], hi=ci(got[key])[1], n=n))
            print("  recovery", res[-1], flush=True)
    return res


# ------------------------------------------------------------------ MAIN
def main():
    ap = argparse.ArgumentParser(); here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--inputs", default=os.path.join(here, "..", "..", "inputs"))
    ap.add_argument("--out", default=os.path.join(here, "..", "run"))
    ap.add_argument("--boot", type=int, default=2000); ap.add_argument("--sims", type=int, default=200)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    Q, w, o, sp = read_inputs(a.inputs)
    Qf, gaps = fill_gaps(Q)
    out = outfall_daily(o); off = out.lb.groupby(wyear(out.index)).sum().to_dict()
    w = add_flow_terms(w, Qf, out); H = {s: Hourly(s, Qf, out) for s in STATIONS}; lab = lab_fit(sp)
    P, ann, per = estimate(w, lab, H, off)
    share = {s: event_share(w[w.station == s], std_resid(w[w.station == s], lab, P[s])) for s in STATIONS}
    print("Point estimates", {k: (round(v[0]), round(v[1]), round(float(pct(*v)), 1)) for k, v in per.items()})
    A, R = bootstrap(w, sp, H, out, gaps, P, share, a.boot)
    chg = {k: np.array([pct(*r[k]) for r in R]) for k in per}
    res = dict(
        settings=dict(base=BASE, assess=ASSESS, years=YEARS, boot=a.boot, limb_k=LIMB_K, limb_h=LIMB_H, seed=SEED),
        annual={k: [dict(wy=y, lb=float(ann[k][i]), lo=ci([z[k][i] for z in A])[0], hi=ci([z[k][i] for z in A])[1])
                    for i, y in enumerate(YEARS)] for k in ann},
        simple_avg={k: [dict(lb=float(np.mean(ann[k][i])), ci=ci([np.mean(z[k][i]) for z in A]))
                        for i in (slice(BASE[0] - FIRST_WY, BASE[1] - FIRST_WY + 1),
                                  slice(ASSESS[0] - FIRST_WY, ASSESS[1] - FIRST_WY + 1))] for k in ann},
        period={k: dict(base=float(per[k][0]), base_ci=ci([r[k][0] for r in R]), assess=float(per[k][1]),
                        assess_ci=ci([r[k][1] for r in R]), change=float(pct(*per[k])), change_ci=ci(chg[k]))
                for k in per},
        share_20=float((chg["NP"] <= -20).mean()), share_drop=float((chg["NP"] < 0).mean()),
        control_adjusted=dict(
            change=float(100 * ((per["NP"][1] / per["NP"][0]) / (per["CS-4"][1] / per["CS-4"][0]) - 1)),
            ci=ci([100 * ((r["NP"][1] / r["NP"][0]) / (r["CS-4"][1] / r["CS-4"][0]) - 1) for r in R])),
        gaps=[{k: (str(v) if isinstance(v, pd.Timestamp) else v) for k, v in g.items() if k != "ix"} for g in gaps],
        filled=[[g["station"], str(t), float(Qf[g["station"]][t])] for g in gaps for t in g["ix"]],
        flow_mean={s: [float(Qf[s].values[H[s].wy == y].mean()) for y in YEARS] for s in STATIONS},
        coef={s: [float(v) for v in P[s]] for s in STATIONS}, event_share=share,
        counts=w.groupby(["station", "wy", "sample_type"]).size().unstack().reset_index().values.tolist(),
        n_samples=len(w), n_events=int(w.event_id.nunique()), n_censored=int(w.cens.sum()),
        lab_fit=[float(v) for v in np.polyfit(np.log(sp.tss), np.log(sp.cswa / sp.bran), 1)],
        lims_check=lims_lab_check(w, lab), tss_change=tss_change(w, H),
        rising=[[s, e, int(n), float(v)] for (s, e), (n, v) in
                w[w.event_id.notna()].assign(e=np.where(w[w.event_id.notna()].collected_est < "2018-10-01", "before", "after"))
                .groupby(["station", "e"]).h.agg(["size", lambda v: (v > 0).mean()]).iterrows()])
    res["boot_change"] = {k: [float(x) for x in chg[k]] for k in ("NP", "NP CS-1", "PR-1", "CS-4")}
    res["scenarios"] = scenarios(w, sp, H, Qf, out, off)
    res["side"] = side_intervals(w, sp, H, Qf, out, gaps, off, share, max(20, a.boot // 2))
    global SLOPE_GROUPS
    keep0, SLOPE_GROUPS = SLOPE_GROUPS, SEPARATE
    Hs = {s: Hourly(s, Qf, out) for s in STATIONS}; SLOPE_GROUPS = keep0
    res["recovery"] = recovery_test(w, sp, H, Hs, off, P, share, n=a.sims)
    with open(os.path.join(a.out, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    try:
        import make_workbook
        make_workbook.build(res, a.inputs, a.out)
    except ImportError:
        print("make_workbook.py not found: results.json written, no workbook")


if __name__ == "__main__":
    main()
