"""How far the factory is. usage: progress.py [--base /mnt/shared/factory] [--free m7]
For every stage: finished, begun, failed, how many in the last hour and the last three, how much agent time a piece takes and when it will be ready with the agents it has now. --free m7: deletes the marks of machine m7 for pieces that it began and nobody finished, so that the others take them. Only for a machine that is gone for good."""
import argparse, collections, json, os, pathlib, time
ap = argparse.ArgumentParser(); ap.add_argument('--base', default='/mnt/shared/factory'); ap.add_argument('--free', default=''); B = ap.parse_args(); S = pathlib.Path(B.base); now = time.time(); hm = lambda t: time.strftime('%a %H:%MZ', time.gmtime(t)); later = now
def load(f):
    try: return json.loads(pathlib.Path(f).read_text())
    except (OSError, ValueError): return None
for s in [x for l in (S / 'stages.txt').read_text().splitlines() if l[:1] != '#' for x in l.split()]:
    d = S / s; order = load(d / 'order.json') or []; ids = set(order); done = {}; part = collections.defaultdict(lambda: [0, 0])
    with os.scandir(d / 't') if (d / 't').exists() else open(os.devnull) as q:
        for e in q:
            if hasattr(e, 'name') and e.name[0] != '.' and e.name.split('.')[0].isdigit() and int(e.name.split('.')[0]) in ids: done[int(e.name.split('.')[0])] = e.stat().st_mtime
    marks = collections.defaultdict(set)
    for x in os.listdir(d / 'c') if (d / 'c').exists() else []:
        if x.split('.')[0].isdigit(): marks[int(x.split('.')[0])].add(x.split('.', 1)[1])
    if B.free:
        L = [i for i, m in marks.items() if B.free in m and i not in done]; [(d / 'c' / f'{i}.{B.free}').unlink() for i in L]; print(s, 'marks of', B.free, 'deleted for', len(L), 'unfinished pieces', sorted(L)[:20])
    failed = {}
    for f in (d / 'failed').glob('*.jsonl') if (d / 'failed').exists() else []:
        for l in f.read_text().splitlines(): x = json.loads(l); failed[x['id']] = (f.stem, x['why'])
    failed = {i: w for i, w in failed.items() if i not in done}; st = {f.stem: x for f in (d / 'status').glob('*.json') if (x := load(f))} if (d / 'status').exists() else {}; live = {m: x for m, x in st.items() if now - x['t'] < 300}; act = sum(x['active'] for x in live.values())
    used = sum(b['secs'] for x in st.values() for b in x.get('stages', {}).values()); each = used / len(done) if len(done) > 20 else None; left = len(ids) - len(done) - len(failed); h1, h3 = (sum(t > now - 3600 * h for t in done.values()) for h in (1, 3))
    print(f"\n{s}: {len(done)} of {len(ids)} finished, {sum(i not in done and i not in failed for i in marks if i in ids)} at work, {len(failed)} given up; {h1} in the last hour, {h3} in the last three; {act} agents on {len(live)} machines")
    if each and left > 0:
        eta = later + left * each / max(act, 1) if act else None; print(f"  {each / 60:.0f} agent-minutes a piece so far (pieces at work included)" + (f"; at {act} agents ready about {hm(now + left * each / act)}" if act else '') + (f"; at the pace of the last hour about {hm(now + left / h1 * 3600)}" if h1 else ''))
    quiet = [m for m, x in st.items() if now - x['t'] >= 300]; print('  machines that have said nothing for five minutes:', quiet) if quiet else None
    for i, (m, w) in list(failed.items())[:12]: print('  given up', i, m, w[:200].replace('\n', ' '))
