# Does every entry of notes.json still fit? A task can be done again by another machine, with other files and another assignment. usage: notes_check.py <work> <repo>
import json, pathlib, re, sys
W, R = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); N = json.loads((pathlib.Path(__file__).parent / 'notes.json').read_text()); ROWS = {f"{r['l']}{r['i']}": r for r in json.loads((W / 'rows.json').read_text())}
run = dict(e='run2', h='run3', a='again', n='new'); bad = 0
for k, v in N.items():
    l, i = k[0], k[1:]; d = W / 'x' / run[l] / i; here = {p.name.lower() for p in d.rglob('*') if p.is_file()} if d.exists() else set()
    if not d.exists(): print(k, 'not finished yet'); continue
    for s in v.get('stamp', []):
        if s.lower() not in here: print(k, 'STAMP without its file:', s); bad += 1
    r = ROWS.get(k)
    if not r: print(k, 'not in the repository yet'); continue
    t = v.get('note')
    if t:
        p = R / r['folder'] / 'README.md'
        q = re.sub(r'\s+', ' ', p.read_text()) if p.exists() else ''
        if re.sub(r'\s+', ' ', t)[:60] not in q: print(k, 'NOTE not on its page', p); bad += 1
        for f in re.findall(r'`([^`]+\.[A-Za-z0-9]{2,5})`', t):
            if pathlib.PurePath(f).name.lower() not in here: print(k, 'the note names a file that is not there:', f); bad += 1
print(len(N), 'entries,', bad, 'that do not fit')
