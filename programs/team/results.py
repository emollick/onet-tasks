"""What the factory did on all tasks finished so far: first try beside the last version of the same pieces, paired. usage: results.py [--base /mnt/shared/factory] [--stage demanding] [--json out.json]
Reads <stage>/r/*.json. The measures are those of the map: no human effort needed = the middle judge leaves nothing to do and no mistake that matters was confirmed. The pieces of the test (loop/<level>/order.json, the first 100) are counted apart.
What is finished part way is spread over the jobs, but is no random sample of all tasks. So compare the two versions of the same pieces, and give no total before the stage is complete."""
import argparse, hashlib, json, pathlib, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from aside import aside
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--stage', default=''); ap.add_argument('--json'); B = ap.parse_args(); S = pathlib.Path(B.base); rng = np.random.default_rng(20261212); mean = st.fmean; HALF = dict(yes=1.0, partly=.5, no=0.0); OUT = {}; coin = lambda *a: int(hashlib.sha1(':'.join(map(str, a)).encode()).hexdigest(), 16)
def ci(x): x = np.asarray(x, float); return [round(float(q), 3) for q in np.quantile(x[rng.integers(0, len(x), (4000, len(x)))].mean(1), (.025, .975))] if len(x) > 2 else [None, None]
def real(r, v):
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v
def trace(r, w):
    """mistakes that matter: put right, new, still there; and how many of those that graders confirmed in the last version alone were not in the first try. new_strict, gone_strict: without those that only the comparing agent saw"""
    c = r['cmp'].get(f'trace_{w}'); z = dict(gone=0, new=0, still=0, gone_strict=0, new_strict=0, found=r['versions'][w]['matter'], found_new=0)
    if not c: z['still'] = r['versions'][w]['matter']; return z
    o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A')
    for m in c['mistakes']:
        a, b = HALF[m[o]], HALF[m[n]]; z['found_new'] += sum(c['reports'][k - 1]['of'] == 'new' and c['reports'][k - 1]['matters'] for k in m['reports']) * max(0, b - a)
        if not m['matters']: continue
        z['gone'] += max(0, a - b); z['new'] += max(0, b - a); z['still'] += min(a, b)
        if m['reports']: z['gone_strict'] += max(0, a - b); z['new_strict'] += max(0, b - a)
    return z
def short(r):
    """versions whose message to the client looks as if it were lost: under 150 words, or under 40% of the one before it (see stream.py). Look at sub/note.md of these in t/<id>.tar.zst"""
    out = []
    for v, x in r['versions'].items():
        if v == 'O' or x.get('same', v) != v or x.get('words') is None: continue
        a = r['versions'][real(r, f'F{int(v[1:]) - 1}' if v[1:].isdigit() and v != 'F1' else 'O')]['words']
        if x['words'] < 150 or x['words'] < .4 * a: out.append((r['id'], v, x['words'], a, (x.get('run') or {}).get('ends_words')))
    return out
