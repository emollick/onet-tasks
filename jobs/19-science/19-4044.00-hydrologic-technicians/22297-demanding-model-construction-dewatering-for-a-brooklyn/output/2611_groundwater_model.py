#!/usr/bin/env python3
"""
Job 2611, Halsted Slip Building 3 - groundwater model, script part.

What it does
  1. Reads the August 2026 test files (loggers, slip gauge, field sheets, survey).
  2. Fits T, S and the distance to the line of recharge to the test (tide and pumping together).
  3. Fits the well loss to the step test.
  4. Runs a transient finite-difference model in which the sand is confined while its level is above
     the top of sand and drains (specific yield Sy) where the level falls below it.
  5. Writes every result used in 2611_groundwater_model.xlsx to results.json.

Run:  python3 2611_groundwater_model.py  <inputs folder>  <folder for results.json>
Needs numpy, scipy, pandas, openpyxl. About 15 minutes.

Units: ft, days, ft3/day inside; gpm for well rates. Levels NAVD 88. Logger time is EST; the field
sheets are in EDT and are moved back one hour. Recharge is a negative rate.

Method in one line: with P = T(h-base) - Tb/2 where confined and P = K(h-base)^2/2 where not
(Girinskii potential), flow is linear in P at all times: dV(P)/dt = div grad P - Q. At steady state the
answer is exact by superposition of wells and image wells, which is what the workbook does live.
"""
import sys, os, json, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(_v, "1")
import numpy as np, pandas as pd, openpyxl
import scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.special import erfc, exp1
from scipy.optimize import least_squares
from scipy.interpolate import RegularGridInterpolator
from multiprocessing import Pool

IN = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
CFD = 1440 / 7.48052                     # ft3/day per gpm

# ---------------------------------------------------------------- adopted values (from the fits below)
T, S, LO, RW, CL = 1245.0, 4.9e-4, 70.0, 0.51, 4.0e-4   # ft2/d, -, ft, ft, ft/gpm^2
TOP, BASE, SLIP = -14.0, -38.0, -0.21                   # means of five borings; slip mean 5-16 Aug
B = TOP - BASE; K = T / B
OW2_FEB, OW2_HIGH, OW2_LOW = 1.02, 1.27, 0.99           # OW-2 monthly means: Feb, highest, lowest Feb-Jun
REQ_EXC, REQ_PIT = -14.0 - 2 + 1.46, -20.0 - 2 + 1.46   # NAVD 88
SUB_EXC, SUB_PIT = -14.0 + 1.46, -20.0 + 1.46
LIM_WALL = -8.5

# ---------------------------------------------------------------- geometry
wbk = openpyxl.load_workbook(os.path.join(IN, "2611_borings_wells_survey.xlsx"), data_only=True)
_p0 = np.array([445.9, 745.7]); _p1 = np.array([570.7, 1332.6])
_u = (_p1 - _p0) / np.linalg.norm(_p1 - _p0); _n = np.array([_u[1], -_u[0]])
def rot(e, n):
    """grid -> (distance east of the line of recharge, distance along the bulkhead)"""
    v = np.array([e, n], float) - _p0
    return np.array([v @ _n + LO, v @ _u])
SV = {r[0]: rot(r[1], r[2]) for r in wbk["Survey"].iter_rows(min_row=8, max_row=17, values_only=True)}
OWX = {r[0]: rot(r[1], r[2]) for r in wbk["Test wells"].iter_rows(min_row=4, max_row=9, values_only=True)}
WLX = {r[0]: rot(r[1], r[2]) for r in wbk["Well positions"].iter_rows(min_row=4, max_row=21, values_only=True)}
WN = list(WLX); WX = np.array([WLX[k] for k in WN])
OBN = ["OW-1", "OW-2", "OW-3", "OW-4", "OW-5", "TW-1"]; OB = np.array([OWX[k] for k in OBN])
def quad(c, m, k):
    a, b_, c_, d = c
    return np.array([(1-s)*(1-t)*a + s*(1-t)*b_ + s*t*c_ + (1-s)*t*d
                     for t in np.linspace(0, 1, k) for s in np.linspace(0, 1, m)])
