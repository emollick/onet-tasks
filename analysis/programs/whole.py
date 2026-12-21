"""How much of all the work in O*NET the results are about (exploratory; written before the first pass was read).
usage: python3 whole.py <results folder>   needs pieces.csv and times.csv there; onejob.json or outside.json if one is there (onejob.json first). Writes whole.json and whole_families.csv.
All 18,838 statements are sorted into computer work, partly computer work and neither (task_sort.json). Three ways to count them: every statement once; every occupation once, with its statements weighted by importance times relevance; every worker once, with the same weights inside the occupation (occupations that share one published figure for employment and pay, because the statistics are collected for them together, split it evenly, so it is counted once). The share of computer work that comes back with nothing left to do is taken from the finished everyday assignments, occupation by occupation, so an occupation counts with all its computer tasks and not only with those that were tried. Intervals: occupations drawn again, 5,000 times, for that share only; the sorting is taken as known. If partly.json is there, the partly-computer tasks are also split by the time that goes to the part at a computer."""
import json, pathlib, sys, numpy as np, pandas as pd, core as C, sample as S
X = pathlib.Path(sys.argv[1]); d = S.Data(X); E = d.E[d.E.none.notna()].copy(); cls = {int(k): v['cls'] for k, v in json.load(open(S.P / 'data/task_sort.json')).items()}
T = pd.DataFrame([dict(id=int(t['id']), occ=t['occ'], im=t.get('im'), rt=t.get('rt')) for t in S.D['tasks']]); T['cls'] = T.id.map(cls); T['fam'] = T.occ.str[:2]; assert T.cls.notna().all() and len(T) == 18838
for c in ('im', 'rt'): T[c] = pd.to_numeric(T[c], errors='coerce')
w = T.im * T.rt; w = w.fillna(w.groupby(T.occ).transform('median')).fillna(w.median()); T['w'] = w / w.groupby(T.occ).transform('sum')
occ = T.groupby('occ').agg(fam=('fam', 'first'), n=('id', 'size')); emp = pd.Series([S.WAGE.get(o, (np.nan, np.nan))[1] for o in occ.index], occ.index); same = pd.Series([str(S.WAGE.get(o, o)) for o in occ.index], occ.index); occ['emp'] = emp / same.groupby(same).transform('size')
pf = next((f for f in (X / 'partly.json', S.P / 'results2/partly.json') if f.exists()), None); PART = {int(k): v for k, v in json.load(open(pf)).items()} if pf else {}; T['pc'] = [PART[i]['percent'] / 100 if i in PART else 0. for i in T.id]      # the share of the time in a partly-computer task that goes to what one person could do at a computer (code/partly.py of the run: the middle of three coders)
occ['n_pc'] = T.groupby('occ').pc.sum().reindex(occ.index).fillna(0); occ['w_pc'] = (T.pc * T.w).groupby(T.occ).sum().reindex(occ.index).fillna(0)
for k in ('computer', 'part', 'not'): occ['n_' + k] = T[T.cls == k].groupby('occ').size().reindex(occ.index).fillna(0); occ['w_' + k] = T[T.cls == k].groupby('occ').w.sum().reindex(occ.index).fillna(0)
tried = E.groupby('occ').agg(none=('none', 'mean'), clean=('matter', lambda v: 1 - v.mean()), tasks=('id', 'size')); occ = occ.join(tried)
B2 = E[['id', 'occ', 'none']].merge(d.Q[d.Q.none.notna()][['id', 'none']], on='id', suffixes=('', '_h')) if len(d.Q) else E[['id', 'occ', 'none']].head(0); TWO = len(B2) >= .9 * len(E)      # once nearly every task has a demanding version as well: is anything left to do in both versions, in one of them, or in neither?
if TWO: B2['both'] = B2.none * B2.none_h; B2['one'] = (B2.none != B2.none_h).astype(float); B2['demanding'] = B2.none_h; occ = occ.join(B2.groupby('occ')[['both', 'one', 'demanding']].mean())
out = json.load(open(X / 'outside.json')) if (X / 'outside.json').exists() else {}; gap = None
try: c = out['corrected']['everyday']['nothing']; gap = float(c['corrected'] - c['ours']); gap_ci = [float(v - c['ours']) for v in c['ci']]
except KeyError: pass
if (X / 'onejob.json').exists(): c = json.load(open(X / 'onejob.json'))['level']['nothing']['set minus ours']; gap, gap_ci = float(c['est']), [float(v) for v in c['ci']]      # the second round, on one task per occupation, replaces the first round's few pieces
if (X / 'alltasks.json').exists() and 'level' in (a_ := json.load(open(X / 'alltasks.json'))): c = (a_.get('level_list') or a_['level'])['nothing']['difference']; gap, gap_ci = float(c['est']), [float(v) for v in c['ci']]      # once the run is finished: the same difference, carried over to all the tasks (alltasks.py)
if S.strict(X) and (X / 'middle_everyday.json').exists(): c = json.load(open(X / 'middle_everyday.json'))['all']['difference']; gap, gap_ci = float(c['est']), [float(v) for v in c['ci']]      # they were asked again, with the AI's message (middle.py --level everyday)
c = (lambda q: q.get('rule_message') or q.get('rule') or {})(json.load(open(f_)) if (f_ := next((X / n for n in ('neutral_message.json', 'neutral.json') if (X / n).exists()), None)) and S.strict(X) else {}).get('neutral minus ours'); gap_n, gap_n_ci = (float(c['est']), [float(v) for v in c['ci']]) if c else (None, None)      # the low end of the range across graders: the neutral judge's list of mistakes in place of ours, on the tasks on which it ruled (neutral.py)
LOW = json.load(open(X / 'lower.json')) if S.strict(X) and (X / 'lower.json').exists() else None      # one method for both (lower.py, plan of 2026-12-13 20:28 UTC): the other judges' answer is carried over from the pieces that they judged, instead of our share less the difference there. Neutral list: the share that passes with it among the pieces that pass with ours, and among those that do not. Other companies' judges: their share of ours, over all tasks


