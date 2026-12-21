"""Bring the site records of finished tasks to this machine: <shared>/s/<id>.tar -> <root>/<e|h>/<id>/. usage: unpack2.py <root>
Then add the answers about time that were asked for after a task was finished (times.py)."""
import json, os, pathlib, shutil, sys, tarfile, io
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import times
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(sys.argv[1])
NONE = json.loads((pathlib.Path(__file__).resolve().parent / 'noresult.json').read_text())  # tasks that stay without a result, also if a last try of theirs was finished
from state import HOLD
for k in 'eh': NONE[k].update(dict.fromkeys(map(str, HOLD[k]), {}))  # the ids of tasks are strings here
def waits(k, sh):
    """tasks whose request wants something said in the reply, or leaves that open, or is not sorted yet (message.py): they come after they were graded again with the reply at hand"""
    f = pathlib.Path('/home/study/msg') / dict(e='ask_everyday.jsonl', h='ask_demanding.jsonl')[k]
    if not f.exists(): return lambda i: False
    no = {str(x['id']) for x in map(json.loads, f.open()) if x['message'] == 'no'}; done = {p.name.split('.')[0] for p in (pathlib.Path(sh) / 's_nomsg').glob('*.tar')}
    return lambda i: i not in no and i not in done


for k, sh in (('e', '/mnt/shared/run2'), ('h', '/mnt/shared/run3')):
    s = pathlib.Path(sh) / 's'; d = ROOT / k; d.mkdir(parents=True, exist_ok=True)
    if not s.exists(): continue
    have = {p.name: (p / '.stamp').read_text() if (p / '.stamp').exists() else '' for p in d.iterdir()}; now = {e.name.split('.')[0]: e for e in os.scandir(s) if e.name.endswith('.tar') and e.name[0] != '.' and e.name.split('.')[0] not in NONE[k]}
    w = waits(k, sh); ask = {i for i in now if w(i)}; later = []
    def get(i):
        """1 if the record is new here. A record that is not sorted yet comes only if it was graded with the AI's message from the start (run2.py with MSG)"""
        e = now[i]; stamp = str(int(e.stat().st_mtime)); q = d / i
        if have.get(i) == stamp and (i not in ask or json.loads((q / 'rec.json').read_text()).get('msg')): return 0
        b = pathlib.Path(e.path).read_bytes()
        with tarfile.open(fileobj=io.BytesIO(b)) as t:
            if i in ask and not json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read()).get('msg'): later.append(i); return 0
            shutil.rmtree(q, ignore_errors=True); q.mkdir(); t.extractall(q, filter='data')
        (q / '.stamp').write_text(stamp); return 1
    with ThreadPoolExecutor(40) as ex: n = sum(ex.map(get, now))
    now = {i: x for i, x in now.items() if i not in set(later)}
    for i in set(have) - set(now): shutil.rmtree(d / i)
    print(k, len(now), 'finished,', n, 'new here,', len(set(have) - set(now)), 'taken back,', len(later), 'wait for the second pass')
times.patch(ROOT)
