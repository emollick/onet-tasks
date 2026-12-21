# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2611\_groundwater\_model.py

[Open the file](output/2611_groundwater_model.py) · Python code, 24 KB

```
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
```

## 2611\_groundwater\_model.xlsx

[Open the file](output/2611_groundwater_model.xlsx) · Excel workbook, 563 KB

**Sheet: Summary**

| Groundwater model, Job 2611, Halsted Slip Building 3, Red Hook, Brooklyn |   |   |   |   |   |
|---|---|---|---|---|---|
| Construction dewatering of the sand. All levels ft NAVD 88 (NAVD 88 = BHD + 1.46). For review by Raymond Jacobs, P.E. Not sealed. |   |   |   |   |   |
| Results at a glance (live) |   |   |   |   |   |
|   | Requirement | Proposal P2 | Recommended | TRIAL rates | Basis |
| Wells running, dewatering / recharge | 14 / 4 at most | 10 / 2 | 14 / 4 | 14 / 4 | DEC permit |
| Withdrawn (gpm) | 500 | 450 | 490 | 490 | DEC permit, at most |
| To sewer (gpm) | 375 | 390 | 370 | 370 | DEP approval, at most |
| Pit, highest level at high tide | -20.54 | -17.269 | -20.9236 | -20.9236 | At or below. Highest month (April) |
| General excavation, highest level at high tide | -14.54 | -16.1336 | -14.9482 | -14.9482 | At or below. Highest month (April) |
| Warehouse west wall, lowest level at low tide | -8.5 | -10.613 | -7.0674 | -7.0674 | Never below. Lowest month, February to June |
| Lowest level inside a pumped well | -30 | -29.317 | -29.1359 | -29.1359 | 3 ft of water over the pump intake |
| All requirements met? |   | NO | YES | YES |   |
| Recommended rates |   |   |   |   |   |
| DW-2, DW-3 | 38 gpm each |   |   |   |   |
| DW-12, DW-13, DW-14 (beside the pit) | 33 gpm each |   |   |   |   |
| DW-1, DW-4 to DW-11 | 35 gpm each |   |   |   |   |
| RW-1 to RW-4 | 30 gpm returned, each |   |   |   |   |
| Sheets |   |   |   |   |   |
| Rates | Start here. Change any well rate and read every level, flow and margin. Live. |   |   |   |   |
| Startup | Level against time after the pumps start, and days until digging. Live for rates; yield can be chosen. |   |   |   |   |
| Field\_check | What OW-1, 2, 4 and 5 should read after 1, 3, 7 and 14 days, with room for the field readings. |   |   |   |   |
| One\_well\_off | Loss of any one pump or recharge well, with and without a response. Levels live, hours from the script. |   |   |   |   |
| Power\_loss | Time until water reaches the pit bottom with all power lost. From the script. |   |   |   |   |
| Inputs | Aquifer values, limits, datum, groundwater levels, tide allowances. |   |   |   |   |
| Test\_fit | How T, S and the line of recharge were found, and how closely the model repeats the test. Live. |   |   |   |   |
| Meter\_Well\_loss | Test rate from the totalizer. Step test. |   |   |   |   |
| Tide\_Static | Independent check from the tide. Level before pumping. Tide swing while pumping. |   |   |   |   |
| Sensitivity | What happens if an input is wrong. |   |   |   |   |
| Checks | Workbook against script, grid and time step. |   |   |   |   |
| Steady, Startup\_calc, Test\_calc, Resp\_10/20/30 | Working sheets. Nothing to enter. |   |   |   |   |
| Colors |   |   |   |   |   |
| May be changed |   |   |   |   |   |
| From the script (2611\_groundwater\_model.py) |   |   |   |   |   |
| Field or survey data |   |   |   |   |   |
| Live formula |   |   |   |   |   |
| Main assumptions, for the reviewer |   |   |   |   |   |
| 1. The sand is level, 24 ft thick, uniform, and bounded below by the varved clay. The organic clay does not leak (OW-6S did not respond). Both are supported by five borings and one test, at the east side of the site. |   |   |   |   |   |
| 2. The slip is a straight line of recharge 70 ft west of the bulkhead face, the same for pumping eight times the test rate. A gap in the silt of the slip that the test did not feel would raise the pit level. |   |   |   |   |   |
| 3. Above the top of sand the sand is confined. Below it, the sand drains. Flow is taken as horizontal. The specific yield is not measured: 0.20 used, 0.10 to 0.30 tried. |   |   |   |   |   |
| 4. Monthly means at OW-2 from October 2024 to September 2026 stand for 2027. The tide allowance is for spring tides such as 11 to 16 August, not for a storm surge in the slip. |   |   |   |   |   |
| 5. Every well is built like TW-1 and works like it. Recharge wells take 30 gpm each: this has not been tried on the site. |   |   |   |   |   |
| 6. Rates after the pit is released (30 April) and the staged shutdown have not been worked out. Use the TRIAL column when the release is near. The east side of the general excavation then governs. |   |   |   |   |   |

**Sheet: Rates**

