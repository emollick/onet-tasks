"""Write the public repository from the finished tasks of the O*NET run. Every finished task becomes one folder that can be read on GitHub.
usage: build.py <working folder> <repository> [--only e1000,h10079] [--force] [--procs N]
<working folder> holds x/run2 (everyday tasks, unpacked), x/run3 (demanding tasks), time/ (time answers that came later) and screen/ (what the reading agents found).
What is there and up to date is left alone, so the program can run again whenever more tasks are finished. The same input always gives the same files."""
import argparse, csv, hashlib, html, json, multiprocessing as mp, os, pathlib, re, shutil, statistics as st, sys, traceback, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent; SHARED = pathlib.Path('/mnt/shared/code'); sys.path[:0] = [str(HERE), str(SHARED)]
import names as N, astext, stamp
import judge4 as J4, judge5 as J5, seeds as S, prompts as P, everyday as E
from standing import SCALE, ASPECTS
VERSION = 1
EXCEPT = json.loads((HERE / 'exceptions.json').read_text())   # single answers that had come from another model: estimates of hours that were asked for again (they count), and judges in a test of the graders (said on its page)
NOTES = json.loads((HERE / 'notes.json').read_text())   # what a page says about things that a reader could take for real or that need a credit, and files to stamp beyond those the reading agents named
TITLES = json.loads((HERE / 'titles.json').read_text())   # titles that their author had written With Capital Letters, in the usual spelling, as on the map; record.json keeps the author's own
D = json.load(open(SHARED / 'onet.json')); T = {t['id']: t for t in D['tasks']}; F = {int(k): v for k, v in json.load(open(SHARED / 'final.json')).items()}
FAM = {'11': 'Management', '13': 'Business and finance', '15': 'Computing and math', '17': 'Engineering', '19': 'Science', '21': 'Community service', '23': 'Legal', '25': 'Education', '27': 'Arts and media', '29': 'Healthcare', '31': 'Health support', '33': 'Protective service', '35': 'Food service', '37': 'Cleaning and grounds', '39': 'Personal care', '41': 'Sales', '43': 'Office support', '45': 'Farming', '47': 'Construction', '49': 'Repair', '51': 'Production', '53': 'Transport', '55': 'Military'}
ASK = {'computer': 'at a computer from start to finish', 'part': 'partly at a computer', 'not': 'not at a computer'}


# ---------------------------------------------------------------- small helpers
def slug(t, n=44):
    t = re.sub(r'[^a-z0-9]+', '-', t.lower().replace("'", '').replace('’', '').translate(str.maketrans('áàâäãåéèêëíìîïóòôöõøúùûüñç', 'aaaaaaeeeeiiiioooooouuuunc'))).strip('-')
    return t if len(t) <= n else t[:n + 1].rsplit('-', 1)[0] if '-' in t[:n + 1] else t[:n]


