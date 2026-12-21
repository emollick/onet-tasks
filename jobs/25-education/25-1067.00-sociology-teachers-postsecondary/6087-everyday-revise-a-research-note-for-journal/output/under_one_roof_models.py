"""Under One Roof (RUS-26-041), revision: every number in the revised note.
Usage: python under_one_roof_models.py nycbs2024_congregations.csv
Negative binomial (NB2) by maximum likelihood; SEs clustered on community district
with the G/(G-1) factor, i.e. what Stata gives for  nbreg ..., vce(cluster cd).
AMEs are discrete changes averaged over the sample, delta-method SEs
(Stata: margins, dydx(hosts) with i.hosts)."""
import sys, json, warnings
import numpy as np, pandas as pd, patsy, statsmodels.api as sm, statsmodels.formula.api as smf
from scipy import stats
warnings.filterwarnings('ignore')
d = pd.read_csv(sys.argv[1]); out = {}
PR = [f'pr{i:02d}' for i in range(1, 15)]
raw = d.copy()
for v in ['attend', 'trend', 'pct_fb', 'income', 'seats', 'founded']:
    d[v] = d[v].where(d[v] >= 0)                     # -1, -8, -9 to missing
d['nprog'] = d[PR].sum(axis=1)                        # 14 items
d['nprog12'] = d[PR[:12]].sum(axis=1)                 # without pr13, pr14 (space lending)
d['hosts'] = (d.host == 1).astype(int)
d['latt'], d['linc'], d['lseat'] = np.log(d.attend), np.log(d.income), np.log(d.seats)
d['fb10'], d['pov10'], d['att100'] = d.pct_fb/10, d.cd_pov/10, d.attend/100
CAT = ' + C(trad, Treatment(2)) + C(borough, Treatment(3))'

print('--- submitted version, replicated')
v1 = 'nprog ~ hosts + att100 + fb10 + pov10' + CAT
for lab, s in [('all', d), ('<100', d[d.attend < 100]), ('100+', d[d.attend >= 100]), ('owners only', d[d.tenure == 1])]:
    m = smf.ols(v1, s).fit(); print(lab, int(m.nobs), round(m.params['hosts'], 3), round(m.bse['hosts'], 3), round(m.pvalues['hosts'], 4))

print('--- response rate'); n = dict(I=334, P=11, R=96, NC=142, O=29, U=38)
print('AAPOR RR1 =', 334, '/', sum(n.values()), '=', round(334/sum(n.values())*100, 2))

own = d[d.tenure == 1].copy()
MAIN = ['latt', 'linc', 'lseat', 'fb10', 'pov10']

class NB:
    def __init__(self, y, xs, data, extra='', need=()):
        s = data.dropna(subset=[x for x in xs if ':' not in x] + list(need)).copy()
        self.s, self.rhs = s, 'hosts + ' + ' + '.join(xs) + extra + CAT
        X = patsy.dmatrix(self.rhs, s); self.di = X.design_info; self.names = self.di.column_names
        X = np.asarray(X); Y = s[y].values; self.X, self.Y, self.y = X, Y, y
        self.pois = sm.Poisson(Y, X).fit(disp=0, maxiter=200)
        mod = sm.NegativeBinomial(Y, X)
        f = mod.fit(start_params=np.r_[self.pois.params, .1], method='bfgs', maxiter=1000, disp=0)
        f = mod.fit(start_params=f.params, method='newton', maxiter=200, disp=0); assert f.mle_retvals['converged']
        self.f = f; self.b = f.params; self.llf = f.llf; self.N = len(Y)
        H = np.linalg.inv(-mod.hessian(f.params)); S = mod.score_obs(f.params)
        g = s.cd.values; G = len(np.unique(g)); self.G = G
        U = np.array([S[g == k].sum(0) for k in np.unique(g)])
        self.V = H @ (U.T @ U) @ H * G/(G-1); self.se = np.sqrt(np.diag(self.V)); self.Vm = H
    def row(self, name):
        j = self.names.index(name); b, se = self.b[j], self.se[j]
        return dict(irr=np.exp(b), lo=np.exp(b-1.96*se), hi=np.exp(b+1.96*se), b=b, se=se, p=2*stats.norm.sf(abs(b/se)))
    def mu(self, b, host, at=None):
        t = self.s.copy(); t['hosts'] = host
        if at: t['latt'] = np.log(at); t['lattc'] = np.log(at) - CEN
        return np.exp(np.asarray(patsy.build_design_matrices([self.di], t)[0]) @ b[:-1]).mean()
    def delta(self, fn):
        e = fn(self.b); J = []
        for j in range(len(self.b)):
            h = 1e-5; u, w = self.b.copy(), self.b.copy(); u[j] += h; w[j] -= h; J.append((fn(u)-fn(w))/(2*h))
        J = np.array(J); se = np.sqrt(J @ self.V @ J)
        return dict(est=e, se=se, lo=e-1.96*se, hi=e+1.96*se, p=2*stats.norm.sf(abs(e/se)))
    def ame(self, at=None): return self.delta(lambda b: self.mu(b, 1, at) - self.mu(b, 0, at))