| Well rates: change a rate, read the levels |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type in the yellow TRIAL column (or any yellow cell). Every level on this sheet recalculates. Dewatering rates positive, recharge rates negative, gpm. |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Easting (ft) | Northing (ft) | x, from line of recharge (ft) | y, along bulkhead (ft) | Proposal P2 | RECOMMENDED | TRIAL | P2 with all 4 recharge wells | P2 wells + DW-12, 13, 14, 4 recharge | 13 wells, no DW-1 | All 14 at 35 (even rates) | Recharge only 20 each, pumps cut |
| DW-1 | 583 | 986.4 | 154.038 | 263.952 | 45 | 35 | 35 | 45 | 38 | 0 | 35 | 32.1 |
| DW-2 | 590.5 | 1021.7 | 154.032 | 300.04 | 45 | 38 | 38 | 45 | 38 | 40 | 35 | 34.9 |
| DW-3 | 598 | 1056.9 | 154.046 | 336.03 | 45 | 38 | 38 | 45 | 38 | 40 | 35 | 34.9 |
| DW-4 | 608.3 | 970.8 | 182.029 | 253.955 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-5 | 645.5 | 962.9 | 220.059 | 253.965 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-6 | 680.7 | 955.5 | 256.028 | 254.048 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-7 | 704.4 | 970.9 | 276.007 | 274.041 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-8 | 715.2 | 1021.7 | 276.005 | 325.976 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-9 | 699.8 | 1045.4 | 256.012 | 345.955 | 45 | 35 | 35 | 45 | 38 | 38 | 35 | 32.1 |
| DW-10 | 664.6 | 1052.9 | 220.022 | 345.97 | 45 | 35 | 35 | 45 | 38 | 37 | 35 | 32.1 |
| DW-11 | 627.4 | 1060.8 | 181.992 | 345.959 | 0 | 35 | 35 | 0 | 0 | 37 | 35 | 32.1 |
| DW-12 | 600 | 999.2 | 168.004 | 280.008 | 0 | 33 | 33 | 0 | 35 | 34 | 35 | 30.3 |
| DW-13 | 622.7 | 1038.3 | 182.075 | 322.974 | 0 | 33 | 33 | 0 | 35 | 34 | 35 | 30.3 |
| DW-14 | 636.5 | 1011.9 | 201.064 | 300.022 | 0 | 33 | 33 | 0 | 35 | 34 | 35 | 30.3 |
| RW-1 | 754.2 | 935.7 | 332.039 | 249.969 | 0 | -30 | -30 | -30 | -30 | -30 | -30 | -20 |
| RW-2 | 761.5 | 970 | 332.045 | 285.037 | -30 | -30 | -30 | -30 | -30 | -30 | -30 | -20 |
| RW-3 | 768.7 | 1004.2 | 331.974 | 319.987 | -30 | -30 | -30 | -30 | -30 | -30 | -30 | -20 |
| RW-4 | 776 | 1038.5 | 331.981 | 355.055 | 0 | -30 | -30 | -30 | -30 | -30 | -30 | -20 |
| Flows |   |   |   |   |   |   |   |   |   |   |   |   |
| Wells running: dewatering / recharge |   |   |   |   | 10 / 2 | 14 / 4 | 14 / 4 | 10 / 4 | 13 / 4 | 13 / 4 | 14 / 4 | 14 / 4 |
| Withdrawn from all wells (limit 500 gpm) |   |   |   |   | 450 | 490 | 490 | 450 | 485 | 484 | 490 | 449.6 |
| Returned through recharge wells |   |   |   |   | 60 | 120 | 120 | 120 | 120 | 120 | 120 | 80 |
| To sewer (limit 375 gpm) |   |   |   |   | 390 | 370 | 370 | 330 | 365 | 364 | 370 | 369.6 |
| To sewer in one day (limit 540,000 gal) |   |   |   |   | 561600 | 532800 | 532800 | 475200 | 525600 | 524160 | 532800 | 532224 |
| Within both approvals? |   |   |   |   | NO | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Pit: required level -20.54 at every point, at high tide, highest month |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest level in the pit, tide averaged out |   |   |   |   | -17.869 | -21.5236 | -21.5236 | -16.0426 | -20.4889 | -21.0783 | -21.5263 | -20.2414 |
| Highest level in the pit at spring high tide |   |   |   |   | -17.269 | -20.9236 | -20.9236 | -15.4426 | -19.8889 | -20.4783 | -20.9263 | -19.6414 |
| Margin below required level (negative = fails) |   |   |   |   | -3.271 | 0.3836 | 0.3836 | -5.0974 | -0.6511 | -0.0617 | 0.3863 | -0.8986 |
| General excavation: required level -14.54 at every point, at high tide, highest month |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest level in the excavation, tide averaged out |   |   |   |   | -16.5336 | -15.3482 | -15.3482 | -14.7957 | -15.4633 | -15.752 | -15.3955 | -15.5007 |
| Highest level at spring high tide |   |   |   |   | -16.1336 | -14.9482 | -14.9482 | -14.3957 | -15.0633 | -15.352 | -14.9955 | -15.1007 |
| Margin below required level (negative = fails) |   |   |   |   | 1.5936 | 0.4082 | 0.4082 | -0.1443 | 0.5233 | 0.812 | 0.4555 | 0.5607 |
| Warehouse west wall: never below -8.5, at low tide, lowest month |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest level along the wall, tide averaged out |   |   |   |   | -10.013 | -6.4674 | -6.4674 | -6.1238 | -6.6306 | -6.6776 | -6.5006 | -7.8458 |
| Level at OW-5, tide averaged out |   |   |   |   | -9.6732 | -6.3897 | -6.3897 | -6.0018 | -6.5188 | -6.6378 | -6.4225 | -7.8461 |
| Lowest level along the wall at spring low tide |   |   |   |   | -10.613 | -7.0674 | -7.0674 | -6.7238 | -7.2306 | -7.2776 | -7.1006 | -8.4458 |
| Margin above the limit (negative = fails) |   |   |   |   | -2.113 | 1.4326 | 1.4326 | 1.7762 | 1.2694 | 1.2224 | 1.3994 | 0.0542 |
| Pumps and wells |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest rate of any one pump (limit 45 gpm) |   |   |   |   | 45 | 38 | 38 | 45 | 38 | 40 | 35 | 34.9 |
| Highest rate into any one recharge well (limit 35 gpm) |   |   |   |   | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 20 |
| Lowest water level inside a pumped well at low tide (limit -30.0) |   |   |   |   | -29.317 | -29.1359 | -29.1359 | -24.4793 | -29.2038 | -29.3198 | -30.2304 | -26.5648 |
| Margin above 3 ft of cover on the intake |   |   |   |   | 0.683 | 0.8641 | 0.8641 | 5.5207 | 0.7962 | 0.6802 | -0.2304 | 3.4352 |
| ALL REQUIREMENTS MET? |   |   |   |   | NO | YES | YES | NO | NO | NO | NO | NO |
| Levels at the observation wells once steady, February, tide averaged out |   |   |   |   |   |   |   |   |   |   |   |   |
| OW-1 |   |   |   |   | -14.3706 | -15.5231 | -15.5231 | -13.1852 | -15.1971 | -14.8524 | -15.4519 | -14.7854 |
| OW-2 |   |   |   |   | -16.3401 | -13.8672 | -13.8672 | -13.2361 | -13.8998 | -14.2973 | -13.906 | -14.1647 |
| OW-3 |   |   |   |   | -10.9992 | -9.1749 | -9.1749 | -8.745 | -9.3743 | -9.1902 | -9.2085 | -9.4479 |
| OW-4 |   |   |   |   | -8.2394 | -5.508 | -5.508 | -5.1187 | -5.5956 | -5.6966 | -5.5348 | -6.555 |
| OW-5 |   |   |   |   | -9.6346 | -6.3511 | -6.3511 | -5.9632 | -6.4802 | -6.5992 | -6.3839 | -7.8075 |
| TW-1 |   |   |   |   | -17.8637 | -14.9793 | -14.9793 | -14.4974 | -15.237 | -15.4092 | -15.035 | -15.3093 |
| No other positions are available: all 14 dewatering and 4 recharge positions, which is also the most the DEC permit allows, are listed above. Positive margins of a few tenths of a foot are small beside the uncertainty of the model (see sheet Sensitivity). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Startup**

| Start-up: level against time after the pumps start |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Live for changes of rate. Levels in ft NAVD 88, tide averaged out, February groundwater. |   |   |   |   |   |   |   |   |
| Specific yield (0.1, 0.2 or 0.3) | 0.2 |   |   |   |   |   |   |   |
| Arrangement (1 = P2, 2 = Recommended, 3 = TRIAL) | 2 | RECOMMENDED |   |   |   |   |   |   |
| (index of yield) | 2 |   |   |   |   |   |   |   |
| Days after pumps start | Pit, highest | General, highest | Warehouse wall, lowest | OW-1 | OW-2 | OW-4 | OW-5 | TW-1 |
| 0.25 | -16.4791 | -12.3535 | -4.0595 | -12.612 | -10.9192 | -3.3369 | -3.9352 | -11.7949 |
| 0.5 | -17.8166 | -13.0545 | -4.6185 | -13.3768 | -11.576 | -3.8651 | -4.5025 | -12.4811 |
| 1 | -19.2757 | -13.917 | -5.2458 | -14.1671 | -12.3605 | -4.4369 | -5.1418 | -13.3193 |
| 1.5 | -20.0752 | -14.4336 | -5.6035 | -14.5891 | -12.8157 | -4.7581 | -5.5072 | -13.816 |
| 2 | -20.5576 | -14.767 | -5.8353 | -14.8572 | -13.1117 | -4.9658 | -5.7442 | -14.1408 |
| 2.5 | -20.8772 | -14.9888 | -5.9912 | -15.0368 | -13.3115 | -5.1055 | -5.9039 | -14.3634 |
| 3 | -21.0969 | -15.1419 | -6.0982 | -15.1597 | -13.4484 | -5.2014 | -6.0132 | -14.5161 |
| 4 | -21.3566 | -15.3236 | -6.2255 | -15.3044 | -13.61 | -5.3155 | -6.1432 | -14.6986 |
| 5 | -21.4863 | -15.4156 | -6.2901 | -15.3762 | -13.6916 | -5.3739 | -6.2092 | -14.7909 |
| 7 | -21.5876 | -15.4882 | -6.3421 | -15.432 | -13.7561 | -5.4215 | -6.2622 | -14.8635 |
| 10 | -21.6217 | -15.5139 | -6.3621 | -15.4509 | -13.779 | -5.4406 | -6.2825 | -14.8892 |
| 14 | -21.6301 | -15.5212 | -6.3692 | -15.4555 | -13.7858 | -5.448 | -6.2896 | -14.8965 |
| 30 | -21.6378 | -15.5299 | -6.3794 | -15.4598 | -13.794 | -5.4595 | -6.2999 | -14.9051 |
| When are the required levels reached? |   |   |   |   |   |   |   |   |
|   | Level needed, tide averaged out | Days after start (chosen yield) | Digging it allows |   |   |   |   |   |
| General excavation, with high-tide allowance | -14.94 | 2.39 | Below El. -4.00 BHD, down to general subgrade |   |   |   |   |   |
| Pit, with high-tide allowance | -21.14 | 3.1659 | Below El. -14.00 BHD, down to pit bottom |   |   |   |   |   |
| General excavation, no tide allowance | -14.54 | 1.6596 |   |   |   |   |   |   |
| Pit, no tide allowance | -20.54 | 1.9818 |   |   |   |   |   |   |
| The same at all three yields (recommended rates, script) |   |   |   |   |   |   |   |   |
| Days after start, with high-tide allowance | Yield 0.10 | Yield 0.20 | Yield 0.30 |   |   |   |   |   |
| General excavation | 1.3193 | 2.3901 | 3.4907 |   |   |   |   |   |
| Pit | 1.7211 | 3.1659 | 4.5845 |   |   |   |   |   |
| Planning figure: general excavation | 4 days: Fri 12 Feb 2027, 07:00 |   |   |   |   |   |   |   |
| Planning figure: pit | 7 days: Mon 15 Feb 2027, 07:00 |   |   |   |   |   |   |   |
| Why the August test was quicker: its lowest level outside TW-1 was well above the top of sand (-14), so the sand stayed full and only the small elastic storage (0.0005) had to come out. Dewatering has to drain the pores of the upper sand, about 400 times as much water for each foot. The observation … |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Field\_check**

