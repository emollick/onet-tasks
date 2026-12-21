"""
Flat Creek AWPF - quantitative microbial risk model.

Run:   python flatcreek_qmra.py            full run, writes results.xlsx
       python flatcreek_qmra.py --quick    2,000 simulated years, for a fast check

Needs Python 3.9+ with numpy, scipy, pandas, openpyxl. No internet.
Inputs: model_inputs.xlsx (yellow cells) and the three record files in data/.

Method in one paragraph
  Each simulated year draws the uncertain inputs once, then draws the year's equipment events
  (bus undervoltage, UF seal failures, ozone, UV and chlorine outages) on four trains. Every event
  is run through the divert timer to find the minutes of under-treated water delivered. Dose is
  volume x purified share x source concentration x 10^-(log reduction in that state). Daily
  infection probabilities combine to one annual risk per simulated year. All alternatives see the
  same events, so differences between them are not sampling noise.
Times are Central Standard Time throughout. The alarm log is converted from local clock time.
"""
import sys, os, time, itertools
import numpy as np, pandas as pd
from scipy.special import hyp1f1, ndtr

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = ('Cryptosporidium', 'Giardia', 'Norovirus')
CR, GI, NV = 0, 1, 2
CAUSES = ('Bus event, UF seal fails', 'Bus event, UF holds', 'Broken UF, other units working',
          'Ozone trip alone', 'UV trip alone', 'Chlorine loss alone', 'All units working')
MONTH_OF_DAY = np.repeat(np.arange(12), [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])


# ---------------------------------------------------------------- 1. inputs and records
def read_inputs(path):
    sh = pd.read_excel(path, sheet_name=None, header=3)
    P = dict(zip(sh['Parameters'].Name, sh['Parameters'].Value))
    for k in ('pdt_hours_existing', 'pdt_hours_alternative'):
        P[k] = [float(x) for x in str(P[k]).split(',')]
    O = {n: float(v) for n, v in zip(sh['Record overrides'].Name, sh['Record overrides'].Override) if pd.notna(v)}
    A = sh['Alternatives'].set_index('ID')
    P['share'] = sh['Blend'].iloc[:12, 1].to_numpy(float) / 100
    ct = sh['Chlorine CT table'].dropna()
    P['ct_T'], P['ct_val'] = ct.iloc[:, 0].to_numpy(float), ct.iloc[:, 1].to_numpy(float)
    return P, O, A


def local_to_cst(t):
    """US Central clock to CST. Log order settles the repeated hour each November."""
    out = t.copy()
    back = t.diff().dt.total_seconds() < 0            # clock stepped back inside the log
    after_step = back.cumsum() > 0
    for y in range(t.dt.year.min() - 1, t.dt.year.max() + 1):
        def sunday(month, n):
            d = pd.Timestamp(y, month, 1)
            return d + pd.Timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))
        start, end = sunday(3, 2) + pd.Timedelta('2h'), sunday(11, 1) + pd.Timedelta('2h')
        dst = (t >= start) & (t < end)
        repeated = (t >= end - pd.Timedelta('1h')) & (t < end) & after_step
        out[dst & ~repeated] = t[dst & ~repeated] - pd.Timedelta('1h')
    return out


def read_record(P):
    e = pd.read_csv(os.path.join(HERE, 'data', 'AWPF_T1_alarm_event_log.csv'))
    e['t'] = local_to_cst(pd.to_datetime(e.timestamp_local))
    h = pd.read_csv(os.path.join(HERE, 'data', 'AWPF_T1_historian_15min.csv'))
    h['t'] = pd.to_datetime(h.timestamp_cst)
    t0, t1 = h.t.min(), h.t.max() + pd.Timedelta('15min')
    m = lambda x: (x - t0).total_seconds() / 60       # minutes from start of record
    R = {'t0': t0, 'minutes': m(t1), 'years': m(t1) / 525600}

    # closures of the delivery port, with the reason for each
    clos, start, why, last_mode = [], 0.0, 'PDT', None
    if e[e.tag == 'FV-701'].iloc[0].state == 'ZSC': start = None
    diverted = False
    for r in e[e.tag.isin(['FV-701', 'MODE-100'])].itertuples():
        if r.tag == 'MODE-100':
            if r.state != 'RUN': last_mode = 'PDT' if r.state == 'STANDBY' else 'OFFLINE'
        elif r.state == 'DIVERT CMD': diverted = True
        elif r.state == 'ZSC': start, why = m(r.t), ('DIVERT' if diverted else last_mode); diverted = False
        elif r.state == 'ZSO' and start is not None: clos.append((start, m(r.t), why)); start = None
    if start is not None: clos.append((start, m(t1), why))
    R['closures'] = pd.DataFrame(clos, columns=['a', 'b', 'why'])

    # alarm episodes
    al = []
    for tag in ('OZ-401', 'UV-501', 'CL-601', 'AIT-401', 'AIT-501', 'AIT-601'):
        a = None
        for r in e[e.tag == tag].itertuples():
            if r.state.endswith('ALM'): a = m(r.t)
            elif a is not None: al.append((tag, a, m(r.t))); a = None
    al = pd.DataFrame(al, columns=['tag', 'a', 'b']).sort_values('a').reset_index(drop=True)
    al['dur'] = al.b - al.a
    al['delivered'] = [delivered(R['closures'], a, b) for a, b in zip(al.a, al.b)]
    bus = np.array([m(x) for x in e[(e.tag == '27-MCC2') & (e.state == 'ALM')].t])
    bus = np.array([b for b in bus if delivered(R['closures'], b, b + 1) > 0])
    near = lambda a: len(bus) > 0 and np.any((a - bus >= 0) & (a - bus < 2))
    al['bus'] = [near(a) for a in al.a]
    R['alarms'], R['bus'] = al, bus
    live = al[al.delivered > 0]
    one = lambda tag, b: live[(live.tag == tag) & (live.bus == b)].dur.to_numpy()
    R['o3_bus'], R['uv_bus'] = one('OZ-401', True), one('UV-501', True)
    R['o3_alone'], R['uv_alone'], R['cl_alone'] = one('OZ-401', False), one('UV-501', False), one('CL-601', False)
    run = np.array([m(x) for x in e[(e.tag == 'P-101') & (e.state == 'RUN')].t])
    R['restart'] = np.array([(run[run > b] - b).min() for b in bus])
    R['bus_hour'] = np.array([(t0 + pd.Timedelta(minutes=b)).hour + (t0 + pd.Timedelta(minutes=b)).minute / 60 for b in bus])

    # pressure decay results. A failed routine test is a seal failure if a bus event came before it
    # and after the last passing test. Otherwise it is wear. Checks during planned outages are left out.
    uf = e[e.tag == 'UF-201']; prev = -1e9; shock, wear = [], []
    R['intact'] = uf[(uf.state == 'PDT PASS')].value.to_numpy()
    for r in uf.itertuples():
        if r.state == 'PDT FAIL' and pd.isna(r.message):
            (shock if np.any((bus > prev) & (bus < m(r.t))) else wear).append(r.value)
        if r.state == 'PDT PASS': prev = m(r.t)
    R['shock'], R['wear'] = np.array(shock), np.array(wear)

    uvd = h.UV501_dose_mJcm2; o3out = (h.AIT401_o3_mgL == 0) & (uvd > 0)
    R['dose_low'] = uvd[o3out].to_numpy()
    R['dose_month'] = h[(h.AIT401_o3_mgL > 0) & (uvd > 0)].groupby(h.t.dt.month).UV501_dose_mJcm2.mean().reindex(range(1, 13)).to_numpy()
    R['ntu'] = h[['t', 'AIT201_permeate_ntu']]
    # share of delivered time
    R['delivered_min'] = R['minutes'] - (R['closures'].b - R['closures'].a).sum()
    return R