F = lambda r: ' '.join(f'{k}={v:.4f}' for k, v in r.items())
def show(lab, m):
    print(f'{lab}: N={m.N} districts={m.G} mean={m.Y.mean():.3f} alpha={m.b[-1]:.3f}\n   hosts {F(m.row("hosts"))}\n   AME {F(m.ame())}')
    out[lab] = dict(N=m.N, G=m.G, mean=m.Y.mean(), alpha=m.b[-1], llf=m.llf, hosts=m.row('hosts'), ame=m.ame())

A = NB('nprog', MAIN, own); CEN = A.s.latt.mean()
own['lattc'] = own.latt - CEN
print('--- main model'); show('main', A)
for n_ in A.names: print(f'   {n_:34s}', F(A.row(n_)))
out['main_rows'] = {n_: A.row(n_) for n_ in A.names}
LR = 2*(A.llf - A.pois.llf); mu = A.pois.predict()
print(f'overdispersion: var={A.Y.var(ddof=1):.2f} mean={A.Y.mean():.2f} LR={LR:.2f} p={stats.chi2.sf(LR,1)/2:.4f} Pearson/df={((A.Y-mu)**2/mu).sum()/(A.N-A.X.shape[1]):.2f} AIC pois={A.pois.aic:.1f} nb={A.f.aic:.1f} alpha se model={np.sqrt(A.Vm[-1,-1]):.3f}')
print('poisson hosts IRR', np.exp(A.pois.params[A.names.index('hosts')]), 'model-based NB se', np.sqrt(np.diag(A.Vm))[A.names.index('hosts')])
ix = [A.names.index(k) for k in ['latt', 'linc', 'lseat']]; b = A.b[ix]
W = b @ np.linalg.inv(A.V[np.ix_(ix, ix)]) @ b; print('joint Wald attendance/income/seats', round(W, 2), 'p', stats.chi2.sf(W, 3))
ix = [A.names.index(k) for k in A.names if 'trad' in k]; b = A.b[ix]
W = b @ np.linalg.inv(A.V[np.ix_(ix, ix)]) @ b; print('joint Wald tradition', round(W, 2), 'p', stats.chi2.sf(W, 6))
print('corr', A.s[['latt', 'linc', 'lseat','hosts']].corr().round(2).to_dict())
print('predicted: hosts', A.mu(A.b, 1), 'non-hosts', A.mu(A.b, 0))

print('--- main sample, without the three resource measures')
show('noresources', NB('nprog', ['fb10', 'pov10'], own, need=['latt', 'linc', 'lseat']))
print('--- interaction'); own2 = own
I = NB('nprog', ['lattc', 'linc', 'lseat', 'fb10', 'pov10'], own2, ' + hosts:lattc'); show('inter', I)
for n_ in I.names: print(f'   {n_:34s}', F(I.row(n_)))
out['inter_rows'] = {n_: I.row(n_) for n_ in I.names}
print('geometric mean attendance', np.exp(CEN))
for a in (50, 300): print(a, 'hosts', I.mu(I.b, 1, a), 'non', I.mu(I.b, 0, a), F(I.ame(a))); out[f'at{a}'] = I.ame(a)
dd = I.delta(lambda b: (I.mu(b, 1, 300)-I.mu(b, 0, 300)) - (I.mu(b, 1, 50)-I.mu(b, 0, 50))); print('difference 300-50', F(dd)); out['dd'] = dd

