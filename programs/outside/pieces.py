"""Pieces of work for the outside judges: the same folder, the same list of files and the same question as the present judges get.
The questions are taken from the project's own judge3.py, judge4.py (time saved) and standing.py, word for word; only the sentence about session details is left out, because an outside judge is told none.

A piece is named set/id/variant:
  gdp/900002/human      a professional's work on a GDPval task       gdp/900002/{op45,op47,real}   AI work on the same task (real = the model this project is about)
  everyday/123/real     that model's work on an everyday assignment        demanding/123/{real,weak,doctored}  on a demanding one; doctored = with mistakes planted on purpose
Sets of your own stand under "sets" in config.json: the folders with their archives (the first that has the task counts), the set they are like, and whether the judges see the AI's message, for example
  demanding_msg/123/real    the same demanding work, with the message that came back with the files (message.md), as our own graders have had it since 2026-12-12
  gdp_human/900002/human and gdp_real/900002/real    both works on a GDPval task, each in a set of its own, because only the AI's came with a message ("graded": where our graders' answers with the message lie)"""
import contextlib, fcntl, hashlib, io, json, os, pathlib, re, shutil, statistics, subprocess, sys, tarfile, threading, time, urllib.parse, urllib.request, zipfile
sys.dont_write_bytecode = True
SH = pathlib.Path(os.environ.get('PROJECT_FILES', '/mnt/shared')); CODE = SH / 'code'; ROOT = pathlib.Path(os.environ.get('OUTSIDE_ROOT', '/home/study/outside_work')); HF = 'https://huggingface.co/datasets/openai/gdpval/resolve/main/'
OURS = ROOT / 'ours'; OURS.mkdir(parents=True, exist_ok=True)
for n in ('prompts.py', 'standing.py', 'judge3.py', 'judge4.py', 'judge5.py', 'views.py', 'gdpval.json', 'onet.json'):  # a copy for this run, so that a change halfway cannot mix two versions of the question
    if not (OURS / n).exists() or (CODE / n).stat().st_mtime > (OURS / n).stat().st_mtime + 1: shutil.copy2(CODE / n, OURS / n)
sys.path.insert(0, str(OURS))
import judge3 as J, judge4 as T, standing as Z
from prompts import PRIVATE
_D = json.loads((OURS / 'onet.json').read_text()); OCC = _D['occ']; TASK = {t['id']: t for t in _D['tasks']}; GDP = {r['id']: r for r in json.loads((OURS / 'gdpval.json').read_text())}
TITLE = {o['title']: c for c, o in OCC.items()}; TITLE['Buyers and Purchasing Agents'] = '13-1023.00'
NOTE = ('note.md*',)       # the worker's covering note: professionals' work has none, so no judge sees one, unless the set says so (then it lies in the folder as message.md)
SETS = json.loads((pathlib.Path(__file__).resolve().parent / 'config.json').read_text()).get('sets', {}); like = lambda s: SETS.get(s, {}).get('like', s)
ARCHIVE = dict(everyday=[SH / 'run2/t'], demanding=[SH / 'run3/t', SH / 'run1/t'], **{k: [SH / a for a in v['archives']] for k, v in SETS.items()})     # finished tasks, one archive each; the demanding ones of the first round (run1) move to run3 when they are graded anew
FIRST = dict(everyday=SH / 'run2/t_nomsg', demanding=SH / 'run3/t_nomsg')      # the first grading of a task that was graded again with the message: it is the one to compare with where the outside judges saw no message
LINE = '\n- message.md, the message that came back with the files. It went to the person who asked and is part of what was handed in. Where it says output/, it means the folder submission/.'      # the words of run2.py
MAKERS = re.compile(r'\b(claude|anthropic|chatgpt|gpt-?[3-9]|openai|gemini|copilot|as an ai|language model|ai[- ]generated)\b', re.I)
CPU = threading.Semaphore(3)
system = lambda t: t.replace(PRIVATE, '').strip()
QUESTION = hashlib.sha1(''.join([J.INSPECT_SYSTEM, J.CHECK_SYSTEM, J.SYSTEM, J.inspect_prompt(dict(title='T', desc='D'), 'L'), J.check_prompt(dict(title='T', desc='D'), 'L', [], ['a']), J.judge_prompt(dict(title='T', desc='D'), 'L', []), json.dumps(J.JUDGE_SCHEMA), Z.side_prompt(dict(title='T', desc='D'), 'a', 'b'), T.hours_prompt(dict(title='T', desc='D'), ['a']), T.left_prompt(dict(title='T', desc='D'), 'L', [dict(what='m')]), json.dumps([T.HOURS_SCHEMA, T.LEFT_SCHEMA])]).encode()).hexdigest()[:10]  # changes when the wording changes


