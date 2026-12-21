"""Commit and push what is new or changed in the repository, family by family, in pieces that GitHub takes.
usage: upload.py <repository> [--most 250] [--dry]     Run check.py and scan.py first. The front page and the tables go last, so that they never point to something that is not there yet.
For a new repository the two halves can be done apart: --local makes the commits and sends nothing, --send sends the commits that are ready, one after the other, because GitHub takes at most 2 GB at a time. --folders takes only the assignments' folders, so that they can go while the pages and tables are still being checked."""
import argparse, collections, pathlib, re, subprocess, sys, time
ap = argparse.ArgumentParser(); ap.add_argument('repo'); ap.add_argument('--most', type=int, default=250, help='MB in one commit'); ap.add_argument('--dry', action='store_true'); ap.add_argument('--local', action='store_true'); ap.add_argument('--send', action='store_true'); ap.add_argument('--folders', action='store_true'); ap.add_argument('--trailer', default=str(pathlib.Path(__file__).resolve().parent.parent / 'trailer.txt')); A = ap.parse_args(); R = pathlib.Path(A.repo).resolve()
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.argv = sys.argv[:1]
import names as N
TRAILER = pathlib.Path(A.trailer).read_text().strip() if pathlib.Path(A.trailer).exists() else ''


def git(*a, inp=None, ok=False):
    r = subprocess.run(['git', '-C', str(R), *a], input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode and not ok: raise SystemExit(f'git {a[0]}: ' + r.stderr.decode(errors='replace')[-800:])
    return r.stdout.decode(errors='replace') if not ok else r


def changed():
    """path -> bytes to send (0 for what is gone)"""
    out = {}
    for l in git('status', '--porcelain', '-z', '-uall', '--no-renames').split('\0'):
        if l: p = R / l[3:]; out[l[3:]] = p.stat().st_size if p.exists() else 0
    return out


def push(what='HEAD'):
    for k in range(5):
        a = time.time(); r = git('push', 'origin', f'{what}:refs/heads/main', ok=True)
        if not r.returncode: return time.time() - a
        print('   push failed:', r.stderr.decode(errors='replace')[-300:].strip().replace('\n', ' | '), flush=True); time.sleep(2 ** (k + 1))
    raise SystemExit('could not push')


def send(title, paths, size):
    print(f'{time.strftime("%T")} {title}: {len(paths):,} files, {size / 1e6:,.0f} MB', flush=True)
    if A.dry: return
    git('add', '-A', '--pathspec-from-file=-', '--pathspec-file-nul', inp='\0'.join(paths).encode())
    git('commit', '-q', '-F', '-', inp=(title + ('\n\n' + TRAILER if TRAILER else '') + '\n').encode())
    if not A.local: s = push(); print(f'   sent in {s:.0f} s', flush=True)


if A.send:   # the commits that --local made
    there = git('ls-remote', 'origin', 'refs/heads/main').split('\t')[0]; L = git('rev-list', '--reverse', *([f'{there}..HEAD'] if there else ['HEAD'])).split()
    for k, c in enumerate(L, 1): s = push(c); print(f'{time.strftime("%T")} {k} of {len(L)}: {git("log", "-1", "--format=%s", c).strip()}, sent in {s:.0f} s', flush=True)
    print('SENT', git('rev-parse', 'HEAD').strip(), git('ls-remote', 'origin', 'refs/heads/main').split('\t')[0]); raise SystemExit

C = changed(); groups = collections.OrderedDict(); last = {}
for p in sorted(C):
    if N.SECRET in p.lower() or N.SECRET.split('-')[0] in p.lower(): raise SystemExit('the name is in a path: ' + p)
    q = p.split('/')
    if q[0] == 'jobs' and len(q) > 4: groups.setdefault(q[1], collections.OrderedDict()).setdefault(q[2] + '/' + q[3], []).append(p)
    elif q[0] == 'grader-tests' and len(q) > 2: groups.setdefault('grader-tests', collections.OrderedDict()).setdefault(q[1], []).append(p)
    elif q[0] == 'analysis': groups.setdefault('analysis', collections.OrderedDict()).setdefault(q[1], []).append(p)
    elif q[0] == 'repeats' and len(q) > 3: groups.setdefault('repeats', collections.OrderedDict()).setdefault(q[1] + '/' + q[2], []).append(p)
    else: last[p] = C[p]
if A.folders: groups.pop('analysis', None); last = {}
for g, units in groups.items():
    parts = [[]]; size = [0]
    for u, L in units.items():
        b = sum(C[p] for p in L)
        if parts[-1] and size[-1] + b > A.most * 1e6: parts.append([]); size.append(0)
        parts[-1].append((u, L)); size[-1] += b
    for k, (part, b) in enumerate(zip(parts, size), 1):
        other = {'grader-tests': 'Checks on the graders', 'repeats': 'Tasks done a second time', 'analysis': 'Analysis for the paper'}; base = g if g in other else f'jobs/{g}'
        have = set(git('ls-tree', '--name-only', 'HEAD', *{f'{base}/' + (u.rsplit('/', 1)[0] + '/' if '/' in u else '') for u, _ in part}).split('\n')) if not A.dry else set()
        new = sum(f'{base}/{u}' not in have for u, _ in part)
        what = other.get(g) or f'Assignments: {g.split("-", 1)[1].replace("-", " ")}'
        send(f'{what} ({new} added' + (f', {len(part) - new} updated' if len(part) > new else '') + ')' + (f', part {k} of {len(parts)}' if len(parts) > 1 else ''), [p for _, L in part for p in L], b)
if last: send('Front page, job pages, prompts and tables', list(last), sum(last.values()))
left = changed() if not A.dry else {}
print('DONE', 'nothing left' if not left else f'{len(left)} left', git('rev-parse', 'HEAD').strip(), 'not sent yet' if A.local else git('ls-remote', 'origin', 'refs/heads/main').split('\t')[0])
