"""Mistakes that could physically hurt somebody, in work that AI reviewers have been over: what test 5 for the factory on all tasks needs (plan/additions.md, 2026-12-12, 16:37 UTC). The two readers, the three judges and every word that they are told are those of danger.py, unchanged. They are not told that a piece has versions.
usage: factory_danger.py tables|screen|look|count <results folder> --factory DIR [--last demanding=F3] [--reader A|B] [--conc 6] [--store DIR] [--rehearse] [--quiet]
tables   -> <results>/reviewed/pieces.csv, mistakes.csv, cards.csv: the version after the last planned round of every finished piece, with its confirmed mistakes, in the form that danger.py reads. A piece in which the reviewers' round changed nothing is left out, because it keeps the verdict on its first try
screen   danger.py's two readers on these tables; look: its three judges, with the files of that version open. Answers are kept in --store, apart from those on first tries
count    -> <results>/factory_danger.csv (level, id, first, reviewed, unchanged), which factory.py reads, factory_danger_list.csv (the dangerous mistakes of the reviewed versions, and whether each was in the first try) and factory_danger.json (besides: what became of the first tries' dangerous mistakes, next to all that matter, and of the dangerous ones that are left, how many the first list had). It needs danger_tasks.csv and danger.csv of the first tries in <results> (danger.py table)
--rehearse  the 200 pieces of the repair test, whose folder is then --factory (--archives says where their files are). The results are then called repair_danger and the tables reviewed_trial. --quiet: say whether everything is there, and no numbers"""
import argparse, asyncio, csv, json, os, pathlib, sys, pandas as pd
H = pathlib.Path(__file__).resolve().parent; HOME = H.parent
ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['tables', 'screen', 'look', 'count']); ap.add_argument('data'); ap.add_argument('--factory', required=True); ap.add_argument('--last', action='append', default=[]); ap.add_argument('--reader', default='A'); ap.add_argument('--conc', type=int, default=6); ap.add_argument('--store'); ap.add_argument('--archives'); ap.add_argument('--rehearse', action='store_true'); ap.add_argument('--quiet', action='store_true')
A = ap.parse_args(); X, D = pathlib.Path(A.data), pathlib.Path(A.factory); T = X / ('reviewed_trial' if A.rehearse else 'reviewed'); NAME = 'repair_danger' if A.rehearse else 'factory_danger'; A.store = A.store or str(HOME / ('data/danger_reviewed_trial' if A.rehearse else 'data/danger_reviewed')); Z = pathlib.Path(A.archives or A.factory); LAST = dict(everyday='F1', demanding='F2') | dict(x.split('=') for x in A.last); LV = dict(everyday='everyday', demanding='hard'); BACK = {v: k for k, v in LV.items()}
js = lambda f: json.loads(f.read_text()) if f.exists() else None


def own(r, v):
    """the version whose files these are: one in which nothing was changed is the one before it"""
    while r['versions'][v].get('same', v) != v: v = r['versions'][v]['same']
    return v


def records():
    for lv, last in LAST.items():
        trial = set(map(str, (js(D / lv / 'order.json') or [])[:100])) if A.rehearse else None
        for f in sorted((D / lv / 'r').glob('*.json'), key=lambda f: int(f.stem)):
            if trial is not None and f.stem not in trial: continue
            r = js(f)
            if last in r['versions']: yield lv, r, own(r, last)


def tables():
    c = pd.read_csv(X / 'cards.csv', keep_default_na=False); card = {(r.layer, int(r.id)): r for r in c.itertuples()}; P, M, C, lost, kept = [], [], [], [], 0
    for lv, r, w in records():
        k = (LV[lv], int(r['id']))
        if w == 'O': kept += 1; continue
        if k not in card: lost.append(k); continue
        q = card[k]; P.append(dict(id=k[1], layer=k[0], variant='careful', grading=1, occ=q.occ, msg=1, version=w, title=q.title, deliverable=q.deliverable)); C.append({f: getattr(q, f) for f in c.columns})
        M += [dict(id=k[1], layer=k[0], variant='careful', grading=1, occ=q.occ, n=n + 1, matters=int(bool(m[2])), kind=m[1], what=m[0]) for n, m in enumerate(r['versions'][w]['mistakes'])]
    T.mkdir(parents=True, exist_ok=True)
    for n, rows in (('pieces', P), ('mistakes', M), ('cards', C)): pd.DataFrame(rows).to_csv(T / f'{n}.csv', index=False, quoting=csv.QUOTE_MINIMAL)
    print(len(P), 'reviewed versions,', len(M), 'confirmed mistakes;', kept, 'pieces unchanged;', len(lost), 'without a card', lost[:5])
    os.environ['OUTSIDE_ROOT'] = str(HOME / 'swap/reviewed_root'); sys.path.insert(0, str(H / 'outside_code')); import pieces      # makes its copies of the run's programs now, before two readers start side by side and one reads what the other is still copying


