"""What only the full run can show. Written while the run was going on and before any result past the first pass had been read (entry in additions.md).
usage: alltasks.py <results folder>     reads pieces.csv, times.csv, results2.json, onejob_tasks.csv; writes alltasks.json and occupations3.csv
       alltasks.py test                 invented data with known answers
level    all everyday tasks if the outside judges are right: the share with nothing left, with at most half an hour left, the minutes left, and the hours saved. They judged one task of each occupation (and a few more in the ten pilot occupations), so a judged task stands for all the tasks of its occupation. Estimate: our single judgments over all tasks, plus the mean difference pair minus ours over the judged tasks, weighted by the number of tasks in the occupation for each one judged, plus the mean difference strong minus pair over the checked ones. The outside judges never saw the covering note, so ours on the judged tasks are our first gradings, made without it as well (onejob_tasks.csv), while our single judgments over all tasks are the final ones. The last has no weights, because there are only about 200 of them and weights would widen the interval a good deal; 'both_weighted' gives the result with weights there too, and 'theirs_plain' the one without any.
level_alike   (added on 2026-12-12 at 08:15 UTC, before the second gradings were in) the same, but with our gradings made without the message for all tasks, too. So both sides were graded alike, and this is the level that was measured. 'level' says what it would be if the outside judges' numbers had moved by as many points as ours did when the message came in.
level_list    (added on 2026-12-12 at 13:30 UTC, before most of the second gradings were in) our gradings with the message for all tasks, and the outside judges' answers held against the list that our checker made with the message (onejob.py, newlist). Both sides by the same list, so this is the number to set beside ours once everything has been graded again. It needs no guess about the judges, but they never saw the message themselves and would probably have let a little less pass with it
split    the variance of each measure, split into job families, occupations inside a family, tasks inside an occupation, and grading noise (the model of prediction 3, read from results2.json). job = families and occupations as a share of what is not noise. tries = how many tasks of one occupation have to be tried before their average is half signal and half chance.
spread   occupations with at least five tasks: how the share with nothing left is spread over them, against 1,000 deals of the same tasks to the same occupations at random; and how many of them have both a task with nothing left and one with something left.
ends     the same occupations, each share pulled toward its job family's (empirical Bayes, 90% intervals): the eight highest and the eight lowest.
passes   the main measures in the first pass (positions below 844 of the order) and in the rest.
Intervals of level: occupations drawn again, 5,000 times."""
import json, pathlib, sys, numpy as np, pandas as pd, core as C
NB, LEAST, DEALS = 5000, 5, 1000
K = ('nothing', 'half', 'left')


def level(E, T, nb=NB, seed=91):
    """E: all tasks (id, occ, person, ours_nothing, ours_half, ours_left); T: the judged ones (id, two_*, one_*, checked)"""
    E = E.reset_index(drop=True); at = {i: k for k, i in enumerate(E.id)}; T = T[T.id.isin(at)]; ix = T.id.map(at).to_numpy(); N = E.groupby('occ').size(); occ = E.occ.to_numpy()[ix]; J = pd.Series(occ).value_counts(); c = T.checked.to_numpy(bool); Jc = pd.Series(occ[c]).value_counts()
    w1 = np.array([N[o] / J[o] for o in occ], float); w2 = np.array([N[o] / Jc[o] if k else 0. for o, k in zip(occ, c)], float); W = np.vstack([np.ones(len(E)), C.cluster_draws(E.occ, nb=nb, k=seed)]).astype(np.float32); h = 60 * E.person.to_numpy(float); Wj = W[:, ix]; out = {}; r = lambda a: dict(est=float(a[0]), ci=C.ci(a[1:]))
    def mean(M, x, w=None): w = np.ones(len(x)) if w is None else w; return (M @ (w * x)) / (M @ w)
    for k in K:
        o = E[f'ours_{k}'].to_numpy(float); own = T[f'ours_{k}'].to_numpy(float) if f'ours_{k}' in T else o[ix]; d1 = T[f'two_{k}'].to_numpy(float) - own; d2 = np.where(c, T[f'one_{k}'].to_numpy(float) - T[f'two_{k}'].to_numpy(float), 0.); a = mean(W, o); s = a + mean(Wj, d1, w1) + mean(Wj, d2, c.astype(float)); out[k] = dict(ours=r(a), theirs=r(s), difference=r(s - a), both_weighted=r(a + mean(Wj, d1, w1) + mean(Wj, d2, w2)), ours_on_judged=float(own.mean()), theirs_plain=float(a[0] + d1.mean() + d2[c].mean()))
        if k == 'left':      # hours saved: one minus the minutes left over the minutes from scratch
            H = mean(W, h); out['saved'] = dict(ours=r(1 - a / H), theirs=r(1 - s / H), difference=r(a / H - s / H))
    out['n'] = dict(tasks=len(E), judged=len(T), checked=int(c.sum()), occupations=int(E.occ.nunique()), occupations_judged=int(J.size)); return out


