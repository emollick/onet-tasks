"""
Builds Q2_2026_FV_Verification.xlsx from fv_model.py. Every leg value in the workbook is a live Excel
formula back to the market data sheets; the Python result is used only to check the workbook, and for the
sensitivities, the credit effect of each cause and the March 31 comparison.

Usage:  python build_workbook.py <inputs_dir> <output.xlsx>
        Then open and save once in Excel (or LibreOffice) so that formula results are stored.
"""
import re
import subprocess
import sys

import numpy as np
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation

import fv_model as fm
from fv_model import ISDA, OWN, STRATUM_GROUP, CAUSES

INP, OUT = sys.argv[1], sys.argv[2]
Q2, Q1 = pd.Timestamp('2026-06-30'), pd.Timestamp('2026-03-31')
R2, R1 = fm.run(Q2, INP), fm.run(Q1, INP)
L, M, D = R2['L'], R2['M'], R2['deals']
CP = list(ISDA)

# ------------------------------------------------------------------ Stratum report, matched on deal / position / month
S = pd.read_excel(f'{INP}/StratumRM_FV210_20260630.xlsx', sheet_name='FV-210 Legs')
S.columns = ['deal', 'leg', 'cp_s', 'com', 'idx_s', 'model', 'pos', 'per', 'q_s', 'k_s', 'f_s', 'u_s', 'df_s', 'fv_s']
S['order'] = range(len(S))
L = L.merge(S, on=['deal', 'pos', 'per'], how='outer', indicator=True, validate='1:1').sort_values('order').reset_index(drop=True)
assert (L._merge == 'both').all() and len(L) == 507
assert (L.q == L.q_s).all() and (L.k == L.k_s).all() and (L.cp == L.cp_s).all()
assert (L.v_str - L.fv_s).abs().max() < 1.0
C1 = pd.read_excel(f'{INP}/FV_Verification_2026Q1.xlsx', sheet_name='Check', header=4).iloc[:, :14]
C1.columns = ['deal', 'cp_s', 'pos', 'per', 'q_s', 'k_s', 'f_s', 'vol_s', 'T_s', 'df_s', 'd1', 'd2', 'u_s', 'fv_s']
L1 = C1.merge(R1['L'], on=['deal', 'pos', 'per'], how='outer', indicator=True, validate='1:1', sort=False)
assert (L1._merge == 'both').all() and (L1.q == L1.q_s).all() and (L1.k == L1.k_s).all()
assert (L1.v_str - L1.fv_s).abs().max() < 1.0
L1 = L1.sort_values(['deal', 'pos', 'per'], key=lambda s: s.map({'Receive fixed': 0, 'Short put': 1, 'Long put': 2}).fillna(3)
                    if s.name == 'pos' else s).reset_index(drop=True)
FV215 = pd.read_excel(f'{INP}/StratumRM_FV210_20260630.xlsx', sheet_name='FV-215 Credit')


def credit_steps(M, L):
    """Credit effect of each cause, in the order shown on Causes, with Stratum's grouping, then the grouping itself."""
    e = L.pos.str.contains('extension')
    step = {'x_expired': L.x_expired, 'avg_opt': L.x_average.where(~e, 0.), 'avg_ext': L.x_average.where(e, 0.),
            'x_roll': L.x_roll, 'x_ext': L.x_ext, 'x_pay': L.x_pay}
    cum = L.v_str.copy(); out = {}; prev = fm.credit(M, L.assign(c=cum), 'c', 'stratum')[0].sum()
    for c in step:
        cum = cum + step[c]
        now = fm.credit(M, L.assign(c=cum), 'c', 'stratum')[0].sum(); out[c] = now - prev; prev = now
    out['group'] = L.cr.sum() - prev
    return out


CR2, CR1 = credit_steps(M, L), credit_steps(R1['M'], L1)


def ext_first(M, L):
    """Fair value effect of fixing the extension before anything else (cause 2b is then nil)."""
    e = L.pos.str.contains('extension'); c = L.v_str.where(~e, L.q * L.df_end * L.u)
    return (c - L.v_str).sum() + (fm.credit(M, L.assign(c=c), 'c', 'stratum')[0] - fm.credit(M, L, 'v_str', 'stratum')[0]).sum()


EXT_STR = {k: l[l.pos.str.contains('extension')].v_str.sum() / 1e6 for k, l in (('Q2', L), ('Q1', L1))}
EXT_SUP = {k: l[l.pos.str.contains('extension')].value.sum() / 1e6 for k, l in (('Q2', L), ('Q1', L1))}
EXT_1ST = ext_first(M, L) / 1e6
ST = fm.settlements(D, INP, '2026-04-01', '2026-06-01', R1['M'])

# ------------------------------------------------------------------ styles
F = 'Arial'
NAVY, GREY, PALE, AMB, GRN, YEL = '1F3864', 'D9D9D9', 'EEF2F8', 'FCE4D6', 'E2EFDA', 'FFF2CC'
fill = lambda c: PatternFill('solid', fgColor=c)
thin = Side(style='thin', color='BFBFBF')
wb = Workbook(); wb.remove(wb.active)
USD, USD2, PX, VOL, DFF, DT, MON = '#,##0;(#,##0);"-"', '#,##0.00;(#,##0.00)', '0.0000;-0.0000', '0.00%', '0.000000', 'mm/dd/yyyy', 'mmm-yy'


def sheet(name, title, sub, widths, tab=None):
    ws = wb.create_sheet(name)
    ws['A1'] = title; ws['A1'].font = Font(name=F, size=14, bold=True, color=NAVY)
    for i, s in enumerate([sub] if isinstance(sub, str) else sub):
        ws.cell(2 + i, 1, s).font = Font(name=F, size=9, italic=True, color='595959')
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[CL(i)].width = w
    ws.sheet_view.showGridLines = False
    ws.page_margins.left = ws.page_margins.right = 0.4; ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    if tab:
        ws.sheet_properties.tabColor = tab
    return ws


def put(ws, r, c, v, fmt=None, bold=False, color='000000', bg=None, wrap=False, al=None, size=10, box=False):
    x = ws.cell(r, c, v)
    x.font = Font(name=F, size=size, bold=bold, color=color)
    if fmt: x.number_format = fmt
    if bg: x.fill = fill(bg)
    txt_ = isinstance(v, str) and (not v.startswith('=') or v.startswith('=IF(ABS(') or 'OK' in v)
    x.alignment = Alignment(wrap_text=wrap, vertical='top' if wrap else 'center', horizontal=al or ('left' if txt_ and c > 1 else None),
                            indent=1 if txt_ and c > 1 and al is None else 0)
    if box: x.border = Border(top=thin, bottom=thin, left=thin, right=thin)
    return x


def head(ws, r, labels, c0=1, h=None, bg=NAVY):
    for i, t in enumerate(labels):
        put(ws, r, c0 + i, t, bold=True, color='FFFFFF', bg=bg, wrap=True, al='center', size=9)
        ws.cell(r, c0 + i).alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
    if h: ws.row_dimensions[r].height = h


def para(ws, r, text, c1=1, c2=8, h=15, bold=False, bg=None, color='000000'):
    ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
    put(ws, r, c1, text, wrap=True, bold=bold, bg=bg, color=color); ws.row_dimensions[r].height = h


BLUE = '0000FF'      # figures typed or read in; black = formula

# ================================================================== Market
ws = sheet('Market', 'Market data at June 30, 2026', 'Copied unchanged from MktData_20260630.xlsx; final settlement from '
           'NYMEX_Settlements_2026H1.csv (flag FS). Blue = input.',
           [10, 9, 12, 9, 3, 10, 9, 12, 9, 3, 10, 10, 10, 3, 8, 10, 3, 40, 10, 3, 13, 3, 12, 13, 10], '7F7F7F')
put(ws, 3, 1, 'As-of date', bold=True); put(ws, 3, 3, Q2, DT, color=BLUE)
ASOF = 'Market!$C$3'
head(ws, 5, ['WTI contract', 'Code', 'Last trade date', 'Settle']); head(ws, 5, ['NG contract', 'Code', 'Last trade date', 'Settle'], 6)
head(ws, 5, ['Basis month', 'CIG', 'NWPL'], 11); head(ws, 5, ['OIS days', 'Zero rate'], 15)
head(ws, 5, ['Entity', 'Spread (bp)'], 18); head(ws, 5, ['NYMEX holidays'], 21); head(ws, 5, ['Expired contract', 'Final date', 'Final settle'], 23)
for c, c0 in (('WTI', 1), ('NG', 6)):
    for i, (m, r) in enumerate(M.fut[c].iterrows()):
        for j, (v, f) in enumerate(((m, MON), (r.Code, None), (r['Last trade date'], DT), (float(r.Settle), '0.000'))):
            put(ws, 6 + i, c0 + j, v, f, color=BLUE)
for i, (m, r) in enumerate(M.basis.iterrows()):
    for j, (v, f) in enumerate(((m, MON), (float(r['CIG Rockies']), PX), (float(r['NWPL Rockies']), PX))):
        put(ws, 6 + i, 11 + j, v, f, color=BLUE)
for i, (a, b) in enumerate(zip(M.od, M.oz)):
    put(ws, 6 + i, 15, int(a), color=BLUE); put(ws, 6 + i, 16, float(b), '0.00%', color=BLUE)
for i, (e, s) in enumerate(M.spread.items()):
    put(ws, 6 + i, 18, e, color=BLUE); put(ws, 6 + i, 19, s, '0', color=BLUE)
for i, h in enumerate(sorted(M.hol)):
    put(ws, 6 + i, 21, h, DT, color=BLUE)
fs, fd = M.final[('NG', pd.Timestamp('2026-07-01'))]
put(ws, 6, 23, 'NGN6', color=BLUE); put(ws, 6, 24, fd, DT, color=BLUE); put(ws, 6, 25, fs, '0.000', color=BLUE)
ws.freeze_panes = 'A6'
HOL = f'Market!$U$6:$U${5 + len(M.hol)}'
NF = len(M.fut['WTI']); LASTF = 5 + NF
SPR = {e: f'Market!$S${6 + i}' for i, e in enumerate(M.spread)}

# ================================================================== Vols
ws = sheet('Vols', 'Implied volatility at June 30, 2026', 'Copied unchanged from MktData_20260630.xlsx. Columns are strike / '
           'futures price. WTI left, natural gas right. Read linearly between ratios, flat outside them (TR-07 3.2).',
           [10, 12] + [8] * 9 + [3, 10, 12] + [8] * 9, '7F7F7F')
for c, c0 in (('WTI', 1), ('NG', 13)):
    put(ws, 4, c0, c, bold=True); head(ws, 5, ['Contract', 'Option expiry'], c0)
    for j, g in enumerate(M.grid[c]):
        put(ws, 5, c0 + 2 + j, g, '0%', bold=True, color='FFFFFF', bg=NAVY, al='center')
    for i, (m, r) in enumerate(M.vol[c].iterrows()):
        put(ws, 6 + i, c0, m, MON, color=BLUE); put(ws, 6 + i, c0 + 1, r['Option expiry'], DT, color=BLUE)
        for j, k in enumerate([x for x in r.index if str(x).endswith('%')]):
            put(ws, 6 + i, c0 + 2 + j, float(r[k]), VOL, color=BLUE)
ws.freeze_panes = 'A6'
assert list(M.fut['WTI'].index) == list(M.vol['WTI'].index) and list(M.fut['NG'].index) == list(M.vol['NG'].index)


def volf(c, ratio, ix):
    """Excel text: linear interpolation in strike / futures, flat outside."""
    a, b = ('C', 'K') if c == 'WTI' else ('O', 'W')
    g = f'Vols!${a}$5:${b}$5'; t = f'Vols!${a}$6:${b}${LASTF}'
    x = f'MEDIAN({M.grid[c][0]},{ratio},{M.grid[c][-1]})'; j = f'MIN(8,MATCH({x},{g},1))'
    return (f'=INDEX({t},{ix},{j})+({x}-INDEX({g},{j}))*(INDEX({t},{ix},{j}+1)-INDEX({t},{ix},{j}))'
            f'/(INDEX({g},{j}+1)-INDEX({g},{j}))')


def zerof(d):
    o, p = 'Market!$O$6:$O$11', 'Market!$P$6:$P$11'; x = f'MEDIAN(30,{d},1095)'; j = f'MIN(5,MATCH({x},{o},1))'
    return f'=INDEX({p},{j})+({x}-INDEX({o},{j}))*(INDEX({p},{j}+1)-INDEX({p},{j}))/(INDEX({o},{j}+1)-INDEX({o},{j}))'


# ================================================================== Periods
PERS = list(pd.date_range('2026-07-01', '2028-12-01', freq='MS')); PR = {p: 6 + i for i, p in enumerate(PERS)}
ws = sheet('Periods', 'Calculation Periods: dates, discount factors and forwards',
           ['One row per month. All black cells are formulas on Market. Payment Date = fifth NYMEX business day after period end.',
            'WTI average: days before and after the First Nearby contract rolls, each at its own settlement price.'],
           [9, 11, 11, 7, 8, 9, 10, 7, 9, 10, 8, 7, 9, 8, 7, 9, 10, 8, 9, 8, 9, 11, 16, 9, 9, 10, 10, 12, 6, 6, 6], '7F7F7F')
heads = ['Period', 'Period end', 'Payment Date', 'Days to pay', 'Years to pay', 'Zero rate', 'Discount factor',
         'Days to period end', 'Zero rate (Stratum)', 'DF to period end (Stratum)', 'WTI contract 1', 'Pricing days 1', 'Price 1',
         'WTI contract 2', 'Pricing days 2', 'Price 2', 'WTI average forward', 'WTI delivery month', 'Price', 'NG contract', 'NG price',
         'NG fixing date', 'NG price source', 'CIG basis', 'NWPL basis', 'Stratum WTI forward', 'Stratum NG forward',
         'Current / Non-current', 'WTI row 1', 'WTI row 2', 'NG row']
