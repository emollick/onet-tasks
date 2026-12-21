# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## forecast.py

[Open the file](output/forecast.py) · Python code, 28 KB

```
#!/usr/bin/env python3
"""
One Coenties Plaza (job 26-017): forecast of occupant response and movement.

Usage:   python3 forecast.py <folder with the Tillary files> <folder for outputs> [runs]
Needs:   numpy, pandas, scipy, openpyxl. numba is optional but makes it about 100x faster.

Steps    1 occupancy    2 choice models (who leaves, when, which stair)    3 movement model
         4 checks against drills and past incidents    5 forecast with ranges    6 CSV outputs
Every CSV written here is reproduced as a sheet (or part of one) in the workbook.
Times are minutes. t = 0 is the alarm tone unless stated.
"""
import sys, os, json
import numpy as np, pandas as pd
from scipy.special import expit, gammaln
from scipy.optimize import minimize
try:
    from numba import njit
except ImportError:                                   # slow but identical results
    def njit(*a, **k): return a[0] if a and callable(a[0]) else (lambda f: f)

IN, OUT = sys.argv[1], sys.argv[2]
RUNS = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
SEED = 26017
os.makedirs(OUT, exist_ok=True)
f = lambda name: os.path.join(IN, name)

# --------------------------------------------------------------------------- 1. OCCUPANCY
FLOORS = [x for x in range(2, 31) if x != 16]          # 16 is mechanical
DARK = [25, 26]                                        # Hobart Lyle surrenders 31 Mar 2026
USE_TUE = ['2026-01-13', '2026-01-20', '2026-02-03']   # ordinary Tuesdays (6 Jan = holiday week, 27 Jan = storm)
AV_SEATS = {18: 214, 19: 222, 20: 218, 21: 186}        # Lawson e-mail, 9 Feb
AV_TUE = 0.87

ts = pd.read_csv(f('05_OCP_turnstiles_5Jan-6Feb2026.csv'))
am = ts[ts.interval_start < '11:00'].groupby(['home_floor', 'date'])[['entries', 'exits']].sum()
net = (am.entries - am.exits).unstack().fillna(0)      # in the building at 11:00 by turnstile
head = pd.read_excel(f('04_OCP_building_data.xlsx'), sheet_name='Guard headcount 3 Feb', header=2)
head = head[pd.to_numeric(head.Floor, errors='coerce').notna()].set_index('Floor')['People counted'].astype(float)
UPLIFT = head.sum() / net['2026-02-03'].sum()          # visitors / contractors who never badge
occ = {}
for fl in FLOORS:
    if fl in DARK: occ[fl] = 0.0
    elif fl in AV_SEATS: occ[fl] = AV_SEATS[fl] * AV_TUE * UPLIFT
    else: occ[fl] = net.loc[fl, USE_TUE].mean() * UPLIFT
OCC = np.array([occ[x] for x in FLOORS])

# warden on the floor on Tue 5 May 2026: certified, still employed, normally in on Tuesday
WARDEN = {2:1,3:1,4:0,5:1,6:1,7:0,8:1,9:1,10:0,11:1,12:1,13:0,14:1,15:1,17:1,18:0,19:0,20:0,21:0,
          22:0,23:1,24:1,25:0,26:0,27:0,28:1,29:0,30:0}

# --------------------------------------------------------------------------- 2. CHOICE MODELS
d = pd.read_excel(f('02_Portfolio_incident_floor_records.xlsx'), sheet_name='Records')
QUICK = ['TR-21-07', 'TR-22-09', 'TR-23-08']           # all-clear inside 5 min: counts cut short, not usable
ELEV_FIRST = {'OCP': 1, 'HEX': 0, 'MBP': 0, 'WHB': 1, 'BCT': 1}   # is the 'first' stair the one by the elevators?
d['elev'] = np.where(d.bldg.map(ELEV_FIRST) == 1, d.left_first_stair, d.left_second_stair)
d['live'] = (d.pa_type == 'LIVE') * 1.0
d['smoke'] = (d.smoke_or_odor == 'Y') * 1.0
d['warden'] = (d.warden_on_floor == 'Y') * 1.0
d['above'] = (d.floor > d.fire_floor) * 1.0
d['dist'] = (d.floor - d.fire_floor).abs() * 1.0
u = d[~d.incident.isin(QUICK)].reset_index(drop=True)

def glmm(x, cols):
    """Logistic model with normal incident (tau) and floor (omega) effects, Laplace approximation."""
    X = np.column_stack([np.ones(len(x))] + [x[c] for c in cols]); p = X.shape[1]
    inc = pd.factorize(x.incident)[0]; k = inc.max() + 1; n = len(x)
    Z = np.column_stack([X, np.eye(k)[inc], np.eye(n)])
    y, N = x.left_total.values.astype(float), x.occ_est.values.astype(float)
    cons = (gammaln(N + 1) - gammaln(y + 1) - gammaln(N - y + 1)).sum()
    def fit(ls):
        tau, om = np.exp(ls)
        P = np.r_[np.full(p, 1 / 25.), np.full(k, 1 / tau**2), np.full(n, 1 / om**2)]   # N(0,5) prior on coefs
        th = np.zeros(p + k + n)
        for _ in range(60):
            m = expit(Z @ th); H = (Z.T * (N * m * (1 - m))) @ Z + np.diag(P)
            st = np.linalg.solve(H, Z.T @ (y - N * m) - P * th); th += st
            if np.abs(st).max() < 1e-8: break
        eta = Z @ th
        ll = cons + (y * eta - N * np.logaddexp(0, eta)).sum() - .5 * (P * th**2).sum() + .5 * np.log(P).sum()
        ll -= .5 * np.linalg.slogdet(H)[1]
        ll += -.5 * (tau / .5)**2 - .5 * (om / .5)**2 + ls.sum()                       # half-normal(0.5) on sds
        return ll, th, H
    r = minimize(lambda s: -fit(s)[0], np.log([.2, .2]), method='Nelder-Mead')
    _, th, H = fit(r.x); V = np.linalg.inv(H)[:p, :p]
    return dict(names=['intercept'] + cols, b=th[:p], V=V, tau=np.exp(r.x[0]), omega=np.exp(r.x[1]), n=n, k=k,
                u=dict(zip(pd.factorize(x.incident)[1], th[p:p + k])))

STAY = u[u.told == 'STAY']; GO = u[u.told == 'GO']
mS = glmm(STAY, ['live', 'smoke', 'warden', 'above', 'dist'])
mG = glmm(GO, ['live', 'smoke', 'warden'])

def lnfit(x, cols):
    """ln(median time to stair door after the announcement starts): OLS; spread from t_90/t_50."""
    x = x[x.t_50.notna()]; X = np.column_stack([np.ones(len(x))] + [x[c] for c in cols]); y = np.log(x.t_50)
    b = np.linalg.lstsq(X, y, rcond=None)[0]; r = y - X @ b; s2 = (r**2).sum() / (len(x) - X.shape[1])
    sh = np.log(x.t_90 / x.t_50) / 1.28155
    return dict(names=['intercept'] + cols, b=b, V=s2 * np.linalg.inv(X.T @ X), s=np.sqrt(s2), shape=sh.mean(), n=len(x))
tS = lnfit(STAY, ['live', 'smoke', 'warden']); tG = lnfit(GO, ['live', 'smoke', 'warden'])

# stair choice: share using the stair by the elevators (Stair A at One Coenties)
u['named'] = np.where(u.stair_named.isna(), 'none', np.where(u.bldg == 'HEX', 'elevator', 'far'))
sc = u.groupby(['named', 'incident'])[['elev', 'left_total']].sum().reset_index(); sc['share'] = sc.elev / sc.left_total
SHARE_A = sc.groupby('named')[['elev', 'left_total']].sum().pipe(lambda g: g.elev / g.left_total).to_dict()
SHARE_SD = {'none': 0.10, 'far': 0.30, 'elevator': 0.30}   # logit sd. none: rounded up from incidents; named: judgement (2 and 1 incidents)

# clock times from the bound incident reports (file 03)
INC = pd.DataFrame([  # id, pa, alarm, announcement, engine, hose line, people reported in the standpipe stair above the fire
 ('TR-21-03','AUTO','10:22:40','10:23:07','10:28:28','10:33:28',19),('TR-21-07','AUTO','14:05:10','14:05:40',None,None,None),
 ('TR-21-11','LIVE','11:12:05','11:14:41','11:18:35','11:23:59',14),('TR-22-02','AUTO','15:31:20','15:31:56','15:37:44',None,None),
 ('TR-22-05','LIVE','09:48:30','09:51:42','09:53:12','09:58:12',227),('TR-22-09','AUTO','10:57:15','10:57:39',None,None,None),
 ('TR-23-01','LIVE','13:40:50','13:43:14','13:46:44','13:53:26',5),('TR-23-04','AUTO','11:26:35','11:27:05','11:31:23','11:39:59',6),
 ('TR-23-08','AUTO','16:02:00','16:02:33',None,None,None),('TR-23-10','LIVE','10:14:45','10:17:39','10:20:27',None,None),
 ('TR-24-03','LIVE','14:33:25','14:35:37','14:39:07','14:43:49',207),('TR-24-06','AUTO','09:36:10','09:36:49','09:41:10',None,None),
 ('TR-24-12','AUTO','11:51:55','11:52:25','11:57:07','12:04:07',12),('TR-25-05','LIVE','10:40:30','10:43:18','10:46:36',None,None)],
 columns=['incident','pa','alarm','announce','engine','hose','in_stair_above'])
mins = lambda a, b: (pd.to_timedelta(b) - pd.to_timedelta(a)).dt.total_seconds() / 60
INC['announce_delay'] = mins(INC.alarm, INC.announce)
INC['engine_min'] = mins(INC.alarm, INC.engine); INC['hose_min'] = mins(INC.alarm, INC.hose)
DELAY = INC.groupby('pa').announce_delay.agg(['mean', 'std']).to_dict('index')
ATT_M, ATT_S = INC.hose_min.mean(), INC.hose_min.std()

# --------------------------------------------------------------------------- 3. MOVEMENT MODEL
# stair flow: plateau of the three drills (minute 4 until the stair starts to run dry)
plate = []
for yr in (2023, 2024, 2025):
    g = pd.read_excel(f('06_OCP_drill_records_2023-2025.xlsx'), sheet_name=f'D-{yr} minute counts')
    for s, c in (('A', g.columns[1]), ('B', g.columns[2])):
        v = g[c].values; full = np.where(v >= 28)[0]; w = v[full[0] + 1:full[-1]]
        plate.append((f'D-{yr}', s, int(v.sum()), full[0] + 2, full[-1], w.mean(), w.std(ddof=1), int(np.nonzero(v)[0][-1] + 1)))
PLATE = pd.DataFrame(plate, columns=['drill', 'stair', 'people', 'plateau_from_min', 'plateau_to_min', 'per_min', 'sd', 'last_min'])
FLOW = PLATE.per_min.mean()
UNITS = lambda fl: sum(18 / 12.5 if x == 16 else 1 for x in range(2, fl + 1))     # typical storeys to ground
T0 = np.mean([462 / UNITS(29), 471 / UNITS(30)])       # s per typical storey, empty stair (guards, 7:42 and 7:51)
NJAM = 2 * FLOW / 60 * 2 * T0                          # people per storey, standing; puts capacity at half the free speed

@njit(cache=False)
def simulate(floor, stair, tdoor, pace, flow, merge, tatt, fire, cross, t0, njam, rnd, tmax):
    """
    People walk down storey by storey. floor, stair (0=A,1=B), tdoor (s from alarm, arrival at stair door),
    pace (1 = guard on an empty stair; larger = slower. Slow walkers can be overtaken).
    Each storey of stair admits at most `flow` per minute and holds at most `njam`; when the landing is contested
    people from the floor get a share `merge` of places. At tatt (s; <0 = never) Stair A is taken from one floor
    below the fire upward: people in it above the fire floor step back onto the floor and cross to B in `cross` s.
    Returns time through door, time below the fire floor, time at street, and where each person was at tatt.
    where: 0 on floor, not yet in a stair; 1 stair A above fire; 2 stair B above fire; 3 below fire floor or out
    """
    n = len(floor); F = 36
    tin = np.full(n, -1.0); tbelow = np.full(n, -1.0); tout = np.full(n, -1.0)
    where = np.zeros(n, np.int64); at = np.zeros(n, np.int64)
    st = stair.copy(); fl = floor.copy(); td = tdoor.copy(); sent = np.zeros(n, np.int64)
    seg = np.zeros((2, F, n + 1), np.int32); sh = np.zeros((2, F), np.int64); se = np.zeros((2, F), np.int64)
    dq = np.zeros((2, F, n + 1), np.int32); dh = np.zeros((2, F), np.int64); de = np.zeros((2, F), np.int64)
    ready = np.zeros(n); cred = np.zeros((2, F)); order = np.argsort(td); io = 0; out = 0
    late = np.zeros(n, np.int32); nl = 0; il = 0; rk = 0; done = tatt < 0
    t = 0.0
    while out < n and t < tmax:
        if (not done) and t >= tatt:                    # firefighters take Stair A
            done = True
            for i in range(n):
                where[i] = 3 if tbelow[i] >= 0 else (0 if tin[i] < 0 else (1 if st[i] == 0 else 2))
                at[i] = fl[i]
            lst = np.zeros(n, np.int32); m = 0
            for s in range(fire + 1, 34):
                for q in range(sh[0, s], se[0, s]): lst[m] = seg[0, s, q]; m += 1
                sh[0, s] = se[0, s]
            for q in range(m):
                i = lst[q]; sent[i] = 1; st[i] = 1; td[i] = t + cross; late[nl] = i; nl += 1
            for s in range(fire - 1, 34):               # people queued at A doors on affected floors walk to B
                for q in range(dh[0, s], de[0, s]):
                    i = dq[0, s, q]; st[i] = 1; td[i] = t + cross; late[nl] = i; nl += 1
                dh[0, s] = de[0, s]
            for i in range(n):
                if tin[i] < 0 and td[i] > t and fl[i] >= fire - 1: st[i] = 1
        while io < n and td[order[io]] <= t and sent[order[io]] == 0:
            i = order[io]; io += 1
            dq[st[i], fl[i], de[st[i], fl[i]]] = i; de[st[i], fl[i]] += 1
        while io < n and sent[order[io]] == 1: io += 1
        while il < nl and td[late[il]] <= t:
            i = late[il]; il += 1
            dq[st[i], fl[i], de[st[i], fl[i]]] = i; de[st[i], fl[i]] += 1
        for k in range(2):
            c = min(cred[k, 1], 1.0) + flow / 60         # discharge to street
            if c >= 1 and se[k, 2] > sh[k, 2] and ready[seg[k, 2, sh[k, 2]]] <= t:
                i = seg[k, 2, sh[k, 2]]; sh[k, 2] += 1; tout[i] = t; out += 1; c -= 1
                if tbelow[i] < 0: tbelow[i] = t
            cred[k, 1] = c
            for s in range(2, 34):
                c = min(cred[k, s], 1.0) + flow / 60; size = 1.44 if s == 16 else 1.0
                if c >= 1 and se[k, s] - sh[k, s] < njam * size:
                    a = s < 33 and se[k, s + 1] > sh[k, s + 1] and ready[seg[k, s + 1, sh[k, s + 1]]] <= t
                    b = de[k, s] > dh[k, s]
                    if a and b:
                        rk = (rk + 1) % len(rnd)
                        if rnd[rk] < merge: a = False
                        else: b = False
                    if a or b:
                        if a: i = seg[k, s + 1, sh[k, s + 1]]; sh[k, s + 1] += 1
                        else:
                            i = dq[k, s, dh[k, s]]; dh[k, s] += 1
                            if tin[i] < 0: tin[i] = t
                        load = min((se[k, s] - sh[k, s]) / (njam * size), 0.5)
                        ready[i] = t + t0 * size * max(pace[i], 1 / (1 - load))
                        q = se[k, s]                     # keep each storey in order of who reaches its foot first
                        while q > sh[k, s] and ready[seg[k, s, q - 1]] > ready[i]: seg[k, s, q] = seg[k, s, q - 1]; q -= 1
                        seg[k, s, q] = i; se[k, s] += 1; fl[i] = s; c -= 1
                        if s <= fire and tbelow[i] < 0 and (a or s < fire): tbelow[i] = t
                        if s == fire and b: tbelow[i] = t
                cred[k, s] = c
        t += 1.0
    return tin / 60, tbelow / 60, tout / 60, where, at, sent

PACE_SD, LAG = 0.0, 0.0                                # set by calibration to the drills, section 4
def sim(fl, st, td, flow=FLOW, merge=.5, tatt=-1., fire=0, cross=2., rng=None, pace_z=None):
    rng = rng or np.random.default_rng(1); rnd = rng.random(20011)
    z = rng.standard_normal(len(fl)) if pace_z is None else pace_z
    o = simulate(np.asarray(fl, np.int64), np.asarray(st, np.int64), np.asarray(td) * 60., np.clip(1.15 * np.exp(PACE_SD * z), 1., 5.), flow, merge,
                    tatt * 60. if tatt >= 0 else -1., fire, cross * 60., T0, NJAM, rnd, 6 * 3600.)
    return o[0], o[1], o[2] + LAG, *o[3:]

# --------------------------------------------------------------------------- 4. CHECKS
rng = np.random.default_rng(SEED)
drill = pd.read_excel(f('06_OCP_drill_records_2023-2025.xlsx'), sheet_name='Summary').dropna(subset=['Start'])
DR = {}
for _, r in drill.iterrows():
    obs = pd.read_excel(f('06_OCP_drill_records_2023-2025.xlsx'), sheet_name=f'{r.Drill} minute counts')
    DR[r.Drill] = (int(r['People who left']), r.iloc[6], r.iloc[7], obs.iloc[:, 1:].sum(axis=1).cumsum().values, PLATE[PLATE.drill == r.Drill].set_index('stair').people)
def drill_check():
    out = []
    for k, (n, m50, m90, tot, pa) in DR.items():
        g = np.random.default_rng(7); w = net[USE_TUE].mean(axis=1); res = []
        st = (np.arange(n) >= n * pa['A'] / pa.sum()).astype(int); q = lambda p: int(np.argmax(tot >= p * tot[-1]) + 1) - .5   # mid-minute
        for rep in range(20):
            fl = g.choice(w.index.values, n, p=(w / w.sum()).values)
            o = sim(fl, st, m50 * np.exp(np.log(m90 / m50) / 1.2816 * g.standard_normal(n)), rng=g)[2]; res.append(np.r_[np.quantile(o, [.5, .9]), o.max()])
        m = np.mean(res, 0); out.append((k, n, q(.5), m[0], q(.9), m[1], q(1), m[2]))
    return np.array([x[2:] for x in out]), out
best = None
for sd in np.arange(0, .61, .05):                      # spread of walking pace that gives the drills' 90%-to-last tail
    PACE_SD = sd; v, _ = drill_check(); gap = ((v[:, 4] - v[:, 2]) - (v[:, 5] - v[:, 3])).mean()
    if best is None or abs(gap) < abs(best[0]): best = (gap, sd)
PACE_SD = best[1]; v, _ = drill_check(); LAG = float(np.mean([v[:, 0] - v[:, 1], v[:, 2] - v[:, 3]]))   # start-up and walk to street
chk = [tuple(round(x, 1) if isinstance(x, float) else x for x in r) for r in drill_check()[1]]
CHK1 = pd.DataFrame(chk, columns=['drill', 'people', 'half out, counted', 'half out, model', '90% out, counted', '90% out, model', 'last out, counted', 'last out, model'])

PIPE = {'TR-21-03': 0, 'TR-21-11': 0, 'TR-22-05': 0, 'TR-23-01': 0, 'TR-23-04': 0, 'TR-24-03': 1, 'TR-24-12': 0}  # 0 = first stair has the line
bt = []
for inc, s in PIPE.items():
    g = d[d.incident == inc]; c = INC[INC.incident == inc].iloc[0]; res = []
    for rep in range(40):
        fl, st, td = [], [], []
        for r in g.itertuples():
            if r.left_total == 0: continue
            m = r.t_50 if r.t_50 == r.t_50 else 4.5; sh = np.log(r.t_90 / r.t_50) / 1.2816 if r.t_50 == r.t_50 else .53
            k = [r.left_first_stair, r.left_second_stair]
            fl += [r.floor] * r.left_total; st += [0 if s == 0 else 1] * k[0] + [1 if s == 0 else 0] * k[1]
            td += list(c.announce_delay + m * np.exp(sh * rng.standard_normal(r.left_total)))
        w = sim(fl, st, td, tatt=c.hose_min, fire=int(g.fire_floor.iloc[0]), rng=rng)[3]; res.append((w == 1).sum())
    bt.append((inc, g.bldg.iloc[0], int(g.fire_floor.iloc[0]), 'elevator side' if (s == 0) == bool(ELEV_FIRST[g.bldg.iloc[0]]) else 'far side',
               g.stair_named.iloc[0] if isinstance(g.stair_named.iloc[0], str) else 'none', round(c.hose_min, 1), int(c.in_stair_above), round(np.mean(res)), int(np.min(res)), int(np.max(res))))
CHK2 = pd.DataFrame(bt, columns=['incident', 'building', 'fire floor', 'hose line stair', 'stair named', 'hose line (min)', 'reported in that stair above the fire', 'model mean', 'model low', 'model high'])

# --------------------------------------------------------------------------- 5. FORECAST
FA = np.array(FLOORS); W = np.array([WARDEN[x] for x in FLOORS]); NF = len(FLOORS)
EVENTS = {1: 19, 2: 7}
PROT = {'1': dict(live=0, go=lambda F: (F, F + 1), named='none'),
        '2B': dict(live=1, go=lambda F: (F - 1, F, F + 1, F + 2), named='far'),
        '2A': dict(live=1, go=lambda F: (F - 1, F, F + 1, F + 2), named='elevator'),
        '3': dict(live=0, go=lambda F: tuple(FLOORS), named='none')}
CASES = [(e, p, 0) for e in EVENTS for p in ('1', '2B', '3', '2A')] + [(e, '2B', 1) for e in EVENTS]   # last pair: warden on every floor

def design(F, p, allw):
    go = np.isin(FA, p['go'](F)); smoke = ((FA >= F) & (FA <= F + 5)) * 1.; w = np.ones(NF) if allw else W
    one = np.ones(NF); L = one * p['live']
    XS = np.column_stack([one, L, smoke, w, (FA > F) * 1., np.abs(FA - F)]); XG = np.column_stack([one, L, smoke, w])
    return go, smoke, XS, XG

def draw(rng):
    """one set of uncertain inputs, shared by all cases in a run so that protocols are compared like for like"""
    z = rng.standard_normal
    att = np.clip(AV_TUE + .04 * z(), .7, .97); day = 1 + .05 * z(); up = UPLIFT + .02 * z()
    mean = np.array([0 if x in DARK else AV_SEATS[x] * att * up if x in AV_SEATS else occ[x] / UPLIFT * up * day for x in FLOORS])
    n = np.maximum(0, np.round(mean + np.where(np.isin(FA, list(AV_SEATS)), np.sqrt(mean * .13), 1.1 * np.sqrt(mean)) * z(NF))).astype(int)
    N = n.sum()
    return dict(n=n, bS=rng.multivariate_normal(mS['b'], mS['V']), bG=rng.multivariate_normal(mG['b'], mG['V']),
        uS=z(), uG=z(), e=z(NF), cS=rng.multivariate_normal(tS['b'], tS['V']), cG=rng.multivariate_normal(tG['b'], tG['V']), et=z(NF),
        delay={'0': max(.3, DELAY['AUTO']['mean'] + DELAY['AUTO']['std'] * z()), '1': max(1., DELAY['LIVE']['mean'] + DELAY['LIVE']['std'] * z())},
        att=np.clip(ATT_M + ATT_S * z(), 8.5, 16), us={k: z() for k in ('none', 'far', 'elevator')}, flow=FLOW * (1 + .03 * z()), merge=rng.uniform(.35, .65), cross=rng.uniform(1, 3),
        U=rng.random(N), V=rng.random(N), T=z(N), pz=z(N), seed=int(rng.integers(1 << 31)))

def run(case, D, share=None, closed=True, stay_model=None, go_p=None):
    e, pn, allw = case; F = EVENTS[e]; p = PROT[pn]; go, smoke, XS, XG = design(F, p, allw)
    prob = np.where(go, expit(XG @ D['bG'] + mG['tau'] * D['uG'] + mG['omega'] * D['e']), expit(XS @ (D['bS'] if stay_model is None else stay_model) + mS['tau'] * D['uS'] + mS['omega'] * D['e']))
    if go_p and pn == '3': prob = np.full(NF, go_p)
    med = np.where(go, np.exp(XG @ D['cG'] + tG['s'] * D['et']), np.exp(XS[:, :4] @ D['cS'] + tS['s'] * D['et'])); shp = np.where(go, tG['shape'], tS['shape'])
    ix = np.repeat(np.arange(NF), D['n']); leave = D['U'] < prob[ix]
    q = share if share and pn == '2B' else SHARE_A[p['named']]
    lo = np.log(q / (1 - q)) + SHARE_SD[p['named']] * D['us'][p['named']]
    st = (D['V'] >= expit(lo)).astype(int); td = D['delay'][str(p['live'])] + med[ix] * np.exp(shp[ix] * D['T'])
    i = np.where(leave)[0]; fl = FA[ix[i]]
    tin, tb, to, wh, at, sent = sim(fl, st[i], td[i], D['flow'], D['merge'], D['att'] if closed else -1., F, D['cross'], np.random.default_rng(D['seed']), D['pz'][i])
    left = np.bincount(ix[i], minlength=NF); G = go[ix[i]]; up = FA >= F
    stayup = (D['n'] - left)[up].sum()                        # on the fire floor or above and never leave
    lastin = lambda x: tin[fl == x].max() if (fl == x).any() else 0.
    r = dict(occ=D['n'].sum(), leave=len(i), told_leave=G.sum(), told_not=D['n'][go].sum() - G.sum(), stay_leave=(~G).sum(), stay_stay=D['n'][~go].sum() - (~G).sum(),
             vac_fire=lastin(F), vac_above=lastin(F + 1), vac_fire90=np.quantile(tin[fl == F], .9),
             t50=np.quantile(to, .5), t90=np.quantile(to, .9), t100=to.max(), attack=D['att'],
             not_below=stayup + (wh != 3).sum() - ((wh == 0) & (fl < F)).sum(),
             nb_staying=stayup, nb_waiting=((wh == 0) & (fl >= F)).sum(), nb_A=(wh == 1).sum(), nb_B=(wh == 2).sum(),
             fire_floor_left=(D['n'] - left)[FA == F].sum() + ((wh == 0) & (fl == F)).sum(),
             stay_rate=(~G).sum() / max(1, D['n'][~go].sum()), share_A=1 - st[i].mean(), in_stairs_above=((wh == 1) | (wh == 2)).sum(), moved_A_to_B=((wh != 3) & (st[i] == 0) & (fl >= F - 1)).sum(),
             out_at_attack=((to >= 0) & (to <= D['att'])).sum(), still_moving_60=(to > 60).sum())
    whereA = np.bincount(at[wh == 1], minlength=31)[FLOORS]; whereB = np.bincount(at[wh == 2], minlength=31)[FLOORS]
    wait = np.bincount(fl[wh == 0], minlength=31)[FLOORS]
    byfloor = np.column_stack([D['n'], left, D['n'] - left, wait, whereA, whereB]).astype(float)
    grid = np.arange(0, 121); curve = (to[None, :] <= grid[:, None]).sum(1)
    return r, byfloor, curve

rows, bf, cv = [], {c: 0. for c in CASES}, {c: [] for c in CASES}
rng = np.random.default_rng(SEED)
for k in range(RUNS):
    D = draw(rng)
    for c in CASES:
        r, b, v = run(c, D); r.update(run=k, event=c[0], protocol=c[1], all_wardens=c[2]); rows.append(r); bf[c] = bf[c] + b; cv[c].append(v)
R = pd.DataFrame(rows)

# one-at-a-time sensitivity tests (median of the runs)
mS2 = glmm(STAY, ['live', 'smoke', 'warden']); b2 = np.r_[mS2['b'], 0, 0]
def setd(**k): return lambda D: {**D, **k}
TESTS = [('Base case', None, {}), ('Nobody heeds the named stair (69% still use A)', None, dict(share=SHARE_A['none'])),
    ('Three in four use B when told to', None, dict(share=.25)), ('Live announcement not until 5 min', lambda D: {**D, 'delay': {**D['delay'], '1': 5.}}, {}),
    ('Hose line at 8.5 min', setd(att=8.5), {}), ('Hose line at 16 min', setd(att=16.), {}),
    ('Told-to-stay floors leave more readily (upper 5%)', setd(uS=1.645), {}), ('Told-to-stay floors leave less readily (lower 5%)', setd(uS=-1.645), {}),
    ('Choice model without height/distance from fire', None, dict(stay_model=b2)), ('95% leave under Protocol 3', None, dict(go_p=.95)),
    ('Stair flow 10% lower', lambda D: {**D, 'flow': D['flow'] * .9}, {}), ('Stair A never closed to occupants', None, dict(closed=False)),
    ('Trained warden on every floor', 'W', {}), ('Averill Point attendance about 95%', 'AV', {})]
sens = []
for name, g, kw in TESTS:
    rg = np.random.default_rng(99); keep = AV_TUE
    if g == 'AV': AV_TUE = .97
    for k in range(min(RUNS, 300)):
        D = draw(rg); D = g(D) if callable(g) else D
        for e in EVENTS:
            for pn in ('1', '2B', '3'):
                r = run((e, pn, int(g == 'W')), D, **kw)[0]; sens.append((name, e, pn, *[r[x] for x in ('stay_leave', 'not_below', 'nb_A', 'nb_B', 'vac_fire', 't90', 't100')]))
    AV_TUE = keep
SENS = pd.DataFrame(sens, columns=['test', 'event', 'protocol', 'stay_leave', 'not_below', 'nb_A', 'nb_B', 'vac_fire', 't90', 't100']).groupby(['test', 'event', 'protocol'], sort=False).median().reset_index()
SENS.to_csv(f'{OUT}/sensitivity.csv', index=False)

# central inputs, both stairs open throughout: the case the workbook's own spreadsheet calculation can be compared with
oc = []
for c in CASES[:8]:
    if c[1] == '2A': continue
    for k in range(30):
        g = np.random.default_rng(k); n = np.round(OCC).astype(int); N = n.sum()
        D = dict(n=n, bS=mS['b'], bG=mG['b'], uS=0, uG=0, e=np.zeros(NF), cS=tS['b'], cG=tG['b'], et=np.zeros(NF), delay={'0': DELAY['AUTO']['mean'], '1': DELAY['LIVE']['mean']},
                 att=ATT_M, us=dict(none=0, far=0, elevator=0), flow=FLOW, merge=.5, cross=2., U=g.random(N), V=g.random(N), T=g.standard_normal(N), pz=g.standard_normal(N), seed=k)
        r = run(c, D, closed=False)[0]; oc.append((c[0], c[1], r['leave'], r['t50'], r['t90'], r['t100']))
pd.DataFrame(oc, columns=['event', 'protocol', 'leave', 't50', 't90', 't100']).groupby(['event', 'protocol']).mean().reset_index().to_csv(f'{OUT}/open_stairs_central.csv', index=False)

# supplementary: everyone walks out, both stairs open throughout and evenly used (best case for "how long to empty")
full = []
for k in range(min(RUNS, 300)):
    D = draw(rng); ix = np.repeat(np.arange(NF), D['n']); go, sm, XS, XG = design(19, PROT['3'], 0)
    med = np.exp(tG['b'][0]); td = D['delay']['0'] + med * np.exp(tG['shape'] * D['T'])
    full.append(sim(FA[ix], (D['V'] < .5).astype(int), td, D['flow'], D['merge'], rng=np.random.default_rng(k))[2].max())

# --------------------------------------------------------------------------- 6. OUTPUTS
KEY = ['event', 'protocol', 'all_wardens']; num = [c for c in R.columns if c not in KEY + ['run']]
S = R.groupby(KEY)[num].quantile([.5, .05, .95]).rename_axis(KEY + ['q']).reset_index(); S.to_csv(f'{OUT}/summary.csv', index=False)
R.to_csv(f'{OUT}/runs.csv', index=False)
pd.concat([pd.DataFrame(bf[c] / RUNS, columns=['people', 'leave', 'stay', 'still_on_floor_will_leave', 'stair_A', 'stair_B']).assign(floor=FLOORS, event=c[0], protocol=c[1], all_wardens=c[2]) for c in CASES]).to_csv(f'{OUT}/byfloor.csv', index=False)
pd.concat([pd.DataFrame(np.quantile(np.array(cv[c]), [.5, .05, .95], axis=0).T, columns=['mid', 'low', 'high']).assign(minute=np.arange(121), event=c[0], protocol=c[1], all_wardens=c[2]) for c in CASES]).to_csv(f'{OUT}/curves.csv', index=False)
CHK1.to_csv(f'{OUT}/check_drills.csv', index=False); CHK2.to_csv(f'{OUT}/check_incidents.csv', index=False)
PLATE.to_csv(f'{OUT}/drill_flow.csv', index=False); INC.to_csv(f'{OUT}/clock.csv', index=False); sc.to_csv(f'{OUT}/stair_choice.csv', index=False)
P = R[R.all_wardens == 0].pivot(index='run', columns=['event', 'protocol']); cmp = []
for e in EVENTS:
    for v in ('not_below', 'nb_A', 'in_stairs_above', 'nb_waiting', 'stay_leave', 'leave', 'vac_fire', 'vac_above', 't100', 't90'):
        for o in ('1', '3', '2A'):
            x = P[v][e]['2B'] - P[v][e][o]; cmp.append((e, v, f'2B minus {o}', x.median(), x.quantile(.05), x.quantile(.95), (x < 0).mean()))
pd.DataFrame(cmp, columns=['event', 'measure', 'comparison', 'median', 'low', 'high', 'share of runs where 2B is lower']).to_csv(f'{OUT}/comparisons.csv', index=False)
mod = {k: dict(names=m['names'], b=list(m['b']), se=list(np.sqrt(np.diag(m['V']))), V=m['V'].tolist(), **{q: float(m[q]) for q in ('tau', 'omega', 's', 'shape', 'n', 'k') if q in m}) for k, m in dict(stay=mS, go=mG, tstay=tS, tgo=tG).items()}
json.dump(dict(models=mod, share_A=SHARE_A, delay=DELAY, attack=[ATT_M, ATT_S], flow=FLOW, pace_sd=PACE_SD, street_lag=LAG, T0=T0, NJAM=NJAM, uplift=UPLIFT, occ=occ, runs=RUNS,
               full_even=list(np.quantile(full, [.5, .05, .95])), incident_effects=mS['u']), open(f'{OUT}/parameters.json', 'w'), indent=1, default=float)
pd.set_option('display.width', 250, 'display.max_columns', 40)
print(json.dumps({k: v for k, v in json.load(open(f'{OUT}/parameters.json')).items() if k not in ('models', 'occ')}, indent=0))
for k, m in mod.items(): print(k, dict(zip(m['names'], zip(np.round(m['b'], 3), np.round(m['se'], 3)))), {q: round(m[q], 3) for q in m if q in ('tau', 'omega', 's', 'shape')})
print(PLATE, CHK1, CHK2, sep='\n')
print(S[S.q == .5].round(1).T.to_string()); print(pd.DataFrame(cmp).round(2).to_string())
```

