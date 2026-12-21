"""How GDPval's requests compare with our assignments of the same length. usage: samelength.py <results folder> -> samelength.json
Exploratory, written at 20:25 UTC on 11 December, after the first results of the whole run had been read. The ninth test of the plan compares the two with a straight line in the logarithm of the hours and a constant for every occupation. Asked of time saved, the outcome is a share close to 100% for short assignments, and a straight line then expects more than 100% of them. So here every GDPval request is set beside our everyday assignments that would take about as long (between two thirds and one and a half times its hours by our judges), and the shares are compared as they are.
Intervals: GDPval's requests and our occupations are both drawn again, 2,000 times."""
import json, pathlib, sys, numpy as np, pandas as pd, sample as S
X = pathlib.Path(sys.argv[1]); NB = 2000; K = 1.5; k = ['id', 'layer', 'variant']
t = pd.read_csv(X / 'times.csv', low_memory=False); p = pd.read_csv(X / 'pieces.csv', low_memory=False); t = t[t.grading == 1].merge(p[p.grading == 1][k + ['n_matter', 'matter']], on=k); t['said'] = t.none.astype(float); t['none'] = t.said * (t.n_matter == 0) if S.strict(X) else t.said; t['matter'] = t.matter.astype(float)
G = t[(t.layer == 'gdpval') & (t.variant == 'claude-opus-5-6')].dropna(subset=['person', 'none']).reset_index(drop=True); E = t[(t.layer == 'everyday') & (t.variant == 'careful')].dropna(subset=['person', 'none']).reset_index(drop=True); OUT = ('none', 'matter', 'n_matter')


def compare(G, E, seed=20):
    near = (E.person.to_numpy()[None] >= G.person.to_numpy()[:, None] / K - 1e-9) & (E.person.to_numpy()[None] <= G.person.to_numpy()[:, None] * K + 1e-9); near = near.astype(float); oc, code = np.unique(E.occ, return_inverse=True); g = np.random.default_rng(seed)
    def run(wg, we):
        n = near @ we; ok = n > 0; w = wg * ok; r = {}
        for o in OUT: theirs = (w * G[o].to_numpy(float)).sum() / w.sum(); ours = (w[ok] * ((near[ok] * we) @ E[o].to_numpy(float) / n[ok])).sum() / w.sum(); r[o] = (theirs, ours, theirs - ours)
        return r
    a = run(np.ones(len(G)), np.ones(len(E))); B = [run(np.bincount(g.integers(0, len(G), len(G)), minlength=len(G)).astype(float), np.bincount(g.integers(0, len(oc), len(oc)), minlength=len(oc)).astype(float)[code]) for _ in range(NB)]
    return dict(requests=int((near.sum(1) > 0).sum()), of=len(G), assignments=int((near.sum(0) > 0).sum()), hours_theirs=float(G.person.median()), **{o: dict(theirs=float(a[o][0]), ours=float(a[o][1]), est=float(a[o][2]), ci=[float(np.percentile([b[o][2] for b in B], q)) for q in (2.5, 97.5)]) for o in OUT})


R = dict(all=compare(G, E), same_occupations=compare(G, E[E.occ.isin(set(G.occ))].reset_index(drop=True))); json.dump(R, open(X / 'samelength.json', 'w'), indent=1)
for a, v in R.items(): print(a, v['requests'], 'of', v['of'], 'requests,', v['assignments'], 'assignments;', {o: (round(v[o]['theirs'], 3), round(v[o]['ours'], 3), round(v[o]['est'], 3), [round(x, 3) for x in v[o]['ci']]) for o in OUT})
