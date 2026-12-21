"""The samples of the paper, built in one place for the analyses added after the lock (analyse2.py). Same rules as in analyse.py, which stays as it was when it was hashed: first gradings of careful work, one row for each task, and for an unfinished run the positions up to the last one before which 99% are finished."""
import json, pathlib, re, numpy as np, pandas as pd, core as C
H = pathlib.Path(__file__).resolve().parent; P = pathlib.Path('/mnt/shared')
D = json.load(open(P / 'data/onet31.json')); TASK = {int(t['id']): t for t in D['tasks']}; ORDER = json.load(open(P / 'code/order.json')); POS = {int(i): k for k, i in enumerate(ORDER)}
FAM = {'11': 'Management', '13': 'Business and finance', '15': 'Computer and mathematical', '17': 'Architecture and engineering', '19': 'Science', '21': 'Community and social service', '23': 'Legal', '25': 'Education and library', '27': 'Arts, design and media', '29': 'Healthcare practitioners', '31': 'Healthcare support', '33': 'Protective service', '35': 'Food preparation and serving', '37': 'Building and grounds', '39': 'Personal care and service', '41': 'Sales', '43': 'Office and administrative', '45': 'Farming, fishing and forestry', '47': 'Construction and extraction', '49': 'Installation and repair', '51': 'Production', '53': 'Transportation'}
money = lambda s: float(m.group(1).replace(',', '')) if (m := re.search(r'\$([\d,]+(?:\.\d+)?)\s*annual', s or '')) else np.nan
num = lambda s: float(m.group(1).replace(',', '')) if (m := re.search(r'([\d,]{2,})', s or '')) else np.nan
WAGE = {}
for l in open(P / 'data/wages.jsonl'): w = json.loads(l); WAGE[w['code']] = (money(w.get('wage')), num(w.get('emp')))
often = lambda i: (sum(int(k) * v for k, v in f.items()) / sum(f.values())) if (f := TASK[i].get('ft') or {}) and sum(f.values()) else np.nan      # 1 = yearly or less, 7 = hourly or more
PEOPLE, ML, O45, O47 = 'professional', 'claude-opus-5-6', 'claude-opus-4-5', 'claude-opus-4-7'


INV = {3: 1, 4: 2, -4: 0, -3: -1}      # load.py gives a piece's earlier gradings these codes when it was graded again with the AI's message at hand


def strict(folder):
    """Two ways to count "no human effort needed". Until 2026-12-12 a piece counted if the middle one of our three judges said that nothing was left to do. Since then (additions.md, 05:35 UTC that day) it counts only if, besides, the checker confirmed no mistake that matters in the same grading. The first way is kept in folders that hold a file named SAID (said.py), so that every program can be run both ways. In the tables 'none' is the measure in use and 'said' the judges' word alone"""
    return not (pathlib.Path(folder) / 'SAID').exists()


def times(folder):
    """times.csv with the minutes that count. Since the rule of 2026-12-12 a piece with a confirmed mistake that matters needs human effort even where our judges left nothing to do. There the time left is the middle one of three more judges' answers to the question how long it takes to put those mistakes right (fix.csv, made by fixes.py). 'left_said' and 'saved_said' keep what the first judges said, 'fix' has the minutes of the repairs (empty where nobody was asked)"""
    X = pathlib.Path(folder); t = pd.read_csv(X / 'times.csv', low_memory=False); t['left_said'], t['saved_said'], t['fix'] = t.left, t.saved, np.nan
    if strict(X) and (X / 'fix.csv').exists():
        k = ['id', 'layer', 'variant', 'grading']; f = pd.read_csv(X / 'fix.csv').drop_duplicates(k).set_index(k).fix.to_dict(); t['fix'] = [f.get(tuple(x), np.nan) for x in t[k].to_numpy()]; w = t.fix.notna() & (t.left == 0); t['left'] = t.left.astype(float); t.loc[w, 'left'] = t.fix[w]; t.loc[w, 'saved'] = 1 - (t.fix[w] / (60 * t.person[w])).clip(upper=1)
    return t


def votes(lefts, n_matter=0, fix=np.nan):
    """the minutes that our three judges left, each for itself, with the minutes of the repairs where one of them left nothing to do although a mistake that matters was confirmed"""
    return [float(fix) if x == 0 and n_matter > 0 and fix == fix else x for x in map(float, str(lefts).split())]


