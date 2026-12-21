#!/usr/bin/env python3
"""
Tarlton Power Equipment: TX14 transaxle warranty, FY27 claims and the 1,800-hour option.

Goes from Tarlton's files to every number in the memo and writes the Excel workbook.

    python3 transaxle_analysis.py --inputs inputs --out output

Needs numpy, scipy, pandas, openpyxl. Fixed seed; a rerun with the same library versions
gives the same workbook. Takes about 15 minutes on one core. `--quick` uses few draws, for a smoke test only.

METHOD (one paragraph per step; section numbers match the code)
 1  Read and check the files. Rev by serial from ECN-2214, including the stock-up block
    T421213-T421372 that was built with Rev A. VOID lines dropped (each has a replacement line).
    Repair type (seal kit / transaxle) from the cause code; code 399 from the amount paid.
 2  Meter hours. Hours run = u x S(t): u is the machine's hours per year, S(t) the share of a mowing
    year elapsed since sale. Monthly shares come from machines with a reading; u is lognormal,
    one distribution for COMM owners and one for RES owners.
 3  Sale dates. 43% of machines are not registered. Their sale dates are averaged over a sale-lag
    model fitted to the registered machines. Machines registered *because of* a claim are treated as
    unregistered stock that had a claim, so the claim rate is not inflated.
 4  Failures. Hazard per transaxle per meter hour: Weibull for seals (Rev A), the same times a ratio
    for the Rev B seal, Weibull for pump/motor wear (common to both). Observation stops at 36 months,
    1,200 h or the data pull. Maximum likelihood, then Metropolis sampling for uncertainty.
 5  FY27. Every shipped machine is rolled forward from its own position on 2026-03-01, once per draw.
 6  1,800 h. Renewal functions integrated over the usage distribution. 
 7  Checks: back-test on FY26, fitted vs actual, denied-claim comparison, lab shape, alternatives.
 8  Workbook.
"""
import argparse, json, os, sys, time, warnings
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.special import ndtri

warnings.filterwarnings("ignore", category=RuntimeWarning)
ap = argparse.ArgumentParser()
ap.add_argument("--inputs", default="inputs"); ap.add_argument("--out", default="output")
ap.add_argument("--quick", action="store_true")
A = ap.parse_args()
SEED, NDRAW = 20260309, (200 if A.quick else 4000)
T0 = time.time()
def say(*a): print(f"[{time.time()-T0:5.0f}s]", *a, flush=True)

# ------------------------------------------------------------------ constants from the documents
LIM_H, NEW_H, LIM_M = 1200.0, 1800.0, 36
PARTS_S, PARTS_R, FLUID, FREIGHT, HRS_S, HRS_R, LABOR = 58.40, 1062.00, 41.75, 38.00, 2.8, 4.6, 112.00
COST_S = PARTS_S + FLUID + HRS_S * LABOR                # seal kit, one side      (WB-26-03 s.5)
COST_R = PARTS_R + FLUID + FREIGHT + HRS_R * LABOR      # transaxle, one side
D0 = pd.Timestamp("2021-10-01")
FY0, FY1 = pd.Timestamp("2026-03-01"), pd.Timestamp("2027-03-01")   # half-open [FY0, FY1)
REVB_PARTS = pd.Timestamp("2024-09-30")                 # service parts ship as Rev B from here (ECN s.3)
day = lambda d: (pd.to_datetime(d) - D0) // pd.Timedelta(days=1)
q = lambda x, p: float(np.quantile(x, p))

# ================================================================== 1. read and check
inp = lambda f: os.path.join(A.inputs, f)
ship = pd.read_csv(inp("shipments_2021-10_to_2026-02.csv"), parse_dates=["SHIP_DT"])
reg = pd.read_csv(inp("registrations.csv"), parse_dates=["REG_DT", "SALE_DT"])
clm_all = pd.read_excel(inp("transaxle_claims_2026-03-02.xlsx"), sheet_name="TA_CLAIMS", dtype={"CAUSE": str})
svy = pd.read_excel(inp("hour_meter_survey_winter_2025-26.xlsx"), header=3)
for nm, d in (("shipments", ship), ("registrations", reg), ("survey", svy)):
    assert d.SERIAL.is_unique, nm
assert set(reg.SERIAL) <= set(ship.SERIAL) and set(clm_all.SERIAL) <= set(reg.SERIAL)

num = ship.SERIAL.str[1:].astype(int)
ship["REV"] = np.where((num >= 420801) & ~num.between(421213, 421372), "B", "A")
ship["LINE"] = ship.MODEL.str[:2]
n_dev_block = int(num.between(421213, 421372).sum())
clm = clm_all[clm_all.STATUS != "VOID"].copy()
clm["REPAIR"] = np.where(clm.CAUSE.isin(["310", "312"]), "SEAL", np.where(clm.CAUSE.isin(["340", "344"]), "UNIT",
                np.where(clm.PAID_AMT > 800, "UNIT", "SEAL")))
first_entry = clm.groupby("SERIAL").ENTRY_DT.min()
M = ship.merge(reg, on="SERIAL", how="left")
M["BY_CLAIM"] = M.SERIAL.map(first_entry) == M.REG_DT     # registration record created by the claim itself
M["SELF"] = M.REG_DT.notna() & ~M.BY_CLAIM
clm = clm.merge(M[["SERIAL", "LINE", "REV", "USE", "SALE_DT", "SHIP_DT", "SELF", "BY_CLAIM"]], on="SERIAL")
clm["MONTHS"] = (clm.FAIL_DT - clm.SALE_DT).dt.days / 30.4375
paid = clm[clm.STATUS == "PAID"]
assert not ((paid.HOURS > LIM_H) | (paid.SALE_DT + pd.DateOffset(months=LIM_M) < paid.FAIL_DT)).any()
say("files read:", len(ship), "shipped,", len(reg), "registered,", len(paid), "paid claims")

# ================================================================== 2. meter hours
NDAY = 12 * 366
cal = pd.date_range(D0, periods=NDAY)
MLEN = np.array([31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])
def season_curve(w9):
    """w9: shares for Mar..Nov (no failures are ever recorded Dec-Feb; use set to zero there)."""
    w = np.zeros(12); w[2:11] = np.asarray(w9) / np.sum(w9)
    return np.concatenate([[0.0], np.cumsum((w / MLEN)[cal.month.values - 1])])

good = svy[(svy.OUTCOME == "READ") & (svy.METER_HRS >= 2)]   # readings of exactly 1 h are not credible
n_one = int(((svy.OUTCOME == "READ") & (svy.METER_HRS < 2)).sum())
def readings(upto):
    c = clm[(clm.ENTRY_DT <= upto) & (clm.HOURS >= 5)]
    R = pd.concat([good[["SERIAL", "CALL_DT", "METER_HRS"]].set_axis(["SERIAL", "DT", "H"], axis=1).assign(SRC="S"),
                   c[["SERIAL", "FAIL_DT", "HOURS"]].set_axis(["SERIAL", "DT", "H"], axis=1).assign(SRC="C")])
    R = R.merge(M[["SERIAL", "SALE_DT", "USE", "LINE", "SELF"]], on="SERIAL")
    R["a"], R["b"] = day(R.SALE_DT), day(R.DT) + 1
    return R[(R.b - R.a) >= 14]

def fit_season(R):
    """Random-effects fit: log H = log u + log dS + e. Level from the survey of self-registered machines; 
    within-machine pairs (survey and claims) sharpen the monthly shares."""
    g, ser = pd.factorize(R.SERIAL); n = np.bincount(g).astype(float)
    comm = (pd.Series(R.USE.values).groupby(g).first() == "COMM").values
    lev = np.bincount(g, (R.SRC == "S").values & R.SELF.values) > 0
    y0, a, b = np.log(R.H.values), R.a.values, R.b.values
    def f(p):
        S = season_curve(np.exp(np.r_[0, p[:8]])); e = y0 - np.log(S[b] - S[a] + 1e-3)
        mu, sd, t2 = np.where(comm, p[8], p[9]), np.exp(np.where(comm, p[10], p[11])), np.exp(2 * p[12])
        m1 = np.bincount(g, e) / n; ss = np.bincount(g, e * e) - n * m1**2
        within = .5 * ((n - 1) * np.log(t2) + ss / t2)
        tot = sd**2 + t2 / n; between = .5 * (np.log(tot) + (m1 - mu)**2 / tot)
        return within.sum() + between[lev].sum()
    p0 = np.r_[np.log([3., 5, 5, 4, 4, 4, 2, 1]), 6.0, 4.4, np.log([.45, .6]), -2.5]
    o = minimize(f, p0, method="L-BFGS-B", options=dict(maxiter=500, maxfun=50000))
    w = np.exp(np.r_[0, o.x[:8]]); return w / w.sum(), o.x[8:]