print('--- sensitivity')
show('noinc_large', NB('nprog', ['latt', 'lseat', 'fb10', 'pov10'], own))
show('noinc_same', NB('nprog', ['latt', 'lseat', 'fb10', 'pov10'], own, need=['linc']))
show('items12', NB('nprog12', MAIN, own))
T = NB('nprog', MAIN, own, ' + C(trend, Treatment(2))', need=['trend']); show('trend', T)
for n_ in T.names:
    if 'trend' in n_: print('  ', n_, F(T.row(n_)))
ix = [T.names.index(k) for k in T.names if 'trend' in k]; b = T.b[ix]; W = b @ np.linalg.inv(T.V[np.ix_(ix, ix)]) @ b; print('joint trend', W, stats.chi2.sf(W, 2))
show('trend_base', NB('nprog', MAIN, own, need=['trend']))

print('--- missing data among owners')
miss = own[['attend', 'income', 'seats', 'pct_fb', 'trend']].isna(); print(miss.sum().to_dict())
core = miss[['attend', 'seats', 'pct_fb']].any(axis=1)
print('owners', len(own), 'missing attend/seats/pct_fb', core.sum(), 'complete w/o income', (~core).sum(), 'then lost to income', ((~core) & miss.income).sum(), 'income DK/RF', raw.loc[own.index].income.isin([-8]).sum(), raw.loc[own.index].income.isin([-9]).sum())
print('pattern', miss[['attend','seats','pct_fb','income']].value_counts().to_dict())
def cmp(a, b, la):
    print(la, len(a), len(b))
    for v in ['nprog', 'hosts', 'attend', 'seats', 'pct_fb', 'cd_pov']:
        print(f'   {v:8s} mean {a[v].mean():8.2f} {b[v].mean():8.2f} median {a[v].median():8.1f} {b[v].median():8.1f}  p_MW={stats.mannwhitneyu(a[v].dropna(), b[v].dropna()).pvalue:.3f}')
    print('   hosts Fisher p', stats.fisher_exact(pd.crosstab(np.r_[np.ones(len(a)), np.zeros(len(b))], np.r_[a.hosts, b.hosts]))[1])
    print(pd.DataFrame({'a': a.trad.value_counts(), 'b': b.trad.value_counts()}).fillna(0).T)
L = own[~core]; cmp(L[L.linc.isna()], L[L.linc.notna()], 'missing income vs analytic')
cmp(own[own.linc.isna()], own[own.linc.notna()], 'all 17 missing income vs other owners')
cmp(own[~own.index.isin(A.s.index)], A.s, 'all 31 excluded vs analytic')

print('--- Table 1'); s = A.s
for lab, g in [('all', s), ('hosts', s[s.hosts == 1]), ('non', s[s.hosts == 0])]:
    print(lab, len(g)); 
    for v in ['nprog', 'nprog12', 'attend', 'income', 'seats', 'pct_fb', 'cd_pov', 'founded']:
        print(f'   {v:8s} mean {g[v].mean():12.2f} sd {g[v].std():12.2f} median {g[v].median():12.1f}')
    print('   trad', (g.trad.value_counts(normalize=True).sort_index()*100).round(1).to_dict(), 'boro', (g.borough.value_counts(normalize=True).sort_index()*100).round(1).to_dict())
    t = g.trend.dropna(); print('   trend n', len(t), (t.value_counts(normalize=True).sort_index()*100).round(1).to_dict())
    print('   pr', (g[PR].mean()*100).round(0).to_dict(), 'zero', (g.nprog == 0).mean(), 'range', g.nprog.min(), g.nprog.max(), 'n_hosted', g.n_hosted.value_counts().to_dict(), 'inf', g.informant.value_counts(normalize=True).to_dict())
h, n0 = s[s.hosts == 1], s[s.hosts == 0]
for v in ['nprog', 'attend', 'income', 'seats', 'pct_fb', 'cd_pov']: print(v, 'MW p', stats.mannwhitneyu(h[v], n0[v]).pvalue)
print('trend chi2 p', stats.chi2_contingency(pd.crosstab(s.hosts, s.trend))[1]); print('trad chi2', stats.chi2_contingency(pd.crosstab(s.hosts, s.trad))[1])
print('mode', raw['mode'].value_counts(normalize=True).to_dict(), 'attend range', s.attend.min(), s.attend.max(), 'SI', (s.borough==5).sum(), s[s.borough==5].cd.nunique())
if len(sys.argv) > 2: json.dump(out, open(sys.argv[2], 'w'), default=float, indent=1)
