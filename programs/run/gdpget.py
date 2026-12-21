"""Keep a local copy of the finished gradings of the GDPval pieces. usage: gdpget.py <out dir>
Also the answers about time: <out>/<id>/<variant>/time.json and <out>/<id>/hours.json (time4.py, hours4.py)."""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
R = pathlib.Path('/mnt/shared/gdp/r'); O = pathlib.Path(sys.argv[1]); N = ('i1', 'i2', 'c', 'j1', 'j2', 'j3')
def one(d):
    k = 0
    for v in ('human', 'real', 'op45', 'op47'):
        o = O / d.name / v
        if (o / 'j3.json').exists(): k += 1; continue
        q = d / v / 'g3'
        if not (v == 'human' or (q / 'clean').exists()) or not (q / 'j3.json').exists(): continue  # AI work graded with its covering note in sight does not count; people's work has no note
        try: x = {n: (q / f'{n}.json').read_text() for n in N}; ok = 'answers' in json.loads(x['c']) and all(json.loads(t) for t in x.values())
        except (OSError, ValueError): continue
        if ok: o.mkdir(parents=True, exist_ok=True); [(o / f'{n}.json').write_text(t) for n, t in x.items()]; k += 1
    for f in d.glob('side3_human_*.json'):
        o = O / d.name / f.name
        if not o.exists():
            try: t = f.read_text(); json.loads(t); o.parent.mkdir(parents=True, exist_ok=True); o.write_text(t)
            except (OSError, ValueError): pass
    return k
with ThreadPoolExecutor(12) as ex: n = sum(ex.map(one, [d for d in R.iterdir() if d.is_dir()]))
print(n, 'graded pieces here,', len(list(O.glob('*/side3_*.json'))), 'side-by-side votes')
T = pathlib.Path('/mnt/shared/time')
def later(f):
    i, v = f.name.split('.')[:2] if f.parent.name == 'gdp' else (f.name.split('.')[0], ''); o = O / i / v / 'time.json' if v else O / i / 'hours.json'
    if o.exists() and o.stat().st_mtime >= f.stat().st_mtime: return
    if v or (O / i).exists(): o.parent.mkdir(parents=True, exist_ok=True); o.write_text(f.read_text())
with ThreadPoolExecutor(12) as ex: list(ex.map(later, [f for d in ('gdp', 'hours') if (T / d).exists() for f in (T / d).glob('*.json') if f.name[0] != '.']))
A = pathlib.Path('/mnt/shared/paper/gdp_note'); B = pathlib.Path('/mnt/shared/regrade/gdp'); n = 0  # nine requests want something said in the reply, or may: the AI's pieces on them were graded again with its covering note at hand (paper/analysis/note.py), and these gradings count
S = json.loads(pathlib.Path('/mnt/shared/gdp/sample.json').read_text()); want = {(str(i), v) for i in S['first'] + S['rest'] for v in ('real', 'op45', 'op47') if (O / str(i) / v / 'j3.json').exists()} - {(q.parent.name, q.name) for q in A.glob('9*/*')}; have = {(q.parent.parent.name, q.parent.name) for q in B.glob('*/*/clean')}
whole = not want - have; print('AI pieces graded again with the message:', len(have), 'of', len(want), '' if whole else '(not used before all are there)')  # since 2026-12-12 every piece by an AI is graded with its message (gdp_again.py). All of them or none, so that the pieces of one model are never a mixture
def again(q):
    o = O / q.parent.name / q.name
    if not (q / 'clean').exists() or not (o / 'j3.json').exists(): return 0
    x = {m: (q / f'{m}.json').read_text() for m in N}; t = [json.loads((q / f't{k}.json').read_text()) for k in (1, 2, 3)]
    if 'answers' not in json.loads(x['c']): return 0
    for m, s in x.items(): (o / f'{m}.json').write_text(s)
    (o / 'time.json').write_text(json.dumps(dict(votes=t, note=1), ensure_ascii=False)); return 1
with ThreadPoolExecutor(12) as ex: n = sum(ex.map(again, sorted(A.glob('9*/*')) + (sorted(q for q in B.glob('*/*') if (q.parent.name, q.name) in want) if whole else [])))
print(len(list(O.glob('*/*/time.json'))), 'of them with the answers about time,', n, 'graded with the covering note')