RD = readings(pd.Timestamp("2026-03-02"))
W, usage0 = fit_season(RD)
S = season_curve(W)
RD["u"] = RD.H / (S[RD.b] - S[RD.a])
# A machine whose only claims were denied has a reading *because* it ran past a limit. Using it would bias usage
# upward, so claim readings count only where the machine also has a paid claim.
def known_usage(cut):
    ok = paid.SERIAL[(paid.FAIL_DT < cut)]
    R = RD[(RD.SRC == "S") | (RD.SERIAL.isin(ok) & (RD.DT < cut))]
    return np.exp(np.log(R.u).groupby(R.SERIAL).mean())
say("season shares Mar-Nov:", W.round(3), " usage start:", np.exp(usage0[:2]).round(0), np.exp(usage0[2:]).round(3))

# ================================================================== 3. sale dates
MS = pd.period_range("2021-10", "2032-09", freq="M"); mstart = day(MS.to_timestamp()).values
midx = lambda d: ((d.dt.year - 2021) * 12 + d.dt.month - 10).values
LAGB = np.array([0, 1, 2, 3, 4, 6, 9, 12, 18])            # lag bins in months
def lag_table(th):
    """P(sale in month ship+L | ship month j), L = 0..40"""
    cm, lb = np.r_[th[:12]], np.r_[0, th[12:12 + len(LAGB) - 1]]
    L = np.arange(41); j = np.arange(12)
    h = 1 / (1 + np.exp(-(cm[(j[:, None] + L) % 12] + lb[np.searchsorted(LAGB, L, "right") - 1][None])))
    h[:, -1] = 1.0
    return h * np.cumprod(np.c_[np.ones(12), 1 - h[:, :-1]], 1)
def fit_sale(cut):
    d = M[M.SHIP_DT < cut]; sf = d.SELF & (d.REG_DT <= cut + pd.Timedelta(days=1))
    c = midx(pd.Series([cut]))[0]; j, zc = midx(d.SHIP_DT), (d.LINE == "ZC").values
    delay = np.sort((M.REG_DT - M.SALE_DT).dt.days[M.SELF])
    L = np.arange(41); k = np.arange(j.max() + 1)[:, None] + L
    Gk = np.where(k < c, np.searchsorted(delay, mstart[c] - mstart[np.minimum(k, 130)] - 15, "right") / len(delay), 0.)
    nj = np.stack([np.bincount(j[(~sf).values & (zc == z)], minlength=len(k)) for z in (0, 1)])
    kk = midx(d.SALE_DT[sf]); js = j[sf.values]; zs = zc[sf.values]
    def f(th):
        P = lag_table(th)[np.arange(len(k)) % 12]; pi = 1 / (1 + np.exp(-th[-2:]))
        reg_ = (P * Gk).sum(1)
        ll = np.log(P[js, kk - js]).sum() + np.log(pi[zs.astype(int)]).sum()
        for z in (0, 1): ll += (nj[z] * np.log(1 - pi[z] * reg_)).sum()
        return -ll
    th0 = np.r_[np.full(12, -1.5), np.zeros(len(LAGB) - 1), .4, .4]
    o = minimize(f, th0, method="L-BFGS-B", bounds=[(-12, 6)] * 20 + [(-3, 3)] * 2, options=dict(maxiter=500, maxfun=50000))
    P = lag_table(o.x); pi = 1 / (1 + np.exp(-o.x[-2:]))
    W_ = [P[np.arange(len(k)) % 12] * (1 - pi[z] * Gk) for z in (0, 1)]      # weight of each sale month if unregistered
    return dict(W=[w / w.sum(1, keepdims=True) for w in W_], P=P, pi=pi, cut=c)

# ================================================================== 4. failure model
Z = np.linspace(-3.8, 3.8, 49); PZ = np.exp(-Z**2 / 2); PZ /= PZ.sum()
PN = ["log_u_COMM", "log_u_RES", "log_sd_COMM", "log_sd_RES", "log_sealA_per_1000h", "log_shape_seal", "log_ratio_sealB",
      "log_unit_per_1000h", "log_shape_unit"]
# cumulative hazards at x hours since the part was new:  seal: exp(p4)(x/1000)^k1 [x ratio];  unit: exp(p7)(x/1000)^k2

class Data:
    """Likelihood pieces for failures through `cut` (a 1 March)."""
    def __init__(self, cut):
        self.cut, self.cd = cut, int(day(cut))
        ent = cut + pd.Timedelta(days=1)
        d = M[M.SHIP_DT < cut].reset_index(drop=True)
        pc = paid[(paid.ENTRY_DT <= ent) & (paid.FAIL_DT < cut)].sort_values(["SERIAL", "FAIL_DT"])
        self.sale = fit_sale(cut)
        known = ((d.SELF & (d.REG_DT <= ent) & (d.SALE_DT < cut)) | d.SERIAL.isin(pc.SERIAL)).values
        self.d, self.known = d, known
        # ---- machines whose sale date is known
        K = d[known].reset_index(drop=True); self.K = K
        K["sd"] = day(K.SALE_DT); K["wx"] = day(K.SALE_DT + pd.DateOffset(months=LIM_M))
        u = K.SERIAL.map(known_usage(cut)).values
        self.ku = ~np.isnan(u); self.u = u; self.comm = (K.USE == "COMM").values
        end = np.minimum(K.wx, self.cd).values; self.s0 = S[K.sd]; self.s1 = S[end]
        # sojourns: every (machine, side, part) is cut at each repair
        row = {s: i for i, s in enumerate(K.SERIAL)}; revB = (K.REV == "B").values
        ev = {}
        for x in pc.itertuples(): ev.setdefault((row[x.SERIAL], x.SIDE), []).append(x)
        soj = []                       # row, start S, end S, event, part(0 sealA,1 sealB,2 unit)
        state = {}                     # (row, side) -> (seal start, unit start, seal type) at cut
        for i in range(len(K)):
            for sd_ in ("LH", "RH"):
                a_s = a_p = self.s0[i]; t = int(revB[i])
                for x in ev.get((i, sd_), []):
                    e = S[int(day(x.FAIL_DT)) + 1]
                    soj.append((i, a_s, e, x.REPAIR == "SEAL", t))
                    if x.REPAIR == "UNIT": soj.append((i, a_p, e, True, 2)); a_p = e
                    a_s = e; t = max(t, int(x.FAIL_DT >= REVB_PARTS))
                soj += [(i, a_s, self.s1[i], False, t), (i, a_p, self.s1[i], False, 2)]
                state[(i, sd_)] = (a_s, a_p, t)
        self.state = np.array([state[(i, sd_)] for sd_ in ("LH", "RH") for i in range(len(K))])
        X = np.array(soj, float); ri = X[:, 0].astype(int)
        self.ri, self.xa, self.xb, self.ev, self.part = ri, X[:, 1], X[:, 2], X[:, 3] > 0, X[:, 4].astype(int)
        # split into known-u rows (one node) and unknown-u rows (grid)
        self.g_rows = np.where(~self.ku)[0]; self.g_pos = np.full(len(K), -1); self.g_pos[self.g_rows] = np.arange(len(self.g_rows))
        self.jk, self.jg = self.ku[ri], ~self.ku[ri]
        # ---- machines with no usable record: cells of ship month x line x rev
        N = d[~known].copy(); N["j"] = midx(N.SHIP_DT)
        self.N = N; cells = N.groupby(["j", "LINE", "REV"]).size().reset_index(name="n"); self.cells = cells
        self.ccomm = {z: float((d.USE[known & d.SELF & (d.LINE == z)] == "COMM").mean()) for z in ("ZC", "ZE")}
        L = np.arange(41); k = cells.j.values[:, None] + L
        self.cw = np.stack([self.sale["W"][int(z == "ZC")][j] for j, z in zip(cells.j, cells.LINE)])
        sday = mstart[k] + 15; sday = np.where(L == 0, mstart[k] + 22, sday)
        e = np.minimum(sday + 1096, self.cd); self.cdS = np.where(sday < self.cd, S[np.maximum(e, sday)] - S[sday], 0.)
        self.cB = (cells.REV == "B").values; self.nz = np.nonzero((self.cdS > 0) & (self.cw > 1e-9))
        self.pcomm = np.where(cells.LINE == "ZC", self.ccomm["ZC"], self.ccomm["ZE"])

    def rates(self, p):
        return np.exp(p[4]) * np.array([1, np.exp(p[6])]), np.exp(p[5]), np.exp(p[7]), np.exp(p[8])
    def grid_ll(self, p):
        """log L of each unknown-u machine at each usage node"""
        mu, sd = np.where(self.comm, p[0], p[1])[self.g_rows], np.exp(np.where(self.comm, p[2], p[3]))[self.g_rows]
        U = np.exp(mu[:, None] + sd[:, None] * Z)
        r = self.g_pos[self.ri[self.jg]]
        c = self._soj(p, U[r], self.s0[self.ri[self.jg]][:, None], self.xa[self.jg][:, None], self.xb[self.jg][:, None],
                      self.ev[self.jg], self.part[self.jg])
        out = np.zeros_like(U); np.add.at(out, r, c); return U, out
    def _soj(self, p, u, s0, a, b, ev, part):
        ls, ks, lu, ku = self.rates(p)
        age = np.maximum(np.minimum(u * (b - s0), LIM_H) - u * (a - s0), 0) / 1000
        sl = part < 2; lam = np.where(sl, ls[np.minimum(part, 1)], lu); k = np.where(sl, ks, ku)
        if age.ndim == 2: lam, k, ev = lam[:, None], k[:, None], ev[:, None]
        la = np.log(np.maximum(age, 1e-5))
        return np.where(ev, np.log(lam * k) + (k - 1) * la, 0) - np.where(age > 0, lam * np.exp(k * la), 0)
    def cell_L(self, p):
        """P(no paid claim) by cell, sale month, class, usage node"""
        ls, ks, lu, ku = self.rates(p); out = []
        for c in (0, 1):
            U = np.exp(p[c] + np.exp(p[2 + c]) * Z)
            h = np.minimum(self.cdS[:, :, None] * U, LIM_H) / 1000
            out.append(np.exp(-2 * (np.where(self.cB, ls[1], ls[0])[:, None, None] * h**ks + lu * h**ku)))
        return out
    def cells_ll(self, p):
        """log L of the machines with no record (only sale months before the cut carry exposure)"""
        ls, ks, lu, ku = self.rates(p); r, l = self.nz; w0 = self.cw.sum(1) - np.bincount(r, self.cw[r, l], len(self.cw))
        B = self.cB[r]; pc = self.pcomm[r]; tot = 0.
        for c in (0, 1):
            lh = np.minimum(self.cdS[r, l][:, None] * np.exp(p[c] + np.exp(p[2 + c]) * Z), LIM_H); lh = np.log(lh / 1000)
            tot = tot + (pc if c == 0 else 1 - pc) * (np.exp(-2 * (np.where(B, ls[1], ls[0])[:, None] * np.exp(ks * lh) + lu * np.exp(ku * lh))) @ PZ)
        return (self.cells.n.values * np.log(w0 + np.bincount(r, tot * self.cw[r, l], len(self.cw)))).sum()
    def ll(self, p):
        if np.any(np.abs(p) > 12) or not (np.log(.01) < p[6] < 0): return -1e12   # Rev B seal: 1% to 100% of the Rev A rate
        j = self.jk; i = self.ri[j]
        L = self._soj(p, self.u[i], self.s0[i], self.xa[j], self.xb[j], self.ev[j], self.part[j]).sum()
        k = self.ku; mu, ls = np.where(self.comm, p[0], p[1])[k], np.where(self.comm, p[2], p[3])[k]
        L += (-ls - .5 * ((np.log(self.u[k]) - mu) / np.exp(ls))**2).sum()
        _, g = self.grid_ll(p); L += np.log(np.exp(g) @ PZ).sum()
        return L + self.cells_ll(p)

