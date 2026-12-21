# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/checks.json

[Open the file](output/code/checks.json) · JSON data, 2 KB

```
{
 "sens": {
  "If the fit is set up differently (October 2026 data)": [
   [
    "Nothing new, Bluff pickups",
    "The plan, Bluff pickups",
    "Prevented",
    "June bundle estimate (95% range)",
    "Gown-and-glove effect (95%)",
    "Swab catch rate (95%)"
   ],
   [
    "As fitted",
    11.6,
    6.1,
    5.5,
    "0.90 (0.47 to 1.63)",
    "0.45 (0.30 to 0.60)",
    "0.79 (0.75 to 0.82)"
   ],
   [
    "No outside information on gowns and gloves",
    11.7,
    6.1,
    5.7,
    "0.91 (0.49 to 1.70)",
    "0.46 (0.03 to 0.95)",
    "0.79 (0.74 to 0.82)"
   ],
   [
    "Allow some pickups with no carrier in sight (staff, visitors)",
    11.4,
    6.0,
    5.4,
    "0.91 (0.49 to 1.72)",
    "0.45 (0.31 to 0.60)",
    "0.79 (0.74 to 0.82)"
   ],
   [
    "Weaker starting assumption on the June bundle",
    11.2,
    5.9,
    5.3,
    "0.85 (0.35 to 1.76)",
    "0.45 (0.31 to 0.60)",
    "0.78 (0.74 to 0.82)"
   ]
  ]
 },
 "checks": {
  "Back-test: fitted only on data through June 30, then asked to predict the next four surveys (October 2026 data)": [
   [
    "Predicted % Detected, 90% range",
    "Actual % Detected",
    "Predicted Bluff Detected",
    "Actual Bluff Detected"
   ],
   [
    "Jul 21, 2026",
    "30% (21% to 40%)",
    "29%",
    "14 (9 to 18)",
    14
   ],
   [
    "Aug 18, 2026",
    "31% (21% to 43%)",
    "37%",
    "14 (9 to 19)",
    17
   ],
   [
    "Sep 15, 2026",
    "31% (20% to 44%)",
    "32%",
    "14 (9 to 20)",
    17
   ],
   [
    "Oct 06, 2026",
    "31% (20% to 45%)",
    "25%",
    "14 (8 to 20)",
    13
   ]
  ],
  "Recovery: made-up outbreaks with known answers, run through the same census and swab dates, then fitted (October 2026 data)": [
   [
    "June bundle: true value",
    "June bundle: estimate (90%)",
    "Bluff in-house pickups: true",
    "Estimate (90%)"
   ],
   [
    "Made-up outbreak 1",
    "1.0",
    "1.25 (0.78 to 1.95)",
    "44",
    "47 (39 to 54)"
   ],
   [
    "Made-up outbreak 2",
    "0.5",
    "0.57 (0.32 to 1.01)",
    "36",
    "34 (29 to 41)"
   ],
   [
    "Made-up outbreak 3",
    "1.0",
    "0.95 (0.55 to 1.54)",
    "31",
    "31 (25 to 38)"
   ],
   [
    "Made-up outbreak 4",
    "0.5",
    "0.63 (0.36 to 1.05)",
    "41",
    "37 (30 to 43)"
   ],
   [
    "Made-up outbreak 5",
    "1.0",
    "0.56 (0.32 to 0.97)",
    "32",
    "29 (21 to 36)"
   ],
   [
    "Made-up outbreak 6",
    "0.5",
    "0.36 (0.20 to 0.65)",
    "35",
    "39 (33 to 45)"
   ]
  ]
 }
}
```

## code/checks.py

[Open the file](output/code/checks.py) · Python code, 5 KB

```
"""Optional:   python checks.py <folder with the October 2026 exports> [--quick]
Rebuilds checks.json, the stress tests shown on the 'Sensitivity' and 'Model checks' sheets. About 25 minutes."""
import sys, copy, json, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, pandas as pd
import data, model, project as pj, config as C
from run_all import fit_all, PLAN
inp = sys.argv[1]; Q = '--quick' in sys.argv; D = data.load(inp); B = data.build(D); FL = pj.flows(D); X = dict(sens={}, checks={}); TAG = ' (October 2026 data)'
it = (500, 200, 2, 1) if Q else (3000, 600, 3, 2); pc = lambda v, a=2.5: f'{np.median(v):.2f} ({np.percentile(v, a):.2f} to {np.percentile(v, 100-a):.2f})'
rows = [['Nothing new, Bluff pickups', 'The plan, Bluff pickups', 'Prevented', 'June bundle estimate (95% range)', 'Gown-and-glove effect (95%)', 'Swab catch rate (95%)']]
for nm, kw in [('As fitted', {}), ('No outside information on gowns and gloves', dict(prec_prior=(1, 1))), ('Allow some pickups with no carrier in sight (staff, visitors)', dict(estimate_bg=True)), ('Weaker starting assumption on the June bundle', dict(bundle_sd=1.5))]:
    ft = fit_all(B, *(it if kw or Q else (5000, 1000, 4, 4)), verbose=False, **kw)
    r = [x['pickups'][:, x['days'] >= C.PLAN_FROM, 0].sum(1).mean() for x in (pj.run(D, B, ft, FL, {}, S=2000), pj.run(D, B, ft, FL, PLAN, S=2000))]
    N = {n: ft['draws'][:, i] for i, n in enumerate(ft['names'])}; rows.append([nm, round(r[0], 1), round(r[1], 1), round(r[0]-r[1], 1), pc(N['bundle_RR']), pc(N['precaution_eff']), pc(N['swab_sens'])]); print(rows[-1], flush=True)
X['sens']['If the fit is set up differently'+TAG] = rows
# back-test
D2 = data.load(inp, end='2026-06-30'); B2 = data.build(D2); f2 = fit_all(B2, *(it if Q else (2500, 500, 3, 2)), verbose=False); a, l = D['a'], D['l']; w = a.drop_duplicates('rid').set_index('rid').wing
dates = [pd.Timestamp(x) for x in ['2026-07-21', '2026-08-18', '2026-09-15', '2026-10-06']]
o = pj.run(D2, B2, f2, pj.flows(D2), dict(extra_dates=dates), S=4000, end=pd.Timestamp('2026-10-11')); rows = [['Predicted % Detected, 90% range', 'Actual % Detected', 'Predicted Bluff Detected', 'Actual Bluff Detected']]
for d in dates:
    i = o['days'].get_loc(d); v = 100*o['det'][:, i].sum(1)/o['swabs'][:, i].sum(1); g = l[(l.d == d) & (l.reason == 'UNIT SURVEY')]; b = o['det'][:, i, 0]
    rows.append([d.strftime('%b %d, %Y'), f'{np.median(v):.0f}% ({np.percentile(v, 5):.0f}% to {np.percentile(v, 95):.0f}%)', f'{100*g.pos.mean():.0f}%', f'{np.median(b):.0f} ({np.percentile(b, 5):.0f} to {np.percentile(b, 95):.0f})', int(g[g.rid.map(w) == 'Bluff'].pos.sum())]); print(rows[-1], flush=True)
X['checks']['Back-test: fitted only on data through June 30, then asked to predict the next four surveys'+TAG] = rows
# recovery of known answers
def made_up(seed, phi, bB=.021, bR=.013, e=.45, se=.78, q=.02, pi=(.23, .05, .04, .46, .1)):
    rng = np.random.default_rng(seed); Y = copy.deepcopy(B); R = Y['R']; n = len(R); T = Y['T']
    pres = np.array([r['pres'] for r in R]); prec = np.array([r['prec'] for r in R]); wg = np.array([r['w'] for r in R]); s = np.full(n, T+1)
    for i, r in enumerate(R):
        if rng.random() < pi[r['etype']]: s[i] = r['entry']
    gd = [[g[1] for g in r['gaps']] for r in R]; ih = np.zeros(2)
    for t in range(T):
        for i in range(n):
            if s[i] > T and t in gd[i] and rng.random() < q: s[i] = t
        for k, b in ((0, bB), (1, bR)):
            m = pres[:, t] & (wg == k); c = m & (s <= t); L = b*(phi if t >= Y['tb'] else 1)*(c*(1-e*prec[:, t])).sum()/max(m.sum(), 1)
            g = m & (s > T) & (rng.random(n) < 1-np.exp(-L)); s[g] = t+1; ih[k] += g.sum()
    for i, r in enumerate(R): r['sp'] = (r['sd'] >= s[i]) & (rng.random(len(r['sd'])) < se)
    return Y, ih
rows = [['June bundle: true value', 'June bundle: estimate (90%)', 'Bluff in-house pickups: true', 'Estimate (90%)']]
for seed, phi in [(1, 1.), (2, .5), (3, 1.), (4, .5), (5, 1.), (6, .5)][:1 if Q else 6]:
    Y, ih = made_up(seed, phi); f = model.fit(Y, *((400, 200) if Q else (1500, 400)), 2, seed=seed, verbose=False); h = (f['how'][:, [r['w'] == 0 for r in B['R']]] == 1).sum(1)
    rows.append([f'Made-up outbreak {seed}', str(phi), pc(f['draws'][:, 2], 5), f'{ih[0]:.0f}', f'{np.median(h):.0f} ({np.percentile(h, 5):.0f} to {np.percentile(h, 95):.0f})']); print(rows[-1], flush=True)
X['checks']['Recovery: made-up outbreaks with known answers, run through the same census and swab dates, then fitted'+TAG] = rows
json.dump(X, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checks_quick.json' if Q else 'checks.json'), 'w'), indent=1)
```

## code/config.py

[Open the file](output/code/config.py) · Python code, 2 KB

```
"""Everything you might need to change is here."""
import pandas as pd
D = pd.Timestamp
# ---- calendar (options workbook, Calendar tab)
PLAN_FROM, PLAN_TO = D('2026-11-02'), D('2027-03-31')        # window the $150,000 has to cover
MONTHLY = [D(x) for x in ['2026-11-03', '2026-12-01', '2026-12-29', '2027-01-26', '2027-02-23', '2027-03-30']]
EXTRA = [D(x) for x in ['2026-11-17', '2026-12-15', '2027-01-12', '2027-02-09', '2027-03-09']]
START = dict(rule=D('2026-11-02'), team=D('2026-11-16'), clean=D('2026-11-02'), chg=D('2026-11-02'),
             door=D('2026-11-02'), pause=D('2026-11-02'))
# ---- prices (options workbook, Unit costs tab)
SWAB = 58+9; AIDE_HR = 33.5; EVS_HR = 24.5; EVS_PRODUCT = 38; CHG_DAY = 4.10; PREC_DAY = 21.5
PRICING_CENSUS = {'Bluff': 32, 'River': 31}; LOST_MARGIN = 265000; BUDGET = 150000
# ---- October headcount on precautions, already in the operating budget. None = take the number of residents
# in the building with a sign up on the last day of the census export.
OCT_HEADCOUNT = 15
# ---- effects (SEWLIC v3): Beta distributions whose middle and 95% range match the sheet
EFF = dict(precautions=(.45, .30, .60), team=(.75, .60, .85), clean=(.20, .05, .35))
CHG_EFFECT = 0.0       # no C. auris evidence supplied; tested separately at the vendor's 0.44
BEDS = {'Bluff': 34, 'River': 36}
# ---- for the rerun after the January survey: once the plan is running, set these so the fit estimates
# a separate 'change in spread since the plan started' and the projection carries that forward
# in place of the SEWLIC figures for whatever is listed in IN_PLACE.
PLAN_LIVE_FROM = None  # e.g. D('2026-11-16')
IN_PLACE = ['team']    # what is actually running: any of 'team', 'clean'
```

## code/data.py

[Open the file](output/code/data.py) · Python code, 4 KB

```
"""Step 1 of 3. Read the census export, the lab export and the precautions log
and turn them into the arrays the model needs. Nothing here is modelled."""
import numpy as np, pandas as pd, glob, os

WINGS = ['Bluff', 'River']
SRC = {'Lakebluff Extended Acute (LTACH)': 0,
       'St. Casimir Medical Center': 1, 'Harwood Regional Hospital': 1,
       'Other hospital / home': 2}
SRC_NAMES = ['Lakebluff', 'Acute hospitals (St. Casimir, Harwood)', 'Other hospital / home']
BUNDLE = pd.Timestamp('2026-06-08')

def _one(folder, pattern):
    f = sorted(glob.glob(os.path.join(folder, pattern)))
    if not f:
        raise SystemExit(f'No file matching {pattern} in {folder}')
    return f[-1]

def load(folder, end=None):
    """Return a dict with the cleaned tables. `end` truncates the data (used for the back-test)."""
    a = pd.read_csv(_one(folder, 'ADT_export_MBC_*.csv'), dtype=str, keep_default_na=False)
    a.columns = ['stay', 'rid', 'wing', 'bed', 'orig', 'adm', 'type', 'src', 'dis', 'to']
    for c in ['orig', 'adm', 'dis']:
        a[c] = pd.to_datetime(a[c], format='%m/%d/%Y', errors='coerce')
    a['rid'] = a.rid.astype(int)
    l = pd.read_csv(_one(folder, 'Harborline_LIS_Cauris_PCR_*.csv'), dtype=str, keep_default_na=False)
    l.columns = ['acc', 'cid', 'col', 'rec', 'rep', 'spec', 'reason', 'res', 'ct', 'com']
    l['rid'] = l.cid.str.extract(r'(\d+)$')[0].astype(int)       # MBC-011845 -> 11845
    for c in ['col', 'rep']:
        l[c] = pd.to_datetime(l[c])
    n_raw = len(l)
    l = l.sort_values('col').drop_duplicates('acc', keep='last')  # corrected reports replace originals
    n_inv = int((l.res == 'Invalid').sum())
    l = l[l.res != 'Invalid'].copy()
    l['d'] = l.col.dt.normalize(); l['pos'] = (l.res == 'Detected')
    p = pd.read_excel(_one(folder, 'MBC_Cauris_tracker*.xlsx'), sheet_name='Precautions log', skiprows=2)
    p.columns = ['rid', 'wing', 'up', 'down', 'why']
    start = pd.Timestamp('2025-10-01')
    last = pd.Timestamp(_one(folder, 'ADT_export_MBC_*.csv')[-12:-4])   # export date in the file name
    if end is not None:
        last = pd.Timestamp(end)
        a = a[a.adm <= last].copy(); a.loc[a.dis > last, ['dis']] = pd.NaT
        l = l[l.d <= last].copy(); p = p[p.up <= last].copy()
    return dict(tracker=_one(folder, 'MBC_Cauris_tracker*.xlsx'), a=a, l=l, p=p, start=start, last=last, n_raw=n_raw, n_dup=n_raw-len(l)-n_inv, n_inv=n_inv)

def build(D):
    a, l, p, start, last = D['a'], D['l'], D['p'], D['start'], D['last']
    T = (last - start).days + 1
    ix = lambda d: (d - start).days
    R = []
    prec_rows = {r: g for r, g in p.groupby('rid')}
    sw_rows = {r: g for r, g in l.groupby('rid')}
    for rid, g in a.sort_values('adm').groupby('rid'):
        pres = np.zeros(T, bool); gaps = []; pe = None
        for s in g.itertuples():
            i0 = max(ix(s.adm), 0); i1 = T if pd.isna(s.dis) else min(ix(s.dis), T)
            pres[i0:i1] = True
            if pe is not None:
                gaps.append((pe, i0))             # out from day pe, back on day i0
            pe = i1
        f = g.iloc[0]
        if f.adm < start or f.type != 'New':      # in the building (or out on bed-hold) when the data start
            entry_type = 3 + WINGS.index(f.wing)
        else:
            entry_type = SRC[f.src]
        prec = np.zeros(T, bool)
        for q in (prec_rows[rid].itertuples() if rid in prec_rows else []):
            prec[max(ix(q.up), 0): (T if pd.isna(q.down) else max(ix(q.down), 0))] = True
        sw = sw_rows.get(rid)
        R.append(dict(rid=rid, w=WINGS.index(f.wing), entry=max(ix(f.adm), 0), etype=entry_type,
                      pres=pres, prec=prec & pres, gaps=gaps,
                      sd=np.array([] if sw is None else [ix(x) for x in sw.d], int),
                      sp=np.array([] if sw is None else sw.pos.values, bool)))
    return dict(R=R, T=T, tb=ix(BUNDLE), start=start, last=last)
```

## code/facts.py

[Open the file](output/code/facts.py) · Python code, 4 KB

