"""How serious are the mistakes found early and late (additions.md, point 17)? Two agents per task judged every mistake on its list without knowing of versions or rounds. usage: severity_more.py [everyday|demanding ...]"""
import collections, json, pathlib, sys
M = pathlib.Path('more'); V = ['O'] + [f'F{k}' for k in range(1, 11)]
for lv in sys.argv[1:] or ('everyday', 'demanding'):
    D = M / lv; T = {'graders': [collections.Counter() for _ in V], 'reviewers': [collections.Counter() for _ in V]}; al = collections.Counter(); pair = {}; n = 0
    for f in sorted((D / 'h').glob('[0-9]*.json')):
        q = D / 'serious' / f.name
        if not q.exists(): continue
        n += 1; h = json.loads(f.read_text()); s = json.loads(q.read_text())['harm']
        for m, x in enumerate(h['mistakes']):
            if not x['matters']: continue
            w = s.get(str(m), {}).get('harm'); al[w] += 1; R = [h['reports'][y - 1] for y in x['reports']]; pair.setdefault(f.name.split('.')[0], {}).setdefault(frozenset((y['v'], y['grading'], y['what']) for y in R), []).append(w)
            for k, v in enumerate(V):
                same = h['same'][v]
                if any(y['v'] == same and y['grading'] in ('g3', 'g3b') for y in R): T['graders'][k][w] += 1
                if k < 10 and any(y['grading'] == 'reviewers' and y.get('round') == V[k + 1] for y in R): T['reviewers'][k][w] += 1
    print(f'\n# {lv}: {n} lists, mistakes that matter by harm: {dict(al)}')
    both = [w for d in pair.values() for w in d.values() if len(w) == 2]; big = lambda w: w in ('real', 'serious')
    if both: print(f'the two agents agree on "real or serious" in {sum(big(a) == big(b) for a, b in both) / len(both):.0%} of {len(both)} mistakes that both lists put together in the same way; on the exact word in {sum(a == b for a, b in both) / len(both):.0%}')
    for who, C in T.items():
        for a, b in ((0, 0), (1, 1), (2, 3), (4, 6), (7, 10)):
            c = sum((C[k] for k in range(a, b + 1)), collections.Counter()); t = sum(c.values())
            if t: print(f'  found by {who} in the version after rounds {a} to {b}: {t / 2:.0f}, real or serious {(c["real"] + c["serious"]) / t:.0%}, serious {c["serious"] / t:.0%}')
