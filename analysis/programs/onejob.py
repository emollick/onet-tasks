"""The larger check by judges from other companies (additions of 06:42 UTC; written before the votes were complete, after a summary of the first 85 tasks had been seen).
usage: onejob.py <results folder> [--outside /mnt/shared/outside] [--only file with task ids] -> onejob.json, onejob_tasks.csv
Who voted: for every everyday task of the first pass, two of three cheaper models (GPT-6.1 Terra, Muse Ember, DeepSeek V4.1 Flash), drawn at random; for 200 of the tasks also one of four strong ones (GPT-6.2 Sol, Gemini 4 Hydrogen, Gemini 4 Neon, Kimi K3.1 Pro). They answered our question about what is left to do, with our list of confirmed mistakes in hand.
level      the share with nothing left, with at most half an hour or an hour left, the minutes left, and the hours saved. 'pair' is the mean of the two votes. 'strong' is the mean of the strong votes on the checked tasks. 'set' is the pair's mean over all tasks plus the mean difference, strong minus pair, on the checked ones; this is the number for the paper. Minutes are capped at our hours for the task, and the hours saved are measured with our hours, so that only what is left differs between the judges. 'saved_own' uses each judge's own hours.
cuts       the same by kind of work, size and job family, for our judges and for the pair; rank correlations over the groups with at least 20 tasks
compare    do the comparisons inside everyday work hold when others judge? Size, preparation, documents against calculations, things seen or heard, records, and the correlation with the exposure score (and, since 2026-12-13, with the share of exposed tasks, two classes counted as one), for the pair and for our judges side by side (the same regressions as in analyse2.py and more.py)
by_list    what each side says when our list has no mistake, only slips, one that matters, or more
stricter   (added on 2026-12-12 with the rule of additions.md, 05:35) the tasks of which the middle one of our judges says that nothing is left, with and without a mistake that matters on our list: do the outside judges want work on them, and how many minutes?
Since that rule 'nothing' means for every judge: nothing is left by the judge's word AND our list has no mistake that matters. The word alone is in the columns ours_said, two_said and one_said, and is what by_list, agree, judges and both are about
newlist    (added on 2026-12-12 at 13:30 UTC, before most of the second gradings were in) no outside judge saw the AI's message, but the list that counts now is the one that our checker made when it had it. So the same answers once more, held against that list: a piece needs no human effort if the judge left nothing to do and the NEW list has no mistake that matters. (The map counts the outside judges in this way, too.) Their answers are still about the files alone; with the message at hand they would probably have found a little more to do (or, where something was wanted in the reply, less). Columns new_* in onejob_tasks.csv; alltasks.py carries them over to all tasks
agree      how often two judges give the same answer to 'is anything left?', and by chance
judges     each judge, with ours on the same tasks
scratch    if it is there: the tasks that two cheap judges went through from the start
Intervals: occupations drawn again, 5,000 times."""
import argparse, csv, json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--outside', default='/mnt/shared/outside'); ap.add_argument('--only'); ap.add_argument('--out', default='onejob.json'); A = ap.parse_args(); X = pathlib.Path(A.data); V = pathlib.Path(A.outside); R = {}
CHEAP, STRONG = ('terra', 'ember', 'deepseek'), ('sol', 'hydrogen', 'neon', 'kimi'); plan = {n: {int(u['task']): u['judges'] for u in json.load(open(V / f'plans/{n}.json'))['units']} for n in ('onejob', 'onejob_strong')}
def vote(j, i):
    d = V / 'votes' / j / 'everyday' / str(i); f, h = next(iter(sorted((d / 'real').glob('time/t1.json'))), None), d / 'a/hours/h1.json'
    if f is None: return None
    x = json.loads(f.read_text()); y = json.loads(h.read_text()) if h.exists() else {}; m = 0. if x['left'] == 'nothing' else float(sum(float(t['minutes']) for t in x['todo'])) if x['left'] == 'some work' else np.inf; return dict(judge=j, minutes=m, hours=float(y['hours']) if y.get('hours') else np.nan, reading=x.get('reading'))