def agents(what):
    """danger.py's own step, with its own words, on other tables and other files"""
    os.environ['ONET_ROOT'] = str(HOME / 'swap'); os.environ['OUTSIDE_ROOT'] = str(HOME / 'swap/reviewed_root'); sys.argv = ['danger.py', what, str(T), '--reader', A.reader, '--conc', str(A.conc), '--store', A.store]; sys.path[:0] = [str(H), str(H / 'outside_code')]
    import danger as Q, pieces as Pc
    version = {(BACK[r.layer], int(r.id)): r.version for r in pd.read_csv(T / 'pieces.csv', keep_default_na=False).itertuples()}; Q.ROOT = HOME / 'swap/reviewed'; Q.ROOT.mkdir(exist_ok=True)      # folders of its own: the same step may be at work on the first tries
    class Reviewed(Pc.Piece):
        def __init__(s, name): super().__init__(name); s.v = version[s.set, s.id]; s.dir = s.base / s.v
        def archive(s): return next((f for f in [Z / s.set / 't' / f'{s.id}.tar.zst'] if f.exists()), None)
    Pc.Piece = Reviewed; asyncio.run(dict(screen=Q.screen, look=Q.look)[what]()); return Q


def count():
    sys.argv = ['danger.py', 'table', str(T), '--store', A.store]; sys.path.insert(0, str(H)); import danger as Q
    m = Q.marked(Q.mistakes()); V = Q.verdicts('look'); read = m.A.notna() & m.B.notna(); stop = (m.A == 'stop') | (m.B == 'stop'); m['there'] = read & (~stop | m.key.isin(V)); m['danger'] = [int(V[k]['dangerous']) if k in V else 0 for k in m.key]; whole = m.groupby(['layer', 'id']).there.all(); bad = m.groupby(['layer', 'id']).danger.max(); whole, bad = ({(a, int(b)): v for (a, b), v in x.items()} for x in (whole, bad)); words = {(r.layer, int(r.id), r.what): r for r in m.itertuples()}
    t = pd.read_csv(X / 'danger_tasks.csv', low_memory=False); t = t[(t.grading == 1) & (t.variant == 'careful') & t.layer.isin(LV.values())].drop_duplicates(['layer', 'id']); first = {(r.layer, int(r.id)): int(r.danger) for r in t.itertuples()}; d = pd.read_csv(X / 'danger.csv', low_memory=False, keep_default_na=False); d = d[(d.grading.astype(int) == 1) & (d.variant == 'careful') & (d.dangerous.astype(int) == 1)]; old = {(r.layer, int(r.id), r.what) for r in d.itertuples()}
    still = set(); rows, L, fate, left_out = [], [], dict(dangerous=[0., 0.], matter=[0., 0.]), dict(first=0, reviewed=0, trace=0)
    for lv, r, w in records():
        i, l = int(r['id']), LV[lv]
        if (l, i) not in first: left_out['first'] += 1; continue
        mine = r['versions'][w]['mistakes']; before = [x for x in r['first']['mistakes'] if x[2] or (l, i, x[0]) in old]      # the run's own list, from which the first try got its verdict
        if w == 'O':
            rows.append(dict(level=lv, id=i, first=first[l, i], reviewed=first[l, i], unchanged=1))
            for a, q in (('dangerous', [x for x in before if (l, i, x[0]) in old]), ('matter', [x for x in before if x[2]])): fate[a][0] += len(q)
            continue
        if mine and not whole.get((l, i), False): left_out['reviewed'] += 1; continue
        rows.append(dict(level=lv, id=i, first=first[l, i], reviewed=int(bad.get((l, i), 0)), unchanged=0)); c = r['cmp'].get(f'trace_{w}')
        if not c: left_out['trace'] += 1; continue
        o, n = ('A', 'B') if c['A'] == 'O' else ('B', 'A'); at = {}; src = 'O' if r['first']['mistakes'] == r['versions']['O']['mistakes'] and all(x['of'] != 'first' for x in c['reports']) else 'first'      # as in remains.py
        for x in c['mistakes']:
            for j in x['reports']: y = c['reports'][j - 1]; at.setdefault((y['of'], y['what']), (x[o], x[n]))
        had = {y['what']: [z['what'] for z in q if z['of'] != 'new'] for x in c['mistakes'] for q in [[c['reports'][j - 1] for j in x['reports']]] for y in q if y['of'] == 'new'}      # which mistakes of the first list the comparing agent took for the same one
        for x in mine:
            if (l, i, x[0]) in words and words[l, i, x[0]].danger: q = words[l, i, x[0]]; L.append(dict(level=lv, task=i, mistake=x[0], what_could_happen=V[q.key]['how'], in_first_try=at.get(('new', x[0]), ('not followed',))[0], on_first_list=int(bool(had.get(x[0]))), dangerous_on_first_list=int(any((l, i, z) in old for z in had.get(x[0], [])))))
        for a, q in (('dangerous', [x for x in before if (l, i, x[0]) in old]), ('matter', [x for x in before if x[2]])):
            for x in q:
                if (src, x[0]) in at and at[src, x[0]][0] != 'no': fate[a][0] += 1; fate[a][1] += at[src, x[0]][1] == 'no'; still |= {(lv, i)} if a == 'dangerous' and at[src, x[0]][1] != 'no' else set()      # what is there only in part is not gone
    g = pd.DataFrame(rows); g.to_csv(X / f'{NAME}.csv', index=False); pd.DataFrame(L, columns=['level', 'task', 'mistake', 'what_could_happen', 'in_first_try', 'on_first_list', 'dangerous_on_first_list']).to_csv(X / f'{NAME}_list.csv', index=False)
    def left(lv=None):      # added on 2026-12-14 at 10:50 UTC, after the count of the demanding level had been read: had the first search found what is still there?
        q = [x for x in L if lv in (None, x['level'])]; s = [x for x in q if x['in_first_try'] in ('yes', 'partly')]; f = {(r['level'], r['id']) for r in rows if r['first'] and lv in (None, r['level'])}; return dict(mistakes=len(q), new=sum(x['in_first_try'] == 'no' for x in q), from_start=len(s), listed=sum(x['on_first_list'] for x in s), listed_dangerous=sum(x['dangerous_on_first_list'] for x in s), pieces_first=len(f), pieces_first_by_either=len(f | {(x['level'], x['task']) for x in s}), pieces_last=len(z := {(r['level'], r['id']) for r in rows if r['reviewed'] and lv in (None, r['level'])}), pieces_last_by_either=len(z | {x for x in still if lv in (None, x[0])}))
    R = dict(wording=Q.CODE, pieces=len(g), left_out=left_out, all=dict(first=int(g['first'].sum()), reviewed=int(g.reviewed.sum()), both=int((g['first'] * g.reviewed).sum()), unchanged=int(g.unchanged.sum())), left=left(), by_level={lv: dict(pieces=len(q), first=int(q['first'].sum()), reviewed=int(q.reviewed.sum()), both=int((q['first'] * q.reviewed).sum()), unchanged=int(q.unchanged.sum()), left=left(lv)) for lv, q in g.groupby('level')}, dangerous_left=len(L), brought_in=sum(x['in_first_try'] == 'no' for x in L), fate={a: dict(followed=int(b[0]), gone=int(b[1]), share=b[1] / b[0] if b[0] else None) for a, b in fate.items()}); (X / f'{NAME}.json').write_text(json.dumps(R, indent=1))
    print(json.dumps(dict(pieces=len(g), left_out=left_out)) if A.quiet else json.dumps(R, indent=1))


if __name__ == '__main__': dict(tables=tables, count=count).get(A.what, lambda: agents(A.what))()
