"""Writes the forecast workbook."""
from forecast import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.utils import get_column_letter as L

F = 'Arial'; NAVY = '1F3A4D'
HEAD = PatternFill('solid', fgColor=NAVY); SOFT = PatternFill('solid', fgColor='E8EEF2'); RED = PatternFill('solid', fgColor='F6D5CF')
AMB = PatternFill('solid', fgColor='FBE9C6'); GRN = PatternFill('solid', fgColor='DCEBDD')
thin = Side(style='thin', color='C5CED5'); BOX = Border(bottom=thin)


def day(t):  # excel value, local clock
    return utc_to_local(t)


def pct(p):
    return 'under 1%' if p < .01 else ('over 99%' if p > .99 else f'{p * 100:.0f}%')


def daypart(t):
    return lab(t)


def put(ws, r, c, v, bold=False, fmt=None, fill=None, color=None, size=10, wrap=False, al=None, italic=False):
    x = ws.cell(r, c, v); x.font = Font(name=F, size=size, bold=bold, color=color, italic=italic)
    if fmt: x.number_format = fmt
    if fill: x.fill = fill
    x.alignment = Alignment(wrap_text=wrap, vertical='top' if wrap else 'center', horizontal=al)
    return x


def text(ws, r, v, c2=8, lines=None, width=112, **k):
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=c2); put(ws, r, 1, v, wrap=True, **k)
    n = lines or max(1, int(np.ceil(len(v) / width))); ws.row_dimensions[r].height = 14 * n + 2
    return r + 1


def table(ws, r, heads, rows, fmts=None, fills=None, hh=30, al=None):
    for j, h in enumerate(heads, 1):
        x = put(ws, r, j, h, bold=True, fill=HEAD, color='FFFFFF', wrap=True, al='left' if j == 1 else 'center'); x.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if j == 1 else 'center')
    ws.row_dimensions[r].height = hh
    for i, row in enumerate(rows):
        for j, v in enumerate(row, 1):
            x = put(ws, r + 1 + i, j, v, fmt=(fmts or {}).get(j), al='left' if j == 1 else 'center'); x.border = BOX
            if fills and (i, j) in fills: x.fill = fills[(i, j)]
    return r + 1 + len(rows)


def setup(ws, widths, landscape=True, freeze=None):
    for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w
    ws.sheet_view.showGridLines = False; ws.page_setup.orientation = 'landscape' if landscape else 'portrait'
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = .5; ws.page_margins.top = ws.page_margins.bottom = .5
    if freeze: ws.freeze_panes = freeze


# ---------------------------------------------------------------- moving sets out
def move_table(f):
    M = SET['moves']; p = lambda s: dt.datetime.strptime(s, '%Y-%m-%d %H:%M'); off, on = p(M['wire_off']), p(M['wire_on'])
    thr = SET['throat_rail_plan_ft'] - SET['plan_minus_navd88_ft']; risk = (f['ens']['yard'] > thr).mean(1); tl = [utc_to_local(x) for x in f['t']]
    now = utc_to_local(f['now']); step = dt.timedelta(minutes=5); dur = dt.timedelta(minutes=M['minutes_per_set']); end = tl[-1]

    def ok(a, b):
        if a < on and b > off: return False
        if a.weekday() < 5:
            for h0, h1 in M['weekday_no_move']:
                x0, x1 = a.replace(hour=h0, minute=0), a.replace(hour=h1, minute=0)
                if a < x1 and b > x0: return False
        return True

    def wet(a, b):
        return max([r for t, r in zip(tl, risk) if a - dt.timedelta(minutes=59) <= t <= b + dt.timedelta(minutes=59)] or [0])

    def slots(call):
        a = max(call + dt.timedelta(hours=M['notice_h']), p(M['sets_in_yard_from'])); safe, late = [], []
        while a < off:
            if ok(a, a + dur):
                (safe if wet(a, a + dur) < .05 else late).append(a); a += dur
            else:
                a += step
        return safe, late
    call = now.replace(minute=0, second=0); calls = []
    while call <= off - dt.timedelta(hours=M['notice_h']):
        s, l = slots(call); calls.append((call, s, l)); call += step
    latest = {}
    for c, s, l in calls:
        for n in range(1, M['siding_spaces'] + 1):
            if len(s) >= n: latest[n] = (c, s[n - 1] + dur)
    return calls, latest, risk, tl


