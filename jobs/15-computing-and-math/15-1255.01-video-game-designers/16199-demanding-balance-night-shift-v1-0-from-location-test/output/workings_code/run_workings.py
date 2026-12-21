"""Runs every step from the June logs to the v1.0 numbers and writes the workings workbook.
   python run_workings.py <folder with the June files> <workbook to write>          about five minutes"""
import os, sys, json
if len(sys.argv) > 1: os.environ['NIGHT_SHIFT_INPUTS'] = os.path.abspath(sys.argv[1])
from model import *
import model as M
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(M.HERE, '..', 'night_shift_v1.0_workings.xlsx')
c, w = load_logs(); J = {}; SHEETS = []
def sheet(name, title, *parts): SHEETS.append((name, title, parts)); print(f'\n=== {name}: {title}'); [print(p if isinstance(p, str) else p.to_string(index=False)) for p in parts]
r1 = lambda x: round(float(x), 1); r2 = lambda x: round(float(x), 2); pct = lambda x: round(100*float(x), 1)
paid = c[~c.house]; base = c[c.base]; bf = base[base.fresh]

# ---- 1 data checks
meter = pd.read_excel(os.path.join(INPUTS, 'location_test_site_log.xlsx'), sheet_name='Daily meter'); meter['date'] = pd.to_datetime(meter.date)
d = meter.merge(paid.groupby(['d', 'site']).size().rename('log').reset_index(), left_on=['date', 'site'], right_on=['d', 'site'], how='left'); d['gap'] = d['paid credits'].fillna(0)-d.log.fillna(0)
ww = w.merge(c[['credit_id', 'weapon', 'build', 'last_wave', 'seat', 'setting', 'house']], on='credit_id'); cleared = ww[ww.wave != ww.last_wave]
need = {}
for b, C in ((.91, C91), (.92, C92)):
    for g in GUNS:
        for i, v in enumerate(WAVES):
            for p in (1, 2):
                for k, l in enumerate(lanes(C, i, p)): need[b, g, v, p, k] = sum(hits_to_kill(C, g, e, p) for e in l)
match = np.mean([need[b, g, v, p, int(p == 2 and s == 'P2')] == h for b, g, v, p, s, h in zip(cleared.build, cleared.weapon, cleared.wave, cleared.players, cleared.seat, cleared.hits)])
def strike_times(i, p, seat, mult):
    l = lanes(C92, i, p)[0 if p == 1 or seat == 'P1' else 1]; sp = C92['V'][i]['spawn_spacing_frames']
    return np.array([(n*sp+round(C92['E'][e]['attack_window_frames']*mult)*(1+2*k))/60 for n, e in enumerate(l) for k in range(12)])
last = ww[ww.wave == ww.last_wave]
fit_set = {}
for nm, m in (('rest', last[last.setting == 3]), ('TT5', last[last.setting == 5])):
    for s in (1, 2, 3, 4, 5): fit_set[nm, s] = np.mean([np.abs(strike_times(WI[a], p, q, C92['O'][s])-t).min() < .051 for a, p, q, t in zip(m.wave, m.players, m.seat, m.secs)])
chk = pd.DataFrame([
    ['Credits in the log', len(c), ''], ['House card FF-00113 (free play, techs and closers)', int(c.house.sum()), f'average {c[c.house].length_s.mean():.0f} s, {int((c[c.house].weapon=="Spike Rifle").sum())} of them on the Spike Rifle. Left out of everything below.'],
    ['Paid credits in the log', len(paid), ''], ['Paid credits on the meters', int(meter['paid credits'].sum()), 'Difference is 13 credits at the cinema on 23 June, router down. Every other cabinet-day agrees exactly.'],
    ['Cabinet-days where log and meter disagree', int((d.gap != 0).sum()), ''],
    ['Waves survived, all credits', len(cleared), ''], ['... where logged hits equal the hits the r7 rules call for', f'{match:.1%}', 'So damage, armor, bug counts, lanes and the two-player scalars are understood exactly.'],
    ['Last heart lost at a moment r7 allows, setting 3 (outside Tilted Token 17 to 28 June)', f"{fit_set['rest', 3]:.1%}", 'The setting is not logged, but strike times give it away.'],
    ['Same test, Tilted Token 17 to 28 June, at setting 5', f"{fit_set['TT5', 5]:.1%}", f"At setting 3 only {fit_set['TT5', 3]:.1%} fit. He was on 5 the whole time and nobody else moved theirs."],
    ['Credits the targets are read on: v0.92, setting 3, house card out', len(base), f'June 8 to 28, less Tilted Token from June 17. Of these {len(bf)} start at 1-1.']], columns=['check', 'result', 'note'])
J['n'] = dict(all=len(c), paid=len(paid), base=len(base), waves=len(cleared), match=match)
sheet('1 Data checks', 'What is in the logs and which rows count', chk)

# ---- 2 June against the targets
def line(nm, m):
    x = c[m]; t = read_targets(x.length_s, x.grp, x.fresh); f = x[x.fresh]
    return [nm, len(x), int((f.grp == '1').sum()), int((f.grp == '10+').sum()), r1(t['T1']), r1(t['T2']), r1(t['T3']), r1(t['T4']) if t['T4'] == t['T4'] else None]
rows = [line('June as the targets define it: v0.92, setting 3, no house card', c.base), line('  everything in the log, nothing removed', c.credit_id > 0), line('  week 1 only (v0.91)', (c.build == .91) & ~c.house),
        line('  Flatland', c.base & (c.site == 'FF')), line('  Post Rock Cinema', c.base & (c.site == 'PC')), line('  Tilted Token, setting 3 (June 9 to 16)', c.base & (c.site == 'TT')), line('  Tilted Token, setting 5 (June 17 to 28)', c.setting == 5)] + [line(f'  week {k}', c.base & (c.week == k)) for k in (2, 3, 4)]
