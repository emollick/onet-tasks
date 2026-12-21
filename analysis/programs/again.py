"""Do the things that we noticed in the first pass hold in the tasks that were done afterwards? Written while the run was going on and before any result past the first pass had been read (entry in additions.md).
usage: again.py <results folder of the full run> <results folder of the first pass>     writes <full>/after/ (the same data without the first pass) and <full>/again.json
       again.py --only-list     prints the list
Everything that we called exploratory was found in the first pass, so the first pass cannot confirm it. New data are the everyday assignments that are neither in the first pass nor among those finished by 08:16 UTC (seen_0816.json). The second group is left out because the made-up full run on which the programs were rehearsed was dealt from it, with the occupations mixed up but every result kept together with its kind of work and its size, so that totals seen in the rehearsal say something about it. The programs that made the first pass's numbers (more.py, horizon.py) run on them unchanged, and each finding has one rule, fixed here, that says whether it holds.
Since 13:15 UTC: both halves use the same grades. If tasks of the first pass were graded again with the covering note (load.py), the first pass's numbers are made anew from the full run's data (<full>/first/) and the rules are asked of the old ones too ("held_as_it_was").
Since 2026-12-12 'no human effort needed' also asks that no mistake that matters was confirmed (additions, 05:35). The finding about the level was made and its rule fixed with the judges' word alone, so it is asked of that ('nothing'); 'none' gives the stricter measure beside it.
The later tasks come only from occupations with at least two computer tasks, and more often from those with many.
Findings that rest on GDPval's requests (how hard the AI's mistakes are to find, how our judges treat flawed work by their own model, documents against calculations for professionals) cannot be tested this way, because there is no new work on those requests."""
import json, pathlib, shutil, subprocess, sys, numpy as np, pandas as pd, core as C
H = pathlib.Path(__file__).resolve().parent; SEEN = set(json.loads((H / 'seen_0816.json').read_text())); SIX = ('record', 'calc', 'draw', 'judge', 'plan', 'write')
LATE = "import json, sample as S, runpy, sys; seen = set(json.load(open('seen_0816.json'))); S.ORDER = [i for i in S.ORDER if int(i) not in seen]; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name='__main__')"
PLAIN = "import runpy, sys; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name='__main__')"


def codes(X):
    """the codes of GDPval's mistakes that fit the gradings in this folder (recode.py)"""
    g = pd.read_csv(X / 'pieces.csv', low_memory=False); return H.parent / ('data/gdp2' if ((g.layer == 'gdpval') & (g.grading == 3)).any() and not (X / 'MEANINGLESS').exists() else 'data/gdp')


def part(X, name, keep, run):
    """a folder with only the everyday assignments that keep(id) lets through; everything else stays. The two programs run on it unchanged"""
    Y = X / name; Y.mkdir(exist_ok=True)
    for f in ('pieces.csv', 'times.csv', 'mistakes.csv', 'kinds.csv', *(['fix.csv'] if (X / 'fix.csv').exists() else [])): t = pd.read_csv(X / f, low_memory=False); t[(t.layer != 'everyday') | t.id.map(keep)].to_csv(Y / f, index=False)
    for f in ('outside_pieces.csv', 'gdpkinds_A.csv', 'gdpkinds_B.csv'): shutil.copy(X / f, Y / f)
    for p in ('more.py', 'horizon.py'):
        r = subprocess.run([sys.executable, '-W', 'ignore', '-c', run, p, str(Y), *([str(codes(X))] if p == 'more.py' else [])], cwd=H, capture_output=True, text=True); (Y / (p + '.txt')).write_text(r.stdout + r.stderr); assert r.returncode == 0, (p, r.stderr[-500:])
    return Y