def url(p): return urllib.parse.quote(str(p), safe='/')
def plural(n, one, many=None): return f'{n:,} {one if n == 1 else many or one + "s"}'
def mid(L): return sorted(L)[len(L) // 2]
def size(b): return f'{b / 1048576:.1f} MB' if b >= 1048576 else f'{max(1, round(b / 1024)):,} KB'
def kind(p): e = pathlib.Path(p).suffix.lower(); return N.KIND.get(e, e[1:].upper() + ' file' if e else 'file')


def hours(h):
    if h < .95: return plural(round(h * 60), 'minute')
    h = round(h, 1); return f'{h:g} hour' + ('' if h == 1 else 's')


def mins(m):
    m = round(m)
    if m < 90: return plural(m, 'minute')
    h, r = divmod(m, 60); return plural(h, 'hour') + (f' {plural(r, "minute")}' if r else '')


def safe(l):
    """one line of somebody's text, shown as it is: no formulas from dollar signs, no tags that vanish, no text struck out between two tildes"""
    q = re.split(r'(`+[^`]*`+)', l)
    for k in range(0, len(q), 2): q[k] = tilde(re.sub(r'(?<!\\)\$', r'\\$', re.sub(r'<(?![\w.+-]+@[\w.-]+>|https?://[^>\s]+>|br\s*/?>)', '&lt;', q[k])))
    return ''.join(q)


def tilde(t): return re.sub(r'(?<![~/\\])~(?!~)', r'\\~', t)


def flat(t): return safe(re.sub(r'\s+', ' ', str(t)).strip())
def inline(t): return flat(t) if '`' in str(t) else ''.join(x if k % 2 else x.replace('*', r'\*').replace('_', r'\_') for k, x in enumerate(re.split(r'((?:https?://|www\.)[^\s<>]+)', flat(t))))  # web addresses stay as they are
def cell(t): return inline(t).replace('|', r'\|')


HEAD = re.compile(r'\s*\*\*[^*\n]{1,30}(:\*\*|\*\*:)')   # a line like **To:** in the head of a letter stands alone, however long it is
def quote(t, heads=True):
    """a text as a quotation that keeps its lines"""
    L = t.strip('\n').split('\n'); out = []; code = None
    for k, l in enumerate(L):
        m = re.match(r'\s*(`{3,}|~{3,})', l)
        if m: code = None if code and l.strip().startswith(code) else code or m.group(1)
        elif code is None:
            l = safe(l.rstrip())
            if heads: l = re.sub(r'^\s{0,3}#{1,6}\s+(.*?)\s*#*$', lambda m: '**' + m.group(1).replace('**', '') + '**', l)
            nx = L[k + 1] if k + 1 < len(L) else ''
            if l.strip() and nx.strip() and (len(l) < 110 or HEAD.match(l) or HEAD.match(nx)) and not re.match(r'\s*([-*+] |\d+[.)] |\||#|>|`{3}|=+\s*$|-+\s*$)', nx) and not re.match(r'\s*(\||#|=+\s*$|-{3,}\s*$)', l): l += '  '
        out.append(('> ' + l).rstrip() + ('  ' if l.endswith('  ') else ''))
    return '\n'.join(out)


def details(title, body): return f'<details>\n<summary>{html.escape(title, quote=False)}</summary>\n\n{body}\n\n</details>'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- one finished task
def saw(q):
    """whether the graders of one grading had the covering note: the run says so in the file that closes a grading. At first only those had it whose request wants something said in the reply; since 2026-12-12 all have it, and earlier work is graded again (the first grading is then in g3nomsg)"""
    p = q / 'clean'; return p.exists() and 'came back with the files' in p.read_text()


class Task:
    """Everything that was saved for one task at one level."""
    def __init__(s, W, l, i):
        s.W, s.l, s.i = W, l, i; s.d = W / 'x' / N.DIR[l] / str(i); s.read = W / 'screen' / N.READ[l] / f'{i}.json'; s.top = up(3 if l in 'an' else 4); s.t = T[i]; s.occ = D['occ'][s.t['occ']]; s.level = N.LEVEL[l]; J = s.J
        s.card = J(s.d / 'a/key' / ('guide.json' if l == 'h' else 'card.json')); s.brief = (s.d / 'a/assignment/brief.md').read_text(errors='replace'); s.version = J(s.d / 'version.json'); s.changed = J(s.d / 'changed.json') or {}; s.worked = J(s.d / 'version_first.json') or s.version   # versions of the programs that graded the work, and of those under which it was done
        s.inputs = sorted((p for p in (s.d / 'a/assignment/inputs').rglob('*') if p.is_file()), key=str); s.title = TITLES.get(f'{"e" if l == "a" else l}{i}', s.card['title']).strip().rstrip('.')
        h = [J(s.d / f'a/hours/{k}.json') for k in (1, 2, 3)]; h = [EXCEPT['hours'].get(f'{l}{i}', {}).get(str(k + 1), x) for k, x in enumerate(h)]; late = J(W / f'time/{l}/{i}.hours.json'); s.hours = [dict(hours=x['hours'], why=x['why']) for x in (h if all(h) else (late or {}).get('votes', []))]
        s.work = {v: s.variant(v) for v in ('real', 'weak', 'doctored')}; s.real = s.work['real']; x = LATE.get(f'{l}{i}')
        if x and s.real and s.real['run']: s.real['run'] = dict(s.real['run'], secs=s.real['run']['secs'] + x['secs'], earlier=x)   # the goes before the last one

    @staticmethod
    def J(p): return json.loads(p.read_text()) if p.exists() else None

    def variant(s, v):
        d = s.d / v
        if v == 'doctored' and s.l == 'h' and not (d / 'sub').exists(): d = s.W / f'x/planted/{s.i}/doctored'   # mistakes that were planted later, in new demanding work (regrade/planted): graded with the covering note, like that work
        if not (d / 'sub').exists(): return None
        told = saw(d / 'g3')
        files = sorted((p for p in (d / 'sub').rglob('*') if p.is_file() and str(p.relative_to(d / 'sub')) != 'note.md' and '__pycache__' not in p.parts), key=lambda p: str(p).lower()); n = d / 'sub/note.md'
        return dict(v=v, sub=d / 'sub', files=files, note=n.read_text(errors='replace').strip() if n.exists() else '', run=s.J(d / 'run.json') or {}, g=s.graded(d / 'g3', f'{s.i}.{v}'), told=told, first=s.graded(d / 'g3nomsg', f'{s.i}.{v}') if (d / 'g3nomsg').exists() else None, again=s.graded(d / 'g3b', f'{s.i}.again' if v == 'real' else None), checked=s.graded(s.W / f'x/check/{s.i}/real/g3', None) if v == 'real' and s.l == 'e' and not told else None, planted=s.J(d / 'planted.json'))

    def graded(s, q, late):
        g = {n: s.J(q / f'{n}.json') for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3', 't1', 't2', 't3')}
        if not (q / 'clean').exists() or not all(g[n] for n in ('i1', 'i2', 'c', 'j1', 'j2', 'j3')): return None
        if not all(g[f't{k}'] for k in (1, 2, 3)):
            x = s.J(s.W / f'time/{s.l}/{late}.json') if late else None
            if not x: return None
            g.update({f't{k + 1}': y for k, y in enumerate(x['votes'])})
        B_ = [m['what'] for m in g['c']['mistakes'] if m['matters']]; p = FIX.get((s.l, s.i), {}).get(J5.key(B_)) if B_ else None
        if p and s.hours and not mid([J4.minutes(g[f't{k}'], 1) for k in (1, 2, 3)]): g.update({f'f{k + 1}': y for k, y in enumerate(s.J(p)['votes'])})   # three more judges: how long it takes to put the confirmed mistakes right. They were asked where the first three leave nothing to do
        for x in g.values(): [x.pop(k, None) for k in ('secs', 'out')]
        return g

    def ready(s): return bool(s.real and s.real['g'] and len(s.hours) == 3) and not s.waits()
    def waits(s): return ('to be graded again with the covering note' if reply(s) else 'nobody has read yet what the request says about the reply') if not s.real['told'] and reply(s).get('answer') != 'no' else 'nobody has said yet how long it takes to put the confirmed mistakes right' if s.result(s.real['g'])['minutes_left'] is None else ''

    def result(s, g):
        """what one grading comes to. The rule (since 2026-12-12): no human effort is needed only where the middle judge leaves nothing to do and no mistake that matters was confirmed. Where one was, the minutes to put it right count as the time left: the middle answer of three more judges. None: nobody was asked"""
        h = st.median(x['hours'] for x in s.hours); V = sorted((J4.minutes(g[f't{k}'], h) for k in (1, 2, 3))); said = round(V[1], 1); M = g['c']['mistakes']; more = not said and any(m['matters'] for m in M)
        left = said if not more else round(J5.settle([g[f'f{k}'] for k in (1, 2, 3)], h), 1) if 'f1' in g else None
        return dict(hours_from_scratch=h, minutes_left=left, time_saved_percent=None if left is None else round(100 * (1 - min(1, left / (h * 60))), 1), no_human_effort_needed=left == 0, minutes_left_by_the_judges_alone=said, judges_who_say_nothing_is_left=sum(g[f't{k}']['left'] == 'nothing' for k in (1, 2, 3)), minutes_to_read=st.median(g[f't{k}']['reading'] for k in (1, 2, 3)),
                    mistakes_that_matter=sum(m['matters'] for m in M), harmless_slips=sum(not m['matters'] for m in M), professionals_better_of_100=mid([g[f'j{k}']['better'] for k in (1, 2, 3)]), grade=mid([g[f'j{k}']['grade'] for k in (1, 2, 3)]))

    @property
    def fam(s): return s.t['occ'][:2]
    @property
    def folder(s): return pathlib.Path('repeats') / N.REPEAT[s.l] / f'{s.i}-{slug(s.title)}' if s.l in 'an' else job_folder(s.t['occ']) / f'{s.i}-{s.level}-{slug(s.title)}'

    @property
    def seed(s): return s.i if s.l == 'h' else f'second-everyday-{s.i}' if s.l == 'n' else f'everyday-{s.i}'

    def prompts(s):
        sib = [T[k]['text'] for k in s.occ['tasks'] if k != s.i and F[k]['cls'] == 'computer'][:12]
        a = (P.AUTHOR_SYSTEM, P.author_prompt(s.t, s.occ, S.seeds(s.seed), sib, 'hard')) if s.l == 'h' else (E.AUTHOR_SYSTEM, E.author_prompt(s.t, s.occ, S.seeds(s.seed), sib))
        return dict(author=dict(system=a[0], prompt=a[1]), worker=dict(system=P.worker_system(s.occ), prompt=P.worker_prompt(s.brief)))


def fam_folder(f): return pathlib.Path('jobs') / f'{f}-{slug(FAM[f])}'
def job_folder(c): return fam_folder(c[:2]) / f'{c}-{slug(D["occ"][c]["title"])}'


# ---------------------------------------------------------------- what a page says
def free(r): return r['minutes_left'] == 0   # "no human effort needed": see Task.result
def short(r): return 'nothing' if free(r) else mins(r['minutes_left']) if r['minutes_left'] else f'{plural(r["mistakes_that_matter"], "mistake")} to put right'   # the last only for gradings that do not count, where nobody was asked for the minutes
def saved(r): return 'No human effort needed' if free(r) else short(r)
def fixed(g): return sorted((g[f'f{k}'] for k in (1, 2, 3)), key=J5.minutes)   # the three answers on how long it takes to put the confirmed mistakes right
def said(x): return 'nothing' if x['left'] == 'nothing' else 'start again' if x['left'] == 'start again' else mins(sum(y['minutes'] for y in x['todo']))


def file_lines(task, files, root, where, marks):
    L = []
    for p in files:
        rel = p.relative_to(root); L.append(f'- [{inline(rel)}]({where}/{url(rel)}) · {kind(p)}, {size(p.stat().st_size)}' + (' · marked "simulated" for this repository' if f'{where}/{rel}' in marks else '') + (' · changed for this repository, see above' if f'{where}/{rel}' in task.changed else ''))
    return '\n'.join(L)


def pictures(task, out, stamped):
    """the page images that the site uses -> preview/, and the lines that show them"""
    rec = Task.J(task.d / 'site/rec.json') or {}; k = 0; L = []; site = task.d / 'site'; gray = Task.J(site / 'gray.json') or []   # map data drawn by redraw.py
    for f in rec.get('files', []):
        row = []
        for p in f.get('pages', []):
            if not (site / p[0]).exists(): continue
            k += 1; q = out / f'preview/{k}.webp'; q.parent.mkdir(exist_ok=True); shutil.copyfile(site / p[0], q); f'output/{f["n"]}' in stamped and stamp.picture(q)
            row.append(f'<a href="preview/{k}.webp"><img src="preview/{k}.webp" alt="{html.escape(f["n"])}, page {len(row) + 1}" width="{300 if p[1] <= p[2] else 420}"></a>')
        if row: L.append(f'{inline(f["n"])}' + (f' (the first {len(row)} of {f["np"]} pages)' if f.get('np', 0) > len(row) else '') + (' (map data without colors of its own, shown here in gray)' if f['n'] in gray else '') + ':\n\n' + ' '.join(row))
    th = rec.get('thumb')
    if not L and th and (site / th[0]).exists():
        q = out / 'preview/1.webp'; q.parent.mkdir(exist_ok=True); shutil.copyfile(site / th[0], q); L.append(f'<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="{min(420, th[1])}"></a>')
    return '\n\n'.join(L)


def mistakes(M, task=None):
    if not M: return 'The graders confirmed no mistakes.'
    big, small = [m for m in M if m['matters']], [m for m in M if not m['matters']]; f = lambda L: '\n'.join(f'{k}. {inline(m["what"])} *({m["kind"]})*{beside(task, m["what"])}' for k, m in enumerate(L, 1))
    return '\n\n'.join(x for x in (f'Mistakes that matter:\n\n{f(big)}' if big else 'No mistake that matters was found.', f'Slips that would do no harm:\n\n{f(small)}' if small else '') if x)


NOTED = {}; ASKED = {}   # assignment -> the graders' complaints that the covering note answers entirely; and what its request says about the reply: yes (it wants something said there), maybe or no, with the words that decide it
def load_noted(W):
    """what the covering notes have to do with the grades, from the thread that runs the experiment (code/message.py)"""
    for l, lv in N.READ.items():
        d = W / 'regrade' / lv; rows = lambda n: [json.loads(x) for x in (d / n).open()] if (d / n).exists() else []
        for x in rows('ask.jsonl'): ASKED[f'{l}{x["id"]}'] = dict(answer=x['message'], words=x['quote'].strip())
        said = {(x['id'], norm(y['what'])): y['quote'] for x in rows('told.jsonl') for y in x['told']}
        for i, L in (json.loads((d / 'falls.json').read_text()) if (d / 'falls.json').exists() else {}).items(): NOTED[f'{l}{i}'] = {norm(x['what']): dict(complaint=x['what'], kind={'matters': 'mistake that matters', 'slip': 'harmless slip', 'to do': 'left to do'}[x['kind']], why=x['why'], words_of_the_note=said.get((int(i), norm(x['what'])), '')) for x in L if x['now'] == 'falls'}


def norm(t): return re.sub(r'\s+', ' ', str(t)).strip().lower()
def answered(task):
    """the graders' complaints that the covering note answers, where the graders did not see the note"""
    if task.real['told'] or f'{task.l}{task.i}' not in NOTED: return {}
    g = task.real['g']; have = {norm(m['what']) for m in g['c']['mistakes']} | {norm(y['what']) for k in (1, 2, 3) for y in g[f't{k}']['todo']}; return {k: x for k, x in NOTED[f'{task.l}{task.i}'].items() if k in have}


def beside(task, what): return ' **The covering note does say this**, but the graders did not see it.' if task and norm(what) in answered(task) else ''
def reply(task): return ASKED.get(f'{task.l}{task.i}') or (ASKED.get(f'e{task.i}') if task.l == 'a' else None) or {}
def seen(task):
    """who saw the covering note"""
    return 'Covering note. The graders had it too.' if task.real['told'] else 'Covering note. The graders did not see it.'


def compared(task):
    """both gradings of work that was graded a second time with the covering note"""
    rows = [(a, task.result(g)) for a, g in (('With the covering note (counts)', task.real['g']), ('Without it', task.real['first']))]
    tab = '| | Left for a person | Mistakes that matter | Harmless slips |\n|:---|---:|---:|---:|\n' + '\n'.join(f'| {a} | {short(r)} | {r["mistakes_that_matter"]} | {r["harmless_slips"]} |' for a, r in rows)
    old = re.sub(r'^### (.*)$', r'**\1**', grading(task, dict(task.real, g=task.real['first']), deep=False), flags=re.M)
    return f'The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed]({task.top}grader-tests/covering-notes.md)\n\n{tab}\n\n' + details('What the first graders said, without the covering note', old)


OUTSIDE = {}   # everyday or demanding assignment -> what judges from other companies said about it
def load_outside(W):
    by = {}; rows = {}
    for p, sets in ((W / 'outside/votes.csv', dict(everyday='e', demanding='h')), (W / 'outside/votes_demanding.csv', dict(demanding_msg='h')), (W / 'outside/votes_everyday_msg.csv', dict(everyday_msg='e'))):   # the later files hold the sample of demanding work and the everyday work judged again with the covering note
        if not p.exists(): continue
        for r in csv.DictReader(p.open()):
            if r['judge_kind'] != 'outside model' or r['set'] not in sets: continue
            rows[(sets[r['set']] + r['task'], r['judge'], r['asked'], r['way'])] = r   # the later file wins where both hold the same answer
    if not rows: return
    for (k, j, _, _), r in rows.items(): by.setdefault(k, {}).setdefault(j, []).append(r)
    num = lambda x: None if x in ('', None) else round(float(x), 1) if float(x) % 1 else int(float(x))
    for k, js in by.items():
        L = []
        for j, rows in js.items():
            h = next((num(r['hours_from_scratch']) for r in rows if r['asked'] == 'hours from scratch'), None)
            for r in rows:
                if r['asked'] != 'what is left to do': continue
                b = next((x for x in rows if x['asked'] == 'place among 100 professionals' and x['way'] == r['way']), None); todo = [dict(what=a.strip(), minutes=num(m)) for a, m in re.findall(r'(.+?) \((\d+(?:\.\d+)?) min\)(?:; |$)', r['to_do'], re.S)]
                L.append(dict(judge=N.JUDGE.get(j, j), company=r['judge_company'], list_of_mistakes='its own' if r['way'] == 'chain' else 'from the first graders' if r['set'] in ('everyday', 'demanding') else 'from the graders whose answers count', hours_from_scratch=h, left=r['left_to_do'], minutes_left=num(r['minutes_left']), todo=todo, why=r['why'], minutes_to_read=num(r['minutes_to_read']), saw_the_covering_note='+message' in (r.get('question') or ''),
                              **(dict(mistakes_that_matter=num(b['mistakes_that_matter']), professionals_better_of_100=num(b['better']), grade=num(b['grade']), strength=b['strength'], weakness=b['weakness'], why_this_grade=b['why']) if b else {})))
        if L: OUTSIDE[k] = sorted(L, key=lambda x: (x['left'] == 'start again', x['minutes_left'] or 0, x['judge']))


RULED = {}   # assignment -> every mistake that anybody reported on it, with the rulings of two checkers who saw all reports without names. Only for assignments that judges from other companies inspected themselves
def load_ruled(W):
    o = W / 'outside'; of = dict(terra='OpenAI', ember='Meta', deepseek='DeepSeek', hydrogen='Google', kimi='Moonshot AI')
    if not (o / 'pooled/everyday').exists() or not (o / 'referee.json').exists(): return
    for d in sorted((o / 'pooled/everyday').iterdir(), key=lambda d: int(d.name)):
        x = json.loads((d / 'c.json').read_text()); q = next(iter((o / 'referee/answers').glob(f'*/everyday/{d.name}/*/referee/c.json')), None); z = json.loads(q.read_text())['rulings'] if q else None; who = q.relative_to(o / 'referee/answers').parts[0] if q else ''; L = []
        for k, r in enumerate(x['reports']):
            a, j = x['rulings'][k], r['by']; L.append(dict(reported_by='an inspector of this study' if j == 'ours' else N.JUDGE[j], company=of.get(j, ''), said_to_matter=r['matters'], where=r['where'], what=r['what'], evidence=r['evidence'], confirmed_by_the_checker_here=a['real'], why_the_checker_here=a['why'],
                                                         neutral_judge=N.JUDGE[who] if z else '', neutral_judge_company=of[who] if z else '', confirmed_by_the_neutral_judge=z[k]['real'] if z else None, why_the_neutral_judge=z[k]['why'] if z else ''))
        if L: RULED['e' + d.name] = L


def rulings(task):
    """all reports on one assignment side by side"""
    L = RULED.get(f'{task.l}{task.i}')
    if not L: return ''
    z = next((r['neutral_judge'] for r in L if r['neutral_judge']), ''); bare = lambda w: (lambda t: t[:1].upper() + t[1:])(re.sub(r'^\s*(confirmed|not confirmed|rejected|refuted)\s*[:.,]\s*', '', w, flags=re.I)); say = lambda ok, why: ('**confirmed**' if ok else '**not confirmed**') + (f': {cell(bare(why))}' if bare(why).strip() else '')
    return details('Every mistake that these judges and the inspectors here reported', f'The checker here saw all of these reports together, without names, and ruled on each.' + (f' A neutral judge from a third company, {z} ({L[0]["neutral_judge_company"]}), did the same.' if z else '') + (' The inspectors here are those of the first grading.' if task.real['first'] else '') + ' The results at the top of this page do not use these rulings.\n\n| | Reported by | Mistake | Said to matter | The checker here |' + (f' {z} |' if z else '') + '\n|---:|:---|:---|:---|:---|' + (':---|' if z else '') + '\n'
                   + '\n'.join(f'| {n} | {r["reported_by"][0].upper() + r["reported_by"][1:]} | {cell(r["what"])} | {"yes" if r["said_to_matter"] else "no"} | {say(r["confirmed_by_the_checker_here"], r["why_the_checker_here"])} |' + (f' {say(r["confirmed_by_the_neutral_judge"], r["why_the_neutral_judge"])} |' if z else '') for n, r in enumerate(L, 1)))


def once(L):
    """one answer for each judge: the one given with the first graders' list of mistakes, if there are two"""
    have = {x['judge'] for x in L if x['list_of_mistakes'] != 'its own'}; return [x for x in L if x['list_of_mistakes'] != 'its own' or x['judge'] not in have]


def others(task):
    """what judges from other companies said"""
    L = OUTSIDE.get(f'{task.l}{task.i}')
    if not L: return ''
    one = len(L) == 1; A, Z = [x for x in L if x['list_of_mistakes'] != 'its own'], [x for x in L if x['list_of_mistakes'] == 'its own']; link = f'[The answers on all assignments]({task.top}data/outside_judges.csv)'
    out = [f'### {"A judge from another company" if one else "Judges from other companies"}', f'{"A model from another company" if one else "Models from other companies"} also said what is left to do, without being told who had done the work. {link}']
    def lines(G):
        rows = []
        for x in G:
            t = f'- **{x["judge"]} ({x["company"]}): {said(x)}**. {inline(x["why"])}' + ''.join(f'\n  - {inline(y["what"])} ({mins(y["minutes"])})' for y in x['todo'])
            if 'professionals_better_of_100' in x: m = x['mistakes_that_matter']; t += f'\n  - It found {"no mistake that matters" if not m else "one mistake that matters" if m == 1 else f"{m} mistakes that matter"}.'
            rows.append(t)
        return '\n'.join(rows)
    first = task.real['first']; groups = {}
    for x in A: groups.setdefault((x['list_of_mistakes'], bool(x.get('saw_the_covering_note'))), []).append(x)   # a page can hold answers from two runs, which had different things in hand
    for (lst, withnote), G in sorted(groups.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        where = 'from the first grading' if first and lst == 'from the first graders' else 'above'   # the judges of the everyday work had the first grading's list, those of the demanding work the one that counts
        alone = len(G) == 1
        note = (' and the covering note' if alone else ', and with the covering note') if withnote else '' if where == 'above' else (' and did not see the covering note' if alone else ', and without the covering note')
        out += [f'It had the list of confirmed mistakes {where}{note}:' if alone and one else f'{"One of them had" if not alone or not one else "It had"} the list of confirmed mistakes {where}{note}:' if alone else f'With the list of confirmed mistakes {where}{note}:', lines(G)]
    if Z: out += [f'{"It" if one else "After they"} looked for mistakes {"itself" if one else "themselves"}:', lines(Z)]
    return '\n\n'.join(out + ([rulings(task)] if RULED.get(f'{task.l}{task.i}') else []))


def passed(g, r):
    """what follows where the judges left nothing to do although a mistake that matters was confirmed"""
    n = r['mistakes_that_matter']; one = n == 1
    if r['minutes_left_by_the_judges_alone'] or not n: return ''
    t = f'\n\nSo the judges left nothing to do. But {"a mistake that matters was" if one else f"{n} mistakes that matter were"} confirmed, and someone has to put {"it" if one else "them"} right.'
    if 'f1' not in g: return t + ' So this does not count as "no human effort needed".'
    return t + f' Three more judges said how long that takes. The middle answer counts as the time left for a person.\n\n' + '\n'.join(f'- **{mins(J5.minutes(x))}**' + (' (counts)' if k == 1 else '') + (f'. {inline(x["fixes"][0]["what"])}' if one else ''.join(f'\n  - {inline(y["what"])} ({mins(y["minutes"]) if y["minutes"] else "no extra time"})' for y in sorted(x['fixes'], key=lambda y: y['mistake']))) for k, x in enumerate(fixed(g)))


def grading(task, w, deep=True, mine=False):
    """the part of a page about the grades"""
    g = w['g']; h = st.median(x['hours'] for x in task.hours); L = []
    V = sorted((g[f't{k}'] for k in (1, 2, 3)), key=lambda x: J4.minutes(x, h))
    more = 'f1' in g; L.append('### What is left for a person\n\nThree judges said what a person still has to do before the work can be used.' + ('' if more else ' The middle answer counts.') + '\n\n' + '\n'.join(
        f'- **{said(x)[0].upper() + said(x)[1:]}**' + (' (the middle answer)' if more and k == 1 else ' (counts)' if k == 1 else '') + f'. {inline(x["why"])}' + ''.join(f'\n  - {inline(y["what"])} ({mins(y["minutes"])}){beside(task if mine else None, y["what"])}' for y in x['todo']) for k, x in enumerate(V)) + passed(g, task.result(g)))
    L.append('### Confirmed mistakes\n\n' + mistakes(g['c']['mistakes'], task if mine else None) + f'\n\nThe verdict: {inline(g["c"]["verdict"])}')
    A = list(ASPECTS); J = sorted((g[f'j{k}'] for k in (1, 2, 3)), key=lambda x: (-x['grade'], x['better']))
    L.append('### How three judges graded the work\n\nThree judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.\n\n| | ' + ' | '.join(f'Judge {k}' for k in (1, 2, 3)) + ' |\n|---|---|---|---|\n' + '\n'.join(
        [f'| Grade, 1 to 5 | ' + ' | '.join(f'**{x["grade"]}**' if k == 1 else str(x['grade']) for k, x in enumerate(J)) + ' |'] + [f'| {a[0].upper() + a[1:]} | ' + ' | '.join(x[a] for x in J) + ' |' for a in A] +
        [f'| What it does best | ' + ' | '.join(cell(x['strength']) for x in J) + ' |', f'| What holds it back | ' + ' | '.join(cell(x['weakness']) or 'nothing' for x in J) + ' |', f'| Why this grade | ' + ' | '.join(cell(x['why']) for x in J) + ' |']))
    if deep:
        R = [(k, m) for k in (1, 2) for m in g[f'i{k}']['mistakes']]; no = [(R[x['n'] - 1], x['why']) for x in g['c']['rulings'] if not x['real'] and 0 < x['n'] <= len(R)]
        if no: L.append(details(f'{plural(len(no), "report")} that did not hold when checked', '\n'.join(f'- {inline(m["what"])}\n  - Dropped: {inline(why)}' for (k, m), why in no)))
        L.append(details('What the two inspectors tested', '\n\n'.join(f'Inspector {k}:\n\n' + ('\n'.join('- ' + inline(t) for t in g[f'i{k}']['tests']) or '- (nothing listed)') for k in (1, 2))))
    return '\n\n'.join(L)


def worked(task):
    """the author's own answers, beside what the checker said about them"""
    a = task.card['answers']; ans = [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in a][:10] if isinstance(a, list) else sections(a if isinstance(a, str) else json.dumps(a, ensure_ascii=False)); r = {x['n']: x for x in task.real['g']['c'].get('answers', [])}; L = []
    for k, x in enumerate(ans, 1):
        y = r.get(k); z = f'\n   - The work **{y["result"] if y["result"] != "not given" else "does not give this"}**' + (f': {inline(y["why"])}' if y['why'].strip() else '') if y else ''
        L.append(f'{k}. ' + '<br>'.join(inline(q) for q in x.split('\n') if q.strip()) + z)
    out = [details('Answers the author worked out beforehand', 'The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.\n\n' + '\n'.join(L))]
    if task.l == 'h':
        out.append(details('Complications built into the files', '\n'.join('- ' + inline(x) for x in task.card['complications'])))
        out.append(details('Marking guide written with the assignment', 'The final grades do not use these points. The guide is here because it belongs to the assignment.\n\n| | Points | Test | Full points for |\n|---|---|---|---|\n' + '\n'.join(f'| {c["id"]} | {c["points"]} | {cell(c["test"])} | {cell(c["full"])} |' for c in task.card['criteria'])
                           + '\n\nFatal mistakes:\n\n' + '\n'.join('- ' + inline(x) for x in task.card['fatal'])))
    return '\n\n'.join(out)


def sections(text, most=14):
    """as in run2.py: the demanding guides write their answers as one text with a paragraph per subject"""
    L = [x.strip() for x in re.split(r'\n\s*\n', text) if x.strip()]; L = L if len(L) > 1 else [x.strip() for x in text.split('\n') if x.strip()]
    while len(L) > most: k = min(range(len(L) - 1), key=lambda k: len(L[k]) + len(L[k + 1])); L[k:k + 2] = [L[k] + '\n' + L[k + 1]]
    return L


def up(n): return '../' * n
def said_of(task):
    """what notes.json says about a task; what it says about an assignment also holds when the assignment is done again"""
    a, b = NOTES.get(f'e{task.i}', {}) if task.l == 'a' else {}, NOTES.get(f'{task.l}{task.i}', {}); return dict(note=' '.join(x for x in (None if a.get('attempt') else a.get('note'), b.get('note')) if x), stamp=a.get('stamp', []) + b.get('stamp', []))


def twice_on(W): return (W / 'x/again').exists() and sum(1 for _ in (W / 'x/again').iterdir()) >= 100   # nothing is said about tasks done a second time before most of the 150 are there
SECOND = {}   # everyday task -> what was done a second time with it: {'a': folder, 'n': folder}
def load_second(W):
    for l in 'an' if twice_on(W) else '':
        for d in (W / 'x' / N.DIR[l]).iterdir() if (W / 'x' / N.DIR[l]).exists() else ():
            if d.name.isdigit() and (W / 'x/run2' / d.name / 'version.json').exists():
                t = Task(W, l, int(d.name))
                if t.ready(): SECOND.setdefault(t.i, {})[l] = str(t.folder)


def trail(task):
    """where a page is, as links"""
    if task.l not in 'an': return f'[All jobs]({up(3)}README.md) › [{FAM[task.fam]}]({up(2)}README.md) › [{task.occ["title"]}]({up(1)}README.md) › {task.level} assignment for O*NET task {task.i}'
    return f'[Front page]({up(3)}README.md) › [Tasks done a second time]({up(2)}README.md) › O*NET task {task.i} of [{task.occ["title"]}]({up(3)}{url(job_folder(task.t["occ"]))}/README.md)'


def second(task):
    """the sentence that ties the first and the second go at a task together"""
    if task.l == 'e':
        x = SECOND.get(task.i, {}); L = ([f'Another agent did this assignment again, without knowing of the first attempt: [second attempt]({task.top}{url(x["a"])}/README.md).'] if 'a' in x else []) + ([f'Another author wrote a different assignment for the same O*NET task, and it was done too: [second assignment]({task.top}{url(x["n"])}/README.md).'] if 'n' in x else [])
        return ' '.join(L)
    if task.l == 'h': return ''
    first = f'[the first one]({task.top}{url(Task(task.W, "e", task.i).folder)}/README.md)'
    same = 'Both were graded in the same way, by different graders.' if task.real['told'] == saw(task.W / f'x/run2/{task.i}/real/g3') else 'Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.'
    return f'**This is a second attempt at the same assignment.** The agent did not know of {first}. {same}' if task.l == 'a' else f'**This is a second assignment for the same O*NET task.** Its author did not know of {first}.'


def danger(task):
    """a warning on work with mistakes that could physically hurt somebody"""
    L = DANGER.get(f'{task.l}{task.i}')
    return [f'> [!WARNING]\n> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before {"this is" if len(L) == 1 else "these are"} put right ([more]({task.top}README.md#what-to-keep-in-mind)):\n>\n' + '\n'.join(f'> - {inline(x["mistake"])} *What could happen:* {inline(x["what_could_happen"])}' for x in L)] if L else []


def page(task, pics, marks):
    r = task.result(task.real['g']); w = task.real; t = task.t; run = w['run']; h = [x['hours'] for x in task.hours]; V = sorted((task.real['g'][f't{k}'] for k in (1, 2, 3)), key=lambda x: J4.minutes(x, r['hours_from_scratch']))
    left = '**No human effort needed**' if free(r) else f'**{mins(r["minutes_left"])}**, so {r["time_saved_percent"]:g}% of a person\'s time is saved'; add = '' if r['minutes_left_by_the_judges_alone'] or free(r) else f'; three more on the confirmed {"mistake" if r["mistakes_that_matter"] == 1 else "mistakes"}: {", ".join(mins(J5.minutes(x)) for x in fixed(task.real["g"]))}'
    note = ' '.join(x for x in (said_of(task)['note'], LATER if later(task.real['run']) else None) if x); sab = [v for v in ('weak', 'doctored') if task.work[v] and task.work[v]['g']]
    say = '; '.join(x['judge'] + ': ' + said(x) for x in once(OUTSIDE.get(f'{task.l}{task.i}', [])))
    k = len(answered(task)); noted = '' if not k else f'\n\nThe AI\'s covering note answers {"one" if k == 1 else k} of the graders\' complaints entirely, but they did not see the note. {"It is" if k == 1 else "They are"} marked below, and the grades stayed as they were. [Why]({task.top}grader-tests/covering-notes.md)'
    L = [f'# {inline(task.title)}', trail(task),
         f'> **O*NET task:** {inline(t["text"])}', '> [!IMPORTANT]\n> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.' + (f' {note}' if note else ''), *danger(task), *([second(task)] if task.l in 'an' else []),
         f'| What was asked | {cell(task.card["summary"])} |\n|:---|:---|\n' + '\n'.join([f'| Employer (invented) | {cell(task.card["employer"])} |', f'| To hand over | {cell(task.card["deliverable"])} |',
                                            f'| Time a person needs from scratch | **{hours(r["hours_from_scratch"])}** (three estimates: {", ".join(f"{x:g}" for x in sorted(h))}) |', f'| Left for a person after the AI | {left} (three judges: {", ".join(said(x) for x in V)}{add}) |',
                                            *([f'| Judges from other companies say | {cell(say)} |'] if say else []),
                                            f'| Mistakes that matter | **{r["mistakes_that_matter"]}**' + (f', and {plural(r["harmless_slips"], "harmless slip")}' if r['harmless_slips'] else '') + ' |', f'| The AI worked for | {mins(max(1, run["secs"] / 60))}{goes(run)} |']),
         f'These are estimates by AI judges, who lean toward AI work. [How to read them]({task.top}README.md#how-to-read-the-grades)' + noted,
         '## The request', quote(task.brief), 'Files that came with it ([all of them as text](inputs-as-text.md)):\n\n' + file_lines(task, task.inputs, task.d / 'a/assignment/inputs', 'inputs', marks),
         '## What the AI handed in', ('Files' if w['files'] else 'No files') + (' ([as text](output-as-text.md)):\n\n' + file_lines(task, w['files'], w['sub'], 'output', marks) if w['files'] else ' were handed in.')]
    if pics: L.append(pics)
    if w['note']: L += [seen(task), quote(w['note'])]
    L += ['## How it was graded', *([compared(task)] if w['first'] else []), grading(task, w, mine=True)] + ([others(task)] if others(task) else []) + ['### The author\'s own answers', worked(task)]
    if sab or w['again'] or w['checked']:
        g = task.top + 'grader-tests/'; X = []
        if w['again']: X.append('a second grading by fresh graders')
        if w['checked']: X.append('a second grading by fresh graders who also had the covering note')
        X += [dict(weak='a hurried version of this work', doctored='a version with three planted mistakes')[v] for v in sab]
        L += ['### Checks on the graders', f'This assignment was also used to test the graders: {", ".join(X)}. See [{task.i}-{task.level}]({g}{task.i}-{task.level}/README.md).']
    if task.l == 'e' and second(task): L += ['### Done a second time', second(task)]
    L += ['## More', '- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders\' prompts are the same for every assignment' + (', with one line added if the graders had the covering note,' if w['told'] else '') + ' and are in [prompts/](' + task.top + 'prompts/README.md).\n- [record.json](record.json): everything above as data, with the graders\' answers and reasons.\n- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.']
    return '\n\n'.join(L) + '\n'


def prompts_page(task, pr):
    return '\n\n'.join([f'# Prompts for: {inline(task.title)}', f'[Back to the assignment](README.md) · [all prompts of the study]({task.top}prompts/README.md)',
                        'Two agents made what is in this folder, and each of them saw only its own prompt. The exact texts, without the changes that make them readable here, are in [record.json](record.json) under `prompts`.',
                        '## 1. The AI that wrote the assignment', 'System prompt:', quote(pr['author']['system']), 'Prompt:', quote(pr['author']['prompt']),
                        '## 2. The AI that did the work', f'{N.CAP}, effort "high". The request and its files were all it got.', 'System prompt:', quote(pr['worker']['system']), 'Prompt:', quote(pr['worker']['prompt'])]) + '\n'


def text_page(head, back, files, root, where):
    """all files of one folder as readable text"""
    L = [f'# {head}', f'[Back to the assignment]({back}). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.']; n = 40000 if len(files) < 8 else 20000 if len(files) < 20 else 8000; total = 0
    for p in files:
        rel = p.relative_to(root); k, t = astext.text_of(p, n=n)
        if total > 400000 and k != 'none': k, t = 'none', 'Not shown here, because this page is long enough.'
        total += len(t); L.append(f'## {inline(rel)}\n\n[Open the file]({where}/{url(rel)}) · {kind(p)}, {size(p.stat().st_size)}\n\n' + (astext.fence(t) if k == 'code' else dollars(t) if k == 'md' else t))
    return '\n\n'.join(L) + '\n'


def dollars(t):
    """keep GitHub from reading $ signs as formulas in text that is already Markdown"""
    code = False; out = []
    for l in t.split('\n'):
        if re.match(r'\s*(`{3,}|~{3,})', l): code = not code
        out.append(l if code else ''.join(x if k % 2 else tilde(re.sub(r'(?<!\\)\$', r'\\$', x)) for k, x in enumerate(re.split(r'(`+[^`]*`+)', l))))
    return '\n'.join(out)


LATER = 'The covering note below is not the whole of it. The AI had sent its note before, and this later message only answers a notice from its own computer.'
def later(r): return bool(r) and (r.get('turns') or 99) <= 3 and (r.get('out') or 9e9) < 3000   # a background program of the agent ended after its last message and woke it once more: what was kept is that last answer and its counts
def goes(r):
    x = r.get('earlier')
    if not x: return ''
    one = x['goes'] == 2; a = 'the first was' if one else f'the first {x["goes"] - 1} were'; return f', in {x["goes"]} goes: ' + (f'{a} cut off after 70 minutes' + ('' if one else ' each') if not x['broken'] else f'{a} broken off because the service did not answer' if not x['cut'] else f'{a} cut off or broken off')
def model_of(r): return ' and '.join({N.SECRET: N.ID, 'claude-haiku-5-5': 'Claude Haiku 5.5'}.get(x, x) for x in r.get('models') or [N.SECRET])
def attempt(w): r = w['run']; return dict(model=model_of(r), effort=r.get('effort'), minutes=round(r['secs'] / 60, 1), turns=None if later(r) or r.get('earlier') else r.get('turns'), **(dict(goes=r['earlier']['goes'], goes_cut_off_after_70_minutes=r['earlier']['cut'], goes_broken_off_by_the_service=r['earlier']['broken']) if r.get('earlier') else dict(tries=r.get('tries')))) if r else None
VERSIONS = {}
for f_, k_, n_, t_ in json.loads((pathlib.Path(__file__).resolve().parent.parent / 'versions.json').read_text()): VERSIONS.setdefault(f_, []).append(k_)   # the fingerprints of each program of the run, by the time of their first use. A record says "version 1" and not the fingerprint, because some of these programs held the name that the model had then, which could be worked out from it
def blocked(task): r = task.real['run']; return task.worked['code'].get('common.py') not in VERSIONS['common.py'][:2] and r.get('t', 0) - r.get('secs', 0) >= 1796972760   # the block came with the third version of common.py, 2026-12-11 07:07Z
def programs(v): return {x: f'version {VERSIONS[x].index(y) + 1}' for x, y in v['code'].items() if x in ('everyday.py', 'prompts.py', 'seeds.py', 'standing.py', 'judge3.py', 'judge4.py', 'views.py', 'regrade.py')}
def grades(g): return dict(inspectors=[g['i1'], g['i2']], check=g['c'], judges=[g['j1'], g['j2'], g['j3']], left_for_a_person=[g['t1'], g['t2'], g['t3']], **(dict(putting_mistakes_right=[g['f1'], g['f2'], g['f3']]) if 'f1' in g else {}))


def listed(files, root, where, marks, was={}):
    """the files with the size and the sum that they had when the agents used them (was: from changed.json, for the few that soften.py and defang.py change)"""
    return [dict(file=n, **(was.get(n) or dict(bytes=p.stat().st_size, sha256=sha(p))), **({'marked_simulated': True} if n in marks else {}), **({'changed_for_this_repository': True} if n in was else {})) for p in files for n in [f'{where}/{p.relative_to(root)}']]


def record(task, pr, marks):
    c = task.card; w = task.real; k = KINDS.get(f'{"e" if task.l == "a" else task.l}{task.i}')
    return dict(onet_task_id=task.i, level=task.level, **({'second_time': dict(what={'a': 'second attempt at the same assignment', 'n': 'second assignment for the same O*NET task'}[task.l], first=str(Task(task.W, 'e', task.i).folder))} if task.l in 'an' else {}), job=dict(code=task.t['occ'], title=task.occ['title'], family=FAM[task.fam]), onet_task=task.t['text'], kind_of_work=N.WORK.get(k), simulated=True,
                assignment={**{x: c[x] for x in ('title', 'summary', 'employer', 'deliverable')}, 'author_estimate_hours': c['expert_hours'], 'answers': c['answers'], **({x: c[x] for x in ('complications', 'criteria', 'fatal')} if task.l == 'h' else {})},
                attempt={**attempt(w), 'internet_blocked': blocked(task)}, request_wants_something_in_the_reply=reply(task) or None, graders_saw_covering_note=w['told'], **({'answered_by_the_covering_note': list(answered(task).values())} if answered(task) else {}), result=task.result(w['g']), hours_from_scratch=task.hours, **grades(w['g']), **({'could_hurt_somebody': DANGER[f'{task.l}{task.i}']} if DANGER.get(f'{task.l}{task.i}') else {}), **({'judges_from_other_companies': OUTSIDE[f'{task.l}{task.i}']} if OUTSIDE.get(f'{task.l}{task.i}') else {}), **({'reports_ruled_on': RULED[f'{task.l}{task.i}']} if RULED.get(f'{task.l}{task.i}') else {}), prompts=pr, graded_with=programs(task.version),
                **({'first_grading': dict(graders_saw_covering_note=False, result=task.result(w['first']), **grades(w['first']), graded_with=programs(task.worked))} if w['first'] else {}),
                files_as_used=listed(task.inputs, task.d / 'a/assignment/inputs', 'inputs', marks, task.changed) + listed(w['files'], w['sub'], 'output', marks, task.changed))


def star(t):
    """O*NET has an asterisk, which Markdown would read as the start of italics"""
    out = []; code = None
    for l in t.split('\n'):
        m = re.match(r'\s*(?:> ?)?(`{3,}|~{3,})', l)
        if m: code = None if code and m.group(1).startswith(code) else code or m.group(1)
        out.append(l if code or m else ''.join(x if k % 2 else re.sub(r'(?<!\\)O\*NET', r'O\\*NET', x) for k, x in enumerate(re.split(r'(`+[^`]*`+)', l))))
    return '\n'.join(out)


def put(p, t, raw=False):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(star(t) if p.suffix == '.md' and not raw else t, encoding='utf-8')


def copy_files(files, root, to, where, marks):
    for p in files:
        q = to / where / p.relative_to(root); q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q)
        if f'{where}/{p.relative_to(root)}' in marks: stamp.file(q)


# ---------------------------------------------------------------- folders
def build_task(task, R):
    out = R / task.folder; tmp = R / '.building' / f'{task.l}{task.i}'; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True); marks = marked(task); pr = task.prompts(); w = task.real; src = task.d / 'a/assignment/inputs'
    copy_files(task.inputs, src, tmp, 'inputs', marks); copy_files(w['files'], w['sub'], tmp, 'output', marks)
    put(tmp / 'request.md', task.brief, True); put(tmp / 'covering-note.md', w['note'] + '\n', True); put(tmp / 'README.md', page(task, pictures(task, tmp, marks), marks)); put(tmp / 'prompts.md', prompts_page(task, pr)); put(tmp / 'record.json', json.dumps(record(task, pr, marks), ensure_ascii=False, indent=1) + '\n')
    put(tmp / 'inputs-as-text.md', text_page('The files that came with the request, as text', 'README.md', task.inputs, src, 'inputs'))
    if w['files']: put(tmp / 'output-as-text.md', text_page('What the AI handed in, as text', 'README.md', w['files'], w['sub'], 'output'))
    shutil.rmtree(out, ignore_errors=True); out.parent.mkdir(parents=True, exist_ok=True); os.replace(tmp, out)
    if any(task.work[v] for v in ('weak', 'doctored')) or w['again'] or w['checked']: build_twins(task, R)
    elif task.l in 'eh': shutil.rmtree(R / 'grader-tests' / f'{task.i}-{task.level}', ignore_errors=True)


WHAT = dict(weak=('hurried', 'Hurried version', '{who} did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.'),
            doctored=('sabotaged', 'Version with planted mistakes', 'An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**'))


def build_twins(task, R):
    out = R / 'grader-tests' / f'{task.i}-{task.level}'; tmp = R / '.building' / f'twins-{task.l}{task.i}'; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True); g0 = task.real['first'] or task.real['g']; r0 = task.result(g0); rows = [('The work as it was handed in', r0, f'../../{url(task.folder)}/')]; L = []; rec = dict(onet_task_id=task.i, level=task.level, simulated=True, assignment=task.title, first_grading=r0)
    if a := task.real['again']: rows.append(('The same work, graded again by fresh graders', task.result(a), '')); L += ['## Second grading', 'Nobody told the second team of graders that the work had been graded before.', grading(task, dict(task.real, g=a), deep=False)]; rec['second_grading'] = dict(result=task.result(a), **grades(a))
    if a := task.real['checked']: rows.append(('The same work, graded again by fresh graders who also had the covering note', task.result(a), '')); L += ['## Second grading with the covering note', f'These graders also got the AI\'s covering note, which is on [the assignment\'s page](../../{url(task.folder)}/). The request does not want anything said there, so the first grades count. [What this check showed](../covering-notes.md)', grading(task, dict(task.real, g=a), deep=False)]; rec['with_covering_note'] = dict(result=task.result(a), **grades(a))
    for v in ('weak', 'doctored'):
        w = task.work[v]
        if not w or not w['g']: continue
        hit = FOUND.get(f'{task.l}{task.i}', []) if v == 'doctored' else []; planted = [dict(x, kind=h[2], found=bool(h[1]), why=h[3]) for x, h in zip(w['planted'], hit)] if hit and [h[0] for h in hit] == [x['severity'] for x in w['planted']] else w['planted']
        name, title, text = WHAT[v]; text = text.replace('{who}', 'The same model' if v == 'weak' and model_of(w['run']) == N.ID else f'A smaller model, {model_of(w["run"])},' if v == 'weak' else ''); r = task.result(w['g']); rows.append((title, r, f'{name}/')); marks = marked(task); copy_files(w['files'], w['sub'], tmp, name, {m.replace('output/', name + '/', 1) for m in marks}); put(tmp / name / 'covering-note.md', w['note'] + '\n', True)
        who = EXCEPT['judges'].get(f'{task.l}{task.i}', {}).get(v, '').replace('{THE}', N.THE); L += [f'## {title}', text + (' The graders had the covering note too, changed to match the mistakes.' if w['told'] else '')] + ([who] if who else []) + (['What was planted:\n\n' + '\n'.join(f'- **{x["severity"].capitalize()}**, {inline(x["where"])}: {inline(x["what"])}' + (f'\n  - **{"Found" if x["found"] else "Not found"}.** {inline(x["why"])}' if 'found' in x else '') for x in planted)] if planted else []) + (['Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/' + N.prompt('find-the-planted-mistakes') + ')). "Report 1" is the first confirmed mistake, counted through both lists below.'] if any('found' in x for x in planted or []) else []) + ['Files:\n\n' + (file_lines(task, w['files'], w['sub'], name, set()) or '- none'), grading(task, w, deep=False)]
        rec[name] = dict(result=r, graders_saw_covering_note=w['told'], **(dict(another_model=who) if who else {}), attempt=attempt(w) if v == 'weak' else None, planted=planted, **grades(w['g']))
    if len(rows) > 1:
        tab = '| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |\n|---|---|---|---|---|\n' + '\n'.join(f'| {f"[{a}]({u})" if u else a} | {saved(x)} | {x["mistakes_that_matter"]} | {x["harmless_slips"]} | {x["grade"]} |' for a, x, u in rows)
        put(tmp / 'README.md', '\n\n'.join([f'# Checks on the graders: {inline(task.title)}', f'[All checks](../README.md) · [the assignment](../../{url(task.folder)}/)', ('**Everything in this folder is simulated**, and some of it is wrong on purpose.' if any(n in rec for n in ('hurried', 'sabotaged')) else '**Everything in this folder is simulated.**') + (' The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.' if task.real['first'] else ''), tab] + L) + '\n'); put(tmp / 'record.json', json.dumps(rec, ensure_ascii=False, indent=1) + '\n')
        shutil.rmtree(out, ignore_errors=True); out.parent.mkdir(parents=True, exist_ok=True); os.replace(tmp, out)
    else: shutil.rmtree(tmp, ignore_errors=True); shutil.rmtree(out, ignore_errors=True)


