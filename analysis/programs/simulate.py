"""Tests of core.py on simulated data with known answers. usage: simulate.py"""
import json, time, warnings, numpy as np, pandas as pd, core as K
warnings.filterwarnings('ignore'); import statsmodels.api as sm; from statsmodels.stats.multitest import multipletests
D = json.load(open('/mnt/shared/data/onet31.json')); S = json.load(open('/mnt/shared/data/task_sort.json')); occ = np.array([t['occ'] for t in D['tasks'] if S[str(t['id'])]['cls'] == 'computer']); fam = np.array([o[:2] for o in occ]); print(len(occ), 'tasks', len(set(occ)), 'occupations', len(set(fam)), 'families')
uo, io = np.unique(occ, return_inverse=True); uf, jf = np.unique(fam, return_inverse=True); r = np.random.default_rng(1)
def make(vf, vo, ve, noise): return 80 + r.normal(0, vf ** .5, len(uf))[jf] + r.normal(0, vo ** .5, len(uo))[io] + r.normal(0, (ve + noise) ** .5, len(occ))
ok = lambda n, c: print(('PASS ' if c else 'FAIL ') + n)
# 1 variance components against the restricted likelihood worked out with full matrices (statsmodels does not converge on this design)
y = make(4, 9, 60, 30); pick = np.sort(r.choice(np.flatnonzero(np.isin(uf[jf], uf[::2])), 700, replace=False)); ys, fs, os_ = y[pick], fam[pick], occ[pick]; F = (fs[:, None] == fs[None]).astype(float); O = (os_[:, None] == os_[None]).astype(float)
def full(t):
    vf, vo, ve = np.exp(t); V = vf * F + vo * O + ve * np.eye(len(ys)); L = np.linalg.cholesky(V); a = np.linalg.solve(L, np.ones(len(ys))); z = np.linalg.solve(L, ys); mu = a @ z / (a @ a); return np.log(np.diag(L)).sum() + .5 * ((z - a * mu) ** 2).sum() + .5 * np.log(a @ a)
from scipy import optimize
M = K.Nested(ys, fs, os_); v = M.fit(); best = min((optimize.minimize(full, np.log(s0), method='Nelder-Mead', options=dict(maxiter=600, xatol=1e-4, fatol=1e-7)) for s0 in ([4, 9, 90], [.5, 2, 80])), key=lambda q: q.fun); ref = np.exp(best.x); print('  closed form', v.round(3), 'full matrices', ref.round(3), 'likelihoods', round(full(np.log(np.maximum(v, 1e-9))), 4), round(best.fun, 4)); ok('variance components agree with the full-matrix likelihood', abs(full(np.log(np.maximum(v, 1e-9))) - best.fun) < 2e-3 and np.allclose(v, ref, rtol=.05, atol=.1))
v0 = K.Nested(make(0, 0, 60, 30), fam, occ).fit(); print('  no structure', v0.round(3)); ok('no structure gives a share near zero', (v0[0] + v0[1]) / v0.sum() < .03)
# 2 coverage of the interval for the share between families and occupations
t0 = time.time(); hit = []; est = []
for k in range(60):
    y = make(4, 9, 60, 30); s1 = r.normal(0, 30 ** .5, 133); s2 = r.normal(0, 30 ** .5, 133); df = (s1 - s2) ** 2 / 2; nd = K.pair_boot(lambda q: q.mean(), df, nb=200, k=k); x, _ = K.jagged(y, fam, occ, df.mean(), nd, nb=200, k=k); est.append(x['between']); hit.append(x['ci'][0] <= 13 / 73 <= x['ci'][1])
print('  true', round(13 / 73, 3), 'mean estimate', round(np.mean(est), 3), 'coverage', np.mean(hit), 'seconds', round(time.time() - t0)); ok('share estimate is close to the truth', abs(np.mean(est) - 13 / 73) < .03)
# 3 clustered regression against statsmodels
x = r.normal(size=len(occ)); y = 2 - 1.5 * x + r.normal(0, 3, len(uo))[io] + r.normal(size=len(occ)); X = np.c_[np.ones(len(x)), x]; b, V, df = K.ols(y, X, occ); m = sm.OLS(y, X).fit(cov_type='cluster', cov_kwds=dict(groups=io), use_t=True); ok('clustered errors agree with statsmodels', np.allclose(b, m.params) and np.allclose(np.sqrt(np.diag(V)), m.bse, rtol=1e-3))
w = r.uniform(.5, 2, 400); b, V, df = K.ols(y[:400], X[:400], None, w); m = sm.WLS(y[:400], X[:400], weights=w).fit(cov_type='HC3'); ok('weighted HC3 errors agree with statsmodels', np.allclose(np.sqrt(np.diag(V)), m.bse, rtol=1e-6))
# 4 Holm
p = dict(zip('abcdefghi', r.uniform(0, .05, 9))); ok('Holm agrees with statsmodels', np.allclose(list(K.holm(p).values()), multipletests(list(p.values()), method='holm')[1]))
# 5 lean and its inverse
h = r.normal(35, 20, 98); a = r.normal(60, 15, 98); z = np.round(a - h); dd = K.lean(z, .631); print('  points to take off', round(dd, 1), 'share left', round(K.above(z, dd), 3), round(K.smooth_above(z, dd), 3)); ok('lean inverts', abs(K.smooth_above(z, dd) - .631) < 1e-6 and abs(K.above(z, dd) - .631) < .03)
# 6 reliability
tr = r.normal(0, 8, 4000); ok('icc', abs(K.icc(tr + r.normal(0, 8, 4000), tr + r.normal(0, 8, 4000)) - .5) < .04); a = r.random(5000) < .3; b = np.where(r.random(5000) < .8, a, r.random(5000) < .3); ok('kappa', abs(K.kappa(a, b) - .8) < .04)
# 7 shares and bootstrap p-values under no difference
P = []
for k in range(300): x = r.random(400) < .3; q = r.random(98) < .3; B1 = K.wmean(x, K.cluster_draws(np.arange(400) // 2, 400, k)); B2 = K.wmean(q, K.cluster_draws(np.arange(98), 400, k + 999)); P.append(K.pboot(B1 - B2))
print('  share of p below .05 with no difference', np.mean(np.array(P) < .05)); ok('bootstrap test keeps its level', np.mean(np.array(P) < .05) < .09)
