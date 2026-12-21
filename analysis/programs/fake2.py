"""Adds invented time answers, kinds of mistakes and earlier gradings, with known effects, to a data set made by fake.py, to test analyse2.py. usage: fake2.py <dir of fake.py>"""
import sys, pathlib, json, statistics as st, numpy as np, pandas as pd, load as L
o = pathlib.Path(sys.argv[1]); r = np.random.default_rng(11); p = pd.read_csv(o / 'pieces.csv'); K = pd.read_csv(o / 'kinds.csv').set_index(['id', 'layer']).kind; KE = dict(calc=0, plan=0, judge=0, write=0, draw=-.8, code=0, record=.6); KN = ['fact or figure', 'reasoning or advice', 'missing', 'does not work', 'layout or craft', 'wording']
TRUE = dict(lean_per_doubling=-.25, careful=.1, hurried=-1.2, sabotaged=-1.6, people=-.9, opus45=-.5, opus47=0., new_model=.4, hard=-.7)      # on the scale of the logit of "nothing left to do"
hrs, rows, mk, H = [], [], [], {}; LV = {'professional': 'people', 'claude-opus-4-5': 'opus45', 'claude-opus-4-7': 'opus47', 'claude-opus-5-6': 'new_model'}; lat = {}
for q in p.itertuples():
    k = (q.id, q.layer)
    if k not in H: t = q.hours * np.exp(r.normal(-.1, .3)); H[k] = [float(max(.25, round(4 * t * np.exp(r.normal(0, .25))) / 4)) for _ in range(3)]; hrs.append([q.id, q.layer, q.occ, q.hours if q.layer != 'gdpval' else '', *H[k]])
    h = st.median(H[k]); kn = K.get(k, 'calc'); kk = (q.id, q.layer, q.variant)
    if kk not in lat: lat[kk] = TRUE[q.variant if q.layer == 'everyday' else 'hard' if q.layer == 'hard' else LV[q.variant]] + KE[kn] + TRUE['lean_per_doubling'] * (np.log2(h) - 1.4) + r.logistic() * .8 if not (q.layer == 'hard' and q.variant != 'careful') else -2 + r.logistic()
    votes = []
    for j in range(3):
        z = lat[kk] + r.normal(0, .5)
        if z > 0: votes.append(dict(left='nothing', todo=[], reading=float(round(6 * np.exp(r.normal(0, .3))))))
        elif z < -4.5: votes.append(dict(left='start again', todo=[['do it again', 30]], reading=8.))
        else: m = max(1., round(h * 60 * np.exp(-3. - .5 * z + r.normal(0, .3)))); votes.append(dict(left='some work', todo=[['a', m / 2], ['b', m / 2]], reading=float(round(8 * np.exp(r.normal(0, .3))))))
    rows.append(dict(L.clock(votes, H[k]), id=q.id, layer=q.layer, variant=q.variant, grading=q.grading, occ=q.occ))
    for n in range(q.n_matter): w = np.array([4, 2, 2, 1, 1, .5]) if q.variant != 'professional' else np.array([2, 1, 3, 1, 2, 1.]); mk.append(dict(id=q.id, layer=q.layer, variant=q.variant, grading=q.grading, occ=q.occ, n=n + 1, matters=1, kind=KN[r.choice(6, p=w / w.sum())], what='w'))
g = p[(p.layer == 'gdpval')]; a = g[g.id.isin(sorted(set(g.id))[:40])].copy(); a['grading'] = 0; a['n_matter'] += 1; a['standing'] -= 3; b = p[(p.layer == 'everyday') & (p.variant == 'careful') & (p.grading == 1)].head(60).copy(); b['grading'] = -1; b['standing'] += 2; pd.concat([p, a, b]).to_csv(o / 'pieces.csv', index=False)
pd.DataFrame(rows)[L.TF].to_csv(o / 'times.csv', index=False); pd.DataFrame(mk).to_csv(o / 'mistakes.csv', index=False); pd.DataFrame(hrs, columns='id layer occ author h1 h2 h3'.split()).to_csv(o / 'hours.csv', index=False); print(len(rows), 'pieces with invented times'); json.dump(TRUE, open(o / 'true.json', 'w'))