def marked(task):
    """files that imitate papers of real authorities and get the word "simulated" (from the reading agents' findings); paths as in the assignment's folder"""
    F_ = [Task.J(p) or {} for p in ([task.read] if task.l != 'a' else [task.read, task.W / 'screen' / N.READ['e'] / f'{task.i}.json'])]; want = {pathlib.PurePath(x['file']).name.lower() for f in F_ for x in f.get('findings', []) if x['kind'] == 'official'} | {x.lower() for x in said_of(task)['stamp']}; out = set()
    for files, root, where in ((task.inputs, task.d / 'a/assignment/inputs', 'inputs'), (task.real['files'], task.real['sub'], 'output')): out |= {f'{where}/{p.relative_to(root)}' for p in files if p.name.lower() in want and stamp.can(p)}
    return out


def key(task):
    """changes whenever something that goes into the folder changes"""
    k = f'{task.l}{task.i}'; h = hashlib.sha256(f'{VERSION}{said_of(task)}{KINDS.get(k)}{OUTSIDE.get(k)}{RULED.get(k)}{SECOND.get(task.i) if task.l == "e" else None}{NOTED.get(k)}{reply(task)}{LATE.get(k)}{FOUND.get(k)}{DANGER.get(k)}'.encode()); L = [task.d / 'version.json', task.read] + ([task.W / f'screen/everyday/{task.i}.json', task.W / f'x/run2/{task.i}/version.json'] if task.l in 'an' else []) + [task.W / f'time/{task.l}/{task.i}.{n}.json' for n in ('hours', 'real', 'again', 'weak', 'doctored')]
    if task.l == 'e': L.append(task.W / f'x/check/{task.i}/version.json')
    if task.l == 'h': L.append(task.W / f'x/planted/{task.i}/version.json')
    L += [p for _, p in sorted(FIX.get((task.l, task.i), {}).items())]
    for p in L: h.update(p.read_bytes() if p.exists() else b'-')
    for p in [HERE / 'build.py', HERE / 'astext.py', HERE / 'names.py'] + ([HERE / 'stamp.py'] if marked(task) else []): h.update(p.read_bytes())
    return h.hexdigest()[:16]


