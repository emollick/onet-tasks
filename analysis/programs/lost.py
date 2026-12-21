"""Messages to the client that our own program lost (found by the agent that runs the project on the afternoon of 2026-12-12, counted here since 18:08 UTC the same day).
A worker can end its turn while a command of its own still runs. When the command has ended it is told, it answers with a line or two, and the program that runs the agents kept only that last answer instead of the message that had come with the files. The graders took the answer for the message.
usage: lost.py <results folder> [--loop DIR]      -> lost.json, lost.csv (layer, id, tokens)
The sign is that of the map (the run's code/build2.py): the last turn wrote fewer than 3,000 tokens, where a piece of work takes tens of thousands. On 2026-12-12 the 8,912 messages that were there were searched for words about a notice, a background command or a note "above": every message under that limit is such an answer, and no other one is.
level     by kind of work: pieces, lost, and most: by so much the share that needs no human effort could be higher if the right message had cleared every one of them
repair    the revised versions of the repair test that lost theirs (under 150 words, and under 40% of the message of the version before). everyday: the level after two rounds without that piece. third: the third round against the second if that piece had come back faultless, drawn as in repair.py, and whether the third would then be clearly better"""
import argparse, json, pathlib, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--loop', default='/mnt/shared/loop'); A = ap.parse_args(); X, L = pathlib.Path(A.data), pathlib.Path(A.loop); LIMIT = 3000; d = S.Data(X, prefix=False); R = dict(level={}); T = []
for n, g in dict(everyday=d.E, demanding=d.Q, gdpval=d.G[S.ML].reset_index()).items():
    g = g[g.out.notna()]; q = g[g.out < LIMIT]; R['level'][n] = dict(pieces=len(g), lost=len(q), most=float((q.none != 1).sum() / len(g))); T += [dict(layer=n, id=int(i), tokens=int(o)) for i, o in zip(q.id, q.out)]
R['lost'] = sum(x['lost'] for x in R['level'].values()); R['pieces'] = sum(x['pieces'] for x in R['level'].values()); R['most'] = max(x['most'] for x in R['level'].values()); js = lambda f: json.loads(f.read_text()) if f.exists() else None
if (X / 'repair_pieces.csv').exists():
    P = pd.read_csv(X / 'repair_pieces.csv'); n, found = 0, []; BEFORE = dict(A='O', T='O', F1='O', F2='F1', F3='F2')
    for lv in ('everyday', 'demanding'):
        for i in P[P.level == lv].id.unique():
            V = (js(L / lv / 'r' / f'{i}.json'))['versions'] | {k: v for k, v in ((js(L / 'third' / lv / 'r' / f'{i}.json') or {}).get('versions') or {}).items() if k == 'F3'}
            for v, x in V.items():
                if v == 'O' or x.get('same', v) != v: continue
                n += 1; b = V[BEFORE[v]]; b = V[b['same']] if b.get('same') in V else b
                if x['words'] < 150 and x['words'] < .4 * b['words']: found.append([lv, v, int(i), x['words']])
    r = R['repair'] = dict(versions=n, lost=found); out = lambda lv: [x[2] for x in found if x[0] == lv]; q = P[(P.level == 'everyday') & (P.version == 'F2') & ~P.id.isin(out('everyday'))]; r['everyday'] = dict(pieces=len(q), free=float(q.free.mean()), matter=float(q.matter.mean()))
    t = P[P.level == 'demanding, third round']
    if len(t):
        a, b = (t[t.version == v].reset_index(drop=True) for v in ('F2', 'F3')); assert list(a.id) == list(b.id); m = len(a); W = np.stack([np.bincount(ix, minlength=m) for ix in C.rng(202).integers(0, m, (C.NB, m))]).astype(float); bad = b.id.isin(out('demanding')); e = lambda x: dict(est=float(np.mean(x)), ci=C.ci(C.wmean(x, W)))
        f, k = np.where(bad, 1., b.free), np.where(bad, 0., b.matter); r['third'] = dict(pieces=m, free=float(f.mean()), matter=float(k.mean()), diff=dict(free=e(f - a.free), matter=e(k - a.matter)), as_counted=dict(free=e(b.free - a.free), matter=e(b.matter - a.matter))); z = r['third']['diff']; r['third']['better'] = bool(z['free']['ci'][0] > 0 or z['matter']['ci'][1] < 0)
(X / 'lost.json').write_text(json.dumps(R, indent=1)); pd.DataFrame(T, columns=['layer', 'id', 'tokens']).to_csv(X / 'lost.csv', index=False); print(json.dumps(R, indent=1))
