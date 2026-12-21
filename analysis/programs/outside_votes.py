"""Judges from other companies against ours, on the same pieces of work. usage: outside_votes.py <data dir> [--votes DIR] [--gdp DIR]
Reads the raw votes of the outside judges and our own (pieces.csv, times.csv of the data dir; our side-by-side votes in gdp/r); writes outside.json and outside_pieces.csv (numbers only).
Written before any outside vote was read (additions, 03:12, 04:06 and the entry that names this file). Single votes are compared with single votes: ours are averaged over our three judges, theirs over the outside judges who saw the piece (one for most).
chain = the outside judge did every step itself; time = it answered only the question about time, with our list of mistakes; side = which of two pieces is better."""
import argparse, json, pathlib, numpy as np, pandas as pd, core as C, sample as S
a = argparse.ArgumentParser(); a.add_argument('data'); a.add_argument('--votes', default='/mnt/shared/outside/votes'); a.add_argument('--gdp', default='/mnt/shared/gdp/r'); a.add_argument('--quick', action='store_true'); A = a.parse_args(); X = pathlib.Path(A.data); V = pathlib.Path(A.votes); NB = 400 if A.quick else C.NB; C.NB = NB; R = {}
js = lambda f: json.loads(f.read_text()) if f.exists() else None; JUDGES = [d.name for d in sorted(V.iterdir()) if d.is_dir()]; LAYER = dict(gdp='gdpval', everyday='everyday', demanding='hard'); NAME = dict(human='professional', real='claude-opus-5-6', op45='claude-opus-4-5', op47='claude-opus-4-7'); PUB = {'claude-opus-4-5': .631, 'claude-opus-4-7': .803}
GROUP = lambda s, v: 'professional' if v == 'human' else 'ai' if s == 'gdp' else s


def minutes(t, h): return 0. if t['left'] == 'nothing' else h * 60. if t['left'] == 'start again' else min(h * 60., float(sum(x['minutes'] for x in t['todo'])))


rows, sides, spent = [], [], []
for j in JUDGES:
    for s in LAYER:
        for d in sorted((V / j / s).iterdir()) if (V / j / s).exists() else []:
            h = js(d / 'a/hours/h1.json'); spent += [(j, (x.get('made') or {}).get('cost') or 0) for f in d.rglob('*.json') if f.name[0] != '.' and (x := js(f))]
            for v in NAME:
                if (x := js(d / v / 'side/v.json')) is not None: ai = 'A' if x['A'] != 'human' else 'B'; w = x['prefer']; sides.append(dict(judge=j, id=int(d.name), variant=NAME[v], win=.5 if w == 'equal' else float(w[0] == ai), ok_ai=float(x['accept_' + ai]), ok_human=float(x['accept_' + ('B' if ai == 'A' else 'A')])))
                for way in ('chain', 'time'):
                    q = d / v / way; c, pl, t = js(q / 'c.json'), js(q / 'j1.json'), js(q / 't1.json')
                    if c is None and pl is None and t is None: continue
                    r = dict(judge=j, set=s, id=int(d.name), variant=v, group=GROUP(s, v), way=way)
                    if c is not None: n = sum(bool(m['matters']) for m in c['mistakes']); r.update(n_matter=n, any=float(n > 0), n_mistakes=len(c['mistakes']), reports=sum(len((js(q / f'{k}.json') or dict(mistakes=[]))['mistakes']) for k in ('i1', 'i2')))
                    if pl is not None: r.update(better=pl['better'], grade=pl['grade'])
                    if t is not None and h is not None: m = minutes(t, h['hours']); r.update(hours=h['hours'], left=m, nothing=float(t['left'] == 'nothing'), again=float(t['left'] == 'start again'), saved=1 - m / (h['hours'] * 60), reading=t['reading'])
                    rows.append(r)
T = pd.DataFrame(rows); num = ['n_matter', 'any', 'n_mistakes', 'reports', 'better', 'grade', 'hours', 'left', 'nothing', 'again', 'saved', 'reading']
for k in num: T[k] = T[k] if k in T else np.nan
# ---- ours on the same pieces: the count of mistakes is one number, the rest are averages over our three judges' single votes
p0 = pd.read_csv(X / 'pieces.csv'); p = S.first_grades(p0); p = p[p.grading == 1]; t = S.first_grades(S.times(X), p0); t = t[t.grading == 1]; sp = lambda s: [float(x) for x in str(s).split()]
O = {}
for r in p.itertuples():
    if r.variant in ('careful', 'professional', 'claude-opus-5-6'): O[(r.layer, int(r.id), 'human' if r.variant == 'professional' else 'real')] = dict(n_matter=r.n_matter, any=float(r.n_matter > 0), n_mistakes=r.n_mistakes, reports=r.reports, better=np.mean(sp(r.betters)), grade=np.mean(sp(r.grades)), better_mid=r.better)