def split(V):
    out = {}
    for k, n in dict(S='time', none='nothing', logn='mistakes', matter='matter', standing='better').items():
        v = V.get(f'everyday: {k}', {})
        if 'between' not in v: continue
        f, o, r = v['family'], v['occupation'], v['residual']; t = f + o + r; noise = min(v['noise'], r); q = noise / t; b = v['between']; need = lambda x: (1 - x * (1 - q)) / (x * (1 - q)) if x > 1e-9 else None
        out[n] = dict(family=f / t, occupation=o / t, task=(r - noise) / t, noise=q, job=b, job_ci=v['ci'], inside=1 - b, inside_ci=[1 - v['ci'][1], 1 - v['ci'][0]], tries=need(b), tries_ci=[need(v['ci'][1]), need(v['ci'][0])], n=v['n'], n_twice=v['n_twice'])
    return out


def spread(E, seed=92):
    n = E.groupby('occ').size(); keep = n[n >= LEAST].index; D = E[E.occ.isin(keep)]; u, g = np.unique(D.occ.to_numpy(str), return_inverse=True); m = np.bincount(g); r = C.rng(seed); out = dict(occupations=int(len(u)), tasks=int(len(D)), least=LEAST, median_tasks=float(np.median(m)) if len(u) else None)
    if len(u) < 20: return out      # the first pass has hardly an occupation with more than one task
    edges = np.linspace(0, 1, 11); binned = lambda s: np.histogram(np.minimum(s, 1 - 1e-9), edges)[0]
    for y, f in dict(nothing=lambda d: d.none.astype(float), clean=lambda d: (d.n_matter == 0).astype(float), mistakes=lambda d: d.n_matter.astype(float)).items():
        x = f(D).to_numpy(float); s = np.bincount(g, x) / m; S = np.array([np.bincount(g, r.permutation(x)) / m for _ in range(DEALS)]); sd = S.std(1); o = dict(mean=float(x.mean()), sd=float(s.std()), sd_by_chance=float(sd.mean()), sd_by_chance_ci=C.ci(sd), p=float((1 + (sd >= s.std()).sum()) / (1 + DEALS)), quarter=[float(q) for q in np.quantile(s, [.1, .25, .5, .75, .9])], quarter_by_chance=[float(q) for q in np.quantile(S, [.1, .25, .5, .75, .9])])
        if y != 'mistakes': o |= dict(bins=[int(b) for b in binned(s)], bins_by_chance=[float(b) for b in np.mean([binned(q) for q in S], 0)], all=float((s == 1).mean()), all_by_chance=float((S == 1).mean()), none=float((s == 0).mean()), both=float(((s > 0) & (s < 1)).mean()), both_by_chance=float(((S > 0) & (S < 1)).mean()), both_n=int(((s > 0) & (s < 1)).sum()), under_half=float((s < .5).mean()), under_half_n=int((s < .5).sum()))
        out[y] = o
    return out


