# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## wood\_smoke\_analysis.py

[Open the file](output/wood_smoke_analysis.py) · Python code, 28 KB

```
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
```

## wood\_smoke\_memo.docx

[Open the file](output/wood_smoke_memo.docx) · Word document, 206 KB

**To:** Bradley Perry **From:** Environmental Economics, for Mei Hawkins, Regulatory Affairs  
**Date:** August 28, 2026 **Ticket:** RA-2026-0417

#### Short answer

Yes, a little. When electricity costs more, homes with electric heat and a stove burn more wood, as Walter Kaplan says. But our rate increases explain only a small part of the rise he shows. We estimate they added about **0.4 µg/m³** to average winter PM2.5 in Medford, with a likely range of 0.2 to 0.6. The reported average rose 4.5 between the two three-winter periods he compares, so rates account for about **8 percent** of it (5 to 13 percent).

Most of the reported rise comes from a new monitor that reads higher than the old one, more days of wildfire and prescribed-fire smoke, and stiller winter air.

| **If Vernon wants it in four sentences:** “Walter is right that higher rates send some people back to the wood pile. In the Medford area that comes to about 800 extra cords a winter, and our best estimate is that it explains less than a tenth of the increase he shows. The larger causes are a change of monitor, more fire smoke and stiller air. The wood effect is bigger in the Illinois Valley, where our rates rose most, and there is no county monitor there to tell us what it did to the air.” |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### What homes do when the price goes up

We used ten winters of bills from 803 electrically heated homes in our load research panel. After inflation, the price of use over 1,000 kWh rose 61 percent in the West rate area as it moved up to the Valley rate. In the Valley, which includes Medford, it rose 13 percent. Comparing the two areas separates price from weather and from anything else that changed for everyone. For each 10 percent rise after inflation:

- **An electrically heated home with a stove** uses 4.3 percent less electricity in winter. About 70 percent of that cut is heat moved to the stove.

- **An electrically heated home with no stove** uses 1.3 percent less. That is people using less.

- **All homes in the Medford area together**, gas homes included, use about 1.4 percent less. About a quarter of that cut goes to stoves.

Figure 1. As West rates caught up, West homes with stoves cut back much more than those without

(picture: Two line charts. West price after inflation rises from 11 to 18 cents while Valley rises from 16 to 18. West use relative to Valley falls about 14 percent in stove homes and about 4 percent in homes without stoves.)

*Homes that took a heat pump rebate are left out once the heat pump is in. Weather is removed. Use in all West homes dipped in 2018-19 for reasons we cannot explain, and dropping that winter does not change the stove result.*

The heating survey points the same way. Between 2019 and 2025, electrically heated stove homes in the West raised their burning by 0.29 cords more than similar Valley homes. The bills predict 0.18, which is within the survey’s margin of error.

#### From price to smoke in the Medford area

| **Step**                                        | **First three winters to last three**                                                                                         |
|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Our price after inflation, with all adjustments | Up 13 percent over 1,000 kWh, up 27 percent below it                                                                          |
| Heat moved from electricity to stoves           | About 2.4 kWh a day in each of 7,140 electrically heated stove homes, plus a little in 2,520 homes that heat mainly with wood |
| Extra wood                                      | About 790 cords a winter, roughly 6 percent of the wood burned there                                                          |
| Extra PM2.5 released                            | About 325 pounds on a winter day, against 8,736 from all local sources                                                        |
| **Extra PM2.5 at the Medford monitor**          | **About 0.4 µg/m³**                                                                                                           |

“Because of rates” here means compared with rates that had only kept up with inflation. Looking ahead, another 10 percent rise after inflation would add roughly 0.2 µg/m³.

#### What did raise the reported average

Figure 2. Most of the 4.5 µg/m³ rise is the monitor, fire smoke and weather

(picture: Bar chart that breaks the reported rise of 4.5 into new monitor 2.3, more fire-smoke days 1.6, stiller and colder weather 1.1, and everything else minus 0.5.)

- **The monitor (2.3).** The county switched instruments in November 2021. Both ran on 39 days that winter. The new one read higher on 38 of them, by 2.3 on average.

- **Fire smoke (1.6).** Days the county flagged for wildfire or prescribed fire went from 11 to 40.

- **Weather (1.1).** Air was stiller in the last three winters, which traps smoke (1.0). It was also slightly colder (0.1).

- **Everything else (−0.5).** This is where the rate effect sits. The county inventory shows cuts at the mills and in vehicle exhaust, which more than offset it.

On one monitor scale and without fire days, the average went from 9.4 to 10.0. Walter could fairly say that 0.4 is a large part of that smaller rise. It is, though weather alone would have added more than the whole 0.6.

#### Where the mills fit

Walter is right that the mills are not the cause. Their winter emissions in the Medford air quality area fell by about a third between 2017 and 2023, from 1,348 to 866 pounds a day. Bear Creek Veneer closed in February 2022 and Agate Fiberboard’s new dryer controls started in January 2023. That took about 0.6 µg/m³ off the winter average, somewhat more than our rates added. Wood heat is the largest local source, at 47 percent of winter emissions. The mills are about 10 percent.

#### Walter’s points, one by one

| **What the handout says**                                 | **Does it hold?**              | **What to say**                                                                                                                                                                                     |
|-----------------------------------------------------------|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The heating rate rose from 11.3 to 16.4 cents, 45 percent | Correct, before inflation      | With adjustments and after inflation it rose from 15.6 to 17.6 cents, 13 percent. The price of the first 1,000 kWh rose 27 percent.                                                                 |
| Winter PM2.5 rose from 9.8 to 14.3, 45 percent            | Correct as reported            | On one monitor scale and without fire days: 9.4 to 10.0, 6 percent.                                                                                                                                 |
| Correlation of 0.96, 0.9 µg/m³ for each cent              | Correct arithmetic, not cause  | Both lines rise over time, and the monitor changed just as rates began to climb. With the monitor and fire days handled, the slope drops to 0.1.                                                    |
| The average burner went from 1.6 to 2.7 cords             | No                             | The 2025 form accepted ricks and pickup loads, and the 2.7 counts each as a cord. In full cords it went from 1.7 to 1.9, in a colder winter. The share of homes burning stayed at 28 to 29 percent. |
| 57 percent burn mainly because of electricity cost        | Correct for those who answered | It is 51 percent when weighted to all customers. It tells us why people burn, not whether they burn more. Those who named cost raised their burning by the same amount as those who did not.        |
| Advisory days rose from 5 to 31                           | Correct                        | The county calls them using the monitor, which now reads higher, and the air was stiller. Days at 15 µg/m³ or more, without fire, went from 15 to 62 as reported but 15 to 22 on the old scale.     |
| The mills are not the cause                               | Correct                        | Mill emissions fell.                                                                                                                                                                                |

#### The Illinois Valley and the rest of the West

This is where Walter’s argument is strongest. West rates over 1,000 kWh rose 61 percent after inflation, and half of homes there have a stove. We estimate about **3,000 extra cords a winter** across the West rate area, close to four times the Medford figure with about half the customers. That is before counting wood saved by heat pumps. The county has no PM2.5 monitor in Josephine County, so we cannot say what this did to the air, and the Medford results should not be used as a stand-in. Our panel is too small to split out the Illinois Valley alone.

Heat pumps work against this. Stove homes that put one in with our rebate burned about 0.6 cords a winter less than similar homes that did not.

#### How sure are we?

- **Very sure about the monitor and the fire days.** Both come straight from the county’s own records. We do assume the 2.3 difference measured in 2021-22 has held since.

- **Fairly sure that stove homes switch.** They respond about three times as strongly as homes with no stove, and that held up across our checks. The weak spot is that the evidence comes mostly from the West. Prices in the Valley moved too little to test Medford homes separately, so we assume they react as West homes did.

- **Less sure about the last step, from wood to the monitor.** It rests on typical stove efficiency and emission figures. Where we had to choose we mostly leaned toward a larger effect. For example, we scaled wood smoke up to match the county inventory. Without that, the answer is 0.2.

- **The toughest question is inflation.** If homes reacted to the price on the bill and ignored inflation, the effect would be about 1.1 µg/m³, a quarter of the reported rise. We think after-inflation is the right comparison, partly because delivered firewood also rose 18 percent beyond inflation. Even at 1.1, most of the rise has other causes.

#### What would firm this up

- **Corrected monitor readings.** The county gave us values as first reported. If it has corrected values for the new monitor, we can swap them in.

- **A monitor in the Illinois Valley.** Even a temporary one for a winter would show whether the extra wood there is a smoke problem.

- **The same wood question each time.** The next heating survey should ask for amounts the way the 2019 one did.

## wood\_smoke\_workbook.xlsx

[Open the file](output/wood_smoke_workbook.xlsx) · Excel workbook, 150 KB

**Sheet: Summary**

