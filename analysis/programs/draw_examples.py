"""Draws mistakes to quote, at random and before anybody has read them: for each kind of mistake the first few everyday assignments in the order of a hash, with the first mistake of that kind that matters. usage: draw_examples.py <data dir> [how many]"""
import hashlib, json, pathlib, sys, pandas as pd
JOB = {k: v['title'] for k, v in json.load(open('/mnt/shared/data/onet31.json'))['occ'].items()}
X = pathlib.Path(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 4
P = pd.read_csv(X / 'pieces.csv'); P = P[(P.layer == 'everyday') & (P.variant == 'careful') & (P.grading == 1)].set_index('id'); M = pd.read_csv(X / 'mistakes.csv'); M = M[(M.layer == 'everyday') & (M.variant == 'careful') & (M.grading == 1) & (M.matters == 1)]
h = lambda i: hashlib.sha1(f'example{i}'.encode()).hexdigest(); text = next(c for c in ('what', 'text') if c in M); L = []
for k, d in M.groupby('kind'):
    for i in sorted(d.id.unique(), key=h)[:N]: r = d[d.id == i].iloc[0]; p = P.loc[i]; L.append(dict(kind=k, id=i, job=JOB[p.occ], title=p.title, deliverable=p.deliverable, what=r[text])); print(f'[{k}] {i} {p.title} | {p.deliverable}\n     {r[text]}')
pd.DataFrame(L).to_csv(X / 'examples_drawn.csv', index=False)