## Memo\_to\_Heather\_Rios.docx

[Open the file](output/Memo_to_Heather_Rios.docx) · Word document, 102 KB

**To:** Heather Rios, Tillary Realty Partners  
**From:** Corliss Vance Associates, job 26-017  
**Date:** 20 February 2026, for your meeting with Igor Meyer and Kwame Lawson on the 24th

#### Our advice

1.  **Adopt Protocol 2**, the live announcement that tells four floors to leave.

2.  **Name Stair B.** Do not name Stair A. If B cannot be named, keep Protocol 1, because naming A does worse on most counts than what you have now.

3.  **Stop saying 18 minutes.** If everyone were told to leave in a real fire, expect 45 minutes to an hour.

4.  **Get wardens trained before Averill Point moves in on 20 April.** The first class now booked is 9 June.

This advice assumes that people told to stay can safely stay. That is for Emeka Thompson's smoke study, which we have not seen. If it shows otherwise, the advice has to be looked at again.

#### What we expect people to do

We forecast two fires on an ordinary Tuesday in May, at 11:00, each too large for an extinguisher. About 2,700 people will be in the building, up from the 2,286 the guards counted on 3 February. Averill Point puts about 780 people on floors that hold 240 today. Firefighters should be ready to attack about 12 minutes after the alarm (likely range 10 to 14). Ranges in brackets are where we expect the real figure to fall nine times in ten.