t_june = pd.DataFrame(rows, columns=['rows used', 'credits', 'first credits', "regulars' credits", 'T1 median first credit, s', 'T2 first credits under 60 s, %', 'T3 average, s', 'T4 regulars 90th pct, s'])
J['june'] = dict(zip(('T1', 'T2', 'T3', 'T4'), rows[0][4:])); J['june_rows'] = {r[0].strip(): r[1:] for r in rows}
nw = bf[bf.grp == '1']; rg = bf[bf.grp == '10+']
sheet('2 June vs targets', 'T1 to T4 read from the logs', t_june, 'T1, T2 and T4 use credits that start at 1-1. T3 uses every paid credit. A regular is a card on its tenth credit or later, continues counted.',
      pd.DataFrame([['First credits that start with two players, %', pct((nw.players_at_start == 2).mean())], ['First credits on the Rivet Gun, %', pct((nw.weapon == 'Rivet Gun').mean())], ['First credits that end before stage 2, %', pct((nw.last_wave.map(WI) < 5).mean())],
                    ["Regulars' median credit, s", r1(rg.length_s.median())], ["Regulars' credits over 5 minutes, %", pct((rg.length_s > 300).mean())], ['Longest paid credit all month, s', r1(paid.length_s.max())]], columns=['also', 'value']))
J['new2p'] = pct((nw.players_at_start == 2).mean()); J['new_before2'] = pct((nw.last_wave.map(WI) < 5).mean()); J['maxlen'] = float(paid.length_s.max())

# ---- 3 weapons
dash = c[c.fresh].groupby('weapon').length_s.mean(); clean = bf.groupby('weapon').length_s.mean()
sm = (bf.hits+8*.42)/(bf.shots+8); gi = bf.weapon.map(GUNS.index).values; eq = to_rivet(sm, gi); x = bf.assign(band=pd.cut(eq, [0, .3, .36, .42, .48, .54, .9]), aimv=eq)
t = x.groupby(['band', 'weapon'], observed=True).length_s.mean().unstack(); n = x.groupby(['band', 'weapon'], observed=True).size().unstack(); wt = n.sum(axis=1)/n.values.sum(); am = t.mul(wt, axis=0).sum()
def same_card(g):
    R = []
    for _, z in bf[bf.card_id.notna()].groupby('card_id'):
        a, b = z[z.weapon == 'Rivet Gun'], z[z.weapon == g]
        for q in b.itertuples():
            y = a[(a.nth-q.nth).abs() <= 4]
            if len(y): R.append((q.length_s, y.length_s.mean()))
    R = np.array(R); rng = np.random.default_rng(1); bs = [np.divide(*R[rng.integers(0, len(R), len(R))].mean(0)) for _ in range(1000)]
    return R[:, 0].mean()/R[:, 1].mean(), *np.percentile(bs, [5, 95]), len(R)
L92 = like_for_like(Crowd(c, c.base), C92); rows = []
reg_share = bf.groupby('weapon').apply(lambda z: (z.grp == '10+').mean(), include_groups=False)
for g in GUNS:
    s = (1, 1, 1, 0) if g == 'Rivet Gun' else same_card(g); mdl = 1 if g == 'Rivet Gun' else L92['all']['T5'][g]
    rows.append([g, int(round(dash[g])), r2(dash[g]/dash['Rivet Gun']), pct(reg_share[g]), r2(am[g]/am['Rivet Gun']), r2(s[0]), f'{s[1]:.2f} to {s[2]:.2f}' if s[3] else '', s[3] or None, r2(mdl)])
J['guns'] = {r[0]: dict(dash=r[1], raw=r[2], regs=r[3], aim=r[4], card=r[5], card_ci=r[6], model=r[8]) for r in rows}
tb = pd.DataFrame([[f'{i.left:.0%} to {i.right:.0%}']+[r1(t.loc[i, g]) for g in GUNS]+[int(n.loc[i, g]) for g in GUNS] for i in t.index], columns=['Rivet-equivalent aim']+[g+', s' for g in GUNS]+[g+', credits' for g in GUNS])
sheet('3 Weapons', 'T5: the raw averages mislead, the like-for-like ones do not', pd.DataFrame(rows, columns=['gun', 'dashboard average, s', 'raw ratio to Rivet', '% of its credits by regulars', 'like for like, matched on aim', 'like for like, same card', 'same card, 90% range', 'pairs', 'like for like, model']),
      'Dashboard = all credits from 1-1, both builds, house card in. That is how 160 and 103 come about. 48 of the Spike Rifle credits are the house card.',
      'Matched on aim = credits sorted by how well the player was hitting (converted to Rivet Gun terms so the wide reticle gets no credit), then averaged with the same weights for every gun. Same card = the same person within four credits of each other.', tb)

# ---- 4 hits to kill
def htk(C): return [[b_['name'], g]+[hits_to_kill(C, g, i, p) for p in (1, 2)] for i, b_ in enumerate(C['E']) for g in GUNS]
V10 = [('X', 'coop_enemy_hp_scalar', None, 1.0), ('X', 'heart_crate_wave', None, 2), ('X', 'heart_crate_hearts', None, 5), ('W', 'Barn Broom', 'damage', 5), ('E', 'Husk Beetle', 'hp', 21), ('V', '3-1', None, 50)]
N = change(C92, V10); SP12 = change(C92, [('W', 'Spike Rifle', 'damage', 12)])
a = [htk(C) for C in (C91, C92, SP12, N)]
H = pd.DataFrame([z[0][:2]+[z[k][j] for k in range(4) for j in (2, 3)] for z in zip(*a)], columns=['bug', 'gun']+[f'{v}, {p}' for v in ('v0.91', 'v0.92', 'v0.92 with Spike at 12', 'v1.0') for p in ('solo', 'two-player')])
sheet('4 Hits to kill', 'Why some changes do nothing and others do a lot', H, 'Damage is in whole numbers, so a change only matters when it changes the count of hits. Broom 8 to 7 in June changed only the Queen, which no paying customer fights for long. Spike 16 to 12 changes only the Queen solo, but doubles the hits on every Weevil with two players.',
      'The two-player HP scalar: at 1.5 and at 1.3 a Weevil takes three Rivet hits against two solo. 1.1 still rounds to 11 HP and three hits. It has to come down to 1.0 to give the hit back.')

