"""
Price model for the seasonal line work.

One price index per grain (1.00 = October 16, 2026 settlement), moved daily.
  - The size of the daily moves is taken from the October 16 option settlements (what the market charges
    for protection), not from the last three years, which were quiet.
  - Volatility itself moves about, and tends to rise when prices rise. That gives the fat upper tail that the
    October 16 call prices show.
  - The link between grains is the correlation of daily moves in futures_nearby_history.csv.
Futures carry no expected drift.
"""
import numpy as np, pandas as pd
from scipy.stats import norm
from scipy.optimize import brentq, least_squares

ASOF = pd.Timestamp("2026-10-16")
END = pd.Timestamp("2027-08-31")
HOLIDAYS = pd.to_datetime(["2026-11-26", "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26",
                           "2027-05-31", "2027-06-18", "2027-07-05"])
DISC = 0.036                      # rate at which Oct 16 put and call settlements agree; also used as Term SOFR
PRE = {"W": "KE", "C": "ZC", "S": "ZS"}
# old-crop/nearby chain used for the index, and the separate new-crop month where it behaves differently
CHAIN = {"W": ["KEZ26", "KEH27", "KEK27", "KEN27"], "C": ["ZCZ26", "ZCH27", "ZCK27", "ZCN27"],
         "S": ["ZSF27", "ZSH27", "ZSK27", "ZSN27"]}
NEWCROP = {"C": "ZCZ27", "S": "ZSX27"}       # new-crop wheat is KEN27, already on the wheat chain
DT = 1 / 252


def days(end=END):
    d = pd.bdate_range(ASOF, end)
    return d[~d.isin(HOLIDAYS)]


def b76(F, K, T, v, r, cp):
    d1 = (np.log(F / K) + .5 * v * v * T) / (v * T ** .5)
    d2 = d1 - v * T ** .5
    return np.exp(-r * T) * cp * (F * norm.cdf(cp * d1) - K * norm.cdf(cp * d2))


def implied_vol(px, F, K, T, r, cp):
    try:
        return brentq(lambda v: b76(F, K, T, v, r, cp) - px, .02, 3)
    except ValueError:
        return np.nan


def load_market(folder):
    s = pd.read_csv(folder + "settlements_20261016.csv")
    fut = s[s.type == "FUT"].set_index("contract").settle_cents
    o = s[s.type != "FUT"].copy()
    o["F"] = o.contract.map(fut)
    o["exp"] = pd.to_datetime(o.option_expiration)
    o["T"] = (o.exp - ASOF).dt.days / 365
    o["m"] = np.log(o.strike_cents / o.F)
    o = o[((o.type == "CALL") & (o.m >= 0)) | ((o.type == "PUT") & (o.m < 0))].copy()   # out-of-the-money side only
    o["iv"] = [implied_vol(p, F, K, T, DISC, 1 if t == "CALL" else -1)
               for p, F, K, T, t in zip(o.settle_cents, o.F, o.strike_cents, o["T"], o.type)]
    return fut, o


def history(folder):
    h = pd.read_csv(folder + "futures_nearby_history.csv", parse_dates=["date"]).set_index("date")
    r = np.log(h).diff().dropna()
    r.columns = ["W", "C", "S"]
    return r


def grain_path(W, Z, sched, kappa, eta, rho, scale=1.0):
    """Daily index for one grain. W, Z: (days, paths) standard normals. sched: base annual vol by day.
    Vol multiplier is exp(y), y mean-reverting; rho links price and vol shocks."""
    n, N = W.shape
    x = np.zeros((n + 1, N), np.float32); sig = np.empty((n + 1, N), np.float32)
    y = np.zeros(N); sd = np.sqrt(DT)
    for t in range(n):
        v = sched[t] * np.exp(y)
        sig[t] = v
        v = v * scale
        x[t + 1] = x[t] - .5 * v * v * DT + v * sd * W[t]
        y += -kappa * y * DT + eta * sd * (rho * W[t] + np.sqrt(1 - rho ** 2) * Z[t])
    sig[n] = sched[n - 1] * np.exp(y)
    return x, sig


def schedule(buckets, idx, n):
    out = np.empty(n); a = 0
    for v, b in zip(buckets, idx):
        out[a:b] = v; a = b
    out[a:] = buckets[-1]
    return out