[TABLE]

People who need help on the stairs are not in these times. In past fires the last of them came out 28 to 47 minutes after the alarm.

**People caught in the stairs above the fire when firefighters start, about 12 minutes in**

(picture)

#### Why Stair B

Only Stair A has the connection for firefighters' hoses. In all seven Tillary fires that needed a hose line, firefighters took the stair with the connection and people were turned out of it. At Hanover Exchange in March 2024 the announcement named the stair everyone knew. Firefighters then took that stair, and 207 people above the fire were sent back onto floors and across to the other one.

Igor is right that A is the stair people know. With no stair named, about seven in ten use it. After two fires at Whitehall Slip where the less familiar stair was named, about six in ten used that one. So expect four in ten to take A regardless. That is still enough to keep most people out of the firefighters' way.

#### Points likely to come up on the 24th

**Igor: a live voice makes more people walk out.** His figures are right, 22 percent after the recording and 35 percent after a live message. They do not compare like with like. All three false alarms that ended within five minutes used the recording, and nearly every floor with smoke had a live message. Leave out those false alarms, and on floors with no smoke 30 percent left after the recording and 15 percent after a live voice. With smoke it was 65 and 59 percent. A live message starts about two minutes later, but people told to leave then move faster, so the fire floor empties no later.

**Kwame: our people will want to be out.** If the fire is on 19, Protocol 2 tells all four Averill Point floors to leave. Telling everyone to leave would slow them down: the stairs fill, and floor 19 takes about 16 minutes to empty instead of 12. If the fire is on 7, Protocol 3 gets only about 140 more people below it before firefighters start, and leaves about 970 in the stairs above it. Protocol 2 leaves about 200.

#### What to say in place of 18 minutes

The 2019 study assumed each stair passes 90 people a minute. Your own three drills show 37. On that figure alone the building takes about 35 minutes to empty today and over 40 once Averill Point is in. In a fire it takes longer, because firefighters take one of the two stairs: 43 minutes with a fire on 19 and 51 with a fire on 7, and up to 58, for people who can walk down unaided. You could say:

> *"If everyone were told to leave during a fire, we would expect it to take 45 minutes to an hour. Our plan does not depend on that. The floors nearest the fire are told to leave first, and we expect people to be off the fire floor and the one above in about 10 to 15 minutes. Anyone who needs help on the stairs may take longer."*

#### What Protocol 2 costs

- **Someone at the microphone.** A trained director or deputy has to be able to reach the command center and speak within about three minutes. If it takes five, the number caught in Stair A with a fire on 19 goes from about 10 to about 70.

- **Two to three minutes of alarm with no instructions.** The recording starts in half a minute.

- **Two more floors disrupted each time.** With a fire on 19, about 350 more people are told to leave and do.

- **More people above the fire when firefighters start**, about 80 to 90 more than today, because more of them do as they are told and stay. They are on their floors, not in the stairs.

- **A busy Stair B.** With a fire on 19, about 150 people are still in it above the fire at 12 minutes, and nine in ten leavers are out about two minutes later than today.

We were given no prices, so we cannot put a dollar figure on staffing or training.

#### How sure we are

- **Very sure** that Protocol 3 puts the most people in the wrong stair, and that naming B beats naming A. Both held in practically every one of 2,000 runs with the inputs varied. The same method, tried on the seven past fires, gave 253 people caught in the stair where 227 were reported, 193 where 207 were, and small numbers where the reports had small numbers.

- **Fairly sure** that Protocol 2 beats Protocol 1. It rests on people heeding "Stair B", which we can judge from only two fires, both in another building. If nobody heeded it, the gain over Protocol 1 would vanish with a fire on 19 and shrink with a fire on 7.

- **Least sure** of exact headcounts. Averill Point's floors will be fuller than any in your records, and only one past incident told a whole building to leave.

#### To settle before 20 April

- **Wardens.** On a Tuesday in May, 12 of the 26 occupied floors will have no trained warden, including all four Averill Point floors. Please look for another instructor. With a warden on every floor, a fifth to nearly a third fewer people would leave against instructions.

- **Who speaks.** Igor to name a director or deputy for every shift, and to practice the live message.

