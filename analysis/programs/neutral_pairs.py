"""The same neutral judge for the professionals' work and the AI's on GDPval's requests (planned on 2026-12-13 at 20:28 UTC, additions.md, point 7, before anybody had been asked; this count is made from the raw answers).
usage: neutral_pairs.py <results folder> [--home DIR] [--order FILE]    -> neutral_pairs.json, neutral_pairs_pieces.csv        DIR: /mnt/shared/outside/gdp_pairs (its plan.md says how the answers were made)
Who: the 93 requests of GDPval on which our own graders had marked both pieces, in an order drawn by a hash. Both pieces of a request went through the procedure of everyday work: the reports of six inspections (two of ours, two from each of two outside judges) mixed, without names, before a strong model of a third company. The money may end before the sixtieth. Counted are the requests from the first one up to the last one before the first gap, and beside them all that are complete.
lists    mistakes that matter per piece by our normal list (ours), by our own checker's ruling on all six inspections (pooled), and by the neutral judge (neutral), for professionals and AI, and the share of pieces without one
less     the professionals' number less the AI's, request by request, and on how many requests either side has more
passes   the share that passes: nothing left to do for the middle one of our three judges with that list in hand, and no mistake that matters on it
upheld   of the reports of a mistake that matters, the share that stands before the neutral judge and before our checker, by who reported it and whose work it was
down     how many of the outside inspectors' reports of a mistake that matters the neutral judge and our checker turn down, per piece
beyond   the neutral judge's list less our checker's on the same reports, per piece
spared   does our checker turn down more on the AI's side? Of the outside reports of a mistake that matters that the neutral judge upholds, the share that our checker turns down, for both sides, the distance between the two, the shares that each of the two turns down of all of them (share), and how much readier our checker is on the AI's side than on the professionals', in odds, set against the same for the neutral judge (odds). Added on 14 December, 03:40 UTC, after the result was known
left     minutes of repair with the list in hand, and where our judges leave nothing although a mistake that matters is on it, the minutes for the list
content  the neutral judge's list without the mistakes that are only about how a file prints or looks. An agent that had no part in the grading marked them (looks.json); some of them are true only of our pictures of the professionals' files, which were made with another program and other fonts
sample   our own count on these requests and on all 93
Intervals: requests drawn again."""
import argparse, json, pathlib, statistics as st, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--home', default='/mnt/shared/outside/gdp_pairs'); ap.add_argument('--order', default='/mnt/shared/paper/plan/neutral_pairs.json'); A = ap.parse_args(); X, D = pathlib.Path(A.data), pathlib.Path(A.home); js = lambda f: json.loads(f.read_text()) if f.exists() else None
U = json.load(open(A.order)); U = U['units'][:U['most']]; G = S.Data(X).G; SIDE = dict(professional=('gdp_human', 'human', S.PEOPLE), ai=('gdp_real', 'real', S.ML)); big = lambda c: float(sum(bool(m['matters']) for m in c['mistakes'])); LISTS = ('ours', 'pooled', 'neutral'); R = {}
def minutes(t, h): return 0. if t['left'] == 'nothing' else h if t['left'] == 'start again' else min(h, float(sum(float(x['minutes']) for x in t['todo'])))


