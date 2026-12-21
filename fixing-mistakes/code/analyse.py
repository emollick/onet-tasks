"""What came out of the side experiment. Reads <loop>/<level>/r/*.json and the votes of judges from other companies (<loop>/outside/votes). usage: analyse.py [--first 100] [--json out.json] [--trial]
The measures and rules are those of plan/plan_v1.md. --trial: the pieces that were used to try the program out, instead of the sample."""
import argparse, collections, json, pathlib, statistics as st, sys
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('--loop', default='.'); ap.add_argument('--first', type=int, default=100); ap.add_argument('--json'); ap.add_argument('--trial', action='store_true'); ap.add_argument('--draws', type=int, default=10000); B = ap.parse_args()
L = pathlib.Path(B.loop); VS = ['A', 'T', 'F1', 'F2', 'F3']; NAMES = dict(O='One try', A='Another look, no feedback', T='Told its mistakes', F1='Factory, one round', F2='Factory, two rounds', F3='Factory, three rounds'); mean = st.fmean


_IX = {}
def draws(n):
    """which pieces are in each of the draws: the same for every measure on the same number of pieces"""
    if n not in _IX: _IX[n] = np.random.default_rng(20261212 + n).integers(0, n, (B.draws, n))
    return _IX[n]
def boot(x, over=None):
    """95% interval of the mean over whole pieces, or of the sum of x over the sum of another number"""
    if len(x) < 3: return (None, None)
    i = draws(len(x)); x = np.asarray(x, float); s = x[i].mean(1) if over is None else x[i].sum(1) / np.maximum(1, np.asarray(over, float)[i].sum(1)); return tuple(float(q) for q in np.quantile(s, (.025, .975)))


def real(r, v):
    """the version that has grades of its own"""
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v
def G(r, v): return r['versions'][real(r, v)]
MEAS = dict(free=lambda g: 100 * g['free'], matter=lambda g: g['matter'], slips=lambda g: g['slips'], left=lambda g: g['left'], saved=lambda g: 100 * (1 - min(1, g['left'] / (60 * g['hours']))), better=lambda g: g['better'], grade=lambda g: g['grade'], judged=lambda g: 100 * (not g['judged']), reading=lambda g: g['reading'])
LAB = dict(free='no human effort needed, %', matter='mistakes that matter, per piece', slips='harmless slips, per piece', left='minutes left for a person', saved="a person's time saved, %", better='of 100 professionals, would do better', grade='grade, 1 to 5', judged='judges leave nothing to do (old rule), %', reading='minutes to read it')
HALF = dict(yes=1.0, partly=.5, no=0.0)
SCORE = {'A clearly': 1, 'A slightly': .5, 'equal': 0, 'B slightly': -.5, 'B clearly': -1}


def trace(r, v):
    """lines of the comparison with O that matter: {'fixed', 'new', 'kept', ...} in the main count (without mistakes that only the first grading knew) and in the full one; and what became of the mistakes it was told"""
    w = real(r, v); z = dict(fixed=0, new=0, kept=0, fixed_all=0, new_all=0, fixed_slips=0, new_slips=0, false=0, told=0, told_gone=0, told_part=0, told_kept=0, by_eye_fixed=0, by_eye_new=0, strict_fixed=0, strict_new=0)
    c = r['cmp'].get(f'trace_{w}') if w != 'O' else None; first = [m for m in r['first']['mistakes'] if m[2]]
    if c is None: z.update(told=len(first), told_kept=len(first)); g = G(r, 'O'); z['kept'] = g['matter']; return z
    o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
    for m in c['mistakes']:
        src = {c['reports'][k - 1]['of'] for k in m['reports']}; a, b = HALF[m[o]], HALF[m[n]]; main = src != {'first'}
        for k in m['reports']:
            x = c['reports'][k - 1]
            if x['of'] == 'first' and x['matters'] and a: z['told'] += 1; z['told_gone'] += b == 0; z['told_part'] += 0 < b < a; z['told_kept'] += b >= a
        if not a and not b: z['false'] += 1; continue
        if not m['matters']: z['fixed_slips'] += max(0, a - b); z['new_slips'] += max(0, b - a); continue
        z['fixed_all'] += max(0, a - b); z['new_all'] += max(0, b - a)
        if main: z['fixed'] += max(0, a - b); z['new'] += max(0, b - a); z['kept'] += min(a, b)
        if not src: z['by_eye_fixed'] += max(0, a - b); z['by_eye_new'] += max(0, b - a)
        elif main: z['strict_fixed'] += max(0, a - b); z['strict_new'] += max(0, b - a)
    return z