- **People who need help.** We know of seven. One person on the register (AR-14) has lost their buddy, and Averill Point's two need adding. Five of the seven people helped out in past incidents were not on the register.

- **The wording.** Not our task, but tenants at Whitehall Slip said nobody told them why that stair was chosen. Whoever writes the message should know.

## OCP\_occupant\_forecast.xlsx

[Open the file](output/OCP_occupant_forecast.xlsx) · Excel workbook, 209 KB

**Sheet: Read me**

| One Coenties Plaza: occupant response forecast |   |
|---|---|
| Corliss Vance Associates, job 26-017. 20 February 2026. For checking by James Moore. |   |
| Sheet | What is in it |
| Results | The results table: all six cases, with ranges. Start here. |
| Assumptions | Assumptions, data problems, limits. |
| Inputs | Every input with its source. |
| Occupancy | People by floor at 11:00 on 5 May. |
| Wardens | Who is trained and present on the day; people needing help. |
| Records | Tillary's 276 floor records, recoded. |
| Choice models | Who leaves and when: coefficients, fit against data, and Igor Meyer's 22% and 35%. |
| Stair choice | Which stair people use, with and without one named. |
| Clock times | Announcement, engine and hose-line times. |
| People by floor | Live calculation of who leaves, floor by floor, for the six cases. |
| Where they are | Location by floor of everyone above the fire at the attack. |
| Movement curves | People in the street by minute (script output). |
| Movement check | The queue calculation in plain formulas, to check the script. |
| Checks | Model against drills, past fires and the 2019 study. |
| Protocol comparison | How often Protocol 2 (B) beats each alternative. |
| Sensitivity | What would change the answer. |
| Script summary | Full numerical output behind Results. |
| Live: Inputs, Occupancy, Wardens, Choice models section 5 and 6, People by floor, Movement check. |   |
| From forecast.py (values): model coefficients, Script summary (and so Results), Where they are, Movement curves, Protocol comparison, Sensitivity, checks B and C. |   |
| To rerun: python3 forecast.py &lt;input folder&gt; &lt;output folder&gt; 2000. About two minutes with numba installed; far longer without. The random seed is fixed, so it returns these numbers. |   |
| Model in brief: each person is given a decision, a delay and a stair from the choice models, then walks down storey by storey through a stair that passes 36.7 people a minute, until firefighters take Stair A from one floor below the fire upward. Repeated with every input redrawn. |   |

**Sheet: Results**

| Forecast: two fires, three protocols, Tuesday 5 May 2026, alarm at 11:00 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Time is minutes after the alarm tone. Large figure = middle value (median of the runs); beneath it, the range we expect nine times in ten. Protocol 2 is forecast with Stair B named (recommended, shaded). The two right-hand columns show Protocol 2 with Stair A named, for comparison. |   |   |   |   |   |   |   |   |
|   | Event 1: fire on 19 |   |   | Event 2: fire on 7 |   |   | If Stair A is named instead |   |
|   | Protocol 1 (in force) | Protocol 2, Stair B named | Protocol 3 (all leave) | Protocol 1 (in force) | Protocol 2, Stair B named | Protocol 3 (all leave) | Event 1, Protocol 2 | Event 2, Protocol 2 |
| 1. People in the building (by floor: table below) |   |   |   |   |   |   |   |   |
| People in the building at 11:00 | 2726 | 2726 | 2726 | 2726 | 2726 | 2726 | 2726 | 2726 |
|   | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 | 2,522 to 2,926 |
| 2. Who leaves |   |   |   |   |   |   |   |   |
| People who leave | 1128 | 1048 | 2239 | 1067 | 883 | 2209 | 1048 | 883 |
|   | 946 to 1,346 | 925 to 1,197 | 1,972 to 2,491 | 852 to 1,321 | 738 to 1,064 | 1,916 to 2,476 | 925 to 1,197 | 738 to 1,064 |
| Told to leave, and leave | 341 | 696 | 2239 | 207 | 414 | 2209 | 696 | 414 |
|   | 289 to 384 | 618 to 768 | 1,972 to 2,491 | 172 to 243 | 357 to 468 | 1,916 to 2,476 | 618 to 768 | 357 to 468 |
| Told to leave, do not | 67 | 84 | 480 | 30 | 29 | 509.5 | 84 | 29 |
|   | 39 to 112 | 49 to 138 | 311 to 715 | 16 to 51 | 15 to 51 | 324 to 765 | 49 to 138 | 15 to 51 |
| Told to stay, leave anyway | 789.5 | 353 | n/a | 862 | 469 | n/a | 353 | 469 |
|   | 615 to 1,005 | 256 to 480 | all told to leave | 651 to 1,105 | 340 to 635 | all told to leave | 256 to 480 | 340 to 635 |
| 3. Clearing the floors, last person who is going to leave (min) |   |   |   |   |   |   |   |   |
| Fire floor: last leaver off the floor (min) | 12.8667 | 11.5667 | 15.5333 | 11.5167 | 9.0333 | 11.5417 | 15.6667 | 9.7 |
|   | 9 to 20 | 9 to 15 | 11 to 21 | 8 to 19 | 7 to 13 | 8 to 19 | 12 to 19 | 8 to 14 |
| Floor above: last leaver off the floor (min) | 13.7833 | 13.3 | 18.5 | 10.1667 | 8.8 | 10.35 | 19.9917 | 10.675 |
|   | 9 to 21 | 10 to 17 | 13 to 23 | 7 to 17 | 7 to 12 | 7 to 17 | 17 to 24 | 8 to 17 |
| 4. Reaching the street (min) |   |   |   |   |   |   |   |   |
| Half of leavers in the street (min) | 16.9197 | 18.9863 | 19.4697 | 13.5947 | 13.2488 | 19.603 | 20.503 | 15.6363 |
|   | 16 to 18 | 18 to 20 | 18 to 21 | 12 to 15 | 12 to 15 | 17 to 23 | 19 to 22 | 14 to 18 |
| 90% of leavers in the street (min) | 25.7197 | 27.6805 | 32.4463 | 24.6863 | 21.3847 | 43.503 | 32.3297 | 26.1613 |
|   | 24 to 28 | 25 to 31 | 30 to 36 | 21 to 29 | 18 to 26 | 37 to 50 | 29 to 35 | 23 to 30 |
| Last walking leaver in the street (min) | 38.503 | 36.053 | 42.5113 | 38.8447 | 35.9697 | 50.7697 | 40.353 | 36.053 |
|   | 33 to 52 | 31 to 46 | 37 to 49 | 32 to 53 | 30 to 48 | 43 to 58 | 36 to 48 | 30 to 48 |
| 5. When firefighters take Stair A and begin their attack |   |   |   |   |   |   |   |   |
| Firefighters take Stair A (min) | 11.6205 | 11.6205 | 11.6205 | 11.6205 | 11.6205 | 11.6205 | 11.6205 | 11.6205 |
|   | 10 to 14 | 10 to 14 | 10 to 14 | 10 to 14 | 10 to 14 | 10 to 14 | 10 to 14 | 10 to 14 |
| At that moment: not yet below the fire floor | 540 | 623 | 664 | 1685 | 1771 | 1627 | 776 | 1906 |
|   | 423 to 658 | 468 to 780 | 492 to 781 | 1,492 to 1,882 | 1,587 to 1,980 | 1,392 to 1,874 | 647 to 894 | 1,712 to 2,099 |
| on the floors, not going to leave | 341 | 377.5 | 184 | 1316 | 1527 | 438 | 377.5 | 1527 |
|   | 265 to 421 | 314 to 448 | 117 to 276 | 1,098 to 1,517 | 1,350 to 1,687 | 277 to 654 | 314 to 448 | 1,350 to 1,687 |
| on the floors, going to leave but not yet in a stair | 30 | 59.5 | 175 | 56 | 46 | 207 | 213 | 52 |
|   | 8 to 112 | 6 to 177 | 14 to 276 | 23 to 120 | 18 to 114 | 26 to 403 | 95 to 313 | 19 to 164 |
| in Stair A above the fire (have to turn back) | 154.5 | 11 | 294 | 254.5 | 51 | 770 | 184 | 298 |
|   | 63 to 215 | 2 to 124 | 243 to 329 | 117 to 407 | 24 to 105 | 715 to 811 | 150 to 216 | 172 to 409 |
| in Stair B above the fire | 6 | 147 | 4 | 51 | 136 | 204 | 3 | 20 |
|   | 1 to 15 | 52 to 188 | 1 to 21 | 23 to 96 | 43 to 270 | 101 to 317 | 0 to 9 | 8 to 41 |
| of all these, still on the fire floor itself | 36 | 25 | 68 | 20 | 11 | 20 | 66 | 12 |
|   | 19 to 61 | 10 to 66 | 29 to 105 | 10 to 36 | 4 to 21 | 10 to 36 | 19 to 106 | 4 to 23 |
| Times are for people who can walk down unaided. Seven people known to need help will be in the building on the day (Wardens sheet); in past incidents the last assisted person came out 28 to 47 minutes after the alarm. |   |   |   |   |   |   |   |   |
| Parts are medians, so they do not add exactly to their totals. The Where they are sheet gives averages by floor, which do add. |   |   |   |   |   |   |   |   |
| Assumes the fire, the hose line and the all-clear are as in file 01, and that people told to stay can safely do so. That last point is for the smoke study (26-017B), not this forecast. |   |   |   |   |   |   |   |   |
| By floor: people at 11:00, and how many of them leave (live central values) |   |   |   |   |   |   |   |   |
| Floor | E1, Protocol 1 | E1, Protocol 2 (B) | E1, Protocol 3 | E2, Protocol 1 | E2, Protocol 2 (B) | E2, Protocol 3 | People at 11:00 | Warden on 5 May |
| 30 | 18.11 | 10.5952 | 36.5476 | 12.0214 | 6.4993 | 36.5476 | 48.8736 | NO WARDEN |
| 29 | 15.8118 | 9.3216 | 30.9454 | 10.561 | 5.7421 | 30.9454 | 41.382 | NO WARDEN |
| 28 | 16.5704 | 8.7931 | 66.2329 | 10.1559 | 5.1337 | 66.2329 | 77.0562 | covered |
| 27 | 35.0141 | 20.9691 | 64.5585 | 23.6855 | 13.0308 | 64.5585 | 86.3315 | NO WARDEN |
| 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | dark |
| 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | dark |
| 24 | 59.1025 | 42.8256 | 81.5807 | 13.9121 | 7.1307 | 76.6585 | 89.1854 | covered |
| 23 | 65.3619 | 47.7867 | 88.7598 | 15.7756 | 8.1167 | 83.4044 | 97.0337 | covered |
| 22 | 70.7775 | 59.8025 | 70.9063 | 27.5566 | 15.6612 | 63.2246 | 84.5478 | NO WARDEN |
| 21 | 146.12 | 157.604 | 145.241 | 58.3333 | 33.3856 | 129.506 | 173.184 | NO WARDEN |
| 20 | 170.229 | 184.718 | 170.229 | 70.6173 | 40.7069 | 151.787 | 202.979 | NO WARDEN |
| 19 | 173.352 | 188.107 | 173.352 | 74.237 | 43.1082 | 154.572 | 206.703 | NO WARDEN |

… (18 more rows in the original file)

**Sheet: Assumptions**

