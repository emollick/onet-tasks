"""Judges from other companies on demanding work: the middle of the range across graders (written on 2026-12-12 at 08:35 UTC, before any of their answers about demanding work was read).
usage: middle.py <results folder> [--outside /mnt/shared/outside/demanding]   -> middle.json, middle_tasks.csv in the results folder
       middle.py test            invented answers with known results
Who answered: two of three cheaper models (GPT-6.1 Terra, Muse Ember, DeepSeek V4.1 Flash), drawn at random, said what is left to do, with our list of confirmed mistakes and the AI's message in hand. They were asked about 99 demanding assignments drawn at random (the same lines of O*NET that they had gone through on their own in everyday work) and about every other one of the first round of demanding work in which our checker had confirmed no mistake that matters. The plan is that of the agent who asks them (plan.md in the outside folder, 05:59 UTC).
A piece needs no human effort if the judge leaves nothing to do AND our checker confirmed no mistake that matters, so a piece with such a mistake fails whatever anybody says. Our side is the grading with the message, which is the one that they saw the list of.
first      the first round of demanding work (data/first_round.json), as if all of it had been judged: pieces with a confirmed mistake that matters count as they are, and those without one that nobody was asked about are stood in for by those that were. theirs = the mean of the two answers, ours = our three judges taken one at a time, ours_middle = the middle one of the three, as everywhere else in the paper
all        the same for all demanding assignments: our single judgments over all of them, plus the mean difference theirs minus ours in the first round, each weighted by the number of tasks in its occupation (as alltasks.py does it for everyday work)
           more (added on 2026-12-12 at 09:35, after the first count): the judges' word alone, at most half an hour left, the minutes left and the hours saved for all demanding assignments. The 99 drawn at random turned out harder than most (our graders pass 5% of them and 12% of all), so a plain mean over them would not do. The mean difference theirs minus ours is taken by what is on our list (no mistake that matters: every piece that they were asked about; one; two or more: the 99), and each of the three gets the weight that it has among all demanding assignments. The word alone is a share near zero, where adding a difference can end below the share that passes the rule, so it is the sum of that share and of their own answers about the pieces in the other two groups
sample     the 99 drawn at random: the share that needs no human effort, the judges' word alone (said), at most half an hour left, the minutes left and the hours saved, theirs and ours
everyday   the everyday version of the same lines: the same judges' answers then (onejob_tasks.csv; without the message on both sides)
by_list    what each side says by what is on our list
judges     each model, with ours on the same pieces
agree      how often the two answers agree, and by chance
hours      their hours for the task over ours
--level everyday (written on 2026-12-12 at 16:05 UTC, before anybody had been asked) the same for everyday work, if the outside judges are asked about it a second time, now with the AI's message (plan of the agent who asks them: everyday_msg/plan.md, 11:15 UTC; it waits for money) -> middle_everyday.json, middle_everyday_tasks.csv. The first round is then the 837 tasks that the same judges had gone through with the files alone, and in 'before' stand those answers held against our newest list, which is what the paper reports as long as nobody was asked again, with the change
           same (added on 2026-12-13 at 04:38 UTC, when the answers were known): did the message change the judges' minds? The pieces on which our checker confirmed no mistake that matters either time, with the same two judges' answers from the files alone (before) and with the message (after); beside them the share on which our own middle judge left nothing to do, over all the tasks that both were asked about, and the number of these on which our checker confirmed a mistake that matters
Minutes are capped at our hours for the task. Where a judge left nothing although our list has a mistake that matters, the minutes of the repairs count (fixes.py), for them as for us. Intervals: occupations drawn again, 5,000 times; where fewer than ten pieces pass, the exact binomial interval is given as well."""
import argparse, json, pathlib, sys, numpy as np, pandas as pd, core as C
from scipy import stats
JUDGES = ('terra', 'ember', 'deepseek'); js = lambda f: json.loads(f.read_text()) if f.exists() else None