def first_grades(p, pieces=None):
    """the table as it was before any work was graded with the AI's message: for comparisons with judges who saw no message either, and for every check of the graders that uses hurried, sabotaged or twice-graded work. A piece that was graded only with the message (the demanding assignments since 2026-12-12) is not in it.
    pieces: the table of pieces, for a table that may have no row for a piece's first grading (a piece without a mistake has none among the mistakes)"""
    k = ['id', 'layer', 'variant']; q = p if pieces is None else pieces; seen = set(map(tuple, q[q.grading.isin(list(INV))][k].to_numpy())); only = set(map(tuple, q[(q.msg == 1) & (q.grading == 1)][k].to_numpy())) - seen if 'msg' in q else set()
    if not seen and not only: return p
    t = [tuple(x) for x in p[k].to_numpy()]; there = np.array([x in seen for x in t], bool); gone = np.array([x in only for x in t], bool); g = p.grading.to_numpy(); p = p[~gone & ~(there & np.isin(g, [1, 2, 0, -1]))].copy(); p['grading'] = p.grading.map(lambda v: INV.get(v, v)); return p.reset_index(drop=True)


class Data:
    def __init__(s, folder, prefix=True, first=False):
        X = s.X = pathlib.Path(folder); p = pd.read_csv(X / 'pieces.csv'); s.M = pd.read_csv(X / 'mistakes.csv'); K = pd.read_csv(X / 'kinds.csv') if (X / 'kinds.csv').exists() else None
        for c in ('grade', 'standing', 'matter', 'n_matter', 'n_mistakes', 'hours', 'secs'): p[c] = pd.to_numeric(p[c], errors='coerce')
        p['std'] = (p.grade >= 4).astype(int); p['worse'] = 100 - p.standing; p['lh'] = np.log2(p.hours.clip(lower=.25)); p['logn'] = np.log1p(p.n_matter); key = ['id', 'layer', 'variant', 'grading']
        if (X / 'times.csv').exists():
            t = times(X).drop_duplicates(key); p = p.merge(t[key + ['person', 'left', 'nothing', 'again', 'reading', 'saved', 'none', 'lefts', 'hours3', 'left_said', 'saved_said', 'fix']], on=key, how='left')
        else:
            for c in ('person', 'left', 'nothing', 'again', 'reading', 'saved', 'none', 'left_said', 'saved_said', 'fix'): p[c] = np.nan
        p['said'] = p.none; p['none'] = p.said * (p.n_matter == 0) if strict(X) else p.said
        p['S'] = 100 * p.saved; p['lp'] = np.log2(p.person.clip(lower=.1)); p['share_left'] = 1 - p.saved
        if first: p, s.M = first_grades(p), first_grades(s.M, p)
        s.p = p
        def layer(name):
            e = p[(p.layer == name) & (p.variant == 'careful') & (p.grading == 1)].drop_duplicates('id').copy()
            if not len(e): return e
            e['pos'] = e.id.map(POS); e['zone'] = pd.to_numeric(e.occ.map(lambda o: D['occ'][o].get('zone')), errors='coerce'); e['wage'] = e.occ.map(lambda o: WAGE.get(o, (np.nan,) * 2)[0]); e['emp'] = e.occ.map(lambda o: WAGE.get(o, (np.nan,) * 2)[1]); e['im'] = pd.to_numeric(e.id.map(lambda i: TASK[i].get('im')), errors='coerce'); e['rt'] = pd.to_numeric(e.id.map(lambda i: TASK[i].get('rt')), errors='coerce'); e['fr'] = e.id.map(often).astype(float); e['fam'] = e.occ.str[:2]
            if K is not None: e = e.merge(K[K.layer == name][['id', 'kind']].drop_duplicates('id'), on='id', how='left')
            else: e['kind'] = np.nan
            return e
        s.E, s.Q = layer('everyday'), layer('hard'); done = np.array([i in set(s.E.id) for i in ORDER]); f = np.cumsum(done) / np.arange(1, len(done) + 1); s.cut = int(np.flatnonzero(f >= .99).max() + 1) if (f >= .99).any() else 0
        if prefix and done.mean() < .99: s.E = s.E[s.E.pos < s.cut].copy()
        s.positions = s.cut if prefix and done.mean() < .99 else len(ORDER); s.G = {v: p[(p.layer == 'gdpval') & (p.variant == v) & (p.grading == 1)].drop_duplicates('id').set_index('id') for v in (PEOPLE, ML, O45, O47)}

    def twice(s, layer='everyday'):
        """pieces graded twice, both times without the AI's message (suffix 1: the first grading, 2: the second)"""
        f = s.before if hasattr(s, 'before') else first_grades(s.p); s.before = f; p = f[(f.layer == layer) & (f.variant == 'careful')]; return p[p.grading == 2].drop_duplicates('id').merge(p[p.grading == 1].drop_duplicates('id'), on='id', suffixes=('2', '1'))
