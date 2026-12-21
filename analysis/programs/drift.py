"""Did our graders move while the run went on? Exploratory: written on 2026-12-13 at 13:00 UTC, when the second gradings of 150 demanding pieces were in (regraded.py) and the judges' word alone had turned out 13 points milder in them than in the first ones.
usage: drift.py <results folder with pieces.csv, times.csv, regraded.csv> [--logs /mnt/shared/logs]      -> drift.json
The demanding assignments of the later round were done and graded one after the other, in an order drawn at random, between 12 December, 01:30 UTC, and the next morning, all with the AI's message, the same prompts and the same programs. A piece belongs to the hour in which the last of its three judges of "what is left" answered (from the run's ledgers).
blocks     every three hours: pieces, how many have one to three mistakes that matter and how many of those the judges pass (few), mistakes that matter per piece, and the share that needs no human effort by the rule (free)
step       at the full hour at which the judges' word about pieces with one to three such mistakes changes most (cut; at least 150 of these pieces on either side). p: how often the largest of all possible steps is as large when the same pieces are dealt to the hours at random (5,000 deals), so the choice of the hour is paid for
few, all_, clean, free, matter    before and after that hour: the judges' word about pieces with one to three mistakes that matter, about all, about those without one, the share that needs none by the rule, and the mistakes that matter. est: the difference with the number of mistakes that matter and of slips, the hours and the job family held constant (free and matter: hours and family only), with standard errors by occupation
level      the share of all demanding work that the judges pass by their word alone, as it is, and about what it would be if all of it had been graded after the step
everyday   the same pieces' judges' word from the files alone (11 December) and with the message, most of it after the step, among pieces with one to three mistakes that matter. The message and the hour cannot be told apart there
pairs      minutes left by the rule (with the minutes for confirmed mistakes) in both gradings of the 150 pieces at each level"""
import hashlib, json, pathlib, shutil, statistics as st, sys, numpy as np, pandas as pd, statsmodels.formula.api as smf, core as ST, load as L
X = pathlib.Path(sys.argv[1]); LOGS = pathlib.Path(sys.argv[sys.argv.index('--logs') + 1]) if '--logs' in sys.argv else L.P / 'logs'; DAY = pd.Timestamp('2026-12-12').timestamp(); K = dict(everyday='e', hard='h')


def hours(run):
    """task: the hour (after midnight UTC, 12 December) of the last judge of what is left"""
    D = L.LOCAL / 'ledgers' / run; D.mkdir(parents=True, exist_ok=True); t = {}
    for f in sorted((LOGS / run).glob('*/ledger.jsonl')):
        g = D / f'{f.parent.name}.jsonl'
        if not g.exists() or g.stat().st_size != f.stat().st_size: shutil.copy(f, g)
    for g in sorted(D.glob('*.jsonl')):
        for l in g.open(errors='replace'):
            try: r = json.loads(l)
            except ValueError: continue
            if r.get('ok') and r.get('stage') == 'left' and r.get('task') is not None: t[int(r['task'])] = max(t.get(int(r['task']), 0), (r['t'] - DAY) / 3600)
    return t


p, t = pd.read_csv(X / 'pieces.csv', low_memory=False), pd.read_csv(X / 'times.csv', low_memory=False)
def frame(lay, g):
    of = lambda d: d[(d.layer == lay) & (d.variant == 'careful') & (d.grading == g)].drop_duplicates('id').set_index('id'); a, b = of(p), of(t); d = pd.DataFrame(dict(occ=a.occ, fam=a.fam.astype(str), n=a.n_matter.astype(int), slips=(a.n_mistakes - a.n_matter).clip(upper=6), left=b.left.reindex(a.index), person=b.person.reindex(a.index))); d = d[d.left.notna()].copy()
    d['said'] = (d.left == 0).astype(float); d['free'] = ((d.left == 0) & (d.n == 0)).astype(float); d['m'] = d.n.clip(upper=6).astype(str); d['lh'] = np.log(d.person); d['matter'] = d.n.astype(float); return d
def fit(form, d, x):
    f = smf.ols(form, d).fit(cov_type='cluster', cov_kwds=dict(groups=d.occ.astype('category').cat.codes)); c = f.conf_int().loc[x]; return dict(est=float(f.params[x]), ci=[float(c[0]), float(c[1])], p=float(f.pvalues[x]), n=len(d))
FULL, SIZE = 'said ~ C(m) + slips + lh + C(fam)', ' ~ lh + C(fam)'