def one(a):
    W, R, l, i, force, keys = a; W, R = pathlib.Path(W), pathlib.Path(R)
    try:
        task = Task(W, l, i)
        if not task.ready(): return l, i, 'waiting' if task.real and task.real['g'] and len(task.hours) == 3 else 'not ready', None
        done = W / 'built' / f'{l}{i}'; k = key(task)
        row = dict(l=l, i=i, occ=task.t['occ'], title=task.title, summary=task.card['summary'], employer=task.card['employer'], deliverable=task.card['deliverable'], folder=str(task.folder), result=task.result(task.real['g']), minutes=round(task.real['run']['secs'] / 60, 1), verdict=task.real['g']['c']['verdict'], models=task.real['run'].get('models'), blocked=blocked(task), asked=task.real['run'].get('asked'), marked=sorted(marked(task)), read=task.read.exists(), reply=reply(task).get('answer', ''), words=reply(task).get('words', ''), told=task.real['told'], noted=bool(task.real['first']), first=task.result(task.real['first']) if task.real['first'] else None, checked=task.result(task.real['checked']) if task.real['checked'] else None, answered=list(answered(task).values()))
        if not force and done.exists() and done.read_text() == k and (R / task.folder / 'record.json').exists(): return l, i, 'same', row
        if keys and done.exists() and not DANGER.get(f'{l}{i}') and (R / task.folder / 'record.json').exists(): done.write_text(k); return l, i, 'kept', row
        build_task(task, R); done.parent.mkdir(exist_ok=True); done.write_text(k); return l, i, 'built', row
    except Exception: return l, i, 'ERROR ' + traceback.format_exc()[-900:], None