def calibrate(folder, N=30000, seed=11, verbose=True):
    """Fit, grain by grain, the base vol in each period between expiries and three smile parameters."""
    fut, o = load_market(folder)
    rng = np.random.default_rng(seed)
    allday = days(pd.Timestamp("2027-11-26"))
    res, fit = {}, []
    for g in "WCS":
        n = len(allday) - 1
        ex = [np.searchsorted(allday, o[o.contract == c].exp.iloc[0], side="right") - 1 for c in CHAIN[g]]
        m = ex[-1]
        w = rng.standard_normal((n, N // 2)); z = rng.standard_normal((n, N // 2))
        W = np.hstack([w, -w]); Z = np.hstack([z, -z])
        tgt = []
        for c, e in zip(CHAIN[g], ex):
            q = o[o.contract == c]; lo, hi = np.log(.8), np.log(1.75)
            sdv = q.iloc[(q.m.abs()).argmin()].iv * q["T"].iloc[0] ** .5
            ms = np.array([-1.0, -.5, 0, .5, 1.0, 1.5, 2.0]) * sdv
            qs = q.sort_values("m"); ms = ms[(ms > qs.m.min()) & (ms < qs.m.max())]
            tgt.append((c, e, q["T"].iloc[0], ms, np.interp(ms, qs.m, qs.iv)))

        def model_iv(x_e, T, ms):
            S = np.exp(x_e.astype(float)); S /= S.mean(); out = []
            for mm in ms:
                K = np.exp(mm); cp = 1 if mm >= 0 else -1
                p = np.maximum(cp * (S - K), 0).mean() * np.exp(-DISC * T)
                out.append(implied_vol(p, 1, K, T, DISC, cp))
            return np.nan_to_num(np.array(out), nan=1.0)

        def resid(p):
            x, _ = grain_path(W[:m], Z[:m], schedule(np.exp(p[:4]), ex, m), np.exp(p[4]), np.exp(p[5]), np.tanh(p[6]))
            r = [(model_iv(x[e], T, ms) - iv) for c, e, T, ms, iv in tgt]
            return np.concatenate(r) * 100
        atm = [iv[np.argmin(abs(ms))] for _, _, _, ms, iv in tgt]
        p0 = np.r_[np.log(np.array(atm) * .97), np.log(2.0), np.log(1.2), np.arctanh(.5)]
        s = least_squares(resid, p0, diff_step=.02, max_nfev=12)
        p = s.x
        res[g] = dict(vols=np.exp(p[:4]), ends=ex, kappa=float(np.exp(p[4])), eta=float(np.exp(p[5])), rho=float(np.tanh(p[6])))
        x, _ = grain_path(W[:m], Z[:m], schedule(np.exp(p[:4]), ex, m), res[g]["kappa"], res[g]["eta"], res[g]["rho"])
        for c, e, T, ms, iv in tgt:
            for mm, a, b in zip(ms, iv, model_iv(x[e], T, ms)):
                fit.append((g, c, float(np.exp(mm)), a, b))
        if g in NEWCROP:                      # new-crop month: same shocks, damped so its own options reprice
            c = NEWCROP[g]; q = o[o.contract == c].sort_values("m"); T = q["T"].iloc[0]
            e = np.searchsorted(allday, q.exp.iloc[0], side="right") - 1
            ms = np.array([-.5, 0, .5, 1, 1.5, 2]) * np.interp(0, q.m, q.iv) * T ** .5
            iv = np.interp(ms, q.m, q.iv)
            f = lambda k: np.sum((model_iv(grain_path(W[:e], Z[:e], schedule(res[g]["vols"], ex, e), res[g]["kappa"],
                                  res[g]["eta"], res[g]["rho"], k)[0][e], T, ms) - iv)[1:4])
            k = brentq(f, .4, 1.3, xtol=.005); res[g]["newcrop_scale"] = float(k)
            b = model_iv(grain_path(W[:e], Z[:e], schedule(res[g]["vols"], ex, e), res[g]["kappa"], res[g]["eta"],
                         res[g]["rho"], k)[0][e], T, ms)
            fit += [(g, c, float(np.exp(mm)), a, bb) for mm, a, bb in zip(ms, iv, b)]
        if verbose:
            print(g, res[g], "rms vol pts", round(float(np.sqrt(np.mean(s.fun ** 2))), 2))
    return res, pd.DataFrame(fit, columns=["grain", "contract", "strike_to_futures", "market_iv", "model_iv"])


def simulate(par, corr, N, seed, volmult=1.0):
    """Returns dict of (days, paths) float32 arrays: index W, C, S, Cn, Sn (new crop) and vol ratios."""
    d = days(); n = len(d) - 1
    rng = np.random.default_rng(seed); L = np.linalg.cholesky(corr)
    h = N // 2
    e1 = rng.standard_normal((n, h, 3)) @ L.T; e2 = rng.standard_normal((n, h, 3)) @ L.T
    out = {}
    for i, g in enumerate("WCS"):
        W = np.hstack([e1[:, :, i], -e1[:, :, i]]); Z = np.hstack([e2[:, :, i], -e2[:, :, i]])
        q = par[g]; sc = schedule(q["vols"], q["ends"], n) * volmult
        x, sig = grain_path(W, Z, sc, q["kappa"], q["eta"], q["rho"])
        out[g] = np.exp(x); out["v" + g] = smooth(sig / sig[0])
        if g in NEWCROP:
            x2, _ = grain_path(W, Z, sc, q["kappa"], q["eta"], q["rho"], q["newcrop_scale"])
            out[g + "n"] = np.exp(x2)
    return d, out


# ---------------------------------------------------------------- central case: real days, replayed at the option market's size
def market_vols(folder):
    """At-the-money volatility for each expiry and the size of move it implies for each period between expiries."""
    fut, o = load_market(folder); alld = days(pd.Timestamp("2027-11-26")); out, rows = {}, []
    for g in "WCS":
        ends, tv = [], []
        for c in CHAIN[g]:
            q = o[o.contract == c].sort_values("m"); iv = float(np.interp(0, q.m, q.iv))
            e = int(np.searchsorted(alld, q.exp.iloc[0], side="right") - 1)
            ends.append(e); tv.append(iv ** 2 * e / 252); rows.append((g, c, q.exp.iloc[0], fut[c], iv))
        v = np.sqrt(np.diff(np.r_[0, tv]) / (np.diff(np.r_[0, ends]) / 252))
        out[g] = dict(vols=v, ends=ends)
        if g in NEWCROP:
            q = o[o.contract == NEWCROP[g]].sort_values("m"); iv = float(np.interp(0, q.m, q.iv))
            e = int(np.searchsorted(alld, q.exp.iloc[0], side="right") - 1)
            full = np.sum(schedule(v, ends, e) ** 2) / 252
            out[g]["newcrop_scale"] = float(np.sqrt(iv ** 2 * e / 252 / full)); rows.append((g, NEWCROP[g], q.exp.iloc[0], fut[NEWCROP[g]], iv))
    return out, pd.DataFrame(rows, columns=["grain", "contract", "expiry", "settle", "atm_vol"])


def _margin_vol(r, sc):
    """Volatility the exchange would see: half what options price for that date, half the last 20 days' realized. Ratio to today."""
    c = np.cumsum(np.vstack([np.repeat((sc[:1, None] / np.sqrt(252)) ** 2, 21, 0) * np.ones((1, r.shape[1])), r.astype(float) ** 2]), 0)
    rv2 = (c[20:] - c[:-20]) / 20 * 252                            # day 0 .. n
    s = np.r_[sc, sc[-1]][:, None]
    return (np.sqrt(.5 * s ** 2 + .5 * rv2[:len(s)]) / sc[0]).astype(np.float32)


def simulate_replay(mv, hist, N, seed, volmult=1.0, block=10, history_only=False, corr_one=False, corr=None):
    """Blocks of 10 consecutive real days (all three grains together) drawn from the three-year history, rescaled."""
    d = days(); n = len(d) - 1; rng = np.random.default_rng(seed)
    h = hist[["W", "C", "S"]].values; h = h - h.mean(0); sd = h.std(0); z = h / sd
    if corr is not None:                                            # re-mix to a different correlation, keeping the real days
        L0 = np.linalg.cholesky(np.corrcoef(z.T)); z = z @ np.linalg.inv(L0).T @ np.linalg.cholesky(corr).T
    nb = -(-n // block); st = rng.integers(0, len(z) - block + 1, (nb, N))
    out = {}
    idx = (st[:, None, :] + np.arange(block)[None, :, None]).reshape(nb * block, N)[:n]
    for i, g in enumerate("WCS"):
        sc = schedule(mv[g]["vols"], mv[g]["ends"], n) if not history_only else np.full(n, sd[i] * 252 ** .5)
        sc = sc * volmult
        for nm, k in ((g, 1.0),) + (((g + "n", mv[g]["newcrop_scale"] if not history_only else 1.0),) if g in NEWCROP else ()):
            r = (sc[:, None] * k / 252 ** .5 * z[idx, i]).astype(np.float32)
            lr = np.vstack([np.zeros((1, N), np.float32), np.cumsum(r, 0)])
            adj = np.log(np.exp(lr.astype(float)).mean(1, keepdims=True))       # no drift
            out[nm] = np.exp(lr - adj).astype(np.float32)
            if nm == g: out["v" + g] = _margin_vol(r, sc)
    return d, out


def smooth(v, n=20):
    c = np.cumsum(np.vstack([np.ones((n, v.shape[1])), v]), 0); return ((c[n:] - c[:-n]) / n).astype(np.float32)
