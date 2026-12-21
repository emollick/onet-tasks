"""An independent recount: every number the map shows for a task, worked out again from the graders' original answers in the task's archive, without any code of the run or of the site.
usage: recount.py raw [e|h] [workers]   reads the archives, writes raw_<k>.jsonl (goes on where it stopped, and reads again what has changed)
       recount.py all <site folder>      compares with data/results.json and with the tables for download, and prints what differs. Minutes may differ where an attempt was cut off and went on (the site adds the earlier goes)"""
import json, sys, os, io, tarfile, subprocess, pathlib, statistics as st, multiprocessing as mp
P = pathlib.Path('/mnt/shared'); HERE = pathlib.Path('/home/study/recount'); RUN = dict(e='run2', h='run3')
WANT = {'real/run.json', *(f'real/g3/{n}.json' for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3', 't1', 't2', 't3')), 'real/g3/clean', *(f'a/hours/{n}.json' for n in (1, 2, 3)), 'a/key/guide.json', 'a/key/card.json', 'version.json'}


def read(a):
    k, i = a; f = P / RUN[k] / 't' / f'{i}.tar.zst'; got = {}
    try:
        p = subprocess.Popen(['zstd', '-dc', str(f)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        with tarfile.open(fileobj=p.stdout, mode='r|') as t:
            for m in t:
                n = m.name.split('/', 1)[1] if '/' in m.name else ''
                if n in WANT: got[n] = t.extractfile(m).read().decode()
        p.wait()
    except Exception as e: return dict(id=i, k=k, err=repr(e)[:200])
    J = lambda n: json.loads(got[n]) if n in got else None; c = J('real/g3/c.json'); run = J('real/run.json'); T = [J(f'real/g3/t{n}.json') for n in (1, 2, 3)]; H = [J(f'a/hours/{n}.json') for n in (1, 2, 3)]; V = [J(f'real/g3/j{n}.json') for n in (1, 2, 3)]
    return dict(id=i, k=k, size=f.stat().st_size, at=f.stat().st_mtime, secs=run and run['secs'], models=run and run.get('models'), mistakes=c and [[x['what'], bool(x['matters'])] for x in c['mistakes']], better=[v and v['better'] for v in V], hours=[h and h['hours'] for h in H],
                time=[t and [t['left'], [x['minutes'] for x in t['todo']], t['reading']] for t in T], msg='with the message' in got.get('real/g3/clean', ''), title=(J('a/key/guide.json') or J('a/key/card.json') or {}).get('title'), reports=[len((J(f'real/g3/i{n}.json') or {}).get('mistakes', [])) for n in (1, 2)], upheld=c and sum(bool(x['real']) for x in c['rulings']))


def raw(k, n):
    out = HERE / f'raw_{k}.jsonl'; had = {r['id']: r.get('at') for r in map(json.loads, out.read_text().splitlines())} if out.exists() else {}; R = json.load(open('/home/study/v/data/results.json'))[k]; now = {e.name.split('.')[0]: e.stat().st_mtime for e in os.scandir(P / RUN[k] / 't') if e.name[0].isdigit()}; ids = [i for i in R if had.get(i) != now.get(i)]; print(k, len(ids), 'to read', flush=True)
    with mp.Pool(n) as pool, out.open('a') as f:
        for c, r in enumerate(pool.imap_unordered(read, [(k, i) for i in ids], chunksize=4), 1):
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
            if c % 250 == 0: f.flush(); print(k, c, flush=True)
    print(k, 'done', flush=True)


if __name__ == '__main__' and sys.argv[1] == 'raw':
    os.nice(10)
    for k in (sys.argv[2] if len(sys.argv) > 2 else 'eh'): raw(k, int(sys.argv[3]) if len(sys.argv) > 3 else 3)


def rows(k):
    """the numbers of one kind of assignment, from the raw answers and the answers that came later (shared folders time/ and fix/)"""
    R = {}; T = P / 'time' / k; later = set(os.listdir(T)) if T.exists() else set(); redo = {}
    for f in (P / 'time' / ('redo' if k == 'e' else 'redo_h')).glob('*.json'): i, n = f.stem.split('.'); redo.setdefault(i, {})[int(n)] = json.loads(f.read_text())['hours']
    fix = {}
    for n in os.listdir(P / 'fix' / k):
        if n.endswith('.json') and n[0] != '.': fix.setdefault(n.split('.')[0], []).append(n)
    from concurrent.futures import ThreadPoolExecutor; L_ = [json.loads(l) for l in (HERE / f'raw_{k}.jsonl').read_text().splitlines()]; need = [T / f"{r['id']}.{w}.json" for r in L_ if not r.get('err') for w, full in (('hours', all(x is not None for x in r['hours'])), ('real', all(r['time']))) if not full and f"{r['id']}.{w}.json" in later] + [P / 'fix' / k / n for v in fix.values() for n in v]
    with ThreadPoolExecutor(24) as ex: TXT = dict(zip(need, ex.map(lambda q: q.read_text(), need)))
    for l in (HERE / f'raw_{k}.jsonl').read_text().splitlines():
        r = json.loads(l); i = r['id']
        if r.get('err'): R[i] = r; continue
        H = r['hours'] if all(x is not None for x in r['hours']) else [x['hours'] for x in json.loads(TXT[T / f'{i}.hours.json'])['votes']] if f'{i}.hours.json' in later else None
        if H is None: R[i] = dict(err='no hours'); continue
        for n, v in redo.get(i, {}).items(): H[n] = v
        h = sorted(H)[1]; V = r['time'] if all(r['time']) else [[x['left'], [y['minutes'] for y in x['todo']], x['reading']] for x in json.loads(TXT[T / f'{i}.real.json'])['votes']] if f'{i}.real.json' in later else None
        if V is None: R[i] = dict(err='no time'); continue
        cost = lambda v: 0 if v[0] == 'nothing' else 60 * h if v[0] == 'start again' else min(60 * h, sum(v[1])); left = sorted(map(cost, V))[1]; B = [t for t, m in r['mistakes'] if m]; how = 'judges'
        if left == 0 and B:
            how = 'fix'; F = None
            for n in fix.get(i, []):
                q = json.loads(TXT[P / 'fix' / k / n])
                if q['mistakes'] == B: F = q['votes']
            if not F: R[i] = dict(err='no minutes for a confirmed mistake'); continue
            left = sorted(min(60 * h, sum(x['minutes'] for x in v['fixes'])) for v in F)[1]
        R[i] = dict(matter=len(B), better=sorted(r['better'])[1], hours=h, slips=len(r['mistakes']) - len(B), left=left, none=sum(v[0] == 'nothing' for v in V), reading=sorted(v[2] for v in V)[1], secs=r['secs'], how=how, msg=r['msg'], models=r['models'], title=r['title'], at=r['at'])
    return R


def compare(site):
    S = json.load(open(pathlib.Path(site) / 'data/results.json')); all_ = {}
    for k in 'eh':
        R = rows(k); L = S[k]; bad = {}; print(f'\n{k}: {len(L)} on the map, {len(R)} counted again; without a recount:', [i for i in L if i not in R][:5], {i: R[i]['err'] for i in L if i in R and 'err' in R[i]})
        for i, x in L.items():
            r = R.get(i)
            if not r or 'err' in r: continue
            for name, a, b in (('matter', x[0], r['matter']), ('better', x[1], r['better']), ('hours', x[6], r['hours']), ('slips', x[7], r['slips']), ('left', x[8], r['left']), ('none', x[9], r['none']), ('reading', x[10], r['reading']), ('minutes', x[5], r['secs'] / 60)):
                if abs(a - b) > (.051 if name != 'minutes' else .06): bad.setdefault(name, []).append((i, a, round(b, 2)))
            if r['models'] != ['claude-opus-5-6']: bad.setdefault('models', []).append((i, r['models']))
        for n, v in bad.items(): print('  differs:', n, len(v), v[:12])
        if not bad: print('  nothing differs')
        G = [r for i, r in R.items() if i in L and 'err' not in r]; n = len(G); H = sum(r['hours'] for r in G); Lf = sum(r['left'] for r in G) / 60; sv = [max(0, r['hours'] - r['left'] / 60) for r in G]; all_[k] = G
        print(f"  no effort {100 * sum(r['left'] == 0 for r in G) / n:.2f}% ({sum(r['left'] == 0 for r in G)}), left {60 * Lf / n:.2f} min a task, hours {H:.0f}, left {Lf:.0f} h, saved {100 * (1 - Lf / H):.2f}%, {sum(sv) / n:.2f} h a task, reading {sum(r['reading'] for r in G) / 60:.0f} h, mistakes {sum(r['matter'] for r in G) / n:.3f}, better {sum(r['better'] for r in G) / n:.2f}, middle hours {st.median(r['hours'] for r in G)}, with the message {sum(r['msg'] for r in G)}, minutes by the third question {sum(r['how'] == 'fix' for r in G)}")
    return all_


if __name__ == '__main__' and sys.argv[1] == 'compare': compare(sys.argv[2] if len(sys.argv) > 2 else '/home/study/v')


def tables(site, all_):
    """the tables for download against the recount, and the sums on the findings page and in the key"""
    import csv; d = pathlib.Path(site) / 'data'; D = {k: {r['id']: r for r in v} for k, v in all_.items()}; bad = {}; n = 0; jobs = {}; gone = set()
    for x in csv.DictReader(open(d / 'tasks.csv', encoding='utf-8-sig')):
        for k, w in (('e', 'everyday'), ('h', 'demanding')):
            r = D[k].get(x['onet_task_id']); g = lambda c: x[f'{w}_{c}']
            if not r:
                if g('minutes_left_for_a_person') != '': bad.setdefault(w + ' in the table only', []).append(x['onet_task_id'])
                continue
            n += 1; jobs.setdefault((x['onet_soc_code'], k), []).append(r)
            for c, v in (('hours_for_a_person_from_scratch', r['hours']), ('minutes_left_for_a_person', r['left']), ('time_saved_percent', 100 * (1 - min(1, r['left'] / 60 / r['hours']))), ('judges_of_3_who_say_nothing_is_left', r['none']), ('minutes_to_read_the_work', r['reading']), ('mistakes_that_matter', r['matter']), ('harmless_slips', r['slips']), ('professionals_better_of_100', r['better'])):
                if f'{w}_{c}' not in x: gone.add(c); continue  # hidden on the site since Dec 13
                if abs(float(g(c)) - v) > .06: bad.setdefault(w + ' ' + c, []).append((x['onet_task_id'], g(c), round(v, 2)))
            if g('no_human_effort_needed') != ('yes' if r['left'] == 0 else 'no'): bad.setdefault(w + ' no effort', []).append((x['onet_task_id'], g('no_human_effort_needed'), r['left']))
            if g('graders_had_the_reply') != ('yes' if r['msg'] else 'no'): bad.setdefault(w + ' reply', []).append((x['onet_task_id'], g('graders_had_the_reply'), r['msg']))
    print('\ntasks.csv:', n, 'results compared;', {a: (len(v), v[:6]) for a, v in bad.items()} or 'nothing differs'); bad = {}; n = 0
    for x in csv.DictReader(open(d / 'jobs.csv', encoding='utf-8-sig')):
        for k, w in (('e', 'everyday'), ('h', 'demanding')):
            G = jobs.get((x['onet_soc_code'], k), []); g = lambda c: x[f'{w}_{c}']
            if int(g('tasks_tried') or 0) != len(G): bad.setdefault(w + ' tasks tried', []).append((x['job'], g('tasks_tried'), len(G)))
            if not G: continue
            n += 1; m = len(G)
            for c, v in (('minutes_left_per_task', sum(r['left'] for r in G) / m), ('time_saved_percent', 100 * (1 - sum(r['left'] for r in G) / 60 / sum(r['hours'] for r in G))), ('tasks_with_no_human_effort_needed', sum(r['left'] == 0 for r in G)), ('mistakes_per_task', sum(r['matter'] for r in G) / m), ('professionals_better_of_100', sum(r['better'] for r in G) / m)):
                if f'{w}_{c}' not in x: gone.add(c); continue
                if abs(float(g(c)) - v) > .0601: bad.setdefault(w + ' ' + c, []).append((x['job'], g(c), round(v, 3)))
    print('columns that the tables do not have:', sorted(gone) or 'none')
    print('jobs.csv:', n, 'averages of jobs compared;', {a: (len(v), v[:6]) for a, v in bad.items()} or 'nothing differs')


if __name__ == "__main__" and sys.argv[1] == "all":
    site = sys.argv[2] if len(sys.argv) > 2 else "/home/study/v"; compare(site); S = json.load(open(pathlib.Path(site) / "data/results.json")); tables(site, {k: [dict(r, id=i) for i, r in rows(k).items() if "err" not in r and i in S[k]] for k in "eh"})