for r in t.itertuples():
    k = (r.layer, int(r.id), 'human' if r.variant == 'professional' else 'real')
    if r.variant in ('careful', 'professional', 'claude-opus-5-6') and k in O: L, U = sp(r.lefts), S.votes(r.lefts, O[k]['n_matter'], r.fix); O[k].update(hours=r.person, left=np.mean(U), nothing=np.mean([x == 0 for x in L]), again=np.mean([x >= r.person * 60 for x in L]), saved=1 - np.mean(U) / (r.person * 60), reading=r.reading, none_mid=float(r.left_said == 0), fix=r.fix if O[k]['n_matter'] > 0 else np.nan)
key = [(LAYER[s], i, v) for s, i, v in zip(T.set, T.id, T.variant)]; T = T[[k in O for k in key]].copy(); key = [k for k in key if k in O]
for k in num + ['better_mid', 'none_mid']: T['our_' + k] = [O[q].get(k, np.nan) for q in key]
fx = np.array([O[q].get('fix', np.nan) for q in key], float); w = (T.way == 'time').to_numpy() & (T.left == 0).to_numpy() & ~np.isnan(fx); T.loc[w, 'left'] = fx[w]; T.loc[w, 'saved'] = 1 - np.minimum(1, fx[w] / (60 * T.hours.to_numpy(float)[w]))      # an outside judge who had our list and left nothing to do although it has a mistake that matters: the same minutes of repairs as for our judges (fixes.py)
# since 2026-12-12 (additions, 05:35): nothing = the judge says that nothing is left AND the list that it was given has no mistake that matters (its own list in 'chain', ours in 'time'); said = the judge's word alone
had = np.where(T.way == 'chain', T.n_matter, T.our_n_matter); T['said'], T['our_said'], T['our_said_mid'] = T.nothing, T.our_nothing, T.our_none_mid; num = num + ['said']
if S.strict(X): T['nothing'] = T.said * (had == 0); T['our_nothing'] = T.our_said * (T.our_n_matter == 0); T['our_none_mid'] = T.our_said_mid * (T.our_n_matter == 0)
T['piece'] = T.set + '/' + T.id.astype(str) + '/' + T.variant; T['task'] = T.set + '/' + T.id.astype(str); T.drop(columns=['piece', 'task']).to_csv(X / 'outside_pieces.csv', index=False)
MAIN = ['n_matter', 'any', 'better', 'nothing', 'said', 'left', 'saved']


def pooled(d): return d.groupby(['piece', 'task', 'group'], as_index=False)[num + ['our_' + k for k in num]].mean()    # a piece that several outside judges saw counts once


def compare(d):
    """theirs, ours and the difference for one set of pieces; intervals from resampling the tasks"""
    o = dict(pieces=len(d), tasks=int(d.task.nunique()))
    for k in MAIN:
        x = d[d[k].notna() & d['our_' + k].notna()]
        if len(x) < 5: continue
        B = C.cluster_draws(x.task, NB, 5).astype(float)
        if k == 'saved': f = lambda l, h: (1 - (B * l).sum(1) / (60 * (B * h).sum(1)), 1 - l.sum() / (60 * h.sum())); (b1, e1), (b2, e2) = f(x.left.to_numpy(), x.hours.to_numpy()), f(x.our_left.to_numpy(), x.our_hours.to_numpy())
        else: b1, b2 = C.wmean(x[k], B), C.wmean(x['our_' + k], B); e1, e2 = x[k].mean(), x['our_' + k].mean()
        o[k] = dict(theirs=float(e1), theirs_ci=C.ci(b1), ours=float(e2), ours_ci=C.ci(b2), diff=float(e1 - e2), diff_ci=C.ci(b1 - b2), n=len(x), rank=C.spearman(x[k], x['our_' + k]) if x[k].nunique() > 1 and x['our_' + k].nunique() > 1 else None)
    return o


