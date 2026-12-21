"""Have the graders changed between the main run and the factory? Two looks that need no new grading.
1. The control pieces (one first try in 35, chosen before the start, graded again by the factory's graders beside the revised work): first grading against the new one.
2. Pieces by the hour of their first grading: does the factory's gain depend on it?
usage: drift.py <stage> [--base /mnt/shared/factory] [--cut 2026-12-12T22:00] [--json out.json]. Before a stage is complete its numbers are only for looking at."""
import argparse, calendar, json, pathlib, statistics as st, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from aside import real
ap = argparse.ArgumentParser(); ap.add_argument('stage'); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--cut', default='2026-12-12T22:00'); ap.add_argument('--json'); B = ap.parse_args(); S = pathlib.Path(B.base); rng = np.random.default_rng(20261213); OUT = {}
def ci(x): x = np.asarray(x, float); return [round(float(q), 2) for q in np.quantile(x[rng.integers(0, len(x), (4000, len(x)))].mean(1), (.025, .975))] if len(x) > 2 else [None, None]
with ThreadPoolExecutor(12) as ex: R = list(ex.map(lambda f: json.loads(f.read_text()), sorted((S / B.stage / 'r').glob('*.json'))))
cut = calendar.timegm(time.strptime(B.cut, '%Y-%m-%dT%H:%M')); LAST = list(R[0]['versions'])[-1]; whole = len(json.loads((S / B.stage / 'order.json').read_text())); print(f"# {B.stage}: {len(R)} of {whole} pieces" + ('' if len(R) >= whole else '   NOT COMPLETE, do not pass on'))
M = dict(free=('no human effort, by the rule, %', lambda g: 100. * g['free']), matter=('mistakes that matter', lambda g: g['matter']), left=('minutes left, by the rule', lambda g: g['left']), word=("nothing left by the judges' word alone, %", lambda g: 100. * (g['nothing'] * 2 > 3)), judged=("minutes by the judges' word alone", lambda g: g['judged']), slips=('harmless slips', lambda g: g['slips']), hours=('hours from scratch', lambda g: g['hours']))
def show(name, A, Z):
    OUT[name] = dict(n=len(A)); print(f'  {name}: {len(A)} pieces')
    if not A: return
    for k, (n, f) in M.items():
        try: x, y = [f(g) for g in A], [f(g) for g in Z]
        except KeyError: continue
        d = [q - p for p, q in zip(x, y)]; OUT[name][k] = dict(first=st.fmean(x), then=st.fmean(y), diff=st.fmean(d), ci=ci(d)); print(f"    {n}: {st.fmean(x):.2f} then {st.fmean(y):.2f} ({st.fmean(d):+.2f}, {OUT[name][k]['ci'][0]} to {OUT[name][k]['ci'][1]})")
C = [r for r in R if 'again' in r['versions']['O']]; show('control, the same first try graded again', [r['versions']['O'] for r in C], [r['versions']['O']['again'] for r in C])
for n, G in (('first grading before ' + B.cut, [r for r in R if r['first']['t'] < cut]), ('first grading after ' + B.cut, [r for r in R if r['first']['t'] >= cut])): show(n + ', first try and last version', [r['versions']['O'] for r in G], [r['versions'][real(r, LAST)] for r in G])
if B.json: pathlib.Path(B.json).write_text(json.dumps(OUT, indent=1))
