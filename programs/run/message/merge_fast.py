"""The merge of regrade.py with several copies at a time (one at a time takes 40 minutes for 4,862 tasks). The same steps, the same order within a task: the first grading is kept in <from>/s_nomsg and t_nomsg, then the second one takes its place. Before anything is moved, every pair is compared: the assignment, the AI's work and its message must be the same in both records.
usage: merge_fast.py <results folder> <from> [--do]     without --do it only compares"""
import io, json, os, pathlib, shutil, sys, tarfile, time
from concurrent.futures import ThreadPoolExecutor
NEW, OLD = map(pathlib.Path, sys.argv[1:3]); DO = '--do' in sys.argv; SAME = ('title', 'brief', 'note', 'secs', 'out', 'cost', 'tries', 'files', 'inputs', 'answers', 'deliv', 'models')
def rec(p):
    with tarfile.open(fileobj=io.BytesIO(p.read_bytes())) as t: return json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
def plain(x): return [{k: v for k, v in y.items() if k not in ('pages', 'err')} if isinstance(y, dict) else y for y in x] if isinstance(x, list) else x  # the pictures of the pages are made anew, a few pixels wider or narrower
def look(f):
    i = f.name.split('.')[0]; s = NEW / 's' / f'{i}.tar'
    if i.startswith('.') or not s.exists(): return i, 'no site record'
    if (OLD / 't_nomsg' / f.name).exists(): return i, 'there'
    a, b = rec(OLD / 's' / s.name), rec(s); d = [k for k in SAME if plain(a.get(k)) != plain(b.get(k))]
    if a.get('msg') == 1: d.append('the one in place has the message already')
    if b.get('msg') != 1: d.append('the new one is without the message')
    if len(b.get('votes') or []) != 3 or len(b.get('time') or []) != 3: d.append('votes are missing')
    if set(b.get('models') or []) - {'claude-opus-5-6'}: d.append('another model')
    return i, d
def put(f):
    i = f.name.split('.')[0]; s = NEW / 's' / f'{i}.tar'
    for kind, x in (('s', s), ('t', f)):
        keep = OLD / f'{kind}_nomsg' / x.name; tmp = keep.with_name(f'.{x.name}.part'); shutil.copyfile(OLD / kind / x.name, tmp); os.replace(tmp, keep)
        tmp = OLD / kind / f'.{x.name}.part'; shutil.copyfile(x, tmp); os.replace(tmp, OLD / kind / x.name)
    return i
t0 = time.time(); L = sorted((NEW / 't').glob('*.tar.zst'))
with ThreadPoolExecutor(8) as ex: R = dict(ex.map(look, L))
there = [i for i, d in R.items() if d == 'there']; bad = {i: d for i, d in R.items() if d and d != 'there'}; good = [i for i, d in R.items() if d == []]
print(len(L), 'second gradings;', len(there), 'in place already;', len(good), 'fit;', len(bad), 'do not:', dict(list(bad.items())[:12]), round(time.time() - t0), 's', flush=True)
if (n := next((int(x[7:]) for x in sys.argv if x.startswith('--deep=')), 0)):  # the files themselves, in a random sample: the assignment and what the AI handed in must be the same, byte for byte
    import hashlib, random, subprocess
    def inside(p, i):
        raw = subprocess.run(['zstd', '-dcq', str(p)], capture_output=True, check=True).stdout; o = {}
        with tarfile.open(fileobj=io.BytesIO(raw)) as t:
            for m in t.getmembers():
                q = m.name.lstrip('./')
                if m.isfile() and (q.startswith(f'{i}/a/') and not q.startswith(f'{i}/a/hours') or q.startswith(f'{i}/real/sub/')): o[q] = hashlib.sha1(t.extractfile(m).read()).hexdigest()
        return o
    def deep(i): a, b = [inside(d / 't' / f'{i}.tar.zst', i) for d in (OLD, NEW)]; return i, len(a), sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    with ThreadPoolExecutor(3) as ex: D = list(ex.map(deep, random.Random(7).sample(good, min(n, len(good)))))
    print('compared byte by byte:', len(D), 'tasks,', sum(x[1] for x in D), 'files; different:', [(i, d[:4]) for i, _, d in D if d][:8] or 'none', flush=True)
if DO and good:
    for k in ('t_nomsg', 's_nomsg'): (OLD / k).mkdir(exist_ok=True)
    g = set(good); t0 = time.time(); n = 0
    with ThreadPoolExecutor(8) as ex:
        for i in ex.map(put, [f for f in L if f.name.split('.')[0] in g]):
            n += 1
            if n % 500 == 0: print(n, 'put in place', round(time.time() - t0), 's', flush=True)
    print(n, 'tasks put in place', round(time.time() - t0), 's')
