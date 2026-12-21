"""Which pieces of work need the third question about time (judge5.py, fix5.py)? Those where the judges left nothing to do although a mistake that matters was confirmed.
usage: fixlist.py <records root> <folder with the GDPval gradings> [out, default /mnt/shared/fix/list.json]
The order is the order of the work: what the map shows first, then the professionals' pieces and the AI's on the same requests, then the first gradings that the judges from other companies are compared with, then the older models."""
import csv, json, os, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
W = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(W)); import first, judge5 as J5, times
REC, GDP = map(pathlib.Path, sys.argv[1:3]); OUT = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else '/mnt/shared/fix/list.json'); TABLE = pathlib.Path('/mnt/shared/outside/two_judges.csv'); L = []
def open_(r): return bool(r.get('person') and r.get('time')) and not set(r.get('models') or ()) - {'claude-opus-5-6'}
def bad(r): return [x[0] for x in r['mistakes'] if x[1]]
def nothing(r): return not times.tally(r['person'], r['time'])['left']
def add(s, i, r, **more): b = bad(r); L.append(dict(set=s, id=i, key=J5.key(b), msg=int(bool(r.get('msg'))), mistakes=b, **more))
REL = {}
for k in 'eh':
    ps = sorted((REC / k).glob('*/rec.json'), key=lambda p: int(p.parent.name))
    with ThreadPoolExecutor(8) as ex: RS = list(ex.map(lambda p: json.loads(p.read_text()), ps))
    for p, r in zip(ps, RS):
        if not open_(r): continue
        REL[k, int(p.parent.name)] = r
        if nothing(r) and bad(r): add(k, int(p.parent.name), r)
def gdp(v):
    for q in sorted(GDP.glob(f'*/{v}')):
        if not all(x.exists() for x in (q / 'g3/c.json', q / 'time.json', q.parent / 'hours.json')) and not all(x.exists() for x in (q / 'c.json', q / 'time.json', q.parent / 'hours.json')): continue
        c = json.loads((q / 'c.json' if (q / 'c.json').exists() else q / 'g3/c.json').read_text()); b = [m['what'] for m in c['mistakes'] if m['matters']]
        t = times.tally([[x['hours'], ''] for x in json.loads((q.parent / 'hours.json').read_text())['votes']], [times.slim(x) for x in json.loads((q / 'time.json').read_text())['votes']])
        if not b or t['left']: continue
        told = {}  # graded with the AI's message at hand: these gradings stand in another folder (gdpget.py)
        if json.loads((q / 'time.json').read_text()).get('note'): told = dict(msg=1, g3=str(next(d for r in ('paper/gdp_note', 'regrade/gdp') if (d := pathlib.Path('/mnt/shared') / r / q.parent.name / q.name).exists())))
        L.append(dict(dict(set='gdp', id=int(q.parent.name), key=J5.key(b), msg=0, v=v, mistakes=b), **told))
gdp('human'); gdp('real')
if TABLE.exists():  # the judges from other companies saw the first grading's list of mistakes: needed where our judges, or one of theirs, left nothing to do
    have = {(x['set'], x['id'], x['key']) for x in L}
    for row in csv.DictReader(open(TABLE, encoding='utf-8')):
        i = int(row['task']); r = REL.get(('e', i))
        if not r: continue
        f = first.one('e', i) if r.get('msg') else None; r = f or r
        if bad(r) and (nothing(r) or any(row[a + '_left'] == 'nothing' for a in ('outside_1', 'outside_2', 'strong'))):
            s = 'e1' if f else 'e'
            if (s, i, J5.key(bad(r))) not in have: add(s, i, r)
    # once all everyday work has been graded with the message, their answers stand beside our newest lists of mistakes (second2.py): needed where one of them left nothing to do although a mistake that matters is on that list. The same for the demanding tasks and for the everyday ones that they judged again
    have = {(x['set'], x['id'], x['key']) for x in L}
    for k, f in (('e', TABLE), ('e', TABLE.parent / 'everyday_msg/all_tasks.csv'), ('h', TABLE.parent / 'demanding/first_round.csv')):
        for row in csv.DictReader(open(f, encoding='utf-8')) if f.exists() else []:
            i = int(row['task']); r = REL.get((k, i))
            if r and r.get('msg') and bad(r) and any(row.get(a + '_left') == 'nothing' for a in ('outside_1', 'outside_2', 'strong')) and (k, i, J5.key(bad(r))) not in have: add(k, i, r); have.add((k, i, J5.key(bad(r))))
for k in 'eh':  # the hurried and the spoiled versions, and the second gradings of the same work, which test the graders (about2.py)
    for i, r in ((i, r) for (l, i), r in REL.items() if l == k and r.get('twins') and i not in first.ASKED[k]):
        f = first.one(k, i) if r.get('msg') else None; src = f or r
        for v, x in src['twins'].items():
            if x.get('time') and bad(x) and not times.tally(src['person'], x['time'])['left']: add(k + '1' if f else k, i, dict(mistakes=x['mistakes'], msg=0), v=v)
gdp('op45'); gdp('op47')
OUT.parent.mkdir(exist_ok=True); t = OUT.with_name('.' + OUT.name + '.part'); t.write_text(json.dumps(L, ensure_ascii=False)); os.replace(t, OUT)
from collections import Counter
done = lambda x: (OUT.parent / (x['set'] if x['set'] == 'gdp' else x['set'][0]) / f"{x['id']}.{x['key']}.json").exists()
print('third question:', dict(Counter(x['set'] + (' ' + x['v'] if 'v' in x else '') for x in L)), 'with the message', sum(x['msg'] for x in L), '; answered', sum(map(done, L)), 'of', len(L))
