#!/usr/bin/env python3
"""
Loess Ridge Grain Company - wind, hail and flood cost model (ticket ENT-RISK-2026-0147)

Reads the files as supplied in inputs/, applies the adjustments listed on the workbook sheet
'Assumptions', and writes the results the workbook uses:
  grid.csv        every project set x insurance option x policy year x scenario
  q1.csv          return-period losses and the make-up of the 1-in-100 year
  check.csv       1-in-100 figures recomputed without simulation
  sens.csv        sensitivity runs
Run:  python3 -I lrg_cat_model.py <inputs_dir> <results_dir> [simulated_years]
Method: expected values are summed exactly over the event table (rate x loss). The 1-in-100
figures and the effect of the annual flood limits come from a simulation of policy years with
common random numbers across options, projects and years.
"""
import sys, os, itertools
import numpy as np, pandas as pd, openpyxl

PERILS = ['HAIL_LT2', 'HAIL_GE2', 'WIND', 'FLOOD_RIVER', 'FLOOD_PLUVIAL']
LOCS = [f'LR-{i:02d}' for i in range(1, 15)]
YEARS = list(range(2027, 2047))                       # hazard year = year policy year ends
SFHA = {'LR-02', 'LR-04', 'LR-05'}                     # zones AE, AE, AH in the SOV
OPT = {'A': dict(ded=.02, lim=10e6, sub=5e6, wh=.168, fl=268000.),
       'B': dict(ded=.05, lim=10e6, sub=5e6, wh=.092, fl=268000.),
       'C': dict(ded=.03, lim=5e6, sub=2e6, wh=.138, fl=162000.)}
AOP = .168; WHLIM = 75e6; WHMIN = 1e5; NFIP = 1e6; FLDED = 1e5; WAIT = 3
COST = {'P1': 3.28e6, 'P2': .46e6, 'P3': 2.46e6, 'P4': .595e6}
START = {'P1': 2029, 'P2': 2028, 'P3': 2028, 'P4': 2028}  # first hazard year with credit
BUDGET = 3.4e6; DISC = .06; COVENANT = .08 * 85e6
P2L = ['LR-03', 'LR-07', 'LR-09', 'LR-11']
P3L = ['LR-01', 'LR-03', 'LR-07', 'LR-08', 'LR-09', 'LR-11']
BASE = dict(index_to=187.8, salvage=0., t0=.25, sc='SSP2-4.5', band='central', aop=AOP, surge=0.,
            nfip=NFIP, road_bi_insured=False, sister=True, p1_zero=False, ignore_clim=False,
            bmult=1., vol=1., flat2027=False, nfip_buy=False, eff=1., start={}, river_only=False)


