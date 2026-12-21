"""All votes in one table, and what they say. Reads the outside judges' votes, the project's own votes on the same pieces, the earlier votes of other Claude models, the votes of human judges (if there are any) and the published scores of GDPval's human experts.
usage: outside.py report      writes votes.csv, results.json, answers.jsonl and results.md in /mnt/shared/outside
       report.py page         writes only results.md again (after a change to reading.md, the summary written by hand)
       report.py table        writes only votes.csv and answers.jsonl (for a piece of work with a folder and a count of its own, see OUTSIDE_HOME in outside.py)"""
import concurrent.futures as cf, csv, functools, json, os, pathlib, re, sys, time
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pieces as P
HOME = pathlib.Path(os.environ.get('OUTSIDE_HOME', '/mnt/shared/outside')); CFG = json.loads((HERE / 'config.json').read_text())
NEW = CFG['our_model']      # the name of the model that did the work and that our own judges run on; change it in config.json and make the report again
MAKER = dict(human='professional', real=NEW, op45='Claude Opus 4.5', op47='Claude Opus 4.7', weak=f'{NEW}, hurried on purpose', doctored=f'{NEW}, with mistakes planted'); ASP = ['accuracy', 'coverage', 'judgment', 'clarity', 'finish']
PUBLISHED = dict(op45=63.1, op47=80.3)      # GDPval: wins plus ties against the professional's work, judged by human experts (human/gdpval_published.csv says where each number comes from)
COLS = ['set', 'task', 'job', 'work_by', 'asked', 'way', 'judge', 'judge_kind', 'judge_company', 'vote', 'left_to_do', 'minutes_left', 'hours_from_scratch', 'time_saved', 'to_do', 'minutes_to_read', 'better', 'grade', *ASP, 'mistakes_that_matter', 'slips', 'prefers', 'strength_of_preference', 'accepts_work', 'accepts_professional', 'shown_as', 'strength', 'weakness', 'why', 'note_visible', 'work_names_an_ai', 'cost_usd', 'seconds', 'served_by', 'question', 'when', 'knows_the_work', 'piece', 'run']
READ = {}      # files already read: the shared folder answers slowly, so everything is read many at a time and only once
def js(f):
    f = str(f)
    if f not in READ: READ[f] = json.loads(pathlib.Path(f).read_text())
    return READ[f]
def many(fun, L):
    with cf.ThreadPoolExecutor(40) as e: return list(e.map(fun, L))
def look(f):
    """the content of a file, or None if it is not there"""
    try: return js(f)
    except (OSError, ValueError): return None
@functools.lru_cache(None)
def vote_files(V):
    """every vote below V. The folders are listed many at a time and only once, because the shared folder answers slowly"""
    def ls(d):
        with os.scandir(d) as L: return [(e.path, e.is_dir()) for e in L if e.name[0] != '.']
    files, level = [], [str(V)] if V.exists() else []
    with cf.ThreadPoolExecutor(40) as e:
        while level: L = [x for y in e.map(ls, level) for x in y]; files += [p for p, d in L if not d and p.endswith('.json')]; level = [p for p, d in L if d]
    return [pathlib.Path(p) for p in sorted(files)]


def place_row(piece, way, judge, kind, company, vote, x, c, **k):
    return dict(set=piece.set, task=piece.id, job=piece.job, work_by=MAKER.get(piece.v, piece.v), asked='place among 100 professionals', way=way, judge=judge, judge_kind=kind, judge_company=company, vote=vote, better=x['better'], grade=x['grade'], **{a: x.get(a, '') for a in ASP}, mistakes_that_matter=sum(m['matters'] for m in c['mistakes']) if c else '', slips=sum(not m['matters'] for m in c['mistakes']) if c else '', strength=x.get('strength', ''), weakness=x.get('weakness', ''), why=x.get('why', ''), piece=piece.name, **k)


def side_row(piece, judge, kind, company, x, vote='v', **k):
    ai = 'A' if x['A'] != 'human' else 'B'; pre = x['prefer']; w = 'equal' if pre == 'equal' else 'the AI work' if pre[0] == ai else "the professional's work"
    return dict(set=piece.set, task=piece.id, job=piece.job, work_by=MAKER.get(piece.v, piece.v), asked='side by side', way='side', judge=judge, judge_kind=kind, judge_company=company, vote=vote, **{a: 'about the same' if x.get(a) == 'same' else 'better' if x.get(a) == ai else 'worse' if x.get(a) else '' for a in ASP}, prefers=w, strength_of_preference='' if pre == 'equal' else pre.split()[1], accepts_work=x.get(f'accept_{ai}', ''), accepts_professional=x.get('accept_' + ('B' if ai == 'A' else 'A'), ''), shown_as=ai, why=x.get('why', ''), piece=piece.name, **k)


def left_row(piece, way, judge, kind, company, vote, x, h, **k):
    """what one judge says is left to do; h = the hours from scratch that count for this judge (its own answer, or the middle of our three)"""
    m = P.T.minutes(x, h); return dict(set=piece.set, task=piece.id, job=piece.job, work_by=MAKER.get(piece.v, piece.v), asked='what is left to do', way=way, judge=judge, judge_kind=kind, judge_company=company, vote=vote, left_to_do=x['left'], minutes_left=round(m, 1), hours_from_scratch=h, time_saved=round(1 - m / (h * 60), 4), to_do='; '.join(f"{t['what']} ({t['minutes']} min)" for t in x['todo']), minutes_to_read=x.get('reading', ''), why=x.get('why', ''), piece=piece.name, **k)