| Do rate increases make Medford winter smoke worse? |   |   |   |   |
|---|---|---|---|---|
| Ticket RA-2026-0417. Walter Kaplan's two periods: winters 2016-17 to 2018-19 against 2023-24 to 2025-26. |   |   |   |   |
| Main results | Your case | Central | 90% range | What it means |
| Extra winter PM2.5 from the real rate increase (ug/m3) | 0.3722 | 0.3722 | 0.2 to 0.6 | What Medford winters would lose, on average, had rates only kept up with inflation. |
| Share of the reported rise | 0.0836 | 0.0836 | 5% to 13% | Against the 4.5 ug/m3 in the handout. |
| Extra cords a winter in the AQMA | 788.599 | 788.599 | 552 to 1,067 | Against roughly 13,000 cords burned. |
| Extra PM2.5 (lb a winter day) | 324.914 | 324.914 | 196 to 456 | Against 8,736 lb from all AQMA sources. |
| Extra cords a winter, West rate area | 3023.47 | 3023.47 | not estimated | No monitor there, so no PM2.5 figure. |
| What the reported rise is made of | ug/m3 | Share |   |   |
| Reported rise | 4.451 | 1 |   |   |
| New monitor reads higher | 2.2615 | 0.5081 |   |   |
| More wildfire and prescribed-fire days | 1.5845 | 0.356 |   |   |
| Stiller air | 0.9695 | 0.2178 |   |   |
| Colder days | 0.1438 | 0.0323 |   |   |
| Everything else, net | -0.5084 | -0.1142 |   |   |
| The rate effect and the mill cuts both sit inside "everything else", with opposite signs. |   |   |   |   |
| How the answer moves with the assumptions | ug/m3 | Share of rise |   |   |
| Central | 0.3722 | 0.0836 |   |   |
| Weaker stove response | 0.2666 | 0.0599 |   |   |
| Stronger stove response | 0.4793 | 0.1077 |   |   |
| Less efficient heat pumps | 0.3388 | 0.0761 |   |   |
| More efficient heat pumps | 0.419 | 0.0941 |   |   |
| Not tied to county inventory | 0.2119 | 0.0476 |   |   |
| Quarter of PM from elsewhere | 0.2791 | 0.0627 |   |   |
| Wood smoke counts 1.4x | 0.5211 | 0.1171 |   |   |
| Response sized by survey | 0.572 | 0.1285 |   |   |
| Dollar price, no inflation | 1.0882 | 0.2445 |   | If homes reacted to the number on the tariff sheet and ignored inflation. Compares with rates frozen in 2016-19 dollars. |
| Next 10% real rise | 0.2375 | n/a |   | Looking ahead from today, not part of the past change. |
| Sheets |   |   |   |   |
| Assumptions | Every assumption by case. Change the yellow column. |   |   |   |
| Steps | Price, kWh, heat, wood, PM2.5. |   |   |   |
| Prices | Tariffs, adjustments and inflation. |   |   |   |
| Response | Statistical estimates and checks. |   |   |   |
| Homes, Survey | Customer counts, use, stove types, cords. |   |   |   |
| PM2.5, PM2.5 daily | Monitor change, fire days, weather. |   |   |   |
| Mills and inventory | Mill reports and county inventory. |   |   |   |
| Walter's points | Each claim checked. |   |   |   |
| Notes | Data handling and open questions. Read the first three. |   |   |   |

**Sheet: Assumptions**

| Assumptions, one column per case |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To try your own value, type over a yellow cell in column B. "Central" in column C never moves; the Steps sheet carries both, and every other case, side by side. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumption | Your case | Central | Weaker stove response | Stronger stove response | Less efficient heat pumps | More efficient heat pumps | Not tied to county inventory | Quarter of PM from elsewhere | Wood smoke counts 1.4x | Response sized by survey | Dollar price, no inflation | Next 10% real rise | What it is, where it comes from, which way it leans |
| Extra response of electric stove homes (elasticity) | 0.3226 | 0.3226 | 0.2239 | 0.4213 | 0.3226 | 0.3226 | 0.3226 | 0.3226 | 0.3226 | 0.5056 | 0.3226 | 0.3226 | Panel estimate, Response sheet. Read as heat moved to the stove. Cases use plus or minus 1.645 x 0.06; 0.06 is wider than the standard error because there are only two rate areas. |
| Same, homes that mainly heat with wood | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | 0.1486 | Wood-heated homes less gas homes without a stove, Response sheet. Imprecise (about 0.08 either way). The gas comparison leans toward a larger effect. |
| Response of electric homes with no stove | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | 0.1404 | Panel estimate. Using less, or turning the heat down. Not counted as wood. |
| Heat pump output per kWh | 2.5 | 2.5 | 2.5 | 2.5 | 2 | 3.2 | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | Judgment. Typical winter average for installed units. Resistance heat is 1.0. |
| Heat in a dry ton of wood (million Btu) | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | 17.2 | Standard 8,600 Btu per dry pound. |
| Dry tons per cord | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | Judgment, Douglas-fir. Oak and madrone are heavier. Only affects cords and the tie to the county inventory. |
| Efficiency: uncertified stove | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | 0.54 | EPA default, entered from general knowledge. Check against the published table before quoting. |
| Efficiency: certified stove | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | Same. |
| Efficiency: fireplace or insert | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | Judgment, a mix of open fireplaces and inserts. |
| Efficiency: pellet stove | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | 0.78 | EPA default, as above. |
| PM2.5 per dry ton: uncertified (lb) | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | 30.6 | EPA AP-42 chapter 1.10, entered from general knowledge. Nearly all of this PM10 is PM2.5. Check before quoting. |
| PM2.5 per dry ton: certified (lb) | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | 14.6 | AP-42, non-catalytic Phase II. |
| PM2.5 per dry ton: fireplace (lb) | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | 34.6 | AP-42 chapter 1.9. |
| PM2.5 per ton: pellet (lb) | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | 4.2 | AP-42, certified pellet. |
| Tie wood smoke to the county inventory (1 yes, 0 no) | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | Our stove factors times surveyed wood give less smoke than the county inventory. Yes scales them up to match, which raises the effect. Leans toward Walter. |
| Share of the year's wood smoke that falls Nov-Feb | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | 0.81 | County inventory: 4,100 lb a day x 120 days over 305 tons. |
| Days, Nov-Feb | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | 120.25 | Calendar. |
| Days covered by the four winter reads | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | 121 | Panel average 121.2. |
| Share of clean-day PM that moves with local emissions | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.75 | 1.4 | 1 | 1 | 1 | 1 means every microgram is local and all sources count equally. Some comes from outside (below 1); stove smoke comes out at night near the monitor (above 1). |
| Price adjusted for inflation (1 yes, 0 no) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | Homes compare the price of power with other prices. 0 asks what happens if they react to the number on the tariff sheet. |
| Use one flat price rise instead (blank = use tariff history) |   |   |   |   |   |   |   |   |   |   |   | 0.1 | Type 10% to see the effect of a further 10 percent real rise. |
| Blue = number typed in. Black = formula. Yellow = yours to change. Green = the one thing each case changes. Unit conversions for wood are on the Survey sheet, tariffs on the Prices sheet; changes there move every column. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Steps**