def num_hess(f, x, h=2e-2):
    n = len(x); H = np.zeros((n, n)); E_ = np.eye(n) * h; f0 = f(x)
    for i in range(n):
        for j in range(i + 1):
            H[i, j] = H[j, i] = ((f(x + E_[i] + E_[j]) - f(x + E_[i] - E_[j]) - f(x - E_[i] + E_[j]) + f(x - E_[i] - E_[j])) / (4 * h * h)
                                 if i != j else (f(x + E_[i]) - 2 * f0 + f(x - E_[i])) / h**2)
    return H
START = np.r_[usage0[0], usage0[1], usage0[2], usage0[3], np.log(.06), np.log(.95), np.log(.3), np.log(.05), np.log(2.3)]
def fit(D):
    f = lambda p: -D.ll(p)
    bd = [(None, None)] * 6 + [(np.log(.02), np.log(.95))] + [(None, None)] * 2
    o = minimize(f, START, method="L-BFGS-B", bounds=bd); H = num_hess(f, o.x); H[6, 6] += 1.0   # proposal only; matters where Rev B has no exposure
    V = np.linalg.inv(H)
    return o.x, V, -f(o.x)
def sample(D, est, V, n, rng):
    """Random-walk Metropolis, flat priors on the log scale; every 4th step kept after a burn-in of 500."""
    C = np.linalg.cholesky(V) * 2.0 / np.sqrt(len(est)); x, lx = est.copy(), D.ll(est); out, acc = [], 0
    burn, thin = (50, 1) if A.quick else (500, 4)
    for t in range(burn + n * thin):
        y = x + C @ rng.normal(size=len(x)); ly = D.ll(y)
        if np.log(rng.random()) < ly - lx: x, lx, acc = y, ly, acc + 1
        if t >= burn and (t - burn) % thin == 0: out.append(x)
    return np.array(out), acc / (burn + n * thin)

# ================================================================== 5. roll the fleet forward
def simulate(D, p, rng, t0, t1, yr=1.0):
    """One future for every machine shipped before D.cut, failures in [t0, t1).
    yr scales mowing hours in the window. Returns claim counts [rev][kind] and fleet counts [rev][unsold, in coverage]."""
    ls, ks, lu, ku = D.rates(p); K = D.K; nK = len(K)
    # usage of known-sale machines
    u = D.u.copy(); U, g = D.grid_ll(p); w = np.exp(g - g.max(1, keepdims=True)) * PZ; cw = w.cumsum(1)
    pick = (cw < (rng.random(len(w)) * cw[:, -1])[:, None]).sum(1)
    zz = Z[pick] + (rng.random(len(w)) - .5) * (Z[1] - Z[0])
    gr = D.g_rows; u[gr] = np.exp(np.where(D.comm, p[0], p[1])[gr] + np.exp(np.where(D.comm, p[2], p[3])[gr]) * zz)
    # sale month, class and usage of the rest, given no paid claim so far
    Lc = D.cell_L(p); us, sds, rb, zc2 = [], [], [], []
    for c_, n_ in enumerate(D.cells.n.values):
        line = D.cells.LINE[c_]; pc = D.ccomm[line]
        T = np.stack([pc * Lc[0][c_] * PZ, (1 - pc) * Lc[1][c_] * PZ]) * D.cw[c_][None, :, None]
        cdf = T.ravel().cumsum(); s_ = np.searchsorted(cdf, rng.random(n_) * cdf[-1])
        cl, rest = np.divmod(s_, T[0].size); L_, z_ = np.divmod(rest, len(Z))
        zz = Z[z_] + (rng.random(n_) - .5) * (Z[1] - Z[0])
        us.append(np.exp(p[cl] + np.exp(p[2 + cl]) * zz)); k = D.cells.j[c_] + L_
        lo = np.where(L_ == 0, 10, 0); sds.append(mstart[k] + lo + (rng.random(n_) * (30 - lo)).astype(int))
        rb.append(np.full(n_, D.cB[c_]))
    us, sds, rb = map(np.concatenate, (us, sds, rb))
    U_ = np.r_[u, us]; sale = np.r_[K.sd.values, sds].astype(int); wx = np.r_[K.wx.values, sds + 1096].astype(int)
    B = np.r_[(K.REV == "B").values, rb]; n = len(U_)
    a, b = np.maximum(sale, t0), np.maximum(np.maximum(sale, t0), np.minimum(wx, t1))
    h0 = np.minimum(U_ * (S[a] - S[sale]), LIM_H); h1 = np.minimum(U_ * (S[a] - S[sale] + yr * (S[b] - S[a])), LIM_H)
    fleet = np.array([[(sel & (sale >= t0)).sum(), (sel & (sale < t0) & (wx > t0) & (h0 < LIM_H)).sum()] for sel in (~B, B)])
    # part ages (hours) and seal type for each side
    ss = np.r_[S[K.sd.values], S[sds]]
    st = D.state.reshape(2, nK, 3); out = np.zeros((2, 2))
    for side in (0, 1):
        as_ = U_ * (np.r_[st[side, :, 0], S[sds]] - ss); ap_ = U_ * (np.r_[st[side, :, 1], S[sds]] - ss)
        ty = np.r_[st[side, :, 2], rb.astype(float)].astype(int)
        as_, ap_ = np.minimum(as_, h0), np.minimum(ap_, h0); now = h0.copy(); live = np.where(h1 > h0)[0]
        while len(live):
            xs, xp = (now - as_)[live] / 1000, (now - ap_)[live] / 1000
            l = ls[ty[live]]
            ns = ((xs**ks * l + rng.exponential(size=len(live))) / l)**(1 / ks); nu = ((xp**ku * lu + rng.exponential(size=len(live))) / lu)**(1 / ku)
            ds, dp = (ns - xs) * 1000, (nu - xp) * 1000; unit = dp < ds; t = now[live] + np.minimum(ds, dp); hit = t < h1[live]
            live, unit, t = live[hit], unit[hit], t[hit]
            for r_ in (0, 1):
                for k_ in (0, 1): out[r_, k_] += ((B[live] == r_) & (unit == k_)).sum()
            now[live] = t; as_[live] = t; ap_[live[unit]] = t[unit]; ty[live] = 1
    return out, fleet

