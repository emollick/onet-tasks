"""Is a level of the factory complete, and is everything there that the second layer needs? usage: team_ready.py h|e [how many may be missing, default 0]
Prints what is missing. Ends with 0 only if every task on the map has a finished piece of the run on all tasks, each piece that was revised has its comparison of the files, and no machine is at work on the level."""
import json, os, pathlib, sys, time
K = sys.argv[1]; MAY = int(sys.argv[2]) if len(sys.argv) > 2 else 0; LV = dict(h='demanding', e='everyday')[K]; F = pathlib.Path('/mnt/shared/factory') / LV; C = pathlib.Path('/mnt/shared/changed') / K
R = json.load(open('/home/study/v/data/results.json'))[K]; have = {n[:-5] for n in os.listdir(F / 'r') if n[0].isdigit() and n.endswith('.json')}; tars = {n.split('.')[0] for n in os.listdir(F / 't') if n[0].isdigit() and n.endswith('.tar.zst')}; failed = {n.split('.')[0] for n in os.listdir(F / 'failed')} if (F / 'failed').exists() else set()
try: no = set(json.loads((F.parent / 'noteam.json').read_text()).get(K, {})) - have  # no result for good: a safety filter stopped one of the AIs on every try
except FileNotFoundError: no = set()
try: AP = json.loads((F.parent / 'apart.json').read_text()); have -= {str(i) for i in AP.get('open', {}).get(LV, [])}; late = {str(i) for i in AP.get('wait', {}).get(LV, [])} - have - no  # the level was closed without them, the map says that the team is still at work on them
except FileNotFoundError: late = set()
lack = sorted(set(R) - have - no - late, key=int); odd = sorted(have - set(R), key=int); nt = sorted((have & set(R)) - tars, key=int); work = {}
for f in (F / 'status').glob('m*.json'):
    try: x = json.loads(f.read_text())
    except (OSError, ValueError): continue
    if time.time() - x['t'] < 720 and (x.get('active') or x.get('left') or x.get('queued')): work[f.stem] = [x.get('active'), x.get('left'), x.get('queued')]
print(f'{LV}: {len(R)} on the map, {len(have & set(R))} finished, {len(no)} without a result for good (noteam.json), still at work on {sorted(late, key=int)} (apart.json), {len(lack)} missing {lack[:12]}, given up {sorted(failed)[:12]}, finished but not on the map {odd[:8]}, without an archive {nt[:8]}; at work: {work or "nobody"}')
if len(lack) > MAY or nt or (work and not late): sys.exit(1)  # with a closed level, those still at work are the ones the map names
from concurrent.futures import ThreadPoolExecutor
def one(i):
    r = json.loads((F / 'r' / f'{i}.json').read_text()); was = 'O'
    for v in ('F1', 'F2', 'F3'):
        g = r['versions'].get(v)
        if not g or g.get('same', v) != v: break
        was = v
    if was == 'O': return None
    try: c = json.loads((C / f'{i}.json').read_text())
    except (OSError, ValueError): return i
    return None if c.get('to') == was and c.get('t') == round((F / 't' / f'{i}.tar.zst').stat().st_mtime) else i
with ThreadPoolExecutor(24) as ex: wait = [i for i in ex.map(one, sorted(have & set(R), key=int)) if i]
print(f'comparison of the files missing or old for {len(wait)} pieces {wait[:12]}'); sys.exit(1 if wait else 0)