| Field check: what the observation wells should read |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Recommended rates (follows the arrangement chosen on sheet Startup). Pumps on Monday 8 February 2027, 07:00 EST. All levels ft NAVD 88. |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Well | Date, 07:00 EST | Mean level (yield 0.20) | Slow to fast drainage: high | Slow to fast drainage: low | Lowest at spring low tide | Highest at spring high tide | Top of casing | Depth to water, mean (ft) | OBSERVED mean over 24.8 h | Observed less predicted | Check |
| 1 | OW-1 | 2027-02-09 | -14.1671 | -13.7304 | -14.8225 | -14.7271 | -13.5371 | 8.77 | 22.9371 |   |   |   |
| 1 | OW-2 | 2027-02-09 | -12.3605 | -11.9316 | -13.0497 | -12.6405 | -12.0405 | 9.86 | 22.2205 |   |   |   |
| 1 | OW-4 | 2027-02-09 | -4.4369 | -4.1598 | -4.8849 | -4.8569 | -3.9469 | 9.02 | 13.4569 |   |   |   |
| 1 | OW-5 | 2027-02-09 | -5.1418 | -4.8149 | -5.6704 | -5.5118 | -4.7018 | 9.18 | 14.3218 |   |   |   |
| 3 | OW-1 | 2027-02-11 | -15.1597 | -14.8824 | -15.3919 | -15.7397 | -14.5797 | 8.77 | 23.9297 |   |   |   |
| 3 | OW-2 | 2027-02-11 | -13.4484 | -13.1474 | -13.703 | -13.6884 | -13.1784 | 9.86 | 23.3084 |   |   |   |
| 3 | OW-4 | 2027-02-11 | -5.2014 | -5.0038 | -5.3709 | -5.6514 | -4.7414 | 9.02 | 14.2214 |   |   |   |
| 3 | OW-5 | 2027-02-11 | -6.0132 | -5.7811 | -6.2112 | -6.3932 | -5.6232 | 9.18 | 15.1932 |   |   |   |
| 7 | OW-1 | 2027-02-15 | -15.432 | -15.3696 | -15.4509 | -15.972 | -14.902 | 8.77 | 24.202 |   |   |   |
| 7 | OW-2 | 2027-02-15 | -13.7561 | -13.6872 | -13.7772 | -13.9861 | -13.5461 | 9.86 | 23.6161 |   |   |   |
| 7 | OW-4 | 2027-02-15 | -5.4215 | -5.3757 | -5.436 | -5.8415 | -5.0215 | 9.02 | 14.4415 |   |   |   |
| 7 | OW-5 | 2027-02-15 | -6.2622 | -6.2088 | -6.279 | -6.6222 | -5.9222 | 9.18 | 15.4422 |   |   |   |
| 14 | OW-1 | 2027-02-22 | -15.4555 | -15.4521 | -15.4561 | -16.0055 | -14.8155 | 8.77 | 24.2255 |   |   |   |
| 14 | OW-2 | 2027-02-22 | -13.7858 | -13.782 | -13.7865 | -13.9958 | -13.4858 | 9.86 | 23.6458 |   |   |   |
| 14 | OW-4 | 2027-02-22 | -5.448 | -5.4454 | -5.4487 | -5.868 | -4.948 | 9.02 | 14.468 |   |   |   |
| 14 | OW-5 | 2027-02-22 | -6.2896 | -6.2867 | -6.2904 | -6.6396 | -5.8596 | 9.18 | 15.4696 |   |   |   |
| How to use this sheet |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Compare means, not single readings. Keep the loggers in and average each well over 24.8 hours (two tides) centered on the time shown. The low and high columns show how far a single hand reading can be from the mean at spring tides. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Before start-up, put the mean OW-2 level of the week before in Inputs (February row). The figures move with it. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Loggers run on EST. In February the watch is on EST too; after 14 March 2027 take one hour off the watch. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. OW-1 was re-cut after the test. Use top of casing 8.77 for hand readings and reset the logger to a new tape reading. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. Days 1 and 3 depend mostly on how fast the sand drains. Days 7 and 14 depend on transmissivity, the line of recharge and the metered rates. If day 7 is off by more than 0.5 ft at two wells, the model needs correcting before the pit is opened further. |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. The pit has no observation well. Put a temporary 2-in. piezometer at the pit, screened in the sand from about -21 to -31, and gate the digging on it and on TW-1. OW-5 is the compliance point for the warehouse: call the office at -7.5, limit -8.5. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: One\_well\_off**

