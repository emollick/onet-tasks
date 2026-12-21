#!/usr/bin/env python3
"""
fit_noise_model.py - rebuild noise_model.json from a pair of scan files.

    python fit_noise_model.py YARD.dat LINE2.dat [--rounds 2]

You do not need this to run match_logs.py. Use it if a curtain is changed, if the debarker is
re-tipped in a way that changes how much comes off, or before trusting another species.
It does not use the stapled tags: it learns only from pairs the matcher itself is far from
doubting (score over 28 and a lead over 12), so the tags stay an honest check.
"""
import argparse, json, os
import numpy as np
import match_logs as M

EDGES = np.array([0, .002, .004, .006, .01, .015, .02, .03, .04, .06, .08, .12, .16, .2, .26])


def grow(v, D2):
    """Fit variance = a + b D^2 by likelihood."""
    best = None
    for f in np.linspace(.02, .98, 25):
        va = f + (1 - f) * D2 / D2.mean(); k = (v / va).mean(); s = (np.log(va * k) + v / va / k).sum()
        if best is None or s < best[0]:
            best = (s, f * k, (1 - f) * k / D2.mean())
    return best[1:]


def grow_cross(v, D2):
    w = 1 / np.sqrt(D2); X = np.c_[np.ones(len(v)), D2]
    a, b = np.linalg.lstsq(X * w[:, None], v * w, rcond=None)[0]
    if a < 0: a, b = 0, v.sum() / D2.sum()
    if b < 0: a, b = v.mean(), 0
    return max(a, 1e-7), max(b, 1e-10)


def collect(yard, pieces, sh, pairs):
    f, D, cols, ratios = [], [], {k: [] for k in ('P', 'W', 'o', 'oe')}, []
    for p, r in pairs:
        y = yard[int(r[0])]; off = r[2]; frac = 0. if int(round(off)) % 2 == 0 else 1.
        pm, po, K = sh.resample(p, frac, int(r[1])); j = int(round((off + frac) / 2))
        W, Q = y['m'][j:j + K].copy(), y['ov'][j:j + K]
        if len(W) < K: continue
        # put missing bark back where the matcher saw a patch, then compare
        if r[5] > 0:
            e = pm / r[4] - W; e -= np.median(e); hole = e > .022 * W.mean()
            for i in np.where(hole)[0]: W[i] += e[i]
        C = sh.windows(K)[3].astype(float)
        a, b = C @ pm, C @ (W * r[4] / .937); c, d = C @ po, C @ Q
        k = (c @ d) / (d @ d + .3)
        f.append(np.arange(1, K) / (4. * K)); D.append(np.full(K - 1, pm.mean()))
        for n, v in (('P', a), ('W', b), ('o', c), ('oe', c - k * d)): cols[n].append(v[1:])
        ratios.append(r[4])
    return np.concatenate(f), np.concatenate(D), {k: np.concatenate(v) for k, v in cols.items()}, np.array(ratios)


def fit(yard, pieces, mod, log=print):
    sh = M.Shapes(yard, mod); pairs = []
    for p in pieces:
        R = sh.candidates(p)
        if len(R):
            o = R[R[:, 0] != R[0, 0]]
            if R[0, 3] > 28 and R[0, 3] - (o[0, 3] if len(o) else -50) > 12: pairs.append((p, R[0]))
    f, D, c, ra = collect(yard, pieces, sh, pairs); D2 = D ** 2; b = np.digitize(f, EDGES) - 1; new = {}
    def table(v, fn=grow):
        t = dict(lf=[], a=[], b=[])
        for i in range(len(EDGES) - 1):
            q = b == i
            if q.sum() < 15: continue
            x, y = fn(v[q], D2[q]); t['lf'].append(float(np.log(f[q]).mean())); t['a'].append(float(x)); t['b'].append(float(y))
        return t
    new['p'], new['w'], new['pw'] = table(c['P'] ** 2), table(c['W'] ** 2), table(c['P'] * c['W'], grow_cross)
    new['on'], new['oe'] = table(c['o'] ** 2), table(c['oe'] ** 2)
    val = lambda t: np.exp(np.interp(np.log(f), t['lf'], np.log(t['a']))) + np.exp(np.interp(np.log(f), t['lf'], np.log(t['b']))) * D2
    g = np.minimum(val(new['pw']) / val(new['w']), .95)
    new['e'] = table((c['P'] - g * c['W']) ** 2)
    w, m, s = np.array([.3, .7]), np.array([.918, .941]), np.array([.006, .006])
    for _ in range(100):                               # two bark-thickness groups
        z = w * np.exp(-.5 * ((ra[:, None] - m) / s) ** 2) / s; z /= z.sum(1, keepdims=True)
        w = z.mean(0); m = (z * ra[:, None]).sum(0) / z.sum(0); s = np.sqrt((z * (ra[:, None] - m) ** 2).sum(0) / z.sum(0))
    new['ratio'] = [[.97 * w[i], m[i], 1.1 * s[i]] for i in (0, 1)] + [[.03, .935, .02]]
    log(f'{len(pairs)} sure pairs; bark ratio groups', np.round(m, 4), np.round(w, 2))
    return new


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('yard'); ap.add_argument('line2'); ap.add_argument('--rounds', type=int, default=2)
    a = ap.parse_args(); path = os.path.join(M.HERE, 'noise_model.json')
    Y, P, mod = M.read_scans(a.yard, 'LOG'), M.read_scans(a.line2, 'PC'), json.load(open(path))
    for _ in range(a.rounds): mod = fit(Y, P, mod)
    json.dump(mod, open(path, 'w'), indent=1); print('wrote', path)