head(ws, 5, heads, h=45)
A, Dt, LT = 'Market!$D$6:$D$' + str(LASTF), 'Market!$B$6:$B$' + str(LASTF), 'Market!$C$6:$C$' + str(LASTF)
for p, r in PR.items():
    f = {1: p, 2: f'=EOMONTH(A{r},0)', 3: f'=WORKDAY(B{r},5,{HOL})', 4: f'=C{r}-{ASOF}', 5: f'=D{r}/365', 6: zerof(f'D{r}'),
         7: f'=EXP(-F{r}*E{r})', 8: f'=B{r}-{ASOF}', 9: zerof(f'H{r}'), 10: f'=EXP(-I{r}*H{r}/365)',
         29: f'=IFERROR(MATCH(A{r}-1,{LT},1),0)+1', 30: f'=AC{r}+1',
         11: f'=INDEX({Dt},AC{r})', 12: f'=NETWORKDAYS(A{r},INDEX({LT},AC{r}),{HOL})', 13: f'=INDEX({A},AC{r})',
         14: f'=INDEX({Dt},AD{r})', 15: f'=NETWORKDAYS(INDEX({LT},AC{r})+1,B{r},{HOL})', 16: f'=INDEX({A},AD{r})',
         17: f'=(L{r}*M{r}+O{r}*P{r})/(L{r}+O{r})',
         26: f'=INDEX({A},MATCH(EDATE(A{r},1),Market!$A$6:$A${LASTF},0))', 27: f'=INDEX(Market!$I$6:$I${LASTF},MAX(1,AE{r}))',
         28: f'=IF(B{r}<=EDATE({ASOF},12),"Current","Non-current")',
         24: f'=INDEX(Market!$L$6:$L$35,MATCH(A{r},Market!$K$6:$K$35,0))', 25: f'=INDEX(Market!$M$6:$M$35,MATCH(A{r},Market!$K$6:$K$35,0))',
         31: f'=IFERROR(MATCH(A{r},Market!$F$6:$F${LASTF},0),0)'}
    if p == PERS[0]:
        f.update({18: 'n/a', 20: '=Market!W6', 21: '=Market!Y6', 22: '=Market!X6', 23: 'Final settlement'})
    else:
        f.update({18: f'=INDEX({Dt},MATCH(A{r},Market!$A$6:$A${LASTF},0))', 19: f'=INDEX({A},MATCH(A{r},Market!$A$6:$A${LASTF},0))',
                  20: f'=INDEX(Market!$G$6:$G${LASTF},AE{r})', 21: f'=INDEX(Market!$I$6:$I${LASTF},AE{r})',
                  22: f'=INDEX(Market!$H$6:$H${LASTF},AE{r})', 23: 'June 30 settlement'})
    fm_ = {1: MON, 2: DT, 3: DT, 5: '0.0000', 6: '0.000%', 7: DFF, 9: '0.000%', 10: DFF, 13: '0.00', 16: '0.00', 17: '0.0000', 19: '0.00',
           21: '0.000', 22: DT, 24: PX, 25: PX, 26: '0.00', 27: '0.000'}
    for c, v in f.items():
        put(ws, r, c, v, fm_.get(c), color=BLUE if c == 1 else '000000')
ws.freeze_panes = 'B6'

# ================================================================== Fixings
ws = sheet('Fixings', 'WTI Pricing Dates in each Calculation Period',
           ['Pricing Dates in order. The first "Days 1" dates use contract 1, the rest contract 2 (see Periods).',
            'Used in the two-moment calculation: for dates in order, the earlier date of each pair sets the shared variance.'],
           [9, 7, 7, 7] + [9.5] * 23, '7F7F7F')
head(ws, 5, ['Period', 'Days', 'Days 1', 'Days 2'] + list(range(1, 24)))
for p, r in PR.items():
    put(ws, r, 1, f'=Periods!A{r}', MON); put(ws, r, 2, f'=C{r}+D{r}'); put(ws, r, 3, f'=Periods!L{r}'); put(ws, r, 4, f'=Periods!O{r}')
    for j in range(23):
        put(ws, r, 5 + j, f'=IF({CL(5 + j)}$5<=$B{r},WORKDAY($A{r}-1,{CL(5 + j)}$5,{HOL}),0)', 'mm/dd/yy;;', size=9)
ws.freeze_panes = 'E6'


def sdf(r, v1, v2, f1, f2):
    """Excel text: total standard deviation of the monthly average (two contracts, correlation 1)."""
    h, t = 'Fixings!$E$5:$AA$5', f'(Fixings!$E${r}:$AA${r}-{ASOF})/365'
    n, n1, n2 = f'Fixings!$B${r}', f'Fixings!$C${r}', f'Fixings!$D${r}'
    a11 = f'SUMPRODUCT(({h}<={n1})*(2*({n1}-{h})+1)*EXP({v1}^2*{t}))'
    a12 = f'{n2}*SUMPRODUCT(({h}<={n1})*EXP({v1}*{v2}*{t}))'
    a22 = f'SUMPRODUCT(({h}>{n1})*({h}<={n})*(2*({n}-{h})+1)*EXP({v2}^2*{t}))'
    return f'=SQRT(LN(({f1}^2*{a11}+2*{f1}*{f2}*{a12}+{f2}^2*{a22})/({n1}*{f1}+{n2}*{f2})^2))'


def sd1f(r, v):
    h, t = 'Fixings!$E$5:$AA$5', f'(Fixings!$E${r}:$AA${r}-{ASOF})/365'; n = f'Fixings!$B${r}'
    return f'=SQRT(LN(SUMPRODUCT(({h}<={n})*(2*({n}-{h})+1)*EXP({v}^2*{t}))/{n}^2))'


def optf(f, k, sd, call, sign):
    d1 = f'(LN({f}/{k})/{sd}+{sd}/2)'
    return (f'={sign}({f}*NORMSDIST({d1})-{k}*NORMSDIST({d1}-{sd}))' if call else
            f'={sign}({k}*NORMSDIST({sd}-{d1})-{f}*NORMSDIST(-{d1}))')


# ================================================================== Extension
ws = sheet('Extension', 'Extension rights: one option on the whole extension swap',
           ['The counterparty decides once, on the notice date, for all twelve months together. Value = annuity x Black(average forward of the strip).',
            'Forward and weights are by discounted volume, so each month carries the same unit value (TR-07 5.3). Yellow cell = assumption you can change.'],
           [15, 14, 12, 11, 13, 10, 9, 10, 9, 11, 3, 8, 8, 9, 11, 9, 9, 9, 3] + [8.5] * 13, '7F7F7F')
EX = {}
dd = D.set_index('deal')
for b, (deal, cp) in enumerate((('WM-26-0009', 'OGC'), ('WM-26-0012', 'UPB'))):
    d = dd.loc[deal]; r0 = 5 + b * 32
    put(ws, r0, 1, f'{deal}   {ISDA[cp][1]}', bold=True, color=NAVY, size=12)
    for i, (t, v, f, col) in enumerate((('Extension price', d.ext_price, '0.00', BLUE), ('Barrels per day', d.ext_vol, '#,##0', BLUE),
                                        ('Notice date', d.ext_expiry, DT, BLUE), ('Years to notice', f'=(C{r0 + 3}-{ASOF})/365', '0.0000', '000000'),
                                        ('Correlation between contracts', 1.0, '0.00', BLUE))):
        put(ws, r0 + 1 + i, 1, t); put(ws, r0 + 1 + i, 3, v, f, color=col, bg=YEL if i == 4 else None)
    K, V, T, RHO = f'$C${r0 + 1}', f'$C${r0 + 2}', f'$C${r0 + 4}', f'$C${r0 + 5}'
    h = r0 + 7; head(ws, h, ['Month', 'Days', 'Barrels', 'Discount factor', 'Discounted barrels', 'WTI row 1', 'Days 1', 'WTI row 2', 'Days 2', 'Average forward'], h=30)
    ps = list(pd.date_range(d.ext_start, d.ext_end, freq='MS')); a, z = h + 1, h + 12
    for i, p in enumerate(ps):
        r, q = h + 1 + i, PR[p]
        for c, v, f in ((1, f'=Periods!A{q}', MON), (2, f'=DAY(Periods!B{q})', None), (3, f'=B{r}*{V}', '#,##0'), (4, f'=Periods!G{q}', DFF),
                        (5, f'=C{r}*D{r}', '#,##0.0'), (6, f'=Periods!AC{q}', None), (7, f'=Periods!L{q}', None), (8, f'=Periods!AD{q}', None),
                        (9, f'=Periods!O{q}', None), (10, f'=Periods!Q{q}', '0.0000')):
            put(ws, r, c, v, f)
    put(ws, z + 1, 1, 'Total', bold=True); put(ws, z + 1, 3, f'=SUM(C{a}:C{z})', '#,##0', bold=True); put(ws, z + 1, 5, f'=SUM(E{a}:E{z})', '#,##0.0', bold=True)
    head(ws, h, ['WTI row', 'Code', 'Price', 'Weight', 'Strike / futures', 'Volatility', 'Weight x price'], 12)
    head(ws, h, [f'{i + 1}' for i in range(13)], 20); put(ws, h - 1, 20, 'Second-moment matrix: (weight x price)i x (weight x price)j x exp(correlation x vol i x vol j x years)', size=9)
    z2 = h + 13
    for i in range(13):
        r = h + 1 + i
        put(ws, r, 12, f'=F{a}+{i}'); put(ws, r, 13, f'=INDEX({Dt},L{r})'); put(ws, r, 14, f'=INDEX({A},L{r})', '0.00')
        put(ws, r, 15, f'=(SUMPRODUCT(($F${a}:$F${z}=L{r})*$E${a}:$E${z}*$G${a}:$G${z}/($G${a}:$G${z}+$I${a}:$I${z}))+SUMPRODUCT(($H${a}:$H${z}=L{r})*$E${a}:$E${z}*$I${a}:$I${z}/($G${a}:$G${z}+$I${a}:$I${z})))/$E${z + 1}', '0.0000%')
        put(ws, r, 16, f'={K}/N{r}', '0.0000'); put(ws, r, 17, volf('WTI', f'P{r}', f'L{r}'), VOL); put(ws, r, 18, f'=O{r}*N{r}', '0.0000')
        for j in range(13):
            c = CL(20 + j)
            put(ws, r, 20 + j, f'=$R{r}*$R{h + 1 + j}*EXP({"1" if i == j else RHO}*$Q{r}*$Q{h + 1 + j}*{T})', '0.000', size=8)
    r = z + 3
    for t, v, f in (('Average forward', f'=SUM(R{a}:R{z2})', '0.0000'), ('Total standard deviation', f'=SQRT(LN(SUM(T{a}:AF{z2})/C{r}^2))', '0.000000'),
                    ('Effective volatility', f'=C{r + 1}/SQRT({T})', VOL), ('d1', f'=LN(C{r}/{K})/C{r + 1}+C{r + 1}/2', '0.0000'),
                    ('Unit value (short)', f'=-(C{r}*NORMSDIST(C{r + 3})-{K}*NORMSDIST(C{r + 3}-C{r + 1}))', '0.0000'),
                    ('Risk-free value, USD', f'=C{r + 4}*E{z + 1}', USD)):
        put(ws, r, 1, t, bold=t.startswith('Risk')); put(ws, r, 3, v, f, bold=t.startswith('Risk')); r += 1
    EX[deal] = dict(f=f'Extension!$C${z + 3}', sd=f'Extension!$C${z + 4}', T=f'Extension!{T}', u=f'Extension!$C${z + 7}', val=f'Extension!$C${z + 8}')

# ================================================================== Legs + Steps
G0 = 7; LR = {i: G0 + i for i in range(len(L))}; LZ = G0 + len(L) - 1
wl = sheet('Legs', 'All 507 legs: independent value beside StratumRM',
           ['Company side, assets positive. Blue = from signed confirmation or Stratum report; black = formula. Time is Act/365 to the last price fixing, '
            'or to the notice date for extensions. Effective volatility = total standard deviation / square root of time.',
            'Unit values and forwards are undiscounted. Stratum columns are FV-210 as reported. Cause columns follow the order on the Causes sheet and are built on the Steps sheet.'],
           [11, 12, 7, 12, 21, 9, 12, 9, 9, 6, 8, 7, 6, 8, 10, 8, 8, 8, 8, 8, 9.5, 9, 11, 8, 10, 10, 13, 9, 10, 10, 13, 13, 12, 12, 12, 12, 11, 9, 36, 8, 11, 13, 12, 11, 13, 12], '2E75B6')
ws = sheet('Steps', 'How each difference is measured', ['StratumRM is re-created first (u0). Then one Stratum assumption at a time is replaced, in order, and the change in unit value is '
           'multiplied by quantity and Stratum discount factor.',
           'u0 Stratum as run;  u1 expired gas contract at its final settlement;  u2 averaging starts in the Calculation Period;  u3 First Nearby contract on each Pricing Date;  '
           'u4 extension as one option (independent unit value).'],
           [11, 10, 10, 9, 9, 9, 10, 10, 13, 13, 9, 10, 10, 10, 10, 10, 9, 9, 9, 9, 10], '7F7F7F')
wst = ws
hl = ['Leg ID', 'Deal', 'ISDA', 'Index', 'Position', 'Period', 'Quantity', 'Fixed / strike', 'Contract 1', 'Days 1', 'Price 1', 'Contract 2', 'Days 2', 'Price 2',
      'Forward', 'Strike / price 1', 'Volatility 1', 'Strike / price 2', 'Volatility 2', 'Time (years)', 'Total std deviation', 'Effective volatility', 'Payment Date', 'Years to payment',
      'Discount factor', 'Unit value', 'Independent risk-free value', 'Forward', 'Unit value', 'Discount factor', 'Stratum risk-free value', 'Difference (independent less Stratum)',
      '1 Expired gas contract', '2 Averaging start', '3 Contract roll', '4 Extension', '5 Payment Date', 'Rounding', 'Cause', 'Spread (bp)', 'Credit adjustment',
      'Independent fair value', 'Current / Non-current', 'Stratum credit adj (re-created)', 'Stratum fair value', 'Difference in fair value']
head(wl, 6, hl, h=54)
for c0, c1, t, col in ((1, 8, 'Trade (signed confirmation)', '44546A'), (9, 27, 'Independent valuation', NAVY), (28, 31, 'StratumRM FV-210', '7F6000'),
                       (32, 39, 'Risk-free difference by cause', '833C0B'), (40, 46, 'Fair value including credit', '375623')):
    wl.merge_cells(start_row=5, start_column=c0, end_row=5, end_column=c1); put(wl, 5, c0, t, bold=True, color='FFFFFF', bg=col, al='center')
    for c in range(c0, c1 + 1): wl.cell(6, c).fill = fill(col)
