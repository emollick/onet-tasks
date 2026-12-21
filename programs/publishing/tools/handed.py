"""The work the team of AIs handed in at the end, for a sample of tasks, as files a reader can open.
usage: handed.py take <everyday|demanding> [how many]      draw the sample and take the final files out of the archives, into hand/<level>/
       handed.py write <everyday|demanding> <repo>          stamp what imitates a real paper, write the pages, move the files into the repository
The draw is sha1('show:<level>:<task id>'), the tasks with the smallest hashes, so that anyone can repeat it."""
import csv, hashlib, json, os, pathlib, shutil, subprocess, sys, urllib.parse, concurrent.futures as cf
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import astext, names as N, stamp

PUB = pathlib.Path('/home/study/pub'); SHARED = pathlib.Path('/mnt/shared/factory')
HAND = PUB / 'hand'; WHERE = dict(everyday='run2', demanding='run3')
ROUND = {'O': 'the first try', 'F1': 'the first round of reviewers', 'F2': 'the second round of reviewers'}


def url(p): return urllib.parse.quote(str(p), safe='/')
def size(b): return f'{b / 1048576:.1f} MB' if b >= 1048576 else f'{max(1, round(b / 1024)):,} KB'
def kind(p): e = pathlib.Path(p).suffix.lower(); return N.KIND.get(e, e[1:].upper() + ' file' if e else 'file')
def flat(t): return ' '.join(str(t).split())
def inline(t): return flat(t).replace('*', r'\*').replace('_', r'\_') if '`' not in str(t) else flat(t)
def cell(t): return inline(t).replace('|', r'\|')
def put(p, t): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding='utf-8')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


def drawn(level, n):
    rows = [r for r in csv.DictReader(open(PUB.parent / 'onet-tasks/data/factory.csv')) if r['level'] == level]
    if not rows: sys.exit(f'{level} is not in data/factory.csv yet')
    by = {r['onet_task_id']: r for r in rows}
    ids = sorted(by, key=lambda i: hashlib.sha1(f'show:{level}:{i}'.encode()).hexdigest())[:n]
    return [by[i] for i in ids]


def take(level, n):
    L = drawn(level, n); out = HAND / level; out.mkdir(parents=True, exist_ok=True); done = {}
    def one(r):
        i = r['onet_task_id']; d = out / i
        if (d / 'real/sub').exists(): return i, (d / 'version.txt').read_text().strip()
        tmp = out / f'.{i}'; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
        for v in ('F2', 'F1'):
            if subprocess.run(['tar', '--zstd', '-xf', str(SHARED / level / 't' / f'{i}.tar.zst'), '-C', str(tmp), f'{i}/{v}/sub'], capture_output=True).returncode == 0:
                (d).mkdir(parents=True, exist_ok=True); shutil.rmtree(d / 'real', ignore_errors=True); (d / 'real').mkdir()
                os.replace(tmp / i / v / 'sub', d / 'real/sub'); put(d / 'version.txt', v + '\n')
                s = PUB / 'x' / WHERE[level] / i / 'a'
                if s.exists() and not (d / 'a').exists(): (d / 'a').symlink_to(s)
                shutil.rmtree(tmp, ignore_errors=True); return i, v
        shutil.rmtree(tmp, ignore_errors=True); return i, '-'
    with cf.ThreadPoolExecutor(12) as ex:
        for i, v in ex.map(one, L): done[i] = v
    put(out / 'drawn.json', json.dumps({r['onet_task_id']: dict(version=done[r['onet_task_id']], folder=r['folder'], job=r['job']) for r in L}, indent=1) + '\n')
    b = sum(p.stat().st_size for p in (out).rglob('*') if p.is_file() and not p.is_symlink())
    print(f'{level}: {len(L)} tasks, {sum(v == "-" for v in done.values())} without revised files, {b / 1e6:.1f} MB')


def found(level, i):
    """what the reading agent found in the revised files, and the file names that must carry the word "simulated" """
    p = PUB / 'screen' / f'factory_{level}' / f'{i}.json'
    f = json.loads(p.read_text()) if p.exists() else {}
    said = json.loads((PUB / 'tools/notes.json').read_text()).get(f'{"e" if level == "everyday" else "h"}{i}', {})
    want = {pathlib.PurePath(x['file']).name.lower() for x in f.get('findings', []) if x['kind'] == 'official'} | {x.lower() for x in said.get('stamp', [])}
    return f, want, said