class Data:
    def __init__(s, d):
        f = lambda n: os.path.join(d, n)
        s.elt = pd.read_csv(f('LRG_event_loss_table_2026Q3.csv'))
        wb = openpyxl.load_workbook(f('SOV_2026-27_draft_v3.xlsx'))
        bs = wb['Building schedule']; su = wb['Summary by location']
        s.bld = pd.Series(0., LOCS)
        for r in range(5, 103): s.bld[bs.cell(r, 1).value] += bs.cell(r, 8).value
        s.stock = pd.Series({su.cell(r, 1).value: float(su.cell(r, 10).value) for r in range(5, 19)})
        s.bi = pd.Series({su.cell(r, 1).value: float(su.cell(r, 11).value) for r in range(5, 19)})
        wb = openpyxl.load_workbook(f('Throughput_and_margin_FY26.xlsx'))
        B, M, D = wb['Bushels'], wb['Margin per bushel'], wb['Diversion']
        s.sis, s.keep, s.fr = {}, {}, {}
        mlen = [30, 31, 30, 31, 31, 28, 31, 30, 31, 30, 31, 31]; mon = [9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8]
        s.bu = np.zeros((14, 13)); s.mg = np.zeros((14, 13))
        for i in range(14):
            for j in range(12):
                s.bu[i, mon[j]] = B.cell(4 + i, 3 + j).value * 1000 / mlen[j]
                s.mg[i, mon[j]] = M.cell(4 + i, 3 + j).value
            l = D.cell(4 + i, 1).value
            s.sis[l], s.keep[l], s.fr[l] = [D.cell(4 + i, c).value for c in (3, 4, 5)]
        days = pd.date_range('2026-01-01', periods=1100)
        days = days[~((days.month == 2) & (days.day == 29))]; mo = days.month.values[:1095]
        s.doy = {d.strftime('%m-%d'): k for k, d in enumerate(days[:365])}
        k = np.array([s.keep[l] for l in LOCS])[:, None]; fr = np.array([s.fr[l] for l in LOCS])[:, None]
        full = s.bu[:, mo] * s.mg[:, mo]; div = (1 - k) * full + k * fr * s.bu[:, mo]
        z = np.zeros((14, 1))
        s.cf = np.hstack([z, full.cumsum(1)]); s.cd = np.hstack([z, div.cumsum(1)])   # cumulative lost margin
        wb = openpyxl.load_workbook(f('Hazard_change_factors_r5.2.xlsx'))
        w = wb['Frequency multipliers']; s.fx = [w.cell(r, 1).value for r in range(4, 9)]
        s.mult = {}
        for c in range(2, 17):
            p, b = w.cell(3, c).value.split(); s.mult[p, b] = [w.cell(r, c).value for r in range(4, 9)]
        w = wb['Temperature pathways']; s.ty = [w.cell(r, 1).value for r in range(4, 12)]
        s.path = {w.cell(3, c).value: [w.cell(r, c).value for r in range(4, 12)] for c in (2, 3, 4)}
        e = s.elt; s.li = e.location_id.map({l: i for i, l in enumerate(LOCS)}).values
        s.ev, s.eid = pd.factorize(e.event_id); s.ne = len(s.eid)
        first = e.drop_duplicates('event_id')
        s.rate = first.annual_rate.values; s.eper = first.peril.map({p: i for i, p in enumerate(PERILS)}).values
        s.start = e.start_mmdd.map(s.doy).values
        # row index of the sister house in the same event (-1 if not in event)
        key = {(a, b): i for i, (a, b) in enumerate(zip(s.ev, s.li))}
        sis = [LOCS.index(s.sis[l]) for l in LOCS]
        s.sr = np.array([key.get((a, sis[b]), -1) for a, b in zip(s.ev, s.li)])

    def factors(s, a):
        """multiplier on event-set rates by peril and year: M(T_year)/M(T_event set)"""
        T = np.interp(YEARS, s.ty, s.path[a['sc']])
        if a['ignore_clim']: T = np.full(20, a['t0'])
        if a['flat2027']: T = np.full(20, T[0])
        out = np.zeros((5, 20))
        for i, p in enumerate(PERILS):
            m = s.mult[p, a['band']]; out[i] = np.interp(T, s.fx, m) / np.interp(a['t0'], s.fx, m)
        return out


def cum(C, li, x):
    k = np.floor(x).astype(int); f = x - k
    return C[li, k] + f * (C[li, np.minimum(k + 1, C.shape[1] - 1)] - C[li, k])