| From price to PM2.5, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every number on this sheet is a formula. Read down column B (your case) or C (central). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Your case | Central | Weaker stove response | Stronger stove response | Less efficient heat pumps | More efficient heat pumps | Not tied to county inventory | Quarter of PM from elsewhere | Wood smoke counts 1.4x | Response sized by survey | Dollar price, no inflation | Next 10% real rise | How |
| 1. Price change on the last kWh, first three winters to last three (log change) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Valley, over 1,000 kWh | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.1224 | 0.3895 | 0.0953 | LN(last/first) from the Prices sheet. 0.12 is a 13 percent rise after inflation. |
| Valley, first 1,000 kWh | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.2414 | 0.5088 | 0.0953 |   |
| 2. AQMA homes: resistance heat and a stove (S03) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.1336 | 0.4008 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 2.4703 | 2.4703 | 1.7032 | 3.2476 | 2.4703 | 2.4703 | 2.4703 | 2.4703 | 2.4703 | 3.9197 | 7.7398 | 1.7508 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |
| kWh a day, all such homes | 12035.2 | 12035.2 | 8297.78 | 15822.3 | 12035.2 | 12035.2 | 12035.2 | 12035.2 | 12035.2 | 19096.6 | 37708.3 | 8529.83 | Times customers in the stratum. |
| Heat the stoves had to supply (million Btu a day) | 41.0641 | 41.0641 | 28.312 | 53.9856 | 41.0641 | 41.0641 | 41.0641 | 41.0641 | 41.0641 | 65.1576 | 128.661 | 29.1038 |   |
| Dry tons burned a day, pellets included | 3.9081 | 3.9081 | 2.6945 | 5.1378 | 3.9081 | 3.9081 | 3.9081 | 3.9081 | 3.9081 | 6.2011 | 12.2447 | 2.7698 | Heat / stove efficiency / heat in a ton, over the mix of stoves. |
| Cords over the winter | 360.999 | 360.999 | 248.894 | 474.593 | 360.999 | 360.999 | 360.999 | 360.999 | 360.999 | 572.807 | 1131.07 | 255.854 | Pellets taken out. |
| PM2.5 a day before tying to the inventory (lb) | 85.7013 | 85.7013 | 59.0875 | 112.669 | 85.7013 | 85.7013 | 85.7013 | 85.7013 | 85.7013 | 135.985 | 268.516 | 60.7399 |   |
| 2. AQMA homes: heat pump and a stove (S04) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.1582 | 0.4255 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 2.1766 | 2.1766 | 1.4989 | 2.8651 | 2.1766 | 2.1766 | 2.1766 | 2.1766 | 2.1766 | 3.4617 | 6.115 | 1.2979 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |
| kWh a day, all such homes | 4936.62 | 4936.62 | 3399.41 | 6498.02 | 4936.62 | 4936.62 | 4936.62 | 4936.62 | 4936.62 | 7851.06 | 13868.9 | 2943.54 | Times customers in the stratum. |
| Heat the stoves had to supply (million Btu a day) | 42.1094 | 42.1094 | 28.997 | 55.4281 | 33.6875 | 53.9 | 42.1094 | 42.1094 | 42.1094 | 66.9696 | 118.302 | 25.1084 | Times 2.5 for heat pumps, since each kWh delivered that much heat. |
| Dry tons burned a day, pellets included | 3.9446 | 3.9446 | 2.7163 | 5.1922 | 3.1557 | 5.0491 | 3.9446 | 3.9446 | 3.9446 | 6.2733 | 11.0819 | 2.352 | Heat / stove efficiency / heat in a ton, over the mix of stoves. |
| Cords over the winter | 361.78 | 361.78 | 249.126 | 476.207 | 289.424 | 463.078 | 361.78 | 361.78 | 361.78 | 575.364 | 1016.38 | 215.717 | Pellets taken out. |
| PM2.5 a day before tying to the inventory (lb) | 83.0415 | 83.0415 | 57.1834 | 109.307 | 66.4332 | 106.293 | 83.0415 | 83.0415 | 83.0415 | 132.067 | 233.296 | 49.5149 |   |
| 2. AQMA homes: mainly wood heat (S07) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.1972 | 0.4646 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 0.894 | 2.1485 | 0.4288 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |
| kWh a day, all such homes | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 2252.84 | 5414.28 | 1080.56 | Times customers in the stratum. |
| Heat the stoves had to supply (million Btu a day) | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 7.6867 | 18.4735 | 3.6869 |   |
| Dry tons burned a day, pellets included | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 0.737 | 1.7713 | 0.3535 | Heat / stove efficiency / heat in a ton, over the mix of stoves. |
| Cords over the winter | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 65.8208 | 158.188 | 31.5705 | Pellets taken out. |
| PM2.5 a day before tying to the inventory (lb) | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 16.2616 | 39.0818 | 7.7998 |   |
| 3. AQMA total |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Extra cords a winter | 788.599 | 788.599 | 563.84 | 1016.62 | 716.243 | 889.898 | 788.599 | 788.599 | 788.599 | 1213.99 | 2305.64 | 503.142 | Gas homes with a stove showed no extra response and are left at zero. |
| Surveyed wood use, all AQMA homes (cords) | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | 12730.1 | Average of the 2019 and 2025 waves. |
| Extra cords as a share of that | 0.0619 | 0.0619 | 0.0443 | 0.0799 | 0.0563 | 0.0699 | 0.0619 | 0.0619 | 0.0619 | 0.0954 | 0.1811 | 0.0395 |   |
| Smoke from surveyed wood with our factors (lb a winter day) | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 | 2414.24 |   |
| Factor to match the county inventory | 1.7562 | 1.7562 | 1.7562 | 1.7562 | 1.7562 | 1.7562 | 1 | 1.7562 | 1.7562 | 1.7562 | 1.7562 | 1.7562 | County wood figure (average of 2017 and 2023) over the line above. |
| Extra PM2.5 (lb a winter day) | 324.914 | 324.914 | 232.76 | 418.404 | 295.746 | 365.75 | 185.005 | 324.914 | 324.914 | 499.325 | 949.945 | 207.333 |   |
| Extra PM2.5 as a share of all AQMA sources | 0.0372 | 0.0372 | 0.0266 | 0.0479 | 0.0339 | 0.0419 | 0.0212 | 0.0372 | 0.0372 | 0.0572 | 0.1087 | 0.0237 | Against 8,736 lb in the 2023 inventory. |
| Extra winter PM2.5 at the monitor (ug/m3) | 0.3722 | 0.3722 | 0.2666 | 0.4793 | 0.3388 | 0.419 | 0.2119 | 0.2791 | 0.5211 | 0.572 | 1.0882 | 0.2375 | Times the clean-day average of the last three winters on the filter scale. |
| Share of the reported rise | 0.0836 | 0.0836 | 0.0599 | 0.1077 | 0.0761 | 0.0941 | 0.0476 | 0.0627 | 0.1171 | 0.1285 | 0.2445 | 0.0534 | Against Walter's 4.5 ug/m3. Not meaningful for the last column. |
| 4. West rate area (outside the AQMA and with no monitor, so it stops at cords) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| West, over 1,000 kWh | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.4755 | 0.7427 | 0.0953 |   |
| West, first 1,000 kWh | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.2291 | 0.4968 | 0.0953 |   |
| West homes: resistance heat and a stove (S17) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.4492 | 0.7165 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 6.585 | 6.585 | 4.4681 | 8.7979 | 6.585 | 6.585 | 6.585 | 6.585 | 6.585 | 10.7673 | 10.9808 | 1.3185 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |
| kWh a day, all such homes | 50375.5 | 50375.5 | 34180.9 | 67304.3 | 50375.5 | 50375.5 | 50375.5 | 50375.5 | 50375.5 | 82369.6 | 84003.1 | 10086.2 | Times customers in the stratum. |
| Heat the stoves had to supply (million Btu a day) | 171.881 | 171.881 | 116.625 | 229.642 | 171.881 | 171.881 | 171.881 | 171.881 | 171.881 | 281.045 | 286.619 | 34.414 |   |
| Dry tons burned a day, pellets included | 16.4832 | 16.4832 | 11.1842 | 22.0224 | 16.4832 | 16.4832 | 16.4832 | 16.4832 | 16.4832 | 26.9518 | 27.4863 | 3.3003 | Heat / stove efficiency / heat in a ton, over the mix of stoves. |
| Cords over the winter | 1550.09 | 1550.09 | 1051.77 | 2071 | 1550.09 | 1550.09 | 1550.09 | 1550.09 | 1550.09 | 2534.58 | 2584.84 | 310.359 | Pellets taken out. |
| West homes: heat pump and a stove (S18) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.4016 | 0.6689 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 4.7843 | 4.7843 | 3.2542 | 6.3763 | 4.7843 | 4.7843 | 4.7843 | 4.7843 | 4.7843 | 7.7869 | 8.3316 | 1.0801 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |
| kWh a day, all such homes | 12917.7 | 12917.7 | 8786.43 | 17216.1 | 12917.7 | 12917.7 | 12917.7 | 12917.7 | 12917.7 | 21024.6 | 22495.4 | 2916.37 | Times customers in the stratum. |
| Heat the stoves had to supply (million Btu a day) | 110.188 | 110.188 | 74.9483 | 146.853 | 88.1507 | 141.041 | 110.188 | 110.188 | 110.188 | 179.34 | 191.886 | 24.8766 | Times 2.5 for heat pumps, since each kWh delivered that much heat. |
| Dry tons burned a day, pellets included | 10.8413 | 10.8413 | 7.3741 | 14.4487 | 8.673 | 13.8768 | 10.8413 | 10.8413 | 10.8413 | 17.645 | 18.8794 | 2.4476 | Heat / stove efficiency / heat in a ton, over the mix of stoves. |
| Cords over the winter | 1014.29 | 1014.29 | 689.903 | 1351.79 | 811.431 | 1298.29 | 1014.29 | 1014.29 | 1014.29 | 1650.83 | 1766.32 | 228.99 | Pellets taken out. |
| West homes: mainly wood heat (S21) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average price change these homes faced | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.3153 | 0.5829 | 0.0953 | Share of winter reads over 1,000 kWh decides which price matters. |
| kWh a day per home moved to the stove | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 1.4768 | 2.7851 | 0.4391 | Daily use x (exp(response x price change) - 1). Use is the last-three-winters average. |

… (6 more rows in the original file)

**Sheet: Prices**

