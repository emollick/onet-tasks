"""Build the tables of the paper from the run's archives.

usage: load.py cards  <out.csv>                      only what an assignment is (no grades): for coding kinds of work blind to results
       load.py tables <out dir> [--layers everyday,hard,gdpval]   pieces.csv (one row for each graded piece), mistakes.csv (one row for each confirmed mistake)
                                                            since 2026-12-11 03:30 also times.csv, todo.csv and hours.csv (time saved)
       load.py test   <out dir>                      the same tables from the trial regrading of first-round hard assignments (run1/j3), to test the programs

Since 2026-12-11 13:00: where a request wants something said in the reply, the AI's work was graded again with its covering note in the graders' folder (records with "msg"; the first ones are in s_nomsg; GDPval: paper/gdp_note and paper/gdp_note_first). The new grading is grading 1. Everything about the same piece that was judged without the note moves out of the way (MOVED): the first grading becomes 3, so that it can be set beside judges who saw no note either (sample.py, first=True), and second gradings and the hurried and sabotaged versions leave the comparisons with the careful one.
Since 2026-12-12 all of the AI's work is graded with the message at hand, and the demanding assignments that were begun after 01:00 that day have this grading only. The column msg says whether the graders had the message.

Reads /mnt/shared/run2|run3/s/<id>.tar and /mnt/shared/gdp/r; writes nothing there. Small files are copied to the local disk first because the shared folder is slow."""
import json, re, sys, tarfile, pathlib, subprocess, argparse, concurrent.futures as cf, statistics as st, csv, os
P = pathlib.Path(os.environ.get('PROJECT_FILES', '/mnt/shared')); LOCAL = pathlib.Path(os.environ.get('PAPER_LOCAL', '/home/study/paperdata')); LOCAL.mkdir(parents=True, exist_ok=True)
D = json.load(open(P / 'data/onet31.json')); TASK = {int(t['id']): t for t in D['tasks']}
NONE = {layer: {int(i) for i in d} for layer, d in zip(('everyday', 'hard'), map(json.load(open(P / 'code/noresult.json')).get, ('e', 'h')))}      # tasks that stay without a result (another model stepped in twice, or never finished)
def asked(d):
    """what the reader of the requests said about each task: yes, maybe or no (the last answer counts)"""
    f = pathlib.Path(os.environ.get('REGRADE', P / 'regrade')) / d / f'ask_{d}.jsonl'; return {int(x['id']): x['message'] for x in map(json.loads, filter(str.strip, f.read_text().splitlines()))} if f.exists() else {}


ASK = dict(everyday=asked('everyday'), hard=asked('demanding'))


def waits(layer, i, r):
    """a finished task counts only if its request wants nothing said in the reply, or if it has been graded again with the reply (since 15:05)"""
    return bool(ASK[layer]) and not r.get('msg') and ASK[layer].get(i) != 'no'


FIRST = {int(i) for i in json.load(open(os.environ.get('FIRST_ROUND', pathlib.Path(__file__).resolve().parent.parent / 'data/first_round.json')))}      # the 895 tasks of the first demanding round; every other demanding assignment was graded once, with the message at hand
FIELDS = 'id layer variant grading occ fam grade better standing grades betters matter n_matter n_mistakes reports upheld hours secs out cost tries models ext inext ans_agree ans_right ans_wrong ans_none asp title deliverable msg'.split()


def local(src, dst):
    """copy new or changed files, 16 at a time"""
    dst.mkdir(parents=True, exist_ok=True); have = {p.name: p.stat().st_mtime for p in dst.iterdir()}; there = [e for e in os.scandir(src) if e.name[0] != '.']; todo = [e for e in there if e.name not in have or e.stat().st_mtime > have[e.name] + 1]
    gone = set(have) - {e.name for e in there}; out = dst.parent / f'{dst.name}_gone'
    for n in gone: out.mkdir(exist_ok=True); (dst / n).rename(out / n)      # what the run has taken back does not count
    if gone: print(len(gone), 'local copies set aside, because the run no longer has the file:', ' '.join(sorted(gone)[:20]), flush=True)
    def one(e):
        t = dst / ('.' + e.name); t.write_bytes(pathlib.Path(e.path).read_bytes()); os.utime(t, (e.stat().st_mtime,) * 2); t.rename(dst / e.name)
    with cf.ThreadPoolExecutor(16) as ex: list(ex.map(one, todo))
    return len(todo)


