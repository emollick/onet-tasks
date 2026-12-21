"""Is a stage complete? Every task of its list must have its three parts (r, s, t), no more and no less. usage: missing.py <stage>
Prints what is missing, what nobody has begun, what is marked but not finished (by machine), and results of tasks that are not on the list."""
import collections, json, os, pathlib, sys
S = pathlib.Path('/mnt/shared/factory') / sys.argv[1]; ids = json.loads((S / 'order.json').read_text()); want = set(ids); G = lambda d, e: {int(x[:-len(e)]) for x in os.listdir(S / d) if x.endswith(e) and x[0].isdigit()} if (S / d).exists() else set()
r, s, t = G('r', '.json'), G('s', '.tar'), G('t', '.tar.zst'); marks = collections.defaultdict(list)
for x in os.listdir(S / 'c'): i, m = x.split('.', 1); marks[int(i)].append(m)
print(f'{sys.argv[1]}: {len(ids)} on the list ({len(want)} different), finished {len(want & t)}, with record {len(want & r)}, with files for the map {len(want & s)}')
print('not begun:', len(want - t - set(marks)), sorted(want - t - set(marks))[:40] if len(want - t - set(marks)) < 400 else '')
at = collections.Counter(m for i in want - t for m in marks.get(i, [])); print('marked, not finished:', sum(1 for i in want - t if i in marks), dict(sorted(at.items())), sorted(i for i in want - t if i in marks)[:40] if len([i for i in want - t if i in marks]) < 60 else '')
for a, b, n in ((t, r, 'finished without a record'), (t, s, 'finished without files for the map'), (r, t, 'record without an archive'), (s, t, 'files for the map without an archive'), (t, want, 'finished, but not on the list')): print(n + ':', len(a - b), sorted(a - b)[:20])