def build(f, path, earlier=()):
    t, det, ens = f['t'], f['det'], f['ens']; off = SET['plan_minus_navd88_ft']; wb = Workbook()
    tr = track_chances(ens['yard']); be = SET['move_usd'] / SET['repair_usd']
    pk = lambda a: np.percentile(a.max(0), [10, 50, 90]); Q, Y, PO = pk(ens['purdy']), pk(ens['yard']) + off, pk(ens['pool'])
    def tm(a, w=None):
        x = t[a.argmax(0)]; x = np.sort(x if w is None else x[w]); return lab(x[int(.1 * len(x))]), lab(x[len(x) // 2]), lab(x[int(.9 * len(x))])
    dq, dy, dp = det['purdy'][:, 0], det['yard'][:, 0] + off, det['pool'][:, 0]
    groups = []
    for g in ('Low', 'Middle', 'Upper'):
        k = [x for x in tr if x['group'] == g]; groups.append(dict(name=g, tracks=f"{k[0]['track']}-{k[-1]['track']}", sets=sum(x['sets'] for x in k), rail=min(x['rail_plan_ft'] for x in k),
                      dam=min(x['damage_plan_ft'] for x in k), p_wet=max(x['p_wet'] for x in k), p=max(x['p_damage'] for x in k),
                      loss=sum(x['exp_loss'] * x['sets'] for x in k), cost=sum(x['move_cost'] * x['sets'] for x in k)))
    verdict = lambda p: ('Move', RED) if p > 1.25 * be else (('Close call', AMB) if p > .75 * be else ('Leave', GRN))
    calls, latest, risk, tl = move_table(f)

    # ---- Summary
    ws = wb.active; ws.title = 'Summary'; setup(ws, [38, 18, 18, 18, 18, 18, 18, 4])
    ws.page_setup.orientation = 'portrait'; ws.page_setup.fitToHeight = 1
    put(ws, 1, 1, 'Oakwater Yard flood forecast', bold=True, size=16, color=NAVY); ws.row_dimensions[1].height = 24
    r = text(ws, 2, f"Rain forecast issued {lab(f['q_run'])}. Coastal forecast issued {lab(f['c_run'])}. Observed rain to {lab(f['t_obs'])}. "
             f"Dam pool {f['pool'][1]:.2f} ft at {lab(f['pool'][0])}, low-level gate {f['gate']:.0f}% open. All times are local clock time.", width=125, color='555555')
    for w in f['warn']:
        r = text(ws, r, 'CHECK: ' + w, fill=RED, bold=True)
    r += 1
    r = text(ws, r, f"High water at the yard is most likely near {Y[1]:.1f} ft on the yard plan, around {tm(ens['yard'])[1]}. Plan for {Y[0]:.1f} to {Y[2]:.1f} ft.", bold=True, size=12, width=100)
    r = text(ws, r, 'The planning range leaves a 1 in 10 chance of a lower peak and a 1 in 10 chance of a higher one. Yard plan feet (NGVD 1929) are the same feet as the top-of-rail figures and the pump house mark.', width=125, color='555555')
    r = table(ws, r + 1, ['Peak, now to end of the forecast', 'Forecasts just as issued', 'Time, as issued', 'Plan for: low (10%)', 'Plan for: middle (50%)', 'Plan for: high (90%)', 'Middle time of peak'], [
        ['River at Purdy Avenue (cfs)', round(float(dq.max()), -1), lab(t[dq.argmax()]), round(Q[0], -1), round(Q[1], -1), round(Q[2], -1), tm(ens['purdy'])[1]],
        ['Yard level (ft, yard plan)', float(dy.max()), lab(t[dy.argmax()]), Y[0], Y[1], Y[2], tm(ens['yard'])[1]],
        ['Yard level (ft NAVD88, logger)', float(dy.max()) - off, lab(t[dy.argmax()]), *(Y - off), tm(ens['yard'])[1]],
        ['Silver Kill Dam pool (ft; spillway 320.0)', float(dp.max()), lab(t[dp.argmax()]), *PO, tm(ens['pool'])[1]]], hh=32)
    for row in range(r - 4, r):
        for c in (2, 4, 5, 6): ws.cell(row, c).number_format = '#,##0' if row == r - 4 else '0.0'
    r = text(ws, r, 'The as-issued run spreads each 6-hour rain amount evenly. Real storms come in bursts, so it tends to run low at the peak (see Past storms). Use the planning range for decisions.', width=125, color='555555')
    put(ws, r + 1, 1, 'Chance of water damage by track group', bold=True, size=12, color=NAVY)
    rows = [[f"{g['name']} (tracks {g['tracks']})", g['sets'], g['rail'], g['dam'], pct(g['p_wet']), pct(g['p']), verdict(g['p'])[0]] for g in groups]
    r = table(ws, r + 2, ['Group', 'Sets', 'Lowest top of rail (ft)', 'Damage starts at (ft)', 'Chance water is over the rail', 'Chance of damage', 'On cost alone'], rows, {3: '0.0', 4: '0.00'}, {(i, 7): verdict(g['p'])[1] for i, g in enumerate(groups)}, hh=32)
    r = text(ws, r, f"Damage starts {SET['damage_depth_in']} inches above top of rail. Moving a set pays when its chance of damage is above {be * 100:.1f}% (${SET['move_usd']:,} to move, ${SET['repair_usd']:,} to repair). Close call means within a quarter of that.", width=125, color='555555')
    wetq = [(a, b) for a, b in zip(tl, risk)]; w10 = next((a for a, b in wetq if b >= .10), None); w50 = next((a for a, b in wetq if b >= .5), None)
    if w10:
        s = f"Throat switch (rail at {SET['throat_rail_plan_ft']} ft): the chance of water over the rail passes 10% by {lab(local_to_utc(w10))}" + (f" and 50% by {lab(local_to_utc(w50))}." if w50 else '.')
    else:
        s = 'Throat switch: the chance of water over the rail stays under 10%.'
    r = text(ws, r + 1, s)
    if earlier:
        put(ws, r + 1, 1, 'Compared with earlier runs', bold=True, size=12, color=NAVY)
        r = table(ws, r + 2, ['Run', 'Yard peak, middle (ft)', 'Yard peak, high (ft)', 'River peak, middle (cfs)', 'Low: chance of damage', 'Middle: chance of damage', 'Upper: chance of damage'],
                  [[e['run'], float(e['y50']), float(e['y90']), float(e['q50']), pct(float(e['p_low'])), pct(float(e['p_mid'])), pct(float(e['p_up']))] for e in list(earlier)[-5:]], {2: '0.0', 3: '0.0', 4: '#,##0'}, hh=32)
    rchart = r + 1

    # ---- Hourly forecast
    wh = wb.create_sheet('Hourly forecast'); setup(wh, [18, 11, 10, 10, 11, 11, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11], freeze='B5')
    put(wh, 1, 1, 'Hourly forecast', bold=True, size=14, color=NAVY)
    put(wh, 2, 1, 'Yard levels are yard plan feet (NGVD 1929). Subtract 1.09 for NAVD88, the logger datum. Columns B to H use the forecasts just as issued. Columns I to N are the planning range hour by hour; the highs of different hours do not all belong to one storm.', color='555555')
    for c0, c1, s in ((2, 8, 'Forecasts taken just as issued'), (9, 11, 'River at Purdy Ave, planning range'), (12, 14, 'Yard level, planning range'), (15, 18, 'Chance in that hour')):
        wh.merge_cells(start_row=3, start_column=c0, end_row=3, end_column=c1); put(wh, 3, c0, s, bold=True, fill=SOFT, al='center')
    W = (16.4 * WA + 22 * WB) / 38.4; nd = SET['navd88_minus_mllw_ft']
    qp = np.percentile(ens['purdy'], [10, 50, 90], axis=1); yp = np.percentile(ens['yard'], [10, 50, 90], axis=1) + off
    H_ = ['Local time', 'Basin rain (in)', 'Tide (ft MLLW)', 'Surge, middle (ft)', 'Sound level (ft, yard plan)', 'Dam pool (ft)', 'River at Purdy Ave (cfs)', 'Yard level (ft)', 'Low 10% (cfs)', 'Middle 50% (cfs)', 'High 90% (cfs)', 'Low 10% (ft)', 'Middle 50% (ft)', 'High 90% (ft)', 'Throat rail under water', 'Low tracks at damage', 'Middle tracks at damage', 'Upper tracks at damage']
    yl = ens['yard'] + off; rows = []
    for i in range(len(t)):
        rows.append([day(t[i]), float(f['Rf'][i] @ W), f['tide'][i], f['surge'][i, 1], f['tide'][i] + f['surge'][i, 1] - nd + off, dp[i], round(float(dq[i])), dy[i], *[round(float(x)) for x in qp[:, i]], *yp[:, i], float(risk[i]), *[float((yl[i] >= g['dam']).mean()) for g in groups]])
    e = table(wh, 4, H_, rows, {1: 'ddd mmm d, h AM/PM', 2: '0.00', 3: '0.0', 4: '0.0', 5: '0.0', 6: '0.0', 7: '#,##0', 8: '0.0', 9: '#,##0', 10: '#,##0', 11: '#,##0', 12: '0.0', 13: '0.0', 14: '0.0', 15: '0%', 16: '0%', 17: '0%', 18: '0%'}, hh=44)
    wh.print_title_rows = '3:4'
    for i in range(len(t)):
        for c, lev in ((8, dy[i]), (13, yp[1, i]), (14, yp[2, i])):
            if lev >= groups[0]['dam']: wh.cell(5 + i, c).fill = RED
            elif lev >= groups[0]['rail']: wh.cell(5 + i, c).fill = AMB
    put(wh, e + 1, 1, 'Amber: above the lowest rail on the Low tracks. Red: at or above the level that damages sets there.', color='555555')

    # chart data (kept on its own sheet)
    wc = wb.create_sheet('Chart data'); setup(wc, [14] + [13] * 11)
    cut = [i for i in range(len(t)) if utc_to_local(t[i]) >= utc_to_local(t[0]).replace(hour=0)]
    hd = ['Hour', 'River, as issued', 'River, low 10%', 'River, middle', 'River, high 90%', 'Yard, as issued', 'Yard, low 10%', 'Yard, middle', 'Yard, high 90%', f"Damage, Low tracks ({groups[0]['dam']:.1f} ft)", f"Damage, Middle tracks ({groups[1]['dam']:.1f} ft)", f"Damage, Upper tracks ({groups[2]['dam']:.1f} ft)"]
    table(wc, 1, hd, [[utc_to_local(t[i]).strftime('%a ') + utc_to_local(t[i]).strftime('%I %p').lstrip('0'), float(dq[i]), *map(float, qp[:, i]), float(dy[i]), *map(float, yp[:, i]), *[g['dam'] for g in groups]] for i in cut], {j: ('0' if j < 6 else '0.0') for j in range(2, 13)}, hh=44)
    n = len(cut) + 1
    def chart(title, c0, c1, ytitle, cols, anchor, ymin=None, fmt='0'):
        ch = LineChart(); ch.title = title; ch.height = 8.6; ch.width = 27; ch.add_data(Reference(wc, min_col=c0, max_col=c1, min_row=1, max_row=n), titles_from_data=True); ch.set_categories(Reference(wc, min_col=1, min_row=2, max_row=n))
        for s, (col, dash, w) in zip(ch.series, cols):
            s.graphicalProperties.line.solidFill = col; s.graphicalProperties.line.width = int(w * 12700); s.smooth = False
            if dash: s.graphicalProperties.line.dashStyle = dash
        ch.x_axis.tickLblSkip = 12; ch.x_axis.tickMarkSkip = 12; ch.x_axis.delete = False; ch.y_axis.delete = False; ch.y_axis.title = ytitle; ch.legend.position = 'b'; ch.y_axis.number_format = fmt; ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill='E3E7EA')); ch.x_axis.tickLblPos = 'low'
        if ymin is not None: ch.y_axis.scaling.min = ymin
        ws.add_chart(ch, anchor)
    chart('Yard level (ft, yard plan)', 6, 12, 'ft', [('666666', 'sysDash', 1.5), ('8FB3C9', None, 1.25), (NAVY, None, 2.5), ('C0392B', None, 1.5), ('E0A030', 'dash', 1.75), ('D0702A', 'dash', 1.25), ('8B1A1A', 'dash', 1.25)], f'A{rchart}')
    chart('River at Purdy Avenue (cfs)', 2, 5, 'cfs', [('666666', 'sysDash', 1.5), ('8FB3C9', None, 1.25), (NAVY, None, 2.5), ('C0392B', None, 1.5)], f'A{rchart + 18}', 0, '#,##0')

    # ---- Tracks
    wt = wb.create_sheet('Chance by track', 2); setup(wt, [10, 10, 8, 14, 14, 16, 14, 18, 16, 14])
    put(wt, 1, 1, 'Chance of water damage on each track', bold=True, size=14, color=NAVY)
    r = text(wt, 2, f"Chances are the share of {ens['yard'].shape[1]:,} storms, each a plausible version of this forecast, in which the yard peak reaches the level shown. They assume water stands level across the yard, as the storm sheet says.", c2=10, width=125, color='555555')
    r = table(wt, r + 1, ['Track', 'Group', 'Sets', 'Lowest top of rail (ft, plan)', 'Damage starts at (ft, plan)', 'Same level on logger (ft NAVD88)', 'Chance water is over the rail', 'Chance of damage', 'Expected repair if left ($)', 'Cost to move ($)'],
              [[k['track'], k['group'], k['sets'], k['rail_plan_ft'], k['damage_plan_ft'], k['damage_plan_ft'] - off, k['p_wet'], k['p_damage'], round(k['exp_loss'] * k['sets'], -3), k['move_cost'] * k['sets']] for k in tr],
              {4: '0.0', 5: '0.00', 6: '0.00', 7: '0%', 8: '0.0%', 9: '#,##0', 10: '#,##0'}, {(i, 8): verdict(k['p_damage'])[1] for i, k in enumerate(tr)}, hh=46)
    r = table(wt, r + 1, ['Group', 'Tracks', 'Sets', 'Expected repair if left ($)', 'Cost to move ($)', 'Net saving from moving ($)', 'On cost alone'], [[g['name'], g['tracks'], g['sets'], round(g['loss'], -3), g['cost'], round(g['loss'], -3) - g['cost'], verdict(g['p'])[0]] for g in groups], {4: '#,##0', 5: '#,##0', 6: '#,##0;-#,##0'}, hh=32)
    r = text(wt, r, 'Expected repair is the average cost over many such storms. It leaves out passenger disruption after the storm and the time to get damaged sets back, both of which favor moving.', c2=10, width=125, color='555555')

    # ---- Moves
    wm = wb.create_sheet('Move windows', 3); setup(wm, [26, 22, 22, 26, 24, 14, 14, 14]); M = SET['moves']; p0 = dt.datetime.strptime(M['sets_in_yard_from'], '%Y-%m-%d %H:%M')
    put(wm, 1, 1, 'When sets can move', bold=True, size=14, color=NAVY)
    r = text(wm, 2, f"Uses the storm sheet rules: {M['notice_h']} hours' notice, one set every {M['minutes_per_set']} minutes, no moves 6 to 10 am or 4 to 8 pm on weekdays, overhead wire off from {lab(local_to_utc(dt.datetime.strptime(M['wire_off'], '%Y-%m-%d %H:%M')))}. A move must finish inside its window. {M['siding_spaces']} siding spaces.", c2=6, width=120, color='555555')
    if latest:
        put(wm, r + 1, 1, 'Latest call for a given number of sets', bold=True, size=12, color=NAVY)
        r = table(wm, r + 2, ['Sets to move', 'Call crews no later than', 'Last set clear by'], [[n, lab(local_to_utc(a)), lab(local_to_utc(b))] for n, (a, b) in sorted(latest.items())])
        r = text(wm, r, 'Counts only moves made while the chance of water over the throat rail is under 5%. If crews are already on duty, extra sets need no new notice, only a free slot.', c2=6, width=110, color='555555')
        put(wm, r + 1, 1, 'What each call time allows', bold=True, size=12, color=NAVY); rows = []
        for c, s, l in calls:
            if c.minute == 0 and c + dt.timedelta(hours=M['notice_h']) >= p0: rows.append([lab(local_to_utc(c)), lab(local_to_utc(c + dt.timedelta(hours=M['notice_h']))), len(s), lab(local_to_utc(s[0])) if s else 'none', len(l)])
        r = table(wm, r + 2, ['Crews called at', 'Crews ready at', 'Sets that can clear', 'First move', 'Extra moves with the throat at risk'], rows, hh=32)
    else:
        r = text(wm, r + 1, 'A crew called now would not be ready in time to move a set before the wire goes off. Crews already on duty may still have a slot. Check with Power and the yard.', c2=6, bold=True, fill=RED)
    text(wm, r + 1, 'The hour-by-hour chance of water over the throat rail is in column O of the Hourly forecast sheet.', c2=6, color='555555')

    past_sheet(wb); april_sheet(wb); data_sheet(wb, f)
    wb.move_sheet('Chart data', offset=len(wb.sheetnames) - 1 - wb.sheetnames.index('Chart data'))
    wb.properties.creator = ''
    wb.save(path)
    return dict(run=str(f['q_run']), made_from=lab(f['now']), q50=Q[1], q90=Q[2], y10=Y[0], y50=Y[1], y90=Y[2], p_low=groups[0]['p'], p_mid=groups[1]['p'], p_up=groups[2]['p'], groups=groups, Q=Q, Y=Y, risk=risk, tl=tl, latest=latest)


