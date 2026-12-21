"""Does the AI put its own mistakes right, and does a "factory" of reviewers and revisers beat one try? Our own count from the records of the side experiment of 12 December (/mnt/shared/loop, plan/plan_v1.md there, frozen at 06:10 UTC before any version of the 200 pieces was made). Written at 08:00 UTC, when only the trial pieces had been looked at.
usage: repair.py <results folder> [--loop DIR] [--trial]      -> repair.json, repair_pieces.csv        --trial: the pieces that were used to try the programs out, and that do not count
versions  O one try, A another look without feedback, T told the mistakes that our graders had confirmed, F1 and F2 one and two rounds of two reviewers (who know no grades and no key) and a revision. A version in which nothing was changed has the grades of the one before it
third     the demanding pieces once more, from the records of the third round (<loop>/third/demanding), with F3 beside the others. Asked for by the plan there if the second round is clearly better than the first (added at 15:42 UTC, before any answer of the third round about a piece of the sample was read; round, reviewers and made were added then too)
level     by version: no human effort needed (with the rule, and by the judges' word alone), no mistake that matters, mistakes that matter, minutes left, hours saved (from the sums), of 100 would do better
diff      the same minus O on the same pieces, and F2 minus F1, F1 and F2 minus A, with intervals from drawing whole pieces again (5,000 times)
mended    mistakes that matter that are in O and not in the new version, new ones, and how many are mended for each new one. Partly counts as half. The main count leaves out mistakes that only the first grading knew, because O has been searched once more than the new version. strict: only mistakes that a grader confirmed who saw one version alone
seen      mistakes that matter in the first try in the eyes of the agent that laid it beside the version: the ones put right and the ones still there (added at 15:49 UTC, after the first count, because the text wants to say how many more are seen that way)
told      of the mistakes that matter that the first grading had confirmed and that are in O, the share that is gone (and partly gone). Only T was told them
sound     pieces in which the first grading had found no mistake that matters: what a revision does to them
side      which of O and the new version a judge would rather have received: ours, and those of other companies (one vote per judge and piece, averaged by piece; an unchanged piece counts as equal)
round     is a round clearly better than the one before it: fewer mistakes that matter or a higher share without human effort, with an interval that leaves out zero. reviewers: do the intervals of F1 minus A leave out zero on either of the two measures (if not, the reviewers add nothing that the test can show)
made      of the mistakes that matter that fresh graders confirmed in a version, the share that was not in the first try (partly there before: half)
comments  what the AI that revised did with each comment it was given, in its own words (yes, partly or no), all rounds of the reviewers together, and with what it was told (added at 15:54 UTC, after the first count)
asks      the changes that the reviewers of a round said had to be made, per piece, the small ones, the mistakes that matter that our graders confirmed in the same version (the one that the reviewers looked at), and how many of the first there are for each of the second (added on 2026-12-12 at 20:25 UTC, after the first count)
reading   by version: minutes that the judges think it takes to read the work through, and words in the message to the client, each also as a share more than in the first try (added at the same time)
against   two revised versions beside each other, seen from the second one (added at 09:45 UTC, after point 6 of the additions there, before any such answer was read): A against F1 and F2, F1 against F2, T against F2. Two names for the same files are a draw
alone     a judge from another company sees one version and says what is left to do, with the list of mistakes that our checker confirmed in it
works     the four points of the plan, for F1, F2 and F3 (point 4 of F3 stays open as long as nobody outside was asked about O against F3)
minutes   of the AI's time, all steps of a version together, without the grading"""
import argparse, collections, json, pathlib, numpy as np, pandas as pd, core as C
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--loop', default='/mnt/shared/loop'); ap.add_argument('--trial', action='store_true'); A = ap.parse_args(); X, L = pathlib.Path(A.data), pathlib.Path(A.loop)
js = lambda f: json.loads(f.read_text()) if f.exists() else None; VS = ['O', 'A', 'T', 'F1', 'F2']; HALF = dict(yes=1., partly=.5, no=0.); BEFORE = dict(A='O', T='O', F1='O', F2='F1', F3='F2'); SIGN = {'A clearly': 1, 'A slightly': 1, 'equal': 0, 'B slightly': -1, 'B clearly': -1}


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v
def prefers(c): s = SIGN[c['prefer']]; return s if c['B'] == 'O' else -s      # 1: the new version, -1: the first try
def minutes(a, h): return 0. if a['left'] == 'nothing' else h * 60. if a['left'] == 'start again' else min(h * 60., float(sum(float(x['minutes']) for x in a['todo'])))