def run(D, draws, rng, t0, t1, sd_year):
    r_ = [simulate(D, p, rng, t0, t1, np.exp(sd_year * rng.normal())) for p in draws]
    return np.array([x[0] for x in r_]), np.array([x[1] for x in r_])           # draw x rev x kind, draw x rev x 2

HB = np.array([0, 50, 100, 200, 400, 600, 800, 1000, 1200.])
def fitted_vs_actual(D, p):
    """Expected paid claims under the fit (cumulative hazard over the exposure actually run) against the count.
    By part x meter-hour band, part x warranty year, and failures past 1,200 h inside 36 months."""
    ls, ks, lu, ku = D.rates(p); U, g = D.grid_ll(p); w = np.exp(g - g.max(1, keepdims=True)) * PZ; w /= w.sum(1, keepdims=True)
    lam = np.array([ls[0], ls[1], lu]); kk = np.array([ks, ks, ku]); H_ = lambda pt, h: lam[pt] * (h / 1000)**kk[pt]
    yS = [S[int(day(pd.Timestamp(f"{y}-03-01")))] for y in range(2022, D.cut.year + 1)]; nY = len(yS) - 1
    Eh, Oh, Ey, Oy = np.zeros((3, 8)), np.zeros((3, 8)), np.zeros((3, nY)), np.zeros((3, nY)); revB_unit = [0., 0]
    OB = np.array([1200, 1350, 1500, 1800, 2400, 1e5]); Eo = np.zeros((2, 5)); revB = (D.K.REV == "B").values
    for i, a, b, e, pt in zip(D.ri, D.xa, D.xb, D.ev, D.part):
        uu, ww = (D.u[i:i+1], np.ones(1)) if D.ku[i] else (U[D.g_pos[i]], w[D.g_pos[i]])
        s0 = D.s0[i]; a0 = uu * (a - s0); cap = np.minimum(uu * (b - s0), LIM_H); hi = np.maximum(cap - a0, 0)
        Eh[pt] += np.diff(np.stack([H_(pt, np.minimum(hi, x)) for x in HB]), axis=0) @ ww
        y = np.diff(np.stack([H_(pt, np.maximum(np.clip(uu * (x - s0), 0, cap) - a0, 0)) for x in yS]), axis=0) @ ww; Ey[pt] += y
        if pt == 2 and revB[i]: revB_unit[0] += y.sum(); revB_unit[1] += int(e)
        if e: Oh[pt, min(max(np.searchsorted(HB, hi @ ww) - 1, 0), 7)] += 1; Oy[pt, np.searchsorted(yS, b) - 1] += 1
    def over(uu, wt, sx, B):
        h = uu * sx
        for j in range(5):
            x = np.clip(h, OB[j], OB[j+1]); Eo[0, j] += (wt * 2 * (H_(int(B), x) - H_(int(B), OB[j]))).sum(); Eo[1, j] += (wt * 2 * (H_(2, x) - H_(2, OB[j]))).sum()
    for i in range(len(D.K)):
        uu, ww = (D.u[i:i+1], np.ones(1)) if D.ku[i] else (U[D.g_pos[i]], w[D.g_pos[i]]); over(uu, ww, D.s1[i] - D.s0[i], revB[i])
    Lc = D.cell_L(p); L = np.arange(41); k = D.cells.j.values[:, None] + L
    sday = np.minimum(np.where(L == 0, mstart[k] + 22, mstart[k] + 15), D.cd)
    for c in range(len(D.cells)):
        pc = D.ccomm[D.cells.LINE[c]]; T = np.stack([pc * Lc[0][c] * PZ, (1 - pc) * Lc[1][c] * PZ]) * D.cw[c][None, :, None]
        T *= 2 * D.cells.n[c] / T.sum(); B = int(D.cB[c])
        for cl in (0, 1):
            uu = np.exp(p[cl] + np.exp(p[2 + cl]) * Z); h = np.minimum(D.cdS[c][:, None] * uu, LIM_H)
            for pt in (B, 2):
                Eh[pt] += [(T[cl] * (H_(pt, np.minimum(h, y)) - H_(pt, np.minimum(h, x)))).sum() for x, y in zip(HB, HB[1:])]
                sg = [np.minimum(np.maximum(x - S[sday[c]], 0)[:, None] * uu, h) for x in yS]
                y = np.array([(T[cl] * (H_(pt, n_) - H_(pt, m_))).sum() for m_, n_ in zip(sg, sg[1:])]); Ey[pt] += y
                if pt == 2 and B: revB_unit[0] += y.sum()
            for l in np.where(D.cdS[c] > 0)[0]: over(uu, T[cl, l] / 2, D.cdS[c, l], B)
    return Eh, Oh, Ey, Oy, Eo, revB_unit

rng = np.random.default_rng(SEED)
D = Data(FY0); est, V, llmax = fit(D); say("fit", dict(zip(PN, est.round(3))))
Eh, Oh, Ey, Oy, Eo, revB_unit = fitted_vs_actual(D, est); say("fitted vs actual by year", Ey.sum(0).round(1), Oy.sum(0))
# year-to-year variation beyond Poisson (weather, hours mown): method of moments on the four season totals
eT, oT = Ey.sum(0), Oy.sum(0); Qy = ((oT - eT)**2 / eT).sum(); dfy = len(eT) - 1
SD_YEAR = float(np.sqrt(max(0, (Qy - dfy) / (eT.sum() - (eT**2).sum() / eT.sum())))); say("year sd", round(SD_YEAR, 3), "chi2", round(Qy, 2))
draws, acc = sample(D, est, V, NDRAW, rng); say("sampled, acceptance", round(acc, 2))
cnt, fleet = run(D, draws, rng, int(day(FY0)), int(day(FY1)), SD_YEAR); say("FY27 simulated")
COST = np.array([COST_S, COST_R]); usd = cnt * COST
def ci(x): return [float(np.mean(x)), q(x, .05), q(x, .95)]
sim_out, _ = run(D, draws[:: 1 if A.quick else 8], rng, int(day(FY1)), int(day(FY1)) + 1826, 0.0)   # failures after FY27, same machines
runoff = ci((sim_out * COST).sum((1, 2))); say("run-off after FY27", np.round(runoff))
cntA, flA, usdA = cnt.sum((1, 2)), fleet.mean(0), usd.sum((1, 2)); say("Q1", np.round(ci(cntA), 1), np.round(ci(usdA)))

# ================================================================== 6. the 1,800-hour limit
DX = 10.0; GX = np.arange(0, NEW_H + DX / 2, DX)                     # hours grid
def renewal(Lam):
    """expected number of failures by x for one side when each failed part is replaced new; Lam: draws x grid"""
    F = 1 - np.exp(-Lam); dF = np.diff(F, axis=1); m = np.zeros_like(F)
    for i in range(1, F.shape[1]):
        mid = (m[:, i-1::-1][:, :i] + m[:, i:0:-1][:, :i]) / 2        # m at x - y, y mid-cell
        m[:, i] = (F[:, i] + (dF[:, :i] * mid).sum(1)) / (1 - dF[:, 0] / 2)
    return m
def part_curves(P, after=None):
    """renewal curves per side: seal Rev A, seal Rev B, unit. `after`: growth exponent of the wear hazard past 1,200 h"""
    x = GX / 1000; ls, r, ks, lu, ku = [np.exp(P[:, j])[:, None] for j in (4, 6, 5, 7, 8)]; Lu = lu * x**ku
    if after is not None:
        c = LIM_H / 1000; hz = lu * ku * c**(ku - 1); Lu = np.where(x <= c, Lu, lu * c**ku + hz * c / (after + 1) * ((np.maximum(x, c) / c)**(after + 1) - 1))
    return renewal(ls * x**ks), renewal(ls * r * x**ks), renewal(Lu)
ZQ = ndtri((np.arange(400) + .5) / 400)                              # usage quantiles
def mean_at(P, curve, years, limit, comm, uf=1.0):
    """expected events per machine (two sides) after `years` full seasons under an hour limit"""
    tot = 0.
    for c, wt in ((0, comm), (1, 1 - comm)):
        if wt == 0: continue
        h = np.minimum(uf * years * np.exp(P[:, c:c+1] + np.exp(P[:, 2+c:3+c]) * ZQ), limit) / DX
        i = np.minimum(h.astype(int), len(GX) - 2); fr = h - i; a = np.arange(len(P))[:, None]
        tot = tot + wt * 2 * (curve[a, i] * (1 - fr) + curve[a, i+1] * fr).mean(1)
    return tot
ZC_COMM = D.ccomm["ZC"]; ZE_COMM = D.ccomm["ZE"]
cA, cB, cU = part_curves(draws)
def added(P, cs, cu, limit=NEW_H, comm=ZC_COMM, uf=1.0):
    s_ = mean_at(P, cs, 3, limit, comm, uf) - mean_at(P, cs, 3, LIM_H, comm, uf); u_ = mean_at(P, cu, 3, limit, comm, uf) - mean_at(P, cu, 3, LIM_H, comm, uf)
    return s_, u_, s_ * COST_S + u_ * COST_R