| Assumptions, data problems and limits |   |   |   |
|---|---|---|---|
|   | Item | What we did and why | Which way it could be wrong |
| 1 | Wardens on 5 May | Only certified people still in post and normally in on Tuesdays count. Twelve of 26 occupied floors have none, including all four Averill Point floors. No class before 9 June. | Nominees may help untrained. Effect not in the data. |
| 2 | Drills not used for behaviour | 98 to 99% left in drills announced ten days ahead. In the one real incident where every floor was told to leave, 74% (no warden) to 85% (warden) of people on floors without smoke left. Drills used for stair flow only. | None expected |
| 3 | Three false alarms excluded | TR-21-07, TR-22-09 and TR-23-08 ended in under five minutes. The design events have no all-clear for two hours. | None expected |
| 4 | People who leave later | Past counts stop at the all-clear, 11 to 58 min. We assume nobody else decides to leave in the rest of the two hours. | More told-to-stay people could leave, late |
| 5 | Leaving before a live message | Cameras count from the announcement, not the tone. Any who left in the two to three minutes of silence before a live message are not recorded, so are not forecast. | Protocol 2: slightly more leavers, earlier |
| 6 | Smoke | As file 01: fire floor and five above. No change in behaviour after the hose line lets smoke into Stair A. | More leave if smoke spreads wider |
| 7 | Recorded message, smoke, told to stay | Only two such floors in the record (59% and 81% left). Protocol 1 floors with smoke rely on the model combining separate effects. | Either way |
| 8 | Live message, no smoke, told to leave | No such floor in the record. Used for the floor below the fire in Protocol 2. | Either way |
| 9 | All floors told to leave | One incident only (TR-24-06, no smoke above 3). Protocol 3 departures rest on it. A test at 95% leaving makes Protocol 3 worse, not better. | More may leave |
| 10 | Averill Point floors | 162 to 193 staff expected per floor plus visitors. The fullest floor in the record had 150. Behaviour assumed the same as other tenants. | Either way |
| 11 | Named stair | Compliance from three incidents in two other buildings. Wide spread used. Stair B named: 61% use it. Stair A named: 84% use it. | Either way; see Sensitivity |
| 12 | Attack begins | Taken as the moment the hose line is stretched and firefighters take the stair: 9.7 to 13.4 min in seven fires. Connection is on the floor below the fire. | Earlier leaves more people above |
| 13 | People turned out of Stair A | Step onto the nearest floor, cross, and continue down Stair B. Doors unlock on alarm on all floors (file 04). | Some may stop or stay |
| 14 | Firefighters on the stairs | No loss of stair flow from crews walking up Stair A before the hose line, or in Stair B. | Slightly slow |
| 15 | People needing help | Counted in the building but not in the walking times. Seven known; expect others not registered. | Last person later |
| 16 | Growth in attendance | January and February Tuesdays taken as typical of May. Drill-day headcounts rose 12 to 15% a year but are not comparable. | Slightly more people |
| 17 | Smoke study (26-017B) | Not reviewed. We have assumed people told to stay can stay. If floors above the fire cannot be held safely for two hours the recommendation must be looked at again. | Could change the answer |
| 18 | Costs | No cost figures in the folder. Costs are given as people, minutes and staffing. |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Cream cells are inputs. Formula cells pick them up throughout the workbook. The ranges and the stair-queue results come from forecast.py, which reads the same source files, so changing a cell here does not change them. |   |   |   |
| Input | Value | Spread (sd) | Source and basis |
| Averill Point attendance, Tuesday | 0.87 | 0.04 | Lawson e-mail 9 Feb: swipes at Broad Street, Oct to Jan. Share of assigned staff on the floor at 11:00. Spread is our judgement. |
| People counted by guards, 3 Feb | 2286 |   | File 04, guard walk-through 10:50 to 11:10, everyone seen. |
| People by turnstile, 3 Feb 11:00 | 2136 |   | File 05, entries less exits before 11:00. |
| Uplift for visitors and contractors who do not badge | 1.0702 | 0.02 | Applied to every floor. Averill Point: "about what any floor gets". |
| Stair flow, people per minute per stair | 36.6712 | 1.1001 | Plateau of the three drills, both stairs. The 2019 study assumed 90. |
| Empty-stair walking time, seconds per storey | 16.1217 |   | Guards timed 7:42 from 29 and 7:51 from 30. Floor 16 counts as 1.44 storeys (18 ft 0 in). |
| Most people who can stand in one storey of stair | 39.4134 |   | Derived: puts the measured flow at half the empty-stair speed. Gives about 32 s per storey in a crowd, against 30 measured by guards 3 and 4. |
| Walking pace spread (sd of log) | 0.35 |   | Fitted so the model reproduces the slow tail of the three drills. |
| Start-up and walk to street (min) | 1.1697 |   | Fitted to the half-out and 90%-out times of the three drills. Added to every street arrival. |
| Recorded announcement starts, min after tone | 0.5188 | 0.0799 | File 03, 8 incidents. |
| Live announcement starts, min after tone | 2.6833 | 0.3601 | File 03, 6 incidents, 2.2 to 3.2 min. |
| Firefighters take the stair, min after tone | 11.5714 | 1.3149 | File 03, the 7 incidents with a hose line. Drawn between 8.5 and 16 min. Taken as "firefighters begin their attack". |
| Share of leavers using Stair A, no stair named | 0.6933 | 0.1 | 8 incidents. Spread on logit scale. |
| Share using Stair A, Stair B named | 0.3865 | 0.3 | 2 incidents, both Whitehall Slip, far stair named. Spread is our judgement. |
| Share using Stair A, Stair A named | 0.8378 | 0.3 | 1 incident, Hanover Exchange, elevator-side stair named. Spread is our judgement. |
| Place in a contested landing given to people from the floor | 0.5 |   | Not measured. Drawn between 0.35 and 0.65. |
| Time to leave Stair A and cross to Stair B (min) | 2 |   | Not measured. Drawn between 1 and 3. |
| Design event | Event 1 | Event 2 |   |
| Fire floor | 19 | 7 | File 01 rev B. Smoke on the fire floor and the five floors above it only. |
| Protocol | Announcement | Floors told to leave | Stair named and other notes |
| 1 | Recorded | Fire floor and 1 above | None |
| 2 (B named) | Live | 1 below to 2 above | Stair B. The form of Protocol 2 we recommend. |
| 3 | Recorded | All | None |
| 2 (A named) | Live | 1 below to 2 above | Stair A. Run for comparison because Igor Meyer proposed it. |

**Sheet: Occupancy**

| People in the building at 11:00, Tuesday 5 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Turnstile entries less exits before 11:00, by home floor. Three ordinary Tuesdays are averaged and raised to match what guards saw. 6 Jan (return from holidays) and 27 Jan (storm: 272 in the building on Monday 26th) are shown but not used. |   |   |   |   |   |   |   |   |   |   |   |   |
| Floor | 13 Jan | 20 Jan | 3 Feb | 6 Jan, not used | 27 Jan, not used | Mean of three | Guard count 3 Feb | Assigned seats (Averill) | Attendance | Forecast 5 May | Today (3 Feb) | Note |
| 2 | 91 | 77 | 93 | 74 | 47 | 87 | 100 |   |   | 93.1096 | 100 |   |
| 3 | 86 | 88 | 89 | 84 | 54 | 87.6667 | 93 |   |   | 93.823 | 93 |   |
| 4 | 86 | 77 | 66 | 59 | 39 | 76.3333 | 72 |   |   | 81.6938 | 72 |   |
| 5 | 80 | 82 | 79 | 84 | 68 | 80.3333 | 84 |   |   | 85.9747 | 84 |   |
| 6 | 85 | 80 | 96 | 68 | 40 | 87 | 104 |   |   | 93.1096 | 104 |   |
| 7 | 112 | 99 | 120 | 98 | 53 | 110.333 | 128 |   |   | 118.082 | 128 |   |
| 8 | 119 | 127 | 92 | 89 | 68 | 112.667 | 97 |   |   | 120.579 | 97 |   |
| 9 | 111 | 100 | 106 | 73 | 54 | 105.667 | 113 |   |   | 113.087 | 113 |   |
| 10 | 84 | 79 | 70 | 66 | 43 | 77.6667 | 74 |   |   | 83.1208 | 74 |   |
| 11 | 81 | 80 | 63 | 65 | 50 | 74.6667 | 69 |   |   | 79.9101 | 69 |   |
| 12 | 83 | 89 | 73 | 83 | 51 | 81.6667 | 79 |   |   | 87.4017 | 79 |   |
| 13 | 86 | 73 | 64 | 73 | 52 | 74.3333 | 70 |   |   | 79.5534 | 70 |   |
| 14 | 105 | 108 | 102 | 84 | 60 | 105 | 109 |   |   | 112.374 | 109 |   |
| 15 | 88 | 120 | 92 | 81 | 58 | 100 | 98 |   |   | 107.022 | 98 |   |
| 17 | 71 | 60 | 62 | 64 | 37 | 64.3333 | 66 |   |   | 68.8511 | 66 |   |
| 18 | 49 | 63 | 61 | 48 | 25 | 57.6667 | 66 | 214 | 0.87 | 199.254 | 66 | Averill Point from 20 Apr. Turnstile counts are the outgoing tenant. |
| 19 | 60 | 54 | 60 | 56 | 28 | 58 | 61 | 222 | 0.87 | 206.703 | 61 | Averill Point from 20 Apr. Turnstile counts are the outgoing tenant. |
| 20 | 61 | 51 | 53 | 47 | 30 | 55 | 56 | 218 | 0.87 | 202.979 | 56 | Averill Point from 20 Apr. Turnstile counts are the outgoing tenant. |
| 21 | 52 | 55 | 53 | 71 | 30 | 53.3333 | 57 | 186 | 0.87 | 173.184 | 57 | Averill Point from 20 Apr. Turnstile counts are the outgoing tenant. |
| 22 | 69 | 76 | 92 | 97 | 45 | 79 | 99 |   |   | 84.5478 | 99 |   |
| 23 | 85 | 92 | 95 | 68 | 53 | 90.6667 | 102 |   |   | 97.0337 | 102 |   |
| 24 | 74 | 81 | 95 | 67 | 34 | 83.3333 | 103 |   |   | 89.1854 | 103 |   |
| 25 | 65 | 76 | 64 | 50 | 41 | 68.3333 | 68 |   |   | 0 | 68 | Hobart Lyle leaves 31 Mar; floor dark until at least Q4. |
| 26 | 74 | 68 | 62 | 61 | 48 | 68 | 69 |   |   | 0 | 69 | Hobart Lyle leaves 31 Mar; floor dark until at least Q4. |
| 27 | 76 | 93 | 73 | 77 | 54 | 80.6667 | 76 |   |   | 86.3315 | 76 |   |
| 28 | 72 | 76 | 68 | 56 | 36 | 72 | 73 |   |   | 77.0562 | 73 |   |
| 29 | 37 | 39 | 40 | 46 | 25 | 38.6667 | 44 |   |   | 41.382 | 44 |   |
| 30 | 46 | 38 | 53 | 36 | 18 | 45.6667 | 56 |   |   | 48.8736 | 56 |   |
| Total | 2188 | 2201 | 2136 | 1925 | 1241 | 2175 | 2286 | 840 |   | 2724.22 | 2286 |   |
| Floors 18-21 before and after Averill Point |   |   |   |   |   |   | 240 |   |   | 782.12 |   |   |
| Floor 16 is mechanical. In the runs each floor varies from day to day and the building total by about 5 percent either way. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wardens**

| Trained wardens on the floor, Tuesday 5 May 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the roster dated 2 Feb. A floor counts as covered if at least one warden or deputy is still employed here, still certified and normally in on Tuesdays. Averill Point's eight nominees are not trained until 9 June. |   |   |   |   |   |   |   |   |   |   |
| Floor | Name | Employer | Role | In Tue | Still here 5 May | Certified 5 May | Roster note | Floor | Covered 5 May | Reading |
| 2 | D. Ivers | Larkmead Insurance Brokerage | Warden | 1 | 1 | 1 |   | 2 | 1 | covered |
| 2 | P. Dobbs | Larkmead Insurance Brokerage | Deputy | 1 | 1 | 1 |   | 3 | 1 | covered |
| 3 | B. Hadley | Larkmead Insurance Brokerage | Warden | 1 | 1 | 1 |   | 4 | 0 | NO WARDEN |
| 3 | V. Fitch | Larkmead Insurance Brokerage | Deputy | 1 | 1 | 1 |   | 5 | 1 | covered |
| 4 | F. Navarro | Ostrander &amp; Leigh LLP | Warden | 1 | 0 | 1 | Left the firm 16 Jan 2026, not replaced | 6 | 1 | covered |
| 4 | T. Quigley | Ostrander &amp; Leigh LLP | Deputy | 0 | 1 | 1 |   | 7 | 0 | NO WARDEN |
| 5 | Y. Kemp | Ostrander &amp; Leigh LLP | Warden | 1 | 1 | 1 |   | 8 | 1 | covered |
| 5 | S. Rasool | Ostrander &amp; Leigh LLP | Deputy | 1 | 1 | 1 |   | 9 | 1 | covered |
| 6 | C. Huang | Ostrander &amp; Leigh LLP | Warden | 1 | 1 | 1 |   | 10 | 0 | NO WARDEN |
| 6 | G. Castellano | Ostrander &amp; Leigh LLP | Deputy | 1 | 1 | 1 |   | 11 | 1 | covered |
| 7 | J. Okafor | Pellham Data Services | Warden | 1 | 0 | 1 | On leave until 1 Sep 2026 | 12 | 1 | covered |
| 7 | M. Lopez | Pellham Data Services | Deputy | 0 | 1 | 1 |   | 13 | 0 | NO WARDEN |
| 8 | D. Cho | Pellham Data Services | Warden | 1 | 1 | 1 |   | 14 | 1 | covered |
| 8 | J. Ekholm | Pellham Data Services | Deputy | 1 | 1 | 1 |   | 15 | 1 | covered |
| 9 | M. Tran | Pellham Data Services | Warden | 1 | 1 | 1 |   | 17 | 1 | covered |
| 9 | T. Lindqvist | Pellham Data Services | Deputy | 1 | 1 | 1 |   | 18 | 0 | NO WARDEN |
| 10 | N. Gunn | Small suites (9 tenants) | Warden | 0 | 1 | 1 |   | 19 | 0 | NO WARDEN |
| 10 | P. Mbeki | Small suites (9 tenants) | Deputy | 0 | 1 | 1 |   | 20 | 0 | NO WARDEN |
| 11 | P. Delacroix | Brightwater Benefit Funds | Warden | 0 | 1 | 1 |   | 21 | 0 | NO WARDEN |
| 11 | B. Farrugia | Brightwater Benefit Funds | Deputy | 1 | 1 | 1 |   | 22 | 0 | NO WARDEN |
| 12 | V. Eng | Brightwater Benefit Funds | Warden | 0 | 1 | 1 |   | 23 | 1 | covered |
| 12 | H. Whitlock | Brightwater Benefit Funds | Deputy | 1 | 1 | 1 |   | 24 | 1 | covered |
| 13 | J. Nolan | Brightwater Benefit Funds | Warden | 0 | 1 | 1 |   | 25 | 0 | dark |
| 13 | B. Ortega | Brightwater Benefit Funds | Deputy | 0 | 1 | 1 |   | 26 | 0 | dark |
| 14 | M. Iqbal | Coll Rusk Architects | Warden | 1 | 1 | 1 |   | 27 | 0 | NO WARDEN |
| 14 | Y. Ulrich | Coll Rusk Architects | Deputy | 1 | 1 | 1 |   | 28 | 1 | covered |
| 15 | G. Mercer | Coll Rusk Architects | Warden | 1 | 1 | 1 |   | 29 | 0 | NO WARDEN |
| 15 | L. Pruitt | Coll Rusk Architects | Deputy | 1 | 1 | 1 |   | 30 | 0 | NO WARDEN |
| 17 | S. Barden | Dunmore Shipping Agency | Warden | 1 | 1 | 1 |   |   |   |   |
| 17 | H. Vega | Dunmore Shipping Agency | Deputy | 1 | 1 | 1 |   | Occupied floors covered |   | 14 |
| 18 | F. Jarvis | Fenwick Marsh Publishing | Warden | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb | Occupied, no warden |   | 12 |
| 18 | R. Pham | Fenwick Marsh Publishing | Deputy | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 19 | V. Yarrow | Fenwick Marsh Publishing | Warden | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 19 | M. Abreu | Fenwick Marsh Publishing | Deputy | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 20 | F. Zielinski | Fenwick Marsh Publishing | Warden | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 20 | G. Kowal | Fenwick Marsh Publishing | Deputy | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 21 | H. Xu | Fenwick Marsh Publishing | Warden | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 21 | Y. Joshi | Fenwick Marsh Publishing | Deputy | 1 | 0 | 1 | Fenwick Marsh, leaves with tenant 28 Feb |   |   |   |
| 22 | A. Sandoval | Kestrel Reinsurance | Warden | 1 | 0 | 1 | Resigned, last day 27 Mar 2026 |   |   |   |
| 22 | J. Gallo | Kestrel Reinsurance | Deputy | 0 | 1 | 1 |   |   |   |   |
| 23 | A. Ivers | Kestrel Reinsurance | Warden | 0 | 1 | 1 |   |   |   |   |
| 23 | T. Dobbs | Kestrel Reinsurance | Deputy | 1 | 1 | 1 |   |   |   |   |
| 24 | M. Hadley | Kestrel Reinsurance | Warden | 0 | 1 | 1 |   |   |   |   |
| 24 | V. Fitch | Kestrel Reinsurance | Deputy | 1 | 1 | 1 |   |   |   |   |
| 25 | T. Navarro | Hobart Lyle Media | Warden | 1 | 0 | 1 | Hobart Lyle, leaves with tenant 31 Mar |   |   |   |
| 26 | E. Quigley | Hobart Lyle Media | Warden | 1 | 0 | 1 | Hobart Lyle, leaves with tenant 31 Mar |   |   |   |
| 27 | A. Kemp | Tidewater Advisory | Warden | 0 | 1 | 1 |   |   |   |   |
| 27 | L. Rasool | Tidewater Advisory | Deputy | 1 | 1 | 0 | Certificate lapsed Nov 2025, declined refresher |   |   |   |
| 28 | T. Huang | Tidewater Advisory | Warden | 0 | 1 | 1 |   |   |   |   |
| 28 | T. Castellano | Tidewater Advisory | Deputy | 1 | 1 | 1 |   |   |   |   |
| 29 | M. Okafor | Marchbank Capital | Warden | 0 | 1 | 1 |   |   |   |   |
| 29 | J. Lopez | Marchbank Capital | Deputy | 0 | 1 | 1 |   |   |   |   |
| 30 | R. Cho | Marchbank Capital | Warden | 0 | 1 | 1 |   |   |   |   |
| 30 | K. Ekholm | Marchbank Capital | Deputy | 0 | 1 | 1 |   |   |   |   |
| "V. Fitch" is listed by Larkmead (3) and by Kestrel (24). Treated as two people. If one person, floor 24 has no warden on the day; B. Hadley still covers 3. |   |   |   |   |   |   |   |   |   |   |
| Ref | Floor | Need | Buddy | Here on 5 May? |   |   |   |   |   |   |
| AR-03 | 5 | Wheelchair | Yes | Yes |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Records**

