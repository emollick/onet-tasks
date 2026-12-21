"""Step 3. Typical year: tracker settings, washes, price-list items, all combinations. Writes results_typical.pkl.
usage: python 3_typical_year.py <inputs folder>       (about 2 minutes)
Edit the block below for a new year: prices, budget, access dates, holidays."""
import sys, importlib, pickle
from itertools import combinations, product
from cobb_pv import *
cal = importlib.import_module('1_calibrate')
IN = sys.argv[1] if len(sys.argv) > 1 else '../../inputs'
TRAFO = .985
PRICE = dict(T1=2600, W1=1900, E1=1450); BUDGET = 8800
FIRST_WASH = '2026-03-30'                                # 4 weeks after a March 2 order
CLOSED = [('2026-03-23', '2026-03-27'), ('2026-07-13', '2026-08-14'), ('2026-10-19', '2026-10-21')]
HOLIDAYS = ['2026-05-25', '2026-06-19', '2026-07-03', '2026-09-07', '2026-10-12', '2026-11-11', '2026-11-26', '2026-11-27', '2026-12-25']
BOOK = {1: ['2026-08-18'], 2: ['2026-07-07', '2026-09-09']}   # dates to book, set after reading the search. {} = use the search result
PICK = {'A': (.395, 0.), 'B': (.390, -3.5), 'C': (.390, -6.5)}   # chosen from the sweeps below; A has no license
FREE = {'B': (.315, 0.), 'C': (.255, 0.)}                # best settings for B and C if they stay without a license
AGE = np.arange(0, 366, 15.)                             # dry days since last clean, for the lookup table


def S(a=(.352, 0.), b=(.352, 0.), c=(.352, 0.), bt=True, mx=52.):
    return {z: dict(gcr=v[0], slope=v[1], max_angle=mx, backtrack=bt) for z, v in zip('ABC', (a, b, c))}


