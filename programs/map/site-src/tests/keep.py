"""the pages that passed the test of the reviewed work (crew.js), all parts together in one list. usage: keep.py <folder>"""
import json, pathlib, sys
D = pathlib.Path(sys.argv[1]); f = D / 'passed.json'; A = json.loads(f.read_text()) if f.exists() else {}; n = len(A)
for p in sorted(D.glob('passed.json.*')): A.update(json.loads(p.read_text())); p.unlink()
f.write_text(json.dumps(A)); print(len(A), 'pages on the list,', len(A) - n, 'more than before')
