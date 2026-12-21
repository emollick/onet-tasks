"""GPT-4's and people's labels of "exposure" (Eloundou, Manning, Mishkin and Rock 2024) against what came back, with two of their classes counted as one. Added on 2026-12-13, with the results known (additions.md). Their rubric sorts a task into E1 (a language model alone cuts the time by half or more), E2 (it would take software built on the model; image skills, E3, are counted with it) and E0 (neither). E2 stands for what the model of early 2023 could not do by itself: take in more than about 2,000 words, look something up, search an organization's files, read PDFs and pictures. The agents of today do all that, so a task counts as exposed here if it is in E1 or in E2. Over an occupation the share of such tasks is the third of the three measures that the authors published themselves (E1 + E2, columns *_gamma in their file). The tests fixed in advance used their second measure (E1 + half of E2) and keep it; those numbers stay in results.json and results2.json.
labels     how the labels fall on our three kinds of tasks (done at a computer, partly, not)
task       our work for exposed and for unexposed computer tasks, and the difference (intervals from drawing occupations again)
three_classes, split    what the three classes say when they are kept apart: the same for each, and the second against the first at the same size of the task
half       on how many tasks of each class the AI saves at least half of the hours, which is what the rubric asks: if nobody checks, if the piece is read through, and after a review as long as GDPval's
occ        rank correlation over occupations between the published share of exposed tasks and what came back: mistakes that matter per piece, share of the hours saved, share that needs no human effort; "same_size": the same with the average size of the occupation's tasks held constant (partial rank correlation); "five": the same for the occupations with at least five tasks, the ones in the figure
look_at    how much of the differences between assignments the label explains in occupations it has not seen (the cross-validation of more.py); beside it the label with three classes, people's label, and the published share of exposed tasks of the task's occupation
workers    as in sorting.py: the share of exposed tasks against the workers' own answers on how important working with computers is
usage: exposed.py <results folder>      -> exposed.json"""
import json, pathlib, sys, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import core as C, sample as S
X = pathlib.Path(sys.argv[1]); NB = C.NB; R = {}
L = pd.read_csv(H / 'ext/externals.csv')[['id', 'occ', 'cls', 'gpt4_exposure', 'human_exposure_agg']]; Y = pd.read_csv(H / 'ext/occ_external.csv')
one = lambda s: s.map({'E0': 0., 'E1': 1., 'E2': 1., 'E3': 1.}); L['gpt4'], L['people'] = one(L.gpt4_exposure), one(L.human_exposure_agg)
R['labels'] = {k: dict(n=int(len(g)), labeled=int(g.gpt4.notna().sum()), gpt4=float(g.gpt4.mean()), people=float(g.people.mean()), gpt4_alone=float((g.gpt4_exposure == 'E1')[g.gpt4.notna()].mean()), gpt4_software=float(g.gpt4_exposure.isin(['E2', 'E3'])[g.gpt4.notna()].mean()), gpt4_neither=int((g.gpt4 == 0).sum()), gpt4_exposed=int(g.gpt4.sum()), people_neither=int((g.people == 0).sum())) for k, g in [*L.groupby('cls'), ('all', L)]}
E = S.Data(X).E.drop(columns=['cls'], errors='ignore').merge(L[['id', 'gpt4_exposure', 'gpt4', 'people']], on='id', how='left').reset_index(drop=True)
OUT = {'n_matter': 'n_matter', 'matter': 'matter', 'saved': 'S', 'none': 'none', 'said': 'said'}
OUT = {k: v for k, v in OUT.items() if E[v].notna().any()}
R['task'] = {}
for who in ('gpt4', 'people'):
    z = E[E[who].notna()]; W = C.cluster_draws(z.occ, NB, 96).astype(float); e, u = z[who].to_numpy() == 1, z[who].to_numpy() == 0; o = dict(n_exposed=int(e.sum()), n_not=int(u.sum()))
    for k, c in OUT.items():
        y = z[c].to_numpy(float); ok = ~np.isnan(y); f = lambda m: (W[:, m & ok] * y[m & ok]).sum(1) / W[:, m & ok].sum(1); d = f(e) - f(u); o[k] = dict(exposed=float(y[e & ok].mean()), not_exposed=float(y[u & ok].mean()), difference=float(y[e & ok].mean() - y[u & ok].mean()), ci=C.ci(d), p=C.pboot(d))
    for k, c in (('hours', 'person'), ('hours_first', 'hours')):
        if z[c].notna().any(): o[k] = [float(z[c][e].median()), float(z[c][u].median())]
    R['task'][who] = o
three = E[E.gpt4.notna()].assign(k=lambda t: t.gpt4_exposure.replace({'E3': 'E2'})); R['three_classes'] = {k: dict(n=len(g), hours=float(g.person.median()) if g.person.notna().any() else None, **{a: float(g[c].mean()) for a, c in OUT.items()}) for k, g in three.groupby('k')}
if E.saved.notna().any():      # the rubric's own yardstick: is the time cut by at least half? As defined, with the time to read the piece through, and with a review like GDPval's (27% of the hours); "short": the pieces that miss it
    g = three[three.saved.notna()].assign(**{w: lambda t, c=c: 1 - (t.left + (t.reading if c == 'read' else c * 60 * t.person)) / (60 * t.person) for w, c in (('nobody', 0.), ('read', 'read'), ('review', .27))}); R['half'] = {k: dict(n=len(z), **{w: dict(est=float((z[w] >= .5).mean()), short=int((z[w] < .5).sum())) for w in ('nobody', 'read', 'review')}) for k, z in [*g.groupby('k'), ('all', g), ('exposed', g[g.gpt4 == 1])]}
