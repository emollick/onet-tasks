#!/usr/bin/env python3
"""
Electricity price -> winter kWh -> wood -> PM2.5.  Statistics behind wood_smoke_workbook.xlsx.

Run:   python wood_smoke_analysis.py <inputs folder> <folder for results>
Needs: pandas, numpy, openpyxl, statsmodels.  Reads the files as received; changes none of them.
Writes results.json (every number the workbook takes from the statistics) and prints a log.

Sections
  1  Tariffs, and a check that they rebuild every bill
  2  Panel cleaning
  3  Response of winter kWh to price (main model, robustness)
  4  Heating survey: units, panel change, cross-check on the kWh result
  5  Medford PM2.5: monitor change, fire days, weather
  6  Wood stock used to tie the emission factors to the county inventory
  7  The chain from price to PM2.5, with the range (the workbook repeats this with live formulas)
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
import statsmodels.formula.api as smf

IN, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
R = {}                                   # everything that goes to results.json
FIRST, LAST = [2017, 2018, 2019], [2024, 2025, 2026]   # winter named by its January year
BASE_CPI = 346.9                         # Feb 2026, so real prices are 2025-26 cents
xl = lambda f, **k: pd.read_excel(IN / f, keep_default_na=False, na_values=[''], **k)
winter = lambda d: d.dt.year + (d.dt.month >= 11).astype(int)

# ---------------------------------------------------------------- 1 tariffs
# residential_tariff_history.pdf. (effective, basic $, first block c, over-1,000 c)
V = [('2016-01-01',9.50,8.35,11.05),('2018-01-01',9.50,8.62,11.38),('2020-01-01',9.50,8.96,11.79),
     ('2021-01-01',10.0,9.08,11.92),('2022-01-01',10.0,9.64,12.55),('2023-01-01',11.0,10.87,13.94),
     ('2024-01-01',11.0,12.31,15.42),('2025-01-01',12.0,13.72,16.71),('2026-01-01',12.0,14.18,17.06)]
W = [('2016-01-01',14.0,7.72,7.72),('2018-01-01',14.0,7.95,7.95),('2020-01-01',14.0,8.31,9.02),
     ('2021-01-01',13.0,8.78,10.14),('2022-01-01',13.0,9.55,11.86),('2023-01-01',12.0,10.74,13.52),
     ('2024-01-01',11.0,12.31,15.42),('2025-01-01',12.0,13.72,16.71),('2026-01-01',12.0,14.18,17.06)]
S95 = [('2016-07-01',0),('2017-07-01',.12),('2019-01-01',-.08),('2020-07-01',.10),('2022-01-01',.35),
       ('2023-01-01',.72),('2024-01-01',.95),('2025-01-01',.60),('2026-01-01',.42)]
S98 = [('2015-10-01',-.78),('2017-10-01',-.71),('2019-10-01',-.64),('2021-10-01',-.60),('2023-10-01',-.66),('2025-10-01',-.58)]
idx = pd.date_range('2016-10-01', '2026-04-30')
def step(t, k):
    s = pd.Series({pd.Timestamp(r[0]): r[k] for r in t})
    return s.reindex(s.index.union(idx)).ffill().reindex(idx)
cpi = pd.read_csv(IN / 'price_series_monthly.csv')
cpi = cpi.set_index(pd.to_datetime(cpi.month + '-01')).drop(columns='month').reindex(idx, method='ffill')
wx = pd.read_csv(IN / 'weather_daily_nov-mar.csv', parse_dates=['date']).set_index('date')
daily = {}
for s, t, tcol in (('4V', V, 'tavg_f_medford'), ('4W', W, 'tavg_f_cave_junction')):
    cr = step(S98, 1)
    if s == '4W': cr[:'2021-12-31'] = 0            # West not eligible before 1/1/2022
    pca = step(S95, 1)
    d = pd.DataFrame({'basic': step(t, 1) * 1.03, 'p1': (step(t, 2) + pca + cr) * 1.03, 'p2': (step(t, 3) + pca) * 1.03})
    d['cpi'] = cpi.iloc[:, 0]
    d['hdd'] = (65 - wx[tcol]).clip(lower=0).reindex(idx)
    daily[s] = d

b = pd.read_csv(IN / 'lr_panel_winter_bills_2016-2026.csv', parse_dates=['read_date'])
b['start'] = b.read_date - pd.to_timedelta(b.days, unit='D')
parts = []
for s, g in b.groupby('sched'):
    d = daily[s].copy(); d['n'] = d.hdd.notna() * 1.0; d['hdd'] = d.hdd.fillna(0)
    c = d.cumsum().shift(1)                        # days of service = start ... day before read
    m = pd.DataFrame(c.reindex(g.read_date).values - c.reindex(g.start).values, index=g.index, columns=d.columns)
    h = m.hdd / m.n
    m = m.div(g.days, axis=0); m['hdd'] = h
    parts.append(g.join(m.drop(columns='n')))
b = pd.concat(parts).sort_index()
b['w'] = winter(b.read_date); b['mo'] = b.read_date.dt.month
blk = 1000 * b.days / 30; k = b.kwh.clip(lower=0)
calc = b.basic + (np.minimum(k, blk) * b.p1 + np.maximum(k - blk, 0) * b.p2) / 100
R['bill_check_max_abs_error_usd'] = float((calc - b.bill_amt).abs().max()); R['bills_total'] = len(b)
print('1. Bills rebuilt from tariff: largest error $%.3f on %d bills' % (R['bill_check_max_abs_error_usd'], len(b)))
b['r1'], b['r2'] = b.p1 / b.cpi * BASE_CPI, b.p2 / b.cpi * BASE_CPI

# ---------------------------------------------------------------- 2 cleaning
p = xl('lr_panel_premises.xlsx', sheet_name='Premises')
b = b.merge(p.drop(columns='sched'), on='premise_id')
reb = xl('home_energy_rebates_export.xlsx', header=3)
paid = reb[reb.status == 'Paid']
hp_date = paid[paid.measure.str.contains('Ductless heat pump|Ducted heat pump')].groupby('premise_id').install_date.min()
wz_date = paid[paid.measure == 'Weatherization'].groupby('premise_id').install_date.min()
frac = lambda when: ((b.read_date - b.premise_id.map(when)).dt.days / b.days).clip(0, 1).fillna(0)
b['hp'], b['wz'] = frac(hp_date), frac(wz_date)
b['nem'] = ((b.read_date - b.nem_date).dt.days / b.days).clip(0, 1).fillna(0)
b['H'] = b.primary_heat.map({'Electric - resistance': 'R', 'Electric - heat pump': 'P', 'Natural gas': 'G', 'Wood/pellet': 'W'})
b['wd'] = (b.wood_device != 'None').astype(int); b['west'] = (b.sched == '4W').astype(int)
b['kd'] = b.kwh / b.days
b = b.sort_values(['premise_id', 'read_date'])
b['bad_read'] = (b.read_type == 'E') | (b.groupby(['premise_id', 'w']).read_type.shift(1) == 'E')
b['fire_home'] = b.note.fillna('').str.contains('Almeda') & (b.read_date > '2020-09-08')
# Price each home faces on its last kWh, fixed by its OWN 2016-17 to 2018-19 use in the same read month.
# Using current use instead would make the price depend on the thing we are explaining.
ok = (b.nem == 0) & ~b.bad_read & ~b.fire_home & (b.kd > 1)
base = b[ok & b.w.isin(FIRST)].groupby(['premise_id', 'mo']).kd.mean().mul(30).rename('base')
b = b.join(base, on=['premise_id', 'mo'])
b['over'] = b.base > 1000
b['lp'] = np.log(np.where(b.over, b.r2, b.r1))
sh = np.minimum(b.base, 1000) / b.base
b['lavg'] = np.log(sh * b.r1 + (1 - sh) * b.r2)
b['lk'] = np.log(b.kd.clip(lower=.1)); b['lh'] = np.log(b.hdd)
b['wm'] = b.w * 100 + b.mo; b['pm'] = b.premise_id * 100 + b.mo
b['seg'] = b.wm.astype(str) + b.H + b.wd.astype(str)
ok = (b.nem == 0) & ~b.bad_read & ~b.fire_home & (b.kd > 1) & b.base.notna()
R['drops'] = {'bills': len(b), 'net metering': int((b.nem > 0).sum()), 'estimated read or the true-up after it': int(b.bad_read.sum()),
  'rebuilt after Almeda Fire': int(b.fire_home.sum()), 'joined too late for a 2016-19 baseline': int(b.base.isna().sum()),
  'heat pump installed under the rebate': int((b.hp > 0).sum())}
print('2.', R['drops'])
allc = b[ok].copy(); c = allc[allc.hp == 0].copy()
ever = set(hp_date.index)

# ---------------------------------------------------------------- 3 price response
def fe(d, X, ents=('pm', 'seg'), weight=None, y='lk'):
    """Least squares with several sets of fixed effects swept out; SEs clustered by premise."""
    M = d[[y] + X].astype(float).values.copy(); w = np.ones(len(d)) if weight is None else d[weight].values.astype(float)
    codes = [pd.factorize(d[e])[0] for e in ents]
    for _ in range(1000):
        old = M.copy()
        for q in codes:
            s = np.bincount(q, w)
            for j in range(M.shape[1]): M[:, j] -= (np.bincount(q, w * M[:, j]) / s)[q]
        if np.abs(M - old).max() < 1e-9: break
    Y, Z = M[:, 0], M[:, 1:]; A = np.linalg.inv((Z * w[:, None]).T @ Z); be = A @ ((Z * w[:, None]).T @ Y); u = Y - Z @ be
    g = pd.factorize(d.premise_id)[0]; S = np.column_stack([np.bincount(g, w * Z[:, j] * u) for j in range(Z.shape[1])])
    G = len(S); Vc = A @ S.T @ S @ A * G / (G - 1)
    return pd.Series(be, X), pd.DataFrame(Vc, X, X), len(Y), G, float((w * u ** 2).sum())
def model(d, price='lp', ents=('pm', 'seg'), weight=None, extra=()):
    d = d.copy(); X = []
    for g in (0, 1): d[f'P{g}'] = d[price] * (d.wd == g); X.append(f'P{g}')
    for h in 'RPGW':
        for g in (0, 1):
            m = (d.H == h) & (d.wd == g)
            if m.any(): d[f'h{h}{g}'] = d.lh * m; X.append(f'h{h}{g}')
    X += ['wz'] + list(extra)
    be, Vc, n, G, ssr = fe(d, X, ents, weight)
    return dict(no_stove=be.P0, se0=Vc.loc['P0','P0']**.5, stove=be.P1, se1=Vc.loc['P1','P1']**.5, gap=be.P1-be.P0,
                se_gap=(Vc.loc['P0','P0']+Vc.loc['P1','P1']-2*Vc.loc['P0','P1'])**.5, n=n, homes=G, ssr=ssr,
                **{e: be[e] for e in extra}, **{'se_' + e: Vc.loc[e, e] ** .5 for e in extra})
el = c[c.H.isin(['R', 'P'])]
main = model(el); R['main'] = main
print('3. Main: ', {k: round(v, 3) for k, v in main.items()})
rob = []
def add(name, r): rob.append((name, r)); print('   %-62s no stove %.3f (%.3f)  stove %.3f (%.3f)  gap %.3f (%.3f) n=%d' % (name, r['no_stove'], r['se0'], r['stove'], r['se1'], r['gap'], r['se_gap'], r['n']))
add('Main model', main)
add('Weighted to customers', model(el, weight='expansion_wt'))
add('Resistance-heated homes only', model(el[el.H == 'R']))
add('Heat-pump-heated homes only', model(el[el.H == 'P']))
add('Drop every home that ever took a heat pump rebate', model(el[~el.premise_id.isin(ever)]))
add('Walter\'s six winters only', model(el[el.w.isin(FIRST + LAST)]))
add('Drop winter 2018-19 (West use dipped for all home types)', model(el[el.w != 2019]))
add('Drop winter 2016-17', model(el[el.w != 2017]))
add('Valley homes only (little price variation to learn from)', model(el[el.west == 0]))
add('Average price instead of price on the last kWh', model(el, price='lavg'))
eall = allc[allc.H.isin(['R', 'P'])]
add('WRONG: heat pump adopters kept, no control', model(eall))
t = eall.copy(); t['hpc'] = t.hp; add('Heat pump adopters kept, with control', model(t, extra=('hpc',)))
# stove / no-stove gap inside each area-winter-month: removes anything that hit the whole West at once
t = el.copy(); t['lp1'] = t.lp * t.wd; t['aw'] = t.wm.astype(str) + t.west.astype(str) + t.H
H = []
for h in 'RP':
    for g in (0, 1): t[f'h{h}{g}'] = t.lh * ((t.H == h) & (t.wd == g)); H.append(f'h{h}{g}')
be, Vc, n, G, _ = fe(t, ['lp1'] + H + ['wz'], ('pm', 'seg', 'aw'))
R['triple'] = dict(gap=be.lp1, se_gap=Vc.loc['lp1','lp1']**.5, n=n); print('   Stove/no-stove gap within area and month: %.3f (%.3f)' % (be.lp1, R['triple']['se_gap']))
# both price measures together
t = el.copy()
for g in (0, 1): t[f'm{g}'] = t.lp * (t.wd == g); t[f'a{g}'] = t.lavg * (t.wd == g)
be, Vc, *_ = fe(t, ['m0', 'm1', 'a0', 'a1']); R['horse'] = {k: [be[k], Vc.loc[k, k]**.5] for k in be.index}; print('   Last-kWh vs average price together:', {k: [round(z, 3) for z in v] for k, v in R['horse'].items()})
# leave one winter out: only two rate areas, so winters are the honest unit of replication
jk = pd.DataFrame({w: model(el[el.w != w]) for w in sorted(el.w.unique())}).T
jse = lambda v: float((((v - v.mean()) ** 2).sum() * (len(v) - 1) / len(v)) ** .5)
R['jack'] = {k: jse(jk[k]) for k in ('no_stove', 'stove', 'gap')}; R['jack_range_gap'] = [float(jk.gap.min()), float(jk.gap.max())]
print('   Leave-one-winter-out SE:', R['jack'], 'gap range', R['jack_range_gap'])
# other heating types
for h, nm in (('G', 'gas'), ('W', 'wood')):
    d = c[c.H == h].copy(); X = []
    for g in sorted(d.wd.unique()):
        d[f'P{g}'] = d.lp * (d.wd == g); d[f'h{g}'] = d.lh * (d.wd == g); X += [f'P{g}', f'h{g}']
    be, Vc, n, G, _ = fe(d, X + ['wz']); R[nm] = {x: [be[x], Vc.loc[x, x] ** .5] for x in be.index if x[0] == 'P'}; R[nm]['n'] = n
    print('  ', nm, R[nm])
# gap between West and Valley by winter, for the chart (2016-17 = 0)
R['event'] = {}
for g in (0, 1):
    d = el[(el.wd == g) & el.over].copy(); X = []
    for w in range(2018, 2027): d[f'W{w}'] = ((d.w == w) & (d.west == 1)) * 1.0; X.append(f'W{w}')
    for h in 'RP': d['h' + h] = d.lh * (d.H == h); X.append('h' + h)
    be, Vc, *_ = fe(d, X + ['wz']); R['event'][g] = {w: [be.get(f'W{w}', 0.0), Vc.loc[f'W{w}', f'W{w}'] ** .5 if w > 2017 else 0.0] for w in range(2017, 2027)}
# segment facts used in the workbook
b['reads'] = 1
zg = p.stratum.map(xl('lr_panel_premises.xlsx', sheet_name='Strata', header=2).set_index('stratum').zip_group.astype(str))
b['zg'] = b.premise_id.map(dict(zip(p.premise_id, zg)))
st = xl('lr_panel_premises.xlsx', sheet_name='Strata', header=2)
last = b[b.w.isin(LAST) & ~b.bad_read]
seg = last.groupby('stratum').apply(lambda x: pd.Series({'kwh_day': x.kwh.sum() / x.days.sum()}))
bb = b[b.base.notna()].drop_duplicates(['premise_id', 'mo']).groupby('stratum').over.mean()
hps = p.assign(hp=p.premise_id.map(hp_date).notna()).groupby('stratum').hp.mean()
seg = st.merge(seg, left_on='stratum', right_index=True).assign(share_over=lambda x: x.stratum.map(bb), hp_share=lambda x: x.stratum.map(hps))
R['segments'] = seg.to_dict('records'); print(seg.round(3).to_string())
R['service_days'] = float(b.groupby(['premise_id', 'w']).days.sum().mean())
R['hp_weighted_panel'] = {s: float((seg[seg.sched == s].customers * seg[seg.sched == s].hp_share).sum()) for s in ('4V', '4W')}
R['hp_in_export'] = paid[paid.measure.str.contains('Ductless heat pump|Ducted heat pump')].groupby('sched').premise_id.nunique().to_dict()
R['hp_total_rows'] = int(len(reb)); print('   Heat pumps: panel weighted up', R['hp_weighted_panel'], 'premises in export', R['hp_in_export'])
dev = p[p.wood_device != 'None']
R['device_share'] = {s: (g.groupby('wood_device').size() / len(g)).to_dict() for s, g in dev.groupby('stratum')}

# ---------------------------------------------------------------- 4 survey
PICKUP, RICK = 0.42, 1 / 3
CORD = {'full cords': 1, 'cords': 1, 'ricks/face cords': RICK, 'pickup loads': PICKUP}
s19, s25 = (xl('home_heating_survey_2019_2025.xlsx', sheet_name=f'Wave {y}') for y in (2019, 2025))
R['survey'] = {}
for y, s in ((2019, s19), (2025, s25)):
    s['pel'] = s.q5_unit.eq('tons pellets'); s['cords'] = (s.q5_amount * s.q5_unit.map(CORD))
    u = s[s.q5_amount.notna()]; wd_ = u[~u.pel]
    R['survey'][y] = dict(completes=len(s), burners=len(u), as_reported=float(u.q5_amount.mean()), cords_unw=float(wd_.cords.mean()),
        cords_w=float(np.average(wd_.cords, weights=wd_.resp_wt)), burn_share_w=float(np.average(s.q3_burned == 'Y', weights=s.resp_wt)),
        by_unit={k: dict(n=len(g), sum_amt=float(g.q5_amount.sum()), w=float(g.resp_wt.sum()), w_amt=float((g.q5_amount * g.resp_wt).sum())) for k, g in u.groupby('q5_unit')})
print('4.', json.dumps(R['survey'], indent=1))
u = s25[s25.q6_reason.notna()]; R['q6'] = {k: [int(len(g)), float(g.resp_wt.sum() / u.resp_wt.sum())] for k, g in u.groupby('q6_reason')}
m = s19.merge(s25, on='premise_id', suffixes=('_a', '_b')).merge(p, on='premise_id')
m['hp'] = (m.premise_id.map(hp_date) < '2025-01-01')
m['H'] = m.primary_heat.str[:13]; m['west'] = m.sched == '4W'
q = m[(m.cords_a > 0) & (m.q5_amount_b > 0) & ~m.pel_a & ~m.pel_b & ~m.hp]
rat = {k: float(np.exp(np.log(g.q5_amount_b / g.q5_amount_a).mean())) for k, g in q.groupby('q5_unit_b')}
R['unit_check'] = {'n': q.groupby('q5_unit_b').size().to_dict(), 'ratio': rat, 'implied_cords': {k: rat['cords'] / v for k, v in rat.items()}}
print('   Same homes, 2025 amount / 2019 cords:', R['unit_check'])
R['switch'] = {'both': len(m), 'started': int(((m.q3_burned_a == 'N') & (m.q3_burned_b == 'Y')).sum()), 'stopped': int(((m.q3_burned_a == 'Y') & (m.q3_burned_b == 'N')).sum())}
w_ = m[(m.wood_device != 'None') & ~m.pel_a & ~m.pel_b].copy(); w_['d'] = w_.cords_b.fillna(0) - w_.cords_a.fillna(0)
e_ = w_[w_.primary_heat.str.startswith('Electric')].copy(); e_['post_hp'] = e_.hp * 1; e_['W'] = e_.west * 1; e_['res'] = e_.primary_heat.str.contains('resist') * 1
R['cords_change'] = {f"{h}|{'West' if g else 'Valley'}|{'HP' if z else 'no HP'}": [len(x), float(x.cords_a.fillna(0).mean()), float(x.cords_b.fillna(0).mean()), float(x.d.mean()), float(x.d.sem()) if len(x) > 1 else None] for (h, g, z), x in w_.groupby(['primary_heat', 'west', 'hp'])}
r = smf.ols('d ~ W + res', e_[e_.post_hp == 0]).fit(cov_type='HC1'); R['survey_did'] = dict(est=float(r.params['W']), se=float(r.bse['W']), n=int(r.nobs))
r = smf.ols('d ~ W + post_hp', e_[e_.res == 1]).fit(cov_type='HC1'); R['survey_hp'] = dict(est=float(r.params['post_hp']), se=float(r.bse['post_hp']), n=int(r.nobs))
e0 = e_[(e_.post_hp == 0) & (e_.W == 0)]; R['survey_valley_change'] = [float(e0.d.mean()), float(e0.d.sem()), len(e0), float(e0.cords_a.fillna(0).mean())]
for k in ('cords_change', 'survey_did', 'survey_hp', 'survey_valley_change', 'switch', 'q6'): print('  ', k, R[k])
v = w_.merge(s25[['premise_id', 'q6_reason']].rename(columns={'q6_reason': 'why'}), on='premise_id'); v = v[v.why.notna() & ~v.hp]
R['cost_vs_other'] = {str(k): [len(g), float(g.d.mean()), float(g.d.sem())] for k, g in v.groupby(v.why == 'Cost of electricity')}; print('   change in cords, cites cost vs not:', R['cost_vs_other'])

# ---------------------------------------------------------------- 5 PM2.5
a = pd.read_csv(IN / 'medford_pm25_daily_nov-feb.csv', parse_dates=['date']).rename(columns={'pm25_24h_ugm3': 'y'})
a['w'] = winter(a.date); a['fire'] = a.qualifier.notna()
pair = a[a.poc == 1].merge(a[a.poc == 3], on='date'); dd = pair.y_y - pair.y_x
sl, ic = np.polyfit(pair.y_x, pair.y_y, 1)
R['overlap'] = dict(n=len(pair), filter=float(pair.y_x.mean()), cont=float(pair.y_y.mean()), diff=float(dd.mean()), se=float(dd.sem()), higher=int((dd > 0).sum()), slope=sl, intercept=ic)
OFF = R['overlap']['diff']; print('5. Overlap', R['overlap'])
one = a[(a.poc == 3) | (a.date < '2021-11-03')].merge(wx[['tavg_f_medford', 'medford_ventilation_index', 'medford_wind_mph']], left_on='date', right_index=True)
one.columns = [*one.columns[:-3], 't', 'vi', 'ws']
one['adj'] = one.y - OFF * (one.poc == 3); one['lv'] = np.log(one.vi); one['cold'] = (65 - one.t).clip(lower=0); one['mo'] = one.date.dt.month.astype(str)
one['per'] = np.select([one.w.isin(FIRST), one.w.isin(LAST)], ['A', 'C'], 'B')
cl = one[~one.fire]; r = smf.ols('adj ~ C(per) + lv + cold + C(mo)', cl).fit(cov_type='HAC', cov_kwds={'maxlags': 7})
R['pm_reg'] = {k: [float(r.params[k]), float(r.bse[k])] for k in r.params.index} | {'r2': float(r.rsquared), 'n': int(r.nobs)}; print('  ', R['pm_reg'])
for nm, f in (('1/ventilation', 'adj ~ C(per) + I(1000/vi) + cold + C(mo)'), ('adds wind', 'adj ~ C(per)+lv+np.log(ws)+cold+C(mo)'), ('no month effects', 'adj ~ C(per)+lv+cold')):
    r2 = smf.ols(f, cl).fit(cov_type='HAC', cov_kwds={'maxlags': 7}); R['pm_reg_' + nm] = [float(r2.params['C(per)[T.C]']), float(r2.bse['C(per)[T.C]'])]; print('  ', nm, R['pm_reg_' + nm])
G = one.groupby('per'); N = cl.groupby('per')
A_, C_ = G.y.mean()['A'], G.y.mean()['C']
fire = (C_ - N.y.mean()['C']) - (A_ - N.y.mean()['A'])
wxeff = r.params['lv'] * (N.lv.mean()['C'] - N.lv.mean()['A']) + r.params['cold'] * (N.cold.mean()['C'] - N.cold.mean()['A'])
R['decomp'] = dict(first=A_, last=C_, change=C_ - A_, monitor=OFF, fire=fire, weather=wxeff, rest=C_ - A_ - OFF - fire - wxeff,
    vent=r.params['lv'] * (N.lv.mean()['C'] - N.lv.mean()['A']), cold=r.params['cold'] * (N.cold.mean()['C'] - N.cold.mean()['A'])); print('   Decomposition', {k: round(float(v), 2) for k, v in R['decomp'].items()})
g = one.copy(); g['adj2'] = np.where(g.poc == 3, (g.y - ic) / sl, g.y)        # proportional monitor correction
f2 = {x: g[g.per == x].adj2.mean() - g[(g.per == x) & ~g.fire].adj2.mean() for x in 'AC'}
R['decomp_alt'] = dict(monitor=float(g[g.per == 'C'].y.mean() - g[g.per == 'C'].adj2.mean()), fire=float(f2['C'] - f2['A']), clean_change=float(g[(g.per == 'C') & ~g.fire].adj2.mean() - g[(g.per == 'A') & ~g.fire].adj2.mean())); print('   Alternative monitor correction', R['decomp_alt'])
bw = one.groupby('w').agg(n=('y', 'size'), reported=('y', 'mean'), fire_days=('fire', 'sum'), adv=('burn_advisory', lambda x: (x != 'Green').sum()))
bw['clean_reported'] = cl.groupby('w').y.mean(); bw['clean_adj'] = cl.groupby('w').adj.mean(); bw['vi'] = one.groupby('w').vi.mean(); bw['cold'] = one.groupby('w').cold.mean()
R['pm_winters'] = {int(i): {k: float(z) for k, z in x.items()} for i, x in bw.iterrows()}; print(bw.round(2))
kap = a.groupby('w').y.mean(); rate = pd.Series({w: step(V, 3)[f'{w}-01-15'] for w in range(2017, 2027)})
R['kaplan'] = dict(corr=float(np.corrcoef(kap, rate)[0, 1]), slope=float(np.polyfit(rate, kap, 1)[0]), corr_adj=float(np.corrcoef(bw.clean_adj, rate)[0, 1]), slope_adj=float(np.polyfit(rate, bw.clean_adj, 1)[0])); print('  ', R['kaplan'])
hi = lambda q_, col: int((q_[col] >= 15).sum())
R['days15'] = {'first reported': hi(cl[cl.per == 'A'], 'y'), 'last reported': hi(cl[cl.per == 'C'], 'y'), 'last filter scale': hi(cl[cl.per == 'C'], 'adj'),
  'advisory last': int(((one.per == 'C') & (one.burn_advisory != 'Green')).sum()), 'advisory last on fire days': int(((one.per == 'C') & (one.burn_advisory != 'Green') & one.fire).sum()),
  'advisory last, under 15 on filter scale or fire day': int(((one.per == 'C') & (one.burn_advisory != 'Green') & (one.fire | (one.adj < 15))).sum()), 'advisory first': int(((one.per == 'A') & (one.burn_advisory != 'Green')).sum()),
  'min adj first': float(one[(one.per=='A') & (one.burn_advisory != 'Green')].y.min())}; print('  ', R['days15'])

# ---------------------------------------------------------------- 6 wood stock in the AQMA
aq = set('97501 97502 97503 97504 97520 97524 97530 97535 97540'.split())
R['aqma_wood'] = {}
for y, s in ((2019, s19), (2025, s25)):
    t = s.merge(p[['premise_id', 'zip']], on='premise_id'); t = t[t.zip.astype(str).isin(aq) & t.q5_amount.notna()]
    t['vol'] = np.where(t.pel, t.q5_amount, t.cords) * t.resp_wt
    R['aqma_wood'][y] = {k: [len(g), float(g.resp_wt.sum()), float(g.vol.sum())] for k, g in t.groupby('q4_device')}
t = s25.merge(p[['premise_id', 'zip']], on='premise_id'); t = t[t.zip.astype(str).isin(aq) & t.q5_amount.notna()]; t['wa'] = t.q5_amount * t.resp_wt
R['aqma_units25'] = {f'{i[0]}|{i[1]}': float(v_) for i, v_ in t.groupby(['q4_device', 'q5_unit']).wa.sum().items()}
fw = pd.read_csv(IN / 'price_series_monthly.csv'); fw['d'] = pd.to_datetime(fw.month + '-01'); fw = fw[fw.d.dt.month.isin([11, 12, 1, 2, 3])]; fw['w'] = winter(fw.d)
for c_, n_ in (('firewood_usd_per_cord_delivered', 'firewood'), ('residential_gas_usd_per_therm', 'gas_price')):
    x = (fw[c_] / fw.cpi_u_west_1982_84_100 * BASE_CPI).groupby(fw.w).mean(); R[n_] = [float(x[FIRST].mean()), float(x[LAST].mean())]
print('6.', R['aqma_wood'], 'real firewood $/cord', R['firewood'], 'real gas', R['gas_price'])
cw = b[b.w.isin([2019, 2025])].groupby(['w', 'sched']).hdd.mean(); R['hdd'] = {f'{i[0]}|{i[1]}': float(v) for i, v in cw.items()}
for s in ('4V', '4W'):
    x = b[b.sched == s].groupby('w')[['p1', 'p2', 'r1', 'r2']].mean(); R['bill_prices_' + s] = {int(i): {k: float(z) for k, z in r_.items()} for i, r_ in x.iterrows()}
# ---------------------------------------------------------------- 7 price -> PM2.5
# Average price over 1 Nov - 15 Mar, the days the bills cover, weighted by days in each month.
mdays = {11: 30, 12: 31, 1: 31, 2: 28, 3: 15}
def wprice(s, w, col):
    v = [(daily[s].loc[f'{w - (mo > 10)}-{mo:02d}-01'], n) for mo, n in mdays.items()]
    return sum(x[col] / x.cpi * BASE_CPI * n for x, n in v) / 135, sum(x[col] * n for x, n in v) / 135
PR = {(s, w, col): wprice(s, w, col) for s in daily for w in range(2017, 2027) for col in ('p1', 'p2')}
mean = lambda s, col, ws, real=0: np.mean([PR[s, w, col][real] for w in ws])
dln = {(s, col): np.log(mean(s, col, LAST) / mean(s, col, FIRST)) for s in daily for col in ('p1', 'p2')}
dln_nom = {(s, col): np.log(mean(s, col, LAST, 1) / mean(s, col, FIRST, 1)) for s in daily for col in ('p1', 'p2')}
R['price_change'] = {f'{s}|{c_}': dict(first=mean(s, c_, FIRST), last=mean(s, c_, LAST), first_nom=mean(s, c_, FIRST, 1), last_nom=mean(s, c_, LAST, 1), dln=float(v)) for (s, c_), v in dln.items()}
DEV = ['Uncertified stove', 'Certified stove', 'Fireplace/insert', 'Pellet stove']
A = dict(gap=-main['gap'], gap_w=R['gas']['P0'][0] - R['wood']['P1'][0], cop=2.5, btu=17.2, tpc=1.2, eff=[.54, .68, .40, .78], ef=[30.6, 14.6, 34.6, 4.2],
         inv_wood=(4380 + 4100) / 2, inv_tot=8736, winshare=.81, days=120.25, conc=float(N.adj.mean()['C']), local=1.0, cal=None, dl=dln)
SEG = {d['stratum']: d for d in R['segments']}
DAYS = 121                                                            # days of service in the four winter reads
def chain(a, strata=('S03', 'S04', 'S07'), days=DAYS):
    tons = lb = cords = kwh = base = 0
    for y in (2019, 2025):
        for d_, (_, _, vol) in R['aqma_wood'][y].items():
            base += vol * (1 if d_ == 'Pellet stove' else a['tpc']) * a['ef'][DEV.index(d_)] / 2
    bottom = base * a['winshare'] / a['days']                           # lb/day from the survey
    cal = a['inv_wood'] / bottom if a['cal'] is None else a['cal']
    for q_ in strata:
        s_ = SEG[q_]; sch = s_['sched']; g_ = a['gap_w'] if s_['primary_heat'] == 'Wood/pellet' else a['gap']
        dp = s_['share_over'] * a['dl'][sch, 'p2'] + (1 - s_['share_over']) * a['dl'][sch, 'p1']
        dk = s_['customers'] * s_['kwh_day'] * (np.exp(g_ * dp) - 1)     # kWh/day moved to the stove
        heat = dk * (a['cop'] if 'pump' in s_['primary_heat'] else 1) * 3412 / 1e6
        for d_, sh_ in R['device_share'][q_].items():
            i = DEV.index(d_); t_ = heat * sh_ / (a['eff'][i] * a['btu']); tons += t_; lb += t_ * a['ef'][i]
            cords += 0 if d_ == 'Pellet stove' else t_ / a['tpc']
        kwh += dk
    return dict(kwh_day=kwh, tons_day=tons, cords=cords * days, bottom=bottom, cal=cal, lb_day=lb * cal, ug=lb * cal * a['conc'] * a['local'] / a['inv_tot'])
cen = chain(A); R['chain'] = cen; print('7. Central', {k: round(float(v), 3) for k, v in cen.items()}, 'share of change', round(cen['ug'] / R['decomp']['change'], 3))
A2 = dict(A, dl=dln_nom); R['chain_nominal'] = chain(A2); print('   If dollars, not real dollars, drive the choice', R['chain_nominal']['ug'])
for nm, kw in (('no tie to inventory', dict(cal=1.0)), ('COP 3.2', dict(cop=3.2)), ('gap +2se', dict(gap=.45)), ('three quarters local', dict(local=.75))): print('  ', nm, round(chain(dict(A, **kw))['ug'], 3))
R['chain_outside'] = {'West': chain(A, ('S17', 'S18', 'S21')), 'West electric': chain(A, ('S17', 'S18')), 'Valley outside AQMA': chain(A, ('S10', 'S11', 'S14'))}; print('   Outside the AQMA, cords', {k: round(v['cords']) for k, v in R['chain_outside'].items()})
rng = np.random.default_rng(417); tri = lambda lo, m_, hi: rng.triangular(lo, m_, hi); sims = []
for _ in range(20000):
    e_s = tri(.85, 1, 1.15)
    sims.append(chain(dict(A, gap=max(rng.normal(A['gap'], .06), 0), gap_w=max(rng.normal(A['gap_w'], .083), 0), cop=tri(2, 2.5, 3.2), eff=[x * e_s for x in A['eff']],
        cal=tri(1.0, cen['cal'], 1.3 * cen['cal']), local=tri(.6, 1, 1.4))))
S = pd.DataFrame(sims); R['mc'] = {c_: [float(S[c_].quantile(q_)) for q_ in (.05, .5, .95)] for c_ in ('kwh_day', 'cords', 'lb_day', 'ug')}; print('   90% range', R['mc'])
# cross-check: the kWh result turned into cords, against the survey's own West-minus-Valley change, winter 2018-19 to 2024-25
def cords_home(q_, dp2, dp1):
    s_ = SEG[q_]; dp = s_['share_over'] * dp2 + (1 - s_['share_over']) * dp1; h = s_['kwh_day'] * (np.exp(A['gap'] * dp) - 1) * (A['cop'] if 'pump' in s_['primary_heat'] else 1) * 3412 / 1e6 * DAYS
    sh_ = {k_: v_ for k_, v_ in R['device_share'][q_].items() if k_ != 'Pellet stove'}; inv = sum(v_ / A['eff'][DEV.index(k_)] for k_, v_ in sh_.items()) / sum(sh_.values())
    return h * inv / A['btu'] / A['tpc']
ch = {(s, c_): np.log(PR[s, 2025, c_][0] / PR[s, 2019, c_][0]) for s in daily for c_ in ('p1', 'p2')}
wr, wp = int((e_[(e_.post_hp == 0)].res == 1).sum()), int((e_[(e_.post_hp == 0)].res == 0).sum())
xr, xp = (cords_home(a_, ch['4W', 'p2'] - ch['4V', 'p2'], ch['4W', 'p1'] - ch['4V', 'p1']) for a_ in ('S17', 'S18'))
R['xcheck'] = dict(resist=float(xr), pump=float(xp), predicted=float((wr * xr + wp * xp) / (wr + wp)), survey=R['survey_did']['est'], survey_se=R['survey_did']['se'], dln_w=float(ch['4W', 'p2']), dln_v=float(ch['4V', 'p2'])); print('   Cords per home, predicted vs survey', R['xcheck'])
# mills
ml = pd.read_excel(IN / 'forest_products_activity_2016-2025.xlsx', sheet_name='PM2.5 reported', header=2)
mq = pd.read_excel(IN / 'forest_products_activity_2016-2025.xlsx', sheet_name='Quarterly', header=2)
R['mills'] = {'pm_in_aqma': ml[ml.Mill != 'Kerby Stud'].groupby('Year')['PM2.5 (tons)'].sum().to_dict(), 'kerby': ml[ml.Mill == 'Kerby Stud'].set_index('Year')['PM2.5 (tons)'].to_dict(),
  'ship': mq[mq.Mill != 'Kerby Stud'].groupby('Year')['Shipments ($000)'].sum().to_dict(), 'vol': {f'{i[0]}|{i[1]}': float(v_) for i, v_ in mq.groupby(['Mill', 'Year']).Volume.sum().items()}}
print('   Mills', R['mills']['pm_in_aqma'], R['mills']['ship'])

R['robust'] = [[n_, r_] for n_, r_ in rob]
json.dump(R, open(OUT / 'results.json', 'w'), indent=1, default=float)
