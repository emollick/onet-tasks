"""How many agents the run's own records hold, and whether a model other than the one asked for took part in any of them.
usage: python3 ledger.py DATA [FOLDER ...]   (each FOLDER holds the ledger.jsonl files of one layer, by machine)  -> DATA/ledger.json"""
import collections, json, pathlib, sys
X = pathlib.Path(sys.argv[1]); F = [pathlib.Path(p) for p in sys.argv[2:]] or [pathlib.Path('/mnt/shared/logs') / r for r in ('run2', 'run3')]
done = failed = 0; other = []; steps = collections.Counter(); last = 0; seen = set(); tasks = collections.defaultdict(lambda: collections.defaultdict(set))      # tasks: which of them another model had a part in, also in calls that failed
for d in F:
    for f in sorted(d.rglob('*.jsonl')):
        for l in f.read_text(errors='replace').splitlines():
            try: r = json.loads(l)
            except ValueError: continue
            if l in seen: continue      # a record that was copied twice
            seen.add(l); last = max(last, r['t'])
            if set(r.get('models') or []) - {r.get('model')}: tasks[d.name][str(r.get('tag')).rsplit(':', 1)[-1]].add(str(r.get('tag')).rsplit(':', 1)[0] + ('' if r.get('ok') else ' (failed)'))
            if not r.get('ok'): failed += 1; continue
            done += 1; steps[str(r.get('tag')).split(':')[0]] += 1
            if set(r.get('models') or []) - {r.get('model')}: other.append(r.get('tag'))
R = dict(agents=done, failed=failed, other_model=len(other), which=other, tasks={d: {i: sorted(v) for i, v in sorted(q.items())} for d, q in sorted(tasks.items())}, steps=dict(steps.most_common()), until=last); (X / 'ledger.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R))
