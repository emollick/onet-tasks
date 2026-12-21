"""Second gradings of everyday work that the run has finished but not yet put in place, for the early safety coding (early.sh ... ahead). The run puts them into run2 only when the last one is there, hours after the first.
usage: ahead.py <folder with pieces.csv and mistakes.csv>      the row of such a task with grading 1 becomes grading 3, and its new grading becomes grading 1
Only for tables that nobody counts from: the final tables come from load.py alone. Prints how many, no results."""
import json, pathlib, sys, pandas as pd, load as L
X = pathlib.Path(sys.argv[1]); R = L.P / 'regrade'; p, m = (pd.read_csv(X / f'{n}.csv', low_memory=False, keep_default_na=False, dtype=str) for n in ('pieces', 'mistakes')); has = set(p.id[(p.layer == 'everyday') & (p.variant == 'careful') & (p.grading == '1') & (p.msg == '1')]); there = set(p.id[(p.layer == 'everyday') & (p.variant == 'careful') & (p.grading == '1')]); new, lists, left = [], [], 0
for d in ('everyday_all', 'check'):
    if not (R / d / 's').exists(): continue
    L.local(R / d / 's', L.LOCAL / f'ahead_{d}')
    for f in sorted((L.LOCAL / f'ahead_{d}').glob('*.tar')):
        try: r = L.rec(f)
        except Exception: left += 1; continue
        i = str(r['id'])
        if i in has or i not in there: continue
        if not r.get('msg') or any('claude-opus-5-6' not in x for x in r.get('models') or []) or r['id'] in L.NONE['everyday']: left += 1; continue
        t = L.TASK[r['id']]; has.add(i); new.append(L.row(r['id'], 'everyday', 'careful', 1, r, dict(occ=t['occ'], fam=t['occ'][:2], title=r['title'], deliverable=r['deliv'], msg=1)))
        lists += [dict(id=i, layer='everyday', variant='careful', grading='1', occ=t['occ'], n=k + 1, matters=x[1], kind=x[2] if len(x) > 2 else '', what=x[0]) for k, x in enumerate(r['mistakes'])]
ids = {str(r['id']) for r in new}
for t in (p, m): w = t.id.isin(ids) & (t.layer == 'everyday') & (t.variant == 'careful') & (t.grading == '1'); t.loc[w, 'grading'] = '3'
p = pd.concat([p, pd.DataFrame(new).astype(object).where(lambda z: z.notna(), '').astype(str).reindex(columns=p.columns, fill_value='')]) if new else p; m = pd.concat([m, pd.DataFrame(lists).astype(str).reindex(columns=m.columns, fill_value='')]) if lists else m
p.to_csv(X / 'pieces.csv', index=False); m.to_csv(X / 'mistakes.csv', index=False); print(len(new), 'second gradings taken ahead,', len(lists), 'confirmed mistakes in them,', left, 'left out')