| Past incidents: 276 floor records with the codes used in the models |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to O are Tillary's (file 02). Columns P to V are ours. "Used" = 0 for the three false alarms with an all-clear within five minutes: people had no time to leave, so those counts say nothing about a fire with no all-clear. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| incident | bldg | floor | fire\_floor | occ\_est | told | pa\_type | stair\_named | smoke\_or\_odor | warden\_on\_floor | left\_total | left\_first\_stair | left\_second\_stair | t\_50 | t\_90 | Used |
| TR-21-03 | WHB | 2 | 9 | 74 | STAY | AUTO |   | N | Y | 18 | 10 | 8 | 4.9 | 8.7 | 1 |
| TR-21-03 | WHB | 3 | 9 | 53 | STAY | AUTO |   | N | Y | 12 | 8 | 4 | 4.8 | 9.2 | 1 |
| TR-21-03 | WHB | 4 | 9 | 60 | STAY | AUTO |   | N | N | 27 | 17 | 10 | 6.3 | 14.8 | 1 |
| TR-21-03 | WHB | 5 | 9 | 72 | STAY | AUTO |   | N | N | 41 | 28 | 13 | 7.3 | 15 | 1 |
| TR-21-03 | WHB | 6 | 9 | 56 | STAY | AUTO |   | N | Y | 13 | 11 | 2 | 4.2 | 10.7 | 1 |
| TR-21-03 | WHB | 7 | 9 | 54 | STAY | AUTO |   | N | N | 23 | 18 | 5 | 6.1 | 11.7 | 1 |
| TR-21-03 | WHB | 8 | 9 | 40 | STAY | AUTO |   | N | N | 20 | 13 | 7 | 8.2 | 14.4 | 1 |
| TR-21-03 | WHB | 9 | 9 | 62 | GO | AUTO |   | Y | N | 53 | 37 | 16 | 2.9 | 7 | 1 |
| TR-21-03 | WHB | 10 | 9 | 49 | GO | AUTO |   | Y | N | 43 | 29 | 14 | 2.2 | 5.2 | 1 |
| TR-21-03 | WHB | 11 | 9 | 42 | STAY | AUTO |   | Y | N | 34 | 29 | 5 | 4 | 6.1 | 1 |
| TR-21-03 | WHB | 12 | 9 | 49 | STAY | AUTO |   | N | N | 29 | 20 | 9 | 5.4 | 10.6 | 1 |
| TR-21-03 | WHB | 13 | 9 | 66 | STAY | AUTO |   | N | N | 30 | 20 | 10 | 4.8 | 11.2 | 1 |
| TR-21-03 | WHB | 14 | 9 | 69 | STAY | AUTO |   | N | N | 28 | 17 | 11 | 4.7 | 10.2 | 1 |
| TR-21-03 | WHB | 15 | 9 | 67 | STAY | AUTO |   | N | Y | 23 | 18 | 5 | 5 | 10.7 | 1 |
| TR-21-03 | WHB | 16 | 9 | 61 | STAY | AUTO |   | N | Y | 17 | 14 | 3 | 5.9 | 11.1 | 1 |
| TR-21-03 | WHB | 17 | 9 | 40 | STAY | AUTO |   | N | Y | 13 | 10 | 3 | 5.9 | 9.8 | 1 |
| TR-21-03 | WHB | 18 | 9 | 72 | STAY | AUTO |   | N | N | 29 | 16 | 13 | 5.3 | 9.1 | 1 |
| TR-21-03 | WHB | 19 | 9 | 75 | STAY | AUTO |   | N | N | 28 | 20 | 8 | 4.5 | 12.1 | 1 |
| TR-21-03 | WHB | 20 | 9 | 57 | STAY | AUTO |   | N | N | 25 | 17 | 8 | 3.6 | 12.8 | 1 |
| TR-21-03 | WHB | 21 | 9 | 65 | STAY | AUTO |   | N | Y | 18 | 15 | 3 | 4.6 | 10.7 | 1 |
| TR-21-07 | HEX | 3 | 14 | 87 | STAY | AUTO |   | N | N | 8 | 4 | 4 | 2.2 | 2.8 | 0 |
| TR-21-07 | HEX | 4 | 14 | 106 | STAY | AUTO |   | N | Y | 7 | 3 | 4 | 2.1 | 2.7 | 0 |
| TR-21-07 | HEX | 5 | 14 | 59 | STAY | AUTO |   | N | N | 5 | 2 | 3 | 2.8 | 3.1 | 0 |
| TR-21-07 | HEX | 6 | 14 | 97 | STAY | AUTO |   | N | Y | 8 | 3 | 5 | 1.8 | 3.1 | 0 |
| TR-21-07 | HEX | 7 | 14 | 57 | STAY | AUTO |   | N | N | 7 | 2 | 5 | 2.3 | 2.8 | 0 |
| TR-21-07 | HEX | 8 | 14 | 60 | STAY | AUTO |   | N | Y | 0 | 0 | 0 |   |   | 0 |
| TR-21-07 | HEX | 9 | 14 | 47 | STAY | AUTO |   | N | Y | 5 | 2 | 3 | 2.7 | 2.8 | 0 |
| TR-21-07 | HEX | 10 | 14 | 80 | STAY | AUTO |   | N | N | 9 | 7 | 2 | 2.4 | 3 | 0 |
| TR-21-07 | HEX | 11 | 14 | 90 | STAY | AUTO |   | N | N | 10 | 3 | 7 | 1.7 | 2.9 | 0 |
| TR-21-07 | HEX | 12 | 14 | 75 | STAY | AUTO |   | N | Y | 3 | 1 | 2 |   |   | 0 |
| TR-21-07 | HEX | 14 | 14 | 55 | GO | AUTO |   | N | N | 16 | 5 | 11 | 2.8 | 3.2 | 0 |
| TR-21-07 | HEX | 15 | 14 | 96 | GO | AUTO |   | N | N | 31 | 9 | 22 | 2.3 | 3 | 0 |
| TR-21-07 | HEX | 16 | 14 | 99 | STAY | AUTO |   | N | Y | 7 | 2 | 5 | 2.3 | 2.9 | 0 |
| TR-21-07 | HEX | 17 | 14 | 82 | STAY | AUTO |   | N | Y | 6 | 2 | 4 | 2.8 | 3 | 0 |
| TR-21-07 | HEX | 18 | 14 | 42 | STAY | AUTO |   | N | Y | 3 | 2 | 1 |   |   | 0 |
| TR-21-07 | HEX | 19 | 14 | 63 | STAY | AUTO |   | N | Y | 4 | 1 | 3 | 1.6 | 2.1 | 0 |
| TR-21-07 | HEX | 20 | 14 | 55 | STAY | AUTO |   | N | N | 6 | 1 | 5 | 2.7 | 2.9 | 0 |
| TR-21-07 | HEX | 21 | 14 | 111 | STAY | AUTO |   | N | N | 7 | 0 | 7 | 2.5 | 2.7 | 0 |
| TR-21-07 | HEX | 22 | 14 | 84 | STAY | AUTO |   | N | N | 8 | 4 | 4 | 2.6 | 2.9 | 0 |
| TR-21-07 | HEX | 23 | 14 | 91 | STAY | AUTO |   | N | N | 7 | 1 | 6 | 2.1 | 3.1 | 0 |
| TR-21-07 | HEX | 24 | 14 | 70 | STAY | AUTO |   | N | N | 1 | 1 | 0 |   |   | 0 |
| TR-21-11 | MBP | 11 | 22 | 116 | STAY | LIVE |   | N | N | 22 | 2 | 20 | 6 | 10.8 | 1 |
| TR-21-11 | MBP | 12 | 22 | 62 | STAY | LIVE |   | N | Y | 6 | 3 | 3 | 5.1 | 11.6 | 1 |
| TR-21-11 | MBP | 13 | 22 | 73 | STAY | LIVE |   | N | N | 18 | 8 | 10 | 4.2 | 7.9 | 1 |
| TR-21-11 | MBP | 14 | 22 | 91 | STAY | LIVE |   | N | N | 22 | 3 | 19 | 5.6 | 8.4 | 1 |
| TR-21-11 | MBP | 15 | 22 | 91 | STAY | LIVE |   | N | Y | 8 | 3 | 5 | 2.1 | 5.8 | 1 |
| TR-21-11 | MBP | 16 | 22 | 66 | STAY | LIVE |   | N | Y | 4 | 1 | 3 | 3.9 | 6.3 | 1 |
| TR-21-11 | MBP | 18 | 22 | 70 | STAY | LIVE |   | N | Y | 10 | 2 | 8 | 5.9 | 8.5 | 1 |
| TR-21-11 | MBP | 19 | 22 | 67 | STAY | LIVE |   | N | Y | 6 | 5 | 1 | 5 | 9.5 | 1 |
| TR-21-11 | MBP | 20 | 22 | 106 | STAY | LIVE |   | Y | Y | 51 | 12 | 39 | 3.3 | 6.9 | 1 |
| TR-21-11 | MBP | 21 | 22 | 80 | STAY | LIVE |   | Y | Y | 40 | 11 | 29 | 3.5 | 7.6 | 1 |
| TR-21-11 | MBP | 22 | 22 | 58 | GO | LIVE |   | Y | Y | 54 | 13 | 41 | 1.3 | 2.5 | 1 |
| TR-21-11 | MBP | 23 | 22 | 100 | GO | LIVE |   | Y | N | 94 | 30 | 64 | 1.5 | 3.1 | 1 |
| TR-21-11 | MBP | 24 | 22 | 75 | STAY | LIVE |   | Y | N | 62 | 25 | 37 | 3.5 | 7.6 | 1 |
| TR-21-11 | MBP | 25 | 22 | 92 | STAY | LIVE |   | Y | Y | 55 | 8 | 47 | 2.3 | 4.7 | 1 |
| TR-21-11 | MBP | 26 | 22 | 104 | STAY | LIVE |   | Y | N | 72 | 19 | 53 | 3.3 | 7.7 | 1 |
| TR-21-11 | MBP | 27 | 22 | 89 | STAY | LIVE |   | Y | Y | 59 | 25 | 34 | 5.6 | 12.3 | 1 |

… (219 more rows and more columns in the original file)

**Sheet: Choice models**

