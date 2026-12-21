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