def losses(s, proj, a):
    """row-level ground-up loss after projects, and event-level insured / retained by option"""
    e = s.elt; p = np.asarray(e.peril, dtype=str); L = np.asarray(e.location_id, dtype=str); h = e.hazard_intensity.values
    tr = a['index_to'] / 160.5
    b = e.building_loss_usd.values * tr * a['bmult']; st = e.stock_loss_usd.values.astype(float)
    river = p == 'FLOOD_RIVER'; fl = river | (p == 'FLOOD_PLUVIAL'); wind = p == 'WIND'
    st = np.where(river if a['river_only'] else fl, st / .4 * (1 - a['salvage']), st); d = e.downtime_days.values.astype(float)
    b = b.copy()
    if a['surge']: b = np.where(np.bincount(s.ev)[s.ev] >= 4, b * (1 + a['surge']), b)
    ef = a['eff']                                          # 1.0 = effects as stated by Hollis Breck
    if 'P2' in proj: m = np.char.startswith(p, 'HAIL') & np.isin(L, P2L); b[m] *= 1 - .35 * ef
    if 'P3' in proj: m = wind & np.isin(L, P3L); b[m] *= 1 - .45 * ef; st[m] *= 1 - .45 * ef; d[m] *= 1 - .3 * ef
    if 'P4' in proj: m = river & np.isin(L, ['LR-02', 'LR-04']) & (h > 0) & (h <= 6); b[m] *= 1 - .25 * ef; d[m] *= 1 - .5 * ef
    if 'P1' in proj:
        m = river & (L == 'LR-04') & (h > 0) & (h <= 4); b[m] = 0; st[m] = 0; d[m] *= .5
        if a['p1_zero']: d[river & (L == 'LR-04') & (h == 0)] *= .5
    ds = np.where(s.sr >= 0, d[s.sr], 0.) if a['sister'] else np.zeros(len(d))
    def lost(x0):                                            # margin lost from day x0 to day d
        o = np.clip(np.minimum(d, ds), x0, None); dd = np.maximum(d, x0)
        return (cum(s.cf, s.li, s.start + o) - cum(s.cf, s.li, s.start + x0)
                + cum(s.cd, s.li, s.start + dd) - cum(s.cd, s.li, s.start + o)) * a['vol']
    z = np.zeros(len(d)); bi = lost(z); pd_ = b + st
    bii = np.where((pd_ > 0) | a['road_bi_insured'], lost(z + WAIT), 0.)
    tiv = (s.bld * tr + s.stock + s.bi).reindex(LOCS).values[s.li]
    sf = np.isin(L, list(SFHA)); agg = lambda x: np.bincount(s.ev, x, s.ne)
    R = dict(pd=pd_, bi=bi, b=b, st=st, d=d, bii=bii, tiv=tiv, sf=sf, fl=fl,
             gpd=agg(pd_), gbi=agg(bi), opt={})
    # optional test: one NFIP policy per flood-zone house ($500k building, $500k contents, $50k deductible each)
    nf = np.where(fl & sf, np.clip(np.minimum(b, 5.5e5) - 5e4, 0, None) + np.clip(np.minimum(st, 5.5e5) - 5e4, 0, None), 0) \
        if a['nfip_buy'] else np.zeros(len(d))
    R['nfip'] = agg(nf)
    for o, q in OPT.items():
        ded = np.where(fl, np.where(sf, a['nfip'], FLDED), q['ded'] * tiv)
        ded = np.where(fl, ded, np.maximum(ded, WHMIN * pd_ / np.maximum(agg(pd_), 1)[s.ev]))
        ip = np.clip(pd_ - ded, 0, None); cap = 1.1 * tiv
        tot = np.minimum(ip + bii, cap); ip = np.minimum(ip, tot); ib = tot - ip
        wp, wb_ = agg(ip * ~fl), agg(ib * ~fl); k = np.minimum(1, WHLIM / np.maximum(wp + wb_, 1))
        R['opt'][o] = dict(whp=wp * k, whb=wb_ * k, sp=agg(ip * (fl & sf)), sb=agg(ib * (fl & sf)),
                           np=agg(ip * (fl & ~sf)), nb=agg(ib * (fl & ~sf)), rp=ip, rb=ib)
    return R


class Sim:
    """policy years drawn once at the highest rate in the run, then thinned year by year"""
    def __init__(s, D, F, n, seed=20260924):
        g = np.random.default_rng(seed); s.n = n; s.F = F; s.mx = F.max(1)
        lam = D.rate * s.mx[D.eper]; m = g.poisson(lam * n); s.e = np.repeat(np.arange(D.ne), m).astype(np.int32)
        s.y = g.integers(0, n, len(s.e)).astype(np.int32); s.u = g.random(len(s.e)).astype(np.float32)
        s.p = D.eper[s.e]; s.fl = s.p >= 3
        s.fe, s.fy, s.fu, s.fp = s.e[s.fl], s.y[s.fl], s.u[s.fl], s.p[s.fl]

    def run(s, R, o, t, detail=False):
        q = OPT[o]; x = R['opt'][o]; r = (s.F[:, t] / s.mx).astype(np.float32)
        k = s.u < r[s.p]; kf = s.fu < r[s.fp]
        fy, fe = s.fy[kf], s.fe[kf]; u, iv = np.unique(fy, return_inverse=True)
        S = np.bincount(iv, (x['sp'] + x['sb'])[fe]); N = np.bincount(iv, (x['np'] + x['nb'])[fe])
        S1 = np.minimum(S, q['sub']); paid = np.minimum(S1 + N, q['lim'])
        exc = S + N - paid                                   # loss above the annual flood limits
        # split of the unpaid excess between damage and lost margin, pro rata to insured loss
        pdsh = np.bincount(iv, (x['sp'] + x['np'])[fe]) / np.maximum(S + N, 1)
        wh = x['whp'] + x['whb']; net = R['gpd'] + R['gbi'] - R['nfip'] - wh - x['sp'] - x['sb'] - x['np'] - x['nb']
        ret = np.bincount(s.y[k], net[s.e[k]], s.n); ret[u] += exc
        out = dict(exc=exc.sum() / s.n, excp=(exc * pdsh).sum() / s.n, q=top(ret, .01))
        if detail: out.update(ret=ret, k=k, u=u, exc_y=exc, pdsh=pdsh)
        return out


