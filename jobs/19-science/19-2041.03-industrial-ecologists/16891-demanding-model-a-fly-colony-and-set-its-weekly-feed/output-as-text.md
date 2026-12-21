# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## colony\_model.py

[Open the file](output/colony_model.py) · Python code, 18 KB

```
#!/usr/bin/env python3
"""
Sherman Creek Bioconversion - colony model, risk run (ticket SCB-1187)

What it does
  Reads every input from the model workbook (sheets Inputs, Plan, Log, Room temp),
  runs the same day-by-day colony calculation as the workbook's Model sheet a few
  thousand times with the uncertain things varied, and writes
     - the likely / cautious / high feed capacity for every week
     - the chance of never tripping the default clause, for the commitments on
       the Inputs sheet and for every other set of three numbers
  to a new Excel file. The model workbook itself is never changed.

How to run
  1. Change what you want in SCB-1187_colony_model.xlsx, save it and close it.
  2. python colony_model.py
     (needs Python 3 with numpy, pandas, scipy and openpyxl; well under a minute)
  3. Open SCB-1187_risk_results.xlsx.

  python colony_model.py --model other.xlsx --out other_results.xlsx --runs 2000
"""
import argparse, os, sys
import numpy as np
import pandas as pd
from scipy.special import ndtr

HIST = 45          # days of log history the model needs before its first day
LAY_DAYS = range(2, 10)   # day in cage on which eggs are collected
LOGCOLS = ['breeder_set', 'production_set', 'held', 'pp_B_room', 'pp_R_room', 'pp_B_bay',
           'pp_R_bay', 'flies_loaded', 'pupal_wt', 'eggs_g', 'seedlings']


# ------------------------------------------------------------------ reading
def read_inputs(path):
    """-> dict with p (parameters), sd (uncertainties), plan, log, temp, dates"""
    raw = pd.read_excel(path, sheet_name='Inputs', header=None)
    p, sd = {}, {}
    for _, r in raw.iterrows():
        if isinstance(r[0], str) and not pd.isna(r[2]) and r[0] != 'key':
            p[r[0]] = r[2]
            if not pd.isna(r[4]) and not isinstance(r[4], str):
                sd[r[0]] = float(r[4])
    start = pd.Timestamp(p['start_date'])
    pl = pd.read_excel(path, sheet_name='Plan', header=None)
    h = pl.index[pl[0] == 'From date'][0]
    steps = []
    for _, r in pl.iloc[h + 1:].iterrows():
        if pd.isna(r[0]):
            break
        steps.append([pd.Timestamp(r[0])] + [r[k] for k in range(1, 6)])
    log = pd.read_excel(path, sheet_name='Log', header=None, skiprows=4)
    log = log.iloc[:, :1 + len(LOGCOLS)]
    log.columns = ['date'] + LOGCOLS
    log = log[log.date.notna()].copy()
    log['date'] = pd.to_datetime(log.date)
    log = log.set_index('date').astype(float)
    tmp = pd.read_excel(path, sheet_name='Room temp', header=None, skiprows=4).iloc[:, :2]
    tmp.columns = ['date', 't']
    tmp = tmp[tmp.date.notna()].copy()
    tmp['date'] = pd.to_datetime(tmp.date)
    return dict(p=p, sd=sd, steps=steps, log=log, temp=tmp.set_index('date').t.astype(float), start=start)


def daily_arrays(inp, end=None):
    """Line everything up on one calendar: HIST days of history, then the forecast."""
    p = inp['p']
    start = inp['start']
    end = pd.Timestamp(p['end_date'] if end is None else end)
    D = (end - start).days + 1
    days = pd.date_range(start - pd.Timedelta(days=HIST), periods=HIST + D)
    log = inp['log'].reindex(days)
    L = {c: log[c].values.copy() for c in LOGCOLS}
    T = inp['temp'].reindex(days).ffill().values.copy()
    T[HIST:] += float(p['temp_adjust'])
    n = len(days)
    plan = {k: np.zeros(n) for k in ('breeder', 'held', 'bay_load', 'bay_closed', 'sunday')}
    for s in inp['steps']:
        m = days >= s[0]
        plan['breeder'][m], plan['held'][m] = s[1], s[2]
        plan['bay_load'][m], plan['bay_closed'][m] = s[3], s[4]
        plan['sunday'][m] = 1. if str(s[5]).strip().lower().startswith('y') else 0.
    return days, L, T, plan, D


# ------------------------------------------------------------------ the model
def simulate(inp, runs=1, seed=1, shock=None, end=None, arrays=None, lamp=None):
    """Day-by-day colony. runs=1 gives the central case with nothing varied (the same
    numbers as the workbook). shock: {day index: share of pupae in the room that survive}.
    Every array is [day, run]."""
    p, sd = inp['p'], inp['sd']
    days, L, T, plan, D = arrays or daily_arrays(inp, end)
    N = HIST + D
    mc = runs > 1
    rng = np.random.default_rng(seed)
    z = (lambda *s: rng.standard_normal(s)) if mc else (lambda *s: np.zeros(s))
    have = {k: ~np.isnan(v) for k, v in L.items()}
    dow = days.dayofweek.values
    f = lambda k: float(p[k])

    # --- things we are unsure of: one draw per run
    z1, z2 = z(runs), z(runs)
    rho = f('egg_corr')
    a = f('egg_a') * np.exp(sd['egg_a'] * z1)
    c = f('egg_c') * np.exp(sd['egg_c'] * (rho * z1 + np.sqrt(1 - rho ** 2) * z2))
    k = f('egg_k') + sd['egg_k'] * z(runs)
    nmu = np.log(f('nursery_mean')) + sd['nursery_mean'] * z(runs)
    nur = np.log(f('nursery_now')) + sd['nursery_now'] * z(runs)
    ds = sd['surv_26'] * z(runs)
    dbay = f('bay_surv_adj') + sd['bay_surv_adj'] * z(runs)
    # --- and from day to day
    TT = np.repeat(T[:, None], runs, 1)
    wk = z(D // 7 + 2, runs) * f('temp_week')
    TT[HIST:] += sd['temp_adjust'] * z(runs) + wk[np.arange(D) // 7]
    e_cage = np.exp(f('sd_cage') * z(N, runs) - (f('sd_cage') ** 2 / 2 if mc else 0))
    e_surv = np.exp(f('sd_batch') * z(N, runs))
    e_yield = np.exp(f('sd_yield') * z(N, runs))
    e_ar, e_count = z(N, runs) * f('nursery_step'), z(N, runs) * f('nursery_count')

    # --- pupal clock in the pupation room (cumulative, by the morning of each day)
    dev = np.maximum(0, (np.minimum(TT, 29.) - f('dev_base')) / f('dev_degdays'))
    srv = f('surv_26') + f('surv_slope') * np.minimum(TT - 26., 0)
    C = np.vstack([np.zeros(runs), np.cumsum(dev, 0)])
    J = np.vstack([np.zeros(runs), np.cumsum(dev * srv, 0)])
    cv, off, crate = f('dev_cv'), f('crate_off'), f('prepupae_per_crate')
    rb = max(0, (min(f('bay_temp'), 29.) - f('dev_base')) / f('dev_degdays'))
    sb = f('surv_26') + f('surv_slope') * min(f('bay_temp') - 26., 0)

    Z = lambda: np.zeros((N, runs))
    g = lambda key: np.where(have[key], np.nan_to_num(L[key]), 0.)
    NB, NR, YB, YR = Z(), Z(), Z(), Z()
    P, B, HD, load, wt, eggs, G = Z(), Z(), Z(), Z(), Z() + f('wt_breeder'), Z(), Z()
    out = {q: Z() for q in ('flies', 'surplus_flies', 'seed', 'frozen', 'pos', 'crates_room', 'crates_bay',
                            'no_crate', 'feed', 'avail')}
    for i in range(HIST):
        NB[i], NR[i], YB[i], YR[i] = g('pp_B_room')[i], g('pp_R_room')[i], g('pp_B_bay')[i], g('pp_R_bay')[i]
        P[i], B[i], HD[i] = g('production_set')[i], g('breeder_set')[i], g('held')[i]
        load[i], eggs[i] = g('flies_loaded')[i], g('eggs_g')[i]
        if have['pupal_wt'][i]:
            wt[i] = L['pupal_wt'][i]
    cage = lambda i: (a * load[i] / 1000 / (1 + c * load[i] / 1e5) * (wt[i] / 145.) ** k * e_cage[i]
                      * (1 - f('lamp_loss')) * (1 if lamp is None else lamp[i]))
    for i in range(HIST - 10, HIST):
        G[i] = cage(i)
    share = [f('lay_%d' % d) for d in LAY_DAYS]
    net, netw = np.full(runs, f('net_flies')), np.full(runs, f('wt_breeder'))
    alive = np.ones((N, runs))
    for d0, s0 in (shock or {}).items():
        if d0 < HIST:
            alive[:d0] *= s0
    seen = np.flatnonzero(have['seedlings'])
    last_count = seen[-1] if len(seen) else HIST - 1
    Dmap = {d: j for j, d in enumerate(LAY_DAYS)}

    for i in range(HIST, N):
        j = np.arange(i - HIST, i)
        # flies netted this morning
        age = C[i] - C[j]
        S = np.where(age > 0, (J[i] - J[j]) / np.maximum(age, 1e-12), 0) + ds
        em = (ndtr((age - 1) / cv) - ndtr((C[i - 1] - C[j] - 1) / cv)) * S * e_surv[j] * alive[j]
        ab = (i - j) * rb
        eb = (ndtr((ab - 1) / cv) - ndtr((ab - rb - 1) / cv))[:, None] * (sb + dbay + ds) * e_surv[j]
        fB = (em * NB[j]).sum(0) + (eb * YB[j]).sum(0)
        fR = (em * NR[j]).sum(0) + (eb * YR[j]).sum(0)
        F = fB + fR
        out['flies'][i] = F
        w = np.where(F > 0, (fB * f('wt_breeder') + fR * f('wt_held')) / np.maximum(F, 1e-9), f('wt_breeder'))
        tot = net + F
        totw = np.where(tot > 0, (net * netw + F * w) / np.maximum(tot, 1e-9), f('wt_breeder'))
        if dow[i] != 6 or plan['sunday'][i]:
            load[i] = np.minimum(tot, f('cage_max'))
            out['surplus_flies'][i] = tot - load[i]
            wt[i] = totw
        if have['flies_loaded'][i]:
            load[i] = L['flies_loaded'][i]
        net, netw = np.where(load[i] > 0, 0., tot), totw
        if have['pupal_wt'][i]:
            wt[i] = L['pupal_wt'][i]
        # eggs
        G[i] = cage(i)
        eggs[i] = sum(share[Dmap[d]] * G[i - d] for d in LAY_DAYS)
        if have['eggs_g'][i]:
            eggs[i] = L['eggs_g'][i]
        # nursery
        if i > last_count:
            nur = nmu + f('nursery_memory') * (nur - nmu) + e_ar[i]
        seed = eggs[i - 9] * f('eggs_per_g') * np.exp(nur + e_count[i])
        if have['seedlings'][i]:
            seed = np.full(runs, L['seedlings'][i])
        out['seed'][i] = seed
        # grow-out: breeder trays first, production trays with what is left
        HD[i] = L['held'][i] if have['held'][i] else np.minimum(plan['held'][i], P[i - 9])
        B[i] = L['breeder_set'][i] if have['breeder_set'][i] else np.minimum(plan['breeder'][i], seed / f('seed_breeder'))
        avail = f('positions') - f('trays_per_bay') * plan['bay_closed'][i]
        free = avail - P[i - 8:i].sum(0) - B[i - 15:i + 1].sum(0) - HD[i - 6:i + 1].sum(0)
        want = np.maximum(0, (seed - B[i] * f('seed_breeder')) / f('seed_production'))
        most = (f('max_feed') * 1000 / 7 - B[i] * f('feed_breeder')) / f('feed_production')
        P[i] = L['production_set'][i] if have['production_set'][i] else np.maximum(0, np.minimum(np.minimum(want, free), most))
        out['frozen'][i] = np.maximum(0, want - P[i])
        out['feed'][i] = (P[i] * f('feed_production') + B[i] * f('feed_breeder')) / 1000
        out['avail'][i], out['pos'][i] = avail, avail - free + P[i]
        # sieve and crate: bays first (evenly, so flies do not come in pulses), then the room
        pB = B[i - 16] * f('prepupae_breeder') * e_yield[i]
        pR = HD[i - 7] * f('prepupae_held') * e_yield[i]
        oR = ((NB[j] + NR[j]) / crate * (age < off)).sum(0)
        oY = ((YB[j] + YR[j]) / crate * (ab < off)[:, None]).sum(0)
        n = plan['bay_load'][i]
        cb = f('crates_per_bay')
        yroom = np.clip(np.minimum(plan['bay_closed'][i] * cb - oY, n * cb / f('bay_cycle')), 0, None) * crate
        YB[i] = np.minimum(pB, yroom)
        YR[i] = np.minimum(pR, yroom - YB[i])
        for arr, key in ((YB, 'pp_B_bay'), (YR, 'pp_R_bay')):
            if have[key][i]:
                arr[i] = L[key][i]
        rroom = np.maximum(0, f('crates_room') - oR) * crate
        NB[i] = np.minimum(np.maximum(0, pB - YB[i]), rroom)
        NR[i] = np.minimum(np.maximum(0, pR - YR[i]), rroom - NB[i])
        for arr, key in ((NB, 'pp_B_room'), (NR, 'pp_R_room')):
            if have[key][i]:
                arr[i] = L[key][i]
        out['no_crate'][i] = np.maximum(0, pB + pR - YB[i] - YR[i] - NB[i] - NR[i])
        out['crates_room'][i] = oR + (NB[i] + NR[i]) / crate
        out['crates_bay'][i] = oY + (YB[i] + YR[i]) / crate
        if shock and i in shock:
            alive[:i] *= shock[i]
    out.update(load=load, eggs=eggs, production=P, breeder=B, held=HD, weight=wt,
               to_room=(NB + NR) / crate, to_bays=(YB + YR) / crate)
    res = {q: v[HIST:] for q, v in out.items()}
    res['days'] = days[HIST:]
    return res


# ------------------------------------------------------------------ the contract
def weekly(x):
    w = len(x) // 7
    return x[:w * 7].reshape(w, 7, *x.shape[1:]).sum(1)


def contract_weeks(p, weeks):
    """Index of the first contract week and the number of weeks in each period."""
    s = [pd.Timestamp(p[q]) for q in ('A_start', 'B_start', 'C_start')]
    e = pd.Timestamp(p['term_end'])
    w0 = int(np.flatnonzero(weeks == s[0])[0])
    n = [(s[1] - s[0]).days // 7, (s[2] - s[1]).days // 7, ((e - s[2]).days + 1) // 7]
    return w0, n


def short_weeks(fw, commit, w0, existing, tol):
    room = np.maximum(0, fw[w0:w0 + len(commit)] - existing)
    c = np.asarray(commit, float)[:, None]
    return (room < tol * c - 1e-9) & (c > 0)


def defaults(sh, allowed=2, window=13):
    cs = np.vstack([np.zeros(sh.shape[1]), np.cumsum(sh, 0)])
    if len(sh) < window:
        return cs[-1] > allowed
    return (cs[window:] - cs[:-window]).max(0) > allowed


def chance(fw, abc, w0, n, p):
    com = np.repeat(abc, n)
    sh = short_weeks(fw, com, w0, float(p['existing_t']), float(p['short_tol']))
    return 1 - defaults(sh, int(p['short_allowed']), int(p['short_window'])).mean(), sh


def commitment_grid(fw, w0, n, p, step=.5, top=18.):
    """Chance of no default for every allowed (A, B, C)."""
    ex, tol = float(p['existing_t']), float(p['short_tol'])
    grid = np.arange(0, top + 1e-9, step)
    room = np.maximum(0, fw[w0:w0 + sum(n)] - ex)
    S = {c: (room < tol * c - 1e-9) & (c > 0) for c in grid}
    rows = []
    for c in grid[grid >= 6]:
        base = np.vstack([S[0.][:n[0] + n[1]], S[c][n[0] + n[1]:]])
        if 1 - defaults(base).mean() < .5:
            continue
        for b in grid[(grid >= 6) & (grid <= c)]:
            for a in grid[grid <= b]:
                sh = np.vstack([S[a][:n[0]], S[b][n[0]:n[0] + n[1]], S[c][n[0] + n[1]:]])
                rows.append((a, b, c, a * n[0] + b * n[1] + c * n[2],
                             1 - defaults(sh, int(p['short_allowed']), int(p['short_window'])).mean()))
    return pd.DataFrame(rows, columns=['A', 'B', 'C', 'tonnes', 'chance'])


def week_table(inp, o, central):
    p = inp['p']
    weeks = o['days'][::7][:len(weekly(o['feed']))]
    fw, fc = weekly(o['feed']), weekly(central['feed'])[:, 0]
    w0, n = contract_weeks(p, weeks)
    com = np.zeros(len(weeks))
    com[w0:w0 + sum(n)] = np.repeat([p['commit_A'], p['commit_B'], p['commit_C']], n)
    room = np.maximum(0, fw - float(p['existing_t']))
    q = np.quantile(fw, [.1, .5, .9], axis=1)
    return pd.DataFrame({
        'Week starting': weeks, 'Central case, t': fc, 'Cautious (1 in 10 lower), t': q[0], 'Likely (median), t': q[1],
        'High (1 in 10 higher), t': q[2], 'Committed to Terminal, t': com,
        'Chance four accounts met in full': (fw >= float(p['existing_t']) - 1e-9).mean(1),
        'Chance this is a Short Week': np.where(com > 0, (room < float(p['short_tol']) * com[:, None] - 1e-9).mean(1), np.nan)})


def write_results(path, inp, wt, grid, abc, pr, sh, runs):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.chart import LineChart, Reference
    wb = Workbook()
    ws = wb.active
    ws.title = 'Result'
    bold = Font(bold=True)
    head = PatternFill('solid', fgColor='1F4E4A')
    ws['A1'] = 'Colony model: risk run results'
    ws['A1'].font = Font(name='Calibri', bold=True, size=14)
    lines = [('Commitments tested, t a week', 'A %g, B %g, C %g' % tuple(abc)),
             ('Chance of never tripping the default clause', pr),
             ('Short Weeks to expect over the term, on average', round(float(sh.sum(0).mean()), 1)),
             ('Runs', runs)]
    good = grid[grid.chance >= float(inp['p']['target'])]
    if len(good):
        b = good.sort_values(['tonnes', 'chance'], ascending=False).iloc[0]
        lines.append(('Most tonnes at the target chance of %.0f%%' % (100 * float(inp['p']['target'])),
                      'A %g, B %g, C %g (%.1f%%)' % (b.A, b.B, b.C, 100 * b.chance)))
    else:
        lines.append(('Most tonnes at the target chance', 'None with B at 6 t or more'))
    for i, (x, y) in enumerate(lines, 3):
        ws.cell(i, 1, x)
        ce = ws.cell(i, 2, y)
        ce.alignment = Alignment(horizontal='left')
        if 'Chance' in x:
            ce.number_format = '0.0%'
    r0 = 10
    for j, cname in enumerate(wt.columns, 1):
        ce = ws.cell(r0, j, cname)
        ce.font, ce.fill = Font(name='Calibri', bold=True, color='FFFFFF'), head
        ce.alignment = Alignment(wrap_text=True, vertical='center')
    for i, row in enumerate(wt.itertuples(index=False), r0 + 1):
        for j, v in enumerate(row, 1):
            ce = ws.cell(i, j, None if (isinstance(v, float) and np.isnan(v)) else (v.to_pydatetime() if j == 1 else float(v)))
            ce.number_format = 'd mmm yyyy' if j == 1 else ('0%' if j >= 7 else '0.0')
    ws.column_dimensions['A'].width = 48
    for q in 'BCDEFGH':
        ws.column_dimensions[q].width = 19
    ws.row_dimensions[r0].height = 46
    ch = LineChart()
    ch.title, ch.height, ch.width = 'Feed capacity by week, wet t', 9, 22
    ch.add_data(Reference(ws, min_col=3, max_col=5, min_row=r0, max_row=r0 + len(wt)), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=r0 + 1, max_row=r0 + len(wt)))
    ch.x_axis.number_format = 'd mmm'
    ch.x_axis.delete = ch.y_axis.delete = False
    ws.add_chart(ch, 'J10')
    w2 = wb.create_sheet('All commitments')
    w2.append(['A, t a week', 'B, t a week', 'C, t a week', 'Tonnes over the term', 'Chance of no default'])
    for q in w2[1]:
        q.font = bold
    for r in grid.sort_values(['tonnes', 'chance'], ascending=False).itertuples(index=False):
        w2.append([float(v) for v in r])
    for q in w2['E'][1:]:
        q.number_format = '0.0%'
    for q in 'ABCDE':
        w2.column_dimensions[q].width = 22
    w2.freeze_panes = 'A2'
    w2.auto_filter.ref = w2.dimensions
    ws.freeze_panes = 'B11'
    wb.save(path)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default=os.path.join(here, 'SCB-1187_colony_model.xlsx'))
    ap.add_argument('--out', default=os.path.join(here, 'SCB-1187_risk_results.xlsx'))
    ap.add_argument('--runs', type=int, default=4000)
    ap.add_argument('--seed', type=int, default=11)
    a = ap.parse_args()
    inp = read_inputs(a.model)
    p = inp['p']
    print('Running %d colonies...' % a.runs)
    o = simulate(inp, a.runs, a.seed)
    fw = weekly(o['feed'])
    w0, n = contract_weeks(p, o['days'][::7][:len(fw)])
    abc = [float(p['commit_A']), float(p['commit_B']), float(p['commit_C'])]
    pr, sh = chance(fw, abc, w0, n, p)
    grid = commitment_grid(fw, w0, n, p)
    wt = week_table(inp, o, simulate(inp))
    write_results(a.out, inp, wt, grid, abc, pr, sh, a.runs)
    print('Chance of never tripping the default clause at A %g, B %g, C %g: %.1f%%' % (*abc, 100 * pr))
    print('Written to', a.out)


if __name__ == '__main__':
    main()
```

