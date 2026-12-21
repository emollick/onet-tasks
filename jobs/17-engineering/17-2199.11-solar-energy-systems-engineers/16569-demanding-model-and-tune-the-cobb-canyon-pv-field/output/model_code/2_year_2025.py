"""Step 2. 2025: modeled against measured, and where the energy went. Writes results_2025.pkl.
usage: python 2_year_2025.py <inputs folder>"""
import sys, importlib, pickle
from cobb_pv import *
cal = importlib.import_module('1_calibrate')
IN = sys.argv[1] if len(sys.argv) > 1 else '../../inputs'
TRAFO = .985                                             # inverter terminals to NGOM meter (meter / logged, every month)


def main():
    p = load_params()
    h, w = load_historian(f'{IN}/pv_historian_2025_15min.csv')
    xz = load_survey(f'{IN}/asbuilt_survey_tracker_rows_2020-10.csv')
    rain = cal.load_rain(f'{IN}/rain_gauge_CCTP_daily_2016-2025.csv')
    met = pd.read_excel(f'{IN}/finance_PV_meter_and_values.xlsx', nrows=12).iloc[:, 1:4]
    iv = h.filter(like='INV').values
    s, on = cal.events_2025(w)
    c = cal.clean_2025(w, rain, p)
    L = light_by_inverter(w, p, xz=xz)
    m = power(w, p, L, c, s, use_tmod=True) * on
    seen = ~np.isnan(iv)
    mo = w.local.month.values
    mm = np.array([(np.where(seen, m, 0)[mo == k]).sum(0) for k in range(1, 13)]) / 4000
    me = np.array([(np.where(seen, iv, 0)[mo == k]).sum(0) for k in range(1, 13)]) / 4000
    mall = np.array([m[mo == k].sum() for k in range(1, 13)]) / 4000 * TRAFO
    meter = met.sum(axis=1).values / 1000
    e = (m - iv)[seen]
    print('year, modeled/measured by inverter:', (mm.sum(0) / me.sum(0) - 1).round(5))
    print('worst inverter-month: %.2f%%' % (100 * np.abs(mm / me - 1).max()))
    print('meter', meter.sum(), 'model', mall.sum(), 'worst month %.2f%%' % (100 * np.abs(mall / meter - 1).max()))
    print('15-min rmse %.2f kW, mean abs %.2f kW' % (np.sqrt((e ** 2).mean()), np.abs(e).mean()))
    # pieces for one clear day, and the sensor against the mast (soiling evidence)
    sens = pd.Series(np.where((w.zen < 75) & (h.POA > 100), h.POA / L['poa'][:, 0], np.nan)).groupby(w.day).median()
    unclip = (m.max(1) < 114) & (w.zen < 80) & ((w.kc > .975) | (w.kc < .05))
    c1 = np.ones_like(c)
    mclean = power(w, p, L, c1, s, use_tmod=True) * on
    ok = seen.all(1) & on.all(1) & unclip
    arr = (pd.Series(np.where(ok, iv.sum(1), np.nan)).groupby(w.day).sum(min_count=4) /
           pd.Series(np.where(ok, mclean.sum(1), np.nan)).groupby(w.day).sum(min_count=4))

    # ---- loss walk from the 2019 figure. One change at a time, each on top of the one before.
    typ, wt = load_typical(f'{IN}/typical_year_weather_hourly.csv')
    des = as_designed()
    p19 = dict(p); p19['inverter_factor'] = [1.] * 6
    k19 = .985 * .99                                     # 2019 light-induced loss and mismatch; wiring is in the model
    kw = dict(dc_factor=k19, cap_kw=125.)
    tot = lambda a: float(a.sum()) * TRAFO / 1000
    walk = [('2019 report', 2016.0)]
    a = tot(power(wt, p19, light_by_inverter(wt, p19, xz=des), .98, **kw)); walk.append(('', a))
    q = lambda **k: tot(k.pop('mask', 1) * power(w, k.pop('p', p19), k.pop('L'), k.pop('clean', .98), k.pop('strings', 1.), **k)) / 4
    hot = dict(p19, u0=29., u1=0., cell_minus_back=0.)    # the 2019 thermal model: 29 W/m2K, no wind
    a29 = tot(power(wt, hot, light_by_inverter(wt, hot, xz=des), .98, **kw))
    walk.insert(1, ('Method: this model on all the 2019 assumptions', a29))
    walk[2] = ('Panels run cooler than the 2019 report assumed', a)
    walk.append(('Sunnier year than typical (2025 weather)', q(L=light_by_inverter(w, p19, xz=des), **kw)))
    lev = (np.arange(30) * np.mean(np.diff(xz[0])), np.zeros(30))
    walk.append(('Rows built closer than designed (5.20 m, not 5.70 m)', q(L=light_by_inverter(w, p19, xz=lev), **kw)))
    walk.append(('Field steps down to the west, trackers assume it is level', q(L=light_by_inverter(w, p19, xz=xz), **kw)))
    walk.append(('Module aging beyond the 2019 allowance', q(p=p, L=L, cap_kw=125.)))
    walk.append(('Dust beyond the 2019 allowance of 2%', q(p=p, L=L, clean=c, cap_kw=125.)))
    walk.append(('Inverter limit 118.75 kW (utility power-factor rule)', q(p=p, L=L, clean=c)))
    walk.append(('INV-2 outage, March 9 to 14', q(p=p, L=L, clean=c, mask=on)))
    walk.append(('INV-4 string out since June 17', q(p=p, L=L, clean=c, strings=s, mask=on)))
    walk.append(('Not explained (model less meter), incl. temperature sensor', float(meter.sum())))
    for (n0, v0), (n1, v1) in zip(walk[:-1], walk[1:]):
        print(f'{n1:62s}{v1:9.1f}{v1 - v0:+8.1f}')
    z = lambda a: (a.sum(0).reshape(3, 2).sum(1) * TRAFO / 4000)
    zd = z(power(w, p19, light_by_inverter(w, p19, xz=xz), .98, **kw)) - z(power(w, p19, light_by_inverter(w, p19, xz=des), .98, **kw))
    fix = {k: dict(TODAY[k], gcr=g, slope=sl) for k, g, sl in (('A', .395, 0.), ('B', .39, -3.5), ('C', .39, -6.5))}
    zr = z(power(w, p19, light_by_inverter(w, p19, fix, xz=xz), .98, **kw)) - z(power(w, p19, light_by_inverter(w, p19, xz=xz), .98, **kw))
    print('layout step by zone', zd.round(1), 'of which the new settings would have recovered', zr.round(1))
    # energy lost to shade by zone, as run
    full = power(w, p, light_by_inverter(w, p, xz=xz, shade=False), c, s, use_tmod=True) * on
    print('shade loss by inverter, MWh at meter', ((full - m).sum(0) * TRAFO / 4000).round(1), 'dust cost', (mclean - m).sum() * TRAFO / 4000,
          'mean cleanliness', c[:, 0] @ w.ghi / w.ghi.sum())
    o = pd.DataFrame(np.c_[iv, m].round(1), columns=[f'INV{i}_measured_kW' for i in range(1, 7)] + [f'INV{i}_modeled_kW' for i in range(1, 7)])
    o.insert(0, 'interval_end_local', h.TIME); o.to_csv(os.path.join(HERE, 'modeled_vs_measured_2025_15min.csv'), index=False)
    pickle.dump(dict(mm=mm, me=me, mall=mall, meter=meter, walk=walk, rmse=float(np.sqrt((e ** 2).mean())), layout_zone=zd, recover_zone=zr, mae=float(np.abs(e).mean()),
                     sens=sens, arr=arr, rain=rain['2025'], model=m, meas=iv, local=w.local, ghi=w.ghi, kc=w.kc,
                     clean=pd.Series(c[:, 0]).groupby(w.day).first(), shade=(full - m).sum(0) * TRAFO / 4000,
                     unity=tot(power(w, p, L, c, s, use_tmod=True, cap_kw=125.) * on - m) / 4),
                open(os.path.join(HERE, 'results_2025.pkl'), 'wb'))


if __name__ == '__main__':
    main()
