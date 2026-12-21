"""What the AI changed in its files after the reviews, for every finished piece of the factory: the first try beside the last version (whatchanged.py), from the archives.
usage: changed_run.py <folder of the factory, with <level>/r and <level>/t> [workers] [minutes to go on, 0: once through]
Writes /mnt/shared/changed/<e or h>/<id>.json: {"to": name of the last version, "t": date of the archive, "f": ..., "v": 1}. Pieces that stayed as they were get none. Run it again at any time: it does what is missing, and again what is newer.
Meant to run in the background with nice, beside the factory."""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
F = pathlib.Path(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 2; MIN = float(sys.argv[3]) if len(sys.argv) > 3 else 0; OUT = pathlib.Path(os.environ.get('CHANGED_OUT') or '/mnt/shared/changed'); W = pathlib.Path(__file__).resolve().parent; TMP = pathlib.Path(os.environ.get('CHANGED_TMP') or '/home/study/changed'); TMP.mkdir(exist_ok=True); seen = {}


def last(r):
    was = 'O'
    for v in ('F1', 'F2', 'F3'):
        g = r['versions'].get(v)
        if not g or g.get('same', v) != v: break
        was = v
    return was
def one(k, lv, i):
    try: return compare(k, lv, i)
    except OSError as e: print('!!', k, i, 'shared folder:', e, flush=True); return None  # the shared folder did not answer: again in the next round
def compare(k, lv, i):
    a = F / lv / 't' / f'{i}.tar.zst'; o = OUT / k / f'{i}.json'; m = round(a.stat().st_mtime)
    try: r = json.loads((F / lv / 'r' / f'{i}.json').read_text())
    except (FileNotFoundError, json.JSONDecodeError): return None
    v = last(r); old = json.loads(o.read_text()) if o.exists() else {}
    if v == 'O': o.unlink(missing_ok=True); return 'same'
    if old.get('to') == v and old.get('t') == m: return 'there'
    d = pathlib.Path(tempfile.mkdtemp(dir=TMP))
    try:
        subprocess.run(f'tar -I zstd -xf {a} -C {d} {i}/O/sub {i}/{v}/sub', shell=True, check=True, capture_output=True, timeout=300); t = time.time()
        p = subprocess.run([sys.executable, str(W / 'whatchanged.py'), str(d / str(i) / 'O/sub'), str(d / str(i) / v / 'sub'), str(d / 'o.json')], capture_output=True, text=True, timeout=900)
        if not (d / 'o.json').exists(): print('!!', k, i, p.stderr.strip()[-300:], flush=True); return 'failed'
        w = json.loads((d / 'o.json').read_text()); q = o.with_name('.' + o.name); q.write_text(json.dumps(dict(to=v, t=m, **w), ensure_ascii=False, separators=(',', ':'))); os.replace(q, o)
        if p.stderr.strip() or time.time() - t > 120: print('??', k, i, round(time.time() - t), 's', p.stderr.strip()[-200:], flush=True)
        return 'done'
    except Exception as e: print('!!', k, i, repr(e)[:300], flush=True); return 'failed'
    finally: shutil.rmtree(d, ignore_errors=True)
def round_():
    todo = []
    for k, lv in (('h', 'demanding'), ('e', 'everyday')):
        (OUT / k).mkdir(parents=True, exist_ok=True); t = F / lv / 't'
        for x in (os.scandir(t) if t.exists() else ()):
            if x.name.endswith('.tar.zst') and x.name[:-8].isdigit() and seen.get((k, x.name)) != (m := round(x.stat().st_mtime)): todo.append((k, lv, int(x.name[:-8]), x.name, m))
    with ThreadPoolExecutor(N) as ex: R = list(ex.map(lambda q: one(*q[:3]), todo))
    for q, r in zip(todo, R):
        if r and r != 'failed' or seen.get(('!', *q[:3])): seen[(q[0], q[3])] = q[4]
        elif r: seen[('!', *q[:3])] = 1  # once more, then no more
    if todo: print(time.strftime('%H:%M:%S', time.gmtime()), len(todo), {r: R.count(r) for r in dict.fromkeys(R)}, flush=True)


end = time.time() + MIN * 60
while True:
    try: round_()
    except OSError as e: print('!! shared folder:', e, flush=True)
    if time.time() >= end: break
    time.sleep(60)
