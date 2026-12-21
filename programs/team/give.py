"""Gives a machine a number of agents in one stage, by hand. Meant for L2, the machine for long computations (long.py), which the program that shares out the agents does not know.
usage: give.py <machine> <stage> <agents> [--fixed] [--base /mnt/shared/factory]     --fixed: pools_all.py leaves this number as it is (only needed for the machines m2 to m13). 'free' instead of a number takes "fixed" away again. Takes a minute and a half, because it makes sure that the number stays (steady.py)"""
import json, pathlib, sys
from steady import steady
a = [x for x in sys.argv[1:] if x[:2] != '--']; S = pathlib.Path(a.pop() if '--base' in sys.argv else '/mnt/shared/factory'); m, s, n = a; f = S / s / 'plan.json'


def change(p):
    if n == 'free': p[m].pop('fixed', None)
    else: p[m]['conc'] = int(n)
    if '--fixed' in sys.argv: p[m]['fixed'] = True
k = steady({f: change}, 0 if '--quick' in sys.argv else 80); p = json.loads(f.read_text()); print(s, m, {k: v for k, v in p[m].items() if k != 'ranges'}, f'(written again {k} times)' if k else '')