h = frame('hard', 1); first = set(p[(p.layer == 'hard') & (p.grading == 3) & (p.variant == 'careful')].id); at = hours('run3'); e = h[~h.index.isin(first)].copy(); e['t'] = [at.get(int(i), np.nan) for i in e.index]; R = dict(later=len(e), timed=int(e.t.notna().sum()), first_round=len(first)); e = e[e.t.notna()].copy(); few = e[e.n.between(1, 3)].copy()
R['blocks'] = [dict(start=int(a), pieces=int(len(b)), few=int(len(c)), said=float(c.said.mean()) if len(c) else None, matter=float(b.matter.mean()), free=float(b.free.mean())) for a in range(0, 48, 3) if len(b := e[(e.t >= a) & (e.t < a + 3)]) and (c := b[b.n.between(1, 3)]) is not None]
few['rest'] = smf.ols(FULL, few).fit().resid; few = few.sort_values('t'); y, tt = few.rest.to_numpy(), few.t.to_numpy(); cuts = [c for c in range(1, 40) if min((tt < c).sum(), (tt >= c).sum()) >= 150]; k = np.array([(tt < c).sum() for c in cuts]); n = len(y)
def steps(v): s = np.cumsum(v)[k - 1]; a, b = s / k, (v.sum() - s) / (n - k); return (b - a) / (v.std() * np.sqrt(1 / k + 1 / (n - k)))
z = steps(y); j = int(np.abs(z).argmax()); rng = np.random.default_rng(20261213); big = np.array([np.abs(steps(rng.permutation(y))).max() for _ in range(ST.NB)]); cut = cuts[j]; R['step'] = dict(cut=cut, z=float(z[j]), p=float((1 + (big >= abs(z[j])).sum()) / (1 + ST.NB)), hours=len(cuts))
for d in (e, few): d['late'] = (d.t >= cut).astype(float)
clean = e[e.n == 0]
for name, d, v, form in (('few', few, 'said', FULL), ('all_', e, 'said', FULL), ('clean', clean, 'said', 'said ~ slips + lh'), ('free', e, 'free', 'free' + SIZE), ('matter', e, 'matter', 'matter' + SIZE)): a, b = d[d.late == 0][v], d[d.late == 1][v]; R[name] = dict(before=float(a.mean()), after=float(b.mean()), n_before=len(a), n_after=len(b), **fit(form + ' + late', d, 'late'))
early = 1 - R['all_']['n_after'] / len(h); R['level'] = dict(now=float(h.said.mean()), late=float(h.said.mean() + early * R['all_']['est']), early=float(early))
a, b = frame('everyday', 3), frame('everyday', 1); s = pd.concat([a.assign(msg=0.), b.assign(msg=1.)]); s = s[s.n.between(1, 3)]; R['everyday'] = dict(alone=float(s[s.msg == 0].said.mean()), message=float(s[s.msg == 1].said.mean()), n_alone=int((s.msg == 0).sum()), n_message=int((s.msg == 1).sum()), **fit(FULL + ' + msg', s, 'msg'))

# the minutes left by the rule, in both gradings
q = pd.read_csv(X / 'regraded.csv'); fx = pd.read_csv(X / 'fix.csv'); fx = fx[(fx.variant == 'careful') & (fx.grading == 1)].set_index(['layer', 'id']).fix; key = lambda w: hashlib.sha1(json.dumps(list(w), ensure_ascii=False).encode()).hexdigest()[:8]; R['pairs'] = {}
for lay, g in q.groupby('layer'):
    A, B, miss = [], [], 0; hard = (h if lay == 'hard' else b).person
    for r in g.itertuples():
        u, v = r.left1, r.left2
        if u == 0 and r.n1: u = fx.get((lay, r.id), np.nan)
        if v == 0 and r.n2:
            c = L.rec(L.LOCAL / ('twice_' + K[lay]) / f'{r.id}.tar'); f = L.P / 'fix' / K[lay] / f"{r.id}.{key(m[0] for m in c['mistakes'] if m[1])}.json"; v = min(60 * float(hard[r.id]), st.median(sum(x['minutes'] for x in y['fixes']) for y in json.loads(f.read_text())['votes'])) if f.exists() else np.nan
        miss += bool(np.isnan(u) or np.isnan(v)); A.append(u); B.append(v)
    A, B = np.array(A, float), np.array(B, float); ok = ~(np.isnan(A) | np.isnan(B)); A, B = A[ok], B[ok]; R['pairs'][lay] = dict(n=len(A), missing=miss, first=float(A.mean()), second=float(B.mean()), change=float((B - A).mean()), ci=ST.ci(ST.pair_boot(lambda x, y: (y - x).mean(), A, B, nb=ST.NB, k=910)))
(X / 'drift.json').write_text(json.dumps(R, indent=1)); print(json.dumps({k: v for k, v in R.items() if k != 'blocks'}, indent=1)); print(pd.DataFrame(R['blocks']).round(3).to_string())