def past_sheet(wb):
    p = os.path.join(HERE, 'past_storms.json')
    if not os.path.exists(p): return
    D = load_json('past_storms.json'); off = SET['plan_minus_navd88_ft']; ws = wb.create_sheet('Past storms'); setup(ws, [24, 13, 13, 13, 13, 13, 13, 13, 13, 13, 14])
    A, Y, B = D['observed_rain'], D['yard'], D['forecasts']; r_ = np.array([a['mod_q'] / a['obs_q'] for a in A]); ey = np.array([y['mod'] - y['obs'] for y in Y])
    big = [b for b in B if b['obs_q'] and b['f_rain'] > 1.5]; by = [b for b in big if b['obs_y']]; ri = np.array([b['q_issued'] / b['obs_q'] for b in big])
    inq = sum(b['q10'] <= b['obs_q'] <= b['q90'] for b in big); iny = sum(b['y10'] <= b['obs_y'] <= b['y90'] for b in by); ei = np.array([b['y_issued'] - b['obs_y'] for b in by])
    s23 = next(b for b in B if b['run'].startswith('20230927')); lead = [b['lead'] for b in big]
    put(ws, 1, 1, 'Past storms, and how far to trust this forecast', bold=True, size=14, color=NAVY); r = 3
    hp = os.path.join(HERE, 'holdout.json'); ex = load_json('holdout.json')['lines'] if os.path.exists(hp) else []
    for s in (
        f"With the rain known, the model is good. Across {len(A)} floods above 900 cfs since August 2021, its peak flow was typically within {np.exp(np.log(r_).std()) * 100 - 100:.0f}% of the gauge and within about an hour. Yard peaks were within 0.25 ft in {int((abs(ey) < .25).sum())} of {len(ey)} logged events. The two large misses, both about 1 ft, were July 2023 (too high) and September 2023 (too low).",
        *ex[:1],
        f"Two to three days ahead, most of the error is in the rain forecast. For {len(big)} archived storms with at least 1.5 inches forecast, the as-issued peak flow ranged from {ri.min():.2f} to {ri.max():.2f} times what happened, and was low in {int((ri < 1).sum())} of {len(big)}. The usual shortfall was {100 - np.exp(np.median(np.log(ri))) * 100:.0f}%.",
        f"The planning range did its job. It is meant to hold 8 peaks in 10. It held {inq} of {len(big)} flow peaks and {iny} of {len(by)} yard peaks.",
        f"On 27 September 2023, two days before the flood that cost ten sets, this method would have given {s23['y_issued'] + off:.1f} ft as issued and a planning range of {s23['y10'] + off:.1f} to {s23['y90'] + off:.1f} ft. The mark on the pump house is 12.5 ft.",
        f"Peaks more than about {max(lead)} hours after the rain forecast is issued have not been tested. No past surge forecasts are on file, so the yard tests below used the tide that occurred. The real yard error two or three days ahead will be somewhat larger.",
        'Only one storm in the yard record has passed 8 ft (yard plan 9 ft), so the level-from-flow relation up there rests on September 2023. When that storm was left out of the fit, the relation still came within 0.25 ft of its peak. River flows above 3,000 cfs are estimates from an extended rating, not measurements.',
        'The dam with its gate shut and pool high has no precedent in a storm. The model handles it from the District\'s storage and spillway tables, which matched the April 2026 pool log (see April 2026 storm).', *ex[1:]):
        r = text(ws, r, s, c2=11, width=135)
    r += 1; put(ws, r, 1, 'A. Archived forecasts run through the model (storms with at least 1.5 in forecast)', bold=True, size=12, color=NAVY)
    rows = [[b['run'][:4] + '-' + b['run'][4:6] + '-' + b['run'][6:8] + ' 12Z', b['f_rain'], b['o_rain'], b['lead'], round(b['q_issued']), round(b['q10']), round(b['q90']), round(b['obs_q']), b['y_issued'] + off if b['obs_y'] else '', f"{b['y10'] + off:.1f} to {b['y90'] + off:.1f}" if b['obs_y'] else '', b['obs_y'] + off if b['obs_y'] else 'no logger'] for b in big]
    fl = {}
    for i, b in enumerate(big):
        if not b['q10'] <= b['obs_q'] <= b['q90']: fl[(i, 8)] = AMB
        if b['obs_y'] and not b['y10'] <= b['obs_y'] <= b['y90']: fl[(i, 11)] = AMB
    r = table(ws, r + 1, ['Forecast run', 'Rain forecast (in)', 'Rain observed (in)', 'Hours to peak', 'Flow as issued (cfs)', 'Range, low (cfs)', 'Range, high (cfs)', 'Flow observed (cfs)', 'Yard as issued (ft, plan)', 'Yard range (ft, plan)', 'Yard observed (ft, plan)'], rows, {2: '0.0', 3: '0.0', 5: '#,##0', 6: '#,##0', 7: '#,##0', 8: '#,##0', 9: '0.0', 11: '0.0'}, fl, hh=46)
    r = text(ws, r, 'Amber: the observed peak fell outside the planning range. Storms were picked for the archive because rain was expected or fell, so false alarms may be under-counted.', c2=11, width=135, color='555555')
    r += 1; put(ws, r, 1, 'B. Observed rain run through the model: river peaks above 900 cfs', bold=True, size=12, color=NAVY)
    r = table(ws, r + 1, ['Peak time (local)', 'Dam', '48-h rain (in)', 'Flow observed (cfs)', 'Flow modeled (cfs)', 'Modeled / observed', 'Timing error (h)', 'Yard observed (ft, plan)', 'Yard modeled (ft, plan)'],
              [[day(np.datetime64(a['peak_time'])), a['dam'], a['rain48'], round(a['obs_q']), round(a['mod_q']), a['mod_q'] / a['obs_q'], a['dt'], a['obs_y'] + off if a['obs_y'] else '', a['mod_y'] + off if a['obs_y'] else ''] for a in A],
              {1: 'mmm d, yyyy h AM/PM', 3: '0.0', 4: '#,##0', 5: '#,##0', 6: '0.00', 7: '+0;-0;0', 8: '0.0', 9: '0.0'}, hh=46)
    r = text(ws, r, 'Dam: old is the fixed weir before 1 November 2023, new is the detention dam. The model was fitted to this same record, so table A and the held-out test above are the fairer guides to new storms.', c2=11, width=135, color='555555')
    r += 1; put(ws, r, 1, 'C. Yard peaks for every logged event, observed rain and tide', bold=True, size=12, color=NAVY)
    r = table(ws, r + 1, ['Event start (local)', 'Event', 'Tide peak (ft, plan)', 'River peak (cfs)', 'Yard observed (ft, plan)', 'Yard modeled (ft, plan)', 'Error (ft)'], [[day(np.datetime64(y['start'])), y['event'], y['tide'] + off, round(y['q']), y['obs'] + off, y['mod'] + off, round(y['mod'] - y['obs'], 1) + 0.0] for y in Y], {1: 'mmm d, yyyy', 3: '0.0', 4: '#,##0', 5: '0.0', 6: '0.0', 7: '+0.0;-0.0;0.0'}, hh=32)