def text_page(head, back, files, root):
    L = [f'# {head}', f'[Back]({back}). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.']
    n = 40000 if len(files) < 8 else 20000 if len(files) < 20 else 8000; total = 0
    for p in files:
        rel = p.relative_to(root); k, t = astext.text_of(p, n=n)
        if total > 400000 and k != 'none': k, t = 'none', 'Not shown here, because this page is long enough.'
        total += len(t); L.append(f'## {inline(rel)}\n\n[Open the file](output/{url(rel)}) · {kind(p)}, {size(p.stat().st_size)}\n\n' + (astext.fence(t) if k == 'code' else t))
    return '\n\n'.join(L) + '\n'


def grades(rec, v):
    g = rec['versions'].get(v) or {}
    return {k: g[k] for k in ('free', 'matter', 'slips', 'left', 'reading', 'grade', 'files', 'words') if k in g}


def write(level, repo):
    repo = pathlib.Path(repo); D = json.loads((HAND / level / 'drawn.json').read_text()); marks = 0; made = 0; same = {}
    for i, x in sorted(D.items(), key=lambda kv: int(kv[0])):
        v = x['version']; src = HAND / level / i / 'real/sub'
        if v == '-' or not src.exists():   # the round found nothing that had to be put right, so the work is still the first try, which is in jobs/ already
            rec = json.loads((SHARED / level / 'r' / f'{i}.json').read_text())
            same[i] = dict(assignment=rec['title'], job=rec['job'], task_folder=x['folder']); continue
        rec = json.loads((SHARED / level / 'r' / f'{i}.json').read_text()); f, want, said = found(level, i)
        name = pathlib.PurePath(x['folder']).name; out = repo / 'factory/work' / name
        mine = {p.name for p in src.rglob('*') if p.is_file() and p.name.lower() in want and stamp.can(p)}
        for p in src.rglob('*'):
            if p.is_file() and p.name in mine: stamp.file(p)
        marks += len(mine); note = said.get('page', '')
        shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
        os.replace(src, out / 'output'); files = sorted(p for p in (out / 'output').rglob('*') if p.is_file())
        note_md = out / 'output/note.md'; covering = note_md.read_text(encoding='utf-8', errors='replace') if note_md.exists() else ''
        show = [p for p in files if p.name != 'note.md']
        L = [f'# {inline(rec["title"])}: what the team of AIs handed in',
             f'[The task itself, and the first try]({"../" * 3}{url(x["folder"])}/) · [the team of AIs](../../README.md) · [all the folders](../README.md)',
             '> [!IMPORTANT]\n> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.' + (f' {note}' if note else ''),
             f'This is the work as it stood after {ROUND[v]}. The first try, the request and the files that came with it are on [the page of the task]({"../" * 3}{url(x["folder"])}/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables]({"../" * 3}data/factory_points.csv).',
             '## The files', ('Files' if show else 'No files') + ((' ([all of them as text](handed-in-as-text.md)):\n\n' + '\n'.join(f'- [{inline(p.relative_to(out / "output"))}](output/{url(p.relative_to(out / "output"))}) · {kind(p)}, {size(p.stat().st_size)}' + (' · marked "simulated" for this repository' if p.name in mine else '') for p in show)) if show else ' were handed in.')]
        if covering.strip(): L += ['## The covering note the AI wrote with it', covering.strip()]
        put(out / 'README.md', '\n\n'.join(L) + '\n')
        if show: put(out / 'handed-in-as-text.md', text_page('What the team of AIs handed in, as text', 'README.md', show, out / 'output'))
        put(out / 'record.json', json.dumps(dict(onet_task_id=int(i), level=level, simulated=True, assignment=rec['title'], job=rec['job'],
            the_work_here=f'after {ROUND[v]}', task_folder=x['folder'], note=note or None, grades_of_this_version=grades(rec, v), grades_of_the_first_try=grades(rec, 'O'),
            files=[dict(file=f'output/{p.relative_to(out / "output")}', bytes=p.stat().st_size, sha256=sha(p), **({'marked_simulated': True} if p.name in mine else {})) for p in files]), ensure_ascii=False, indent=1) + '\n')
        made += 1
    gone = 0   # the draw is over the tasks that have a result, so a folder whose task has left the draw goes away again
    for d in sorted((repo / 'factory/work').iterdir()):
        if d.is_dir() and (d / 'record.json').exists():
            r = json.loads((d / 'record.json').read_text())
            if r['level'] == level and str(r['onet_task_id']) not in D: shutil.rmtree(d); gone += 1
    put(repo / 'factory/work' / f'unchanged-{level}.json', json.dumps(same, indent=1) + '\n') if same else (repo / 'factory/work' / f'unchanged-{level}.json').unlink(missing_ok=True)
    put(repo / 'factory/work/README.md', index(repo))
    print(f'{level}: {made} folders written, {len(same)} tasks the round left as they were, {marks} files marked "simulated"' + (f', {gone} folders taken out again' if gone else ''))