cor = lambda nm: [SV[f"{nm} corner {c}"] for c in ("SW", "SE", "NE", "NW")]
PIT = quad(cor("Pit"), 3, 3); EXC = quad(cor("Excavation"), 5, 3)
_w0 = SV["Basin Stores warehouse, west wall, south end"]; _w1 = SV["Basin Stores warehouse, west wall, north end"]
WALL = np.array([_w0 + (_w1 - _w0) * s for s in np.linspace(0, 1, 5)])
PTS = np.r_[PIT, EXC, WALL, OB]; IP, IE, IW, IO = slice(0, 9), slice(9, 24), slice(24, 29), slice(29, 35)

# arrangements, gpm, order DW-1..DW-14, RW-1..RW-4
def arr(**kw):
    q = np.zeros(18)
    for k, v in kw.items(): q[WN.index(k.replace("_", "-"))] = v
    return q
REC = np.r_[[35, 38, 38, 35, 35, 35, 35, 35, 35, 35, 35, 33, 33, 33], [-30.] * 4].astype(float)
P2 = np.r_[[45.] * 10, [0.] * 4, 0, -30, -30, 0]

# ---------------------------------------------------------------- potential and steady solution
def phi(h): h = np.asarray(h, float); return np.where(h >= TOP, T*(h-BASE) - T*B/2, K*np.maximum(h-BASE, 1e-6)**2/2)
def head(P): P = np.asarray(P, float); return np.where(P >= T*B/2, P/T + B/2 + BASE, BASE + np.sqrt(np.maximum(2*P/K, 1e-8)))
def static(p, ow2): return SLIP + (ow2 - SLIP) / OWX["OW-2"][0] * np.atleast_2d(p)[:, 0]
def coef(p):
    p = np.atleast_2d(p)
    r = np.maximum(np.hypot(p[:, None, 0] - WX[None, :, 0], p[:, None, 1] - WX[None, :, 1]), RW)
    ri = np.hypot(p[:, None, 0] + WX[None, :, 0], p[:, None, 1] - WX[None, :, 1])
    return np.log(ri / r) / (2 * np.pi)
def steady(p, q, ow2): return head(phi(static(p, ow2)) - coef(p) @ (np.asarray(q) * CFD))

# ---------------------------------------------------------------- test data and fit
def load():
    L = pd.read_csv(os.path.join(IN, "2611_test_levels_Aug2026.csv"), comment="#", parse_dates=["time_est"]).set_index("time_est")
    G = pd.read_csv(os.path.join(IN, "2611_slip_gauge_Aug2026.csv"), comment="#", parse_dates=["time_est"]).set_index("time_est").iloc[:, 0]
    ws = openpyxl.load_workbook(os.path.join(IN, "2611_field_sheets_Aug2026.xlsx"), data_only=True)["Constant rate"]
    m = [(pd.Timestamp(r[0]) - pd.Timedelta(hours=1), r[1]) for r in ws.iter_rows(min_row=6, max_row=18, values_only=True)]
    return L, G, m
