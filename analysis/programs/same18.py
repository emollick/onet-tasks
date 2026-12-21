"""The cheaper outside judges on the pieces that the stronger ones had graded from scratch in the first round (written before any of these votes had been read).
usage: same18.py <results folder> [--outside DIR] -> same18.json
On 18 of our assignments (everyday and demanding) Sol, Hydrogen or Kimi had done every step alone. GPT-6.1 Terra, Muse Ember and DeepSeek V4.1 Flash have now done the same on the same files. If the two kinds of judges count alike, the from-scratch results of the cheaper ones (fromscratch.py) can stand as they are; if not, this says how far off they are, as onejob.py does for the question about time.
all      for every measure the mean of the three cheaper judges, the strong judge and ours on the same pieces, cheaper minus strong and cheaper minus ours
judges   each cheaper judge against the strong one on the same pieces
rank     rank correlation of the cheaper judges' mean with the strong judge, and of ours with the strong judge
Intervals: pieces drawn again, 5,000 times."""
import argparse, json, pathlib, numpy as np, pandas as pd, core as C
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--outside', default='/mnt/shared/outside'); A = ap.parse_args(); X, V = pathlib.Path(A.data), pathlib.Path(A.outside)
js = lambda f: json.loads(f.read_text()) if f.exists() else None; MEAS = ('n_matter', 'any', 'better', 'nothing', 'left', 'saved'); CHEAP = ('terra', 'ember', 'deepseek')


def vote(j, s, i):
    q = V / 'votes' / j / s / str(i); h = js(q / 'a/hours/h1.json'); c, p, t = (js(q / 'real/chain' / f'{k}.json') for k in ('c', 'j1', 't1'))
    if not (h and c and p and t): return None
    m = 0. if t['left'] == 'nothing' else h['hours'] * 60. if t['left'] == 'start again' else min(h['hours'] * 60., float(sum(float(x['minutes']) for x in t['todo']))); n = float(sum(bool(x['matters']) for x in c['mistakes'])); return dict(n_matter=n, any=float(n > 0), better=float(p['better']), nothing=float(t['left'] == 'nothing'), left=m, saved=1 - m / (60 * h['hours']))


O = pd.read_csv(X / 'outside_pieces.csv'); O = O.assign(nothing=O.said, our_nothing=O.our_said) if 'said' in O else O; O = O[(O.way == 'chain') & O.set.isin(['everyday', 'demanding'])]; rows = []
for u in json.loads((V / 'plans/scratch_same.json').read_text())['units']:
    v = {j: vote(j, u['set'], u['task']) for j in CHEAP}; g = O[(O.set == u['set']) & (O.id == u['task'])]
    if not all(v.values()) or not len(g): print('left out', u['set'], u['task'], [j for j in CHEAP if not v[j]], len(g)); continue
    rows.append(dict(set=u['set'], id=u['task'], strong=','.join(sorted(g.judge)), **{f'c_{k}': np.mean([v[j][k] for j in CHEAP]) for k in MEAS}, **{f's_{k}': float(g[k].mean()) for k in MEAS}, **{f'o_{k}': float(g['our_' + k].mean()) for k in MEAS}, **{f'{j}_{k}': v[j][k] for j in CHEAP for k in MEAS}))
T = pd.DataFrame(rows); g = C.rng(91); I = g.integers(0, len(T), (C.NB, len(T))); one = lambda x: dict(est=float(x.mean()), ci=C.ci(x.to_numpy()[I].mean(1)))
R = dict(pieces=len(T), everyday=int((T.set == 'everyday').sum()), all={k: dict(cheap=one(T['c_' + k]), strong=one(T['s_' + k]), ours=one(T['o_' + k]), minus_strong=one(T['c_' + k] - T['s_' + k]), minus_ours=one(T['c_' + k] - T['o_' + k]), strong_minus_ours=one(T['s_' + k] - T['o_' + k])) for k in MEAS},
         judges={j: {k: dict(est=float(T[f'{j}_{k}'].mean()), minus_strong=float((T[f'{j}_{k}'] - T['s_' + k]).mean())) for k in MEAS} for j in CHEAP}, rank={k: dict(cheap=C.spearman(T['c_' + k], T['s_' + k]), ours=C.spearman(T['o_' + k], T['s_' + k])) for k in MEAS})
json.dump(R, open(X / 'same18.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    print(R['pieces'], 'pieces,', R['everyday'], 'everyday')
    for k, v in R['all'].items(): print(k, {a: (round(b['est'], 2), [round(x, 2) for x in b['ci']]) for a, b in v.items()}, 'rank', R['rank'][k])
    for j, v in R['judges'].items(): print(j, {k: (round(b['est'], 2), round(b['minus_strong'], 2)) for k, b in v.items()})
