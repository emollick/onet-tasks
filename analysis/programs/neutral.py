"""Whose mistakes are real? A neutral judge on everybody's reports (exploratory: written at 11:50 UTC on 11 December, after the thread that runs the outside judges had reported its own count; this one is made from the raw answers).
usage: neutral.py <results folder> [--neutral DIR] [--outside DIR] -> neutral.json, neutral_pieces.csv        DIR holds referee/ and pooled/ of /mnt/shared/outside
Who: the everyday assignments of fromscratch.py in their random order, up to the last one that was reached before the money ran out. For each, six inspections (two by ours, two by each of two outside judges) were mixed and put without names before our own checker (pooled) and before a strong model of a company that had made neither the work nor any of the inspections (referee).
upheld   of the reports of a mistake that matters, the share that stands before: the checker of the same side, our checker, the neutral judge. By side and by outside judge
lists    mistakes that matter per piece, and share of pieces without one, on three lists: our normal one, the one our checker made from all six inspections, the neutral judge's. Where nobody reported anything, all three are empty
ratio    neutral list over our normal list
again    what our own judges say with each of these lists in hand: nothing left, minutes, hours saved, how many of 100 would do better
rule     (added on 2026-12-12 with the rule of additions.md, 05:35) the share of pieces that need no human effort, counted with each list: the middle one of our three judges says that nothing is left, and the list has no mistake that matters. said: the middle judge's word alone
rule_message    (everyday only, added on 2026-12-12 at 13:30 UTC, before most of the second gradings were in) the neutral judge never saw the AI's message, but our graders now do. ours: the share that needs no human effort by the grading with the message, on these pieces. neutral: the share that passes that grading AND has no mistake that matters on the neutral judge's list, our judges leaving nothing to do with that list in hand
half     the length at which half of the pieces have no mistake that matters, by our list and by the neutral one, on the same pieces (logistic in log2 of the hours)
pattern  documents, plans and reviews minus calculations and records at the same size, and each doubling of the hours, by both lists
quiet    what the two neutral judges had found when they searched on their own (first round, work by the AI), beside what they uphold here
redo     hours saved if a piece with a mistake that matters is done again by a person, with a review of every piece that takes 27% of the hours, by both lists
Intervals: pieces drawn again, 5,000 times. For the shares in rule and the pieces without a mistake in lists: the exact binomial interval where fewer than ten pieces are on either side, because drawing again gives no width at all when none or all of them are (added on 2026-12-12 at 09:15, when the demanding sample had come out at none of 60; nothing in everyday work is that close to an end).
--level demanding (added on 2026-12-12 at 08:05, before any of these answers was read): the same for the demanding versions of the same tasks, from /mnt/shared/outside/demanding (plan.md there) -> neutral_demanding.json, neutral_demanding_pieces.csv. All judges had the AI's message there, so our side is the grading with the message. What our own checker says about all six inspections (pooled) is used where it is there
--level everyday_msg (written on 2026-12-12 at 16:05 UTC, before anybody had been asked): everyday work once more, with six new inspections and a new ruling by the neutral judge, all made with the AI's message, if the money for it is given (plan of the agent who asks them: everyday_msg/plan.md, 11:15 UTC) -> neutral_message.json, neutral_message_pieces.csv. Our side is the grading with the message. files_alone: the same pieces in the first asking (neutral_pieces.csv), with the changes"""
import argparse, collections, json, pathlib, numpy as np, pandas as pd, core as C, sample as S
from scipy import optimize, stats
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--neutral', default='/mnt/shared/outside'); ap.add_argument('--outside', default='/mnt/shared/outside'); ap.add_argument('--level', default='everyday', choices=['everyday', 'demanding', 'everyday_msg']); A = ap.parse_args(); EV, AGAIN = A.level == 'everyday', A.level == 'everyday_msg'; HOME, SET = ('everyday_msg',) * 2 if AGAIN else ('demanding', 'demanding_msg'); X, N, V = pathlib.Path(A.data), pathlib.Path(A.neutral), pathlib.Path(A.outside); R = {}
js = lambda f: json.loads(f.read_text()) if f.exists() else None; d = S.Data(X, first=EV); E = (d.E if EV else d.E[d.E.msg == 1] if AGAIN else d.Q).set_index('id'); sp = lambda s: [float(x) for x in str(s).split()]; big = lambda x: sum(bool(m['matters']) for m in x['mistakes'])
DM = N / HOME; U = js(N / 'referee/plan.json' if EV else DM / 'neutral/plan.json')['units']; rule = lambda u: js(N / f"referee/answers/{u['referee']}/everyday/{u['task']}/real/referee/c.json" if EV else DM / f"neutral/answers/{u['referee']}/{SET}/{u['task']}/real/referee/c.json"); pool = lambda i: N / f'pooled/everyday/{i}' if EV else DM / f'pooled/{SET}/{i}'; left = lambda i: N / f'referee/left/everyday/{i}' if EV else DM / f'neutral/left/{SET}/{i}'; chain = lambda u, j: V / f"votes/{j}/everyday/{u['task']}/real/chain" if EV else V / f"{HOME}/votes/{j}/{SET}/{u['task']}/real/chain"; reports = lambda i, p: p['reports'] if p else [] if EV else (js(DM / f'neutral/reports/{SET}/{i}.json') or dict(reports=[]))['reports']; last = max(k for k, u in enumerate(U) if rule(u)); U = U[:last + 1]