```
"""Plain counts from the exports for the 'What the data say' sheet. No modelling."""
import pandas as pd
import data
def facts(D):
    a, l, p = D['a'], D['l'], D['p']; F = {}
    c = pd.read_excel(D['tracker'], sheet_name='Case log', skiprows=3)
    c.columns = ['case', 'rid', 'stay', 'wing', 'col', 'post', 'by', 'dsa', 'cnt', 'status', 'clr']
    c = c[c.case.astype(str).str.startswith('CA-')]
    fd = l[l.pos].groupby('rid').d.min(); ft = l[l.pos].groupby('rid').col.min()
    c['first'] = c.col == c.rid.map(fd); c['mon'] = pd.to_datetime(c.col).dt.to_period('M'); ih = c[c.cnt == 'In-house']
    cl = c[c.status == 'Cleared']; n = k = 0
    for r in cl.itertuples():
        s = l[(l.rid == r.rid) & (l.col > r.clr+pd.Timedelta(days=1))]
        if len(s): n += 1; k += bool(s.pos.any())
    z = l[l.col > l.rid.map(ft)]; age = (z.d-z.rid.map(fd)).dt.days
    sh = lambda m: f'{z.pos[m].mean():.0%} of {int(m.sum())}'
    F['Do residents clear it?'] = [['Cases closed as Cleared in the log', len(cl)], ['Of those, swabbed again later', n], ['Of those, tested Detected again', k], ['Repeat swabs on residents already known to carry it', len(z)],
        ['Share Detected, all repeat swabs', f'{z.pos.mean():.0%}'], ['Share Detected, first 90 days after the first positive', sh(age <= 90)], ['Share Detected, more than 90 days after', sh(age > 90)], ['Share Detected, more than 180 days after', sh(age > 180)]]
    sv = l[l.reason == 'UNIT SURVEY'].groupby(l.d.dt.to_period('M')).d.nunique(); g = ih.groupby(['mon', 'first']).size().unstack(fill_value=0)
    rows = [['Month', 'In-house cases on the Monthly tab', 'New to the list', 'Counted before', 'Unit surveys']]
    for m in g.index: rows.append([m.strftime('%b %Y'), int(g.loc[m].sum()), int(g.loc[m, True]), int(g.loc[m, False]), int(sv.get(m, 0))])
    per = lambda a_, b: (lambda ms: (int(g.reindex(ms).sum().sum()), int(g.reindex(ms)[True].sum()), int(g.reindex(ms)[False].sum()), int(sv.reindex(ms).sum())))(list(pd.period_range(a_, b, freq='M')))
    P1, P2 = per('2026-03', '2026-05'), per('2026-07', '2026-09')
    rows += [['March to May 2026 total', *P1], ['July to September 2026 total', *P2], ['In-house cases per survey, March to May 2026', round(P1[0]/P1[3], 1)], ['In-house cases per survey, July to September 2026', round(P2[0]/P2[3], 1)], ['All in-house cases logged', len(ih), int(ih['first'].sum()), int((~ih['first']).sum())]]
    F['The Monthly tab, taken apart'] = rows
    new = a[(a.type == 'New') & (a.adm >= D['start'])]; j = new.merge(l, on='rid'); j = j[(j.d >= j.adm) & (j.d <= j.adm+pd.Timedelta(days=1))].sort_values('d').drop_duplicates('rid')
    nm = {0: 'Lakebluff', 1: 'St. Casimir or Harwood', 2: 'Other hospital / home'}; rows = [['New admissions since Oct 1, 2025', 'Bluff', 'River']]
    for s in nm: rows.append([nm[s]]+[int(((new.wing == w) & (new.src.map(data.SRC) == s)).sum()) for w in data.WINGS])
    for s in nm: rows.append([f'{nm[s]}: Detected, of those swabbed within a day of arrival']+[f"{int(q.pos.sum())} of {len(q)}" for w in data.WINGS for q in [j[(j.wing == w) & (j.src.map(data.SRC) == s)]]])
    F['Who comes in, and who comes in with it'] = rows
    last = D['last']; inn = a[(a.adm <= last) & a.dis.isna()]; ev = set(fd.index); up = set(p[p.down.isna()].rid); wg = lambda w: set(inn[inn.wing == w].rid)
    F[f'Known carriers and signs, {last:%B %d, %Y}'] = [['In the building', 'Bluff', 'River'], ['Residents']+[len(wg(w)) for w in data.WINGS], ['Have ever tested Detected']+[len(ev & wg(w)) for w in data.WINGS], ['Have a sign up']+[len(up & wg(w)) for w in data.WINGS]]
    neg = l[~l.pos].groupby('rid').col.min(); w0 = a.drop_duplicates('rid').set_index('rid').wing; f = fd.index[(neg.reindex(fd.index) < ft)]
    m = lambda w, a_, b: int(sum(1 for r in f if w0[r] == w and pd.Timestamp(a_) <= fd[r] <= pd.Timestamp(b)))
    F['First-time positives with an earlier Not Detected here'] = [['Period', 'Bluff', 'River'], ['October 14, 2025 to June 7, 2026 (34 weeks, 16 surveys)', m('Bluff', '2025-10-14', '2026-06-07'), m('River', '2025-10-14', '2026-06-07')], [f'June 8, 2026 to {last:%B %d, %Y}', m('Bluff', '2026-06-08', last), m('River', '2026-06-08', last)]]
    return F
```

## code/model.py

[Open the file](output/code/model.py) · Python code, 8 KB

```
"""Step 2 of 3. Fit the transmission model.

Every resident is either clear or a carrier. A carrier got it one of four ways: already had it
when the records start, came in with it as a new admission, picked it up on the wing, or picked it up
on a hospital trip. Carriage is permanent (see workbook, 'What the data say').
Daily risk to a resident without it, on wing w:
    beta_w  x  bundle effect (from Jun 8)  x  [carriers off precautions + (1 - e) x carriers on precautions] / residents
The date each carrier picked it up is not observed. It is imputed with a Gibbs sampler together with all
other unknowns, using every swab (positive or negative) and the swab's estimated miss rate."""
import numpy as np, time
TINY = 1e-7   # keeps an in-house pickup with no carrier in sight from being impossible

def log1mexp(x):
    return np.log(-np.expm1(-x))

def fit(B, n_iter=4000, burn=1000, thin=4, seed=1, prec_prior=(18.9, 23.1), bundle_sd=0.5,
        estimate_bg=False, plan_day=None, verbose=True):
    rng = np.random.default_rng(seed); R = B['R']; T = B['T']; tb = B['tb']; n = len(R)
    N = np.zeros((2, T)); [np.add.at(N[r['w']], np.where(r['pres'])[0], 1) for r in R]
    N1 = np.maximum(N, 1)
    post = np.arange(T) >= tb
    live = np.arange(T) >= (T if plan_day is None else plan_day)   # only used once the winter plan is running
    par = dict(bB=.03, bR=.03, phi=1., e=.45, se=.8, q=.05, bg=TINY, plan=1.)
    pi = np.array([.2, .05, .05, .3, .05])     # Lakebluff, acute hosp, other, Bluff at start, River at start
    # ---- candidate table for each resident (fixed structure)
    for r in R:
        days = np.where(r['pres'])[0]
        # opportunities in time order: in-house days and hospital gaps
        opp = [(d, 0, d+1) for d in days] + [(g0-.5, 1, g1) for g0, g1 in r['gaps']]
        opp.sort(); r['ot'] = np.array([o[1] for o in opp], int); r['od'] = np.array([int(o[0]) if o[1]==0 else -1 for o in opp], int)
        r['cs'] = np.r_[r['entry'], [o[2] for o in opp], T+1].astype(int)      # day carriage starts, per candidate
        r['inh'] = r['ot'] == 0; r['dd'] = r['od'][r['inh']]
        fp = r['sd'][r['sp']].min() if r['sp'].any() else None
        r['np'] = int(r['sp'].sum())
        neg = r['sd'][~r['sp']]
        r['nn'] = (neg[None, :] >= r['cs'][:, None]).sum(1) if len(neg) else np.zeros(len(r['cs']), int)
        r['ok'] = np.ones(len(r['cs']), bool) if fp is None else r['cs'] <= fp
        r['k'] = 0 if fp is not None else len(r['cs'])-1
        r['pf'] = r['pres'].astype(float)
    Con = np.zeros((2, T)); Coff = np.zeros((2, T)); Ssur = np.zeros((2, T)); Acq = np.zeros((2, T))
    def apply(r, k, sgn):
        s = r['cs'][k]; w = r['w']
        if s < T:
            Con[w, s:] += sgn*r['prec'][s:]; Coff[w, s:] += sgn*(r['pres'][s:] & ~r['prec'][s:])
        # susceptible days: present days before the pickup; day of pickup counted in Acq
        if k == 0: return
        if k == len(r['cs'])-1: Ssur[w] += sgn*r['pf']; return
        o = k-1
        if r['ot'][o] == 0:
            d = r['od'][o]; Ssur[w, :d] += sgn*r['pf'][:d]; Acq[w, d] += sgn
        else:
            g = s; Ssur[w, :g] += sgn*r['pf'][:g]
    for r in R: apply(r, r['k'], +1)
    beta = lambda: np.array([par['bB'], par['bR']])
    def lam(p):
        b = np.array([p['bB'], p['bR']])[:, None]*np.where(post, p['phi'], 1.)*np.where(live, p['plan'], 1.)
        return b*(Coff + (1-p['e'])*Con)/N1 + p['bg']
    def ll(p):
        L = lam(p); return -(L*Ssur).sum() + (Acq*np.where(Acq > 0, log1mexp(L), 0)).sum()
    a0, b0 = prec_prior
    def lp(p):
        return (-.5*((np.log(p['bB'])-np.log(.03))/1.5)**2 - .5*((np.log(p['bR'])-np.log(.03))/1.5)**2
                - .5*(np.log(p['phi'])/bundle_sd)**2 - .5*(np.log(p['plan'])/.5)**2 + a0*np.log(p['e']) + b0*np.log(1-p['e'])   # on logit scale
                + (-.5*((np.log(p['bg'])-np.log(1e-4))/1.5)**2 if estimate_bg else 0))
    keys = ['bB', 'bR', 'phi', 'e'] + (['bg'] if estimate_bg else []) + (['plan'] if plan_day is not None else []); step = dict(bB=.3, bR=.6, phi=.35, e=.35, bg=1., plan=.4)
    acc = {k: 0 for k in keys}; tot = 0
    out = []; states = []; t0 = time.time()
    for it in range(n_iter):
        # ---- 1. where/when each carrier picked it up
        blog = beta()[:, None]*np.where(post, par['phi'], 1.)*np.where(live, par['plan'], 1.)
        l1s = np.log(1-par['se']); lq = np.log(par['q']); l1q = np.log1p(-par['q'])
        for i in rng.permutation(n):
            r = R[i]; w = r['w']; apply(r, r['k'], -1)
            L0 = blog[w]*(Coff[w] + (1-par['e'])*Con[w])/N1[w] + par['bg']
            wi = blog[w]*np.where(r['prec'], 1-par['e'], 1.)*r['pf']/N1[w]     # extra risk if r is a carrier that day
            G = -wi*Ssur[w]
            ac = Acq[w] > 0
            if ac.any(): G[ac] += Acq[w][ac]*(log1mexp(L0[ac]+wi[ac]) - log1mexp(L0[ac]))
            tail = np.r_[np.cumsum(G[::-1])[::-1], 0, 0]                        # effect on others from day s on
            m = len(r['ot']); h = np.empty(m); g = np.empty(m)
            h[r['inh']] = -L0[r['dd']]; g[r['inh']] = log1mexp(L0[r['dd']])
            h[~r['inh']] = l1q; g[~r['inh']] = lq
            H = np.r_[0, np.cumsum(h)]
            lw = np.empty(m+2); p0 = pi[r['etype']]
            lw[0] = np.log(p0); lw[1:m+1] = np.log1p(-p0) + H[:m] + g; lw[m+1] = np.log1p(-p0) + H[m]
            lw += tail[np.minimum(r['cs'], T)] + r['nn']*l1s
            lw[~r['ok']] = -np.inf
            pr = np.exp(lw - lw.max()); c = np.cumsum(pr)
            r['k'] = int(np.searchsorted(c, rng.random()*c[-1])); apply(r, r['k'], +1)
        # ---- 2. transmission parameters (random-walk Metropolis)
        cur = ll(par)+lp(par)
        for _ in range(8):
            for k in keys:
                q = dict(par); z = rng.normal()*step[k]
                if k == 'e': x = np.log(par['e']/(1-par['e']))+z; q['e'] = 1/(1+np.exp(-x))
                else: q[k] = par[k]*np.exp(z)
                new = ll(q)+lp(q); tot += (k == keys[0])
                if np.log(rng.random()) < new-cur: par = q; cur = new; acc[k] += 1
        # ---- 3. proportions (conjugate)
        a = np.zeros(5); b = np.zeros(5); tp = fn = gq = gn = 0
        for r in R:
            c0 = r['k'] == 0; a[r['etype']] += c0; b[r['etype']] += not c0
            tp += r['np']; fn += r['nn'][r['k']]
            if not c0 and len(r['gaps']):
                o = r['k']-1; seen = (~r['inh'][:min(o+1, len(r['ot']))]).sum(); hit = o < len(r['ot']) and r['ot'][o] == 1
                gq += hit; gn += seen-hit
        pi = rng.beta(1+a, np.array([1, 1, 1, 1, 1])+b); par['se'] = rng.beta(1+tp, 1+fn); par['q'] = rng.beta(1+gq, 9+gn)
        if it >= burn and (it-burn) % thin == 0:
            how = np.array([0 if r['k'] == 0 else 3 if r['k'] == len(r['cs'])-1 else 2 if r['ot'][r['k']-1] else 1 for r in R])
            cs = np.array([min(r['cs'][r['k']], T+1) for r in R])
            out.append([par['bB'], par['bR'], par['phi'], par['e'], par['se'], par['q'], *pi, par['bg'], par['plan'], cur]); states.append((how, cs))
        if verbose and it % 500 == 0: print(f'  chain {seed} iter {it} {time.time()-t0:.0f}s', {k: round(v, 3) for k, v in par.items()}, flush=True)
    names = ['beta_Bluff', 'beta_River', 'bundle_RR', 'precaution_eff', 'swab_sens', 'p_hosp_trip', 'p_Lakebluff', 'p_AcuteHosp',
             'p_OtherHome', 'p_start_Bluff', 'p_start_River', 'background', 'plan_RR', 'loglik']
    return dict(names=names, draws=np.array(out), how=np.array([s[0] for s in states], np.int8),
                cs=np.array([s[1] for s in states], np.int16), acc={k: v/tot for k, v in acc.items()}, N=N)

def rhat(chains):
    x = np.stack(chains); m, n, k = x.shape; h = n//2; x = np.concatenate([x[:, :h], x[:, h:2*h]]); n = h
    W = x.var(1, ddof=1).mean(0); Bv = n*x.mean(1).var(0, ddof=1); return np.sqrt(((n-1)/n*W+Bv/n)/np.where(W > 0, W, 1))
def ess(chains):
    x = np.stack(chains); m, n, k = x.shape; r = []
    for j in range(k):
        y = x[:, :, j]-x[:, :, j].mean(1, keepdims=True); v = (y**2).mean()
        if v == 0: r.append(np.nan); continue
        s = 1.
        for lag in range(1, n//2):
            rho = (y[:, lag:]*y[:, :-lag]).mean()/v
            if rho < .05: break
            s += 2*rho
        r.append(m*n/s)
    return np.array(r)
```

## code/project.py

[Open the file](output/code/project.py) · Python code, 11 KB

