"""Merge what the reading agents found (screen/<level>/<id>.json) into one list, for this repository and for the website.
usage: flags.py <screen folder> <flags.jsonl>   One line per finding, the serious ones first."""
import json, pathlib, sys
S, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); L = []; n = {}
for lv in ('everyday', 'demanding', 'again', 'new'):
    for p in sorted((S / lv).glob('*.json'), key=lambda p: int(p.stem)):
        d = json.loads(p.read_text()); n[lv] = n.get(lv, 0) + 1
        L += [dict(id=d['id'], level=lv, severity=f['severity'], kind=f['kind'], file=f['file'], quote=f['quote'], why=f['why']) for f in d['findings']]
L.sort(key=lambda x: (['stop', 'note', 'minor'].index(x['severity']), x['kind'], x['level'], x['id'])); OUT.write_text(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in L)); c = {}
for x in L: c[x['severity'], x['kind']] = c.get((x['severity'], x['kind']), 0) + 1
print('tasks read', n, 'findings', len(L), c)