d = S.Data(X, first=True); E = d.E.copy(); E = E[E.left.notna()].set_index('id', drop=False); only = set(int(x) for x in open(A.only).read().split()) if A.only else None; rows = []
for i, e in E.iterrows():
    if i not in plan['onejob'] or (only and i not in only): continue
    two = [v for j in plan['onejob'][i] if (v := vote(j, i))]; one = [v for j in plan['onejob_strong'].get(i, []) if (v := vote(j, i))]
    if len(two) < 2: continue
    rows.append(dict(id=i, occ=e.occ, fam=e.fam, kind=e.kind, person=e.person, zone=e.zone, two=two, one=one, ours=S.votes(e.lefts), n_matter=e.n_matter, n_mistakes=e.n_mistakes, mid=float(e.left_said), fix=float(e.fix) if e.n_matter > 0 else np.nan))
T = pd.DataFrame(rows); cap = lambda m, h: min(m, 60 * h); print(len(T), 'tasks with two outside votes,', int(T.one.map(bool).sum()), 'of them checked by a strong judge')
f = dict(nothing=lambda m, h: float(m == 0), half=lambda m, h: float(m <= 30), hour=lambda m, h: float(m <= 60), left=lambda m, h: cap(m, h))
put = lambda m, r, k: r.fix if m == 0 and r.fix == r.fix and k != 'nothing' else m      # where a judge left nothing to do although our list has a mistake that matters, the minutes of the repairs count (fixes.py), for the outside judges as for ours
for k, g in f.items():
    for side in ('ours', 'two', 'one'): T[f'{side}_{k}'] = [np.mean([g(put(v if side == 'ours' else v['minutes'], r, k), r.person) for v in getattr(r, side)]) if getattr(r, side) else np.nan for r in T.itertuples()]
T['two_left_said'] = [np.mean([cap(v['minutes'], r.person) for v in r.two]) for r in T.itertuples()]
for side in ('two', 'one'): T[f'{side}_own'] = [np.mean([1 - cap(v['minutes'], v['hours']) / (60 * v['hours']) for v in getattr(r, side) if v['hours'] > 0]) if getattr(r, side) else np.nan for r in T.itertuples()]
T['checked'] = T.one.map(bool); T['mid_said'] = (T.mid == 0).astype(float); fine = (T.n_matter == 0).astype(float) if S.strict(X) else 1.
for side in ('ours', 'two', 'one', 'mid'):
    if side != 'mid': T[f'{side}_said'] = T[f'{side}_nothing']
    T[f'{side}_nothing'] = T[f'{side}_said'] * fine
W = C.cluster_draws(T.occ, k=71).astype(float); c = T.checked.to_numpy(); h60 = 60 * T.person.to_numpy(float)
def level(k, saved=False):
    """means over tasks, or with saved=True the share of the hours that nobody has to spend (ratio of sums)"""
    o, p, s = (T[f'{x}_{k}'].to_numpy(float) for x in ('ours', 'two', 'one')); s0 = np.where(c, s, 0.); den = h60 if saved else np.ones(len(T)); g = (lambda a: 1 - a) if saved else (lambda a: a)
    def run(w): a = (w * p).sum(-1) / (w * den).sum(-1); q = (w * c * (s0 - p)).sum(-1) / np.maximum((w * c * den).sum(-1), 1e-9); st = (w * c * s0).sum(-1) / np.maximum((w * c * den).sum(-1), 1e-9); u = (w * o).sum(-1) / (w * den).sum(-1); return dict(ours=g(u), pair=g(a), strong=g(st), set=g(a + q), ours_on_checked=g((w * c * o).sum(-1) / np.maximum((w * c * den).sum(-1), 1e-9)), pair_on_checked=g((w * c * p).sum(-1) / np.maximum((w * c * den).sum(-1), 1e-9)))
    e, b = run(np.ones(len(T))), run(W); out = {n: dict(est=float(v), ci=C.ci(b[n])) for n, v in e.items()}
    for n, (x, y) in {'pair minus ours': ('pair', 'ours'), 'set minus ours': ('set', 'ours'), 'strong minus pair': ('strong', 'pair_on_checked')}.items(): out[n] = dict(est=float(e[x] - e[y]), ci=C.ci(b[x] - b[y]))
    return out
