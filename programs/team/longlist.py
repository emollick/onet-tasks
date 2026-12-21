"""Keeps apart.json: which tasks of the factory are done with more time, and which wait. usage: longlist.py [--do] [--base /mnt/shared/factory]
long   tasks in which an attempt of the main run ran out of its 70 minutes at least once (the run's ledgers), those whose long attempt counts in the run (regrade/long*), and pieces that ran out of time in the factory (failed/*.jsonl, OUT OF TIME). A sign that says nothing about grades. They go to the machine L2 (long.py): the AI that revises has six hours at a stretch, reviewers and graders three, and there is no limit on processor time. The run gave its own long attempts the same.
wait   tasks left out for now, and lost, first tries whose message to the client was lost in the run (results.py counts them apart): both are kept as they stand in the file
With --do the list is written, and the marks of pieces that ran out of time on their machine are deleted, so that L2 takes them. Run orders.py after it."""
import argparse, collections, json, os, pathlib
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--do', action='store_true'); B = ap.parse_args(); F = pathlib.Path('/mnt/shared'); S = pathlib.Path(B.base); f = S / 'apart.json'; old = json.loads(f.read_text()) if f.exists() else {}; new = {**old, 'wait': old.get('wait', {}), 'long': {}, 'why': old.get('why', {})}
for lv, run in (('demanding', 'run3'), ('everyday', 'run2')):
    n = collections.Counter()
    for p in [*(F / 'logs' / run).glob('*/ledger*.jsonl'), *([F / 'logs/m4-ledger-2026-12-10.jsonl', *(F / 'logs').glob('run1-*.jsonl')] if lv == 'demanding' else [])]:
        for l in p.read_text(errors='replace').splitlines():
            try: r = json.loads(l)
            except ValueError: continue
            if r.get('rc') == 'timeout' and (r.get('stage') == 'attempt' or str(r.get('tag')).startswith('real:')) and r.get('task'): n[r['task']] += 1
    far = {int(p.name.split('.')[0]) for g in ('long', 'long2', 'long3') if lv == 'demanding' and (F / 'regrade' / g / 't').exists() for p in (F / 'regrade' / g / 't').glob('*.tar.zst') if p.name[0].isdigit()}; late = {}
    for p in (S / lv / 'failed').glob('*.jsonl') if (S / lv / 'failed').exists() else []:
        for l in p.read_text().splitlines():
            r = json.loads(l)
            if 'OUT OF TIME' in r['why'] and p.stem != 'L2' and not (S / lv / 't' / f"{r['id']}.tar.zst").exists(): late[r['id']] = p.stem
    L = sorted(set(n) | far | set(late)); new['long'][lv] = L; print(lv, len(L), 'with long computations:', {i: n[i] for i in L}, '; long attempt in the run:', sorted(far), '; out of time in the factory:', late, '; new since the last list:', sorted(set(L) - set(old.get('long', {}).get(lv, []))), '; gone:', sorted(set(old.get('long', {}).get(lv, [])) - set(L)))
    if B.do:
        for i, m in late.items(): (S / lv / 'c' / f'{i}.{m}').unlink(missing_ok=True)
if B.do: t = f.with_name('.apart.part'); t.write_text(json.dumps(new)); os.replace(t, f); print('written')