T0 = pd.Timestamp("2026-08-11 07:00")    # pump on, EST
def fit():
    L, G, meter = load()
    tl = (L.index - T0).total_seconds().values / 86400; tg = (G.index - T0).total_seconds().values / 86400
    # rate steps from the totalizer, one per interval between readings
    ev = []
    for (a, ga), (b_, gb) in zip(meter[:-1], meter[1:]):
        ev.append(((a - T0).total_seconds() / 86400, (gb - ga) / ((b_ - a).total_seconds() / 60)))
    ev.append(((meter[-1][0] - T0).total_seconds() / 86400, 0.0))
    steps, q0 = [], 0.0
    for t, q in ev: steps.append((t, (q - q0) * CFD)); q0 = q
    dG = np.diff(G.values, prepend=G.values[0])
    x = {w: (OWX[w][0] - LO, OWX[w][1]) for w in OBN}      # distance from the bulkhead face
    def tide(dist, D):
        lag = (np.arange(1, len(tg) + 1) - .5) * (6 / 1440)
        return np.interp(tl, tg, np.convolve(dG, erfc(dist / 2 / np.sqrt(D * lag)))[:len(tg)])
    def dd(w, T_, S_, lo, rw=RW):
        r = np.hypot(x[w][0] - x["TW-1"][0], x[w][1] - x["TW-1"][1]) if w != "TW-1" else rw
        ri = np.hypot(x[w][0] + x["TW-1"][0] + 2 * lo, x[w][1] - x["TW-1"][1]); s = np.zeros_like(tl)
        for t, dq in steps:
            m = tl > t; tt = tl[m] - t
            s[m] += dq / (4*np.pi*T_) * (exp1(r*r*S_/(4*T_*tt)) - exp1(ri*ri*S_/(4*T_*tt)))
        return s
    A = np.array([np.ones_like(tl), tl]).T
    def res(p, wells=OBN[:5], sel=slice(None), full=False):
        T_, S_, D, lt, lp = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), p[3], p[4]; R = []; out = {}
        for w in wells:
            h0 = tide(x[w][0] + lt, D); s = dd(w, T_, S_, lp)
            c, *_ = np.linalg.lstsq(A[sel], (L[w].values - h0 + s)[sel], rcond=None)
            r = L[w].values - (h0 - s + A @ c); R.append(r[sel]); out[w] = dict(c=c, r=r, bg=h0 + A @ c, s=s)
        return out if full else np.concatenate(R)
    rms = lambda o: float(np.sqrt(np.mean(o.fun**2))); ln = np.log
    R = {}
    o = least_squares(lambda p: res([p[0], p[1], p[0] - p[1], p[2], p[2]]), [ln(2000), ln(1e-3), 50])
    R["joint"] = dict(T=np.exp(o.x[0]), S=np.exp(o.x[1]), L=o.x[2], rms=rms(o)); pj = o.x
    o = least_squares(lambda p: res([pj[0], pj[1], p[0], p[1], pj[2]], sel=tl < 0), [ln(2e6), 50])
    R["tide_only"] = dict(D=np.exp(o.x[0]), L=o.x[1], rms=rms(o))
    o = least_squares(lambda p: res([p[0], p[1], pj[0] - pj[1], pj[2], p[2]]), [ln(2000), ln(1e-3), 50])
    R["pump_only"] = dict(T=np.exp(o.x[0]), S=np.exp(o.x[1]), L=o.x[2], rms=rms(o))
    R["per_well"] = {}
    for w in OBN[:5]:
        o = least_squares(lambda p: res([p[0], p[1], pj[0] - pj[1], pj[2], pj[2]], wells=[w]), [ln(1200), ln(5e-4)])
        R["per_well"][w] = dict(T=np.exp(o.x[0]), S=np.exp(o.x[1]), rms=rms(o))
    for nm, lp in (("no_boundary", 1e5), ("at_bulkhead", 0.0)):
        o = least_squares(lambda p: res([p[0], p[1], pj[0] - pj[1], pj[2], lp]), [ln(1200), ln(5e-4)])
        R[nm] = dict(T=np.exp(o.x[0]), S=np.exp(o.x[1]), rms=rms(o))
    # fit at the ADOPTED values, with the measured series for the workbook
    ad = res([ln(T), ln(S), ln(T/S), LO, LO], full=True)
    pre = (tl < 0)
    R["adopted"] = {w: dict(rms=float(ad[w]["r"].std()), maxabs=float(abs(ad[w]["r"]).max()),
                            static=float(ad[w]["c"][0] - G.values[0] + G.mean()), trend=float(ad[w]["c"][1])) for w in ad}
    # observed ratio and lag
    R["tide_obs"] = {}
    for w in OBN[:5]:
        best = min(((float(np.std(L[w].values[pre] - np.polyval(np.polyfit(v, L[w].values[pre], 1), v))), lag, float(np.polyfit(v, L[w].values[pre], 1)[0]))
                    for lag in range(0, 100) for v in [np.interp(tl[pre] - lag/1440, tg, G.values)]))
        R["tide_obs"][w] = dict(lag=best[1], ratio=best[2], dist=float(x[w][0]))
    # thinned series: measured level, background without pumping, drawdown = background - measured
    want = sorted(set([-4.5, -4.25, -4, -3.75, -3, -2.75, -2, -1.75, -1, -.75, -.5, -.25, -.05] + [round(v/1440, 6) for v in
        (1, 2, 3, 5, 8, 12, 20, 30, 45, 60, 90, 120, 180, 240, 360, 480, 600, 720, 900, 1080, 1260, 1440, 1620, 1800, 1980, 2160, 2288, 2296, 2310, 2340,
         2400, 2520, 2700, 2880, 3060, 3240, 3420, 3600, 3780, 3960, 4140, 4310, 4321, 4322, 4323, 4325, 4328, 4332, 4340, 4350, 4365, 4380, 4410, 4440,
         4500, 4600, 4800, 5000, 5400, 5800, 6200, 6800, 7300)]))
    idx = sorted(set(int(np.argmin(abs(tl - t))) for t in want))
    R["series"] = dict(t=[float(tl[i]) for i in idx], time=[str(L.index[i]) for i in idx],
        meas={w: [float(L[w].values[i]) for i in idx] for w in OBN[:5]}, bg={w: [float(ad[w]["bg"][i]) for i in idx] for w in OBN[:5]})
    # step test: Theis with image, steps added up, plus C Q^2
    Qs = np.array([20.4, 35.1, 49.8, 64.6]); ss = np.array([3.53, 6.31, 9.35, 12.51]); ri = 2 * OWX["TW-1"][0]
    def step(rw):
        out = []
        for i in range(4):
            s = 0; qp = 0
            for j in range(i + 1):
                tt = (i + 1 - j) / 24; s += (Qs[j]-qp)*CFD/(4*np.pi*T)*(exp1(rw*rw*S/(4*T*tt)) - exp1(ri*ri*S/(4*T*tt))); qp = Qs[j]
            out.append(s)
        return np.array(out)
    o = least_squares(lambda p: step(np.exp(p[0])) + np.exp(p[1]) * Qs**2 - ss, [np.log(.5), np.log(5e-4)])
    R["step"] = dict(rw=np.exp(o.x[0]), C=np.exp(o.x[1]), formation=step(RW).tolist(), resid=o.fun.tolist())
    # TW-1 itself, constant-rate test, at adopted RW and CL
    Qt = np.zeros_like(tl)
    for t, q in ev: Qt[tl > t] = q
    good = np.ones(len(tl), bool)
    for t, _ in ev: good &= ~((tl >= t - 1e-6) & (tl < t + 3/1440))
    y = L["TW-1"].values - tide(x["TW-1"][0] + LO, T/S) + dd("TW-1", T, S, LO) + CL*Qt**2 - R["adopted"]["OW-2"]["trend"]*tl
    R["tw1_rms"] = float((y[good] - y[good].mean()).std()); R["events"] = ev
    R["slip_mean"] = float(G.mean()); R["slip_min"] = float(G.min()); R["slip_max"] = float(G.max())
    # natural tide range at each point with no pumping, spring tides of the record
    R["natural"] = {}
    for nm, xx in list(zip(PN, PTS[:, 0])):
        D = T/S; lag = (np.arange(1, len(tg) + 1) - .5) * (6/1440)
        v = np.convolve(dG, erfc(xx/2/np.sqrt(D*lag)))[:len(tg)] + G.values[0] - SLIP; v = v[240:]
        R["natural"][nm] = [float(v.min()), float(v.max())]
    # tide constituents of the slip, used as boundary condition beyond the record
    F = [1.9322736, 2.0, 1.8959820, 1.0027379, 0.9295357]
    M = np.array([np.ones_like(tg)] + [f(2*np.pi*w*tg) for w in F for f in (np.cos, np.sin)]).T
    c, *_ = np.linalg.lstsq(M, G.values, rcond=None); R["harm"] = c.tolist()
    return R
