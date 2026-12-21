"""What came out of "even more rounds" (plan/more_rounds.md). Reads <more>/<level>/r/*.json (more.py), <more>/<level>/h/*.json (history.py) and the votes of judges from other companies (<loop>/outside).
usage: analyse_more.py [--more more] [--loop .] [--json out.json] [--upto 10]
Round 0 is the first try. A version that was graded twice counts with the mean of both gradings. Intervals: 95%, from the differences of the single pieces (t distribution)."""
import argparse, collections, json, math, pathlib, statistics as st
ap = argparse.ArgumentParser(); ap.add_argument('--more', default='more'); ap.add_argument('--loop', default='.'); ap.add_argument('--json'); ap.add_argument('--upto', type=int, default=10); B = ap.parse_args()
M, L = pathlib.Path(B.more), pathlib.Path(B.loop); Z = B.upto; KS = range(Z + 1); START = dict(demanding=3, everyday=2); mean = st.fmean; HALF = dict(yes=1.0, partly=.5, no=0.0); SCORE = {'A clearly': 1, 'A slightly': .5, 'equal': 0, 'B slightly': -.5, 'B clearly': -1}; OUT = {}
T975 = {2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 12: 2.179, 15: 2.131, 18: 2.101, 20: 2.086, 22: 2.074, 24: 2.064, 30: 2.042, 49: 2.010, 60: 2.0}
def t975(n): return T975[max(k for k in T975 if k <= max(2, n))]
def ci(x):
    """mean and 95% interval"""
    if len(x) < 3: return (mean(x) if x else None, None, None)
    m = mean(x); h = t975(len(x) - 1) * st.stdev(x) / math.sqrt(len(x)); return (m, m - h, m + h)
def f3(x, d=2, pct=False): return '–' if x[0] is None else f'{x[0]:+.{d}f}' + ('' if x[1] is None else f' ({x[1]:+.{d}f} to {x[2]:+.{d}f})')
def ver(k): return 'O' if k == 0 else f'F{k}'
def G(r, k): return r['versions'][r['versions'][ver(k)]['same']]
MEAS = dict(matter=lambda g: g['matter'], free=lambda g: 100 * g['free'], slips=lambda g: g['slips'], left=lambda g: g['left'], saved=lambda g: 100 * (1 - min(1, g['left'] / (60 * g['hours']))), better=lambda g: g['better'], grade=lambda g: g['grade'], judged=lambda g: 100 * (not g['judged']), reading=lambda g: g['reading'])
LAB = dict(matter='mistakes that matter', free='no human effort, %', slips='harmless slips', left='minutes left', saved='time saved, %', better='of 100 professionals better', grade='grade, 1 to 5', judged='judges leave nothing, %', reading='minutes to read')
def val(r, k, f): g = G(r, k); return mean([f(g)] + ([f(g['again'])] if 'again' in g else []))
def late(r, f, a, z): return mean([val(r, k, f) for k in range(a, z + 1)])


def outside(r, lv, j, folder, name):
    f = L / 'outside' / folder / j / lv / str(r['id']) / f'{name}.json'; return json.loads(f.read_text()) if f.exists() else None


