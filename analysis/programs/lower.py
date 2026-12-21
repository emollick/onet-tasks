"""The lower end of the range for all everyday assignments, and who makes mistakes in what (points 5 and 6 of the plan of 2026-12-13, 20:28 UTC, after the comments of another model; additions.md).
usage: lower.py <results folder>   needs neutral_message_pieces.csv, neutral_demanding_pieces.csv, middle_everyday.json, gdpkinds_A.csv and _B.csv -> lower.json
carried    until the version of 13 December the range set the share of ALL everyday assignments that pass by our graders beside the share of the 70 that pass with the neutral judge's list, two groups of assignments in one range. Now the neutral judge's answer is carried over: the share that passes with its list among the pieces that pass with ours (if_ours) and among those that do not (if_not), weighted by the shares of the two among all assignments. Interval: a beta distribution for each of the two shares (Jeffreys), because none of 30 gives no width when pieces are drawn again, and occupations drawn again for our own share
same       the two shares on the same 70 pieces, side by side
less       the plain alternative: our share of all assignments minus the difference on the 70
outside    the same reckoning for the judges of other companies (middle.py): their share over ours
interaction  GDPval's requests. Mistakes that matter in documents, plans and reviews over those in calculations and records, for professionals and for the AI, and the ratio of the two ratios: plain, and at the same size (Poisson regression with log hours). Requests drawn again, both pieces together. By both coders of the kinds"""
import json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
X = pathlib.Path(sys.argv[1]); d = S.Data(X); R = {}; E = d.E[d.E.none.notna()].reset_index(drop=True); Q = d.Q[d.Q.none.notna()].reset_index(drop=True); beta = lambda r, k, n: r.beta(k + .5, n - k + .5, C.NB); pt = lambda e, b: dict(est=float(e), ci=C.ci(b))
for level, f, T in (('everyday', 'neutral_message_pieces.csv', E), ('demanding', 'neutral_demanding_pieces.csv', Q)):
    P = pd.read_csv(X / f); now = T.set_index('id').none; P['o'] = now.reindex(P.id).to_numpy(float); P = P[P.o.notna()]; assert ((P.ours_said > 0) & (P.ours == 0)).astype(float).eq(P.o).mean() > .97, 'our grading has changed since the neutral judge was asked'; P['t'] = ((P.neutral_said > 0) & (P.neutral == 0)).astype(float)
    a = T.none.mean(); A = C.wmean(T.none, C.cluster_draws(T.occ, k=150)); g = C.rng(151 if level == 'everyday' else 152); p, q = P[P.o == 1], P[P.o == 0]; k1, n1, k0, n0 = int(p.t.sum()), len(p), int(q.t.sum()), len(q); e = a * k1 / n1 + (1 - a) * k0 / n0; B = A * beta(g, k1, n1) + (1 - A) * beta(g, k0, n0); I = C.rng(153).integers(0, len(P), (C.NB, len(P))); dif = (P.t - P.o).to_numpy()[I].mean(1)
    R[level] = dict(n=len(P), ours_all=pt(a, A), if_ours=dict(k=k1, n=n1, est=k1 / n1), if_not=dict(k=k0, n=n0, est=k0 / n0), carried=pt(e, B), same=dict(ours=float(P.o.mean()), neutral=float(P.t.mean()), k_ours=int(P.o.sum()), k_neutral=int(P.t.sum()), less=pt((P.o - P.t).mean(), -dif)), less=pt(a + (P.t - P.o).mean(), A + dif))
m = json.load(open(X / 'middle_everyday.json'))['all']; R['outside'] = dict(theirs=m['theirs'], ours=m['ours'], factor=float(m['theirs']['est'] / m['ours']['est'])) if 'theirs' in m else None


def pois(y, X_, w=None):
    """Poisson regression by Newton's method, with weights: how often each row was drawn"""
    w = np.ones(len(y)) if w is None else w; b = np.zeros(X_.shape[1]); b[0] = np.log(max((w * y).sum() / w.sum(), 1e-3))
    for _ in range(60):
        m_ = np.exp(np.clip(X_ @ b, -20, 20)); s = np.linalg.solve((X_ * (w * m_)[:, None]).T @ X_ + 1e-9 * np.eye(X_.shape[1]), X_.T @ (w * (y - m_))); b = b + s
        if np.abs(s).max() < 1e-9: break
    return b


def interaction(N, label='n_matter', nb=2000):
    """N: {variant: table with id, kind, person and the count to look at}"""
    out = {}
    for c in 'AB':
        k = pd.read_csv(X / f'gdpkinds_{c}.csv').set_index('id').kind; a = N['professional'].join(k, how='inner').join(N['claude-opus-5-6'][[label]].rename(columns={label: 'ai'}), how='inner'); a = a[a.kind.isin(['write', 'judge', 'plan', 'calc', 'record'])]; doc = a.kind.isin(['write', 'judge', 'plan']).to_numpy(float); n = len(a); y, z, h = a[label].to_numpy(float), a.ai.to_numpy(float), np.log(a.person.to_numpy(float)); o = np.ones(n)
        D2 = np.r_[np.c_[o, doc, 0 * o, 0 * o, h], np.c_[o, doc, o, doc, h]]; yy = np.r_[y, z]; W = np.stack([np.bincount(i, minlength=n) for i in C.rng(154).integers(0, n, (nb, n))]).astype(float)
        mean = lambda v, w, g: (w * g * v).sum() / (w * g).sum(); plain = lambda w: (mean(y, w, doc) / mean(y, w, 1 - doc), mean(z, w, doc) / mean(z, w, 1 - doc)); e = plain(o); B = np.array([plain(w) for w in W]); b = pois(yy, D2); BB = np.array([pois(yy, D2, np.r_[w, w]) for w in W])
        add = lambda w: (mean(z, w, doc) - mean(z, w, 1 - doc)) - (mean(y, w, doc) - mean(y, w, 1 - doc))
        out[c] = dict(requests=n, documents=int(doc.sum()), per_piece={v: dict(documents=float(mean(q, o, doc)), numbers=float(mean(q, o, 1 - doc))) for v, q in (('professional', y), ('ai', z))}, plain=dict(professional=pt(e[0], B[:, 0]), ai=pt(e[1], B[:, 1]), times=pt(e[1] / e[0], B[:, 1] / B[:, 0])), same_size=dict(professional=pt(np.exp(b[1]), np.exp(BB[:, 1])), ai=pt(np.exp(b[1] + b[3]), np.exp(BB[:, 1] + BB[:, 3])), times=pt(np.exp(b[3]), np.exp(BB[:, 3]))), difference=pt(add(o), [add(w) for w in W]))
    return out


if __name__ == '__main__':
    G = {v: g.set_index('id') for v, g in d.G.items()} if isinstance(d.G, dict) and 'id' in next(iter(d.G.values())).columns else d.G; R['interaction'] = interaction({v: G[v] for v in ('professional', 'claude-opus-5-6')}); json.dump(R, open(X / 'lower.json', 'w'), indent=1, default=float)
    r = lambda v: {k: r(x) for k, x in v.items()} if isinstance(v, dict) else [r(x) for x in v] if isinstance(v, (list, tuple)) else round(float(v), 3) if isinstance(v, (float, np.floating)) else v
    for k, v in r(R).items(): print(k, json.dumps(v))
