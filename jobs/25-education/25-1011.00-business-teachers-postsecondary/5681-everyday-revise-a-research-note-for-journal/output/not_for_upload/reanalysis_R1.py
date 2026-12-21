"""
HWR-26-0147.R1 reanalysis. Replaces turnover_models_v4.do for the revision.
Usage: python reanalysis_R1.py path/to/sched_notice_analytic_v4.csv
Needs numpy, pandas, scipy, statsmodels.

Clustered standard errors follow Stata's conventions:
  linear models   G/(G-1) * (n-1)/(n-k), t with G-1 = 23 df   (regress, vce(cluster property))
  logistic models G/(G-1), z                                   (logit, vce(cluster property))
"""
import sys
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import stats as st

CC = ['age', 'tenure_mo', 'wage', 'ft']
DD = ['fb', 'fo', 'en']                      # housekeeping is the reference

def load(path):
    d = pd.read_csv(path)
    d = d[(d.complete == 1) & d.wage.notna()].copy()          # 462 -> 439
    d['sup3'] = 8 - d.sup3r
    d['support'] = d[['sup1', 'sup2', 'sup3', 'sup4']].mean(axis=1)
    d['turnint'] = d[['ti1', 'ti2', 'ti3']].mean(axis=1)
    d['fb'], d['fo'], d['en'] = [(d.dept == k).astype(int) for k in (2, 3, 4)]
    d['left6'] = d.sep_code.isin([1, 2, 3, 4]).astype(int)     # transfers (5) = stayed
    stay = d.sep_code.isin([0, 5])
    d['vol'] = np.where(d.sep_code.isin([1, 2]), 1, np.where(stay, 0, np.nan))
    d['inv'] = np.where(d.sep_code.isin([3, 4]), 1, np.where(stay, 0, np.nan))
    d['nc'] = d.notice - d.notice.mean()
    d['sc'] = d.support - d.support.mean()
    d['nxs'] = d.nc * d.sc
    d['nb'] = d.groupby('property').notice.transform('mean')   # hotel mean
    d['nw'] = d.notice - d.nb                                  # deviation from it
    d['g'] = d.property.astype('category').cat.codes
    return d

def fit(y, X, dd, kind, cluster=True):
    """kind = 'ols' or 'logit'. Returns (table, covariance, statsmodels fit, X)."""
    X = sm.add_constant(dd[X].astype(float))
    r = sm.OLS(dd[y], X).fit() if kind == 'ols' else sm.Logit(dd[y], X).fit(disp=0)
    Xv = X.values; n, k = Xv.shape
    if cluster:
        p = r.predict(X).values; e = dd[y].values - p
        w = np.ones(n) if kind == 'ols' else p * (1 - p)
        A = np.linalg.inv((Xv * w[:, None]).T @ Xv)
        s = pd.DataFrame(Xv * e[:, None]).groupby(dd.g.values).sum().values; G = len(s)
        V = G/(G-1) * ((n-1)/(n-k) if kind == 'ols' else 1) * A @ s.T @ s @ A
        df = G - 1
    else:
        V = r.cov_params().values; df = n - k
    b = r.params.values; se = np.sqrt(np.diag(V)); t = b / se
    if kind == 'ols': pval = 2*st.t.sf(abs(t), df); q = st.t.ppf(.975, df)
    else: pval = 2*st.norm.sf(abs(t)); q = st.norm.ppf(.975)
    return pd.DataFrame({'b': b, 'se': se, 'p': pval, 'lo': b-q*se, 'hi': b+q*se}, index=X.columns), V, r, X

def alpha(x):
    c = x.cov().values; k = len(c)
    return k/(k-1) * (1 - np.trace(c)/c.sum())

def icc(d, y):
    """ICC(1) from a one-way random-effects analysis of variance."""
    g = d.groupby('property')[y]; n = g.size(); N = n.sum(); k = len(n)
    msb = (n * (g.mean() - d[y].mean())**2).sum() / (k-1)
    msw = ((d[y] - g.transform('mean'))**2).sum() / (N-k)
    n0 = (N - (n**2).sum()/N) / (k-1)
    return (msb - msw) / (msb + (n0-1)*msw)

def pred(y, dd, days):
    """Average predicted probabilities at given days of notice, delta-method 95% CI."""
    t, V, r, X = fit(y, CC + DD + ['notice', 'support'], dd, 'logit'); out = {}
    for x in days:
        X1 = X.copy(); X1['notice'] = x; p = r.predict(X1).values
        g = (X1.values * (p*(1-p))[:, None]).mean(0); s = np.sqrt(g @ V @ g)
        out[x] = (p.mean(), p.mean()-1.96*s, p.mean()+1.96*s, g)
    return out, V

