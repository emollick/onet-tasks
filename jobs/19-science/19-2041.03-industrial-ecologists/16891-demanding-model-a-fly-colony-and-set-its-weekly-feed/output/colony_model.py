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