def hours_row(piece, judge, kind, company, vote, x, **k): return dict(set=piece.set, task=piece.id, job=piece.job, work_by='', asked='hours from scratch', way='', judge=judge, judge_kind=kind, judge_company=company, vote=vote, hours_from_scratch=x['hours'], why=x.get('why', ''), piece=f'{piece.set}/{piece.id}', **k)


def made(x): m = x.get('made') or {}; return dict(cost_usd=m.get('cost', ''), seconds=x.get('secs', ''), served_by=', '.join(b for b in m.get('by') or [] if 'stand-in' not in b), question=m.get('question', ''), when=m.get('when', ''))


def collect():
    R = []; seen = {}
    def piece(n):
        if n not in seen: seen[n] = p = P.Piece(n, CFG['never_send']); p.ours = functools.lru_cache(None)(p.ours)
        return seen[n]
    for V, kind in ((HOME / 'votes', 'outside model'), (HOME / 'control', 'control')):      # control = the model of our own judges asked through this same program, to see what the program itself changes
        A = vote_files(V); many(look, A); here = {str(f) for f in A}
        for jd in sorted(V.iterdir()) if V.exists() else []:
            co = (CFG['judges'].get(jd.name) or {}).get('company', '') if kind != 'control' else 'Anthropic'; who = jd.name if kind != 'control' else CONTROL
            for f in A:
                if jd not in f.parents or not re.fullmatch(r'[jth]\d\.json|v\.json', f.name): continue
                s, i, v, way = f.parent.relative_to(jd).parts; x = js(f)
                if way == 'hours': R.append(hours_row(P.Piece(f'{s}/{i}/real'), who, kind, co, f.stem, x, **made(x))); continue
                p = piece(f'{s}/{i}/{v}')
                if f.name[0] == 't': h = f.parents[2] / 'a/hours/h1.json'; R.append(left_row(p, way, who, kind, co, f.stem, x, js(h)['hours'], note_visible=False, **made(x))) if str(h) in here else None; continue
                c = js(f.parent / 'c.json') if str(f.parent / 'c.json') in here else None; seen_ = (p.dir / 'seen.json'); ai = ', '.join(js(seen_)['makers']) if seen_.exists() else ''
                R.append(side_row(p, who, kind, co, x, work_names_an_ai=ai, note_visible=False, **made(x)) if way == 'side' else place_row(p, way, who, kind, co, f.stem, x, c, work_names_an_ai=ai, note_visible=False, **made(x)))
    names = set(seen)
    # the project's own votes: on every GDPval piece, and on every other piece that an outside judge has seen
    G = P.SH / 'gdp/r'
    I = sorted(os.listdir(G)) if G.exists() and (HOME == pathlib.Path('/mnt/shared/outside') or any(n.startswith('gdp/') for n in names)) else []; many(look, [G / i / n for i in I for v in ('real', 'op45', 'op47') for n in [*(f'side3_human_{v}_{k}.json' for k in (1, 2, 3)), *(f'side_human_{v}_{m}.json' for m in EARLIER)]])
    for i in I:
        for v in ('human', 'real', 'op45', 'op47'): names.add(f'gdp/{i}/{v}')
        for v in ('real', 'op45', 'op47'):
            for k in (1, 2, 3):
                x = READ.get(str(G / i / f'side3_human_{v}_{k}.json'))
                if x: R.append(side_row(piece(f'gdp/{i}/{v}'), NEW, "project's own", 'Anthropic', x, f'v{k}', note_visible=False, seconds=x.get('secs', '')))
            for m, who in EARLIER.items():      # from before the covering note was hidden
                x = READ.get(str(G / i / f'side_human_{v}_{m}.json'))
                if x: R.append(side_row(piece(f'gdp/{i}/{v}'), who, "project's own, earlier", 'Anthropic', x, note_visible=True))
    asked = set()
    def own_votes(n):
        p = piece(n)
        if p.set != 'gdp' and not (p.base / 'a/ok').exists():
            try: p.ready()
            except Exception as x: print('could not open', n, x); return None
        return n, p.ours(), p.times()
    for n, o, t in [x for x in many(own_votes, sorted(names)) if x]:
        p = piece(n)
        for k in ('j1', 'j2', 'j3'):
            if k in o: R.append(place_row(p, 'chain', NEW, "project's own", 'Anthropic', k, o[k], o.get('c'), note_visible=False, seconds=o[k].get('secs', '')))
        if 'hours' in t:
            if (p.set, p.id) not in asked: asked.add((p.set, p.id)); R += [hours_row(p, NEW, "project's own", 'Anthropic', f'h{k}', x, seconds=x.get('secs', '')) for k, x in enumerate(t['hours'], 1)]
            h = float(np.median([x['hours'] for x in t['hours']])); R += [left_row(p, 'chain', NEW, "project's own", 'Anthropic', f't{k}', x, h, note_visible=False, seconds=x.get('secs', '')) for k, x in enumerate(t.get('left', []), 1)]
    h = HOME / 'human/votes.json'
    for x in js(h) if h.exists() else []:
        p = piece(x['piece']); k = dict(when=x.get('when', ''), seconds=x.get('seconds', ''), question=x.get('question', ''), knows_the_work=x.get('knows', ''), note_visible=False)
        if x['way'] == 'hours': k.pop('note_visible'); R.append(hours_row(p, x['judge'], 'human', '', 'h1', x, **k)); continue
        if x['way'] == 'left': R.append(left_row(p, 'left', x['judge'], 'human', '', 't1', x, x['hours'], **k)); continue
        R.append(side_row(p, x['judge'], 'human', '', x, **k) if x['way'] == 'side' else place_row(p, x['way'], x['judge'], 'human', '', 'j1', x, p.ours().get('c'), **k))
    return R