def mirror(src, dst, keep):
    """a local copy of the small files below src for which keep(path below src) is true, read 32 at a time. Only new or changed files are read again, and a file that is gone there goes here as well. (Until 2026-12-12, 20:00 UTC, the whole folder was packed anew each time, one file after the other, which took more than ten minutes)"""
    def walk(d, top): return [(os.path.relpath(os.path.join(r, f), top), os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs]
    with cf.ThreadPoolExecutor(32) as ex:
        top = list(os.scandir(src)); there = {n: q for n, q in [x for l in ex.map(lambda e: walk(e.path, src) if e.is_dir() else [(e.name, e.path)], top) for x in l] if keep(n)}; st = dict(zip(there, ex.map(lambda q: (lambda z: (z.st_size, z.st_mtime))(os.stat(q)), there.values())))
        have = {n: (z.st_size, z.st_mtime) for n, q in walk(dst, dst) for z in [os.stat(q)]} if dst.exists() else {}; todo = [n for n, (b, m) in st.items() if n not in have or have[n][0] != b or abs(have[n][1] - m) > 1]
        for n in set(have) - set(there): (dst / n).unlink()
        def one(n): t = dst / n; t.parent.mkdir(parents=True, exist_ok=True); w = t.with_name('.' + t.name); w.write_bytes(pathlib.Path(there[n]).read_bytes()); os.utime(w, (st[n][1],) * 2); w.rename(t)
        list(ex.map(one, todo))
    for r, ds, fs in os.walk(dst, topdown=False):
        if not os.listdir(r): os.rmdir(r)      # a folder is there only if it has files, as in an archive of files
    return len(there), len(todo)


def rec(tar):
    with tarfile.open(tar) as t:
        for m in t:
            if m.name.lstrip('./') == 'rec.json': return json.loads(t.extractfile(m).read())


mid = lambda x: sorted(x)[len(x) // 2]
MOVED = {1: 3, 2: 4, 0: -4, -1: -3}; AGAIN = set()      # AGAIN: everyday tasks that were graded again


def first_of(run, f, r):
    """the first grading of a task that was graded again with the note, or None"""
    q = LOCAL / f'{run}_nomsg' / f.name; return rec(q) if r.get('msg') and q.exists() else None


def row(i, layer, variant, grading, g, base):
    """g: votes, mistakes ([what, matters, kind]) and, for the first grading, reports, upheld, right"""
    gr = [v['grade'] for v in g['votes']]; be = [v['better'] for v in g['votes']]; n = sum(bool(m[1]) for m in g['mistakes']); r = [x[0] for x in g.get('right') or []]
    return dict(base, id=i, layer=layer, variant=variant, grading=grading, grade=mid(gr), better=mid(be), standing=100 - mid(be), grades=' '.join(map(str, gr)), betters=' '.join(map(str, be)), matter=int(n > 0), n_matter=n, n_mistakes=len(g['mistakes']),
                reports=g.get('reports'), upheld=g.get('upheld'), ans_agree=r.count('agrees'), ans_right=r.count('differs, and the work is right'), ans_wrong=r.count('differs, and the work is wrong'), ans_none=r.count('not given'), asp=' '.join(str(mid([v['asp'][k] for v in g['votes']])) for k in range(len(g['votes'][0]['asp']))))


def from_dir(q):
    """the same from a folder of six files"""
    J = {}
    for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3'):
        f = q / f'{n}.json'
        if not f.exists(): return None
        J[n] = json.loads(f.read_text())
    import importlib.util; S = {'better': 1, 'about the same': 0, 'worse': -1}; A = [k for k in J['j1'] if isinstance(J['j1'][k], str) and J['j1'][k] in S]
    return dict(votes=[dict(grade=J[j]['grade'], better=J[j]['better'], asp=[S[J[j][a]] for a in A]) for j in ('j1', 'j2', 'j3')], mistakes=[[m['what'], int(m['matters']), m['kind']] for m in J['c']['mistakes']],
                right=[[a['result'], a['why']] for a in J['c'].get('answers', [])], reports=len(J['i1']['mistakes']) + len(J['i2']['mistakes']), upheld=sum(x['real'] for x in J['c']['rulings']))


def onet(run, layer, rows, bad, skip=()):
    print(layer, 'copied', local(P / run / 's', LOCAL / run), flush=True)
    if (P / run / 's_nomsg').exists(): print(layer, 'first gradings copied', local(P / run / 's_nomsg', LOCAL / f'{run}_nomsg'), flush=True)
    for f in sorted((LOCAL / run).glob('*.tar')):
        try: r = rec(f)
        except Exception as e: bad.append((f.name, repr(e)[:80])); continue
        i = r['id']; t = TASK[i]; other = [m for m in (r.get('models') or []) if 'claude-opus-5-6' not in m]
        if i in NONE[layer]: bad.append((i, 'stays without a result (code/noresult.json)')); continue
        if other: bad.append((i, 'another model took part: ' + ','.join(other))); continue
        if waits(layer, i, r): bad.append((i, 'waits for the grading with the note: the request says ' + ASK[layer].get(i, 'nothing yet'))); continue
        base = dict(occ=t['occ'], fam=t['occ'][:2], hours=r['hours'], secs=r['secs'], out=r['out'], cost=r.get('cost'), tries=r.get('tries'), models=' '.join(r.get('models') or []), ext=' '.join(r['ext']), inext=' '.join(r['inext']), title=r['title'], deliverable=r['deliv'])
        new = bool(r.get('msg')); r0 = first_of(run, f, r)
        if new and r0 is None and (layer == 'everyday' or i in FIRST): bad.append((i, 'graded again, but the first grading is not there'))
        if new and layer == 'everyday': AGAIN.add(i)
        rows.append((row(i, layer, 'careful', 1, r, dict(base, msg=int(new))), r['mistakes'])); tw = r.get('twins') or {}; base['msg'] = 0
        if r0: rows.append((row(i, layer, 'careful', 3, r0, base), r0['mistakes']))
        for k, v, g in (('again', 'careful', 2), ('weak', 'hurried', 1), ('doctored', 'sabotaged', 1)):
            if k in tw: rows.append((row(i, layer, v, MOVED[g] if new else g, tw[k], base), tw[k]['mistakes']))
        if r.get('planted'): (LOCAL / 'planted').mkdir(exist_ok=True); (LOCAL / 'planted' / f'{layer}_{i}.json').write_text(json.dumps(dict(planted=r['planted'], found=(tw.get('doctored') or {}).get('mistakes'), before=(r0 or r)['mistakes'])))


NAME = dict(human='professional', real='claude-opus-5-6', op45='claude-opus-4-5', op47='claude-opus-4-7')

# ---- time saved (judge4.py): three estimates of a person's hours, made without sight of any work, and three judgments of what is left to do
TF = 'id layer variant grading occ person hours3 left lefts nothing again reading saved none'.split(); VAR = dict(real='careful', again='careful', weak='hurried', doctored='sabotaged')


def clock(votes, hours):
    """votes: [{left, todo: [[what, minutes], ..], reading}] x 3, hours: three numbers -> the numbers of one piece, as judge4.settle works them out"""
    h = st.median(hours); m = [0 if v['left'] == 'nothing' else h * 60 if v['left'] == 'start again' else min(h * 60, sum(x[1] for x in v['todo'])) for v in votes]; k = st.median(m)
    return dict(person=h, hours3=' '.join(f'{x:g}' for x in hours), left=round(k, 2), lefts=' '.join(f'{x:g}' for x in m), nothing=sum(v['left'] == 'nothing' for v in votes), again=sum(v['left'] == 'start again' for v in votes), reading=st.median(v['reading'] for v in votes), saved=round(1 - k / (h * 60), 5), none=int(k == 0))


def times(out, code=None):
    """times.csv (one row for each piece with both answers), todo.csv (each thing a judge wants done), hours.csv (every set of three estimates, with the author's one)"""
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True); L = LOCAL / 'time'; L.mkdir(exist_ok=True); Z = P / 'time'; new = sum(local(Z / d, L / d) for d in ('e', 'h', 'gdp', 'hours') if (Z / d).exists()); print('time answers copied', new, flush=True); rows, todo, hrs, odd = [], [], [], 0
    fix = lambda v: dict(left=v['left'], todo=[[x['what'], x['minutes']] if isinstance(x, dict) else x for x in v['todo']], reading=v['reading'], why=v.get('why', ''))
    J = lambda f: json.loads(f.read_text()) if f.exists() else None; H = {}
    REDO = {}; [REDO.setdefault((a, int(f.name.split('.')[0])), {}).__setitem__(int(f.name.split('.')[1]), json.loads(f.read_text())['hours']) for a, d in (('everyday', 'redo'), ('hard', 'redo_h')) for f in (Z / d).glob('*.*.json')]      # an estimate that had come from another model was asked for again: task, which of the three (from 0)
    def add(i, layer, variant, grading, occ, votes, hours):
        if not votes or not hours: return
        V = [fix(v) for v in votes]; rows.append(dict(clock(V, hours), id=i, layer=layer, variant=variant, grading=grading, occ=occ)); todo.extend([i, layer, variant, grading, k + 1, v['left'], x[0], x[1]] for k, v in enumerate(V) for x in (v['todo'] or [['', '']]))
    for run, layer, d in (('run2', 'everyday', 'e'), ('run3', 'hard', 'h')):
        for f in sorted((LOCAL / run).glob('*.tar')) if (LOCAL / run).exists() else []:
            try: r = rec(f)
            except Exception: continue
            i = r['id']; occ = TASK[i]['occ']
            if i in NONE[layer] or any('claude-opus-5-6' not in m for m in (r.get('models') or [])) or waits(layer, i, r): continue
            h = [x[0] for x in r['person']] if r.get('person') else [x['hours'] for x in (J(L / d / f'{i}.hours.json') or dict(votes=[]))['votes']]
            for k, x in (REDO.get((layer, i), {}) if h else {}).items(): h[k] = x
            if h: hrs.append([i, layer, occ, r['hours'], *h])
            new = bool(r.get('msg')); r0 = first_of(run, f, r)
            for v, (name, g) in dict(real=('careful', 1), again=('careful', 2), weak=('hurried', 1), doctored=('sabotaged', 1)).items():
                a = (r if v == 'real' else (r.get('twins') or {}).get(v) or {}).get('time'); q = J(L / d / f'{i}.{v}.json')
                if q and code and q.get('code') != code: odd += 1; q = None
                if new and v == 'real': add(i, layer, name, 1, occ, a, h); add(i, layer, name, 3, occ, (r0 or {}).get('time') or (q or {}).get('votes'), h); continue      # the answers in the shared folder time/ belong to the first grading
                add(i, layer, name, MOVED[g] if new else g, occ, a or (q or {}).get('votes'), h)
    code_ = {x['title']: c for c, x in D['occ'].items()}; code_['Buyers and Purchasing Agents'] = '13-1023.00'; S = {int(x['id']): code_[x['occ']] for x in json.load(open(P / 'code/gdpval.json'))}
    for i, occ in S.items():
        h = [x['hours'] for x in (J(L / 'hours' / f'{i}.json') or dict(votes=[]))['votes']]
        if h: hrs.append([i, 'gdpval', occ, '', *h])
        for v, name in NAME.items():
            q = J(L / 'gdp' / f'{i}.{v}.json')
            if q and code and q.get('code') != code: odd += 1; q = None
            if (N := note_dir(i, v)): add(i, 'gdpval', name, 1, occ, [J(N[1] / f't{k}.json') for k in (1, 2, 3)], h); q = J(N[0] / 'time.json') if N[0] else q
            if q: add(i, 'gdpval', name, 3 if N else 1, occ, q['votes'], h)
    with open(out / 'times.csv', 'w', newline='') as f: w = csv.DictWriter(f, TF); w.writeheader(); w.writerows(rows)
    with open(out / 'todo.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow('id layer variant grading judge left what minutes'.split()); w.writerows(todo)
    with open(out / 'hours.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow('id layer occ author h1 h2 h3'.split()); w.writerows(hrs)
    print(len(rows), 'pieces with time answers,', len(hrs), 'sets of hours,', odd, 'answers of another version left out')



NINE = ('i1', 'i2', 'c', 'j1', 'j2', 'j3', 't1', 't2', 't3')
def note_dir(i, v):
    """(first grading, new grading) of an AI's piece on a GDPval request that was graded again with the message, or None. On 2026-12-11 that was done here for the requests that want something said in the reply (paper/gdp_note), since 2026-12-12 by the run for all others (code/gdp_again.py -> regrade/gdp, copied by gdpval()); for those the first grading is None and lies where it always was"""
    a, b = (P / 'paper' / n / str(i) / v for n in ('gdp_note_first', 'gdp_note')); c = LOCAL / 'gdp_again' / str(i) / v
    if all((c / f'{k}.json').exists() for k in NINE) and (c / 'clean').exists(): return None, c
    return (a, b) if all((b / f'{k}.json').exists() for k in NINE) and (a / 'time.json').exists() and (a / 'j3.json').exists() else None


def before_note(rows, bad):
    """the everyday tasks that were graded once when graders could read the AI's covering note (archives in run2/t2), as grading -1"""
    if not (P / 'run2/t2').exists(): return
    print('earlier gradings copied', local(P / 'run2/t2', LOCAL / 't2'), flush=True)
    for f in sorted((LOCAL / 't2').glob('*.tar.zst')):
        i = int(f.name.split('.')[0])
        try: t = subprocess.run(['tar', '--zstd', '-xOf', str(f), f'{i}/site/rec.json'], capture_output=True, check=True).stdout; r = json.loads(t); base = dict(occ=TASK[i]['occ'], fam=TASK[i]['occ'][:2], hours=r['hours'], secs=r['secs'], out=r['out'], title=r['title'], deliverable=r['deliv']); rows.append((row(i, 'everyday', 'careful', MOVED[-1] if i in AGAIN else -1, r, base), r['mistakes']))
        except Exception as e: bad.append((f'earlier {i}', repr(e)[:80]))


def gdpval(rows, bad):
    if (P / 'regrade/gdp').exists():      # the same pieces graded again with the AI's message
        print('gdpval, graded again: files, copied', *mirror(P / 'regrade/gdp', LOCAL / 'gdp_again', lambda n: n.endswith('.json') or n.split('/')[-1] == 'clean'), flush=True)
    o = LOCAL / 'gdp'; print('gdpval: files, copied', *mirror(P / 'gdp/r', o, lambda n: n.endswith('.json') and re.search(r'/g3[^/]*/', '/' + n) is not None or n.split('/')[-1] in ('guide.json', 'run.json')), flush=True)
    code = {x['title']: c for c, x in D['occ'].items()}; code['Buyers and Purchasing Agents'] = '13-1023.00'; S = {int(x['id']): code[x['occ']] for x in json.load(open(P / 'code/gdpval.json'))}
    for d in sorted(o.iterdir()):
        g = json.loads((d / 'a/key/guide.json').read_text()) if (d / 'a/key/guide.json').exists() else {}
        for v, name in NAME.items():
            N = note_dir(d.name, v)
            for sfx, gr in ((('', 1), ('plain', 0), ('b', 2), ('note', -1)) if not N else (('new', 1), ('', 3), ('plain', -4), ('b', 4), ('note', -3))):  # 0: graded before the checker saw the worked answers; -1: graded when graders could still read the AI's covering note
                x = from_dir(N[1] if sfx == 'new' else N[0]) if N and (sfx == 'new' or sfx == '' and N[0]) else from_dir(d / v / f'g3{sfx}') if (d / v / f'g3{sfx}').exists() else None
                if sfx == 'plain' and x is None and (d / v / 'g3plain').exists(): # only the check and the judges were set aside; the inspectors' reports stayed
                    t = LOCAL / 'mix'; subprocess.run(['rm', '-rf', str(t)]); t.mkdir()
                    for n in ('i1', 'i2'): k = next((k for k in (d / v / 'g3note' / f'{n}.json', d / v / 'g3' / f'{n}.json') if k.exists()), None); (t / f'{n}.json').write_bytes(k.read_bytes()) if k else None  # an AI piece's first reports lie in g3note
                    for f in (d / v / 'g3plain').glob('*.json'): (t / f.name).write_bytes(f.read_bytes())
                    x = from_dir(t)
                if not x: continue
                run = json.loads((d / v / 'run.json').read_text()) if (d / v / 'run.json').exists() else {}
                rows.append((row(int(d.name), 'gdpval', name, gr, x, dict(occ=S[int(d.name)], fam=S[int(d.name)][:2], hours=g.get('expert_hours'), secs=run.get('secs'), out=run.get('out'), cost=run.get('cost'), title=g.get('title'), deliverable=g.get('deliverable'), msg=int(sfx == 'new'))), x['mistakes']))


def write(rows, bad, out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    with open(out / 'pieces.csv', 'w', newline='') as f: w = csv.DictWriter(f, FIELDS, extrasaction='ignore'); w.writeheader(); w.writerows(r for r, _ in rows)
    with open(out / 'mistakes.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow('id layer variant grading occ n matters kind what'.split())
        for r, M in rows: w.writerows([r['id'], r['layer'], r['variant'], r['grading'], r.get('occ'), k + 1, m[1], m[2] if len(m) > 2 else '', m[0]] for k, m in enumerate(M))  # two mistakes of one early grading (task 10079, grading -1) have no kind
    with open(out / 'left_out.csv', 'w', newline='') as f: csv.writer(f).writerows([('what', 'why'), *bad])
    print(len(rows), 'graded pieces,', sum(len(m) for _, m in rows), 'confirmed mistakes,', len(bad), 'left out')


def complete(out):
    """an assignment counts as finished when the questions about time have been answered too: one that has grades and no such answers goes to left_out.csv"""
    out = pathlib.Path(out); T = {(x['id'], x['layer']) for x in csv.DictReader(open(out / 'times.csv')) if x['variant'] == 'careful' and x['grading'] == '1' and x['none'] != ''}; mine = lambda x: x['layer'] in ('everyday', 'hard') and x['variant'] == 'careful' and x['grading'] == '1'
    miss = {(x['id'], x['layer']) for x in csv.DictReader(open(out / 'pieces.csv')) if mine(x)} - T
    if miss:
        for n in ('pieces.csv', 'mistakes.csv'):
            with open(out / n, newline='') as f: q = csv.DictReader(f); rows = [x for x in q if (x['id'], x['layer']) not in miss]; F_ = q.fieldnames
            with open(out / n, 'w', newline='') as f: w = csv.DictWriter(f, F_); w.writeheader(); w.writerows(rows)
        with open(out / 'left_out.csv', 'a', newline='') as f: csv.writer(f).writerows((f'{l} {i}', 'no answers about time') for i, l in sorted(miss))
    print(len(miss), 'assignments with grades and without answers about time, left out')


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('what'); a.add_argument('out'); a.add_argument('--layers', default='everyday,hard,gdpval'); A = a.parse_args(); rows, bad = [], []
    if A.what == 'cards':
        n = 0
        with open(A.out, 'w', newline='') as f:
            w = csv.writer(f); w.writerow('id layer occ title summary deliverable'.split())
            for run, layer in (('run2', 'everyday'), ('run3', 'hard')):
                if not (P / run / 's').exists(): continue
                local(P / run / 's', LOCAL / run)
                for q in sorted((LOCAL / run).glob('*.tar')): r = rec(q); w.writerow([r['id'], layer, TASK[r['id']]['occ'], r['title'], r['sum'], r['deliv']]); n += 1
        print(n, 'cards; no grades were printed or written')
    elif A.what == 'test':
        for d in sorted((P / 'run1/j3').iterdir()):
            for v in sorted(x for x in d.iterdir() if x.is_dir()):
                for sfx, gr in (('', 1), ('b', 2)):
                    x = from_dir(v / f'g3{sfx}') if (v / f'g3{sfx}').exists() else None; i = int(d.name)
                    if x: rows.append((row(i, 'hard', dict(real='careful', weak='hurried', doctored='sabotaged').get(v.name, v.name), gr, x, dict(occ=TASK[i]['occ'], fam=TASK[i]['occ'][:2])), x['mistakes']))
        write(rows, bad, A.out)
    else:
        L = A.layers.split(',')
        if 'everyday' in L: onet('run2', 'everyday', rows, bad); before_note(rows, bad)
        if 'hard' in L and (P / 'run3/s').exists(): onet('run3', 'hard', rows, bad)
        if 'gdpval' in L: gdpval(rows, bad)
        write(rows, bad, A.out)
        times(A.out, '[checksum]'); complete(A.out)
