"""What do the two versions of a task have in common? The everyday and the demanding assignment of a statement were written by different agents that did not know of each other, for different employers, and done by different workers. Whatever goes together in the two results belongs to the task (or to its job), and what does not is the luck of the assignment and of the attempt, or grading noise. Thought of on 2026-12-12 at 02:15 UTC, after the first 887 pairs had been looked at and before anything was known about the others.
usage: pairs.py <results folder> [--first <JSON list of the first round's ids>]      -> pairs.json with the parts all, first and new (the demanding assignments outside the list)
for each measure (mistakes = log(1 + mistakes that matter), time = share of the hours saved, nothing = nothing left to do, better = place among 100 professionals):
same    correlation of the two versions of a task
job     correlation of the everyday version of a task with the demanding version of another task of the same occupation (every task counts once)
clean   both divided by the square root of the two reliabilities (1 - grading noise / variance; pieces graded twice, as in nexttests.py): the part of the real differences that goes with the statement (job and task together), the job's part of it, the task's own (the difference) and the rest
given   the correlation of the two versions when the hours and the kind of product of each version are held fixed
rho     rank correlation of the numbers of mistakes that matter; steps: mistakes in the demanding version by the number in the everyday one
Intervals: occupations are resampled, and the twice-graded pieces among themselves."""
import json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
X = pathlib.Path(sys.argv[1]); first = set(json.loads(pathlib.Path(sys.argv[sys.argv.index('--first') + 1] if '--first' in sys.argv else pathlib.Path(__file__).resolve().parent.parent / 'data/first_round.json').read_text())); d = S.Data(X); MEAS = dict(mistakes='logn', time='S', nothing='none', better='standing')
B = d.Q[d.Q.saved.notna()].merge(d.E[d.E.saved.notna()], on='id', suffixes=('_h', '_e')); B['occ'] = B.occ_h


def twice(layer, col):
    """half the squared difference of two gradings of the same piece: everyday work both times without the message, demanding work also without it and with it"""
    def two(a, b): f = lambda g: d.p[(d.p.layer == layer) & (d.p.variant == 'careful') & (d.p.grading == g)].drop_duplicates('id'); return f(a).merge(f(b), on='id', suffixes=('_a', '_b'))
    g = [two(1, 2), two(3, 4)] + ([two(1, 3)] if layer == 'hard' else []); g = pd.concat([x[['id', col + '_a', col + '_b']] for x in g if len(x)]).dropna(); return ((g[col + '_a'] - g[col + '_b']) ** 2 / 2).to_numpy(float)


def plain(y, f, v):
    """what is left of a measure when the hours and the kind of product are held fixed"""
    k = f['kind_' + v].fillna('none'); Z = np.c_[np.ones(len(f)), f['lp_' + v].to_numpy(float), pd.get_dummies(k, drop_first=True).to_numpy(float)]; return y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]


