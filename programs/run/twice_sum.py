"""Would the same work get the same answer from graders who look at it afresh? What came of twice_msg.py: 150 everyday and 150 demanding pieces, drawn at random, graded a second time from the start, with the same prompts and the AI's message.
What is counted was written down before the first of these gradings was looked at (notes/design_log.md, Dec 13, 07:58Z).
usage: twice_sum.py <records root> <out.json>     a level that is not complete is left out (about2.py and findings2.py then say nothing about it)
For each level: n; same: percent with the same answer to "no human effort needed" by the rule of the map; chance: what answers dealt out at random would give; none: percent that need no human effort in the first and in the second grading; cells: both yes, only the first, only the second, neither; matter: mistakes that matter a piece, first and second; left: minutes left, first and second; moves: pieces with fewer, as many and more minutes left in the second grading"""
import json, os, pathlib, statistics as st, sys, tarfile
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); import times
REC, OUT = map(pathlib.Path, sys.argv[1:3]); Q = pathlib.Path(os.environ.get('TWICE_DIR') or '/mnt/shared/regrade'); o = {}
for k in 'eh':
    f = Q / f'twice_{k}/order.json'; L = []; miss = []; wait = []
    if not f.exists(): continue
    ids = json.loads(f.read_text())
    for i in ids:
        p, q = Q / f'twice_{k}/s/{i}.tar', REC / k / str(i) / 'rec.json'
        if not p.exists() or not q.exists(): miss.append(i); continue
        with tarfile.open(p) as t: r = json.loads(next(t.extractfile(m).read() for m in t if m.name.endswith('rec.json')))
        a = json.loads(q.read_text()); times.mend(k, i, r); assert a['title'] == r['title'] and a['person'] == r['person'], (k, i, 'another assignment')
        x, y = times.of(a), times.of(r)
        if x is None or y is None: wait.append(i); continue
        L.append((times.free(a), times.free(r), len(times.bad(a['mistakes'])), len(times.bad(r['mistakes'])), x['left'], y['left'])); assert (x['left'] == 0) == L[-1][0] and (y['left'] == 0) == L[-1][1]
    if miss or wait: print(k, len(L), 'of', len(ids), 'there;', len(miss), 'missing,', len(wait), 'without the minutes for a confirmed mistake: nothing is said about this level', miss[:8], wait[:8]); continue
    n = len(L); q = st.mean(v for x in L for v in x[:2])
    o[k] = dict(n=n, same=round(100 * sum(x[0] == x[1] for x in L) / n, 4), chance=round(100 * (q * q + (1 - q) ** 2), 4), none=[round(100 * sum(x[j] for x in L) / n, 4) for j in (0, 1)], cells=[sum((x[0], x[1]) == c for x in L) for c in ((True, True), (True, False), (False, True), (False, False))], matter=[round(st.mean(x[j] for x in L), 4) for j in (2, 3)], left=[round(st.mean(x[j] for x in L), 4) for j in (4, 5)], moves=[sum(x[5] < x[4] - .05 for x in L), sum(abs(x[5] - x[4]) <= .05 for x in L), sum(x[5] > x[4] + .05 for x in L)])
OUT.write_text(json.dumps(o)); print('graded twice:', o)