def vote(V, j, i, name='demanding_msg'):
    d = V / 'votes' / j / name / str(i); x, y = js(d / 'real/time/t1.json'), js(d / 'a/hours/h1.json') or {}
    if x is None: return None
    m = 0. if x['left'] == 'nothing' else float(sum(float(t['minutes']) for t in x['todo'])) if x['left'] == 'some work' else np.inf; return dict(judge=j, minutes=m, hours=float(y['hours']) if y.get('hours') else np.nan)


def exact(k, n): b = stats.beta.ppf; return [0. if k == 0 else float(b(.025, k, n - k + 1)), 1. if k == n else float(b(.975, k + 1, n - k))]


def count(Q, plan, first, get, votes_of, everyday=None, nb=C.NB, before=None):
    """Q: our demanding pieces (id, occ, person, lefts, left_said, n_matter, n_mistakes, fix); plan: {'quick': {task: judges}, 'open': {...}}; first: ids of the first round; get(judge, task) -> an answer or None"""
    Q = Q[Q.left_said.notna()].reset_index(drop=True); asked = {**plan['open'], **plan['quick']}; rows = []; cap = lambda m, h: min(m, 60 * h)
    for e in Q[Q.id.isin(first)].itertuples():
        two = [v for j in asked.get(e.id, []) if (v := get(j, e.id))]; two = two if len(two) == 2 else []; own = votes_of(e.lefts); o = dict(id=e.id, occ=e.occ, person=e.person, n_matter=e.n_matter, n_mistakes=e.n_mistakes, clean=e.n_matter == 0, sample=e.id in plan['quick'], asked=bool(two), ours_said=np.mean([x == 0 for x in own]), mid_said=float(e.left_said == 0)); put = lambda m: float(e.fix) if m == 0 and e.n_matter > 0 and e.fix == e.fix else m
        for s, v in (('ours', own), ('two', [q['minutes'] for q in two])):
            if v: o |= {f'{s}_said': np.mean([x == 0 for x in v]), f'{s}_half': np.mean([put(x) <= 30 for x in v]), f'{s}_left': np.mean([cap(put(x), e.person) for x in v])}
        o['ratio'] = np.nanmean([np.log(q['hours'] / e.person) if q['hours'] > 0 else np.nan for q in two]) if any(q['hours'] > 0 for q in two) else np.nan; o['two'] = two; rows.append(o)
    T = pd.DataFrame(rows); ok = T.clean.to_numpy(bool)
    for s in ('ours', 'mid', 'two'): T[f'{s}_nothing'] = np.where(ok, T[f'{s}_said'], 0.)      # a confirmed mistake that matters decides it
    use = (~ok | T.asked).to_numpy(); w = np.where(ok, ok.sum() / max((ok & T.asked).sum(), 1), 1.) * use; W = C.cluster_draws(T.occ, nb=nb, k=111).astype(float); r = lambda e, b: dict(est=float(e), ci=C.ci(b)); x = {s: np.nan_to_num(T[f'{s}_nothing'].to_numpy(float)) for s in ('ours', 'mid', 'two')}; m = lambda v: ((w * v).sum() / w.sum(), (W * w * v).sum(1) / (W * w).sum(1)); R = {}
    R['n'] = dict(first=len(T), clean=int(ok.sum()), clean_asked=int((ok & T.asked).sum()), sample=int(T['sample'].sum()), sample_asked=int((T['sample'] & T.asked).sum()), asked=int(T.asked.sum()), all=len(Q), planned={k: len(v) for k, v in plan.items()})
    a, b, c = m(x['two']), m(x['ours']), m(x['mid']); R['first'] = dict(theirs=r(*a), ours=r(*b), ours_middle=r(*c), difference=r(a[0] - b[0], a[1] - b[1]), theirs_if_clean=float(T.two_said[ok & T.asked].mean()), ours_if_clean=float(T.ours_said[ok & T.asked].mean()), clean=float(ok.mean()), ours_on_all=float(T.ours_nothing.mean()), middle_on_all=float(T.mid_nothing.mean()))
    if before is not None:      # the same judges' answers from the files alone, held against the list that counts now, on the same tasks and with the same weights
        y = before.set_index('id').reindex(T.id); held = np.where(ok, y.two_said.to_numpy(float), 0.); assert np.isfinite(held).all(); e, g = m(held), m(np.nan_to_num(T.two_nothing.to_numpy(float)) - held * use); R['before'] = dict(held=r(*e), change=r(*g), files_alone=float(y.two_nothing.mean()), said_if_clean=float(held[ok & T.asked].mean()))
    # ---- all demanding work
    own = np.array([np.mean([z == 0 for z in votes_of(l)]) if k == 0 else 0. for l, k in zip(Q.lefts, Q.n_matter)]); at = {i: k for k, i in enumerate(Q.id)}; J = T[use]; ix = J.id.map(at).to_numpy(); N, n = Q.groupby('occ').size(), J.groupby('occ').size(); wj = np.array([N[o] / n[o] for o in J.occ], float) * w[use]; WQ = np.vstack([np.ones(len(Q)), C.cluster_draws(Q.occ, nb=nb, k=112)]); d = (J.two_nothing - J.ours_nothing).to_numpy(float)
    u = (WQ @ own) / WQ.sum(1); g = g_rule = (WQ[:, ix] @ (wj * d)) / (WQ[:, ix] @ wj); R['all'] = dict(ours=r(u[0], u[1:]), theirs=r(max(u[0] + g[0], 0.), np.maximum(u[1:] + g[1:], 0.)), difference=r(g[0], g[1:]), tasks=len(Q), judged=int(len(J)))
    # the other measures for all demanding work, by what is on our list
    def mine(e): v = [float(e.fix) if x == 0 and e.n_matter > 0 and e.fix == e.fix else x for x in votes_of(e.lefts)]; return np.mean([x == 0 for x in votes_of(e.lefts)]), np.mean([x <= 30 for x in v]), np.mean([cap(x, e.person) for x in v])
    M = np.array([mine(e) for e in Q.itertuples()]); gq, gt = np.minimum(Q.n_matter.to_numpy(int), 2), np.minimum(T.n_matter.to_numpy(int), 2); hours = 60 * Q.person.to_numpy(float); every = (T.asked & ((gt == 0) | T['sample'])).to_numpy(); go = lambda v: (WQ @ v) / WQ.sum(1); D = {}
    for c, k in enumerate(('said', 'half', 'left')):
        g = 0.
        for s in (0, 1, 2):
            z = every & (gt == s)
            if z.any(): j = T[z]; v = ((j.two_said * (s > 0)) if k == 'said' else j[f'two_{k}'] - j[f'ours_{k}']).to_numpy(float); nn = j.groupby('occ').size(); ww = np.array([N[o] / nn[o] for o in j.occ], float); at_ = j.id.map(at).to_numpy(); X = WQ[:, at_]; b = X @ ww; g = g + go((gq == s).astype(float)) * np.where(b > 0, (X @ (ww * v)) / np.where(b > 0, b, 1.), (ww * v).sum() / ww.sum())
        D[k] = (go(M[:, c]), g)
    D['said'] = (D['said'][0], np.maximum(u + g_rule, 0.) + D['said'][1] - D['said'][0]); R['all']['more'] = {k: dict(ours=r(o[0], o[1:]), theirs=r(o[0] + g[0], o[1:] + g[1:]), difference=r(g[0], g[1:])) for k, (o, g) in D.items()}; o, g = D['left']; h_ = go(hours); R['all']['more']['saved'] = dict(ours=r(1 - o[0] / h_[0], 1 - o[1:] / h_[1:]), theirs=r(1 - (o[0] + g[0]) / h_[0], 1 - (o[1:] + g[1:]) / h_[1:]), difference=r(-g[0] / h_[0], -g[1:] / h_[1:])); R['all']['by'] = {str(s): dict(share=float((gq == s).mean()), asked=int((every & (gt == s)).sum())) for s in (0, 1, 2)}
    # ---- the pieces drawn at random
    S = T[(T['sample'] & T.asked).to_numpy()].reset_index(drop=True); WS = C.cluster_draws(S.occ, nb=nb, k=113).astype(float); mean = lambda v: r(np.mean(v), C.wmean(v, WS)); h = 60 * S.person.to_numpy(float); R['sample'] = {}
    for k in ('nothing', 'said', 'half', 'left'): o, t = (S[f'{s}_{k}'].to_numpy(float) for s in ('ours', 'two')); R['sample'][k] = dict(theirs=mean(t), ours=mean(o), difference=mean(t - o))
    R['sample']['nothing'] |= dict(ours_middle=mean(S.mid_nothing.to_numpy(float)), exact=exact(int(round(S.two_nothing.sum())), len(S)), k=float(S.two_nothing.sum()), middle_k=int(S.mid_nothing.sum()), middle_exact=exact(int(S.mid_nothing.sum()), len(S))); R['sample']['said']['ours_middle'] = mean(S.mid_said.to_numpy(float)); f = lambda v, q: 1 - (q * v).sum(-1) / (q * h).sum(-1); o, t, one = S.ours_left.to_numpy(float), S.two_left.to_numpy(float), np.ones(len(S)); R['sample']['saved'] = dict(theirs=r(f(t, one), f(t, WS)), ours=r(f(o, one), f(o, WS)), difference=r(f(t, one) - f(o, one), f(t, WS) - f(o, WS)))
    if everyday is not None:
        e = everyday.set_index('id'); q = S[S.id.isin(e.index)]; y = e.loc[q.id]; R['everyday'] = dict(n=len(q), **{k: dict(theirs=float(y[f'two_{k}'].mean()), ours=float(y[f'ours_{k}'].mean()), demanding_theirs=float(q[f'two_{k}'].mean()), demanding_ours=float(q[f'ours_{k}'].mean())) for k in ('nothing', 'said')})
    lab = np.where(T.n_matter >= 2, 'two or more that matter', np.where(T.n_matter == 1, 'one that matters', np.where(T.n_mistakes > 0, 'only slips', 'no mistake'))); A = T.asked.to_numpy(); R['by_list'] = {k: dict(n=int(z.sum()), pair=float(T.two_said[z].mean()), ours=float(T.ours_said[z].mean()), middle=float(T.mid_said[z].mean())) for k in ('no mistake', 'only slips', 'one that matters', 'two or more that matter') if (z := A & (lab == k)).any()}
    P = [dict(judge=v['judge'], said=float(v['minutes'] == 0), nothing=float(v['minutes'] == 0 and t.clean), left=cap(v['minutes'], t.person), ratio=np.log(v['hours'] / t.person) if v['hours'] > 0 else np.nan, ours_said=t.ours_said, ours_nothing=t.ours_nothing, ours_left=t.ours_left, clean=t.clean) for t in S.itertuples() for v in t.two]; P = pd.DataFrame(P); R['judges'] = {j: dict(n=len(z), hours=float(np.exp(z.ratio.mean())), **{k: float(z[k].mean()) for k in ('nothing', 'said', 'left', 'ours_nothing', 'ours_said', 'ours_left')}) for j, z in P.groupby('judge')}
    a, b = (np.array([v[k]['minutes'] == 0 for v in T.two[A]], float) for k in (0, 1)); R['agree'] = dict(n=len(a), agree=float((a == b).mean()), chance=float(a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean()))); v = S.ratio.to_numpy(float); z = np.isfinite(v); R['hours'] = dict(est=float(np.exp(v[z].mean())), ci=C.ci(np.exp(C.wmean(np.where(z, v, 0.), WS * z))), n=int(z.sum()))
    return R, T.drop(columns='two')