## SCB-1187\_colony\_model.xlsx

[Open the file](output/SCB-1187_colony_model.xlsx) · Excel workbook, 290 KB

**Sheet: Read me**

- Sherman Creek Bioconversion: colony model
- Ticket SCB-1187. Built on the colony log to 13 December 2026 and the stock count of that evening.
- To try something
- 1. Inputs: change the three commitments, or anything else in yellow.
- 2. Plan: change breeder trays, held trays, curtained bays or Sunday cages, by date.
- 3. Weekly: read the answer. It recalculates at once, with no macros.
- 4. For the odds, save and close this file, then run:  python colony\_model.py  (well under a minute). It reads this file and writes SCB-1187\_risk\_results.xlsx next to it.
- The Risk sheet here holds the run behind the memo. Its "Still current?" cell turns to NO once you change an input.
- To bring it up to date after a Sunday count
- Type the week's real numbers into the yellow rows of Log (flies loaded, eggs, seedlings, trays, prepupae racked). Leave gaps blank. The model uses what you typed and forecasts from there.
- Then set "nursery\_now" on Inputs to the average share for the last week (seedlings / (grams x 37,000)).
- Sheets
- Inputs: every number the model uses, where it came from, and how sure we are
- Plan: the settings by date
- Weekly: feed we can take each week to 1 August, and the test against clause 5 and 6
- Risk: the odds, other sets of three numbers, and what each part of the plan is worth
- Fit: the model against what the colony did this year
- Model: the day-by-day formulas
- Log: history, and where actuals go
- Room temp: logger record and forecast
- How a day works
- Eggs spend 9 days in the nursery. Seedlings go to breeder trays first, then to production trays while there are positions.
- Breeder trays are sieved on day 16. Held production trays are sieved 7 days after they were due. Prepupae fill the curtained bays first, then the pupation room, and go to the freezer if there is no crate.
- Pupae develop at the speed the room temperature allows, so a crate takes about 26 days to fly in January and 13 in July. The flies load the next clean cage and lay from day 2 to day 9.
- What it leaves out
- Another heating failure, disease, or a bad load of feed. The memo shows what a second heating failure would do.
- Labor, drying and product sales. Feed days are added up by week; a light Tuesday can be made good on Thursday.

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are yours to change. The Weekly and Model sheets recalculate at once. Run colony\_model.py to refresh the odds. |   |   |   |   |   |
| key | What it is | Value | Unit | Uncertainty (1 sd) | Where it comes from |
|   | Dates |   |   |   |   |
| start\_date | First day of the forecast | 2026-12-14 | date |   | Day after the Sunday 13 December stock count. Leave it alone; add actuals on the Log sheet instead. |
| end\_date | Last day of the forecast | 2027-08-01 | date |   | End of the Initial Term (term sheet, clause 3). |
|   | The contract |   |   |   |   |
| commit\_A | Commitment, Period A (1 Feb to 28 Feb) | 9 | t a week |   | YOUR CHOICE. Clause 4. Change and re-run to test another number. |
| commit\_B | Commitment, Period B (1 Mar to 4 Apr) | 10 | t a week |   | YOUR CHOICE. Not below A. Under 6.0 the Terminal goes to tender. |
| commit\_C | Commitment, Period C (5 Apr to 1 Aug) | 12 | t a week |   | YOUR CHOICE. Not below B. |
| A\_start | Period A starts | 2027-02-01 | date |   | Clause 4 |
| B\_start | Period B starts | 2027-03-01 | date |   | Clause 4 |
| C\_start | Period C starts | 2027-04-05 | date |   | Clause 4 |
| term\_end | Term ends | 2027-08-01 | date |   | Clause 3 |
| short\_tol | A Short Week is below this share of the commitment | 0.95 | share |   | Clause 5 |
| short\_allowed | Short Weeks allowed in the window | 2 | weeks |   | Clause 6 (more than two is a default) |
| short\_window | Length of the window | 13 | weeks |   | Clause 6 |
| target | Chance of no default you want | 0.9 | share |   | Work order |
| terminal\_fee | Terminal fee | 92 | \$ per t |   | Clause 7 |
| damages | Damages on default | 65000 | \$ |   | Clause 6 |
| existing\_t | The four accounts we already have | 20 | t a week |   | Accounts list: 7.5 + 5.5 + 4.0 + 3.0. Always served first. |
| max\_feed | Most feed we would ever take | 38 | t a week |   | 20 t plus the 18 t the Terminal has |
|   | Space |   |   |   |   |
| positions | Tray positions, all bays | 4200 | trays |   | SOP-07 section 2 |
| trays\_per\_bay | Tray positions in one bay | 150 | trays |   | SOP-07 section 2 |
| crates\_per\_bay | Crates in one curtained bay | 60 | crates |   | SOP-07 section 2 |
| crates\_room | Crates in the pupation room | 360 | crates |   | SOP-07 section 2; W. Whitfield 11 Dec (fire lane limit) |
| bay\_cycle | Days a crate holds its place in a curtained bay | 14 | days |   | Calculated: 1.15 / daily development at 27.5 C, rounded up. Spreads bay loading evenly. |
| cage\_max | Most flies in one cage | 120000 | flies |   | C. Hanson 11 Dec |
|   | Cages and eggs |   |   |   |   |
| egg\_a | Eggs from 1,000 uncrowded flies over a cage's life | 4.383 | g | 0.0366 | Fitted to 167 cages, new lamps. Uncertainty is a proportion. |
| egg\_c | Crowding: how fast eggs per fly fall as the cage fills | 0.946 | per 100,000 flies | 0.104 | Fitted to the same cages. 45,000 flies give 3.1 g per 1,000; 100,000 give 2.3 g. Uncertainty is a proportion. |
| egg\_corr | Link between the two uncertainties above | 0.957 |   |   | From the fit |
| egg\_k | Effect of pupal weight on eggs (power of weight / 145 mg) | 0.818 |   | 0.138 | Fitted. Held trays (117 mg) give about 16% fewer eggs per fly. |
| lamp\_loss | Egg loss from tired lamps | 0 | share |   | Assumed none. The lamps replaced in August were costing about 16%. |
| sd\_cage | Scatter from cage to cage | 0.104 | proportion |   | Fitted |
| lay\_2 | Share of a cage's eggs on day 2 | 0.06 | share |   | Egg log, 167 full cages |
| lay\_3 | Share on day 3 | 0.181 | share |   | as above |
| lay\_4 | Share on day 4 | 0.25 | share |   | as above |
| lay\_5 | Share on day 5 | 0.218 | share |   | as above |
| lay\_6 | Share on day 6 | 0.151 | share |   | as above |
| lay\_7 | Share on day 7 | 0.08 | share |   | as above |
| lay\_8 | Share on day 8 | 0.04 | share |   | as above |
| lay\_9 | Share on day 9 | 0.02 | share |   | as above |
| net\_flies | Flies in the net on the Sunday before the first day | 38900 | flies |   | Stock count 13 Dec |
|   | Nursery |   |   |   |   |
| eggs\_per\_g | Eggs per gram | 37000 | eggs |   | SOP-07 |
| nursery\_mean | Share of eggs that become seedlings, long-run | 0.527 | share | 0.05 | Average of 196 batches, Jun to Dec. It averaged 0.50 to mid-September and 0.56 since, so the uncertainty (a proportion) is set wide. |
| nursery\_now | Share that become seedlings, right now | 0.583 | share | 0.03 | The last few weeks have been good. The model lets this drift back to the long-run figure over about a month. |
| nursery\_memory | How much of today's luck carries to tomorrow | 0.925 |   |   | Fitted |
| nursery\_step | Day-to-day drift | 0.0297 | proportion |   | Fitted |
| nursery\_count | Day-to-day scatter (counting) | 0.0455 | proportion |   | Fitted |
|   | Grow-out |   |   |   |   |
| seed\_production | Seedlings on a production tray | 10000 | larvae |   | SOP-07 |
| seed\_breeder | Seedlings on a breeder tray | 5000 | larvae |   | SOP-07 |
| feed\_production | Feed on a production tray | 12 | kg |   | SOP-07 |
| feed\_breeder | Feed on a breeder tray | 7 | kg |   | SOP-07 rev 6 |
| prepupae\_breeder | Prepupae sieved from a breeder tray | 4005 | prepupae |   | Average of 178 days in the log (80% of seedlings) |
| prepupae\_held | Prepupae sieved from a held production tray | 7500 | prepupae |   | Average of 18 days in the log, July and September (75% of seedlings) |
| sd\_yield | Day-to-day scatter in those two | 0.035 | proportion |   | Log |

