"""Optional:   python checks.py <folder with the October 2026 exports> [--quick]
Rebuilds checks.json, the stress tests shown on the 'Sensitivity' and 'Model checks' sheets. About 25 minutes."""
import sys, copy, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, pandas as pd
import data, model, project as pj, config as C
from run_all import fit_all, PLAN
inp = sys.argv[1]; Q = '--quick' in sys.argv; D = data.load(inp); B = data.build(D); FL = pj.flows(D); X = dict(sens={}, checks={}); TAG = ' (October 2026 data)'
it = (500, 200, 2, 1) if Q else (3000, 600, 3, 2); pc = lambda v, a=2.5: f'{np.median(v):.2f} ({np.percentile(v, a):.2f} to {np.percentile(v, 100-a):.2f})'
rows = [['Nothing new, Bluff pickups', 'The plan, Bluff pickups', 'Prevented', 'June bundle estimate (95% range)', 'Gown-and-glove effect (95%)', 'Swab catch rate (95%)']]
for nm, kw in [('As fitted', {}), ('No outside information on gowns and gloves', dict(prec_prior=(1, 1))), ('Allow some pickups with no carrier in sight (staff, visitors)', dict(estimate_bg=True)), ('Weaker starting assumption on the June bundle', dict(bundle_sd=1.5))]:
    ft = fit_all(B, *(it if kw or Q else (5000, 1000, 4, 4)), verbose=False, **kw)
    r = [x['pickups'][:, x['days'] >= C.PLAN_FROM, 0].sum(1).mean() for x in (pj.run(D, B, ft, FL, {}, S=2000), pj.run(D, B, ft, FL, PLAN, S=2000))]
    N = {n: ft['draws'][:, i] for i, n in enumerate(ft['names'])}; rows.append([nm, round(r[0], 1), round(r[1], 1), round(r[0]-r[1], 1), pc(N['bundle_RR']), pc(N['precaution_eff']), pc(N['swab_sens'])]); print(rows[-1], flush=True)
X['sens']['If the fit is set up differently'+TAG] = rows
# back-test
D2 = data.load(inp, end='2026-06-30'); B2 = data.build(D2); f2 = fit_all(B2, *(it if Q else (2500, 500, 3, 2)), verbose=False); a, l = D['a'], D['l']; w = a.drop_duplicates('rid').set_index('rid').wing
dates = [pd.Timestamp(x) for x in ['2026-07-21', '2026-08-18', '2026-09-15', '2026-10-06']]
o = pj.run(D2, B2, f2, pj.flows(D2), dict(extra_dates=dates), S=4000, end=pd.Timestamp('2026-10-11')); rows = [['Predicted % Detected, 90% range', 'Actual % Detected', 'Predicted Bluff Detected', 'Actual Bluff Detected']]
for d in dates:
    i = o['days'].get_loc(d); v = 100*o['det'][:, i].sum(1)/o['swabs'][:, i].sum(1); g = l[(l.d == d) & (l.reason == 'UNIT SURVEY')]; b = o['det'][:, i, 0]
    rows.append([d.strftime('%b %d, %Y'), f'{np.median(v):.0f}% ({np.percentile(v, 5):.0f}% to {np.percentile(v, 95):.0f}%)', f'{100*g.pos.mean():.0f}%', f'{np.median(b):.0f} ({np.percentile(b, 5):.0f} to {np.percentile(b, 95):.0f})', int(g[g.rid.map(w) == 'Bluff'].pos.sum())]); print(rows[-1], flush=True)
X['checks']['Back-test: fitted only on data through June 30, then asked to predict the next four surveys'+TAG] = rows
# recovery of known answers
def made_up(seed, phi, bB=.021, bR=.013, e=.45, se=.78, q=.02, pi=(.23, .05, .04, .46, .1)):
    rng = np.random.default_rng(seed); Y = copy.deepcopy(B); R = Y['R']; n = len(R); T = Y['T']
    pres = np.array([r['pres'] for r in R]); prec = np.array([r['prec'] for r in R]); wg = np.array([r['w'] for r in R]); s = np.full(n, T+1)
    for i, r in enumerate(R):
        if rng.random() < pi[r['etype']]: s[i] = r['entry']
    gd = [[g[1] for g in r['gaps']] for r in R]; ih = np.zeros(2)
    for t in range(T):
        for i in range(n):
            if s[i] > T and t in gd[i] and rng.random() < q: s[i] = t
        for k, b in ((0, bB), (1, bR)):
            m = pres[:, t] & (wg == k); c = m & (s <= t); L = b*(phi if t >= Y['tb'] else 1)*(c*(1-e*prec[:, t])).sum()/max(m.sum(), 1)
            g = m & (s > T) & (rng.random(n) < 1-np.exp(-L)); s[g] = t+1; ih[k] += g.sum()
    for i, r in enumerate(R): r['sp'] = (r['sd'] >= s[i]) & (rng.random(len(r['sd'])) < se)
    return Y, ih
rows = [['June bundle: true value', 'June bundle: estimate (90%)', 'Bluff in-house pickups: true', 'Estimate (90%)']]
for seed, phi in [(1, 1.), (2, .5), (3, 1.), (4, .5), (5, 1.), (6, .5)][:1 if Q else 6]:
    Y, ih = made_up(seed, phi); f = model.fit(Y, *((400, 200) if Q else (1500, 400)), 2, seed=seed, verbose=False); h = (f['how'][:, [r['w'] == 0 for r in B['R']]] == 1).sum(1)
    rows.append([f'Made-up outbreak {seed}', str(phi), pc(f['draws'][:, 2], 5), f'{ih[0]:.0f}', f'{np.median(h):.0f} ({np.percentile(h, 5):.0f} to {np.percentile(h, 95):.0f})']); print(rows[-1], flush=True)
X['checks']['Recovery: made-up outbreaks with known answers, run through the same census and swab dates, then fitted'+TAG] = rows
json.dump(X, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checks_quick.json' if Q else 'checks.json'), 'w'), indent=1)