def gap(d):
    """the professional's work minus the AI's on the same request: theirs, ours, and how much larger ours is"""
    h, r = (d[d.piece.str.endswith('/' + v)].set_index('task') for v in ('human', 'real')); ix = sorted(set(h.index) & set(r.index)); o = dict(tasks=len(ix))
    for k in ('n_matter', 'any', 'better', 'nothing', 'left'):
        if len(ix) < 4: break
        x, y = (h.loc[ix, k] - r.loc[ix, k]).to_numpy(float), (h.loc[ix, 'our_' + k] - r.loc[ix, 'our_' + k]).to_numpy(float); g = ~(np.isnan(x) | np.isnan(y))
        if g.sum() < 4: continue
        x, y = x[g], y[g]; B = C.cluster_draws(np.arange(len(x)), NB, 6).astype(float); b1, b2 = C.wmean(x, B), C.wmean(y, B); o[k] = dict(theirs=float(x.mean()), theirs_ci=C.ci(b1), ours=float(y.mean()), ours_ci=C.ci(b2), more=float((y - x).mean()), more_ci=C.ci(b2 - b1), p_theirs=C.pboot(b1), same_side=float(np.mean(x > 0)), against=float(np.mean(x < 0)), n=len(x))
    return o


def votes(d):
    """agreement on single pieces"""
    o = {}; x = d[d['any'].notna()]
    if len(x) >= 8: o['any'] = dict(n=len(x), agree=float((x['any'].round() == x.our_any).mean()), kappa=float(C.kappa(x['any'].round().to_numpy(), x.our_any.to_numpy())))
    x = d[d.nothing.notna() & d.our_none_mid.notna()] if 'our_none_mid' in d else d[:0]
    if len(x) >= 8: o['nothing'] = dict(n=len(x), agree=float((x.nothing.round() == x.our_none_mid).mean()), kappa=float(C.kappa(x.nothing.round().to_numpy(), x.our_none_mid.to_numpy())), when_ours_nothing=dict(n=int(x.our_none_mid.sum()), they_too=float(x[x.our_none_mid == 1].nothing.mean()), minutes=float(x[x.our_none_mid == 1].left.mean()), minutes_median=float(x[x.our_none_mid == 1].left.median())))
    return o


R['counts'] = dict(judges=JUDGES, pieces=int(T.piece.nunique()), judgments=len(T), by={f'{w} {g}': int(n) for (w, g), n in T.groupby(['way', 'group']).size().items()}, cost={j: round(sum(c for k, c in spent if k == j), 2) for j in JUDGES}, cost_total=round(sum(c for _, c in spent), 2))
for way in ('chain', 'time'):
    d = T[T.way == way]; P = pooled(d); R[way] = dict(groups={g: compare(x) for g, x in P.groupby('group')}, gap=gap(P), by_judge={j: dict(groups={g: compare(x) for g, x in y.groupby('group')}, gap=gap(y.assign(piece=y.piece))) for j, y in d.groupby('judge')}, single=votes(d.reset_index(drop=True)), single_gdpval=votes(d[d.set == 'gdp'].reset_index(drop=True)), single_onet=votes(d[d.set != 'gdp'].reset_index(drop=True)))
    if len(P) > 7: R[way]['rank'] = {f'{n}: {k}': C.spearman(x[k], x['our_' + k]) for n, x in (('gdpval', P[P.task.str.startswith('gdp/')]), ('onet', P[~P.task.str.startswith('gdp/')])) for k in MAIN if x[k].notna().sum() > 7 and x[k].nunique() > 1 and x['our_' + k].nunique() > 1}
# ---- the share of work that needs nothing, with both ways together, and what our total for all everyday work becomes if theirs is taken as the truth (prediction-powered estimate: our mean over everything plus the mean difference where both exist)
P = pooled(T); R['both_ways'] = {g: compare(x) for g, x in P.groupby('group')}
full = {}
for g, l, v in (('everyday', 'everyday', 'careful'), ('demanding', 'hard', 'careful'), ('professional', 'gdpval', 'professional'), ('ai', 'gdpval', 'claude-opus-5-6')):
    full[g] = {}; m = p[(p.layer == l) & (p.variant == v)].merge(t[(t.layer == l) & (t.variant == v)][['id', 'left', 'person', 'lefts']], on='id', how='left'); mt = m[m.left.notna()]; allv = dict(nothing=mt.lefts.map(lambda s: np.mean([x == 0 for x in sp(s)])) * ((mt.n_matter == 0) if S.strict(X) else 1), n_matter=m.n_matter, any=(m.n_matter > 0).astype(float), better=m.betters.map(lambda s: np.mean(sp(s))), left=m[m.left.notna()].lefts.map(lambda s: np.mean(sp(s))))
    for k, y in allv.items():
        x = (P if k in ('nothing', 'left') else pooled(T[T.way == 'chain'])); x = x[(x.group == g) & x[k].notna() & x['our_' + k].notna()]
        if len(x) < 5 or not len(y): continue
        d = x[k] - x['our_' + k]; e = y.mean() + d.mean(); s = np.sqrt(y.var() / len(y) + d.var() / len(d)); full[g][k] = dict(ours=float(y.mean()), corrected=float(e), ci=[float(e - 1.96 * s), float(e + 1.96 * s)], n_all=len(y), n_checked=len(x))