def fetch(path, dest):
    if dest.exists(): return
    dest.parent.mkdir(parents=True, exist_ok=True); err = None
    for k in range(5):
        try:
            with urllib.request.urlopen(HF + urllib.parse.quote(path), timeout=120) as r: b = r.read()
            t = dest.with_name('.part_' + dest.name); t.write_bytes(b); t.replace(dest); return
        except Exception as x: err = x; time.sleep(3 * (k + 1))
    raise RuntimeError(f'could not fetch {path}: {err!r}')


def untar(src, to, *only):
    to.mkdir(parents=True, exist_ok=True); r = subprocess.run(['tar', '-I', 'zstd -d', '-xf', str(src), '-C', str(to), *only], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f'could not unpack {src}: {r.stderr[-200:]}')


def peek(src, *heads):
    """{name: text} of the files in an archive whose path below the task's own folder begins with one of heads. Nothing is unpacked to the disk or converted, so many tasks can be read quickly"""
    r = subprocess.run(['zstd', '-dc', str(src)], capture_output=True); o = {}
    if r.returncode: raise RuntimeError(f'could not read {src}: {r.stderr[-200:]!r}')
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        for m in t:
            n = m.name.split('/', 1)[-1]
            if m.isfile() and n.startswith(heads): o[n] = t.extractfile(m).read().decode('utf-8', 'replace')
    return o



def record(name):
    """our graders' answers about a piece, read straight from its archive, many times faster than unpacking it: None if there are none yet (in a set whose judges see the message: none made with the message), or dict(c: the checked list of mistakes, j: three answers about the place among professionals, t: three about what is left, h: three about the hours from scratch)"""
    p = Piece(name); src = p.archive()
    if not src: return None
    o = peek(src, f'{p.v}/g3/', 'a/hours/', 'a/key/'); g = lambda n: json.loads(o[n]) if n in o else None; three = lambda k: [g(f'{k}{n}.json') for n in '123']; c, j, t, h = g(f'{p.v}/g3/c.json'), three(f'{p.v}/g3/j'), three(f'{p.v}/g3/t'), three('a/hours/')
    if p.message and 'message' not in o.get(f'{p.v}/g3/clean', '') or not c or not all(t) or ('answers' not in c and any(n.startswith('a/key/') for n in o)): return None
    if not all(h): h = json.loads((SH / 'time' / dict(everyday='e', demanding='h')[like(p.set)] / f'{p.id}.hours.json').read_text())['votes']
    return dict(c=c, j=j, t=t, h=h)


def grading(name):
    """the same in numbers: None, or dict(big, slips: mistakes that our checker confirmed; votes: how many of our three judges leave nothing to do; minutes: what the middle judge leaves; hours: what the work takes a person from scratch)"""
    r = record(name)
    if not r: return None
    h = statistics.median(x['hours'] for x in r['h']); b = sum(bool(m['matters']) for m in r['c']['mistakes']); return dict(big=b, slips=len(r['c']['mistakes']) - b, votes=sum(x['left'] == 'nothing' for x in r['t']), minutes=round(statistics.median(T.minutes(x, h) for x in r['t']), 1), hours=h)


