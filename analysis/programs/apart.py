"""How far two outside judges agree about a single piece when each works alone (exploratory: written after the agent that ran the outside judges had reported that they hardly do).
usage: apart.py <results folder> [--outside DIR] -> apart.json
Who: the everyday assignments of fromscratch.py, each graded from the start by two of three cheaper models drawn at random.
agree    how often the two give the same answer to 'is anything left?' and to 'is there a mistake that matters?', what chance alone would give (each judge with its own rate), and kappa; for the first question also with our list of mistakes in hand, by the same two judges about the same pieces
rank     rank correlation of the two on the number of mistakes, the place among 100 professionals and the minutes left: as they are, and after each judge's answers have been turned into ranks among that judge's own pieces, so that a strict and a mild judge can still agree. Every pair enters in both orders, since neither is the first
kinds    documents, plans and reviews minus calculations and records, at the same size (least squares with log2 of the hours), for theirs and for ours
size     what each doubling of the hours does, from the same fits
Intervals: tasks drawn again, 5,000 times."""
import argparse, json, pathlib, numpy as np, pandas as pd, core as C
from scipy import stats
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--outside', default='/mnt/shared/outside'); A = ap.parse_args(); X = pathlib.Path(A.data)
V = pd.read_csv(pathlib.Path(A.outside) / 'votes.csv', low_memory=False); V = V[V.set == 'everyday']; assert not V.duplicated(['way', 'vote', 'task', 'judge']).any(); P = pd.read_csv(X / 'fromscratch_pieces.csv'); P = P.assign(**{f'{a}_nothing': P[f'{a}_said'] for a in 'to' if f'{a}_said' in P}); ids = set(P.id)      # how far two judges agree is a question about their own answers, so 'nothing' stays the judge's word here
pick = lambda way, vote: V[(V.way == way) & (V.vote == vote) & V.task.isin(ids)].set_index(['task', 'judge'])
pairs = {int(u['task']): u['judges'] for u in json.loads((pathlib.Path(A.outside) / 'plans/onejob_scratch.json').read_text())['units'] if int(u['task']) in ids}; own, place, lst = pick('chain', 't1'), pick('chain', 'j1'), pick('time', 't1')
L = pd.DataFrame([dict(id=i, k=k, judge=j, nothing=float(own.loc[(i, j), 'left_to_do'] == 'nothing'), left=float(own.loc[(i, j), 'minutes_left']), n_matter=float(place.loc[(i, j), 'mistakes_that_matter']), better=float(place.loc[(i, j), 'better']), with_list=float(lst.loc[(i, j), 'left_to_do'] == 'nothing')) for i, J in pairs.items() for k, j in enumerate(J)])
L['any'] = (L.n_matter > 0).astype(float); q = L.groupby('id')[['nothing', 'n_matter', 'better']].mean().join(P.set_index('id')); assert np.allclose(q.nothing, q.t_nothing) and np.allclose(q.n_matter, q.t_n_matter) and np.allclose(q.better, q.t_better), 'the table of votes and fromscratch.py differ'
for k in ('n_matter', 'better', 'left'): L['r_' + k] = L.groupby('judge')[k].rank(pct=True)
W = {k: L.pivot(index='id', columns='k', values=k).sort_index() for k in ('nothing', 'with_list', 'any', 'n_matter', 'better', 'left', 'r_n_matter', 'r_better', 'r_left')}; J = L.pivot(index='id', columns='k', values='judge').sort_index(); n = len(J); I = C.rng(92).integers(0, n, (C.NB, n)); rate = {k: L.groupby('judge')[k].mean() for k in ('nothing', 'with_list', 'any')}; R = dict(tasks=n, agree={}, rank={}, kinds={}, size={})
for k in ('nothing', 'with_list', 'any'):
    a, b = W[k][0].to_numpy(), W[k][1].to_numpy(); pa, pb = J[0].map(rate[k]).to_numpy(), J[1].map(rate[k]).to_numpy(); same, ch = (a == b).astype(float), pa * pb + (1 - pa) * (1 - pb); s, c = same[I].mean(1), ch[I].mean(1)
    R['agree'][k] = dict(agree=dict(est=float(same.mean()), ci=C.ci(s)), chance=float(ch.mean()), kappa=dict(est=float((same.mean() - ch.mean()) / (1 - ch.mean())), ci=C.ci((s - c) / (1 - c))))
def both(T, ix): a, b = T[0].to_numpy()[ix], T[1].to_numpy()[ix]; return float(stats.spearmanr(np.r_[a, b], np.r_[b, a])[0])
for k in ('n_matter', 'better', 'left'):
    R['rank'][k] = {m: dict(est=both(T, np.arange(n)), ci=C.ci([both(T, ix) for ix in I[:2000]])) for m, T in (('as it is', W[k]), ('within judge', W['r_' + k]))}
Q = P[P.kind.isin(['write', 'plan', 'judge', 'calc', 'record'])].reset_index(drop=True); D = np.c_[np.ones(len(Q)), Q.kind.isin(['write', 'plan', 'judge']), np.log2(Q.person)].astype(float); g = C.rng(93).integers(0, len(Q), (C.NB, len(Q))); R['kinds_n'] = dict(documents=int(D[:, 1].sum()), numbers=int(len(Q) - D[:, 1].sum()))
for k in ('n_matter', 'any', 'better', 'nothing'):
    for side, name in (('t_', 'theirs'), ('o_', 'ours')):
        y = Q[side + k].to_numpy(float); fit = lambda ix: np.linalg.lstsq(D[ix], y[ix], rcond=None)[0]; e, B = fit(np.arange(len(Q))), np.array([fit(ix) for ix in g[:2000]]); R['kinds'].setdefault(k, {})[name] = dict(est=float(e[1]), ci=C.ci(B[:, 1])); R['size'].setdefault(k, {})[name] = dict(est=float(e[2]), ci=C.ci(B[:, 2]))
json.dump(R, open(X / 'apart.json', 'w'), indent=1, default=float)
if __name__ == '__main__':
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    for k, v in r(R).items(): print(k, json.dumps(v))