q2s, q2u, q2 = added(draws, cB, cU)
base_s, base_u = mean_at(draws, cB, 3, LIM_H, ZC_COMM), mean_at(draws, cU, 3, LIM_H, ZC_COMM)
say("Q2", np.round(ci(q2), 1))
reach = [ci(sum(wt * (np.exp(draws[:, c:c+1] + np.exp(draws[:, 2+c:3+c]) * ZQ) * 3 > h).mean(1) for c, wt in ((0, ZC_COMM), (1, 1 - ZC_COMM)))) for h in (LIM_H, NEW_H)]
limits = [(h, *ci(added(draws, cB, cU, h)[2])) for h in (1300., 1400., 1500., 1600., 1700., 1800.)]
# laboratory shape: Weibull with right censoring at 1,500 h (OH-LAB-0671)
lab_t = np.array([1500, 1227, 1474, 1092, 420, 1022, 1165, 657, 522, 1350, 1389, 1421, 824, 1500, 1500, 1500.]); lab_d = np.array([0, *[1]*12, 0, 0, 0])
flab = lambda p: -(lab_d * (p[0] - p[1] + (np.exp(p[0]) - 1) * (np.log(lab_t) - p[1]))).sum() + np.exp(np.exp(p[0]) * (np.log(lab_t) - p[1])).sum()
ol = minimize(flab, [.7, 7.]); se = np.sqrt(np.linalg.inv(num_hess(flab, ol.x, 1e-2))[0, 0]); lab = [float(np.exp(ol.x[0] + z * se)) for z in (0, -1.645, 1.645)]
def alt(after=None, comm=ZC_COMM, uf=1.0, sealA=False):
    P = draws[::4]; a, b, u_ = part_curves(P, after); return ci(added(P, a if sealA else b, u_, NEW_H, comm, uf)[2])
filed_u = np.histogram(clm[(clm.STATUS == "DENIED") & (clm.MONTHS <= 36) & (clm.REPAIR == "UNIT")].HOURS, [1200, 1350, 1500, 1800, 2400, 1e5])[0]
filed_s = np.histogram(clm[(clm.STATUS == "DENIED") & (clm.MONTHS <= 36) & (clm.REPAIR == "SEAL")].HOURS, [1200, 1350, 1500, 1800, 2400, 1e5])[0]
sens2 = [("Base case: wear keeps rising past 1,200 h on the fitted curve", *ci(q2)),
         ("Wear rate stops rising at 1,200 h (held flat to 1,800 h)", *alt(0.0)),
         ("Wear rate past 1,200 h rises in step with hours (shape 2.0, low end of lab interval)", *alt(lab[1] - 1)),
         ("Wear rate past 1,200 h rises at the high end of the lab interval (shape %.1f)" % lab[2], *alt(lab[2] - 1)),
         ("Machines run 10% fewer hours than the survey says", *alt(uf=.9)), ("Machines run 10% more hours than the survey says", *alt(uf=1.1)),
         ("Every ZC buyer is commercial", *alt(comm=1.0)), ("Rev B seal no better than Rev A", *alt(sealA=True))]

# ================================================================== Q3: Rev B against Rev A at the same age
mixZC = float((M.LINE[(M.SHIP_DT >= "2025-03-01")] == "ZC").mean())
q3 = []
for nm, f in (("ZC", lambda cv, y: mean_at(draws, cv, y, LIM_H, ZC_COMM)), ("ZE", lambda cv, y: mean_at(draws, cv, y, LIM_H, ZE_COMM)),
              ("ZC and ZE, FY26 shipment mix", lambda cv, y: mixZC * mean_at(draws, cv, y, LIM_H, ZC_COMM) + (1 - mixZC) * mean_at(draws, cv, y, LIM_H, ZE_COMM))):
    cum = {y: (f(cA, y), f(cB, y), f(cU, y)) for y in (1, 2, 3)}; cum[0] = (0., 0., 0.)
    for lab_, hi, lo in (("Season 1", 1, 0), ("Season 2", 2, 1), ("Season 3", 3, 2), ("Full term, 36 months / 1,200 h", 3, 0)):
        a, b, u_ = [cum[hi][j] - cum[lo][j] for j in range(3)]
        q3.append((nm, lab_, a.mean() * 100, b.mean() * 100, u_.mean() * 100, *[(a + u_).mean() * 100, (b + u_).mean() * 100],
                   *ci((b + u_) / (a + u_)), *ci((b * COST_S + u_ * COST_R) / (a * COST_S + u_ * COST_R))))
Q3 = pd.DataFrame(q3, columns=["Line", "Period", "SealA", "SealB", "Unit", "TotA", "TotB", "Rc", "RcLo", "RcHi", "Rd", "RdLo", "RdHi"])
n_ship = {r: int((M.REV == r).sum()) for r in "AB"}; n36 = int(((M.REV == "A") & (M.SHIP_DT >= "2023-03-01")).sum())
# Ostrander's table, rebuilt and split by repair
ost = []
for y in range(2022, 2026):
    for r in "AB":
        g = M[(M.SALE_DT >= f"{y}-01-01") & (M.SALE_DT <= f"{y}-06-30") & (M.REV == r)]
        x = paid[paid.SERIAL.isin(g.SERIAL) & (paid.FAIL_DT <= f"{y}-12-31")]
        if len(g): ost.append((y, r, len(g), len(x), int((x.REPAIR == "SEAL").sum()), int((x.REPAIR == "UNIT").sum()), int(g.BY_CLAIM.sum())))
OST = pd.DataFrame(ost, columns=["Retail year", "Rev", "Machines", "Paid", "Seal", "Unit", "RegisteredByClaim"])