put(wl, 4, 1, 'Total', bold=True)
head(ws, 6, ['Leg ID', 'Stratum DF', 'Stratum forward', 'Strike / fwd', 'Volatility', 'Years to period end', 'Stratum std dev', 'u0 Stratum', 'u0 value, USD', 'FV-210 value, USD',
             'Re-creation error', 'Std dev, averaging in period', 'u1', 'u2', 'u3', 'u4', 'Ext: strike / price 1', 'Ext: vol 1', 'Ext: strike / price 2', 'Ext: vol 2', 'Ext: std dev'], h=45)
bi = {c: 8 + i for i, c in enumerate(CP)}        # rows of the ISDA table on 'FV by ISDA'
gi = {}
for i, g in enumerate(['Cordillera', 'Hollis & Rhine', 'Larkmoor', 'Ostrander', 'Union Prairie']):
    gi[g] = i
for i, x in L.iterrows():
    r, p = LR[i], PR[x.per]; swap = x.pos == 'Receive fixed'; ext = 'extension' in x.pos; call = 'call' in x.pos
    sign = '-' if x.pos.startswith('Short') else ''
    P = lambda c: f'=Periods!{c}{p}'
    v = {1: x.leg, 2: x.deal, 3: x.cp, 4: x['index'], 5: x.pos, 6: x.per, 7: float(x.q), 8: float(x.k), 23: P('C'), 24: P('E'), 25: P('G')}
    s = {1: f'=Legs!A{r}', 2: f'=Periods!J{p}', 6: f'=Periods!H{p}/365'}
    if x['index'] == 'WTI average':
        s[3] = P('Z')
        if ext:
            e = EX[x.deal]
            v.update({9: 'Strip', 15: '=' + e['f'], 20: '=' + e['T'], 21: '=' + e['sd'], 22: f'=U{r}/SQRT(T{r})', 26: '=' + e['u']})
            s.update({17: f'=Legs!H{r}/Periods!M{p}', 18: volf('WTI', f'Q{r}', f'Periods!AC{p}'), 19: f'=Legs!H{r}/Periods!P{p}', 20: volf('WTI', f'S{r}', f'Periods!AD{p}'),
                      21: sdf(p, f'R{r}', f'T{r}', f'Periods!M{p}', f'Periods!P{p}')})
        else:
            v.update({9: P('K'), 10: P('L'), 11: P('M'), 12: P('N'), 13: P('O'), 14: P('P'), 15: f'=(J{r}*K{r}+M{r}*N{r})/(J{r}+M{r})'})
            if not swap:
                v.update({16: f'=H{r}/K{r}', 17: volf('WTI', f'P{r}', f'Periods!AC{p}'), 18: f'=H{r}/N{r}', 19: volf('WTI', f'R{r}', f'Periods!AD{p}'),
                          20: f'=(MAX(Fixings!E{p}:AA{p})-{ASOF})/365', 21: sdf(p, f'Q{r}', f'S{r}', f'K{r}', f'N{r}')})
        if not swap:
            s.update({4: f'=Legs!H{r}/C{r}', 5: volf('WTI', f'D{r}', f'Periods!AC{p}'),
                      7: f'=SQRT(LN(2*(EXP(E{r}^2*F{r})-1-E{r}^2*F{r})/(E{r}^2*F{r})^2))', 12: sd1f(p, f'E{r}')})
    elif x['index'] == 'WTI last day':
        v.update({9: P('R'), 10: 1, 11: P('S'), 15: f'=K{r}'}); s[3] = P('S')
    elif 'basis' in x['index']:
        c = 'X' if 'CIG' in x['index'] else 'Y'
        v.update({9: x['index'], 10: 1, 11: P(c), 15: f'=K{r}'}); s[3] = P(c)
    else:
        v.update({9: P('T'), 10: 1, 11: P('U'), 15: f'=K{r}'}); s[3] = P('AA')
        if not swap:
            s.update({4: f'=Legs!H{r}/C{r}', 5: volf('NG', f'D{r}', f'MAX(1,Periods!AE{p})')})
            if x.per == PERS[0]:
                v.update({20: 0, 21: 0}); s[6] = f'=(Market!H6-{ASOF})/365'
            else:
                v.update({16: f'=H{r}/K{r}', 17: volf('NG', f'P{r}', f'Periods!AE{p}'), 20: f'=(Periods!V{p}-{ASOF})/365', 21: f'=Q{r}*SQRT(T{r})'}); s[6] = f'=T_{r}'.replace('T_', 'Legs!T')
            s[7] = f'=E{r}*SQRT(F{r})'
    if swap:
        v[26] = f'=H{r}-O{r}'; s[8] = f'=Legs!H{r}-C{r}'
    else:
        s[8] = optf(f'C{r}', f'Legs!H{r}', f'G{r}', call, sign)
        if not ext:
            zero_vol = x['index'] == 'NG last day' and x.per == PERS[0]
            v[22] = 0 if zero_vol else f'=U{r}/SQRT(T{r})'
            v[26] = (f'={sign}MAX(O{r}-H{r},0)' if call else f'={sign}MAX(H{r}-O{r},0)') if zero_vol else optf(f'O{r}', f'H{r}', f'U{r}', call, sign)
    s[13] = f'=Legs!Z{r}' if x['index'] == 'NG last day' else f'=H{r}'
    s[14] = optf(f'C{r}', f'Legs!H{r}', f'L{r}', call, sign) if (x['index'] == 'WTI average' and not swap) else f'=M{r}'
    s[15] = optf(f'Periods!Q{p}', f'Legs!H{r}', f'U{r}', True, '-') if ext else (f'=Legs!Z{r}' if x['index'] == 'WTI average' else f'=N{r}')
    s[16] = f'=Legs!Z{r}'
    s[9] = f'=Legs!G{r}*B{r}*H{r}'; s[10] = f'=Legs!AE{r}'; s[11] = f'=I{r}-J{r}'
    w = f'$G{r}*Steps!$B{r}'
    v.update({27: f'=G{r}*Y{r}*Z{r}', 28: float(x.f_s), 29: float(x.u_s), 30: float(x.df_s), 31: float(x.fv_s), 32: f'=AA{r}-AE{r}',
              33: f'={w}*(Steps!M{r}-Steps!H{r})', 34: f'={w}*(Steps!N{r}-Steps!M{r})', 35: f'={w}*(Steps!O{r}-Steps!N{r})', 36: f'={w}*(Steps!P{r}-Steps!O{r})',
              37: f'=G{r}*(Y{r}-Steps!B{r})*Z{r}', 38: f'=AF{r}-SUM(AG{r}:AK{r})',
              39: f'=IF(ABS(AF{r})<1,"None (under $1)",IF(ABS(AG{r})>=1,"1 Expired contract. ","")&IF(ABS(AH{r})>=1,"2 Averaging start. ","")&IF(ABS(AI{r})>=1,"3 Contract roll. ","")'
                  f'&IF(ABS(AJ{r})>=1,"4 Extension. ","")&IF(ABS(AK{r})>=1,"5 Payment Date. ","")&IF(ABS(AF{r})<1000,"Too small to matter.",""))',
              40: f"=INDEX('FV by ISDA'!$E$8:$E$13,MATCH(C{r},'FV by ISDA'!$B$8:$B$13,0))", 41: f'=AA{r}*(EXP(-AN{r}/10000*X{r})-1)', 42: f'=AA{r}+AO{r}', 43: P('AB'),
              44: f"=AE{r}*(EXP(-INDEX(Credit!$D$47:$D$52,MATCH(C{r},Credit!$B$47:$B$52,0))/10000*X{r})-1)", 45: f'=AE{r}+AR{r}', 46: f'=AP{r}-AS{r}'})
    fmts = {6: MON, 7: '#,##0', 8: PX, 11: '0.0000', 14: '0.00', 15: PX, 16: '0.0000', 17: VOL, 18: '0.0000', 19: VOL, 20: '0.0000', 21: '0.000000', 22: VOL, 23: DT, 24: '0.0000', 25: DFF,
            26: PX, 28: PX, 29: PX, 30: DFF, 38: '0.00', 40: '0'}
    inputs = {1, 2, 3, 4, 5, 6, 7, 8, 28, 29, 30, 31}
    for c, val in v.items():
        fmt = fmts.get(c) or (USD if c in (27, 31, 32, 33, 34, 35, 36, 37, 41, 42, 44, 45, 46) else None)
        put(wl, r, c, val, fmt, color=BLUE if c in inputs else '000000', size=9, bg=PALE if c in (27, 31) else None, al='center' if c in (9, 12, 43) else None)
    sf = {2: DFF, 3: PX, 4: '0.0000', 5: VOL, 6: '0.0000', 7: '0.000000', 8: PX, 9: USD2, 10: USD, 11: '0.00', 12: '0.000000', 13: PX, 14: PX, 15: PX, 16: PX, 17: '0.0000', 18: VOL, 19: '0.0000', 20: VOL, 21: '0.000000'}
    for c, val in s.items():
        put(wst, r, c, val, sf.get(c), size=9)
for c in (27, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 44, 45, 46):
    put(wl, 4, c, f'=SUM({CL(c)}{G0}:{CL(c)}{LZ})', USD, bold=True, size=9)
wl.freeze_panes = 'G7'; wl.auto_filter.ref = f'A6:AT{LZ}'; wst.freeze_panes = 'B7'
put(wst, 4, 1, 'Total', bold=True); put(wst, 4, 9, f'=SUM(I{G0}:I{LZ})', USD, bold=True, size=9); put(wst, 4, 10, f'=SUM(J{G0}:J{LZ})', USD, bold=True, size=9)
put(wst, 4, 11, f'=MAX(MAX(K{G0}:K{LZ}),-MIN(K{G0}:K{LZ}))', '"max "0.00', bold=True, size=9)
rng = lambda c: f'Legs!${c}${G0}:${c}${LZ}'

# ================================================================== Credit
ws = sheet('Credit', 'Credit adjustment by ISDA agreement and Calculation Period (TR-07 section 4)',
           ['Left: net risk-free value for the month. Right: that value x (exp(-spread x years to payment) - 1). Below: StratumRM FV-215 re-created from its own legs to show the method is understood.',
            'Company spread applies when the agreement is a net liability, counterparty spread when it is a net asset.'],
           [10, 12, 13, 13, 13, 13, 13, 13, 3, 13, 13, 13, 13, 13, 13, 13], '7F7F7F')
head(ws, 5, ['Period', 'Years to pay'] + CP, h=20); head(ws, 5, CP + ['Total'], 10)
put(ws, 4, 1, 'Spread (bp)', bold=True)
for j, c in enumerate(CP):
    put(ws, 4, 3 + j, f"='FV by ISDA'!E{bi[c]}", '0', bold=True)
for p, r in PR.items():
    put(ws, r, 1, p, MON); put(ws, r, 2, f'=Periods!E{r}', '0.0000')
    for j, c in enumerate(CP):
        put(ws, r, 3 + j, f'=SUMIFS({rng("AA")},{rng("C")},{CL(3 + j)}$5,{rng("F")},$A{r})', USD)
        put(ws, r, 10 + j, f'={CL(3 + j)}{r}*(EXP(-{CL(3 + j)}$4/10000*$B{r})-1)', USD)
    put(ws, r, 16, f'=SUM(J{r}:O{r})', USD)
t = 36; put(ws, t, 1, 'Total', bold=True)
for c in list(range(3, 9)) + list(range(10, 17)):
    put(ws, t, c, f'=SUM({CL(c)}6:{CL(c)}35)', USD, bold=True)
put(ws, 39, 1, 'StratumRM FV-215 re-created', bold=True, color=NAVY, size=12)
head(ws, 40, ['Group', 'Risk-free value', 'Net asset or liability', 'Spread (bp)', 'Credit adj (re-created)', 'FV-215 credit adj', 'Difference', 'FV-215 spread'], h=30)
# group table rows 41-45; entity lookup rows 47-52
for i, g in enumerate(gi):
    r = 41 + i; ents = [c for c in CP if STRATUM_GROUP[c] == g]; row = FV215[FV215['Counterparty group'] == g].iloc[0]
    put(ws, r, 1, g); put(ws, r, 2, '=' + '+'.join(f'SUMIFS({rng("AE")},{rng("C")},"{c}")' for c in ents), USD)
    put(ws, r, 3, f'=IF(B{r}>=0,"Asset","Liability")')
    put(ws, r, 4, f'=IF(B{r}>=0,MAX({",".join(SPR[ISDA[c][1]] for c in ents)}),{SPR[OWN]})', '0')
    put(ws, r, 5, '=' + '+'.join(f'SUMIFS({rng("AR")},{rng("C")},"{c}")' for c in ents), USD)
    put(ws, r, 6, float(row['Credit adj']), USD, color=BLUE); put(ws, r, 7, f'=E{r}-F{r}', '0.0'); put(ws, r, 8, float(row['Spread used (bp)']), '0', color=BLUE)
put(ws, 46, 1, 'Spread Stratum applies to each agreement', size=9)
for i, c in enumerate(CP):
    put(ws, 47 + i, 1, STRATUM_GROUP[c]); put(ws, 47 + i, 2, c); put(ws, 47 + i, 4, f'=D{41 + gi[STRATUM_GROUP[c]]}', '0')
ws.freeze_panes = 'C6'

# ================================================================== FV by ISDA
ws = sheet('FV by ISDA', 'Fair value supported at June 30, 2026, by ISDA agreement', ['USD, Company side. Current = Calculation Periods ending by June 30, 2027. Offset inside each agreement only, '
           'current and non-current separately (TR-07 5.1).', 'Live: sums of the Legs sheet.'], [12, 8, 40, 16, 15, 15, 17, 17, 18, 3, 17, 17, 17], 'C00000')