| Prices homes faced on their last kWh |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tariff sheets plus Schedules 91, 95 and 98. These rates rebuild all 47,435 panel bills to within 2 cents. |   |   |   |   |   |   |   |   |   |   |   |
| Tariff inputs (cents per kWh, before the 3 percent public purpose charge) |   |   |   |   |   |   |   |   |   |   |   |
| Effective | 4V first 1,000 | 4V over 1,000 | 4W first 1,000 | 4W over 1,000 |   | Sch 95 from | Adder |   | Sch 98 from | Credit |   |
| 2016-01-01 | 8.35 | 11.05 | 7.72 | 7.72 |   | 2016-07-01 | 0 |   | 2015-10-01 | -0.78 |   |
| 2018-01-01 | 8.62 | 11.38 | 7.95 | 7.95 |   | 2017-07-01 | 0.12 |   | 2017-10-01 | -0.71 |   |
| 2020-01-01 | 8.96 | 11.79 | 8.31 | 9.02 |   | 2019-01-01 | -0.08 |   | 2019-10-01 | -0.64 |   |
| 2021-01-01 | 9.08 | 11.92 | 8.78 | 10.14 |   | 2020-07-01 | 0.1 |   | 2021-10-01 | -0.6 |   |
| 2022-01-01 | 9.64 | 12.55 | 9.55 | 11.86 |   | 2022-01-01 | 0.35 |   | 2023-10-01 | -0.66 |   |
| 2023-01-01 | 10.87 | 13.94 | 10.74 | 13.52 |   | 2023-01-01 | 0.72 |   | 2025-10-01 | -0.58 |   |
| 2024-01-01 | 12.31 | 15.42 | 12.31 | 15.42 |   | 2024-01-01 | 0.95 |   |   |   |   |
| 2025-01-01 | 13.72 | 16.71 | 13.72 | 16.71 |   | 2025-01-01 | 0.6 |   |   |   |   |
| 2026-01-01 | 14.18 | 17.06 | 14.18 | 17.06 |   | 2026-01-01 | 0.42 |   |   |   |   |
| Public purpose charge |   | 0.03 |   | Price base CPI (Feb 2026) |   |   | 346.9 |   |   |   |   |
| West homes got the Schedule 98 credit only from January 1, 2022. |   |   |   |   |   |   |   |   |   |   |   |
| Winter averages, net of adjustments (cents per kWh) |   |   |   |   |   |   |   |   |   |   |   |
| Winter | 4V first, nominal | 4V over, nominal | 4W first, nominal | 4W over, nominal | 4V first, real | 4V over, real | 4W first, real | 4W over, real |   |   |   |
| 2016-17 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.7912 | 15.752 | 11.005 | 11.005 |   |   |   |
| 2017-18 | 8.1452 | 11.6914 | 8.2051 | 8.2051 | 10.9469 | 15.7129 | 11.0273 | 11.0273 |   |   |   |
| 2018-19 | 8.158 | 11.7321 | 8.1992 | 8.1992 | 10.6534 | 15.3207 | 10.7072 | 10.7072 |   |   |   |
| 2019-20 | 8.329 | 11.8705 | 8.3094 | 8.7102 | 10.5887 | 15.0912 | 10.5638 | 11.0726 |   |   |   |
| 2020-21 | 8.7404 | 12.3201 | 8.9277 | 10.0259 | 10.8689 | 15.3205 | 11.1006 | 12.4641 |   |   |   |
| 2021-22 | 9.2947 | 12.8774 | 9.3835 | 11.6594 | 10.8144 | 14.9837 | 10.9191 | 13.5622 |   |   |   |
| 2022-23 | 10.575 | 14.2807 | 10.4598 | 13.7224 | 11.5736 | 15.6301 | 11.4475 | 15.0183 |   |   |   |
| 2023-24 | 12.2008 | 16.0653 | 12.1403 | 15.8698 | 12.8983 | 16.9844 | 12.8341 | 16.7771 |   |   |   |
| 2024-25 | 13.5765 | 17.3918 | 13.5765 | 17.3918 | 13.9858 | 17.9167 | 13.9858 | 17.9167 |   |   |   |
| 2025-26 | 14.3103 | 17.9253 | 14.3103 | 17.9253 | 14.3503 | 17.9756 | 14.3503 | 17.9756 |   |   |   |
| First three | 8.0334 | 11.6017 | 8.1186 | 8.1186 | 10.7972 | 15.5952 | 10.9132 | 10.9132 |   |   |   |
| Last three | 13.3625 | 17.1275 | 13.3423 | 17.0623 | 13.7448 | 17.6256 | 13.7234 | 17.5565 |   |   |   |
| Change | 0.6634 | 0.4763 | 0.6434 | 1.1016 | 0.273 | 0.1302 | 0.2575 | 0.6087 |   |   |   |
| Log change | 0.5088 | 0.3895 | 0.4968 | 0.7427 | 0.2414 | 0.1224 | 0.2291 | 0.4755 |   |   |   |
| Monthly build (November 1 to March 15, the days the bills cover) |   |   |   |   |   |   |   |   |   |   |   |
| Month | Winter | Days | CPI | 4V first | 4V over | 4W first | 4W over | 4V first, real | 4V over, real | 4W first, real | 4W over, real |
| 2016-11-01 | 2016-17 | 30 | 249.7 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.8323 | 15.8119 | 11.0469 | 11.0469 |
| 2016-12-01 | 2016-17 | 31 | 250.1 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.8149 | 15.7867 | 11.0292 | 11.0292 |
| 2017-01-01 | 2016-17 | 31 | 250.8 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.7847 | 15.7426 | 10.9984 | 10.9984 |
| 2017-02-01 | 2016-17 | 28 | 251.4 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.759 | 15.705 | 10.9722 | 10.9722 |
| 2017-03-01 | 2016-17 | 15 | 252 | 7.7971 | 11.3815 | 7.9516 | 7.9516 | 10.7334 | 15.6676 | 10.9461 | 10.9461 |
| 2017-11-01 | 2017-18 | 30 | 257 | 7.9928 | 11.5051 | 8.0752 | 8.0752 | 10.7887 | 15.5296 | 10.8999 | 10.8999 |
| 2017-12-01 | 2017-18 | 31 | 257.6 | 7.9928 | 11.5051 | 8.0752 | 8.0752 | 10.7636 | 15.4935 | 10.8746 | 10.8746 |
| 2018-01-01 | 2017-18 | 31 | 258.3 | 8.2709 | 11.845 | 8.3121 | 8.3121 | 11.1079 | 15.908 | 11.1633 | 11.1633 |
| 2018-02-01 | 2017-18 | 28 | 258.9 | 8.2709 | 11.845 | 8.3121 | 8.3121 | 11.0822 | 15.8711 | 11.1374 | 11.1374 |
| 2018-03-01 | 2017-18 | 15 | 259.5 | 8.2709 | 11.845 | 8.3121 | 8.3121 | 11.0566 | 15.8344 | 11.1116 | 11.1116 |
| 2018-11-01 | 2018-19 | 30 | 264.6 | 8.2709 | 11.845 | 8.3121 | 8.3121 | 10.8434 | 15.5292 | 10.8975 | 10.8975 |
| 2018-12-01 | 2018-19 | 31 | 265.2 | 8.2709 | 11.845 | 8.3121 | 8.3121 | 10.8189 | 15.4941 | 10.8728 | 10.8728 |
| 2019-01-01 | 2018-19 | 31 | 265.8 | 8.0649 | 11.639 | 8.1061 | 8.1061 | 10.5256 | 15.1903 | 10.5794 | 10.5794 |
| 2019-02-01 | 2018-19 | 28 | 266.4 | 8.0649 | 11.639 | 8.1061 | 8.1061 | 10.5019 | 15.156 | 10.5556 | 10.5556 |
| 2019-03-01 | 2018-19 | 15 | 267 | 8.0649 | 11.639 | 8.1061 | 8.1061 | 10.4783 | 15.122 | 10.5319 | 10.5319 |
| 2019-11-01 | 2019-20 | 30 | 272 | 8.137 | 11.639 | 8.1061 | 8.1061 | 10.3777 | 14.844 | 10.3383 | 10.3383 |
| 2019-12-01 | 2019-20 | 31 | 272.6 | 8.137 | 11.639 | 8.1061 | 8.1061 | 10.3548 | 14.8113 | 10.3155 | 10.3155 |
| 2020-01-01 | 2019-20 | 31 | 273 | 8.4872 | 12.0613 | 8.4769 | 9.2082 | 10.7847 | 15.3262 | 10.7716 | 11.7008 |
| 2020-02-01 | 2019-20 | 28 | 273.4 | 8.4872 | 12.0613 | 8.4769 | 9.2082 | 10.7689 | 15.3038 | 10.7558 | 11.6837 |
| 2020-03-01 | 2019-20 | 15 | 273.8 | 8.4872 | 12.0613 | 8.4769 | 9.2082 | 10.7531 | 15.2815 | 10.7401 | 11.6666 |
| 2020-11-01 | 2020-21 | 30 | 277 | 8.6726 | 12.2467 | 8.6623 | 9.3936 | 10.8611 | 15.3371 | 10.8482 | 11.764 |
| 2020-12-01 | 2020-21 | 31 | 277.6 | 8.6726 | 12.2467 | 8.6623 | 9.3936 | 10.8376 | 15.304 | 10.8248 | 11.7386 |
| 2021-01-01 | 2020-21 | 31 | 279.1 | 8.7962 | 12.3806 | 9.1464 | 10.5472 | 10.933 | 15.3881 | 11.3683 | 13.1094 |
| 2021-02-01 | 2020-21 | 28 | 280.7 | 8.7962 | 12.3806 | 9.1464 | 10.5472 | 10.8707 | 15.3004 | 11.3035 | 13.0346 |
| 2021-03-01 | 2020-21 | 15 | 282.2 | 8.7962 | 12.3806 | 9.1464 | 10.5472 | 10.8129 | 15.2191 | 11.2434 | 12.9654 |
| 2021-11-01 | 2021-22 | 30 | 295.2 | 8.8374 | 12.3806 | 9.1464 | 10.5472 | 10.3851 | 14.5489 | 10.7483 | 12.3944 |
| 2021-12-01 | 2021-22 | 31 | 296.9 | 8.8374 | 12.3806 | 9.1464 | 10.5472 | 10.3257 | 14.4656 | 10.6867 | 12.3234 |

… (23 more rows in the original file)

**Sheet: Response**