def count(o, how):
    """known shares of the three classes and, for computer work, the share with nothing left, weighted by each occupation's computer work"""
    if how == 'statements': W = pd.DataFrame({k: o['n_' + k] for k in ('computer', 'part', 'not')})
    else: v = pd.Series(1., o.index) if how == 'occupations' else o.emp.fillna(0); W = pd.DataFrame({k: o['w_' + k] * v for k in ('computer', 'part', 'not')})
    tot = W.to_numpy().sum(); pc = float((o.n_pc if how == 'statements' else o.w_pc * v).sum() / tot) if PART else None
    s = W.sum() / W.to_numpy().sum(); t = o.none.notna() & (W.computer > 0); c, y = W.computer[t].to_numpy(), o.none[t].to_numpy(); r = {k: float(s[k]) for k in s.index}
    if PART: r |= dict(part_computer=pc, with_part=float(s.computer) + pc)
    if t.sum() < 2: return r
    est = float((c * y).sum() / c.sum()); g = C.rng(11); n = len(c); B = np.array([(c[i] * y[i]).sum() / c[i].sum() for i in (g.integers(0, n, n) for _ in range(C.NB))]); r |= dict(none_in_computer=est, none_in_computer_ci=C.ci(B), done=float(est * s.computer), done_ci=[float(v * s.computer) for v in C.ci(B)], left=float((1 - est) * s.computer), tried=int(t.sum()))
    if TWO:
        t2 = o.both.notna() & (W.computer > 0); c2, i2 = W.computer[t2].to_numpy(), C.rng(12).integers(0, int(t2.sum()), (C.NB, int(t2.sum()))) if t2.sum() > 1 else None
        for k in ('both', 'one', 'demanding'):
            y2 = o[k][t2].to_numpy(); e2 = float((c2 * y2).sum() / c2.sum()); r |= {f'{k}_in_computer': e2, f'done_{k}': float(e2 * s.computer)}
            if i2 is not None: b2 = C.ci((c2[i2] * y2[i2]).sum(1) / c2[i2].sum(1)); r |= {f'{k}_in_computer_ci': b2, f'done_{k}_ci': [float(v * s.computer) for v in b2]}
        r['left_in_both'] = float(s.computer) - r['done_both'] - r['done_one']
    if gap is not None: r |= dict(done_outside=float(max(0, est + gap) * s.computer), done_outside_ci=[float(max(0, est + v) * s.computer) for v in gap_ci])
    if gap_n is not None: r |= dict(done_neutral=float(max(0, est + gap_n) * s.computer), done_neutral_ci=[float(max(0, est + v) * s.computer) for v in gap_n_ci])
    if LOW:
        L = LOW['everyday']; k1, n1, k0, n0 = L['if_ours']['k'], L['if_ours']['n'], L['if_not']['k'], L['if_not']['n']; g = C.rng(13); b1, b0 = g.beta(k1 + .5, n1 - k1 + .5, C.NB), g.beta(k0 + .5, n0 - k0 + .5, C.NB); low = est * k1 / n1 + (1 - est) * k0 / n0; r |= dict(done_neutral=float(low * s.computer), done_neutral_ci=[float(v * s.computer) for v in C.ci(B * b1 + (1 - B) * b0)])
        o_ = LOW['outside']; f = o_['factor']; r |= dict(done_outside=float(est * f * s.computer), done_outside_ci=[float(est * v / o_['ours']['est'] * s.computer) for v in o_['theirs']['ci']])
    return r


