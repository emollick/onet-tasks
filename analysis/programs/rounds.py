"""Does the curve go on with more rounds of review? Our own count from the records of the experiment of the night to 13 December (/mnt/shared/loop/more, plan in loop/plan/more_rounds.md, fixed at 20:12 UTC on the 12th): 25 everyday and 25 demanding pieces of the repair test go on to round ten. This program was written between 20:22 and 20:50 UTC on 2026-12-12, before any record of the experiment existed, and tried out on invented ones. What we expected is in our log (plan/additions.md, 20:18 UTC).
usage: rounds.py <results folder> [--more DIR] [--outside DIR] [--no-archives]      -> rounds.json, rounds.csv
Every round has two new reviewers and, if one of them has something that must be put right, a revision. A version in which nothing was changed is the one before it, with its grades. Two versions were graded twice, the start of the comparison (round 2 in everyday, round 3 in demanding work) and round 10, and count with the mean of both
by        by round, 0 (the first try) to 10: mistakes that matter, no human effort needed (with the rule, and by the judges' word alone), minutes left, of 100 would do better, minutes to read it through, words in the message, files, what the reviewers of that round said had to be put right in the version before it (must), what they called small, and the share of pieces for which they had something that must be put right (asks)
main      the plan's main comparison: mistakes that matter, mean of rounds 8 to 10 minus the start, on the same pieces. ci: from the differences (t), boot: from drawing pieces again. verdict: on (the interval is below zero), turns (above), flat (it includes zero, and the estimate is less than a quarter of what was left at the start), unclear. middle: the same for rounds 4 to 6. free, left: main for the share that needs no human effort and for the minutes left. from_first: rounds 8 to 10 minus the first try. tonight: main with the new grading of the start alone
slope     mistakes that matter for each further round, from a straight line through the versions from the start to round 10 of each piece
again     the two gradings of the same version, the second minus the first
pass      the rule of the test, read from the same records: the first version that both reviewers let pass, after how many revisions, how good it was, and how many pieces never got there
told      what the AI did with the comments that had to be put right, in the rounds that were made for this experiment (no: turned down)
for_each  changes that had to be made in the reviewers' eyes, for each mistake that matters that our graders had confirmed in the same version: rounds 4 to 10 together, and up to the start (for_each_before)
over      how often a mistake that one inspector found was found by the other (as in overlap.py), by groups of rounds, each version once
kinds     mistakes that matter by kind (as in remains.py), by groups of rounds, per piece
right     the checker's word on the comments that must be put right (comments/): the share that is right, and mistakes that matter (each once) for each comment, rounds 1 to 3 and 6 to 10
hist      every mistake that matters followed through all versions (h/, two agents for each piece, the mean of both; partly counts as half, as in repair.py). present: how many are in each version. gone, new, back: per round. came: new and back together, even: do gone and came differ by less than a quarter. not_first: of those in round ten's version, the share that was not in the first try. graders: only mistakes that our graders had confirmed in some version, both: also those that the checker confirmed among the reviewers' comments
missed    two pairs who looked at the same version without knowing of each other: our inspectors and the reviewers of the next round. Of the mistakes that matter that the checker confirmed for the reviewers, the share that is on our graders' list for that version (found), and how many there would be in a version if all were equally easy to find (total), which is too low if some are easier to find than others. times: how many times as many both numbers say there are in the versions after the start as in the first try
others    votes of judges from other companies, round 10 against the start. alone: one of them sees one version and says what is left to do
expect    what we had written down, and whether it held
after     NOT PLANNED: added on 2026-12-13 at 02:35 UTC, when all of the above was known (afterwards). theirs: mistakes that matter that the checker confirmed among the comments of the two new reviewers who looked at a version, the mean of the versions after rounds 7 to 9 minus the one at the start. done: pieces without a mistake that matters in any grading of rounds 8 to 10, and how many of them had none in the first try either. harm: how two agents who knew nothing of versions rated the mistakes that our graders found (serious/, made by the thread of the experiment): the share called real or serious, in the first tries and in the versions after rounds 7 to 10, each version once"""
import argparse, collections, concurrent.futures as cf, csv, json, pathlib, sys, numpy as np, core as C
from scipy import stats
ap = argparse.ArgumentParser(); ap.add_argument('data'); ap.add_argument('--more', default='/mnt/shared/loop/more'); ap.add_argument('--outside'); ap.add_argument('--no-archives', action='store_true'); A = ap.parse_args(); X, D = pathlib.Path(A.data), pathlib.Path(A.more); VOTES = pathlib.Path(A.outside) if A.outside else D.parent / 'outside'; sys.argv = [sys.argv[0], A.data]
import overlap as O, remains as M      # (the first reads the command line)
js = lambda f: json.loads(f.read_text()) if f.exists() else None; N = 10; START = dict(everyday=2, demanding=3); VS = ['O', *(f'F{k}' for k in range(1, N + 1))]; LATE, MID, NEW = (8, 9, 10), (4, 5, 6), range(4, N + 1); KIND = {k: g for g, K in M.GROUPS.items() for k in K}; HALF = dict(yes=1., partly=.5, no=0.); SIGN = {'A clearly': 1, 'A slightly': 1, 'equal': 0, 'B slightly': -1, 'B clearly': -1}