def top(v, p):
    n = len(v); k = int(round(n * p)); return np.partition(v, n - k - 1)[n - k - 1]


def evals(D, R, o, F, t, sim, a, base=None):
    """all cost lines for one option, one year"""
    w = D.rate * F[D.eper, t]; q = OPT[o]; x = R['opt'][o]; s = sim.run(R, o, t)
    E = lambda v: float((w * v).sum())
    gp, gb = E(R['gpd']), E(R['gbi']); whi = E(x['whp'] + x['whb'])
    fli = E(x['sp'] + x['sb'] + x['np'] + x['nb']) - s['exc']
    rp = gp - E(R['nfip']) - E(x['whp'] + x['sp'] + x['np']) + s['excp']
    rb = gb - E(x['whb'] + x['sb'] + x['nb']) + s['exc'] - s['excp']
    return dict(gross_damage=gp, gross_disruption=gb, ins_wh=whi, ins_flood=fli, flood_excess=s['exc'],
                ret_damage=rp, ret_disruption=rb, ret_1in100=s['q'])


SETS = ['None', 'P1', 'P2', 'P3', 'P4', 'P2+P3', 'P2+P4', 'P3+P4']      # every set within the $3.4m cap
OVER = ['P2+P3+P4']                                    # $115,000 over the cap, for information only
def active(ps, y, st={}): return tuple(p for p in ps.split('+') if p != 'None' and y >= st.get(p, START[p]))


def grid(D, a, n, sets=SETS, years=YEARS, opts='ABC', seed=20260924):
    F = D.factors(a); sim = Sim(D, F, n, seed); cache = {}; LS = {}
    tr = a['index_to'] / 160.5; TIV = float((D.bld * tr + D.stock + D.bi).sum())
    def get(act, o, t):
        if act not in LS: LS[act] = losses(D, act, a)
        if (act, o, t) not in cache: cache[act, o, t] = evals(D, LS[act], o, F, t, sim, a)
        return cache[act, o, t]
    rows = []
    for ps in sets:
        for y in years:
            t = YEARS.index(y); act = active(ps, y, a['start'])
            for o in opts:
                r = dict(get(act, o, t)); b = get((), o, 0); q = OPT[o]
                r['prem_wh'] = q['wh'] * TIV / 100 * r['ins_wh'] / b['ins_wh']
                r['prem_flood'] = q['fl'] * r['ins_flood'] / b['ins_flood']
                r['prem_aop'] = AOP * TIV / 100
                r['cost'] = r['prem_wh'] + r['prem_flood'] + r['prem_aop'] + r['ret_damage'] + r['ret_disruption']
                r['ok'] = r['ret_1in100'] <= COVENANT
                rows.append(dict(scenario=a['sc'], projects=ps, in_service='+'.join(act) or 'None', option=o,
                                 hazard_year=y, **r))
    return pd.DataFrame(rows)


def npv(G, capex=1., disc=DISC, limit=COVENANT, years=20):
    """best insurance path (lowest annual cost that meets the covenant) for each project set.
    A lower-case letter in the path marks a year in which no option meets the covenant."""
    out = []
    for ps, g in G[G.hazard_year < 2027 + years].groupby('projects', sort=False):
        pv = 0; path = ''
        for y, h in g.groupby('hazard_year'):
            k = h[h.ret_1in100 <= limit]; i = k.cost.idxmin() if len(k) else h.ret_1in100.idxmin()
            path += h.option[i] if len(k) else h.option[i].lower()
            pv += h.cost[i] * (1 + disc) ** -(y - 2026.5)
        c = capex * sum(COST[p] for p in ps.split('+') if p != 'None')
        out.append(dict(projects=ps, capex=c, pv_annual=pv, pv_total=pv + c, path=path))
    return pd.DataFrame(out)