| How people's choices were estimated |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Who leaves: logistic models with random incident and floor effects, fitted by forecast.py to the 11 usable incidents. Share leaving = 1/(1+exp(-sum of terms)). When they leave: log-normal; the models give the median in minutes after the announcement starts. |   |   |   |   |   |   |   |   |
| 1. Told to STAY: leaves anyway (181 floors, 10 incidents) | Coefficient | Std. error | Odds (or time) multiplier |   |   |   |   |   |
| Base: recorded, no smoke, no warden | -0.3301 | 0.1337 | 0.7188 |   |   |   |   |   |
| Live voice | -0.7546 | 0.1642 | 0.4702 |   |   |   |   |   |
| Smoke seen or smelled | 1.7733 | 0.0905 | 5.8904 |   |   |   |   |   |
| Trained warden on floor | -0.8633 | 0.0515 | 0.4218 |   |   |   |   |   |
| Floor is above the fire | 0.3414 | 0.0692 | 1.407 |   |   |   |   |   |
| Per floor of distance from fire | -0.0492 | 0.0086 | 0.952 |   |   |   |   |   |
| Spread between incidents / between floors (sd, logit) | 0.2318 | 0.2051 |   |   |   |   |   |   |
| 2. Told to LEAVE: leaves (37 floors, 11 incidents) | Coefficient | Std. error | Odds (or time) multiplier |   |   |   |   |   |
| Base: recorded, no smoke, no warden | 1.0869 | 0.2546 | 2.9651 |   |   |   |   |   |
| Live voice | 0.6658 | 0.2579 | 1.9461 |   |   |   |   |   |
| Smoke seen or smelled | 0.5613 | 0.2897 | 1.753 |   |   |   |   |   |
| Trained warden on floor | 0.7246 | 0.1459 | 2.0639 |   |   |   |   |   |
| Spread between incidents / between floors (sd, logit) | 0.2627 | 0.2126 |   |   |   |   |   |   |
| 3. Told to STAY: ln(median minutes to stair door) | Coefficient | Std. error | Odds (or time) multiplier |   |   |   |   |   |
| Base: recorded, no smoke, no warden | 1.6921 | 0.026 | 5.4309 |   |   |   |   |   |
| Live voice | -0.0909 | 0.035 | 0.9131 |   |   |   |   |   |
| Smoke seen or smelled | -0.2587 | 0.0392 | 0.772 |   |   |   |   |   |
| Trained warden on floor | -0.1415 | 0.0299 | 0.868 |   |   |   |   |   |
| Floor-to-floor sd of ln median / person-to-person sd | 0.1966 | 0.5325 |   |   |   |   |   |   |
| 4. Told to LEAVE: ln(median minutes to stair door) | Coefficient | Std. error | Odds (or time) multiplier |   |   |   |   |   |
| Base: recorded, no smoke, no warden | 1.2684 | 0.0388 | 3.5551 |   |   |   |   |   |
| Live voice | -0.5799 | 0.0555 | 0.56 |   |   |   |   |   |
| Smoke seen or smelled | -0.3031 | 0.0555 | 0.7385 |   |   |   |   |   |
| Trained warden on floor | -0.1529 | 0.0429 | 0.8582 |   |   |   |   |   |
| Floor-to-floor sd of ln median / person-to-person sd | 0.1276 | 0.5776 |   |   |   |   |   |   |
| 5. Observed against fitted (live formulas on Records) | Announce-ment | Smoke | Warden | Floors | People | Left | Observed | Fitted |
| Told to stay | AUTO | N | N | 42 | 3398 | 1282 | 0.3773 | 0.3867 |
| Told to stay | AUTO | N | Y | 36 | 3101 | 657 | 0.2119 | 0.2085 |
| Told to stay | AUTO | Y | N | 1 | 42 | 34 | 0.8095 | 0.8437 |
| Told to stay | AUTO | Y | Y | 1 | 117 | 69 | 0.5897 | 0.6843 |
| Told to stay | LIVE | N | N | 24 | 1741 | 368 | 0.2114 | 0.2068 |
| Told to stay | LIVE | N | Y | 32 | 2258 | 223 | 0.0988 | 0.1048 |
| Told to stay | LIVE | Y | N | 23 | 1820 | 1251 | 0.6874 | 0.6735 |
| Told to stay | LIVE | Y | Y | 22 | 1689 | 811 | 0.4802 | 0.4632 |
| Told to leave | AUTO | N | N | 8 | 666 | 491 | 0.7372 | 0.7478 |
| Told to leave | AUTO | N | Y | 6 | 515 | 437 | 0.8485 | 0.8595 |
| Told to leave | AUTO | Y | N | 3 | 200 | 170 | 0.85 | 0.8387 |
| Told to leave | AUTO | Y | Y | 6 | 573 | 520 | 0.9075 | 0.9147 |
| Told to leave | LIVE | N | N | 0 | 0 | 0 | no data |   |
| Told to leave | LIVE | N | Y | 0 | 0 | 0 | no data |   |
| Told to leave | LIVE | Y | N | 8 | 583 | 526 | 0.9022 | 0.91 |
| Told to leave | LIVE | Y | Y | 6 | 492 | 475 | 0.9654 | 0.9543 |
| Empty cells in the record that the forecast relies on: told to leave, live, no smoke (the floor below the fire under Protocol 2). Filled by the model, not by data. |   |   |   |   |   |   |   |   |
| 6. The 22% and 35% in Igor Meyer's e-mail | Recorded | Live |   |   |   |   |   |   |
| All told-to-stay floors, as he added it up | 0.2221 | 0.3534 |   |   |   |   |   |   |
| Leaving out the three quick false alarms (all recorded) | 0.3067 | 0.3534 |   |   |   |   |   |   |
| of which floors with no smoke | 0.2984 | 0.1478 |   |   |   |   |   |   |
| of which floors with smoke | 0.6478 | 0.5876 |   |   |   |   |   |   |
| The arithmetic is right. The comparison is not like for like: the recorded message was used in all three false alarms that ended within five minutes, and nearly all floors with smoke were in live incidents. At the same smoke and warden state, live announcements are followed by fewer people leaving. |   |   |   |   |   |   |   |   |

**Sheet: Stair choice**

| Which stair people use |   |   |   |   |
|---|---|---|---|---|
| "First stair" in file 02 is the elevator-side stair at One Coenties, Whitehall Slip and Beekman, but the far stair at Hanover and Maiden Bridge. Recoded here to elevator side, which at One Coenties is Stair A. |   |   |   |   |
| Announcement named | Incident | Left by elevator-side stair | Left, all | Share elevator side |
| No stair | TR-21-03 | 367 | 524 | 0.7004 |
| No stair | TR-21-11 | 580 | 838 | 0.6921 |
| No stair | TR-22-02 | 431 | 620 | 0.6952 |
| No stair | TR-22-05 | 588 | 849 | 0.6926 |
| No stair | TR-23-04 | 468 | 693 | 0.6753 |
| No stair | TR-23-10 | 407 | 593 | 0.6863 |
| No stair | TR-24-06 | 691 | 986 | 0.7008 |
| No stair | TR-24-12 | 586 | 837 | 0.7001 |
| Far stair | TR-23-01 | 155 | 395 | 0.3924 |
| Far stair | TR-25-05 | 114 | 301 | 0.3787 |
| Elevator-side stair | TR-24-03 | 568 | 678 | 0.8378 |
| No stair | All | 4118 | 5940 | 0.6933 |
| Far stair | All | 269 | 696 | 0.3865 |
| Elevator-side stair | All | 568 | 678 | 0.8378 |

**Sheet: Clock times**

| Clock times from the bound incident reports (file 03) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Incident | Type | Alarm | Announcement | First engine | Hose line | In that stair above the fire, reported | Alarm to announcement (min) | Alarm to engine (min) | Alarm to hose line (min) | Note |
| TR-21-03 | AUTO | 10:22 | 10:23 | 10:28 | 10:33 | 19 | 0.45 | 5.8 | 10.8 |   |
| TR-21-07 | AUTO | 14:05 | 14:05 |   |   |   | 0.5 |   |   | All-clear within 5 min |
| TR-21-11 | LIVE | 11:12 | 11:14 | 11:18 | 11:23 | 14 | 2.6 | 6.5 | 11.9 |   |
| TR-22-02 | AUTO | 15:31 | 15:31 | 15:37 |   |   | 0.6 | 6.4 |   | One Coenties. Out before firefighters reached the floor |
| TR-22-05 | LIVE | 09:48 | 09:51 | 09:53 | 09:58 | 227 | 3.2 | 4.7 | 9.7 |   |
| TR-22-09 | AUTO | 10:57 | 10:57 |   |   |   | 0.4 |   |   | All-clear within 5 min |
| TR-23-01 | LIVE | 13:40 | 13:43 | 13:46 | 13:53 | 5 | 2.4 | 5.9 | 12.6 |   |
| TR-23-04 | AUTO | 11:26 | 11:27 | 11:31 | 11:39 | 6 | 0.5 | 4.8 | 13.4 |   |
| TR-23-08 | AUTO | 16:02 | 16:02 |   |   |   | 0.55 |   |   | All-clear within 5 min |
| TR-23-10 | LIVE | 10:14 | 10:17 | 10:20 |   |   | 2.9 | 5.7 |   | One Coenties. Held by sprinkler |
| TR-24-03 | LIVE | 14:33 | 14:35 | 14:39 | 14:43 | 207 | 2.2 | 5.7 | 10.4 | Stair by the elevators named; firefighters then took it |
| TR-24-06 | AUTO | 09:36 | 09:36 | 09:41 |   |   | 0.65 | 5 |   | All floors told to leave. The only such incident |
| TR-24-12 | AUTO | 11:51 | 11:52 | 11:57 | 12:04 | 12 | 0.5 | 5.2 | 12.2 |   |
| TR-25-05 | LIVE | 10:40 | 10:43 | 10:46 |   |   | 2.8 | 6.1 |   |   |
| The hose line went up the stair with the standpipe in all seven hose-line incidents, and occupants were then turned out of that stair. At One Coenties only Stair A has a standpipe (file 04). |   |   |   |   |   |   |   |   |   |   |

**Sheet: People by floor**