| How winter electricity use responds to price (from the script) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Elasticity: percent change in kWh for a 1 percent change in real price. Standard errors clustered by home. |   |   |   |   |   |   |   |
| Model (electrically heated homes) | No stove | Std error | Stove | Std error | Stove less no stove | Std error | Bills |
| Main model | -0.1404 | 0.0297 | -0.463 | 0.0267 | -0.3226 | 0.0399 | 28995 |
| Weighted to customers | -0.1245 | 0.0306 | -0.466 | 0.027 | -0.3414 | 0.0407 | 28995 |
| Resistance-heated homes only | -0.1134 | 0.0389 | -0.4552 | 0.0303 | -0.3419 | 0.0492 | 19187 |
| Heat-pump-heated homes only | -0.1861 | 0.0433 | -0.491 | 0.0565 | -0.3049 | 0.0708 | 9808 |
| Drop every home that ever took a heat pump rebate | -0.1457 | 0.0303 | -0.4684 | 0.0285 | -0.3227 | 0.0415 | 25955 |
| Walter's six winters only | -0.1351 | 0.0337 | -0.431 | 0.0327 | -0.2959 | 0.0468 | 17080 |
| Drop winter 2018-19 (West use dipped for all home types) | -0.1838 | 0.0302 | -0.5186 | 0.0274 | -0.3348 | 0.0407 | 25870 |
| Drop winter 2016-17 | -0.1274 | 0.0326 | -0.4246 | 0.0295 | -0.2972 | 0.0439 | 25903 |
| Valley homes only (little price variation to learn from) | 0.3524 | 0.1545 | -0.1066 | 0.1419 | -0.459 | 0.2098 | 16960 |
| Average price instead of price on the last kWh | -0.2795 | 0.0673 | -0.9396 | 0.0579 | -0.66 | 0.0887 | 28995 |
| For contrast: heat pump adopters left in, not controlled for | -0.1577 | 0.0388 | -0.6347 | 0.0394 | -0.477 | 0.0553 | 30708 |
| Heat pump adopters kept, with control | -0.1321 | 0.0293 | -0.45 | 0.026 | -0.3179 | 0.0389 | 30708 |
| Stove less no stove, inside each area and month |   |   |   |   | -0.3612 | 0.0385 | 28995 |
| Leaving out one winter at a time: standard error |   | 0.0589 |   | 0.0728 |   | 0.0469 |   |
| Gas homes, no stove / stove | -0.0569 | 0.0586 | -0.0599 | 0.149 |   |   | 9293 |
| Homes that mainly heat with wood |   |   | -0.2055 | 0.058 |   |   | 5046 |
| What it means for a 10 percent real rise |   |   |   |   |   |   |   |
|   | Cut in winter kWh |   |   |   |   |   |   |
| Electric home with a stove | -0.0432 |   |   |   |   |   |   |
| Electric home without a stove | -0.0133 |   |   |   |   |   |   |
| Stove share of the cut in stove homes | 0.6968 |   |   |   |   |   |   |
| All AQMA homes together | -0.014 |   |   |   |   |   |   |
| Stove share of the cut, all AQMA homes together | 0.2582 |   |   |   |   |   |   |
| West use relative to Valley, homes over 1,000 kWh (2016-17 = 0, log points, weather removed) |   |   |   |   |   |   |   |
| Winter | No stove | Std error | Stove | Std error | West/Valley real price |   |   |
| 2016-17 | 0 | 0 | 0 | 0 | 0.6986 |   |   |
| 2017-18 | 0.016 | 0.0147 | -0.0473 | 0.0146 | 0.7018 |   |   |
| 2018-19 | -0.0444 | 0.0192 | -0.0996 | 0.015 | 0.6989 |   |   |
| 2019-20 | 0.02 | 0.0159 | -0.0219 | 0.0173 | 0.7337 |   |   |
| 2020-21 | -0.0539 | 0.0173 | -0.1179 | 0.0176 | 0.8136 |   |   |
| 2021-22 | -0.0537 | 0.0158 | -0.1788 | 0.016 | 0.9051 |   |   |
| 2022-23 | -0.0272 | 0.0184 | -0.1725 | 0.0165 | 0.9609 |   |   |
| 2023-24 | -0.0669 | 0.0173 | -0.2021 | 0.0185 | 0.9878 |   |   |
| 2024-25 | -0.0437 | 0.0157 | -0.2111 | 0.0173 | 1 |   |   |
| 2025-26 | -0.0505 | 0.0208 | -0.1792 | 0.0171 | 1 |   |   |
| How the model works |   |   |   |   |   |   |   |
| Outcome: log of kWh per day on each winter bill. Price: log of the real price of the last kWh at the home's own 2016-19 use in that read month, so a home cutting back does not change its own price measure. |   |   |   |   |   |   |   |
| Each home is compared with itself in the same month of other winters. Anything shared by homes with the same heat and stove status in that month is removed. Local weather and rebated weatherization are controlled for. |   |   |   |   |   |   |   |
| What is left is mostly the West catching up with the Valley: after inflation its over-1,000 price rose 61 percent while the Valley price rose 13 percent. The first-1,000 price was almost the same in both areas throughout. |   |   |   |   |   |   |   |
| Homes respond to the price of the last kWh, not the average price. With both in the model, stove homes show -0.42 (se 0.05) on the last kWh and -0.13 (0.11) on the average. |   |   |   |   |   |   |   |
| Homes that put in a rebated heat pump leave the sample from that date. Their kWh falls about 30 percent for reasons other than price, and the West got the larger rebates while its rates were rising. Leaving them in overstates the response of stove homes by more than a third. |   |   |   |   |   |   |   |
| The Valley alone has too little price variation to give its own answer (see that line in the table, with its large standard errors). We assume Valley homes respond as West homes did. |   |   |   |   |   |   |   |
| In the winter table above, stove and no-stove homes already differ a little before West rates began to move in 2020: 2016-17 was a high winter for West stove homes. Dropping that winter lowers the stove gap slightly (see the table). |   |   |   |   |   |   |   |

**Sheet: Homes**

| Homes by sample stratum |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Customers from the panel file. Use and price exposure from panel bills. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stratum | Zip group | Schedule | Primary heat | Stove | Customers | Sampled | kWh per day, last three winters | Share of reads over 1,000 kWh, 2016-19 | Share that took a rebated heat pump |   |   |   |   |   |   |
| S01 | 1 | 4V | Electric - resistance | No | 19740 | 110 | 64.3484 | 0.9463 | 0.1091 |   |   |   |   |   |   |
| S02 | 1 | 4V | Electric - heat pump | No | 13860 | 80 | 44.5909 | 0.766 | 0 |   |   |   |   |   |   |
| S03 | 1 | 4V | Electric - resistance | Yes | 4872 | 112 | 56.0707 | 0.9054 | 0.1339 |   |   |   |   |   |   |
| S04 | 1 | 4V | Electric - heat pump | Yes | 2268 | 44 | 41.5652 | 0.6989 | 0 |   |   |   |   |   |   |
| S05 | 1 | 4V | Natural gas | No | 35700 | 110 | 28.189 | 0.2993 | 0.0455 |   |   |   |   |   |   |
| S06 | 1 | 4V | Natural gas | Yes | 5040 | 34 | 27.7147 | 0.2132 | 0 |   |   |   |   |   |   |
| S07 | 1 | 4V | Wood/pellet | Yes | 2520 | 34 | 30.0615 | 0.3712 | 0.0588 |   |   |   |   |   |   |
| S08 | 2 | 4V | Electric - resistance | No | 3910 | 30 | 59.7118 | 0.9333 | 0.1333 |   |   |   |   |   |   |
| S09 | 2 | 4V | Electric - heat pump | No | 2380 | 24 | 47.2601 | 0.8021 | 0 |   |   |   |   |   |   |
| S10 | 2 | 4V | Electric - resistance | Yes | 2295 | 48 | 57.9601 | 0.9375 | 0.1458 |   |   |   |   |   |   |
| S11 | 2 | 4V | Electric - heat pump | Yes | 935 | 18 | 39.3466 | 0.6806 | 0 |   |   |   |   |   |   |
| S12 | 2 | 4V | Natural gas | No | 4420 | 30 | 32.3195 | 0.3917 | 0 |   |   |   |   |   |   |
| S13 | 2 | 4V | Natural gas | Yes | 1020 | 14 | 28.5315 | 0.25 | 0.1429 |   |   |   |   |   |   |
| S14 | 2 | 4V | Wood/pellet | Yes | 2040 | 32 | 30.0378 | 0.2969 | 0.0312 |   |   |   |   |   |   |
| S15 | 3 | 4W | Electric - resistance | No | 9900 | 104 | 55.2212 | 0.9223 | 0.1731 |   |   |   |   |   |   |
| S16 | 3 | 4W | Electric - heat pump | No | 4500 | 52 | 41.0286 | 0.726 | 0 |   |   |   |   |   |   |
| S17 | 3 | 4W | Electric - resistance | Yes | 7650 | 150 | 42.2248 | 0.8936 | 0.4533 |   |   |   |   |   |   |
| S18 | 3 | 4W | Electric - heat pump | Yes | 2700 | 42 | 34.5924 | 0.7 | 0 |   |   |   |   |   |   |
| S19 | 3 | 4W | Natural gas | No | 7650 | 40 | 29.3473 | 0.3082 | 0 |   |   |   |   |   |   |
| S20 | 3 | 4W | Natural gas | Yes | 2250 | 22 | 28.7392 | 0.3068 | 0 |   |   |   |   |   |   |
| S21 | 3 | 4W | Wood/pellet | Yes | 10350 | 70 | 30.7829 | 0.35 | 0.0857 |   |   |   |   |   |   |
| Zip group 1 is the Medford-Ashland AQMA (every ZIP marked "In" on the county boundary sheet). Group 2 is the rest of the Valley rate area. Group 3 is the West rate area. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stove type in stove homes, share of sampled homes (recruitment interview) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Type |   |   |   | S03 | S04 | S06 | S07 | S10 | S11 | S13 | S14 | S17 | S18 | S20 | S21 |
| Uncertified stove |   |   |   | 0.3929 | 0.3636 | 0.2059 | 0.3824 | 0.5 | 0.6111 | 0.0714 | 0.4688 | 0.44 | 0.5 | 0.1818 | 0.5 |
| Certified stove |   |   |   | 0.4643 | 0.5 | 0.3235 | 0.4118 | 0.3125 | 0.2222 | 0.2857 | 0.4375 | 0.4467 | 0.3571 | 0.3636 | 0.3429 |
| Fireplace/insert |   |   |   | 0.0357 | 0.0227 | 0.3824 | 0.0588 | 0.0625 | 0 | 0.5 | 0.0312 | 0.0267 | 0.0476 | 0.4091 | 0.0286 |
| Pellet stove |   |   |   | 0.1071 | 0.1136 | 0.0882 | 0.1471 | 0.125 | 0.1667 | 0.1429 | 0.0625 | 0.0867 | 0.0952 | 0.0455 | 0.1286 |

**Sheet: Survey**