… (15 more rows in the original file)

**Sheet: Plan**

| Plan: what we set, and from when |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each row holds until the next "From date". Change a row, or add one underneath in date order (up to 20 rows). |   |   |   |   |   |   |
| From date | Breeder trays to set, per day | Production trays to hold, per day | Curtained bays taking new crates | Bays closed to trays | Load a cage on Sundays? | What changes |
| 2026-12-14 | 14 | 0 | 0 | 0 | No | As now |
| 2026-12-17 | 30 | 10 | 0 | 3 | No | Breeder sets to 30 a day. Start holding trays. Walter strips three bays. |
| 2026-12-20 | 30 | 10 | 0 | 3 | Yes | First Sunday cage load |
| 2026-12-21 | 30 | 10 | 3 | 3 | Yes | Three curtained bays start taking crates |
| 2026-12-24 | 30 | 0 | 3 | 3 | Yes | Stop holding. The breeder trays set on 17 December are ready on 2 January. |
| 2027-02-01 | 32 | 0 | 3 | 3 | Yes | Breeder sets to 32 a day |
| 2027-03-22 | 32 | 0 | 2 | 3 | Yes | Stop filling the third bay. Its last crate is off by 5 April. |
| 2027-04-07 | 32 | 0 | 2 | 2 | Yes | Third bay back to trays. The other two stay curtained to 1 August. |
| A bay closes to trays two days before it takes crates (the strip) and stays closed until two days after its last crate is off. |   |   |   |   |   |   |
| When you stop filling a bay, allow 14 days for its last crate and 2 days to turn it back: 16 days before the trays return. |   |   |   |   |   |   |
| Held trays are counted on the morning they were due for harvest. They are sieved 7 days later. |   |   |   |   |   |   |

**Sheet: Weekly**