R['n'] = dict(tasks=len(T), occupations=int(T.occ.nunique()), checked=int(c.sum())); R['level'] = {k: level(k) for k in f}; R['level']['saved'] = level('left', True); m = C.wmean(T.mid_nothing, W); R['level']['nothing']['ours_middle'] = dict(est=float(T.mid_nothing.mean()), ci=C.ci(m))
R['level']['saved_own'] = {x: dict(est=float(T[f'{y}_own'].mean()), n=int(T[f'{y}_own'].notna().sum())) for x, y in (('pair', 'two'), ('strong', 'one'))}
big = [v['minutes'] for r in rows for v in r['two'] if v['minutes'] > 0]; bs = [v['minutes'] for r in rows for v in r['one'] if v['minutes'] > 0]; R['middle_minutes'] = dict(pair=float(np.median(big)) if big else None, strong=float(np.median(bs)) if bs else None, again=int(np.isinf(big).sum()))
# ---- by kind of work, size and job family
T['size'] = pd.cut(T.person, [0, 4, 8, 16, 1e9], labels=['2 to 4', '4 to 8', '8 to 16', 'over 16']).astype(str); R['cuts'] = {}
for by in ('kind', 'size', 'fam'):
    g = T.groupby(by); t = pd.DataFrame(dict(n=g.size(), ours=g.ours_nothing.mean(), pair=g.two_nothing.mean(), ours_half=g.ours_half.mean(), pair_half=g.two_half.mean(), ours_saved=1 - g.ours_left.sum() / (60 * g.person.sum()), pair_saved=1 - g.two_left.sum() / (60 * g.person.sum()))); B = {k: C.ci(C.wmean(x.two_nothing, C.cluster_draws(x.occ, k=72).astype(float))) for k, x in g if len(x) >= 10}
    R['cuts'][by] = {str(k): {**{a: (int(b) if a == 'n' else float(b)) for a, b in r.items()}, 'pair_ci': B.get(k)} for k, r in t.iterrows()}; z = t[t.n >= 20]; R['cuts'][by + ' rank'] = {m_: dict(n=len(z), r=C.spearman(z['ours' + m_.replace('nothing', '')], z['pair' + m_.replace('nothing', '')])) for m_ in ('nothing', '_half', '_saved')} if len(z) > 3 else None