| Heating survey put on one unit, and the cross-check |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 1. Unit conversions (change here) |   |   |   |   |   |   |   |
| Full cord / "cords" | 1 | Full cord is 4 x 4 x 8 ft. |   |   |   |   |   |
| Rick or face cord | 0.3333 | Common definition, 16-inch wood. The panel implies 0.35. |   |   |   |   |   |
| Pickup load | 0.42 | From the panel: same homes, 2025 loads against 2019 cords, set against homes that answered in cords. Usual range is 1/3 to 1/2. |   |   |   |   |   |
| 2. Average amount burned per wood-burning home (pellet homes left out, since they answer in tons) |   |   |   |   |   |   |   |
| Wave and unit | Homes | Sum of amounts | Sum in cords | Weight | Weighted amount | Weighted cords |   |
| 2019, full cords | 425 | 646.5 | 646.5 | 37265.5 | 61569.5 | 61569.5 |   |
| 2025, cords | 289 | 524 | 524 | 25620.1 | 50998.7 | 50998.7 |   |
| 2025, ricks or face cords | 70 | 340.5 | 113.5 | 5855.64 | 29083.4 | 9694.47 |   |
| 2025, pickup loads | 58 | 254 | 106.68 | 5690.8 | 25945 | 10896.9 |   |
| Cords per burning home | 2019 | 2025 | Change |   |   |   |   |
| As Walter has it (units mixed, pellets in) | 1.5713 | 2.6584 | 0.6918 |   |   |   |   |
| Cords, sample average | 1.5212 | 1.7846 | 0.1732 |   |   |   |   |
| Cords, weighted to customers | 1.6522 | 1.9262 | 0.1658 |   |   |   |   |
| Share of homes burning wood or pellets | 0.2877 | 0.2845 | -0.0032 |   |   |   |   |
| Of 727 homes in both waves, 17 started burning and 16 stopped. |   |   |   |   |   |   |   |
| Winter 2024-25 was about 15 percent colder than 2018-19 in Medford (heating degree days), so some of the rise is weather. |   |   |   |   |   |   |   |
| 3. Cross-check: does the survey agree with the bills? |   |   |   |   |   |   |   |
| Extra cords per electric home, West over Valley, survey | 0.2897 | 2019 to 2025, homes in both waves, no rebated heat pump, n=182. Standard error 0.10. |   |   |   |   |   |
| Same thing predicted from the bills | 0.1849 | Extra stove-home kWh response times the larger West price rise, turned into cords with the central assumptions. |   |   |   |   |   |
| Change in cords after a rebated heat pump | -0.6096 | Resistance-heated stove homes, against similar homes without one. Standard error 0.12, n=181. |   |   |   |   |   |
| Valley electric stove homes, change in cords | 0.2307 | n=104, standard error 0.05. Average was 1.03 cords in 2019. |   |   |   |   |   |
| 4. Main reason given in 2025 (asked only in 2025) |   |   |   |   |   |   |   |
| Reason | Homes | Share of homes | Weighted share |   |   |   |   |
| Cost of electricity | 264 | 0.5727 | 0.5126 |   |   |   |   |
| Prefer the heat / ambiance | 69 | 0.1497 | 0.1722 |   |   |   |   |
| Backup for outages | 56 | 0.1215 | 0.1373 |   |   |   |   |
| Low-cost or free wood | 56 | 0.1215 | 0.1409 |   |   |   |   |
| Other | 16 | 0.0347 | 0.037 |   |   |   |   |
| Homes citing electricity cost raised their burning by 0.45 cords (se 0.06, n=148). Homes citing something else raised it by 0.42 (se 0.07, n=124). |   |   |   |   |   |   |   |
| 5. Wood burned in the AQMA, weighted to customers (cords; tons for pellets) |   |   |   |   |   |   |   |
| Stove type | 2019 | 2025: cords | 2025: ricks | 2025: pickup loads | 2025: pellet tons | 2025 total | Average of waves |
| Uncertified stove | 5222.63 | 3286.79 | 2336.29 | 2853.84 | 0 | 5264.17 | 5243.4 |
| Certified stove | 5591.58 | 4562.77 | 5055.12 | 1966.08 | 0 | 7073.56 | 6332.57 |
| Fireplace/insert | 912.508 | 945.655 | 138.4 | 961.86 | 0 | 1395.77 | 1154.14 |
| Pellet stove | 1531.28 | 0 | 0 | 0 | 1804.73 | 1804.73 | 1668.01 |

**Sheet: PM2.5**

| What moved the reported winter average |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Averages are formulas over the PM2.5 daily sheet. |   |   |   |   |   |   |   |   |   |   |   |
| 1. Both monitors side by side, winter 2021-22 |   |   |   |   |   |   |   |   | Date | Filter | Continuous |
| Days with both | 39 |   |   |   |   |   |   |   | 2021-11-03 | 7.4 | 10.3 |
| Filter sampler average | 9.7436 |   |   |   |   |   |   |   | 2021-11-06 | 23.6 | 28.1 |
| Continuous monitor average | 12.0051 |   |   |   |   |   |   |   | 2021-11-09 | 6.4 | 8.7 |
| Days the continuous read higher | 38 |   |   |   |   |   |   |   | 2021-11-12 | 19.1 | 23.6 |
| Monitor difference used | 2.2615 | standard error 0.18 |   |   |   |   |   |   | 2021-11-15 | 8.1 | 11.4 |
|   |   |   |   |   |   |   |   |   | 2021-11-18 | 6.2 | 6.2 |
| 2. Averages by period (ug/m3) |   |   |   |   |   |   |   |   | 2021-11-21 | 6.1 | 7.1 |
|   | First three | Last three | Change |   |   |   |   |   | 2021-11-24 | 7.5 | 9.2 |
| As reported, all days | 9.8248 | 14.2758 | 4.451 |   |   |   |   |   | 2021-11-27 | 8.9 | 11.6 |
| As reported, fire days left out | 9.4024 | 12.2689 | 2.8665 |   |   |   |   |   | 2021-11-30 | 11 | 13.3 |
| Fire days left out, filter scale | 9.4024 | 10.0074 | 0.6049 |   |   |   |   |   | 2021-12-03 | 12.6 | 14.7 |
| Fire days (count) | 11 | 40 | 29 |   |   |   |   |   | 2021-12-06 | 9.5 | 11.8 |
| LN ventilation index, non-fire days | 6.9264 | 6.7135 | -0.2129 |   |   |   |   |   | 2021-12-09 | 15.6 | 17.1 |
| Cold (degrees below 65F), non-fire days | 22.4572 | 23.5698 | 1.1126 |   |   |   |   |   | 2021-12-12 | 18.4 | 22.8 |
|   |   |   |   |   |   |   |   |   | 2021-12-15 | 9.2 | 12.3 |
| 3. Weather effects (script: daily regression, non-fire days, all ten winters) |   |   |   |   |   |   |   |   | 2021-12-18 | 9.8 | 11.8 |
|   | Estimate | Std error |   |   |   |   |   |   | 2021-12-21 | 7.5 | 9.2 |
| One unit of LN ventilation | -4.5536 | 0.202 |   |   |   |   |   |   | 2021-12-24 | 11.2 | 12.1 |
| One degree colder | 0.1293 | 0.016 |   |   |   |   |   |   | 2021-12-27 | 9.1 | 12 |
| Last three winters, net of weather | -0.5009 | 0.2242 |   |   |   |   |   |   | 2021-12-30 | 8.2 | 9.9 |
| n=1112, R-squared 0.50. Month effects included, errors allow for a week of carry-over. Using 1/ventilation, adding wind or dropping months gives -0.55, -0.51 and -0.52 for the last line. |   |   |   |   |   |   |   |   | 2022-01-02 | 6.8 | 8 |
|   |   |   |   |   |   |   |   |   | 2022-01-05 | 7.7 | 11 |
| 4. What the reported rise is made of (ug/m3) |   |   |   |   |   |   |   |   | 2022-01-08 | 8.9 | 11.4 |
|   | ug/m3 | Share of rise |   |   |   |   |   |   | 2022-01-11 | 9.9 | 10.5 |
| Reported rise | 4.451 | 1 |   |   |   |   |   |   | 2022-01-17 | 9.3 | 12.4 |
| New monitor reads higher | 2.2615 | 0.5081 |   |   |   |   |   |   | 2022-01-20 | 7 | 9.6 |
| More wildfire and prescribed-fire days | 1.5845 | 0.356 |   |   |   |   |   |   | 2022-01-23 | 10.9 | 13.6 |
| Stiller air | 0.9695 | 0.2178 |   |   |   |   |   |   | 2022-01-26 | 7.7 | 10.3 |
| Colder days | 0.1438 | 0.0323 |   |   |   |   |   |   | 2022-01-29 | 10.6 | 12.4 |
| Everything else, net | -0.5084 | -0.1142 |   |   |   |   |   |   | 2022-02-01 | 13.7 | 15.2 |
| "Everything else" holds the mills, cars, stove changes and the rate effect together. The estimate of the rate effect comes from the Steps sheet and sits inside this line. |   |   |   |   |   |   |   |   | 2022-02-04 | 5.4 | 6.7 |
| If the new monitor's difference grows with the reading (reported = 1.14 x filter + 0.87), the monitor line is 2.55, the fire line 1.33, and the rise left over is 0.57 in place of 0.60. |   |   |   |   |   |   |   |   | 2022-02-07 | 8.6 | 11.3 |
|   |   |   |   |   |   |   |   |   | 2022-02-10 | 11.1 | 12.1 |
| 5. Winter by winter |   |   |   |   |   |   |   |   | 2022-02-13 | 6 | 9.2 |
| Winter | Reported | No fire days | No fire days, filter scale | Fire days | Advisory days | Days 15 or more, reported, no fire | Days 15 or more, filter scale, no fire | 4V over-1,000 tariff | 2022-02-16 | 6 | 6.9 |
| 2016-17 | 9.5595 | 9.5595 | 9.5595 | 0 | 2 | 8 | 8 | 11.05 | 2022-02-19 | 9.6 | 13.9 |
| 2017-18 | 9.4434 | 9.3902 | 9.3902 | 1 | 2 | 3 | 3 | 11.38 | 2022-02-22 | 10.8 | 13.1 |
| 2018-19 | 10.4728 | 9.2404 | 9.2404 | 10 | 1 | 4 | 4 | 11.38 | 2022-02-25 | 5.6 | 6 |
| 2019-20 | 9.3008 | 9.2678 | 9.2678 | 2 | 1 | 2 | 2 | 11.79 | 2022-02-28 | 9 | 11.4 |
| 2020-21 | 9.8144 | 9.6819 | 9.6819 | 2 | 1 | 5 | 5 | 11.92 |   |   |   |
| 2021-22 | 11.4983 | 11.294 | 9.0714 | 3 | 6 | 14 | 5 | 12.55 |   |   |   |
| 2022-23 | 12.1067 | 11.9017 | 9.6402 | 4 | 12 | 22 | 8 | 13.94 |   |   |   |
| 2023-24 | 13.3487 | 12.1421 | 9.8805 | 12 | 10 | 18 | 9 | 15.42 |   |   |   |
| 2024-25 | 15.5127 | 12.9183 | 10.6567 | 14 | 14 | 28 | 10 | 16.71 |   |   |   |
| 2025-26 | 13.9737 | 11.75 | 9.4885 | 14 | 7 | 16 | 3 | 17.06 |   |   |   |
| Correlation with the tariff | 0.9559 |   | 0.626 |   |   |   |   |   |   |   |   |
| Slope per cent | 0.9034 |   | 0.1207 |   |   |   |   |   |   |   |   |

