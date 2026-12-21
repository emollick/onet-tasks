# Which papers that the reading agents named as "official" carry no stamp? usage: marks_check.py <work>
import json, pathlib, sys
W = pathlib.Path(sys.argv[1]); N = json.loads((pathlib.Path(__file__).parent / 'notes.json').read_text()); ROWS = {f"{r['l']}{r['i']}": r for r in json.loads((W / 'rows.json').read_text())}; RD = dict(everyday='e', demanding='h', again='a', new='n'); n = k = 0
for d, l in RD.items():
    for p in sorted((W / 'screen' / d).glob('*.json'), key=lambda p: int(p.stem) if p.stem.isdigit() else 0):
        if not p.stem.isdigit(): continue
        r = ROWS.get(l + p.stem); F = [x for x in (json.loads(p.read_text()) or {}).get('findings', []) if x['kind'] == 'official']
        if not r or not F: continue
        have = {pathlib.PurePath(x).name.lower() for x in r['marked']}
        for x in F:
            n += 1
            if pathlib.PurePath(x['file']).name.lower() not in have: k += 1; print(l + p.stem, x['level'] if 'level' in x else '', '|', x['file'], '|', 'has a note' if N.get(l + p.stem, {}).get('note') or (l == 'a' and N.get('e' + p.stem, {}).get('note')) else 'NO NOTE', '|', str(x.get('what') or x.get('quote') or '')[:160])
print(n, 'papers named,', k, 'without a stamp;', sum(len(r['marked']) for r in ROWS.values()), 'files stamped in all')