# ---- 5 two-player
bt = x.groupby(['weapon', 'band', 'players_at_start'], observed=True).length_s.agg(['mean', 'size']).unstack(); rows = []
for g in GUNS:
    z = bt.loc[g].dropna(); q = z['size'].sum(axis=1); rr = bf[bf.weapon == g].groupby('players_at_start').length_s.mean()
    rows.append([g, r1(rr[1]), r1(rr[2]), r2(rr[2]/rr[1]), r2((z['mean'][2]*q).sum()/(z['mean'][1]*q).sum()), r2(L92['all']['T6'][g])])
J['two'] = {r[0]: dict(raw=r[3], aim=r[4], model=r[5]) for r in rows}
sheet('5 Two-player', 'T6: length per player, paired against solo, same gun', pd.DataFrame(rows, columns=['gun', 'solo, s', 'paired, s', 'raw ratio', 'like for like, matched on aim', 'like for like, model']), 'The raw ratio is pulled down because newcomers play in pairs and regulars play alone.',
      pd.DataFrame([[k, pct((bf[bf.grp == k].players_at_start == 2).mean())] for k in GROUPS], columns=["player's credit number", '% of starts with two players']))

# ---- 6 coming back
cards = paid[paid.card_id.notna()]; f1 = cards[cards.nth == 1].set_index('card_id'); lt = cards[cards.nth > 1].merge(f1[['d']].rename(columns={'d': 'd1'}), left_on='card_id', right_index=True); gap = (lt.d-lt.d1).dt.days
f1['back'] = f1.index.isin(lt[(gap >= 1) & (gap <= 7)].card_id); e = f1[f1.d <= '2026-06-21']; e = e.assign(b=pd.cut(e.length_s, [0, 60, 90, 120, 500], labels=['under 60 s', '60 to 90 s', '90 to 120 s', 'over 120 s']))
ret = e.groupby('b', observed=True).back.agg(['size', 'mean']); J['ret'] = {k: [int(v['size']), pct(v['mean'])] for k, v in ret.iterrows()}
import statsmodels.api as sm_
X = sm_.add_constant(pd.DataFrame({'minutes on first credit': e.length_s/60, 'aim on first credit': e.hits/e.shots, 'two-player': (e.players_at_start == 2)*1., 'Flatland': (e.site == 'FF')*1.}).astype(float)); lg = sm_.Logit(e.back.astype(float), X).fit(disp=0)
J['ret_or'] = float(np.exp(lg.params.iloc[1])); bs = e[e.d >= '2026-06-08']; J['ret_site'] = {k: [int(len(v)), pct(v.back.mean())] for k, v in e.groupby('site')}; J['ret_all'] = [len(e), pct(e.back.mean())]
ffc = paid[(paid.site == 'FF') & paid.card_id.notna()].copy(); fd = ffc.groupby('card_id').d.transform('min'); ffc['kind'] = np.where(ffc.d == fd, 'first day on the game', 'a later day')
grow = ffc.groupby(['kind', 'week']).size().unstack(); grow.loc['cards on their first day'] = ffc[ffc.nth == 1].groupby('week').size(); grow = grow.reset_index().rename(columns={'kind': 'credits from cards on', 1: 'week 1', 2: 'week 2', 3: 'week 3', 4: 'week 4'}); J['grow'] = grow.values.tolist()
sheet('6 Coming back', 'New cards seen again on another day within 7 days, by length of their first credit', pd.DataFrame([[k, v[0], v[1]] for k, v in J['ret'].items()], columns=['first credit', 'new cards', '% back within 7 days']),
      'Cards first seen June 1 to 21, so each had seven days to return. Cash and bank-tap customers cannot be followed.', pd.DataFrame([[k, v[0], v[1]] for k, v in J['ret_site'].items()], columns=['site', 'new cards', '% back within 7 days']),
      pd.DataFrame([[i, r2(np.exp(lg.params[i])), round(float(lg.pvalues[i]), 4)] for i in X.columns[1:]], columns=['logistic regression', 'odds multiplier', 'p value']), 'Length still counts after allowing for aim, so this is not only good players sticking around. It is a link, not proof: I do not forecast return visits from it.',
      'Flatland is growing on people coming back, not on new faces. Paid credits there by week:', grow)

# ---- 7 the line
root = {}
for i_, k_ in zip(paid.credit_id, paid.continue_of): root[i_] = root.get(k_, k_) if k_ == k_ else i_
vis = paid.assign(root=paid.credit_id.map(root)).groupby('root').agg(site=('site', 'first'), L=('length_s', 'sum')); J['visits'] = {s_: [len(z_), int((z_ > 300).sum()), int((z_ > 480).sum()), float(z_.max())] for s_, z_ in vis.groupby('site').L}
pk = lambda z: (z.t.dt.dayofweek.isin([4, 5]) & z.t.dt.hour.between(17, 20)); ff = paid[paid.site == 'FF']; busy = []
for s in ('FF', 'TT', 'PC'):
    z = paid[paid.site == s].sort_values('t'); iv = []
    for a_, b_ in zip(z.t, z.t+pd.to_timedelta(z.length_s+10, unit='s')):
        if iv and a_ <= iv[-1][1]: iv[-1][1] = max(iv[-1][1], b_)
        else: iv.append([a_, b_])
    for day in z.d.unique():
        for h in range(10, 24):
            h0 = day+pd.Timedelta(hours=h); h1 = h0+pd.Timedelta(hours=1); busy.append([s, h0, sum(max(0, (min(b_, h1)-max(a_, h0)).total_seconds()) for a_, b_ in iv if b_ > h0 and a_ < h1)/3600])