```
"""Step 3 of 3. Run the building forward day by day, bed by bed, from the fitted state."""
import numpy as np, pandas as pd
from scipy import optimize, stats
import config as C
from data import WINGS, SRC
TB = [0, 14, 60, 240, 99999]          # time since first admission, for the discharge rates

def beta_from(mid, lo, hi):
    f = lambda k: np.ptp(stats.beta.ppf([.025, .975], mid*k, (1-mid)*k)) - (hi-lo)
    k = optimize.brentq(f, 3, 3000); return mid*k, (1-mid)*k

def flows(D):
    """Resident movement, counted straight from the census export."""
    a = D['a'].sort_values(['rid', 'adm']).copy(); s0, s1 = D['start'], D['last']
    a['nx'] = a.groupby('rid').adm.shift(-1); F = {}
    gaps = (a.nx-a.dis).dt.days.dropna().astype(int).values
    for w in WINGS:
        z = a[a.wing == w]; pdays = np.zeros(4); perm = np.zeros(4); hosp = 0
        for r in z.itertuples():
            d0 = max(r.adm, s0); d1 = r.dis if pd.notna(r.dis) else s1
            ten = np.arange((d0-r.orig).days, max((d1-r.orig).days, (d0-r.orig).days)+1)
            pdays += np.histogram(ten, TB)[0]
            if pd.notna(r.dis):
                if r.to == 'Acute hospital': hosp += 1
                else: perm[np.searchsorted(TB, ten[-1], 'right')-1] += 1
        old = z[(z.to == 'Acute hospital') & (z.dis <= s1-pd.Timedelta(days=21))]
        ret = int(old.nx.notna().sum()); nret = int(old.nx.isna().sum())
        free = 0
        for d in pd.date_range(s0, s1):
            n = ((z.adm < d) & ((z.dis > d) | z.dis.isna())).sum(); held = ((z.dis <= d) & (z.nx > d)).sum()
            free += max(C.BEDS[w]-n-held, 0)
        new = z[(z.type == 'New') & (z.adm >= s0)]
        F[w] = dict(pdays=pdays, perm=perm, hosp=hosp, ret=ret, nret=nret, free=free,
                    src=np.bincount(new.src.map(SRC), minlength=3), new=len(new))
    F['gaps'] = gaps
    l = D['l']; F['delay'] = (l.rep.dt.normalize()-l.d).dt.days.clip(1, 5).values
    surv = l[l.reason == 'UNIT SURVEY']; cov = []
    for d, g in surv.groupby('d'):
        pres = a[(a.adm <= d) & ((a.dis > d) | a.dis.isna())].rid; cov.append((g.rid.isin(pres).sum(), len(pres)))
    cov = np.array(cov); F['cov'] = cov.sum(0)
    ad = a[(a.adm >= D_SCREEN) & (a.adm <= s1-pd.Timedelta(days=2))]; sc = l[l.reason == 'ADMISSION SCREEN']
    k = {(r, d) for r, d in zip(sc.rid, sc.d)}
    F['screen'] = (sum(((r.rid, r.adm) in k) or ((r.rid, r.adm+pd.Timedelta(days=1)) in k) for r in ad.itertuples()), len(ad))
    return F
D_SCREEN = pd.Timestamp('2026-05-11')

def start_state(D, B, fit):
    """Who is in each bed (or out on bed-hold) on the last day of the data, and what we know about them."""
    a = D['a'].sort_values('adm').drop_duplicates('rid', keep='last').set_index('rid'); l = D['l'].sort_values('rep')
    lastres = l.drop_duplicates('rid', keep='last').set_index('rid').pos; ever = l.groupby('rid').pos.any(); neg = l[~l.pos].groupby('rid').size()
    idx = {r['rid']: i for i, r in enumerate(B['R'])}; rows = []
    for rid, r in a.iterrows():
        out = r.to == 'Acute hospital' and pd.notna(r.dis) and (D['last']-r.dis).days <= 21
        if pd.isna(r.dis) or out:
            rows.append(dict(i=idx[rid], w=WINGS.index(r.wing), out=(D['last']-r.dis).days if out else -1, ten=(D['last']-r.orig).days,
                             listed=bool(lastres.get(rid, False)), ever=bool(ever.get(rid, False)), neg=neg.get(rid, 0) > 0))
    return rows

def run(D, B, fit, F, opts, S=4000, seed=7, end=None, zero_spread=False, as_today=None):
    """opts: dict with any of surveys/clean = 'Bluff'|'River'|'both', team, chg, door, pause, rule = True.
    rule: True = once Detected, stay on the list.   as_today: share listed; carriers spread as they do now (plan not working)."""
    rng = np.random.default_rng(seed)
    P = {n: fit['draws'][:, j] for j, n in enumerate(fit['names'])}; nd = len(P['beta_Bluff'])
    di = np.random.default_rng(99).permutation(nd); di = np.tile(di, S//nd+1)[:S]; g = lambda n: P[n][di]
    er = np.random.default_rng(1234)
    b = np.c_[g('beta_Bluff'), g('beta_River')]*g('bundle_RR')[:, None]
    live = C.PLAN_LIVE_FROM is not None and D['last'] > C.PLAN_LIVE_FROM
    if live and (opts.get('team') or opts.get('clean')): b = b*g('plan_RR')[:, None]   # measured, replaces the sheet's figures
    e1 = g('precaution_eff')
    fix = opts.get('fix', {})                   # sensitivity runs can pin an effect at one value
    def eff(k):
        x = er.beta(*beta_from(*C.EFF[k]), S); return np.full(S, fix[k]) if k in fix else x
    e1 = np.full(S, fix['precautions']) if 'precautions' in fix else e1
    et = np.maximum(eff('team'), e1); ec = eff('clean')
    if live: et = e1 if 'team' in C.IN_PLACE else et; ec = ec*0 if 'clean' in C.IN_PLACE else ec
    se = g('swab_sens'); q = g('p_hosp_trip')
    pimp = np.c_[g('p_Lakebluff'), g('p_AcuteHosp'), g('p_OtherHome')]
    end = end or C.PLAN_TO; days = pd.date_range(D['last']+pd.Timedelta(days=1), end); nD = len(days)
    out = {k: np.zeros((S, nD, 2), np.int16) for k in ['carriers', 'census', 'pickups', 'listed', 'swabs', 'det', 'conv', 'imports', 'doordays', 'xswab', 'known']}
    surveys = {d: {'Bluff', 'River'} for d in C.MONTHLY}
    if opts.get('extra_dates') is not None: surveys.update({d: {'Bluff', 'River'} for d in opts['extra_dates']})
    xs = opts.get('surveys')
    xd = {d: ({'Bluff', 'River'} if xs == 'both' else {xs}) for d in C.EXTRA} if xs else {}
    both = lambda o, w: o in ('both', w)
    init = start_state(D, B, fit); gaps = F['gaps']
    cov = F['cov'][0]/F['cov'][1]; scr = F['screen'][0]/F['screen'][1]
    for wi, w in enumerate(WINGS):
        nb = C.BEDS[w]; f = F[w]; I = [r for r in init if r['w'] == wi]; nb = max(nb, len(I)); cap = C.BEDS[w]
        occ = np.zeros((S, nb), np.int8)            # 0 empty, 1 in, 2 out on bed-hold
        car = np.zeros((S, nb), bool); lst = car.copy(); ever = car.copy(); neg = car.copy(); door = car.copy()
        ten = np.zeros((S, nb), int); back = np.zeros((S, nb), int); dneg = np.zeros((S, nb), np.int8); adm = np.full((S, nb), -999)
        pend = np.zeros((S, nb, 7), np.int8)        # results still to post: 1 neg, 2 pos, by days ahead
        hperm = er.gamma(f['perm']+.5, 1/f['pdays'], (S, 4)); hh = er.gamma(f['hosp']+.5, 1/f['pdays'].sum(), S)
        pr = er.beta(f['ret']+1, f['nret']+1, S); fill = er.gamma(f['new']+.5, 1/f['free'], S); src = er.dirichlet(f['src']+.5, S)
        for j, r in enumerate(I):
            car[:, j] = fit['cs'][di, r['i']] <= B['T']; ten[:, j] = r['ten']; lst[:, j] = r['listed']; ever[:, j] = r['ever']; neg[:, j] = r['neg']
            if r['out'] < 0: occ[:, j] = 1
            else:
                later = gaps[gaps > r['out']]; p = pr*len(later)/len(gaps); p = p/(p+1-pr)
                go = rng.random(S) < p; occ[go, j] = 2; back[go, j] = (rng.choice(later, S) if len(later) else np.ones(S, int)+r['out'])[go]-r['out']
        for t, d in enumerate(days):
            on = {k: bool(opts.get(k)) and d >= C.START[k] for k in ['team', 'chg', 'door', 'pause', 'rule']}
            cl = both(opts.get('clean'), w) and d >= pd.Timestamp(opts.get('clean_from', C.START['clean'])) and d <= opts.get('clean_to', end)
            U = rng.random((8, S, nb))
            # movement
            tb = np.searchsorted(TB, ten, 'right')-1; hp = np.take_along_axis(hperm, tb, 1)
            inn = occ == 1; perm = inn & (U[0] < 1-np.exp(-hp)); h = inn & ~perm & (U[1] < 1-np.exp(-hh[:, None]))
            ret = h & (U[2] < pr[:, None]); occ[perm | (h & ~ret)] = 0; occ[ret] = 2; back[ret] = rng.choice(gaps, (S, nb))[ret]
            hold = (occ == 2) & ~ret; back[hold] -= 1; rt = hold & (back <= 0); occ[rt] = 1
            car |= rt & (U[3] < q[:, None])
            empt = (occ == 0) & (np.cumsum(occ == 0, 1) + (occ > 0).sum(1, keepdims=True) <= cap)
            fr = fill[:, None]*np.where(on['pause'], 1-src[:, :1], 1.)
            new = empt & (U[4] < 1-np.exp(-fr))
            lbp = np.where(on['pause'], 0, src[:, 0]); o2 = src[:, 1]/(src[:, 1]+src[:, 2])
            u = rng.random((S, nb)); sc = np.where(u < lbp[:, None], 0, np.where((u-lbp[:, None])/(1-lbp[:, None]) < o2[:, None], 1, 2))
            impc = new & (U[5] < np.take_along_axis(pimp, sc, 1))
            car = np.where(new, impc, car); occ[new] = 1; ten = np.where(new, 0, ten+1)
            for x in (lst, ever, neg): x[new] = False
            door = np.where(new, on['door'] & (sc == 0), door); dneg[new] = 0; adm = np.where(new, t, adm); pend[new] = 0
            inn = occ == 1
            # results that post today
            res = pend[:, :, 0]; posr = res == 2; negr = res == 1
            dneg += negr & door; lst |= posr; ever |= posr
            if not on['rule']: lst &= ~negr
            elif d == max(C.START['rule'], days[0]): lst |= ever          # everyone with a past Detected goes back on
            door &= ~(posr | (dneg >= 2)); pend = np.concatenate([pend[:, :, 1:], np.zeros((S, nb, 1), np.int8)], 2)
            # swabs
            sv = d in surveys or w in xd.get(d, ()); sw = np.zeros((S, nb), bool)
            if sv: sw |= inn & (U[6] < cov)
            x2 = door & inn & (t-adm == 7) & ~sw; sw |= x2; a1 = (new | rt) & (rng.random((S, nb)) < scr); sw |= a1
            pos = sw & car & (U[7] < se[:, None]); dl = rng.choice(F['delay'], (S, nb))
            ii = np.where(sw); pend[ii[0], ii[1], dl[ii]-1] = np.where(pos[ii], 2, 1)
            if sv:
                sweep = sw & ~(a1 & (U[6] >= cov)); out['swabs'][:, t, wi] = sweep.sum(1); out['det'][:, t, wi] = (pos & sweep).sum(1)
            out['conv'][:, t, wi] = (pos & ~ever & neg).sum(1); neg |= sw & ~pos; ever_c = pos & ~ever; ever |= pos
            # spread
            signed = (lst | door) & inn
            m = np.where(signed, 1-(et if on['team'] and w == 'Bluff' else e1)[:, None], 1.)
            if as_today is not None and d >= C.START['rule']: m = np.broadcast_to((1-as_today[wi]*e1)[:, None], m.shape)
            L = b[:, wi]*(m*(car & inn)).sum(1)/np.maximum(inn.sum(1), 1)
            if cl and as_today is None: L = L*(1-ec)
            if on['chg']: L = L*(1-opts.get('chg_effect', C.CHG_EFFECT))
            if zero_spread and d >= C.PLAN_FROM: L = L*0
            got = inn & ~car & ~new & (rng.random((S, nb)) < (1-np.exp(-L))[:, None])
            car |= got
            for k, v in dict(carriers=car & inn, census=inn, pickups=got, listed=signed, imports=impc, doordays=door & inn & ~lst, xswab=x2, known=ever & inn).items(): out[k][:, t, wi] = v.sum(1)
    out['days'] = days; return out

def cost(D, o, opts, head=None, S=None):
    """Cost against the $150,000, Nov 2 to Mar 31. Returns parts (arrays over simulated futures)."""
    d = o['days']; win = (d >= C.PLAN_FROM) & (d <= C.PLAN_TO); n = lambda k: (C.PLAN_TO-C.START[k]).days+1
    c = {}; w = {'both': 2, 'Bluff': 1, 'River': 1}
    cen = C.PRICING_CENSUS; xs = opts.get('surveys')
    c['surveys'] = len(C.EXTRA)*(sum(cen.values()) if xs == 'both' else cen[xs])*C.SWAB if xs else 0
    c['team'] = 24*C.AIDE_HR*n('team') if opts.get('team') else 0
    nc = (min(opts.get('clean_to', C.PLAN_TO), C.PLAN_TO)-pd.Timestamp(opts.get('clean_from', C.START['clean']))).days+1
    c['clean'] = w[opts['clean']]*nc*(8*C.EVS_HR+C.EVS_PRODUCT) if opts.get('clean') else 0
    c['chg'] = sum(cen.values())*n('chg')*C.CHG_DAY if opts.get('chg') else 0
    c['xswab'] = o['xswab'][:, win].sum((1, 2))*C.SWAB
    head = C.OCT_HEADCOUNT if head is None else head
    c['precautions'] = np.maximum(o['listed'][:, win].sum(2)-head, 0).sum(1)*C.PREC_DAY
    return c
```

## code/README.txt

[Open the file](output/code/README.txt) · text, 4 KB

```
C. auris transmission model: how to rerun it
============================================

What you need
  Python 3.10 or later with numpy, scipy, pandas, openpyxl. Nothing else. No internet.

To reproduce the October 2026 results
  1. Put these three files in one folder, names as they came:
       ADT_export_MBC_<start>-<end>.csv        (the end date in the name is used as "today")
       Harborline_LIS_Cauris_PCR_MBC.csv
       MBC_Cauris_tracker.xlsx                 (Case log and Precautions log tabs)
  2. In this folder run:
       python run_all.py <input folder> <results folder>
     About 25 minutes on one processor. Add --quick for a rough 2-minute test.
     Add --reuse-fit to skip the fitting step and only rerun the projections.
  3. Open MBC_Cauris_model_workbook.xlsx in the results folder.

To rerun after the January 26 survey
  1. Export the same three files again, starting from October 1, 2025, and put them in a NEW folder.
     Wait until the January 26 results have posted (about four days). The census file name must end in its
     last date, like 20270201.csv. New tracker rows go below the old ones, same columns. Dates must be dates.
     Keep logging every sign up and sign down, including residents put back on the list by the rule change.
  2. In config.py set
       PLAN_LIVE_FROM = D('2026-11-16')
       IN_PLACE = ['team']            (add 'clean' if upgraded cleaning is running)
  3. Run run_all.py as above.
  4. Read "Where carriers came from" in the new workbook, row "Change in spread since the winter plan started".
     1.00 means no change beyond ordinary gowns and gloves. A working team should bring it to about 0.5 to 0.7.
     Expect a wide range: ten weeks is a short time.
  After a rerun, projected pickups and precaution-day costs cover only the days after the new export.
  We tested these steps on a made-up set of files running to February 1, 2027.

The files
  config.py     dates, prices, effect sizes, the October headcount. Change things here.
  data.py       reads and cleans the exports
  model.py      the transmission model and the fitting (Gibbs sampler with Metropolis steps)
  project.py    runs the building forward bed by bed; costs
  facts.py      plain counts for the "What the data say" sheet
  workbook.py   writes the Excel workbook
  run_all.py    runs everything in order
  checks.py     optional stress tests (back-test, recovery of known answers, alternative fits).
                Its October 2026 results are saved in checks.json and shown in the workbook.

The model in brief, for a statistician
  Individual-level, daily, two wings, no mixing between wings. Susceptible -> carrier, no clearance.
  Hazard on wing w, day t:  beta_w * phi^(t >= Jun 8) * [C_off + (1 - e) C_on] / N
  (C_on / C_off = carriers on / off contact precautions, N = residents present; frequency dependent per SEWLIC note 3).
  Importation probability by admission source; separate acquisition probability per hospital trip;
  initial prevalence by wing. Swab sensitivity estimated, specificity fixed at 1.
  Acquisition route and date are latent and updated by exact full-conditional Gibbs draws.
  Priors: log beta ~ N(log 0.03, 1.5), log phi ~ N(0, 0.5), e ~ Beta(18.9, 23.1) (SEWLIC 45%, 30-60%),
  per-trip pickup ~ Beta(1, 9), other proportions uniform.
  Projections draw jointly from the posterior, the SEWLIC effect distributions and the length-of-stay rates.

Keep the exports out of shared folders. They contain resident-level data. Nothing in this folder does, but the
fit.pkl file that run_all.py writes to your results folder holds resident-level model output, so treat it the same way.
```

## code/run\_all.py

[Open the file](output/code/run_all.py) · Python code, 11 KB