R['corrected'] = full
# ---- what a judge says is left to do when a mistake that matters is on the list that it was given, and when none is
T['flawed'] = had > 0; z = T[T.said.notna()]; R['by_list'] = {f'{w}, {g}': {('with' if f else 'without'): dict(n=len(x), k=int(x.said.sum()), said=float(x.said.mean()), ours=float(x.our_said.mean())) for f, x in y.groupby('flawed')} for (w, g), y in [*z.groupby(['way', 'group']), *(((w, 'all'), y) for w, y in z.groupby('way'))]}
# ---- hours from scratch
h = T.drop_duplicates(['judge', 'task'])[['judge', 'task', 'set', 'hours', 'our_hours']].dropna(); R['hours'] = {}
for n, x in [('together', h.groupby(['task', 'set'], as_index=False)[['hours', 'our_hours']].mean()), *h.groupby('judge')]:
    q = np.log(x.hours / x.our_hours).to_numpy(); b = C.wmean(q, C.cluster_draws(np.arange(len(q)), NB, 8).astype(float)); R['hours'][n] = dict(n=len(x), ratio=float(np.exp(q.mean())), ratio_ci=[float(np.exp(v)) for v in C.ci(b)], rank=C.spearman(x.hours, x.our_hours), mean_theirs=float(x.hours.mean()), mean_ours=float(x.our_hours.mean()), median_theirs=float(x.hours.median()), median_ours=float(x.our_hours.median()))
# ---- side by side on the benchmark, against ours and against the published shares of wins and ties given by people
S = pd.DataFrame(sides); R['side'] = {}
if len(S):
    inv = {b: a for a, b in NAME.items()}; G = pathlib.Path(A.gdp)
    def own(i, v):
        o = []
        for k in (1, 2, 3):
            x = js(G / str(i) / f'side3_human_{inv[v]}_{k}.json')
            if x: ai = 'A' if x['A'] != 'human' else 'B'; o.append(.5 if x['prefer'] == 'equal' else float(x['prefer'][0] == ai))
        return o
    OWN = {(i, v): own(i, v) for i, v in {(r.id, r.variant) for r in S.itertuples()}}
    for v, d in S.groupby('variant'):
        R['side'][v] = dict(published=PUB.get(v))
        for n, x in [*d.groupby('judge'), ('together', d)]:
            x = x[[bool(OWN[(i, v)]) for i in x.id]]; w = x.assign(wt=(x.win > 0).astype(float), ours=[np.mean([y > 0 for y in OWN[(i, v)]]) for i in x.id]).groupby('id')[['win', 'wt', 'ours', 'ok_ai', 'ok_human']].mean()
            if len(w) < 5: continue
            B = C.cluster_draws(w.index, NB, 9).astype(float); b1, b2 = C.wmean(w.wt, B), C.wmean(w.ours, B); R['side'][v][n] = dict(tasks=len(w), win_or_tie=float(w.wt.mean()), ci=C.ci(b1), ours=float(w.ours.mean()), ours_ci=C.ci(b2), diff=float((w.wt - w.ours).mean()), diff_ci=C.ci(b1 - b2), usable_ai=float(w.ok_ai.mean()), usable_human=float(w.ok_human.mean()), **({'over_published': float(w.wt.mean() - PUB[v]), 'ours_over_published': float(w.ours.mean() - PUB[v])} if v in PUB else {}))
(X / 'outside.json').write_text(json.dumps(R, indent=1, default=float)); print('outside.json written:', R['counts']['pieces'], 'pieces,', R['counts']['judgments'], 'judgments,', len(S), 'side by side')