def delivered(clos, a, b):
    c = clos[(clos.b > a) & (clos.a < b)]
    return (b - a) - (np.minimum(c.b, b) - np.maximum(c.a, a)).sum()


# ---------------------------------------------------------------- 2. delivery: replay the log
def union_minutes(iv, lo, hi):
    tot, end = 0.0, lo
    for a, b in sorted(iv):
        a, b = max(a, end), min(b, hi)
        if b > a: tot += b - a; end = b
    return tot


def replay(R, P, timer, extra_pdt=False, second_uv=False, shared_valve=False):
    """Percent of hours delivering if the recorded alarms had met these settings. Returns whole record, lowest 12 months."""
    C = R['closures']; iv = [(a, b) for a, b, w in C.itertuples(index=False) if w != 'DIVERT']
    al = R['alarms'][['a', 'b', 'bus', 'tag']].to_numpy(object).tolist()
    sys_len = R['minutes']
    if second_uv: al += [[(a + 7920) % sys_len, (a + 7920) % sys_len + b - a, False, t] for a, b, s, t in al if t == 'UV-501' and not s and b - a < 100]
    if shared_valve:
        for k in (1, 2, 3):
            al += [[(a + k * 14500) % sys_len, (a + k * 14500) % sys_len + b - a, False, t] for a, b, s, t in list(al)[:len(R['alarms'])] if not s and b - a < 100]
    al.sort(key=lambda x: x[0])
    # join alarms that overlap: the initiators share one timer
    ep = []
    for a, b, *_ in al:
        if ep and a <= ep[-1][1]: ep[-1][1] = max(ep[-1][1], b)
        else: ep.append([a, b])
    n = 0; shut = None
    for a, b in ep:
        if shut and a < shut[1]: shut[1] = max(shut[1], b + P['requalification_min'])   # alarm during requalification restarts it
        elif b - a > timer:
            if shut: iv.append(tuple(shut))
            shut = [a + timer + P['valve_travel_min'], b + P['requalification_min'] + 0.15]; n += 1
    if shut: iv.append(tuple(shut))
    if extra_pdt:
        base = P['pdt_hours_existing']
        for hr in [x for x in P['pdt_hours_alternative'] if x not in base]:
            iv += [(d * 1440 + hr * 60, d * 1440 + hr * 60 + P['pdt_outage_min']) for d in range(int(sys_len // 1440))]
    frac = lambda lo, hi: 1 - union_minutes(iv, lo, hi) / (hi - lo)
    starts = [(R['t0'] + pd.DateOffset(months=k)) for k in range(0, 24)]
    wins = []
    for s in starts:
        lo = (s - R['t0']).total_seconds() / 60; hi = ((s + pd.DateOffset(years=1)) - R['t0']).total_seconds() / 60
        if hi <= sys_len + 1: wins.append(frac(lo, hi))
    return frac(0, sys_len), min(wins), n


def settings(alts, P):
    s = set(alts)
    return dict(A='A' in s, B='B' in s, C='C' in s, D='D' in s, E='E' in s, F='F' in s, G='G' in s,
                timer=P['timer_alternative_min'] if 'F' in s else P['timer_existing_min'],
                tests=P['pdt_hours_alternative'] if 'E' in s else P['pdt_hours_existing'])


# ---------------------------------------------------------------- 3. source water: Bayesian fits
def chains(loglik, start, scale, rng, n_chain=200, n_step=1500, keep=50):
    """Plain Metropolis on many short parallel chains. Returns n_chain*keep draws."""
    x = start + rng.normal(size=(n_chain, len(start))) * scale; L = loglik(x); out = []
    for k in range(n_step):
        y = x + rng.normal(size=x.shape) * scale * 0.9; Ly = loglik(y)
        ok = np.log(rng.random(n_chain)) < Ly - L
        x = np.where(ok[:, None], y, x); L = np.where(ok, Ly, L)
        if k >= n_step // 3 and (k - n_step // 3) % max(1, (n_step - n_step // 3) // keep) == 0: out.append(x.copy())
    return np.concatenate(out)


def fit_source(rng):
    f = os.path.join(HERE, 'data', 'FlatCreek_source_water_pathogens_2024-2026.xlsx')
    d = pd.read_excel(f, sheet_name='Samples', header=4); s = pd.read_excel(f, sheet_name='Matrix spikes', header=3)
    d.columns = ['id', 'date', 'ntu', 'temp', 'vol', 'crypto', 'giardia', 'g1', 'g2']
    w = 2 * np.pi * d.date.dt.dayofyear.to_numpy() / 365.25; c, sn = np.cos(w), np.sin(w)
    fit = {}
    for name, cnt, sp, rec in (('crypto', d.crypto, s.iloc[:, 2], s.iloc[:, 3]), ('giardia', d.giardia, s.iloc[:, 4], s.iloc[:, 5])):
        ratio = (rec / sp).to_numpy(); rbar, se = ratio.mean(), ratio.std(ddof=1) / np.sqrt(len(ratio))
        k = cnt.to_numpy(float); E = d.vol.to_numpy(float) * rbar
        from scipy.special import gammaln
        def ll(p):       # gamma-Poisson: mean seasonal, shape exp(p1)
            a = np.exp(p[:, [1]]); mu = np.exp(p[:, [0]] + p[:, [2]] * c + p[:, [3]] * sn) * E
            return (gammaln(k + a) - gammaln(a) + a * np.log(a / (a + mu)) + k * np.log(mu / (a + mu))).sum(1) - 0.5 * (p[:, 1] / 3) ** 2
        st = np.array([np.log(k.sum() / E.sum()), 0.0, 0, 0]); dr = chains(ll, st, np.array([.16, .2, .22, .22]), rng)
        fit[name] = dr; fit[name + '_rec'] = (rbar, se, len(ratio)); fit[name + '_mean'] = k.sum() / E.sum()
    g1 = pd.to_numeric(d.g1, errors='coerce'); hi = np.log(d.g2 + g1.fillna(190)).to_numpy(); lo = np.log(d.g2 + g1.fillna(0)).to_numpy()
    cens = g1.isna().to_numpy()
    def ll(p):           # GI + GII, lognormal, seasonal. GI below 190 gc/L is treated as anywhere from 0 to 190
        sd = np.exp(p[:, [1]]); mu = p[:, [0]] + p[:, [2]] * c + p[:, [3]] * sn
        pdf = -0.5 * ((hi - mu) / sd) ** 2 - np.log(sd)
        dif = np.log(np.maximum(ndtr((hi - mu) / sd) - ndtr((lo - mu) / sd), 1e-300))
        return np.where(cens, dif, pdf).sum(1)
    fit['noro'] = chains(ll, np.array([8.84, -.08, 1.39, .36]), np.array([.11, .1, .16, .16]), rng)
    fit['noro_mean'] = float((d.g2 + g1.fillna(95)).mean())
    X = np.c_[np.ones(len(d)), c, sn]; fit['temp'] = np.linalg.lstsq(X, d.temp.to_numpy(float), rcond=None)[0]
    return fit


# ---------------------------------------------------------------- 4. one block of simulated years
def draw_block(n, P, O, R, F, rng):
    """Everything random. Drawn once and shared by every alternative."""
    T, Y = P['n_trains'], R['years']; D = {'n': n}
    put = lambda name, v: np.full(v.shape, O[name]) if name in O else v               # override after drawing, so the other random numbers do not move
    rate = lambda name, k: put(name, rng.gamma(k + 0.5, 1 / Y, n))
    D['bus_rate'] = rate('bus_events_per_year', len(R['bus'])); D['wear_rate'] = rate('wear_breaches_per_year', len(R['wear']))
    D['o3_rate'] = rate('o3_trips_per_year', len(R['o3_alone'])); D['uv_rate'] = rate('uv_trips_per_year', len(R['uv_alone']))
    D['cl_rate'] = rate('cl_losses_per_year', len(R['cl_alone']))
    nb, ns = len(R['bus']), len(R['shock'])
    D['p_breach'] = put('p_breach_given_bus', rng.beta(ns + .5, nb - ns + .5, n))
    sd = R['shock'].std(ddof=1)
    D['breach_mean'] = put('breach_lrv_mean', R['shock'].mean() + sd / np.sqrt(ns) * rng.standard_t(ns - 1, n))
    D['uv_slope'] = P['uv_virus_log_per_mJ'] * (1 + P['uv_virus_slope_cv'] * rng.normal(size=n))
    D['cl_factor'] = np.clip(1 + P['cl_lrv_cv'] * rng.normal(size=n), .5, 1.5)
    q = P['ups_fail_per_demand_mean']; k = P['ups_fail_prior_strength']
    from scipy.special import betaincinv
    z = rng.random(n); D['ups_fail'] = betaincinv(q * k, (1 - q) * k, z) if 0 < q < 1 else np.full(n, float(q))

    # source concentration for each day
    w = 2 * np.pi * (np.arange(365) + 1) / 365.25; c, s = np.cos(w), np.sin(w); conc = np.zeros((n, 365, 3)); means = []
    for j, name in ((CR, 'crypto'), (GI, 'giardia')):
        p = F[name][rng.integers(len(F[name]), size=n)]; a = np.exp(p[:, 1])[:, None]
        rbar, se, _ = F[name + '_rec']; adj = rbar / np.clip(rng.normal(rbar, se, n), .5 * rbar, 1.5 * rbar)
        mu = np.exp(p[:, [0]] + p[:, [2]] * c + p[:, [3]] * s) * adj[:, None] * O.get(name + '_mean_multiplier', 1)
        conc[:, :, j] = mu * rng.gamma(np.broadcast_to(a, mu.shape)) / a; means.append(mu.mean(1))
    p = F['noro'][rng.integers(len(F['noro']), size=n)]; sg = np.exp(p[:, [1]])
    mu = p[:, [0]] + p[:, [2]] * c + p[:, [3]] * s + np.log(O.get('noro_mean_multiplier', 1))
    conc[:, :, NV] = np.exp(mu + sg * rng.normal(size=mu.shape)); means.append(np.exp(mu + sg ** 2 / 2).mean(1))
    D['conc'] = conc; D['mean_conc'] = np.array(means).T
    temp = F['temp'][0] + F['temp'][1] * c + F['temp'][2] * s
    D['temp_f'] = P['ct_val'][list(P['ct_T']).index(15)] / np.interp(temp, P['ct_T'], P['ct_val']) if P['cl_temp_correction'] else np.ones(365)

    # events: number, day, hour, size. Arrays are padded and masked.
    def events(lam, tail):
        K = rng.poisson(np.broadcast_to(lam[(...,) + (None,) * len(tail)], (n,) + tail)); m = max(1, K.max())
        mask = np.arange(m) < K[..., None]; return mask, rng.integers(365, size=mask.shape), rng.random(mask.shape) * 24
    pick = lambda a, shape: a[rng.integers(len(a), size=shape)]
    m, d, _ = events(D['bus_rate'], ()); D['bus'] = (m, d, pick(R['bus_hour'], m.shape))
    D['bus_o3'] = pick(R['o3_bus'], m.shape)                                           # all four trains see one event
    D['bus_uv'] = put('uv_restrike_min', pick(R['uv_bus'], m.shape + (T,)))
    D['bus_restart'] = put('pump_restart_min', pick(R['restart'], m.shape + (T,)))
    D['bus_breach'] = rng.random(m.shape + (T,)) < D['p_breach'][:, None, None]
    D['bus_lrv'] = np.clip(D['breach_mean'][:, None, None] + sd * rng.normal(size=m.shape + (T,)), 0.3, 4)
    D['bus_ups_fail'] = rng.random(m.shape) < D['ups_fail'][:, None]
    D['bus_dose'] = put('uv_dose_ozone_out', pick(R['dose_low'], m.shape + (T,)))
    for key, lam, durs in (('wear', 'wear_rate', None), ('o3', 'o3_rate', R['o3_alone']), ('uv', 'uv_rate', R['uv_alone']), ('cl', 'cl_rate', R['cl_alone'])):
        D[key] = events(D[lam], (T,)); sh = D[key][0].shape
        if durs is not None: D[key + '_dur'] = pick(durs, sh)
    D['wear_lrv'] = np.clip(R['wear'].mean() + sd * rng.normal(size=D['wear'][0].shape), 0.3, 4)
    D['o3_dose'] = put('uv_dose_ozone_out', pick(R['dose_low'], D['o3'][0].shape))
    D['intact'] = pick(R['intact'], (n, 365))
    return D


def passed(s, e, dur, S, P):
    """Minutes of water made in (s, e) that reach the customer. Alarm starts at 0 and lasts dur minutes."""
    Tc = S['timer'] + P['valve_travel_min']; div = dur > S['timer']
    plain = np.where(div, np.maximum(0, np.minimum(e, Tc) - s), np.maximum(0, e - s))
    if not S['C']: return plain
    k = int(P['tank_C_mixed_tanks']); tau = P['tank_C_minutes']; To = dur + P['requalification_min']; e = np.maximum(e, s)
    if k >= 50:          # plug flow: water made at u leaves at u + tau
        lost = np.maximum(0, np.minimum(e + tau, To) - np.maximum(s + tau, Tc))
        return np.where(div, (e - s) - lost, e - s)
    from scipy.special import gammainc
    G = lambda x: np.where(x > 0, x * gammainc(k, np.maximum(x, 0) * k / tau) - tau * gammainc(k + 1, np.maximum(x, 0) * k / tau), 0.0)  # integral of outlet response
    out = lambda a, b: (G(b - s) - G(b - e)) - (G(a - s) - G(a - e))                   # off-spec minutes leaving between a and b
    return np.where(div, np.maximum(0, (e - s) - out(Tc, To)), e - s)


def simulate(D, alts, P, R):
    """Annual risk for one set of alternatives. Returns risk (n x 3) and expected dose-risk by cause (n x 7 x 3)."""
    S = settings(alts, P); n, T = D['n'], P['n_trains']; cap = P['cap_any']
    share = P['share'][MONTH_OF_DAY]; V = P['intake_L_per_day']; day_min = 1440 * R['avail']
    uvp = min(P['uv_protozoa_lrv'], P['cap_uv_protozoa']); o3g, o3v = P['o3_giardia_lrv'], min(P['o3_virus_lrv'], cap); ufv = P['uf_virus_lrv']
    base = P['cl_virus_lrv15_extended'] if S['G'] else P['cl_virus_lrv15_existing']
    tf = np.maximum(1.0, D['temp_f']) if 'W' in alts else D['temp_f']                  # W: residual raised below 15 C to hold the 15 C value
    cl = np.minimum(cap, base * D['cl_factor'][:, None] * tf[None, :])                 # n x 365
    nuv = 2 if S['A'] else 1
    slope = D['uv_slope']; dose_day = R['dose_month'][MONTH_OF_DAY]
    uv_on = np.minimum(cap, slope[:, None] * dose_day[None, :])                        # one reactor, normal water
    uv_all = np.minimum(cap, nuv * slope[:, None] * dose_day[None, :])
    tot = np.zeros((n, 365, 3)); by = np.zeros((n, len(CAUSES), 3)); ii = np.arange(n)
    lin = D['lin']                                                                     # low-dose risk per organism

    def add(cause, mask, day, minutes, lrv):
        """minutes, lrv broadcast to mask shape; lrv is a 3-tuple of arrays."""
        it = np.broadcast_to(ii.reshape((n,) + (1,) * (mask.ndim - 1)), mask.shape)[mask]; dd = day[mask]
        mi = np.broadcast_to(minutes, mask.shape)[mask] / day_min / T * share[dd] * V
        for j in range(3):
            if lrv[j] is None: continue
            x = mi * D['conc'][it, dd, j] * 10.0 ** -np.broadcast_to(lrv[j], mask.shape)[mask]
            tot[:, :, j] += np.bincount(it * 365 + dd, x, n * 365).reshape(n, 365); by[:, cause, j] += np.bincount(it, x, n) * lin[j]

    sl = lambda a, like: a.reshape((n,) + (1,) * (like.ndim - 1))
    clat = lambda day: cl[sl(ii, day), day]

    # UF failures: from bus events and from wear, until the next pressure test
    tests = np.array(sorted(S['tests']))
    def to_test(hr): nxt = np.concatenate([tests, [tests[0] + 24]]); return (nxt[np.searchsorted(tests, hr, 'right')] - hr) * 60 
    bm, bd, bh = D['bus']; bT = np.broadcast_to(bm[..., None], bm.shape + (T,)); bdT = np.broadcast_to(bd[..., None], bT.shape)
    bstart = (bd * 1440 + bh * 60)[..., None]; blen = np.broadcast_to(to_test(bh)[..., None], bT.shape)
    wm, wd, wh = D['wear']; wstart = wd * 1440 + wh * 60; wlen = to_test(wh)
    bb = bT & D['bus_breach']
    add(2, bb, bdT, blen, (D['bus_lrv'] + uvp, D['bus_lrv'] + o3g + uvp, None))
    add(2, wm, wd, wlen, (D['wear_lrv'] + uvp, D['wear_lrv'] + o3g + uvp, None))
    # UF log reduction at a given minute on a given train: intact value unless a failure is open
    B0 = np.where(bb, bstart, np.inf).transpose(0, 2, 1); B1 = B0 + blen.transpose(0, 2, 1); BL = D['bus_lrv'].transpose(0, 2, 1)
    W0 = np.where(wm, wstart, np.inf); W1 = W0 + wlen
    F0, F1, FL = np.concatenate([B0, W0], 2), np.concatenate([B1, W1], 2), np.concatenate([BL, D['wear_lrv']], 2)    # n x T x K
    def uf(day, start):     # day, start: n x T x M
        open_ = (start[..., None] >= F0[:, :, None, :]) & (start[..., None] < F1[:, :, None, :])
        return np.where(open_, FL[:, :, None, :], D['intact'][sl(ii, day), day][..., None]).min(-1)

    # bus events. Phase 1: pump back, no ozone, lamps dark. Phase 2: lamps hot, ozone still out.
    Do = np.broadcast_to(D['bus_o3'][..., None], bT.shape); s0 = D['bus_restart']
    ride = S['B'] & ~D['bus_ups_fail'][..., None] if S['B'] else np.zeros(bT.shape, bool)
    L = np.where(ride, s0, np.maximum(D['bus_uv'], s0))                                # lamps back
    m1 = passed(s0, np.minimum(L, Do), Do, S, P); m2 = passed(L, np.maximum(Do, L), Do, S, P)
    U = uf(bdT.transpose(0, 2, 1), np.broadcast_to(bstart, bT.shape).transpose(0, 2, 1)).transpose(0, 2, 1)
    uvlow = np.minimum(cap, nuv * slope[:, None, None] * D['bus_dose']); C_ = clat(bdT)
    for cause, msk in ((0, bb), (1, bT & ~D['bus_breach'])):
        add(cause, msk, bdT, m1, (U, U, C_ + ufv)); add(cause, msk, bdT, m2, (U + uvp, U + uvp, C_ + uvlow + ufv))

    # ozone trips: UV stays on at low dose
    m_, d_, h_ = D['o3']; u = uf(d_, d_ * 1440 + h_ * 60); mi = passed(0., D['o3_dur'], D['o3_dur'], S, P)
    add(3, m_, d_, mi, (u + uvp, u + uvp, clat(d_) + ufv + np.minimum(cap, nuv * slope[:, None, None] * D['o3_dose'])))
    # UV trips: ozone stays on. With a second reactor, the other one carries the water.
    m_, d_, h_ = D['uv']; u = uf(d_, d_ * 1440 + h_ * 60); mi = passed(0., D['uv_dur'], D['uv_dur'], S, P)
    left_p = uvp if S['A'] else 0.0; left_v = uv_on[sl(ii, d_), d_] if S['A'] else 0.0
    add(4, m_, d_, mi, (u + left_p, u + o3g + left_p, clat(d_) + o3v + left_v + ufv))
    # chlorine losses
    m_, d_, h_ = D['cl']; add(5, m_, d_, passed(0., D['cl_dur'], D['cl_dur'], S, P), (None, None, o3v + uv_all[sl(ii, d_), d_] + ufv))
    # all units working
    allday = np.ones((n, 365), bool); dd = np.broadcast_to(np.arange(365), (n, 365))
    add(6, allday, dd, day_min * T, (D['intact'] + uvp, D['intact'] + o3g + uvp, o3v + uv_all + cl + ufv))

    if S['D']:           # fully mixed tank: same organisms, spread over later days
        ln = P['tank_D_hours'] / 24; same = 1 - ln * (1 - np.exp(-1 / ln)); carry = np.exp(-1 / ln); out = np.zeros_like(tot); held = np.zeros((n, 3))
        for t in list(range(355, 365)) + list(range(365)):
            out[:, t] = tot[:, t] * same + held * (1 - carry); held = held * carry + tot[:, t] * (1 - same)
        tot = out
    p = np.stack([-np.expm1(-P['r_crypto'] * tot[..., CR]), -np.expm1(-P['r_giardia'] * tot[..., GI]), noro_p(tot[..., NV], P)], -1)
    return -np.expm1(np.log1p(-np.minimum(p, 1 - 1e-12)).sum(1)), by


def noro_p(d, P):
    if P['noro_model'] == 'FP': return -P['noro_FP_A'] * np.expm1(-d)
    if P['noro_model'] == 'HYP':
        a, b = P['noro_alpha'], P['noro_beta']; return np.where(d < 1e-4, a / (a + b) * d, 1 - hyp1f1(a, a + b, -d))
    if P['noro_model'] == 'BP': return -np.expm1(-P['noro_alpha'] * np.log1p(d / P['noro_beta']))
    raise SystemExit('noro_model must be FP, HYP or BP')


def noro_slope(P):
    a, b = P['noro_alpha'], P['noro_beta']; return {'FP': P['noro_FP_A'], 'HYP': a / (a + b), 'BP': a / b}[P['noro_model']]


def run(sets, P, O, R, F, n, seed, block=250):
    """Risk for every set over n simulated years."""
    out = {s: [] for s in sets}; by = {s: 0 for s in sets}; par = []
    for b in range(0, n, block):
        k = min(block, n - b); D = draw_block(k, P, O, R, F, np.random.default_rng([int(seed), b]))
        D['lin'] = (P['r_crypto'], P['r_giardia'], noro_slope(P))
        for s in sets:
            r, c = simulate(D, s, P, R); out[s].append(r); by[s] = by[s] + c.sum(0) / n
        par.append(np.c_[D['mean_conc'], D['bus_rate'], D['p_breach'], D['breach_mean'], D['bus'][0].sum(1), (D['bus'][0][..., None] & D['bus_breach']).sum((1, 2)),
                         D['cl_factor'], D['uv_slope'], D['ups_fail'], D['o3_rate'], D['uv_rate'], D['wear_rate'],
                         (D['bus_ups_fail'] & D['bus'][0]).sum(1)])
    return {s: np.concatenate(v) for s, v in out.items()}, by, np.concatenate(par)


PAR = ['Cryptosporidium mean', 'Giardia mean', 'Norovirus mean', 'Bus event rate', 'Chance a seal fails', 'UF log reduction when failed', 'Bus events in the year',
       'UF seal failures in the year', 'Chlorine log reduction', 'UV virus slope', 'UPS failure chance', 'Ozone trip rate', 'UV trip rate', 'UF wear rate', 'UPS failures in the year']


# ---------------------------------------------------------------- 5. sensitivity
def cases(P):
    """Name, parameter changes, override changes."""
    return [
        ('Model as run', {}, {}),
        ('Norovirus: Teunis 1F1', {'noro_model': 'HYP'}, {}),
        ('Norovirus: approximate beta-Poisson', {'noro_model': 'BP'}, {}),
        ('Norovirus: ceiling, every gene copy infects', {'noro_model': 'FP', 'noro_FP_A': 1.0}, {}),
        ('UF credited 1.5 log for virus (Rev B value)', {'uf_virus_lrv': 1.5}, {}),
        ('UV virus credit from RT-qPCR slope (0.0022 per mJ)', {'uv_virus_log_per_mJ': 0.0022}, {}),
        ('No temperature correction on chlorine', {'cl_temp_correction': 0}, {}),
        ('Chlorine log reduction 20% lower', {'cl_virus_lrv15_existing': .8 * P['cl_virus_lrv15_existing'], 'cl_virus_lrv15_extended': .8 * P['cl_virus_lrv15_extended']}, {}),
        ('Ozone virus credit 4.0', {'o3_virus_lrv': 4.0}, {}),
        ('No ozone credit for Giardia', {'o3_giardia_lrv': 0.0}, {}),
        ('Source concentrations 3 times higher', {}, {'crypto_mean_multiplier': 3, 'giardia_mean_multiplier': 3, 'noro_mean_multiplier': 3}),
        ('Bus events 20 a year', {}, {'bus_events_per_year': 20}),
        ('No bus events reach customers (pump held off until UV and ozone are back)', {}, {'bus_events_per_year': 0}),
        ('Every bus event breaks a seal', {}, {'p_breach_given_bus': 1.0}),
        ('No bus event breaks a seal', {}, {'p_breach_given_bus': 0.0}),
        ('UF log reduction 0.5 when failed', {}, {'breach_lrv_mean': 0.5}),
        ('UPS never fails', {'ups_fail_per_demand_mean': 0.0}, {}),
        ('UPS fails 1 time in 20', {'ups_fail_per_demand_mean': 0.05}, {}),
        ('UPS fails 1 time in 10', {'ups_fail_per_demand_mean': 0.10}, {}),
        ('UPS fails 1 time in 4', {'ups_fail_per_demand_mean': 0.25}, {}),
        ('Buffer tank C with internal walls (6 tanks in series)', {'tank_C_mixed_tanks': 6}, {}),
        ('Buffer tank C in perfect plug flow', {'tank_C_mixed_tanks': 99}, {}),
    ]


# ---------------------------------------------------------------- 6. main
COLD = ', chlorine raised in cold water'
def label(s):
    k = [x for x in s if x != 'W']
    return (' + '.join(k) if k else 'Plant as it stands') + (COLD if 'W' in s else '')


def main():
    t = time.time(); quick = '--quick' in sys.argv
    P, O, A = read_inputs(os.path.join(HERE, 'model_inputs.xlsx')); n = 2000 if quick else int(P['n_iterations'])
    P['n_trains'] = int(P['n_trains']); R = read_record(P); R['avail'] = R['delivered_min'] / R['minutes']
    F = fit_source(np.random.default_rng(int(P['random_seed'])))
    print('Record: %d bus events, %d UF seal failures, %d UF wear failures, %.2f%% delivering' % (len(R['bus']), len(R['shock']), len(R['wear']), 100 * R['avail']))

    # delivery and cost for all 128 sets
    ids = list(A.index); cost = A.iloc[:, 1].astype(float).to_dict(); allsets = [s for k in range(len(ids) + 1) for s in itertools.combinations(ids, k)]
    dcache = {}
    def deliv(s):
        key = ('F' in s, 'E' in s, 'A' in s)
        if key not in dcache: dcache[key] = replay(R, P, settings(s, P)['timer'], extra_pdt=key[1], second_uv=key[2])
        return dcache[key]
    inbud = [s for s in allsets if sum(cost[i] for i in s) <= P['budget_million'] + 1e-9]
    risk, by, par = run(inbud + [s + ('W',) for s in inbud], P, O, R, F, n, P['random_seed'])     # W is an operating setting, not a capital item
    print('Risk runs done, %.0f s' % (time.time() - t))
    rows = []
    for s in allsets:
        d = deliv(s); c = sum(cost[i] for i in s); row = {'Set': label(s), 'Cost, $M': round(c, 3), 'Within budget': c <= P['budget_million'] + 1e-9,
            'Delivery, whole record %': 100 * d[0], 'Delivery, lowest 12 months %': 100 * d[1], 'Keeps delivery commitment': d[1] >= P['delivery_commitment']}
        if s in risk:
            r = risk[s]
            for j, p in enumerate(PATH): row[p + ' mean'] = r[:, j].mean(); row[p + ' 95th'] = np.percentile(r[:, j], 95); row[p + ' share of years under 1e-4'] = (r[:, j] < 1e-4).mean()
            row['Meets benchmark (all three, 95th)'] = all(np.percentile(r[:, j], 95) <= 1e-4 for j in range(3))
            row['All three under 1e-4, share of years'] = (r < 1e-4).all(1).mean()
            r = risk[s + ('W',)]; row['Norovirus mean, chlorine raised in cold water'] = r[:, NV].mean(); row['Norovirus 95th, chlorine raised in cold water'] = np.percentile(r[:, NV], 95)
            row['All three under 1e-4, share of years, chlorine raised'] = (r < 1e-4).all(1).mean()
            row['Meets benchmark, chlorine raised in cold water'] = all(np.percentile(r[:, j], 95) <= 1e-4 for j in range(3))
        rows.append(row)
    res = pd.DataFrame(rows)
    can = res[(res['Within budget']) & (res['Keeps delivery commitment'])].sort_values('Cost, $M')
    ok = can[can['Meets benchmark (all three, 95th)'] == True]; okw = can[can['Meets benchmark, chlorine raised in cold water'] == True]
    print('Sets that pass risk, budget and delivery at today\'s chlorine setting:', list(ok.Set)); print('Same, with chlorine raised in cold water:          ', list(okw.Set))
    pick = ok if len(ok) else okw
    best = tuple(x for x in pick.iloc[0]['Set'].split(' + ') if x in ids) if len(pick) else None
    verdict = 'Pass at the current chlorine setting: %s. Pass with chlorine raised in cold water: %s.' % (', '.join(ok.Set) or 'none', ', '.join(okw.Set) or 'none')

    # delivery detail
    dd = [('Valve record FV-701', 100 * R['avail'], None, int((R['closures'].why == 'DIVERT').sum()))]
    for nm, kw in (('Replay, timer 10 min (check)', dict(timer=P['timer_existing_min'])), ('A: second reactor alarms added', dict(timer=P['timer_existing_min'], second_uv=True)),
                   ('C: if one shared valve diverts all four trains', dict(timer=P['timer_existing_min'], shared_valve=True)),
                   ('E: test every 8 h', dict(timer=P['timer_existing_min'], extra_pdt=True)), ('F: timer 2 min', dict(timer=P['timer_alternative_min'])),
                   ('E + F', dict(timer=P['timer_alternative_min'], extra_pdt=True))) + tuple(('Timer %g min' % x, dict(timer=x)) for x in (4, 5, 6, 7, 8, 9)):
        a, b, k = replay(R, P, **kw); dd.append((nm, 100 * a, 100 * b, k))
    dd = pd.DataFrame(dd, columns=['Case', 'Delivering, whole record %', 'Delivering, lowest 12 months %', 'Diverts in record'])

    # what starts each divert at the existing timer
    C = R['closures']; al = R['alarms']; why = []
    for a in C[C.why == 'DIVERT'].a:
        x = al[(al.a < a) & (al.b > a - P['valve_travel_min'] - 1) & (al.a > a - 200)]
        why.append('Bus event' if x.bus.any() else {'OZ': 'Ozone trip', 'UV': 'UV trip', 'CL': 'Chlorine loss', 'AI': 'Analyzer disagreement'}[x.sort_values('a').iloc[0].tag[:2]] if len(x) else 'Unmatched')
    why = pd.Series(why).value_counts().rename_axis('Cause').reset_index(name='Diverts')

    # sensitivity, for the plant as it stands and the chosen set
    sens = []; focus = [(), ('A',), ('C',), ('D',), ('G',)] + ([best, best + ('W',)] if best else [])
    for nm, dp, do in cases(P):
        k = min(n, 1000 if quick else 4000); r, _, _ = run(list(dict.fromkeys(focus)), {**P, **dp}, {**O, **do}, R, F, k, P['random_seed'])
        for s in dict.fromkeys(focus):
            sens.append({'Case': nm, 'Set': label(s), **{p + m: (r[s][:, j].mean() if m == ' mean' else np.percentile(r[s][:, j], 95)) for j, p in enumerate(PATH) for m in (' mean', ' 95th')}})
    sens = pd.DataFrame(sens); print('Sensitivity done, %.0f s' % (time.time() - t))

    # drivers
    from scipy.stats import spearmanr
    drv = []
    for s in [()] + ([best, best + ('W',)] if best else []):
        for j, p in enumerate(PATH):
            for k, nm in enumerate(PAR):
                if np.ptp(par[:, k]) > 0: drv.append((label(s), p, nm, spearmanr(par[:, k], risk[s][:, j])[0]))
    drv = pd.DataFrame(drv, columns=['Set', 'Pathogen', 'Input', 'Rank correlation with annual risk'])
    cs = pd.DataFrame([(label(s), CAUSES[k], *by[s][k], *(by[s][k] / by[s].sum(0))) for s in [x for x in inbud if len(x) <= 1 or x == best] + ([best + ('W',)] if best else []) for k in range(7)],
                      columns=['Set', 'Cause'] + [p + ' annual risk' for p in PATH] + [p + ' share' for p in PATH])

    # coincidence check
    lv = al[al.delivered > 0]; H = R['delivered_min'] / 60; o3 = lv[lv.tag == 'OZ-401'].delivered.sum() / 60; uv = lv[lv.tag == 'UV-501'].delivered.sum() / 60
    both = sum(delivered(C, max(o.a, u.a), min(o.b, u.b)) for o in lv[lv.tag == 'OZ-401'].itertuples() for u in lv[lv.tag == 'UV-501'].itertuples() if min(o.b, u.b) > max(o.a, u.a)) / 60
    q = lambda a: '%.2f to %.2f, mean %.2f' % (a.min(), a.max(), a.mean())
    rec = pd.DataFrame([
        ('Record length', '%.0f days' % (R['minutes'] / 1440)), ('Hours delivering', '%.0f' % H), ('Delivering', '%.2f%%' % (100 * R['avail'])),
        ('Bus events while delivering', '%d, or %.1f a year' % (len(R['bus']), len(R['bus']) / R['years'])), ('Bus events followed by a failed pressure test', len(R['shock'])),
        ('UF log reduction, seal failures', q(R['shock'])), ('UF log reduction, wear failures', q(R['wear'])), ('UF log reduction, passing tests', q(R['intact'])),
        ('Ozone trips alone', '%d, or %.1f a year' % (len(R['o3_alone']), len(R['o3_alone']) / R['years'])), ('UV trips alone', '%d, or %.1f a year' % (len(R['uv_alone']), len(R['uv_alone']) / R['years'])),
        ('Chlorine losses', '%d, or %.1f a year' % (len(R['cl_alone']), len(R['cl_alone']) / R['years'])),
        ('Lamp restrike after bus event, min', q(R['uv_bus'])), ('Ozone outage after bus event, min', q(R['o3_bus'])), ('Pump restart after bus event, min', q(R['restart'])),
        ('Hour of day of bus events, CST', q(R['bus_hour'])), ('UV dose while ozone is out, mJ/cm2', q(R['dose_low'])),
        ('Ozone out while delivering', '%.2f h, %.4f%%' % (o3, 100 * o3 / H)), ('UV out while delivering', '%.2f h, %.4f%%' % (uv, 100 * uv / H)),
        ('Both out, if independent', '%.2f hours per million' % (1e6 * o3 * uv / H / H)), ('Both out, recorded', '%.2f h, %.0f hours per million' % (both, 1e6 * both / H)),
        ('Cryptosporidium mean, per L, recovery corrected', '%.2f' % F['crypto_mean']), ('Giardia mean, per L, recovery corrected', '%.1f' % F['giardia_mean']), ('Norovirus GI + GII mean, gc/L', '%.0f' % F['noro_mean']),
        ('Fitted yearly means used in the runs, median (Crypto, Giardia per L; norovirus gc/L)', '%.1f, %.1f, %.0f' % tuple(np.median(par[:, :3], 0))),
        ('Cryptosporidium recovery', '%.3f, standard error %.3f, %d spikes' % F['crypto_rec']), ('Giardia recovery', '%.3f, standard error %.3f, %d spikes' % F['giardia_rec']),
    ], columns=['Item', 'Value'])

    short = res[res.Set.isin(['Plant as it stands'] + ids + ([label(best)] if best else []))]
    out = os.path.join(HERE, 'results_quick.xlsx' if quick else 'results.xlsx')
    write(out, [('Summary', short), ('All sets', res), ('Causes', cs), ('Sensitivity', sens), ('Delivery', dd), ('Divert causes', why), ('Drivers', drv), ('Record', rec)], P, O, n, best, R, F, verdict)
    pd.set_option('display.width', 250, 'display.max_columns', 30, 'display.max_rows', 400)
    print(short.to_string(index=False)); print('Wrote', out, '%.0f s' % (time.time() - t))


def write(path, tabs, P, O, n, best, R, F, verdict):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
    wb = Workbook(); wb.remove(wb.active); head = PatternFill('solid', fgColor='1F3864')
    notes = {'Summary': 'Annual infection risk per person, %d simulated years. Benchmark 0.0001 at the 95th percentile. Sets inside the budget and the delivery commitment - %s' % (n, verdict),
             'All sets': 'All 128 sets. Risk is run only for sets within budget.', 'Causes': 'Expected annual risk by cause of the under-treated water.',
             'Sensitivity': 'One change at a time, same random numbers, up to 4,000 simulated years.', 'Delivery': 'Recorded alarms replayed against each setting. Commitment is 92.0%.',
             'Divert causes': 'What started each recorded divert.', 'Drivers': 'Spearman rank correlation. Closer to 1 or -1 means a stronger driver.', 'Record': 'What the script read from the Train 1 and source water records.'}
    for nm, df in tabs:
        ws = wb.create_sheet(nm); ws['A1'] = notes[nm]; ws['A1'].font = Font(name='Calibri', italic=True)
        for j, c in enumerate(df.columns, 1):
            x = ws.cell(3, j, c); x.font = Font(name='Calibri', bold=True, color='FFFFFF'); x.fill = head; x.alignment = Alignment(wrap_text=True, vertical='center')
            ws.column_dimensions[get_column_letter(j)].width = 46 if j == 1 and nm != 'Drivers' else 34 if df[c].dtype == object else 17
        for i, r in enumerate(df.itertuples(index=False), 4):
            for j, v in enumerate(r, 1):
                if isinstance(v, (np.floating, float)): v = None if np.isnan(v) else float(v)
                elif isinstance(v, np.integer): v = int(v)
                elif isinstance(v, np.bool_): v = bool(v)
                x = ws.cell(i, j, v); c = df.columns[j - 1]
                if isinstance(v, float): x.number_format = '0%' if 'share' in c else '0.00' if ('%' in c or '$' in c or 'correlation' in c) else '0.0E+00'
        ws.freeze_panes = 'B4'
    handcheck(wb, P, R, F)
    wb.save(path)


def handcheck(wb, P, R, F):
    """Live-formula arithmetic for the bus-event term, plant as it stands. Change the cells to see the effect."""
    from openpyxl.styles import Font
    ws = wb.create_sheet('Hand check', 1); ws.column_dimensions['A'].width = 62
    for c in 'BCD': ws.column_dimensions[c].width = 18
    ws['A1'] = 'Hand check: bus events, plant as it stands, live formulas. Compare the last two rows.'; ws['A1'].font = Font(name='Calibri', bold=True)
    first = float(np.mean(np.minimum(R['uv_bus'], P['timer_existing_min'] + P['valve_travel_min']) - R['restart']))
    sh = P['share']; w = 2 * np.pi * (np.arange(365) + 1) / 365.25; m = MONTH_OF_DAY; T = F['temp'][0] + F['temp'][1] * np.cos(w) + F['temp'][2] * np.sin(w)
    f = P['ct_val'][list(P['ct_T']).index(15)] / np.interp(T, P['ct_T'], P['ct_val']) if P['cl_temp_correction'] else np.ones(365)
    surv = 10 ** -np.minimum(P['cap_any'], P['cl_virus_lrv15_existing'] * f)
    nv = np.exp(F['noro'][:, [0]] + F['noro'][:, [1]] * 0 + F['noro'][:, [2]] * np.cos(w) + F['noro'][:, [3]] * np.sin(w) + np.exp(F['noro'][:, [1]]) ** 2 / 2).mean(0)
    seas = lambda q: np.exp(q[:, [0]] + q[:, [2]] * np.cos(w) + q[:, [3]] * np.sin(w)).mean(0)
    rows = [('', 'Cryptosporidium', 'Giardia', 'Norovirus'),
            ('Bus events per year', *[len(R['bus']) / R['years']] * 3),
            ('Chance a UF seal fails at restart', len(R['shock']) / len(R['bus']), len(R['shock']) / len(R['bus']), 1.0),
            ('Minutes delivered with ozone and UV both out', *[first] * 3),
            ('Delivered minutes per day', *[1440 * R['avail']] * 3),
            ('Water, L per day', *[P['intake_L_per_day']] * 3),
            ('Source concentration x purified share, year average, per L', float((seas(F['crypto']) * sh[m]).mean()), float((seas(F['giardia']) * sh[m]).mean()), float((nv * sh[m] * surv).sum() / surv.sum())),
            ('Fraction surviving (failed UF, or chlorine only)', float(np.mean(10 ** -R['shock'])), float(np.mean(10 ** -R['shock'])), float(surv.mean())),
            ('Infection risk per organism at low dose', P['r_crypto'], P['r_giardia'], noro_slope(P))]
    for i, r in enumerate(rows, 3):
        for j, v in enumerate(r, 1):
            x = ws.cell(i, j, v)
            if j > 1 and i > 3: x.font = Font(name='Calibri', color='0000FF'); x.number_format = '0.0E+00' if isinstance(v, float) and v < .01 else '0.00'
    ws.cell(12, 1, 'Hand calculation: annual risk').font = Font(name='Calibri', bold=True); ws.cell(13, 1, 'Model: mean annual risk, all causes').font = Font(name='Calibri', bold=True)
    for j, c in enumerate('BCD'):
        x = ws[f'{c}12']; x.value = f'=1-EXP(-{c}4*{c}5*{c}6/{c}7*{c}8*{c}9*{c}10*{c}11)'; x.number_format = '0.0E+00'
        y = ws[f'{c}13']; col = 'GJM'[j]; y.value = f"=Summary!{col}4"; y.number_format = '0.0E+00'
    ws['A15'] = 'The norovirus concentration row is weighted by chlorine survival, because both peak in winter.'
    ws['A16'] = 'The model is somewhat higher because it also carries input uncertainty and the smaller causes.'


if __name__ == '__main__': main()