def mended(r, v):
    """what became of the mistakes that matter between O and the version"""
    w = own(r, v); z = collections.Counter(); first = [m for m in r['first']['mistakes'] if m[2]]
    if w == 'O': z.update(told=len(first), told_same=len(first)); return z
    c = r['cmp'][f'trace_{w}']; o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
    for m in c['mistakes']:
        src = [c['reports'][k - 1] for k in m['reports']]; a, b = HALF[m[o]], HALF[m[n]]
        for x in src:
            if x['of'] == 'first' and x['matters'] and a: z['told'] += 1; z['told_gone'] += b == 0; z['told_partly'] += 0 < b < a; z['told_same'] += b >= a
        if not m['matters'] or not (a or b): continue
        main = {x['of'] for x in src} != {'first'}; z['mended_all'] += max(0, a - b); z['new_all'] += max(0, b - a)
        if main: z['mended'] += max(0, a - b); z['new'] += max(0, b - a); z['kept'] += min(a, b)
        if main and src: z['mended_strict'] += max(0, a - b); z['new_strict'] += max(0, b - a)
    return z


def worked(r, v):
    """minutes that the AI spent on all the steps that lead to a version; the two reviewers work side by side"""
    q = r['versions']; t = q['O']['run']['secs']
    if v == 'O': return t / 60
    if v in ('A', 'T'): return (t + (q[v].get('run') or {}).get('secs', 0)) / 60
    for k in range(1, int(v[1:]) + 1):
        p = 'O' if k == 1 else f'F{k - 1}'
        if own(r, p) == p: t += max([x.get('secs') or 0 for x in (q[p].get('reviews') or {}).values()], default=0)
        t += (q[f'F{k}'].get('run') or {}).get('secs', 0)
    return t / 60


def made(r, v):
    """of the mistakes that matter that graders who saw only this version confirmed in it, how many were not in the first try"""
    w = own(r, v)
    if w == 'O': return 0.
    c = r['cmp'][f'trace_{w}']; o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); return float(sum(max(0, HALF[m[n]] - HALF[m[o]]) * sum(c['reports'][k - 1]['of'] == 'new' and bool(c['reports'][k - 1]['matters']) for k in m['reports']) for m in c['mistakes']))