def runs():
    """the runs that planned a judgment: {(judge, piece, way): [(when the plan was written down, name of the run), ...]}. The names of the runs and their plans stand in config.json"""
    D = {}
    for name, L in CFG.get('runs', {}).items():
        for f in [HOME / 'plans' / f'{n}.json' for n in L]:
            for u in js(f)['units'] if f.exists() else []:
                for j in u['judges']:
                    for k in [(j, f"{u['set']}/{u['task']}", ''), *((j, f"{u['set']}/{u['task']}/{v}", u['way']) for v in u['variants'])]: D.setdefault(k, []).append((js(f)['made'], name))
    return D
def run_of(D, r):
    """the run that made a vote: the last one that had planned it before the vote was made (a run can stop at its cap before it reaches a judgment, and a later run can make it)"""
    L = sorted(D.get((r['judge'], r['piece'], r['way']), [])); return next((n for made, n in reversed(L) if made <= r['when']), L[0][1] if L else '')


def boot(fun, keys, n=2000, seed=1):
    """95% interval of fun(list of tasks), drawing tasks again and again with replacement"""
    r = np.random.default_rng(seed); K = np.array(keys, dtype=object); out = []
    for _ in range(n):
        try: x = fun([K[k] for k in r.integers(0, len(K), len(K))])
        except (ZeroDivisionError, ValueError): continue
        if x is not None and np.isfinite(x): out.append(x)
    return [round(float(np.percentile(out, q)), 1) for q in (2.5, 97.5)] if len(out) > n * .5 and len(K) > 4 else None


def spearman(a, b):
    from scipy.stats import rankdata
    if len(a) < 5 or len(set(a)) < 2 or len(set(b)) < 2: return None
    return round(float(np.corrcoef(rankdata(a), rankdata(b))[0, 1]), 2)


EARLIER = {'claude-opus-5-6': NEW, 'claude-opus-5-5': 'Claude Opus 5.5', 'claude-sonnet-5-5': 'Claude Sonnet 5.5'}      # name in the file names of the first side by side votes: judge
PANEL = CFG['panel']      # the judges that "outside judges together" means; others, such as the cheap ones that were only tested, have their own rows
ALL = 'outside judges together'; CONTROL = f'{NEW}, in this program'; task = lambda p: p.rsplit('/', 1)[0]
GROUPS = (('all', lambda p: True), ("professionals' work", lambda p: p.endswith('/human')), ('AI work on GDPval tasks', lambda p: p.startswith('gdp/') and not p.endswith('/human')), ('everyday assignments', lambda p: p.startswith('everyday/')), ('demanding assignments', lambda p: p.startswith('demanding/') and p.endswith('/real')))