```
"""Run this one:   python run_all.py <folder with the exports> <folder for results>  [--quick]
Reads the exports, fits the model, runs every option, writes results.pkl, the CSV tables and (via workbook.py) the workbook."""
import os, sys, pickle, itertools, json
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, pandas as pd
import data, model, project as pj, config as C

def q(v, p=(5, 50, 95)): return [float(x) for x in np.percentile(v, p)]

def merge(ch): return dict(names=ch[0]['names'], draws=np.vstack([c['draws'] for c in ch]), how=np.vstack([c['how'] for c in ch]),
                           cs=np.vstack([c['cs'] for c in ch]), chains=[c['draws'] for c in ch], N=ch[0]['N'])
def fit_all(B, iters, burn, thin, chains, **kw):
    return merge([model.fit(B, iters, burn, thin, seed=s+1, **kw) for s in range(chains)])

def routes(D, B, fit):
    """Where the carriers came from, and what happened before and after June 8."""
    w = np.array([r['w'] for r in B['R']]); et = np.array([r['etype'] for r in B['R']]); tb = B['tb']; out = {}
    for wi, name in enumerate(data.WINGS):
        h, cs = fit['how'][:, w == wi], fit['cs'][:, w == wi]; e = et[w == wi]
        imp = ((h == 0) & (e < 3)).sum(1); lb = ((h == 0) & (e == 0)).sum(1); hosp = (h == 2).sum(1); inh = (h == 1).sum(1)
        out[name] = dict(start=((h == 0) & (e >= 3)).sum(1), lakebluff=lb, other_new=imp-lb, hospital_trip=hosp, inhouse=inh,
                         inhouse_share=inh/np.maximum(inh+imp+hosp, 1), lb_share=lb/np.maximum(inh+imp+hosp, 1),
                         pre=((h == 1) & (cs <= tb)).sum(1), post=((h == 1) & (cs > tb)).sum(1))
    # carrier-days with and without a sign, and daily true prevalence
    T = B['T']; nd = len(fit['cs']); prev = np.zeros((nd, T, 2)); on = np.zeros((nd, 2)); tot = np.zeros((nd, 2)); clr = np.zeros((nd, 2)); sus = np.zeros((nd, 2, 2))
    days = np.arange(T)
    for i, r in enumerate(B['R']):
        c = fit['cs'][:, i][:, None] <= days[None, :]; m = c & r['pres'][None, :]; prev[:, :, r['w']] += m
        fpos = r['sd'][r['sp']].min() if r['sp'].any() else 10**6
        L = days >= 13                      # from the first survey on
        tot[:, r['w']] += m[:, L].sum(1); on[:, r['w']] += (m & r['prec'])[:, L].sum(1)
        s = (~c) & r['pres'][None, :]; sus[:, r['w'], 0] += s[:, :tb].sum(1); sus[:, r['w'], 1] += s[:, tb:].sum(1)
        was = np.zeros(T, bool)
        if r['prec'].any(): was[np.argmax(r['prec']):] = True
        clr[:, r['w']] += (m & was & ~r['prec'])[:, L].sum(1)
    return out, dict(prev=prev, N=fit['N'], listed=on/tot, dropped=clr/tot, sus=sus)

SINGLE = {'Nothing new': {}, '1. Every-other-week surveys, both wings': dict(surveys='both'), '1. Every-other-week surveys, Bluff': dict(surveys='Bluff'),
          '1. Every-other-week surveys, River': dict(surveys='River'), '2. Dedicated carrier team, Bluff': dict(team=1),
          '3. Upgraded cleaning, Bluff': dict(clean='Bluff'), '3. Upgraded cleaning, River': dict(clean='River'), '3. Upgraded cleaning, both wings': dict(clean='both'),
          '4. CHG bathing (no proven C. auris effect)': dict(chg=1), '5. Precautions from the door': dict(door=1), '6. Pause Lakebluff referrals': dict(pause=1),
          'Rule change: once Detected, stays on precautions': dict(rule=1)}
PLAN = dict(team=1, rule=1); PLAN_NAME = 'PLAN: dedicated team on Bluff + rule change'

def combo_name(o):
    if not o: return 'Nothing new'
    n = []
    if o.get('team'): n.append('Team')
    if o.get('rule'): n.append('Rule change')
    if o.get('clean'): n.append('Cleaning '+o['clean'])
    if o.get('surveys'): n.append('Surveys '+o['surveys'])
    if o.get('door'): n.append('Door')
    return ' + '.join(n)

def score(D, B, fit, F, o, S, **kw):
    r = pj.run(D, B, fit, F, o, S=S, **kw); d = r['days']; ix = lambda x: d.get_loc(pd.Timestamp(x)); win = d >= C.PLAN_FROM
    pc = lambda x: 100*r['det'][:, ix(x)].sum(1)/np.maximum(r['swabs'][:, ix(x)].sum(1), 1)
    c = pj.cost(D, r, o); tot = sum(c.values())+np.zeros(S); p = pc('2027-03-30')
    res = dict(opts=o, mar=q(p), mar_mean=p.mean(), p10=float((p < 10).mean()), truepct=q(100*r['carriers'][:, ix('2027-03-30')].sum(1)/r['census'][:, ix('2027-03-30')].sum(1)),
               carB=q(r['carriers'][:, ix('2027-03-30'), 0]), carR=q(r['carriers'][:, ix('2027-03-30'), 1]), carB_mean=r['carriers'][:, ix('2027-03-30'), 0].mean(),
               pickB=q(r['pickups'][:, win, 0].sum(1)), pickR=q(r['pickups'][:, win, 1].sum(1)), pickB_mean=r['pickups'][:, win, 0].sum(1).mean(), pickR_mean=r['pickups'][:, win, 1].sum(1).mean(),
               imp_mean=r['imports'][:, win].sum((1, 2)).mean(), listed_mean=r['listed'][:, win].sum(2).mean(), listed=q(r['listed'][:, win].sum(2).mean(1)),
               cost={k: float(np.mean(v)) for k, v in c.items()}, total=q(tot), total_mean=float(tot.mean()), over=float((tot > C.BUDGET).mean()), census=r['census'][:, win].mean((0, 1)).tolist())
    res['sims'] = dict(p=p, pickB=r['pickups'][:, win, 0].sum(1), pickR=r['pickups'][:, win, 1].sum(1))
    return res, r

def weekly(r):
    d = r['days']; T = []
    for j in range(6, len(d), 7):
        row = dict(week_ending=d[j])
        wk = slice(j-6, j+1)
        for wi, w in enumerate(data.WINGS):
            row[f'{w} carriers'] = q(r['carriers'][:, j, wi]); row[f'{w} % carriers'] = q(100*r['carriers'][:, j, wi]/np.maximum(r['census'][:, j, wi], 1))
            row[f'{w} pickups'] = [float(r['pickups'][:, wk, wi].sum(1).mean())]+q(r['pickups'][:, wk, wi].sum(1))[::2]
        row['Building % carriers'] = q(100*r['carriers'][:, j].sum(1)/r['census'][:, j].sum(1)); row['On precautions'] = q(r['listed'][:, j].sum(1))
        T.append(row)
    S = []
    for x in C.MONTHLY+C.EXTRA:
        if x in d and r['swabs'][:, d.get_loc(x)].sum() > 0:
            i = d.get_loc(x); S.append(dict(date=x, pct=q(100*r['det'][:, i].sum(1)/np.maximum(r['swabs'][:, i].sum(1), 1)), bluff=q(r['det'][:, i, 0]), river=q(r['det'][:, i, 1])))
    return T, sorted(S, key=lambda s: s['date'])

if __name__ == '__main__':
    inp, outd = sys.argv[1], sys.argv[2]; quick = '--quick' in sys.argv; os.makedirs(outd, exist_ok=True)
    S = 1000 if quick else 4000; D = data.load(inp); B = data.build(D); R = dict(last=D['last'], quick=quick)
    live = C.PLAN_LIVE_FROM is not None and D['last'] > C.PLAN_LIVE_FROM
    kw = dict(plan_day=(C.PLAN_LIVE_FROM-D['start']).days) if live else {}
    ck = os.path.join(outd, 'fit.pkl')
    if '--reuse-fit' in sys.argv and os.path.exists(ck): fit = pickle.load(open(ck, 'rb'))
    else:
        fit = fit_all(B, *((900, 300, 2, 2) if quick else (5000, 1000, 4, 4)), **kw); pickle.dump(fit, open(ck, 'wb'))
    R['params'] = {n: dict(mean=float(v.mean()), q=q(v, (2.5, 50, 97.5))) for n, v in zip(fit['names'], fit['draws'].T)}
    R['rhat'] = dict(zip(fit['names'], model.rhat(fit['chains']).round(3).tolist())); R['ess'] = dict(zip(fit['names'], model.ess(fit['chains']).round(0).tolist()))
    R['rr_draws'] = fit['draws'][:, 2]; R['routes'], R['hist'] = routes(D, B, fit)
    F = pj.flows(D); R['flows'] = F
    surv = D['l'][D['l'].reason == 'UNIT SURVEY'].merge(D['a'].drop_duplicates('rid')[['rid', 'wing']], on='rid')
    R['surveys'] = surv.groupby(['d', 'wing']).pos.agg(['size', 'sum']).unstack()
    print({k: [round(x, 3) for x in v['q']] for k, v in R['params'].items()}, '\nworst Rhat', max(v for k, v in R['rhat'].items() if R['params'][k]['q'][0] != R['params'][k]['q'][2]), flush=True)
    R['score'] = {}; R['weekly'] = {}
    for n, o in list(SINGLE.items())+[(PLAN_NAME, PLAN)]:
        R['score'][n], r = score(D, B, fit, F, o, S); R['weekly'][n] = weekly(r)
        if n == 'Nothing new': base = r
        if o == PLAN: plan = r
        s = R['score'][n]; print(f"{n:52s} Mar30 {s['mar'][1]:.0f}% ({s['mar'][0]:.0f}-{s['mar'][2]:.0f})  P<10 {s['p10']:.3f}  Bluff pickups {s['pickB_mean']:.1f}  River {s['pickR_mean']:.1f}  ${s['total_mean']:,.0f}", flush=True)
    # what would the January survey look like if the plan were on paper only (every carrier spreading as today)?
    w = base['days'] >= C.PLAN_FROM; inn = base['carriers'][:, w].sum(1)
    share = [(np.minimum(base['listed'], base['carriers'])[:, w, i].sum(1)/np.maximum(base['carriers'][:, w, i].sum(1), 1)).mean() for i in (0, 1)]
    R['share_listed_now'] = share
    R['score']['Plan on paper only'], fail = score(D, B, fit, F, PLAN, S, as_today=share, seed=8); R['weekly']['Plan on paper only'] = weekly(fail)
    R['score']['Bound: all spread stops Nov 2'], z = score(D, B, fit, F, dict(rule=1), S, zero_spread=True); R['weekly']['Bound: all spread stops Nov 2'] = weekly(z)
    R['score']['Bound: all spread stops and Lakebluff paused'], _ = score(D, B, fit, F, dict(rule=1, pause=1), S, zero_spread=True)
    jan = {}
    for n, r in dict(plan=plan, fail=fail, nothing=base).items():
        d = r['days']; j = d.get_loc(pd.Timestamp('2027-01-26')) if pd.Timestamp('2027-01-26') in d else None
        if j is None: continue
        sel = (d >= '2026-11-30') & (d <= '2027-01-26')
        jan[n] = dict(pct=100*r['det'][:, j].sum(1)/r['swabs'][:, j].sum(1), detB=r['det'][:, j, 0], swB=r['swabs'][:, j, 0], detR=r['det'][:, j, 1],
                      convB=r['conv'][:, sel, 0].sum(1), convJan=r['conv'][:, j, 0], listed=r['listed'][:, j].sum(1), listedB=r['listed'][:, j, 0])
    R['jan'] = jan
    R['combos'] = []
    if not live and not quick:
        for t, ru, cl, su, do in itertools.product([0, 1], [0, 1], [None, 'Bluff', 'River', 'both'], [None, 'Bluff', 'River', 'both'], [0, 1]):
            o = {k: v for k, v in dict(team=t, rule=ru, clean=cl, surveys=su, door=do).items() if v}; s, _ = score(D, B, fit, F, o, 2000); s.pop('sims'); s['name'] = combo_name(o); R['combos'].append(s)
        print('combos done', flush=True)
        R['sens'] = {}
        alt = {'SEWLIC middle values, as fitted': {}, 'Team works at the low end (60%)': dict(team=.60), 'Team works at the high end (85%)': dict(team=.85),
               'Gowns and gloves at the low end (30%)': dict(precautions=.30), 'Gowns and gloves at the high end (60%)': dict(precautions=.60),
               'Cleaning at the low end (5%)': dict(clean=.05), 'Cleaning at the high end (35%)': dict(clean=.35)}
        for n, fx in alt.items():
            R['sens'][n] = {}
            for k, o in {'Nothing new': {}, 'Plan': PLAN, 'Next best without the team': dict(rule=1, clean='both', surveys='both'), 'Team + Bluff cleaning, no rule change': dict(team=1, clean='Bluff')}.items():
                s, _ = score(D, B, fit, F, dict(o, fix=fx), 2000); s.pop('sims'); R['sens'][n][k] = s
        R['chg44'], _ = score(D, B, fit, F, dict(chg=1, chg_effect=.44), S); R['plan_chg44'], _ = score(D, B, fit, F, dict(PLAN, chg=1, chg_effect=.44), S)
        R['extras'] = {}
        for n, o in {'Plan + Bluff cleaning, Feb 1 to Mar 31': dict(PLAN, clean='Bluff', clean_from='2027-02-01'), 'Plan + Bluff cleaning, Nov 2 to Dec 31': dict(PLAN, clean='Bluff', clean_to=pd.Timestamp('2026-12-31'))}.items():
            R['extras'][n], _ = score(D, B, fit, F, o, S)
    for k in R['score'].values(): k.pop('sims', None)
    pickle.dump(R, open(os.path.join(outd, 'results.pkl'), 'wb'))
    import workbook; workbook.build(R, D, B, os.path.join(outd, 'MBC_Cauris_model_workbook.xlsx'))
```

## code/workbook.py

[Open the file](output/code/workbook.py) · Python code, 33 KB

