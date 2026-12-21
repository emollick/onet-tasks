"""Codes for the mistakes of the GDPval pieces that were graded again with the covering note (error, or a different reading of the request?). The list of mistakes of such a piece is a new one, so its old codes do not fit any more.
usage: recode.py <folder with pieces.csv and mistakes.csv> [--conc 6]       -> data/gdp2/ (data/gdp with the requests in question coded anew, by both coders of coders.py, all pieces of the request together as before)"""
import json, pathlib, shutil, subprocess, sys, pandas as pd
H = pathlib.Path(__file__).resolve().parent; D = H.parent / 'data'; X = pathlib.Path(sys.argv[1]); N, Y = D / 'gdp_recoded', D / 'gdp2'; conc = sys.argv[sys.argv.index('--conc') + 1] if '--conc' in sys.argv else '6'
p = pd.read_csv(X / 'pieces.csv', low_memory=False); m = pd.read_csv(X / 'mistakes.csv', low_memory=False); ids = sorted(set(p[(p.layer == 'gdpval') & (p.grading == 3) & (p.variant == 'claude-opus-5-6')].id.astype(int)))
if not ids: print('no piece of the new model was graded again'); sys.exit()
N.mkdir(exist_ok=True); m[(m.layer == 'gdpval') & m.id.isin(ids) & (m.grading == 1)].to_csv(N / 'mistakes.csv', index=False)
was = json.loads((N / 'ids.json').read_text()) if (N / 'ids.json').exists() else []
for c in 'AB':
    if not (N / f'reading_{c}.csv').exists() or was != ids: subprocess.run([sys.executable, str(H / 'coders.py'), 'reading', str(N), '--coder', c, '--conc', conc], check=True, cwd=H)
(N / 'ids.json').write_text(json.dumps(ids))
Y.mkdir(exist_ok=True); p[p.layer == 'gdpval'].to_csv(Y / 'pieces.csv', index=False); shutil.copy(X / 'mistakes.csv', Y / 'mistakes.csv')
for c in 'AB':
    a, b = (pd.read_csv(q / f'reading_{c}.csv') for q in (D / 'gdp', N)); k = pd.concat([a[~a.id.isin(ids)], b]).sort_values(['id', 'variant', 'n']); k.to_csv(Y / f'reading_{c}.csv', index=False)
    w = m[(m.layer == 'gdpval') & (m.grading == 1) & (m.matters == 1) & m.variant.isin(['professional', 'claude-opus-5-6'])]; s = lambda t: set(zip(t.id.astype(int), t.variant, t.n.astype(int))); print('coder', c, len(k), 'codes; mistakes without a code:', len(s(w) - s(k)), '; codes without a mistake:', len(s(k) - s(w)))
