"""What takes the place of the question that we no longer report ("of 100 experienced professionals, how many would hand in something better"; taken out on 2026-12-13, additions.md, with the results known). The same checks of the graders that were planned with that question, asked of the number of mistakes that matter. Nobody chose among several ways to do it: the rules are those of analyse.py (careful against hurried and sabotaged work, ties count half) and of the time checks in analyse2.py.
careful    of two pieces for the same assignment, how often the careful one has fewer mistakes that matter; on gradings made without the AI's message, because the hurried and the sabotaged pieces were graded without it
message    the same for the 50 demanding pieces of which both versions were graded with the AI's message
pairs      GDPval: on how many requests the AI's piece has no more mistakes that matter than the professional's, for the three models, beside how often human experts called the two older models' work as good or better (published)
tipping    how many more mistakes our graders would have to have missed in each of the AI's pieces than in each of the professional's before half of the AI's pieces were the worse ones (the median difference), and the mean difference
lean       the plan's correction for graders that lean toward AI (section 5), with mistakes in place of the answers: how many mistakes to add to each of the older models' pieces so that they win or tie on the published share of the requests. Counts have many ties, so this is a rough figure
usage: instead.py <results folder>      -> instead.json"""
import json, pathlib, sys, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import core as C, sample as S
X = pathlib.Path(sys.argv[1]); D = S.Data(X); p = D.p; F = S.first_grades(p); NB = C.NB; R = {}
R['careful'] = {}
for lay in ('everyday', 'hard'):
    t = F[(F.layer == lay) & (F.grading == 1)]; c = t.pivot_table(index='id', columns='variant', values='n_matter', aggfunc='first')
    for v in ('hurried', 'sabotaged'):
        if not {v, 'careful'} <= set(c): continue
        x = c[['careful', v]].dropna(); w = np.where(x.careful < x[v], 1., np.where(x.careful == x[v], .5, 0.))
        if len(x) > 4: R['careful'][f'{lay}: over {v}'] = dict(share=float(w.mean()), ties=int((w == .5).sum()), fewer=int((w == 1).sum()), more=int((w == 0).sum()), n=len(w), ci=C.ci(C.pair_boot(lambda q: q.mean(), w, nb=NB, k=91)), careful=float(x.careful.mean()), other=float(x[v].mean()), at_least_one=float((x[v] > 0).mean()), at_least_one_careful=float((x.careful > 0).mean()))
R['twice'] = {}
for lay in ('everyday', 'hard'):
    g = D.twice(lay)
    if len(g) < 10: continue
    a, b = g.n_matter1.to_numpy(float), g.n_matter2.to_numpy(float); w = np.argmax(a + b); k = np.arange(len(a)) != w
    R['twice'][lay] = dict(n=len(g), icc=C.icc(a, b), icc_ci=C.ci(C.pair_boot(C.icc, a, b, nb=NB, k=92)), icc_without_the_poorest=C.icc(a[k], b[k]), rho=C.spearman(a, b), rho_ci=C.ci(C.pair_boot(C.spearman, a, b, nb=NB, k=93)), same_yes_no=float(((a > 0) == (b > 0)).mean()), kappa_yes_no=float(C.kappa(a > 0, b > 0)), mean_abs=float(abs(a - b).mean()), means=[float(a.mean()), float(b.mean())])
if (f := X / 'plantmsg/pairs.csv').exists():      # 50 demanding pieces of which both the careful and the sabotaged version were graded with the AI's message (plantmsg.py)
    d = pd.read_csv(f); w = np.where(d.n_matter < d.n_matter_s, 1., np.where(d.n_matter == d.n_matter_s, .5, 0.)); R['message'] = dict(n=len(d), share=float(w.mean()), ties=int((w == .5).sum()), fewer=int((w == 1).sum()), ci=C.ci(C.pair_boot(lambda q: q.mean(), w, nb=NB, k=96)), careful=float(d.n_matter.mean()), sabotaged=float(d.n_matter_s.mean()))
RATE = {S.O45: (.631, 220), S.O47: (.803, 220)}; G = D.G; R['pairs'] = {}; DF = {}
for v in (S.ML, S.O45, S.O47):
    if not len(G[v]) or not len(G[S.PEOPLE]): continue
    j = G[v].join(G[S.PEOPLE], how='inner', lsuffix='_a', rsuffix='_h'); d = (j.n_matter_h - j.n_matter_a).to_numpy(float); DF[v] = pd.Series(d, j.index); W = C.cluster_draws(np.arange(len(d)), NB, 94).astype(float)
    R['pairs'][v] = dict(n=len(d), no_more=float((d >= 0).mean()), no_more_ci=C.ci(C.wmean(d >= 0, W)), fewer=float((d > 0).mean()), ties=int((d == 0).sum()), mean=float(d.mean()), mean_ci=C.ci(C.wmean(d, W)), median=float(np.median(d)), ai=float(j.n_matter_a.mean()), people=float(j.n_matter_h.mean()), published=RATE[v][0] if v in RATE else None, take_off=C.lean(d, RATE[v][0]) if v in RATE else None)
if S.ML in DF and all(v in DF for v in RATE):
    ids = sorted(set().union(*(set(x.index) for x in DF.values()))); r = C.rng(95); o = []; d0 = float(np.mean([R['pairs'][v]['take_off'] for v in RATE]))
    for b in range(NB): s = pd.Index(r.choice(ids, len(ids))); o.append(np.mean([C.lean(DF[v][s[s.isin(DF[v].index)]], np.clip(r.binomial(n, q) / n, .02, .98)) for v, (q, n) in RATE.items()]))
    R['lean'] = dict(take_off=d0, take_off_ci=C.ci(o), no_more_corrected=C.above(DF[S.ML], d0)); R['tipping'] = R['pairs'][S.ML]['median']
json.dump(R, open(X / 'instead.json', 'w'), indent=1, default=float)
if __name__ == '__main__': print(json.dumps(R, indent=1, default=lambda v: round(float(v), 4)))
