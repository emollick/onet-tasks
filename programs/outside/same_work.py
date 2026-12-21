"""Fingerprints of the work itself (request, its files, what was handed in, and the message), so that it can be shown at the end that the outside judges and our graders had the same work before them, although the archives were written again in between with new gradings.
usage: OUTSIDE_HOME=... same_work.py note       writes work_seen.json for the 837 tasks (a task that is there already keeps its first fingerprint)
       OUTSIDE_HOME=... same_work.py compare    the archives as they are now against work_seen.json"""
import hashlib, io, json, pathlib, subprocess, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import outside as O, pieces as P
F = O.HOME / 'work_seen.json'; SET = sys.argv[2] if len(sys.argv) > 2 else 'everyday_msg'


def look(i):
    src = P.Piece(f'{SET}/{i}/real').archive(); r = subprocess.run(['zstd', '-dc', str(src)], capture_output=True)
    if r.returncode: raise RuntimeError(src)
    A, S, note = {}, {}, None
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        for m in t:
            n = m.name.split('/', 1)[-1]
            if not m.isfile() or not n.startswith(('a/assignment/', 'real/sub/')): continue
            b = t.extractfile(m).read()
            if n == 'real/sub/note.md': note = b; continue
            (A if n[0] == 'a' else S)[n] = hashlib.sha1(b).hexdigest()
    h = lambda d: hashlib.sha1(json.dumps(sorted(d.items())).encode()).hexdigest()[:12]
    return dict(request=h(A), work=h(S), files=len(S), message=None if note is None else hashlib.sha1(note).hexdigest()[:12], letters=0 if note is None else len(note.decode('utf-8', 'replace').strip()))


def main():
    ids = [u['task'] for u in json.loads((O.MAIN / 'plans/onejob.json').read_text())['units']]; old = json.loads(F.read_text()) if F.exists() else {}
    with ThreadPoolExecutor(12) as ex: N = dict(zip(map(str, ids), ex.map(look, ids)))
    none = [i for i, x in N.items() if not x['letters']]; print(len(N), 'tasks;', len(none), 'without a message:', none[:20])
    if sys.argv[1] == 'note': N.update(old); F.write_text(json.dumps(N, indent=0)); print('written to', F); return
    for k in ('request', 'work', 'message'): d = [i for i in N if i in old and N[i][k] != old[i][k]]; print(k, 'changed in', len(d), 'tasks', d[:20])


if __name__ == '__main__': main()