**Sheet: PM2.5 daily**

| Medford site 41-029-0147, one record per day |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Filter sampler to Nov 2, 2021, continuous monitor from Nov 3, 2021. The 39 days with both are on the PM2.5 sheet. |   |   |   |   |   |   |   |   |   |   |
| Date | Monitor (POC) | Reported, ug/m3 | Qualifier | Advisory | Winter | Period (A first three, C last three) | Fire day | Filter scale, ug/m3 | LN ventilation | Cold, 65F less daily mean |
| 2016-11-01 | 1 | 8.9 |   | Green | 2016-17 | A | 0 | 8.9 | 6.8977 | 18.7 |
| 2016-11-02 | 1 | 6.2 |   | Green | 2016-17 | A | 0 | 6.2 | 7.1546 | 13.7 |
| 2016-11-03 | 1 | 11.4 |   | Green | 2016-17 | A | 0 | 11.4 | 7.03 | 20.4 |
| 2016-11-04 | 1 | 7.7 |   | Green | 2016-17 | A | 0 | 7.7 | 7.0211 | 22.1 |
| 2016-11-05 | 1 | 9.4 |   | Green | 2016-17 | A | 0 | 9.4 | 7.03 | 26.5 |
| 2016-11-06 | 1 | 7.9 |   | Green | 2016-17 | A | 0 | 7.9 | 7.5121 | 24 |
| 2016-11-07 | 1 | 6.8 |   | Green | 2016-17 | A | 0 | 6.8 | 7.4559 | 21.9 |
| 2016-11-08 | 1 | 6.2 |   | Green | 2016-17 | A | 0 | 6.2 | 7.9828 | 26.2 |
| 2016-11-09 | 1 | 6.5 |   | Green | 2016-17 | A | 0 | 6.5 | 7.9084 | 30.6 |
| 2016-11-10 | 1 | 8 |   | Green | 2016-17 | A | 0 | 8 | 7.2152 | 28.9 |
| 2016-11-11 | 1 | 9.6 |   | Green | 2016-17 | A | 0 | 9.6 | 6.8459 | 28.7 |
| 2016-11-12 | 1 | 10 |   | Green | 2016-17 | A | 0 | 10 | 6.8352 | 25.5 |
| 2016-11-13 | 1 | 16.5 |   | Green | 2016-17 | A | 0 | 16.5 | 6.2538 | 19.8 |
| 2016-11-14 | 1 | 13.5 |   | Green | 2016-17 | A | 0 | 13.5 | 6.1944 | 20.3 |
| 2016-11-15 | 1 | 19.3 |   | Green | 2016-17 | A | 0 | 19.3 | 5.7683 | 18.4 |
| 2016-11-16 | 1 | 15.3 |   | Green | 2016-17 | A | 0 | 15.3 | 6.2538 | 20.5 |
| 2016-11-17 | 1 | 11.7 |   | Green | 2016-17 | A | 0 | 11.7 | 6.8134 | 25.6 |
| 2016-11-18 | 1 | 7.2 |   | Green | 2016-17 | A | 0 | 7.2 | 7.1929 | 24.2 |
| 2016-11-19 | 1 | 6.7 |   | Green | 2016-17 | A | 0 | 6.7 | 6.7685 | 20.9 |
| 2016-11-20 | 1 | 6 |   | Green | 2016-17 | A | 0 | 6 | 6.7334 | 24 |
| 2016-11-21 | 1 | 6.2 |   | Green | 2016-17 | A | 0 | 6.2 | 7.0984 | 21.5 |
| 2016-11-22 | 1 | 11.1 |   | Green | 2016-17 | A | 0 | 11.1 | 6.8024 | 24.2 |
| 2016-11-23 | 1 | 11.1 |   | Green | 2016-17 | A | 0 | 11.1 | 6.6333 | 26.6 |
| 2016-11-24 | 1 | 13.1 |   | Green | 2016-17 | A | 0 | 13.1 | 6.6846 | 26.5 |
| 2016-11-25 | 1 | 7.5 |   | Green | 2016-17 | A | 0 | 7.5 | 6.6333 | 19.5 |
| 2016-11-26 | 1 | 8.6 |   | Green | 2016-17 | A | 0 | 8.6 | 6.8876 | 21.7 |
| 2016-11-27 | 1 | 11.4 |   | Green | 2016-17 | A | 0 | 11.4 | 6.7452 | 25.5 |
| 2016-11-28 | 1 | 9.5 |   | Green | 2016-17 | A | 0 | 9.5 | 7.0733 | 25.2 |
| 2016-11-29 | 1 | 8.6 |   | Green | 2016-17 | A | 0 | 8.6 | 7.4501 | 29.2 |
| 2016-11-30 | 1 | 8 |   | Green | 2016-17 | A | 0 | 8 | 7.2862 | 29.1 |
| 2016-12-01 | 1 | 5.8 |   | Green | 2016-17 | A | 0 | 5.8 | 7.3778 | 25.4 |
| 2016-12-02 | 1 | 7.6 |   | Green | 2016-17 | A | 0 | 7.6 | 7.2793 | 22.2 |
| 2016-12-03 | 1 | 7.2 |   | Green | 2016-17 | A | 0 | 7.2 | 7.2442 | 23.2 |
| 2016-12-04 | 1 | 9.6 |   | Green | 2016-17 | A | 0 | 9.6 | 7.5066 | 27 |
| 2016-12-05 | 1 | 11.8 |   | Green | 2016-17 | A | 0 | 11.8 | 6.8352 | 29.1 |
| 2016-12-06 | 1 | 10.9 |   | Green | 2016-17 | A | 0 | 10.9 | 6.8459 | 21.9 |
| 2016-12-07 | 1 | 8.2 |   | Green | 2016-17 | A | 0 | 8.2 | 7.4787 | 26.7 |
| 2016-12-08 | 1 | 7 |   | Green | 2016-17 | A | 0 | 7 | 7.6158 | 27.7 |
| 2016-12-09 | 1 | 10.1 |   | Green | 2016-17 | A | 0 | 10.1 | 7.2442 | 29.9 |
| 2016-12-10 | 1 | 16.3 |   | Green | 2016-17 | A | 0 | 16.3 | 6.4297 | 34.2 |
| 2016-12-11 | 1 | 14.3 |   | Green | 2016-17 | A | 0 | 14.3 | 6.5653 | 35.1 |
| 2016-12-12 | 1 | 6.3 |   | Green | 2016-17 | A | 0 | 6.3 | 7.5229 | 30.3 |
| 2016-12-13 | 1 | 5.2 |   | Green | 2016-17 | A | 0 | 5.2 | 7.6109 | 32.6 |
| 2016-12-14 | 1 | 6 |   | Green | 2016-17 | A | 0 | 6 | 7.2724 | 32.9 |
| 2016-12-15 | 1 | 7.3 |   | Green | 2016-17 | A | 0 | 7.3 | 6.593 | 35.9 |
| 2016-12-16 | 1 | 11.5 |   | Green | 2016-17 | A | 0 | 11.5 | 6.2916 | 35.8 |
| 2016-12-17 | 1 | 14 |   | Green | 2016-17 | A | 0 | 14 | 6.2729 | 33.4 |
| 2016-12-18 | 1 | 11.2 |   | Green | 2016-17 | A | 0 | 11.2 | 6.5793 | 27.8 |
| 2016-12-19 | 1 | 12.6 |   | Green | 2016-17 | A | 0 | 12.6 | 7.0984 | 27.2 |
| 2016-12-20 | 1 | 13.7 |   | Green | 2016-17 | A | 0 | 13.7 | 7.0211 | 25.6 |
| 2016-12-21 | 1 | 9.2 |   | Green | 2016-17 | A | 0 | 9.2 | 6.9373 | 26.4 |
| 2016-12-22 | 1 | 11.2 |   | Green | 2016-17 | A | 0 | 11.2 | 7.2079 | 23.3 |
| 2016-12-23 | 1 | 5.5 |   | Green | 2016-17 | A | 0 | 5.5 | 7.3715 | 23.4 |
| 2016-12-24 | 1 | 6.2 |   | Green | 2016-17 | A | 0 | 6.2 | 7.3588 | 26.2 |
| 2016-12-25 | 1 | 8.4 |   | Green | 2016-17 | A | 0 | 8.4 | 7.6158 | 30.9 |
| 2016-12-26 | 1 | 9.8 |   | Green | 2016-17 | A | 0 | 9.8 | 7.4085 | 29.6 |
| 2016-12-27 | 1 | 8.7 |   | Green | 2016-17 | A | 0 | 8.7 | 7.2226 | 27.1 |