```
"""Writes the Excel workbook from results.pkl. The Costs sheet uses live formulas; model results are values."""
import pandas as pd, numpy as np, json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.chart import LineChart, Reference
import config as C
from facts import facts
H = PatternFill('solid', fgColor='1F3B57'); INP = Font(name='Calibri', size=11, color='0000FF'); LIGHT = PatternFill('solid', fgColor='E8EEF4'); PICK = PatternFill('solid', fgColor='FFF2CC')
thin = Side(style='thin', color='BFC7D0'); WR = Alignment(wrap_text=True, vertical='top', horizontal='left')

def sheet(wb, name, title, sub=None, widths=()):
    ws = wb.create_sheet(name); ws['A1'] = title; ws['A1'].font = Font(name='Calibri', size=14, bold=True, color='1F3B57')
    if sub: ws['A2'] = sub; ws['A2'].font = Font(name='Calibri', italic=True, color='555555')
    for i, w in enumerate(widths): ws.column_dimensions[L(i+1)].width = w
    ws.sheet_view.showGridLines = False; ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; return ws
def head(ws, r, cols, c0=1):
    for j, c in enumerate(cols):
        x = ws.cell(r, c0+j, c); x.font = Font(name='Calibri', bold=True, color='FFFFFF'); x.fill = H; x.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if j == 0 and c0 == 1 else 'center')
def row(ws, r, vals, fmt=None, font=None, fill=None, c0=1, left=()):
    for j, v in enumerate(vals):
        x = ws.cell(r, c0+j, v); x.border = Border(bottom=thin)
        x.alignment = WR if j == 0 or j in left or j in getattr(ws, 'leftcols', ()) or (isinstance(v, str) and len(v) > 34 and not v.startswith('=')) else Alignment(horizontal='center', vertical='top', wrap_text=True)
        x.font = Font(name='Calibri', size=11)
        if fmt and j < len(fmt) and fmt[j]: x.number_format = fmt[j]
        if font: x.font = font
        if fill: x.fill = fill
def rng(v, d=0): return f'{v[0]:.{d}f} to {v[-1]:.{d}f}'

def build(R, D, B, path, notes=None):
    from run_all import PLAN_NAME, PLAN, SINGLE
    P, S = R['params'], R['score']; wb = Workbook(); wb.remove(wb.active); last = R['last']
    here = os.path.dirname(os.path.abspath(__file__)); nf = os.path.join(here, 'checks.json'); X = json.load(open(nf)) if os.path.exists(nf) else {}
    # ---------------------------------------------------------------- Read me
    ws = sheet(wb, 'Read me', 'C. auris winter plan model: workbook', f'Menomonee Bluffs Care & Ventilator Center. Data through {last:%B %d, %Y}. Projections run to March 31, 2027.', (30, 110)); r = 4
    head(ws, r, ['Sheet', 'What is on it']); r += 1
    for a, b in [('Options compared', 'Each option alone, the plan, and two bounding cases: what each does by March 30 and what it costs.'),
                 ('Costs', 'How each option is priced. Formulas are live. Blue cells are inputs; change one and the totals move.'),
                 ('Weekly projections', 'Week by week for every option: middle value and 90% range. Use the filter in column A.'),
                 ('Survey-day projections', 'What each scheduled survey should show (% Detected), by option.'),
                 ('January 26 check', 'What to expect on January 26, the count to use, and how far it can be trusted.'),
                 ('Model inputs', 'Every number in the model, its range, and where it came from.'),
                 ('What the data say', 'Counts taken straight from the exports: surveys, case log, repeat positives, Lakebluff.'),
                 ('Where carriers came from', 'In-house spread against people arriving with it, by wing, and the June bundle estimate.'),
                 ('All mixes', 'Every combination of the options with cost and effect, best first.'), ('Sensitivity', 'What changes if the assumptions are wrong.'),
                 ('Model checks', 'How we know the model is behaving: fit, back-test, recovery of known answers.')]:
        if a in ('All mixes', 'Sensitivity') and not R['combos']: continue
        row(ws, r, [a, b]); r += 1
    r += 1; head(ws, r, ['Terms', '']); r += 1
    for a, b in [('Carrier', 'A resident who has C. auris on the skin, whether or not a swab has caught it.'), ('Pickup', 'A resident who did not have it catching it inside the building. This is what the options reduce.'),
                 ('% Detected', 'Residents with a Detected swab divided by residents swabbed that day. This is the number corporate uses. It runs below the true share of carriers because one swab misses about 1 carrier in 5.'),
                 ('90% range', 'The model was run 4,000 times with different plausible inputs and different luck. 90% of runs fell in this range.' if not R['quick'] else '90% of model runs fell in this range.')]:
        row(ws, r, [a, b]); r += 1
    r += 1; head(ws, r, ['Calls made', '']); r += 1
    for a, b in [('Carriage does not clear', 'Residents who have tested Detected are treated as carriers for as long as they are in the building. See What the data say.'),
                 ('CHG bathing set to zero effect', "The 44% is for MRSA and VRE in adult ICUs. Nothing supplied measures C. auris on residents. The vendor's 44% was run separately as a what-if (Options compared)."),
                 ('October headcount on precautions', f'{C.OCT_HEADCOUNT} residents, the count with a sign up in the building on October 11. It is the lowest reading of the month, so it gives the highest cost. The October 1 to 11 average is 17.5; using it would lower the plan by about $6,500.'),
                 ('Rule change', 'Not on the options sheet. Added because it raises the value of the dedicated team and costs only precaution days. Priced at $21.50 a day for every resident above the October headcount, counted day by day.'),
                 ('Rule change start', 'November 2, same as the other options. It could start sooner; those days fall before the budget window.'),
                 ('Lakebluff pause', 'Open beds keep filling from the other hospitals at the pace they do now, so census falls somewhat.'),
                 ('Team and door precautions', 'On Bluff, residents on door precautions are assumed to be looked after by the dedicated team when both are running.'),
                 ('Wings are separate', 'No spread between wings (separate staff and carts, no transfers).'),
                 ('Budget census', 'Surveys and CHG are priced at 63 residents, as on the options sheet.')]:
        row(ws, r, [a, b]); r += 1
    # ---------------------------------------------------------------- Options compared
    ws = sheet(wb, 'Options compared', 'What each option does', 'Nov 2, 2026 to Mar 31, 2027. Middle value and 90% range from the model.', (50, 13, 15, 13, 15, 13, 15, 13, 15, 15, 14, 14)); r = 4
    head(ws, r, ['Option', 'Mar 30 survey, % Detected', '90% range', 'Chance of under 10%', 'True carriers on Bluff, Mar 30', '90% range', 'New pickups on Bluff (average)', '90% range', 'Bluff pickups prevented', 'New pickups on River (average)', 'Average on precautions', 'Average cost']); ws.row_dimensions[r].height = 62; r += 1
    b0 = S['Nothing new']['pickB_mean']
    names = list(SINGLE)+[PLAN_NAME]
    for n in names+[k for k in S if k not in names]:
        s = S[n]; bound = n.startswith('Bound') or n.startswith('Plan on paper')
        row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), None if bound else s['total_mean']],
            [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0'], fill=PICK if n == PLAN_NAME else None); r += 1
    for n, k in [('What if the vendor were right: CHG at 44%', 'chg44'), ('What if: the plan plus CHG at 44%', 'plan_chg44')]:
        if k in R:
            s = R[k]; row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), s['total_mean']],
                          [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0']); r += 1
    for n, s in R.get('extras', {}).items():
        row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), s['total_mean']],
            [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0']); r += 1
    r += 1
    for t in ['Average cost is what would count against the $150,000. It includes precaution days above the October headcount, which move with every option, even with nothing new. See Costs.',
              'The Lakebluff pause also loses an estimated $265,000 in margin, which is not in the cost column.',
              'Plan on paper only: the list and the swabs happen, but every carrier spreads it as much as today. It is what "not working" looks like.',
              'Bounds: not real options. They show how far the March number could fall if no resident caught it in the building after November 2.',
              'Differences of 0.2 pickups or less between rows are within simulation noise.']: ws.cell(r, 1, t).font = Font(name='Calibri', italic=True, color='555555'); r += 1
    ws.freeze_panes = 'B5'
    # ---------------------------------------------------------------- Costs (live)
    ws = sheet(wb, 'Costs', 'What each option costs, November 2, 2026 to March 31, 2027', 'Blue = input from the options workbook, the calendar or the model. Black = formula.', (54, 16, 16, 16, 16, 58))
    ws.leftcols = (5,); r = 4; head(ws, r, ['Unit prices and dates', 'Value', '', '', '', 'Source']); I = {}
    for k, lab, v, src, f in [('pcr', 'PCR, per swab', 58, 'Unit costs tab', '$0.00'), ('nur', 'Nurse time, per swab', 9, 'Unit costs tab', '$0.00'), ('aide', 'Agency aide, per hour', C.AIDE_HR, 'Unit costs tab', '$0.00'),
                              ('evs', 'Environmental Services tech, per hour', C.EVS_HR, 'Unit costs tab', '$0.00'), ('prod', 'Peroxide product, per wing per day', C.EVS_PRODUCT, 'Unit costs tab', '$0.00'), ('chg', 'CHG cloths, per resident per day', C.CHG_DAY, 'Unit costs tab and Calloway quote', '$0.00'),
                              ('prec', 'Contact precautions, per resident per day', C.PREC_DAY, 'Unit costs tab', '$0.00'), ('cb', 'Census for pricing, Bluff', 32, 'Unit costs tab', '0'), ('cr', 'Census for pricing, River', 31, 'Unit costs tab', '0'),
                              ('d0', 'Budget window starts', C.PLAN_FROM, 'Options tab', 'mmm d, yyyy'), ('dt', 'Team can start', C.START['team'], 'Options tab', 'mmm d, yyyy'), ('d1', 'Budget window ends', C.PLAN_TO, 'Options tab', 'mmm d, yyyy'),
                              ('nx', 'Extra survey dates under option 1', len(C.EXTRA), 'Calendar tab', '0'), ('bud', 'Ceiling', C.BUDGET, 'R. Ellis, Oct 12 email', '$#,##0'), ('head', 'October headcount on precautions', C.OCT_HEADCOUNT, 'Precautions log, signs up in the building on Oct 11. The model uses this to count extra days; changing it here does not recount them.', '0')]:
        r += 1; row(ws, r, [lab, v, None, None, None, src], [None, f]); ws.cell(r, 2).font = INP; I[k] = f'$B${r}'
    r += 2; head(ws, r, ['Fixed cost of each option', 'Quantity', 'Unit', 'Unit price', 'Cost', 'How it is worked out']); Cc = {}
    sw = f"({I['pcr']}+{I['nur']})"; dt = f"({I['d1']}-{I['dt']}+1)"; dd = f"({I['d1']}-{I['d0']}+1)"; cl = f"(8*{I['evs']}+{I['prod']})"
    for k, lab, qn, u, p, how in [('surveys|Bluff', '1. Extra surveys, Bluff', f"={I['nx']}*{I['cb']}", 'swabs', '='+sw, '5 dates x 32 residents'), ('surveys|River', '1. Extra surveys, River', f"={I['nx']}*{I['cr']}", 'swabs', '='+sw, '5 dates x 31 residents'),
                                  ('surveys|both', '1. Extra surveys, both wings', f"={I['nx']}*({I['cb']}+{I['cr']})", 'swabs', '='+sw, '5 dates x 63 residents'), ('team', '2. Dedicated carrier team, Bluff', f"=24*{dt}", 'hours', f"={I['aide']}", 'One aide around the clock, Nov 16 to Mar 31 (136 days)'),
                                  ('clean|Bluff', '3. Upgraded cleaning, Bluff', '='+dd, 'days', '='+cl, '8 hours plus product, 150 days'), ('clean|River', '3. Upgraded cleaning, River', '='+dd, 'days', '='+cl, 'Same'), ('clean|both', '3. Upgraded cleaning, both wings', f"=2*{dd}", 'wing-days', '='+cl, 'Two wings'),
                                  ('chg', '4. CHG bathing, whole building', f"={dd}*({I['cb']}+{I['cr']})", 'resident-days', f"={I['chg']}", '150 days x 63 residents'),
                                  ('door', '5. Door precautions: extra swab', round(S['5. Precautions from the door']['cost']['xswab']/C.SWAB, 1), 'swabs', '='+sw, 'Average Lakebluff admissions still in house at day 7, from the model. Precaution days are in the next table.'),
                                  ('pause', '6. Pause Lakebluff', 0, '', 0, 'Nothing from the $150,000. Lost margin $265,000 (R. Ellis), shown to corporate.')]:
        r += 1; row(ws, r, [lab, qn, u, p, f'=B{r}*D{r}', how], [None, '#,##0', None, '$#,##0.00', '$#,##0']); Cc[k] = f'$E${r}'
        if not str(qn).startswith('='): ws.cell(r, 2).font = INP
    r += 2; head(ws, r, ['Total against the $150,000', 'Extra precaution days (model average)', 'Precaution cost', 'Fixed cost', 'Average total', '90% range of the total, and room left']); ws.row_dimensions[r].height = 48
    def fixed(o):
        t = []
        for k in ('team', 'chg', 'door'):
            if o.get(k): t.append(Cc[k])
        for k in ('surveys', 'clean'):
            if o.get(k): t.append(Cc[f'{k}|{o[k]}'])
        return '='+('+'.join(t) if t else '0')
    for n in names:
        s = S[n]; r += 1; over = s['over']
        row(ws, r, [n, round(s['cost']['precautions']/C.PREC_DAY), f"=B{r}*{I['prec']}", fixed(s['opts']), f'=C{r}+D{r}', f"${s['total'][0]:,.0f} to ${s['total'][2]:,.0f}. Chance of passing $150,000: {'under 1%' if over < .01 else f'{over:.0%}'}"], [None, '#,##0', '$#,##0', '$#,##0', '$#,##0'], fill=PICK if n == PLAN_NAME else None); ws.cell(r, 2).font = INP
        if n == PLAN_NAME: pr = r
    r += 1; row(ws, r, ['Left from the ceiling under the plan, on average', None, None, None, f"={I['bud']}-E{pr}", 'Hold this back for precaution days, which vary with how many carriers are in the building.'], [None, None, None, None, '$#,##0'], font=Font(name='Calibri', bold=True))
    r += 2; ws.cell(r, 1, 'Option 1 to 5 rows use the model\'s average number of residents on precautions under that option. Days are counted one by one: any day above the October headcount is charged, days below it earn nothing back.').font = Font(name='Calibri', italic=True, color='555555')
    # ---------------------------------------------------------------- Weekly
    ws = sheet(wb, 'Weekly projections', 'Week-by-week projections', 'Low and high are the 5th and 95th percentiles. Pickups and the count on precautions are for the week; carriers are as of the week-ending date. The last full week ends March 28; the March 30 survey is on the next sheet.', (48, 13)+(10,)*20); r = 5
    grp = ['Bluff carriers', 'Bluff % carriers', 'River carriers', 'River % carriers', 'Building % carriers', 'Bluff pickups', 'River pickups', 'On precautions']
    lab = ['Bluff carriers', 'Bluff, true % carriers', 'River carriers', 'River, true % carriers', 'Building, true % carriers', 'Bluff new pickups in week', 'River new pickups in week', 'Residents on precautions']
    head(ws, 4, ['', '']); head(ws, 5, ['Option', 'Week ending'])
    for g, lb in enumerate(lab):
        c = 3+3*g; head(ws, 4, [lb, '', ''], c); ws.merge_cells(start_row=4, start_column=c, end_row=4, end_column=c+2); head(ws, 5, ['Average' if 'pickups' in lb else 'Middle', 'Low', 'High'], c)
        for q_ in range(3): ws.column_dimensions[L(c+q_)].width = 9.5
    ws.row_dimensions[4].height = 34
    order = ['Nothing new', PLAN_NAME]+[n for n in R['weekly'] if n not in ('Nothing new', PLAN_NAME)]
    for n in order:
        for w in R['weekly'][n][0]:
            r += 1; vals = [n, w['week_ending']]; fm = [None, 'mmm d, yyyy']
            for k in grp:
                v = w[k]; v = [v[0], v[1], v[2]] if 'pickups' in k else [v[1], v[0], v[2]]
                if '%' in k: v = [x/100 for x in v]
                vals += v; fm += ['0%']*3 if '%' in k else (['0.0', '0', '0'] if 'pickups' in k else ['0']*3)
            for j, v in enumerate(vals):
                x = ws.cell(r, j+1, v); x.number_format = fm[j] or 'General'; x.font = Font(name='Calibri', size=11); x.alignment = Alignment(horizontal='left' if j == 0 else 'center')
    ws.auto_filter.ref = f'A5:{L(2+3*len(grp))}{r}'; ws.freeze_panes = 'C6'
    # ---------------------------------------------------------------- Survey days
    ws = sheet(wb, 'Survey-day projections', 'What each scheduled survey should show', '% Detected across the building: middle and 90% range. Counts for Bluff and River are residents Detected.', (48, 14, 11, 11, 11, 13, 15, 13, 15)); r = 4
    head(ws, r, ['Option', 'Survey date', '% Detected', 'Low', 'High', 'Bluff Detected', '90% range', 'River Detected', '90% range'])
    for n in order:
        for s in R['weekly'][n][1]:
            r += 1; row(ws, r, [n, s['date'], s['pct'][1]/100, s['pct'][0]/100, s['pct'][2]/100, s['bluff'][1], rng(s['bluff']), s['river'][1], rng(s['river'])], [None, 'mmm d, yyyy', '0%', '0%', '0%', '0', None, '0'])
    ws.auto_filter.ref = f'A4:I{r}'; ws.freeze_panes = 'A5'; ws.cell(r+2, 1, 'On extra-survey dates only the wings swabbed under that option are counted, so a Bluff-only date reads higher than a whole-building date.').font = Font(name='Calibri', italic=True, color='555555')
    # ---------------------------------------------------------------- January check
    if R['jan']:
        J = R['jan']; ws = sheet(wb, 'January 26 check', 'Reading the January 26 survey', 'Plan working = spread falls as SEWLIC expects. Not working = the list and the swabs happen but each carrier spreads it as much as today.', (64, 20, 20, 20)); r = 4
        head(ws, r, ['What you would see', 'Plan working', 'Plan not working', 'Nothing new']); rr = lambda v: f'{np.median(v):.0f} ({np.percentile(v, 5):.0f} to {np.percentile(v, 95):.0f})'
        for lb, f in [('% Detected, whole building, Jan 26', 'pct'), ('Bluff residents Detected, Jan 26', 'detB'), ('River residents Detected, Jan 26', 'detR'), ('Residents on precautions, whole building, Jan 26', 'listed'), ('First-time positives on Bluff, Nov 30 to Jan 26 (see below)', 'convB'), ('First-time positives on Bluff, Jan 26 survey alone', 'convJan')]:
            r += 1; row(ws, r, [lb]+[rr(J[k][f]) for k in ('plan', 'fail', 'nothing')])
        r += 2; ws.cell(r, 1, 'The count to use: first-time positives on Bluff').font = Font(name='Calibri', bold=True, size=12)
        for t in ['Count Bluff residents who test Detected for the first time ever and had at least one Not Detected swab here before that. Add up everything collected November 30 through January 26: the December 1, December 29 and January 26 surveys plus admission screens.',
                  'Leave out anyone who was ever Detected before, and anyone Detected on their very first swab with us (they likely came in with it).']: r += 1; ws.cell(r, 1, t).alignment = WR; ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4); ws.row_dimensions[r].height = 32
        r += 2; head(ws, r, ['First-time positives on Bluff, Nov 30 to Jan 26', 'Chance if the plan is working', 'Chance if it is not', 'How many times more likely if working'])
        a, b = J['plan']['convB'], J['fail']['convB']
        for k in range(0, 13):

… (the rest is in the original file)
```

## MBC\_Cauris\_model\_workbook.xlsx

[Open the file](output/MBC_Cauris_model_workbook.xlsx) · Excel workbook, 95 KB

**Sheet: Read me**

| C. auris winter plan model: workbook |   |
|---|---|
| Menomonee Bluffs Care &amp; Ventilator Center. Data through October 11, 2026. Projections run to March 31, 2027. |   |
| Sheet | What is on it |
| Options compared | Each option alone, the plan, and two bounding cases: what each does by March 30 and what it costs. |
| Costs | How each option is priced. Formulas are live. Blue cells are inputs; change one and the totals move. |
| Weekly projections | Week by week for every option: middle value and 90% range. Use the filter in column A. |
| Survey-day projections | What each scheduled survey should show (% Detected), by option. |
| January 26 check | What to expect on January 26, the count to use, and how far it can be trusted. |
| Model inputs | Every number in the model, its range, and where it came from. |
| What the data say | Counts taken straight from the exports: surveys, case log, repeat positives, Lakebluff. |
| Where carriers came from | In-house spread against people arriving with it, by wing, and the June bundle estimate. |
| All mixes | Every combination of the options with cost and effect, best first. |
| Sensitivity | What changes if the assumptions are wrong. |
| Model checks | How we know the model is behaving: fit, back-test, recovery of known answers. |
| Terms |   |
| Carrier | A resident who has C. auris on the skin, whether or not a swab has caught it. |
| Pickup | A resident who did not have it catching it inside the building. This is what the options reduce. |
| % Detected | Residents with a Detected swab divided by residents swabbed that day. This is the number corporate uses. It runs below the true share of carriers because one swab misses about 1 carrier in 5. |
| 90% range | The model was run 4,000 times with different plausible inputs and different luck. 90% of runs fell in this range. |
| Calls made |   |
| Carriage does not clear | Residents who have tested Detected are treated as carriers for as long as they are in the building. See What the data say. |
| CHG bathing set to zero effect | The 44% is for MRSA and VRE in adult ICUs. Nothing supplied measures C. auris on residents. The vendor's 44% was run separately as a what-if (Options compared). |
| October headcount on precautions | 15 residents, the count with a sign up in the building on October 11. It is the lowest reading of the month, so it gives the highest cost. The October 1 to 11 average is 17.5; using it would lower the plan by about \$6,500. |
| Rule change | Not on the options sheet. Added because it raises the value of the dedicated team and costs only precaution days. Priced at \$21.50 a day for every resident above the October headcount, counted day by day. |
| Rule change start | November 2, same as the other options. It could start sooner; those days fall before the budget window. |
| Lakebluff pause | Open beds keep filling from the other hospitals at the pace they do now, so census falls somewhat. |
| Team and door precautions | On Bluff, residents on door precautions are assumed to be looked after by the dedicated team when both are running. |
| Wings are separate | No spread between wings (separate staff and carts, no transfers). |
| Budget census | Surveys and CHG are priced at 63 residents, as on the options sheet. |

**Sheet: Options compared**