def piece(u, side):
    """one piece by all three lists; None as long as the neutral judge has not ruled on it"""
    s, v, who = SIDE[side]; i = u['task']; e = G[who].loc[i]; h = float(e.person) * 60; q = js(D / f'neutral/reports/{s}/{i}.json')
    if q is None: return None
    L = q['reports']; c = js(D / f"neutral/answers/{u['referee']}/{s}/{i}/{v}/referee/c.json") if L else dict(mistakes=[], rulings=[]); p = js(D / f'pooled/{s}/{i}/c.json') if L else dict(mistakes=[], rulings=[])
    if c is None: return None
    o = dict(id=i, side=side, occ=e.occ, hours=float(e.person), referee=u['referee'], reports=len(L), ours=float(e.n_matter), ours_passes=float(e.none), ours_left=float(e.left), neutral=big(c), pooled=big(p) if p else np.nan)
    for n, f in (('neutral', D / f'neutral/left/{s}/{i}'), ('pooled', D / f'pooled/{s}/{i}')):
        t = [js(f / f't{k}.json') for k in (1, 2, 3)] if L else []; m = st.median(minutes(x, h) for x in t) if L and all(t) else float(e.left_said) if not L else np.nan; o[f'{n}_passes'] = 0. if o[n] > 0 else float(m == 0) if m == m else np.nan; x = [js(f / f'f{k}.json') for k in (1, 2, 3)]; o[f'{n}_left'] = m if m != 0 or not o[n] > 0 else min(h, float(st.median(sum(y['minutes'] for y in z['fixes']) for z in x))) if all(x) else np.nan
    a, b = ({g['n']: bool(g['real']) for g in x['rulings']} if x else {} for x in (c, p)); assert len(a) == len(L), (side, i); return o, [dict(id=i, side=side, by='ours' if r['by'] == 'ours' else 'outside', who=r['by'], matters=bool(r['matters']), neutral=float(a[k]), pooled=float(b[k]) if k in b else np.nan) for k, r in enumerate(L, 1)]