def ends(E, V, name, how_many=8):
    v = V.get('everyday: none', {}); g = E.groupby('occ'); o = pd.DataFrame(dict(n=g.size(), nothing=g.none.mean(), clean=g.n_matter.apply(lambda x: float((x == 0).mean())), n_matter=g.n_matter.mean(), better=g.worse.mean(), hours=g.person.median(), saved=1 - g.left.sum() / (60 * g.person.sum()))).reset_index(); o['fam'] = o.occ.str[:2]
    fm = E.groupby('fam').none.mean(); vo, ve = v.get('occupation', 0.), v.get('residual', float(E.none.var())); o['shrunk'], o['lo'], o['hi'] = C.shrink(o.nothing, o.n, o.fam.map(fm), vo, ve); o['title'] = o.occ.map(name); q = o[o.n >= LEAST].sort_values(['shrunk', 'nothing', 'occ'], ascending=[False, False, True]); row = lambda d: [dict(occ=x.occ, title=x.title, n=int(x.n), nothing=float(x.nothing), shrunk=float(x.shrunk), lo=float(x.lo), hi=float(x.hi), n_matter=float(x.n_matter), saved=float(x.saved)) for x in d.itertuples()]
    return o, dict(n=len(q), highest=row(q.head(how_many)), lowest=row(q.tail(how_many)), apart=bool(len(q) and q.tail(1).hi.iloc[0] < q.head(1).lo.iloc[0]), spread=[float(q.shrunk.min()), float(q.shrunk.max())] if len(q) else None, between_occupations=float(vo))


def main(X):
    import sample as S
    X = pathlib.Path(X); B = json.loads((X / 'results2.json').read_text())
    def judged(E):
        E = E[E.left.notna()].copy(); lefts = E.lefts.map(S.votes); used = [S.votes(a, b, c) for a, b, c in zip(E.lefts, E.n_matter, E.fix)]; h60 = 60 * E.person; E['ours_half'] = [np.mean([x <= 30 for x in v]) for v in used]; E['ours_left'] = [np.mean([min(x, h) for x in v]) for v, h in zip(used, h60)]
        E['ours_nothing'] = lefts.map(lambda v: np.mean([x == 0 for x in v])) * ((E.n_matter == 0) if S.strict(X) else 1); return E      # since 2026-12-12 only if no mistake that matters is confirmed (sample.strict); the judged tasks in onejob_tasks.csv follow the same rule
    def held(T):      # no ours_ columns: ours on the judged tasks are then those of E
        T = T[T.new_two_nothing.notna()]; return pd.DataFrame({'id': T.id, 'checked': T.checked} | {f'{x}_{k}': T[f'new_{x}_{k}'] for x in ('two', 'one') for k in K})
    E = judged(S.Data(X).E); o = X / 'onejob_tasks.csv'; R = dict(**(dict(level=level(E, T := pd.read_csv(o)), level_alike=level(judged(S.Data(X, first=True).E), T), **(dict(level_list=level(E, held(T))) if 'new_two_nothing' in T else {})) if o.exists() else {}), split=split(B['variance']), spread=spread(E));      # no outside judge has seen enough of the demanding work (levels.py)
    o, R['ends'] = ends(E, B['variance'], lambda c: S.D['occ'][c]['title']); o.to_csv(X / 'occupations3.csv', index=False)
    m = lambda e: dict(n=len(e), nothing=float(e.none.mean()), saved=float(1 - e.left.sum() / (60 * e.person.sum())), n_matter=float(e.n_matter.mean()), clean=float((e.n_matter == 0).mean()), better=float(e.worse.mean()), hours=float(e.person.median())); a = E.pos < 844; R['passes'] = dict(first=m(E[a]), **({'rest': m(E[~a])} if (~a).any() else {})); (X / 'alltasks.json').write_text(json.dumps(R, indent=1, default=float)); show(R)


def show(R):
    f = lambda d: f"{d['est']:.3f} [{d['ci'][0]:.3f}, {d['ci'][1]:.3f}]"
    for w, (k, v) in ((w, q) for w in ('level', 'level_alike', 'level_list') for q in R.get(w, {}).items()): print(w, k, v if k == 'n' else {a: f(b) for a, b in v.items() if isinstance(b, dict)}, {a: round(b, 3) for a, b in v.items() if isinstance(b, float)})
    for k, v in R.get('split', {}).items(): print('split', k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()})
    for k, v in R.get('spread', {}).items(): print('spread', k, v)
    for k in ('highest', 'lowest'): [print(k, x) for x in R.get('ends', {}).get(k, [])]
    print('passes', json.dumps(R.get('passes')))