def april_sheet(wb):
    p = os.path.join(HERE, 'april_2026.json')
    if not os.path.exists(p): return
    D = load_json('april_2026.json'); off = SET['plan_minus_navd88_ft']; ws = wb.create_sheet('April 2026 storm'); setup(ws, [24, 15, 15, 15, 15, 15, 15, 15])
    rail = SET['tracks'][0]['rail_plan_ft']; put(ws, 1, 1, 'Storm of April 18-19, 2026: estimated peaks', bold=True, size=14, color=NAVY)
    r = text(ws, 3, f"For Fatima Vasquez: our estimate does not support the contractor. Water at the yard most likely peaked near {D['best_y'] + off:.1f} ft at about {D['best_y_time'].split(', ')[1]} on Sunday, April 19, about {(rail - D['best_y'] - off) * 12:.0f} inches below the lowest rail on Track 1 ({rail:.1f} ft). It is an estimate, and there is about a 1 in {round(1 / D['p_over_rail'])} chance that water did reach that rail.", bold=True, size=11, width=105)
    r = table(ws, r + 1, ['', 'Best estimate', 'Time of peak', 'Likely range, low', 'Likely range, high'], [
        ['Peak flow at Purdy Avenue (cfs)', round(D['best_q'], -2), D['best_q_time'], round(D['q'][0], -2), round(D['q'][2], -2)],
        ['Peak yard level (ft, yard plan)', D['best_y'] + off, D['best_y_time'], D['y'][0] + off, D['y'][2] + off],
        ['Peak yard level (ft NAVD88)', D['best_y'], D['best_y_time'], D['y'][0], D['y'][2]],
        ['Track 1 lowest top of rail (ft, yard plan)', rail, '', '', '']], hh=30)
    for row in range(r - 4, r):
        for c in (2, 4, 5): ws.cell(row, c).number_format = '#,##0' if row == r - 4 else '0.0'
    for c in range(1, 2): ws.column_dimensions['A'].width = 38
    r += 1
    for s in ('The likely range holds 8 chances in 10. The peak yard time could be anywhere from about 2 to 4 AM.',
              f"Basis: hourly rain at three gauges ({D['rain'][0]:.1f} in at Cranberry Hill, {D['rain'][1]:.1f} in at Merritt Field, {D['rain'][2]:.1f} in at Purdy Avenue), our river gauge until it was lost ({D['last_gauge'][1]:.0f} cfs at {D['last_gauge'][0].split(', ')[1]} on April 18), the dam pool log, and the observed tide at Mamaquid Point.",
              f"The tide peaked at {D['tide_time'].split(', ')[1]} and the river at {D['best_q_time'].split(', ')[1]}, so the two did not line up. With the tide as it was at the yard peak, the river would have needed about {round(D['q_needed'], -2):,.0f} cfs to reach the rail.",
              'The yard level is for water backing up from the river and the Sound. It does not cover rain ponding locally on Track 1 because of a blocked drain. Photographs, or a surveyed water mark, would settle the point.',
              'Rail elevations are on the 1978 yard plan (NGVD 1929) and the logger is on NAVD88. The two differ by 1.09 ft and have been put on the same footing here. Comparing them directly would be wrong by about a foot.'):
        r = text(ws, r, s, width=118)
    r += 1; put(ws, r, 1, 'Check against the dam pool log', bold=True, size=12, color=NAVY)
    r = table(ws, r + 1, ['Reading (local)', 'Pool read (ft)', 'Pool modeled (ft)', 'Dam outflow at that reading (cfs)'], [[x['time'], x['obs'], x['model'], round(x['outflow'])] for x in D['pool']], {2: '0.0', 3: '0.0', 4: '#,##0'}, hh=44)
    r += 1; put(ws, r, 1, 'Hourly estimate', bold=True, size=12, color=NAVY)
    table(ws, r + 1, ['Local time', 'Basin rain (in)', 'Tide (ft, yard plan)', 'Gauge reading (cfs)', 'Estimated flow (cfs)', 'Yard level (ft, yard plan)', 'Yard, low 10%', 'Yard, high 90%'], [[day(np.datetime64(h['time'])), h['rain'], h['tide'] + off, h['gauge'] if h['gauge'] is not None else 'out', round(h['q']), h['y'] + off, h['y10'] + off, h['y90'] + off] for h in D['hourly'][:36]], {1: 'ddd mmm d, h AM/PM', 2: '0.00', 3: '0.0', 4: '0', 5: '#,##0', 6: '0.0', 7: '0.0', 8: '0.0'}, hh=44)