| Weekly: how much feed we can take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Central case from the Model sheet; the cautious line is the central case scaled by the last risk run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| At the commitments on the Inputs sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A, B and C, t a week |   |   |   | 9 / 10 / 12 |   |   |   | Lowest week left for the Terminal, t |   |   |   |   |   |   |   |
| Default in the central case? |   |   |   | No |   |   |   | Period A |   | 11.2474 | 8.4346 |   |   |   |   |
| Default if every week is a cautious week? |   |   |   | No |   |   |   | Period B |   | 11.2366 | 10.385 |   |   |   |   |
| Chance of never defaulting (last risk run) |   |   |   | 0.9147 |   |   |   | Period C |   | 12.0836 | 11.7585 |   |   |   |   |
| Is that risk run still current? |   |   |   | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Week starting | Breeder trays set, per day | Trays held, per day | Flies loaded, per day | Eggs, g per day | Seedlings out, per day | Crates in room, Sunday | Crates in bays, Sunday | Tray positions in use, Sunday | Tray positions open | Prepupae with no crate, week | FEED WE CAN TAKE, central, t | FEED WE CAN TAKE, cautious (1 in 10 lower), t | Four accounts, t | Four accounts short by, central, t | Four accounts short by, cautious, t |
| 2026-12-14 | 23.1429 | 5.7143 | 33040.2 | 114.447 | 2,849,738.66 | 213.111 | 0 | 2812.82 | 3750 | 0 | 24.0998 | 22.6007 | 20 | 0 | 0 |
| 2026-12-21 | 30 | 4.2857 | 25210.6 | 94.1851 | 2,501,927.36 | 229.974 | 87.3966 | 2549.02 | 3750 | 0 | 21.2262 | 19.256 | 20 | 0 | 0.744 |
| 2026-12-28 | 30 | 0 | 37314 | 87.2671 | 1,954,626.92 | 249.254 | 175.103 | 2149.39 | 3750 | 0 | 16.6289 | 14.4771 | 20 | 3.3711 | 5.5229 |
| 2027-01-04 | 30 | 0 | 77261.2 | 150.233 | 1,758,361.55 | 282.845 | 177.707 | 1948.55 | 3750 | 0 | 14.9802 | 12.7124 | 20 | 5.0198 | 7.2876 |
| 2027-01-11 | 30 | 0 | 72276.7 | 193.917 | 2,388,743.94 | 319.16 | 180 | 2357.31 | 3750 | 0 | 20.2754 | 17.556 | 20 | 0 | 2.444 |
| 2027-01-18 | 30 | 0 | 88236 | 184.577 | 3,767,547.22 | 357.719 | 180 | 3633.44 | 3750 | 55875 | 31.8574 | 27.9456 | 20 | 0 | 0 |
| 2027-01-25 | 30 | 0 | 88012.7 | 202.176 | 3,650,643.89 | 355.435 | 180 | 3662.17 | 3750 | 0 | 30.8754 | 27.2536 | 20 | 0 | 0 |
| 2027-02-01 | 32 | 0 | 93070.3 | 209.58 | 3,850,607.69 | 355.435 | 180 | 3750 | 3750 | 0 | 32.5346 | 28.4346 | 20 | 0 | 0 |
| 2027-02-08 | 32 | 0 | 98439.4 | 218.075 | 4,022,085.85 | 347.763 | 180 | 3750 | 3750 | 36735 | 31.2474 | 29.843 | 20 | 0 | 0 |
| 2027-02-15 | 32 | 0 | 94055.3 | 222.781 | 4,225,495.84 | 355.561 | 180 | 3750 | 3750 | 0 | 31.3809 | 30.6194 | 20 | 0 | 0 |
| 2027-02-22 | 32 | 0 | 99421 | 219.557 | 4,348,366.20 | 349.436 | 180 | 3750 | 3750 | 26805 | 31.9119 | 30.9713 | 20 | 0 | 0 |
| 2027-03-01 | 32 | 0 | 98180.8 | 223.833 | 4,259,407.31 | 356.582 | 180 | 3750 | 3750 | 0 | 32.3345 | 30.385 | 20 | 0 | 0 |
| 2027-03-08 | 32 | 0 | 103159 | 223.791 | 4,369,299.17 | 352.782 | 180 | 3750 | 3750 | 15675 | 31.8275 | 30.6838 | 20 | 0 | 0 |
| 2027-03-15 | 32 | 0 | 106859 | 231.04 | 4,347,270.63 | 339.452 | 180 | 3750 | 3750 | 0 | 31.2366 | 30.8974 | 20 | 0 | 0 |
| 2027-03-22 | 32 | 0 | 110494 | 233.324 | 4,465,087.25 | 360 | 150 | 3750 | 3750 | 2685 | 31.6238 | 31.0556 | 20 | 0 | 0 |
| 2027-03-29 | 32 | 0 | 105039 | 236.435 | 4,534,811.68 | 360 | 120 | 3750 | 3750 | 92715 | 32.1748 | 31.0418 | 20 | 0 | 0 |
| 2027-04-05 | 32 | 0 | 100403 | 225.164 | 4,612,280.08 | 354.662 | 120 | 3900 | 3900 | 36000 | 34.1666 | 32.528 | 20 | 0 | 0 |
| 2027-04-12 | 32 | 0 | 104370 | 228.326 | 4,473,123.36 | 355.222 | 120 | 3894.96 | 3900 | 0 | 32.9869 | 31.7585 | 20 | 0 | 0 |
| 2027-04-19 | 32 | 0 | 102175 | 229.593 | 4,400,690.11 | 356.391 | 120 | 3900 | 3900 | 0 | 32.2257 | 31.8148 | 20 | 0 | 0 |
| 2027-04-26 | 32 | 0 | 106603 | 227.729 | 4,483,754.70 | 345.714 | 120 | 3900 | 3900 | 0 | 32.9276 | 32.1715 | 20 | 0 | 0 |
| 2027-05-03 | 32 | 0 | 110986 | 234.116 | 4,436,330.11 | 327.519 | 120 | 3900 | 3900 | 0 | 34.1345 | 32.2111 | 20 | 0 | 0 |
| 2027-05-10 | 32 | 0 | 117694 | 239.813 | 4,538,156.83 | 309.323 | 120 | 3900 | 3900 | 0 | 33.6275 | 32.3087 | 20 | 0 | 0 |
| 2027-05-17 | 32 | 0 | 108114 | 241.485 | 4,627,293.40 | 309.323 | 120 | 3900 | 3900 | 0 | 32.5767 | 32.2907 | 20 | 0 | 0 |
| 2027-05-24 | 32 | 0 | 107156 | 233.101 | 4,738,172.30 | 309.323 | 120 | 3900 | 3900 | 0 | 32.0836 | 32.0159 | 20 | 0 | 0 |
| 2027-05-31 | 32 | 0 | 109526 | 233.551 | 4,569,827.51 | 309.323 | 120 | 3900 | 3900 | 0 | 33.9748 | 32.4752 | 20 | 0 | 0 |
| 2027-06-07 | 32 | 0 | 106945 | 234.47 | 4,544,789.29 | 291.128 | 120 | 3900 | 3900 | 0 | 34.1666 | 32.3989 | 20 | 0 | 0 |
| 2027-06-14 | 32 | 0 | 109174 | 233.441 | 4,583,258.18 | 291.128 | 120 | 3900 | 3900 | 0 | 32.9869 | 32.3244 | 20 | 0 | 0 |
| 2027-06-21 | 32 | 0 | 112559 | 236.025 | 4,544,001.46 | 291.128 | 120 | 3900 | 3900 | 0 | 32.2257 | 32.1829 | 20 | 0 | 0 |
| 2027-06-28 | 32 | 0 | 112762 | 239.519 | 4,586,102.22 | 272.932 | 120 | 3900 | 3900 | 0 | 32.9276 | 32.4669 | 20 | 0 | 0 |
| 2027-07-05 | 32 | 0 | 110229 | 237.8 | 4,655,590.08 | 272.932 | 120 | 3900 | 3900 | 0 | 34.1345 | 32.576 | 20 | 0 | 0 |
| 2027-07-12 | 32 | 0 | 106291 | 235.124 | 4,652,622.98 | 272.932 | 120 | 3900 | 3900 | 0 | 33.6275 | 32.466 | 20 | 0 | 0 |
| 2027-07-19 | 32 | 0 | 105880 | 230.612 | 4,604,637.18 | 272.932 | 120 | 3900 | 3900 | 0 | 32.5767 | 32.3403 | 20 | 0 | 0 |
| 2027-07-26 | 32 | 0 | 110869 | 233.48 | 4,518,066.67 | 272.932 | 120 | 3900 | 3900 | 0 | 32.0836 | 32.1104 | 20 | 0 | 0 |

… (more columns in the original file)

(2 charts on this sheet)

**Sheet: Risk**