# ================================================================== 7. back-test on FY26
BT0 = pd.Timestamp("2025-03-01"); Db = Data(BT0); estb, Vb, _ = fit(Db)
db_, _ = sample(Db, estb, Vb, max(100, NDRAW // 4), rng); cb, _ = run(Db, db_, rng, int(day(BT0)), int(day(FY0)), SD_YEAR)
s25 = set(M.SERIAL[M.SHIP_DT < BT0]); act = paid[(paid.FAIL_DT >= BT0) & paid.SERIAL.isin(s25)]
actT = np.array([[((act.REV == r) & (act.REPAIR == k)).sum() for k in ("SEAL", "UNIT")] for r in "AB"])
say("back-test FY26 predicted", np.round(ci(cb.sum((1, 2))), 1), "actual", len(act))

# reg. vs unregistered claim rate, as a check that registration does not select
o = M[M.SHIP_DT < "2024-07-01"].copy(); o["np"] = o.SERIAL.map(paid.groupby("SERIAL").size()).fillna(0)
regchk = [(nm, int(len(g)), int(g.np.sum()), g.np.sum() / len(g)) for nm, g in (("Registered by the owner or dealer at sale", o[o.SELF]), ("Not registered, or registered only by a claim", o[~o.SELF]),
          ("All machines", o), ("Registered machines as the file shows them (claim registrations mixed in)", o[o.REG_DT.notna()]))]

# ================================================================== 8. workbook
from openpyxl import Workbook
from openpyxl.styles import Font as XFont, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
def Font(**k): return XFont(name="Calibri", size=k.pop("size", 11), **k)
wb = Workbook(); HF, HB_ = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3A4D"); KEY = PatternFill("solid", fgColor="E8F0E4")
thin = Side(style="thin", color="C8C8C8"); BR = Border(bottom=thin)
I0, I1, I2, I3, P0, P1, US, US2 = "#,##0", "#,##0.0", "#,##0.00", "0.000", "0%", "0.0%", '"$"#,##0', '"$"#,##0.00'
class Sheet:
    def __init__(s, name, title, note=None, widths=()):
        s.w = wb.create_sheet(name); s.r = 1; s.w["A1"] = title; s.w["A1"].font = Font(bold=True, size=14); s.r = 2
        s.widths = widths; s.w.sheet_view.showGridLines = False
        for j, x in enumerate(widths): s.w.column_dimensions[CL(j + 1)].width = x
        if note: s.text(note)
        s.r += 1
        s.w.page_setup.orientation = "landscape"; s.w.page_setup.fitToWidth = 1; s.w.page_setup.fitToHeight = 0; s.w.sheet_properties.pageSetUpPr.fitToPage = True
    def text(s, t, bold=False):
        n = max(len(s.widths), 1); tot = sum(s.widths) or 100; c = s.w.cell(s.r, 1, t); c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(bold=bold)
        if n > 1: s.w.merge_cells(start_row=s.r, start_column=1, end_row=s.r, end_column=n)
        s.w.row_dimensions[s.r].height = 15.5 * (1 + int(len(t) / (tot * 1.02))); s.r += 1
    def table(s, head, rows, fmt=(), caption=None, key=()):
        if caption: s.text(caption, True)
        for j, h in enumerate(head):
            c = s.w.cell(s.r, j + 1, h); c.font, c.fill = HF, HB_; c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j == 0 else "center")
        s.w.row_dimensions[s.r].height = 15.5 * max(1 + int(len(str(h)) / max(s.widths[j] - 2, 1)) for j, h in enumerate(head)) + 3
        s.r += 1; first = s.r
        for i, row in enumerate(rows):
            hgt = 1
            for j, x in enumerate(row):
                x = x.item() if hasattr(x, "item") else x; c = s.w.cell(s.r, j + 1, x); c.border = BR; c.font = Font()
                f = fmt[j] if j < len(fmt) else None; f = f[i] if isinstance(f, (list, tuple)) else f
                if f: c.number_format = f
                text = isinstance(x, str) and not x.startswith("=")
                c.alignment = Alignment(wrap_text=text, vertical="top", horizontal="left" if text else "right", indent=int(text and j > 0))
                if text: hgt = max(hgt, 1 + int(len(x) / (s.widths[j] * 1.12)))
                if i in key: c.fill = KEY; c.font = Font(bold=True)
            s.w.row_dimensions[s.r].height = 15.5 * hgt; s.r += 1
        s.r += 1; return first
wb.remove(wb.active)
COV_TXT = "Failures March 1, 2026 to February 28, 2027, machines shipped through February 28, 2026."
def row3(x): return [float(np.mean(x)), q(x, .05), q(x, .95)]

# ---- Answers
s = Sheet("Answers", "Answers", "Every number in the memo is on this sheet or on the sheet named beside it. Estimates are means; low and high are the 5th and 95th percentiles. "
          "Counts are kept unrounded here; the memo rounds them.", (58, 14, 14, 14, 46))
rw = []
for nm, i in (("Rev A", [0]), ("Rev B", [1]), ("Total", [0, 1])):
    rw.append((f"Claims paid, {nm}", *row3(cnt[:, i].sum((1, 2))), "Q1 Claims and dollars"))
for nm, i in (("Rev A", [0]), ("Rev B", [1]), ("Total", [0, 1])):
    rw.append((f"Dollars paid, {nm}", *row3(usd[:, i].sum((1, 2))), "Q1 Claims and dollars"))
s.table(["1. " + COV_TXT, "Estimate", "Low", "High", "Detail on sheet"], rw, (None, [I0]*3 + [US]*3, [I0]*3 + [US]*3, [I0]*3 + [US]*3), key=(2, 5))
fl = sens2[1]
s.table(["2. ZC, Rev B, sold new: 1,200 h to 1,800 h, 36 months held", "Estimate", "Low", "High", "Detail on sheet"],
        [("Added transaxle warranty cost per machine, expected", *ci(q2), "Q2 1,800 hours"), ("Price increase proposed", 60, None, None, "FY27_transaxle_accrual_DRAFT2.xlsx"),
         ("Probability that the expected cost is above $60", float((q2 > 60).mean()), None, None, "Share of draws"),
         ("Added cost if pump wear stopped rising at 1,200 h", *fl[1:], "Q2 1,800 hours, sensitivity"),
         ("Added cost of a 1,500 h limit instead", *[x for x in limits if x[0] == 1500.][0][1:], "Q2 1,800 hours, other limits")],
        (None, [US2, US2, P1, US2, US2], US2, US2), key=(0,))
ft = Q3[(Q3.Line.str.startswith("ZC and")) & Q3.Period.str.startswith("Full")].iloc[0]; s1 = Q3[(Q3.Line.str.startswith("ZC and")) & (Q3.Period == "Season 1")].iloc[0]
rho = np.exp(draws[:, 6])
s.table(["3. Rev B as a share of Rev A (answer: no, not 28%)", "Estimate", "Low", "High", "Detail on sheet"],
        [("Seal claims: Rev B rate as share of Rev A, per hour run", *ci(rho), "Failure rates"), ("Transaxle replacements: Rev B rate as share of Rev A, per hour run", 1.0, None, None, "Same rotating group; assumed equal, see Q3 Rev B against Rev A"),
         ("All claims, first season in service", s1.Rc, s1.RcLo, s1.RcHi, "Q3 Rev B against Rev A"), ("All claims, full warranty term", ft.Rc, ft.RcLo, ft.RcHi, "Q3 Rev B against Rev A"), ("Dollars, full warranty term", ft.Rd, ft.RdLo, ft.RdHi, "Q3 Rev B against Rev A")],
        (None, P0, P0, P0))

# ---- Q1
s = Sheet("Q1 Claims and dollars", "Question 1. Transaxle claims and dollars, FY27", COV_TXT + " Failure-date basis. No supplier recovery, no discounting. Intervals are for what will actually be paid: "
          "they carry estimation error, year-to-year variation in hours mown, and chance. Intervals do not add.", (30, 16, 12, 12, 14, 14, 14, 14))
r0 = s.table(["Rates from WB-26-03 section 5", "Parts", "Fluid and filter", "Freight", "Flat-rate hours", "Labor per hour", "Cost per claim"],
        [("Seal kit, one side", PARTS_S, FLUID, 0, HRS_S, LABOR, None), ("Transaxle, one side", PARTS_R, FLUID, FREIGHT, HRS_R, LABOR, None)], (None, US2, US2, US2, I1, US2, US2))
for i in (0, 1): s.w.cell(r0 + i, 7, f"=B{r0+i}+C{r0+i}+D{r0+i}+E{r0+i}*F{r0+i}").number_format = US2
hd = ["", "Claims, estimate", "Low", "High", "Dollars, estimate", "Low", "High", "Average per claim"]; rr = s.r + 1; rows = []
for ir, rv in enumerate("AB"):
    for ik, kd in enumerate(("seal kits", "transaxles")): rows.append((f"Rev {rv}, {kd}", *row3(cnt[:, ir, ik]), f"=B{s.r+1+len(rows)}*$G${r0+ik}", *row3(usd[:, ir, ik])[1:], f"=E{s.r+1+len(rows)}/B{s.r+1+len(rows)}"))
b = s.r + 1
for nm, i, f in (("Rev A", [0], (b, b+1)), ("Rev B", [1], (b+2, b+3)), ("Total", [0, 1], (b+4, b+5))):
    x = row3(cnt[:, i].sum((1, 2))); y = row3(usd[:, i].sum((1, 2))); z = b + len(rows)
    rows.append((nm, f"=B{f[0]}+B{f[1]}", *x[1:], f"=E{f[0]}+E{f[1]}", *y[1:], f"=E{z}/B{z}"))
s.table(hd, rows, (None, I1, I0, I0, US, US, US, US), key=(4, 5, 6))
f_ = fleet.mean(0)
s.table(["Fleet on March 1, 2026", "Shipped", "Still unsold (est.)", "In coverage (est.)", "Coverage ended (est.)"],
        [(f"Rev {r}", n_ship[r], f_[i, 0], f_[i, 1], n_ship[r] - f_[i].sum()) for i, r in enumerate("AB")], (None, I0, I0, I0, I0),
        caption="Where the machines stand. Unsold machines enter coverage when sold and are in the forecast.")
s.table(["Dollars", "Estimate", "Low", "High"], [("Failures after February 28, 2027", *runoff)], (None, US, US, US),
        caption="Not asked for, and not in the figures above: later failures on these same machines, to the end of their warranties, at the same rates.")
fac = oT[-1] / eT[-1]; kf = np.array([(Oy[0, -1] + Oy[1, -1]) / (Ey[0, -1] + Ey[1, -1]), Oy[2, -1] / Ey[2, -1]]); lowc = cnt.mean(0) * kf
s.table(["", "Claims", "Dollars"], [("Base case", cnt.mean(0).sum(), usd.mean(0).sum()), ("If FY27 falls short of the fitted rates as FY26 did", lowc.sum(), (lowc * COST).sum())], (None, I0, US),
        caption="How far the answer moves if last year's shortfall repeats (seals x %.2f, transaxles x %.2f; see Checks)" % tuple(kf))

# ---- bridge
l12 = paid[(paid.ENTRY_DT >= "2025-03-01")]; nS, nU = int((l12.REPAIR == "SEAL").sum()), int((l12.REPAIR == "UNIT").sum()); jr = 189 / 5027; jA, jB = jr * 3185, jr * .28 * 2955
assert (l12.REV == "A").sum() == 189 and len(l12) == 203 and abs(l12.PAID_AMT.mean() - 846.32) < .01
avg_old, avg_new = float(l12.PAID_AMT.mean()), (nS * COST_S + nU * COST_R) / (nS + nU); mA, mB = cnt[:, 0].mean(0), cnt[:, 1].mean(0)
s = Sheet("Q1 Bridge from draft", "From Juan's $127,671 to this estimate", "His counts reproduce from the files. Each step below changes one thing.", (66, 14, 14, 16, 16))
rr = s.r + 1
s.table(["Step", "Claims", "Average per claim", "Dollars", "Change"], [
    ("Draft 2 as written", jA + jB, avg_old, f"=B{rr}*C{rr}", None),
    (f"Rates effective March 1, 2026, on his claim mix ({nS} seal kits, {nU} transaxles)", jA + jB, avg_new, f"=B{rr+1}*C{rr+1}", f"=D{rr+1}-D{rr}"),
    ("Rev A: claims counted from machines and hours, not last year's average", mA.sum() + jB, (mA @ COST + jB * avg_new) / (mA.sum() + jB), f"=B{rr+2}*C{rr+2}", f"=D{rr+2}-D{rr+1}"),
    ("Rev B: seals at the reduced rate, transaxles at the Rev A rate", mA.sum() + mB.sum(), (mA + mB) @ COST / (mA.sum() + mB.sum()), f"=B{rr+3}*C{rr+3}", f"=D{rr+3}-D{rr+2}")],
    (None, I1, US2, US, US), key=(3,))
s.table(["By revision", "Draft claims", "This estimate", "Draft dollars", "This estimate, dollars"], [("Rev A", jA, mA.sum(), jA * avg_old, mA @ COST), ("Rev B", jB, mB.sum(), jB * avg_old, mB @ COST)], (None, I1, I1, US, US))
s.table(["Draft line", "Draft", "Recount", "Source"], [("Rev A paid claims, entry date Mar 2025 to Feb 2026", 189, int((l12.REV == "A").sum()), "Claim file"), ("Rev A machines shipped Mar 2022 to Feb 2025", 5027, int(((M.REV == "A") & (M.SHIP_DT >= "2022-03-01") & (M.SHIP_DT < "2025-03-01")).sum()), "Shipments"),
    ("Rev A machines shipped Mar 2023 to Feb 2026", 3185, n36, "Shipments"), ("Rev B machines shipped to Feb 2026", 2955, n_ship["B"], "Shipments"), ("Average paid per claim, last 12 months", 846.32, avg_old, "Claim file")], (None, [I0]*4 + [US2], [I0]*4 + [US2]))

# ---- Q2
s = Sheet("Q2 1,800 hours", "Question 2. ZC machine, Rev B, sold new: 1,200 h against 1,800 h", "Expected cost per machine sold, at the March 1, 2026 rates, 36 months held. %.1f%% of ZC buyers are commercial. Intervals are for the expected cost, not for one machine." % (100 * ZC_COMM), (72, 14, 14, 14, 14))
bs, bu, as_, au = [100 * x.mean() for x in (base_s, base_u, q2s, q2u)]; rr = s.r + 1
s.table(["Claims per 100 machines", "At 1,200 h", "Added by 1,800 h", "Cost per claim", "Added cost per machine"],
        [("Seal kits", bs, as_, COST_S, f"=C{rr}*D{rr}/100"), ("Transaxles", bu, au, COST_R, f"=C{rr+1}*D{rr+1}/100"), ("Total", f"=B{rr}+B{rr+1}", f"=C{rr}+C{rr+1}", None, f"=E{rr}+E{rr+1}")], (None, I2, I2, US2, US2), key=(2,))
s.table(["", "Estimate", "Low", "High"], [("Added cost per machine", *ci(q2)), ("Warranty cost per machine at 1,200 h, for reference", *ci(base_s * COST_S + base_u * COST_R)), ("Share of ZC machines that pass 1,200 h inside 36 months", *reach[0]), ("Share that pass 1,800 h inside 36 months", *reach[1])],
        (None, [US2, US2, P0, P0], [US2, US2, P0, P0], [US2, US2, P0, P0]), key=(0,))
s.table(["Other hour limits, 36 months held: added cost over 1,200 h", "Estimate", "Low", "High"], [(f"{h:,.0f} h", a, b_, c) for h, a, b_, c in limits], (None, US2, US2, US2))
s.table(["Sensitivity: added cost of 1,800 h", "Estimate", "Low", "High"], sens2, (None, US2, US2, US2), key=(0,))
bnd = ["1,200 to 1,350 h", "1,350 to 1,500 h", "1,500 to 1,800 h", "1,800 to 2,400 h", "over 2,400 h"]; rr = s.r + 2
s.table(["Transaxle failures past 1,200 h, inside 36 months, to the pull date", "Expected on the fitted curve", "Claims filed and denied", "Share filed"],
        [(b_, Eo[1, j], int(filed_u[j]), f"=C{rr+j}/B{rr+j}") for j, b_ in enumerate(bnd)] + [("All", f"=SUM(B{rr}:B{rr+4})", f"=SUM(C{rr}:C{rr+4})", f"=C{rr+5}/B{rr+5}")], (None, I1, I0, P0), key=(5,),
        caption="Why denied claims undercount. Dealers need not file once the owner is told the machine is out of coverage (WB-26-03 section 4). The filed share is steady to 2,400 h, which supports the curve past 1,200 h.")
dz = clm[(clm.STATUS == "DENIED") & (clm.REASON == "OVER HOURS") & (clm.LINE == "ZC") & (clm.ENTRY_DT >= "2025-03-01")]; nship_zc = int(((M.LINE == "ZC") & (M.SHIP_DT >= "2025-03-01")).sum())
s.table(["Juan's $44: what the 32 denied claims are", "Count"], [("ZC claims denied over hours, last 12 months", len(dz)), ("  of these, seal kits (priced in the draft as transaxles)", int((dz.REPAIR == "SEAL").sum())), ("  of these, already past 1,800 h (would still be denied)", int((dz.HOURS > 1800).sum())), ("  of these, at 1,800 h or less", int((dz.HOURS <= 1800).sum())), ("ZC machines shipped, last 12 months", nship_zc)], (None, I0))

# ---- Q3
s = Sheet("Q3 Rev B against Rev A", "Question 3. Rev B against Rev A at the same age", "Expected claims per 100 machines sold new, 1,200 h / 36 months. A season is one full mowing year from sale.", (30, 30, 9, 9, 12, 9, 9, 10, 9, 9, 10, 9, 9))
s.table(["Line", "Period", "Seal, Rev A", "Seal, Rev B", "Transaxle, either", "All, Rev A", "All, Rev B", "B as % of A, claims", "Low", "High", "B as % of A, dollars", "Low", "High"], Q3.values.tolist(), (None, None, I2, I2, I2, I2, I2, P0, P0, P0, P0, P0, P0), key=(3, 7, 11))
s.table(["Evidence on pump and motor wear", "Finding"], [("ECN-2214 section 2", "Seal only. No change to pump, motor, cylinder block, pistons, swashplate or charge pump."), ("OH-LAB-0671", "16 units, 12 reached end point. No difference seen between Rev A and Rev B."),
         ("Field, Rev B transaxles replaced", f"{revB_unit[1]} paid; {revB_unit[0]:.1f} expected on the Rev A curve.")], (None, None))
for r_ in range(s.r - 4, s.r - 1): s.w.merge_cells(start_row=r_, start_column=2, end_row=r_, end_column=13)
O_ = []
for (nm, g) in (("Rev A, retail Jan to Jun 2022 to 2024", OST[(OST.Rev == "A") & (OST["Retail year"] < 2025)]), ("Rev A, retail Jan to Jun 2025 (not in the letter)", OST[(OST.Rev == "A") & (OST["Retail year"] == 2025)]), ("Rev B, retail Jan to Jun 2025", OST[OST.Rev == "B"])):
    x = g[["Machines", "Paid", "Seal", "Unit"]].sum(); O_.append((nm, "Paid claims to December 31 of the sale year", x.Machines, x.Paid, 100 * x.Paid / x.Machines, x.Seal, x.Unit, 100 * x.Seal / x.Machines, 100 * x.Unit / x.Machines))
s.table(["Ostrander's table, rebuilt", "Basis", "Machines", "Paid claims", "Per 100", "Seal", "Trans-axle", "Seal per 100", "Transaxle per 100"], O_, (None, None, I0, I0, I2, I0, I0, I2, I2))

# ---- rates
s = Sheet("Failure rates", "Failure rates by meter hours", "Paid claims against the number the fitted curves give for the exposure actually run, all machines, failures through the pull. Rates are per 100 transaxles per 1,000 h. Past 1,200 h the curve is extrapolated.", (34, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12))
lbl = [f"{int(a)} to {int(b_)} h" for a, b_ in zip(HB, HB[1:])]
s.table(["Hours since the part was new"] + lbl + ["Total"], [r_ for pt, nm in enumerate(("Seal, Rev A", "Seal, Rev B", "Transaxle, both")) for r_ in ((nm + ": paid", *Oh[pt], Oh[pt].sum()), (nm + ": fitted", *Eh[pt], Eh[pt].sum()))], (None, *[[I0, I1] * 3] * 9))
hx = np.array([50, 100, 200, 400, 600, 800, 1000, 1200, 1500, 1800]) / 1000; P = np.exp(draws)
def hz(sc, k): return [100 * float(np.mean(sc * k * x**(k - 1))) for x in hx]
CURVE = [hz(P[:, 4], P[:, 5]), hz(P[:, 4] * P[:, 6], P[:, 5]), hz(P[:, 7], P[:, 8])]
pe = np.exp(est); cum = lambda j, h: [pe[4], pe[4] * pe[6], pe[7]][j] * (h / 1000)**[pe[5], pe[5], pe[8]][j]
BAND = np.array([[100 * Oh[j, i] / Eh[j, i] * (cum(j, HB[i+1]) - cum(j, HB[i])) / ((HB[i+1] - HB[i]) / 1000) for i in range(8)] for j in range(3)])
s.table(["Paid claims per 100 transaxles per 1,000 h"] + lbl, [(nm, *x) for nm, x in zip(("Seal, Rev A", "Seal, Rev B", "Transaxle, both"), BAND)], (None, *[I2] * 8))
s.table(["Fitted rate at hour"] + [f"{int(round(x*1000)):,}" for x in hx], [(nm, *c_) for nm, c_ in zip(("Seal, Rev A", "Seal, Rev B", "Transaxle, both"), CURVE)], (None, *[I2] * 10))
PL = [("Hours per year, commercial, median", P[:, 0]), ("Hours per year, residential, median", P[:, 1]), ("Spread of log hours, commercial", P[:, 2]), ("Spread of log hours, residential", P[:, 3]), ("Seal Rev A, cumulative failures per side at 1,000 h", P[:, 4]), ("Seal, Weibull shape", P[:, 5]),
      ("Seal, Rev B as share of Rev A", P[:, 6]), ("Transaxle, cumulative failures per side at 1,000 h", P[:, 7]), ("Transaxle, Weibull shape", P[:, 8])]
fm = [I0, I0] + [I3] * 7; s.w.column_dimensions["A"].width = 50
s.table(["Fitted parameters", "Estimate", "Low", "High"], [(n_, *ci(x)) for n_, x in PL] + [("Laboratory Weibull shape, OH-LAB-0671 (check only, not used in the fit)", *lab)], (None, fm + [I2], fm + [I2], fm + [I2]))

# ---- usage and sale dates
s = Sheet("Usage and sale dates", "Hours run and sale dates", "Usage comes from the winter survey and from meter hours on paid claims, in one fit.", (48, 14, 14, 14, 14))
g = RD[(RD.SRC == "S") & RD.SELF]
s.table(["Survey, machines registered at sale: hours per year", "Machines", "Median", "25th pct", "75th pct"], [(nm, len(x), x.u.median(), x.u.quantile(.25), x.u.quantile(.75)) for nm, x in (("Commercial", g[g.USE == "COMM"]), ("Residential", g[g.USE == "RES"]))], (None, I0, I0, I0, I0))
s.table(["Share of a year's hours by month", "Share"], [(m_, w_) for m_, w_ in zip(("March", "April", "May", "June", "July", "August", "September", "October", "November"), W)] + [("December to February (no failure on file in any year)", 0.0)], (None, P1))
out_ = svy.OUTCOME.value_counts(); s.table(["Survey call outcome", "Calls"], [(k.capitalize(), int(v_)) for k, v_ in out_.items()] + [("Reads of exactly 1 hour, not used", n_one)], (None, I0))
self2 = M[M.SELF]; lg = (self2.SALE_DT - self2.SHIP_DT).dt.days
s.table(["Registration and sale lag", "Value"], [("Machines shipped", len(M)), ("Registered", len(reg)), ("  of these, registered by the claim itself", int(M.BY_CLAIM.sum())), ("Not registered", int(M.REG_DT.isna().sum())), ("Share of ZC sales registered (fitted)", float(D.sale["pi"][1])), ("Share of ZE sales registered (fitted)", float(D.sale["pi"][0])), ("Days from shipment to sale, median (registered)", float(lg.median())), ("Days from shipment to sale, 95th percentile", float(lg.quantile(.95)))], (None, [I0]*4 + [P0, P0, I0, I0]))
s.table(["Shipped through June 2024: paid claims per machine", "Machines", "Paid claims", "Per 100"], [(a, b_, c, 100 * d) for a, b_, c, d in regchk], (None, I0, I0, I1),
        caption="Unregistered machines fail at the same rate as registered ones. A rate taken over the registration file alone is about half again too high, because claims create registrations.")

# ---- checks
s = Sheet("Checks", "Checks on the model", None, (44, 14, 14, 14, 14, 14))
yl = [f"FY{y}" for y in range(23, 27)]; tot = lambda Mx: list(Mx.sum(0)) + [Mx.sum()]
s.table(["Paid claims by failure year (March to February)"] + yl + ["All"], [("Seals, paid", *tot(Oy[:2])), ("Seals, fitted", *tot(Ey[:2])), ("Transaxles, paid", *tot(Oy[2:])), ("Transaxles, fitted", *tot(Ey[2:])), ("All, paid", *tot(Oy)), ("All, fitted", *tot(Ey))], (None, *[[I0, I1] * 3] * 5),
        caption="Fitted against actual")
s.text("Year-to-year variation beyond chance: standard deviation %.1f%% on hours mown, from the four totals above (chi-square %.2f on 3 df). It is in the FY27 interval. Four years is thin evidence for it." % (100 * SD_YEAR, Qy)); s.r += 1
s.table(["Same method, data cut at March 1, 2025", "Predicted", "Low", "High", "Actual"], [(f"Rev {r}, {k}", *row3(cb[:, i, j]), actT[i, j]) for i, r in enumerate("AB") for j, k in enumerate(("seal kits", "transaxles"))] + [("Total", *row3(cb.sum((1, 2))), actT.sum())], (None, I0, I0, I0, I0), key=(4,),
        caption="Back-test: FY26 claims on machines shipped through February 2025. The winter 2025-26 survey and the monthly hour shares were not available then and are used here.")
s.table(["Sampler", "Value"], [("Draws kept", len(draws)), ("Acceptance rate", acc), ("Seed", SEED)], (None, [I0, I2, "0"]))

# ---- assumptions and data log
s = Sheet("Assumptions and data", "Assumptions and data handling", None, (6, 120))
ASSUME = ["Rev by serial: Rev B from T420801, except T421213 to T421372, which were built with Rev A (ECN-2214, D-24-118). %d machines in that block." % n_dev_block,
 "A seal fitted at a warranty repair on or after September 30, 2024 is Rev B, on either machine revision. A repaired or replaced part starts again at zero hours. The machine warranty does not restart.",
 "Failures depend on meter hours since the part was new. Commercial and residential owners differ only in hours run. The claim data support this.",
 "Pump and motor wear is the same for Rev A and Rev B. The Rev B seal is no worse than the Rev A seal.",
 "Each machine keeps its own hours per year, with the same monthly pattern. An average season is assumed for FY27, with the year-to-year variation on the Checks sheet.",
 "Unregistered machines sell after shipment on the same pattern as registered ones, and their owners run the same hours.",
 "Code 399 is a seal kit or a transaxle according to the amount paid. %d paid claims." % int((paid.CAUSE == "399").sum()),
 "Claims are costed at the bulletin schedule. Amounts paid in 2025 ran about $4 a claim over the modal schedule amount, less than 1%. Not added.",
 "Claims for failures before March 1, 2026 are treated as complete: no failure is on file after November 25, 2025, and dealers have 60 days to file.",
 "Machines shipped before October 1, 2021 are not in the files. A few sold very late could still be in coverage in FY27. Not counted.",
 "1,800 hours: failures past 1,200 h follow the fitted wear curve, owners then file as they do inside coverage, and buyers do not change. Rates stay at the March 2026 level.",
 "1,800 hours: applies to new ZC sales only. Nothing here costs an extension to machines already sold."]
s.table(["No.", "Assumption"], [(i + 1, x) for i, x in enumerate(ASSUME)], ("0", None))
LOG = [f"{len(ship):,} shipments, no duplicate serials. {len(reg):,} registrations, all matched to a shipment.", f"{len(clm_all)} claim lines: {int((clm_all.STATUS=='VOID').sum())} void lines dropped, {len(paid)} paid, {int((clm.STATUS=='DENIED').sum())} denied.",
 f"{int(clm_all.HOURS.isna().sum())} claims have no meter hours. All are paid. Their hours are averaged over the usage distribution.", f"{int(M.BY_CLAIM.sum())} registrations carry the entry date of the machine's first claim. They are treated as made by the claim (WB-26-03 section 3).",
 f"{n_one} survey reads of exactly 1 hour on machines months old are not used.", "No paid claim is over 1,200 h or 36 months."]
s.table(["No.", "Data handling"], [(i + 1, x) for i, x in enumerate(LOG)], ("0", None))

os.makedirs(A.out, exist_ok=True); fn = os.path.join(A.out, "transaxle_warranty_tables.xlsx")
wb.properties.creator = ""; wb.save(fn)
# store calculated values for viewers that do not recalculate (optional; Excel does this on opening)
import shutil, subprocess, tempfile
if shutil.which("soffice"):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", td, fn], capture_output=True)
        o_ = os.path.join(td, os.path.basename(fn))
        if os.path.exists(o_): shutil.copy(o_, fn)
say("wrote", fn)
print("\nQ1 claims", np.round(ci(cntA), 1), " dollars", np.round(ci(usdA)), "\nQ2 added cost per machine", np.round(ci(q2), 2), "\nQ3 Rev B / Rev A, full term: claims %.2f dollars %.2f" % (ft.Rc, ft.Rd))