def tails(D, act, o, y, a, n, seed=20260924):
    """return-period table and make-up of the 1-in-100 year, before and after insurance"""
    F = D.factors(a); sim = Sim(D, F, n, seed); R = losses(D, act, a); t = YEARS.index(y)
    x = sim.run(R, o, t, detail=True); ret = x['ret']; k = x['k']; e, yy = sim.e[k], sim.y[k]
    q = R['opt'][o]; B = lambda v: np.bincount(yy, v[e], n)
    gp, gb = B(R['gpd']), B(R['gbi'])
    rp = B(R['gpd'] - R['nfip'] - q['whp'] - q['sp'] - q['np']); rp[x['u']] += x['exc_y'] * x['pdsh']
    gross = gp + gb; out = dict(projects='+'.join(act) or 'None', option=o, hazard_year=y, scenario=a['sc'])
    for rp_ in (2, 5, 10, 20, 50, 100, 250, 500):
        out[f'gross_{rp_}'] = top(gross, 1 / rp_); out[f'ret_{rp_}'] = top(ret, 1 / rp_)
    for nm, v, pdv in (('gross', gross, gp), ('ret', ret, rp)):       # years ranked 1-in-91 to 1-in-111
        i = np.argsort(-v)[int(.009 * n):int(.011 * n)]; sh = pdv[i].sum() / v[i].sum()
        out[f'{nm}_100_damage'] = sh * out[f'{nm}_100']; out[f'{nm}_100_disruption'] = (1 - sh) * out[f'{nm}_100']
        fl = np.bincount(yy, ((R['gpd'] + R['gbi']) * (D.eper >= 3))[e], n)
        out[f'{nm}_100_floodshare'] = (fl[i] / gross[i]).mean()
    return out


def exact_check(D, act, o, y, a, step=5000.):
    """1-in-100 retained loss without simulation: FFT for wind and hail, enumeration for floods"""
    F = D.factors(a); R = losses(D, act, a); w = D.rate * F[D.eper, YEARS.index(y)]; q = R['opt'][o]; c = OPT[o]
    g = R['gpd'] + R['gbi']; fl = D.eper >= 3; m = 2 ** 15
    net = (g - q['whp'] - q['whb'])[~fl]; lw = w[~fl]
    def pmf(v, p):
        i = v / step; lo = np.minimum(np.floor(i).astype(int), m - 2); f = np.clip(i - lo, 0, 1)
        return np.bincount(lo, p * (1 - f), m) + np.bincount(lo + 1, p * f, m)
    fw = np.fft.rfft(pmf(net, lw)); wh = np.fft.irfft(np.exp(fw - lw.sum()), m)
    G, S, N, lf = g[fl], (q['sp'] + q['sb'])[fl], (q['np'] + q['nb'])[fl], w[fl]; L = lf.sum(); p = lf / L
    rt = lambda G, S, N: G - np.minimum(np.minimum(S, c['sub']) + N, c['lim'])
    P = [np.exp(-L) * L ** k / np.prod(range(1, k + 1)) for k in range(4)]
    f = pmf(np.zeros(1), np.array([P[0]])) + pmf(rt(G, S, N), P[1] * p)
    add = lambda v: (v[:, None] + v[None]).ravel()
    f += pmf(rt(add(G), add(S), add(N)), P[2] * np.outer(p, p).ravel())
    r = np.random.default_rng(7).choice(len(p), (2000000, 3), p=p)
    f += pmf(rt(G[r].sum(1), S[r].sum(1), N[r].sum(1)), np.full(len(r), (1 - P[0] - P[1] - P[2]) / len(r)))
    tot = np.fft.irfft(np.fft.rfft(wh) * np.fft.rfft(f), m); ex = 1 - np.cumsum(tot)
    i = np.argmax(ex <= .01); return (i + (ex[i - 1] - .01) / (ex[i - 1] - ex[i]) - .5) * step


SENS = [
    ('Base case', {}),
    ('SSP5-8.5 stress', dict(sc='SSP5-8.5')),
    ('Hazard factors at 90th percentile, all perils', dict(band='high')),
    ('Hazard factors at 10th percentile, all perils', dict(band='low')),
    ('No climate change beyond the event-set basis', dict(ignore_clim=True)),
    ('Event set treated as 1995-2014 climate (no re-basing)', dict(t0=0.)),
    ('60% salvage on flooded grain, as Kestrel delivered', dict(salvage=.6)),
    ('Draft v3 building values (March 2022)', dict(index_to=160.5)),
    ('All source files taken at face value (the three rows above together)', dict(index_to=160.5, salvage=.6, t0=0.)),
    ('Building values carried on to November 2026 (+0.8%)', dict(index_to=189.3)),
    ('Repair costs 20% higher after events hitting 4+ houses', dict(surge=.2)),
    ('P2 and P3 and P4 effects 25% weaker than stated', dict(eff=.75)),
    ('P3 one year late (order missed on 15 October)', dict(start={'P3': 2029})),
    ('P4 one year late', dict(start={'P4': 2029})),
    ('Floodwall also halves closures when no water reaches the site', dict(p1_zero=True)),
    ('Off-site road closures insured', dict(road_bi_insured=True)),
    ('Sister house always open', dict(sister=False)),
    ('Storm-water (pluvial) floods keep 60% salvage', dict(river_only=True)),
    ('NFIP policies bought at LR-02, LR-04, LR-05 (premium not included)', dict(nfip_buy=True)),
]


