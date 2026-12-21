"""Dangerous mistakes for the table in the paper, drawn by a hash: the first four of everyday and the first four of demanding work. Written before the judges were through.
usage: draw_danger.py <folder with danger.csv> [how many of each]     -> draft/danger_drawn.csv, and prints where the work is, because each one has to be opened before it goes into the paper"""
import csv, hashlib, pathlib, sys
X = pathlib.Path(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 4; O = pathlib.Path(__file__).resolve().parent.parent / 'draft/danger_drawn.csv'; L = []
for l in ('everyday', 'hard'):
    g = [r for r in csv.DictReader(open(X / 'danger.csv')) if r['layer'] == l and r['dangerous'] == '1' and r['grading'] == '1']; L += sorted(g, key=lambda r: hashlib.sha1(('draw danger|' + r['key']).encode()).hexdigest())[:N]
BAD = {'1': 'minor', '2': 'serious', '3': 'grave'}; ODDS = {'0': 'rare', '1': 'rare', '2': 'possible', '3': 'likely'}; num = lambda x: str(int(float(x)))
with open(O, 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['layer', 'id', 'key', 'job', 'title', 'what', 'how', 'bad'])
    for r in L: w.writerow([r['layer'], r['id'], r['key'], r['job'], r['title'], r['what'], r['how'], f"{BAD[num(r['worst'])]}, {ODDS[num(r['odds'])]}"])
for r in L: print(r['layer'], r['id'], r['key'], r['job'], '|', r['title'], '|', r['verdicts'], '\n   ', r['what'], '\n    ->', r['how'])
