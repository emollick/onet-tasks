"""After unpacking: leave out attempts in which another model took part, and have a task read again when its assignment or its work has changed since the reading.
usage: guard.py <working folder>     Prints what it did. A new attempt at a task that was left out is taken like any other."""
import hashlib, json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import names as N
W = pathlib.Path(sys.argv[1]).resolve(); out = []; again = []; n = 0
def mark(d):
    h = hashlib.sha256()
    for r in ('a/assignment', 'real/sub'):
        for p in sorted((d / r).rglob('*')):
            if p.is_file(): h.update(str(p.relative_to(d)).encode()); h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()
NONE = set(json.loads((pathlib.Path(__file__).parent / 'no_result.json').read_text()))   # these stay without a result for good
F = W / 'screen/marks.json'; M = json.loads(F.read_text()) if F.exists() else {}
for d in (W / 'x/run1').iterdir():   # the first round of demanding tasks was read before it was graded anew
    k = f'demanding/{d.name}'
    if d.name.isdigit() and k not in M and (W / 'screen' / f'{k}.json').exists(): M[k] = mark(d)
for l, run in N.DIR.items():
    lv = N.READ[l]
    for d in sorted((W / 'x' / run).iterdir() if (W / 'x' / run).exists() else (), key=lambda p: p.name):
        if not d.name.isdigit(): continue
        if f'{l}{d.name}' in NONE: out.append(f'{lv} {d.name} (no_result.json)'); shutil.rmtree(d); continue
        r = d / 'real/run.json'; m = (json.loads(r.read_text()).get('models') or []) if r.exists() else []
        if [x for x in m if x != N.SECRET]: out.append(f'{lv} {d.name} ({", ".join(x for x in m if x != N.SECRET)})'); shutil.rmtree(d); continue
        k = f'{lv}/{d.name}'; s = W / 'screen' / f'{k}.json'; x = mark(d); n += 1
        if s.exists() and k in M and M[k] != x: s.unlink(); again.append(k)
        M[k] = x
F.write_text(json.dumps(M)); print(n, 'tasks;', 'left out because another model took part or because no_result.json says so:', '; '.join(out) or 'none', '; to be read again:', ', '.join(again) or 'none')
