"""Draws the 500 weighted paths stored in the workbook. python make_sample.py <inputs> <output folder>
Paths are ranked by how low Excess Availability gets, then picked more heavily from the bad end. The weights put that right.
For each week the workbook keeps the worst day of that week, so one bad day still counts."""
import sys, numpy as np, pandas as pd, pickle
from dataclasses import replace
import liquidity as lq
from run_all import BANK, REC, book, d, chunks, T, C8
import liquidity

GR = [(0, .01, 110), (.01, .03, 100), (.03, .08, 80), (.08, .2, 70), (.2, .5, 110), (.5, 1., 30)]        # from, to, paths kept
PLANP = replace(BANK)                                   # plan volumes, no levers


def build(npaths=20000):
    R = next(chunks("replay"))
    rank = lq.evaluate(book, R, replace(BANK, presale=2500, wheat_cap=8000)).argsort()
    pick, w = [], []
    for a, b, m in GR:
        s = rank[int(a * npaths):int(b * npaths)]
        s = s[((np.arange(m) + .5) * len(s) / m).astype(int)]
        pick.append(s); w.append(np.full(m, (b - a) / m))
    pick = np.concatenate(pick); w = np.concatenate(w)
    r = {k: v[:, pick] for k, v in R.items()}
    z = lq.evaluate(book, r, PLANP, True); zs = lq.evaluate(book, r, replace(BANK, presale=2500, wheat_cap=8000), True)
    wk = book.k.wk.values; D = d.values; out = {}
    nW = len(wk); n = len(d)
    g = {k: np.zeros((len(pick), nW), np.float32) for k in ("W", "WA", "dInv", "Fo", "Req", "Tm", "dW", "mW")}
    pos = np.searchsorted(D, wk, side="right")               # exclusive end of week
    newW = None
    # forward cash that does not depend on the wheat programme: corn and soybean new crop, all old crop, all planned sales
    tr = {k: liquidity.trailing(r[k]) for k in "WCS"}
    Fo = np.zeros_like(r["W"]); Elo = np.zeros_like(Fo)
    wr = book.writes(BANK)
    for c in "WCS":
        o = (book.q[c]["old"] - book.q[c]["sal"]) * book.f0[c] * (r[c] - tr[c]); Fo += o; Elo += o
        if c != "W":
            nm = c + "n"; st = book.tab[c].new[0]; wq = wr[c][:, None]; left = (1 - book.delivered_share(c))[:, None]
            gain = lq.NEW0[c] * ((st + np.cumsum(wq, 0)) * r[nm] - st - np.cumsum(wq * r[nm], 0)) * left
            Fo += gain.astype(np.float32); Elo += ((gain + st * (lq.NEW0[c] - lq.NEWAVG[c]) * left) * book.elig180(c)).astype(np.float32)
    P = np.arange(len(pick))
    for i in range(nW):
        a = 0 if i == 0 else pos[i - 1]; e = min(pos[i], n)
        rows = np.arange(a, e)
        if i == nW - 1: rows = np.arange(a, n)
        if i == 7: rows = rows[d[rows] >= pd.Timestamp("2026-12-01")]
        j = rows[zs["ea"][rows].argmin(0)]
        g["W"][:, i] = r["W"][j, P]; g["WA"][:, i] = r["W"][rows].mean(0); g["dInv"][:, i] = z["dInv"][j, P]; g["Fo"][:, i] = Fo[j, P]
        g["Req"][:, i] = z["req"][j, P]; g["Tm"][:, i] = z["tim"][j, P]; g["dW"][:, i] = r["W"][j, P] - r["W"][np.maximum(j - 1, 0), P]
        g["mW"][:, i] = np.clip(r["W"][j, P] * r["vW"][j, P], 1, 3)
    me = book.me; g["Elo"] = Elo[me].T.astype(np.float32); g["Wme"] = r["W"][me].T
    meta = dict(me=[pd.Timestamp(x) for x in D[me]], elig=book.elig180("W")[me, 0], wkme=[int(np.searchsorted(wk, x)) for x in D[me]],
                left=(1 - book.delivered_share("W"))[me], w=w, pick=pick)
    return g, meta, r


