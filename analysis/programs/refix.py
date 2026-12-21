"""How long would it take to put right every mistake that matters, with the list of our checker in hand and with the longer one of a neutral judge? (Written on 2026-12-13, before any of these answers was seen: additions.md of that evening, point 4.)
usage: refix.py ask <results folder> [--conc 8]    three agents for each piece and each list, each alone, with the words of the run (judge5.py of the shared code folder) -> data/refix/fix.jsonl
       refix.py count <results folder>             -> refix.json, refix_pieces.csv in the results folder
Who: the 70 everyday and the 60 demanding pieces on which a strong model of another company ruled on the reports of six inspectors (neutral.py), all with the AI's message. The list is what it confirmed as a mistake that matters, and beside it what our own checker confirmed on the same pieces.
Until now the repair of listed mistakes had been priced only where our judges left nothing to do although one was on the list. Where they left something, their own minutes counted, whatever was on the list. Here every list is priced whole.
count:
  all      minutes for everything on the list (the middle of three sums, never more than the hours from scratch; 0 where the list is empty), per piece and as a share of the hours of these pieces. By list
  rule     the same pieces by the rule of the paper: what the middle one of three judges leaves with the list in hand, and where that is nothing although a mistake that matters is on the list, the minutes for the list
  each     minutes for one mistake that matters, by list
  earlier  for the pieces that had been priced before with the same list: both answers side by side
  whole    the hours saved on all assignments if what is left is larger than ours by the factor that the neutral list has on these pieces
Intervals: pieces drawn again."""
import argparse, asyncio, hashlib, json, pathlib, statistics as st, sys
H = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(H), '/mnt/shared/code']
ap = argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('data'); ap.add_argument('--conc', type=int, default=8); A = ap.parse_args(); X = pathlib.Path(A.data); HOME = pathlib.Path('/mnt/shared/outside'); ST = pathlib.Path('/home/study/paper/data/refix'); ST.mkdir(parents=True, exist_ok=True)
PLACE = dict(everyday=('everyday_msg', 'everyday_msg', 'neutral_message_pieces.csv'), hard=('demanding', 'demanding_msg', 'neutral_demanding_pieces.csv')); js = lambda f: json.loads(f.read_text()) if f.exists() else None
import pandas as pd


def lists():
    """{(level, id): {neutral: [texts], ours: [texts]}} of the mistakes that matter"""
    m = pd.read_csv(X / 'mistakes.csv', low_memory=False, keep_default_na=False); m = m[(m.grading == 1) & (m.matters == 1) & (m.variant == 'careful')]; ours = {k: [r.what for r in q.sort_values('n').itertuples()] for k, q in m.groupby(['layer', 'id'])}; L = {}
    for l, (home, s, f) in PLACE.items():
        P = pd.read_csv(X / f).set_index('id'); U = {int(u['task']): u for u in js(HOME / home / 'neutral/plan.json')['units']}
        for i, p in P.iterrows():
            c = js(HOME / home / f"neutral/answers/{U[i]['referee']}/{s}/{i}/real/referee/c.json"); a = dict(neutral=[x['what'] for x in c['mistakes'] if x['matters']] if c else [], ours=ours.get((l, i), [])); assert (len(a['neutral']), len(a['ours'])) == (p.neutral, p.ours), (l, i); L[l, i] = a
    return L


def ask():
    keep, sys.argv = sys.argv, ['search.py', 'none', str(X), '--conc', str(A.conc)]; import search as Se; sys.argv = keep; import judge5 as J5
    from runagent import run_agent
    Se.ST, L = ST, lists(); Se.CODE = hashlib.sha1((J5.SYSTEM + J5.prompt(dict(title='T', desc='D'), 'L', ['a', 'b'], True) + json.dumps(J5.SCHEMA)).encode()).hexdigest()[:10]
    async def price(w, words, j, run):
        which, B = j[:-1], L[w[0], w[1]][j[:-1]]; n = len(B)
        if not n: return dict(list=which, n=0, fixes=[])
        for _ in range(4):
            r = await run_agent(J5.prompt(dict(title=words['title'], desc=words['desc']), words['listing'], B, Se.D.LINE in words['folder']), system=J5.SYSTEM, effort='high', schema=J5.SCHEMA, tag=f"refix:{':'.join(map(str, w))}:{j}", **run)
            if r and r['ok'] and set(r['rec']['models']) <= {'claude-opus-5-6'} and J5.sound(r['structured'], n): return dict(list=which, n=n, fixes=sorted(r['structured']['fixes'], key=lambda x: x['mistake']), secs=round(r['secs']))
        print('no answer', w, j, flush=True)
    asyncio.run(Se.work('fix', [(l, i, 'careful') for l, i in L], price, [f'{k}{n}' for k in ('neutral', 'ours') for n in (1, 2, 3)]))