def minutes(t, h): return 0. if t['left'] == 'nothing' else h * 60. if t['left'] == 'start again' else min(h * 60., float(sum(float(x['minutes']) for x in t['todo'])))


def own(u):
    """what each outside judge's own checker had said about the reports of its two inspections (in the demanding sample they had none, so there it stays open)"""
    out = {}
    for j in u['inspected_by']:
        q = chain(u, j); L = [m for k in ('i1', 'i2') for m in js(q / f'{k}.json')['mistakes']]; c = js(q / 'c.json'); assert c or not EV, u; a = {g['n']: bool(g['real']) for g in c['rulings']} if c else {}
        for k, m in enumerate(L, 1): out[j, m['what'], m['where']] = a.get(k)
    return out


P, Q, skipped = [], [], []
for u in U:
    i = int(u['task'])
    if i not in E.index: skipped.append(i); continue
    e = E.loc[i]; c, p = rule(u), js(pool(i) / 'c.json'); L = reports(i, p); h = float(e.person); old = sp(e.lefts); o = dict(id=i, occ=e.occ, kind=e.kind, person=h, referee=u['referee'] if L else '', reports=len(L), ours=float(e.n_matter), ours_nothing=np.mean([x == 0 for x in old]), ours_said=float(np.median(old) == 0), ours_left=np.mean(old), ours_better=float(np.median(sp(e.betters))))
    again = {}
    for n, q in (('pooled', pool(i)), ('neutral', left(i))):
        t = [js(q / f't{k}.json') for k in (1, 2, 3)]; j = js(q / 'j1.json'); again[n] = (t, j)
    if L and not (c and all(again['neutral'][0]) and (all(again['pooled'][0]) or not EV)): skipped.append(i); continue
    for n, x in (('pooled', p), ('neutral', c)):
        if L and n == 'pooled' and not (p and all(again[n][0])): o |= {n: np.nan} | {f'{n}_{k}': np.nan for k in ('nothing', 'said', 'left', 'better')}; continue      # demanding only: not everything has been put before our own checker
        if not L: o |= {n: 0. if n == 'neutral' else float(big(p)) if p else o['ours'], f'{n}_nothing': o['ours_nothing'], f'{n}_said': o['ours_said'], f'{n}_left': o['ours_left'], f'{n}_better': o['ours_better']}; continue
        t, j = again[n]; m = [minutes(y, h) for y in t]; o |= {n: float(big(x)), f'{n}_nothing': np.mean([y == 0 for y in m]), f'{n}_said': float(np.median(m) == 0), f'{n}_left': np.mean(m), f'{n}_better': float(j['better'])}
    P.append(o)
    if L:
        w = own(u); a, b = ({g['n']: bool(g['real']) for g in x['rulings']} if x else {} for x in (p, c)); assert len(b) == len(L) and (len(a) == len(L) or not EV), i
        Q += [dict(id=i, by=r['by'], matters=bool(r['matters']), ours=a.get(k), neutral=b[k], own=a.get(k) if r['by'] == 'ours' else w.get((r['by'], r['what'], r['where'])), referee=u['referee']) for k, r in enumerate(L, 1)]
P, Q = pd.DataFrame(P), pd.DataFrame(Q); n = len(P); I = C.rng(95).integers(0, n, (C.NB, n)); W = np.stack([np.bincount(ix, minlength=n) for ix in I]).astype(float); pos = {i: k for k, i in enumerate(P.id)}; full = bool(P.pooled.notna().all()); SIDES = ('ours', 'pooled', 'neutral') if full else ('ours', 'neutral'); MORE = SIDES[1:]      # full: our own checker has ruled on all six inspections of every piece
R['n'] = dict(tasks=n, with_reports=int((P.reports > 0).sum()), planned=len(js(N / 'referee/plan.json' if EV else DM / 'neutral/plan.json')['units']), skipped=skipped, by=dict(collections.Counter(P.referee[P.reports > 0])), reports=len(Q))


