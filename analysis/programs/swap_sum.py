"""Sums up swap.py: which mistakes both sides found, and what our checker makes of the outside inspectors' reports. usage: swap_sum.py -> data/outside/outside2.json (exploratory, additions of 05:01 and 05:13)
match = our list against theirs; match2 = our list against what OUR checker confirmed of THEIR inspectors' reports (one standard, two searches).
Counts are of mistakes that matter unless said otherwise. 'seen' = share of the outside judges' mistakes that matter that are on our list (any), 'seen_matter' = on our list as mattering; 'back' = the same the other way round; 'total' = capture-recapture (Lincoln-Petersen) number of mistakes that matter per piece."""
import json, pathlib, collections, numpy as np, pandas as pd, core as C
O = pathlib.Path('/home/study/paper/data/outside'); M = json.load(open(O / 'match.json')); R = {}; G = lambda s, v: 'professional' if v == 'human' else 'ai' if s == 'gdp' else s


def lists(M):
    L = []
    for k, d in M.items():
        j, s, i, v = k.split('.'); o, t, P = d['ours'], d['theirs'], d['pairs']; to, tt = collections.defaultdict(list), collections.defaultdict(list)
        for a, b in P: to[a].append(b); tt[b].append(a)
        L.append(dict(judge=j, set=s, task=f'{s}/{i}', group=G(s, v), n_ours=sum(m[1] for m in o), n_theirs=sum(m[1] for m in t), all_ours=len(o), all_theirs=len(t),
                      seen=sum(1 for b, m in enumerate(t) if m[1] and tt[b]), seen_matter=sum(1 for b, m in enumerate(t) if m[1] and any(o[a][1] for a in tt[b])), back=sum(1 for a, m in enumerate(o) if m[1] and to[a]), back_matter=sum(1 for a, m in enumerate(o) if m[1] and any(t[b][1] for b in to[a]))))
    return pd.DataFrame(L)


def rates(d, NB=C.NB):
    B = C.cluster_draws(d.task, NB, 31).astype(float); S = lambda c: ((B * d[c].to_numpy()).sum(1), d[c].sum()); n2b, n2 = S('n_theirs'); n1b, n1 = S('n_ours'); o = dict(pieces=len(d), tasks=int(d.task.nunique()), ours=int(n1), theirs=int(n2)); nb = B.sum(1); keep = {}
    with np.errstate(all='ignore'):
        for c, nb_, n in (('seen', n2b, n2), ('seen_matter', n2b, n2), ('back', n1b, n1), ('back_matter', n1b, n1)): b, e = S(c); keep[c] = b / nb_; o[c] = dict(est=float(e / n) if n else None, ci=C.ci(keep[c]), k=int(e), n=int(n))
        p = keep['seen_matter']; tot = n1b / nb / p; o['total'] = dict(est=float(n1 / len(d) / o['seen_matter']['est']) if o['seen_matter']['est'] else None, ci=C.ci(np.where(np.isfinite(tot), tot, np.nan)), ours_per_piece=float(n1 / len(d)))
    with np.errstate(all='ignore'): e, k = S('seen_matter'); o['added'] = dict(est=float((n2 - k) / n1) if n1 else None, ci=C.ci((n2b - e) / n1b), both=int(n1 + n2 - k))      # how many more mistakes that matter are known after their search than after ours alone
    return o, keep, B