put(ws, 5, 1, '1. Fair value to book', bold=True, color=NAVY, size=12)
head(ws, 7, ['Register ref', 'Code', 'Counterparty', 'Risk-free value', 'Spread (bp)', 'Credit adjustment', 'Fair value', 'Current', 'Non-current'], h=30)
head(ws, 7, ['Stratum fair value', 'Stratum current', 'Stratum non-current'], 11, bg='7F6000')
for c, r in bi.items():
    put(ws, r, 1, ISDA[c][0]); put(ws, r, 2, c); put(ws, r, 3, ISDA[c][1])
    put(ws, r, 4, f'=SUMIFS({rng("AA")},{rng("C")},B{r})', USD); put(ws, r, 5, f'=IF(D{r}>=0,{SPR[ISDA[c][1]]},{SPR[OWN]})', '0')
    put(ws, r, 6, f'=SUMIFS({rng("AO")},{rng("C")},B{r})', USD); put(ws, r, 7, f'=D{r}+F{r}', USD, bold=True)
    for j, b in ((8, 'Current'), (9, 'Non-current')):
        put(ws, r, j, f'=SUMIFS({rng("AP")},{rng("C")},$B{r},{rng("AQ")},"{b}")', USD, bold=True, bg=GRN)
        put(ws, r, j + 4, f'=SUMIFS({rng("AS")},{rng("C")},$B{r},{rng("AQ")},"{b}")', USD)
    put(ws, r, 11, f'=L{r}+M{r}', USD)
r = 14; put(ws, r, 3, 'Total', bold=True)
for c in (4, 6, 7, 8, 9, 11, 12, 13):
    put(ws, r, c, f'=SUM({CL(c)}8:{CL(c)}13)', USD, bold=True); ws.cell(r, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 15, 11, 'Stratum split by agreement is re-created; FV-215 itself reports Hollis & Rhine as one group.', size=8, color='595959')
put(ws, 17, 1, '2. Balance sheet lines', bold=True, color=NAVY, size=12)
head(ws, 18, ['Line', '', '', 'Supported', '', 'Stratum FV-215', 'Difference', 'Over $2.0 million?', 'Of which: netting the two H&R entities'], h=42)
g215 = FV215.set_index('Counterparty group')
put(ws, 23, 1, 'Net', bold=True)
gr = {g: 27 + i for g, i in gi.items()}
for i, (nm, col, gc, sg) in enumerate((('Current derivative assets', 'H', 'E', '>'), ('Non-current derivative assets', 'I', 'F', '>'),
                                       ('Current derivative liabilities', 'H', 'E', '<'), ('Non-current derivative liabilities', 'I', 'F', '<'))):
    r = 19 + i; put(ws, r, 1, nm)
    put(ws, r, 4, f'=SUMIF({col}8:{col}13,"{sg}0")', USD, bold=True, bg=GRN); put(ws, r, 6, f'=SUMIF({gc}27:{gc}31,"{sg}0")', USD); put(ws, r, 7, f'=D{r}-F{r}', USD, bold=True)
    put(ws, r, 8, f'=IF(ABS(G{r})>=2000000,"Yes - material","No")', bold=True)
    mm = 'MAX' if sg == '>' else 'MIN'
    put(ws, r, 9, f'=({mm}({col}{bi["HRE"]},0)+{mm}({col}{bi["HRB"]},0))-{mm}({col}{bi["HRE"]}+{col}{bi["HRB"]},0)', USD)
for c in (4, 6, 7):
    put(ws, 23, c, f'=SUM({CL(c)}19:{CL(c)}22)', USD, bold=True); ws.cell(23, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 23, 8, '=IF(ABS(G23)>=2000000,"Yes - material","No")', bold=True)
put(ws, 23, 9, '=SUM(I19:I22)', USD, bold=True)
head(ws, 26, ['FV-215 as reported', '', 'Fair value', 'Credit adj', 'Current', 'Non-current'], bg='7F6000')
for g, r in gr.items():
    x = g215.loc[g]; put(ws, r, 1, g)
    for c, k in ((3, 'Fair value'), (4, 'Credit adj'), (5, 'Current'), (6, 'Non-current')):
        put(ws, r, c, float(x[k]), USD, color=BLUE)
put(ws, 32, 1, 'Total', bold=True)
for c in (3, 4, 5, 6): put(ws, 32, c, f'=SUM({CL(c)}27:{CL(c)}31)', USD, bold=True)
put(ws, 35, 1, '3. Entry from the booked March 31 balances to June 30', bold=True, color=NAVY, size=12)
put(ws, 36, 1, 'Positive = debit, parentheses = credit. Use A alone if March 31 is not corrected, or B then C if it is. A and C hold only if nothing has been posted to these accounts since March 31 (note below).', size=9)
head(ws, 37, ['Line', '', '', 'March 31 as booked (split re-created)', '', 'A. March 31 not corrected: entry to June 30', 'B. Correct March 31 first', 'C. Then entry to June 30', 'June 30 balance to book'], h=54)
JL = ['Current derivative assets', 'Non-current derivative assets', 'Current derivative liabilities', 'Non-current derivative liabilities']
for i, nm in enumerate(JL):
    r = 38 + i; put(ws, r, 1, nm); put(ws, r, 4, f"='Q1 2026'!B{10 + i}", USD); put(ws, r, 9, f'=D{19 + i}', USD, bold=True, bg=GRN)
    put(ws, r, 6, f'=I{r}-D{r}', USD, bold=True); put(ws, r, 7, f"='Q1 2026'!C{10 + i}-D{r}", USD); put(ws, r, 8, f"=I{r}-'Q1 2026'!C{10 + i}", USD)
put(ws, 42, 1, 'Rounding in the re-created split'); put(ws, 42, 4, "='Q1 2026'!B9-SUM(D38:D41)", USD); put(ws, 42, 6, '=-D42', USD); put(ws, 42, 7, '=-D42', USD); put(ws, 42, 8, 0, USD); put(ws, 42, 9, 0, USD)
put(ws, 43, 1, 'Net fair value', bold=True)
for c in (4, 6, 7, 8, 9):
    put(ws, 43, c, f'=SUM({CL(c)}38:{CL(c)}42)', USD, bold=True); ws.cell(43, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 44, 1, 'Other side of A and C: change in fair value of derivatives')
for c in (6, 8): put(ws, 44, c, f'=-{CL(c)}43', USD)
put(ws, 45, 1, 'Other side of B: first-quarter correction, account to be decided (note below)'); put(ws, 45, 7, '=-G43', USD)
for i, (t, h) in enumerate((
        ('The booked split between the four lines is re-created, because FV-215 for March 31 is not in the folder. Only the net of $21,021,037 (JE 2026-03-0418) is known to be what was posted. Agree the four opening lines to the ledger before posting; a different split moves dollars between lines of A and B, not the net.', 29),
        ('The June 30 column is the target in every case. If the premium paid on June 11 for deal 0029, settlements or anything else has been posted to these accounts since March 31, replace A (or C) with the June 30 column less the current ledger balance (after B, if B is posted), line by line. The other side then already includes those items, so do not add them to earnings again.', 42),
        ('The other side of A and C is the change in recorded fair value, not the whole earnings effect: see Q1 2026, section 3. The other side of B belongs to the first quarter, not to second-quarter earnings. The Controller, the CFO and the auditors must decide the account before B is posted.', 28),
        ('These balances exclude June settlements, which were unpaid at June 30 and are recorded separately as receivable or payable, agreement by agreement (TR-07 2.1, 5.1). See Q2 settlements.', 28))):
    para(ws, 46 + i, t, 1, 9, h)
put(ws, 51, 1, '4. Reference only: correction if the Stratum balances have been loaded', bold=True, color=NAVY, size=12)
head(ws, 52, ['Line', '', '', 'Debit', '', 'Credit'])
for i, (nm, ref) in enumerate(list(zip(JL, ('G19', 'G20', 'G21', 'G22'))) + [('Gain / loss on derivatives', '-G23')]):
    r = 53 + i; put(ws, r, 1, nm); put(ws, r, 4, f'=MAX({ref},0)', USD); put(ws, r, 6, f'=MAX(-({ref}),0)' if ref[0] == '-' else f'=MAX(-{ref},0)', USD)
put(ws, 58, 1, 'Total', bold=True); put(ws, 58, 4, '=SUM(D53:D57)', USD, bold=True); put(ws, 58, 6, '=SUM(F53:F57)', USD, bold=True)
para(ws, 59, 'Not needed if nothing is posted from Stratum. It moves Stratum\'s June 30 balances to the supported ones. FV-215\'s four lines add to $1 less than its printed total, so the gain here is $1 less than the $135,646 on Summary.', 1, 9, 28)

# ================================================================== Deals
st = {}
txt = subprocess.run(['pdftotext', '-layout', f'{INP}/Counterparty_Statements_20260630.pdf', '-'], capture_output=True, text=True).stdout
for ref, wm, ty, v in re.findall(r'(\S+)\s+(WM-\d\d-\d{4})\s+(.+?)\s+\d\d/\d\d/\d{4}\s+(\(?[\d,]+\.\d\d\)?)', txt):
    st[wm] = (ref, -float(v.strip('()').replace(',', '')) * (-1 if v.startswith('(') else 1))
assert len(st) == 32 and all(st[d.deal][0] == d.cpty_ref for d in D.itertuples())
# Cordillera's marks are dated June 29: estimate that day's curve from the three contracts in the NYMEX history
m29 = fm.Market(f'{INP}/MktData_20260630.xlsx', f'{INP}/NYMEX_Settlements_2026H1.csv', Q2)
hist = pd.read_csv(f'{INP}/NYMEX_Settlements_2026H1.csv'); CHG = {}
for c, pc in (('WTI', 'CL'), ('NG', 'NG')):
    a, b = [hist[(hist['product'] == pc) & (hist.trade_date == x)].set_index('contract').settle for x in ('2026-06-29', '2026-06-30')]
    d3 = (b - a).loc[m29.fut[c].Code[:3]].values; q = (d3[2] / d3[0]) ** .5
    CHG[c] = np.r_[d3, d3[2] * q ** np.arange(1, NF - 2)]; m29.fut[c]['Settle'] = m29.fut[c]['Settle'] - CHG[c]
l29, _ = fm.value_legs(m29, D, fm.make_legs(D, Q2), '9.4')
v29 = l29.groupby('deal').value.sum()

NM = {'x_expired': '1 Expired gas contract', 'x_average': '2 Averaging start', 'x_roll': '3 Contract roll', 'x_ext': '4 Extension', 'x_pay': '5 Payment Date'}
ws = sheet('Deals', 'Value by deal', ['Risk-free value, USD, Company side. TR-07 6.3: differences over $300,000 are investigated. All are explained by the causes shown.', 'Live: sums of the Legs sheet.'],
           [12, 7, 17, 13, 10, 10, 7, 14, 14, 14, 12, 12, 13, 12, 12, 10, 9, 52], '2E75B6')