def texts(d):
    """The text of every file below d, for looking for things that should not be there"""
    for f in sorted(d.rglob('*')):
        if not f.is_file() or f.stat().st_size > 2e7 or f.name.startswith('note.md'): continue
        b = f.read_bytes()
        if f.suffix.lower() in ('.docx', '.xlsx', '.pptx', '.xlsm', '.odt', '.ods', '.odp', '.zip', '.dotx', '.potx'):
            try: z = zipfile.ZipFile(f); b = b''.join(z.read(n) for n in z.namelist() if n.lower().endswith(('.xml', '.rels', '.txt', '.md', '.csv', '.json', '.html')) and z.getinfo(n).file_size < 3e7)
            except Exception: pass
        yield f, b.decode('utf-8', 'ignore') if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.gif', '.mp3', '.wav', '.mp4', '.mov', '.webp', '.tif', '.tiff') else f.name


@contextlib.contextmanager
def alone(base, many=False):
    """Several programs can work on the same machine: only one at a time may unpack a task or replace it by its new grading, and not while a judge's copy is being made (many=True)"""
    d = ROOT / 'pieces/.locks'; d.mkdir(parents=True, exist_ok=True)
    with open(d / '_'.join(base.parts[-2:]), 'a') as f:
        fcntl.flock(f, fcntl.LOCK_SH if many else fcntl.LOCK_EX); yield      # closing the file gives it free


