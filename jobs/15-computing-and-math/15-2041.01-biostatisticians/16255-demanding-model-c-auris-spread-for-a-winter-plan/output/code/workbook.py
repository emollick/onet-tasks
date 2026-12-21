"""Writes the Excel workbook from results.pkl. The Costs sheet uses live formulas; model results are values."""
import pandas as pd, numpy as np, json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.chart import LineChart, Reference
import config as C
from facts import facts
H = PatternFill('solid', fgColor='1F3B57'); INP = Font(name='Calibri', size=11, color='0000FF'); LIGHT = PatternFill('solid', fgColor='E8EEF4'); PICK = PatternFill('solid', fgColor='FFF2CC')
thin = Side(style='thin', color='BFC7D0'); WR = Alignment(wrap_text=True, vertical='top', horizontal='left')

def sheet(wb, name, title, sub=None, widths=()):
    ws = wb.create_sheet(name); ws['A1'] = title; ws['A1'].font = Font(name='Calibri', size=14, bold=True, color='1F3B57')
    if sub: ws['A2'] = sub; ws['A2'].font = Font(name='Calibri', italic=True, color='555555')
    for i, w in enumerate(widths): ws.column_dimensions[L(i+1)].width = w
    ws.sheet_view.showGridLines = False; ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; return ws
def head(ws, r, cols, c0=1):
    for j, c in enumerate(cols):
        x = ws.cell(r, c0+j, c); x.font = Font(name='Calibri', bold=True, color='FFFFFF'); x.fill = H; x.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if j == 0 and c0 == 1 else 'center')
def row(ws, r, vals, fmt=None, font=None, fill=None, c0=1, left=()):
    for j, v in enumerate(vals):
        x = ws.cell(r, c0+j, v); x.border = Border(bottom=thin)
        x.alignment = WR if j == 0 or j in left or j in getattr(ws, 'leftcols', ()) or (isinstance(v, str) and len(v) > 34 and not v.startswith('=')) else Alignment(horizontal='center', vertical='top', wrap_text=True)
        x.font = Font(name='Calibri', size=11)
        if fmt and j < len(fmt) and fmt[j]: x.number_format = fmt[j]
        if font: x.font = font
        if fill: x.fill = fill
def rng(v, d=0): return f'{v[0]:.{d}f} to {v[-1]:.{d}f}'