PN = [f"Pit {i+1}" for i in range(9)] + [f"Exc {i+1}" for i in range(15)] + [f"Wall {i+1}" for i in range(5)] + OBN

# ---------------------------------------------------------------- finite-difference model
def lines(must, lo, hi, dx, e0, e1, ratio=1.35):
    P = [lo]
    for v in sorted(must):
        if v - P[-1] >= 0.8 and v < hi - .8: P.append(float(v))
    P.append(hi); g = []
    for a, b_ in zip(P[:-1], P[1:]):
        g += list(np.linspace(a, b_, max(1, int(np.ceil((b_ - a) / dx))) + 1)[:-1])
    g.append(hi); d = dx; v = lo; left = []
    while v - d*ratio > e0 + d*ratio: d *= ratio; v -= d; left.append(v)
    left.append(e0); d = dx; v = hi
    while v < e1: d *= ratio; v += d; g.append(v)
    return np.array(left[::-1] + g)
class FD:
    """Vertical average flow, block-centred at nodes, fixed level on the line of recharge, implicit in time."""
    def __init__(s, Sy, dx=4.0):
        s.Sy = Sy
        s.x = lines(list(WX[:, 0]) + list(PTS[:, 0]), 60, 410, dx, 0.0, 9000.0)
        s.y = lines(list(WX[:, 1]) + list(PTS[[i for i in range(len(PTS)) if i != 31], 1]), 235, 370, dx, -7000.0, 8000.0)
        nx, ny = len(s.x), len(s.y); s.sh = (nx, ny)
        w = lambda g: np.r_[(g[1]-g[0])/2, (g[2:]-g[:-2])/2, (g[-1]-g[-2])/2]
        cx, cy = w(s.x), w(s.y); idn = np.arange(nx*ny).reshape(nx, ny)
        gx = (1/np.diff(s.x))[:, None]*cy[None]; gy = cx[:, None]*(1/np.diff(s.y))[None]
        I = np.r_[idn[:-1].ravel(), idn[:, :-1].ravel()]; J = np.r_[idn[1:].ravel(), idn[:, 1:].ravel()]; G = np.r_[gx.ravel(), gy.ravel()]
        M = sp.coo_matrix((np.r_[G, G], (np.r_[I, J], np.r_[J, I])), shape=(nx*ny,)*2).tocsr()
        Lp = (sp.diags(np.asarray(M.sum(1)).ravel()) - M).tocsr(); fr = idn[1:].ravel(); bc = idn[0]
        s.L = Lp[fr][:, fr].tocsc(); s.Lb = np.asarray(Lp[fr][:, bc].sum(1)).ravel(); s.A = np.outer(cx, cy).ravel()[fr]
        X, Y = np.meshgrid(s.x, s.y, indexing="ij"); s.X, s.Y = X.ravel()[fr], Y.ravel()[fr]
        s.w = [int(np.argmin((s.X-a)**2 + (s.Y-b_)**2)) for a, b_ in WX]
        lu = sla.splu(s.L); self_ = np.diag(coef(WX)); s.corr = np.empty(18)   # node level -> level at the well wall
        for k, i in enumerate(s.w):
            q = np.zeros(len(fr)); q[i] = 1; s.corr[k] = self_[k] - lu.solve(q)[i]
    def V(s, P):
        h = head(P); cf = P >= T*B/2
        return np.where(cf, S*(h-TOP) + s.Sy*B, s.Sy*(h-BASE)), np.where(cf, S/T, s.Sy/(K*np.maximum(h-BASE, .5)))
    def at(s, P, pts=PTS):
        a = P.reshape(s.sh[0]-1, s.sh[1]); a = np.vstack([2*a[0]-a[1], a]); return RegularGridInterpolator((s.x, s.y), a)(pts)
    def P0(s, ow2): return phi_c(SLIP + (ow2 - SLIP)/OWX["OW-2"][0]*s.X)
    def run(s, q, ow2, times, P=None, tide=None, keep=None):
        """q: 18 rates (gpm). times: days, first is the start. Returns final P and P at PTS for each time."""
        Ph = s.P0(ow2); P = Ph.copy() if P is None else P.copy(); out = [s.at(P)]; src = np.zeros(len(P)); s.balance = 0.
        for k, i in enumerate(s.w): src[i] -= q[k]*CFD
        for t, t1 in zip(times[:-1], times[1:]):
            dt = t1 - t; rhs = src - s.Lb*(T*(tide(t1) if tide else 0.)); v0, _ = s.V(P); Pn = P.copy()
            for _ in range(40):
                v, dv = s.V(Pn); F = s.A*(v-v0)/dt + s.L@(Pn-Ph) - rhs
                dP = sla.spsolve((s.L + sp.diags(s.A*dv/dt)).tocsc(), -F); Pn = Pn + dP
                if abs(dP).max() < .5: break
            P = Pn; out.append(s.at(P))
            if keep is not None: keep.append(P.copy())
        return P, np.array(out)