busy = pd.DataFrame(busy, columns=['site', 't', 'busy']); busy['peak'] = pk(busy)
op = {'FF': {0: (11, 21), 1: (11, 21), 2: (11, 21), 3: (11, 21), 4: (11, 23), 5: (10, 23), 6: (12, 20)}, 'TT': {1: (16, 24), 2: (16, 24), 3: (16, 24), 4: (15, 24), 5: (15, 24), 6: (14, 20)}, 'PC': {k: (12, 22) for k in range(7)}}
busy['open'] = [op[s].get(t_.dayofweek, (0, 0))[0] <= t_.hour < op[s].get(t_.dayofweek, (0, 0))[1] for s, t_ in zip(busy.site, busy.t)]; bo = busy[busy.open]
rows = [['Flatland, Fri and Sat 5 to 9 pm', 8, pct(bo[(bo.site == 'FF') & bo.peak].busy.mean()), r1(pk(ff).sum()/4)], ['Flatland, the rest of the week', 73-8, pct(bo[(bo.site == 'FF') & ~bo.peak].busy.mean()), r1((~pk(ff)).sum()/4)]]+[[nm, hrs, pct(bo[bo.site == s].busy.mean()), r1((paid.site == s).sum()/4)] for s, nm, hrs in (('TT', 'Tilted Token, all hours', 48), ('PC', 'Post Rock Cinema, all hours', 70))]
J['busy'] = rows; J['peak_extra'] = pk(ff).sum()/4/3
sheet('7 The line', 'How often a cabinet is in use', pd.DataFrame(rows, columns=['where and when', 'open hours a week', '% of the time somebody is playing', 'paid credits a week']), f'A quarter shorter games can add at most a third more credits, and only while there is a line. That is {pk(ff).sum()/4:.0f} credits a week at Flatland, so at most {pk(ff).sum()/12:.0f} more, or ${pk(ff).sum()/12*1.25:.0f} a week, against average weekly takings there of ${meter[meter.site=="FF"]["takings $"].sum()/4:.0f}.',
      f'Ten seconds for prompts is allowed after each credit. Flatland credits over 5 minutes: {int((ff.length_s>300).sum())} in the month, {int(((ff.length_s>300)&(ff.weapon=="Barn Broom")).sum())} on the Barn Broom. Cinema: {int(((paid.site=="PC")&(paid.length_s>300)).sum())}, all {int(((paid.site=="PC")&(paid.length_s>300)&(paid.weapon=="Barn Broom")).sum())} on the Barn Broom.',
      'How long one player stays on, continues added together:', pd.DataFrame([[k_]+v_ for k_, v_ in J['visits'].items()], columns=['site', 'plays', 'over 5 min', 'over 8 min', 'longest, s']))
for s in ('FF', 'TT', 'PC'): z = paid[paid.site == s]; J['long_'+s] = [len(z), int((z.length_s > 300).sum()), int(((z.length_s > 300) & (z.weapon == 'Barn Broom')).sum()), float(z.length_s.max())]

# ---- 8 Bradley's setting
tt = paid[paid.site == 'TT']; a_, b_ = tt[(tt.build == .92) & (tt.setting == 3)], tt[tt.setting == 5]; rows = []
for nm, f in (('credits', len), ('credits per open day', lambda z: r1(len(z)/z.d.nunique())), ('median first credit, s', lambda z: r1(z[z.nth == 1].length_s.median())), ('first credits under 60 s, %', lambda z: pct((z[z.nth == 1].length_s < 60).mean())), ('average credit, s', lambda z: r1(z.length_s.mean())), ('regulars 90th percentile, s', lambda z: r1(z[z.fresh & (z.grp == '10+')].length_s.quantile(.9))), ("regulars' credits behind that", lambda z: int((z.fresh & (z.grp == '10+')).sum())), ('credits of 5 minutes or more', lambda z: int((z.length_s >= 300).sum()))): rows.append([nm, f(a_), f(b_)])
J['tt'] = {r[0]: r[1:] for r in rows}; wk = paid.groupby(['site', 'week']).size().unstack(); J['weeks'] = {s: [int(v) for v in wk.loc[s]] for s in wk.index}; lg_ = paid[paid.length_s > 300].groupby(['site', 'weapon']).size().unstack(fill_value=0).reindex(columns=GUNS, fill_value=0); J['longgun'] = {s: [int(v) for v in lg_.loc[s]] for s in lg_.index}
tc = paid[(paid.site == 'TT') & paid.card_id.notna()].sort_values(['card_id', 't']); tc['end'] = tc.t+pd.to_timedelta(tc.length_s, unit='s'); tc['sit'] = ((tc.t-tc.groupby('card_id').end.shift()).dt.total_seconds().fillna(1e9) > 60).cumsum()
sit = tc.groupby('sit').agg(card=('card_id', 'first'), a=('t', 'min'), b=('end', 'max'), n=('t', 'size')); sit['m'] = (sit.b-sit.a).dt.total_seconds()/60; lg5 = sit[sit.m > 5]
hold = pd.DataFrame([['sittings in June', len(sit)], ['over 5 minutes', len(lg5)], ['... of those, made of one credit', int((lg5.n == 1).sum())], ['... of those, made of two or more credits', int((lg5.n > 1).sum())], ['cards with a sitting over 5 minutes', lg5.card.nunique()], ['longest sitting, minutes', r1(sit.m.max())]], columns=['Tilted Token', 'count']); J['hold'] = hold.values.tolist()
sheet('8 Setting 5', 'The Tilted Token before and after June 17', pd.DataFrame(rows, columns=['measure', 'setting 3, June 9 to 16', 'setting 5, June 17 to 28']), 'Seven open days before, eleven after, with different weekdays in each, so credits per day is not a clean comparison. The weekly counts below are.', wk.reset_index().rename(columns={k: f'week {k}' for k in (1, 2, 3, 4)}), 'Paid credits over five minutes in June, by gun:', lg_.reset_index(),
      'Who holds the cabinet at the Tilted Token: goes on the same card started within a minute of the last one ending count as one sitting.', hold)

# ---- 9 fit
B = Crowd(c, c.base); K1 = Crowd(c, (c.build == .91) & ~c.house, cont=B.cont); K5 = Crowd(c, c.setting == 5, cont=B.cont); rows = []
for nm, K, C, st, m in (('v0.92, setting 3 (fitted here)', B, C92, 3, c.base), ('v0.91, week 1 (not used in the fit)', K1, C91, 3, (c.build == .91) & ~c.house), ('Setting 5, Tilted Token (not used in the fit)', K5, C92, 5, c.setting == 5)):
    o = read_targets(c[m].length_s, c[m].grp, c[m].fresh); z = targets(K.replay(C, st, 40)); rows += [[nm, 'June log']+[r1(o[k]) if o[k] == o[k] else None for k in o], [nm, 'model']+[r1(z[k]) if z[k] == z[k] else None for k in z]]