def main(X, V, level='demanding'):
    import sample as S
    if level == 'everyday': return main_everyday(X, V, S)
    plan = {n: {int(u['task']): u['judges'] for u in js(V / f'plans/{n}.json')['units']} for n in ('quick', 'open')}; first = set(json.loads((pathlib.Path(__file__).resolve().parent.parent / 'data/first_round.json').read_text())); Q = S.Data(X).Q; Q = Q[Q.msg == 1] if 'msg' in Q else Q; e = X / 'onejob_tasks.csv'; R, T = count(Q, plan, first, lambda j, i: vote(V, j, i), S.votes, pd.read_csv(e) if e.exists() else None)
    T.to_csv(X / 'middle_tasks.csv', index=False); (X / 'middle.json').write_text(json.dumps(R, indent=1, default=float)); p = lambda d: f"{d['est']:.3f} [{d['ci'][0]:.3f}, {d['ci'][1]:.3f}]"; print(R['n']); print('first round', {k: p(v) if isinstance(v, dict) else round(v, 3) for k, v in R['first'].items()}); print('all', {k: p(v) if isinstance(v, dict) and 'est' in v else v for k, v in R['all'].items() if k != 'more'}); [print('all', k, {a: p(b) for a, b in v.items()}) for k, v in R['all']['more'].items()]; [print('sample', k, {a: p(b) if isinstance(b, dict) else b for a, b in v.items()}) for k, v in R['sample'].items()]; print(R.get('everyday')); print(R['by_list']); print(R['judges']); print(R['agree'], R['hours'])


