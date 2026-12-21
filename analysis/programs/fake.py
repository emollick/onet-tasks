"""An invented data set in the format of load.py, with known effects, to test analyse.py. usage: fake.py <out dir> [share finished]"""
import json, sys, pathlib, numpy as np, pandas as pd
o = pathlib.Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True); fin = float(sys.argv[2]) if len(sys.argv) > 2 else 1.; r = np.random.default_rng(7); P = pathlib.Path('/mnt/shared')
D = json.load(open(P / 'data/onet31.json')); T = {int(t['id']): t for t in D['tasks']}; ORDER = json.load(open(P / 'code/order.json')); KIND = ['calc', 'plan', 'judge', 'write', 'draw', 'code', 'record']; KE = dict(calc=0, plan=0, judge=1, write=1, draw=-8, code=0, record=4); rows, mk, kd = [], [], []
of = {c: r.normal(0, 3) for c in {T[int(i)]['occ'] for i in ORDER}}; ff = {}
def piece(i, layer, variant, grading, occ, true, hours, noise=5):
    s = int(np.clip(round(true + r.normal(0, noise)), 0, 100)); pm = 1 / (1 + np.exp((true - 70) / 8)); n = int(r.random() < pm) * (1 + r.poisson(.5)); g = 5 if s > 75 else 4 if s > 50 else 3 if s > 30 else 2
    rows.append(dict(id=i, layer=layer, variant=variant, grading=grading, occ=occ, fam=occ[:2], grade=g, better=100 - s, standing=s, grades=f'{g} {g} {g}', betters='', matter=int(n > 0), n_matter=n, n_mistakes=n + r.poisson(1), reports=5, upheld=3, hours=hours, secs=900 * hours ** .3, out=30000, cost=2., tries=1, models='claude-opus-5-6', ext='.xlsx', inext='.csv', ans_agree=4, ans_right=0, ans_wrong=0, ans_none=0, asp='1 1 1 1 1', title='x', deliverable='y'))
    mk.extend(dict(id=i, layer=layer, variant=variant, grading=grading, occ=occ, n=k + 1, matters=1, kind='fact or figure', what='w') for k in range(n))
for k, i in enumerate(ORDER):
    i = int(i)
    if r.random() > (1 if k < fin * len(ORDER) else 0) * .998: continue
    c = T[i]['occ']; ff.setdefault(c[:2], r.normal(0, 2)); h = float(np.round(np.exp(r.normal(1, .7)), 1)); z = float(D['occ'][c].get('zone') or 3); kn = KIND[r.integers(7)]; t = 80 + ff[c[:2]] + of[c] - 1.5 * np.log2(h) - 1. * (z - 3) + KE[kn] + r.normal(0, 8); kd.append(dict(id=i, layer='everyday', kind=kn)); piece(i, 'everyday', 'careful', 1, c, t, h)
    if i % 40 == 0: piece(i, 'everyday', 'careful', 2, c, t, h); piece(i, 'everyday', 'hurried', 1, c, t - 25, h); piece(i, 'everyday', 'sabotaged', 1, c, t - 15, h)
    if (P / f'run1/t/{i}.tar.zst').exists() if k < 900 else False: piece(i, 'hard', 'careful', 1, c, t - 10, 12.); kd.append(dict(id=i, layer='hard', kind=kn))
code = {x['title']: c for c, x in D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'
for g in [g for g in json.load(open(P / 'code/gdpval.json'))][:98]:
    c = code[g['occ']]; b = 45 + r.normal(0, 12)
    for v, s in (('professional', 0), ('claude-opus-4-5', 14), ('claude-opus-4-7', 24), ('claude-opus-5-6', 35)): piece(g['id'], 'gdpval', v, 1, c, b + s + r.normal(0, 8), 5.)
pd.DataFrame(rows).to_csv(o / 'pieces.csv', index=False); pd.DataFrame(mk).to_csv(o / 'mistakes.csv', index=False); pd.DataFrame(kd).to_csv(o / 'kinds.csv', index=False); pd.DataFrame(dict(id=range(300), size=['serious', 'moderate', 'moderate'] * 100, found=r.random(300) < .8, found_matters=r.random(300) < .7)).to_csv(o / 'planted.csv', index=False); print(len(rows), 'pieces')