def level(lv, third=False):
    D = L / 'third' / lv if third else L / lv; VS = ['O', 'A', 'T', 'F1', 'F2'] + ['F3'] * third; FS = [v for v in VS if v[0] == 'F']
    order = js(D / 'order.json'); ids = order[100:103] if A.trial else order[:100]; P = [r for i in ids if (r := js(D / 'r' / f'{i}.json'))]; P = [r for r in P if all(v in r['versions'] for v in VS)]; n = len(P); o = dict(pieces=n, planned=len(ids), missing=[i for i in ids if i not in {r['id'] for r in P}])
    if n < 2: return o, []
    W = np.stack([np.bincount(ix, minlength=n) for ix in C.rng(dict(everyday=201, demanding=202)[lv]).integers(0, n, (C.NB, n))]).astype(float); h = np.array([r['versions']['O']['hours'] * 60 for r in P], float); g = {v: [r['versions'][own(r, v)] for r in P] for v in VS}
    M = {v: dict(free=np.array([bool(x['free']) for x in q], float), said=np.array([x['judged'] == 0 for x in q], float), clean=np.array([x['matter'] == 0 for x in q], float), matter=np.array([x['matter'] for x in q], float), left=np.array([x['left'] for x in q], float), better=np.array([x['better'] for x in q], float)) for v, q in g.items()}; Z = {v: [mended(r, v) for r in P] for v in VS[1:]}
    est = lambda x: dict(est=float(np.mean(x)), ci=C.ci(C.wmean(x, W))); saved = lambda x: (float(1 - x.sum() / h.sum()), 1 - (W @ x) / (W @ h))
    for x in M.values(): assert np.array_equal(x['free'], x['said'] * x['clean']), 'the record and the rule disagree'
    o['level'] = {v: {k: est(x) for k, x in q.items()} | dict(saved=dict(est=(s := saved(q['left']))[0], ci=C.ci(s[1])), unchanged=sum(own(r, v) == own(r, BEFORE[v]) for r in P) if v != 'O' else 0, as_first=sum(own(r, v) == 'O' for r in P), better_median=float(np.median(q['better'])), minutes=float(np.mean([worked(r, v) for r in P]))) for v, q in M.items()}
    o['diff'] = {f'{a}-{b}': {k: est(M[a][k] - M[b][k]) for k in M[a]} | dict(saved=dict(est=saved(M[a]['left'])[0] - saved(M[b]['left'])[0], ci=C.ci(saved(M[a]['left'])[1] - saved(M[b]['left'])[1]))) for a, b in [(v, 'O') for v in VS[1:]] + [('F2', 'F1'), ('F1', 'A'), ('F2', 'A'), ('F2', 'T')] + [('F3', 'F2'), ('F3', 'A')] * third}
    zero = lambda x: x['ci'][0] <= 0 <= x['ci'][1]; better = lambda a, b: bool((d := o['diff'][f'{a}-{b}']) and ((d['matter']['est'] < 0 and not zero(d['matter'])) or (d['free']['est'] > 0 and not zero(d['free'])))); o['round'] = {v: better(v, BEFORE[v]) for v in FS[1:]}; o['reviewers'] = not (zero(o['diff']['F1-A']['matter']) and zero(o['diff']['F1-A']['free']))
    o['made'] = {v: dict(sum=float(sum(q := [made(r, v) for r in P])), of=float(M[v]['matter'].sum()), est=float(sum(q) / max(1, M[v]['matter'].sum())), ci=C.ci((W @ np.array(q)) / np.maximum(W @ M[v]['matter'], 1))) for v in VS[1:]}
    o['fewer'] = {v: dict(est=float(1 - M[v]['matter'].sum() / M['O']['matter'].sum()), ci=C.ci(1 - (W @ M[v]['matter']) / (W @ M['O']['matter']))) for v in VS[1:]}      # share of the mistakes that matter that is gone, by the fresh gradings

    def ratio(a, b):
        a, b = np.array(a, float), np.array(b, float); s = np.divide(W @ a, W @ b, out=np.full(len(W), np.inf), where=(W @ b) > 0); return dict(est=float(a.sum() / b.sum()) if b.sum() else None, low=float(np.quantile(s, .025, method='lower')))
    o['mended'] = {v: {k: est([z[k] for z in q]) | dict(sum=float(sum(z[k] for z in q))) for k in ('mended', 'new', 'kept', 'mended_strict', 'new_strict', 'mended_all', 'new_all')} | dict(net=est([z['mended'] - z['new'] for z in q]), net_strict=est([z['mended_strict'] - z['new_strict'] for z in q]), for_each_new=ratio([z['mended'] for z in q], [z['new'] for z in q]), for_each_new_strict=ratio([z['mended_strict'] for z in q], [z['new_strict'] for z in q])) for v, q in Z.items()}
    o['seen'] = {v: est([z['mended'] + z['kept'] for z in q]) for v, q in Z.items()}
    o['told'] = {v: dict(n=(t := sum(z['told'] for z in q)), gone=sum(z['told_gone'] for z in q), partly=sum(z['told_partly'] for z in q), est=sum(z['told_gone'] for z in q) / t if t else None, ci=C.ci((W @ [float(z['told_gone']) for z in q]) / np.maximum(W @ [float(z['told']) for z in q], 1))) for v, q in Z.items()}
    good = np.array([not any(m[2] for m in r['first']['mistakes']) for r in P]); o['sound'] = dict(n=int(good.sum())) | ({v: dict(matter=float(M[v]['matter'][good].mean()), free=float(M[v]['free'][good].mean()), new=float(np.mean([z['new'] for z, k in zip(Z[v], good) if k])) if v != 'O' else None, mended=float(np.mean([z['mended'] for z, k in zip(Z[v], good) if k])) if v != 'O' else None) for v in VS} if good.any() else {})
    o['first'] = dict(matter=float(np.mean([sum(bool(m[2]) for m in r['first']['mistakes']) for r in P])), clean=float(good.mean()), same_clean=float(np.mean(good == (M['O']['clean'] == 1))))      # the same file graded twice

    def votes(v, files):
        """files: for a piece the judges' comparisons of O with the version"""
        q = [[prefers(c) for c in files(r)] if own(r, v) != 'O' else [0] for r in P]; k = [i for i, x in enumerate(q) if x]; y = np.array([np.mean(q[i]) for i in k]); w = W[:, k]; c = collections.Counter(s for r, x in zip(P, q) if own(r, v) != 'O' for s in x); m = sum(c.values())
        return dict(pieces=len(k), votes=m, new=c[1], old=c[-1], equal=c[0], share_new=c[1] / m if m else None, net=dict(est=float(y.mean()), ci=C.ci((w @ y) / np.maximum(w.sum(1), 1)))) if len(k) else None
    said = lambda vs: collections.Counter(str(x.get('done')).lower() for r in P for v in vs if own(r, v) == v for x in (r['versions'][v].get('answers') or []) if isinstance(x, dict)); o['comments'] = {n: dict(n=sum((c := said(vs)).values()), rejected=c['no'], partly=c['partly']) for n, vs in (('reviewers', FS), ('told', ['T']))}
    share = lambda a, b: dict(est=float(a.sum() / b.sum()), ci=C.ci((W @ a) / np.maximum(W @ b, 1e-9))); must = {v: [np.array([sum(bool(x['must']) == k for x in (r['versions'][v].get('points') or [])) for r in P], float) for k in (True, False)] for v in FS}
    growth = lambda a, b: dict(est=float(a.sum() / b.sum() - 1), ci=C.ci((W @ a) / np.maximum(W @ b, 1e-9) - 1))
    o['asks'] = {v: dict(must=est(q[0]), small=est(q[1]), confirmed=est(M[BEFORE[v]]['matter']), for_each=share(q[0], M[BEFORE[v]]['matter'])) for v, q in must.items()}
    o['reading'] = {v: dict(minutes=est(a := np.array([x['reading'] for x in g[v]], float)), words=est(b := np.array([x['words'] for x in g[v]], float)), minutes_more=growth(a, np.array([x['reading'] for x in g['O']], float)), words_more=growth(b, np.array([x['words'] for x in g['O']], float)), files=est(np.array([x['files'] for x in g[v]], float))) for v in VS}
    J = sorted(d.name for d in (L / 'outside/votes').iterdir()) if (L / 'outside/votes').exists() else []; got = lambda r, v, js_: [c for j in js_ if (c := js(L / 'outside/votes' / j / lv / str(r['id']) / f'{own(r, v)}.json'))]; o['side'] = {v: dict(ours=votes(v, lambda r: [c] if (c := r['cmp'].get(f'side_{own(r, v)}')) else []), others=votes(v, lambda r: got(r, v, J)), **{j: votes(v, lambda r, j=j: got(r, v, [j])) for j in J}) for v in ('A', 'T', *FS)}
    def direct(r, x, y, judge=None):
        a, b = own(r, x), own(r, y); i = str(r['id'])
        if a == b: return 0
        if judge: c = js(L / 'outside/votes' / judge / lv / i / (f'{b}.json' if a == 'O' else f'{a}.json' if b == 'O' else f'{b}_vs_{a}.json'))
        else: c = js(D / 'x' / i / f'{a}_{b}.json') or js(L / lv / 'x' / i / f'{a}_{b}.json') or (next((r['cmp'][f'side_{v}'] for v in ('T', *FS) if f'side_{v}' in r['cmp'] and own(r, v) == (b if a == 'O' else a)), None) if 'O' in (a, b) else None)
        return None if c is None else SIGN[c['prefer']] * (1 if c['A'] == b else -1)
    def against(x, y, who):
        q = [[z for j in who if (z := direct(r, x, y, j)) is not None] for r in P]; k = [i for i, z in enumerate(q) if z]; c = collections.Counter(s for r, z in zip(P, q) if own(r, x) != own(r, y) for s in z)
        if not sum(c.values()): return None
        v = np.array([np.mean(q[i]) for i in k]); w = W[:, k]; return dict(pieces=len(k), votes=sum(c.values()), second=c[1], first=c[-1], equal=c[0], net=dict(est=float(v.mean()), ci=C.ci((w @ v) / np.maximum(w.sum(1), 1))))
    o['against'] = {f'{x}:{y}': dict(ours=against(x, y, [None]), others=against(x, y, J)) for x, y in (('A', 'F1'), ('A', 'F2'), ('F1', 'F2'), ('T', 'F2'), *[('F2', 'F3')] * third)}
    o['alone'] = {}
    for j in sorted(d.name for d in (L / 'outside/left').iterdir()) if (L / 'outside/left').exists() else []:
        for v in ('T', *FS):
            q = [(k, a, b) for k, r in enumerate(P) if (a := js(L / 'outside/left' / j / lv / str(r['id']) / 'O.json')) and (b := js(L / 'outside/left' / j / lv / str(r['id']) / f'{own(r, v)}.json'))]
            if len(q) < 2: continue
            k = [x[0] for x in q]; w = W[:, k]; wm = lambda y: (w @ y) / np.maximum(w.sum(1), 1); e = {}
            for name, f in dict(said=lambda a, i, u: float(a['left'] == 'nothing'), free=lambda a, i, u: float(a['left'] == 'nothing' and M[u]['matter'][i] == 0), left=lambda a, i, u: minutes(a, h[i] / 60)).items(): a, b = (np.array([f(x[s], x[0], u) for x in q]) for s, u in ((1, 'O'), (2, v))); e[name] = dict(O=float(a.mean()), new=float(b.mean()), diff=dict(est=float((b - a).mean()), ci=C.ci(wm(b - a))))
            o['alone'][f'{j} {v}'] = dict(pieces=len(q)) | e
    def works(v):
        d, m, s = o['diff'][f'{v}-O'], o['mended'][v], (o['side'][v]['others'] or {}).get('net'); two = lambda r: r['est'] is None or r['est'] >= 2
        return {'fewer mistakes': bool(o['fewer'][v]['est'] >= .2 and d['matter']['ci'][1] < 0), 'shows in the headline': bool(d['free']['est'] >= .05), 'mends more than it breaks': bool(two(m['for_each_new']) and two(m['for_each_new_strict'])), 'others see it too': bool(s['ci'][0] > 0) if s else None}
    o['works'] = {v: works(v) for v in FS}
    return o, [dict(level=lv + ', third round' * third, id=r['id'], job=r['job'], version=v, same_as=own(r, v), **{k: float(M[v][k][i]) for k in M[v]}, hours=h[i] / 60, **({k: float(Z[v][i][k]) for k in ('mended', 'new', 'kept', 'mended_strict', 'new_strict', 'told', 'told_gone')} if v != 'O' else {})) for i, r in enumerate(P) for v in VS]


