"""Pauses the factory, or lets it go on, without touching the main run. usage: hold.py on|off|show [--stage demanding] [--base /mnt/shared/factory]
on    no new agents for the factory: every machine gets "conc": 0 and "fixed": true in the plan.json of each stage, which pools.py and pools_all.py leave as it is. Agents at work finish what they do (an hour at most), and nothing is lost
off   takes "fixed" away again. The program that shares out the agents then gives the factory what is free, within a minute. The number of L2 has to be set again with give.py
show  how it stands
on and off take effect at once and then stay for a minute and a half to make sure that no other program puts the old numbers back (steady.py)."""
import argparse, json, pathlib
from steady import steady
ap = argparse.ArgumentParser(); ap.add_argument('do', choices=['on', 'off', 'show']); ap.add_argument('--stage', default=''); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--quick', action='store_true'); A = ap.parse_args(); S = pathlib.Path(A.base)
F = [S / s / 'plan.json' for s in ([A.stage] if A.stage else [x for l in (S / 'stages.txt').read_text().splitlines() if l[:1] != '#' for x in l.split()])]


def on(p):
    for m in p.values(): m.update(conc=0, fixed=True)


def off(p):
    for m in p.values(): m.pop('fixed', None)
if A.do != 'show': k = steady({f: on if A.do == 'on' else off for f in F}, 0 if A.quick else 80); print(f'written again {k} times' if k else 'written once, and it stayed')
for f in F: p = json.loads(f.read_text()); print(f"{f.parent.name}: {sum(m['conc'] for m in p.values())} agents given to {len(p)} machines, " + ('held' if all(m.get('fixed') for m in p.values()) else 'held in part' if any(m.get('fixed') for m in p.values()) else 'not held'))