J['fit'] = rows; q = ww[ww.credit_id.isin(base.credit_id)].copy(); gi = q.weapon.map(GUNS.index).values
AL = Crowd(c.assign(fresh=True), c.base, aim=B.aim, cont=B.cont); where = pd.Series(range(len(AL.x)), index=AL.x.credit_id); qi = q.credit_id.map(where).values; var = []     # aim of every June credit, drawn from what its shots say
for gv, tg, nm in ((3, 0, 'USED: oldest bug first, acquire starts after a reload'), (1, 0, 'oldest bug first, acquire overlaps the reload'), (3, 1, 'soonest strike first, acquire starts after a reload')):
    seed(5); rn = np.random.default_rng(5); l = 0
    for _ in range(12):
        p_ = GRID[(AL.cum < rn.random((len(AL.cum), 1))).sum(1).clip(max=len(GRID)-1)][qi]
        l = l+play_waves(build(C92, gapvar=gv, target=tg), q.wave.map(WI), q.players, (q.seat == 'P2')*1, q.hearts_in, gi, to_gun(p_, gi), acquire(p_), 1)[0]/12
    g_ = q.assign(l=l).groupby('weapon')[['l', 'hearts_lost']].mean(); var.append([nm]+[r2(g_.l[g]/g_.hearts_lost[g]) for g in GUNS])
rng = np.random.default_rng(3); ck = []
for g, i, p, s, h in (('Rivet Gun', 3, 1, 0, 5), ('Barn Broom', 9, 1, 0, 6), ('Spike Rifle', 12, 2, 1, 4), ('Arc Welder', 6, 1, 0, 8), ('Rivet Gun', 10, 1, 0, 7)):
    a_ = np.mean([lane_py(C92, i, p, s, h, g, .5, 30, rng) for _ in range(6000)], axis=0); l, dd, _ = play_waves(build(C92), [i], [p], [s], [h], [GUNS.index(g)], [.5], [30], 60000); ck.append([g, WAVES[i], p, r2(a_[0]), r2(l[0]), pct(a_[1]), pct(dd[0])])
sheet('9 Model fit', 'The replay model against June', pd.DataFrame(rows, columns=['crowd', 'source', 'T1, s', 'T2, %', 'T3, s', 'T4, s']), 'Two things were left out of the fitting on purpose, week 1 and Bradley\'s setting 5, and the model lands on both.',
      'Where r7 is silent I tried the alternatives against the logs. Ratio of hearts lost per wave, model over June; 1.00 is perfect:', pd.DataFrame(var, columns=['reading of the rules']+GUNS),
      f'Fitted values: acquire time {ACQ[0]:.0f} frames at 47% Rivet aim, falling as aim improves ({acquire(.37):.0f} at 37%, {acquire(.56):.0f} at 56%, {acquire(.66):.0f} at 66%). Matthew\'s ballpark was 41, 33, 27, 23. The odds of being on target rise in proportion to reticle radius from gun to gun.',
      pd.DataFrame([[k, pct(1/(1+math.exp(-v[0]))), r2(v[1])] for k, v in B.aim.items()], columns=["player's credit number", 'typical Rivet aim, %', 'spread (log-odds)']), 'The lane engine was also written a second time in plain Python, and checked against the C version:', pd.DataFrame(ck, columns=['gun', 'wave', 'players', 'hearts lost, Python', 'hearts lost, C', 'credit ends %, Python', 'credit ends %, C']))

# ---- 10 steps and alternatives
B4 = Crowd(c, c.base & (c.week == 4), cont=B.cont); B3 = Crowd(c, c.base & (c.week == 3), cont=B.cont)
def score(nm, C, setting=3, reps=30):
    o = B.replay(C, setting, reps, 77); t_ = targets(o); L = like_for_like(B, C, 6, 8, setting)['all']; f = o[o.seq == 0]; g = f[f.grp == '10+'].length_s
    return [nm, r1(t_['T1']), r1(t_['T2']), r1(t_['T3']), r1(t_['T4'])]+[r2(L['T5'][k]) for k in GUNS[1:]]+[r2(min(L['T6'].values())), r1(g.median()), pct((g > 300).mean())]
COL = ['build', 'T1, s', 'T2, %', 'T3, s', 'T4, s', 'T5 Broom', 'T5 Spike', 'T5 Arc', 'T6 lowest gun', 'regulars median, s', 'regulars over 5 min, %']
TGT = ['TARGET', '120 or more', '10 or less', '95 to 115', '240 or less', '0.90 to 1.10', '0.90 to 1.10', '0.90 to 1.10', '0.90 or more', '', '']
NAMES = ['two-player HP scalar 1.5 to 1.0', 'crate moves from wave 5 to wave 2', 'crate holds 5 hearts, not 1', 'Barn Broom damage 7 to 5', 'Husk Beetle HP 18 to 21', 'wave 3-1 spacing 100 to 50']
steps = [score('v0.92 as it stands', C92)]+[score('+ '+NAMES[i], change(C92, V10[:i+1])) for i in range(6)]; J['steps'] = steps
drop = [score('v1.0', N)]+[score('without: '+NAMES[i], change(C92, V10[:i]+V10[i+1:])) for i in range(6)]; J['drop'] = drop
alt = [score('v0.92 + Spike damage 16 to 12 (Robert 1)', SP12), score('v0.92 on setting 4 (Robert 3)', C92, 4), score('v0.92 on setting 5 (Bradley)', C92, 5), score('v0.92 on setting 2', C92, 2), score('v1.0 on setting 4', N, 4), score('v1.0 on setting 5', N, 5), score('v1.0 on setting 2', N, 2),
       score('Rejected A: scalar 1.0, Weevil 5 HP, Husk 21, Borer 56 HP, Spike interval 28, 3-2 at 48', change(C92, [V10[0], ('E', 'Weevil', 'hp', 5), V10[4], ('E', 'Borer', 'hp', 56), ('W', 'Spike Rifle', 'interval_frames', 28), ('V', '3-2', None, 48)])),
       score('Rejected B: same, Borer 32 HP, 3-2 at 60', change(C92, [V10[0], ('E', 'Weevil', 'hp', 5), V10[4], ('E', 'Borer', 'hp', 32), ('W', 'Spike Rifle', 'interval_frames', 28), ('V', '3-2', None, 60)])),
       score('Rejected C: v1.0 without the Broom and Husk changes, Sharpshooter capped at 2 a stage', change(C92, V10[:3]+[V10[5], ('X', 'sharpshooter_max_per_stage', None, 2)]))]; J['alt'] = {r[0]: r[1:] for r in alt}