def times(R):
    """The headline of the map, asked again: how much of a person's time is saved, and how often no human effort is needed. Single votes are compared with single votes: ours are averaged over our three judges, theirs over the outside judges that had the piece."""
    H = {}; L = {}; V = {}; one = {}; out = dict(hours=[], left=[], lean=[], agree=[], lists=[], small=[]); votes = {}; AI = [m for v, m in MAKER.items() if v in ('real', 'op45', 'op47')]
    for r in R:
        for who in ['ours'] if r['judge_kind'] == "project's own" else [r['judge'], *[ALL] * (r['judge'] in PANEL)] if r['judge_kind'] == 'outside model' else [r['judge'], 'human judges together'] if r['judge_kind'] == 'human' else [CONTROL] if r['judge_kind'] == 'control' else []:
            if r['asked'] == 'hours from scratch': H.setdefault(who, {}).setdefault(r['piece'], []).append(r['hours_from_scratch'])
            if r['asked'] == 'what is left to do':
                x = (float(r['left_to_do'] == 'nothing'), r['time_saved'], r['minutes_left'], r['hours_from_scratch'] * 60); way = '' if who == 'ours' else 'time' if r['way'] in ('time', 'left') else 'chain'
                for w in [way, 'both'] if who == ALL else [way]: L.setdefault((who, w), {}).setdefault(r['piece'], []).append(x)
                votes.setdefault(who, {}).setdefault(r['piece'], []).append(x)
                V.setdefault(r['piece'], []).append(('ours' if who == 'ours' else 'theirs', way, x)) if who == 'ours' or who == ALL else None
                if r['judge_kind'] == 'outside model' and who != ALL: one.setdefault((r['judge'], r['piece']), {})[way] = x
    H = {k: {p: float(np.median(v)) for p, v in d.items()} for k, d in H.items()}; L = {k: {p: np.mean(np.array(v, float), 0) for p, v in d.items()} for k, d in L.items()}; own = L.get(('ours', ''), {})
    for j in sorted(H, key=lambda j: (' together' not in j, j)):
        Q = [p for p in H[j] if p in H.get('ours', {})] if j != 'ours' else []
        if len(Q) >= 5: f = lambda T: 100 * float(np.exp(np.mean([np.log(H[j][p] / H['ours'][p]) for p in T]))); out['hours'].append(dict(judge=j, requests=len(Q), middle_theirs=float(np.median([H[j][p] for p in Q])), middle_ours=float(np.median([H['ours'][p] for p in Q])), theirs_in_percent_of_ours=round(f(Q)), interval=boot(f, Q), rank=spearman([H[j][p] for p in Q], [H['ours'][p] for p in Q])))
    for k in sorted(L, key=lambda k: (' together' not in k[0], k)):
        if k[0] == 'ours': continue
        for group, test in GROUPS:
            Q = [p for p in L[k] if p in own and test(p)]
            if len(Q) < 5: continue
            by = {}
            for p in Q: by.setdefault(task(p), []).append(p)
            def f(i, a, b=None): return lambda T: 100 * float(np.mean([a[p][i] - (b[p][i] if b else 0) for t in T for p in by[t]]))
            whole = lambda a: 100 * (1 - sum(a[p][2] for p in Q) / sum(a[p][3] for p in Q))
            out['left'].append(dict(judge=k[0], way=k[1], on=group, pieces=len(Q), none_theirs=round(f(0, L[k])(by)), none_ours=round(f(0, own)(by)), none_difference=round(f(0, L[k], own)(by), 1), none_interval=boot(f(0, L[k], own), list(by)), saved_theirs=round(f(1, L[k])(by), 1), saved_ours=round(f(1, own)(by), 1), saved_difference=round(f(1, L[k], own)(by), 1), saved_interval=boot(f(1, L[k], own), list(by)), of_all_hours_theirs=round(whole(L[k])), of_all_hours_ours=round(whole(own)), rank=spearman([L[k][p][1] for p in Q], [own[p][1] for p in Q])))
        for v in ('real', 'op45', 'op47'):      # do our own judges favor AI work? the lead of the AI work over the professional's on the same request, ours against theirs
            T = sorted(t for t in {task(p) for p in L[k] if p.startswith('gdp/')} if all(f'{t}/{x}' in d for x in ('human', v) for d in (L[k], own)))
            if len(T) < 5: continue
            g = lambda d, i, T: 100 * float(np.mean([d[f'{t}/{v}'][i] - d[f'{t}/human'][i] for t in T]))
            for i, what in ((0, 'no effort needed'), (1, 'time saved')): out['lean'].append(dict(judge=k[0], way=k[1], measure=what, work_by=MAKER[v], tasks=len(T), lead_theirs=round(g(L[k], i, T), 1), lead_ours=round(g(own, i, T), 1), ours_minus_theirs=round(g(own, i, T) - g(L[k], i, T), 1), interval=boot(lambda T: g(own, i, T) - g(L[k], i, T), T)))
    for who in [x for x in (ALL, 'human judges together') if x in votes]:      # a single number hides how little is often left: the share of votes that see at most so many minutes of work
        for group, test in GROUPS[1:]:
            Q = [p for p in votes[who] if p in votes.get('ours', {}) and test(p)]; by = {}
            for p in Q: by.setdefault(task(p), []).append(p)
            if len(Q) < 5: continue
            for most in (0, 15, 30, 60):
                a, b = ({p: float(np.mean([x[2] <= most for x in votes[w][p]])) for p in Q} for w in (who, 'ours')); f = lambda T: 100 * float(np.mean([a[p] - b[p] for t in T for p in by[t]]))
                out['small'].append(dict(judge=who, on=group, pieces=len(Q), most_minutes=most, theirs=round(100 * np.mean(list(a.values()))), ours=round(100 * np.mean(list(b.values()))), difference=round(f(by), 1), interval=boot(f, list(by))))
            some = lambda w: [x[2] for p in Q for x in votes[w][p] if 0 < x[2] < x[3]]; out['small'][-1].update(middle_minutes_theirs=float(np.median(some(who))), middle_minutes_ours=float(np.median(some('ours')))) if some(who) and some('ours') else None
    # how far two judges agree on the same piece: two of ours, two outside judges, one of ours and one outside. If ours and theirs agree as often as two outside judges do, what is left is chance and taste
    for way in ('time', 'chain'):
        D = {p: ([x for w, _, x in v if w == 'ours'], [x for w, y, x in v if w == 'theirs' and y == way]) for p, v in V.items()}; D = {p: v for p, v in D.items() if len(v[0]) > 1 and len(v[1]) > 1}
        if len(D) < 5: continue
        pairs = lambda a: [(a[i], a[j]) for i in range(len(a)) for j in range(i)]
        for what, P2 in (('two of our judges', {p: pairs(a) for p, (a, b) in D.items()}), ('two outside judges', {p: pairs(b) for p, (a, b) in D.items()}), ('one of ours and one outside', {p: [(x, y) for x in a for y in b] for p, (a, b) in D.items()})):
            out['agree'].append(dict(pair=what, way=way, pieces=len(D), same_on_none=round(100 * np.mean([np.mean([x[0] == y[0] for x, y in q]) for q in P2.values()])), apart_on_time_saved=round(100 * np.mean([np.mean([abs(x[1] - y[1]) for x, y in q]) for q in P2.values()]))))
    Q = {k: v for k, v in one.items() if 'chain' in v and 'time' in v}      # the same outside judge on the same piece, once with its own list of mistakes and once with ours
    if len(Q) >= 5: out['lists'].append(dict(pieces=len({p for _, p in Q}), judgments=len(Q), none_own_list=round(100 * np.mean([v['chain'][0] for v in Q.values()])), none_our_list=round(100 * np.mean([v['time'][0] for v in Q.values()])), saved_own_list=round(100 * np.mean([v['chain'][1] for v in Q.values()])), saved_our_list=round(100 * np.mean([v['time'][1] for v in Q.values()])), ours_none=round(100 * np.mean([own[p][0] for _, p in Q if p in own])), ours_saved=round(100 * np.mean([own[p][1] for _, p in Q if p in own]))))
    return out


