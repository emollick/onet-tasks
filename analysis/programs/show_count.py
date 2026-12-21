"""Can the confirmed mistakes be shown? Counted from the answers of show.py (point 2 of the plan of 2026-12-13, 20:28 UTC, additions.md).
usage: show.py count <results folder>    needs data/show/shown.jsonl and the codes of evidence.py -> show.json
A mistake is shown if the agent with the files open finds the fault there and gives at least one quote whose words (or all of whose numbers) a program finds in the file that the agent named. Strictly: if all of its quotes are found there. Nothing that could not be found counts, also where the file holds a drawing that no program can read.
n        pieces and mistakes, by source, and how many were drawn from how many
quotes   where the quoted words were
there    of these mistakes, the share that is there for the agent
both     of those that both coders had called demonstrable from our checker's words alone: the share that is shown, and strictly
agree    with the files open, how often the agent settles a mistake in the way that a coder had said (one of five codes, and demonstrable or not; the mean over the two coders)
shown    the share of these mistakes that is demonstrable for the agent and shown, by source, beside the coders' share for the same mistakes
Intervals: pieces drawn again."""
import collections, json, pathlib, sys, numpy as np, pandas as pd, core as C
X = pathlib.Path(sys.argv[2]); H = pathlib.Path('/home/study/paper/data'); rd = lambda f: [json.loads(l) for l in (H / f).read_text().splitlines() if l.strip()]; DEM = ('sum', 'given', 'inside'); NAME = {('everyday', 'careful'): 'everyday', ('hard', 'careful'): 'demanding', ('gdpval', 'professional'): 'professional', ('gdpval', 'claude-opus-5-6'): 'new'}
I = {(r['src'], int(r['id']), r['v'], int(r['n'])): r['key'] for r in rd('evidence/items.jsonl')}; K = {}; [K.setdefault(r['key'], {}).setdefault(r['coder'], r['code']) for r in rd('evidence/codes.jsonl')]; S = json.loads((H / 'show/sample.json').read_text()); rows, seen = [], set()
for a in rd('show/shown.jsonl'):
    w = (a['of'][0], int(a['of'][1]), a['of'][2])
    if w in seen: continue
    seen.add(w)
    for x in a['items']: k = K[I[(*w, x['n'])]]; f = [q['found'] for q in x['quotes']]; ok = [v in ('file', 'numbers') for v in f]; rows.append(dict(src=NAME[w[0], w[2]], piece='/'.join(map(str, w)), there=x['there'], by=x['settled_by'], a=k['a'], b=k['b'], quotes=len(f), found=sum(ok), shown=bool(x['there'] and any(ok)), strict=bool(x['there'] and ok and all(ok)), marks=f))
D = pd.DataFrame(rows); u, ix = np.unique(D.piece, return_inverse=True); W = np.stack([np.bincount(z, minlength=len(u)) for z in C.rng(170).integers(0, len(u), (C.NB, len(u)))]).astype(float)
def share(v, k=None):
    """share of True among the mistakes in k"""
    v = np.asarray(v, float); k = np.ones(len(D), bool) if k is None else np.asarray(k, bool); a, b = np.bincount(ix[k], v[k], len(u)), np.bincount(ix[k], minlength=len(u)).astype(float); return dict(est=float(a.sum() / b.sum()), ci=C.ci((W @ a) / (W @ b)), k=float(a.sum()), n=int(b.sum()))
d = lambda c: D[c].isin(DEM); both = d('a') & d('b'); R = dict(n=dict(pieces=len(u), asked=len(S['ask']), mistakes=len(D), of=S['of'], by={s: dict(pieces=int(q.piece.nunique()), mistakes=len(q)) for s, q in D.groupby('src')}), quotes=(lambda c: dict(n=sum(c.values()), **{k: v / sum(c.values()) for k, v in c.items()}))(collections.Counter(f for m in D.marks for f in m)), there=share(D.there), false=int((~D.there).sum()))
R['both'] = dict(shown=share(D.shown, both), strict=share(D.strict, both), demonstrable=share(d('by'), both)); R['any'] = dict(shown=share(D.shown), strict=share(D.strict)); R['agree'] = dict(code=share(((D.by == D.a).astype(float) + (D.by == D.b)) / 2), demonstrable=share(((d('by') == d('a')).astype(float) + (d('by') == d('b'))) / 2), coders=share(D.a == D.b), coders_demonstrable=share(d('a') == d('b')))
R['shown'] = {s: dict(open=share(d('by') & D.shown, k), open_said=share(d('by'), k), words=share((d('a').astype(float) + d('b')) / 2, k)) for s, k in [('all', None), *((s, D.src == s) for s in NAME.values() if (D.src == s).any())]}; R['held'] = dict(shown=R['both']['shown']['est'] >= .9, same=R['agree']['code']['est'] >= .8); json.dump(R, open(X / 'show.json', 'w'), indent=1, default=float); f = lambda v: {k: f(x) for k, x in v.items()} if isinstance(v, dict) else [f(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, float) else v
for k, v in f(R).items(): print(k, json.dumps(v, default=str))