MEAS = dict(free=lambda g: 100 * g['free'], matter=lambda g: g['matter'], left=lambda g: g['left'], saved=lambda g: 100 * (1 - min(1, g['left'] / (60 * g['hours']))), better=lambda g: g['better']); LAB = dict(free='no human effort needed, %', matter='mistakes that matter', left='minutes left', saved="a person's time saved, %", better='of 100 professionals, better')
for s in [B.stage] if B.stage else [x for l in (S / 'stages.txt').read_text().splitlines() if l[:1] != '#' for x in l.split()]:
    F = sorted((S / s / 'r').glob('*.json')) if (S / s / 'r').exists() else []
    if not F: continue
    with ThreadPoolExecutor(12) as ex: R = list(ex.map(lambda f: json.loads(f.read_text()), F))
    t = S.parent / 'loop' / s / 'order.json'; test = set(json.loads(t.read_text())[:100]) if t.exists() else set(); n_ = len(json.loads((S / s / 'order.json').read_text())); last = list(R[0]['versions'])[-1]; o = OUT[s] = {}; lost = set((json.loads((S / 'apart.json').read_text()) if (S / 'apart.json').exists() else {}).get('lost', {}).get(s, []))   # first tries whose message to the client was lost in the run: part of their gain is only that there is a message
    for name, L in (('all but the test', [r for r in R if r['id'] not in test]), ('the pieces of the test, done again', [r for r in R if r['id'] in test]), ('first tries whose message was lost, counted above too', [r for r in R if r['id'] in lost - test])):
        if not L: continue
        z = o[name] = dict(pieces=len(L), of=n_, unchanged=sum(real(r, last) == 'O' for r in L)); print(f"\n# {s}, {name}: {len(L)} pieces of {n_ - len(test) if name[0] == 'a' else len(test) if name[0] == 't' else len(lost - test)}, {last}; {z['unchanged']} stayed as they were")
        for k, f in MEAS.items(): a = [f(r['versions']['O']) for r in L]; b = [f(r['versions'][real(r, last)]) for r in L]; z[k] = dict(first=round(mean(a), 3), last=round(mean(b), 3), diff=round(mean(b) - mean(a), 3), ci=ci([y - x for x, y in zip(a, b)])); print(f"  {LAB[k]}: {z[k]['first']:.2f} then {z[k]['last']:.2f} ({z[k]['diff']:+.2f}: {z[k]['ci'][0]} to {z[k]['ci'][1]})")
        gone = {r['id'] for r in L if (q := aside(r)) and q[2]}; z['aside'] = dict(pieces=sorted(gone)); K = [r for r in L if r['id'] not in gone]   # a file that was asked for stood outside output/ after the revision, so it was not handed in (aside.py)
        if gone and len(K) > 2: z['aside'].update({k: [round(mean(f(r['versions']['O']) for r in K), 3), round(mean(f(r['versions'][real(r, last)]) for r in K), 3)] for k, f in MEAS.items()}); print(f"  in {len(gone)} pieces ({100 * len(gone) / len(L):.1f}%) the AI put a file that was asked for outside output/, and the graders found it missing: {sorted(gone)[:40]}; without them: " + '; '.join(f"{LAB[k]} {x[0]:.2f} then {x[1]:.2f}" for k, x in z['aside'].items() if k in ('free', 'matter', 'left')))
        T = [trace(r, real(r, last)) for r in L]; z['trace'] = {k: round(mean(x[k] for x in T), 3) for k in T[0]}; print('  mistakes that matter, per piece:', z['trace'], '; put right for each new one', round(sum(x['gone'] for x in T) / max(.5, sum(x['new'] for x in T)), 1), 'strict', round(sum(x['gone_strict'] for x in T) / max(.5, sum(x['new_strict'] for x in T)), 1), '; share of those found in the last version that are new', round(sum(x['found_new'] for x in T) / max(.5, sum(x['found'] for x in T)), 3))
        k_ = L[0]['made'].get('settings', {}).get('middle') or 0; Q = [r for r in L if k_ and coin('middle', r['level'], r['id']) % k_ == 0]   # the versions before the last, on the pieces where they were graded too, picked by chance
        for v in [v for v in L[0]['versions'] if v not in ('O', last)] if len(Q) > 2 else []:
            g = lambda r, x: r['versions'][real(r, x)]; m = z.setdefault('middle', {})[v] = {k: dict(first=round(mean(f(g(r, 'O')) for r in Q), 3), middle=round(mean(f(g(r, v)) for r in Q), 3), last=round(mean(f(g(r, last)) for r in Q), 3), last_minus_middle=[round(mean(f(g(r, last)) - f(g(r, v)) for r in Q), 3), *ci([f(g(r, last)) - f(g(r, v)) for r in Q])]) for k, f in MEAS.items()}
            print(f"  {v} on {len(Q)} pieces: " + '; '.join(f"{LAB[k]} {x['first']:.2f}, {x['middle']:.2f}, {x['last']:.2f} (last minus {v} {x['last_minus_middle'][0]:+.2f}: {x['last_minus_middle'][1]} to {x['last_minus_middle'][2]})" for k, x in m.items() if k in ('free', 'matter')))
        C = [r for r in L if 'again' in r['versions']['O']]
        if C: z['control'] = {k: [round(mean(f(r['versions']['O']) for r in C), 3), round(mean(f(r['versions']['O']['again']) for r in C), 3), *ci([f(r['versions']['O']['again']) - f(r['versions']['O']) for r in C])] for k, f in MEAS.items()}; print(f"  control, {len(C)} first tries graded again by the same machines: " + '; '.join(f"{LAB[k]} {x[0]:.2f} then {x[1]:.2f} ({x[2]} to {x[3]})" for k, x in z['control'].items()))
    made = [x for r in R for v, x in r['versions'].items() if v != 'O' and x.get('same', v) == v]; ends = [x['run'] for x in made if (x.get('run') or {}).get('ends')]; L = [y for r in R for y in short(r)]; o['messages'] = dict(versions=len(made), more_than_one_end=len(ends), earlier_one_taken=sum('took' in x for x in ends), short=L)
    print(f"\n  messages to the client: {len(made)} new versions; in {len(ends)} the AI ended its turn more than once, and in {sum('took' in x for x in ends)} of them an earlier message was taken. Short ones to look at (task, version, words, words before): {[x[:4] for x in L[:40]]}")
    wrong = [(r['id'], v, w, q) for r in R for v, x in r['versions'].items() for w, q in [('AI', (x.get('run') or {}).get('secs'))] + [(k, y.get('secs')) for k, y in (x.get('reviews') or {}).items() if isinstance(y, dict)] if q is not None and not 0 < q < 1e5]; o['impossible_times'] = wrong   # a machine's clock jumped during the call (memory: machine-clock.md): the minutes in s/<id>.tar are then wrong too
    if wrong: print('  IMPOSSIBLE TIMES, a clock jumped (task, version, who, seconds):', wrong[:40])
if B.json: pathlib.Path(B.json).write_text(json.dumps(OUT, indent=1))