def results(R):
    """The comparisons decided on before any outside vote was made"""
    S = {}; M = {}
    for r in R:
        if r['asked'] != 'place among 100 professionals': continue
        if r['way'] in ('chain', 'place'): S.setdefault((r['judge'], r['way'] if r['judge_kind'] != "project's own" else 'own'), {}).setdefault(r['piece'], []).append(r['better'])
        if r['way'] == 'chain' and r['mistakes_that_matter'] != '': M.setdefault(r['judge'] if r['judge_kind'] != "project's own" else 'own', {})[r['piece']] = r['mistakes_that_matter']
    S = {k: {p: float(np.median(v)) for p, v in d.items()} for k, d in S.items()}; own = S.get((NEW, 'own'), {}); out = dict(made=time.strftime('%Y-%m-%d %H:%MZ', time.gmtime()), votes=len(R), time=times(R), agreement=[], lean=[], side=[], planted=[], panel=[])
    outside = [k for k in S if k[1] != 'own']
    for way in ('chain', 'place'):           # all outside judges together: for each piece the average of those that judged it (most tasks go to one judge, in turn)
        J = [k for k in outside if k[1] == way and k[0] in PANEL]
        if len(J) > 1: S[(ALL, way)] = {p: float(np.mean([S[k][p] for k in J if p in S[k]])) for p in sorted(set().union(*(S[k] for k in J)))}; outside.insert(0, (ALL, way))
    for k in outside:
        for group, test in GROUPS:
            Q = [p for p in S[k] if p in own and test(p)]
            if len(Q) < 5: continue
            a = {p: S[k][p] for p in Q}; by = {}
            for p in Q: by.setdefault(task(p), []).append(a[p] - own[p])
            f = lambda T: float(np.mean([x for t in T for x in by[t]]))
            out['agreement'].append(dict(judge=k[0], way=k[1], on=group, pieces=len(Q), theirs=round(np.mean([a[p] for p in Q]), 1), ours=round(np.mean([own[p] for p in Q]), 1), difference=round(f(list(by)), 1), interval=boot(f, list(by)), apart=round(float(np.mean([abs(a[p] - own[p]) for p in Q])), 1), rank=spearman([a[p] for p in Q], [own[p] for p in Q]), same_side=round(100 * np.mean([(a[p] <= 50) == (own[p] <= 50) for p in Q]))))
        for v in ('real', 'op45', 'op47'):
            T = sorted({task(p) for p in S[k] if p.startswith('gdp/')}); T = [t for t in T if all(f'{t}/{x}' in d for x in ('human', v) for d in (S[k], own))]
            if len(T) >= 5:
                g = lambda d, T: float(np.mean([d[f'{t}/human'] - d[f'{t}/{v}'] for t in T])); f = lambda T: g(own, T) - g(S[k], T)
                out['lean'].append(dict(judge=k[0], way=k[1], work_by=MAKER[v], tasks=len(T), gap_theirs=round(g(S[k], T), 1), gap_ours=round(g(own, T), 1), ours_minus_theirs=round(f(T), 1), interval=boot(f, T)))
        T = [p for p in S[k] if p.endswith('/doctored') and p.replace('/doctored', '/real') in S[k]]
        if T: out['planted'].append(dict(judge=k[0], way=k[1], pairs=len(T), noticed=sum(S[k][p] > S[k][p.replace('/doctored', '/real')] for p in T)))
    side = {}
    for r in R:
        if r['way'] == 'side': side.setdefault((r['judge'], r['judge_kind'], r['work_by'], bool(r['note_visible'])), {}).setdefault(r['task'], []).append({'the AI work': 1.0, 'equal': 0.5}.get(r['prefers'], 0.0))
    for (j, kind, w, note), d in sorted(side.items()):
        if len(d) < 5: continue
        v = {b: a for a, b in MAKER.items()}[w]; share = lambda test, T: 100 * float(np.mean([np.mean([test(x) for x in d[t]]) for t in T])); f = lambda T: share(lambda x: x > 0, T)
        out['side'].append(dict(judge=j, kind=kind, work_by=w, note_visible=note, tasks=len(d), wins=round(share(lambda x: x == 1, list(d)), 1), ties=round(share(lambda x: x == .5, list(d)), 1), wins_or_ties=round(f(list(d)), 1), interval=boot(f, list(d)), human_experts=PUBLISHED.get(v)))
    for k in outside:
        Q = [p for p in S[k] if p in own and p.startswith('everyday/')]
        if len(Q) >= 10:
            out['panel'].append(dict(judge=k[0], way=k[1], tasks=len(Q), as_good_as_a_typical_professional_theirs=round(100 * np.mean([S[k][p] <= 50 for p in Q])), ours=round(100 * np.mean([own[p] <= 50 for p in Q])), middle_theirs=float(np.median([S[k][p] for p in Q])), middle_ours=float(np.median([own[p] for p in Q]))))
    kinds = {r['judge']: r['judge_kind'] for r in R}; T = {}
    for j, d in M.items():
        if kinds.get(j) == 'outside model' and j in PANEL:
            for p, n in d.items(): T.setdefault(p, []).append(n)
    if len(M) > 2: M = {ALL: {p: float(np.mean(v)) for p, v in T.items()}, **M}; ANY = {p: float(np.mean([x > 0 for x in v])) for p, v in T.items()}
    for j, d in M.items():
        for group, test in GROUPS:
            Q = [p for p in d if p in M.get('own', {}) and test(p)] if j != 'own' else []
            if len(Q) < 5: continue
            any_ = ANY if j == ALL else {p: float(d[p] > 0) for p in Q}; o = M['own']; by = {}
            for p in Q: by.setdefault(task(p), []).append(p)
            f = lambda T: float(np.mean([d[p] - o[p] for t in T for p in by[t]])); g = lambda T: 100 * float(np.mean([any_[p] - (o[p] > 0) for t in T for p in by[t]]))
            out.setdefault('mistakes', []).append(dict(judge=j, on=group, pieces=len(Q), theirs=round(float(np.mean([d[p] for p in Q])), 2), ours=round(float(np.mean([o[p] for p in Q])), 2), difference=round(f(by), 2), interval=boot(f, list(by)), any_theirs=round(100 * np.mean([any_[p] for p in Q])), any_ours=round(100 * np.mean([o[p] > 0 for p in Q])), any_difference=round(g(by), 1), any_interval=boot(g, list(by)), rank=spearman([d[p] for p in Q], [o[p] for p in Q])))
    return out