| One well lost |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steady levels if one well stops. Live. Choose the arrangement, or change the response rates in yellow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arrangement (1 = P2, 2 = Recommended, 3 = TRIAL) | 2 | RECOMMENDED |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Response after a pump is lost: perimeter wells to 38 gpm, interior wells (DW-12, 13, 14) to 35. After a recharge well is lost: the other three to 35 and every pump cut by about 1 gpm, so the sewer flow stays under 375. If a recharge well stops and nothing is done, the sewer flow goes to 400 gpm at … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Rates, gpm |   |   | If nothing is done |   |   | After the response |   |   |   | Hours after failure if nothing is done (script, recommended rates, yield 0.10 to 0.20) |   |   |   |
| Well lost | Type | Running | Response, pump lost | Response, recharge well lost | Pit, highest | General, highest | Wall, lowest | Pit, highest | General, highest | Wall, lowest | To sewer | Above required level in pit | To stop-work line in pit | To pit bottom | Wall below -8.5 at low tide |
| DW-1 | Pump | 35 | 38 | 34 | -19.2203 | -14.2087 | -5.6672 | -21.1623 | -15.8273 | -6.7294 | 365 | 6.4 to 13 | 24 to 47 | no | - |
| DW-2 | Pump | 38 | 38 | 36.9 | -18.0528 | -14.1471 | -5.6138 | -19.9821 | -15.8543 | -6.7446 | 365 | 1.5 to 3.0 | 5.7 to 11 | 19 to 38 | - |
| DW-3 | Pump | 38 | 38 | 36.9 | -18.367 | -14.0988 | -5.6506 | -20.3042 | -15.8023 | -6.7814 | 365 | 2.1 to 4.1 | 7.6 to 15 | 30 to 59 | - |
| DW-4 | Pump | 35 | 38 | 34 | -18.8385 | -13.9162 | -5.4923 | -20.8221 | -15.4873 | -6.5398 | 365 | 4.8 to 9.5 | 16 to 31 | no | - |
| DW-5 | Pump | 35 | 38 | 34 | -18.9377 | -13.3632 | -5.2689 | -20.9424 | -14.8561 | -6.3012 | 365 | 6.1 to 12 | 18 to 37 | no | - |
| DW-6 | Pump | 35 | 38 | 34 | -19.4222 | -12.2703 | -5.0459 | -21.533 | -13.6542 | -6.0591 | 365 | 10 to 20 | 35 to 69 | no | - |
| DW-7 | Pump | 35 | 38 | 34 | -19.5681 | -12.2441 | -4.8136 | -21.712 | -13.6257 | -5.8069 | 365 | 12 to 23 | 55 to 107 | no | - |
| DW-8 | Pump | 35 | 38 | 34 | -19.6721 | -12.2298 | -4.9013 | -21.7674 | -13.6018 | -5.8979 | 365 | 13 to 26 | no | no | - |
| DW-9 | Pump | 35 | 38 | 34 | -19.6519 | -12.2595 | -5.1336 | -21.6124 | -13.6339 | -6.1501 | 365 | 13 to 25 | no | no | - |
| DW-10 | Pump | 35 | 38 | 34 | -19.2861 | -13.3508 | -5.3565 | -21.1286 | -14.8333 | -6.3921 | 365 | 8.3 to 17 | 28 to 54 | no | - |
| DW-11 | Pump | 35 | 38 | 34 | -18.7525 | -13.9033 | -5.5761 | -20.4889 | -15.4633 | -6.6306 | 365 | 3.6 to 7.2 | 13 to 26 | no | - |
| DW-12 | Pump | 33 | 35 | 32.1 | -18.0127 | -14.1556 | -5.6364 | -19.7654 | -15.7972 | -6.7168 | 368 | 0.9 to 1.8 | 4.5 to 8.9 | 17 to 34 | - |
| DW-13 | Pump | 33 | 35 | 32.1 | -18.0622 | -13.9955 | -5.5923 | -19.7561 | -15.6055 | -6.6701 | 368 | 1.0 to 1.9 | 5.2 to 10 | 19 to 38 | - |
| DW-14 | Pump | 33 | 35 | 32.1 | -18.1544 | -13.8014 | -5.4491 | -20.0866 | -15.4017 | -6.5182 | 368 | 1.5 to 3.0 | 7.7 to 15 | 24 to 48 | - |
| RW-1 | Recharge | -30 | -30 | -35 | -22.7093 | -16.7336 | -8.9107 | -21.0698 | -15.1706 | -7.5634 | 371.1 | - | - | - | 0.8 to 1.3 |
| RW-2 | Recharge | -30 | -30 | -35 | -22.77 | -16.9599 | -8.8895 | -21.1337 | -15.4166 | -7.4795 | 371.1 | - | - | - | 1.3 to 2.1 |
| RW-3 | Recharge | -30 | -30 | -35 | -22.7887 | -16.9423 | -8.8565 | -21.1534 | -15.4083 | -7.4391 | 371.1 | - | - | - | 1.5 to 2.5 |
| RW-4 | Recharge | -30 | -30 | -35 | -22.7596 | -16.7189 | -8.7558 | -21.1228 | -15.1653 | -7.3791 | 371.1 | - | - | - | 2.0 to 3.4 |
| Worst of the pumps |   |   |   |   | -18.0127 | -12.2298 | -5.6672 | -19.7561 | -13.6018 | -6.7814 |   |   |   |   |   |
| Worst of the recharge wells |   |   |   |   | -22.7093 | -16.7189 | -8.9107 | -21.0698 | -15.1653 | -7.5634 |   |   |   |   |   |
| Red: water above the excavated surface, or below the warehouse limit. Pit bottom is -18.54, stop-work line -19.54, required level -20.54, general subgrade -12.54. Excavation levels are for the highest month, wall levels for the lowest, tide averaged out (add 0.6 ft in the pit and 0.4 ft in the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Power\_loss**

| All power lost with the pit open |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Script results at the recommended rates, pit at full depth, groundwater at the highest month. Recharge stops with the pumps. |   |   |   |   |   |   |   |
|   | Yield 0.10, mean tide | Yield 0.20, mean tide | Yield 0.30, mean tide | Yield 0.10, worst tide | Yield 0.20, worst tide | Yield 0.30, worst tide |   |
| Highest level in pit at the moment of failure | -21.42 | -21.42 | -21.42 | -20.86 | -21.15 | -21.28 |   |
| Hours to the stop-work line (-19.54) | 0.75 | 1.5 | 2.25 | 0.52 | 1.25 | 1.99 |   |
| Hours until water reaches the pit bottom (-18.54) | 1.14 | 2.28 | 3.43 | 0.88 | 1.98 | 3.11 |   |
| Hours until level reaches general subgrade (-12.54) | 2.22 | 4.43 | 6.63 | 1.76 | 4.29 | 6.72 |   |
| Call-out of the Maspeth generator (proposal P2) | 4 | 4 | 4 | 4 | 4 | 4 |   |
| Highest level in the pit, hours after power is lost |   |   |   |   |   |   |   |
| Hours | Yield 0.10, mean tide | Yield 0.20, mean tide | Yield 0.30, mean tide | Yield 0.10, worst tide | Yield 0.20, worst tide | Yield 0.30, worst tide | Pit bottom |
| 0 | -21.42 | -21.42 | -21.42 | -20.86 | -21.15 | -21.28 | -18.54 |
| 0.25 | -20.98 | -21.3 | -21.37 | -20.38 | -21 | -21.22 | -18.54 |
| 0.5 | -20.25 | -20.98 | -21.2 | -19.61 | -20.67 | -21.03 | -18.54 |
| 0.75 | -19.54 | -20.62 | -20.98 | -18.89 | -20.29 | -20.8 | -18.54 |
| 1 | -18.89 | -20.25 | -20.74 | -18.21 | -19.9 | -20.54 | -18.54 |
| 1.5 | -17.69 | -19.54 | -20.25 | -16.95 | -19.18 | -20.03 | -18.54 |
| 2 | -16.5 | -18.89 | -19.77 | -15.64 | -18.52 | -19.53 | -18.54 |
| 2.5 | -15.06 | -18.28 | -19.32 | -13.79 | -17.91 | -19.07 | -18.54 |
| 3 | -12.09 | -17.69 | -18.89 | -7.68 | -17.34 | -18.63 | -18.54 |
| 3.5 | -3.32 | -17.11 | -18.48 | -2.58 | -16.8 | -18.22 | -18.54 |
| 4 | -0.9 | -16.5 | -18.08 | -1.81 | -16.26 | -17.84 | -18.54 |
| 5 | 0.01 | -15.03 | -17.3 | -1.18 | -15.03 | -17.12 | -18.54 |
| 6 | 0.3 | -12.04 | -16.5 | -0.52 | -12.38 | -16.42 | -18.54 |
| 8 | 0.52 | -0.19 | -14.3 | 1.19 | 0.01 | -14.4 | -18.54 |
| 10 | 0.61 | 0.4 | -4.95 | 2.28 | 1.78 | -3.18 | -18.54 |
| 12 | 0.66 | 0.55 | 0.12 | 1.82 | 1.81 | 1.59 | -18.54 |
| The two-foot margin under the pit is only drained pore space. The sand outside the site is still under pressure and refills it from all sides. The low yield is the prudent one here, because sand takes water back faster than it gave it up. Once water is in the open pit the real rise is slower than … |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow = may be changed. Levels in ft NAVD 88 unless marked BHD. Changes run through the steady-state sheets at once; see the note on start-up below. |   |   |   |   |   |   |   |
| Sand |   |   |   | Borings (ft NAVD 88) |   |   |   |
| Item | Value | Unit | Source or basis |   |   |   |   |
| Transmissivity, T | 1245 | ft²/day | August test, sheet Test\_fit. Start-up sheets hold script results for 1,245 | Boring | Top of sand | Base of sand | Thickness |
| Storage coefficient while confined, S | 0.0005 | - | August test, sheet Test\_fit | B-1 | -13.6 | -37.6 | 24 |
| Line of recharge, distance west of bulkhead face | 70 | ft | August test and tide, sheets Test\_fit and Tide\_Static | B-2 | -13.8 | -38.5 | 24.7 |
| Top of sand | -14 | ft | Mean of five borings | B-3 | -14.2 | -37.9 | 23.7 |
| Base of sand | -38 | ft | Mean of five borings | B-4 | -14.5 | -38.3 | 23.8 |
| Thickness of sand, b | 24 | ft | Top less base | B-5 | -13.9 | -37.7 | 23.8 |
| Permeability, K = T / b | 51.875 | ft/day |   |   |   |   |   |
| Potential at which the sand stops being confined, T·b/2 | 14940 | ft³/day | Girinskii potential with the water level at the top of sand |   |   |   |   |
|   |   |   |   | Datum converter |   |   |   |
| Wells |   |   |   |   | BHD | NAVD 88 |   |
| Item | Value | Unit | Source or basis | General cut hold | -4 | -2.54 |   |
| Effective well radius | 0.51 | ft | Step test, sheet Meter\_Well\_loss. 12-in. hole is 0.50 ft | General subgrade | -14 | -12.54 |   |
| Well loss coefficient, C (s = C·Q²) | 0.0004 | ft/gpm² | Step test. Scaled by (b / wetted height)² when the sand drains, see sheet Steady | Pit bottom | -20 | -18.54 |   |
| Most one pump delivers | 45 | gpm | Proposal P2, section 2 | Any level | 0 | 1.46 |   |
| Most one recharge well takes (supplier figure, no site trial) | 35 | gpm | Proposal P2, section 2 |   |   |   |   |
| Pump intake | -33 | ft | Proposal P2, section 2 |   |   |   |   |
| Water to keep over intake | 3 | ft | Proposal P2, section 2 |   |   |   |   |
| gpm to ft³/day | 192.5 |   |   |   |   |   |   |
| Excavation and datum |   |   |   |   |   |   |   |
| Item | Value | Unit | Source or basis |   |   |   |   |
| NAVD 88 elevation of BHD El. 0.00 | 1.46 | ft | Survey, Pell &amp; Drummond |   |   |   |   |
| General subgrade, BHD | -14 | ft BHD | Section 31 23 19, 2.1 |   |   |   |   |
| Pit subgrade, BHD | -20 | ft BHD | Section 31 23 19, 2.1 |   |   |   |   |
| Water below excavated surface | 2 | ft | Section 31 23 19, 2.2 |   |   |   |   |
| General subgrade, NAVD 88 | -12.54 | ft | Converted |   |   |   |   |
| Pit subgrade, NAVD 88 | -18.54 | ft | Converted |   |   |   |   |
| Required level, general excavation | -14.54 | ft | Converted |   |   |   |   |
| Required level, pit | -20.54 | ft | Converted |   |   |   |   |
| Stop-work line in the pit (1.0 ft below pit bottom) | -19.54 | ft | Section 31 23 19, 3.4 |   |   |   |   |
| Limits |   |   |   |   |   |   |   |
| Item | Value | Unit | Source or basis |   |   |   |   |
| Lowest level at warehouse west wall | -8.5 | ft | Marquez letter, 21 Sept 2026. Absolute, at any time |   |   |   |   |
| Most to sewer | 375 | gpm | DEP GWD-26-0418 (also 540,000 gal/day) |   |   |   |   |
| Most in one day to sewer | 540000 | gal/day | DEP GWD-26-0418 |   |   |   |   |
| Most withdrawn from all wells | 500 | gpm | DEC 2-6102-01877/00001. 14 dewatering and 4 recharge wells at most |   |   |   |   |
| Groundwater before pumping (OW-2 monthly mean) |   |   |   |   |   |   |   |
| Item | Value | Unit | Source or basis |   |   |   |   |
| February, used for start-up and field check | 1.02 | ft | Mean of Feb 2025 (1.04) and Feb 2026 (0.99). Replace with the reading taken just before start-up |   |   |   |   |
| Highest month, used for the excavation | 1.27 | ft | April 2026, highest of 24 months |   |   |   |   |
| Lowest month February to June, used for the warehouse | 0.99 | ft | February 2026. If pumping runs past June use a lower figure (October 0.29) |   |   |   |   |
| Mean level of slip | -0.21 | ft | Slip gauge, 5 to 16 August 2026 |   |   |   |   |
| Allowance for spring tides while pumping |   |   |   |   |   |   |   |
| Item | Value | Unit | Source or basis |   |   |   |   |
| Pit, rise at high tide | 0.6 | ft | Script, sheet Tide\_Static. Yield 0.10 gives 0.62; yield 0.20 gives 0.34 |   |   |   |   |
| General excavation, rise at high tide | 0.4 | ft | Script. Yield 0.10 gives 0.39; yield 0.20 gives 0.26 |   |   |   |   |
| Warehouse wall, fall at low tide | 0.6 | ft | Script. Yield 0.10 gives 0.53; yield 0.20 gives 0.44 |   |   |   |   |
| Pumped wells, fall at low tide | 0.7 | ft | Script trial run, yield 0.10 |   |   |   |   |
| Specific yield (0.10, 0.20 or 0.30) is chosen on sheet Startup. The August test could not measure it, because the sand stayed full throughout the test. 0.20 is a usual figure for medium to fine sand (Johnson, USGS Water-Supply Paper 1662-D, gives averages of 0.21 for fine and 0.26 for medium sand). |   |   |   |   |   |   |   |
| T, S and the line of recharge can be changed here for the steady state and the test fit. The start-up sheets are built on script runs at T = 1,245, S = 0.00049 and 70 ft; if those change, run the script again. |   |   |   |   |   |   |   |

**Sheet: Test\_fit**

| Aquifer properties from the August test, and how well the model reproduces it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TW-1 pumped 11 to 14 August 2026, 61.8 gpm. Change T, S or the line of recharge on Inputs and the fit below moves. |   |   |   |   |   |   |
| A. Fit, live at the values on Inputs |   |   |   |   |   |   |
| Well | Distance from TW-1 (ft) | Largest drawdown observed (ft) | Largest drawdown predicted (ft) | RMS difference, points below (ft) | Largest difference (ft) | RMS, all 1,846 readings (script, ft) |
| OW-1 | 146 | 1.582 | 1.5558 | 0.0119 | 0.041 | 0.012 |
| OW-2 | 52.0332 | 3.595 | 3.6005 | 0.0121 | 0.037 | 0.015 |
| OW-3 | 127.995 | 2.263 | 2.2584 | 0.0127 | 0.035 | 0.015 |
| OW-4 | 127.995 | 2.535 | 2.53 | 0.0129 | 0.0382 | 0.019 |
| OW-5 | 79.0206 | 3.157 | 3.1554 | 0.0136 | 0.044 | 0.018 |
| All five |   |   |   | 0.0126 | 0.044 | 0.016 |
| B. Where the values come from (least-squares fits in the script) |   |   |   |   |   |   |
| Fit | T (ft²/day) | S | T/S (ft²/day) | Line of recharge west of bulkhead (ft) | RMS (ft) |   |
| Tide and pumping together | 1245.09 | 0.0005 | 2,512,764.73 | 70.3772 | 0.0155 |   |
| Pumping response only | 1244.6 | 0.0005 | 2,530,206.69 | 69.9005 | 0.0155 |   |
| Tide only, before the pump was started | - | - | 2,508,519.07 | 70.1484 | 0.0138 |   |
| OW-1 alone | 1247.61 | 0.0005 | 2,515,157.12 | - | 0.0115 |   |
| OW-2 alone | 1246.16 | 0.0005 | 2,528,203.72 | - | 0.0146 |   |
| OW-3 alone | 1245.24 | 0.0005 | 2,529,937.91 | - | 0.0144 |   |
| OW-4 alone | 1244.54 | 0.0005 | 2,544,478.39 | - | 0.0185 |   |
| OW-5 alone | 1245.42 | 0.0005 | 2,538,974.98 | - | 0.0172 |   |
| Rejected: line of recharge at the bulkhead face | 1066.65 | 0.0006 | 1,831,117.02 | 0 | 0.0995 |   |
| Rejected: no line of recharge | 4136.7 | 0 | 985,455,369.61 | - | 0.2812 |   |
| ADOPTED (Inputs) | 1245 | 0.0005 | 2,540,816.33 | 70 | 0.0126 |   |
| C. Hand check: distance and drawdown near the end of the test |   |   |   |   |   |   |
| Well | ln(r image / r) | Observed drawdown after 3 days (ft) | T = Q·ln / 2π·s (ft²/day) |   |   |   |
| OW-1 | 1.0228 | 1.535 | 1253.4 |   |   |   |
| OW-2 | 2.3661 | 3.547 | 1254.83 |   |   |   |
| OW-3 | 1.4878 | 2.246 | 1246.11 |   |   |   |
| OW-4 | 1.6701 | 2.474 | 1269.89 |   |   |   |
| OW-5 | 2.0776 | 3.101 | 1260.35 |   |   |   |
| Mean |   |   | 1256.92 |   |   |   |
| How it was done. The tide, the slow fall of the groundwater and the pumping were fitted together to 1,846 readings at each of OW-1 to OW-5. The rate is the totalizer rate, with the generator trip. Field sheet times (EDT) were moved back one hour to match the loggers (EST). Pumping is Theis with an … |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Meter\_Well\_loss**

| Test rate from the meter, and well loss from the step test |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The rate is taken from the totalizer. The dial needle was bouncing and reads 2 to 8% high. |   |   |   |   |   |   |
| Time on sheet (EDT) | Time on loggers (EST) | Totalizer (gal) | Minutes | Rate from totalizer (gpm) | Dial (gpm) |   |
| 2026-08-11 08:00 | 2026-08-11 07:00 | 418260 |   |   | 0 |   |
| 2026-08-11 09:00 | 2026-08-11 08:00 | 422015 | 60 | 62.5833 | 64 |   |
| 2026-08-11 11:00 | 2026-08-11 10:00 | 429527 | 120 | 62.6 | 67 |   |
| 2026-08-11 14:00 | 2026-08-11 13:00 | 440795 | 180 | 62.6 | 67 |   |
| 2026-08-11 20:00 | 2026-08-11 19:00 | 463079 | 360 | 61.9 | 63 |   |
| 2026-08-12 08:00 | 2026-08-12 07:00 | 507647 | 720 | 61.9 | 62 |   |
| 2026-08-12 14:00 | 2026-08-12 13:00 | 529931 | 360 | 61.9 | 65 |   |
| 2026-08-12 22:14 | 2026-08-12 21:14 | 560510 | 494 | 61.9008 |   |   |
| 2026-08-12 22:52 | 2026-08-12 21:52 | 560510 | 38 | 0 | 66 |   |
| 2026-08-13 08:00 | 2026-08-13 07:00 | 594541 | 548 | 62.1004 | 66 |   |
| 2026-08-13 14:00 | 2026-08-13 13:00 | 616645 | 360 | 61.4 | 65 |   |
| 2026-08-13 20:00 | 2026-08-13 19:00 | 638749 | 360 | 61.4 | 66 |   |
| 2026-08-14 08:00 | 2026-08-14 07:00 | 682957 | 720 | 61.4 | 67 |   |
| Whole test, pump running |   |   |   | 61.8162 | 65.2727 |   |
| Generator tripped 22:14 to 22:52 EDT on 12 August. The outage is in the model as 38 minutes at zero. |   |   |   |   |   |   |
| Step test on TW-1, 4 August |   |   |   |   |   |   |
| Step | Rate (gpm) | Drawdown (ft) | Drawdown / rate | In the sand, from T and S (ft) | Well loss C·Q² (ft) | Total, predicted (ft) |
| 1 | 20.4 | 3.53 | 0.173 | 3.35 | 0.1665 | 3.5165 |
| 2 | 35.1 | 6.31 | 0.1798 | 5.84 | 0.4928 | 6.3328 |
| 3 | 49.8 | 9.35 | 0.1878 | 8.34 | 0.992 | 9.332 |
| 4 | 64.6 | 12.51 | 0.1937 | 10.85 | 1.6693 | 12.5193 |
| Hantush-Bierschenk line: C | 0.0005 |   |   |   |   |   |
| Hantush-Bierschenk line: B | 0.1634 |   |   |   |   |   |
| C with one-hour steps added up (script) | 0.0004 |   |   |   |   |   |
| Effective radius (script) | 0.5091 |   |   |   |   |   |
| The steps ran back to back, so the sand had not settled and the straight-line C is a little high. The well is efficient: effective radius equals the drilled hole. With these figures the model also reproduces the level in TW-1 through the three-day test to 0.02 ft. In the job wells the screen is … |   |   |   |   |   |   |

**Sheet: Tide\_Static**

| Tide, line of recharge and level before pumping |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The tide gives T/S and the line of recharge without using the pump at all. It is an independent check on the test. |   |   |   |   |   |   |   |   |
| Bulkhead face | Easting | Northing |   |   |   |   |   |   |
| South end | 445.9 | 745.7 |   |   |   |   |   |   |
| North end | 570.7 | 1332.6 |   |   |   |   |   |   |
| Direction, east component | 0.208 |   |   |   |   |   |   |   |
| Direction, north component | 0.9781 |   |   |   |   |   |   |   |
| A. Tide in the wells before the pump was started (6 to 11 August) |   |   |   |   |   |   |   |   |
| Well | Distance from bulkhead (ft) | Tide in well / tide in slip | Lag (min) | ln(ratio) | Lag as angle (radians) | Ratio predicted by the fit |   |   |
| OW-1 | 60.0058 | 0.82 | 24 | -0.1985 | 0.2023 | 0.818 |   |   |
| OW-2 | 205.983 | 0.656 | 52 | -0.4216 | 0.4384 | 0.6527 |   |   |
| OW-3 | 206.028 | 0.656 | 52 | -0.4216 | 0.4384 | 0.6527 |   |   |
| OW-4 | 334 | 0.54 | 76 | -0.6162 | 0.6408 | 0.5355 |   |   |
| OW-5 | 285.026 | 0.581 | 66 | -0.543 | 0.5565 | 0.5777 |   |   |
| Method | Slope (1/ft) | T/S (ft²/day) | Line of recharge west of bulkhead (ft) |   |   |   |   |   |
| From fall of the ratio | 0.0015 | 2,604,808.42 | 70.123 |   |   |   |   |   |
| From the lag | 0.0016 | 2,402,617.61 | 68.2196 |   |   |   |   |   |
| From full record fit (script) |   | 2,508,519.07 | 70.1484 |   |   |   |   |   |
| From the pumping test (Inputs) |   | 2,540,816.33 | 70 |   |   |   |   |   |
| Rows 19 and 20 treat the tide as a single wave and are a hand check. Row 21 uses the whole gauge record. The slip acts as a line of recharge about 70 ft west of the bulkhead face. The sheet piles and the silt in the slip slow the water, and the model treats that as added distance. |   |   |   |   |   |   |   |   |
| B. Level before pumping rises in a straight line away from the slip |   |   |   |   |   |   |   |   |
| Well | x from line of recharge (ft) | Mean level 11 Aug, test fit (ft) | Straight line through slip mean and OW-2 | Difference (ft) |   |   |   |   |
| OW-1 | 130.006 | 0.22 | 0.2234 | -0.0034 |   |   |   |   |
| OW-2 | 275.983 | 0.71 | 0.71 | 0 |   |   |   |   |
| OW-3 | 276.028 | 0.71 | 0.7102 | -0.0002 |   |   |   |   |
| OW-4 | 404 | 1.13 | 1.1368 | -0.0068 |   |   |   |   |
| OW-5 | 355.026 | 0.97 | 0.9735 | -0.0035 |   |   |   |   |
| So one figure, the OW-2 monthly mean, sets the level before pumping everywhere on the site. The same straight line is used for other months. |   |   |   |   |   |   |   |   |
| C. Swing about the mean at spring tides, recommended rates (script; slip gauge record of 5 to 16 August) |   |   |   |   |   |   |   |   |
| Point | No pumping: low | No pumping: high | Yield 0.05: low | Yield 0.05: high | Yield 0.10: low | Yield 0.10: high | Yield 0.20: low | Yield 0.20: high |
| Pit, highest point | -2.23 | 2.36 | -0.98 | 1.1 | -0.56 | 0.62 | -0.29 | 0.34 |
| General excavation, highest point | -1.99 | 1.96 | -0.61 | 0.71 | -0.36 | 0.39 | -0.21 | 0.26 |
| Warehouse wall, lowest point | -1.82 | 1.66 | -0.69 | 0.82 | -0.53 | 0.63 | -0.44 | 0.55 |
| OW-1 | -2.34 | 2.53 | -1.03 | 1.18 | -0.74 | 0.88 | -0.5 | 0.64 |
| OW-2 | -1.98 | 1.94 | -0.6 | 0.72 | -0.37 | 0.43 | -0.24 | 0.3 |
| OW-4 | -1.74 | 1.5 | -0.72 | 0.85 | -0.58 | 0.69 | -0.51 | 0.63 |
| OW-5 | -1.82 | 1.66 | -0.68 | 0.8 | -0.5 | 0.61 | -0.41 | 0.52 |
| Once the sand under the site starts to drain, the tide has to fill and empty pore space there and the swing drops to a fraction of what the August test showed. This is a prediction, and it can be checked: if the total swing at OW-1, high to low, does not shrink from about 5 ft to 2 ft or less … |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| How far the predictions move if an input is wrong |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Steady levels, tide averaged out, one change at a time (script). Required: pit -20.54, general -14.54 before tide allowance. Limit at the wall -8.5. |   |   |   |   |   |   |   |
|   | Recommended |   |   |   | Proposal P2 |   |   |
| Change | Pit, highest | General, highest | Wall, lowest | All met with tide allowance? | Pit, highest | General, highest | Wall, lowest |
| As adopted | -21.52 | -15.35 | -6.47 | yes | -17.87 | -16.53 | -10.01 |
| T 3% lower (1,208) | -22.5 | -15.9 | -6.71 | yes | -18.55 | -17.13 | -10.36 |
| T 3% higher (1,282) | -20.65 | -14.84 | -6.24 | NO | -17.24 | -15.98 | -9.68 |
| T 5% higher (1,307) | -20.12 | -14.53 | -6.1 | NO | -16.86 | -15.64 | -9.47 |
| Line of recharge 60 ft out | -20.78 | -14.91 | -6.1 | NO | -17.27 | -15.98 | -9.65 |
| Line of recharge 80 ft out | -22.26 | -15.77 | -6.82 | yes | -18.46 | -17.08 | -10.36 |
| Groundwater 0.3 ft higher (OW-2 1.57 / 1.29) | -21.26 | -15.04 | -6.08 | yes | -17.65 | -16.33 | -9.63 |
| Groundwater 0.4 ft lower (OW-2 0.87 / 0.59) | -21.89 | -15.77 | -6.98 | yes | -18.17 | -16.81 | -10.53 |
| Slip mean level 0.4 ft higher | -21.3 | -15.34 | -6.58 | yes | -17.69 | -16.36 | -10.13 |
| Top of sand at -14.5 (B-4) | -21.34 | -15.32 | -6.47 | yes | -17.79 | -16.48 | -10.01 |
| Top of sand at -13.6 (B-1) | -21.68 | -15.37 | -6.47 | yes | -17.94 | -16.58 | -10.01 |
| Wells deliver 2% less | -20.83 | -14.87 | -6.15 | NO | - | - | - |
| Wells deliver 5% less | -19.84 | -14.18 | -5.68 | NO | - | - | - |
| All wells up 2% (500 gpm) | -22.26 | -15.84 | -6.79 | yes | - | - | - |
| Recharge 25 gpm each, pumps at 470 | -20.88 | -15.44 | -7.14 | NO | - | - | - |
| Recharge 22.5 gpm each, pumps at 460 | -20.57 | -15.48 | -7.49 | NO | - | - | - |
| Recharge 20 gpm each, pumps at 450 | -20.26 | -15.52 | -7.86 | NO | - | - | - |
| Recharge 15 gpm each, pumps at 430 | -19.67 | -15.6 | -8.6 | NO | - | - | - |
| No recharge, pumps at 370 | -17.98 | -15.85 | -10.8 | NO | - | - | - |
| Reading the table. (1) The proposal fails both in the pit and at the warehouse in every case tried. (2) The pit is very sensitive: 1% less water pumped, or 1% more transmissivity, raises it by about 0.3 ft. (3) The design stops working if the recharge wells take less than about 27 gpm each, because … |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks on the model |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The workbook solves the steady state exactly. The script solves the same problem on a grid, and adds time. |   |   |   |   |   |   |   |
| A. Steady state: workbook against script, recommended rates, February |   |   |   |   |   |   |   |
|   | Pit, highest | General, highest | Wall, lowest | OW-1 | OW-2 | OW-4 | OW-5 |
| Workbook, live formulas | -21.7495 | -15.6089 | -6.4288 | -15.5231 | -13.8672 | -5.508 | -6.3511 |
| Script, 10,375 nodes (4-ft spacing) | -21.65 | -15.54 | -6.39 | -15.46 | -13.8 | -5.47 | -6.31 |
| Script, 26,660 nodes (2-ft spacing) | -21.66 | -15.54 | -6.39 | -15.47 | -13.81 | -5.47 | -6.31 |
| B. Start-up at yield 0.20: finer grid and shorter time steps |   |   |   |   |   |   |   |
|   | Pit, highest | General, highest | Wall, lowest | OW-1 | OW-2 | OW-4 | OW-5 |
| Day 1: 4-ft grid (used) | -19.28 | -13.92 | -5.25 | -14.17 | -12.36 | -4.44 | -5.14 |
| Day 1: 2-ft grid | -19.28 | -13.92 | -5.24 | -14.17 | -12.36 | -4.44 | -5.14 |
| Day 1: 4-ft grid, half the time step | -19.32 | -13.94 | -5.26 | -14.19 | -12.38 | -4.45 | -5.16 |
| Day 3: 4-ft grid (used) | -21.1 | -15.14 | -6.1 | -15.16 | -13.45 | -5.2 | -6.01 |
| Day 3: 2-ft grid | -21.11 | -15.14 | -6.1 | -15.17 | -13.45 | -5.2 | -6.01 |
| Day 3: 4-ft grid, half the time step | -21.14 | -15.17 | -6.12 | -15.18 | -13.47 | -5.22 | -6.03 |
| Day 7: 4-ft grid (used) | -21.59 | -15.49 | -6.34 | -15.43 | -13.76 | -5.42 | -6.26 |
| Day 7: 2-ft grid | -21.6 | -15.49 | -6.34 | -15.44 | -13.76 | -5.42 | -6.26 |
| Day 7: 4-ft grid, half the time step | -21.59 | -15.49 | -6.35 | -15.44 | -13.76 | -5.42 | -6.27 |
| C. Changed rates: start-up method of this workbook against a full script run (yield 0.20) |   |   |   |   |   |   |   |
|   | Pit, highest | General, highest | Wall, lowest | OW-1 | OW-2 | OW-4 | OW-5 |
| Proposal P2, day 1: full run | -16.15 | -15.29 | -8.6 | -13.15 | -14.54 | -7.01 | -8.24 |
| Proposal P2, day 1: workbook method | -16.28 | -15.4 | -8.68 | -13.24 | -14.64 | -7.08 | -8.32 |
| Proposal P2, day 3: full run | -17.48 | -16.47 | -9.54 | -14 | -15.77 | -7.84 | -9.2 |
| Proposal P2, day 3: workbook method | -17.55 | -16.53 | -9.6 | -14.05 | -15.85 | -7.89 | -9.25 |
| Proposal P2, day 7: full run | -17.9 | -16.83 | -9.85 | -14.28 | -16.18 | -8.12 | -9.51 |
| Proposal P2, day 7: workbook method | -17.92 | -16.84 | -9.86 | -14.28 | -16.2 | -8.13 | -9.52 |
| Proposal P2, day 14: full run | -17.95 | -16.87 | -9.89 | -14.31 | -16.23 | -8.16 | -9.55 |
| Proposal P2, day 14: workbook method | -17.95 | -16.87 | -9.89 | -14.31 | -16.24 | -8.16 | -9.55 |
| All pumps 30, recharge 20, day 1: full run | -17.36 | -13.46 | -6.15 | -12.89 | -12.06 | -5.1 | -6.15 |
| All pumps 30, recharge 20, day 1: workbook method | -17.46 | -13.53 | -6.2 | -12.97 | -12.13 | -5.15 | -6.2 |
| All pumps 30, recharge 20, day 3: full run | -18.26 | -14.15 | -6.68 | -13.44 | -12.71 | -5.58 | -6.68 |
| All pumps 30, recharge 20, day 3: workbook method | -18.36 | -14.22 | -6.73 | -13.5 | -12.79 | -5.62 | -6.73 |
| All pumps 30, recharge 20, day 7: full run | -18.44 | -14.29 | -6.79 | -13.55 | -12.84 | -5.68 | -6.79 |
| All pumps 30, recharge 20, day 7: workbook method | -18.46 | -14.31 | -6.8 | -13.56 | -12.86 | -5.69 | -6.8 |
| All pumps 30, recharge 20, day 14: full run | -18.45 | -14.3 | -6.8 | -13.55 | -12.86 | -5.7 | -6.8 |
| All pumps 30, recharge 20, day 14: workbook method | -18.46 | -14.3 | -6.8 | -13.55 | -12.86 | -5.7 | -6.8 |
| The workbook adds the effect of each change of rate on the base run. Even for rates as far from the recommended ones as the proposal, it stays within about 0.2 ft of the full script run on day 1, and closer later. |   |   |   |   |   |   |   |

… (6 more sheets in the original file: Steady, Startup\_calc, Test\_calc, Resp\_10, Resp\_20, Resp\_30)

## 2611\_memo\_groundwater\_model.docx

[Open the file](output/2611_memo_groundwater_model.docx) · Word document, 145 KB

**CORLEARS GROUNDWATER CONTROL, INC.**

**MEMORANDUM**

**To:** Andrea Larson, Project Manager

**Copy:** Raymond Jacobs, P.E.

**From:** \[name to be added\]

**Date:** 22 October 2026

**Subject:** Job 2611, Halsted Slip Building 3: groundwater model, well arrangement and answers for Brightwater

All levels are ft NAVD 88, which is BHD plus 1.46. The pit bottom, El. -20.00 BHD, is -18.54.

##### Answers

- **The system in the 2 October proposal does not work.** It leaves water above the pit bottom, takes the warehouse below its limit, and sends 390 gpm to a sewer permitted for 375. **Run all 14 dewatering wells (490 gpm) and all four recharge wells (120 gpm)** at the rates below.

- **One day of pumping is not enough.** Plan to dig to general subgrade from Friday 12 February (4 days) and the pit from Monday 15 February (7 days), each only when the readings allow it.

- **If all power is lost, water reaches the pit bottom in about 2 hours, and possibly in under 1 hour.** The Maspeth generator takes 4. A generator with automatic transfer is needed on site.

- **The margin in the pit is thin and the recharge wells are untested.** A recharge trial should be done before Raymond seals the submittal, which is due by 10 December (60 days before pumping).

##### 1. The proposal and the recommended arrangement

|                                                | **Required**     | **Proposal P2** | **Recommended** |
|------------------------------------------------|------------------|-----------------|-----------------|
| Wells running, dewatering / recharge           | 14 / 4 at most   | 10 / 2          | **14 / 4**      |
| Withdrawn, all wells (DEC)                     | 500 gpm at most  | 450             | **490**         |
| To sewer (DEP)                                 | 375 gpm at most  | 390             | **370**         |
| Pit, highest level at high tide                | -20.5 or lower   | -17.3           | **-20.9**       |
| General excavation, highest level at high tide | -14.5 or lower   | -16.1           | **-14.9**       |
| Warehouse west wall, lowest level at low tide  | never below -8.5 | -10.6           | **-7.1**        |

Excavation levels are for April, the highest month at OW-2 (+1.27). Warehouse levels are for the lowest month from February to June (+0.99). Both include an allowance for spring tides.

| **Wells**  | **DW-2, DW-3** | **DW-12, 13, 14 (beside pit)** | **DW-1, DW-4 to DW-11** | **RW-1 to RW-4** |
|------------|----------------|--------------------------------|-------------------------|------------------|
| Rate, each | 38 gpm         | 33 gpm                         | 35 gpm                  | 30 gpm returned  |

The perimeter wells alone cannot draw the pit down. Adding the two missing recharge wells to P2 protects the warehouse but raises the pit further. It takes the three wells beside the pit. Those three cannot be pushed much past 33 gpm, because the sand there is half drained and the water inside them would fall too near the pump intakes. With 13 wells the pit just misses the required level at high tide, and there is no spare. **At the proposal’s unit rates, the four added dewatering wells and two added recharge wells cost \$103,400.**

##### 2. When Brightwater can dig

The specification does not allow going straight from El. -4.00 to the pit bottom. The general level must be reached before digging below El. -4.00 BHD, and the pit level before digging below El. -14.00 BHD.

| **Dig to**                   | **Predicted, days after start (range)** | **Plan on (pumps on Mon 8 Feb, 07:00)**     |
|------------------------------|-----------------------------------------|---------------------------------------------|
| General subgrade, -14.00 BHD | 2.4 (1.3 to 3.5)                        | Day 4, Friday 12 February                   |
| Pit bottom, -20.00 BHD       | 3.2 (1.7 to 4.6)                        | Day 7, Monday 15 February (Presidents’ Day) |

Roger saw the wells level off in an evening because the sand stayed full during the August test. Dewatering has to drain the upper sand, which gives up about 400 times as much water per foot. The range reflects how fast it drains, which the test could not show. If Brightwater wants to keep its trucks on 9 February, the pumps must be on by Friday 5 February, with the pit from Friday 12 February.

(picture)

Line: best estimate. Band: slow to fast drainage. Level needed includes the high-tide allowance.

##### 3. What the observation wells should read

| **Level, tide averaged out**  | **OW-1**               | **OW-2**               | **OW-4**            | **OW-5**            |
|-------------------------------|------------------------|------------------------|---------------------|---------------------|
| Before pumping                | +0.4                   | +1.0                   | +1.6                | +1.4                |
| 1 day, Tue 9 Feb              | -14.2 (-14.8 to -13.7) | -12.4 (-13.0 to -11.9) | -4.4 (-4.9 to -4.2) | -5.1 (-5.7 to -4.8) |
| 3 days, Thu 11 Feb            | -15.2 (-15.4 to -14.9) | -13.4 (-13.7 to -13.1) | -5.2 (-5.4 to -5.0) | -6.0 (-6.2 to -5.8) |
| 7 days, Mon 15 Feb            | -15.4                  | -13.8                  | -5.4                | -6.3                |
| 14 days, Mon 22 Feb           | -15.5                  | -13.8                  | -5.4                | -6.3                |
| Spring tide moves it by about | ±0.6                   | ±0.3                   | ±0.5                | ±0.5                |

All at 07:00. The crew should average the loggers over 24.8 hours (two tides) before comparing. If two wells are off by more than 0.5 ft at day 7, stop and correct the model. The figures assume OW-2 stands at +1.02 in February, so enter the actual level just before start-up. OW-1 was re-cut after the test: use top of casing 8.77. **For the warehouse owner: OW-5 should settle at about -6.3, and near -6.7 at the lowest tides.**

##### 4. Loss of power and loss of one well

- **All power.** The best estimate is 2.3 hours to the pit bottom (range 1.1 to 3.4), or 0.9 hour if the sand refills quickly and the tide is high. Work in the pit must stop 1.0 ft earlier, after about 1.5 hours (as little as 0.5). On-site standby with automatic transfer is \$6,250 a month, about \$31,000 for February to June.

- **One pump.** The worst are DW-2 and the three wells beside the pit. If nothing is done, the 2-ft margin is gone in 1 to 3 hours, the stop-work line is reached in about 5 to 15 hours, and the pit bottom in 17 to 48 hours. Raising the other perimeter wells to 38 gpm and the interior wells to 35 keeps water at least 1.2 ft below the pit bottom, or about 0.6 ft at spring high tide. That is not the 2 ft required, so pit work stops until the pump is replaced. Keep a spare pump and motor on site. If DW-6, 7, 8 or 9 stops and nothing is done, the level passes general subgrade at the east side in about 20 to 40 hours.

- **One recharge well.** Sewer flow goes to 400 gpm at once, which breaks the DEP limit, and the warehouse limit can be passed at low tide within 1 to 3 hours. Raise the other three to 35 gpm and cut every pump by about 1 gpm at once.

##### 5. How far the predictions can be relied on

The model repeats the August test to within about 0.02 ft at five wells. It gives a transmissivity of 1,245 ft²/day, with the slip acting as a line of recharge 70 ft west of the bulkhead. The tide in the wells before pumping, worked out separately, agrees with both. In our judgment the settled levels are good to about 0.5 ft at the observation wells and 1 ft in the pit. The main limits:

- **Pit margin.** It is 0.4 ft at April spring high tide. Pumping 1% less, or sand that carries 1% more water than the test showed, uses 0.3 ft of it. The permits leave only 10 gpm of withdrawal and 5 gpm of sewer flow to respond with.

- **Recharge.** 35 gpm is a supplier’s figure. If the wells take less than about 27 gpm each, the sewer limit forces the pumps down and the pit level is not met.

- **Not tested.** The test was at one-eighth of the job rate and at the east side. The tide allowance is calculated, and does not cover a storm surge. No observation well stands in the pit.

##### 6. What needs to happen

| **Action**                                                                                                                                                                    | **Who**            | **By**               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|----------------------|
| Give Roger the digging dates, the power-loss time and the OW-5 figure. Remind him that shutdown after release takes at least 5 days                                           | Andrea             | 30 October           |
| Decide on 14 + 4 wells and the on-site generator, and revise P2                                                                                                               | Andrea, Terry Zhou | 30 October           |
| Apply now for higher DEP and DEC limits, as a reserve. Quoted times run to mid-January and mid-February                                                                       | Judith Luna        | 30 October           |
| Drill one recharge well early and run a trial at 30 to 35 gpm                                                                                                                 | Andrea             | November             |
| Add a piezometer at the pit. Digging is released on it, not on the calendar                                                                                                   | Andrea, Raymond    | In the submittal     |
| Ask Marquez to check uplift at the El. -4.00 BHD hold. About 11.5 ft of soil is left over sand with water to about +3 at high tide. This is outside the model and looks close | Raymond            | Before the submittal |
| Review, seal and submit                                                                                                                                                       | Raymond            | 10 December          |
| Give DEP two working days’ notice to seal the meters. No pump may start before that                                                                                           | Judith Luna        | 3 February           |

Attached: 2611_groundwater_model.xlsx (start at sheet Rates) and the script 2611_groundwater_model.py.