def index(repo):
    """the page over all the folders that are there, whichever level they belong to"""
    R = []
    for d in sorted((repo / 'factory/work').iterdir()):
        if d.is_dir() and (d / 'record.json').exists(): R.append((d.name, json.loads((d / 'record.json').read_text())))
    same = {s: json.loads((repo / 'factory/work' / f'unchanged-{s}.json').read_text()) if (repo / 'factory/work' / f'unchanged-{s}.json').exists() else {} for s in ('everyday', 'demanding')}
    tot = {s: sum(1 for _, r in R if r['level'] == s) + len(same[s]) for s in ('everyday', 'demanding')}; all_ = {}
    for s in ('everyday', 'demanding'):
        try: all_[s] = sum(1 for r in csv.DictReader(open(repo / 'data/factory.csv')) if r['level'] == s)
        except OSError: all_[s] = 0
    L = [f'# What the team of AIs handed in, for {len(R)} assignments',
         '[The team of AIs](../README.md) · [front page](../../README.md)',
         'Each folder below holds the work as the team handed it in at the end: the files themselves, the covering note, and the same files as text, so that they can be read here without downloading anything. The first try, the request and the files that came with it are on the page of the task, which every folder links to.',
         '**How these tasks were drawn.** ' + ' '.join(f'{tot[s]} of the {all_[s]:,} {s} tasks.' for s in ('everyday', 'demanding') if tot[s]) +
         (f' In {sum(map(len, same.values()))} of them the team changed nothing, so {len(R)} folders are here.' if any(same.values()) else '') +
         ' They are the tasks with the smallest `sha1("show:<level>:<task id>")`, a rule anyone can repeat: `sorted(ids, key=lambda i: hashlib.sha1(f"show:{level}:{i}".encode()).hexdigest())[:150]`. '
         'Nothing about a task or its result takes part in the draw. The results of **all** the tasks are in [the tables](../../data/factory.csv); only the files are a sample, because all of them together are about 20 GB.',
         '**Everything here is simulated.** The employers, people and records are invented, and no person has checked the work or the grades. Files that could pass for a paper of a real authority carry the word "simulated"; each folder\'s `record.json` says which, with the checksums of the files as they were graded.']
    for s in ('demanding', 'everyday'):
        R2 = sorted((n, r) for n, r in R if r['level'] == s)
        if not R2: continue
        rows = ['| Task | Job | The work here is | Files | Mistakes that matter, first try → here | Minutes left, first try → here |', '| --- | --- | --- | --- | --- | --- |']
        every = [(int(r['onet_task_id']), n, r, None) for n, r in R2] + [(int(i), None, None, x) for i, x in same[s].items()]
        for _, n, r, x in sorted(every):
            if x:   # the round found nothing to put right, so the first try is the last word and stands in jobs/
                rows.append(f'| [{cell(x["assignment"])}]({"../../" + url(x["task_folder"])}/) | {cell(x["job"])} | the first try, which the round left as it was | | | |'); continue
            a, b = r['grades_of_the_first_try'], r['grades_of_this_version']
            rows.append(f'| [{cell(r["assignment"])}]({url(n)}/) | {cell(r["job"])} | {r["the_work_here"]} | {sum(1 for x2 in r["files"] if not x2["file"].endswith("note.md"))} | '
                        f'{a.get("matter", "")} → {b.get("matter", "")} | {a.get("left", "")} → {b.get("left", "")} |')
        L += [f'## {s.capitalize()} assignments'] + ([f'Of these {tot[s]} tasks the round changed nothing in {len(same[s])}: nobody found anything that had to be put right, so the first try is still the last word and the row '
               'leads to it in `jobs/`. The other rows lead to the work as the team handed it in.'] if same[s] else []) + ['\n'.join(rows)]
    notes = [(n, r) for n, r in R if r.get('note')]
    if notes: L += ['## Notes on single folders', '\n'.join(f'- [{inline(r["assignment"])}]({url(n)}/): {r["note"]}' for n, r in sorted(notes, key=lambda x: x[0]))]
    return '\n\n'.join(L) + '\n'


if __name__ == '__main__':
    if sys.argv[1] == 'take': take(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 150)
    elif sys.argv[1] == 'write': write(sys.argv[2], sys.argv[3])
    else: sys.exit(__doc__)