def test():
    """60 trials: 800 occupations with 1 to 25 tasks, one judged; outsiders differ from us more in occupations with many tasks, so that the plain mean of the differences is wrong and the weighted one is right. Then 20 trials of the split with known shares."""
    r = np.random.default_rng(5); hit = []; err = []; plain = []
    for t in range(60):
        n = np.minimum(1 + r.geometric(.17, 800), 25); occ = np.repeat(np.arange(800), n); u = r.normal(0, .5, 800)[occ]; p = 1 / (1 + np.exp(-(1.2 + u))); gap = np.minimum(.1 + .012 * n[occ], .4); person = np.exp(r.normal(2, .6, len(occ))); ours = (r.random((len(occ), 3)) < p[:, None]).astype(float); q = p * (1 - gap); pair = (r.random((len(occ), 2)) < q[:, None]).astype(float); strong = (r.random(len(occ)) < q * 1.06).astype(float); truth = float((q * 1.06).mean())
        E = pd.DataFrame(dict(id=np.arange(len(occ)), occ=occ, person=person, ours_nothing=ours.mean(1), ours_half=ours.mean(1), ours_left=30 * (1 - ours.mean(1)))); j = pd.DataFrame(dict(id=E.id, occ=occ, x=r.random(len(occ)))).sort_values('x').drop_duplicates('occ').id.to_numpy(); c = r.random(len(j)) < .25
        T = pd.DataFrame(dict(id=j, checked=c));
        for k in ('nothing', 'half'): T[f'two_{k}'], T[f'one_{k}'] = pair[j].mean(1), np.where(c, strong[j], np.nan)
        T['two_left'], T['one_left'] = 30 * (1 - T.two_nothing), 30 * (1 - T.one_nothing); L = level(E, T, nb=400, seed=200 + t); a = L['nothing']; err.append(a['theirs']['est'] - truth); plain.append(a['theirs_plain'] - truth); hit.append(a['theirs']['ci'][0] <= truth <= a['theirs']['ci'][1])
    print(f'level: weighted off by {np.mean(err):+.4f} on average (sd {np.std(err):.4f}), unweighted by {np.mean(plain):+.4f}; interval holds the truth in {np.mean(hit):.0%} of {len(hit)} trials')
    S_ = []
    for t in range(20):
        n = np.minimum(1 + r.geometric(.17, 800), 25); occ = np.repeat(np.arange(800), n); fam = (np.arange(800) % 22)[occ]; y = r.normal(0, .2 ** .5, 22)[fam] + r.normal(0, .3 ** .5, 800)[occ] + r.normal(0, 1.2 ** .5, len(occ)) + r.normal(0, .3 ** .5, len(occ)); M = C.Nested(y, fam, occ); v = M.fit(); S_.append(split({'everyday: S': dict(family=v[0], occupation=v[1], residual=v[2], noise=.3, between=C.between_share(v, .3), ci=[.2, .3], n=len(y), n_twice=0)})['time'])
    print('split: truth family .10, occupation .15, task .60, noise .15, job .294, tries 3.0; mean of', len(S_), 'trials', {k: round(float(np.mean([s[k] for s in S_])), 3) for k in ('family', 'occupation', 'task', 'noise', 'job', 'tries')})
    n = np.minimum(1 + r.geometric(.17, 800), 25); occ = np.repeat(np.arange(800), n); P = []
    for sd in (0., .6): z = r.random(len(occ)) < 1 / (1 + np.exp(-(1.2 + r.normal(0, sd, 800)[occ]))) if sd else r.random(len(occ)) < .77; s = spread(pd.DataFrame(dict(occ=occ.astype(str), none=z, n_matter=(~z).astype(int)))); P.append((sd, round(s['nothing']['sd'], 3), round(s['nothing']['sd_by_chance'], 3), s['nothing']['p'], round(s['nothing']['both'], 2), round(s['nothing']['both_by_chance'], 2), sum(s['nothing']['bins']), round(sum(s['nothing']['bins_by_chance']), 1), s['occupations']))
    print('spread (sd of occupations put in, seen, by chance, p, both, both by chance, sums of bins):', P)


if __name__ == '__main__': test() if sys.argv[1] == 'test' else main(sys.argv[1])