if E.lp.notna().any():
    g = three[three.k.isin(['E1', 'E2']) & three.lp.notna()]; o_ = np.ones(len(g)); R['split'] = {a: dict(alone=C.contrast(*C.ols(g[c], np.c_[o_, g.k == 'E2'], g.occ), [0, 1]), same_size=C.contrast(*C.ols(g[c], np.c_[o_, g.k == 'E2', g.lp], g.occ), [0, 1, 0])) for a, c in OUT.items()}
m = E.groupby('occ').agg(**{k: (c, 'mean') for k, c in OUT.items()}, counted=('gpt4', 'mean'), tasks=('id', 'size'), size=('lp', 'mean')).reset_index().merge(Y, on='occ', how='left'); R['occ'] = {}
def partial(y, x, z): a, b, c = C.spearman(y, x), C.spearman(y, z), C.spearman(x, z); return (a - b * c) / np.sqrt((1 - b * b) * (1 - c * c))
for s in ('dv_rating_gamma', 'human_rating_gamma', 'dv_rating_beta', 'dv_rating_alpha', 'counted'):
    z = m[m[s].notna()]; R['occ'][s] = dict(n=len(z), median=float(z[s].median()), at_one=float((z[s] >= .9999).mean()))
    for k in OUT: q = z[z[k].notna()]; R['occ'][s][k] = dict(est=C.spearman(q[k], q[s]), ci=C.ci(C.pair_boot(C.spearman, q[k], q[s], nb=NB, k=97)), n=len(q), **(dict(same_size=partial(q[k], q[s], q['size']), same_size_ci=C.ci(C.pair_boot(partial, q[k], q[s], q['size'], nb=NB, k=97))) if q['size'].notna().all() else {}))
    if z['size'].notna().all(): R['occ'][s]['size'] = dict(est=C.spearman(z['size'], z[s]), n=len(z))
    z = z[z.tasks >= 5]; R['occ'][s]['five'] = {k: dict(est=C.spearman(q[k], q[s]), ci=C.ci(C.pair_boot(C.spearman, q[k], q[s], nb=NB, k=97)), n=len(q)) for k in OUT for q in [z[z[k].notna()]] if len(q) > 50}      # only the occupations with at least five tasks, which are the ones in the figure


def cv(y, A, gr, reps=20, lam=(1, 3, 10, 30, 100, 300, 1000)):      # as in more.py: ridge regression, ten folds of whole occupations, penalty chosen inside the training folds
    u, g = np.unique(gr, return_inverse=True); r = C.rng(57); out = []
    def fit(A, b, l): m, v = A.mean(0), b.mean(); Z = A - m; return m, v, np.linalg.solve(Z.T @ Z + l * np.eye(A.shape[1]), Z.T @ (b - v))
    for _ in range(reps):
        fo = (r.permutation(len(u)) % 10)[g]; p = np.zeros(len(y))
        for j in range(10):
            tr = fo != j; h = fo % 5; er = []
            for l in lam: er.append(sum(((y[tr & (h == q)] - (lambda t: t[1] + (A[tr & (h == q)] - t[0]) @ t[2])(fit(A[tr & (h != q)], y[tr & (h != q)], l))) ** 2).sum() for q in range(5) if (tr & (h == q)).any()))
            t = fit(A[tr], y[tr], lam[int(np.argmin(er))]); p[~tr] = t[1] + (A[~tr] - t[0]) @ t[2]
        out.append(1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum())
    return float(np.mean(out))


sc = lambda x: ((x.fillna(x.median()) - x.mean()) / x.std()).to_numpy()[:, None]; cls = pd.get_dummies(E.gpt4_exposure.fillna('none').replace({'E3': 'E2'})).astype(float).to_numpy()
ok = E.n_matter.notna() & (E.S.notna() if E.S.notna().any() else True); E['score'] = E.occ.map(Y.set_index('occ').dv_rating_gamma); f = E[ok]; R['look_at'] = {k: dict(exposed=cv(f[c].to_numpy(float), sc(f.gpt4), f.occ.to_numpy()), three_classes=cv(f[c].to_numpy(float), cls[ok.to_numpy()], f.occ.to_numpy()), people=cv(f[c].to_numpy(float), sc(f.people), f.occ.to_numpy()), occupation=cv(f[c].to_numpy(float), sc(f.score), f.occ.to_numpy())) for k, c in OUT.items() if k in ('n_matter', 'none', 'saved')}
P = pathlib.Path('/mnt/shared/data'); srt = json.load(open(P / 'task_sort.json')); t = pd.DataFrame([dict(occ=x['occ'], computer=float(srt[str(x['id'])]['cls'] == 'computer')) for x in S.D['tasks']]).groupby('occ').computer.mean().rename('computer')
w = pd.read_csv(H / 'ext/onet31_two_activities.csv'); w = w[(w['Scale ID'] == 'IM') & (w['Element ID'] == '4.A.3.b.1')].set_index('O*NET-SOC Code')['Data Value'].rename('computers'); q = pd.concat([t, w, Y.set_index('occ')], axis=1).dropna(subset=['computer', 'computers', 'dv_rating_gamma', 'human_rating_gamma'])
R['workers'] = {k: dict(est=C.spearman(q[c], q.computers), ci=C.ci(C.pair_boot(C.spearman, q[c], q.computers, nb=NB, k=98)), n=len(q)) for k, c in (('ours', 'computer'), ('gpt4', 'dv_rating_gamma'), ('people', 'human_rating_gamma'), ('gpt4_middle_measure', 'dv_rating_beta'), ('people_middle_measure', 'human_rating_beta'))}
json.dump(R, open(X / 'exposed.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, list) else round(v, 3) if isinstance(v, float) else v
    for k, v in R.items():
        print(k)
        for a, b in v.items(): print('   ', a, json.dumps(r(b)))
