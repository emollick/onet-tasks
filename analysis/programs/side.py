"""Our own side-by-side votes on all GDPval tasks of the sample (three blind votes a pair, without the AI's covering note): how often the AI's piece is judged as good as the professional's or better. usage: side.py <data dir> -> side.json"""
import concurrent.futures as cf, json, pathlib, sys, numpy as np, core as C
G = pathlib.Path('/mnt/shared/gdp/r'); X = pathlib.Path(sys.argv[1]); N = dict(op45='claude-opus-4-5', op47='claude-opus-4-7', real='claude-opus-5-6')
def read(f):
    try: x = json.loads(f.read_text())
    except FileNotFoundError: return None
    ai = 'A' if x['A'] != 'human' else 'B'; return .5 if x['prefer'] == 'equal' else float(x['prefer'][0] == ai)
J = [(d.name, v, k) for d in sorted(G.iterdir()) if d.name.isdigit() for v in N for k in (1, 2, 3)]
with cf.ThreadPoolExecutor(24) as ex: V = list(ex.map(lambda j: read(G / j[0] / f'side3_human_{j[1]}_{j[2]}.json'), J))
R = {}
for v, n in N.items():
    D = {}; [D.setdefault(i, []).append(x) for (i, w, _), x in zip(J, V) if w == v and x is not None]; y = np.array([np.mean([z > 0 for z in d]) for d in D.values()]); m = np.array([np.median(d) > 0 for d in D.values()], float); B = C.cluster_draws(np.arange(len(y)), C.NB, 2).astype(float)
    R[n] = dict(tasks=len(y), votes=int(sum(map(len, D.values()))), win_or_tie=float(y.mean()), ci=C.ci(C.wmean(y, B)), majority=float(m.mean()), ties=float(np.mean([z == .5 for d in D.values() for z in d])))
(X / 'side.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R))