def own(folder, late):
    """what the two programs do not give: the level, mistakes by kind of work, and pay"""
    import sample as S
    keep = S.ORDER; S.ORDER = [i for i in keep if int(i) not in SEEN] if late else keep; d = S.Data(folder); S.ORDER = keep; E = d.E[d.E.left.notna()]; W = C.cluster_draws(E.occ, k=95).astype(float); o = E.groupby('occ').agg(matter=('matter', 'mean'), wage=('wage', 'first')).dropna(); b = C.pair_boot(C.spearman, o.matter, o.wage, k=96)
    return dict(n=len(E), occupations=int(E.occ.nunique()), nothing=dict(est=float(E.said.mean()), ci=C.ci(C.wmean(E.said, W))), none=dict(est=float(E.none.mean()), ci=C.ci(C.wmean(E.none, W))), n_matter=dict(est=float(E.n_matter.mean()), ci=C.ci(C.wmean(E.n_matter, W))), kinds={k: float(E[E.kind == k].n_matter.mean()) for k in SIX}, pay=dict(est=C.spearman(o.matter, o.wage), ci=C.ci(b), n=len(o)))


p = lambda x: f'{100 * x:.0f}%'
def s(x, f='+.1f'): t = f'{x:{f}}'; return (t if float(t) else t.lstrip('+-')).replace('-', chr(0x2212))      # a true minus, and no sign before a zero
def ci(c, f='.1f', k=1): return f'{s(k * c[0], f)} to {s(k * c[1], f)}'
def overlap(a, b): return a[0] <= b[1] and b[0] <= a[1]
# each: (name, the finding, what is shown, the numbers of one half as text, the rule; a = first pass, b = later tasks, each with own, more, horizon)
LIST = [
 ('level', 'Our judges say of about three in four assignments that nothing is left to do', lambda r: f"{p(r['own']['nothing']['est'])} ({ci(r['own']['nothing']['ci'], '.0f', 100)})", lambda a, b: abs(a['own']['nothing']['est'] - b['own']['nothing']['est']) < .04, 'the two shares differ by less than 4 points'),
 ('kinds', 'Records and forms come back with the fewest mistakes that matter and documents with the most', lambda r: f"{r['own']['kinds']['record']:.1f} and {r['own']['kinds']['write']:.1f} per piece", lambda a, b: min(b['own']['kinds'], key=b['own']['kinds'].get) == 'record' and max(b['own']['kinds'], key=b['own']['kinds'].get) == 'write', 'the same two kinds are at the ends of the six'),
 ('documents', 'Documents have more of them than calculations of the same size, in jobs with the same preparation', lambda r: f"{s(r['more']['write_calc']['at_same_size']['est'])} ({ci(r['more']['write_calc']['at_same_size']['ci'])})", lambda a, b: b['more']['write_calc']['at_same_size']['ci'][0] > 0, 'the interval lies above zero'),
 ('reasoning', 'Where documents go wrong, it is most often in the reasoning or the advice', lambda r: f"{p(r['more']['mix_by_kind']['write']['share']['reasoning or advice'])} of the mistakes", lambda a, b: max(b['more']['mix_by_kind']['write']['share'], key=b['more']['mix_by_kind']['write']['share'].get) == 'reasoning or advice', 'it is the most common of the six types'),
 ('hours', 'Mistakes grow about in proportion to the hours', lambda r: f"to the power of {r['more']['grow']['everyday']['power']:.1f} ({ci(r['more']['grow']['everyday']['ci'])})", lambda a, b: .8 <= b['more']['grow']['everyday']['power'] <= 1.25, 'the power is between 0.8 and 1.25'),
 ('half', 'Half of the pieces are free of them at about 13 hours of work', lambda r: f"{r['horizon']['half']['everyday']['half']['est']:.0f} hours ({ci(r['horizon']['half']['everyday']['half']['ci'], '.0f')})", lambda a, b: overlap(a['horizon']['half']['everyday']['half']['ci'], b['horizon']['half']['everyday']['half']['ci']), 'the two intervals overlap'),
 ('family', 'The job family says less than a third of what the size and kind of the product say about the number of mistakes', lambda r: f"{p(max(0, r['more']['look_at']['n_matter']['family']))} against {p(r['more']['look_at']['n_matter']['kind and size'])} of the differences", lambda a, b: b['more']['look_at']['n_matter']['family'] < b['more']['look_at']['n_matter']['kind and size'] / 3, 'family below a third of size and kind'),
 ('exposure', 'GPT-4\'s exposure score says next to nothing about it', lambda r: f"{p(max(0, r['more']['look_at']['n_matter']['exposure']))} of the differences", lambda a, b: b['more']['look_at']['n_matter']['exposure'] < .04, 'below 4%'),
 ('preparation', 'At the same size, each step of preparation (job zone) adds mistakes', lambda r: f"{s(r['more']['prep']['n_matter']['at_same_size']['est'], '+.2f')} ({ci(r['more']['prep']['n_matter']['at_same_size']['ci'], '.2f')})", lambda a, b: b['more']['prep']['n_matter']['at_same_size']['ci'][0] > 0, 'the interval lies above zero'),
 ('pay', 'Work in better-paid occupations has one more often', lambda r: f"rank correlation {s(r['own']['pay']['est'], '.2f')} ({ci(r['own']['pay']['ci'], '.2f')})", lambda a, b: b['own']['pay']['ci'][0] > 0, 'the interval lies above zero'),
 ('workers', 'Job families in which workers could use more of another AI\'s answers have more work without one', lambda r: f"rank correlation {s(r['more']['human']['clean']['rho'], '.2f')} ({ci(r['more']['human']['clean']['ci'], '.2f')}; {r['more']['human']['clean']['families']} families)", lambda a, b: b['more']['human']['clean']['ci'][0] > 0, 'the interval lies above zero'),
 ('start', 'Records, forms and calculations of up to a day are safe to start with; documents, plans and reviews of more than a day are not', lambda r: f"{p(r['more']['start']['easy']['clean'])} and {p(r['more']['start']['hard']['clean'])} without a mistake that matters", lambda a, b: b['more']['start']['easy']['clean'] >= .85 and b['more']['start']['hard']['clean'] < .5, 'at least 85%, and less than half')]


