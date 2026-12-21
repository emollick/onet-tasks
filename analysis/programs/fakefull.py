"""A full-size folder with meaningless results, to try every program before the real one exists: each of the 5,327 statements gets the results of some finished task drawn at random, and about 1,200 statements (those that have a demanding one now, and others) get the results of some demanding one.
usage: fakefull.py <folder with the tables of the finished tasks> <new folder>"""
import sys, json, pathlib, shutil, numpy as np, pandas as pd
A, B = map(pathlib.Path, sys.argv[1:3]); B.mkdir(parents=True, exist_ok=True); P = pathlib.Path('/mnt/shared'); T = {int(t['id']): t for t in json.load(open(P / 'data/onet31.json'))['tasks']}; order = [int(i) for i in json.load(open(P / 'code/order.json'))]; r = np.random.default_rng(11)
F = {n: pd.read_csv(A / f'{n}.csv', low_memory=False) for n in ('pieces', 'times', 'mistakes', 'todo', 'hours', 'cards', 'kinds')}; own = F['pieces'][(F['pieces'].variant == 'careful') & (F['pieces'].grading == 1)]; give = []
for lay, ids in (('everyday', order), ('hard', sorted(set(int(i) for i in own[own.layer == 'hard'].id) | {order[k] for k in r.choice(len(order), 900, replace=False)}))):
    d = own[own.layer == lay].id.unique(); t = set(F['times'][F['times'].layer == lay].id) & set(F['kinds'][F['kinds'].layer == lay].id); d = np.array([i for i in d if i in t]); give.append(pd.DataFrame(dict(layer=lay, new=ids, id=r.choice(d, len(ids)))))
G = pd.concat(give)
for n, d in F.items():
    g = d[d.layer == 'gdpval']; e = G.merge(d[d.layer != 'gdpval'], on=['layer', 'id'], how='inner').drop(columns='id').rename(columns=dict(new='id'))
    if 'occ' in e: e['occ'] = e.id.map(lambda i: T[i]['occ'])
    if 'fam' in e: e['fam'] = e.occ.str[:2]
    pd.concat([e, g])[d.columns].to_csv(B / f'{n}.csv', index=False)
# some pieces were graded again with the covering note: the grades they had move as in load.py (MOVED), and a new grading 1 comes from some other piece of the same kind
NINE = [900004, 900074, 900076, 900085, 900116, 900139, 900157, 900158, 900177]; AI = ['claude-opus-5-6', 'claude-opus-4-5', 'claude-opus-4-7']; Z = {n: pd.read_csv(B / f'{n}.csv', low_memory=False) for n in ('pieces', 'times', 'mistakes', 'todo')}; pc = Z['pieces'].drop_duplicates(['id', 'layer', 'variant', 'grading']); one = pc[pc.grading == 1]; pairs = []
for lay, v, share in (('everyday', 'careful', .06), ('hard', 'careful', .06), *(('gdpval', v, None) for v in AI)):
    c = one[(one.layer == lay) & (one.variant == v)].id.to_numpy(); w = np.array([i for i in NINE if i in set(c)]) if share is None else r.choice(c, int(share * len(c)), replace=False); pairs += [(lay, v, int(i), int(j)) for i, j in zip(w, r.choice(np.setdiff1d(c, w), len(w), replace=False))]
G2 = pd.DataFrame(pairs, columns=['layer', 'variant', 'id', 'giver'])
for n, d in Z.items():
    it = set(zip(G2.layer, G2.id)) ; k = np.array([(a, b) in it and not (a == 'gdpval' and v == 'professional') for a, b, v in zip(d.layer, d.id, d.variant)], bool); new = G2.merge(d[d.grading == 1].rename(columns=dict(id='giver')), on=['layer', 'variant', 'giver'], how='inner').drop(columns='giver'); o = d.copy()
    o.loc[k, 'grading'] = o.grading[k].map({1: 3, 2: 4, 0: -4, -1: -3})
    for c in ('occ', 'fam'):
        if c in new: new[c] = new.id.map(dict(zip(pc.id, pc[c]))).astype(o[c].dtype)
    pd.concat([o, new])[d.columns].to_csv(B / f'{n}.csv', index=False)
print(len(G2), 'pieces with a second set of grades')
shutil.copy(A / 'left_out.csv', B / 'left_out.csv'); (B / 'MEANINGLESS').write_text('Results drawn at random from other tasks. For trying the programs only.\n'); print({n: len(pd.read_csv(B / f'{n}.csv', low_memory=False)) for n in F})