… (1,117 more rows in the original file)

**Sheet: Mills and inventory**

| Mills and the county emission inventory |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. County inventory, typical winter day (lb of PM2.5) |   |   |   |   |   |   |   |   |   |   |
| Source | 2017 | 2023 | Change | 2023 share |   |   |   |   |   |   |
| Residential wood combustion | 4380 | 4100 | -280 | 0.4693 |   |   |   |   |   |   |
| Forest products manufacturing | 1348 | 866 | -482 | 0.0991 |   |   |   |   |   |   |
| Other industrial and commercial fuel | 410 | 380 | -30 | 0.0435 |   |   |   |   |   |   |
| On-road vehicles | 830 | 650 | -180 | 0.0744 |   |   |   |   |   |   |
| Nonroad equipment and rail | 345 | 300 | -45 | 0.0343 |   |   |   |   |   |   |
| Paved road dust | 1010 | 1050 | 40 | 0.1202 |   |   |   |   |   |   |
| Unpaved roads, construction, tilling | 600 | 620 | 20 | 0.071 |   |   |   |   |   |   |
| Agricultural and orchard burning | 260 | 210 | -50 | 0.024 |   |   |   |   |   |   |
| Gas heating, cooking, other area | 520 | 560 | 40 | 0.0641 |   |   |   |   |   |   |
| Total | 9703 | 8736 | -967 |   |   |   |   |   |   |   |
| 2. What that means at the monitor (same scaling as the Steps sheet) |   |   |   |   |   |   |   |   |   |   |
| Clean-day average, last three, filter scale | 10.0074 |   |   |   |   |   |   |   |   |   |
| Mills, 2017 to 2023 (ug/m3) | -0.5521 |   |   |   |   |   |   |   |   |   |
| All sources except wood, 2017 to 2023 (ug/m3) | -0.787 |   |   |   |   |   |   |   |   |   |
| Implied change from wood = "everything else" less that | 0.2786 | A rough outside check on the Steps result. Its margin is about plus or minus 0.45. |   |   |   |   |   |   |   |   |
| 3. Mill reports |   |   |   |   |   |   |   |   |   |   |
| PM2.5, tons a year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| Mills in the AQMA | 248.2 | 245.5 | 242.7 | 239.2 | 226 | 226.1 | 187 | 157.6 | 151.9 | 148.6 |
| Kerby Stud (Josephine County, outside) | 18.9 | 18.9 | 19.1 | 18.1 | 16.7 | 17.9 | 16.7 | 15.7 | 15.7 | 15.7 |
| Shipments, AQMA mills (\$ thousand, as invoiced) | 256972 | 277335 | 321161 | 261516 | 306684 | 504960 | 372838 | 278086 | 261507 | 267414 |
| Volume, thousand units shown |   |   |   |   |   |   |   |   |   |   |
| Bear Creek Veneer (MSF 3/8") | 152.2 | 149.4 | 147.7 | 139.2 | 121.9 | 135.9 | 6.4 | 0 | 0 | 0 |
| Antelope Road Plywood (MSF 3/8") | 236.8 | 234.8 | 233.4 | 229.9 | 208.5 | 220.2 | 218 | 213.4 | 204.5 | 205.1 |
| Agate Fiberboard (MSF 3/4") | 132.1 | 129.2 | 131.7 | 125.1 | 112.7 | 125 | 121.3 | 112.6 | 111.9 | 111.2 |
| Rogue Stud (MMBF) | 116.7 | 115.8 | 118.8 | 110.5 | 102.9 | 112.8 | 106.9 | 101 | 94.5 | 96 |
| Crater Millwork (MMBF) | 40.8 | 40.9 | 41.3 | 41.7 | 36.3 | 40.3 | 38.9 | 35.6 | 35.1 | 35.1 |
| Kerby Stud (MMBF) | 48.8 | 49.7 | 50.6 | 45.5 | 40.6 | 46.2 | 43.7 | 42.1 | 39.7 | 41.2 |
| Use volume and permit emissions, not shipments. The dollar figures follow wood prices: they jump by about two thirds in 2021 while volume rises about 10 percent. Lumber volumes are MMBF, not thousands. |   |   |   |   |   |   |   |   |   |   |
| The county and mill figures agree: the four AQMA mills open in 2023 reported 157.6 tons against 158 in the inventory. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Walter's points**

| Walter's points, checked one by one |   |   |   |
|---|---|---|---|
| What the handout says | Checks out as arithmetic? | What we find | Why it differs |
| The winter heating rate went from 11.3 to 16.4 cents, up 45 percent. | Yes | After inflation and adjustments: 15.6 to 17.6 cents, up 13%. First 1,000 kWh: up 27%. | He uses the base charge over 1,000 kWh in the dollars of each year. Consumer prices rose about 30 percent over the same time. Delivered firewood also rose about 18 percent after inflation. |
| Winter PM2.5 went from 9.8 to 14.3, up 45 percent. | Yes | Without fire days and on one monitor scale: 9.4 to 10.0. | The county changed monitors in November 2021 and the new one reads about 2.3 higher. Fire-flagged days went from 11 to 40. |
| The two move together: correlation 0.96, 0.9 ug/m3 per cent. | Yes | On cleaned PM2.5 the correlation is 0.63 and the slope 0.12 per cent. | Both lines rise over ten years, so they match whatever the cause. Much of the match is the monitor change falling in the same winters as the larger rate steps. |
| The average burner went from 1.6 cords to 2.7. | Yes, if units are ignored | In cords, weighted: 1.7 to 1.9. | The 2019 form asked for full cords. The 2025 form let people answer in ricks, pickup loads or cords, and the average mixes them, with pellet tons added in both years. The share of homes burning did not change. |
| 57 percent of burners give electricity cost as the main reason. | Yes (264 of 461) | Weighted to customers: 51%. | It is a reason for burning, not for burning more, and it was not asked in 2019. Homes that cite cost raised their burning no more than homes that do not. |
| Advisory days went from 5 to 31. | Yes | Clean days at 15 ug/m3 or more: 15 to 62 as reported, 15 to 22 on the old monitor scale. | The county calls advisories from the monitor and the ventilation forecast. The monitor now reads higher and the air was stiller. 4 of the 31 were on fire days. |
| The mills are not the cause. | Yes | We agree. Mill cuts took about 0.6 ug/m3 off. | Bear Creek Veneer closed in February 2022 and Agate Fiberboard added controls in January 2023. The drop hides some of the rise from other sources. |

**Sheet: Notes**

| Data handling, judgment calls and open questions |   |
|---|---|
| OPEN: heat pump counts | The panel and the rebate export do not agree. Weighting the panel up implies about 11,711 homes with a rebated heat pump; the export lists 1,577 homes. Application numbers in the export go up by exactly three every time, which may mean it is a one-in-three extract, but that would not close the gap. … |
| OPEN: monitor correction | The county says values are as reported to the state. To our knowledge EPA has since issued a correction for this monitor model. If Leilani has corrected data, put it in the PM2.5 daily sheet and set the monitor difference to whatever remains. We did not use any correction beyond the 39 paired days. |
| OPEN: stove factors | Efficiency and emission factors come from general knowledge of EPA tables, not from the files. Check them against the source before anyone quotes them. Because results are tied to the county inventory, the level of the emission factors matters little; the ratio between stove types and the … |
| Range for the headline | 90 percent range 0.2 to 0.6 ug/m3 and 552 to 1,067 cords, from 20,000 draws in section 7 of the script. Draws vary the stove response, heat pump output, stove efficiency, the tie to the county inventory (from none, up to 1.3 times the central factor) and how local emissions map to the monitor (0.6 … |
| Panel bills dropped | Of 47,435 bills, left out: net metering 857; estimated reads and the true-up after each 881; homes rebuilt after the Almeda Fire 75; homes that joined too late for a 2016-19 baseline 407; bills after a rebated heat pump 2,018. Groups overlap. The main model uses 28,995 bills from 803 electric homes. |
| Rebates | Paid applications only. Cancelled ones are ignored. Dates are install dates. |
| Winter 2018-19 in the West | Use in the West dipped in all home types that winter, more than weather explains. We have no explanation. Leaving the winter out raises both responses slightly and leaves the stove gap unchanged (Response sheet). |
| Firewood price | Real delivered firewood rose about 18 percent between the two periods. It moved the same for everyone, so the panel cannot measure its effect and we did not subtract anything for it. That leans toward a larger rate effect. |
| Heat pumps people bought because of rates | The response here is for homes that keep the heating system they have. If higher rates also pushed some homes to buy heat pumps, the full effect on wood would be smaller. |
| Survey | Amounts were converted to cords as shown on the Survey sheet. None were edited or filled in. Web responses rose from 23 to 63 percent of completes between waves. |
| Fire days | Days the county flagged RT (wildfire) or IM (prescribed fire). Removing the whole day also removes ordinary smoke on that day, which is why fire is measured as the lift in the average and not as the total on those days. |
| Monitor overlap | From November 3, 2021 we use the continuous monitor. Both readings for the 39 paired days are on the PM2.5 sheet. |
| Boundary | Only homes in AQMA ZIP codes are assumed to affect the Medford monitor. The county has no monitor in Josephine County. |
| Script | wood\_smoke\_analysis.py rebuilds every statistic here. Run: python wood\_smoke\_analysis.py &lt;inputs folder&gt; &lt;results folder&gt;. |