def found(r, v):
    """mistakes that matter which graders, who saw only this version, confirmed in it: (how many, how many of them were not in the first try). One that was only partly there before counts as half new"""
    w = real(r, v); g = G(r, v)['matter']; c = r['cmp'].get(f'trace_{w}') if w != 'O' else None; n = 0
    if c is None: return g, 0
    o, x = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
    for m in c['mistakes']: n += sum(c['reports'][k - 1]['of'] == 'new' and c['reports'][k - 1]['matters'] for k in m['reports']) * max(0, HALF[m[x]] - HALF[m[o]])
    return g, n


def answer(c, second):
    """one side by side answer, seen from the version named second: (-1 to 1, mistakes that matter only in the other one, only in it)"""
    n = 'A' if c['A'] == second else 'B'; return SCORE[c['prefer']] * (1 if n == 'A' else -1), sum(m['matters'] and m['mistake_in'] != n for m in c['differences']), sum(m['matters'] and m['mistake_in'] == n for m in c['differences'])


def direct(r, lv, x, y, judge=None):
    """two versions beside each other (versus.py, outside_side.py --against), seen from y. None: not asked yet. Two names for the same piece: a draw"""
    a, b = real(r, x), real(r, y)
    if a == b: return (0, 0, 0)
    if judge:
        f = VO / 'votes' / judge / lv / str(r['id']) / (f'{b}.json' if a == 'O' else f'{a}.json' if b == 'O' else f'{b}_vs_{a}.json'); return answer(json.loads(f.read_text()), b) if f.exists() else None
    f = L / lv / 'x' / str(r['id']) / f'{a}_{b}.json'
    if f.exists(): return answer(json.loads(f.read_text()), b)
    if 'O' in (a, b): w = b if a == 'O' else a; c = next((r['cmp'][f'side_{v}'] for v in ('T', 'F2', 'F3') if f'side_{v}' in r['cmp'] and real(r, v) == w), None); return answer(c, b) if c else None
    return None