R = dict(all={h: count(occ, h) for h in ('statements', 'occupations', 'workers')}, n_statements=len(T), n_occ=len(occ), tasks_tried=len(E)); e = occ.emp.fillna(0)
sh = occ.w_computer; both = occ.w_computer + occ.w_part; J = {}
for n, m in (('any computer task', occ.n_computer > 0), ('any task at least partly at a computer', occ.n_computer + occ.n_part > 0), ('no task even partly at a computer', occ.n_computer + occ.n_part == 0), ('half or more of the job is computer work', sh >= .5), ('half or more is at least partly computer work', both >= .5), ('less than a tenth is computer work', sh < .1)): J[n] = dict(occupations=float(m.mean()), n=int(m.sum()), workers=float(e[m].sum() / e.sum()))
R['jobs'] = J; R['share_of_job'] = dict(median=float(sh.median()), quartiles=[float(sh.quantile(q)) for q in (.25, .5, .75)]); R['employment'] = dict(total_m=float(e.sum() / 1e6), computer_m=float(e[occ.n_computer > 0].sum() / 1e6), missing=int(occ.emp.isna().sum())); nf = E.groupby('fam').size(); R['fam_n'] = dict(min=int(nf.min()), max=int(nf.max()))
if PART: q = pd.Series([v['percent'] / 100 for v in PART.values()]); vt = [v['votes'] for v in PART.values()]; R['partly'] = dict(n=len(q), mean=float(q.mean()), quartiles=[float(q.quantile(z)) for z in (.25, .5, .75)], apart=float(np.mean([abs(a - b) for x in vt for a, b in ((x[0], x[1]), (x[0], x[2]), (x[1], x[2]))]) / 100)); assert set(PART) == set(T[T.cls == 'part'].id)
F = []
for f, o in occ.groupby('fam'): r = count(o, 'statements'); F.append(dict(fam=f, name=S.FAM[f], occupations=len(o), statements=int(o.n.sum()), **{k: r.get(k) for k in ('computer', 'part', 'part_computer', 'not', 'done', 'left', 'none_in_computer', 'tried', *(('done_both', 'done_one', 'left_in_both', 'done_demanding') if TWO else ()))}))
pd.DataFrame(F).to_csv(X / 'whole_families.csv', index=False); json.dump(R, open(X / 'whole.json', 'w'), indent=1)
# the plan's employment weights, with every published figure counted once (see the log, 05:49 UTC)
im = (E.im * E.rt).fillna((E.im * E.rt).median()); im = im / im.groupby(E.occ).transform('sum'); em = pd.Series([S.WAGE.get(o, (np.nan, np.nan))[1] for o in E.occ], E.index); sk = pd.Series([str(S.WAGE.get(o, o)) for o in E.occ], E.index); per = E.groupby(sk).occ.transform('nunique'); v = (em / per).fillna(0) * im
R['employment_once'] = dict(saved=float(1 - (E.left * v).sum() / (60 * E.person * v).sum()), **{k: float((E[k] * v).sum() / v.sum()) for k in ('none', 'n_matter', 'worse', 'matter')})
json.dump(R, open(X / 'whole.json', 'w'), indent=1)
a = R['all']; print(R['employment_once']); print({k: {x: (round(y, 3) if isinstance(y, float) else y) for x, y in v.items() if not isinstance(y, list)} for k, v in a.items()}); print(json.dumps(J, indent=0)[:900]); print(R['share_of_job'], R['employment']); print(R.get('partly'), {h: (round(v.get('part_computer') or 0, 3), round(v.get('with_part') or 0, 3)) for h, v in a.items()})