def own(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def value(r, v, f):
    """a grade of a version, the mean of both where it was graded twice"""
    x = r['versions'][own(r, v)]; return float(np.mean([f(x)] + ([f(x['again'])] if x.get('again') else [])))


def comments(r, k, must=True):
    """what the two reviewers of round k said about the version before it, also if they let it pass"""
    x = r['versions'][f'F{k}']; two = x.get('round') or {}; p = [c for q in two.values() for c in q['points']] if two else (x.get('points') or []); return sum(bool(c['must']) == must for c in p)


def answered(r, k):
    """what the AI did with each comment that had to be put right, if round k was made for this experiment. Also where it then changed nothing, because that is how it looks when it turns down everything"""
    v = f'F{k}'; x = r['versions'][v]
    if v in (r.get('unpacked') or {}).get('had', []): return []
    a = {int(y['n']): str(y.get('done')).lower() for y in x.get('answers') or [] if isinstance(y, dict) and str(y.get('n', '')).isdigit()}; return [a.get(j, 'no answer') for j, c in enumerate(x.get('points') or [], 1) if c['must']]


def history(d, r):
    """the two agents' lists: [[(weight in each of the versions O to F10), sources]], one list for each agent. Mistakes that the agent finds in no version, or that do not matter in its eyes, are left out as in repair.py"""
    out = []
    for k in (1, 2):
        h = js(d / 'h' / f"{r['id']}.{k}.json")
        if not h: continue
        back = {v: x for x, v in h['letters'].items()}; z = []
        for m in h['mistakes']:
            w = [HALF[m['found_in'][back[own(r, v)]]] if own(r, v) in back else 0. for v in VS]; src = [h['reports'][n - 1] for n in m['reports']]
            if any(w) and m['matters']: z.append((w, src))
        out.append(z)
    return out


def steps(z):
    """per version: present, and per round: gone, new, back again"""
    o = {k: np.zeros(N + 1) for k in ('present', 'gone', 'new', 'back')}; late = 0.
    for w, _ in z:
        for j, x in enumerate(w):
            o['present'][j] += x
            if j: up = max(0., x - w[j - 1]); b = max(0., min(x, max(w[:j])) - w[j - 1]); o['gone'][j] += max(0., w[j - 1] - x); o['back'][j] += min(up, b); o['new'][j] += up - min(up, b)
        late += max(0., w[-1] - w[0])
    return o, late


def level(lv):
    d = D / lv; ids = js(d / 'order.json') or []; P = [r for i in ids if (r := js(d / 'r' / f'{i}.json')) and all(v in r['versions'] for v in VS)]; n = len(P); s0 = START[lv]; o = dict(pieces=n, planned=len(ids), missing=[i for i in ids if i not in {r['id'] for r in P}], start=s0)
    if n < 5: return o
    W = np.stack([np.bincount(ix, minlength=n) for ix in C.rng(dict(everyday=531, demanding=532)[lv]).integers(0, n, (C.NB, n))]).astype(float)
    est = lambda x: dict(est=float(np.mean(x)), ci=C.ci(C.wmean(np.asarray(x, float), W))); share = lambda a, b: dict(est=float(a.sum() / b.sum()), ci=C.ci((W @ a) / np.maximum(W @ b, 1e-9))) if b.sum() else None
    G = dict(matter=lambda x: x['matter'], free=lambda x: float(bool(x['free'])), said=lambda x: float(x['judged'] == 0), clean=lambda x: float(x['matter'] == 0), left=lambda x: x['left'], better=lambda x: x['better'], reading=lambda x: x['reading'])
    V = {k: np.array([[value(r, v, f) for v in VS] for r in P]) for k, f in G.items()} | {k: np.array([[float(r['versions'][own(r, v)][k]) for v in VS] for r in P]) for k in ('words', 'files', 'bytes')}
    ask, small = (np.array([[0] + [comments(r, k, q) for k in range(1, N + 1)] for r in P], float) for q in (True, False))
    o['by'] = {str(k): {c: est(x[:, k]) for c, x in V.items()} | (dict(must=est(ask[:, k]), small=est(small[:, k]), asks=est(ask[:, k] > 0), unchanged=sum(own(r, f'F{k}') == own(r, VS[k - 1]) for r in P)) if k else {}) for k in range(N + 1)}

    def against(x, late, base=s0, first=None):
        b = x[:, base] if first is None else first; z = x[:, list(late)].mean(1) - b; h = stats.t.ppf(.975, n - 1) * z.std(ddof=1) / n ** .5; return dict(est=float(z.mean()), ci=[float(z.mean() - h), float(z.mean() + h)], boot=C.ci(C.wmean(z, W)), start=float(b.mean()), late=float(x[:, list(late)].mean()), share=float(z.mean() / b.mean()) if b.sum() else None)
    m = o['main'] = against(V['matter'], LATE); word = lambda m: 'on' if m['ci'][1] < 0 else 'turns' if m['ci'][0] > 0 else 'flat' if abs(m['est']) < .25 * m['start'] else 'unclear'; m['verdict'] = word(m); o |= {k: m['verdict'] == k for k in ('on', 'turns', 'flat', 'unclear')}
    o['middle'], o['free'], o['left'], o['reading'], o['words'] = against(V['matter'], MID), against(V['free'], LATE), against(V['left'], LATE), against(V['reading'], (N,)), against(V['words'], (N,)); o['from_first'] = {c: against(V[c], LATE, 0) for c in ('matter', 'free', 'left')}; o['middle']['verdict'] = word(o['middle'])
    two = lambda v, f: [(f(x), f(x['again'])) for r in P if (x := r['versions'][own(r, v)]).get('again')]
    if len(q := two(VS[s0], G['matter'])) == n: t = o['tonight'] = against(V['matter'], LATE, first=np.array([b for _, b in q], float)); t['verdict'] = word(t)
    o['again'] = {k: dict(n=len(q), matter=est([b - a for a, b in q]) if len(q) == n else None, same_clean=float(np.mean([(a == 0) == (b == 0) for a, b in q])), free=float(np.mean([b - a for a, b in two(v, G['free'])]))) for k, v in (('start', VS[s0]), ('last', VS[N])) if (q := two(v, G['matter']))}
    x = np.arange(s0, N + 1.); x -= x.mean(); z = (V['matter'][:, s0:] * x).sum(1) / (x ** 2).sum(); h = stats.t.ppf(.975, n - 1) * z.std(ddof=1) / n ** .5; o['slope'] = dict(est=float(z.mean()), ci=[float(z.mean() - h), float(z.mean() + h)])
    o['for_each'] = share(ask[:, list(NEW)].sum(1), V['matter'][:, [k - 1 for k in NEW]].sum(1)); o['for_each_before'] = share(ask[:, 1:s0 + 1].sum(1), V['matter'][:, :s0].sum(1)); o['asked'] = dict(new=est(ask[:, list(NEW)].mean(1)), all=float(ask.sum() / n))
    w = [next((k for k in range(1, N + 1) if not ask[i, k]), None) for i in range(n)]; q = [(i, k) for i, k in enumerate(w) if k]; pick = lambda c, j=None: float(np.mean([V[c][i, k - 1 if j is None else j] for i, k in q])) if q else None
    o['pass'] = dict(never=sum(k is None for k in w), passed=len(q), after={str(k - 1): w.count(k) for k in range(1, N + 1) if w.count(k)}, free=pick('free'), matter=pick('matter'), free_last=pick('free', N), matter_last=pick('matter', N))
    t = [x for r in P for k in range(1, N + 1) for x in answered(r, k)]; o['told'] = dict(n=len(t), no=t.count('no'), partly=t.count('partly'), unanswered=t.count('no answer'))
    R = {'first': (0,), 'test': range(1, s0 + 1), 'new': range(s0 + 1, N + 1), '4 to 10': NEW, 'late': LATE}; of = lambda r, ks: dict.fromkeys(own(r, VS[k]) for k in ks)
    o['kinds'] = {g: {k: est([np.mean([sum(bool(y[2]) and KIND.get(y[1]) == k for y in r['versions'][own(r, VS[j])]['mistakes']) for j in ks]) for r in P]) for k in ('facts', 'reason', 'works')} for g, ks in R.items()}
    if not A.no_archives:
        with cf.ThreadPoolExecutor(4) as e: T = list(e.map(lambda r: O.read(f) if (f := d / 't' / f"{r['id']}.tar.zst").exists() else {}, P))
        o['over'] = {}
        for g, ks in R.items():
            c = np.array([np.sum([O.count(z[v]) for v in of(r, ks) if len(z.get(v, {})) == 3] or [[0] * 5], axis=0) for r, z in zip(P, T)], float); a, b, both = c[:, 0], c[:, 1], c[:, 2]
            if (a + b).sum(): o['over'][g] = share(2 * both, a + b) | dict(versions=sum(len(of(r, ks)) for r in P), upheld=float((a + b).sum() / c[:, 4].sum()), matter=float(sum(r['versions'][v]['matter'] for r in P for v in of(r, ks)) / c[:, 4].sum()))
    Q = [js(d / 'comments' / f"{r['id']}.json") for r in P]
    if all(Q):
        e = {}
        for g, ks in (('early', (1, 2, 3)), ('late', range(6, N + 1)), ('all', range(1, N + 1))):
            c = np.array([[sum(len(q['rounds'][f'F{k}']['comments']) for k in ks), sum(y['real'] for k in ks for y in q['rounds'][f'F{k}']['rulings']), sum(bool(y['matters']) for k in ks for y in q['rounds'][f'F{k}']['mistakes'])] for q in Q], float); e[g] = dict(n=int(c[:, 0].sum()), real=share(c[:, 1], c[:, 0]), matter=share(c[:, 2], c[:, 0]), per_round=float(c[:, 2].sum() / n / len(ks)), s=c)
        dif = lambda j: dict(est=float(e['late']['s'][:, j].sum() / e['late']['s'][:, 0].sum() - e['early']['s'][:, j].sum() / e['early']['s'][:, 0].sum()), ci=C.ci((W @ e['late']['s'][:, j]) / np.maximum(W @ e['late']['s'][:, 0], 1e-9) - (W @ e['early']['s'][:, j]) / np.maximum(W @ e['early']['s'][:, 0], 1e-9))) if e['late']['n'] and e['early']['n'] else None
        o['right'] = {g: {k: x for k, x in q.items() if k != 's'} for g, q in e.items()} | dict(diff_real=dif(1), diff=dif(2))
    H = [history(d, r) for r in P]
    if all(len(h) == 2 for h in H):
        o['hist'] = {}
        for g, f in (('graders', lambda src: any(y['grading'] != 'reviewers' for y in src)), ('both', lambda src: True)):
            S = [[steps([x for x in z if f(x[1])]) for z in h] for h in H]; arr = {k: np.array([np.mean([s[0][k] for s in q], axis=0) for q in S]) for k in ('present', 'gone', 'new', 'back')}; late = np.array([np.mean([s[1] for s in q]) for q in S]); z = arr['present']
            o['hist'][g] = {k: {str(j): est(x[:, j]) for j in range(0 if k == 'present' else 1, N + 1)} for k, x in arr.items()} | dict(not_first=share(late, z[:, N]), last=float(z[:, N].sum()), late=float(late.sum()), main=against(z, LATE), from_first=against(z, LATE, 0), turnover=(u := {k: est(arr[k][:, s0 + 1:].mean(1)) for k in ('gone', 'new', 'back')} | dict(came=est((arr['new'] + arr['back'])[:, s0 + 1:].mean(1)))), even=bool(abs(u['gone']['est'] - u['came']['est']) < .25 * max(u['gone']['est'], 1e-9)))
        o['missed'] = {}
        for g, ks in (('first', (1,)), ('test', range(2, s0 + 2)), ('new', range(s0 + 2, N + 1))):      # rounds of reviewers: the first looks at the first try, and so on
            c = np.zeros((n, 3))
            for i, (r, h) in enumerate(zip(P, H)):
                for z in h:
                    for k in ks:
                        v = own(r, VS[k - 1]); j = VS.index(v)
                        for w_, src in z:
                            if not w_[j]: continue
                            a = any(y['v'] == v and y['grading'] == ('g3') for y in src); b = any(y['grading'] == 'reviewers' and y.get('round') == f'F{k}' for y in src); c[i] += [a / 2, b / 2, (a and b) / 2]
            a, b, m_ = c.T; looks = n * len(ks)
            if m_.sum(): o['missed'][g] = dict(ours=float(a.sum() / looks), theirs=float(b.sum() / looks), both=float(m_.sum() / looks), found=share(m_, b), found_theirs=share(m_, a), total=dict(est=float(a.sum() * b.sum() / m_.sum() / looks), ci=C.ci((W @ a) * (W @ b) / np.maximum(W @ m_, 1e-9) / looks)))
        if {'first', 'new'} <= set(o['missed']): f_, n_ = o['missed']['first'], o['missed']['new']; o['missed']['times'] = dict(list=n_['ours'] / f_['ours'], total=n_['total']['est'] / f_['total']['est'])
    o['after'] = afterwards(d, P, Q, V['matter'], s0); votes(lv, P, W, V, o); return o


def afterwards(d, P, Q, m, s0):
    """counts that nobody had planned, added after the results were known"""
    n = len(P); o = {}; late = m[:, list(LATE)].mean(1); done = late == 0; first = m[:, 0] == 0; mean = lambda x: float(x.mean()) if len(x) else None
    if all(Q):
        c = np.array([[sum(bool(y['matters']) for y in q['rounds'][f'F{k + 1}']['mistakes']) for k in range(N)] for q in Q], float); z = c[:, [7, 8, 9]].mean(1) - c[:, s0]; h = stats.t.ppf(.975, n - 1) * z.std(ddof=1) / n ** .5
        o['theirs'] = dict(est=float(z.mean()), ci=[float(z.mean() - h), float(z.mean() + h)], start=float(c[:, s0].mean()), late=float(c[:, [7, 8, 9]].mean()), by=c.mean(0).tolist())
    o['done'] = dict(n=int(done.sum()), clean_first=int((done & first).sum()), first=int(first.sum()), flawed=int((~first).sum()), fixed=int((done & ~first).sum()), rest=int((~done).sum()), rest_late=mean(late[~done]), rest_first=mean(m[~done, 0]), done_first=mean(m[done, 0]), never_changed=sum(own(r, VS[N]) == 'O' for r in P))
    c = {k: collections.Counter() for k in ('first', 'late')}; lists = 0
    for r in P:
        for k in (1, 2):
            h, s = js(d / 'h' / f"{r['id']}.{k}.json"), js(d / 'serious' / f"{r['id']}.{k}.json")
            if not (h and s): continue
            lists += 1
            for j, x in enumerate(h['mistakes']):
                w = s['harm'].get(str(j), {}).get('harm'); R = [h['reports'][y - 1] for y in x['reports']]
                if not x['matters'] or not w: continue
                for g, ks in (('first', (0,)), ('late', (7, 8, 9, 10))): c[g][w] += sum(any(y['v'] == v and y['grading'] in ('g3', 'g3b') for y in R) for v in dict.fromkeys(own(r, VS[k]) for k in ks))
    if lists: o['harm'] = dict(lists=lists) | {g: dict(n=sum(x.values()) / 2, big=(x['real'] + x['serious']) / max(1, sum(x.values())), serious=x['serious'] / max(1, sum(x.values()))) for g, x in c.items()}
    return o


def votes(lv, P, W, V, o):
    """round 10 against the start, and one version alone, by judges from other companies. The files are named as in the test (code/outside_side.py there)"""
    a, b = VS[START[lv]], VS[N]; J = sorted(x.name for x in (VOTES / 'votes').iterdir()) if (VOTES / 'votes').exists() else []; z, c = [], collections.Counter()
    for r in P:
        x, y = own(r, a), own(r, b); q = []
        if x == y: z.append(0.); continue
        for j in J:
            f = js(VOTES / 'votes' / j / lv / str(r['id']) / (f'{y}.json' if x == 'O' else f'{y}_vs_{x}.json'))
            if f: s = SIGN[f['prefer']] * (1 if f['A'] == y else -1); q.append(s); c[s] += 1; c[j] += 1
        z.append(float(np.mean(q)) if q else np.nan)
    z = np.array(z); k = ~np.isnan(z)
    if c: w = W[:, k]; o['others'] = dict(pieces=int(k.sum()), same=sum(own(r, a) == own(r, b) for r in P), votes=c[1] + c[-1] + c[0], last=c[1], start=c[-1], equal=c[0], judges={j: c[j] for j in J if c[j]}, net=dict(est=float(z[k].mean()), ci=C.ci((w @ z[k]) / np.maximum(w.sum(1), 1))))
    for j in sorted(x.name for x in (VOTES / 'left').iterdir()) if (VOTES / 'left').exists() else []:
        q = [(i, [js(VOTES / 'left' / j / lv / str(r['id']) / f'{own(r, v)}.json') for v in ('O', 'F2', 'F5', b)]) for i, r in enumerate(P)]; e = {}
        for name, ks in (('three', (0, 1, 3)), ('last', (1, 3)), ('all', (0, 1, 2, 3))):
            k = [(i, x) for i, x in q if all(x[m] for m in ks)]
            if len(k) < 5: continue
            u = {('O', 'F2', 'F5', b)[m]: dict(said=(s := np.array([x[m]['left'] == 'nothing' for _, x in k], float)), free=s * np.array([V['clean'][i, VS.index(('O', 'F2', 'F5', b)[m])] for i, _ in k])) for m in ks}; w = W[:, [i for i, _ in k]]; wm = lambda y: dict(est=float(y.mean()), ci=C.ci((w @ y) / np.maximum(w.sum(1), 1))); e[name] = dict(pieces=len(k)) | {v: {m: float(y.mean()) for m, y in x.items()} for v, x in u.items()} | dict(diff={m: wm(u[b][m] - u['F2'][m]) for m in ('said', 'free')})
        if e: o.setdefault('alone', {})[j] = e


def expected(R):
    """what our log says (20:18 UTC on 12 December), and whether it held. By the best estimate"""
    E, Q = R['everyday'], R['demanding']; both = lambda f: dict(everyday=bool(f(E)), demanding=bool(f(Q))); last = str(N); e = {}
    e['flat'] = both(lambda o: o['flat']); e['free'] = both(lambda o: o['free']['est'] < .10); e['asks'] = dict(everyday=E['by'][last]['asks']['est'] >= .25, demanding=Q['by'][last]['asks']['est'] >= .5); e['step'] = both(lambda o: o['for_each'] and 1.7 <= o['for_each']['est'] <= 3.2)
    R['told'] = {k: E['told'][k] + Q['told'][k] for k in ('n', 'no', 'partly', 'unanswered')}; e['obeys'] = dict(all=R['told']['no'] < R['told']['n'] / 50)
    if Q.get('over', {}).get('4 to 10'): e['hidden'] = dict(demanding=Q['over']['4 to 10']['est'] <= .35)
    if 'hist' in E and 'hist' in Q: R['not_first'] = {g: (E['hist'][g]['late'] + Q['hist'][g]['late']) / max(1e-9, E['hist'][g]['last'] + Q['hist'][g]['last']) for g in ('graders', 'both')}; e['replaced'] = dict(all=R['not_first']['graders'] >= .5)
    e['grows'] = dict(words=Q['words']['late'] >= 1.5 * Q['words']['start'], reading=Q['reading']['late'] >= 1.05 * Q['reading']['start'])
    if 'right' in E and 'right' in Q: e['right'] = both(lambda o: o['right']['diff'] and abs(o['right']['diff']['est']) < .10)
    R['votes_in'] = all(R[k].get('others', {}).get('votes', 0) >= 20 for k in START); R['alone_in'] = all('three' in R[k].get('alone', {}).get('terra', {}) for k in START)
    R['expect'] = {k: {a: bool(b) for a, b in x.items()} for k, x in e.items()}; R['held'] = {k: all(x.values()) for k, x in R['expect'].items()}; R['held_n'] = sum(R['held'].values()); R['expected_n'] = len(R['held'])


if __name__ == '__main__':
    R = {lv: level(lv) for lv in START}; R['complete'] = all(o['pieces'] == o['planned'] > 0 for o in R.values()); R['rounds'] = N
    if all('main' in R[k] for k in START):
        for k in ('on', 'turns', 'flat', 'unclear'): R['both_' + k] = all(R[lv][k] for lv in START)
        expected(R); R['after'] = {k: sum(R[lv]['after']['done'][k] for lv in START) for k in ('n', 'clean_first', 'first', 'flawed', 'fixed', 'rest', 'never_changed')}
        with (X / 'rounds.csv').open('w', newline='') as f:
            w = csv.writer(f); K = ('matter', 'free', 'left', 'better', 'reading', 'words', 'files', 'must', 'small', 'asks'); w.writerow(['level', 'round', *K, 'unchanged'])
            for lv in START: w.writerows([lv, k, *(round(x['est'], 4) if (x := R[lv]['by'][str(k)].get(c)) else '' for c in K), R[lv]['by'][str(k)].get('unchanged', '')] for k in range(N + 1))
    (X / 'rounds.json').write_text(json.dumps(R, indent=1, default=lambda x: x.item() if hasattr(x, 'item') else str(x)))
    for lv in START:
        o = R[lv]; print(lv, o['pieces'], 'of', o['planned'], o.get('main'))
        if 'by' in o: print('   mistakes that matter', [round(o['by'][str(k)]['matter']['est'], 2) for k in range(N + 1)]); print('   no human effort     ', [round(o['by'][str(k)]['free']['est'], 2) for k in range(N + 1)]); print('   asked for           ', [round(o['by'][str(k)]['must']['est'], 1) for k in range(1, N + 1)]); print('   words               ', [round(o['by'][str(k)]['words']['est']) for k in range(N + 1)])
    print('expected:', R.get('expect'))