def fmt(x, d=1): return '–' if x is None else f'{x:.{d}f}'
OUT = {}
VO = L / 'outside' if (L / 'outside').exists() else L.parent / 'outside'   # a third round (loop/third) has its votes beside the others
for lv in ('everyday', 'demanding'):
    if not (L / lv / 'order.json').exists(): continue
    order = json.loads((L / lv / 'order.json').read_text()); ids = order[B.first:] if B.trial else order[:B.first]; R = [json.loads(f.read_text()) for i in ids if (f := L / lv / 'r' / f'{i}.json').exists()]
    if not R: continue
    V = [v for v in ['O', *VS] if all(v in r['versions'] for r in R)]; o = OUT[lv] = dict(pieces=len(R), of=len(ids), versions={}); print(f'\n# {lv}: {len(R)} of {len(ids)} pieces')
    f1 = [r['first']['mistakes'] for r in R]; print(f'first grading of these pieces: {mean([sum(m[2] for m in x) for x in f1]):.2f} mistakes that matter; same pieces afresh: {mean([G(r, "O")["matter"] for r in R]):.2f}')
    for v in V:
        x = o['versions'][v] = dict(same=sum(real(r, v) != v for r in R)); x['levels'] = {k: mean([f(G(r, v)) for r in R]) for k, f in MEAS.items()}
        if v != 'O':
            x['diff'] = {k: (mean(d), *boot(d)) for k, f in MEAS.items() if (d := [f(G(r, v)) - f(G(r, 'O')) for r in R])}; t = [trace(r, v) for r in R]; x['trace'] = {k: mean([y[k] for y in t]) for k in t[0]}; s = {k: sum(y[k] for y in t) for k in t[0]}; x['net'] = boot([y['fixed'] - y['new'] for y in t]); x['ratio'] = s['fixed'] / s['new'] if s['new'] else None; x['strict_ratio'] = s['strict_fixed'] / s['strict_new'] if s['strict_new'] else None; x['strict_net'] = boot([y['strict_fixed'] - y['strict_new'] for y in t]); x['told_gone'] = s['told_gone'] / s['told'] if s['told'] else None
            q = [found(r, v) for r in R]; x['found'] = dict(all=mean([y[0] for y in q]), new=mean([y[1] for y in q]), share=sum(y[1] for y in q) / max(1, sum(y[0] for y in q)), share_ci=boot([y[1] for y in q], [y[0] for y in q]))
            x['told_gone_ci'] = boot([y['told_gone'] for y in t], [y['told'] for y in t])
            good = [r for r in R if not any(m[2] for m in r['first']['mistakes'])]; x['good'] = dict(n=len(good), matter_O=mean([G(r, 'O')['matter'] for r in good]), matter=mean([G(r, v)['matter'] for r in good]), free_O=100 * mean([G(r, 'O')['free'] for r in good]), free=100 * mean([G(r, v)['free'] for r in good]), new=mean([trace(r, v)['new'] for r in good]), fixed=mean([trace(r, v)['fixed'] for r in good])) if good else None
        else: x['trace'] = None
    print('\n| ' + ' | '.join(['', *(NAMES[v] for v in V)]) + ' |\n|' + '---|' * (len(V) + 1)); print('| stayed as it was | ' + ' | '.join(str(o['versions'][v]['same']) for v in V) + ' |')
    for k in MEAS:
        d = 2 if k in ('matter', 'slips', 'grade') else 1; print(f'| {LAB[k]} | ' + ' | '.join(fmt(o['versions'][v]['levels'][k], d) + ('' if v == 'O' or o['versions'][v]['diff'][k][1] is None else f" ({o['versions'][v]['diff'][k][0]:+.{d}f}: {o['versions'][v]['diff'][k][1]:+.{d}f} to {o['versions'][v]['diff'][k][2]:+.{d}f})") for v in V) + ' |')
    for k, n in (('fixed', 'put right, per piece'), ('new', 'new, per piece'), ('kept', 'still there, per piece'), ('fixed_all', 'put right, full count'), ('new_all', 'new, full count'), ('strict_fixed', 'put right, strict: confirmed by graders who saw one version'), ('strict_new', 'new, strict'), ('by_eye_fixed', 'put right, seen only by comparing'), ('by_eye_new', 'new, seen only by comparing'), ('fixed_slips', 'slips put right'), ('new_slips', 'new slips'), ('false', 'reports found in neither')): print(f'| {n} | | ' + ' | '.join(fmt(o['versions'][v]['trace'][k], 2) for v in V[1:]) + ' |')
    print('| put right for each new one | | ' + ' | '.join(fmt(o['versions'][v]['ratio']) for v in V[1:]) + ' |'); print('| put right for each new one, strict | | ' + ' | '.join(fmt(o['versions'][v]['strict_ratio']) for v in V[1:]) + ' |'); print('| of the mistakes it was told, gone | | ' + ' | '.join('–' if o['versions'][v]['told_gone'] is None else f"{o['versions'][v]['told_gone']:.0%}" for v in V[1:]) + ' |')
    print('| of the mistakes found in it, not in the first try | | ' + ' | '.join(f"{o['versions'][v]['found']['share']:.0%}" + ('' if o['versions'][v]['found']['share_ci'][0] is None else f" ({o['versions'][v]['found']['share_ci'][0]:.0%} to {o['versions'][v]['found']['share_ci'][1]:.0%})") for v in V[1:]) + ' |')
    print('| on pieces with no mistake that matters at first: mistakes afresh, then | ' + ' | '.join([fmt(o['versions']['A']['good']['matter_O'], 2) if o['versions'].get('A', {}).get('good') else ''] + [fmt(o['versions'][v]['good']['matter'], 2) if o['versions'][v]['good'] else '–' for v in V[1:]]) + ' |')
    # rounds against each other, and the factory against another look
    for a, b in (('F2', 'F1'), ('F1', 'A'), ('F2', 'A'), ('F2', 'T'), ('F3', 'F2')):
        if a in V and b in V:
            q = {k: (mean(d), *boot(d)) for k in ('free', 'matter', 'left', 'better') if (d := [MEAS[k](G(r, a)) - MEAS[k](G(r, b)) for r in R])}; o.setdefault('between', {})[f'{a}-{b}'] = q; print(f'{NAMES[a]} minus {NAMES[b]}: ' + '; '.join(f'{LAB[k]} {x[0]:+.2f}' + ('' if x[1] is None else f' ({x[1]:+.2f} to {x[2]:+.2f})') for k, x in q.items()))
    for how in ('side_T', 'side_F2'):
        P = []; A_ = []; N_ = []
        for r in R:
            c = r['cmp'].get(how)
            if not c: continue
            s = SCORE[c['prefer']]; s = s if c['A'] != 'O' else -s; P.append(s); n = 'A' if c['A'] != 'O' else 'B'; A_.append(sum(m['matters'] and m['mistake_in'] != n for m in c['differences'])); N_.append(sum(m['matters'] and m['mistake_in'] == n for m in c['differences']))
        if P: w = [(x > 0) - (x < 0) for x in P]; o[how] = dict(n=len(P), new=sum(x > 0 for x in P), old=sum(x < 0 for x in P), equal=sum(x == 0 for x in P), net=(mean(w), *boot(w)), only_old=mean(A_), only_new=mean(N_)); print(f"{how}, our own model, no list: prefers the new version {o[how]['new']}, the first {o[how]['old']}, equal {o[how]['equal']}; mistakes that matter only in the first {mean(A_):.2f}, only in the new one {mean(N_):.2f}")
    # judges from other companies: the same question, word for word
    J = sorted(d.name for d in (VO / 'votes').iterdir()) if (VO / 'votes').exists() else []
    for v in V[1:]:
        P = {}; C = []; byj = collections.defaultdict(list); ours = []
        for r in R:
            w = real(r, v)
            if w == 'O': P[r['id']] = [0]; continue   # nothing was changed, so nothing to prefer
            for j in J:
                f = VO / 'votes' / j / lv / str(r['id']) / f'{w}.json'
                if not f.exists(): continue
                c = json.loads(f.read_text()); s = SCORE[c['prefer']] * (1 if c['A'] != 'O' else -1); n = 'A' if c['A'] != 'O' else 'B'; P.setdefault(r['id'], []).append((s > 0) - (s < 0)); C.append((s, sum(m['matters'] and m['mistake_in'] != n for m in c['differences']), sum(m['matters'] and m['mistake_in'] == n for m in c['differences']))); byj[j].append(C[-1]); m = r['cmp'].get(f'side_{v}')
                if m: z = SCORE[m['prefer']] * (1 if m['A'] != 'O' else -1); ours.append((((s > 0) - (s < 0)), ((z > 0) - (z < 0))))
        if not C: continue
        tells = lambda Y: dict(votes=len(Y), new=sum(x[0] > 0 for x in Y), old=sum(x[0] < 0 for x in Y), equal=sum(x[0] == 0 for x in Y), clearly_new=sum(x[0] == 1 for x in Y), clearly_old=sum(x[0] == -1 for x in Y), only_old=mean([x[1] for x in Y]), only_new=mean([x[2] for x in Y])); q = [mean(x) for x in P.values()]
        o[f'outside_{v}'] = dict(tells(C), pieces=len(P), net=(mean(q), *boot(q)), judges={j: tells(y) for j, y in byj.items()}, same_as_ours=mean([a == b for a, b in ours]) if ours else None); x = o[f'outside_{v}']
        print(f"judges from other companies on {NAMES[v]}: {x['votes']} votes on {len(P)} pieces; for the new version {x['new']} ({x['clearly_new']} clearly), for the first {x['old']} ({x['clearly_old']} clearly), equal {x['equal']}; new minus first, per piece {x['net'][0]:+.2f}" + ('' if x['net'][1] is None else f" ({x['net'][1]:+.2f} to {x['net'][2]:+.2f})") + f"; mistakes that matter only in the first {x['only_old']:.2f}, only in the new one {x['only_new']:.2f}; " + ', '.join(f"{j} {y['new']}:{y['old']}:{y['equal']}" for j, y in x['judges'].items()) + (f"; same answer as our own model {x['same_as_ours']:.0%}" if ours else ''))
    # revised versions against each other (additions.md, point 6)
    for x, y in (('A', 'F1'), ('A', 'F2'), ('F1', 'F2'), ('T', 'F2'), ('F2', 'F3')):
        if x not in V or y not in V: continue
        for who, js in (('our own model', [None]), ('judges from other companies', J)):
            P = []; C = []
            for r in R:
                q = [z for j in js if (z := direct(r, lv, x, y, j)) is not None]
                if q: P.append(mean([(z[0] > 0) - (z[0] < 0) for z in q])); C += q if real(r, x) != real(r, y) else []
            if len(P) < 3 or not C or (who[0] == 'j' and not any(list((VO / 'votes').glob(f'*/{lv}/*/*_vs_*.json')))): continue
            z = o.setdefault('direct', {}).setdefault(f'{x}:{y}', {})[who] = dict(pieces=len(P), differ=len(C), second=sum(c[0] > 0 for c in C), first=sum(c[0] < 0 for c in C), equal=sum(c[0] == 0 for c in C), net=(mean(P), *boot(P)), only_first=mean([c[1] for c in C]), only_second=mean([c[2] for c in C]))
            print(f"{NAMES[x]} beside {NAMES[y]}, {who}: {z['pieces']} pieces, {z['differ']} answers where the two differ; prefers {NAMES[y]} {z['second']}, {NAMES[x]} {z['first']}, equal {z['equal']}; net per piece {z['net'][0]:+.2f} ({z['net'][1]:+.2f} to {z['net'][2]:+.2f}); mistakes that matter only in {NAMES[x]} {z['only_first']:.2f}, only in {NAMES[y]} {z['only_second']:.2f}")
    # an outside judge sees one version alone and says what a person still has to do (judge4.py)
    LD = VO / 'left'
    for j in sorted(d.name for d in LD.iterdir()) if LD.exists() else []:
        for v in V[1:]:
            Q = []
            for r in R:
                fs = [LD / j / lv / str(r['id']) / f'{real(r, x)}.json' for x in ('O', v)]
                if not all(f.exists() for f in fs): continue
                a = [json.loads(f.read_text()) for f in fs]; h = G(r, 'O')['hours'] * 60; Q.append([(x['left'] == 'nothing', x['left'] == 'nothing' and not G(r, w)['matter'], 0 if x['left'] == 'nothing' else h if x['left'] == 'start again' else min(h, sum(y['minutes'] for y in x['todo']))) for x, w in zip(a, ('O', v))])
            if len(Q) < 2 or not any(real(r, v) != 'O' for r in R): continue
            z = {n: (mean([100 * q[0][k] if k < 2 else q[0][k] for q in Q]), mean([100 * q[1][k] if k < 2 else q[1][k] for q in Q]), *boot([(q[1][k] - q[0][k]) * (100 if k < 2 else 1) for q in Q])) for k, n in enumerate(('says nothing is left, %', 'and our checker confirmed no mistake that matters, %', 'minutes left'))}
            o[f'left_{j}_{v}'] = dict(n=len(Q), **z); print(f'{j} alone with one version, {len(Q)} pieces, one try then {NAMES[v]}: ' + '; '.join(f'{n} {x[0]:.1f} then {x[1]:.1f}' + ('' if x[2] is None else f' (difference {x[2]:+.1f} to {x[3]:+.1f})') for n, x in z.items()))
    # what the work costs
    att = []; rows = {v: [] for v in V}
    for r in R:
        a = G(r, 'O')['run']; att.append((a['out'], a['secs'])); rv = lambda v: [x for x in (r['versions'][v].get('reviews') or {}).values()]
        def spent(v):
            if v == 'O': return (a['out'], a['secs'])
            w = r['versions'][v]; own = w.get('run') or dict(out=0, secs=0)
            if v[0] != 'F': return (a['out'] + own['out'], a['secs'] + own['secs'])
            p = 'O' if v == 'F1' else f'F{int(v[1:]) - 1}'; b = spent(p); q = rv(p) if real(r, p) == p else []; return (b[0] + sum(x['out'] for x in q) + own['out'], b[1] + max([x['secs'] for x in q], default=0) + own['secs'])
        for v in V: rows[v].append(spent(v))
    for v in V: o['versions'][v]['cost'] = dict(tokens=mean([x[0] for x in rows[v]]), minutes=mean([x[1] for x in rows[v]]) / 60, times=sum(x[0] for x in rows[v]) / sum(x[0] for x in rows['O']), minutes_times=sum(x[1] for x in rows[v]) / sum(x[1] for x in rows['O']))
    print('| words the AI wrote, as a multiple of one try | ' + ' | '.join(fmt(o['versions'][v]['cost']['times']) for v in V) + ' |\n| minutes of the AI | ' + ' | '.join(fmt(o['versions'][v]['cost']['minutes'], 0) for v in V) + ' |')
    an = collections.Counter(); tell = collections.Counter()
    for r in R:
        for v in V[1:]:
            w = r['versions'][v]
            for x in (w.get('answers') or []) if isinstance(w.get('answers'), list) else []: an[v, str(x.get('done')).lower() if isinstance(x, dict) else '?'] += 1
            if real(r, v) != v: continue
            tell[v] += bool(w.get('tell'))
    o['answers'] = {f'{v} {d}': n for (v, d), n in sorted(an.items())}; o['tell'] = dict(tell); print('what the AI did with the points:', o['answers'], '; messages with a word that could give a revision away:', dict(tell))
if B.json: pathlib.Path(B.json).write_text(json.dumps(OUT, indent=1))