# ---- the comparisons, judged by others
ex = pd.read_csv(S.H / 'ext/occ_external.csv')[['occ', 'dv_rating_beta', 'dv_rating_gamma']]; T['lp'] = np.log2(T.person.astype(float)); T['ours_share'], T['two_share'] = (1 - T.ours_left / h60) * 100, (1 - T.two_left / h60) * 100; R['compare'] = {}
for y, unit in (('nothing', 'points of 1'), ('share', 'percent of the hours')):
    for side in ('ours', 'two'):
        o = {}; q = T[f'{side}_{y}'].astype(float); one = np.ones(len(T)); z = T.zone.notna() & T.kind.notna(); Z = T[z]; qz = q[z]; oz = np.ones(len(Z))
        o['twice the hours'] = C.contrast(*C.ols(q, np.c_[one, T.lp], T.occ), [0, 1]); o['each job zone'] = C.contrast(*C.ols(qz, np.c_[oz, Z.zone], Z.occ), [0, 1]); o['each job zone, same size'] = C.contrast(*C.ols(qz, np.c_[oz, Z.zone, Z.lp], Z.occ), [0, 1, 0]); wc = Z.kind.isin(['write', 'calc']); U = Z[wc]
        o['documents against calculations, same size and zone'] = C.contrast(*C.ols(qz[wc], np.c_[np.ones(len(U)), U.kind == 'write', U.lp, U.zone], U.occ), [0, 1, 0, 0])
        for k in ('draw', 'record'): o[f'{k} against the rest, same size and zone'] = C.contrast(*C.ols(qz, np.c_[oz, Z.kind == k, Z.lp, Z.zone], Z.occ), [0, 1, 0, 0])
        a = pd.DataFrame(dict(occ=T.occ, y=q)).groupby('occ').y.mean().reset_index().merge(ex, on='occ', how='left').dropna(); R['compare'][f'{side}, {y}'] = o
        for w_, c_ in (('rank correlation with GPT-4 exposure', 'dv_rating_beta'), ('rank correlation with exposed tasks', 'dv_rating_gamma')): o[w_] = dict(est=C.spearman(a.y, a[c_]), ci=C.ci(C.pair_boot(C.spearman, a.y, a[c_], k=73)), n=len(a))      # the second: the share of the occupation's tasks in either of the first two classes (exposed.py)
# ---- where the difference comes from
T['list'] = np.select([T.n_mistakes == 0, T.n_matter == 0, T.n_matter == 1], ['no mistake', 'only slips', 'one that matters'], 'two or more that matter'); R['by_list'] = {k: dict(n=len(g), share=float(len(g) / len(T)), ours=float(g.ours_said.mean()), pair=float(g.two_said.mean()), strong=float(g.one_said.mean()) if g.checked.any() else None, n_checked=int(g.checked.sum()), ours_half=float(g.ours_half.mean()), pair_half=float(g.two_half.mean())) for k, g in T.groupby('list')}
R['by_matter'] = {n: dict(n=len(g), ours=float(g.ours_said.mean()), pair=float(g.two_said.mean()), n_checked=int(g.checked.sum()), strong=float(g.one_said.mean()) if g.checked.any() else None, single=dict(n=int(2 * len(g) + g.checked.sum()), k=int(round(2 * g.two_said.sum() + g.one_said.sum())), share=float((2 * g.two_said.sum() + g.one_said.sum()) / (2 * len(g) + g.checked.sum())))) for n, g in (('without', T[T.n_matter == 0]), ('with', T[T.n_matter > 0])) if len(g)}
R['stricter'] = {n: dict(n=len(g), both_want_work=int((g.two_said == 0).sum()), both_share=float((g.two_said == 0).mean()), one_wants_work=int((g.two_said < 1).sum()), minutes=float(g.two_left_said.mean()), minutes_median=float(g.two_left_said.median()), n_checked=int(g.checked.sum()), strong_nothing=int(g.one_said.sum()), strong_share=float(g.one_said.mean()) if g.checked.any() else None) for n, g in (('without', T[(T.mid == 0) & (T.n_matter == 0)]), ('with', T[(T.mid == 0) & (T.n_matter > 0)])) if len(g)}
def ag(P):
    P = [(float(a), float(b)) for a, b in P]; a, b = np.array(P).T; p, q = a.mean(), b.mean(); ch = p * q + (1 - p) * (1 - q); po = float((a == b).mean()); return dict(n=len(P), agree=po, chance=float(ch), kappa=float((po - ch) / (1 - ch)) if ch < 1 else None)
