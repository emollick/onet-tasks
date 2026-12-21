"""Statistics used by the paper. Every function was tested on simulated data (simulate.py) before any grade of the everyday run was read."""
import numpy as np, pandas as pd
from scipy import optimize, stats
import os; NB, SEED = int(os.environ.get('PAPER_NB', 5000)), 20261211      # fewer draws only for rehearsals


def rng(k=0): return np.random.default_rng([SEED, k])


def cluster_draws(groups, nb=NB, k=0):
    """bootstrap weights: how often each row is drawn when whole groups are resampled; shape (nb, rows)"""
    u, ix = np.unique(np.asarray(groups), return_inverse=True); r = rng(k); out = np.empty((nb, len(ix)), dtype=np.int16)
    for b in range(nb): out[b] = np.bincount(r.integers(0, len(u), len(u)), minlength=len(u))[ix]
    return out


def wmean(x, W): x = np.asarray(x, float); return (W * x).sum(1) / W.sum(1)


def pboot(d):
    """two-sided bootstrap p-value for a difference of zero, never below 1/(draws+1)"""
    d = np.asarray(d); n = len(d); return min(1., 2 * min((d <= 0).sum() + 1, (d >= 0).sum() + 1) / (n + 1))


def ci(d, lv=.95): return [float(np.nanquantile(d, (1 - lv) / 2)), float(np.nanquantile(d, 1 - (1 - lv) / 2))]


def share(x, groups, k=0):
    B = wmean(x, cluster_draws(groups, k=k)); return dict(est=float(np.mean(x)), ci=ci(B), n=int(len(x)), groups=int(len(set(groups)))), B


def wilson(k, n, lv=.95):
    if not n: return [None, None]
    z = stats.norm.ppf(1 - (1 - lv) / 2); p = k / n; c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n); return [float(max(0, c - h)), float(min(1, c + h))]


def holm(p):
    """Holm-adjusted p-values for a dict of name: p"""
    it = sorted(p.items(), key=lambda t: t[1]); m = len(it); out = {}; run = 0.
    for k, (n, v) in enumerate(it): run = max(run, min(1., (m - k) * v)); out[n] = run
    return {n: out[n] for n in p}


# ---- variance components: y_ifo = mu + family_f + occupation_o + e, by restricted maximum likelihood, in closed form over group sums
class Nested:
    def __init__(s, y, fam, occ):
        d = pd.DataFrame(dict(y=np.asarray(y, float), f=np.asarray(fam), o=np.asarray(occ))); g = d.groupby(['f', 'o']).y; a = g.agg(['size', 'mean']).reset_index(); s.n = a['size'].to_numpy(float); s.m = a['mean'].to_numpy(); s.f = pd.factorize(a.f)[0]; s.o = a.o.to_numpy(); s.ssw = (d.y - g.transform('mean')).pow(2).groupby([d.f, d.o]).sum().to_numpy(); s.nf = s.f.max() + 1

    def fit(s, w=None, start=None):
        """w: how often each occupation counts (a bootstrap draw). Returns variances of family, occupation and residual."""
        w = np.ones(len(s.n)) if w is None else np.asarray(w, float); k = w > 0; w, n, m, f, ss = w[k], s.n[k], s.m[k], s.f[k], s.ssw[k]; N = (w * n).sum(); dfw = (w * (n - 1)).sum(); SSW = (w * ss).sum(); e0 = max(SSW / max(dfw, 1), 1e-6)
        def nll(t):
            vf, vo, ve = np.exp(t); d = vo + ve / n; iv = w / d; a = np.bincount(f, iv, s.nf); b = np.bincount(f, iv * m, s.nf); c = (iv * m * m).sum(); q = vf / (1 + vf * a); A = (a - q * a * a).sum(); Bm = (b - q * a * b).sum(); C = c - (q * b * b).sum(); mu = Bm / A
            return .5 * (dfw * np.log(ve) + SSW / ve + (w * np.log(d)).sum() + np.log1p(vf * a[a > 0]).sum() + C - Bm * mu + np.log(A))
        t0 = np.log(start) if start is not None else np.log([e0 * .03, e0 * .05, e0]); r = optimize.minimize(nll, t0, method='L-BFGS-B', bounds=[(np.log(e0 * 1e-7), np.log(e0 * 1e3))] * 3); vf, vo, ve = np.exp(r.x); return np.array([vf, vo, ve])


def between_share(v, noise): vf, vo, ve = v; e = max(ve - noise, 1e-9); return (vf + vo) / (vf + vo + e)