for lv in ('demanding', 'everyday'):
    fs = sorted((M / lv / 'r').glob('[0-9]*.json')); R = [json.loads(f.read_text()) for f in fs]; R = [r for r in R if ver(Z) in r['versions']]
    if len(R) < 2: continue
    s = START[lv]; o = OUT[lv] = dict(pieces=len(R), start=s, rounds={}); print(f'\n# {lv}: {len(R)} pieces, compared from round {s}')
    for k in KS:
        x = o['rounds'][k] = {m: mean([val(r, k, f) for r in R]) for m, f in MEAS.items()}; x['ci'] = {m: ci([val(r, k, f) for r in R]) for m, f in MEAS.items()}; x['from0'] = {m: ci([val(r, k, f) - val(r, 0, f) for r in R]) for m, f in MEAS.items()}; x['from_start'] = {m: ci([val(r, k, f) - val(r, s, f) for r in R]) for m, f in MEAS.items()}
        x['words'] = mean([G(r, k)['words'] for r in R]); x['bytes'] = mean([G(r, k)['bytes'] for r in R]); x['same_as_before'] = sum(G(r, k) is G(r, k - 1) for r in R) if k else 0
        if k:
            q = [r['versions'][ver(k)].get('round') or {} for r in R]; q = [x_ for x_ in q if len(x_) == 2]; P = [[p for y in x_.values() for p in y['points']] for x_ in q]; x['looked'] = len(q); x['must'] = mean([sum(p['must'] for p in y) for y in P]) if P else None; x['small'] = mean([sum(not p['must'] for p in y) for y in P]) if P else None; x['passed'] = mean([not any(p['must'] for p in y) for y in P]) if P else None
            an = collections.Counter(); secs = []; out = []
            for r in R:
                v = r['versions'][ver(k)]; pts = v.get('points') or []; a = v.get('answers'); run = v.get('run') if v['same'] == ver(k) or v.get('run') else None; rd = v.get('round') or {}
                if rd: secs.append(max(y.get('secs') or 0 for y in rd.values()) + ((run or {}).get('secs') or 0)); out.append(sum(y.get('out') or 0 for y in rd.values()) + ((run or {}).get('out') or 0))
                if isinstance(a, list):
                    d = {y.get('n'): str(y.get('done')).lower() for y in a if isinstance(y, dict)}
                    for n, p in enumerate(pts, 1):
                        if p['must']: an[d.get(n, '?')] += 1
            x['must_done'] = dict(an); x['minutes'] = mean(secs) / 60 if secs else None; x['tokens'] = mean(out) if out else None
    H = '| ' + ' | '.join(['', *map(str, KS)]) + ' |\n|' + '---|' * (Z + 2); print(H)
    for m in MEAS: print(f'| {LAB[m]} | ' + ' | '.join(f"{o['rounds'][k][m]:.{2 if m in ('matter', 'slips', 'grade') else 0}f}" for k in KS) + ' |')
    for m, n, d in (('words', 'words of the message', 0), ('bytes', 'kB of the files', 0), ('same_as_before', 'pieces that stayed as they were', 0), ('must', 'comments that must be put right', 1), ('small', 'small comments', 1), ('passed', 'share passed by both reviewers', 2), ('minutes', 'minutes of the AI', 1)): print(f'| {n} | ' + ' | '.join('' if o['rounds'][k].get(m) is None else f"{o['rounds'][k][m] / (1000 if m == 'bytes' else 1):.{d}f}" for k in KS) + ' |')
    print('what the AI did with comments that must be put right:', {k: o['rounds'][k]['must_done'] for k in KS if k})
    # the main comparison, and where a gain comes
    C = o['compare'] = {}
    for n, a, b in (('main', (8, 10), None), ('middle', (4, 6), None), ('late_minus_middle', (8, 10), (4, 6))):
        if a[1] > Z: continue
        C[n] = {m: ci([late(r, f, *a) - (late(r, f, *b) if b else val(r, s, f)) for r in R]) for m, f in MEAS.items()}; print(f"rounds {a[0]} to {a[1]} minus " + (f'rounds {b[0]} to {b[1]}' if b else f'round {s}') + ': ' + '; '.join(f'{LAB[m]} {f3(C[n][m], 2 if m in ("matter", "slips", "grade") else 1)}' for m in ('matter', 'free', 'left', 'better', 'slips', 'reading')))
    if 'main' in C:
        m, a, z = C['main']['matter']; at = o['rounds'][s]['matter']; C['verdict'] = 'the curve goes on' if z < 0 else 'it turns around' if a > 0 else 'the curve has flattened, as far as 25 tasks can show' if m > -at / 4 else '25 tasks cannot tell'; print('VERDICT (rule of the plan):', C['verdict'], f'| a quarter of what was left at the start: {at / 4:.2f}')
        half = [r for r in R if val(r, s, MEAS['matter']) > 0]; C['better_worse'] = [sum((d := late(r, MEAS['matter'], 8, 10) - val(r, s, MEAS['matter'])) < 0 for r in R), sum(late(r, MEAS['matter'], 8, 10) == val(r, s, MEAS['matter']) for r in R), sum(late(r, MEAS['matter'], 8, 10) > val(r, s, MEAS['matter']) for r in R)]; print('pieces with fewer, as many, more mistakes that matter:', C['better_worse'])
    # do tonight's graders judge like this morning's? And how rough is one grading?
    tw = [(r['id'], k, G(r, k)) for r in R for k in ({s, Z}) if 'again' in G(r, k)]; tw = list({(i, g['same']): (i, k, g) for i, k, g in tw}.values()); day = [(g['again']['matter'] - g['matter'], 100 * (g['again']['free'] - g['free'])) for i, k, g in tw if g['same'] in next(r for r in R if r['id'] == i)['unpacked']['had'] + ['O']]
    o['twice'] = dict(n=len(tw), sd_one=math.sqrt(mean([(g['again']['matter'] - g['matter']) ** 2 for *_, g in tw]) / 2) if tw else None, morning=ci([d[0] for d in day]), morning_free=ci([d[1] for d in day]), n_morning=len(day)); print(f"graded twice: {len(tw)} versions; one grading misses by {o['twice']['sd_one'] or 0:.2f}; tonight minus this morning on the same {len(day)} versions: mistakes {f3(o['twice']['morning'])}, no human effort {f3(o['twice']['morning_free'], 0)}")
    # the stop rule of the test: a piece is finished as soon as a round changes nothing
    stop = [next((k - 1 for k in KS if k and G(r, k) is G(r, k - 1)), None) for r in R]; o['stop'] = dict(after=dict(collections.Counter('never' if x is None else x for x in stop)), curve={k: {m: mean([val(r, k if x is None else min(k, x), f) for r, x in zip(R, stop)]) for m, f in MEAS.items()} for k in KS}, at=dict(matter=mean(y) if (y := [val(r, x, MEAS['matter']) for r, x in zip(R, stop) if x is not None]) else None, free=mean(y) if (y := [val(r, x, MEAS['free']) for r, x in zip(R, stop) if x is not None]) else None, n=sum(x is not None for x in stop)))
    print('stop rule of the test: finished after round', dict(sorted(o['stop']['after'].items(), key=str)), f"; those that stopped had {o['stop']['at']['matter'] or 0:.2f} mistakes that matter when they stopped, {o['stop']['at']['free'] or 0:.0f}% no human effort; with the rule, mistakes by round:", ' '.join(f"{o['stop']['curve'][k]['matter']:.2f}" for k in KS))
    # are the reviewers' comments right? The run's checker ruled on every one that had to be put right (history.py)
    Cs = {int(f.stem): json.loads(f.read_text())['rounds'] for f in (M / lv / 'comments').glob('[0-9]*.json')} if (M / lv / 'comments').exists() else {}; Cs = {i: c for i, c in Cs.items() if any(r['id'] == i for r in R)}
    if Cs:
        o['comments'] = {}
        for k in KS[1:]:
            C_ = [c[ver(k)] for c in Cs.values() if ver(k) in c]; n = sum(len(c['comments']) for c in C_); y = o['comments'][k] = dict(pieces=len(C_), must=n / len(C_), right=sum(r['real'] for c in C_ for r in c['rulings']) / len(C_), share=sum(r['real'] for c in C_ for r in c['rulings']) / n if n else None, matter=mean([sum(m['matters'] for m in c['mistakes']) for c in C_]), slips=mean([sum(not m['matters'] for m in c['mistakes']) for c in C_]), any=mean([any(m['matters'] for m in c['mistakes']) for c in C_]), graders=mean([val(r, k - 1, MEAS['matter']) for r in R if r['id'] in Cs]))
        print(f'\nthe reviewers\' comments, checked ({len(Cs)} pieces); round k looks at the version after round k-1:\n| | ' + ' | '.join(map(str, KS[1:])) + ' |')
        for m, n, d in (('must', 'comments that must be put right', 1), ('right', 'right, says the checker', 1), ('share', 'share that is right', 2), ('matter', 'different mistakes that matter among them', 2), ('any', 'share of pieces with at least one', 2), ('graders', 'mistakes that matter our graders found in the same version', 2)): print(f'| {n} | ' + ' | '.join('–' if o['comments'][k][m] is None else f"{o['comments'][k][m]:.{d}f}" for k in KS[1:]) + ' |')
    # every mistake, followed through all versions
    Hs = {(int(f.name.split('.')[0]), int(f.name.split('.')[1])): json.loads(f.read_text()) for f in (M / lv / 'h').glob('[0-9]*.json')} if (M / lv / 'h').exists() else {}
    for who in ('graders', 'both') if Hs else ():
        W = {}; agree = []; det = collections.defaultdict(lambda: [0, 0, 0, 0]); cap = collections.defaultdict(lambda: [0, 0, 0]); life = []
        for r in R:
            own = []; cells = []
            for a in (1, 2):
                h = Hs.get((r['id'], a))
                if not h: continue
                inv = {v: x for x, v in h['letters'].items()}; at = [inv[h['same'][ver(k)]] for k in KS] if h['mistakes'] else []; q = dict(present=[0] * (Z + 1), right=[0] * (Z + 1), new=[0] * (Z + 1), back=[0] * (Z + 1), old_left=0, end=0, real=0, false=0, slips=0, full=[0] * (Z + 1), from0=[0] * (Z + 1)); c = {}
                for m in h['mistakes']:
                    reps = [h['reports'][n - 1] for n in m['reports']]; reps = [x for x in reps if who == 'both' or x['grading'] != 'reviewers']
                    if not reps: continue
                    p = [HALF[m['found_in'][x]] for x in at]
                    for x in reps: c[(x['v'], x['grading'], x.get('round'), x['k'])] = p
                    if not any(p): q['false'] += 1; continue
                    q['real'] += 1
                    if not m['matters']: q['slips'] += 1; continue
                    for k in KS:
                        q['present'][k] += p[k] > 0; q['full'][k] += p[k]; q['from0'][k] += p[k] > 0 and p[0] > 0
                        if k: q['right'][k] += p[k - 1] > 0 and not p[k]; q['new'][k] += p[k] > 0 and not any(p[:k]); q['back'][k] += p[k] > 0 and not p[k - 1] and any(p[:k - 1])
                    q['end'] += p[Z] > 0; q['old_left'] += p[Z] > 0 and p[0] > 0; life.append((next(k for k in KS if p[k]), sum(x > 0 for x in p), p[Z] > 0))
                    # would this version's own graders have found it? Only mistakes that are known from another version, or from somebody else, count
                    src = {(x['v'], x['grading']) for x in reps}
                    for v in {h['same'][ver(k)] for k in KS}:
                        k0 = next(k for k in KS if h['same'][ver(k)] == v)
                        if not p[k0]: continue
                        if src - {(v, 'g3')}: det[k0][0] += 1; det[k0][1] += (v, 'g3') in src
                        det[k0][2] += 1; det[k0][3] += (v, 'g3') in src; gr, re_ = (v, 'g3') in src, (v, 'reviewers') in src; cap[k0][0] += gr; cap[k0][1] += re_; cap[k0][2] += gr and re_
                own.append(q); cells.append(c)
            if own: W[r['id']] = {n: ([mean([q[n][k] for q in own]) for k in KS] if isinstance(own[0][n], list) else mean([q[n] for q in own])) for n in own[0]}
            if len(cells) == 2 and cells[0]: agree += [(x > 0) == (y > 0) for n in cells[0] if n in cells[1] for x, y in zip(cells[0][n], cells[1][n])]
        if not W: continue
        h = o['history_' + who] = dict(pieces=len(W), agree=mean(agree) if agree else None, **{n: [mean([w[n][k] for w in W.values()]) for k in KS] for n in ('present', 'full', 'right', 'new', 'back', 'from0')}, **{n: mean([w[n] for w in W.values()]) for n in ('end', 'old_left', 'real', 'false', 'slips')}); h['present_ci'] = [ci([w['present'][k] for w in W.values()]) for k in KS]
        print(f"\nfollowed through all versions, mistakes found by {'the graders' if who == 'graders' else 'the graders or the reviewers'} ({len(W)} pieces, two agents each, same answer in {h['agree'] or 0:.0%} of the places): {h['real']:.1f} different mistakes per piece, {h['slips']:.1f} of them harmless, {h['false']:.1f} in no version"); print(H)
        for n, t in (('present', 'in the work'), ('from0', 'of them from the first try'), ('right', 'put right'), ('new', 'new'), ('back', 'back again')): print(f'| {t} | ' + ' | '.join(f'{h[n][k]:.2f}' for k in KS) + ' |')
        if Z >= 10:
            h['main'] = ci([mean([w['present'][k] for k in (8, 9, 10)]) - w['present'][s] for w in W.values()]); h['per_round'] = {f'{a} to {b}': (mean([sum(w['right'][a:b + 1]) for w in W.values()]) / (b - a + 1), mean([sum(w['new'][a:b + 1]) + sum(w['back'][a:b + 1]) for w in W.values()]) / (b - a + 1)) for a, b in ((1, 1), (2, s), (s + 1, 6), (7, 10)) if b >= a}
            print('the same list in every version, rounds 8 to 10 minus round', s, ':', f3(h['main']), '; per round put right, and new or back:', {k: tuple(round(x, 2) for x in v) for k, v in h['per_round'].items()})
        h['left_from_first'] = h['old_left'] / h['end'] if h['end'] else None; print(f"left at the end {h['end']:.2f}, of them already in the first try {h['old_left']:.2f}")
        spans = ((0, 0), (1, 1), (2, s), (s + 1, 6), (7, Z)); g = lambda t, a, b, i: sum(t[k][i] for k in range(a, b + 1)); h['found'] = {f'{a} to {b}': (g(det, a, b, 1), g(det, a, b, 0)) for a, b in spans if b >= a}; print('of the mistakes known from elsewhere, found by the graders of the version itself:', {k: f'{x} of {n}' + (f' = {x / n:.0%}' if n else '') for k, (x, n) in h['found'].items()})
        if who == 'both': h['capture'] = {f'{a} to {b}': tuple(g(cap, a, b, i) for i in range(3)) for a, b in spans if b >= a}; print('found by the graders, by the reviewers, by both (versions after these rounds):', h['capture'], '-> the graders find', {k: f'{m / r_:.0%}' for k, (g_, r_, m) in h['capture'].items() if r_}, 'of what the reviewers find, the reviewers', {k: f'{m / g_:.0%}' for k, (g_, r_, m) in h['capture'].items() if g_}, 'of what the graders find')
        nw = [x for x in life if 0 < x[0] < Z - 1]; h['new_life'] = dict(n=len(nw), one=sum(x[1] == 1 for x in nw), end=sum(x[2] for x in nw)); print('new mistakes (not in the last two rounds):', h['new_life'])
    # judges from other companies
    J = sorted(d.name for d in (L / 'outside/votes').iterdir()) if (L / 'outside/votes').exists() else []; z, a = ver(Z), ver(s); o['outside'] = {}
    for j in J:
        Q = []
        for r in R:
            x, y = r['versions'][z]['same'], r['versions'][a]['same']
            if x == y: continue
            c = outside(r, lv, j, 'votes', x if y == 'O' else y if x == 'O' else f'{x}_vs_{y}')
            if c: n = 'A' if c['A'] == x else 'B'; Q.append((SCORE[c['prefer']] * (1 if n == 'A' else -1), sum(m['matters'] and m['mistake_in'] != n for m in c['differences']), sum(m['matters'] and m['mistake_in'] == n for m in c['differences'])))
        if Q: q = o['outside'][j] = dict(votes=len(Q), last=sum(x[0] > 0 for x in Q), start=sum(x[0] < 0 for x in Q), equal=sum(x[0] == 0 for x in Q), net=ci([(x[0] > 0) - (x[0] < 0) for x in Q]), only_start=mean([x[1] for x in Q]), only_last=mean([x[2] for x in Q]), fewer=ci([x[2] - x[1] for x in Q])); print(f"{j}, round {Z} beside round {s}: prefers the last {q['last']}, the earlier {q['start']}, equal {q['equal']}; net {f3(q['net'])}; mistakes that matter only in the earlier {q['only_start']:.2f}, only in the last {q['only_last']:.2f}, difference {f3(q['fewer'])}")
    for j in sorted(d.name for d in (L / 'outside/left').iterdir()) if (L / 'outside/left').exists() else []:
        A = {k: {r['id']: c for r in R if (c := outside(r, lv, j, 'left', r['versions'][ver(k)]['same']))} for k in KS}; A = {k: x for k, x in A.items() if len(x) >= .8 * len(R)}
        if len(A) < 2: continue
        hrs = {r['id']: G(r, 0)['hours'] * 60 for r in R}; mins = lambda c, i: 0 if c['left'] == 'nothing' else hrs[i] if c['left'] == 'start again' else min(hrs[i], sum(y['minutes'] for y in c['todo'])); ids = [i for i in hrs if all(i in x for x in A.values())]
        q = o['outside'][j + '_alone'] = {k: dict(n=len(ids), nothing=100 * mean([x[i]['left'] == 'nothing' for i in ids]), minutes=mean([mins(x[i], i) for i in ids]), free=100 * mean([x[i]['left'] == 'nothing' and not G(next(r for r in R if r['id'] == i), k)['matter'] for i in ids])) for k, x in A.items()}; print(f'{j}, one version alone ({len(ids)} pieces), says nothing is left to do:', {k: f"{x['nothing']:.0f}%, {x['minutes']:.0f} min" for k, x in q.items()}); last, first = max(A), min(A); d = [100 * ((A[last][i]['left'] == 'nothing') - (A[first][i]['left'] == 'nothing')) for i in ids]; print(f'  round {last} minus round {first}: {f3(ci(d), 0)}')
if B.json: pathlib.Path(B.json).write_text(json.dumps(OUT, ensure_ascii=False, indent=1)); print('written', B.json)
