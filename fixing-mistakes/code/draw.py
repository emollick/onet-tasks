"""Draws the sample of the side experiment, before anything is revised. Writes <out>/everyday/order.json and <out>/demanding/order.json: the first 100 of each are the sample, the next are for trying the program out and never count.
Everyday: the 5,324 finished pieces are 5,012 whose request wants nothing said in the reply and 312 others. All that count have to be graded with the AI's message. Of the 5,012 a random 150 have such a grading (regrade/check), and all of the 312 (run2). So 94 of the 100 come from the first group and 6 from the second, as in the whole.
Demanding: the second round of the run, positions 838 to 1,599 of order.json, which were begun first. All that are finished, graded once with the message, by our model alone.
The order is by the SHA-1 of "loop-1:<level>/<id>", so nobody chose."""
import hashlib, io, json, os, pathlib, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
P = pathlib.Path('/mnt/shared'); OUT = pathlib.Path(sys.argv[1]); key = lambda lv: lambda i: hashlib.sha1(f'loop-1:{lv}/{i}'.encode()).hexdigest()
def rec(f):
    for _ in range(4):
        try:
            with tarfile.open(fileobj=io.BytesIO(f.read_bytes())) as t: return json.loads(t.extractfile(next(m for m in t.getmembers() if m.name.endswith('rec.json'))).read())
        except (OSError, tarfile.TarError) as x: e = x
    raise e
def good(fs):
    with ThreadPoolExecutor(16) as ex: R = list(ex.map(lambda f: (int(f.stem), rec(f)), fs))
    return {i: r for i, r in R if r.get('msg') and not set(r.get('models') or ()) - {'claude-opus-5-6'}}
names = lambda d: {int(x.split('.')[0]) for x in os.listdir(d) if x[0] != '.' and x.split('.')[0].isdigit()}
# everyday
chk = sorted(names(P / 'regrade/check/t'), key=key('everyday')); asked = {int(i) for i in json.loads((P / 'regrade/everyday/why.json').read_text())}
a = good([P / 'regrade/check/s' / f'{i}.tar' for i in chk]); b = good([P / 'run2/s' / f'{i}.tar' for i in sorted(asked) if (P / 'run2/s' / f'{i}.tar').exists()]); print('everyday: in the check', len(chk), 'usable', len(a), '; wants something said', len(asked), 'usable', len(b))
A = [i for i in chk if i in a]; B = sorted(b, key=key('everyday')); s = sorted(A[:94] + B[:6], key=key('everyday')); spare = sorted(A[94:] + B[6:9], key=key('everyday'))
(OUT / 'everyday').mkdir(parents=True, exist_ok=True); (OUT / 'everyday/order.json').write_text(json.dumps(s + spare)); R1 = {**a, **b}
# demanding
o = json.loads((P / 'code/order.json').read_text())[838:1600]; done = names(P / 'run3/t'); h = good([P / 'run3/s' / f'{i}.tar' for i in o if i in done]); print('demanding: positions', len(o), 'finished', sum(i in done for i in o), 'usable', len(h))
L = sorted(h, key=key('demanding')); (OUT / 'demanding').mkdir(parents=True, exist_ok=True); (OUT / 'demanding/order.json').write_text(json.dumps(L))
sys.path.insert(0, str(P / 'code')); import times
def show(n, ids, R):
    X = [R[i] for i in ids]; t = [times.tally(r['person'], r['time']) for r in X]; big = [sum(bool(m[1]) for m in r['mistakes']) for r in X]; small = [len(r['mistakes']) - k for r, k in zip(X, big)]
    print(f"{n}: {len(X)} pieces, nothing left {sum(not a['left'] for a in t) / len(X):.1%}, and no mistake that matters {sum(not a['left'] and not k for a, k in zip(t, big)) / len(X):.1%}, mistakes that matter {sum(big) / len(X):.2f}, slips {sum(small) / len(X):.2f}, no confirmed mistake at all {sum(not k + m for k, m in zip(big, small)) / len(X):.1%}, hours {sorted(a['h'] for a in t)[len(X) // 2]}")
show('everyday sample', s, R1); show('everyday, all of the check', list(a), a); show('demanding sample', L[:100], h); show('demanding, all usable', list(h), h)
