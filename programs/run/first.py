"""The first grading of a task that was graded again with the AI's message at hand (regrade.py keeps it in run2 and run3, s_nomsg). What was measured without the message has to be compared with it:
the hurried and the spoiled versions (about2.py), the paper's repeats (twice.py), the judges from other companies (second2.py)."""
import io, json, os, pathlib, tarfile, time
from concurrent.futures import ThreadPoolExecutor
import times
RUN = dict(e='run2', h='run3'); P = pathlib.Path('/mnt/shared'); KEEP = pathlib.Path('/home/study/rec_first')
def asked(k, i, r):
    """tasks finished before 2026-12-11 03:35Z were asked about time afterwards (times.py, patch): those answers belong to the first grading too"""
    get = lambda n: json.loads(f.read_text())['votes'] if (f := P / 'time' / k / f'{i}.{n}.json').exists() else None
    if not r.get('person') and (v := get('hours')): r['person'] = [[x['hours'], x['why']] for x in v]
    if r.get('person'):
        for f in (P / 'time' / ('redo' if k == 'e' else 'redo_h')).glob(f'{i}.*.json'): x = json.loads(f.read_text()); r['person'][int(f.name.split('.')[1])] = [x['hours'], x['why']]
    if not r.get('time') and (v := get('real')): r['time'] = [times.slim(x) for x in v]
    for n, t in (r.get('twins') or {}).items():
        if 'time' not in t and (v := get(n)): t['time'] = [times.slim(x) for x in v]
    return r
def mended(k, i, r): times.mend(k, i, r); return r  # the minutes to put confirmed mistakes right, where nothing else was left to do (judge5.py). They come later than the copy here
def one(k, i):
    """-> the record of the first grading, or None if the task was graded only once"""
    src = P / RUN[k] / 's_nomsg' / f'{i}.tar'; c = KEEP / k / f'{i}.json'
    for n in range(4):
        try:
            s = src.stat()
            if c.exists() and c.stat().st_mtime == s.st_mtime: return mended(k, i, json.loads(c.read_text()))
            with tarfile.open(fileobj=io.BytesIO(src.read_bytes())) as t: r = asked(k, i, json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read()))
            c.parent.mkdir(parents=True, exist_ok=True); c.write_text(json.dumps(r, ensure_ascii=False)); os.utime(c, (s.st_mtime, s.st_mtime)); return mended(k, i, r)
        except FileNotFoundError: return None
        except (OSError, tarfile.TarError, ValueError, StopIteration):
            if n == 3: raise
            time.sleep(2)
def many(k, ids):
    with ThreadPoolExecutor(12) as ex: return dict(zip(ids, ex.map(lambda i: one(k, i), ids)))
def without(k, R):
    """the records R of one level, each as it was graded without the message where there is such a grading"""
    F = many(k, [r['id'] for r in R if r.get('msg')]); return [F.get(r['id']) or r for r in R]
ASKED = {k: {int(i) for i in json.loads((P / 'regrade' / n / 'why.json').read_text())} for k, n in (('e', 'everyday'), ('h', 'demanding')) if (P / 'regrade' / n / 'why.json').exists()}  # tasks whose request wants something said in the reply, or leaves that open
def files(k, R):
    """the records R as they counted on the map until every task was graded with the message: from the files alone, and with the message only where the request wants something said in it, or leaves that open"""
    F = many(k, [r['id'] for r in R if r.get('msg') and r['id'] not in ASKED[k]]); return [F.get(r['id']) or r for r in R]