def main():
    p = load_params(); xz = load_survey(f'{IN}/asbuilt_survey_tracker_rows_2020-10.csv')
    rain = cal.load_rain(f'{IN}/rain_gauge_CCTP_daily_2016-2025.csv')
    typ, w = load_typical(f'{IN}/typical_year_weather_hourly.csv')
    pr, period = price(w.local); doy = w.local.dayofyear.values - 1
    r = rain[~((rain.index.month == 2) & (rain.index.day == 29))].values
    ny = len(r) // 365; R = r.reshape(ny, 365)
    out_, full = np.ones((1, 6)), np.ones((1, 6)); out_[0, 3] = 14 / 15       # today / repaired

    def ages(washes=(), thr=None, cap=1e9):
        """dry days since last clean, [year, day]. First year is started from its own December."""
        thr = p['rain_clean_in'] if thr is None else thr
        A = np.zeros((ny, 365))
        for y in range(ny):
            x = 0.
            for i, v in enumerate(np.r_[R[y - 1] if y else R[0], R[y]]):
                x = 0. if (v >= thr or (i % 365) in washes) else x + 1
                if i >= 365:
                    A[y, i - 365] = min(x, cap)
        return A

    def table(setting, strings, cap_kw=118.75, per_inv=False, rate=None):
        """energy (MWh) and value ($) at the meter for each day and each dust age"""
        L = light_by_inverter(w, p, setting, xz=xz); E = np.zeros((365, len(AGE), 6)); V = E.copy()
        for i, x in enumerate(AGE):
            m = power(w, p, L, 1 - (rate or p['dust_per_day']) * x, strings, cap_kw=cap_kw) * TRAFO
            for j in range(6):
                E[:, i, j] = np.bincount(doy, m[:, j], 365) / 1000; V[:, i, j] = np.bincount(doy, m[:, j] * pr, 365)
        return E, V

    def look(T, A):
        """year totals for each rain year [ny] (inverters kept if present)"""
        d = np.arange(365)[None]; k = np.clip(A / 15, 0, len(AGE) - 1.001); j = k.astype(int); f = k - j
        f = f[..., None] if T.ndim == 3 else f
        return (T[d, j] * (1 - f) + T[d, j + 1] * f).sum(axis=1)

    both = lambda T, A: tuple(look(t.sum(2), A).mean() for t in T)
    res = {}
    A0 = ages()
    mean_clean = 1 - p['dust_per_day'] * A0.mean(0)[doy][:, None]

    # ---- A. starting point
    T0 = table(S(), out_); base = both(T0, A0); res['base'] = base
    res['base_years'] = look(T0[0].sum(2), A0)
    print('starting point: %.1f MWh, $%.0f' % base)

    # ---- B. settings sweeps, one zone at a time, no-wash dust
    def zone_value(setting, strings=out_):
        m = power(w, p, light_by_inverter(w, p, setting, xz=xz), mean_clean, strings) * TRAFO
        z = lambda a: a.reshape(-1, 2).sum(1)
        return z(m.sum(0)) / 1000, z((m * pr[:, None]).sum(0))
    b0 = zone_value(S()); sweep = []
    for g in np.round(np.r_[.20:.3501:.005, .352, .355:.4301:.005, .44:.601:.02], 3):
        v = zone_value(S((g, 0), (g, 0), (g, 0)))
        sweep.append(('no license', g, 0., *(v[0] - b0[0]), *(v[1] - b0[1])))
    for off in (-.4, -.2, -.1, 0, .1, .2, .4):
        for g in (.375, .38, .385, .39, .395, .40):
            v = zone_value(S((g, round(-.5 + off, 1)), (g, round(-3.5 + off, 1)), (g, round(-6.5 + off, 1))))
            sweep.append(('license', g, off, *(v[0] - b0[0]), *(v[1] - b0[1])))
    res['sweep'] = pd.DataFrame(sweep, columns=['option', 'gcr', 'offset', 'A_MWh', 'B_MWh', 'C_MWh', 'A_$', 'B_$', 'C_$'])
    
    for mx in (45, 48, 50, 52):
        v = zone_value(S(*PICK.values(), mx=mx)); print('limit', mx, (v[1] - b0[1]).round(0))
        res[f'limit{mx}'] = v[1] - b0[1]
    v = zone_value(S(bt=False)); res['no_backtrack'] = (v[0] - b0[0], v[1] - b0[1]); print('backtracking off', res['no_backtrack'])

    # ---- C. wash dates
    D = pd.date_range('2026-01-01', '2026-12-31')
    shut = set(pd.DatetimeIndex(HOLIDAYS))
    for a, b in CLOSED:
        shut |= set(pd.date_range(a, b))
    ok = [i for i, d in enumerate(D) if d.weekday() < 5 and d not in shut and d >= pd.Timestamp(FIRST_WASH)]
    Tp = table(S(*PICK.values()), full); Vp = Tp[1].sum(2); Ep = Tp[0].sum(2)
    v0, e0 = look(Vp, A0).mean(), look(Ep, A0).mean(); res['plan_nowash'] = (e0, v0)
    one = pd.DataFrame([(D[i], look(Ep, ages((i,))).mean() - e0, look(Vp, ages((i,))).mean() - v0) for i in ok], columns=['date', 'MWh', '$']).set_index('date')
    two = [(look(Vp, ages(c)).mean() - v0, c) for c in combinations([i for i in ok if 160 <= i <= 280], 2) if 40 <= c[1] - c[0] <= 95]
    two.sort(reverse=True)
    late = [i for i in ok if 130 <= i <= 300]
    three = [(look(Vp, ages(c)).mean() - v0, c) for c in combinations(late[::4], 3)]; three.sort(reverse=True)
    res['one'] = one; res['two'] = [(v, [D[i] for i in c]) for v, c in two[:200]]; res['three'] = [(v, [D[i] for i in c]) for v, c in three[:20]]
    print(one.sort_values('$', ascending=False).head(8)); print(res['two'][:4]); print(res['three'][:2])
    any_day = max((look(Vp, ages((i,))).mean() - v0, D[i]) for i in range(120, 320)); res['any_day'] = any_day; print('best day if there were no closures', any_day)

    # ---- D. every combination
    W = {0: (), 1: (one['$'].idxmax(),), 2: tuple(res['two'][0][1]), 3: tuple(res['three'][0][1])}
    for k, d in BOOK.items():
        W[k] = tuple(pd.DatetimeIndex(d))
    res['W'] = W
    Aw = {k: ages([d.dayofyear - 1 for d in v]) for k, v in W.items()}
    setA = {'as today': (.352, 0.), 'retune, no license': PICK['A'], 'terrain license': (.390, -.5)}
    setB = {'as today': (.352, 0.), 'retune, no license': FREE['B'], 'terrain license': PICK['B']}; setC = {'as today': (.352, 0.), 'retune, no license': FREE['C'], 'terrain license': PICK['C']}
    rows = []
    for (na, a), (nb, b), (nc, c) in product(setA.items(), setB.items(), setC.items()):
        for fix in (0, 1):
            T = table(S(a, b, c), full if fix else out_)
            for nw in range(4):
                e, v = both(T, Aw[nw]); lic = sum(n == 'terrain license' for n in (na, nb, nc))
                cost = lic * PRICE['T1'] + fix * PRICE['E1'] + nw * PRICE['W1']
                rows.append((na, nb, nc, 'yes' if fix else 'no', nw, e, v, cost, v - base[1] - cost, cost <= BUDGET))
    C = pd.DataFrame(rows, columns=['Zone A', 'Zone B', 'Zone C', 'INV-4 string repaired', 'Washes', 'MWh', 'value', 'cost', 'net', 'fits'])
    res['combos'] = C.sort_values('net', ascending=False).reset_index(drop=True)
    print(res['combos'].head(12).to_string())

    # ---- E. the plan, its parts, the suggestions
    plan = dict(setting=S(*PICK.values()), washes=W[1]); res['plan'] = plan
    ep, vp = both(Tp, Aw[1]); res['plan_total'] = (ep, vp); print('PLAN %.1f MWh $%.0f' % (ep, vp))
    # monthly / period split for the plan, mean of the rain years
    L = light_by_inverter(w, p, plan['setting'], xz=xz); M = 0; M0 = 0
    L0 = light_by_inverter(w, p, S(), xz=xz)
    for y in range(ny):
        M = M + power(w, p, L, 1 - p['dust_per_day'] * Aw[1][y][doy][:, None], full) * TRAFO / ny
        M0 = M0 + power(w, p, L0, 1 - p['dust_per_day'] * A0[y][doy][:, None], out_) * TRAFO / ny
    f = pd.DataFrame(dict(month=w.local.month, period=period, kwh=M.sum(1), usd=M.sum(1) * pr, kwh0=M0.sum(1), usd0=M0.sum(1) * pr))
    res['monthly'] = f.pivot_table(index='month', columns='period', values=['kwh', 'usd', 'kwh0', 'usd0'], aggfunc='sum').fillna(0)
    print('check', f.kwh.sum() / 1000, f.usd.sum())
    res['plan_years'] = look(Ep, Aw[1]); res['plan_years_usd'] = look(Vp, Aw[1])
    one_at = {}
    def add(name, T, A, cost):
        e, v = both(T, A); one_at[name] = (e - base[0], v - base[1], cost)
    add('Zone A: gcr 0.395, no license (free)', table(S(a=PICK['A']), out_), A0, 0)
    add('Zone A: terrain license', table(S(a=setA['terrain license']), out_), A0, 2600)
    add('Zone B: terrain license', table(S(b=PICK['B']), out_), A0, 2600)
    add('Zone C: terrain license', table(S(c=PICK['C']), out_), A0, 2600)
    add('INV-4 string repair', table(S(), full), A0, 1450)
    add('One wash', T0, Aw[1], 1900); add('Two washes', T0, Aw[2], 3800); add('Three washes', T0, Aw[3], 5700)
    add('Palomar 1: backtracking off, all zones', table(S(bt=False), out_), A0, 0)
    add('Palomar 2: unity power factor', table(S(), out_, 125.), A0, 0)
    add('Zone B: gcr 0.315, no license (free)', table(S(b=FREE['B']), out_), A0, 0)
    add('Zone C: gcr 0.255, no license (free)', table(S(c=FREE['C']), out_), A0, 0)
    res['one_at'] = one_at
    res['poa_bt'] = tuple(float(light_by_inverter(w, p, S(bt=q), xz=xz)['poa'][:, 0].sum() / 1000) for q in (True, False)); print('POA on/off', res['poa_bt'])
    Tn = table(S(bt=False), full); Tu = table(S(*PICK.values()), full, 125.)
    res['unity_on_plan'] = tuple(np.subtract(both(Tu, Aw[1]), (ep, vp)))
    for k, v in one_at.items(): print(f'{k:45s}{v[0]:8.1f}{v[1]:9.0f}{v[2]:7d}{v[1] - v[2]:9.0f}')
    # step-by-step build-up of the plan
    steps = [('Starting point: field as it stands, no washes', T0, A0, 0)]
    steps.append(('Free settings change in all three zones', table(S(PICK['A'], FREE['B'], FREE['C']), out_), A0, 0))
    steps.append(('Terrain license, Zone C', table(S(PICK['A'], FREE['B'], PICK['C']), out_), A0, 2600))
    steps.append(('Terrain license, Zone B', table(S(*PICK.values()), out_), A0, 2600))
    steps.append(('INV-4 string find and repair', Tp, A0, 1450))
    steps.append(('One wash, ' + W[1][0].strftime('%B %-d'), Tp, Aw[1], 1900))
    res['build'] = [(n, *both(T, A), c) for n, T, A, c in steps]
    for a in res['build']: print('%-50s%9.1f%10.0f%7d' % a)
    # drop one item from the plan
    drop = {}
    g = lambda T, A: tuple(np.subtract((ep, vp), both(T, A)))
    P = PICK
    drop['Zone A retune'] = g(table(S((.352, 0), P['B'], P['C']), full), Aw[1])
    drop['Zone B terrain license'] = g(table(S(P['A'], FREE['B'], P['C']), full), Aw[1])
    drop['Zone C terrain license'] = g(table(S(P['A'], P['B'], FREE['C']), full), Aw[1])
    drop['INV-4 string repair'] = g(table(S(*P.values()), out_), Aw[1])
    drop['One wash'] = g(Tp, A0)
    res['drop'] = drop; print(drop)
    res['second_wash'] = tuple(np.subtract(both(Tp, Aw[2]), (ep, vp))); print('second wash', res['second_wash'])
    Ta = table(S((.390, -.5), P['B'], P['C']), full); res['A_license_on_plan'] = tuple(np.subtract(both(Ta, Aw[1]), (ep, vp))); print('A license over retune', res['A_license_on_plan'])
    Tc = table(S(P['A'], (.39, 0), (.39, 0)), full); res['bad_gcr'] = tuple(np.subtract(both(Tc, Aw[1]), both(table(S(P['A']), full), Aw[1]))); print('gcr .390 in B and C without license', res['bad_gcr'])
    # sensitivity of washes and plan to the dust assumptions
    sens = []
    for nm, kw in {'As modeled (0.10%/day, 0.20 in rain cleans)': {}, 'Rain of 0.15 in cleans': dict(thr=.15), 'Rain of 0.30 in cleans': dict(thr=.30),
                   'Dust stops building after 120 dry days': dict(cap=120)}.items():
        q = [look(Vp, ages([d.dayofyear - 1 for d in W[k]], **kw)).mean() for k in range(4)]; q0 = both(T0, ages(**kw)); e1 = look(Ep, ages([d.dayofyear - 1 for d in W[1]], **kw)).mean()
        sens.append((nm, q[1] - q[0], q[2] - q[1], q[3] - q[2], q0[0], e1, q[1]))
    for nm, f_ in (('Dust rate 25% lower', .75), ('Dust rate 25% higher', 1.25)):
        T = table(S(*P.values()), full, rate=p['dust_per_day'] * f_); q = [look(T[1].sum(2), Aw[k]).mean() for k in range(4)]
        q0 = both(table(S(), out_, rate=p['dust_per_day'] * f_), A0)
        sens.append((nm, q[1] - q[0], q[2] - q[1], q[3] - q[2], q0[0], look(T[0].sum(2), Aw[1]).mean(), q[1]))
    res['sens'] = pd.DataFrame(sens, columns=['case', 'wash1', 'wash2', 'wash3', 'base_MWh', 'plan_MWh', 'plan_$']); print(res['sens'].round(0).to_string())
    # what still separates the plan from 2,016 in a typical year
    des = as_designed(); p19 = dict(p, inverter_factor=[1.] * 6); kw = dict(dc_factor=.985 * .99, cap_kw=125.)
    t_ = lambda a: float(a.sum()) * TRAFO / 1000
    Lp = light_by_inverter(w, p19, S(*PICK.values()), xz=xz)
    g0 = t_(power(w, p19, light_by_inverter(w, p19, xz=des), .98, **kw)); g1 = t_(power(w, p19, Lp, .98, **kw))
    g2 = t_(power(w, p, Lp, .98, cap_kw=125.)); g3 = both(table(S(*PICK.values()), full, 125.), Aw[1])[0]
    res['gap'] = [('2019 report', 2016.), ('Panels run cooler than assumed, model method', g0), ('Closer rows (with the new tracker settings)', g1),
                  ('Aging beyond the 2019 allowance', g2), ('Dust beyond 2%, with one wash', g3), ('Inverter limit 118.75 kW', ep)]
    for a, b in zip(res['gap'][:-1], res['gap'][1:]): print('%-45s%9.1f%+8.1f' % (b[0], b[1], b[1] - a[1]))
    res['wash_year_gain'] = look(Vp, Aw[1]) - look(Vp, A0)
    pickle.dump(res, open(os.path.join(HERE, 'results_typical.pkl'), 'wb'))


if __name__ == '__main__':
    main()