| What each option does |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nov 2, 2026 to Mar 31, 2027. Middle value and 90% range from the model. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Mar 30 survey, % Detected | 90% range | Chance of under 10% | True carriers on Bluff, Mar 30 | 90% range | New pickups on Bluff (average) | 90% range | Bluff pickups prevented | New pickups on River (average) | Average on precautions | Average cost |
| Nothing new | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.8 | 5 to 19 | 0 | 3.7 | 16.6 | 7438.24 |
| 1. Every-other-week surveys, both wings | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.7 | 5 to 19 | 0.1 | 3.6 | 17.1 | 29624.2 |
| 1. Every-other-week surveys, Bluff | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.7 | 5 to 19 | 0.1 | 3.7 | 17 | 19012.6 |
| 1. Every-other-week surveys, River | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.8 | 5 to 19 | 0 | 3.6 | 16.7 | 18035.4 |
| 2. Dedicated carrier team, Bluff | 0.2742 | 17 to 39% | 0.0015 | 18 | 12 to 24 | 8.7 | 3 to 15 | 3.2 | 3.7 | 16.1 | 115612 |
| 3. Upgraded cleaning, Bluff | 0.2833 | 18 to 40% | 0.0013 | 19 | 13 to 25 | 9.8 | 4 to 16 | 2 | 3.7 | 16.2 | 41673.5 |
| 3. Upgraded cleaning, River | 0.2963 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.8 | 5 to 19 | 0 | 2.8 | 16.5 | 42359.2 |
| 3. Upgraded cleaning, both wings | 0.2807 | 18 to 39% | 0.0013 | 19 | 13 to 25 | 9.8 | 4 to 16 | 2 | 2.8 | 16.1 | 76607 |
| 4. CHG bathing (no proven C. auris effect) | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.8 | 5 to 19 | 0 | 3.7 | 16.6 | 46183.2 |
| 5. Precautions from the door | 0.2982 | 19 to 41% | 0.0005 | 20 | 14 to 26 | 11.8 | 5 to 19 | 0.1 | 3.6 | 18.1 | 12227.7 |
| 6. Pause Lakebluff referrals | 0.2745 | 17 to 39% | 0.0022 | 18 | 11 to 24 | 11.1 | 5 to 18 | 0.7 | 3.3 | 15.4 | 5140.33 |
| Rule change: once Detected, stays on precautions | 0.2885 | 18 to 40% | 0.0008 | 19 | 13 to 25 | 10.6 | 5 to 17 | 1.2 | 3.4 | 20.2 | 17110.2 |
| PLAN: dedicated team on Bluff + rule change | 0.2545 | 16 to 37% | 0.0032 | 17 | 11 to 23 | 6.2 | 1 to 12 | 5.6 | 3.4 | 19.4 | 124065 |
| Plan on paper only | 0.2963 | 19 to 42% | 0.001 | 20 | 14 to 26 | 11.9 | 6 to 19 | -0.1 | 3.6 | 20.5 |   |
| Bound: all spread stops Nov 2 | 0.2 | 12 to 29% | 0.0205 | 13 | 8 to 18 | 0 | 0 to 0 | 11.8 | 0 | 17.7 |   |
| Bound: all spread stops and Lakebluff paused | 0.1765 | 10 to 26% | 0.058 | 11 | 7 to 16 | 0 | 0 to 0 | 11.8 | 0 | 16.5 |   |
| What if the vendor were right: CHG at 44% | 0.2586 | 16 to 36% | 0.0025 | 17 | 11 to 23 | 7.1 | 2 to 13 | 4.7 | 1.8 | 15.6 | 44008.7 |
| What if: the plan plus CHG at 44% | 0.2281 | 14 to 33% | 0.0077 | 15 | 10 to 21 | 3.5 | 0 to 8 | 8.4 | 1.7 | 18.6 | 160731 |
| Plan + Bluff cleaning, Feb 1 to Mar 31 | 0.25 | 16 to 36% | 0.0037 | 16 | 11 to 22 | 5.7 | 1 to 11 | 6.1 | 3.4 | 19.3 | 137800 |
| Plan + Bluff cleaning, Nov 2 to Dec 31 | 0.25 | 16 to 36% | 0.0043 | 16 | 11 to 22 | 5.7 | 1 to 12 | 6.2 | 3.4 | 19.2 | 137537 |
| Average cost is what would count against the \$150,000. It includes precaution days above the October headcount, which move with every option, even with nothing new. See Costs. |   |   |   |   |   |   |   |   |   |   |   |
| The Lakebluff pause also loses an estimated \$265,000 in margin, which is not in the cost column. |   |   |   |   |   |   |   |   |   |   |   |
| Plan on paper only: the list and the swabs happen, but every carrier spreads it as much as today. It is what "not working" looks like. |   |   |   |   |   |   |   |   |   |   |   |
| Bounds: not real options. They show how far the March number could fall if no resident caught it in the building after November 2. |   |   |   |   |   |   |   |   |   |   |   |
| Differences of 0.2 pickups or less between rows are within simulation noise. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| What each option costs, November 2, 2026 to March 31, 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = input from the options workbook, the calendar or the model. Black = formula. |   |   |   |   |   |
| Unit prices and dates | Value |   |   |   | Source |
| PCR, per swab | 58 |   |   |   | Unit costs tab |
| Nurse time, per swab | 9 |   |   |   | Unit costs tab |
| Agency aide, per hour | 33.5 |   |   |   | Unit costs tab |
| Environmental Services tech, per hour | 24.5 |   |   |   | Unit costs tab |
| Peroxide product, per wing per day | 38 |   |   |   | Unit costs tab |
| CHG cloths, per resident per day | 4.1 |   |   |   | Unit costs tab and Calloway quote |
| Contact precautions, per resident per day | 21.5 |   |   |   | Unit costs tab |
| Census for pricing, Bluff | 32 |   |   |   | Unit costs tab |
| Census for pricing, River | 31 |   |   |   | Unit costs tab |
| Budget window starts | 2026-11-02 |   |   |   | Options tab |
| Team can start | 2026-11-16 |   |   |   | Options tab |
| Budget window ends | 2027-03-31 |   |   |   | Options tab |
| Extra survey dates under option 1 | 5 |   |   |   | Calendar tab |
| Ceiling | 150000 |   |   |   | R. Ellis, Oct 12 email |
| October headcount on precautions | 15 |   |   |   | Precautions log, signs up in the building on Oct 11. The model uses this to count extra days; changing it here does not recount them. |
| Fixed cost of each option | Quantity | Unit | Unit price | Cost | How it is worked out |
| 1. Extra surveys, Bluff | 160 | swabs | 67 | 10720 | 5 dates x 32 residents |
| 1. Extra surveys, River | 155 | swabs | 67 | 10385 | 5 dates x 31 residents |
| 1. Extra surveys, both wings | 315 | swabs | 67 | 21105 | 5 dates x 63 residents |
| 2. Dedicated carrier team, Bluff | 3264 | hours | 33.5 | 109344 | One aide around the clock, Nov 16 to Mar 31 (136 days) |
| 3. Upgraded cleaning, Bluff | 150 | days | 234 | 35100 | 8 hours plus product, 150 days |
| 3. Upgraded cleaning, River | 150 | days | 234 | 35100 | Same |
| 3. Upgraded cleaning, both wings | 300 | wing-days | 234 | 70200 | Two wings |
| 4. CHG bathing, whole building | 9450 | resident-days | 4.1 | 38745 | 150 days x 63 residents |
| 5. Door precautions: extra swab | 16.1 | swabs | 67 | 1078.7 | Average Lakebluff admissions still in house at day 7, from the model. Precaution days are in the next table. |
| 6. Pause Lakebluff | 0 |   | 0 | 0 | Nothing from the \$150,000. Lost margin \$265,000 (R. Ellis), shown to corporate. |
| Total against the \$150,000 | Extra precaution days (model average) | Precaution cost | Fixed cost | Average total | 90% range of the total, and room left |
| Nothing new | 346 | 7439 | 0 | 7439 | \$602 to \$18,017. Chance of passing \$150,000: under 1% |
| 1. Every-other-week surveys, both wings | 396 | 8514 | 21105 | 29619 | \$22,093 to \$40,370. Chance of passing \$150,000: under 1% |
| 1. Every-other-week surveys, Bluff | 386 | 8299 | 10720 | 19019 | \$11,644 to \$29,554. Chance of passing \$150,000: under 1% |
| 1. Every-other-week surveys, River | 356 | 7654 | 10385 | 18039 | \$11,008 to \$28,855. Chance of passing \$150,000: under 1% |
| 2. Dedicated carrier team, Bluff | 292 | 6278 | 109344 | 115622 | \$109,688 to \$125,212. Chance of passing \$150,000: under 1% |
| 3. Upgraded cleaning, Bluff | 306 | 6579 | 35100 | 41679 | \$35,487 to \$51,720. Chance of passing \$150,000: under 1% |
| 3. Upgraded cleaning, River | 338 | 7267 | 35100 | 42367 | \$35,638 to \$52,731. Chance of passing \$150,000: under 1% |
| 3. Upgraded cleaning, both wings | 298 | 6407 | 70200 | 76607 | \$70,564 to \$86,498. Chance of passing \$150,000: under 1% |
| 4. CHG bathing (no proven C. auris effect) | 346 | 7439 | 38745 | 46184 | \$39,347 to \$56,762. Chance of passing \$150,000: under 1% |
| 5. Precautions from the door | 519 | 11158.5 | 1078.7 | 12237.2 | \$3,595 to \$23,087. Chance of passing \$150,000: under 1% |
| 6. Pause Lakebluff referrals | 239 | 5138.5 | 0 | 5138.5 | \$129 to \$14,321. Chance of passing \$150,000: under 1% |
| Rule change: once Detected, stays on precautions | 796 | 17114 | 0 | 17114 | \$4,708 to \$30,831. Chance of passing \$150,000: under 1% |
| PLAN: dedicated team on Bluff + rule change | 685 | 14727.5 | 109344 | 124072 | \$112,913 to \$137,509. Chance of passing \$150,000: under 1% |
| Left from the ceiling under the plan, on average |   |   |   | 25928.5 | Hold this back for precaution days, which vary with how many carriers are in the building. |
| Option 1 to 5 rows use the model's average number of residents on precautions under that option. Days are counted one by one: any day above the October headcount is charged, days below it earn nothing back. |   |   |   |   |   |

**Sheet: Weekly projections**

| Week-by-week projections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Low and high are the 5th and 95th percentiles. Pickups and the count on precautions are for the week; carriers are as of the week-ending date. The last full week ends March 28; the March 30 survey is on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Bluff carriers |   |   | Bluff, true % carriers |   |   | River carriers |   |   | River, true % carriers |   |   | Building, true % carriers |   |
| Option | Week ending | Middle | Low | High | Middle | Low | High | Middle | Low | High | Middle | Low | High | Middle | Low |
| Nothing new | 2026-10-18 | 20 | 17 | 24 | 0.6667 | 0.5882 | 0.7576 | 2 | 1 | 5 | 0.08 | 0.0323 | 0.1515 | 0.3793 | 0.3279 |
| Nothing new | 2026-10-25 | 21 | 17 | 24 | 0.6765 | 0.5758 | 0.7812 | 3 | 1 | 5 | 0.0909 | 0.0312 | 0.1667 | 0.3833 | 0.3175 |
| Nothing new | 2026-11-01 | 21 | 17 | 25 | 0.6774 | 0.5667 | 0.7931 | 3 | 1 | 5 | 0.0909 | 0.0303 | 0.1852 | 0.3846 | 0.3157 |
| Nothing new | 2026-11-08 | 21 | 16.95 | 25 | 0.6774 | 0.5517 | 0.8065 | 3 | 1 | 6 | 0.0909 | 0.0294 | 0.1935 | 0.3871 | 0.3115 |
| Nothing new | 2026-11-15 | 20 | 16 | 25 | 0.6774 | 0.5484 | 0.8065 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.3846 | 0.3051 |
| Nothing new | 2026-11-22 | 20 | 16 | 25 | 0.6774 | 0.5333 | 0.8125 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.3833 | 0.3016 |
| Nothing new | 2026-11-29 | 20 | 16 | 25 | 0.6774 | 0.5312 | 0.8125 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.386 | 0.2951 |
| Nothing new | 2026-12-06 | 20 | 15 | 25 | 0.6774 | 0.5172 | 0.8182 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3833 | 0.2923 |
| Nothing new | 2026-12-13 | 20 | 15 | 25 | 0.6765 | 0.5161 | 0.8276 | 3 | 0 | 6 | 0.0938 | 0 | 0.2085 | 0.3853 | 0.2903 |
| Nothing new | 2026-12-20 | 20 | 15 | 26 | 0.6667 | 0.5152 | 0.8214 | 3 | 0 | 7 | 0.0938 | 0 | 0.2188 | 0.386 | 0.2878 |
| Nothing new | 2026-12-27 | 20 | 15 | 26 | 0.6667 | 0.5 | 0.8276 | 3 | 0 | 7 | 0.0938 | 0 | 0.2189 | 0.386 | 0.2857 |
| Nothing new | 2027-01-03 | 20 | 15 | 26 | 0.6667 | 0.5 | 0.8333 | 3 | 0 | 7 | 0.0938 | 0 | 0.2258 | 0.3833 | 0.2833 |
| Nothing new | 2027-01-10 | 20 | 15 | 26 | 0.6667 | 0.5 | 0.8333 | 3 | 0 | 7 | 0.0938 | 0 | 0.2308 | 0.3846 | 0.2833 |
| Nothing new | 2027-01-17 | 20 | 15 | 26 | 0.6667 | 0.5 | 0.8333 | 3 | 0 | 7 | 0.0938 | 0 | 0.2309 | 0.3818 | 0.2806 |
| Nothing new | 2027-01-24 | 20 | 15 | 26 | 0.6667 | 0.4839 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3833 | 0.2769 |
| Nothing new | 2027-01-31 | 20 | 14 | 26 | 0.6667 | 0.4828 | 0.8333 | 3 | 0 | 7 | 0.0968 | 0 | 0.2353 | 0.3833 | 0.2759 |
| Nothing new | 2027-02-07 | 20 | 14 | 26 | 0.6667 | 0.4828 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.3833 | 0.2742 |
| Nothing new | 2027-02-14 | 20 | 14 | 26 | 0.6667 | 0.4814 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.3833 | 0.2712 |
| Nothing new | 2027-02-21 | 20 | 14 | 26 | 0.6667 | 0.4688 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2401 | 0.3833 | 0.2712 |
| Nothing new | 2027-02-28 | 20 | 14 | 26 | 0.6667 | 0.4667 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.3833 | 0.2698 |
| Nothing new | 2027-03-07 | 20 | 14 | 26 | 0.6667 | 0.4667 | 0.8333 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.381 | 0.2667 |
| Nothing new | 2027-03-14 | 20 | 14 | 26 | 0.6667 | 0.4641 | 0.8336 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.3818 | 0.2656 |
| Nothing new | 2027-03-21 | 20 | 14 | 26 | 0.6667 | 0.4545 | 0.8387 | 3 | 0 | 7 | 0.0968 | 0 | 0.2414 | 0.3833 | 0.2667 |
| Nothing new | 2027-03-28 | 20 | 14 | 26 | 0.6667 | 0.4643 | 0.8387 | 3 | 0 | 7 | 0.0938 | 0 | 0.2424 | 0.381 | 0.2667 |
| PLAN: dedicated team on Bluff + rule change | 2026-10-18 | 20 | 17 | 24 | 0.6667 | 0.5882 | 0.7576 | 2 | 1 | 5 | 0.08 | 0.0323 | 0.1515 | 0.3793 | 0.3279 |
| PLAN: dedicated team on Bluff + rule change | 2026-10-25 | 21 | 17 | 24 | 0.6765 | 0.5758 | 0.7812 | 3 | 1 | 5 | 0.0909 | 0.0312 | 0.1667 | 0.3833 | 0.3175 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-01 | 21 | 17 | 25 | 0.6774 | 0.5667 | 0.7931 | 3 | 1 | 5 | 0.0909 | 0.0303 | 0.1852 | 0.3846 | 0.3157 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-08 | 20 | 16 | 25 | 0.6774 | 0.5517 | 0.8 | 3 | 1 | 6 | 0.0909 | 0.0294 | 0.1935 | 0.3846 | 0.3103 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-15 | 20 | 16 | 25 | 0.6667 | 0.5385 | 0.8 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.3833 | 0.3016 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-22 | 20 | 16 | 25 | 0.6562 | 0.5312 | 0.8 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.377 | 0.2951 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-29 | 20 | 15 | 24 | 0.6552 | 0.5161 | 0.7931 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3729 | 0.2857 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-06 | 20 | 15 | 24 | 0.6452 | 0.5 | 0.7857 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3692 | 0.2807 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-13 | 19 | 14 | 24 | 0.6333 | 0.4839 | 0.7857 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3667 | 0.2742 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-20 | 19 | 14 | 24 | 0.6296 | 0.4795 | 0.7742 | 3 | 0 | 6 | 0.0938 | 0 | 0.2143 | 0.3651 | 0.2698 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-27 | 19 | 14 | 24 | 0.6207 | 0.4688 | 0.7742 | 3 | 0 | 7 | 0.0938 | 0 | 0.2188 | 0.3594 | 0.2656 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-03 | 19 | 14 | 24 | 0.6129 | 0.4545 | 0.7667 | 3 | 0 | 7 | 0.0938 | 0 | 0.2222 | 0.3548 | 0.2586 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-10 | 18 | 13 | 23 | 0.6061 | 0.4483 | 0.7667 | 3 | 0 | 7 | 0.0938 | 0 | 0.2222 | 0.35 | 0.2542 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-17 | 18 | 13 | 23 | 0.5938 | 0.4375 | 0.7586 | 3 | 0 | 7 | 0.0938 | 0 | 0.2258 | 0.3485 | 0.254 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-24 | 18 | 13 | 23 | 0.5938 | 0.4333 | 0.7586 | 3 | 0 | 7 | 0.0938 | 0 | 0.2333 | 0.3448 | 0.2459 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-31 | 18 | 13 | 23 | 0.5862 | 0.4194 | 0.7504 | 3 | 0 | 7 | 0.0938 | 0 | 0.2333 | 0.3438 | 0.2419 |
| PLAN: dedicated team on Bluff + rule change | 2027-02-07 | 18 | 12 | 23 | 0.5806 | 0.4115 | 0.75 | 3 | 0 | 7 | 0.0938 | 0 | 0.2333 | 0.339 | 0.2414 |
| PLAN: dedicated team on Bluff + rule change | 2027-02-14 | 17 | 12 | 23 | 0.5758 | 0.4062 | 0.75 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3387 | 0.2364 |
| PLAN: dedicated team on Bluff + rule change | 2027-02-21 | 17 | 12 | 23 | 0.5714 | 0.3939 | 0.75 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3333 | 0.2295 |
| PLAN: dedicated team on Bluff + rule change | 2027-02-28 | 17 | 12 | 23 | 0.5667 | 0.3929 | 0.7419 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3333 | 0.2294 |
| PLAN: dedicated team on Bluff + rule change | 2027-03-07 | 17 | 11 | 23 | 0.5625 | 0.375 | 0.75 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3281 | 0.2258 |
| PLAN: dedicated team on Bluff + rule change | 2027-03-14 | 17 | 11 | 23 | 0.56 | 0.3704 | 0.7419 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3279 | 0.2203 |
| PLAN: dedicated team on Bluff + rule change | 2027-03-21 | 17 | 11 | 23 | 0.5556 | 0.3667 | 0.7353 | 3 | 0 | 7 | 0.0968 | 0 | 0.2333 | 0.3279 | 0.2188 |
| PLAN: dedicated team on Bluff + rule change | 2027-03-28 | 17 | 11 | 23 | 0.5517 | 0.3667 | 0.7419 | 3 | 0 | 7 | 0.0938 | 0 | 0.2333 | 0.3276 | 0.2167 |
| 1. Every-other-week surveys, both wings | 2026-10-18 | 20 | 17 | 24 | 0.6667 | 0.5882 | 0.7576 | 2 | 1 | 5 | 0.08 | 0.0323 | 0.1515 | 0.3793 | 0.3279 |
| 1. Every-other-week surveys, both wings | 2026-10-25 | 21 | 17 | 24 | 0.6765 | 0.5758 | 0.7812 | 3 | 1 | 5 | 0.0909 | 0.0312 | 0.1667 | 0.3833 | 0.3175 |
| 1. Every-other-week surveys, both wings | 2026-11-01 | 21 | 17 | 25 | 0.6774 | 0.5667 | 0.7931 | 3 | 1 | 5 | 0.0909 | 0.0303 | 0.1852 | 0.3846 | 0.3157 |
| 1. Every-other-week surveys, both wings | 2026-11-08 | 21 | 16.95 | 25 | 0.6774 | 0.5517 | 0.8065 | 3 | 1 | 6 | 0.0909 | 0.0294 | 0.1935 | 0.3871 | 0.3115 |
| 1. Every-other-week surveys, both wings | 2026-11-15 | 20 | 16 | 25 | 0.6774 | 0.5484 | 0.8065 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.3846 | 0.3051 |
| 1. Every-other-week surveys, both wings | 2026-11-22 | 20 | 16 | 25 | 0.6774 | 0.5333 | 0.8125 | 3 | 0 | 6 | 0.0909 | 0 | 0.2 | 0.3833 | 0.3 |
| 1. Every-other-week surveys, both wings | 2026-11-29 | 20 | 16 | 25 | 0.6774 | 0.5312 | 0.8125 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3846 | 0.2951 |
| 1. Every-other-week surveys, both wings | 2026-12-06 | 20 | 15 | 25 | 0.6765 | 0.5172 | 0.8182 | 3 | 0 | 6 | 0.0938 | 0 | 0.2069 | 0.3833 | 0.2923 |