def main(inp, out, n):
    os.makedirs(out, exist_ok=True); D = Data(inp); a = BASE; sv = lambda d, f: d.to_csv(os.path.join(out, f), index=False)
    G = pd.concat([grid(D, {**a, 'sc': sc}, n, SETS + OVER) for sc in ('SSP2-4.5', 'SSP5-8.5')]); sv(G, 'grid.csv')
    T = [(act, o, y, sc) for act, o, y in (((), 'A', 2027), ((), 'B', 2027), ((), 'C', 2027), ((), 'A', 2035), ((), 'B', 2035),
         (('P3', 'P4'), 'B', 2028), (('P3', 'P4'), 'A', 2035), (('P3', 'P4'), 'B', 2035), (('P1',), 'B', 2035), (('P4',), 'B', 2028)) for sc in ('SSP2-4.5', 'SSP5-8.5')]
    sv(pd.DataFrame([tails(D, *t[:3], {**a, 'sc': t[3]}, n) for t in T]), 'q1.csv')
    chk = []
    for act, o, y in (((), 'A', 2027), ((), 'B', 2027), ((), 'C', 2027), (('P4',), 'B', 2028), (('P3',), 'B', 2028), (('P2', 'P4'), 'B', 2028), (('P1',), 'B', 2029), (('P3', 'P4'), 'B', 2028), (('P3', 'P4'), 'B', 2035), (('P3', 'P4'), 'B', 2046)):
        g = G[(G.scenario == a['sc']) & (G.in_service == ('+'.join(act) or 'None')) & (G.option == o) & (G.hazard_year == y)].ret_1in100.iloc[0]
        chk.append(dict(in_service='+'.join(act) or 'None', option=o, hazard_year=y, simulated=g, no_simulation=exact_check(D, act, o, y, a)))
    sv(pd.DataFrame(chk), 'check.csv'); print(pd.DataFrame(chk))
    rows = []
    runs = [(name, grid(D, {**a, **k}, n // 4), {}) for name, k in SENS]; G4 = G[(G.scenario == a['sc']) & ~G.projects.isin(OVER)].reset_index(drop=True)
    runs += [(nm, G4, k) for nm, k in (('Discount rate 4%', dict(disc=.04)), ('Discount rate 8%', dict(disc=.08)), ('10-year horizon', dict(years=10)),
             ('Project prices 20% higher', dict(capex=1.2)), ('Bank limit 7.5% of net worth', dict(limit=.075 * 85e6)), ('Bank limit 8.5% of net worth', dict(limit=.085 * 85e6)),
             ('Bank limit 9.0% of net worth', dict(limit=.09 * 85e6)), ('Bank limit 10% of net worth', dict(limit=.10 * 85e6)))]
    runs[0] = ('Base case', G4, {})
    for name, g, k in runs:
        v = npv(g, **k); r = dict(test=name)
        for _, x in v.iterrows(): r['pv_' + x.projects] = x.pv_total; r['path_' + x.projects] = x.path
        q = lambda s, o, y: g[(g.projects == s) & (g.option == o) & (g.hazard_year == y)].ret_1in100.iloc[0]
        r.update(A27=q('None', 'A', 2027), B27=q('None', 'B', 2027), C27=q('None', 'C', 2027), P4B28=q('P4', 'B', 2028),
                 P34B28=q('P3+P4', 'B', 2028), P34B29=q('P3+P4', 'B', 2029), P34B35=q('P3+P4', 'B', 2035), P34B46=q('P3+P4', 'B', 2046), best=v.projects[v.pv_total.idxmin()])
        rows.append(r); print(name, r['best'], r['path_P3+P4'], flush=True); sv(pd.DataFrame(rows), 'sens.csv')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4000000)