R, T = {}, []
for lv in ('everyday', 'demanding'): R[lv], t = level(lv); T += t
if (L / 'third/demanding/r').exists():
    o, t = level('demanding', True)
    if o['pieces'] > 1: R['third'] = o; T += t
fe = [R[k]['asks'][v]['for_each']['est'] for k, v in (('everyday', 'F1'), ('everyday', 'F2'), ('demanding', 'F1'), ('demanding', 'F2'), ('third', 'F3')) if v in R.get(k, {}).get('asks', {})]
R['both'] = dict(for_each=dict(low=min(fe), high=max(fe), rounds=len(fe)) if fe else None, comments=sum(R[k].get('comments', {}).get('reviewers', {}).get('n', 0) for k in ('everyday', 'demanding')), rejected=sum(R[k].get('comments', {}).get('reviewers', {}).get('rejected', 0) for k in ('everyday', 'demanding')), pieces=sum(R[k]['pieces'] for k in ('everyday', 'demanding')), works=all(all(w.values()) for k in ('everyday', 'demanding') for v, w in R[k].get('works', {'': {'': False}}).items()))
X.mkdir(parents=True, exist_ok=True); pd.DataFrame(T).to_csv(X / 'repair_pieces.csv', index=False); (X / 'repair.json').write_text(json.dumps(R, indent=1))
if __name__ == '__main__':
    if A.trial: print(json.dumps(R, indent=1))
    else: print({k: (v['pieces'], v['planned']) for k, v in R.items() if k != 'both'}, R['both'])