def page(o):
    t = lambda rows, cols: '\n' + '\n'.join(['| ' + ' | '.join(c[0] for c in cols) + ' |', '|' + '---|' * len(cols), *('| ' + ' | '.join(str(c[1](r)) for c in cols) + ' |' for r in rows)]) if rows else 'No votes of this kind yet.'
    W = dict(chain='all steps', time='last step, our list', place='last step, our list', both='either way'); iv = lambda r, k='interval': f"{r[k][0]} to {r[k][1]}" if r.get(k) else ''
    return f"""# Outside judges: results

Made {o['made']} from {o['votes']} votes (votes.csv). "Place" is the number of 100 experienced professionals who would hand in something better, so a low number is good work and a typical professional is at 50. Intervals are 95% intervals from drawing the tasks again.
{in_short(o, t)}
## Time saved: do the outside judges agree with ours?
Each judge says what a person still has to do before the work can be used: nothing, some work (each thing with its minutes), or start again. "No effort needed" is the share of single votes that say nothing. "Time saved" is the average share of a person's hours from scratch that is no longer needed. Differences are theirs minus ours, in percentage points.
{t(o['time']['left'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('On', lambda r: r['on']), ('Pieces', lambda r: r['pieces']), ('No effort needed, theirs', lambda r: f"{r['none_theirs']}%"), ('Ours', lambda r: f"{r['none_ours']}%"), ('Difference', lambda r: r['none_difference']), ('Interval', lambda r: iv(r, 'none_interval')), ('Time saved, theirs', lambda r: f"{r['saved_theirs']:g}%"), ('Ours', lambda r: f"{r['saved_ours']:g}%"), ('Difference', lambda r: r['saved_difference']), ('Interval', lambda r: iv(r, 'saved_interval')), ('Rank agreement', lambda r: r['rank'])])}

### How little is left
The share of single votes that see at most so many minutes of work left for a person. The last two columns: where a judge sees some work left, the middle amount in minutes.
{t(o['time'].get('small', []), [('Judge', lambda r: r['judge']), ('On', lambda r: r['on']), ('Pieces', lambda r: r['pieces']), ('At most', lambda r: f"{r['most_minutes']} minutes"), ('Theirs', lambda r: f"{r['theirs']}%"), ('Ours', lambda r: f"{r['ours']}%"), ('Difference', lambda r: r['difference']), ('Interval', iv), ('Middle amount, theirs', lambda r: f"{r['middle_minutes_theirs']:g}" if 'middle_minutes_theirs' in r else ''), ('Ours', lambda r: f"{r['middle_minutes_ours']:g}" if 'middle_minutes_ours' in r else '')])}

### How often two judges agree on the same piece
The share of pairs that agree on whether any effort is needed at all, and how far apart they are on the time saved (in percentage points).
{t(o['time']['agree'], [('Pair', lambda r: r['pair']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('Pieces', lambda r: r['pieces']), ('Agree on "no effort needed"', lambda r: f"{r['same_on_none']}%"), ('Apart on time saved', lambda r: r['apart_on_time_saved'])])}

### The same outside judge with its own list of mistakes and with ours
{t(o['time']['lists'], [('Judgments', lambda r: r['judgments']), ('No effort needed, own list', lambda r: f"{r['none_own_list']}%"), ('With our list', lambda r: f"{r['none_our_list']}%"), ('Our judges', lambda r: f"{r['ours_none']}%"), ('Time saved, own list', lambda r: f"{r['saved_own_list']}%"), ('With our list', lambda r: f"{r['saved_our_list']}%"), ('Our judges', lambda r: f"{r['ours_saved']}%")])}

### Hours from scratch
Estimated from the request and its files alone, before any work was seen.
{t(o['time']['hours'], [('Judge', lambda r: r['judge']), ('Requests', lambda r: r['requests']), ('Middle estimate, theirs', lambda r: f"{r['middle_theirs']:g} h"), ('Ours', lambda r: f"{r['middle_ours']:g} h"), ('Theirs in percent of ours', lambda r: f"{r['theirs_in_percent_of_ours']}%"), ('Interval', iv), ('Rank agreement', lambda r: r['rank'])])}

### The lead of AI work over the professional's on the same request
If our own judges favored AI work, their lead would be bigger than the outside judges' lead.
{t(o['time']['lean'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('Measure', lambda r: r['measure']), ('AI work by', lambda r: r['work_by']), ('Tasks', lambda r: r['tasks']), ('Their lead', lambda r: r['lead_theirs']), ('Our lead', lambda r: r['lead_ours']), ('Ours minus theirs', lambda r: r['ours_minus_theirs']), ('Interval', iv)])}

## Place among 100 professionals: do the outside judges agree with ours?
{t(o['agreement'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('On', lambda r: r['on']), ('Pieces', lambda r: r['pieces']), ('Their place', lambda r: r['theirs']), ('Our place', lambda r: r['ours']), ('Difference', lambda r: r['difference']), ('Interval', iv), ('Average distance', lambda r: r['apart']), ('Rank agreement', lambda r: r['rank']), ('Same side of 50', lambda r: f"{r['same_side']}%")])}

## Do our own judges favor AI work?
The gap is the place of the professional's work minus the place of the AI work on the same task; a bigger gap is a bigger lead for the AI work. If our own judges favored AI work, their gap would be bigger than the outside judges' gap.
{t(o['lean'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('AI work by', lambda r: r['work_by']), ('Tasks', lambda r: r['tasks']), ('Their gap', lambda r: r['gap_theirs']), ('Our gap', lambda r: r['gap_ours']), ('Ours minus theirs', lambda r: r['ours_minus_theirs']), ('Interval', iv)])}

## Side by side with the professional's work, against GDPval's human experts
The last column is the published share of wins or ties given by human experts. A judge above it is kinder to AI work than people are.
{t(o['side'], [('Judge', lambda r: r['judge'] + (' (note visible)' if r['note_visible'] else '')), ('AI work by', lambda r: r['work_by']), ('Tasks', lambda r: r['tasks']), ('Wins', lambda r: f"{r['wins']}%"), ('Ties', lambda r: f"{r['ties']}%"), ('Wins or ties', lambda r: f"{r['wins_or_ties']}%"), ('Interval', iv), ('Human experts', lambda r: f"{r['human_experts']}%" if r['human_experts'] else 'not published')])}

## Mistakes that matter, found by each judge's own inspection
Only pieces that the outside judge went through from scratch. Each judge made two inspections and a check of what they reported, as ours do.
{t(o.get('mistakes', []), [('Judge', lambda r: r['judge']), ('On', lambda r: r['on']), ('Pieces', lambda r: r['pieces']), ('Theirs per piece', lambda r: r['theirs']), ('Ours per piece', lambda r: r['ours']), ('Difference', lambda r: r['difference']), ('Interval', iv), ('Pieces with at least one, theirs', lambda r: f"{r['any_theirs']}%"), ('Ours', lambda r: f"{r['any_ours']}%"), ('Interval of the difference', lambda r: iv(r, 'any_interval')), ('Rank agreement', lambda r: r['rank'])])}

## The everyday tasks on the map
Share of tasks where the work is at least as good as a typical professional's (place 50 or lower).
{t(o['panel'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('Tasks', lambda r: r['tasks']), ('Theirs', lambda r: f"{r['as_good_as_a_typical_professional_theirs']}%"), ('Ours', lambda r: f"{r['ours']}%"), ('Middle place, theirs', lambda r: r['middle_theirs']), ('Middle place, ours', lambda r: r['middle_ours'])])}

## Are they paying attention?
Some hard tasks have a twin in which mistakes were planted on purpose. An attentive judge places the twin lower.
{t(o['planted'], [('Judge', lambda r: r['judge']), ('Asked', lambda r: W.get(r['way'], r['way'])), ('Pairs', lambda r: r['pairs']), ('Twin placed lower', lambda r: r['noticed'])])}
{made_how(o.get('facts'), t)}"""


