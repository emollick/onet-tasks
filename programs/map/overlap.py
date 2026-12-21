"""How much of what one inspector finds does the other one find too? For the first try and for the last graded version of every piece that the team of AIs has done, from the archives.
Two inspectors look at a piece apart from each other, and the checker rules on every entry of both lists and writes one list without doubles. So: found by both = confirmed on the first list + confirmed on the second - the checker's list.
The checker may also add a mistake that neither inspector had (judge3.py), about 0.2 a piece. Each of those takes one away from "found by both", so that number is never taken as less than zero in a piece. What remains of this makes the share a little too low: the paper's thread had an agent match the entries one by one for 1,405 demanding pieces, and found 54% in the first tries and 34% in the last versions where this count has 50% and 31%.
If the two meet less often in the last version than in the first, what is left is harder to see, and more of it is missed: then the number of mistakes found falls more than the number of mistakes.
usage: overlap.py e|h [readers]     goes on where it stopped (/home/study/overlap_<k>.json), then writes the sums into /home/study/overlap.json for about2.py"""
import json, os, pathlib, subprocess, sys, tarfile
from concurrent.futures import ThreadPoolExecutor, as_completed
k, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3; D = pathlib.Path('/mnt/shared/factory') / dict(e='everyday', h='demanding')[k] / 't'; C = pathlib.Path(f'/home/study/overlap_{k}.json'); ALL = pathlib.Path('/home/study/overlap.json')
have = json.loads(C.read_text()) if C.exists() else {}; now = {e.name.split('.')[0]: int(e.stat().st_mtime) for e in os.scandir(D) if e.name.endswith('.tar.zst') and e.name[0].isdigit()}
def read(i):
    """[time of the archive, {version: [confirmed on list 1, confirmed on list 2, the checker's list]}]"""
    got = {}; p = subprocess.Popen(['zstd', '-dc', str(D / f'{i}.tar.zst')], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        with tarfile.open(fileobj=p.stdout, mode='r|') as t:
            for m in t:
                q = m.name.split('/')
                if len(q) == 4 and q[2] == 'g3' and q[3] in ('i1.json', 'i2.json', 'c.json'): got.setdefault(q[1], {})[q[3][:-5]] = json.load(t.extractfile(m))
    finally: p.stdout.close(); p.wait()
    out = {}
    for v, g in got.items():
        if len(g) < 3: continue
        a, b = len(g['i1'].get('mistakes') or []), len(g['i2'].get('mistakes') or []); R = {x['n']: bool(x['real']) for x in g['c'].get('rulings') or []}
        if sorted(R) != list(range(1, a + b + 1)): out[v] = None; continue  # the checker did not rule on every entry
        out[v] = [sum(R[j] for j in range(1, a + 1)), sum(R[j] for j in range(a + 1, a + b + 1)), len(g['c'].get('mistakes') or [])]
    return [now[i], out]
todo = [i for i in now if have.get(i, [0])[0] != now[i]]; print(f'{len(now)} archives, {len(todo)} to read', flush=True)
with ThreadPoolExecutor(n) as X:
    F = {X.submit(read, i): i for i in todo}
    for c, f in enumerate(as_completed(F), 1):
        try: have[F[f]] = f.result()
        except Exception as e: print('not read', F[f], repr(e)[:100], flush=True)
        if c % 500 == 0: C.write_text(json.dumps(have)); print(c, flush=True)
C.write_text(json.dumps(have)); S = dict(n=0, odd=0, first=[0, 0, 0, 0], last=[0, 0, 0, 0])  # on list 1, on list 2, the checker's list, found by both
for i, (_, g) in have.items():
    if i not in now: continue
    L = [v for v in ('F1', 'F2', 'F3') if v in g]
    if 'O' not in g or not L: continue  # no reviewer found anything to change: there is no second grading
    if g['O'] is None or g[L[-1]] is None: S['odd'] += 1; continue
    S['n'] += 1
    for q, v in (('first', 'O'), ('last', L[-1])): a, b, f = g[v]; S[q] = [x + y for x, y in zip(S[q], (a, b, f, max(0, a + b - f)))]
for q in ('first', 'last'): a, b, f, both = S[q]; S[q + '_both'] = 2 * both / max(1, a + b); S[q + '_found'] = f / max(1, S['n'])
A = json.loads(ALL.read_text()) if ALL.exists() else {}; A[k] = S; ALL.write_text(json.dumps(A)); print(json.dumps(S))