def phi_c(h): return T*(h - BASE) - T*B/2
TSTAT = np.r_[0, np.geomspace(.01, 300, 40)]
def summ(Pt):
    h = head(Pt); return np.c_[h[:, IP].max(1), h[:, IE].max(1), h[:, IW].min(1), h[:, IO]]   # pit, exc, wall, OWs
TSAVE = [0.25, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 7, 10, 14, 30]
TSTART = np.unique(np.r_[0, np.geomspace(.002, 1, 40), np.linspace(1, 14, 53), 18, 22, 26, 30, TSAVE])
def cross(t, v, lev, up=True):
    v, lev = (v, lev) if up else (-v, -lev)
    if v[0] >= lev: return 0.0
    i = np.argmax(v >= lev)
    return None if v.max() < lev else float(t[i-1] + (lev-v[i-1])/(v[i]-v[i-1])*(t[i]-t[i-1]))

def job(a):
    kind, Sy, arg = a; f = FD(Sy)
    if kind == "start":                         # potentials at PTS during start-up; arg = well changed by 5 gpm, or -1
        q = REC.copy()
        if arg >= 0: q[arg] += 5 if arg < 14 else -5
        _, P = f.run(q, OW2_FEB, TSTART); return a, np.array([P[np.searchsorted(TSTART, t)] for t in TSAVE]).tolist()
    if kind == "check":                         # full model for another arrangement
        _, P = f.run(np.array(arg), OW2_FEB, TSTART); return a, np.array([summ(P)[np.searchsorted(TSTART, t)] for t in TSAVE]).tolist()
    if kind == "tide":                          # swing about the steady level, record of 5-16 Aug on the slip
        q = np.array(arg); P, o0 = f.run(q, OW2_HIGH, TSTAT); tt = np.arange(0, 11.4, .5/24)
        _, o = f.run(q, OW2_HIGH, tt, P=P, tide=TIDE); d = summ(o)[tt > 1] - summ(o0)[-1]; return a, [d.min(0).tolist(), d.max(0).tolist()]
    if kind == "starttide":                     # swing about the running level in the first two weeks
        tt = np.unique(np.r_[0, np.geomspace(.004, .5, 25), np.arange(.5, 14.6, 1/48)]); P, _ = f.run(0*REC, OW2_FEB, np.r_[0, np.arange(.02, 3, 1/48)], tide=lambda t: HARM(t-3))
        _, o = f.run(REC, OW2_FEB, tt, P=P, tide=HARM); _, o1 = f.run(REC, OW2_FEB, tt); d = summ(o) - summ(o1); out = {}
        for t in (1, 3, 7, 14): m = abs(tt - t) <= .52; out[t] = [d[m].min(0).tolist(), d[m].max(0).tolist()]
        return a, out
    if kind == "power":                         # all wells stop; arg = None (mean tide) or tide phase search
        ow = arg[0]; P, _ = f.run(REC, ow, TSTAT); t2 = np.r_[0, np.geomspace(5e-4, .6, 90)]; res = {}
        if not arg[1]:
            _, o = f.run(0*REC, ow, t2, P=P); h = summ(o); st = [(0., h)]
        else:
            tt = np.arange(0, 11.0, 1/48); kp = []; _, o = f.run(REC, ow, tt, P=P, tide=TIDE, keep=kp); k0 = int(np.argmax(np.where(tt > 1, summ(o)[:, 0], -99))); st = []
            for dk in range(-16, 10, 2):
                k = k0 + dk; _, o = f.run(0*REC, ow, tt[k] + t2, P=kp[k-1], tide=TIDE); st.append((dk/2., summ(o)))
        best = min(st, key=lambda z: cross(t2, z[1][:, 0], SUB_PIT) or 9)
        h = best[1]; hr = lambda c, l: (lambda z: None if z is None else 24*z)(cross(t2, h[:, c], l))
        tc = np.r_[0, .25, .5, .75, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10, 12]
        return a, dict(phase=best[0], start=h[0, :2].tolist(), stop_h=hr(0, SUB_PIT-1), pit_h=hr(0, SUB_PIT), exc_h=hr(1, SUB_EXC),
                       curve_h=tc.tolist(), pit=np.interp(tc/24, t2, h[:, 0]).tolist(), exc=np.interp(tc/24, t2, h[:, 1]).tolist())
    if kind == "fail":                          # one well stops and nothing is done
        i = arg; q = REC.copy(); q[i] = 0; ow = OW2_HIGH if i < 14 else OW2_LOW; P, _ = f.run(REC, ow, TSTAT); t2 = np.r_[0, np.geomspace(1e-3, 14, 90)]
        _, o = f.run(q, ow, t2, P=P); h = summ(o); hr = lambda c, l, up=True: (lambda z: None if z is None else 24*z)(cross(t2, h[:, c], l, up))
        return a, dict(req_h=hr(0, REQ_PIT), stop_h=hr(0, SUB_PIT-1), pit_h=hr(0, SUB_PIT), exc_h=hr(1, SUB_EXC), wall_h=hr(2, LIM_WALL, False), walltide_h=hr(2, LIM_WALL + .6, False), end=h[-1, :3].tolist(),
                       h4=[float(np.interp(4/24, t2, h[:, c])) for c in range(3)], h24=[float(np.interp(1, t2, h[:, c])) for c in range(3)])
    if kind == "grid":                          # grid, time step and steady checks
        f = FD(Sy, dx=arg[0]); tt = TSTART if arg[1] == 1 else np.unique(np.r_[TSTART, (TSTART[1:]+TSTART[:-1])/2])
        _, o = f.run(REC, OW2_FEB, tt); h = summ(o); P, o2 = f.run(REC, OW2_FEB, TSTAT)
        return a, dict(nodes=int(np.prod(f.sh)), **{f"d{t}": h[np.searchsorted(tt, t)].tolist() for t in (1, 3, 7)}, steady=summ(o2)[-1].tolist())