def both(L, name):
    R[name] = {}
    for g, d in L.groupby('group'): R[name][g] = rates(d)[0]
    for (j, g), d in L.groupby(['judge', 'group']): R[name][f'{j} {g}'] = rates(d)[0]
    x = L[L.group.isin(['professional', 'ai'])]; full = x.groupby(['judge', 'task']).filter(lambda q: len(q) == 2); B = C.cluster_draws(full.task, C.NB, 32).astype(float); sh = {}
    with np.errstate(all='ignore'):
        for g in ('professional', 'ai'): m = (full.group == g).to_numpy(); sh[g] = {c: (B[:, m] * full[c].to_numpy()[m]).sum(1) / (B[:, m] * full[n].to_numpy()[m]).sum(1) for c, n in (('seen', 'n_theirs'), ('seen_matter', 'n_theirs'), ('back', 'n_ours'), ('back_matter', 'n_ours'))}; R[name][g + ' paired'] = {c: float(full[c][m].sum() / full[n][m].sum()) for c, n in (('seen', 'n_theirs'), ('seen_matter', 'n_theirs'), ('back', 'n_ours'), ('back_matter', 'n_ours'))}
    tot = {}; ix = {g: (full.group == g).to_numpy() for g in sh}      # capture-recapture totals per piece on the paired tasks: (ours x theirs / both) / pieces
    with np.errstate(all='ignore'):
        for g, m in ix.items(): w = B[:, m]; q = full[m]; tot[g] = (w * q.n_ours.to_numpy()).sum(1) / w.sum(1) / sh[g]['seen_matter'], q.n_ours.sum() / m.sum() / R[name][g + ' paired']['seen_matter'], 1 / sh[g]['seen_matter'], 1 / R[name][g + ' paired']['seen_matter']
    fin = lambda v: np.where(np.isfinite(v), v, np.nan); R[name]['totals'] = {g: dict(est=float(t[1]), ci=C.ci(fin(t[0])), ours=float(full.n_ours[ix[g]].mean()), theirs=float(full.n_theirs[ix[g]].mean()), factor=dict(est=float(t[3]), ci=C.ci(fin(t[2])))) for g, t in tot.items()}; gap = tot['professional'][0] - tot['ai'][0]; R[name]['totals']['gap'] = dict(est=float(tot['professional'][1] - tot['ai'][1]), ours=float(full.n_ours[ix['professional']].mean() - full.n_ours[ix['ai']].mean()), ci=C.ci(fin(gap)), p=C.pboot(gap[np.isfinite(gap)]), tasks=int(full.task.nunique()), pieces=len(full))
    R[name]['difference, professional minus ai'] = {c: dict(est=R[name]['professional paired'][c] - R[name]['ai paired'][c], ci=C.ci(sh['professional'][c] - sh['ai'][c]), p=C.pboot((sh['professional'][c] - sh['ai'][c])[np.isfinite(sh['professional'][c] - sh['ai'][c])])) for c in sh['ai']}


L = lists(M); L.to_csv(O / 'match_pieces.csv', index=False); both(L, 'match')
if (O / 'match2.json').exists(): L2 = lists(json.load(open(O / 'match2.json'))); L2.to_csv(O / 'match2_pieces.csv', index=False); both(L2, 'match2')
# ---- our checker on the outside inspectors' reports
K = []
for f in sorted((O / 'swap').glob('*.json')):
    j, s, i, v = f.stem.split('.'); d = json.loads(f.read_text()); t = d['theirs']; a, b = [r['real'] for r in d['rulings']], [r['real'] for r in t['rulings']]; m = M.get(f.stem)
    K.append(dict(judge=j, set=s, task=f'{s}/{i}', group=G(s, v), reports=d['reports'], ours_real=sum(a), theirs_real=sum(b), both=sum(x and y for x, y in zip(a, b)), neither=sum((not x) and (not y) for x, y in zip(a, b)), n_swap=sum(bool(x['matters']) for x in d['mistakes']), n_theirs=sum(bool(x['matters']) for x in t['mistakes']), n_ours=sum(x[1] for x in m['ours']) if m else np.nan))
if K:
    K = pd.DataFrame(K); K.to_csv(O / 'swap_pieces.csv', index=False); R['check'] = {}
    def look(d):
        B = C.cluster_draws(d.task, C.NB, 33).astype(float); q = lambda a, b: dict(est=float(d[a].sum() / d[b].sum()), ci=C.ci((B * d[a].to_numpy()).sum(1) / (B * d[b].to_numpy()).sum(1))) if d[b].sum() else None; o = dict(pieces=len(d), reports=int(d.reports.sum()), ours_real=q('ours_real', 'reports'), theirs_real=q('theirs_real', 'reports'), of_theirs=q('both', 'theirs_real'), agree=float((d.both + d.neither).sum() / d.reports.sum()) if d.reports.sum() else None)
        for c in ('n_ours', 'n_swap', 'n_theirs'): o[c] = dict(est=float(d[c].mean()), ci=C.ci(C.wmean(d[c], B)))
        return o
    for g, d in K.groupby('group'): R['check'][g] = look(d)
    for (j, g), d in K.groupby(['judge', 'group']): R['check'][f'{j} {g}'] = look(d)
    x = K[K.group.isin(['professional', 'ai'])]; w = {g: x[x.group == g].groupby('task')[['n_ours', 'n_swap', 'n_theirs']].mean() for g in ('professional', 'ai')}; ix = sorted(set(w['professional'].index) & set(w['ai'].index)); R['check']['gap'] = {}
    if len(ix) > 4:
        B = C.cluster_draws(np.arange(len(ix)), C.NB, 34).astype(float)
        for c in ('n_ours', 'n_swap', 'n_theirs'): y = (w['professional'].loc[ix, c] - w['ai'].loc[ix, c]).to_numpy(float); R['check']['gap'][c] = dict(est=float(y.mean()), ci=C.ci(C.wmean(y, B)), n=len(ix))
(O / 'outside2.json').write_text(json.dumps(R, indent=1, default=float)); print('outside2.json', len(L), 'matched,', len(K), 'checked')