got = [(u, [piece(u, s) for s in SIDE]) for u in U]; ok = [all(x) for _, x in got]; row = ok.index(False) if False in ok else len(ok); R['n'] = dict(asked=len(U), complete=sum(ok), requests=row, of=len(G[S.ML]))
def count(pick):
    P = pd.DataFrame([o for (_, x), k in zip(got, pick) if k for o, _ in x]); Q = pd.DataFrame([r for (_, x), k in zip(got, pick) if k for _, l in x for r in l]); ids = [u['task'] for (u, _), k in zip(got, pick) if k]; n = len(ids); W = np.stack([np.bincount(i, minlength=n) for i in C.rng(141).integers(0, n, (C.NB, n))]).astype(float); w = W / n; T = {s: P[P.side == s].set_index('id').loc[ids] for s in SIDE}; pair = lambda v: (lambda v: dict(est=float(np.nanmean(v)), ci=C.ci((W @ np.nan_to_num(v)) / (W @ (~np.isnan(v)).astype(float))), n=int((~np.isnan(v)).sum())))(np.asarray(v, float)); r = dict(requests=n, hours=float(T['ai'].hours.median()), referees=dict(T['ai'].referee.value_counts()))
    r['lists'] = {s: {k: dict(per_piece=pair(t[k]), clean=dict(k=int((t[k] == 0).sum()), est=float((t[k] == 0).mean()))) for k in LISTS} for s, t in T.items()}; r['less'] = {k: pair(a := (T['professional'][k] - T['ai'][k]).to_numpy(float)) | dict(professional=int((a > 0).sum()), ai=int((a < 0).sum()), same=int((a == 0).sum())) for k in LISTS}
    r['times'] = {k: (lambda a, b: dict(est=float(np.nanmean(a) / np.nanmean(b)), ci=C.ci((w @ np.nan_to_num(a)) / (w @ np.nan_to_num(b)))))(T['professional'][k].to_numpy(float), T['ai'][k].to_numpy(float)) for k in LISTS}; r['longer'] = {s: (lambda a, b: dict(est=float(a.mean() / b.mean()), ci=C.ci((w @ a) / (w @ b))))(t.neutral.to_numpy(float), t.ours.to_numpy(float)) for s, t in T.items()}
    r['passes'] = {s: {k: pair(t[f'{k}_passes']) | dict(k=int(t[f'{k}_passes'].sum())) for k in LISTS} for s, t in T.items()}; r['left'] = {s: {k: pair(t[f'{k}_left']) for k in LISTS} for s, t in T.items()}; r['less_left'] = {k: pair(T['professional'][f'{k}_left'].to_numpy(float) - T['ai'][f'{k}_left'].to_numpy(float)) for k in LISTS}
    z = Q[Q.matters]; at = {i: j for j, i in enumerate(ids)}; r['upheld'] = {}
    for s in SIDE:
        for b in ('ours', 'outside'):
            q = z[(z.side == s) & (z.by == b)]; ix = q.id.map(at).to_numpy()
            def up(c): v = q[c].to_numpy(float); g = ~np.isnan(v); return dict(est=float(v[g].mean()), k=int(v[g].sum()), n=int(g.sum()), ci=C.ci((W @ np.bincount(ix[g], v[g], n)) / (W @ np.bincount(ix[g], minlength=n).astype(float)))) if g.any() else None
            r['upheld'].setdefault(s, {})[b] = dict(neutral=up('neutral'), checker=up('pooled'), per_piece=len(q) / n)
    q = z[z.by == 'outside']; r['down'] = {s: {c: (lambda g: pair(np.bincount(g.id.map(at), 1 - g[c], n)))(q[(q.side == s) & q[c].notna()]) for c in ('neutral', 'pooled')} for s in SIDE}; r['beyond'] = {s: pair(t.neutral - t.pooled) for s, t in T.items()}
    def off(g, c): v = np.bincount(g.id.map(at), 1 - g[c], n).astype(float); m = np.bincount(g.id.map(at), minlength=n).astype(float); return v, m      # reports turned down and all reports, request by request
    q = q[q.pooled.notna()]; z1 = {s: {c: off(q[q.side == s], c) for c in ('neutral', 'pooled')} for s in SIDE}; z2 = {s: off(q[(q.side == s) & (q.neutral == 1)], 'pooled') for s in SIDE}; sh = lambda v, m: (v.sum() / m.sum(), (W @ v) / (W @ m)); h = {s: sh(*z2[s]) for s in SIDE}; od = lambda v, m: (v + .5) / (m - v + .5); lean = lambda f: (od(*f(z1['ai']['pooled'])) / od(*f(z1['professional']['pooled']))) / (od(*f(z1['ai']['neutral'])) / od(*f(z1['professional']['neutral'])))
    r['spared'] = dict({s: dict(est=float(h[s][0]), ci=C.ci(h[s][1]), k=int(z2[s][0].sum()), n=int(z2[s][1].sum())) for s in SIDE}, gap=dict(est=float(h['ai'][0] - h['professional'][0]), ci=C.ci(h['ai'][1] - h['professional'][1])), share={s: {c: dict(est=float(sh(*z1[s][c])[0]), ci=C.ci(sh(*z1[s][c])[1])) for c in ('neutral', 'pooled')} for s in SIDE}, odds=dict(est=float(lean(lambda x: (x[0].sum(), x[1].sum()))), ci=C.ci(lean(lambda x: (W @ x[0], W @ x[1])))))
    if LOOKS:
        c = {s: (T[s].neutral - pd.Series([sum(m[0] == SIDE[s][1] and m[1] == i for m in LOOKS) for i in ids], ids)).to_numpy(float) for s in SIDE}; mine = [m for m in LOOKS if m[1] in at]; r['content'] = {s: pair(v) for s, v in c.items()} | dict(less=pair(c['professional'] - c['ai']), marks={s: sum(m[0] == SIDE[s][1] for m in mine) for s in SIDE}, conversion=sum(m[3] == 'conversion' for m in mine))
    return r, P
LOOKS = (js(D / 'looks.json') or {}).get('marks', []); FIRST = 26      # so many had both pieces judged when the money ran out on 13 December, and were counted then
main, P = count([k < row for k in range(len(U))]); R |= main; R['all complete'] = count(ok)[0] if sum(ok) > row else None; R['first'] = count([k < FIRST for k in range(len(U))])[0] if row > FIRST else None
a, b = (G[w].loc[[i for i in G[S.ML].index]] for w in (S.PEOPLE, S.ML)); z = set(P.id); v = (a.n_matter - b.n_matter).to_numpy(float); R['sample'] = dict(here=float(np.mean([x for x, i in zip(v, b.index) if i in z])), all=float(v.mean()), hours_here=float(b.person[b.index.isin(z)].median()), hours_all=float(b.person.median())); R['held'] = bool(R['less']['neutral']['ci'][0] > 0); P.to_csv(X / 'neutral_pairs_pieces.csv', index=False); json.dump(R, open(X / 'neutral_pairs.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    f = lambda v: {k: f(x) for k, x in v.items()} if isinstance(v, dict) else [f(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    for k, v in f(R).items(): print(k, json.dumps(v, default=str))