def sens():
    """Steady levels of the recommended and proposal arrangements with one input changed at a time."""
    e2 = quad(cor("Excavation"), 11, 5)
    def lev(q, T_=T, dlo=0., hi=OW2_HIGH, lo=OW2_LOW, top=TOP, base=BASE, slip=SLIP):
        bb = top - base; k_ = T_/bb; sh = np.array([dlo, 0.]); X = WX + sh; x2 = OWX["OW-2"][0] + dlo
        f = lambda h: np.where(h >= top, T_*(h-base) - T_*bb/2, k_*np.maximum(h-base, 0)**2/2)
        g = lambda P: np.where(P >= T_*bb/2, P/T_ + bb/2 + base, base + np.sqrt(np.maximum(2*P/k_, 0)))
        def L(p, o):
            p = p + sh; r = np.maximum(np.hypot(p[:, None, 0]-X[None, :, 0], p[:, None, 1]-X[None, :, 1]), RW)
            c = np.log(np.hypot(p[:, None, 0]+X[None, :, 0], p[:, None, 1]-X[None, :, 1])/r)/2/np.pi
            return g(f(slip + (o-slip)/x2*p[:, 0]) - c@(q*CFD))
        return [float(L(PIT, hi).max()), float(L(e2, hi).max()), float(L(WALL, lo).min())]
    Z = lambda dw, rw: REC*np.r_[[dw]*14, [rw]*4]
    cases = [("As adopted", {}, None), ("T 3% lower (1,208)", dict(T_=T*.97), None), ("T 3% higher (1,282)", dict(T_=T*1.03), None),
             ("T 5% higher (1,307)", dict(T_=T*1.05), None), ("Line of recharge 60 ft out", dict(dlo=-10.), None), ("Line of recharge 80 ft out", dict(dlo=10.), None),
             ("Groundwater 0.3 ft higher (OW-2 1.57 / 1.29)", dict(hi=1.57, lo=1.29), None), ("Groundwater 0.4 ft lower (OW-2 0.87 / 0.59)", dict(hi=.87, lo=.59), None),
             ("Slip mean level 0.4 ft higher", dict(slip=.19), None), ("Top of sand at -14.5 (B-4)", dict(top=-14.5), None), ("Top of sand at -13.6 (B-1)", dict(top=-13.6), None),
             ("Wells deliver 2% less", {}, (.98, 1.)), ("Wells deliver 5% less", {}, (.95, 1.)), ("All wells up 2% (500 gpm)", {}, (500/490, 1.)),
             ("Recharge 25 gpm each, pumps at 470", {}, (470/490, 25/30)), ("Recharge 22.5 gpm each, pumps at 460", {}, (460/490, .75)), ("Recharge 20 gpm each, pumps at 450", {}, (450/490, 20/30)),
             ("Recharge 15 gpm each, pumps at 430", {}, (430/490, .5)), ("No recharge, pumps at 370", {}, (370/490, 0.))]
    return [dict(case=n_, rec=lev(Z(*z) if z else REC, **kw), p2=None if z else lev(P2, **kw)) for n_, kw, z in cases]