def main(X, X1):
    import sample as S
    rd = lambda f, n: json.loads((f / n).read_text()); get = lambda f, late: dict(own=own(f, late), more=rd(f, 'more.json'), horizon=rd(f, 'horizon.json')); Y = part(X, 'after', lambda i: i not in SEEN, LATE); old = a = get(X1, False); g = pd.read_csv(X / 'pieces.csv', low_memory=False); n = 0
    ids = set(S.Data(X1).E.id); n = int(((g.layer == 'everyday') & (g.grading == 3) & g.id.isin(ids)).sum())
    if n: a = get(part(X, 'first', lambda i: i in ids, PLAIN), False)
    b = get(Y, True); out = dict(n=dict(first=a['own']['n'], after=b['own']['n'], occupations_after=b['own']['occupations'], first_graded_again=n), rows=[])
    for k, t, f, rule, words in LIST: out['rows'].append(dict(name=k, finding=t, rule=words, first=f(a), after=f(b), first_as_it_was=f(old), first_holds=bool(rule(a, a)), holds=bool(rule(a, b)), held_as_it_was=bool(rule(old, b))))
    out['held'] = sum(r['holds'] for r in out['rows']); out['held_as_it_was'] = sum(r['held_as_it_was'] for r in out['rows']); out['tested'] = len(LIST); out['failed'] = [r['name'] for r in out['rows'] if not r['holds']]; out['own'] = dict(first=a['own'], after=b['own']); (X / 'again.json').write_text(json.dumps(out, indent=1, default=float)); print(out['n'], out['held'], 'of', out['tested'], 'hold;', out['held_as_it_was'], 'with the first pass graded as it was')
    for r in out['rows']: print('holds ' if r['holds'] else 'FAILS ', '' if r['first_holds'] else '(not even in the first pass) ', r['name'], '|', r['first'], '|', r['after'], '' if r['first'] == r['first_as_it_was'] else f"| was {r['first_as_it_was']}")


if __name__ == '__main__':
    if sys.argv[1] == '--only-list': [print(f'{i}. {t}. Rule: {w}.') for i, (_, t, _, _, w) in enumerate(LIST, 1)]
    else: main(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