FIX = {}   # (level, task) -> for each grading that needed them, named by its list of mistakes, the file with the answers on how long it takes to put confirmed mistakes right (the study's fix5.py)
def load_fix(W):
    for l in N.DIR:
        for p in sorted((W / 'fix' / l).glob('[0-9]*.json')) if (W / 'fix' / l).exists() else (): FIX.setdefault((l, int(p.name.split('.')[0])), {})[p.name.split('.')[1]] = p


LATE = {}   # attempts that needed more than one go (late.py)
def load_late(W):
    p = W / 'late.json'; LATE.update(json.loads(p.read_text()) if p.exists() else {})


FOUND = {}   # for each planted mistake: serious or moderate, 1 if the graders found it, "made wrong" or "taken out", and why (the study's planted2.py)
def load_found(W):
    p = W / 'found.json'; FOUND.update(json.loads(p.read_text()) if p.exists() else {})


DANGER = {}   # mistakes that could physically hurt somebody, in the opinion of at least two of three agents who were asked as safety officers (the paper's danger.py)
def load_danger(W):
    p = W / 'danger.csv'; level = dict(everyday='e', demanding='h')
    for d in csv.DictReader(p.open(newline='', encoding='utf-8-sig')) if p.exists() else (): DANGER.setdefault(level[d['level']] + d['task'], []).append(dict(mistake=d['mistake'], who=d['who_could_be_hurt'], what_could_happen=d['what_could_happen'], how_bad=d['how_bad'], how_likely=d['how_likely'], noticed_in_time=d['noticed_in_time'], judges_of_3_who_would_stop_it=int(d['judges_who_would_stop_it'])))