class Piece:
    """One piece of work, unpacked and converted for reading."""
    def __init__(s, name, never=None):
        s.name = name; s.set, i, s.v = name.split('/'); s.id = int(i); s.never = re.compile('|'.join(never), re.I) if never else None; s.base = ROOT / 'pieces' / s.set / i; s.dir = s.base / s.v; s.gdp = like(s.set) == 'gdp'; s.occ = OCC[TITLE[GDP[s.id]['occ']] if s.gdp else TASK[s.id]['occ']]
        s.message = bool(SETS.get(s.set, {}).get('message')); s.job = s.occ['title']; s.theirs = next((d for d in (SH / g / i / s.v for g in SETS.get(s.set, {}).get('graded', [])) if d.exists()), SH / 'gdp/r' / i / s.v / 'g3' if s.gdp else s.dir / 'g3')

    def archive(s): return next((f for f in (d / f'{s.id}.tar.zst' for d in ([FIRST[s.set]] if s.set in FIRST else []) + ARCHIVE[s.set]) if f.exists()), None)

    def ready(s):
        with alone(s.base):
            if not s.gdp and (s.base / 'a/ok').exists():
                src = s.archive()
                if src and str(int(src.stat().st_mtime)) != (s.base / 'a/ok').read_text(): shutil.rmtree(s.base)     # graded again since: take the new one
            if not (s.base / 'a/ok').exists(): s._assignment()
            if not (s.dir / 'sub').exists(): s._work()
            if not (s.dir / 'views/index.json').exists():
                with CPU: r = subprocess.run([sys.executable, str(OURS / 'views.py'), str(s.dir / 'sub'), str(s.dir / 'views')], capture_output=True, text=True, timeout=1500)
                if r.returncode: raise RuntimeError(f'could not convert {s.name}: {r.stderr[-300:]}')
                for x in (s.dir / 'views').glob('note.md*'): x.unlink()
                x = s.dir / 'views/index.json'; x.write_text(json.dumps({k: v for k, v in json.loads(x.read_text()).items() if k != 'note.md'}, indent=1))
            f = s.dir / 'seen.json'
            if not f.exists():
                bad = set(); who = set()
                for p, t in [x for d in (s.base / 'a/assignment', s.dir / 'sub', s.dir / 'views') for x in texts(d)] + ([(s.dir / 'sub/note.md', (s.dir / 'sub/note.md').read_text(errors='ignore'))] if s.message else []):
                    if s.never and s.never.search(t + ' ' + p.name): bad.add(p.name)
                    if s.dir in p.parents: who |= {m.lower() for m in MAKERS.findall(t)}
                f.write_text(json.dumps(dict(private=sorted(bad), makers=sorted(who))))
        q = json.loads(f.read_text()); s.private, s.makers = q['private'], q['makers']; return s

    def _assignment(s):
        a = s.base / 'a/assignment'
        if s.gdp:
            g = GDP[s.id]; (a / 'inputs').mkdir(parents=True, exist_ok=True); (a / 'brief.md').write_text(g['prompt'])
            for p in g['ref']: fetch(p, a / 'inputs' / p.rsplit('/', 1)[-1])
        else:
            t = ROOT / 'pieces' / f'.x_{s.set}_{s.id}'; shutil.rmtree(t, ignore_errors=True); src = s.archive(); stamp = str(int(src.stat().st_mtime)); untar(src, t); s.base.mkdir(parents=True, exist_ok=True)
            for x in (t / str(s.id)).iterdir():
                if not (s.base / x.name).exists(): shutil.move(str(x), str(s.base / x.name))
            shutil.rmtree(t, ignore_errors=True)
            for v in s.base.iterdir(): shutil.rmtree(v / 'views', ignore_errors=True) if v.is_dir() else None
        (s.base / 'a/ok').write_text('' if s.gdp else stamp)

    def _work(s):
        if not s.gdp:      # a twin with planted mistakes or hurried work, only in the first round's archive
            src = SH / 'run1/t' / f'{s.id}.tar.zst'
            if s.set != 'demanding' or not src.exists(): raise RuntimeError(f'{s.name}: there is no such work')
            t = ROOT / 'pieces' / f'.y_{s.id}'; shutil.rmtree(t, ignore_errors=True); untar(src, t, f'{s.id}/{s.v}/sub'); s.dir.mkdir(parents=True, exist_ok=True); shutil.move(str(t / str(s.id) / s.v / 'sub'), str(s.dir / 'sub')); shutil.rmtree(t, ignore_errors=True); return
        if s.v == 'human':
            t = s.dir / '.sub'; shutil.rmtree(t, ignore_errors=True)
            for p in GDP[s.id]['dl']: fetch(p, t / p.rsplit('/', 1)[-1])
            t.rename(s.dir / 'sub')
        else: untar(SH / 'gdp/r' / str(s.id) / s.v / 'sub.tar.zst', s.dir)

    @property
    def answers(s):
        """The answers worked out beforehand, as the present checker gets them (run2.py and gdp3.py: worked)"""
        f = SH / 'gdp/r' / str(s.id) / 'a/key/guide.json' if s.gdp else s.base / 'a/key' / ('guide.json' if (s.base / 'a/key/guide.json').exists() else 'card.json')
        if not f.exists(): return None
        k = json.loads(f.read_text())['answers']
        if not isinstance(k, list):
            if not s.gdp: return sections(k if isinstance(k, str) else json.dumps(k, ensure_ascii=False))
            k = [k]
        return [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in k][:10] or None

    def ours(s):
        """The present judges' votes on this piece: {i1, i2, c, j1, j2, j3}. Votes on AI work from before the covering note was hidden (no file "clean") and checks made without the worked answers do not count."""
        d = s.theirs; r = {}
        for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3'):
            try: r[n] = json.loads((d / f'{n}.json').read_text())
            except (OSError, ValueError): pass
        if not r or not (s.v == 'human' or (d / 'clean').exists()) or s.message and 'message' not in (d / 'clean').read_text(): return {}
        return {k: v for k, v in r.items() if k[0] == 'i'} if s.answers and 'c' in r and 'answers' not in r['c'] else r

    def times(s):
        """The present judges' answers about time: {hours: three answers on the request, left: three answers on this work}; what is not there yet is left out. New tasks keep them with the other votes, older ones and GDPval pieces in the shared folder time/."""
        F = SH / 'time'; k = dict(gdp='gdp', everyday='e', demanding='h')[like(s.set)]; r = {}
        def votes(d, names, f):
            for L in ([d / f'{n}.json' for n in names], [f]):
                try: x = [json.loads(q.read_text()) for q in L]; return x if len(x) == 3 else x[0]['votes']
                except (OSError, ValueError, KeyError, TypeError): pass
        for n, x in (('hours', votes(s.base / 'a/hours', '123', F / 'hours' / f'{s.id}.json' if s.gdp else F / k / f'{s.id}.hours.json')), ('left', votes(s.theirs, ('t1', 't2', 't3'), F / k / f'{s.id}.{s.v}.json' if not s.message else s.theirs / 'none') if s.ours() else None)):
            if x: r[n] = x
        return r

    def names(s):
        vs = sorted(p.name for p in (s.dir / 'views').iterdir() if p.name != 'index.json' and not p.name.startswith('note.md')); ss = sorted(str(p.relative_to(s.dir / 'sub')) for p in (s.dir / 'sub').rglob('*') if p.is_file() and str(p.relative_to(s.dir / 'sub')) != 'note.md'); return ss[:60], vs[:120]
    def listing(s): ss, vs = s.names(); return 'submission/: ' + ', '.join(ss) + '\nviews/: ' + ', '.join(vs)
    def lay(s, w):
        with alone(s.base, True): shutil.copy(s.base / 'a/assignment/brief.md', w / 'brief.md'); shutil.copytree(s.base / 'a/assignment/inputs', w / 'inputs')
    def put(s, w, message=True):
        hide = shutil.ignore_patterns(*NOTE)
        with alone(s.base, True):
            shutil.copytree(s.dir / 'sub', w / 'submission', ignore=hide); shutil.copytree(s.dir / 'views', w / 'views', ignore=hide)
            if message and s.message: shutil.copy(s.dir / 'sub/note.md', w / 'message.md')
    def words(s, prompt):
        """the question, with the line about message.md in its list of the folder where the judges see the message"""
        if not s.message: return prompt
        if prompt.count(Z.FOLDER) != 1: raise RuntimeError('the wording of the folder has changed')
        return prompt.replace(Z.FOLDER, Z.FOLDER + LINE)
    def build(s, w): s.lay(w); s.put(w)
    def came_with(s): d = s.base / 'a/assignment/inputs'; return sorted(str(p.relative_to(d)) for p in d.rglob('*') if p.is_file())


