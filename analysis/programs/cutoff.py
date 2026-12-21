"""Did the results change when the rules of the run did? (written at 08:00 UTC on 11 December, before any result had been split this way)
usage: cutoff.py <results folder> [--logs DIR] [--test] -> cutoff.json
At 06:30 UTC the limit on a program's computing time went from 260 to 1,500 seconds. At 07:08 every address outside the machine was blocked for authors and workers, and every agent got a disk of its own. The run's records say when each attempt ended and how long it took. Three groups of everyday assignments: 'first' (the attempt ended before 06:30), 'longer' (it began after 06:31 and ended before 07:08) and 'closed' (it began after 07:12, so that every machine had the new rules). Attempts in between are left out.
The order of the tasks is random, but the first pass took one task from each occupation and later ones come more often from occupations with many computer tasks. So the comparison that counts is made inside occupations: each outcome on the group, the logarithm of the hours and the kind of work, with a constant for every occupation and errors clustered by occupation. The plain means are given next to it.
Outcomes: mistakes that matter, a piece with one, nothing left to do, share of the hours saved, how many of 100 professionals would do better, minutes of the agent.
Rule, fixed here: all everyday assignments are pooled whatever comes out. If 'closed' differs from 'first' inside occupations at the 5% level on one of the three measures of the paper (hours saved or nothing left, mistakes that matter, would do better), the paper also gives its main numbers for the closed ones alone.
--test: the groups are drawn at random, to see that the program finds nothing where there is nothing."""
import argparse, calendar, json, pathlib, numpy as np, pandas as pd, core as C, sample as S
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--logs', default='/mnt/shared/logs/run2'); ap.add_argument('--test', action='store_true'); A = ap.parse_args(); X = pathlib.Path(A.data)
at = lambda h, m: calendar.timegm((2026, 12, 11, h, m, 0)); end = {}
for f in sorted(pathlib.Path(A.logs).rglob('*.jsonl')):
    for l in f.read_text(errors='replace').splitlines():
        if '"real:' not in l: continue
        try: r = json.loads(l)
        except ValueError: continue
        if r.get('ok') and str(r.get('tag', '')).startswith('real:') and r['tag'][5:].isdigit(): i = int(r['tag'][5:]); end[i] = max(end.get(i, (0, 0)), (r['t'], r['secs']))      # the last attempt counts, as in the run
d = S.Data(X); E = d.E.copy(); E['end'] = E.id.map(lambda i: end.get(i, (np.nan, 0))[0]); E['start'] = E.end - E.id.map(lambda i: end.get(i, (0, 0))[1]); E['agent'] = E.secs / 60
E['group'] = np.select([E.end < at(6, 30), (E.start > at(6, 31)) & (E.end < at(7, 8)), E.start > at(7, 12)], ['first', 'longer', 'closed'], 'left out')
if A.test: g = np.random.default_rng(1); E['group'] = g.permutation(np.repeat(['first', 'longer', 'closed'], len(E) // 3 + 1)[:len(E)])
R = dict(n=E.group.value_counts().to_dict(), no_record=int(E.end.isna().sum()), plain={}, inside={}); E = E[E.left.notna() & E.kind.notna()]; OUT = dict(n_matter='mistakes that matter', matter='a piece with one', none='no human effort needed', said='nothing left by the judges\' word alone, the measure of the plan', S='share of the hours saved, percent', worse='of 100 professionals, would do better', agent='minutes of the agent')
for g in ('first', 'longer', 'closed'):
    e = E[E.group == g]
    if len(e) >= 10: W = C.cluster_draws(e.occ, k=91).astype(float); R['plain'][g] = dict(n=len(e), occupations=int(e.occ.nunique()), hours=float(e.person.median()), **{k: dict(est=float(e[k].mean()), ci=C.ci(C.wmean(e[k], W))) for k in OUT})
for a, b in (('closed', 'first'), ('longer', 'first'), ('closed', 'longer')):
    e = E[E.group.isin([a, b])]; both = e.groupby('occ').group.nunique(); e = e[e.occ.isin(both[both == 2].index)]
    if len(e) < 40: continue
    K = pd.get_dummies(e.kind, drop_first=True).to_numpy(float); V = np.c_[(e.group == a).to_numpy(float), e.lp, K]; D = lambda m: m - pd.DataFrame(m).groupby(e.occ.to_numpy()).transform('mean').to_numpy()      # a constant for every occupation
    R['inside'][f'{a} minus {b}'] = dict(n=len(e), occupations=int(e.occ.nunique()), **{k: C.contrast(*C.ols(D(e[[k]].to_numpy(float))[:, 0], D(V), e.occ), [1] + [0] * (V.shape[1] - 1)) for k in OUT})
c = R['inside'].get('closed minus first'); R['differs'] = [k for k in ('n_matter', 'none', 'said', 'S', 'worse') if c and c[k]['p'] < .05]; json.dump(R, open(X / ('cutoff_test.json' if A.test else 'cutoff.json'), 'w'), indent=1)
if __name__ == '__main__':
    print(R['n'], 'without a record', R['no_record'])
    for g, v in R['plain'].items(): print(g, v['n'], 'in', v['occupations'], 'occupations, median hours', v['hours'], {k: (round(v[k]['est'], 3), [round(x, 3) for x in v[k]['ci']]) for k in OUT})
    for g, v in R['inside'].items(): print(g, v['n'], 'in', v['occupations'], {k: (round(v[k]['est'], 3), [round(x, 3) for x in v[k]['ci']], 'p', round(v[k]['p'], 3)) for k in OUT})
    print('differs on', R['differs'])