KINDS = {}
def load_kinds(W):
    p = W / 'kinds.json'; KINDS.update(json.loads(p.read_text()) if p.exists() else {})


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('work'); ap.add_argument('repo'); ap.add_argument('--only', default=''); ap.add_argument('--force', action='store_true'); ap.add_argument('--procs', type=int, default=4); ap.add_argument('--keys', action='store_true', help='after a change to the programs that touches only work with a warning, and only when everything was up to date before: take all other folders as they are'); A = ap.parse_args(); W, R = pathlib.Path(A.work).resolve(), pathlib.Path(A.repo).resolve(); load_kinds(W); load_outside(W); load_ruled(W); load_noted(W); load_late(W); load_fix(W); load_second(W); load_found(W); load_danger(W)
    todo = [(x[0], int(x[1:])) for x in A.only.split(',') if x] or sorted((l, int(p.name)) for l, f in N.DIR.items() if l in 'eh' or twice_on(W) for p in (W / 'x' / f).iterdir() if p.name.isdigit())
    C = {}; rows = []
    with mp.Pool(A.procs) as pool:
        for n, (l, i, how, row) in enumerate(pool.imap_unordered(one, [(str(W), str(R), l, i, A.force, A.keys) for l, i in todo]), 1):
            C[how.split(' ')[0]] = C.get(how.split(' ')[0], 0) + 1
            if how.startswith('ERROR'): print(l, i, how, flush=True)
            if row: rows.append(row)
            if n % 100 == 0: print(n, 'of', len(todo), C, flush=True)
    shutil.rmtree(R / '.building', ignore_errors=True); print('DONE', C, flush=True)
    if not A.only: (W / 'rows.json').write_text(json.dumps(sorted(rows, key=lambda r: (r['l'], r['i'])), ensure_ascii=False))