def part(f, seed):
    o, n = np.unique(f.occ, return_inverse=True), None; occ, ix = o; n = np.bincount(ix).astype(float); r = C.rng(seed); K = np.array([np.bincount(r.integers(0, len(occ), len(occ)), minlength=len(occ)) for _ in range(C.NB)]).astype(float); one = np.ones((1, len(occ))); out = dict(n=len(f), occupations=len(occ), with_two=int((n > 1).sum()))
    def corr(e, h, W):
        """the two correlations for occupations drawn W times, and the variances"""
        s = lambda v: np.bincount(ix, v, len(occ)); Ae, Ah, P, Ee, Hh = s(e), s(h), s(e * h), s(e * e), s(h * h); N = W @ n; me, mh = W @ Ae / N, W @ Ah / N; ve, vh = W @ Ee / N - me ** 2, W @ Hh / N - mh ** 2; same = (W @ P / N - me * mh) / np.sqrt(ve * vh)
        m = n > 1; cross = np.zeros((len(W), m.sum())); a = Ae[m][None] - np.outer(me, n[m]); b = Ah[m][None] - np.outer(mh, n[m]); own = P[m][None] - np.outer(me, Ah[m]) - np.outer(mh, Ae[m]) + np.outer(me * mh, n[m]); cross = (a * b - own) / (n[m] - 1)
        return same, (W[:, m] * cross).sum(1) / (W[:, m] @ n[m]) / np.sqrt(ve * vh), ve, vh
    for y, c in MEAS.items():
        e, h = f[c + '_e'].to_numpy(float), f[c + '_h'].to_numpy(float); qe, qh = twice('everyday', c), twice('hard', c); (a,), (j,), (ve,), (vh,) = corr(e, h, one); A, J, Ve, Vh = corr(e, h, K); draw = lambda q, k: C.pair_boot(lambda z: z.mean(), q, k=k)
        rel = lambda qe_, qh_, ve_, vh_: np.sqrt(np.clip(1 - qe_ / ve_, .05, 1) * np.clip(1 - qh_ / vh_, .05, 1)); c0, c1 = rel(qe.mean(), qh.mean(), ve, vh), rel(draw(qe, seed + 1), draw(qh, seed + 2), Ve, Vh); g = lambda est, b: dict(est=float(est), ci=C.ci(b))
        out[y] = dict(same=g(a, A), job=g(j, J), clean=dict(statement=g(a / c0, A / c1), job=g(j / c0, J / c1), task=g((a - j) / c0, (A - J) / c1), rest=g(1 - a / c0, 1 - A / c1), task_minus_job=g((a - 2 * j) / c0, (A - 2 * J) / c1)), noise=dict(everyday=float(qe.mean() / ve), demanding=float(qh.mean() / vh), n=[len(qe), len(qh)]))
        x, z = plain(e, f, 'e'), plain(h, f, 'h'); (u,), _, _, _ = corr(x, z, one); U, _, _, _ = corr(x, z, K); out[y]['given'] = g(u, U)
    e, h = f.n_matter_e.to_numpy(float), f.n_matter_h.to_numpy(float); k = np.minimum(e, 4).astype(int); W = K[:, ix]; out['rho'] = dict(est=C.spearman(e, h), ci=C.ci(np.array([C.spearman(np.repeat(e, w.astype(int)), np.repeat(h, w.astype(int))) for w in W[:min(C.NB, 2000)]])))
    out['steps'] = {str(q): dict(n=int((k == q).sum()), mean=float(h[k == q].mean()), ci=C.ci((W[:, k == q] @ h[k == q]) / np.maximum(W[:, k == q].sum(1), 1)), everyday=float(e[k == q].mean()), none=float(f.none_h.to_numpy(float)[k == q].mean())) for q in range(5) if (k == q).sum() > 4}; return out


if __name__ == '__main__':
    R = {n: part(f.reset_index(drop=True), 400 + 10 * i) for i, (n, f) in enumerate((('all', B), ('first', B[B.id.isin(first)]), ('new', B[~B.id.isin(first)]))) if len(f) > 50}; (X / 'pairs.json').write_text(json.dumps(R, indent=1))
    for n, r in R.items():
        print(n, r['n'], 'tasks in', r['occupations'], 'occupations,', r['with_two'], 'with two or more; rank correlation of mistakes', {k: np.round(v, 3).tolist() for k, v in r['rho'].items()}); s = lambda v: f"{v['est']:.3f} [{v['ci'][0]:.3f}, {v['ci'][1]:.3f}]"
        for y in MEAS: v = r[y]; print('  ', y, 'same', s(v['same']), '| another task of the job', s(v['job']), '| size and kind fixed', s(v['given']), '| without noise: statement', s(v['clean']['statement']), 'job', s(v['clean']['job']), 'task', s(v['clean']['task']), '| noise', [round(v['noise'][k], 2) for k in ('everyday', 'demanding')], v['noise']['n'])
        print('  ', {k: (v['n'], round(v['mean'], 2), round(v['none'], 2)) for k, v in r['steps'].items()})