def in_short(o, t):
    """the main numbers on one screen, and the reading of them written by hand (reading.md), if there is one"""
    g = lambda L, **k: {r['on']: r for r in L if r['judge'] == ALL and all(r.get(a) == b for a, b in k.items())}; A, B, C = g(o['time']['left'], way='both'), g(o.get('mistakes', [])), g(o['agreement'], way='chain'); n = lambda x, d=0: f'{x:.{d}f}'
    L = [(what, A.get(k, {}), B.get(k, {}), C.get(k, {})) for k, what in (('everyday assignments', f'everyday tasks, done by {NEW}'), ('AI work on GDPval tasks', f'GDPval tasks, done by {NEW}'), ("professionals' work", 'the same GDPval tasks, done by professionals'), ('demanding assignments', f'demanding tasks, done by {NEW}')) if k in A or k in C]
    if not L: return ''
    f = lambda i, k, d=0, p='': lambda r: n(r[i][k], 1 if p and 99.5 <= r[i][k] < 100 else d) + p if r[i] else ''
    S = [(w, [r for r in o['side'] if r['work_by'] == w and not r['note_visible']]) for w in (MAKER['op45'], MAKER['op47'], NEW)]; S = [(w, R) for w, R in S if any(r['kind'] == 'outside model' for r in R)]; share = lambda test: lambda r: ', '.join(f"{x['wins_or_ties']:.0f}% ({x['judge']}, {x['tasks']})" if x['kind'] != "project's own" else f"{x['wins_or_ties']:.0f}% ({x['tasks']})" for x in r[1] if test(x))
    text = (HOME / 'reading.md').read_text().strip() + '\n\n' if (HOME / 'reading.md').exists() else ''
    return f"""
## In short
{text}{t(L, [('Work', lambda r: r[0]), ('Pieces', f(1, 'pieces')), ('No human effort needed, our judges', f(1, 'none_ours', 0, '%')), ('Outside judges', f(1, 'none_theirs', 0, '%')), ('Time saved, our judges', f(1, 'saved_ours', 0, '%')), ('Outside judges', f(1, 'saved_theirs', 0, '%')), ('Pieces gone through from scratch', f(3, 'pieces')), ('Mistakes that matter per piece, our judges', f(2, 'ours', 1)), ('Outside judges', f(2, 'theirs', 1)), ('Of 100 professionals, would do better: our judges', f(3, 'ours')), ('Outside judges', f(3, 'theirs'))])}

How often the AI work is preferred to the professional's on the same request, when the judge is not told which is which (number of requests in brackets):
{t(S, [('AI work by', lambda r: r[0]), ('Our judges', share(lambda x: x['kind'] == "project's own")), ('Outside judges', share(lambda x: x['kind'] == 'outside model')), ("GDPval's human experts", lambda r: next((f"{x['human_experts']}%" for x in r[1] if x['human_experts']), 'not published'))])}
"""


