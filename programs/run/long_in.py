"""Put the long attempts (regrade/long, long2, long3 ...: six hours instead of 70 minutes, see notes/design_log.md, Dec 12, 13:10) in the place of the ordinary ones in run3.
For each task whose long attempt is finished and graded: the ordinary result, if there is one, moves to run3/t_redo and s_redo (kept, never shown), and the long one is copied to run3/t and s. Then the ledger of the long attempts is copied to logs/run3/<name>/, where times.py finds the seconds of an earlier go.
Only when the ordinary attempt of the task has ended for good: otherwise its machine would put its own result over the long one later. The program says which tasks are still at work elsewhere and leaves those alone.
usage: long_in.py [--do] [--idle] [--now=11375,7386]    without --do it only says what it would do. --idle: every machine is idle, so nothing is still at work. --now: put these in place although their ordinary attempts are still at work; when one of those ends, its machine puts its own result there, and this program must run once more (watch_slow.py says so)"""
import json, os, pathlib, shutil, sys, time
P = pathlib.Path('/mnt/shared'); R = P / 'run3'; DO = '--do' in sys.argv; IDLE = '--idle' in sys.argv; NOW = [x for a in sys.argv if a.startswith('--now=') for x in a[6:].split(',')]
def same(a, b): return a.stat().st_size == b.stat().st_size and a.read_bytes() == b.read_bytes()
def ended(i):
    """has the ordinary attempt ended? Its result is in run3/t, and the ledgers of the machines hold its last steps (the judges of what is left come last)"""
    for f in (P / 'logs/run3').glob('m*/ledger*.jsonl'):
        if f.parent.name.startswith('m1long'): continue
        for l in f.read_text(errors='replace').splitlines():
            if f':{i}"' in l and '"stage": "left"' in l and '"ok": true' in l: return True
    return False
def outs(i):
    """how often the ordinary attempt ran out of its 70 minutes"""
    return len({x['t'] for f in (P / 'logs/run3').glob('m*/ledger*.jsonl') if not f.parent.name.startswith('m1long') for l in f.read_text(errors='replace').splitlines() if f'"real:{i}"' in l and '"timeout"' in l for x in [json.loads(l)] if x.get('rc') == 'timeout'})
for g in sorted(x.name for x in (P / 'regrade').glob('long*')):
    q = P / 'regrade' / g; early = json.loads((q / 'ahead.json').read_text()) if (q / 'ahead.json').exists() else []  # begun before the five goes of the ordinary attempt were over, to save time (since 2026-12-13, 00:42Z): it counts only if all five run out of time
    if not (q / 't').exists(): continue
    for p in sorted((q / 't').glob('*.tar.zst'), key=lambda p: int(p.name.split('.')[0])):
        i = p.name.split('.')[0]; s = q / 's' / f'{i}.tar'; a, b = R / 't' / p.name, R / 's' / s.name; a2, b2 = R / 't_redo' / p.name, R / 's_redo' / s.name
        if not s.exists(): print(i, 'has no site record yet'); continue
        if a.exists() and same(a, p) and b.exists() and same(b, s): print(i, 'is in place already'); continue
        if int(i) in early and outs(i) < 5: print(i, f'DOES NOT COUNT: its ordinary attempt finished by itself after {outs(i)} goes without a result' if a.exists() and ended(i) else f'WAITS: its ordinary attempt has run out of time {outs(i)} times, not five'); continue
        if not IDLE and i not in NOW and not (a.exists() and ended(i)): print(i, 'WAITS: its ordinary attempt is still at work'); continue
        if a2.exists(): print(i, 'STOP: t_redo holds an older one'); continue
        print(i, 'ordinary result', 'moves to t_redo' if a.exists() else 'none', '| long one', round(p.stat().st_size / 1e6, 1), 'MB', '' if DO else '(only said, not done)')
        if not DO: continue
        for x, y in ((a, a2), (b, b2)):
            if x.exists(): y.parent.mkdir(exist_ok=True); shutil.copyfile(x, y); assert same(x, y); x.unlink()
        for x, y in ((p, a), (s, b)): shutil.copyfile(x, y)
        time.sleep(12); assert same(p, a) and same(s, b), 'the copy is not the same'; print(i, 'is in place')
    l = pathlib.Path('/home/study') / g / 'ledger.jsonl'; d = P / 'logs/run3' / ('m1' + g)
    if l.exists():
        print('ledger of', g, len(l.read_text().splitlines()), 'calls')
        if DO: d.mkdir(parents=True, exist_ok=True); shutil.copyfile(l, d / 'ledger.jsonl')