def mirror(g, M, commitment=130000., B=False, C=0., presale=0., cap=11000., stop=0., calls=0, strike=8.0, prem=.19875, timing=True, scale=1.0, cin=True):
    """The workbook's sums, in numpy. Used to check the workbook against itself and against the full run."""
    k = book.k; tw = book.tab["W"]; nW = len(k); N = len(M["w"]); wk = pd.DatetimeIndex(k.wk); f0 = lq.hedge_month(wk)["W"]
    ship = np.clip((wk - pd.Timestamp("2027-06-30")).days / 62, 0, 1); deliv = np.cumsum(tw.dl.values) / 11000
    extra = np.where(wk > pd.Timestamp("2027-06-04"), np.maximum(tw.sal.values - 684, 0), 0)
    na = np.where(wk >= pd.Timestamp("2026-10-30"), np.maximum(presale * (1 - ship) - extra * min(1, presale / 2500), 0), 0)
    sc = lambda x: 1 + (x - 1) * scale
    W, WA = sc(g["W"]), sc(g["WA"]); Wr = np.zeros((N, nW)); Cost = np.zeros((N, nW)); EA = np.zeros((N, nW)); plan = 2140 + np.cumsum(tw.wr.values)
    Wr[:, 0] = Cost[:, 0] = 2140; Bm = np.zeros((N, len(M["me"]))); opt = np.zeros((N, nW))
    inv0 = k.inv.values; z1, i1 = C8[3]; co = np.polyfit(z1, i1, 3)
    from scipy.stats import norm
    for i in range(nW):
        if i:
            Wr[:, i] = np.minimum(np.maximum(cap, 2140), Wr[:, i - 1] + tw.wr[i] * (EA[:, i - 1] >= stop)); Cost[:, i] = Cost[:, i - 1] + (Wr[:, i] - Wr[:, i - 1]) * WA[:, i]
        left = 1 - deliv[i]; Fw = 6.0225 * (Wr[:, i] * W[:, i] - Cost[:, i]) * left - na[i] * 6.0225 * (W[:, i] - WA[:, 2])
        dO = (Wr[:, i] - plan[i]) * 2 / 3 * deliv[i]; dOv = dO * (f0[i] * W[:, i] - .22)
        dbu = (Wr[:, i] - plan[i]) * left - na[i] + dO
        dreq = dbu / 5 * 1.815 * g["mW"][:, i]; Req = k.hed[i] + (g["Req"][:, i] - k.hed[i]) * scale + dreq
        v = 0; dl = 0
        T = max((pd.Timestamp("2027-06-25") - wk[i]).days, 0) / 365
        if calls and T > 0 and i >= 2:
            F = 6.0225 * W[:, i]; s = np.sqrt(T); zz = np.clip(np.log(strike / F) / s, z1.min(), z1.max()); iv = np.polyval(co, zz)
            d1 = np.log(F / strike) / (iv * s) + .5 * iv * s; v = calls * 5 * np.exp(-.036 * T) * (F * norm.cdf(d1) - strike * norm.cdf(d1 - iv * s)); dl = norm.cdf(d1)
        pr = calls * 5 * prem if i >= 2 else 0
        dInv = g["dInv"][:, i] * scale; Fo = g["Fo"][:, i] * scale
        cd = np.minimum(C, np.maximum(Req + np.maximum(Fw + Fo, 0), 0)) if C else 0
        use = k.loan[i] + 3500 + (dInv + dOv) + k.rec[i] * dInv / inv0[i] + Req - k.hed[i] + Fw + Fo - v + pr - cd
        Bv = 0
        if B:
            m = [j for j, x in enumerate(M["wkme"]) if M["me"][j] <= wk[i] - pd.Timedelta(days=4)]
            if m: Bv = Bm[:, m[-1]]
        bb = .85 * (inv0[i] + dInv + dOv) + .8 * k.rec[i] * (1 + dInv / inv0[i]) + (.9 if cin or not C else 0) * Req - k.pay[i] + Bv
        tim = (g["Tm"][:, i] * scale - .9 * (dbu * f0[i] - calls * 5 * dl * 6.0225) * g["dW"][:, i] * scale) if timing else 0
        EA[:, i] = np.minimum(commitment, bb + tim) - use
        for j, x in enumerate(M["wkme"]):
            if x == i:
                wm = sc(g["Wme"][:, j]); el = g["Elo"][:, j] * scale + (6.0225 * (Wr[:, i] * wm - Cost[:, i]) + 2140 * (6.0225 - 5.9375)) * M["left"][j] * M["elig"][j] - na[i] * 6.0225 * (wm - WA[:, 2])
                Bm[:, j] = np.clip(.6 * el, 0, 12000)
    low = EA[:, 7:].min(1)
    return float((M["w"] * (low < 5000)).sum()), EA, low, dict(Wr=Wr, B=Bm)


if __name__ == "__main__":
    g, M, r = build(); pickle.dump((g, M), open(sys.argv[2] + "/sample.pkl", "wb"))
    full = next(chunks("replay"))
    for nm, kw, pol in [("renewal", {}, BANK.__class__()), ("A165", dict(commitment=165000.), BANK.__class__(commitment=165000)), ("bank", dict(commitment=155000., B=True, C=10000.), BANK),
                        ("bank+presale", dict(commitment=155000., B=True, C=10000., presale=2500.), replace(BANK, presale=2500)),
                        ("+cap8", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000.), replace(BANK, presale=2500, wheat_cap=8000)),
                        ("+cap6", dict(commitment=155000., B=True, C=10000., presale=2500., cap=6000.), replace(BANK, presale=2500, wheat_cap=6000)),
                        ("+stop", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000.), replace(BANK, presale=2500, wheat_cap=8000, stop_at=25000)),
                        ("rec", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000., calls=C8[1]), REC),
                        ("rec settled", dict(commitment=155000., B=True, C=10000., presale=2500., cap=8000., stop=25000., calls=C8[1], timing=False), replace(REC, timing=False)),
                        ("C only", dict(C=10000.), BANK.__class__(optC=10000))]:
        p, EA, low, _ = mirror(g, M, **kw); m = lq.evaluate(book, r, pol); f = (lq.evaluate(book, full, pol) < 5000).mean()
        print(f"{nm:14s} workbook sums {100*p:5.2f}%  same 500 paths daily {100*(M['w']*(m<5000)).sum():5.2f}%  20,000 paths {100*f:5.2f}%  | median gap in low point {np.median(low-m):7.0f}", flush=True)
