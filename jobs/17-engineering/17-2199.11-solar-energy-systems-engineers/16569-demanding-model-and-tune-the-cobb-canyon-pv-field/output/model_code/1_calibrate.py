"""Step 1. Fit the model to the 2025 inverter records and write fitted_parameters.json.
usage: python 1_calibrate.py <inputs folder>"""
import sys
from scipy.optimize import least_squares
from cobb_pv import *

IN = sys.argv[1] if len(sys.argv) > 1 else '../../inputs'
P0 = dict(dc_factor=.93, inverter_factor=[1.] * 6, edge_m=.02, cell_m=.15875, iam_ar=.16, diffuse_tr=.95,
          cell_minus_back=3., low_light=.02, dust_per_day=.001, start_days=14.,
          cloud_low={'15': .4, '60': .4}, cloud_top={'15': .93, '60': .93},
          rain_clean_in=.2, axis_tilt_deg=.3, u0=25., u1=6.84)

# --- 2025 events, from the O&M log ---
WASH = ['2025-07-22']
STRING_LOST = pd.Timestamp('2025-06-17 10:15')          # INV-4, 14 of 15 strings from here on (historian)
OUT = [(1, '2025-03-09 13:00', '2025-03-14 11:30')]      # INV-2 contactor, interval starts


def events_2025(w):
    """strings in service [n,6] and availability mask [n,6] (False = inverter off)."""
    s = np.ones((len(w.ghi), 6)); on = np.ones((len(w.ghi), 6), bool)
    s[w.local >= STRING_LOST, 3] = 14 / 15
    for j, a, b in OUT:
        on[(w.local >= a) & (w.local < b), j] = False
    return s, on


def clean_2025(w, rain, p):
    days = pd.date_range('2025-01-01', '2025-12-31')
    r = rain.reindex(days).values
    c = pd.Series(cleanliness(days, r, p, WASH, p['start_days']), days)
    return c.reindex(w.day).values[:, None]


def hourly(w):
    """2025 weather averaged to clock hours, the same form as the typical-year file."""
    g = pd.DataFrame(dict(u=w.start.floor('h'), ghi=w.ghi, dhi=w.dhi, t=w.tamb, ws=w.ws)).groupby('u')
    loc = pd.DatetimeIndex(g.ghi.sum().index).tz_localize('UTC').tz_convert('America/Los_Angeles').tz_localize(None)
    return Weather(g.ghi.sum().index, loc, 60, g.ghi.sum() / 4, g.dhi.sum() / 4, g.t.mean(), g.ws.mean())


def load_rain(path):
    return pd.read_csv(path, comment='#', parse_dates=['date']).set_index('date').rain_in


def main():
    h, w = load_historian(f'{IN}/pv_historian_2025_15min.csv')
    xz = load_survey(f'{IN}/asbuilt_survey_tracker_rows_2020-10.csv')
    rain = load_rain(f'{IN}/rain_gauge_CCTP_daily_2016-2025.csv')
    iv = h.filter(like='INV').values
    s, on = events_2025(w)
    use = on & ~np.isnan(iv) & (w.zen < 86)[:, None]
    steady = (w.kc > .975) | (w.kc < .05)
    p = dict(P0)
    # module temperature: back-of-module sensor against full in-plane light and wind
    L = light_by_inverter(w, p, xz=xz); g = L['poa'][:, 0]; ok = g > 300
    y = g[ok] / (w.tmod - w.tamb)[ok]
    cf = np.linalg.lstsq(np.c_[np.ones(ok.sum()), w.ws[ok]], y, rcond=None)[0]
    p['u0'], p['u1'] = float(cf[0]), float(cf[1])
    names = ['dc_factor', 'edge_m', 'cell_m', 'iam_ar', 'diffuse_tr', 'cell_minus_back',
             'dust_per_day', 'start_days']

    def put(v):
        q = dict(p); q.update({n: float(a) for n, a in zip(names, v)})
        q['inverter_factor'] = [1.] + [float(a) for a in v[len(names):]]
        return q

    def res(v):
        q = put(v); L = light_by_inverter(w, q, xz=xz)
        m = power(w, q, L, clean_2025(w, rain, q), s, use_tmod=True)
        return (m - iv)[use & steady[:, None]] / .6

    v0 = [p[n] for n in names] + [1.] * 5
    r = least_squares(res, v0, loss='soft_l1', diff_step=1e-2, max_nfev=12,
                      x_scale=[.1, .02, .02, .05, .1, 3, 3e-4, 5] + [.01] * 5)
    p = put(r.x)
    se = np.sqrt(np.diag(np.linalg.inv(r.jac.T @ r.jac)))
    print('cost', r.cost, 'rmse of steady intervals, kW', np.sqrt((res(r.x) ** 2).mean()) * .6)
    for n, a, b in zip(names + [f'INV{i}' for i in range(2, 7)], r.x, se):
        print(f'{n:16s}{a:10.5f}  +/- {b:.5f}')
    # clouds inside an interval: 15-minute data, then the same year averaged to hours (as the typical file is)
    L = light_by_inverter(w, p, xz=xz); c = clean_2025(w, rain, p)
    vari = use & ~steady[:, None]
    best = None
    for lo in np.arange(0., .81, .1):
        for top in (.8, .85, .9, .95, .975):
            p['cloud_low']['15'], p['cloud_top']['15'] = float(lo), top
            e = (power(w, p, L, c, s, use_tmod=True) - iv)[vari]
            k = (np.sqrt((e ** 2).mean()), lo, top, e.mean())
            best = min(best, k) if best else k
    print('15-min cloud fit: rmse %.2f kW, low %.2f, top %.3f, bias %.2f kW' % best)
    p['cloud_low']['15'], p['cloud_top']['15'] = float(round(best[1], 2)), float(best[2])
    # same test for hourly weather: average 2025 to hours and match the 15-minute result
    target = power(w, p, L, c).sum() / 4
    wh = hourly(w); Lh = light_by_inverter(wh, p, xz=xz); ch = clean_2025(wh, rain, p); best = None
    for lo in np.arange(0., .81, .1):
        for top in (.8, .85, .9, .95, .975):
            p['cloud_low']['60'], p['cloud_top']['60'] = float(lo), top
            d = power(wh, p, Lh, ch).sum() / target - 1
            best = min(best, (abs(d), lo, top, d)) if best else (abs(d), lo, top, d)
    p['cloud_low']['60'], p['cloud_top']['60'] = float(round(best[1], 2)), best[2]
    print('hourly cloud fit: low %.1f, top %.3f, year total against 15-min run %+.3f%%' % (best[1], best[2], 100 * best[3]))
    with open(os.path.join(HERE, 'fitted_parameters.json'), 'w') as f:
        json.dump(p, f, indent=1)


if __name__ == '__main__':
    main()