def main_everyday(X, V, S):
    plan = {n: {int(u['task']): u['judges'] for u in js(V / f'plans/{n}.json')['units']} for n in ('quick', 'open')}; b = pd.read_csv(X / 'onejob_tasks.csv'); E = S.Data(X).E; E = E[E.msg == 1] if 'msg' in E else E.iloc[:0]; first = {int(u['task']) for u in (js(V.parent / 'plans/onejob.json') or js(pathlib.Path('/mnt/shared/outside/plans/onejob.json')))['units']} & set(b.id); R, T = count(E, plan, first, lambda j, i: vote(V, j, i, 'everyday_msg'), S.votes, before=b); R['n']['without_second_grading'] = len(first - set(E.id))
    y = b.set_index('id').reindex(T.id); z = ((y.n_matter.to_numpy(float) == 0) & T.clean.to_numpy(bool) & T.asked.to_numpy(bool)); u, v, W = y.two_said.to_numpy(float)[z], T.two_said.to_numpy(float)[z], C.cluster_draws(T.occ.to_numpy()[z], nb=C.NB, k=114).astype(float); q = lambda x: dict(est=float(x.mean()), ci=C.ci(C.wmean(x, W)))
    R['same'] = dict(pieces=int(z.sum()), before=q(u), after=q(v), change=q(v - u), ours_before=float(b[b.id.isin(T.id)].mid_said.mean()), ours_after=float(T.mid_said.mean()), confirmed_before=int((y.n_matter > 0).sum()), confirmed_after=int((~T.clean).sum()))
    T.to_csv(X / 'middle_everyday_tasks.csv', index=False); (X / 'middle_everyday.json').write_text(json.dumps(R, indent=1, default=float)); p = lambda d: f"{d['est']:.3f} [{d['ci'][0]:.3f}, {d['ci'][1]:.3f}]"; print(R['n']); print('837', {k: p(v) if isinstance(v, dict) else round(v, 3) for k, v in R['first'].items()}); print('before', {k: p(v) if isinstance(v, dict) else round(v, 3) for k, v in R['before'].items()}); print('all', {k: p(v) if isinstance(v, dict) and 'est' in v else v for k, v in R['all'].items() if k != 'more'}); [print('all', k, {a: p(q) for a, q in v.items()}) for k, v in R['all']['more'].items()]; print(R['by_list']); print(R['agree'])