bots = []
for nm, p, a_ in (('First go', .37, 41), ('Five goes in', .47, 33), ('Regular', .56, 27), ('Matthew', .66, 23), ('House-card tech', .72, 21)):
    for C, v in ((C92, 'v0.92'), (change(C92, [V10[0], ('E', 'Weevil', 'hp', 5), V10[4], ('E', 'Borer', 'hp', 56), ('W', 'Spike Rifle', 'interval_frames', 28), ('V', '3-2', None, 48)]), 'Rejected A'), (N, 'v1.0')):
        seed(9); bots.append([nm, v]+[r1(k) for k in np.percentile(play_solo(C, p, a_, 0)[:, 0], [10, 50, 90])])
J['bots'] = bots
sheet('10 Steps', 'What each change does, and what else was tried', pd.DataFrame([TGT]+steps, columns=COL), 'Taking one change back out of v1.0 at a time:', pd.DataFrame([TGT]+drop, columns=COL), 'Requests and alternatives:', pd.DataFrame([TGT]+alt, columns=COL),
      'Several thousand combinations of up to six cells were tried by guided search, then the best by hand. Rejected A also comes out at or near every target on paper, but it does it with a wall at wave 3-2. In the soak-test bots below, Matthew and the house-card tech both stop within a few seconds of four minutes whatever they do. In v1.0 wave 3-1 is a gate, but a good player can get through it.', pd.DataFrame(bots, columns=['bot, solo Rivet Gun', 'build', '10th pct, s', 'median, s', '90th pct, s']))

# ---- 11 neighbours
sw = []
for i, vals in enumerate(([1.0, 1.1, 1.2, 1.3, 1.5], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6, 8], [4, 5, 6, 7], [18, 20, 21, 22, 24], [40, 46, 48, 50, 52, 54, 60, 70, 80])):
    for v in vals: k = V10[i]; sw.append([('two-player HP scalar', 'crate wave', 'crate hearts', 'Barn Broom damage', 'Husk Beetle HP', 'wave 3-1 spacing')[i], v, 'chosen' if v == k[3] else '']+score('', change(C92, V10[:i]+[(*k[:3], v)]+V10[i+1:]), reps=20)[1:])
sheet('11 Neighbours', 'v1.0 with one cell moved, to show the chosen values are not lucky ones', pd.DataFrame(sw, columns=['cell', 'value', '']+COL[1:]))

# ---- 12 forecast
def july(K_list, C, n, seed0, rng, cards_):
    """n pretend Julys: which week of June the crowd resembles, sample size, and the acquire time all vary"""
    res = []
    for k in range(n):
        j = k % len(K_list); K = K_list[j]; M.ACQ[:] = [rng.normal(35, 1.2), rng.normal(-2.1, .25)]; z = K.replay(C, 3, 1, seed0+k); nm = pd.unique(pd.Series(cards_[j])); mul = dict(zip(nm, rng.poisson(1, len(nm))))
        rate = np.array([lam[g] for g in K.grp])*(1 if j == 0 else 1409*2/len(K.x)/1.5); wt = np.array([mul[a_] for a_ in cards_[j]])*rate; t_ = targets(z.loc[z.index.repeat(np.floor(wt[z.row.values]+rng.random(len(z))).astype(int))]); res.append(list(t_.values()))
    M.ACQ[:] = [35.0, -2.1]; return np.array(res)
o = B.replay(N, 3, 60, 77); o0 = B.replay(C92, 3, 60, 77); pt = targets(o); L = like_for_like(B, N, 12); J['fc'] = {k: float(v) for k, v in pt.items()}; J['LFL'] = L; J['LFL92'] = like_for_like(B, C92, 12)
rng = np.random.default_rng(11); dr, keep = [], list(ACQ); lam = {'1': .71, '2-4': .75, '5-9': .8, '10+': 1.05, 'nocard': .7}; card = [K.x.card_id.fillna(K.x.credit_id.astype(str)).values for K in (B, B3, B4)]; boot = []
for k in range(900):
    j = k % 3; K = (B, B3, B4)[j]; fixed = k >= 600
    if fixed: j, K = 0, B; M.ACQ[:] = keep
    else: M.ACQ[:] = [rng.normal(35, 1.2), rng.normal(-2.1, .25)]
    z = K.replay(N, 3, 1, 1000+k); u = pd.Series(card[j]); nm = u.unique(); mul = dict(zip(nm, rng.poisson(1, len(nm)))); rate = np.array([lam[g] for g in K.grp])*(1 if j == 0 else 1409*2/len(K.x)/1.5)
    wt = np.array([mul[a_] for a_ in card[j]])*rate; r_ = np.floor(wt[z.row.values]+rng.random(len(z))).astype(int); y = z.loc[z.index.repeat(r_)]; t_ = targets(y); g = y[(y.seq == 0) & (y.grp == '10+')].length_s; n_ = y[(y.seq == 0) & (y.grp == '1')].length_s
    (boot if fixed else dr).append([t_['T1'], t_['T2'], t_['T3'], t_['T4'], len(n_), len(g), len(y)])
gate = []
for sp in (40, 46, 50, 54, 60, 100):
    C = change(C92, V10[:5]+[('V', '3-1', None, sp)]); q_ = july((B, B3, B4), C, 450, 1000, np.random.default_rng(11), card); z = B.replay(C, 3, 40, 77); z = z[(z.seq == 0) & (z.grp == '10+')]
    gate.append([sp, 'chosen' if sp == 50 else '', pct((z.lw == 10).mean()), pct((z.lw > 10).mean()), r1(z.length_s.quantile(.9)), *[int(round(v)) for v in np.percentile(q_[:, 3], [10, 90])], int(round(100*(q_[:, 3] <= 240).mean()))])