def up(T, col):
    if not EV: T = T[T[col].notna()]
    if not len(T): return None
    v = T[col].fillna(False).astype(float).to_numpy(); ix = T.id.map(pos).to_numpy(); k = np.bincount(ix, v, n); m = np.bincount(ix, minlength=n).astype(float)
    with np.errstate(all='ignore'): return dict(est=float(v.mean()), ci=C.ci((W @ k) / (W @ m)), k=int(v.sum()), n=len(T))


big_ = Q[Q.matters]; sides = {'ours': big_[big_.by == 'ours'], 'outside': big_[big_.by != 'ours']} | {j: big_[big_.by == j] for j in sorted(set(big_.by) - {'ours'})}; R['upheld'] = {s: {c: up(T, c) for c in ('own', 'ours', 'neutral')} for s, T in sides.items()}; R['upheld_all'] = {s: {c: up(T, c) for c in ('own', 'ours', 'neutral')} for s, T in {'ours': Q[Q.by == 'ours'], 'outside': Q[Q.by != 'ours'], **{j: Q[Q.by == j] for j in sorted(set(Q.by) - {'ours'})}}.items()}; R['upheld_by'] = {f'{s}, {r}': up(T[T.referee == r], 'neutral') for s, T in list(sides.items())[:2] for r in sorted(set(T.referee))}
z = sides['outside']; z = z[z.own.fillna(False).astype(bool) & (z.ours == False)]; R['disputed'] = dict(n=len(z), neutral=up(z, 'neutral'))
# so few pieces that one more or less moves the end of an interval by a point and a half: 200,000 draws for the shares, so that they do not hang on luck (2026-12-12, 07:15; the other thread that gives the interval of the share that needs no human effort does the same)
J = C.rng(97).integers(0, n, (200_000 if C.NB >= 5000 else C.NB, n)); many = lambda v: C.ci(np.asarray(v, np.float32)[J].mean(1)); beta = stats.beta.ppf


def share(v):
    v = np.asarray(v, float); k, m = int(v.sum()), len(v); return many(v) if min(k, m - k) >= 10 else [0. if k == 0 else float(beta(.025, k, m - k + 1)), 1. if k == m else float(beta(.975, k + 1, m - k))]


R['lists'] = {k: dict(per_piece=dict(est=float(P[k].mean()), ci=C.ci(C.wmean(P[k], W))), clean=dict(est=float((P[k] == 0).mean()), ci=share(P[k] == 0))) for k in SIDES}; a, b = C.wmean(P.neutral, W), C.wmean(P.ours, W); R['ratio'] = dict(est=float(P.neutral.mean() / P.ours.mean()), ci=C.ci(a / b)); R['more'] = dict(est=float((P.neutral - P.ours).mean()), ci=C.ci(a - b)); R['rank'] = C.spearman(P.neutral, P.ours); R['seen_by_ours'] = dict(est=float((P.pooled - P.ours).mean()), ci=C.ci(C.wmean(P.pooled - P.ours, W))) if full else None
hrs = P.person.to_numpy(float) * 60; R['again'] = {}
for k in ('nothing', 'left', 'better'):
    R['again'][k] = {s: float(P[f'{s}_{k}'].mean()) for s in SIDES} | {f'{s} minus ours': dict(est=float((P[f'{s}_{k}'] - P[f'ours_{k}']).mean()), ci=C.ci(C.wmean(P[f'{s}_{k}'] - P[f'ours_{k}'], W))) for s in MORE}
R['again']['saved'] = {s: float(1 - P[f'{s}_left'].sum() / hrs.sum()) for s in SIDES}
Z = {s: (P[f'{s}_said'] * (P[s] == 0)).to_numpy(float) for s in SIDES}; R['rule'] = {s: dict(est=float(v.mean()), ci=share(v), k=int(v.sum()), said=float(P[f'{s}_said'].mean()), said_k=int(P[f'{s}_said'].sum())) for s, v in Z.items()} | {f'{s} minus ours': dict(est=float((Z[s] - Z['ours']).mean()), ci=many(Z[s] - Z['ours'])) for s in MORE}
if EV:
    n_ = S.Data(X).E; n_ = (n_[n_.left.notna() & (n_.msg == 1)] if 'msg' in n_ else n_.iloc[:0]).set_index('id')
    if P.id.isin(n_.index).mean() >= .95:
        G = P.id.isin(n_.index).to_numpy(); q = n_.reindex(P.id); ok = ((q.left_said == 0) & (q.n_matter == 0)).to_numpy(float); P['message_ours'], P['message_n_matter'] = np.where(G, ok, np.nan), q.n_matter.to_numpy(float); a_, b_ = ok[G], (ok * Z['neutral'])[G]; J_ = C.rng(98).integers(0, len(a_), (200_000 if C.NB >= 5000 else C.NB, len(a_))); ends = lambda v: C.ci(np.asarray(v, np.float32)[J_].mean(1)); few = lambda v: ends(v) if min(v.sum(), len(v) - v.sum()) >= 10 else share(v)
        R['rule_message'] = dict(n=int(G.sum()), ours=dict(est=float(a_.mean()), ci=few(a_), k=int(a_.sum())), neutral=dict(est=float(b_.mean()), ci=few(b_), k=int(b_.sum())), **{'neutral minus ours': dict(est=float((b_ - a_).mean()), ci=ends(b_ - a_))})