def jagged(y, fam, occ, noise, noise_draws, nb=NB, k=3):
    """share of the variance that is not grading noise lying between families and occupations, with a bootstrap over occupations"""
    M = Nested(y, fam, occ); v = M.fit(); r = rng(k); n = len(M.n); d = []; comp = []
    for b in range(nb): x = M.fit(np.bincount(r.integers(0, n, n), minlength=n), start=np.maximum(v, 1e-6)); comp.append(x); d.append(between_share(x, noise_draws[b % len(noise_draws)]))
    return dict(family=float(v[0]), occupation=float(v[1]), residual=float(v[2]), noise=float(noise), between=float(between_share(v, noise)), between_raw=float((v[0] + v[1]) / v.sum()), ci=ci(d)), np.array(d)


def ols(y, X, groups=None, w=None):
    """least squares with standard errors clustered by group (CR1) or, without groups, HC3"""
    y = np.asarray(y, float); X = np.asarray(X, float); w = np.ones(len(y)) if w is None else np.asarray(w, float); s = np.sqrt(w); Xs = X * s[:, None]; ys = y * s; B = np.linalg.pinv(Xs.T @ Xs); b = B @ Xs.T @ ys; e = ys - Xs @ b; n, p = X.shape
    if groups is None: h = np.einsum('ij,jk,ik->i', Xs, B, Xs); S = (Xs * (e / (1 - h).clip(1e-6))[:, None]); V = B @ S.T @ S @ B; df = n - p
    else: u, ix = np.unique(np.asarray(groups), return_inverse=True); G = len(u); S = np.zeros((G, p)); np.add.at(S, ix, Xs * e[:, None]); rank = np.linalg.matrix_rank(Xs); V = B @ S.T @ S @ B * G / (G - 1) * (n - 1) / (n - rank); df = G - 1
    return b, V, df


def contrast(b, V, df, c):
    c = np.asarray(c, float); e = float(c @ b); s = float(np.sqrt(c @ V @ c)); t = e / s if s else np.inf * np.sign(e) if e else 0; q = stats.t.ppf(.975, df); return dict(est=e, se=s, ci=[e - q * s, e + q * s], p=float(2 * stats.t.sf(abs(t), df)))


def icc(a, b):
    """one-way intraclass correlation for a single grading, from pairs"""
    a, b = np.asarray(a, float), np.asarray(b, float); n = len(a); m = (a + b) / 2; msb = 2 * ((m - m.mean()) ** 2).sum() / (n - 1); msw = ((a - b) ** 2 / 2).sum() / n; return (msb - msw) / (msb + msw)


def kappa(a, b): a, b = np.asarray(a), np.asarray(b); po = (a == b).mean(); pe = sum((a == v).mean() * (b == v).mean() for v in set(a) | set(b)); return (po - pe) / (1 - pe) if pe < 1 else np.nan


def pair_boot(f, *cols, nb=NB, k=0):
    n = len(cols[0]); C = [np.asarray(c) for c in cols]; r = rng(k); return np.array([f(*(c[i] for c in C)) for i in (r.integers(0, n, n) for _ in range(nb))])


def spearman(a, b): return float(stats.spearmanr(a, b)[0])


def lean(diff, rate):
    """how many points to take off the AI's standing so that the share of tasks with difference (AI minus professional) at or above it equals the human experts' rate of wins and ties"""
    x = np.sort(np.asarray(diff, float)); n = len(x); g = (np.arange(n, 0, -1) - .5) / n; return float(np.interp(-rate, -g, x))  # linear between order statistics


def above(x, d): x = np.asarray(x, float); return float((x >= d).mean())


def smooth_above(diff, d):
    """the same share read off the interpolated distribution, so that lean() and its inverse agree"""
    x = np.sort(np.asarray(diff, float)); n = len(x); g = (np.arange(n, 0, -1) - .5) / n; return float(np.interp(d, x, g, left=1., right=0.))


def shrink(mean, n, fam_mean, vo, ve):
    """empirical Bayes: an occupation's mean pulled toward its family's, with a 90% interval"""
    w = vo / (vo + ve / np.asarray(n, float)) if vo > 0 else np.zeros(len(n)); m = w * np.asarray(mean) + (1 - w) * np.asarray(fam_mean); s = np.sqrt(np.maximum(vo * (1 - w), 0)); return m, m - 1.645 * s, m + 1.645 * s


def rogan(p, se, sp=1.): return min(1., max(0., (p + sp - 1) / (se + sp - 1)))
