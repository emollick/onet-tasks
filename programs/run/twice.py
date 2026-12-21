"""How much is luck? 150 everyday tasks drawn at random were done twice more for the paper: once by another agent on the same assignment ("again"), once with a newly written assignment ("new"). usage: twice.py <records root> <out.json>
A repeat counts by the rule of the map (unpack2.py): its request wants nothing said in the reply, or it was graded again with the reply at hand. Only tasks with both repeats are compared.
Writes n, the percent with the same answer on whether anything was left to do (again, new), what chance alone would give, and by what factor the number of professionals who would do better differs (f_again, f_new)."""
import json, math, pathlib, statistics as st, sys, tarfile
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); import first, times
REC, OUT = map(pathlib.Path, sys.argv[1:3]); P = pathlib.Path('/mnt/shared/paper/repeats'); RG = pathlib.Path('/mnt/shared/regrade')
def look(r): f = times.free(r); return (f, sorted(v['better'] for v in r['votes'])[1], sum(x[1] for x in r['mistakes'])) if f is not None else None  # f: no human effort needed
def arm(k):
    f = RG / k / f'ask_{k}.jsonl'; A = {int(x['id']): x['message'] for x in map(json.loads, f.read_text().splitlines())} if f.exists() else {}; out = {}
    for p in sorted((P / k / 's').glob('[0-9]*.tar')):
        with tarfile.open(p) as t: r = json.loads(next(t.extractfile(m).read() for m in t if m.name.endswith('rec.json')))
        i = int(r['id'])
        if not ((r.get('msg') or A.get(i) == 'no') and (x := look(r)) and (q := REC / 'e' / str(i) / 'rec.json').exists()): continue
        a = json.loads(q.read_text()); a = (first.one('e', i) if a.get('msg') and i not in first.ASKED['e'] else None) or a  # the repeats were graded by the rule of that time: the message only where the request wants something said in it. So the first try counts as it was graded by that rule
        if y := look(a): out[i] = (y, x)
    return out
X = {k: arm(k) for k in ('again', 'new')}; ids = sorted(set(X['again']) & set(X['new'])); o = dict(n=len(ids))
if ids:
    for k in X: L = [X[k][i] for i in ids]; o[k] = round(100 * sum(a[0] == b[0] for a, b in L) / len(L)); o['f_' + k] = round(2 ** st.mean(abs(math.log2(max(a[1], 3) / max(b[1], 3))) for a, b in L), 3); o['m_' + k] = round(st.mean(abs(a[2] - b[2]) for a, b in L), 2)
    q = st.mean(v[0] for i in ids for v in X['new'][i]); o['chance'] = round(100 * (q * q + (1 - q) ** 2)); o['none'] = [round(100 * st.mean(v), 4) for v in ([X['again'][i][0][0] for i in ids], [X['again'][i][1][0] for i in ids], [X['new'][i][1][0] for i in ids])]
OUT.write_text(json.dumps(o)); print('done twice more:', o)
