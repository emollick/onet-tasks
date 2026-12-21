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
