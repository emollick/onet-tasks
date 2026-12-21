"""The reports of a mistake on which the neutral judge and our own checker disagree, on both works of each GDPval request, with both reasons, for reading.
usage: OUTSIDE_HOME=/mnt/shared/outside/gdp_pairs disputed_pairs.py      writes disputed.jsonl there and prints how many there are. Only reports that were said to matter are taken. Requests count when both pieces are ruled on"""
import collections, json, os, pathlib
H = pathlib.Path(os.environ['OUTSIDE_HOME']); look = lambda f: json.loads(f.read_text()) if f.exists() else None
U = json.loads((H / 'neutral/plan.json').read_text())['units']; G = collections.defaultdict(dict)
for u in U:
    v = u['variants'][0]; r, c, q = (look(f) for f in (H / 'neutral/reports' / u['set'] / f"{u['task']}.json", H / 'neutral/answers' / u['referee'] / u['set'] / str(u['task']) / v / 'referee/c.json', H / 'pooled' / u['set'] / str(u['task']) / 'c.json'))
    if not r or r['reports'] and not (c and q): continue
    a, b = ({g['n']: g for g in x['rulings']} if x else {} for x in (c, q)); G[u['task']][v] = [dict(task=u['task'], side=v, n=k, by=m['by'], neutral_judge=u['referee'], what=m['what'], where=m['where'], evidence=m.get('evidence', ''), neutral=bool(a[k]['real']), neutral_why=a[k]['why'], ours=bool(b[k]['real']), ours_why=b[k]['why']) for k, m in enumerate(r['reports'], 1) if m['matters'] and bool(a[k]['real']) != bool(b[k]['real'])]
L = [x for t, s in G.items() if len(s) == 2 for v in ('human', 'real') for x in s[v]]; (H / 'disputed.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L)); print(sum(len(s) == 2 for s in G.values()), 'requests;', len(L), 'disputed reports:', {str(k): n for k, n in collections.Counter((x['side'], 'upheld by the neutral judge' if x['neutral'] else 'upheld by ours') for x in L).items()})