_h = None
def HARM(t):
    F = [1.9322736, 2.0, 1.8959820, 1.0027379, 0.9295357]; v = 0.
    for i, w in enumerate(F): v += _h[1+2*i]*np.cos(2*np.pi*w*t) + _h[2+2*i]*np.sin(2*np.pi*w*t)
    return v
_tg = None
def TIDE(t): return float(np.interp(t, _tg[0], _tg[1]))
def init(h):
    global _h, _tg
    _h = h; G = pd.read_csv(os.path.join(IN, "2611_slip_gauge_Aug2026.csv"), comment="#").iloc[:, 1]
    _tg = (np.arange(len(G))*6/1440, G.rolling(5, center=True, min_periods=1).mean().values - SLIP)

if __name__ == "__main__":
    t0 = time.time(); R = fit(); print("fit", {k: R[k] for k in ("joint", "tide_only", "pump_only", "no_boundary", "at_bulkhead")}, R["step"], R["tw1_rms"])
    jobs = [("start", Sy, j) for Sy in (.1, .2, .3) for j in range(-1, 18)]
    jobs += [("check", .2, tuple(P2)), ("check", .2, tuple(np.r_[[30.]*14, [-20.]*4]))]
    jobs += [("tide", Sy, tuple(REC)) for Sy in (.05, .1, .2, .3)] + [("tide", .1, tuple(P2)), ("tide", .2, tuple(P2))]
    jobs += [("starttide", Sy, 0) for Sy in (.1, .2, .3)]
    jobs += [("power", Sy, (ow, w)) for Sy in (.1, .2, .3) for ow in (OW2_HIGH,) for w in (0, 1)] + [("power", .2, (OW2_FEB, 0))]
    jobs += [("fail", Sy, i) for Sy in (.1, .2) for i in range(18)]
    jobs += [("grid", .2, (4., 1)), ("grid", .2, (2., 1)), ("grid", .2, (4., 2))]
    jobs.sort(key=lambda j: {"tide": 0, "starttide": 0, "power": 1}.get(j[0], 2))
    with Pool(os.cpu_count(), init, (R["harm"],)) as p:
        rr = p.map(job, jobs, chunksize=1)
    R["runs"] = [dict(kind=a[0], Sy=a[1], arg=a[2], res=r) for a, r in rr]
    R["meta"] = dict(T=T, S=S, LO=LO, RW=RW, CL=CL, TOP=TOP, BASE=BASE, SLIP=SLIP, tsave=TSAVE, pn=PN, pts=PTS.tolist(), wn=WN, rec=REC.tolist(), p2=P2.tolist(), cfd=CFD)
    R["steady_rec"] = [steady(PTS, REC, o).tolist() for o in (OW2_FEB, OW2_HIGH, OW2_LOW)]
    R["sens"] = sens()
    json.dump(R, open(os.path.join(OUT, "results.json"), "w"), default=float); print("done", round(time.time()-t0), "s")