def pair(a, b):
    """Two works on the same request side by side, as GDPval's human experts saw them, and without messages, which could give away whose work it is. -> (build, text for the prompt)"""
    def build(w):
        a.lay(w)
        for n, p in (('A', a), ('B', b)): (w / n).mkdir(); p.put(w / n, False)
    L = []
    for n, p in (('A', a), ('B', b)): ss, vs = p.names(); L.append(f'{n}/submission/: ' + ', '.join(ss) + f'\n{n}/views/: ' + ', '.join(vs))
    return build, L


def sections(text, most=14):
    """one text with a paragraph per subject -> one entry per subject (the same rule as in run2.py)"""
    L = [x.strip() for x in re.split(r'\n\s*\n', text) if x.strip()]; L = L if len(L) > 1 else [x.strip() for x in text.split('\n') if x.strip()]
    while len(L) > most: k = min(range(len(L) - 1), key=lambda k: len(L[k]) + len(L[k + 1])); L[k:k + 2] = [L[k] + '\n' + L[k + 1]]
    return L


def there(kind, i, v):
    """Is there such work? (a few GDPval tasks were not finished by every model)"""
    return v == 'human' or like(kind) != 'gdp' or (SH / 'gdp/r' / str(i) / v / 'sub.tar.zst').exists()


def rank(name, seed='outside-1'): return hashlib.sha1(f'{seed}:{name}'.encode()).hexdigest()


def finished(kind, old=False):
    """Task numbers of a set that can be judged now, in a fixed random order that does not depend on when they were finished. Only tasks our own judges have graded in the present way, unless old is set: without our answers there is nothing to compare with"""
    if like(kind) == 'gdp': S = json.loads((SH / 'gdp/sample.json').read_text()); L = S['first'] + S['rest']
    else: L = {int(x.split('.')[0]) for d in ARCHIVE[kind][:None if old or kind in SETS else 1] if d.exists() for x in os.listdir(d) if x.endswith('.tar.zst') and x[0] != '.'}
    return sorted(L, key=lambda i: rank(f'{kind}/{i}'))
