"""All assignments through the reviewers: the pieces that the reviewers left alone, and the ones that had passed and were changed all the same. Written on 2026-12-14 at 16:40 UTC, after the fixed tests of both levels had been read, so it is exploratory.
usage: factory_kept.py <results folder>      -> factory_kept.json (after factory.py, whose factory_pieces.csv it reads)
Test 6 asks whether good work is spoiled, and it counts the pieces that the reviewers left as they were, because they keep their grades. That makes the share which still passes larger than the one of a second grading of the same file.
changed    of the pieces that had passed and were changed, the share that still passes (still), and, for scale, of those among them whose first try was graded again during the run, the share whose first try passes again (twice)
left       the pieces in which the reviewers found nothing that had to be put right in the first round: how many, the share that had passed (passed), and of those that had passed and were graded again the share that passes again (again)
all        the share of all pieces that had passed at the first try"""
import json, pathlib, sys, numpy as np, pandas as pd, core as C
X = pathlib.Path(sys.argv[1]); P = pd.read_csv(X / 'factory_pieces.csv'); P = P[~P.trial]; R = {}
def mean(q, c, k): W = C.cluster_draws(q.occ, k=k).astype(float); x = q[c].to_numpy(float); n = W.sum(1); return dict(n=len(q), est=float(x.mean()), ci=C.ci(((W @ x)[n > 0]) / n[n > 0])) if len(q) >= 10 else dict(n=len(q), est=float(x.mean()) if len(q) else None, ci=None)
for j, lv in enumerate(('everyday', 'demanding')):
    g = P[P.level == lv]
    if not len(g): continue
    u, a, t = g.unchanged.astype(bool), g.free_O == 1, g.free_2.notna(); R[lv] = dict(all=mean(g, 'free_O', 700 + j), changed=dict(still=mean(g[a & ~u], 'free_R', 710 + j), twice=mean(g[a & ~u & t], 'free_2', 720 + j)), left=dict(pieces=int(u.sum()), passed=mean(g[u], 'free_O', 730 + j), again=mean(g[u & a & t], 'free_2', 740 + j)))
(X / 'factory_kept.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
