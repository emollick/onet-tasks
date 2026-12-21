"""Do graders who have the AI's message at hand still find mistakes that were planted on purpose? The run plants three mistakes (one serious, two moderate) in each of 50 new demanding assignments that are finished and has them graded like everything else (code/planted_msg.py -> regrade/planted). What the paper does with them was fixed in plan/additions.md on 2026-12-12 at 02:43 UTC, before the first was planted.
usage: plantmsg.py <results folder> [--conc 6]      after load.py; -> plantmsg.json and plantmsg/planted.csv (which planted mistake is on the checker's list, by the same small coding job as for the first round, coders.py planted)
found        share of the planted mistakes that the checker confirmed, by size; first: the same for the sabotaged pieces that were graded without the message; difference: new minus first, with whole pieces drawn again
pairs        how often the careful version comes out ahead of the sabotaged one (ties count half), by the place among 100 professionals and by what is left to do; both graded with the message
none         pieces that are said to need nothing more, of each version"""
import json, os, pathlib, subprocess, sys, numpy as np, pandas as pd, core as C, load as L
X = pathlib.Path(sys.argv[1]); Q, K, W, IN = L.P / 'regrade/planted/s', L.LOCAL / 'plantmsg', X / 'plantmsg', L.LOCAL / 'plantmsg_in'; conc = sys.argv[sys.argv.index('--conc') + 1] if '--conc' in sys.argv else '6'
if Q.exists(): print('copied', L.local(Q, K))
if not K.exists(): print('no pieces yet'); sys.exit()
p = pd.read_csv(X / 'pieces.csv', dtype={'id': int}); t = pd.read_csv(X / 'times.csv', dtype={'id': int}); one = lambda d: d[(d.layer == 'hard') & (d.variant == 'careful') & (d.grading == 1)].drop_duplicates('id').set_index('id'); cp, ct = one(p), one(t); rows, out = [], []; (IN / 'planted').mkdir(parents=True, exist_ok=True); [f.unlink() for f in (IN / 'planted').glob('*.json')]
for f in sorted(K.glob('*.tar')):
    r = L.rec(f); i = r['id']; d = (r.get('twins') or {}).get('doctored')
    if any('claude-opus-5-6' not in m for m in (r.get('models') or [])): out.append((i, 'another model')); continue
    if not d or not d.get('time') or not r.get('planted') or i not in cp.index or i not in ct.index: out.append((i, 'something is missing')); continue
    V = [dict(left=v['left'], todo=[[x['what'], x['minutes']] if isinstance(x, dict) else x for x in v['todo']], reading=v['reading']) for v in d['time']]; h = [x[0] for x in r['person']]; c = L.clock(V, h); g = L.row(i, 'hard', 'sabotaged', 1, d, {})
    rows.append(dict(id=i, occ=cp.occ[i], msg=int(cp.msg[i]) if 'msg' in cp else 0, better=cp.better[i], better_s=g['better'], left=ct.left[i], left_s=c['left'], none=int(ct.none[i]), none_s=c['none'], n_matter=int(cp.n_matter[i]), n_matter_s=g['n_matter'])); (IN / 'planted' / f'hard_{i}.json').write_text(json.dumps(dict(planted=r['planted'], found=d['mistakes'])))
D = pd.DataFrame(rows); assert len(D), out; W.mkdir(exist_ok=True); D.to_csv(W / 'pairs.csv', index=False); z = W / 'planted.csv'
if not z.exists() or set(pd.read_csv(z).id) != set(D.id): subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / 'coders.py'), 'planted', str(W), '--conc', conc], check=True, env=dict(os.environ, PAPER_LOCAL=str(IN)))
new, old = pd.read_csv(z), pd.read_csv(X / 'planted.csv'); old['piece'] = old.layer + old.id.astype(str); new['piece'] = new.id.astype(str); R = dict(n=len(D), with_message=int(D.msg.sum()), left_out=len(out), not_coded=int(len(D) - new.piece.nunique()))
def tab(d): return {s: dict(n=len(x), k=int(x.found.sum()), found=float(x.found.mean())) for s, x in [('all', d), *d.groupby('size')]}
def draws(d, k):
    """the share found when whole pieces are drawn again"""
    g = d.groupby('piece').found.agg(['sum', 'count']).to_numpy(float); return C.pair_boot(lambda a, b: a.sum() / b.sum(), g[:, 0], g[:, 1], k=k)
R['found'], R['first'] = tab(new), tab(old)
for s in R['found']: a, b = ((new, old) if s == 'all' else (new[new['size'] == s], old[old['size'] == s])); x, y = draws(a, 61), draws(b, 62); R['found'][s]['ci'] = C.ci(x); R['first'][s]['ci'] = C.ci(y); R.setdefault('difference', {})[s] = dict(est=R['found'][s]['found'] - R['first'][s]['found'], ci=C.ci(x - y))
win = lambda a, b: np.where(a < b, 1., np.where(a == b, .5, 0.)); R['pairs'] = {k: dict(share=float(w.mean()), ci=C.ci(C.pair_boot(np.mean, w, k=63))) for k, w in (('better', win(D.better, D.better_s)), ('left', win(D.left, D.left_s)))}
R['none'] = dict(careful=int(D.none.sum()), sabotaged=int(D.none_s.sum())); R['n_matter'] = dict(careful=float(D.n_matter.mean()), sabotaged=float(D.n_matter_s.mean())); R['overlooked'] = bool(R['difference']['all']['ci'][1] < 0)      # the rule of 02:43: then the paper says that the message makes the graders overlook mistakes
(X / 'plantmsg.json').write_text(json.dumps(R, indent=1)); print(json.dumps(R)); print('left out', out)