J['gate'] = gate; M.ACQ[:] = keep
readings = []
for kw, nm in ((dict(), 'USED'), (dict(gapvar=1), 'acquire overlaps the reload'), (dict(target=1), 'soonest strike first'), (dict(acqdist=1), 'acquire time on a bell curve')):
    for v, C in (('v0.92', C92), ('v1.0', N)): readings.append([nm, v]+[r1(k_) for k_ in targets(B.replay(C, 3, 40, 77, **kw)).values()])
J['readings'] = readings
M.ACQ[:] = keep; dr = np.array(dr); boot = np.array(boot); lo, hi = np.percentile(dr, [10, 90], axis=0); se_lo, se_hi = np.percentile(boot, [5, 95], axis=0)
ok = [(dr[:, 0] >= 120).mean(), (dr[:, 1] <= 10).mean(), ((dr[:, 2] >= 95) & (dr[:, 2] <= 115)).mean(), (dr[:, 3] <= 240).mean()]
M_ = []
for k in range(40):
    M.ACQ[:] = [rng.normal(35, 1.2), rng.normal(-2.1, .25)]; l_ = like_for_like(B, N, 2, 300+k)['all']; M_.append([l_['T5'][g] for g in GUNS[1:]]+[min(l_['T6'].values())])
M.ACQ[:] = keep; mlo, mhi = np.percentile(M_, [10, 90], axis=0); lf = L['all']; t6 = min(lf['T6'].values())
rows = [['T1', 'first credit, median, s', '120 or more', r1(J['june']['T1']), r1(pt['T1']), f'{lo[0]:.0f} to {hi[0]:.0f}', pct(ok[0])], ['T2', 'first credits under 60 s, %', '10 or less', r1(J['june']['T2']), r1(pt['T2']), f'{lo[1]:.1f} to {hi[1]:.1f}', pct(ok[1])],
        ['T3', 'all credits, average, s', '95 to 115', r1(J['june']['T3']), r1(pt['T3']), f'{lo[2]:.0f} to {hi[2]:.0f}', pct(ok[2])], ['T4', 'regulars, 90th percentile, s', '240 or less', r1(J['june']['T4']), r1(pt['T4']), f'{lo[3]:.0f} to {hi[3]:.0f}', pct(ok[3])]]
for i, g in enumerate(GUNS[1:]):
    m0, m1 = J['LFL92']['all']['T5'][g], lf['T5'][g]; alt_ = [m1]+[m1*J['guns'][g][k_]/m0 for k_ in ('aim', 'card')]; J.setdefault('t5rng', {})[g] = [r2(min(alt_)), r2(max(alt_))]
    rows.append(['T5', g+' against Rivet', '0.90 to 1.10', r2(m0), r2(m1), f'{min(alt_):.2f} to {max(alt_):.2f}', 'likely, Broom least sure' if g == 'Barn Broom' else 'likely'])
rows.append(['T6', 'paired against solo, lowest gun', '0.90 or more', r2(min(J['LFL92']['all']['T6'].values())), r2(t6), f"{min(J['LFL']['all']['T6'][g]*min(1, J['two'][g]['aim']/J['two'][g]['model']) for g in GUNS):.2f} or more", 'near certain']); J['range'] = rows; J['joint'] = pct(((dr[:, 0] >= 120) & (dr[:, 1] <= 10) & (dr[:, 2] >= 95) & (dr[:, 2] <= 115) & (dr[:, 3] <= 240)).mean()); J['t4p'] = [pct((dr[:, 3] <= v).mean()) for v in (240, 270, 300)]; f9 = o[(o.seq == 0) & (o.grp == '10+')]; f8 = o0[(o0.seq == 0) & (o0.grp == '10+')]; J['end31'] = [pct((f8.lw == 10).mean()), pct((f9.lw == 10).mean()), pct((f9.lw > 10).mean())]
sw_ = B.g.copy(); B.g = np.where((B.g == 1) & (B.grp == '10+'), 2, B.g); ts = targets(B.replay(N, 3, 40)); B.g = sw_; J['switch'] = {k: float(v) for k, v in ts.items()}; J['new31'] = [pct((f[(f.seq == 0) & (f.grp == '1')].lw >= 10).mean()) for f in (o0, o)]
J['boot'] = [list(map(float, se_lo)), list(map(float, se_hi)), list(map(float, np.median(boot, axis=0)))]
def cut(f, B_=B):
    n_ = f[f.grp == '1'].length_s; g = f[f.grp == '10+'].length_s; return [r1(n_.median()), pct((n_ < 60).mean()), r1(f.length_s.mean()), r1(g.median()), r1(g.quantile(.9)), pct((g > 300).mean()), pct((f.length_s > 300).mean())]
f0, f1_ = o0[o0.seq == 0], o[o.seq == 0]; sites = B.x.site.values; ng = []
for nm, s in (('all three cabinets', None), ('Flatland', 'FF'), ('Tilted Token', 'TT'), ('Post Rock Cinema', 'PC')):
    for v, f in (('v0.92', f0), ('v1.0', f1_)): ng.append([nm, v]+cut(f if s is None else f[sites[f.row.values] == s]))
for g in GUNS:
    for v, f in (('v0.92', f0), ('v1.0', f1_)): ng.append([g+' players', v]+cut(f[f.g == GUNS.index(g)]))
for p in (1, 2):
    for v, f in (('v0.92', f0), ('v1.0', f1_)): ng.append([('solo', 'two-player')[p-1]+' starts', v]+cut(f[f.players == p]))
J['cuts'] = ng
cr = [[nm, r1(K.replay(C92, 3, 30).length_s.mean()), *[r1(v) for v in targets(K.replay(N, 3, 30)).values()]] for nm, K in (('June 8 to 28', B), ('week 3 only', B3), ('week 4 only', B4))]; J['crowds'] = cr
PK = Crowd(c, c.base & (c.site == 'FF') & pk(c), cont=B.cont); pk_ = []
for C in (C92, N): z = PK.replay(C, 3, 60); s_ = z.groupby(['rep', 'start', 'seat']).length_s.sum().groupby(['rep', 'start']).max()+10; pk_.append([s_.mean(), len(z)/len(s_), len(z)/(s_.sum()/3600)])
J['peak'] = [[float(q_) for q_ in z] for z in pk_]; J['cps'] = [len(o0)/len(f0), len(o)/len(f1_)]
nc = []
for v, f in (('v0.92', o0), ('v1.0', o)):
    n1 = f[(f.seq == 0) & (f.grp == '1')]
    for p in (1, 2): z = n1[n1.players == p]; nc.append([('alone', 'in a pair')[p-1], v, pct(len(z)/len(n1)), r1(z.length_s.median()), pct((z.length_s < 60).mean()), pct((z.lw >= 5).mean())])