… (304 more rows and more columns in the original file)

**Sheet: Survey-day projections**

| What each scheduled survey should show |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| % Detected across the building: middle and 90% range. Counts for Bluff and River are residents Detected. |   |   |   |   |   |   |   |   |
| Option | Survey date | % Detected | Low | High | Bluff Detected | 90% range | River Detected | 90% range |
| Nothing new | 2026-11-03 | 0.3019 | 0.2182 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| Nothing new | 2026-12-01 | 0.3 | 0.2069 | 0.4 | 15 | 10 to 20 | 2 | 0 to 5 |
| Nothing new | 2026-12-29 | 0.3 | 0.2034 | 0.4035 | 15 | 10 to 20 | 2 | 0 to 5 |
| Nothing new | 2027-01-26 | 0.2982 | 0.2 | 0.4107 | 15 | 10 to 20 | 2 | 0 to 6 |
| Nothing new | 2027-02-23 | 0.2982 | 0.1964 | 0.4107 | 14 | 9 to 20 | 2 | 0 to 6 |
| Nothing new | 2027-03-30 | 0.2982 | 0.1897 | 0.413 | 14 | 9 to 20 | 2 | 0 to 6 |
| PLAN: dedicated team on Bluff + rule change | 2026-11-03 | 0.3016 | 0.2181 | 0.3889 | 15 | 11 to 19 | 2 | 0 to 4 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-01 | 0.2913 | 0.2 | 0.3878 | 14 | 10 to 19 | 2 | 0 to 5 |
| PLAN: dedicated team on Bluff + rule change | 2026-12-29 | 0.2807 | 0.1887 | 0.3793 | 14 | 9 to 19 | 2 | 0 to 5 |
| PLAN: dedicated team on Bluff + rule change | 2027-01-26 | 0.2679 | 0.1754 | 0.3774 | 13 | 8 to 18 | 2 | 0 to 6 |
| PLAN: dedicated team on Bluff + rule change | 2027-02-23 | 0.2623 | 0.1667 | 0.3704 | 12 | 8 to 18 | 2 | 0 to 5 |
| PLAN: dedicated team on Bluff + rule change | 2027-03-30 | 0.2545 | 0.1579 | 0.3667 | 12 | 7 to 18 | 2 | 0 to 6 |
| 1. Every-other-week surveys, both wings | 2026-11-03 | 0.3019 | 0.2182 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| 1. Every-other-week surveys, both wings | 2026-11-17 | 0.3019 | 0.2157 | 0.3962 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2026-12-01 | 0.3 | 0.2069 | 0.4 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2026-12-15 | 0.3 | 0.2037 | 0.4035 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2026-12-29 | 0.3 | 0.2 | 0.4035 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2027-01-12 | 0.2982 | 0.2 | 0.4074 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2027-01-26 | 0.2982 | 0.1967 | 0.4074 | 15 | 10 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, both wings | 2027-02-09 | 0.2982 | 0.193 | 0.4039 | 15 | 9 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, both wings | 2027-02-23 | 0.2982 | 0.1964 | 0.4099 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, both wings | 2027-03-09 | 0.2982 | 0.193 | 0.4098 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, both wings | 2027-03-30 | 0.2982 | 0.1897 | 0.4107 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, Bluff | 2026-11-03 | 0.3019 | 0.2182 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| 1. Every-other-week surveys, Bluff | 2026-11-17 | 0.5333 | 0.3793 | 0.6875 | 15 | 10 to 20 | 0 | 0 to 0 |
| 1. Every-other-week surveys, Bluff | 2026-12-01 | 0.3 | 0.2069 | 0.4 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, Bluff | 2026-12-15 | 0.52 | 0.3571 | 0.6923 | 15 | 10 to 20 | 0 | 0 to 0 |
| 1. Every-other-week surveys, Bluff | 2026-12-29 | 0.3 | 0.2 | 0.4032 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, Bluff | 2027-01-12 | 0.5185 | 0.3462 | 0.7 | 15 | 10 to 20 | 0 | 0 to 0 |
| 1. Every-other-week surveys, Bluff | 2027-01-26 | 0.2982 | 0.1967 | 0.4107 | 15 | 10 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, Bluff | 2027-02-09 | 0.5172 | 0.3333 | 0.6923 | 15 | 9 to 20 | 0 | 0 to 0 |
| 1. Every-other-week surveys, Bluff | 2027-02-23 | 0.2982 | 0.1964 | 0.4099 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, Bluff | 2027-03-09 | 0.5172 | 0.3333 | 0.6923 | 14 | 9 to 20 | 0 | 0 to 0 |
| 1. Every-other-week surveys, Bluff | 2027-03-30 | 0.2982 | 0.1897 | 0.4107 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, River | 2026-11-03 | 0.3019 | 0.2182 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| 1. Every-other-week surveys, River | 2026-11-17 | 0.069 | 0 | 0.1724 | 0 | 0 to 0 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2026-12-01 | 0.3 | 0.2069 | 0.4 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2026-12-15 | 0.069 | 0 | 0.1786 | 0 | 0 to 0 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2026-12-29 | 0.3 | 0.2034 | 0.4035 | 15 | 10 to 20 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2027-01-12 | 0.0714 | 0 | 0.1923 | 0 | 0 to 0 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2027-01-26 | 0.2982 | 0.2 | 0.4099 | 15 | 10 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, River | 2027-02-09 | 0.0714 | 0 | 0.1923 | 0 | 0 to 0 | 2 | 0 to 5 |
| 1. Every-other-week surveys, River | 2027-02-23 | 0.2982 | 0.1964 | 0.4107 | 14 | 9 to 20 | 2 | 0 to 6 |
| 1. Every-other-week surveys, River | 2027-03-09 | 0.0714 | 0 | 0.2 | 0 | 0 to 0 | 2 | 0 to 6 |
| 1. Every-other-week surveys, River | 2027-03-30 | 0.2982 | 0.1897 | 0.4138 | 14 | 9 to 20 | 2 | 0 to 6 |
| 2. Dedicated carrier team, Bluff | 2026-11-03 | 0.3019 | 0.2182 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| 2. Dedicated carrier team, Bluff | 2026-12-01 | 0.2963 | 0.2037 | 0.3929 | 14 | 10 to 19 | 2 | 0 to 5 |
| 2. Dedicated carrier team, Bluff | 2026-12-29 | 0.2903 | 0.193 | 0.3922 | 14 | 9 to 19 | 2 | 0 to 5 |
| 2. Dedicated carrier team, Bluff | 2027-01-26 | 0.283 | 0.1864 | 0.3929 | 14 | 9 to 19 | 2 | 0 to 6 |
| 2. Dedicated carrier team, Bluff | 2027-02-23 | 0.2778 | 0.1803 | 0.3889 | 13 | 8 to 19 | 2 | 0 to 6 |
| 2. Dedicated carrier team, Bluff | 2027-03-30 | 0.2742 | 0.1724 | 0.3871 | 13 | 8 to 19 | 2 | 0 to 6 |
| 3. Upgraded cleaning, Bluff | 2026-11-03 | 0.3016 | 0.2181 | 0.3898 | 15 | 11 to 19 | 2 | 0 to 4 |
| 3. Upgraded cleaning, Bluff | 2026-12-01 | 0.2951 | 0.2037 | 0.3922 | 14 | 10 to 19 | 2 | 0 to 5 |
| 3. Upgraded cleaning, Bluff | 2026-12-29 | 0.2931 | 0.1964 | 0.3934 | 14 | 9 to 19 | 2 | 0 to 5 |
| 3. Upgraded cleaning, Bluff | 2027-01-26 | 0.2881 | 0.1897 | 0.4 | 14 | 9 to 19 | 2 | 0 to 6 |
| 3. Upgraded cleaning, Bluff | 2027-02-23 | 0.2857 | 0.1864 | 0.3966 | 14 | 8 to 19 | 2 | 0 to 6 |
| 3. Upgraded cleaning, Bluff | 2027-03-30 | 0.2833 | 0.1803 | 0.4 | 14 | 8 to 19 | 2 | 0 to 6 |

… (49 more rows in the original file)

**Sheet: January 26 check**

| Reading the January 26 survey |   |   |   |
|---|---|---|---|
| Plan working = spread falls as SEWLIC expects. Not working = the list and the swabs happen but each carrier spreads it as much as today. |   |   |   |
| What you would see | Plan working | Plan not working | Nothing new |
| % Detected, whole building, Jan 26 | 27 (18 to 38) | 30 (20 to 41) | 30 (20 to 41) |
| Bluff residents Detected, Jan 26 | 13 (8 to 18) | 15 (9 to 20) | 15 (10 to 20) |
| River residents Detected, Jan 26 | 2 (0 to 6) | 2 (0 to 5) | 2 (0 to 6) |
| Residents on precautions, whole building, Jan 26 | 19 (13 to 24) | 20 (14 to 25) | 16 (11 to 22) |
| First-time positives on Bluff, Nov 30 to Jan 26 (see below) | 3 (1 to 8) | 6 (2 to 10) | 6 (2 to 10) |
| First-time positives on Bluff, Jan 26 survey alone | 1 (0 to 3) | 2 (0 to 4) | 1 (0 to 4) |
| The count to use: first-time positives on Bluff |   |   |   |
| Count Bluff residents who test Detected for the first time ever and had at least one Not Detected swab here before that. Add up everything collected November 30 through January 26: the December 1, December 29 and January 26 surveys plus admission screens. |   |   |   |
| Leave out anyone who was ever Detected before, and anyone Detected on their very first swab with us (they likely came in with it). |   |   |   |
| First-time positives on Bluff, Nov 30 to Jan 26 | Chance if the plan is working | Chance if it is not | How many times more likely if working |
| 0 | 0.0405 | 0.003 | 13.5 |
| 1 | 0.1263 | 0.0168 | 7.5373 |
| 2 | 0.1655 | 0.0568 | 2.9163 |
| 3 | 0.1978 | 0.0965 | 2.0492 |
| 4 | 0.164 | 0.1412 | 1.1611 |
| 5 | 0.1253 | 0.1455 | 0.8608 |
| 6 | 0.0805 | 0.1515 | 0.5314 |
| 7 | 0.0498 | 0.1295 | 0.3842 |
| 8 | 0.0272 | 0.0993 | 0.2746 |
| 9 | 0.012 | 0.0717 | 0.1672 |
| 10 | 0.0073 | 0.042 | 0.1726 |
| 11 | 0.003 | 0.0275 | 0.1091 |
| 12 or more | 0.001 | 0.0187 | 0.0533 |
| Rule of thumb | Chance if the plan is working | Chance if it is not |   |
| 2 or fewer: good sign | 0.3322 | 0.0765 |   |
| 3 to 6: cannot tell, keep going | 0.5675 | 0.5347 |   |
| 7 or more: warning, check team assignments and gown use | 0.1003 | 0.3887 |   |
| For comparison, the building % Detected: chance it is at or under each level |   |   |   |
| % Detected on Jan 26 | Chance if the plan is working | Chance if it is not |   |
| 20% or less | 0.1172 | 0.0573 |   |
| 25% or less | 0.3912 | 0.2253 |   |
| 30% or less | 0.6995 | 0.5095 |   |
| 35% or less | 0.8898 | 0.7738 |   |
| 40% or less | 0.9735 | 0.938 |   |

**Sheet: Model inputs**

| What went into the model and where it came from |   |   |   |   |
|---|---|---|---|---|
| Number | Middle value | 95% range | Kind | Where it came from |
| Estimated from your records by the model |   |   |   |   |
| Chance one swab catches a carrier | 79% | 75% to 82% | Estimated | Repeat swabs on known carriers in the lab export. The validation sheet's 96.4% compares two tests on the same swab, so it does not count carriers whose swab picked up nothing. |
| Lakebluff admissions who arrive carrying it | 22% | 12% to 36% | Estimated | Admission screens and first swabs, adjusted for missed swabs |
| St. Casimir and Harwood new admissions who arrive carrying it | 5% | 2% to 9% | Estimated | Same |
| Other hospital / home admissions who arrive carrying it | 4% | 1% to 11% | Estimated | Same |
| Chance of picking it up on one hospital trip | 1.7% | 0.1% to 7.9% | Estimated | Residents negative before a trip and positive after |
| Carriers on Bluff on October 1, 2025 | 47% | 26% to 66% | Estimated | Early surveys |
| Carriers on River on October 1, 2025 | 10% | 2% to 27% | Estimated | Early surveys |
| Spread rate on Bluff: pickups per day caused by one carrier off precautions if everyone else were clear | 0.021 | 0.013 to 0.031 | Estimated | Fitted to every swab, stay and precaution day |
| Spread rate on River, same definition | 0.014 | 0.004 to 0.030 | Estimated | Same. Few events, so the range is wide |
| June bundle: spread after June 8 relative to before (1.00 = no change) | 0.90 | 0.47 to 1.63 | Estimated | Same. Starting assumption was "no change, give or take" (95% 0.38 to 2.7) |
| From SEWLIC planning estimates, version 3 (August 2026) |   |   |   |   |
| Gown-and-glove precautions: cut in spread from a carrier with a sign up | 45% | 30% to 60% | Published estimate | SEWLIC sheet. Effects multiply, except the team figure, which replaces the 45%. Spread is proportional to the share of the wing who are carriers (note 3). |
| Dedicated carrier team: replaces the 45% | 75% | 60% to 85% | Published estimate | SEWLIC sheet. Effects multiply, except the team figure, which replaces the 45%. Spread is proportional to the share of the wing who are carriers (note 3). |
| Daily cleaning with a product that has a C. auris claim: cut in spread from every carrier on the wing | 20% | 5% to 35% | Published estimate | SEWLIC sheet. Effects multiply, except the team figure, which replaces the 45%. Spread is proportional to the share of the wing who are carriers (note 3). |
| Precautions from the door | 45% | 30% to 60% | Published estimate | SEWLIC sheet. Effects multiply, except the team figure, which replaces the 45%. Spread is proportional to the share of the wing who are carriers (note 3). |
| Counted directly from the census export |   |   |   |   |
| Bluff: permanent discharges per 1,000 resident-days, by time since first admission (0-13 days, 14-59, 60-239, 240+) | 5.4, 7.7, 5.0, 1.8 |   | Counted | ADT export |
| Bluff: hospital trips per 1,000 resident-days | 11.8 |   | Counted | ADT export |
| Bluff: share of hospital trips who come back | 83% |   | Counted | ADT export, trips ending at least 21 days before the export |
| Bluff: new admissions per open bed per day | 0.11 |   | Counted | ADT export. Beds held for hospital trips are not open |
| Bluff: new admissions from Lakebluff | 42 of 70 (60%) |   | Counted | ADT export, since Oct 1, 2025 |
| River: permanent discharges per 1,000 resident-days, by time since first admission (0-13 days, 14-59, 60-239, 240+) | 33.9, 32.6, 14.1, 5.3 |   | Counted | ADT export |
| River: hospital trips per 1,000 resident-days | 8.8 |   | Counted | ADT export |
| River: share of hospital trips who come back | 65% |   | Counted | ADT export, trips ending at least 21 days before the export |
| River: new admissions per open bed per day | 0.18 |   | Counted | ADT export. Beds held for hospital trips are not open |
| River: new admissions from Lakebluff | 25 of 362 (7%) |   | Counted | ADT export, since Oct 1, 2025 |
| Days away on a hospital trip | 5 (median) | 2 to 33 | Counted | ADT export |
| Residents swabbed on a survey day | 93% |   | Counted | Lab and ADT exports |
| Admissions screened on day 0 or 1 since May 11 | 92% |   | Counted | Lab and ADT exports |
| Days from swab to posted result | 2 to 4 |   | Counted | Lab export; matches the protocol |
| Judgment calls |   |   |   |   |
| False Detected swabs | None |   | Assumed | Validation sheet: 0 of 240 culture-negative swabs read Detected |
| Carriage clearing on its own | None |   | Assumed | See What the data say |
| CHG effect on C. auris | 0% |   | Assumed | No C. auris figure in the quote or the SEWLIC sheet (note 5) |
| October headcount on precautions | 15 |   | Assumed | Precautions log, October 11 |