def made_how(x, t):
    if not x: return ''
    return f"""
## How these votes were made
The outside judges cost ${x['spent']:.2f} in total. Every answer they gave is in answers.jsonl, one line each.

{t([dict(v, judge=k) for k, v in x['judges'].items()], [('Judge', lambda r: r['judge']), ('Model asked for', lambda r: r['asked_for']), ('Model that answered', lambda r: ', '.join(r['answered'])), ('Served by', lambda r: ', '.join(r['served_by'])), ('Effort', lambda r: r['effort']), ('Steps', lambda r: r['steps']), ('Turns', lambda r: r['turns']), ('Pictures looked at', lambda r: r['pictures']), ('Cost', lambda r: f"${r['cost']:.2f}")])}

{t(x['plans'], [('Plan', lambda r: r['plan']), ('Written down', lambda r: r['made']), ('Judgments planned', lambda r: r['asked']), ('Made', lambda r: r['judged']), ('Failed', lambda r: len(r['failed'])), ('Not reached before the cap', lambda r: r['not_reached']), ('Of each kind', lambda r: '; '.join(f'{k}: {v}' for k, v in r['by_kind'].items())), ('Spent', lambda r: f"${r['spent']:.2f}")])}
"""


def facts():
    """How the outside votes were made: the models as the service named them, the money, and what is missing from each plan and why"""
    import outside as O
    J = {}; plans = []; led = []
    A = vote_files(HOME / 'votes'); many(look, A); here_ = {str(f) for f in A}
    for f in A:
        x = js(f); m = x.get('made')
        if not m: continue
        d = J.setdefault(f.relative_to(HOME / 'votes').parts[0], dict(asked_for=m['model'], answered={}, served_by={}, effort=m.get('effort'), steps=0, cost=0.0, turns=0, pictures=0, seconds=0.0)); d['steps'] += 1; d['cost'] += m.get('cost') or 0; d['turns'] += m.get('turns') or 0; d['pictures'] += m.get('images') or 0; d['seconds'] += m.get('secs') or 0
        for k, v in (('answered', m.get('served')), ('served_by', m.get('by'))):
            for y in v or []: d[k][y] = d[k].get(y, 0) + 1
    for f in sorted((HOME / 'spent').glob('*.jsonl')) if (HOME / 'spent').exists() else []:
        for l in f.open():
            try: led.append(json.loads(l))
            except ValueError: pass
    said = [l.rstrip() for f in sorted((HOME / 'runs').glob('*.log')) for l in f.open()] if (HOME / 'runs').exists() else []
    for f in sorted((HOME / 'plans').glob('*.json')) if (HOME / 'plans').exists() else []:
        p = js(f); L = [(j, f"{u['set']}/{u['task']}/{v}", u['way']) for u in p['units'] for v in u['variants'] for j in u['judges']]; here = [x for x in L if all(str(f) in here_ for f in O.files(*x))]; bad = {}
        for l in said:
            m = re.search(r'(\S+) (\S+/\d+/\w+) (chain|time|place|side) failed: (.*)', l)
            if m and m.groups()[:3] in L and m.groups()[:3] not in here: bad['%s %s %s' % m.groups()[:3]] = m.group(4)[:200]
        q = [x for x in led if x.get('plan') == p['name']]; e = [x for x in q if x.get('ok') is False]; why = {}
        for x in e: k = re.sub(r'\d{5,}', '', str(x.get('err')))[:60]; why[k] = why.get(k, 0) + 1
        n = {}
        for x in L: k = f"{x[2]} {x[1].split('/')[0]}"; n.setdefault(k, [0, 0]); n[k][0] += x in here; n[k][1] += 1
        plans.append(dict(plan=p['name'], made=p['made'], asked=len(L), judged=len(here), failed=bad, not_reached=len(L) - len(here) - len(bad), by_kind={k: f'{a} of {b}' for k, (a, b) in n.items()}, spent=round(sum(x['cost'] for x in q), 2), requests=sum('model' in x for x in q), requests_that_failed_and_were_repeated=why, judgments=[' '.join(x) for x in L] if p['name'] == 'pilot' else None))
    return dict(judges={k: dict(v, cost=round(v['cost'], 2), seconds=round(v['seconds'])) for k, v in J.items()}, plans=plans, spent=round(sum(x['cost'] for x in led), 2))


def answers():
    """every answer of the outside judges as they gave it, one line each, with all reported mistakes, rulings and things to do"""
    n = 0
    with open(HOME / 'answers.jsonl', 'w') as o:
        for f in vote_files(HOME / 'votes'):
            p = f.relative_to(HOME / 'votes').parts; x = dict(js(f)); m = x.pop('made', {}) or {}; n += 1
            o.write(json.dumps(dict(judge=p[0], piece='/'.join(p[1:4]) if p[3] != 'a' else '/'.join(p[1:3]), way=p[4], step=f.stem, answer=x, model=m.get('model'), answered_by=m.get('served'), served_by=m.get('by'), cost=m.get('cost'), when=m.get('when'), question=m.get('question')), ensure_ascii=False) + '\n')
    return n


def main():
    if sys.argv[-1] == 'page': o = js(HOME / 'results.json'); (HOME / 'results.md').write_text(page(o)); return 0      # only the page again, from the numbers of the last report
    READ.clear(); vote_files.cache_clear(); R = collect(); HOME.mkdir(parents=True, exist_ok=True); D = runs()
    for r in R: r['run'] = run_of(D, r) if r['judge_kind'] == 'outside model' else ''
    with open(HOME / 'votes.csv', 'w', newline='') as f: w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows({c: r.get(c, '') for c in COLS} for r in R)
    if sys.argv[-1] == 'table': print(f"{len(R)} votes in {HOME / 'votes.csv'}, {answers()} answers in full in {HOME / 'answers.jsonl'}"); return 0
    o = results(R); o['facts'] = facts(); answers(); (HOME / 'results.json').write_text(json.dumps(o, indent=1, default=float)); (HOME / 'results.md').write_text(page(o)); print(f"{len(R)} votes in {HOME / 'votes.csv'}; results in {HOME / 'results.md'}"); return 0


if __name__ == '__main__': main()