def count():
    import numpy as np, core as C, sample as S
    L, V = lists(), {}; d = S.Data(X); T = {l: q[q.left.notna()].set_index('id') for l, q in (('everyday', d.E), ('hard', d.Q))}; out, rows = {}, []      # left: by the rule of the paper, with the minutes for what our judges had let pass
    for r in map(json.loads, (ST / 'fix.jsonl').read_text().splitlines()): V.setdefault((*r['of'][:2], r['list']), {})[r['judge']] = sum(x['minutes'] for x in r['fixes'])
    for l, (home, s, f) in PLACE.items():
        P = pd.read_csv(X / f)
        for p in P.itertuples():
            o = dict(layer=l, id=p.id, occ=p.occ, kind=p.kind, minutes=p.person * 60, n_neutral=int(p.neutral), n_ours=int(p.ours))
            for k in ('neutral', 'ours'):
                v = V.get((l, p.id, k), {}); o[f'all_{k}'] = min(p.person * 60, st.median(v.values())) if len(v) == 3 else np.nan; o[f'votes_{k}'] = ' '.join(map(str, v.values()))
            q = HOME / home / f'neutral/left/{s}/{p.id}'; t = [js(q / f't{k}.json') for k in (1, 2, 3)]; mins = lambda a: 0. if a['left'] == 'nothing' else p.person * 60 if a['left'] == 'start again' else min(p.person * 60, float(sum(float(x['minutes']) for x in a['todo'])))
            if all(t):
                z = st.median(map(mins, t)); fx = [js(q / f'f{k}.json') for k in (1, 2, 3)]; old = st.median(sum(x['minutes'] for x in a['fixes']) for a in fx) if all(fx) else np.nan; o |= dict(earlier=old, left_neutral=z if z > 0 or p.neutral == 0 else min(p.person * 60, old))
            o['left_ours'] = float(T[l].left[p.id]); rows.append(o)
    D = pd.DataFrame(rows)
    for l, q in D.groupby('layer'):
        n = len(q); W = np.stack([np.bincount(i, minlength=n) for i in C.rng(131).integers(0, n, (C.NB, n))]).astype(float); h = q.minutes.to_numpy(float); o = dict(n=n, hours=float(h.sum() / 60), missing=int(q[['all_neutral', 'all_ours']].isna().any(axis=1).sum())); pair = lambda e, b: dict(est=float(e), ci=C.ci(b))
        def two(a, b):      # the two lists side by side: minutes per piece, hours saved, and how many times as much is left
            a, b = q[a].to_numpy(float), q[b].to_numpy(float); ok = ~(np.isnan(a) | np.isnan(b)); a, b, hh, w = a[ok], b[ok], h[ok], W[:, ok]; s = w @ hh; r = dict(n=int(ok.sum()))
            for k, v in (('neutral', a), ('ours', b)): r[k] = dict(left=pair(v.mean(), (w @ v) / w.sum(1)), median=float(np.median(v)), saved=pair(1 - v.sum() / hh.sum(), 1 - (w @ v) / s), half=float((v <= 30).mean()))
            r['less_saved'] = pair((a.sum() - b.sum()) / hh.sum(), (w @ (a - b)) / s); r['times'] = pair(a.sum() / b.sum(), (w @ a) / (w @ b)); return r
        o['all'], o['rule'] = two('all_neutral', 'all_ours'), two('left_neutral', 'left_ours'); o['each'] = {k: float(q[f'all_{k}'].sum() / q[f'n_{k}'][q[f'all_{k}'].notna()].sum()) for k in ('neutral', 'ours')}
        e = q[q.earlier.notna() & q.all_neutral.notna()]; o['earlier'] = dict(n=len(e), was=float(e.earlier.mean()), now=float(e.all_neutral.mean()), rho=float(C.spearman(e.earlier, e.all_neutral)['est'] if isinstance(C.spearman(e.earlier, e.all_neutral), dict) else C.spearman(e.earlier, e.all_neutral))) if len(e) > 3 else None
        share = float(T[l].left.sum() / (T[l].person * 60).sum()); o['whole'] = dict(ours=1 - share, **{k: pair(1 - share * o[k]['times']['est'], [1 - share * x for x in o[k]['times']['ci']]) for k in ('all', 'rule')})
        out[l] = o
    D.to_csv(X / 'refix_pieces.csv', index=False); json.dump(out, open(X / 'refix.json', 'w'), indent=1); show = lambda v: {k: show(x) for k, x in v.items()} if isinstance(v, dict) else [show(x) for x in v] if isinstance(v, list) else round(v, 3) if isinstance(v, float) else v; print(json.dumps(show(out), indent=1))


if __name__ == '__main__': ask() if A.what == 'ask' else count()