def test():
    """4,000 invented demanding assignments in 700 occupations, 890 of them in the first round. 20% have no mistake that matters; of those our judges leave nothing in 95% and theirs in 70%"""
    g = np.random.default_rng(5); n = 4000; occ = np.r_[np.arange(700), g.integers(0, 700, n - 700)]; clean = g.random(n) < .2; left = lambda p, k: ' '.join('0' if clean[k] and g.random() < p else '25' if g.random() < .5 else '70' for _ in range(3)); Q = pd.DataFrame(dict(id=np.arange(n), occ=[f'o{o}' for o in occ], person=g.choice([8., 16., 24.], n), n_matter=np.where(clean, 0, g.integers(1, 5, n)), n_mistakes=6, fix=np.nan, lefts=[left(.95, k) for k in range(n)])); Q['left_said'] = [float(np.median([float(x) for x in l.split()])) for l in Q.lefts]
    first = set(range(890)); pick = lambda: list(g.choice(JUDGES, 2, replace=False)); s = g.choice(890, 99, replace=False); plan = dict(quick={int(i): pick() for i in s}, open={i: pick() for i in range(890) if clean[i] and i not in set(s) and g.random() < .95}); ans = {}
    def get(j, i):
        if (j, i) not in ans: ans[j, i] = dict(judge=j, minutes=0. if g.random() < (.7 if clean[i] else .05) else 40., hours=float(Q.person[i]) * 1.2)
        return ans[j, i]
    R, _ = count(Q, plan, first, get, lambda l: [float(x) for x in l.split()], nb=500); f, a = R['first'], R['all']; c = clean[:890].mean(); print(R['n']); print('theirs, first round', f['theirs'], 'expected', round(.7 * c, 3)); print('ours', f['ours'], 'expected', round(.95 * c, 3)); print('all: theirs', a['theirs'], 'expected', round(.7 * clean.mean(), 3)); print('sample', R['sample']['nothing']['theirs'], R['sample']['said']['theirs']); print(R['by_list']); print(R['hours'], R['agree'])
    own = Q.lefts.map(lambda l: np.mean([x == '0' for x in l.split()])).mean(); m = a['more']; print('word alone, all:', m['said'], 'expected', round(.7 * clean.mean() + .05 * (1 - clean.mean()), 3), 'ours', round(own, 3)); e40 = np.where(clean, .3 * 40, .95 * 40); print('minutes', m['left'], 'expected', round(e40.mean(), 1)); print('hours saved', m['saved'], 'expected', round(1 - e40.sum() / (60 * Q.person.sum()), 4))
    assert abs(m['said']['theirs']['est'] - (.7 * clean.mean() + .05 * (1 - clean.mean()))) < .03 and abs(m['said']['ours']['est'] - own) < 1e-9 and abs(m['left']['theirs']['est'] - e40.mean()) < 4 and abs(m['saved']['theirs']['est'] - (1 - e40.sum() / (60 * Q.person.sum()))) < .005
    assert abs(f['theirs']['est'] - .7 * c) < .02 and abs(f['ours']['est'] - .95 * c) < .01 and abs(a['theirs']['est'] - .7 * clean.mean()) < .02 and f['theirs']['ci'][0] < .7 * c < f['theirs']['ci'][1] and abs(R['hours']['est'] - 1.2) < 1e-6 and abs(R['first']['theirs_if_clean'] - .7) < .06; print('as it should be')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test': test()
    else: ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--level', default='demanding', choices=['demanding', 'everyday']); ap.add_argument('--outside'); A = ap.parse_args(); main(pathlib.Path(A.data), pathlib.Path(A.outside or f"/mnt/shared/outside/{'demanding' if A.level == 'demanding' else 'everyday_msg'}"), A.level)
