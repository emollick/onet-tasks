"""Which finished tasks have a step that another model answered? (The program that runs the agents lets another model answer when the model asked for declines.) guard.py sees that only for the work itself.
Reads the run's ledgers and prints what it finds; a task whose assignment or grades are another model's has to be left out by hand (no_result.json), unless it was done again. usage: others.py <working folder>"""
import collections, glob, json, os, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
W = pathlib.Path(sys.argv[1]); LOGS = '/mnt/shared/logs'; GROUP = dict(run2='e', run3='h', rep_again='a', rep_new='n'); last = {}; redo = collections.defaultdict(list); n = 0
for f in glob.glob(f'{LOGS}/*/*/ledger*.jsonl'):
    run, machine = f[len(LOGS) + 1:].split('/')[:2]; g = 'redo' if 'redo' in machine else GROUP.get(run)
    if not g: continue
    for l in open(f, errors='replace'):
        if not l.endswith('\n'): continue
        try: x = json.loads(l)
        except ValueError: continue
        n += 1; t = (x.get('tag') or '').split(':')
        if not x.get('ok') or not t[-1].isdigit(): continue
        k = (g, t[-1], ':'.join(t[:-1])); T = x.get('t') or 0; bad = [m for m in x.get('models') or [] if m != N.SECRET] if x.get('model') in (None, N.SECRET) else []
        if g == 'redo': redo[t[-1]].append((T, bad)); continue
        if T >= last.get(k, (0,))[0]: last[k] = (T, bad)
out = collections.defaultdict(dict)
for (g, i, step), (T, bad) in last.items():
    if bad: out[g + i][step] = (T, bad)
said = 0
for k, v in sorted(out.items()):
    a = W / 'src' / N.DIR[k[0]] / f'{k[1:]}.tar.zst'; made = a.stat().st_mtime if a.exists() else None; T = max(x[0] for x in v.values()); again = [r for r in redo.get(k[1:], []) if r[0] > T and not r[1]]
    v_ = W / 'x' / N.DIR[k[0]] / k[1:] / 'version.json'; v_ = json.loads(v_.read_text()) if v_.exists() else {}
    if 'redo' in v_.get('machine', '') and v_.get('t', 0) > T: again = again or [v_['t']]   # done again on the main machine, whose ledger is not among the shared logs (21168: by our model alone, says notes/design_log.md)
    here = (W / 'x' / N.DIR[k[0]] / k[1:]).exists(); state = 'not in the repository' if not here else 'done again since' if again and made and made > T else 'IN THE REPOSITORY'
    said += state == 'IN THE REPOSITORY'; print(f'{k}: {", ".join(sorted(v))} by {", ".join(sorted({m for x in v.values() for m in x[1]}))} ({time.strftime("%d %H:%M", time.gmtime(T))}): {state}')
print(n, 'calls read;', len(out), 'tasks with a step by another model,', said, 'of them in the repository')