def wild_bootstrap(d, X, k, B=9999, seed=147):
    """Wild cluster bootstrap-t, null imposed, Webb weights, turnover intention."""
    rng = np.random.default_rng(seed)
    webb = np.array([-1.5**.5, -1, -.5**.5, .5**.5, 1, 1.5**.5])
    t0 = fit('turnint', X, d, 'ols')[0].loc[k]; t0 = abs(t0.b / t0.se); y = d.turnint.values
    X0 = sm.add_constant(d[[x for x in X if x != k]].astype(float)).values
    f0 = X0 @ np.linalg.lstsq(X0, y, rcond=None)[0]; e0 = y - f0
    Xv = sm.add_constant(d[X].astype(float)).values; n, K = Xv.shape
    A = np.linalg.inv(Xv.T @ Xv); j = 1 + X.index(k); a = A[j] @ Xv.T
    g = d.g.values; G = g.max()+1; Z = np.eye(G)[g]; c = G/(G-1)*(n-1)/(n-K); hit = 0
    for w in rng.choice(webb, (B, G)):
        ys = f0 + e0*w[g]; be = A @ (Xv.T @ ys); s = Z.T @ (a*(ys - Xv @ be))
        hit += abs(be[j] / np.sqrt(c*(s @ s))) >= t0
    return hit / B

if __name__ == '__main__':
    d = load(sys.argv[1]); pd.options.display.width = 160
    v = d[d.vol.notna()]; iv = d[d.inv.notna()]
    show = lambda title, t: print(f'\n{title}\n', t.round(4).to_string())
    print('N', len(d), 'hotels', d.property.nunique(), 'voluntary sample', len(v))
    print('alpha support', round(alpha(d[['sup1','sup2','sup3','sup4']]), 3), 'alpha intention', round(alpha(d[['ti1','ti2','ti3']]), 3))
    print('ICC intention', round(icc(d, 'turnint'), 3), 'notice', round(icc(d, 'notice'), 3), 'departure', round(icc(d, 'left6'), 3))
    print(pd.crosstab(d.dept, d.sep_code, margins=True)); print(d.groupby('dept').notice.agg(['mean', 'median']).round(2))
    show('May Table 2 Model 3, as submitted', fit('turnint', CC+['nc','sc','nxs'], d, 'ols', False)[0])
    show('May Table 3 Model 2, as submitted', fit('left6', CC+['notice','support'], d, 'logit', False)[0])
    for n, x in enumerate(([], ['nc','sc'], ['nc','sc','nxs'])): show(f'R1 Table 2 Model {n+1}', fit('turnint', CC+DD+x, d, 'ols')[0])
    show('R1 Table 3 Model 1', fit('left6', CC+DD, d, 'logit')[0])
    show('R1 Table 3 Model 2', fit('left6', CC+DD+['notice','support'], d, 'logit')[0])
    show('R1 Table 3 Model 3 (voluntary)', fit('vol', CC+DD+['notice','support'], v, 'logit')[0])
    show('Involuntary departures', fit('inv', CC+DD+['notice','support'], iv, 'logit')[0])
    show('Unplanned: interaction, departure', fit('left6', CC+DD+['nc','sc','nxs'], d, 'logit')[0])
    show('Between/within hotels, intention', fit('turnint', CC+DD+['nb','nw','sc'], d, 'ols')[0])
    show('Between/within hotels, departure', fit('left6', CC+DD+['nb','nw','sc'], d, 'logit')[0])
    for y, dd in (('left6', d), ('vol', v)):
        o, _ = pred(y, dd, (3, 4, 7, 14)); print('\nPredicted', y, {k: tuple(round(z, 3) for z in q[:3]) for k, q in o.items()})
    o, V = pred('left6', d, (4, 7)); g = o[4][3]-o[7][3]; s = np.sqrt(g @ V @ g); z = o[4][0]-o[7][0]
    print('4 vs 7 days', round(z, 3), round(z-1.96*s, 3), round(z+1.96*s, 3))
    print('Wild bootstrap p: notice', wild_bootstrap(d, CC+DD+['nc','sc'], 'nc'), 'interaction', wild_bootstrap(d, CC+DD+['nc','sc','nxs'], 'nxs'))
