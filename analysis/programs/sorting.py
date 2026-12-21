"""Does our sorting of O*NET's tasks agree with what people in the jobs say about computers? Exploratory, planned on 2026-12-12 at 09:46 UTC, before any of these numbers had been looked at (additions.md).
For nearly every occupation O*NET has asked workers, and for some jobs experts, how important each of 41 activities is in the job, from 1 to 5 (file work_activities of release 31.0). Two of them fit: "Working with Computers" (4.A.3.b.1) and "Performing General Physical Activities" (4.A.3.a.1).
main      rank correlation over occupations between the share of an occupation's tasks that we call computer work and the importance of working with computers
beside it the same with the tasks that are computer work in part counted as half; the share that is neither against physical activities; GPT-4's exposure scores (Eloundou and colleagues, beta) and those of their human raters against the same importance, on the occupations that have both; only jobs whose workers answered themselves; and the share of computer tasks in the fifths of the jobs with the lowest and the highest importance
usage: sorting.py <results folder>      -> sorting.json. Intervals from drawing occupations again (5,000 times)"""
import csv, json, pathlib, sys, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import core as C
X = pathlib.Path(sys.argv[1]); P = pathlib.Path('/mnt/shared/data'); D = json.load(open(P / 'onet31.json')); S = json.load(open(P / 'task_sort.json'))
t = pd.DataFrame([dict(occ=x['occ'], cls=S[str(x['id'])]['cls']) for x in D['tasks']]); g = t.groupby('occ').cls; o = pd.DataFrame(dict(n=g.size(), computer=g.apply(lambda c: (c == 'computer').mean()), part=g.apply(lambda c: (c == 'part').mean()), neither=g.apply(lambda c: (c == 'not').mean())))
assert abs(o.computer + o.part + o.neither - 1).max() < 1e-9
w = pd.read_csv(H / 'ext/onet31_two_activities.csv')      # the rows for the two activities in work_activities.csv of O*NET 31.0 (onetcenter.org, CC BY 4.0)
w = w[w['Scale ID'] == 'IM']; pick = lambda e: w[w['Element ID'] == e].set_index('O*NET-SOC Code')
pc, ph = pick('4.A.3.b.1'), pick('4.A.3.a.1'); assert set(pc['Element Name']) == {'Working with Computers'} and set(ph['Element Name']) == {'Performing General Physical Activities'}
o = o.join(pc['Data Value'].rename('computers')).join(pc['Domain Source'].rename('source')).join(ph['Data Value'].rename('physical')); e = pd.read_csv(H / 'ext/occ_external.csv').set_index('occ'); o = o.join(e[['dv_rating_beta', 'human_rating_beta']]); o['half'] = o.computer + o.part / 2
rng = np.random.default_rng(931)


def rho(a, b, q):
    q = q[[a, b]].dropna(); x, y = q[a].to_numpy(), q[b].to_numpy(); r = lambda i: np.corrcoef(pd.Series(x[i]).rank(), pd.Series(y[i]).rank())[0, 1]; n = len(q)
    return dict(est=float(r(np.arange(n))), ci=C.ci(np.array([r(rng.integers(0, n, n)) for _ in range(C.NB)])), n=n)


own = o[o.source == 'Incumbent']; q = o.dropna(subset=['computers']); c = q.computers.rank(pct=True, method='first'); lo, hi = q[c <= .2], q[c > .8]; both = o.dropna(subset=['computers', 'dv_rating_beta', 'human_rating_beta'])
R = dict(occupations=len(o), rated=len(q), incumbents=len(own), main=rho('computer', 'computers', o), half=rho('half', 'computers', o), physical=rho('neither', 'physical', o), workers_only=rho('computer', 'computers', own), same_jobs=dict(ours=rho('computer', 'computers', both), gpt4=rho('dv_rating_beta', 'computers', both), people=rho('human_rating_beta', 'computers', both)),
         fifths=dict(lowest=dict(n=len(lo), computer=float(lo.computer.mean()), importance=float(lo.computers.mean())), highest=dict(n=len(hi), computer=float(hi.computer.mean()), importance=float(hi.computers.mean()))))
(X / 'sorting.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