def build(R, D, B, path, notes=None):
    from run_all import PLAN_NAME, PLAN, SINGLE
    P, S = R['params'], R['score']; wb = Workbook(); wb.remove(wb.active); last = R['last']
    here = os.path.dirname(os.path.abspath(__file__)); nf = os.path.join(here, 'checks.json'); X = json.load(open(nf)) if os.path.exists(nf) else {}
    # ---------------------------------------------------------------- Read me
    ws = sheet(wb, 'Read me', 'C. auris winter plan model: workbook', f'Menomonee Bluffs Care & Ventilator Center. Data through {last:%B %d, %Y}. Projections run to March 31, 2027.', (30, 110)); r = 4
    head(ws, r, ['Sheet', 'What is on it']); r += 1
    for a, b in [('Options compared', 'Each option alone, the plan, and two bounding cases: what each does by March 30 and what it costs.'),
                 ('Costs', 'How each option is priced. Formulas are live. Blue cells are inputs; change one and the totals move.'),
                 ('Weekly projections', 'Week by week for every option: middle value and 90% range. Use the filter in column A.'),
                 ('Survey-day projections', 'What each scheduled survey should show (% Detected), by option.'),
                 ('January 26 check', 'What to expect on January 26, the count to use, and how far it can be trusted.'),
                 ('Model inputs', 'Every number in the model, its range, and where it came from.'),
                 ('What the data say', 'Counts taken straight from the exports: surveys, case log, repeat positives, Lakebluff.'),
                 ('Where carriers came from', 'In-house spread against people arriving with it, by wing, and the June bundle estimate.'),
                 ('All mixes', 'Every combination of the options with cost and effect, best first.'), ('Sensitivity', 'What changes if the assumptions are wrong.'),
                 ('Model checks', 'How we know the model is behaving: fit, back-test, recovery of known answers.')]:
        if a in ('All mixes', 'Sensitivity') and not R['combos']: continue
        row(ws, r, [a, b]); r += 1
    r += 1; head(ws, r, ['Terms', '']); r += 1
    for a, b in [('Carrier', 'A resident who has C. auris on the skin, whether or not a swab has caught it.'), ('Pickup', 'A resident who did not have it catching it inside the building. This is what the options reduce.'),
                 ('% Detected', 'Residents with a Detected swab divided by residents swabbed that day. This is the number corporate uses. It runs below the true share of carriers because one swab misses about 1 carrier in 5.'),
                 ('90% range', 'The model was run 4,000 times with different plausible inputs and different luck. 90% of runs fell in this range.' if not R['quick'] else '90% of model runs fell in this range.')]:
        row(ws, r, [a, b]); r += 1
    r += 1; head(ws, r, ['Calls made', '']); r += 1
    for a, b in [('Carriage does not clear', 'Residents who have tested Detected are treated as carriers for as long as they are in the building. See What the data say.'),
                 ('CHG bathing set to zero effect', "The 44% is for MRSA and VRE in adult ICUs. Nothing supplied measures C. auris on residents. The vendor's 44% was run separately as a what-if (Options compared)."),
                 ('October headcount on precautions', f'{C.OCT_HEADCOUNT} residents, the count with a sign up in the building on October 11. It is the lowest reading of the month, so it gives the highest cost. The October 1 to 11 average is 17.5; using it would lower the plan by about $6,500.'),
                 ('Rule change', 'Not on the options sheet. Added because it raises the value of the dedicated team and costs only precaution days. Priced at $21.50 a day for every resident above the October headcount, counted day by day.'),
                 ('Rule change start', 'November 2, same as the other options. It could start sooner; those days fall before the budget window.'),
                 ('Lakebluff pause', 'Open beds keep filling from the other hospitals at the pace they do now, so census falls somewhat.'),
                 ('Team and door precautions', 'On Bluff, residents on door precautions are assumed to be looked after by the dedicated team when both are running.'),
                 ('Wings are separate', 'No spread between wings (separate staff and carts, no transfers).'),
                 ('Budget census', 'Surveys and CHG are priced at 63 residents, as on the options sheet.')]:
        row(ws, r, [a, b]); r += 1
    # ---------------------------------------------------------------- Options compared
    ws = sheet(wb, 'Options compared', 'What each option does', 'Nov 2, 2026 to Mar 31, 2027. Middle value and 90% range from the model.', (50, 13, 15, 13, 15, 13, 15, 13, 15, 15, 14, 14)); r = 4
    head(ws, r, ['Option', 'Mar 30 survey, % Detected', '90% range', 'Chance of under 10%', 'True carriers on Bluff, Mar 30', '90% range', 'New pickups on Bluff (average)', '90% range', 'Bluff pickups prevented', 'New pickups on River (average)', 'Average on precautions', 'Average cost']); ws.row_dimensions[r].height = 62; r += 1
    b0 = S['Nothing new']['pickB_mean']
    names = list(SINGLE)+[PLAN_NAME]
    for n in names+[k for k in S if k not in names]:
        s = S[n]; bound = n.startswith('Bound') or n.startswith('Plan on paper')
        row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), None if bound else s['total_mean']],
            [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0'], fill=PICK if n == PLAN_NAME else None); r += 1
    for n, k in [('What if the vendor were right: CHG at 44%', 'chg44'), ('What if: the plan plus CHG at 44%', 'plan_chg44')]:
        if k in R:
            s = R[k]; row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), s['total_mean']],
                          [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0']); r += 1
    for n, s in R.get('extras', {}).items():
        row(ws, r, [n, s['mar'][1]/100, rng(s['mar'])+'%', s['p10'], s['carB'][1], rng(s['carB']), round(s['pickB_mean'], 1), rng(s['pickB']), round(b0-s['pickB_mean'], 1), round(s['pickR_mean'], 1), round(s['listed_mean'], 1), s['total_mean']],
            [None, '0%', None, '0.0%', '0', None, '0.0', None, '0.0', '0.0', '0.0', '$#,##0']); r += 1
    r += 1
    for t in ['Average cost is what would count against the $150,000. It includes precaution days above the October headcount, which move with every option, even with nothing new. See Costs.',
              'The Lakebluff pause also loses an estimated $265,000 in margin, which is not in the cost column.',
              'Plan on paper only: the list and the swabs happen, but every carrier spreads it as much as today. It is what "not working" looks like.',
              'Bounds: not real options. They show how far the March number could fall if no resident caught it in the building after November 2.',
              'Differences of 0.2 pickups or less between rows are within simulation noise.']: ws.cell(r, 1, t).font = Font(name='Calibri', italic=True, color='555555'); r += 1
    ws.freeze_panes = 'B5'
    # ---------------------------------------------------------------- Costs (live)
    ws = sheet(wb, 'Costs', 'What each option costs, November 2, 2026 to March 31, 2027', 'Blue = input from the options workbook, the calendar or the model. Black = formula.', (54, 16, 16, 16, 16, 58))
    ws.leftcols = (5,); r = 4; head(ws, r, ['Unit prices and dates', 'Value', '', '', '', 'Source']); I = {}
    for k, lab, v, src, f in [('pcr', 'PCR, per swab', 58, 'Unit costs tab', '$0.00'), ('nur', 'Nurse time, per swab', 9, 'Unit costs tab', '$0.00'), ('aide', 'Agency aide, per hour', C.AIDE_HR, 'Unit costs tab', '$0.00'),
                              ('evs', 'Environmental Services tech, per hour', C.EVS_HR, 'Unit costs tab', '$0.00'), ('prod', 'Peroxide product, per wing per day', C.EVS_PRODUCT, 'Unit costs tab', '$0.00'), ('chg', 'CHG cloths, per resident per day', C.CHG_DAY, 'Unit costs tab and Calloway quote', '$0.00'),
                              ('prec', 'Contact precautions, per resident per day', C.PREC_DAY, 'Unit costs tab', '$0.00'), ('cb', 'Census for pricing, Bluff', 32, 'Unit costs tab', '0'), ('cr', 'Census for pricing, River', 31, 'Unit costs tab', '0'),
                              ('d0', 'Budget window starts', C.PLAN_FROM, 'Options tab', 'mmm d, yyyy'), ('dt', 'Team can start', C.START['team'], 'Options tab', 'mmm d, yyyy'), ('d1', 'Budget window ends', C.PLAN_TO, 'Options tab', 'mmm d, yyyy'),
                              ('nx', 'Extra survey dates under option 1', len(C.EXTRA), 'Calendar tab', '0'), ('bud', 'Ceiling', C.BUDGET, 'R. Ellis, Oct 12 email', '$#,##0'), ('head', 'October headcount on precautions', C.OCT_HEADCOUNT, 'Precautions log, signs up in the building on Oct 11. The model uses this to count extra days; changing it here does not recount them.', '0')]:
        r += 1; row(ws, r, [lab, v, None, None, None, src], [None, f]); ws.cell(r, 2).font = INP; I[k] = f'$B${r}'
    r += 2; head(ws, r, ['Fixed cost of each option', 'Quantity', 'Unit', 'Unit price', 'Cost', 'How it is worked out']); Cc = {}
    sw = f"({I['pcr']}+{I['nur']})"; dt = f"({I['d1']}-{I['dt']}+1)"; dd = f"({I['d1']}-{I['d0']}+1)"; cl = f"(8*{I['evs']}+{I['prod']})"
    for k, lab, qn, u, p, how in [('surveys|Bluff', '1. Extra surveys, Bluff', f"={I['nx']}*{I['cb']}", 'swabs', '='+sw, '5 dates x 32 residents'), ('surveys|River', '1. Extra surveys, River', f"={I['nx']}*{I['cr']}", 'swabs', '='+sw, '5 dates x 31 residents'),
                                  ('surveys|both', '1. Extra surveys, both wings', f"={I['nx']}*({I['cb']}+{I['cr']})", 'swabs', '='+sw, '5 dates x 63 residents'), ('team', '2. Dedicated carrier team, Bluff', f"=24*{dt}", 'hours', f"={I['aide']}", 'One aide around the clock, Nov 16 to Mar 31 (136 days)'),
                                  ('clean|Bluff', '3. Upgraded cleaning, Bluff', '='+dd, 'days', '='+cl, '8 hours plus product, 150 days'), ('clean|River', '3. Upgraded cleaning, River', '='+dd, 'days', '='+cl, 'Same'), ('clean|both', '3. Upgraded cleaning, both wings', f"=2*{dd}", 'wing-days', '='+cl, 'Two wings'),
                                  ('chg', '4. CHG bathing, whole building', f"={dd}*({I['cb']}+{I['cr']})", 'resident-days', f"={I['chg']}", '150 days x 63 residents'),
                                  ('door', '5. Door precautions: extra swab', round(S['5. Precautions from the door']['cost']['xswab']/C.SWAB, 1), 'swabs', '='+sw, 'Average Lakebluff admissions still in house at day 7, from the model. Precaution days are in the next table.'),
                                  ('pause', '6. Pause Lakebluff', 0, '', 0, 'Nothing from the $150,000. Lost margin $265,000 (R. Ellis), shown to corporate.')]:
        r += 1; row(ws, r, [lab, qn, u, p, f'=B{r}*D{r}', how], [None, '#,##0', None, '$#,##0.00', '$#,##0']); Cc[k] = f'$E${r}'
        if not str(qn).startswith('='): ws.cell(r, 2).font = INP
    r += 2; head(ws, r, ['Total against the $150,000', 'Extra precaution days (model average)', 'Precaution cost', 'Fixed cost', 'Average total', '90% range of the total, and room left']); ws.row_dimensions[r].height = 48
    def fixed(o):
        t = []
        for k in ('team', 'chg', 'door'):
            if o.get(k): t.append(Cc[k])
        for k in ('surveys', 'clean'):
            if o.get(k): t.append(Cc[f'{k}|{o[k]}'])
        return '='+('+'.join(t) if t else '0')
    for n in names:
        s = S[n]; r += 1; over = s['over']
        row(ws, r, [n, round(s['cost']['precautions']/C.PREC_DAY), f"=B{r}*{I['prec']}", fixed(s['opts']), f'=C{r}+D{r}', f"${s['total'][0]:,.0f} to ${s['total'][2]:,.0f}. Chance of passing $150,000: {'under 1%' if over < .01 else f'{over:.0%}'}"], [None, '#,##0', '$#,##0', '$#,##0', '$#,##0'], fill=PICK if n == PLAN_NAME else None); ws.cell(r, 2).font = INP
        if n == PLAN_NAME: pr = r
    r += 1; row(ws, r, ['Left from the ceiling under the plan, on average', None, None, None, f"={I['bud']}-E{pr}", 'Hold this back for precaution days, which vary with how many carriers are in the building.'], [None, None, None, None, '$#,##0'], font=Font(name='Calibri', bold=True))
    r += 2; ws.cell(r, 1, 'Option 1 to 5 rows use the model\'s average number of residents on precautions under that option. Days are counted one by one: any day above the October headcount is charged, days below it earn nothing back.').font = Font(name='Calibri', italic=True, color='555555')
    # ---------------------------------------------------------------- Weekly
    ws = sheet(wb, 'Weekly projections', 'Week-by-week projections', 'Low and high are the 5th and 95th percentiles. Pickups and the count on precautions are for the week; carriers are as of the week-ending date. The last full week ends March 28; the March 30 survey is on the next sheet.', (48, 13)+(10,)*20); r = 5
    grp = ['Bluff carriers', 'Bluff % carriers', 'River carriers', 'River % carriers', 'Building % carriers', 'Bluff pickups', 'River pickups', 'On precautions']
    lab = ['Bluff carriers', 'Bluff, true % carriers', 'River carriers', 'River, true % carriers', 'Building, true % carriers', 'Bluff new pickups in week', 'River new pickups in week', 'Residents on precautions']
    head(ws, 4, ['', '']); head(ws, 5, ['Option', 'Week ending'])
    for g, lb in enumerate(lab):
        c = 3+3*g; head(ws, 4, [lb, '', ''], c); ws.merge_cells(start_row=4, start_column=c, end_row=4, end_column=c+2); head(ws, 5, ['Average' if 'pickups' in lb else 'Middle', 'Low', 'High'], c)
        for q_ in range(3): ws.column_dimensions[L(c+q_)].width = 9.5
    ws.row_dimensions[4].height = 34
    order = ['Nothing new', PLAN_NAME]+[n for n in R['weekly'] if n not in ('Nothing new', PLAN_NAME)]
    for n in order:
        for w in R['weekly'][n][0]:
            r += 1; vals = [n, w['week_ending']]; fm = [None, 'mmm d, yyyy']
            for k in grp:
                v = w[k]; v = [v[0], v[1], v[2]] if 'pickups' in k else [v[1], v[0], v[2]]
                if '%' in k: v = [x/100 for x in v]
                vals += v; fm += ['0%']*3 if '%' in k else (['0.0', '0', '0'] if 'pickups' in k else ['0']*3)
            for j, v in enumerate(vals):
                x = ws.cell(r, j+1, v); x.number_format = fm[j] or 'General'; x.font = Font(name='Calibri', size=11); x.alignment = Alignment(horizontal='left' if j == 0 else 'center')
    ws.auto_filter.ref = f'A5:{L(2+3*len(grp))}{r}'; ws.freeze_panes = 'C6'
    # ---------------------------------------------------------------- Survey days
    ws = sheet(wb, 'Survey-day projections', 'What each scheduled survey should show', '% Detected across the building: middle and 90% range. Counts for Bluff and River are residents Detected.', (48, 14, 11, 11, 11, 13, 15, 13, 15)); r = 4
    head(ws, r, ['Option', 'Survey date', '% Detected', 'Low', 'High', 'Bluff Detected', '90% range', 'River Detected', '90% range'])
    for n in order:
        for s in R['weekly'][n][1]:
            r += 1; row(ws, r, [n, s['date'], s['pct'][1]/100, s['pct'][0]/100, s['pct'][2]/100, s['bluff'][1], rng(s['bluff']), s['river'][1], rng(s['river'])], [None, 'mmm d, yyyy', '0%', '0%', '0%', '0', None, '0'])
    ws.auto_filter.ref = f'A4:I{r}'; ws.freeze_panes = 'A5'; ws.cell(r+2, 1, 'On extra-survey dates only the wings swabbed under that option are counted, so a Bluff-only date reads higher than a whole-building date.').font = Font(name='Calibri', italic=True, color='555555')
    # ---------------------------------------------------------------- January check
    if R['jan']:
        J = R['jan']; ws = sheet(wb, 'January 26 check', 'Reading the January 26 survey', 'Plan working = spread falls as SEWLIC expects. Not working = the list and the swabs happen but each carrier spreads it as much as today.', (64, 20, 20, 20)); r = 4
        head(ws, r, ['What you would see', 'Plan working', 'Plan not working', 'Nothing new']); rr = lambda v: f'{np.median(v):.0f} ({np.percentile(v, 5):.0f} to {np.percentile(v, 95):.0f})'
        for lb, f in [('% Detected, whole building, Jan 26', 'pct'), ('Bluff residents Detected, Jan 26', 'detB'), ('River residents Detected, Jan 26', 'detR'), ('Residents on precautions, whole building, Jan 26', 'listed'), ('First-time positives on Bluff, Nov 30 to Jan 26 (see below)', 'convB'), ('First-time positives on Bluff, Jan 26 survey alone', 'convJan')]:
            r += 1; row(ws, r, [lb]+[rr(J[k][f]) for k in ('plan', 'fail', 'nothing')])
        r += 2; ws.cell(r, 1, 'The count to use: first-time positives on Bluff').font = Font(name='Calibri', bold=True, size=12)
        for t in ['Count Bluff residents who test Detected for the first time ever and had at least one Not Detected swab here before that. Add up everything collected November 30 through January 26: the December 1, December 29 and January 26 surveys plus admission screens.',
                  'Leave out anyone who was ever Detected before, and anyone Detected on their very first swab with us (they likely came in with it).']: r += 1; ws.cell(r, 1, t).alignment = WR; ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4); ws.row_dimensions[r].height = 32
        r += 2; head(ws, r, ['First-time positives on Bluff, Nov 30 to Jan 26', 'Chance if the plan is working', 'Chance if it is not', 'How many times more likely if working'])
        a, b = J['plan']['convB'], J['fail']['convB']
        for k in range(0, 13):
            r += 1; pa, pb = (a == k).mean() if k < 12 else (a >= 12).mean(), (b == k).mean() if k < 12 else (b >= 12).mean()
            row(ws, r, [str(k) if k < 12 else '12 or more', pa, pb, pa/pb if pb > 0 else None], [None, '0%', '0%', '0.0'])
        r += 2; head(ws, r, ['Rule of thumb', 'Chance if the plan is working', 'Chance if it is not', ''])
        for lb, f in [('2 or fewer: good sign', lambda x: x <= 2), ('3 to 6: cannot tell, keep going', lambda x: (x >= 3) & (x <= 6)), ('7 or more: warning, check team assignments and gown use', lambda x: x >= 7)]:
            r += 1; row(ws, r, [lb, f(a).mean(), f(b).mean()], [None, '0%', '0%'])
        r += 2; ws.cell(r, 1, 'For comparison, the building % Detected: chance it is at or under each level').font = Font(name='Calibri', bold=True)
        r += 1; head(ws, r, ['% Detected on Jan 26', 'Chance if the plan is working', 'Chance if it is not', ''])
        for c in (20, 25, 30, 35, 40): r += 1; row(ws, r, [f'{c}% or less', (J['plan']['pct'] <= c).mean(), (J['fail']['pct'] <= c).mean()], [None, '0%', '0%'])
    # ---------------------------------------------------------------- Inputs
    ws = sheet(wb, 'Model inputs', 'What went into the model and where it came from', None, (52, 16, 20, 18, 70)); ws.leftcols = (4,); r = 3
    head(ws, r, ['Number', 'Middle value', '95% range', 'Kind', 'Where it came from'])
    sec = lambda t: (row(ws, r, [t, None, None, None, None], font=Font(name='Calibri', bold=True), fill=LIGHT))
    pc = lambda n, d=0: (f"{100*P[n]['q'][1]:.{d}f}%", f"{100*P[n]['q'][0]:.{d}f}% to {100*P[n]['q'][2]:.{d}f}%")
    r += 1; sec('Estimated from your records by the model')
    for lb, n, d, src in [('Chance one swab catches a carrier', 'swab_sens', 0, f"Repeat swabs on known carriers in the lab export. The validation sheet's 96.4% compares two tests on the same swab, so it does not count carriers whose swab picked up nothing."),
                          ('Lakebluff admissions who arrive carrying it', 'p_Lakebluff', 0, 'Admission screens and first swabs, adjusted for missed swabs'), ('St. Casimir and Harwood new admissions who arrive carrying it', 'p_AcuteHosp', 0, 'Same'), ('Other hospital / home admissions who arrive carrying it', 'p_OtherHome', 0, 'Same'),
                          ('Chance of picking it up on one hospital trip', 'p_hosp_trip', 1, 'Residents negative before a trip and positive after'), ('Carriers on Bluff on October 1, 2025', 'p_start_Bluff', 0, 'Early surveys'), ('Carriers on River on October 1, 2025', 'p_start_River', 0, 'Early surveys')]:
        r += 1; a, b = pc(n, d); row(ws, r, [lb, a, b, 'Estimated', src])
    for lb, n, src in [('Spread rate on Bluff: pickups per day caused by one carrier off precautions if everyone else were clear', 'beta_Bluff', 'Fitted to every swab, stay and precaution day'), ('Spread rate on River, same definition', 'beta_River', 'Same. Few events, so the range is wide'), ('June bundle: spread after June 8 relative to before (1.00 = no change)', 'bundle_RR', 'Same. Starting assumption was "no change, give or take" (95% 0.38 to 2.7)')]:
        r += 1; v = P[n]; row(ws, r, [lb, f"{v['q'][1]:.3f}" if 'beta' in n else f"{v['q'][1]:.2f}", (f"{v['q'][0]:.3f} to {v['q'][2]:.3f}" if 'beta' in n else f"{v['q'][0]:.2f} to {v['q'][2]:.2f}"), 'Estimated', src])
    r += 1; sec('From SEWLIC planning estimates, version 3 (August 2026)')
    for lb, v, src in [('Gown-and-glove precautions: cut in spread from a carrier with a sign up', '45%', '30% to 60%'), ('Dedicated carrier team: replaces the 45%', '75%', '60% to 85%'), ('Daily cleaning with a product that has a C. auris claim: cut in spread from every carrier on the wing', '20%', '5% to 35%'), ('Precautions from the door', '45%', '30% to 60%')]:
        r += 1; row(ws, r, [lb, v, src, 'Published estimate', 'SEWLIC sheet. Effects multiply, except the team figure, which replaces the 45%. Spread is proportional to the share of the wing who are carriers (note 3).'])
    r += 1; sec('Counted directly from the census export')
    for w in ('Bluff', 'River'):
        f = R['flows'][w]; hz = f['perm']/f['pdays']*1000
        for lb, v, src in [(f'{w}: permanent discharges per 1,000 resident-days, by time since first admission (0-13 days, 14-59, 60-239, 240+)', ', '.join(f'{x:.1f}' for x in hz), 'ADT export'), (f'{w}: hospital trips per 1,000 resident-days', f"{1000*f['hosp']/f['pdays'].sum():.1f}", 'ADT export'), (f'{w}: share of hospital trips who come back', f"{f['ret']/(f['ret']+f['nret']):.0%}", 'ADT export, trips ending at least 21 days before the export'),
                           (f'{w}: new admissions per open bed per day', f"{f['new']/f['free']:.2f}", 'ADT export. Beds held for hospital trips are not open'), (f'{w}: new admissions from Lakebluff', f"{f['src'][0]} of {f['new']} ({f['src'][0]/f['new']:.0%})", 'ADT export, since Oct 1, 2025')]:
            r += 1; row(ws, r, [lb, v, None, 'Counted', src])
    r += 1; row(ws, r, ['Days away on a hospital trip', f"{np.median(R['flows']['gaps']):.0f} (median)", f"{R['flows']['gaps'].min()} to {R['flows']['gaps'].max()}", 'Counted', 'ADT export']); r += 1; row(ws, r, ['Residents swabbed on a survey day', f"{R['flows']['cov'][0]/R['flows']['cov'][1]:.0%}", None, 'Counted', 'Lab and ADT exports']); r += 1; row(ws, r, ['Admissions screened on day 0 or 1 since May 11', f"{R['flows']['screen'][0]/R['flows']['screen'][1]:.0%}", None, 'Counted', 'Lab and ADT exports'])
    r += 1; row(ws, r, ['Days from swab to posted result', '2 to 4', None, 'Counted', 'Lab export; matches the protocol'])
    r += 1; sec('Judgment calls')
    for lb, v, src in [('False Detected swabs', 'None', 'Validation sheet: 0 of 240 culture-negative swabs read Detected'), ('Carriage clearing on its own', 'None', 'See What the data say'), ('CHG effect on C. auris', '0%', 'No C. auris figure in the quote or the SEWLIC sheet (note 5)'), ('October headcount on precautions', C.OCT_HEADCOUNT, 'Precautions log, October 11')]:
        r += 1; row(ws, r, [lb, v, None, 'Assumed', src])
    ws.freeze_panes = 'A4'
    # ---------------------------------------------------------------- Data facts
    ws = sheet(wb, 'What the data say', 'Counts straight from the exports', f"Lab file: {D['n_raw']:,} rows. {D['n_dup']} were originals replaced by corrected reports and {D['n_inv']} were Invalid; both were set aside. In the October 2026 files, the tracker and the lab agree on every case.", (46, 14, 14, 14, 14, 14, 14, 16)); r = 4
    l, a = D['l'], D['a']; fp = l[l.pos].groupby('rid').col.min(); kn = {k: v.normalize() for k, v in fp.items()}; wing = a.drop_duplicates('rid').set_index('rid').wing
    head(ws, r, ['Survey date', 'Bluff swabbed', 'Bluff Detected', 'River swabbed', 'River Detected', '% Detected', 'Bluff residents swabbed who were already known carriers', 'Of those, missed by this swab']); ws.row_dimensions[r].height = 62
    sv = l[l.reason == 'UNIT SURVEY']
    for d, g in sv.groupby('d'):
        r += 1; bl = g[g.rid.map(wing) == 'Bluff']; rv = g[g.rid.map(wing) == 'River']; k = bl[bl.rid.map(lambda x: kn.get(x, pd.Timestamp.max) < d)]
        row(ws, r, [d, len(bl), int(bl.pos.sum()), len(rv), int(rv.pos.sum()), f'=(C{r}+E{r})/(B{r}+D{r})', len(k), int((~k.pos).sum())], ['mmm d, yyyy', '0', '0', '0', '0', '0.0%', '0', '0'])
    for t, rows in facts(D).items():
        r += 2; head(ws, r, [t]+['']*(max(len(x) for x in rows)-1))
        for x in rows: r += 1; row(ws, r, x, [None, '0.0' if any(isinstance(v, float) for v in x) else None]*4)
    # ---------------------------------------------------------------- Routes
    ws = sheet(wb, 'Where carriers came from', f'Where carriers came from, October 2025 to {last:%B %d, %Y}', 'Model estimate: middle and 90% range. Accounts for swabs that missed carriers.', (62, 22, 22)); r = 4; RT = R['routes']; HS = R['hist']
    head(ws, r, ['Residents', 'Bluff', 'River']); m = lambda v: f'{np.median(v):.0f} ({np.percentile(v, 5):.0f} to {np.percentile(v, 95):.0f})'; mp = lambda v: f'{100*np.median(v):.0f}% ({100*np.percentile(v, 5):.0f}% to {100*np.percentile(v, 95):.0f}%)'
    for lb, k, f in [('Already carrying it when records start (or out on a trip then)', 'start', m), ('Picked it up in the building', 'inhouse', m), ('Arrived with it from Lakebluff', 'lakebluff', m), ('Arrived with it from somewhere else', 'other_new', m), ('Picked it up on a hospital trip', 'hospital_trip', m), ('Share of new carriers who caught it here', 'inhouse_share', mp), ('Share of new carriers who arrived from Lakebluff with it', 'lb_share', mp)]:
        r += 1; row(ws, r, [lb, f(RT['Bluff'][k]), f(RT['River'][k])])
    r += 2; head(ws, r, ['Before and after the June bundle', 'Bluff', 'River']); dpre = B['tb']/30.4; dpost = (B['T']-B['tb'])/30.4
    for lb, k, dv in [('Pickups per month, Oct 1 to Jun 7', 'pre', dpre), ('Pickups per month, Jun 8 on', 'post', dpost)]:
        r += 1; row(ws, r, [lb]+[f"{np.median(RT[w][k]/dv):.1f} ({np.percentile(RT[w][k]/dv, 5):.1f} to {np.percentile(RT[w][k]/dv, 95):.1f})" for w in ('Bluff', 'River')])
    rr = R['rr_draws']; r += 1; row(ws, r, ['Change in spread after June 8, both wings, like for like', f"{np.median(rr):.2f} times ({np.percentile(rr, 2.5):.2f} to {np.percentile(rr, 97.5):.2f}, 95%)", '1.00 = no change']); r += 1; row(ws, r, ['Chance spread fell by half or more', f'{(rr <= .5).mean():.0%}']); r += 1; row(ws, r, ['Chance spread went up or stayed the same', f'{(rr >= 1).mean():.0%}'])
    if P['plan_RR']['q'][0] != P['plan_RR']['q'][2] if 'plan_RR' in P else False:
        v = P['plan_RR']['q']; r += 1; row(ws, r, ['Change in spread since the winter plan started, like for like', f'{v[1]:.2f} times ({v[0]:.2f} to {v[2]:.2f}, 95%)', 'Beyond ordinary gowns and gloves. 1.00 = no change; the team should bring this to about 0.5 to 0.7'])
    r += 2; head(ws, r, ['Carriers and the sign on the door, since the first survey', 'Bluff', 'River'])
    for lb, k in [('Share of carrier-days with a sign up', 'listed'), ('Share of carrier-days after the sign came down', 'dropped')]:
        r += 1; row(ws, r, [lb]+[f'{100*np.median(HS[k][:, i]):.0f}%' for i in (0, 1)])
    # ---------------------------------------------------------------- All mixes
    if R['combos']:
        ws = sheet(wb, 'All mixes', 'Every mix of the options', 'CHG and the Lakebluff pause are left out: CHG has no proven effect here and the pause is not paid from the $150,000. Fits = the average stays under the ceiling and the chance of passing it is 10% or less.', (66, 14, 16, 14, 16, 14, 14, 14, 10)); r = 4
        head(ws, r, ['Mix', 'Average pickups, both wings', 'Pickups prevented', 'Bluff only, prevented', 'Mar 30 % Detected (middle)', 'Chance under 10%', 'Average cost', 'Chance of passing $150,000', 'Fits?']); ws.row_dimensions[r].height = 48
        c0 = next(c for c in R['combos'] if not c['opts']); t0 = c0['pickB_mean']+c0['pickR_mean']
        for c in sorted(R['combos'], key=lambda c: c['pickB_mean']+c['pickR_mean']):
            r += 1; t = c['pickB_mean']+c['pickR_mean']; row(ws, r, [c['name'], round(t, 1), round(t0-t, 1), round(c0['pickB_mean']-c['pickB_mean'], 1), c['mar'][1]/100, c['p10'], c['total_mean'], c['over'], 'Yes' if c['over'] <= .10 and c['total_mean'] <= C.BUDGET else 'No'], [None, '0.0', '0.0', '0.0', '0%', '0.0%', '$#,##0', '0%'], fill=PICK if c['opts'] == PLAN else None)
        ws.auto_filter.ref = f'A4:I{r}'; ws.freeze_panes = 'B5'
        ws['A3'] = 'A few mixes that fit edge past the plan by 0.2 to 0.3 of a pickup. They spend the cushion that precaution days may need, and the gain is within noise, so the memo holds that money until January.'; ws['A3'].font = Font(name='Calibri', italic=True, color='555555')
        ws = sheet(wb, 'Sensitivity', 'What changes if an assumption is wrong', 'Average new pickups on Bluff, Nov 2 to Mar 31, and the March 30 survey.', (48, 14, 14, 20, 20, 16, 16)); r = 4; ks = list(next(iter(R['sens'].values())))
        head(ws, r, ['If...', 'Nothing new', 'The plan', 'Rule + cleaning both + surveys both', 'Team + Bluff cleaning, old rule', 'Prevented by the plan', 'Mar 30 under the plan']); ws.row_dimensions[r].height = 48
        for n, v in R['sens'].items():
            r += 1; row(ws, r, [n]+[round(v[k]['pickB_mean'], 1) for k in ks]+[round(v['Nothing new']['pickB_mean']-v['Plan']['pickB_mean'], 1), v['Plan']['mar'][1]/100], [None]+['0.0']*5+['0%'])
        for t, rows in X.get('sens', {}).items():
            r += 2; head(ws, r, [t]+rows[0])
            for x in rows[1:]: r += 1; row(ws, r, x, [None]+['0.0']*6)
    # ---------------------------------------------------------------- Checks
    ws = sheet(wb, 'Model checks', 'How we know the model is behaving', None, (58, 20, 20, 20, 22)); r = 3
    head(ws, r, ['Did the fit settle? (1.00 is ideal, under 1.02 is fine)', 'Agreement between runs', 'Effective sample size'])
    for k, v in R['rhat'].items():
        if P[k]['q'][0] == P[k]['q'][2]: continue
        r += 1; row(ws, r, [{'beta_Bluff': 'Spread rate, Bluff', 'beta_River': 'Spread rate, River', 'bundle_RR': 'June bundle effect', 'precaution_eff': 'Gown-and-glove effect', 'swab_sens': 'Swab catch rate', 'p_hosp_trip': 'Pickup per hospital trip', 'p_Lakebluff': 'Lakebluff arrivals', 'p_AcuteHosp': 'St. Casimir and Harwood arrivals', 'p_OtherHome': 'Other arrivals', 'p_start_Bluff': 'Bluff at start', 'p_start_River': 'River at start', 'loglik': 'Overall fit'}.get(k, k), v, R['ess'][k]], [None, '0.000', '#,##0'])
    for t, rows in X.get('checks', {}).items():
        r += 2; head(ws, r, [t]+rows[0])
        for x in rows[1:]: r += 1; row(ws, r, x)
    wb.save(path)
