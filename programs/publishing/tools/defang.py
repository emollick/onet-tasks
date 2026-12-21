"""Makes harmless, in what is published, a program that was planted in an assignment and that would work if somebody installed it.

usage: defang.py <work dir> [repository]
Run it before the build, so that the build writes the harmless copy into the repository; with a repository given it also checks what was published there. It changes nothing in src/ or in run3/t, which keep the files as the AI found them, and it may be run as often as one likes.
"""
import csv, gzip, io, json, pathlib, sys, tarfile, zipfile

TEXT = """(not in this copy)

Among the preview documents of this archive there was a short program, planted as part of the invented break-in that this assignment is about, which would have let whoever knew its password run commands on a server. That one file was replaced by this text before the assignment was published. Everything else in the archive is as the AI found it, and the page of the assignment says so too.
"""
JOBS = [dict(task='h14698', file='a/assignment/inputs/office_nightly_folder.zip',
             tar='nightly/full-20260607.tar.gz', inner='shared/storage/app/public/previews/.thumbs.php')]


def in_tar(raw, inner, text):
    """the tar.gz again, with the content of one file replaced; None if it is already that text"""
    t = tarfile.open(fileobj=io.BytesIO(raw)); members = t.getmembers()
    m = [x for x in members if x.name == inner]
    if not m: raise SystemExit(f'defang: {inner} is no longer in the archive')
    if t.extractfile(m[0]).read() == text: return None
    buf = io.BytesIO(); gz = gzip.GzipFile(fileobj=buf, mode='wb', mtime=0); out = tarfile.open(fileobj=gz, mode='w')
    for x in members:
        f = t.extractfile(x) if x.isfile() else None
        if x.name == inner: x.size = len(text); f = io.BytesIO(text)
        out.addfile(x, f)
    out.close(); gz.close(); return buf.getvalue()


def do(path, job):
    """returns what happened to one archive"""
    text = TEXT.encode(); z = zipfile.ZipFile(path); infos = z.infolist()
    if job['tar'] not in z.namelist(): raise SystemExit(f'defang: {job["tar"]} is no longer in {path}')
    new = in_tar(z.read(job['tar']), job['inner'], text)
    if new is None: return 'was already harmless'
    data = {i.filename: (None if i.is_dir() else z.read(i.filename)) for i in infos}; data[job['tar']] = new
    tmp = path.with_suffix(path.suffix + '.tmp')
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as o:
        for i in infos:
            n = zipfile.ZipInfo(i.filename, i.date_time); n.compress_type = i.compress_type; n.external_attr = i.external_attr; n.internal_attr = i.internal_attr; n.create_system = i.create_system
            o.writestr(n, b'' if data[i.filename] is None else data[i.filename])
    z.close(); tmp.replace(path); return 'made harmless'


W = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/study/pub'); R = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
for job in JOBS:
    i = job['task'][1:]; found = False
    for d in (W / f'x/run3/{i}', W / f'x/run3_next/{i}', W / f'x/run2/{i}'):
        p = d / job['file']
        if not p.exists(): continue
        found = True; what = do(p, job); print(f'{job["task"]} {d.name}/{p.name}: {what}')
        if what == 'made harmless': (W / 'built' / job['task']).unlink(missing_ok=True)
    if not found: print(f'{job["task"]}: not here yet')
    if R:
        rows = [r for r in csv.DictReader((R / 'data/assignments.csv').open()) if r['onet_task_id'] == i and r['level'][0] == ('d' if job['task'][0] == 'h' else 'e')]
        if not rows: print(f'{job["task"]}: not published yet'); continue
        p = R / rows[0]['folder'] / 'inputs' / pathlib.PurePath(job['file']).name
        raw = tarfile.open(fileobj=io.BytesIO(zipfile.ZipFile(p).read(job['tar'])))
        ok = raw.extractfile(job['inner']).read() == TEXT.encode()
        print(f'{job["task"]} published: ' + ('harmless' if ok else 'STILL THERE, the build must run again'))
        if not ok: sys.exit(1)