| Who leaves and who stays, by floor and case (live formulas, central values) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected numbers from the Occupancy, Wardens and Choice models sheets. "Last out" is the time the last leaver would reach the stair door with no queue; the queue is added by the movement model. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event | Protocol | Floor | People | Told to leave | Smoke | Warden | Share leaving | Leave | Stay | Told to stay, leaves | Median at door (min after tone) | Sd of log | Last at door, no queue (min) | Storeys to street |
| 1 | Protocol 1 | 2 | 93.1096 | 0 | 0 | 1 | 0.1161 | 10.811 | 82.2986 | 10.811 | 5.2329 | 0.5325 | 11.2084 | 1 |
| 1 | Protocol 1 | 3 | 93.823 | 0 | 0 | 1 | 0.1213 | 11.3765 | 82.4465 | 11.3765 | 5.2329 | 0.5325 | 11.3513 | 2 |
| 1 | Protocol 1 | 4 | 81.6938 | 0 | 0 | 0 | 0.2558 | 20.8946 | 60.7992 | 20.8946 | 5.9496 | 0.5325 | 15.0142 | 3 |
| 1 | Protocol 1 | 5 | 85.9747 | 0 | 0 | 1 | 0.1321 | 11.3604 | 74.6144 | 11.3604 | 5.2329 | 0.5325 | 11.3473 | 4 |
| 1 | Protocol 1 | 6 | 93.1096 | 0 | 0 | 1 | 0.1379 | 12.838 | 80.2716 | 12.838 | 5.2329 | 0.5325 | 11.6925 | 5 |
| 1 | Protocol 1 | 7 | 118.082 | 0 | 0 | 0 | 0.2849 | 33.6364 | 84.4451 | 33.6364 | 5.9496 | 0.5325 | 16.6618 | 6 |
| 1 | Protocol 1 | 8 | 120.579 | 0 | 0 | 1 | 0.15 | 18.0866 | 102.492 | 18.0866 | 5.2329 | 0.5325 | 12.6781 | 7 |
| 1 | Protocol 1 | 9 | 113.087 | 0 | 0 | 1 | 0.1564 | 17.6845 | 95.4026 | 17.6845 | 5.2329 | 0.5325 | 12.6126 | 8 |
| 1 | Protocol 1 | 10 | 83.1208 | 0 | 0 | 0 | 0.3159 | 26.2538 | 56.867 | 26.2538 | 5.9496 | 0.5325 | 15.7966 | 9 |
| 1 | Protocol 1 | 11 | 79.9101 | 0 | 0 | 1 | 0.1698 | 13.569 | 66.3411 | 13.569 | 5.2329 | 0.5325 | 11.8499 | 10 |
| 1 | Protocol 1 | 12 | 87.4017 | 0 | 0 | 1 | 0.1769 | 15.4571 | 71.9446 | 15.4571 | 5.2329 | 0.5325 | 12.223 | 11 |
| 1 | Protocol 1 | 13 | 79.5534 | 0 | 0 | 0 | 0.3486 | 27.7302 | 51.8231 | 27.7302 | 5.9496 | 0.5325 | 15.9862 | 12 |
| 1 | Protocol 1 | 14 | 112.374 | 0 | 0 | 1 | 0.1916 | 21.5345 | 90.8391 | 21.5345 | 5.2329 | 0.5325 | 13.1902 | 13 |
| 1 | Protocol 1 | 15 | 107.022 | 0 | 0 | 1 | 0.1994 | 21.3371 | 85.6854 | 21.3371 | 5.2329 | 0.5325 | 13.163 | 14 |
| 1 | Protocol 1 | 17 | 68.8511 | 0 | 0 | 1 | 0.2155 | 14.8403 | 54.0109 | 14.8403 | 5.2329 | 0.5325 | 12.106 | 16.44 |
| 1 | Protocol 1 | 18 | 199.254 | 0 | 0 | 0 | 0.4063 | 80.9548 | 118.3 | 80.9548 | 5.9496 | 0.5325 | 19.8657 | 17.44 |
| 1 | Protocol 1 | 19 | 206.703 | 1 | 1 | 0 | 0.8387 | 173.352 | 33.3508 | 0 | 3.1442 | 0.5776 | 12.6711 | 18.44 |
| 1 | Protocol 1 | 20 | 202.979 | 1 | 1 | 0 | 0.8387 | 170.229 | 32.7499 | 0 | 3.1442 | 0.5776 | 12.6282 | 19.44 |
| 1 | Protocol 1 | 21 | 173.184 | 0 | 1 | 0 | 0.8437 | 146.12 | 27.064 | 146.12 | 4.7116 | 0.5325 | 17.2156 | 20.44 |
| 1 | Protocol 1 | 22 | 84.5478 | 0 | 1 | 0 | 0.8371 | 70.7775 | 13.7703 | 70.7775 | 4.7116 | 0.5325 | 15.0661 | 21.44 |
| 1 | Protocol 1 | 23 | 97.0337 | 0 | 1 | 1 | 0.6736 | 65.3619 | 31.6718 | 65.3619 | 4.1583 | 0.5325 | 12.9476 | 22.44 |
| 1 | Protocol 1 | 24 | 89.1854 | 0 | 1 | 1 | 0.6627 | 59.1025 | 30.0829 | 59.1025 | 4.1583 | 0.5325 | 12.6982 | 23.44 |
| 1 | Protocol 1 | 25 | 0 | 0 | 0 | 0 | 0.4295 | 0 | 0 | 0 | 5.9496 | 0.5325 |   | 24.44 |
| 1 | Protocol 1 | 26 | 0 | 0 | 0 | 0 | 0.4175 | 0 | 0 | 0 | 5.9496 | 0.5325 |   | 25.44 |
| 1 | Protocol 1 | 27 | 86.3315 | 0 | 0 | 0 | 0.4056 | 35.0141 | 51.3174 | 35.0141 | 5.9496 | 0.5325 | 16.8035 | 26.44 |
| 1 | Protocol 1 | 28 | 77.0562 | 0 | 0 | 1 | 0.215 | 16.5704 | 60.4858 | 16.5704 | 5.2329 | 0.5325 | 12.4238 | 27.44 |
| 1 | Protocol 1 | 29 | 41.382 | 0 | 0 | 0 | 0.3821 | 15.8118 | 25.5702 | 15.8118 | 5.9496 | 0.5325 | 14.0778 | 28.44 |
| 1 | Protocol 1 | 30 | 48.8736 | 0 | 0 | 0 | 0.3705 | 18.11 | 30.7636 | 18.11 | 5.9496 | 0.5325 | 14.5311 | 29.44 |
| 1 | Protocol 2, B named | 2 | 93.1096 | 0 | 0 | 1 | 0.0582 | 5.4164 | 87.6931 | 5.4164 | 6.9879 | 0.5325 | 10.7286 | 1 |
| 1 | Protocol 2, B named | 3 | 93.823 | 0 | 0 | 1 | 0.0609 | 5.7164 | 88.1067 | 5.7164 | 6.9879 | 0.5325 | 10.8588 | 2 |
| 1 | Protocol 2, B named | 4 | 81.6938 | 0 | 0 | 0 | 0.1391 | 11.3645 | 70.3294 | 11.3645 | 7.6423 | 0.5325 | 14.0754 | 3 |
| 1 | Protocol 2, B named | 5 | 85.9747 | 0 | 0 | 1 | 0.0668 | 5.7436 | 80.2311 | 5.7436 | 6.9879 | 0.5325 | 10.8703 | 4 |
| 1 | Protocol 2, B named | 6 | 93.1096 | 0 | 0 | 1 | 0.0699 | 6.512 | 86.5975 | 6.512 | 6.9879 | 0.5325 | 11.1761 | 5 |
| 1 | Protocol 2, B named | 7 | 118.082 | 0 | 0 | 0 | 0.1577 | 18.6267 | 99.4548 | 18.6267 | 7.6423 | 0.5325 | 15.5646 | 6 |
| 1 | Protocol 2, B named | 8 | 120.579 | 0 | 0 | 1 | 0.0766 | 9.2383 | 111.34 | 9.2383 | 6.9879 | 0.5325 | 12.0452 | 7 |
| 1 | Protocol 2, B named | 9 | 113.087 | 0 | 0 | 1 | 0.0802 | 9.0663 | 104.021 | 9.0663 | 6.9879 | 0.5325 | 11.9978 | 8 |
| 1 | Protocol 2, B named | 10 | 83.1208 | 0 | 0 | 0 | 0.1784 | 14.8252 | 68.2956 | 14.8252 | 7.6423 | 0.5325 | 14.8693 | 9 |
| 1 | Protocol 2, B named | 11 | 79.9101 | 0 | 0 | 1 | 0.0877 | 7.0107 | 72.8994 | 7.0107 | 6.9879 | 0.5325 | 11.3574 | 10 |
| 1 | Protocol 2, B named | 12 | 87.4017 | 0 | 0 | 1 | 0.0918 | 8.0192 | 79.3825 | 8.0192 | 6.9879 | 0.5325 | 11.6904 | 11 |
| 1 | Protocol 2, B named | 13 | 79.5534 | 0 | 0 | 0 | 0.201 | 15.9919 | 63.5615 | 15.9919 | 7.6423 | 0.5325 | 15.0987 | 12 |
| 1 | Protocol 2, B named | 14 | 112.374 | 0 | 0 | 1 | 0.1003 | 11.2695 | 101.104 | 11.2695 | 6.9879 | 0.5325 | 12.5505 | 13 |
| 1 | Protocol 2, B named | 15 | 107.022 | 0 | 0 | 1 | 0.1048 | 11.2174 | 95.8051 | 11.2174 | 6.9879 | 0.5325 | 12.5386 | 14 |
| 1 | Protocol 2, B named | 17 | 68.8511 | 0 | 0 | 1 | 0.1144 | 7.8773 | 60.9738 | 7.8773 | 6.9879 | 0.5325 | 11.646 | 16.44 |
| 1 | Protocol 2, B named | 18 | 199.254 | 1 | 0 | 0 | 0.8523 | 169.824 | 29.4303 | 0 | 4.674 | 0.5776 | 11.8611 | 17.44 |
| 1 | Protocol 2, B named | 19 | 206.703 | 1 | 1 | 0 | 0.91 | 188.107 | 18.5957 | 0 | 4.1535 | 0.5776 | 9.5968 | 18.44 |
| 1 | Protocol 2, B named | 20 | 202.979 | 1 | 1 | 0 | 0.91 | 184.718 | 18.2606 | 0 | 4.1535 | 0.5776 | 9.5726 | 19.44 |
| 1 | Protocol 2, B named | 21 | 173.184 | 1 | 1 | 0 | 0.91 | 157.604 | 15.5802 | 0 | 4.1535 | 0.5776 | 9.3627 | 20.44 |
| 1 | Protocol 2, B named | 22 | 84.5478 | 0 | 1 | 0 | 0.7073 | 59.8025 | 24.7453 | 59.8025 | 6.5119 | 0.5325 | 15.526 | 21.44 |
| 1 | Protocol 2, B named | 23 | 97.0337 | 0 | 1 | 1 | 0.4925 | 47.7867 | 49.247 | 47.7867 | 6.0066 | 0.5325 | 13.3295 | 22.44 |
| 1 | Protocol 2, B named | 24 | 89.1854 | 0 | 1 | 1 | 0.4802 | 42.8256 | 46.3598 | 42.8256 | 6.0066 | 0.5325 | 13.0876 | 23.44 |
| 1 | Protocol 2, B named | 25 | 0 | 0 | 0 | 0 | 0.2614 | 0 | 0 | 0 | 7.6423 | 0.5325 |   | 24.44 |
| 1 | Protocol 2, B named | 26 | 0 | 0 | 0 | 0 | 0.2521 | 0 | 0 | 0 | 7.6423 | 0.5325 |   | 25.44 |
| 1 | Protocol 2, B named | 27 | 86.3315 | 0 | 0 | 0 | 0.2429 | 20.9691 | 65.3623 | 20.9691 | 7.6423 | 0.5325 | 15.9303 | 26.44 |
| 1 | Protocol 2, B named | 28 | 77.0562 | 0 | 0 | 1 | 0.1141 | 8.7931 | 68.2631 | 8.7931 | 6.9879 | 0.5325 | 11.9209 | 27.44 |
| 1 | Protocol 2, B named | 29 | 41.382 | 0 | 0 | 0 | 0.2253 | 9.3216 | 32.0604 | 9.3216 | 7.6423 | 0.5325 | 13.4947 | 28.44 |
| 1 | Protocol 2, B named | 30 | 48.8736 | 0 | 0 | 0 | 0.2168 | 10.5952 | 38.2784 | 10.5952 | 7.6423 | 0.5325 | 13.8689 | 29.44 |
| 1 | Protocol 3 | 2 | 93.1096 | 1 | 0 | 1 | 0.8595 | 80.0315 | 13.0781 | 0 | 3.5699 | 0.5776 | 12.592 | 1 |

… (119 more rows in the original file)

**Sheet: Where they are**

| Where people above the fire are when firefighters take Stair A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average over the runs, by floor, so columns add. Stair columns show people between that floor and the one below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Event 1, Protocol 1 |   |   |   | Event 1, Protocol 2, B named |   |   |   | Event 1, Protocol 3 |   |   |   | Event 2, Protocol 1 |   |   |
| Floor | Staying on floor | Yet to enter stair | Stair A | Stair B | Staying on floor | Yet to enter stair | Stair A | Stair B | Staying on floor | Yet to enter stair | Stair A | Stair B | Staying on floor | Yet to enter stair | Stair A |
| 30 | 30.433 | 2.034 | 0.1495 | 0.0645 | 37.8535 | 1.743 | 0.0755 | 0.114 | 12.5985 | 1.088 | 0.1125 | 0.0465 | 36.4025 | 1.3695 | 0.104 |
| 29 | 25.4075 | 1.7895 | 0.2705 | 0.1275 | 31.7675 | 1.556 | 0.154 | 0.246 | 10.7695 | 0.9545 | 0.225 | 0.0985 | 30.5185 | 1.241 | 0.177 |
| 28 | 60.085 | 1.191 | 0.403 | 0.1965 | 68.0645 | 1 | 0.2635 | 0.3675 | 11.5495 | 1.1255 | 1.433 | 0.154 | 66.6005 | 0.7545 | 0.2545 |
| 27 | 51.039 | 4.104 | 0.7625 | 0.349 | 64.8825 | 3.604 | 0.4265 | 0.667 | 22.551 | 2.448 | 16.3515 | 0.2855 | 62.2015 | 2.8395 | 0.5085 |
| 26 | 0 | 0 | 0.8535 | 0.387 | 0 | 0 | 0.468 | 0.7345 | 0 | 0 | 34.63 | 0.328 | 0 | 0 | 0.55 |
| 25 | 0 | 0 | 2.2825 | 0.4205 | 0 | 0 | 0.5345 | 0.907 | 0 | 0 | 38.9425 | 0.375 | 0 | 0 | 0.6375 |
| 24 | 30.418 | 1.776 | 11.0475 | 0.5495 | 46.4005 | 2.1185 | 0.7825 | 4.409 | 8.1365 | 8.059 | 39.645 | 0.4915 | 74.9715 | 1.048 | 0.846 |
| 23 | 31.8235 | 2.7295 | 23.4395 | 0.689 | 48.9005 | 2.893 | 1.639 | 20.982 | 8.7795 | 14.045 | 39.9215 | 0.6115 | 80.6145 | 1.207 | 0.977 |
| 22 | 14.0985 | 5.271 | 32.7395 | 0.9385 | 24.9525 | 9.152 | 4.64 | 33.44 | 14.3765 | 14.171 | 39.9755 | 0.7775 | 56.698 | 3.076 | 1.41 |
| 21 | 27.907 | 17.0205 | 37.7735 | 1.36 | 16.694 | 13.5225 | 9.2125 | 37.2815 | 29.64 | 43.7165 | 39.999 | 1.2165 | 114.167 | 6.736 | 2.145 |
| 20 | 34.8015 | 3.747 | 39.509 | 1.5935 | 19.511 | 25.4575 | 15.242 | 38.991 | 34.8015 | 47.562 | 40 | 2.684 | 131.233 | 7.822 | 3.415 |
| 19 | 35.5485 | 2.0315 | 0 | 0 | 19.942 | 9.737 | 0 | 0 | 35.5485 | 31.941 | 0 | 0 | 131.947 | 8.453 | 5.5435 |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   | 124.683 | 8.333 | 7.0385 |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   | 54.2625 | 1.019 | 8.1925 |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   | 82.687 | 1.6965 | 13.296 |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   | 86.16 | 1.9615 | 16.5335 |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   | 45.057 | 3.8555 | 19.7005 |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   | 29.7555 | 1.6995 | 23.4825 |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   | 26.5765 | 1.574 | 28.268 |
| 10 |   |   |   |   |   |   |   |   |   |   |   |   | 13.9865 | 3.4415 | 33.1635 |
| 9 |   |   |   |   |   |   |   |   |   |   |   |   | 34.889 | 2.169 | 36.229 |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   | 10.999 | 0.496 | 38.737 |
| 7 |   |   |   |   |   |   |   |   |   |   |   |   | 20.3295 | 0.885 | 0 |
| 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total | 341.562 | 41.694 | 149.231 | 6.6755 | 378.969 | 70.7835 | 33.438 | 138.139 | 188.751 | 165.111 | 291.236 | 7.0685 | 1314.74 | 61.677 | 241.209 |
| All | 539.162 |   |   |   | 621.33 |   |   |   | 652.165 |   |   |   | 1667.35 |   |   |

… (more columns in the original file)

… (6 more sheets in the original file: Movement curves, Movement check, Checks, Protocol comparison, Sensitivity, Script summary)
