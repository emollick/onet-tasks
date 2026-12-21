"""late.py <stage> close|add [--do]: pieces that are still at work when a level is closed for the map.
close   every piece of the list without a result goes to "wait" in apart.json (and to "open", which says why), then orders.py leaves it out of the list. Its work goes on.
add     every piece of "open" that has a result by now is taken out of both again, then orders.py puts it back into the list.
Without --do it only says what it would do."""
import json, os, subprocess, sys
from pathlib import Path
S = Path('/mnt/shared/factory'); s, how = sys.argv[1:3]; do = '--do' in sys.argv; A = S / 'apart.json'; x = json.loads(A.read_text()); t = {int(y.split('.')[0]) for y in os.listdir(S / s / 't') if y[0].isdigit()}
L = json.loads((S / s / 'order.json').read_text()); wait = set(x.setdefault('wait', {}).get(s, [])); op = set(x.setdefault('open', {}).get(s, []))
if how == 'close': new = [i for i in L if i not in t]; wait |= set(new); op |= set(new); print(s, len(L), 'on the list,', len(L) - len(new), 'with a result; to leave out for now, their work goes on:', sorted(new))
else: new = sorted(op & t); wait -= set(new); op -= set(new); print(s, 'finished since the level was closed:', new, '; still open:', sorted(op))
x['wait'][s] = sorted(wait); x['open'][s] = sorted(op); x.setdefault('why', {})['open'] = "Pieces that were still at work (very long computations) when the level was closed for the map. They are in 'wait' too, so the list and the totals are without them. late.py <stage> add takes them back when they are finished."
if do and new:
    q = A.with_name('.apart.part'); q.write_text(json.dumps(x)); os.replace(q, A); r = subprocess.run([sys.executable, '-B', str(S / 'code/orders.py')], capture_output=True, text=True); print(r.stdout[:1200], r.stderr[-400:])
    L = json.loads((S / s / 'order.json').read_text()); print('list now:', len(L), 'of them without a result:', [i for i in L if i not in t])
elif not do: print('nothing written (--do)')