newcut = pd.DataFrame(nc, columns=['first credit', 'build', '% of first credits', 'median, s', 'under 60 s, %', '% reaching stage 2']); J['newcut'] = nc
J['long'] = [[pct((f.length_s > t_).mean()) for t_ in (300, 360, 420)] for f in (o0, o)]
bygrp = pd.DataFrame([[k]+[r2(J[l_][k]['T5'][g]) for l_ in ('LFL92', 'LFL') for g in GUNS[1:]] for k in ['all', '1', '2-4', '5-9', '10+', 'nocard']], columns=["player's credit number"]+[f'{v} {g}' for v in ('v0.92', 'v1.0') for g in GUNS[1:]])
sheet('12 Forecast', 'Where v1.0 should land', pd.DataFrame(rows, columns=['target', 'measure', 'pass mark', 'June', 'v1.0 forecast', '8-in-10 range for July', 'chance of passing, %']),
      'T5 and T6 June figures here are the model\'s, so they compare like with like; sheets 3 and 5 have the log figures. The range covers July\'s sample size, which week of June the crowd resembles, and uncertainty in acquire time. It does not cover people changing guns or habits. T5 and T6 ranges come from a different question, how far the model and the June logs disagree: each v1.0 figure is also shifted by the June gap between the model and the two log methods on sheet 3 (one log method on sheet 5).',
      'T4 is the weak one. It turns on wave 3-1, because about one regular in ten gets past it and the target is read at the top tenth. What the spacing of that wave does to it:', pd.DataFrame(gate, columns=['wave 3-1 spacing', '', '% of regulars ending in 3-1', '% of regulars past 3-1', 'T4 on the June crowd, s', 'T4 low end (1 in 10)', 'T4 high end (1 in 10)', 'chance T4 passes, %']),
      'The same forecast if players behave differently from the reading I used (sheet 9). T1 to T3 hold. T4 does not, so treat its chance as an upper figure:', pd.DataFrame(readings, columns=['reading of the rules', 'build', 'T1, s', 'T2, %', 'T3, s', 'T4, s']),
      'First credits only, alone or in pairs:', newcut,
      pd.DataFrame(ng, columns=['cut', 'build', 'first credit median, s', 'first credits under 60 s, %', 'average from 1-1, s', 'regulars median, s', 'regulars 90th pct, s', 'regulars over 5 min, %', 'all starts over 5 min, %']), f"Chance of T1 to T4 all passing together: {J['joint']:.0f}%. Regulars whose credit ends in wave 3-1: {J['end31'][0]:.0f}% on v0.92, {J['end31'][1]:.0f}% on v1.0, with {J['end31'][2]:.0f}% getting past it. If every regular now on the Barn Broom moved to the Spike Rifle, T4 would be {J['switch']['T4']:.0f} s and T3 {J['switch']['T3']:.0f} s.", 'T3 creeps up as the crowd matures, because regulars last longer. v1.0 on different crowds:', pd.DataFrame(cr, columns=['crowd', 'v0.92 T3, s', 'v1.0 T1, s', 'v1.0 T2, %', 'v1.0 T3, s', 'v1.0 T4, s']),
      'T5 by experience. Over the whole crowd every gun passes, but the Spike Rifle still suits good players better than beginners:', bygrp, f'Flatland peak hours: time per visit {pk_[0][0]:.0f} s on v0.92 and {pk_[1][0]:.0f} s on v1.0; paid credits per hour of play {pk_[0][2]:.1f} and {pk_[1][2]:.1f}. Credits per visit overall {J["cps"][0]:.2f} and {J["cps"][1]:.2f}.')

# ---- 13 July
b_ = J['boot']
jl = pd.DataFrame([['T1 first credit, median', '120 s or more', f'{b_[0][0]:.0f} to {b_[1][0]:.0f} s', int(b_[2][4])], ['T2 first credits under 60 s', '10% or fewer', f'{b_[0][1]:.1f} to {b_[1][1]:.1f}%', int(b_[2][4])], ['T3 average', '95 to 115 s', f'{b_[0][2]:.0f} to {b_[1][2]:.0f} s', int(b_[2][6])], ['T4 regulars 90th percentile', '240 s or less', f'{b_[0][3]:.0f} to {b_[1][3]:.0f} s', int(b_[2][5])]], columns=['target', 'pass mark', 'range from luck alone, 9 in 10', 'credits behind it'])
sheet('13 July test', 'How much two weeks can tell us', jl, 'T5 and T6 are read on matched credits, as on sheets 3 and 5. June gave 119 to 144 same-card pairs per gun in three weeks and a range of about 7 to 9% either way. Two weeks will be wider, so a ratio counts as a miss only when its whole range is outside the band.', 'Range from luck alone: what two weeks of July would show nine times in ten if v1.0 plays exactly as forecast.', 'Expected counts assume July runs at the week 4 rate on all three cabinets at setting 3.', 'A card is new in July only if it is not in the June log. Return visits can be read only for cards first seen July 13 to 19, the ones with seven days left to come back.')
tg = list(range(0, 481, 5)); J['curve'] = dict(t=tg, **{f'{k}_{v}': [pct((f[(f.seq == 0) & (f.grp == k)].length_s > t_).mean()) for t_ in tg] for k in ('1', '10+') for v, f in (('old', o0), ('new', o))}, **{f'{k}_log': [pct((bf[bf.grp == k].length_s > t_).mean()) for t_ in tg] for k in ('1', '10+')})
json.dump(J, open(os.path.join(os.environ.get('NS_JSON', M.HERE), 'numbers.json'), 'w'), indent=1, default=float)
import build_book; build_book.write(SHEETS, OUT)