z = lambda v: v['minutes'] == 0; R['agree'] = {'two of ours': ag([(r.ours[a] == 0, r.ours[b] == 0) for r in T.itertuples() for a, b in ((0, 1), (0, 2), (1, 2))]), 'the pair': ag([(z(r.two[0]), z(r.two[1])) for r in T.itertuples()]), 'ours and one of the pair': ag([(a == 0, z(v)) for r in T.itertuples() for a in r.ours for v in r.two])}
if c.any(): R['agree'] |= {'strong and one of the pair': ag([(z(r.one[0]), z(v)) for r in T.itertuples() if r.one for v in r.two]), 'strong and one of ours': ag([(z(r.one[0]), a == 0) for r in T.itertuples() if r.one for a in r.ours])}
L = [dict(judge=v['judge'], nothing=float(z(v)), half=float(v['minutes'] <= 30), left=cap(v['minutes'], r.person), ours=r.ours_said, strict=float(z(v) and (r.n_matter == 0 or not S.strict(X))), hours=v['hours'], our_hours=r.person) for r in T.itertuples() for v in r.two + r.one]; L = pd.DataFrame(L); R['judges'] = {j: dict(n=len(g), nothing=float(g.nothing.mean()), strict=float(g.strict.mean()), ours=float(g.ours.mean()), half=float(g.half.mean()), saved=float(1 - g.left.sum() / (60 * g.our_hours.sum())), hours=float(np.exp(np.log(g.hours / g.our_hours).mean()))) for j, g in L.groupby('judge')}
both = T.two_said.map({0.: 'neither', .5: 'one', 1.: 'both'}).value_counts(); R['both'] = {k: int(both.get(k, 0)) for k in ('neither', 'one', 'both')}
# ---- held against the list that our checker made with the AI's message at hand
N_ = S.Data(X).E; N_ = (N_[N_.left.notna() & (N_.msg == 1)] if 'msg' in N_ else N_.iloc[:0]).set_index('id'); T['new'] = T.id.isin(N_.index)
if T.new.mean() >= .9:
    U = T[T.new].copy(); z = N_.loc[U.id]; U['new_n_matter'], U['new_fix'] = z.n_matter.to_numpy(float), np.where(z.n_matter > 0, z.fix, np.nan).astype(float); fine = (U.new_n_matter == 0).to_numpy(float) if S.strict(X) else 1.; again = lambda m, r, k: r.new_fix if m == 0 and r.new_fix == r.new_fix and k != 'nothing' else m
    U['ours'] = [S.votes(v) for v in z.lefts]; lacks = [int(r.id) for r in U.itertuples() if r.new_n_matter > 0 and r.new_fix != r.new_fix and any(m == 0 for m in (*r.ours, *(v['minutes'] for v in r.two + r.one)))]
    for side in ('ours', 'two', 'one'):
        for k, g in f.items(): U[f'new_{side}_{k}'] = [np.mean([g(again(v if side == 'ours' else v['minutes'], r, k), r.person) for v in getattr(r, side)]) if getattr(r, side) else np.nan for r in U.itertuples()]
        U[f'new_{side}_nothing'] *= fine
    T = T.merge(U[['id', *(c for c in U if c.startswith('new_'))]], on='id', how='left'); R['newlist'] = dict(tasks=len(U), no_minutes=lacks, cleared=int(((U.n_matter > 0) & (U.new_n_matter == 0)).sum()), flawed=int(((U.n_matter == 0) & (U.new_n_matter > 0)).sum()), **{k: {x: float(U[f'new_{y}_{k}'].mean()) for x, y in (('ours', 'ours'), ('pair', 'two'))} for k in f})
T.drop(columns=['two', 'one', 'ours']).to_csv(X / A.out.replace('.json', '_tasks.csv'), index=False); json.dump(R, open(X / A.out, 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, list) else round(v, 3) if isinstance(v, float) else v
    for k in ('n', 'level', 'middle_minutes', 'cuts', 'compare', 'by_list', 'by_matter', 'stricter', 'agree', 'judges', 'both', *(['newlist'] if 'newlist' in R else [])):
        print('##', k)
        for a, b in (r(R[k]).items()): print('  ', a, json.dumps(b)[:900])