| Risk: the odds, from colony\_model.py |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10,000 runs of the colony with nursery, eggs, crowding, survival, room temperature and day-to-day scatter all varied. These cells are results, not formulas, except where marked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Commitments tested, A / B / C | 9 / 10 / 12 t a week |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chance of never tripping the default clause | 0.9147 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Short Weeks to expect over 26 weeks, on average | 0.7973 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chance of no Short Week at all | 0.645 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Still current? (formula) | Yes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Other sets of three numbers, same plan |   |   |   |   |   |   |
| Week starting | Central case, t | Cautious (1 in 10 lower), t | Likely (median), t | High (1 in 10 higher), t | Committed to Terminal, t | Chance four accounts met in full | Chance this is a Short Week | Cautious / central | A | B | C | Chance of no default | Committed, t over 26 weeks | Fee on committed tonnes, \$ | Fee less average damages, \$ |
| 2026-12-14 | 24.0998 | 22.6007 | 24.1416 | 25.7775 | 0 | 0.9999 |   | 0.9378 | 10 | 11 | 12 | 0.8744 | 299 | 27508 | 19344 |
| 2026-12-21 | 21.2261 | 19.2559 | 21.2326 | 23.4448 | 0 | 0.7832 |   | 0.9072 | 10 | 10 | 12 | 0.9001 | 294 | 27048 | 20554.5 |
| 2026-12-28 | 16.629 | 14.4772 | 16.6012 | 19.0456 | 0 | 0.0445 |   | 0.8706 | 9 | 10 | 12 | 0.9147 | 290 | 26680 | 21135.5 |
| 2027-01-04 | 14.9806 | 12.7127 | 14.9474 | 17.6055 | 0 | 0.0116 |   | 0.8486 | 9 | 10 | 11 | 0.955 | 273 | 25116 | 22191 |
| 2027-01-11 | 20.2751 | 17.5557 | 20.1983 | 23.2996 | 0 | 0.5343 |   | 0.8659 | 8 | 10 | 11 | 0.9615 | 269 | 24748 | 22245.5 |
| 2027-01-18 | 31.8573 | 27.9455 | 31.4781 | 33.015 | 0 | 1 |   | 0.8772 | 8 | 10 | 10 | 0.9795 | 252 | 23184 | 21851.5 |
| 2027-01-25 | 30.8753 | 27.2535 | 30.3982 | 32.6604 | 0 | 1 |   | 0.8827 | 7 | 8 | 9 | 0.9967 | 221 | 20332 | 20117.5 |
| 2027-02-01 | 32.5347 | 28.4346 | 31.3765 | 32.5161 | 9 | 1 | 0.1062 | 0.874 | 0 | 10 | 12 | 0.9291 | 254 | 23368 | 18759.5 |
| 2027-02-08 | 31.2473 | 29.8428 | 31.4603 | 32.3143 | 9 | 1 | 0.04 | 0.9551 | 12 | 13 | 14 | 0 | 351 | 32292 | -32708 |
| 2027-02-15 | 31.3809 | 30.6194 | 31.6552 | 32.393 | 9 | 1 | 0.0126 | 0.9757 | 18 | 18 | 18 | 0 | 468 | 43056 | -21944 |
| 2027-02-22 | 31.912 | 30.9713 | 31.8296 | 32.6762 | 9 | 1 | 0.0053 | 0.9705 |   |   |   |   |   |   |   |
| 2027-03-01 | 32.3345 | 30.3851 | 31.6221 | 32.4255 | 10 | 1 | 0.0427 | 0.9397 | Most tonnes that still clear 90%: 10 / 10 / 12 (90.0%). |   |   |   |   |   |   |
| 2027-03-08 | 31.8274 | 30.6836 | 31.6528 | 32.3631 | 10 | 1 | 0.0271 | 0.9641 |   |   |   |   |   |   |   |
| 2027-03-15 | 31.2366 | 30.8974 | 31.6902 | 32.327 | 10 | 1 | 0.0135 | 0.9891 |   |   |   |   |   |   |   |
| 2027-03-22 | 31.6238 | 31.0556 | 31.79 | 32.4531 | 10 | 1 | 0.0074 | 0.982 |   |   |   |   |   |   |   |
| 2027-03-29 | 32.1749 | 31.0419 | 31.772 | 32.5252 | 10 | 1 | 0.0069 | 0.9648 |   |   |   |   |   |   |   |
| 2027-04-05 | 34.1667 | 32.528 | 33.4588 | 34.1109 | 12 | 1 | 0.0317 | 0.952 |   |   |   |   |   |   |   |
| 2027-04-12 | 32.9868 | 31.7584 | 33.1118 | 33.8859 | 12 | 1 | 0.0666 | 0.9628 |   |   |   |   |   |   |   |
| 2027-04-19 | 32.2257 | 31.8148 | 32.667 | 33.4942 | 12 | 1 | 0.0641 | 0.9873 |   |   |   |   |   |   |   |
| 2027-04-26 | 32.9277 | 32.1716 | 32.9794 | 33.6518 | 12 | 1 | 0.0457 | 0.977 |   |   |   |   |   |   |   |
| 2027-05-03 | 34.1345 | 32.2112 | 33.3028 | 34.0427 | 12 | 1 | 0.0463 | 0.9437 |   |   |   |   |   |   |   |
| 2027-05-10 | 33.6274 | 32.3086 | 33.2298 | 33.8853 | 12 | 1 | 0.0367 | 0.9608 |   |   |   |   |   |   |   |
| 2027-05-17 | 32.5767 | 32.2907 | 33.0613 | 33.7459 | 12 | 1 | 0.0249 | 0.9912 |   |   |   |   |   |   |   |
| 2027-05-24 | 32.0837 | 32.0159 | 32.7628 | 33.4918 | 12 | 1 | 0.0123 | 0.9979 |   |   |   |   |   |   |   |
| 2027-05-31 | 33.9749 | 32.4753 | 33.3468 | 34.1294 | 12 | 1 | 0.0252 | 0.9559 |   |   |   |   |   |   |   |
| 2027-06-07 | 34.1667 | 32.3989 | 33.2492 | 33.8786 | 12 | 1 | 0.0289 | 0.9483 |   |   |   |   |   |   |   |
| 2027-06-14 | 32.9868 | 32.3243 | 33.1373 | 33.7749 | 12 | 1 | 0.0234 | 0.9799 |   |   |   |   |   |   |   |
| 2027-06-21 | 32.2257 | 32.1829 | 32.9287 | 33.5684 | 12 | 1 | 0.0287 | 0.9987 |   |   |   |   |   |   |   |
| 2027-06-28 | 32.9277 | 32.4669 | 33.1393 | 33.7177 | 12 | 1 | 0.0198 | 0.986 |   |   |   |   |   |   |   |
| 2027-07-05 | 34.1345 | 32.5761 | 33.2861 | 33.9335 | 12 | 1 | 0.0138 | 0.9543 |   |   |   |   |   |   |   |
| 2027-07-12 | 33.6274 | 32.4658 | 33.1815 | 33.7885 | 12 | 1 | 0.0162 | 0.9655 |   |   |   |   |   |   |   |
| 2027-07-19 | 32.5767 | 32.3404 | 33.0489 | 33.6682 | 12 | 1 | 0.0187 | 0.9927 |   |   |   |   |   |   |   |
| 2027-07-26 | 32.0837 | 32.1104 | 32.901 | 33.5242 | 12 | 1 | 0.0326 | 1.0008 |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | What each part of the plan is worth, and what could go wrong (4,000 runs each, good to about 1 point) |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Case |   |   | Chance of no default at 9 / 10 / 12 | Most we could write at 90% (A / B / C) | Likely feed, week of 1 Feb, t | Likely feed, week of 1 Mar, t |
|   |   |   |   |   |   |   |   |   | Recommended plan |   |   | 0.9147 | 10 / 10 / 12 | 31.3765 | 31.6221 |
|   |   |   |   |   |   |   |   |   | Carry on as now (14 breeder trays a day) |   |   | 0 | None with B at 6 or more | 19.1675 | 20.2207 |
|   |   |   |   |   |   |   |   |   | Breeder sets to 30 from 18 January, nothing else |   |   | 0 | None with B at 6 or more | 19.2795 | 20.3648 |
|   |   |   |   |   |   |   |   |   | Breeder sets to 30 from 17 December, nothing else |   |   | 0 | None with B at 6 or more | 19.598 | 20.6499 |
|   |   |   |   |   |   |   |   |   | Plan without the curtained bays |   |   | 0 | None with B at 6 or more | 27.2486 | 28.2504 |
|   |   |   |   |   |   |   |   |   | Plan without Sunday cages |   |   | 0.1842 | 5 / 7 / 8 | 28.6008 | 30.3629 |
|   |   |   |   |   |   |   |   |   | Plan without holding trays in December |   |   | 0.8635 | 7 / 9.5 / 12 | 26.2718 | 31.7241 |
|   |   |   |   |   |   |   |   |   | Whole plan starts a week late |   |   | 0.9107 | 8.5 / 11 / 12 | 31.3739 | 31.8322 |
|   |   |   |   |   |   |   |   |   | Whole plan starts two weeks late |   |   | 0.9095 | 9 / 10.5 / 12 | 32.0898 | 31.5952 |
|   |   |   |   |   |   |   |   |   | Curtained bays two weeks late, the rest on time |   |   | 0.9062 | 8.5 / 10.5 / 12 | 31.9414 | 31.553 |
|   |   |   |   |   |   |   |   |   | Nursery average 5% worse than this year |   |   | 0.7518 | 8 / 9.5 / 10.5 | 30.5506 | 31.4886 |
|   |   |   |   |   |   |   |   |   | Lamps tire as the old ones did (16% fewer eggs) |   |   | 0.1353 | 4.5 / 6 / 7 | 27.1081 | 29.8948 |
|   |   |   |   |   |   |   |   |   | Pupation room 1.5 C cooler than last winter |   |   | 0.671 | 6.5 / 8 / 10.5 | 30.4333 | 31.3405 |
|   |   |   |   |   |   |   |   |   | Heating fails in the pupation room, 10 February, as in October |   |   | 0.7512 | 7 / 7 / 12 | 31.3282 | 29.8095 |
|   |   |   |   |   |   |   |   |   | Same failure, and no curtained bays |   |   | 0 | None with B at 6 or more | 27.2486 | 14.6196 |