head(ws, 5, ['Deal', 'ISDA', 'Type', 'Index', 'Start', 'End', 'Legs', 'Independent', 'Stratum', 'Difference', 'Over $300,000?', NM['x_expired'], NM['x_average'], NM['x_roll'], NM['x_ext'], NM['x_pay'], 'Rounding', 'Explanation'], h=45)
for i, d in enumerate(D.itertuples()):
    r = 6 + i; g = L[L.deal == d.deal]
    for c, v, f in ((1, d.deal, None), (2, d.cp, None), (3, d.type.capitalize(), None), (4, d.index, None), (5, max(d.start, PERS[0]), MON), (6, d.ext_end if d.ext_end == d.ext_end else d.end, MON)):
        put(ws, r, c, v, f, size=9)
    put(ws, r, 7, f'=COUNTIF({rng("B")},A{r})', size=9)
    for c, k in ((8, 'AA'), (9, 'AE'), (12, 'AG'), (13, 'AH'), (14, 'AI'), (15, 'AJ'), (16, 'AK'), (17, 'AL')):
        put(ws, r, c, f'=SUMIF({rng("B")},$A{r},{rng(k)})', USD if c != 17 else '0.00', size=9, bold=c == 8)
    put(ws, r, 10, f'=H{r}-I{r}', USD, size=9, bold=True); put(ws, r, 11, f'=IF(ABS(J{r})>300000,"Yes","No")', size=9, al='center')
    cs = {k: g[k].sum() for k in CAUSES}; tot = sum(cs.values()); big = [k for k in sorted(cs, key=lambda k: -abs(cs[k])) if abs(cs[k]) >= 1000]
    W = {'x_expired': 'July gas leg priced on the August contract instead of the final July settlement', 'x_average': 'option volatility understated because averaging was assumed to start June 30',
         'x_roll': 'forward taken from one oil contract all month', 'x_ext': 'extension valued as twelve separate options', 'x_pay': 'discounted to period end, not Payment Date'}
    e = '; '.join(f'{W[k]} ({cs[k]:+,.0f})' for k in big) if abs(tot) >= 1000 else f'Too small to matter: discounting to period end and rounding ({tot:+,.0f})'
    put(ws, r, 18, e[0].upper() + e[1:] + '.', size=9, wrap=True); ws.row_dimensions[r].height = 12.5 * max(1, -(-len(e) // 56)) + 3
    for c in range(1, 18): ws.cell(r, c).alignment = Alignment(vertical='top', horizontal='center' if c == 11 else None)
r = 38; put(ws, r, 1, 'Total', bold=True)
for c in (7, 8, 9, 10, 12, 13, 14, 15, 16, 17):
    put(ws, r, c, f'=SUM({CL(c)}6:{CL(c)}37)', USD, bold=True, size=9)
put(ws, r, 11, '=COUNTIF(K6:K37,"Yes")&" deals"', bold=True, size=9, al='center'); ws.freeze_panes = 'B6'

# ================================================================== Causes
ws = sheet('Causes', 'Why the StratumRM number differs', ['USD, independent less Stratum. Positive = Stratum understates the Company\'s value. Risk-free columns are live from Legs; credit effects come from the model.',
           'Each amount is the change from fixing that cause after the ones above it. Another order moves dollars between causes 2, 3 and 4 but not the total. Read 2b and 4 together (note below the table).'], [5, 40, 15, 14, 15, 15, 15, 27, 62, 46], 'C00000')
head(ws, 5, ['#', 'Cause', 'June 30 risk-free', 'June 30 credit effect', 'June 30 fair value', 'March 31 risk-free', 'March 31 fair value', 'Quarters affected', 'What Stratum does, and the evidence', 'Repair'], h=32)
s1 = lambda k, m=None: float((L1[k] if m is None else L1[k][m]).sum()); e1 = L1.pos.str.contains('extension'); e2 = L.pos.str.contains('extension')
EXT = '"Short call (extension)"'
rows = [
    ('1', 'First-month gas: contract had already expired', f'=SUM({rng("AG")})', CR2['x_expired'], s1('x_expired'), CR1['x_expired'],
     'Q1 2026 and Q2 2026. Same rule at earlier quarter-ends; cannot be priced from the folder.',
     'Gas for the month after quarter-end is already fixed, because its contract has settled for the last time and left the curve. Stratum uses the nearest listed month instead (methods note, section 3). '
     'June 30: July (NGN6) settled June 26 at $2.948; Stratum used August at $3.180. Affects the July legs of 4 deals: 0119, 0124, 0128, 0014. '
     'March 31: April (NGJ6) settled March 27 at $2.614; Stratum used May at $2.694. Affects the April legs of 3 deals: 0119, 0124, 0128 (see Q1 legs).', 'Load final settlements for contracts that have expired but whose month is not over.'),
    ('2a', 'Option averaging starts too early: collars and puts', f'=SUM({rng("AH")})-C8', CR2['avg_opt'], s1('x_average', ~e1), 0.,
     'Q2 2026 only. Release 9.4 was installed May 16, 2026. March 31 used release 9.3.2 and its option averaging is right.',
     'Monthly-average oil options are priced as if daily averaging began on June 30 instead of on the first day of each month. That removes about two-thirds of the variance on later months. The $60 puts for December 2028 need about 27% volatility; Stratum '
     'in effect used 16%. The vendor tested only options in the current month, where the two start dates coincide.', 'Return to release 9.3.2 averaging or obtain a vendor fix; retest on options out to 2028.'),
    ('2b', 'Option averaging starts too early: extension legs', f'=SUMIFS({rng("AH")},{rng("E")},{EXT})', CR2['avg_ext'], s1('x_average', e1), 0., 'Q2 2026 only, as above.',
     'Same error on the 24 extension legs of deals 0009 and 0012. At June 30 it more than offsets cause 4.', 'As above.'),
    ('3', 'Oil average priced on one contract all month', f'=SUM({rng("AI")})', CR2['x_roll'], s1('x_roll'), CR1['x_roll'],
     'Q1 2026 and Q2 2026. Same rule at earlier quarter-ends; cannot be priced from the folder.',
     'The confirmations average the First Nearby contract on each day. That contract rolls around the 20th, so roughly the last third of each month prices on the next one. July is 14 days at $74.50 and 8 at $73.35, an average of $74.08. Stratum '
     'uses $74.50 for all of July. Prices fall with time, so Stratum\'s forwards are too high.', 'Build monthly-average forwards (and volatilities) from daily First Nearby contracts.'),
    ('4', 'Extension valued as twelve separate options', f'=SUM({rng("AJ")})', CR2['x_ext'], s1('x_ext'), CR1['x_ext'],
     'Q1 2026 and Q2 2026. Both deals were traded in February 2026, so no earlier quarter.',
     'Ostrander (0009) and Union Prairie (0012) may extend once, for the whole year, or not at all. Stratum books twelve monthly calls, each exercised on its own (methods note, section 2). On the same volatility, twelve separate choices are worth more than one, so this '
     'overstates the liability once 2b is fixed. At June 30 the two together understate it. Union Prairie\'s own mark on 0012 is within about $64,000 of this valuation.', 'Book each extension as one option on the extension swap.'),
    ('5', 'Discounted to period end, not Payment Date', f'=SUM({rng("AK")})', CR2['x_pay'], s1('x_pay'), CR1['x_pay'],
     'Every quarter. Too small to matter.', 'TR-07 3.3 requires the Payment Date, about a week later than the period end Stratum uses.', 'Change when other repairs are made.'),
    ('6', 'Hollis & Rhine: two companies netted as one', 0., CR2['group'], 0., CR1['group'],
     'Q1 2026 and Q2 2026. All open deals with the Bank date from March 2026.',
     'Stratum nets Energy Trading LLC and Bank AG and charges one spread. Legal\'s register shows two ISDA agreements with no set-off between them. The effect on net value is small, but netting removes about $2.6 million from both non-current assets '
     'and non-current liabilities.', 'Split the two entities in the Admin parent table (TR-07 7.3 approval needed).'),
    ('7', 'Rounding in the Stratum report', f'=SUM({rng("AL")})', None, None, None, 'None', 'FV-210 rounds each leg to the dollar.', 'None needed.'),
]
r = 6
for k, (n, c, rf, cr, rf1, cr1, qt, ev, fx) in enumerate(rows):
    put(ws, r, 1, n, bold=True, wrap=True); put(ws, r, 2, c, bold=True, wrap=True); put(ws, r, 3, rf, USD, wrap=True)
    put(ws, r, 8, qt, wrap=True, size=9); put(ws, r, 9, ev, wrap=True, size=9); put(ws, r, 10, fx, wrap=True, size=9)
    if n == '7':
        put(ws, r, 4, f"='FV by ISDA'!F14-Legs!AR4-SUM(D6:D{r - 1})", USD, wrap=True)
        put(ws, r, 5, f'=C{r}+D{r}', USD, wrap=True, bold=True); put(ws, r, 6, float(L1.value.sum() - L1.fv_s.sum() - sum(s1(x) for x in CAUSES)), USD, wrap=True)
        put(ws, r, 7, f'=F{r}', USD, wrap=True, bold=True)
    else:
        put(ws, r, 4, float(cr), USD, wrap=True); put(ws, r, 5, f'=C{r}+D{r}', USD, wrap=True, bold=True)
        put(ws, r, 6, float(rf1), USD, wrap=True); put(ws, r, 7, f'=F{r}+{float(cr1)!r}', USD, wrap=True, bold=True)
    ws.row_dimensions[r].height = max(30, 12.2 * -(-len(ev) // 66) + 6, 12.2 * -(-len(qt) // 27) + 6, 12.2 * -(-len(fx) // 48) + 6)
    r += 1
put(ws, r, 2, 'Total difference', bold=True)
for c in range(3, 8):
    put(ws, r, c, f'=SUM({CL(c)}6:{CL(c)}{r - 1})', USD, bold=True); ws.cell(r, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
CT = r
put(ws, r + 1, 2, 'Check: independent less Stratum'); put(ws, r + 1, 3, '=Legs!AF4', USD); put(ws, r + 1, 5, '=Legs!AT4', USD)
para(ws, r + 3, 'Credit effects of causes 1 to 5 keep Stratum\'s Hollis & Rhine grouping; cause 6 is the effect of splitting it at the corrected values.', 1, 9, 16)
para(ws, r + 4, ('Read 2b and 4 together. At June 30, before credit, Stratum carries the two extension rights at $(%.2f) million; the supported value is $(%.2f) million. Stratum understates that liability by $%.2f million. '
     'On those legs a $(8.20) million understatement (2b), a $4.07 million overstatement (4) and $0.16 million from cause 3 offset each other. If the extension were fixed first, cause 4 would be $(%.2f) million including credit and 2b would be nil. '
     'At March 31, before release 9.4, Stratum overstated the liability by $%.2f million ($(%.2f) million against $(%.2f) million).')
     % (-EXT_STR['Q2'], -EXT_SUP['Q2'], EXT_STR['Q2'] - EXT_SUP['Q2'], -EXT_1ST, EXT_SUP['Q1'] - EXT_STR['Q1'], -EXT_STR['Q1'], -EXT_SUP['Q1']), 1, 9, 44)
put(ws, r + 6, 2, 'Checked and found right in Stratum', bold=True, color=NAVY)
for i, t in enumerate(('All 32 deals are there once. Counterparty, dates, daily volumes, prices and strikes match the signed confirmations on all 507 legs.',
                       'Futures, volatilities, basis, OIS rates and credit spreads match Treasury\'s June 30 file. Front-month futures also match the NYMEX history.',
                       'Gas options (other than July), basis swaps, gas swaps (other than July) and the bullet oil swap 0023 use the right contract and formula.',
                       'Signs, and the twelve-month split between current and non-current.')):
    para(ws, r + 7 + i, t, 2, 9, 16)
ws.freeze_panes = 'C6'

# ================================================================== Statements
ws = sheet('Statements', 'Counterparty statements compared', ['USD, sign reversed to the Company side. Supporting evidence only (TR-07 6.4). Bank marks exclude credit, so they are compared with risk-free values.',
           'Cordillera\'s statement is dated June 29. Column H revalues its deals on an estimated June 29 curve: actual June 29 settlements for the first three contracts, with the one-day change fading at the same rate beyond them.'],
           [12, 7, 18, 17, 12, 15, 15, 17, 15, 15, 88], '2E75B6')
head(ws, 5, ['Deal', 'ISDA', 'Counterparty ref', 'Type', 'Statement date', 'Statement mark', 'Independent value, June 30', 'Independent value on statement date / basis', 'Mark less independent', 'Mark less Stratum', 'Note'], h=45)
for i, d in enumerate(D.itertuples()):
    r = 6 + i; cnb = d.cp == 'CNB'
    put(ws, r, 1, d.deal); put(ws, r, 2, d.cp); put(ws, r, 3, st[d.deal][0]); put(ws, r, 4, d.type.capitalize()); put(ws, r, 5, pd.Timestamp('2026-06-29') if cnb else Q2, DT)
    put(ws, r, 6, st[d.deal][1], USD, color=BLUE); put(ws, r, 7, f'=SUMIF({rng("B")},A{r},{rng("AA")})', USD)
    note = ''
    if cnb:
        put(ws, r, 8, float(v29[d.deal]), USD); note = 'June 29 mark. Oil rose about $1.60 and gas $0.07 on June 30.'
    elif d.deal == 'WM-26-0009':
        put(ws, r, 8, f'=G{r}-{EX["WM-26-0009"]["val"]}', USD); note = 'Ostrander\'s mark leaves out the extension. Compared with the swap to December 2026 only. The extension has no outside mark.'
    else:
        put(ws, r, 8, f'=G{r}', USD)
    if d.deal == 'WM-26-0012': note = 'Mark includes the extension. It supports one option on the whole strip at listed volatility.'
    put(ws, r, 9, f'=F{r}-H{r}', USD, bold=True)
    put(ws, r, 10, f'=F{r}-SUMIF({rng("B")},A{r},{rng("AE")})' + (f'+SUMIFS({rng("AE")},{rng("B")},A{r},{rng("E")},{EXT})' if d.deal == 'WM-26-0009' else ''), USD)
    put(ws, r, 11, note, size=9)
put(ws, 38, 1, 'Total', bold=True)
for c in (6, 7, 8, 9, 10): put(ws, 38, c, f'=SUM({CL(c)}6:{CL(c)}37)', USD, bold=True)
put(ws, 39, 1, 'Largest single gap'); put(ws, 39, 9, '=MAX(MAX(I6:I37),-MIN(I6:I37))', USD); put(ws, 39, 10, '=MAX(MAX(J6:J37),-MIN(J6:J37))', USD)
put(ws, 40, 1, 'Sum of absolute gaps'); put(ws, 40, 9, '=SUMPRODUCT(ABS(I6:I37))', USD); put(ws, 40, 10, '=SUMPRODUCT(ABS(J6:J37))', USD)
ws.freeze_panes = 'B6'

# ================================================================== Q1 2026
M1 = R1['M']; ln1s, ln1 = fm.lines(L1, 'fv_str', L1.cp.map(STRATUM_GROUP)), fm.lines(L1, 'fv', L1.cp)
ws = sheet('Q1 2026', 'March 31, 2026 revalued', ['The same model on the March 31 market data, compared with the amount booked (JE 2026-03-0418). USD, Company side.',
           'Leg detail is on Q1 legs. FV-215 for March 31 is not in the folder; its split is re-created and its credit total matches the booked $107,397.'], [44, 17, 17, 17, 18, 17, 17, 17], '2E75B6')
put(ws, 5, 1, '1. Result', bold=True, color=NAVY, size=12); head(ws, 6, ['', 'Booked', 'Supported', 'Difference', 'Over $2.0 million?'])
items = [('Risk-free value', float(L1.fv_s.sum()), float(L1.value.sum())), ('Credit adjustment', 107397., float(L1.cr.sum()))]
for i, (t, a, b) in enumerate(items):
    put(ws, 7 + i, 1, t); put(ws, 7 + i, 2, a, USD, color=BLUE if i else '000000'); put(ws, 7 + i, 3, b, USD); put(ws, 7 + i, 4, f'=C{7 + i}-B{7 + i}', USD)
put(ws, 9, 1, 'Fair value', bold=True)
for c in 'BCD': put(ws, 9, 'ABCD'.index(c) + 1, f'={c}7+{c}8', USD, bold=True)
put(ws, 9, 5, '=IF(ABS(D9)>=2000000,"Yes - material","No")', bold=True)
for i, k in enumerate(ln1):
    put(ws, 10 + i, 1, k); put(ws, 10 + i, 2, ln1s[k], USD); put(ws, 10 + i, 3, ln1[k], USD); put(ws, 10 + i, 4, f'=C{10 + i}-B{10 + i}', USD)
    put(ws, 10 + i, 5, f'=IF(ABS(D{10 + i})>=2000000,"Yes - material","No")')
put(ws, 14, 1, 'Difference as a share of gross value (limit 1.0%)'); put(ws, 14, 4, float((L1.value.sum() - L1.fv_s.sum()) / L1.fv_s.abs().sum()), '0.00%')
put(ws, 16, 1, '2. Supported value by agreement', bold=True, color=NAVY, size=12)
head(ws, 17, ['Agreement', 'Risk-free', 'Credit', 'Fair value', 'Current', 'Non-current', 'Booked current (re-created)', 'Booked non-current (re-created)'], h=30)
for i, c in enumerate(CP):
    g = L1[L1.cp == c]; r = 18 + i
    for j, v in enumerate((f'{ISDA[c][0]} {ISDA[c][1]}', g.value.sum(), g.cr.sum(), g.fv.sum(), g.fv[g.current].sum(), g.fv[~g.current].sum(), g.fv_str[g.current].sum(), g.fv_str[~g.current].sum())):
        put(ws, r, 1 + j, v if j == 0 else float(v), USD if j else None)
put(ws, 24, 1, 'Total', bold=True)
for c in range(2, 9): put(ws, 24, c, f'=SUM({CL(c)}18:{CL(c)}23)', USD, bold=True)
put(ws, 26, 1, '3. Second quarter: change in recorded fair value (not the earnings charge)', bold=True, color=NAVY, size=12)
para(ws, 27, 'Change in fair value from March 31 to June 30, before tax. To reach the earnings figure, include second-quarter settlements and deduct the premium paid on deal 0029, unless they were posted to the derivative accounts: the entry on FV by ISDA then already includes them. A charge is negative.', 1, 5, 42)
for i, (t, f, n) in enumerate((('March 31 left as booked, June 30 at supported value', "='FV by ISDA'!G14-B9", 'Second quarter absorbs the first-quarter error'),
                               ('March 31 corrected, June 30 at supported value', "='FV by ISDA'!G14-C9", 'Each quarter stands on its own'),
                               ('Difference', '=B28-B29', 'First-quarter correction that would fall in the second quarter'),
                               ('Include: April to June settlements (estimate)', "='Q2 settlements'!E18", 'Reduces the charge. Oil and gas deals only; see Q2 settlements'),
                               ('Deduct: premium paid June 11 on deal 0029', 'Not in folder', 'Adds to the charge. Amount from Treasury. The put is in the June 30 value at $%.2f million before credit' % (L[L.deal == 'WM-26-0029'].value.sum() / 1e6)))):
    put(ws, 28 + i, 1, t); put(ws, 28 + i, 2, f, USD, bold=True, al='right' if i == 4 else None); put(ws, 28 + i, 3, n, size=9)
put(ws, 34, 1, '4. Why the March 31 check passed', bold=True, color=NAVY, size=12)
for i, t in enumerate(('The Check sheet took forward, volatility, time and discount factor from the FV-210 extract (its own note says so). It re-ran Stratum\'s arithmetic on Stratum\'s inputs, so it could only agree. Largest leg difference: $26.',
                       'It valued the extensions as twelve calls because FV-210 lists them that way. It did not go back to the confirmations.',
                       'Checked against March 31 market data, the risk-free difference is 3.0% of gross value, three times the limit. Two deals (0009 and 0012) exceed $300,000.')):
    para(ws, 35 + i, t, 1, 8, 28)
put(ws, 39, 1, '5. Before 2026', bold=True, color=NAVY, size=12)
v25 = 'Causes 1 and 3 follow from standing rules that no release note shows as new, so they probably affected December 31, 2025 and earlier quarter-ends since go-live in August 2024. The folder has no curve for those dates, so no amount is given.'
v25b = ('Indications for December 31, 2025, on the nine open deals traded by then: the oil curve on January 2, 2026 fell about $0.27 a month near the front, against $0.75 on March 31, so cause 3 should be well below its March 31 size of $1.0 million. '
        'Cause 1 is $93,000 for each $0.10 between the January final settlement and the February contract. Deals closed since then are not in the folder.')
para(ws, 40, v25, 1, 8, 30); para(ws, 41, v25b, 1, 8, 44)

# ================================================================== Q2 settlements
ws = sheet('Q2 settlements', 'Second-quarter settlements, estimated', ['Not part of June 30 fair value (TR-07 2.1). USD, Company side, positive = receivable. For Calculation Periods April to June 2026 on the open deals.',
           'Estimate from NYMEX settlements in the folder. Agree to Treasury\'s settlement statements before recording. Blue = read from NYMEX history, March 31 quotes or confirmation.'],
           [42, 14, 14, 17, 15, 12, 12, 14, 12, 14, 44], '2E75B6')
head(ws, 5, ['Month', 'WTI average', 'Pricing days', 'Gas final settlement', 'CIG basis, March 31 quote', 'Payment Date', 'Paid by June 30?'], h=30)
for i, (p, g) in enumerate(ST.groupby('per')):
    r = 6 + i; w = g[g['index'] == 'WTI average'].iloc[0]
    for c, v, f in ((1, p, MON), (2, float(w.f), PX), (3, int(w.days), '0'), (4, float(g[g['index'] == 'NG last day'].f.iloc[0]), '0.000'), (5, float(g[g['index'] == 'CIG basis'].f.iloc[0]), PX), (6, w.pay, DT)):
        put(ws, r, c, v, f, color=BLUE, al='left' if c == 1 else None)
    put(ws, r, 7, f'=IF(F{r}<={ASOF},"Yes","No")', al='center')
head(ws, 11, ['Oil and gas deals, by agreement', 'April', 'May', 'June: unpaid at June 30', 'Quarter'], h=30)
S0 = 28; SZ = S0 + len(ST) - 1
for i, c in enumerate(CP):
    r = 12 + i; put(ws, r, 1, f'{c}  {ISDA[c][1]}')
    for j in range(3): put(ws, r, 2 + j, f'=SUMIFS($J${S0}:$J${SZ},$B${S0}:$B${SZ},"{c}",$E${S0}:$E${SZ},$A${6 + j},$C${S0}:$C${SZ},"<>CIG basis")', USD)
    put(ws, r, 5, f'=SUM(B{r}:D{r})', USD, bold=True)
put(ws, 18, 1, 'Total, oil and gas', bold=True)
for c in (2, 3, 4, 5):
    put(ws, 18, c, f'=SUM({CL(c)}12:{CL(c)}17)', USD, bold=True, bg=GRN if c == 4 else None); ws.cell(18, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
put(ws, 19, 1, 'Left out: basis swap 0135 (OGC), indication')
for j in range(3): put(ws, 19, 2 + j, f'=SUMIFS($J${S0}:$J${SZ},$E${S0}:$E${SZ},$A${6 + j},$C${S0}:$C${SZ},"CIG basis")', USD)
put(ws, 19, 5, '=SUM(B19:D19)', USD)
para(ws, 20, 'Basis swap 0135 settles on the published CIG index, which is not in the folder. The indication uses the March 31 broker quotes; each cent of basis is worth $36,400 for the quarter. All deals open at March 31 are still open, so no closed deal from that date is missing.', 1, 8, 30)
put(ws, 22, 1, 'June to receive: agreements that owe us'); put(ws, 22, 4, '=SUMIF(D12:D17,">0")', USD, bold=True)
put(ws, 23, 1, 'June to pay: agreements we owe'); put(ws, 23, 4, '=SUMIF(D12:D17,"<0")', USD, bold=True)
para(ws, 24, 'Record these two amounts separately, agreement by agreement (TR-07 5.1). They exclude basis swap 0135, which would reduce the amount payable to Ostrander.', 1, 8, 16)
put(ws, 26, 1, 'Legs', bold=True, color=NAVY, size=12)
head(ws, 27, ['Deal', 'ISDA', 'Index', 'Position', 'Period', 'Quantity', 'Fixed / strike', 'Floating price', 'Unit amount', 'Amount', 'Floating price from'])
for i, x in ST.sort_values(['per', 'deal'], kind='stable').reset_index(drop=True).iterrows():
    r = S0 + i; sg = '-' if x.pos.startswith('Short') else ''
    col = {'WTI average': 'B', 'NG last day': 'D', 'CIG basis': 'E'}[x['index']]
    for c, v, f in ((1, x.deal, None), (2, x.cp, None), (3, x['index'], None), (4, x.pos, None), (5, x.per, MON), (6, float(x.q), '#,##0'), (7, float(x.k), PX)):
        put(ws, r, c, v, f, color=BLUE, size=9)
    put(ws, r, 8, f'={col}{6 + x.per.month - 4}', PX, size=9)
    put(ws, r, 9, f'=G{r}-H{r}' if x.pos == 'Receive fixed' else f'={sg}MAX(H{r}-G{r},0)' if 'call' in x.pos else f'={sg}MAX(G{r}-H{r},0)', '0.0000;-0.0000;"-"', size=9)
    put(ws, r, 10, f'=F{r}*I{r}', USD, size=9, bold=True)
    put(ws, r, 11, {'WTI average': 'Average of First Nearby daily settlements', 'NG last day': 'Final settlement (flag FS)', 'CIG basis': 'March 31 broker quote, indication only'}[x['index']], size=9)
ws.freeze_panes = 'B6'

ws = sheet('Q1 legs', 'March 31, 2026: 465 legs revalued', ['Values from the model (not live). Booked columns from FV_Verification_2026Q1.xlsx. Method and columns as on Legs.', ''],
           [12, 7, 21, 9, 12, 9, 8, 6, 8, 8, 6, 8, 10, 9, 9, 10, 11, 10, 10, 13, 10, 10, 10, 13, 12, 12, 12, 12, 11], '7F7F7F')
head(ws, 5, ['Deal', 'ISDA', 'Position', 'Period', 'Quantity', 'Fixed / strike', 'Contract 1', 'Days 1', 'Price 1', 'Contract 2', 'Days 2', 'Price 2', 'Forward', 'Time (years)', 'Effective volatility', 'Total std deviation',
             'Payment Date', 'Discount factor', 'Unit value', 'Independent risk-free value', 'Booked forward', 'Booked eff. volatility', 'Booked DF', 'Booked risk-free value', 'Difference', '1 Expired gas contract', '3 Contract roll', '4 Extension', '5 Payment Date'], h=45)
n_ = lambda v: None if (isinstance(v, float) and v != v) or v == '' else v
for i, x in L1.iterrows():
    r = 6 + i; ev = x.sd / np.sqrt(x['T']) if x['T'] == x['T'] and x['T'] > 0 else (0. if x['T'] == 0 else None)
    vals = [x.deal, x.cp, x.pos, x.per, float(x.q), float(x.k), n_(x.c1), n_(x.n1), n_(x.p1), n_(x.c2), n_(x.n2), n_(x.p2), float(x.f), n_(x['T']), ev, n_(x.sd), x.pay, x.df, x.u, x.value,
            float(x.f_s), n_(x.vol_s), float(x.df_s), float(x.fv_s), f'=T{r}-X{r}', x.x_expired, x.x_roll, x.x_ext, x.x_pay]
    fs_ = {4: MON, 5: '#,##0', 6: PX, 9: '0.000', 12: '0.00', 13: PX, 14: '0.0000', 15: VOL, 16: '0.000000', 17: DT, 18: DFF, 19: PX, 21: PX, 22: VOL, 23: DFF}
    for c, v in enumerate(vals, 1):
        put(ws, r, c, v, fs_.get(c, USD if c >= 20 else None), size=9, color=BLUE if c in (21, 22, 23, 24) else '000000')
z = 5 + len(L1); put(ws, 4, 1, 'Total', bold=True)
for c in (20, 24, 25, 26, 27, 28, 29): put(ws, 4, c, f'=SUM({CL(c)}6:{CL(c)}{z})', USD, bold=True, size=9)
ws.freeze_panes = 'E6'; ws.auto_filter.ref = f'A5:AC{z}'

# ================================================================== Trade terms
DL = pd.read_excel(f'{INP}/StratumRM_FV210_20260630.xlsx', sheet_name='DL-100 Deals').set_index('Deal ID')
ws = sheet('Trade terms', 'Terms read from the signed confirmations, compared with the Stratum deal list', 'Volumes are per day. "Match" means counterparty, trade date, type, dates, volume, price, strikes and extension terms all agree with DL-100.',
           [12, 7, 15, 12, 17, 13, 11, 11, 40, 9, 9, 9, 9, 9, 11, 11, 9, 9, 11, 10], '7F7F7F')
head(ws, 5, ['Deal', 'ISDA', 'Counterparty ref', 'Trade date', 'Type', 'Index', 'Start', 'End', 'Volume per day', 'Unit', 'Fixed price', 'Sold put', 'Put', 'Call', 'Ext start', 'Ext end', 'Ext volume', 'Ext price', 'Notice date', 'DL-100'], h=30)
ok_terms = True
for i, d in enumerate(D.itertuples()):
    s = DL.loc[d.deal]; eq = lambda a, b: (a != a and b != b) or a == b
    volt = '; '.join(f'{v:,.0f}' + (f' ({a:%b-%y} to {b:%b-%y})' if len(d.vol) > 1 else '') for v, a, b in d.vol)
    idx = {'WTI average': 'WTI-NYM-1NB', 'WTI last day': 'WTI-NYM-LD', 'NG last day': 'HH-NYM-LD', 'CIG basis': 'CIG-IFERC-FOM', 'NWPL basis': 'NWPL-IFERC-FOM'}[d.index]
    ok = all((eq(d.trade_date, s['Trade date']), d.cp == s.Counterparty, d.type.lower() == s.Type.lower(), idx == s.Index, eq(d.start, s.Start), eq(d.end, s.End), volt == str(s['Volume per day']), d.unit == s.Unit,
              eq(d.fixed, s['Fixed price']), eq(d.sold_put, s['Sold put']), eq(d.put, s.Put), eq(d.call, s.Call), eq(d.ext_vol, s['Ext volume']), eq(d.ext_price, s['Ext price']),
              d.ext_start == s['Ext start'] or pd.isna(s['Ext start']), d.ext_end == s['Ext end'] or pd.isna(s['Ext end']), d.ext_expiry == s['Ext expiry'] or pd.isna(s['Ext expiry'])))
    ok_terms &= ok
    for c, (v, f) in enumerate(((d.deal, None), (d.cp, None), (d.cpty_ref, None), (d.trade_date, DT), (d.type.capitalize(), None), (d.index, None), (d.start, DT), (d.end, DT), (volt, None), (d.unit, None), (d.fixed, PX), (d.sold_put, '0.00'),
                                (d.put, '0.00'), (d.call, '0.00'), (d.ext_start, DT), (d.ext_end, DT), (d.ext_vol, '#,##0'), (d.ext_price, '0.00'), (d.ext_expiry, DT), ('Match' if ok else 'DIFFERENT', None)), 1):
        put(ws, 6 + i, c, None if v is pd.NaT or v != v else v, f, size=9, color=BLUE if c < 20 else '000000', wrap=c == 9)
    if len(volt) > 45: ws.row_dimensions[6 + i].height = 13 * -(-len(volt) // 40)
ws.freeze_panes = 'B6'; assert ok_terms

# ================================================================== Assumptions
base, bfv = L.value.sum(), L.fv.sum()
def reprice(mut):
    m = fm.Market(f'{INP}/MktData_20260630.xlsx', f'{INP}/NYMEX_Settlements_2026H1.csv', Q2); mut(m)
    l, _ = fm.value_legs(m, D, fm.make_legs(D, Q2), '9.4'); c, _ = fm.credit(m, l, 'value'); return l.value.sum() - base, (l.value + c).sum() - bfv
def reext(which=None, **kw):
    l = L.copy()
    for d in R2['ext']:
        if which and d != which: continue
        ix = l.index[(l.deal == d) & e2]; l.loc[ix, 'value'] = -l.loc[ix, 'q'] * l.loc[ix, 'df'] * fm.extension(M, dd.loc[d], **kw)['u']
    c, _ = fm.credit(M, l, 'value'); return l.value.sum() - base, (l.value + c).sum() - bfv
def vols(m, b=.01):
    for c in m.vol:
        for k in m.vol[c].columns:
            if str(k).endswith('%'): m.vol[c][k] = m.vol[c][k].astype(float) + b
def setx(m, a, c, v): m.__dict__[a][c]['Last trade date'] = v
def apo_rho(rho):
    o = L[(L['index'] == 'WTI average') & (L.pos != 'Receive fixed') & ~e2]; tmp = L.copy()
    for i, x in o.iterrows():
        f, sd = fm.average_moments(M, x.per, x.k, rho=rho)
        tmp.loc[i, 'value'] = x.q * x.df * (-1 if x.pos.startswith('Short') else 1) * fm.black(f, x.k, sd, 'c' if 'call' in x.pos else 'p')
    c, _ = fm.credit(M, tmp, 'value'); return tmp.value.sum() - base, (tmp.value + c).sum() - bfv
group_fx = (0., fm.credit(M, L, 'value', 'stratum')[0].sum() - L.cr.sum())
def basis1(m):
    for k in ('CIG Rockies', 'NWPL Rockies'): m.basis[k] = m.basis[k] + .01
def jul(m):
    for k in ('CIG Rockies', 'NWPL Rockies'): m.basis.loc[PERS[0], k] += .01
def own(m): m.spread[OWN] += 50
def cps(m):
    for k in m.spread:
        if k != OWN: m.spread[k] += 50
dec = reext(vol_mode='decay'); d9 = reext('WM-26-0009', vol_mode='decay'); d12 = reext('WM-26-0012', vol_mode='decay')
SENS = [
    ('Volatility for the extension options', 'Each contract\'s listed volatility is used unchanged up to the notice date, as TR-07 3.2 reads. Volatility usually rises as delivery nears, so a contract may move less than that before the notice date.',
     'Use only the part of listed variance that the volatility curve assigns to the time before notice', *dec, 'No. But this is the largest judgement: $%.0fk is Ostrander (no outside mark) and $%.0fk Union Prairie. Union Prairie\'s mark supports the assumption used.' % (d9[0] / 1e3, d12[0] / 1e3)),
    ('Correlation between oil contracts in an extension year', 'Contracts move together (correlation 1).', 'Correlation 0.95', *reext(rho=.95), 'No'),
    ('Level of extension volatility', 'Mid of listed settlements.', 'One volatility point higher', *reext(bump=.01), 'No'),
    ('Correlation between the two contracts in one monthly average', 'Correlation 1.', 'Correlation 0.95', *apo_rho(.95), 'No'),
    ('All listed volatilities', 'June 30 settlements.', 'One point higher, all contracts and strikes', *reprice(vols), 'No'),
    ('End date for gas options', 'Contract\'s last trading day, because that day\'s price settles the trade. The listed option expires one business day earlier.', 'Use option expiry',
     *reprice(lambda m: setx(m, 'fut', 'NG', m.vol['NG']['Option expiry'])), 'No. Too small to matter'),
    ('July Rockies index', 'June 30 broker basis for July is used. The index is published around July 1, after the balance sheet date.', 'Index one cent higher than broker quote (July legs only)',
     *reprice(jul), 'No'),
    ('Broker basis quotes', 'Mid of two quotes, not exchange prices.', 'One cent higher in every month', *reprice(basis1), 'No'),
    ('Company credit spread', '310 bp from Treasury, already adjusted for recovery, flat to three years.', '50 bp wider', *reprice(own), 'No'),
    ('Counterparty credit spreads', 'Treasury\'s file. The Hollis & Rhine LLC spread is its guarantor\'s.', '50 bp wider, all six', *reprice(cps), 'No'),
    ('Hollis & Rhine set-off', 'None between the two entities, per Legal\'s register (checked February 2026).', 'A cross-affiliate netting agreement exists', *group_fx,
     'No on the total. Non-current assets and liabilities would each fall about $2.6 million'),
]
ws = sheet('Assumptions', 'Assumptions, and what the answer moves if each is wrong', 'USD change in the supported June 30 value. Positive = smaller net liability.', [6, 34, 56, 42, 16, 16, 52], '2E75B6')
head(ws, 4, ['#', 'Assumption', 'What was done and why', 'If wrong', 'Risk-free value', 'Fair value', 'Does it change the decision not to book Stratum?'], h=30)
for i, (a, b, c, v, w, n) in enumerate(SENS):
    r = 5 + i; put(ws, r, 1, i + 1, wrap=True); put(ws, r, 2, a, wrap=True, bold=True, size=9); put(ws, r, 3, b, wrap=True, size=9); put(ws, r, 4, c, wrap=True, size=9)
    put(ws, r, 5, float(v), USD, wrap=True); put(ws, r, 6, None if w is None else float(w), USD, wrap=True); put(ws, r, 7, n, wrap=True, size=9)
    ws.row_dimensions[r].height = max(28, 12.5 * -(-len(b) // 58) + 5, 12.5 * -(-len(n) // 54) + 5)
r = 5 + len(SENS) + 1
def q1ext(**kw):
    l = L1.copy(); dq = R1['deals'].set_index('deal')
    for d in R1['ext']:
        ix = l.index[(l.deal == d) & e1]; l.loc[ix, 'value'] = -l.loc[ix, 'q'] * l.loc[ix, 'df'] * fm.extension(M1, dq.loc[d], **kw)['u']
    return (l.value + fm.credit(M1, l, 'value')[0]).sum() - 21021037
for t in ('March 31: the understatement of $4.28 million becomes $%.2f million under assumption 1, $%.2f million under 2 and $%.2f million under 3. It stays above $2.0 million in each case.'
          % (q1ext(vol_mode='decay') / 1e6, q1ext(rho=.95) / 1e6, q1ext(bump=.01) / 1e6),
          'March 31 balance sheet lines: the booked split is re-created, because the March 31 FV-215 is not in the folder. If the ledger split differs, the entry on FV by ISDA moves between lines by that difference. The net does not change.',
          'No bid-offer adjustment is made: TR-07 calls for settlement prices and the mid of broker quotes.',
          'The counterparty is assumed to extend whenever the extension is worth exercising on the notice date. Nothing in the folder says whether either intends to.',
          'Extension value is spread over the twelve months by discounted volume (TR-07 5.3). For deal 0009 that puts January to June 2027 in current and July to December 2027 in non-current.',
          'Price rounding to four decimals in the confirmations is ignored in forward values. Effect under $1,000.'):
    para(ws, r, t, 2, 7, 16 if len(t) < 190 else 29); r += 1

# ================================================================== Leg check
ws = sheet('Leg check', 'Recompute one leg step by step', ['Type any Leg ID in the yellow cell. Swaps, oil average options and gas options: prices and volatilities are read again from Market and Vols, then the value is rebuilt and compared with Legs.',
           'Extension legs: forward, time and standard deviation are copied from the Extension sheet, where they are built step by step. Here only unit value, discounting and quantity are recomputed.'], [36, 15, 3, 9, 12, 10, 10, 10, 10, 16, 14, 14], 'FFC000')
put(ws, 4, 1, 'Leg ID', bold=True); put(ws, 4, 2, '0015-0340', bold=True, bg=YEL, box=True, al='center')
dv = DataValidation(type='list', formula1=f'=Legs!$A${G0}:$A${LZ}', allow_blank=False); ws.add_data_validation(dv); dv.add('B4')
put(ws, 5, 1, 'Row on Legs'); put(ws, 5, 2, f'=MATCH(B4,{rng("A")},0)')
def get(c): return f'=INDEX({rng(c)},$B$5)'
row = 6
NAMEC = [('Deal', 'B', None), ('ISDA', 'C', None), ('Index', 'D', None), ('Position', 'E', None), ('Period', 'F', MON), ('Quantity', 'G', '#,##0'), ('Fixed price / strike', 'H', PX)]
for t, c, f in NAMEC: put(ws, row, 1, t); put(ws, row, 2, get(c), f, al='right'); row += 1
put(ws, 13, 1, 'Row on Periods'); put(ws, 13, 2, '=MATCH(B10,Periods!$A$6:$A$35,0)')
put(ws, 14, 1, 'Kind'); put(ws, 14, 2, '=IF(B9="Short call (extension)","Extension",IF(B9="Receive fixed","Swap",IF(B8="WTI average","Average option","Last-day option")))', al='right')
put(ws, 16, 1, 'Step 1. Forward', bold=True, color=NAVY)
NGM, WTM = f'MATCH(B10,Market!$F$6:$F${LASTF},0)', f'MATCH(B10,Market!$A$6:$A${LASTF},0)'
put(ws, 17, 1, 'Forward'); put(ws, 17, 2, '=IF(B14="Extension",' + get('O')[1:] + ',IF(B8="WTI average",SUM(F6:F28)/COUNT(F6:F28),IF(B8="NG last day",IFERROR(INDEX(Market!$I$6:$I$' + str(LASTF) + ',' + NGM + '),Market!$Y$6),'
    'IF(B8="WTI last day",INDEX(' + A + ',' + WTM + '),INDEX(Market!$L$6:$M$35,MATCH(B10,Market!$K$6:$K$35,0),IF(B8="CIG basis",1,2))))))', '0.0000')
put(ws, 19, 1, 'Step 2. Total standard deviation', bold=True, color=NAVY)
put(ws, 20, 1, 'Second moment / forward squared (oil)'); put(ws, 20, 2, '=IF(B14="Average option",SUM(J6:J28)/COUNT(F6:F28)^2/B17^2,"n/a")', '0.000000', al='right')
put(ws, 21, 1, 'Listed volatility (gas)'); put(ws, 21, 2, '=IF(B14="Last-day option",IFERROR(' + volf('NG', '(B12/B17)', NGM)[1:] + ',0),"n/a")', VOL, al='right')
put(ws, 22, 1, 'Time (years)'); put(ws, 22, 2, f'=IF(B14="Swap","n/a",IF(B14="Average option",(MAX(E6:E28)-{ASOF})/365,IF(B14="Last-day option",IFERROR((INDEX(Market!$H$6:$H${LASTF},{NGM})-{ASOF})/365,0),' + get('T')[1:] + ')))', '0.0000', al='right')
put(ws, 23, 1, 'Standard deviation'); put(ws, 23, 2, '=IF(B14="Average option",SQRT(LN(B20)),IF(B14="Last-day option",B21*SQRT(B22),IF(B14="Swap","n/a",' + get('U')[1:] + ')))', '0.000000', al='right')
put(ws, 24, 1, 'Effective volatility'); put(ws, 24, 2, '=IF(B14="Swap","n/a",IF(B22=0,0,B23/SQRT(B22)))', VOL, al='right')
put(ws, 26, 1, 'Step 3. Unit value', bold=True, color=NAVY)
put(ws, 27, 1, 'd1'); put(ws, 27, 2, '=IF(B14="Swap","n/a",IF(B23=0,"n/a",LN(B17/B12)/B23+B23/2))', '0.0000', al='right')
put(ws, 28, 1, 'd2'); put(ws, 28, 2, '=IF(ISNUMBER(B27),B27-B23,"n/a")', '0.0000', al='right')
put(ws, 29, 1, 'Unit value'); put(ws, 29, 2, '=IF(B14="Swap",B12-B17,IF(LEFT(B9,5)="Short",-1,1)*IF(ISNUMBER(B27),IF(ISNUMBER(SEARCH("call",B9)),B17*NORMSDIST(B27)-B12*NORMSDIST(B28),B12*NORMSDIST(-B28)-B17*NORMSDIST(-B27)),IF(ISNUMBER(SEARCH("call",B9)),MAX(B17-B12,0),MAX(B12-B17,0))))', '0.0000', bold=True)
put(ws, 31, 1, 'Step 4. Discount', bold=True, color=NAVY)
put(ws, 32, 1, 'Payment Date'); put(ws, 32, 2, '=WORKDAY(EOMONTH(B10,0),5,' + HOL + ')', DT)
put(ws, 33, 1, 'Zero rate'); put(ws, 33, 2, zerof(f'(B32-{ASOF})'), '0.000%'); put(ws, 34, 1, 'Discount factor'); put(ws, 34, 2, f'=EXP(-B33*(B32-{ASOF})/365)', DFF)
put(ws, 36, 1, 'Step 5. Value', bold=True, color=NAVY)
put(ws, 37, 1, 'Quantity x unit value x discount factor', bold=True); put(ws, 37, 2, '=B11*B29*B34', USD2, bold=True, bg=GRN)
put(ws, 38, 1, 'Legs sheet'); put(ws, 38, 2, get('AA'), USD2); put(ws, 39, 1, 'Difference'); put(ws, 39, 2, '=B37-B38', '0.00')
put(ws, 40, 1, 'StratumRM FV-210'); put(ws, 40, 2, get('AE'), USD2); put(ws, 41, 1, 'Cause of Stratum difference'); put(ws, 41, 2, get('AM'))
head(ws, 5, ['Pricing day', 'Date', 'Price', 'Volatility', 'Years', 'Contract', 'Pair sum'], 4); put(ws, 5, 12, 'Row on Market', size=8, color='808080')
for j in range(23):
    r = 6 + j; fx = f'INDEX(Fixings!$E$6:$AA$35,$B$13,D{r})'
    on = f'AND($B$8="WTI average",$B$14<>"Extension",{fx}>0)'
    put(ws, r, 4, j + 1, size=9); put(ws, r, 5, f'=IF({on},{fx},"")', DT, size=9)
    put(ws, r, 6, f'=IF({on},INDEX({A},L{r}),"")', '0.00', size=9)
    put(ws, r, 7, f'=IF(AND(E{r}<>"",$B$14="Average option"),{volf("WTI", f"($B$12/F{r})", f"L{r}")[1:]},0)', '0.00%;;', size=9)
    put(ws, r, 8, f'=IF(E{r}="",0,(E{r}-{ASOF})/365)', '0.0000;;', size=9)
    put(ws, r, 9, f'=IF({on},INDEX({Dt},L{r}),"")', size=9)
    # First Nearby: first contract whose last trading day is on or after the Pricing Date
    put(ws, r, 12, f'=IF({on},IFERROR(MATCH(E{r}-1,{LT},1),0)+1,"")', size=9, color='808080')
    # value of this date against itself plus twice against every later date (the earlier date sets the variance)
    put(ws, r, 10, f'=IF(AND(E{r}<>"",$B$14="Average option"),F{r}^2*EXP(G{r}^2*H{r})+2*F{r}*SUMPRODUCT((D{r + 1}:D$29<=COUNT($F$6:$F$28))*EXP(G{r}*G{r + 1}:G$29*H{r})*K{r + 1}:K$29),0)', '#,##0.00;;', size=9)
    put(ws, r, 11, f'=N(F{r})', '0.00;;', size=9, color='808080')
put(ws, 5, 11, 'Price (number)', size=8, color='808080'); put(ws, 29, 4, 99, ';;;'); put(ws, 29, 7, 0, ';;;'); put(ws, 29, 11, 0, ';;;')

# ================================================================== Checks
rng_ = np.random.default_rng(20260630)
def mc(x, n=1_000_000):
    fx = M.fixings(x.per); t = np.array([M.t(d) for d, _ in fx]); F_ = np.array([M.fut['WTI'].Settle[m] for _, m in fx]); s = np.array([M.sigma('WTI', m, x.k) for _, m in fx]); a = []
    for _ in range(10):
        g = rng_.standard_normal((n // 20, len(t))); g = np.vstack([g, -g]); W = np.cumsum(g * np.sqrt(np.diff(np.r_[0, t])), axis=1)
        av_ = (F_ * np.exp(s * W - .5 * s * s * t)).mean(1); a.append((np.maximum(av_ - x.k, 0) if 'call' in x.pos else np.maximum(x.k - av_, 0)).mean())
    return float(np.mean(a))
ws = sheet('Checks', 'Controls on this workbook', 'Live where a formula is shown.', [6, 78, 20, 20, 16, 12], '2E75B6')
head(ws, 4, ['#', 'Check', 'Value', 'Expected', 'Difference', 'Result'])
CH = [('Deals valued = signed confirmations', "=COUNTA(Deals!A6:A37)", 32, 0), ('Legs valued = FV-210 legs', f'=COUNTA({rng("A")})', 507, 0),
      ('Legs whose quantity, strike and counterparty match FV-210', int(((L.q == L.q_s) & (L.k == L.k_s) & (L.cp == L.cp_s)).sum()), 507, 0),
      ('Deals whose terms match DL-100', "=COUNTIF('Trade terms'!T6:T37,\"Match\")", 32, 0),
      ('FV-210 risk-free value: sum of legs against report total', '=Legs!AE4', -11345538, 2), ('StratumRM re-created: largest error on any of 507 legs, USD', '=Steps!K4', 0, 1),
      ('StratumRM credit adjustment re-created against FV-215', '=Legs!AR4', 255797, 2), ('March 31 StratumRM re-created: largest error on any of 465 legs, USD', float((L1.v_str - L1.fv_s).abs().max()), 0, 1),
      ('March 31 credit adjustment re-created against amount booked', float(L1.cr_str.sum()), 107397, 2),
      ('Workbook risk-free value against Python model', '=Legs!AA4', float(L.value.sum()), .01), ('Workbook fair value against Python model', '=Legs!AP4', float(L.fv.sum()), .01),
      ('Causes add to the risk-free difference', f'=Causes!C{CT}', '=Legs!AF4', .01), ('Causes add to the fair value difference', f'=Causes!E{CT}', '=Legs!AT4', .01),
      ('Credit by leg = credit by agreement and Calculation Period (TR-07 4.3)', '=Legs!AO4', '=Credit!P36', .01), ('Current + non-current = total fair value', "='FV by ISDA'!H14+'FV by ISDA'!I14", '=Legs!AP4', .01),
      ('Balance sheet lines add to total fair value', "='FV by ISDA'!D23", '=Legs!AP4', .01), ('Entry A = entries B + C (FV by ISDA, section 3)', "='FV by ISDA'!F43", "='FV by ISDA'!G43+'FV by ISDA'!H43", .01),
      ('March 31 lines re-created against amount booked (rounding only)', "=SUM('Q1 2026'!B10:B13)", 21021037, 15),
      ('Second-quarter settlements: sheet against Python model', "='Q2 settlements'!E18+'Q2 settlements'!E19", float(ST.amount.sum()), .01),
      ('Extension legs add to the Extension sheet', f'=SUMIFS({rng("AA")},{rng("E")},{EXT})', f'={EX["WM-26-0009"]["val"]}+{EX["WM-26-0012"]["val"]}', .01)]
for lid in ('0007-0190', '0015-0340', '0017-0386', '0029-0507'):
    if lid in set(L.leg):
        x = L[L.leg == lid].iloc[0]; i = int(L.index[L.leg == lid][0]); CH.append((f'Unit value of leg {lid} against a 1,000,000-path simulation', mc(x), f'=ABS(Legs!Z{LR[i]})', .02))
for d, x in R2['ext'].items():
    z = np.linspace(-9, 9, 20001); w = np.exp(-z * z / 2) / np.sqrt(2 * np.pi) * (z[1] - z[0])
    b = (x['w'][:, None] * x['F'][:, None] * np.exp(np.outer(x['s'], z) * x['T'] ** .5 - .5 * x['s'][:, None] ** 2 * x['T'])).sum(0)
    CH.append((f'Extension unit value, deal {d}, against numerical integration', float((np.maximum(b - dd.loc[d].ext_price, 0) * w).sum()), f'=-{EX[d]["u"]}', .001))
for i, (t, a, b, tol) in enumerate(CH):
    r = 5 + i; f = '#,##0.0000' if 'nit value' in t else '#,##0.00' if 'error' in t else '#,##0;(#,##0)'
    put(ws, r, 1, i + 1); put(ws, r, 2, t); put(ws, r, 3, a, f); put(ws, r, 4, b, f); put(ws, r, 5, f'=C{r}-D{r}', '#,##0.0000;(#,##0.0000);0'); put(ws, r, 6, f'=IF(ABS(E{r})<={tol},"OK","CHECK")', bold=True)
put(ws, 5 + len(CH) + 1, 2, 'All checks'); put(ws, 5 + len(CH) + 1, 6, f'=IF(COUNTIF(F5:F{4 + len(CH)},"OK")={len(CH)},"ALL OK","CHECK")', bold=True)
CHK = f'Checks!F{5 + len(CH) + 1}'

# ================================================================== Summary
ws = sheet('Summary', 'Q2 2026 derivative fair value: independent verification', 'Wray Mesa Resources, Inc.   Balance sheet date June 30, 2026   StratumRM run SRM-0630-004417   TR-07 section 6   USD, Company side, assets positive',
           [46, 18, 18, 18, 20, 3, 34, 16], 'C00000')
para(ws, 4, 'Do not book the StratumRM number. Book a net liability of $10,954,095 from this workbook by manual entry.', 1, 5, 24, bold=True, bg=AMB)
para(ws, 5, 'The totals are only $135,646 apart, but only because large errors in Stratum cancel. Non-current assets and non-current liabilities are each understated by more than $5 million, and eight deals fail the $300,000 limit.', 1, 5, 42)
put(ws, 7, 1, 'Fair value', bold=True, color=NAVY, size=12); head(ws, 8, ['', 'Supported', 'StratumRM', 'Difference', 'Over $2.0 million?'])
for i, (t, a, b) in enumerate((('Risk-free value', "='FV by ISDA'!D14", '=-11345538'), ('Credit adjustment', "='FV by ISDA'!F14", '=255797'), ('Net fair value', '=B9+B10', '=C9+C10'),
                               ('Non-current derivative assets', "='FV by ISDA'!D20", "='FV by ISDA'!F20"), ('Current derivative liabilities', "='FV by ISDA'!D21", "='FV by ISDA'!F21"),
                               ('Non-current derivative liabilities', "='FV by ISDA'!D22", "='FV by ISDA'!F22"))):
    r = 9 + i; put(ws, r, 1, t, bold=i == 2); put(ws, r, 2, a, USD, bold=i >= 2, bg=GRN if i >= 2 else None); put(ws, r, 3, b, USD); put(ws, r, 4, f'=B{r}-C{r}', USD, bold=True)
    if i >= 2: put(ws, r, 5, f'=IF(ABS(D{r})>=2000000,"Yes - material","No")', al='center')
put(ws, 16, 1, 'TR-07 tests', bold=True, color=NAVY, size=12); head(ws, 17, ['Test', 'Result', 'Limit', 'Outcome'])
for i, (t, a, b, o) in enumerate((('6.2 Net risk-free difference / gross value', f'=ABS(Legs!AF4)/SUMPRODUCT(ABS({rng("AE")}))', 0.01, '=IF(B18<=C18,"Pass","Fail")'),
                                  ('6.3 Deals with a difference over $300,000', '=COUNTIF(Deals!K6:K37,"Yes")', 0, '=IF(B19<=C19,"Pass","Fail - explained on Deals")'),
                                  ('7.2 Largest balance sheet line difference', "=MAX(ABS('FV by ISDA'!G19),ABS('FV by ISDA'!G20),ABS('FV by ISDA'!G21),ABS('FV by ISDA'!G22))", 2000000, '=IF(B20<C20,"Pass","Fail - material")'))):
    r = 18 + i; f = '0.00%' if i == 0 else USD if i == 2 else '0'; put(ws, r, 1, t); put(ws, r, 2, a, f, bold=True); put(ws, r, 3, b, f); put(ws, r, 4, o, bold=True, al='left'); ws.cell(r, 4).alignment = Alignment(indent=1, horizontal='left')
put(ws, 21, 1, 'Leg differences added without offsetting'); put(ws, 21, 2, f'=SUMPRODUCT(ABS({rng("AF")}))', USD, bold=True); put(ws, 21, 4, 'The 6.2 test passes only because these offset', size=9)
put(ws, 23, 1, 'From StratumRM to the supported value', bold=True, color=NAVY, size=12); head(ws, 24, ['Cause', 'June 30 fair value', 'March 31 fair value', 'Quarters', ''])
put(ws, 25, 1, 'StratumRM as reported / booked', bold=True); put(ws, 25, 2, '=C11', USD, bold=True); put(ws, 25, 3, "='Q1 2026'!B9", USD, bold=True)
qs = ['Q1, Q2, probably earlier', 'Q2 only', 'Q2 only', 'Q1, Q2, probably earlier', 'Q1, Q2', 'Every quarter; immaterial', 'Q1, Q2', '']
for i in range(8):
    r = 26 + i; put(ws, r, 1, f'=Causes!A{6 + i}&"  "&Causes!B{6 + i}'); put(ws, r, 2, f'=Causes!E{6 + i}', USD); put(ws, r, 3, f'=Causes!G{6 + i}', USD); put(ws, r, 4, qs[i], size=9)
put(ws, 34, 1, 'Supported value', bold=True)
for c, f_ in ((2, '=B11'), (3, "='Q1 2026'!C9")):
    put(ws, 33, c, f'={CL(c)}34-SUM({CL(c)}25:{CL(c)}32)', USD); put(ws, 34, c, f_, USD, bold=True); ws.cell(34, c).border = Border(top=Side(style='thin'), bottom=Side(style='double'))
para(ws, 35, 'Amounts follow the order of correction. Read 2b and 4 together: net, Stratum understates the June 30 extension liability by about $4.0 million before credit. See Causes.', 1, 5, 29)
para(ws, 36, 'March 31 was booked $4.28 million too low in net value, and non-current derivative assets $2.74 million too low (booked split re-created). Both are above the $2.0 million materiality amount. See Q1 2026.', 1, 5, 29, bold=True)
put(ws, 38, 1, 'Workbook controls'); put(ws, 38, 2, '=' + CHK, bold=True)
put(ws, 39, 1, 'Prepared by'); put(ws, 39, 2, 'Kwame Woods, July 9, 2026'); put(ws, 40, 1, 'Reviewed by')
put(ws, 7, 7, 'Where to look', bold=True, color=NAVY, size=12)
for i, (a, b) in enumerate((('FV by ISDA', 'Amounts to book, lines, entries'), ('Causes', 'Each error, dollars, quarters, repair'), ('Deals', '32 deals, limit test'), ('Legs', '507 legs beside Stratum, live formulas'),
                            ('Leg check', 'Type a Leg ID to recompute it'), ('Statements', 'Counterparty marks'), ('Q1 2026', 'March 31 revalued'), ('Q2 settlements', 'April to June, estimated'), ('Assumptions', 'Sensitivities'), ('Checks', 'Controls'),
                            ('Trade terms / Periods / Fixings', 'Confirmations, dates, forwards'), ('Extension / Steps / Credit', 'Calculations behind Legs'), ('Q1 legs / Market / Vols', 'March 31 legs; June 30 inputs'))):
    put(ws, 8 + i, 7, a, bold=True, size=9); put(ws, 8 + i, 8, b, size=9)

order = ['Summary', 'FV by ISDA', 'Causes', 'Deals', 'Legs', 'Leg check', 'Statements', 'Q1 2026', 'Q2 settlements', 'Assumptions', 'Checks', 'Trade terms', 'Periods', 'Fixings', 'Extension', 'Steps', 'Credit', 'Q1 legs', 'Market', 'Vols']
wb._sheets = [wb[n] for n in order]; wb.active = 0
for w_ in wb: w_.sheet_view.tabSelected = w_.title == 'Summary'
wb.properties.creator = 'Wray Mesa Resources, Market Risk'; wb.properties.title = 'Q2 2026 derivative fair value verification'
wb.save(OUT)
print('saved', OUT)