x = np.log2(P.person.to_numpy(float))


def half(y, w):
    """where a logistic curve in log2 hours crosses one half; none if the share does not fall with the hours"""
    f = lambda t: (w * np.logaddexp(0, -(2 * y - 1) * (t[0] + t[1] * (x - 3)))).sum() + 1e-6 * t[1] ** 2; r = optimize.minimize(f, [0., -.3], method='BFGS'); return float(2 ** (3 - r.x[0] / r.x[1])) if r.x[1] < -1e-3 else np.nan


R['half'] = {}
for k in ('ours', 'neutral'):
    y = (P[k] == 0).to_numpy(float); bs = np.array([half(y, w) for w in W[:1000]]); R['half'][k] = dict(est=half(y, np.ones(n)), ci=C.ci(np.where(np.isfinite(bs), bs, np.inf)) if np.isfinite(bs).mean() > .99 else [float(np.nanquantile(bs, .025)), None], found=float(np.isfinite(bs).mean()))
K = P.kind.isin(['write', 'plan', 'judge', 'calc', 'record']).to_numpy(); D = np.c_[np.ones(n), P.kind.isin(['write', 'plan', 'judge']), x].astype(float); g = C.rng(96).integers(0, K.sum(), (2000, K.sum())); R['pattern'] = dict(n=int(K.sum()), documents=int(D[K, 1].sum()))
for k in ('ours', 'neutral'): y = P[k].to_numpy(float)[K]; DD = D[K]; fit = lambda ix: np.linalg.lstsq(DD[ix], y[ix], rcond=None)[0]; e, B = fit(np.arange(len(y))), np.array([fit(ix) for ix in g]); R['pattern'][k] = dict(documents=dict(est=float(e[1]), ci=C.ci(B[:, 1])), doubling=dict(est=float(e[2]), ci=C.ci(B[:, 2])))
T = {k: (y := P[k].to_numpy(float)[K], [y[D[K, 1] == v].mean() for v in (1., 0.)])[1] for k in ('ours', 'neutral')}; R['pattern']['per_piece'] = {k: dict(documents=float(a), numbers=float(b)) for k, (a, b) in T.items()}; R['redo'] = {k: float((hrs * (P[k] == 0)).sum() / hrs.sum() - 109 / 404) for k in ('ours', 'neutral')}
o2 = (js(X / 'outside2.json') if EV else None) or {}; R['quiet'] = {j: {s: o2['check'][f'{j} {s}']['n_theirs']['est'] for s in ('ai', 'everyday')} | {'pieces': sum(o2['check'][f'{j} {s}']['pieces'] for s in ('ai', 'everyday'))} for j in ('hydrogen', 'kimi') if f'{j} ai' in o2.get('check', {})}
if AGAIN and (X / 'neutral_pieces.csv').exists():
    w = pd.read_csv(X / 'neutral_pieces.csv').set_index('id'); G = P.id.isin(w.index).to_numpy(); q = w.loc[P.id[G]]; J_ = C.rng(99).integers(0, G.sum(), (200_000 if C.NB >= 5000 else C.NB, G.sum())); ends = lambda v: C.ci(np.asarray(v, np.float32)[J_].mean(1)); R['files_alone'] = dict(n=int(G.sum()), **{k: dict(was=float((a := (q[f'{k}_said'] * (q[k] == 0)).to_numpy(float)).mean()), now=float((b := Z[k][G]).mean()), change=dict(est=float((b - a).mean()), ci=ends(b - a))) for k in ('ours', 'neutral')}, mistakes={k: dict(was=float(q[k].mean()), now=float(P[k][G].mean())) for k in ('ours', 'neutral')})
out = 'neutral' if EV else 'neutral_message' if AGAIN else 'neutral_demanding'; P.to_csv(X / f'{out}_pieces.csv', index=False); json.dump(R, open(X / f'{out}.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    for k, v in r(R).items(): print(k, json.dumps(v))
