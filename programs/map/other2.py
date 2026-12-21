"""Data from the other studies of O*NET tasks, in the order of the map's hexagons.
usage: other2.py <data/map.json> <out data/other.json>     reads paper/analysis/ext/{externals,mertens_table2}.csv (made by externals.py, which names sources and licenses)
h, g = exposure labels of Eloundou and others (2024), by people and by GPT-4: 0 none, 1 a language model alone, 2 with software built on one, - no label
u = statements listed in the Anthropic Economic Index (release of 2026-03-24): [position], [conversations in the two samples], [share judged successful by Claude, in percent, -1 if under 15 were judged]
f = Mertens and others (2026), by job family: [percent of answers rated at least minimally sufficient by workers, number of ratings]"""
import csv, json, sys
M = json.load(open(sys.argv[1])); E = '/mnt/shared/paper/analysis/ext/'; R = {int(r['id']): r for r in csv.DictReader(open(E + 'externals.csv'))}
num = lambda v: float(v) if v not in ('', None) else 0.0; lab = lambda v: v[1] if v else '-'
h = ''.join(lab(R[i]['human_exposure_agg']) for i in M['id']); g = ''.join(lab(R[i]['gpt4_exposure']) for i in M['id']); u = [[], [], []]
for k, i in enumerate(M['id']):
    r = R[i]; n = num(r['web_n']) + num(r['api_n'])
    if n: u[0].append(k); u[1].append(int(n)); u[2].append(round(100 * num(r['use_success'])) if num(r['use_n']) >= 15 else -1)
fam = {f['c']: k for k, f in enumerate(M['fam'])}; F = [None] * len(fam)
for r in csv.DictReader(open(E + 'mertens_table2.csv')): F[fam[r['soc2']]] = [float(r['success']), int(r['n'])]
assert all(F) and len(h) == len(g) == len(M['id'])
json.dump(dict(h=h, g=g, u=u, f=F), open(sys.argv[2], 'w'), separators=(',', ':'))
from collections import Counter
print('people', Counter(h), 'gpt4', Counter(g), 'listed', len(u[0]), 'of', len(h), 'above 100', sum(x >= 100 for x in u[1]), 'above 1000', sum(x >= 1000 for x in u[1]), 'no success', sum(x < 0 for x in u[2]))