**Sheet: What the data say**

| Counts straight from the exports |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lab file: 1,472 rows. 4 were originals replaced by corrected reports and 12 were Invalid; both were set aside. In the October 2026 files, the tracker and the lab agree on every case. |   |   |   |   |   |   |   |
| Survey date | Bluff swabbed | Bluff Detected | River swabbed | River Detected | % Detected | Bluff residents swabbed who were already known carriers | Of those, missed by this swab |
| 2025-10-14 | 29 | 12 | 32 | 1 | 0.2131 | 0 | 0 |
| 2025-10-28 | 22 | 9 | 27 | 2 | 0.2245 | 7 | 2 |
| 2025-11-11 | 31 | 12 | 30 | 1 | 0.2131 | 12 | 2 |
| 2025-11-25 | 32 | 14 | 27 | 1 | 0.2542 | 15 | 4 |
| 2025-12-09 | 32 | 13 | 28 | 3 | 0.2667 | 15 | 3 |
| 2025-12-23 | 30 | 9 | 30 | 3 | 0.2 | 13 | 4 |
| 2026-01-20 | 32 | 13 | 30 | 3 | 0.2581 | 13 | 2 |
| 2026-02-03 | 26 | 9 | 23 | 1 | 0.2041 | 11 | 4 |
| 2026-02-17 | 31 | 13 | 30 | 1 | 0.2295 | 14 | 3 |
| 2026-03-03 | 31 | 16 | 29 | 4 | 0.3333 | 15 | 3 |
| 2026-03-17 | 30 | 18 | 32 | 0 | 0.2903 | 18 | 4 |
| 2026-03-31 | 28 | 18 | 29 | 3 | 0.3684 | 18 | 3 |
| 2026-04-14 | 31 | 18 | 31 | 3 | 0.3387 | 21 | 3 |
| 2026-04-28 | 29 | 14 | 28 | 3 | 0.2982 | 18 | 5 |
| 2026-05-12 | 29 | 18 | 30 | 1 | 0.322 | 18 | 2 |
| 2026-05-26 | 27 | 18 | 27 | 4 | 0.4074 | 19 | 2 |
| 2026-06-23 | 29 | 16 | 31 | 4 | 0.3333 | 17 | 3 |
| 2026-07-21 | 30 | 14 | 29 | 3 | 0.2881 | 15 | 4 |
| 2026-08-18 | 29 | 17 | 31 | 5 | 0.3667 | 17 | 3 |
| 2026-09-15 | 33 | 17 | 27 | 2 | 0.3167 | 18 | 4 |
| 2026-10-06 | 32 | 13 | 28 | 2 | 0.25 | 20 | 8 |
| Do residents clear it? |   |   |   |   |   |   |   |
| Cases closed as Cleared in the log | 70 |   |   |   |   |   |   |
| Of those, swabbed again later | 58 |   |   |   |   |   |   |
| Of those, tested Detected again | 57 |   |   |   |   |   |   |
| Repeat swabs on residents already known to carry it | 383 |   |   |   |   |   |   |
| Share Detected, all repeat swabs | 79% |   |   |   |   |   |   |
| Share Detected, first 90 days after the first positive | 79% of 200 |   |   |   |   |   |   |
| Share Detected, more than 90 days after | 79% of 183 |   |   |   |   |   |   |
| Share Detected, more than 180 days after | 78% of 78 |   |   |   |   |   |   |
| The Monthly tab, taken apart |   |   |   |   |   |   |   |
| Month | In-house cases on the Monthly tab | New to the list | Counted before | Unit surveys |   |   |   |
| Oct 2025 | 18 | 18 | 0 | 2 |   |   |   |
| Nov 2025 | 7 | 4 | 3 | 2 |   |   |   |
| Dec 2025 | 10 | 4 | 6 | 2 |   |   |   |
| Jan 2026 | 8 | 5 | 3 | 1 |   |   |   |
| Feb 2026 | 7 | 3 | 4 | 2 |   |   |   |
| Mar 2026 | 23 | 12 | 11 | 3 |   |   |   |
| Apr 2026 | 7 | 2 | 5 | 2 |   |   |   |
| May 2026 | 11 | 5 | 6 | 2 |   |   |   |
| Jun 2026 | 5 | 2 | 3 | 1 |   |   |   |
| Jul 2026 | 7 | 4 | 3 | 1 |   |   |   |
| Aug 2026 | 8 | 4 | 4 | 1 |   |   |   |
| Sep 2026 | 5 | 3 | 2 | 1 |   |   |   |
| Oct 2026 | 3 | 1 | 2 | 1 |   |   |   |
| March to May 2026 total | 41 | 19 | 22 | 7 |   |   |   |
| July to September 2026 total | 20 | 11 | 9 | 3 |   |   |   |
| In-house cases per survey, March to May 2026 | 5.9 |   |   |   |   |   |   |
| In-house cases per survey, July to September 2026 | 6.7 |   |   |   |   |   |   |
| All in-house cases logged | 119 | 67 | 52 |   |   |   |   |
| Who comes in, and who comes in with it |   |   |   |   |   |   |   |
| New admissions since Oct 1, 2025 | Bluff | River |   |   |   |   |   |
| Lakebluff | 42 | 25 |   |   |   |   |   |
| St. Casimir or Harwood | 24 | 260 |   |   |   |   |   |
| Other hospital / home | 4 | 77 |   |   |   |   |   |
| Lakebluff: Detected, of those swabbed within a day of arrival | 4 of 18 | 3 of 9 |   |   |   |   |   |
| St. Casimir or Harwood: Detected, of those swabbed within a day of arrival | 0 of 12 | 3 of 110 |   |   |   |   |   |

… (10 more rows in the original file)

**Sheet: Where carriers came from**

| Where carriers came from, October 2025 to October 11, 2026 |   |   |
|---|---|---|
| Model estimate: middle and 90% range. Accounts for swabs that missed carriers. |   |   |
| Residents | Bluff | River |
| Already carrying it when records start (or out on a trip then) | 16 (12 to 19) | 3 (1 to 5) |
| Picked it up in the building | 36 (30 to 43) | 11 (6 to 18) |
| Arrived with it from Lakebluff | 10 (7 to 13) | 5 (3 to 7) |
| Arrived with it from somewhere else | 2 (0 to 4) | 14 (9 to 20) |
| Picked it up on a hospital trip | 1 (0 to 4) | 0 (0 to 2) |
| Share of new carriers who caught it here | 74% (64% to 83%) | 36% (20% to 54%) |
| Share of new carriers who arrived from Lakebluff with it | 20% (14% to 27%) | 16% (10% to 24%) |
| Before and after the June bundle | Bluff | River |
| Pickups per month, Oct 1 to Jun 7 | 2.9 (2.3 to 3.6) | 1.0 (0.5 to 1.6) |
| Pickups per month, Jun 8 on | 2.9 (1.9 to 3.9) | 0.5 (0.2 to 1.4) |
| Change in spread after June 8, both wings, like for like | 0.90 times (0.47 to 1.63, 95%) | 1.00 = no change |
| Chance spread fell by half or more | 3% |   |
| Chance spread went up or stayed the same | 37% |   |
| Carriers and the sign on the door, since the first survey | Bluff | River |
| Share of carrier-days with a sign up | 73% | 63% |
| Share of carrier-days after the sign came down | 16% | 11% |

**Sheet: All mixes**

| Every mix of the options |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|

… (the rest is in the original file)

## MBC\_Cauris\_winter\_plan\_memo.docx

[Open the file](output/MBC_Cauris_winter_plan_memo.docx) · Word document, 204 KB

**Memo**

**To:** Randy Ellis, Chief Operating Officer, and Dr. Sharon Sanders, Medical Director, through Samantha Jacobs, Infection Prevention  
**From:** Noah Wilson, Biostatistics, Harborline Reference Laboratories  
**Date:** October 21, 2026  
**Subject:** C. auris winter plan: what to fund, and what to expect

#### The short answer

- **Fund the dedicated carrier team on Bluff, and stop taking residents off precautions after one negative swab.** Together they should cut new pickups on Bluff (residents catching it in the building) from about 12 to about 6 this winter. Average cost is \$124,000 of the \$150,000.

- **That will not get you under 10% on March 30, and nothing on the sheet will.** Expect about 25%, against about 30% with nothing new. Every option has less than a 1 in 100 chance of getting under 10%.

- **On Bluff it is mostly spreading in the building. On River it is mostly walking in the door.**

- **We see no sign that the June bundle cut spread.** Please do not print that new in-house cases are down by half.

**Percent Detected on building surveys: so far, and what we project through March 30**

(picture)

#### Is it spreading here, or walking in?

We fitted a transmission model to every stay, swab and precaution day since October 2025. It allows for swabs that miss carriers and works out where each carrier most likely got it. The table covers residents who became carriers, or arrived as one, in the past year.

| **Wing** | **Caught it in the building** | **Arrived with it from Lakebluff** | **Arrived with it from elsewhere, or caught it on a hospital trip** | **Share caught here** |
|----------|-------------------------------|------------------------------------|---------------------------------------------------------------------|-----------------------|
| Bluff    | 36 (30 to 43)                 | 10 (7 to 13)                       | 3 (0 to 6)                                                          | 74% (64% to 83%)      |
| River    | 11 (6 to 18)                  | 5 (3 to 7)                         | 14 (9 to 20)                                                        | 36% (20% to 54%)      |

**Lakebluff.** Randy is right that more than half of Bluff's new residents come from there (42 of 70), and about 1 in 4 or 5 arrives carrying it. But they account for only about 1 in 5 of Bluff's new carriers. A winter pause would keep out about 5 carriers and prevent about 1 pickup in the building, for \$265,000 in lost margin. It does nothing about the 20 known carriers already living on Bluff.

#### Did the June bundle work?

Not that we can see. Like for like, spread since June 8 has run at 0.9 times the earlier rate, and the records fit anything from about half to about one and a half times the old rate. Bluff had about 3 true pickups a month before the bundle and about 3 a month after. The Monthly tab fell for two other reasons:

- **Fewer surveys.** You moved from every other week to monthly two weeks before the bundle started. March to May had 41 in-house cases from 7 surveys. July to September had 20 from 3. That is 5.9 per survey before and 6.7 after.

- **Repeat counting.** 52 of the 119 in-house cases ever logged are residents already counted once, "cleared" by a negative swab, then found again.

**In-house cases on the Monthly tab: how many were new people, and how many surveys went looking** (first survey month, October 2025, not shown)

(picture)

The new wipes probably did little: the Q-128 label makes no C. auris claim. Hand hygiene did improve, and the newsletter can say so: "Hand hygiene on our units rose from 61% in April to 84% in July, and since May we have been screening new arrivals for C. auris."

#### Residents are not clearing it

Dr. Sanders, this is the finding I would most like you to weigh. One swab misses about 1 carrier in 5, so a single negative means little. Of 58 cleared cases where the resident was swabbed again, **57 tested Detected again**, and the odds of a positive swab do not fade even six months on. On October 11, 20 of Bluff's 32 residents had tested Detected at some point, and only 13 had a sign on the door.

The rule change is simple: once Detected, a resident is on precautions whenever they are in the building. The list would jump from about 15 to 20 or more in the first week of November. I know that means more gowns and slower therapy, and the cost is real. But the team only works on residents who are on the list, so without the rule change the team prevents about 3 pickups and with it about 6.

#### What to spend the \$150,000 on

| **Option, November 2 to March 31**                   | **Average cost\***                  | **New pickups prevented, both wings** | **March 30 survey**  |
|------------------------------------------------------|-------------------------------------|---------------------------------------|----------------------|
| **Dedicated team on Bluff + rule change (the plan)** | **\$124,000**                       | **5.9**                               | **25% (16% to 37%)** |
| Rule change + upgraded cleaning, both wings          | \$86,000                            | 4.2                                   | 27% (17% to 39%)     |
| Dedicated team alone                                 | \$116,000                           | 3.2                                   | 27% (17% to 39%)     |
| Upgraded cleaning alone, both wings                  | \$77,000                            | 2.9                                   | 28% (18% to 39%)     |
| Rule change alone                                    | \$17,000                            | 1.5                                   | 29% (18% to 40%)     |
| Pause Lakebluff                                      | \$5,000, plus \$265,000 lost margin | 1.1                                   | 27% (17% to 39%)     |
| Every-other-week surveys, both wings                 | \$30,000                            | 0.2                                   | 30% (19% to 41%)     |
| Precautions from the door                            | \$12,000                            | 0.1                                   | 30% (19% to 41%)     |
| CHG bathing                                          | \$46,000                            | No evidence                           | 30% (19% to 41%)     |
| Nothing new                                          | \$7,000                             | 0                                     | 30% (19% to 41%)     |

*\*Includes precaution days above October's headcount of 15, which run about \$7,000 even with nothing new.*

- **The plan:** \$109,344 for the team from November 16, plus about \$15,000 in extra precaution days. The total should land between \$113,000 and \$138,000. Hold the other \$26,000 or so for those days. If spending is on track after January 26, use \$13,806 of it for upgraded cleaning on Bluff in February and March.

- **CHG baths:** the 44% is for MRSA and VRE in adult ICUs. The quote's only C. auris figure is a test-tube result, and the regional group gives no bathing estimate. I counted it as zero. If the 44% did hold for C. auris, baths would prevent about as much as the plan for less money, so good evidence on residents would be worth a second look.

- **More surveys alone** do almost nothing. Under today's rule each extra round takes down nearly as many signs as it puts up. Added to the plan, they prevent less than one more pickup. (Harborline sells these swabs. The plan buys no extra ones.)

- **If the agency cannot staff the team,** fall back to the rule change plus cleaning on both wings, about \$86,000.

#### Why 10% is out of reach

About 1 in 3 residents in the building today is a known carrier, carriage lasts, and Bluff residents stay for months. If all spread stopped on November 2, the March survey would still read about 20%. I would ask corporate to judge the winter on first-time positives on Bluff, described below.

#### What to look for on January 26

**The building percentage will not tell you.** Expect about 27% (18% to 38%) if the plan is working and about 30% (20% to 41%) if it is not. October's 25% was also a lucky low: swabs missed 8 of 20 known carriers on Bluff, when about 4 would be usual. November may bounce to 30% with nothing having gone wrong.

**Count first-time positives on Bluff instead:** residents Detected for the first time ever who had an earlier Not Detected swab here. Add up everything collected from November 30 through January 26.

| **First-time positives on Bluff** | **What it means**                            | **Chance if working** | **Chance if not** |
|-----------------------------------|----------------------------------------------|-----------------------|-------------------|
| 2 or fewer                        | Good sign                                    | 33%                   | 8%                |
| 3 to 6                            | Cannot tell. Keep going                      | 57%                   | 53%               |
| 7 or more                         | Warning. Check team assignments and gown use | 10%                   | 39%               |

One survey may not settle it. You will know sooner from the floor: is the aide there every shift, do the team's aides have only residents on precautions, and does every known carrier have a sign up?

#### What I need from you, and what could change this

- **Randy:** approve the agency contract by the end of October so the team starts November 16, and pull the newsletter line this month. The team's money ends March 31, and carriers will still be here.

- **Dr. Sanders and Sam:** change the clearing rule in IP-017, section 3, effective November 2, and put past positives still in the building back on the list. I did not have state health department guidance, so please check the change against it.

- **Jerry:** ask whether the Q-128 contract lets you swap to a product with a C. auris claim for everyday wipes.

- **Sam:** send the January exports and we will rerun the model.

The effects of the team, gowns and cleaning are regional planning figures, not measured in your building. If the team only manages the low end of its range (60%), it prevents about 3 Bluff pickups, not 6, and the rule change with cleaning on both wings does at least as well for less. As a check, we fitted the model only on data through June, and the next four surveys all fell inside its predicted ranges. Ranges in this memo are 90% ranges. Every input, source and judgment call is in the workbook.
