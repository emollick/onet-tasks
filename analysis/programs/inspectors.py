"""How often our two inspectors report the same mistake, by who did the work (GDPval tasks, final grading). usage: inspectors.py <data dir> -> inspectors.json (exploratory, after the outside votes were read)
Both inspectors' reports that the checker upheld are a and b; the checker then writes each mistake once (d of them, and may add its own), so at least a + b - d reports were about a mistake both had found.
share = 2 (a + b - d) / (a + b). total = a b / (a + b - d), the capture-recapture estimate of all mistakes of the kind these inspectors can find."""
import json, pathlib, sys, numpy as np, core as C
G = pathlib.Path('/home/study/paperdata/gdp'); X = pathlib.Path(sys.argv[1]); N = dict(human='professional', real='claude-opus-5-6', op45='claude-opus-4-5', op47='claude-opus-4-7'); ids = sorted(int(d.name) for d in G.iterdir()); B = C.cluster_draws(np.array(ids), C.NB, 2).astype(float); R, K = {}, {}
for v, n in N.items():
    L = []
    for i in ids:
        q = G / str(i) / v / 'g3'; f = [q / f'{k}.json' for k in ('i1', 'i2', 'c')]
        if not all(x.exists() for x in f): L.append([np.nan] * 5); continue
        a, b, c = (json.loads(x.read_text()) for x in f); k = len(a['mistakes']); r = [x['real'] for x in c['rulings']]; u, w = sum(r[:k]), sum(r[k:]); d = len(c['mistakes']); L.append([u, w, max(0, u + w - d), d, k + len(b['mistakes'])])
    M = np.array(L, float); g = ~np.isnan(M[:, 0]); W = B[:, g]; a, b, m, d, rep = M[g].T; s = lambda x: (W * x).sum(1); sh = 2 * s(m) / s(a + b); tot = s(a) * s(b) / s(m) / W.sum(1); K[n] = sh
    R[n] = dict(pieces=int(g.sum()), reports=float(rep.mean()), upheld=float((a + b).sum() / rep.sum()), share=float(2 * m.sum() / (a + b).sum()), share_ci=C.ci(sh), found=float(d.mean()), total=float(a.sum() * b.sum() / m.sum() / g.sum()), total_ci=C.ci(tot))
R['professional minus claude-opus-5-6'] = dict(est=R['professional']['share'] - R['claude-opus-5-6']['share'], ci=C.ci(K['professional'] - K['claude-opus-5-6']), p=C.pboot(K['professional'] - K['claude-opus-5-6'])); (X / 'inspectors.json').write_text(json.dumps(R, indent=1)); print(json.dumps({k: {a: (round(b, 3) if isinstance(b, float) else [round(z, 3) for z in b] if isinstance(b, list) else b) for a, b in v.items()} for k, v in R.items()}, indent=0))
