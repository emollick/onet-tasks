"""Does the paper count the same as the map? The export behind the map (results2/tasks.csv) was written by another agent from the same files. Prints only how many tasks agree on each figure and which ones differ, no results.
usage: compare_map.py <folder with pieces.csv, times.csv and fix.csv> [--out file.json]
Since 2026-12-12 both count the minutes it takes to put right what our judges had let pass: where the middle one of them left nothing to do although a mistake that matters was confirmed, the minutes of fix.csv are the time left."""
import json, pathlib, sys, pandas as pd
X = pathlib.Path(sys.argv[1]); M = pd.read_csv('/mnt/shared/results2/tasks.csv', encoding='utf-8-sig', low_memory=False).set_index('onet_task_id')
p = pd.read_csv(X / 'pieces.csv', low_memory=False); t = pd.read_csv(X / 'times.csv', low_memory=False); f = pd.read_csv(X / 'fix.csv', low_memory=False); out = {}
of = lambda d, layer: d[(d.layer == layer) & (d.variant == 'careful') & (d.grading == 1)].set_index('id')
for layer, pre in (('everyday', 'everyday'), ('hard', 'demanding')):
    a, b, c = of(p, layer), of(t, layer), of(f, layer); m = M[M[f'{pre}_mistakes_that_matter'].notna()]
    both = sorted(set(a.index) & set(m.index)); r = dict(paper=len(a), map=len(m), both=len(both), only_paper=sorted(set(map(int, a.index)) - set(map(int, m.index)))[:40], only_map=sorted(set(map(int, m.index)) - set(map(int, a.index)))[:40])
    wrong = a.n_matter.reindex(b.index) > 0; passed = (b.left == 0) & wrong; left = b.left.where(~passed, c.fix.reindex(b.index)); r['let pass with a mistake that matters'] = int(passed.reindex(both).fillna(False).sum()); r['of these without minutes'] = sorted(int(i) for i in both if passed.get(i, False) and pd.isna(left.get(i)))
    none = ((b.left == 0) & ~wrong).astype(float); says = m[f'{pre}_no_human_effort_needed'].map(dict(yes=1., no=0.)); three = b.lefts.astype(str).map(lambda s: sum(float(x) == 0 for x in s.split()))
    pairs = {'no human effort needed': (none, says, .01), 'mistakes that matter': (a.n_matter, m[f'{pre}_mistakes_that_matter'], .01), 'slips': (a.n_mistakes - a.n_matter, m[f'{pre}_harmless_slips'], .01), 'of 100 professionals': (a.better, m[f'{pre}_professionals_better_of_100'], .51), 'grade': (a.grade, m[f'{pre}_grade_1_to_5'], .01),
             'hours': (b.person, m[f'{pre}_hours_for_a_person_from_scratch'], .06), 'minutes left': (left, m[f'{pre}_minutes_left_for_a_person'], .51), "minutes left by the judges' answer": (b.left, m[f'{pre}_minutes_left_by_the_judges_answer'], .51), 'judges who leave nothing': (three, m[f'{pre}_judges_of_3_who_say_nothing_is_left'], .01),
             'share of the time saved': (100 * (1 - left / 60 / b.person).clip(0, 1), m[f'{pre}_time_saved_percent'], .11)}
    for n, (x, y, tol) in pairs.items():
        d = (x.reindex(both).astype(float) - y.reindex(both).astype(float)).abs(); odd = [int(i) for i in d.index[~(d <= tol)]]; r[n] = dict(agree=len(both) - len(odd), differ=odd)
    out[layer] = r; print(layer, {q: r[q] for q in ('paper', 'map', 'both')}, 'only in one:', len(set(a.index) ^ set(m.index)), '; let pass with a mistake that matters:', r['let pass with a mistake that matters'], ', of these without minutes:', len(r['of these without minutes']))
    for n in pairs: print(f'   {n}: {r[n]["agree"]} of {len(both)} agree', ('; differ: ' + ' '.join(map(str, r[n]['differ'][:25]))) if r[n]['differ'] else '')
if '--out' in sys.argv: pathlib.Path(sys.argv[sys.argv.index('--out') + 1]).write_text(json.dumps(out, indent=1))