def data_sheet(wb, f):
    ws = wb.create_sheet('Data and method'); setup(ws, [34, 100])
    put(ws, 1, 1, 'Data and method', bold=True, size=14, color=NAVY); U = SET['uncertainty']; y = PAR['yard']; kq, qv = f['river']; mq = f['model_q_at_reading']
    rows = [('This run', None),
        ('Observed rain', f"To {lab(f['t_obs'])}"),
        ('River reading', 'None' if kq is None else f"{qv:,.0f} cfs at {lab(kq)}" + (f" (model gave {mq:,.0f}). The difference is carried forward and fades over about 12 hours." if mq is not None else '')),
        ('Dam', f"Pool {f['pool'][1]:.2f} ft at {lab(f['pool'][0])}. Gate {f['gate']:.0f}% open" + (', so only the 8-inch siphon (3 cfs) drains the pond below the spillway at 320.0 ft. ' if f['gate'] <= 0 else '. ') + f"Room left below the spillway: {max(0, np.interp(320, EL, ST) - np.interp(f['pool'][1], EL, ST)):,.0f} ac-ft, or {max(0, np.interp(320, EL, ST) - np.interp(f['pool'][1], EL, ST)) / (16.4 * 640 / 12):.2f} inches of runoff from the land above it."),
        ('Elevations', None),
        ('Yard plan and logger', 'Rails, the throat and the pump house mark are on the 1978 yard plan (NGVD 1929). The logger is on NAVD88. Yard plan = NAVD88 + 1.09 ft. This comes from 29 September 2023: painted mark 12.5 ft, logger peak 11.41 ft. It should be confirmed by survey.'),
        ('Tide', 'Mamaquid Point heights are on MLLW. NAVD88 = MLLW - 4.21 ft, from the station datum table.'),
        ('Times', 'Rain, tide and forecasts are UTC. The yard logger stays on Eastern Standard Time. River and dam readings are local clock time. Everything here is converted to local clock time.'),
        ('How the model works', None),
        ('Runoff', 'A soil-moisture account for the land above the dam (16.4 sq mi) and below it (22 sq mi) turns hourly rain into runoff, using the gauge weights in the basin data. Snow and evaporation are included.'),
        ('Silver Kill Dam', 'Inflow is stored and released through the gate and spillway tables in District document SK-23-041, starting from the latest pool reading. Dam outflow reaches Purdy Avenue in about 2 to 3 hours. Above 326 ft the tables are extended with the same spillway formula.'),
        ('Yard level', f"Depends on river flow, local storm-sewer runoff and the Sound together. Fitted to 28 logged events. The tide reaches the yard about {y['lag_tide_h']:.0f} hour after Mamaquid Point and the river about {y['lag_river_h'] * 60:.0f} minutes after Purdy Avenue."),
        ('Planning range', f"{U['members']:,} versions of the storm. Rain total, timing, duration and burstiness vary as they did in the 21 largest archived forecasts. Total rain error (one standard deviation) is about {U['rain_total_sd'] * 100:.0f}%. Surge follows the forecast's own 10, 50 and 90 percent values. Runoff error is about {np.hypot(U['flow_sd'], U['flow_area_sd']) * 100:.0f}% and yard level error {U['yard_sd_low']} to {U['yard_sd_high']} ft."),
        ('Assumptions to know about', None),
        ('Surge and rain errors', 'Only weakly linked (correlation 0.2). There is no archive of surge forecasts to test this. Trying 0 and 0.6 changed the damage chances by about a point.'),
        ('Dam stays sound and the gate stays shut', 'The District says the gate cannot be opened before 6 November. The model does not consider damage to the dam or the new work below it, or debris on the spillway.'),
        ('Wind waves, blocked culverts', 'Not included.'),
        ('Sets in the yard and wire', SET['moves']['sets_in_note'] + ' ' + SET['moves']['wire_on_note'])]
    r = 3
    for a, b in rows:
        if b is None: r += 1; put(ws, r, 1, a, bold=True, size=12, color=NAVY); r += 1; continue
        put(ws, r, 1, a, bold=True, wrap=True); put(ws, r, 2, b, wrap=True); ws.row_dimensions[r].height = 14 * int(np.ceil(len(b) / 105)) + 3; r += 1