… (28 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Fit**

| Fit: does the model behave like our colony? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Started from the stock of 15 June and left to run for 26 weeks. It was given only what people did (trays set and held, lamp change), the room temperature and the October heating failure. |   |   |   |   |   |   |   |
| Average weekly error in feed, 26 weeks |   |   |   |   |   |   | 0.0585 |
| Error in total feed over the 26 weeks |   |   |   |   |   |   | -0.0062 |
| Weeks inside the 8-in-10 range, started from 15 June (26 weeks) |   |   |   |   |   |   | 0.8846 |
| Harder test: fitted only to 13 September, then run 13 weeks. Average weekly error |   |   |   |   |   |   | 0.096 |
| Same test: error in total feed (low because the nursery has done better since September) |   |   |   |   |   |   | -0.0865 |
| Pupal clock, from Amber's trial: days between predicted and logged fly-out peak, 152 racks |   |   |   |   |   |   | 0.0 on average |
| Week starting | Feed taken, real t | Feed taken, model t | Error | Eggs collected, real g | Eggs collected, model g | Flies loaded, real | Flies loaded, model |
| 2026-06-15 | 16.3 | 17.7237 | 0.0873 | 745.1 | 734.1 | 315700 | 315554 |
| 2026-06-22 | 15.7 | 17.4678 | 0.1126 | 776.9 | 777.692 | 336900 | 337024 |
| 2026-06-29 | 17.84 | 17.7909 | -0.0028 | 811.9 | 793.883 | 334900 | 333153 |
| 2026-07-06 | 18.12 | 18.7028 | 0.0322 | 760.9 | 791.83 | 340900 | 340561 |
| 2026-07-13 | 16.22 | 18.5395 | 0.143 | 792 | 785.887 | 317700 | 311167 |
| 2026-07-20 | 17.02 | 18.7622 | 0.1024 | 755.2 | 746.13 | 315700 | 313693 |
| 2026-07-27 | 16.85 | 17.7094 | 0.051 | 734.1 | 740.631 | 354200 | 363094 |
| 2026-08-03 | 18.41 | 17.7058 | -0.0382 | 768.7 | 769.745 | 335800 | 329115 |
| 2026-08-10 | 17.83 | 17.6591 | -0.0096 | 960.7 | 890.468 | 362100 | 375734 |
| 2026-08-17 | 19.93 | 19.6523 | -0.0139 | 1115.8 | 1077.28 | 422600 | 429502 |
| 2026-08-24 | 23.31 | 24.2977 | 0.0424 | 1138.3 | 1070.2 | 389000 | 406158 |
| 2026-08-31 | 24.73 | 25.3788 | 0.0262 | 1022.6 | 1043.02 | 375800 | 371846 |
| 2026-09-07 | 24.42 | 24.8594 | 0.018 | 948 | 1005.49 | 409000 | 391511 |
| 2026-09-14 | 22.96 | 23.53 | 0.0248 | 1066.2 | 1054.69 | 396900 | 396119 |
| 2026-09-21 | 26.02 | 24.6121 | -0.0541 | 1028 | 1014.8 | 355700 | 372276 |
| 2026-09-28 | 23.1 | 24.4121 | 0.0568 | 916.4 | 916.277 | 396200 | 401090 |
| 2026-10-05 | 24.43 | 22.2672 | -0.0885 | 878.4 | 937.123 | 376600 | 379689 |
| 2026-10-12 | 21.97 | 21.3114 | -0.03 | 920.9 | 1024.01 | 390200 | 394193 |
| 2026-10-19 | 22.11 | 23.6435 | 0.0694 | 696.7 | 679.095 | 98900 | 92468.2 |
| 2026-10-26 | 20.94 | 20.9558 | 0.0008 | 498 | 471.346 | 137800 | 140333 |
| 2026-11-02 | 10.03 | 10.1062 | 0.0076 | 572.2 | 598.53 | 314500 | 337881 |
| 2026-11-09 | 12.95 | 12.0897 | -0.0664 | 987.6 | 1043.72 | 349900 | 341225 |
| 2026-11-16 | 24.47 | 22.9684 | -0.0614 | 975.9 | 929.658 | 331600 | 323976 |
| 2026-11-23 | 26.64 | 22.2411 | -0.1651 | 988.6 | 917.015 | 329000 | 329127 |
| 2026-11-30 | 24.95 | 21.5491 | -0.1363 | 978 | 949.575 | 345900 | 339566 |
| 2026-12-07 | 24.1 | 22.1451 | -0.0811 | 924.2 | 933.139 | 305100 | 309001 |
| Total | 531.35 | 528.081 | -0.0062 |   |   |   |   |
| Amber's trial PD-26-02, as used |   |   |   |   |   |   |   |
| Temperature, C | Days to peak fly-out | Model, days | Flies out of boxes |   |   |   |   |
| 17 | 39.1 | 38.9333 | 38%, box closed on day 40 with flies still coming out |   |   |   |   |
| 20 | 23.4 | 23.36 | 74% |   |   |   |   |
| 23 | 16.7 | 16.6857 | 80% |   |   |   |   |
| 26 | 13.1 | 12.9778 | 86% |   |   |   |   |
| 29 | 10.6 | 10.6182 | 85% |   |   |   |   |
| 32 | 9.5 | not used | 77% |   |   |   |   |
| 35 | 11.1 | not used | 37% |   |   |   |   |
| The 17 C boxes were closed before the flies had finished. Reading 38% as survival would be wrong; the model uses the trend from the other chambers and our own racks (about 69% at 17 C). |   |   |   |   |   |   |   |
| The model does not know about week-to-week luck in the nursery. That is why it runs low in late November, when 62% of eggs became seedlings against 53% on average. |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: Model**

| Model: the colony, day by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All formulas. Grey rows are log history. Each day follows on from the days before: eggs to seedlings to trays to crates to flies to eggs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Week starting | Room temperature, C | Pupal clock: progress today | Pupal clock: total by morning | Survival carried on the clock | Seedlings out of nursery | Breeder trays set | Production trays held | Tray positions open | Positions free for production trays | Production trays set | Seedlings with no tray | Feed taken, wet t | Positions in use, end of day | Prepupae sieved, breeder trays |
| 2026-10-30 | 2026-10-26 | 23.45 | 0.0625 | 0 | 0 | 2290000 | 16 | 0 |   |   | 221 |   | 2.764 |   |   |
| 2026-10-31 | 2026-10-26 | 23.375 | 0.0621 | 0.0625 | 0.0501 | 1720000 | 17 | 0 |   |   | 164 |   | 2.087 |   |   |
| 2026-11-01 | 2026-10-26 | 23.225 | 0.0612 | 0.1246 | 0.0997 | 1080000 | 18 | 0 |   |   | 99 |   | 1.314 |   |   |
| 2026-11-02 | 2026-11-02 | 23.087 | 0.0604 | 0.1858 | 0.1485 | 850000 | 16 | 0 |   |   | 77 |   | 1.036 |   |   |
| 2026-11-03 | 2026-11-02 | 23.038 | 0.0601 | 0.2462 | 0.1965 | 980000 | 19 | 0 |   |   | 88 |   | 1.189 |   |   |
| 2026-11-04 | 2026-11-02 | 23.188 | 0.061 | 0.3064 | 0.2442 | 1070000 | 17 | 0 |   |   | 98 |   | 1.295 |   |   |
| 2026-11-05 | 2026-11-02 | 22.85 | 0.0591 | 0.3674 | 0.2928 | 1230000 | 10 | 0 |   |   | 118 |   | 1.486 |   |   |
| 2026-11-06 | 2026-11-02 | 22.863 | 0.0591 | 0.4264 | 0.3395 | 1340000 | 9 | 0 |   |   | 129 |   | 1.611 |   |   |
| 2026-11-07 | 2026-11-02 | 22.975 | 0.0598 | 0.4856 | 0.3862 | 1370000 | 12 | 0 |   |   | 131 |   | 1.656 |   |   |
| 2026-11-08 | 2026-11-02 | 22.825 | 0.0589 | 0.5454 | 0.4336 | 1450000 | 11 | 0 |   |   | 139 |   | 1.745 |   |   |
| 2026-11-09 | 2026-11-09 | 22.387 | 0.0564 | 0.6043 | 0.4801 | 1370000 | 10 | 0 |   |   | 132 |   | 1.654 |   |   |
| 2026-11-10 | 2026-11-09 | 22.062 | 0.0546 | 0.6607 | 0.5243 | 1460000 | 9 | 0 |   |   | 141 |   | 1.755 |   |   |
| 2026-11-11 | 2026-11-09 | 21.788 | 0.053 | 0.7153 | 0.5666 | 1430000 | 11 | 0 |   |   | 138 |   | 1.733 |   |   |
| 2026-11-12 | 2026-11-09 | 21.312 | 0.0503 | 0.7683 | 0.6075 | 1410000 | 10 | 0 |   |   | 136 |   | 1.702 |   |   |
| 2026-11-13 | 2026-11-09 | 20.988 | 0.0484 | 0.8186 | 0.6459 | 1610000 | 10 | 0 |   |   | 156 |   | 1.942 |   |   |
| 2026-11-14 | 2026-11-09 | 21.325 | 0.0504 | 0.8671 | 0.6826 | 1450000 | 9 | 0 |   |   | 140 |   | 1.743 |   |   |
| 2026-11-15 | 2026-11-09 | 21.45 | 0.0511 | 0.9175 | 0.7211 | 2010000 | 9 | 0 |   |   | 197 |   | 2.427 |   |   |
| 2026-11-16 | 2026-11-16 | 21.488 | 0.0513 | 0.9685 | 0.7602 | 2130000 | 10 | 0 |   |   | 208 |   | 2.566 |   |   |
| 2026-11-17 | 2026-11-16 | 21.725 | 0.0527 | 1.0198 | 0.7995 | 2560000 | 10 | 0 |   |   | 251 |   | 3.082 |   |   |
| 2026-11-18 | 2026-11-16 | 21.587 | 0.0519 | 1.0725 | 0.84 | 3280000 | 10 | 0 |   |   | 323 |   | 3.946 |   |   |
| 2026-11-19 | 2026-11-16 | 21.337 | 0.0504 | 1.1244 | 0.8798 | 2620000 | 9 | 0 |   |   | 257 |   | 3.147 |   |   |
| 2026-11-20 | 2026-11-16 | 20.887 | 0.0479 | 1.1748 | 0.9184 | 3070000 | 11 | 0 |   |   | 301 |   | 3.689 |   |   |
| 2026-11-21 | 2026-11-16 | 20.962 | 0.0483 | 1.2227 | 0.9545 | 3310000 | 11 | 0 |   |   | 326 |   | 3.989 |   |   |
| 2026-11-22 | 2026-11-16 | 21.275 | 0.0501 | 1.271 | 0.9911 | 3350000 | 9 | 0 |   |   | 331 |   | 4.035 |   |   |
| 2026-11-23 | 2026-11-23 | 21.637 | 0.0522 | 1.3211 | 1.0293 | 3120000 | 11 | 0 |   |   | 307 |   | 3.761 |   |   |
| 2026-11-24 | 2026-11-23 | 22 | 0.0542 | 1.3732 | 1.0694 | 3510000 | 10 | 0 |   |   | 346 |   | 4.222 |   |   |
| 2026-11-25 | 2026-11-23 | 21.775 | 0.0529 | 1.4274 | 1.1114 | 3640000 | 10 | 0 |   |   | 359 |   | 4.378 |   |   |
| 2026-11-26 | 2026-11-23 | 21.038 | 0.0487 | 1.4804 | 1.1522 | 3720000 | 11 | 0 |   |   | 366 |   | 4.469 |   |   |
| 2026-11-27 | 2026-11-23 | 20.625 | 0.0464 | 1.5291 | 1.1892 | 2870000 | 9 | 0 |   |   | 283 |   | 3.459 |   |   |
| 2026-11-28 | 2026-11-23 | 20.887 | 0.0479 | 1.5755 | 1.224 | 2730000 | 11 | 0 |   |   | 267 |   | 3.281 |   |   |
| 2026-11-29 | 2026-11-23 | 20.913 | 0.048 | 1.6234 | 1.2602 | 2550000 | 10 | 0 |   |   | 250 |   | 3.07 |   |   |
| 2026-11-30 | 2026-11-30 | 20.925 | 0.0481 | 1.6714 | 1.2965 | 3220000 | 10 | 0 |   |   | 317 |   | 3.874 |   |   |
| 2026-12-01 | 2026-11-30 | 20.9 | 0.0479 | 1.7195 | 1.3328 | 3150000 | 9 | 0 |   |   | 310 |   | 3.783 |   |   |
| 2026-12-02 | 2026-11-30 | 20.613 | 0.0463 | 1.7674 | 1.3691 | 3720000 | 10 | 0 |   |   | 367 |   | 4.474 |   |   |
| 2026-12-03 | 2026-11-30 | 20.337 | 0.0447 | 1.8137 | 1.4038 | 2910000 | 11 | 0 |   |   | 286 |   | 3.509 |   |   |
| 2026-12-04 | 2026-11-30 | 20.462 | 0.0454 | 1.8584 | 1.4372 | 2610000 | 14 | 0 |   |   | 254 |   | 3.146 |   |   |
| 2026-12-05 | 2026-11-30 | 20.387 | 0.045 | 1.9039 | 1.4712 | 2630000 | 15 | 0 |   |   | 255 |   | 3.165 |   |   |
| 2026-12-06 | 2026-11-30 | 20.425 | 0.0452 | 1.9489 | 1.5048 | 2500000 | 15 | 0 |   |   | 242 |   | 3.009 |   |   |
| 2026-12-07 | 2026-12-07 | 20.475 | 0.0455 | 1.9941 | 1.5386 | 2630000 | 13 | 0 |   |   | 257 |   | 3.175 |   |   |
| 2026-12-08 | 2026-12-07 | 20.462 | 0.0454 | 2.0397 | 1.5726 | 2670000 | 14 | 0 |   |   | 260 |   | 3.218 |   |   |
| 2026-12-09 | 2026-12-07 | 20.425 | 0.0452 | 2.0851 | 1.6066 | 3040000 | 14 | 0 |   |   | 297 |   | 3.662 |   |   |
| 2026-12-10 | 2026-12-07 | 20.512 | 0.0457 | 2.1303 | 1.6404 | 2740000 | 14 | 0 |   |   | 267 |   | 3.302 |   |   |
| 2026-12-11 | 2026-12-07 | 20.562 | 0.046 | 2.1761 | 1.6747 | 3080000 | 14 | 0 |   |   | 301 |   | 3.71 |   |   |
| 2026-12-12 | 2026-12-07 | 20.538 | 0.0459 | 2.2221 | 1.7092 | 2630000 | 14 | 0 |   |   | 256 |   | 3.17 |   |   |
| 2026-12-13 | 2026-12-07 | 20.325 | 0.0447 | 2.268 | 1.7436 | 3200000 | 15 | 0 |   |   | 313 |   | 3.861 |   |   |
| 2026-12-14 | 2026-12-14 | 20.4 | 0.0451 | 2.3126 | 1.7769 | 3,093,490.46 | 14 | 0 | 4200 | 1801 | 302.349 | 0 | 3.7262 | 2701.35 | 44055 |
| 2026-12-15 | 2026-12-14 | 20.213 | 0.044 | 2.3577 | 1.8105 | 3,122,914.43 | 14 | 0 | 4200 | 1736.65 | 305.291 | 0 | 3.7615 | 2768.64 | 40050 |
| 2026-12-16 | 2026-12-14 | 20.087 | 0.0433 | 2.4017 | 1.8433 | 2,946,443.04 | 14 | 0 | 4200 | 1684.36 | 287.644 | 0 | 3.5497 | 2803.28 | 40050 |
| 2026-12-17 | 2026-12-14 | 20.275 | 0.0444 | 2.445 | 1.8754 | 2,968,724.45 | 30 | 10 | 3750 | 1175.72 | 281.872 | 0 | 3.5925 | 2856.16 | 36045 |
| 2026-12-18 | 2026-12-14 | 20.337 | 0.0447 | 2.4894 | 1.9084 | 2,799,891.15 | 30 | 10 | 3750 | 1160.84 | 264.989 | 0 | 3.3899 | 2854.15 | 40050 |
| 2026-12-19 | 2026-12-14 | 20.15 | 0.0437 | 2.5342 | 1.9418 | 2,436,592.37 | 30 | 10 | 3750 | 1133.85 | 228.659 | 0 | 2.9539 | 2844.81 | 44055 |
| 2026-12-20 | 2026-12-14 | 20.012 | 0.0429 | 2.5778 | 1.9742 | 2,580,114.70 | 30 | 10 | 3750 | 1180.19 | 243.012 | 0 | 3.1261 | 2812.82 | 56070 |
| 2026-12-21 | 2026-12-21 | 20.137 | 0.0436 | 2.6207 | 2.0059 | 2,780,826.35 | 30 | 10 | 3750 | 1168.18 | 263.083 | 0 | 3.367 | 2844.9 | 60075 |
| 2026-12-22 | 2026-12-21 | 19.775 | 0.0415 | 2.6643 | 2.0383 | 2,706,010.57 | 30 | 10 | 3750 | 1193.1 | 255.601 | 0 | 3.2772 | 2812.5 | 60075 |
| 2026-12-23 | 2026-12-21 | 19.538 | 0.0402 | 2.7058 | 2.0688 | 2,763,421.52 | 30 | 10 | 3750 | 1212.85 | 261.342 | 0 | 3.3461 | 2798.49 | 52065 |
| 2026-12-24 | 2026-12-21 | 19.512 | 0.04 | 2.746 | 2.0982 | 2,577,616.83 | 30 | 0 | 3750 | 1250.8 | 242.762 | 0 | 3.1231 | 2741.96 | 56070 |
| 2026-12-25 | 2026-12-21 | 19.225 | 0.0384 | 2.786 | 2.1275 | 2,324,068.16 | 30 | 0 | 3750 | 1289.68 | 217.407 | 0 | 2.8189 | 2677.73 | 56070 |

… (219 more rows and more columns in the original file)

**Sheet: Log**

| Log: what really happened |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| History to 13 December is from the colony log and the stock count. To update, type actuals into the yellow cells. The model uses them in place of its own numbers and carries on from there. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Breeder trays set | Production trays set | Production trays held | Prepupae racked, pupation room, from breeder trays | Prepupae racked, pupation room, from held trays | Prepupae racked, curtained bays, from breeder trays | Prepupae racked, curtained bays, from held trays | Flies loaded | Mean pupal weight, mg | Eggs collected, g | Seedlings counted out |   |
| 2026-10-30 | 16 | 221 | 0 | 69700 | 0 | 0 | 0 | 20300 | 147 | 77.5 | 2290000 |   |
| 2026-10-31 | 17 | 164 | 0 | 76600 | 0 | 0 | 0 | 21400 | 144 | 75.8 | 1720000 |   |
| 2026-11-01 | 18 | 99 | 0 | 73700 | 0 | 0 | 0 | 0 |   | 75.3 | 1080000 |   |
| 2026-11-02 | 16 | 77 | 0 | 66900 | 0 | 0 | 0 | 45200 | 145 | 70.4 | 850000 |   |
| 2026-11-03 | 19 | 88 | 0 | 63800 | 0 | 0 | 0 | 24800 | 143 | 66.8 | 980000 |   |
| 2026-11-04 | 17 | 98 | 0 | 71100 | 0 | 0 | 0 | 38200 | 141 | 67.3 | 1070000 |   |
| 2026-11-05 | 10 | 118 | 0 | 70900 | 0 | 0 | 0 | 62400 | 147 | 70.3 | 1230000 |   |
| 2026-11-06 | 9 | 129 | 0 | 68400 | 0 | 0 | 0 | 80000 | 144 | 89.7 | 1340000 |   |
| 2026-11-07 | 12 | 131 | 0 | 77700 | 0 | 0 | 0 | 63900 | 145 | 98.4 | 1370000 |   |
| 2026-11-08 | 11 | 139 | 0 | 78400 | 0 | 0 | 0 | 0 |   | 109.3 | 1450000 |   |
| 2026-11-09 | 10 | 132 | 0 | 74100 | 0 | 0 | 0 | 101700 | 147 | 142.2 | 1370000 |   |
| 2026-11-10 | 9 | 141 | 0 | 71600 | 0 | 0 | 0 | 50000 | 148 | 132.4 | 1460000 |   |
| 2026-11-11 | 11 | 138 | 0 | 65700 | 0 | 0 | 0 | 51700 | 144 | 139.1 | 1430000 |   |
| 2026-11-12 | 10 | 136 | 0 | 76900 | 0 | 0 | 0 | 52500 | 145 | 141.5 | 1410000 |   |
| 2026-11-13 | 10 | 156 | 0 | 73800 | 0 | 0 | 0 | 49600 | 146 | 144.4 | 1610000 |   |
| 2026-11-14 | 9 | 140 | 0 | 65800 | 0 | 0 | 0 | 44400 | 148 | 135.5 | 1450000 |   |
| 2026-11-15 | 9 | 197 | 0 | 64700 | 0 | 0 | 0 | 0 |   | 152.5 | 2010000 |   |
| 2026-11-16 | 10 | 208 | 0 | 66700 | 0 | 0 | 0 | 96700 | 146 | 157 | 2130000 |   |
| 2026-11-17 | 10 | 251 | 0 | 71200 | 0 | 0 | 0 | 46700 | 145 | 152.7 | 2560000 |   |
| 2026-11-18 | 10 | 323 | 0 | 63100 | 0 | 0 | 0 | 47800 | 146 | 128.9 | 3280000 |   |
| 2026-11-19 | 9 | 257 | 0 | 78900 | 0 | 0 | 0 | 48800 | 145 | 117.8 | 2620000 |   |
| 2026-11-20 | 11 | 301 | 0 | 68600 | 0 | 0 | 0 | 49000 | 144 | 131.9 | 3070000 |   |
| 2026-11-21 | 11 | 326 | 0 | 41500 | 0 | 0 | 0 | 42600 | 147 | 141.4 | 3310000 |   |
| 2026-11-22 | 9 | 331 | 0 | 35500 | 0 | 0 | 0 | 0 |   | 146.2 | 3350000 |   |
| 2026-11-23 | 11 | 307 | 0 | 47600 | 0 | 0 | 0 | 91500 | 144 | 167.1 | 3120000 |   |
| 2026-11-24 | 10 | 346 | 0 | 46500 | 0 | 0 | 0 | 47000 | 143 | 144.2 | 3510000 |   |
| 2026-11-25 | 10 | 359 | 0 | 37700 | 0 | 0 | 0 | 48700 | 143 | 132.2 | 3640000 |   |
| 2026-11-26 | 11 | 366 | 0 | 34900 | 0 | 0 | 0 | 49300 | 143 | 128.3 | 3720000 |   |
| 2026-11-27 | 9 | 283 | 0 | 43700 | 0 | 0 | 0 | 46300 | 144 | 137 | 2870000 |   |
| 2026-11-28 | 11 | 267 | 0 | 42600 | 0 | 0 | 0 | 46200 | 147 | 138.1 | 2730000 |   |
| 2026-11-29 | 10 | 250 | 0 | 39100 | 0 | 0 | 0 | 0 |   | 141.7 | 2550000 |   |
| 2026-11-30 | 10 | 317 | 0 | 37000 | 0 | 0 | 0 | 96600 | 147 | 147.1 | 3220000 |   |
| 2026-12-01 | 9 | 310 | 0 | 38000 | 0 | 0 | 0 | 50500 | 148 | 132.1 | 3150000 |   |
| 2026-12-02 | 10 | 367 | 0 | 39600 | 0 | 0 | 0 | 47300 | 146 | 138.9 | 3720000 |   |
| 2026-12-03 | 11 | 286 | 0 | 39700 | 0 | 0 | 0 | 52300 | 146 | 127.5 | 2910000 |   |
| 2026-12-04 | 14 | 254 | 0 | 42400 | 0 | 0 | 0 | 50000 | 145 | 141 | 2610000 |   |
| 2026-12-05 | 15 | 255 | 0 | 35300 | 0 | 0 | 0 | 49500 | 147 | 144.5 | 2630000 |   |
| 2026-12-06 | 15 | 242 | 0 | 42400 | 0 | 0 | 0 | 0 |   | 146.9 | 2500000 |   |
| 2026-12-07 | 13 | 257 | 0 | 45300 | 0 | 0 | 0 | 89500 | 146 | 139.5 | 2630000 |   |
| 2026-12-08 | 14 | 260 | 0 | 35300 | 0 | 0 | 0 | 42500 | 146 | 141.4 | 2670000 |   |
| 2026-12-09 | 14 | 297 | 0 | 46000 | 0 | 0 | 0 | 42100 | 144 | 134.1 | 3040000 |   |
| 2026-12-10 | 14 | 267 | 0 | 40700 | 0 | 0 | 0 | 43200 | 148 | 117.3 | 2740000 |   |
| 2026-12-11 | 14 | 301 | 0 | 37600 | 0 | 0 | 0 | 43200 | 144 | 124.8 | 3080000 |   |
| 2026-12-12 | 14 | 256 | 0 | 44400 | 0 | 0 | 0 | 43700 | 144 | 135.1 | 2630000 |   |
| 2026-12-13 | 15 | 313 | 0 | 36000 | 0 | 0 | 0 | 0 |   | 132 | 3200000 |   |
| 2026-12-14 |   |   |   |   |   |   |   |   |   |   |   | First forecast day. Type actuals from here down. |
| 2026-12-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-16 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-17 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-18 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-19 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-21 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-22 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-23 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-24 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-12-25 |   |   |   |   |   |   |   |   |   |   |   |   |

… (219 more rows in the original file)

**Sheet: Room temp**

| Pupation room temperature, daily |   |   |
|---|---|---|
| Logger PR-2 (3-hourly), averaged 9 am to 9 am. From 13 December the forecast repeats the same date a year earlier, as Walter advised. The gap of 9 to 12 May 2026 is filled in a straight line. |   |   |
| Date | Mean C | Source |
| 2026-10-30 | 23.45 | Logged |
| 2026-10-31 | 23.375 | Logged |
| 2026-11-01 | 23.225 | Logged |
| 2026-11-02 | 23.087 | Logged |
| 2026-11-03 | 23.038 | Logged |
| 2026-11-04 | 23.188 | Logged |
| 2026-11-05 | 22.85 | Logged |
| 2026-11-06 | 22.863 | Logged |
| 2026-11-07 | 22.975 | Logged |
| 2026-11-08 | 22.825 | Logged |
| 2026-11-09 | 22.387 | Logged |
| 2026-11-10 | 22.062 | Logged |
| 2026-11-11 | 21.788 | Logged |
| 2026-11-12 | 21.312 | Logged |
| 2026-11-13 | 20.988 | Logged |
| 2026-11-14 | 21.325 | Logged |
| 2026-11-15 | 21.45 | Logged |
| 2026-11-16 | 21.488 | Logged |
| 2026-11-17 | 21.725 | Logged |
| 2026-11-18 | 21.587 | Logged |
| 2026-11-19 | 21.337 | Logged |
| 2026-11-20 | 20.887 | Logged |
| 2026-11-21 | 20.962 | Logged |
| 2026-11-22 | 21.275 | Logged |
| 2026-11-23 | 21.637 | Logged |
| 2026-11-24 | 22 | Logged |
| 2026-11-25 | 21.775 | Logged |
| 2026-11-26 | 21.038 | Logged |
| 2026-11-27 | 20.625 | Logged |
| 2026-11-28 | 20.887 | Logged |
| 2026-11-29 | 20.913 | Logged |
| 2026-11-30 | 20.925 | Logged |
| 2026-12-01 | 20.9 | Logged |
| 2026-12-02 | 20.613 | Logged |
| 2026-12-03 | 20.337 | Logged |
| 2026-12-04 | 20.462 | Logged |
| 2026-12-05 | 20.387 | Logged |
| 2026-12-06 | 20.425 | Logged |
| 2026-12-07 | 20.475 | Logged |
| 2026-12-08 | 20.462 | Logged |
| 2026-12-09 | 20.425 | Logged |
| 2026-12-10 | 20.512 | Logged |
| 2026-12-11 | 20.562 | Logged |
| 2026-12-12 | 20.538 | Logged |
| 2026-12-13 | 20.325 | Same date last year |
| 2026-12-14 | 20.4 | Same date last year |
| 2026-12-15 | 20.213 | Same date last year |
| 2026-12-16 | 20.087 | Same date last year |
| 2026-12-17 | 20.275 | Same date last year |
| 2026-12-18 | 20.337 | Same date last year |
| 2026-12-19 | 20.15 | Same date last year |
| 2026-12-20 | 20.012 | Same date last year |
| 2026-12-21 | 20.137 | Same date last year |
| 2026-12-22 | 19.775 | Same date last year |
| 2026-12-23 | 19.538 | Same date last year |
| 2026-12-24 | 19.512 | Same date last year |
| 2026-12-25 | 19.225 | Same date last year |

… (219 more rows in the original file)

## SCB-1187\_memo\_clause\_4.docx

[Open the file](output/SCB-1187_memo_clause_4.docx) · Word document, 161 KB

**Terminal Market offer: what to write in clause 4**

To: Latoya Ford, Director of Operations, and Victoria Moretti Ticket: SCB-1187 December 16, 2026

**Write 9, 10 and 12 tonnes a week.** With the building work below, that gives us a 91% chance of never tripping the default clause. The 20 tonnes for our four existing accounts come out first every week.

| **Period**             | **Write in clause 4, t a week** | **Likely room for the Terminal, t a week** | **Room in a bad week (1 in 10 worse), t** |
|------------------------|---------------------------------|--------------------------------------------|-------------------------------------------|
| A: February 1 to 28    | **9.0**                         | 11.4 to 11.8                               | 8.4 (first week) to 11.0                  |
| B: March 1 to April 4  | **10.0**                        | 11.6 to 11.8                               | 10.4 to 11.1                              |
| C: April 5 to August 1 | **12.0**                        | 12.7 to 13.5                               | 11.8 to 12.6                              |

- **What we earn and what we risk.** These numbers commit 290 tonnes, or \$26,680 in fees over the 26 weeks. A default costs \$65,000. That is more than the Terminal would pay us for all 18 tonnes in every week (\$43,056).

- **If Victoria wants more margin,** write 9, 10 and 11. The chance rises to about 95% and the committed fee drops by \$1,564. Under clause 8 we can ask the Terminal for extra tonnes week by week, so most of that need not be lost. Writing 8, 10 and 10 gives 98%.

- **We cannot reach 18 tonnes this term.** Even 10, 11 and 12 drops to 87%.

- **Do not sign unless the curtained bays and Sunday cages go ahead.** Without Sunday cages the chance is 18%. Without the curtained bays, no schedule I tried gave more than about a one in five chance of holding even 6 tonnes in March.

#### Before that: we will be short for our own accounts around New Year

(picture: Line chart of weekly feed capacity with the plan, what is promised, and carrying on as now)

*Feed we can take each week, December 14 to August 1*

Breeder trays were cut to about 10 a day from November 5 to December 3. Those trays supply the flies due from mid-December to mid-January, and nothing can replace them in time. We should take about **16.6 tonnes** in the week of December 28 and **14.9** in the week of January 4, against 20 contracted. The bad-week figures are 14.5 and 12.7. The following week is back to about 20, but could be 17.6.

If we carry on as now, we stay below 20 tonnes until about February 8 and have almost nothing to spare after that. So the work below is worth doing even if you turn the Terminal down.

**I recommend sending two written notices on Thursday.** Pause Cross-Bronx for January 4 to 17, which its agreement allows with 14 days' notice. Tell Inwood to expect up to 3.5 tonnes less in the week of January 4. Together these cover a bad week with no credits due. It will be too late to give notice for the week of December 28, so expect about \$480 in credits, or \$770 in a bad week. Take no spot loads from December 21 to January 17.

#### What has to happen, and by when

| **When**          | **Who**          | **What**                                                                                                                                                                                 |
|-------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wed, Dec 16       | Latoya           | Tell Randy to tag 10 production trays for Thursday and Walter to go ahead. Randy needs the day to tag. If he starts on Friday, no harm done.                                             |
| Thu, Dec 17       | Walter           | Strip three grow-out bays for curtains and crate racks, ready for crates on **Monday, December 21**.                                                                                     |
| Thu, Dec 17       | Randy            | Set **30 breeder trays a day**, up from 14. Go to 32 from February 1 and stay there. Hold back 10 production trays a day through December 23.                                            |
| Thu, Dec 17       | Latoya           | Send the Cross-Bronx and Inwood notices.                                                                                                                                                 |
| Fri, Dec 18, 5 pm | Victoria         | Return the term sheet with the three numbers.                                                                                                                                            |
| Sun, Dec 20       | Cheryl, Terrence | Load a cage every day, Sundays included (four hours of overtime a week).                                                                                                                 |
| By Jan 31         | Cheryl, Walter   | Check the cage lamps' rated hours and have spares in hand. Confirm the nursery can take 245 g of eggs a day; its most so far is 177 g. Fit a low-temperature alarm in the pupation room. |
| Mar 22 to Apr 7   | Walter           | Stop filling the third bay and turn it back to trays. The other two stay curtained to August 1.                                                                                          |

If all of it slips by a week or two, the chance for the Terminal stays at about 91%. Our own accounts would then be short for a week or two longer.

#### Why the flies are the limit, not the trays

Randy is right that about 1,500 tray positions are empty today. Filling them takes seedlings, and those take flies. In winter a breeder tray takes about **55 days** to turn into extra feed: 16 in the tray, 26 in the cool pupation room, then about 13 for eggs and nursery. Starting in mid-January would bring the extra feed in mid-March, not February.

The pupation room also fills up. It holds 360 crates, and at last winter's temperatures each crate sits for almost 30 days, so it can take only about 12 a day. We need about 25. A curtained bay at 27.5 C cuts the 26 days to 12, which is why the bays matter so much. Held trays are quicker still to start, because they are already half grown.

Two points on the trays. The 39 tonnes a week in Randy's email leaves out breeder trays and the curtained bays. With both, trays top out near 32 tonnes through March and 33 after that. And cutting breeder sets does not free up feed: 5,000 seedlings take 7 kg in a breeder tray and 6 kg in a production tray.

#### How far to trust the model

(picture: Line chart of real and modelled weekly feed)

*Feed taken each week, June 15 to December 13: real and model*

I started the model from June's stock and gave it only what we set, the room temperature, the new lamps and the October heating failure. Over 26 weeks it missed by 6% in an average week and by less than 1% in total. In a harder test, fitted only to September 13, it came out 9% low over the next 13 weeks because the nursery improved. I widened the doubt on the nursery to allow for that.

**The 91% does not include these:**

- **Another heating failure.** One like October's in February would cut the chance to about 75%. Clause 9 gives no relief, because the equipment is ours. I assumed the curtained bays would keep their heat.

- **Tired lamps.** The old lamps were costing us about 16% of our eggs. If the new ones fade that far, the chance falls to about 14%.

- **Things we have never done.** We have not put pupae in a curtained bay, run cages at about 100,000 flies every day, or put this many eggs through the nursery.

**I assumed** last winter's pupation room temperatures, as Walter advised; that the four accounts bring exactly 20 tonnes; that a light day can be made up within the week; and that the crew can set about 370 production trays a day, which is close to their busiest day so far. Every other input is listed with its source in the workbook.

## SCB-1187\_weekly\_setting\_plan.pdf

[Open the file](output/SCB-1187_weekly_setting_plan.pdf) · PDF, 7 KB

```
Weekly setting plan: Thursday, December 17, 2026 to the end of March
For Randy and Cheryl. Yellow columns are what to do each day. The others are what the colony model expects to see.
Week
Breeder
trays to
set,
a day
Production
trays to hold,
a day
Crates to
curtained
bays,
a day
Crates to
pupation
room,
a day
Crates in
room Sunday
(max 360)
Flies in
each cage
Eggs a
day, g
Call if eggs
average
below, g
Production
trays to set,
a day
Feed for
the week, t
likely
(cautious)
This week
Dec 17 to Dec 20
30
10
0
9
213
27,000
114
108
255
24.1 (22.6) *
Thu 17: Walter strips three bays. Breeder sets go to
30. Tag 10 trays a day to hold. Sun 20: first Sunday
cage.
Dec 21 to Dec 27
30
10 to Wed,
then 0
12
8
230
25,000
94
84
235
21.2 (19.3)
Mon 21: curtained bays open. Last trays held Wed
23. First held trays sieved Thu 24. No spot loads
until Jan 18.
Dec 28 to Jan 3
30
0
13
10
249
37,000
87
76
180
16.6 (14.5)
Sat 2: the first 30-a-day breeder trays are sieved,
about 25 crates a day from here.
Jan 4 to Jan 10
30
0
13
12
283
77,000
150
139
161
14.9 (12.7)
Low point. Pickups cut to about 12.5 t if Latoya's
notices go out. Flies start from the bays: cages go
from about 37,000 to 77,000.
Jan 11 to Jan 17
30
0
13
12
319
72,000
192
182
224
20.2 (17.6)
Feed climbs from midweek.
Jan 18 to Jan 24
30
0
13
11
358
88,000
186
176
362
31.5 (27.9)
Feed back over 30 t. Room fills up.
Jan 25 to Jan 31
30
0
13
12
355
88,000
200
188
350
30.4 (27.3)
Feb 1 to Feb 7
32
0
13
12
355
93,000
209
196
369
31.4 (28.4)
Mon 1: breeder sets go to 32. Terminal starts, 9 t.
Feb 8 to Feb 14
32
0
13
11
348
98,000
217
204
353
31.5 (29.8)
Feb 15 to Feb 21
32
0
13
13
356
94,000
222
210
355
31.7 (30.6)
Feb 22 to Feb 28
32
0
13
13
349
99,000
216
198
361
31.8 (31.0)
Mar 1 to Mar 7
32
0
13
14
357
98,000
221
207
366
31.6 (30.4)
Terminal 10 t.
Mar 8 to Mar 14
32
0
13
13
353
103,000
225
212
360
31.7 (30.7)
Mar 15 to Mar 21
32
0
13
14
339
107,000
230
217
353
31.7 (30.9)
Mar 22 to Mar 28
32
0
9
18
360
110,000
230
215
358
31.8 (31.1)
Mon 22: stop filling bay 3. Two bays carry on at 8 or
9 a day.
Mar 29 to Apr 4
32
0
9
15
360
105,000
234
219
364
31.8 (31.0)
Bay 3 empties by Apr 5. Walter turns it back, trays
return Wed Apr 7.
* The whole week from Monday, December 14. "Cautious" is the figure we would fall below one week in ten.
How to run it
• Set breeder trays first every day, even when the nursery comes up light. Production trays
take what is left.
• Keep the 30 and 32 steady. If seedlings or prepupae are left over, freeze them. The extra
is our cushion.
• Fill the curtained bays first, about 13 crates a day. Fill one bay before starting the next.
The rest go to the pupation room.
• Load one cage every day, Sundays too, at 120,000 flies at most.
• A held tray stays 7 more days with no feed, then is sieved and crated like a breeder tray.
Tell Latoya the same day if
• Breeder sets miss the number two days running.
• Eggs average below the "call if" figure for a week.
• The curtained bays are not ready on Monday, December 21.
• The pupation room reads under 16 C at any time. Call Walter at once. It did not go below 17 last
winter.
From January 28: ask the Terminal for any extra tonnes by noon each Thursday. Update the model
after each Sunday count.
```
