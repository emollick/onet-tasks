"""Draw the 2026 Seasonal Staffing and Worker Housing Survey sample (sampling plan v1.2).

Run:  python draw_sample.py [input_folder] [output_folder]     (defaults: ../inputs and .)
Needs pandas, numpy, openpyxl. The same inputs and SEED reproduce the same sample.
Writes the sample workbook and the Northside drop 1 mail file.
"""
import csv, math, re, sys
from pathlib import Path
import numpy as np, pandas as pd, openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

SEED = 20261117
KITS = 1900
Z, MARGIN, TAKE_ALL_OVER, RESERVE = 1.96, 0.10, 0.80, 0.15
INP = Path(sys.argv[1] if len(sys.argv) > 1 else '../inputs')
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else '.')
KEEP = '721110 721120 721191 721199 721211 721214 722410 722511 722513 722514 722515'.split()
SIZES = ['1 to 4', '5 to 19', '20 to 49', '50 or more']
STRATA = [(s, z) for s in ('Lodging', 'Food and drink') for z in SIZES]
up = lambda x: math.ceil(round(x, 9))      # guards against floating-point noise

# ---------- 1. Frame (plan section 2) ----------
d = pd.read_excel(INP / 'Meridian_list_MT_721-722_order26-118473.xlsx', dtype=str)
d['EMPL'] = pd.to_numeric(d.EMPL_HERE).fillna(0).astype(int)
d['SECTOR'] = np.where(d.NAICS.str[:3] == '721', 'Lodging', 'Food and drink')
d['SIZE'] = pd.cut(d.EMPL, [-1, 4, 19, 49, 10**9], labels=SIZES).astype(str)
steps = []
def count(label, f):
    steps.append([label, len(f)] + [int(((f.SECTOR == s) & (f.SIZE == z)).sum()) for s, z in STRATA])
count('Records delivered by Meridian', d)
f = d[d.NAICS.isin(KEEP)]
count('After step 1: in-scope NAICS codes only', f)
f = f.assign(V=pd.to_datetime(f.LAST_VERIFIED)).sort_values(['V', 'LIST_ID'], ascending=[False, True])
dns = pd.read_excel(INP / 'do_not_sample.xlsx', dtype=str)
dns_phones = set(d.PHONE[d.LIST_ID.isin(dns.LIST_ID)])  # also catches a listed place under another record number
f = f.drop_duplicates('PHONE')
count('After step 2: one record per phone number', f)
out = f.LIST_ID.isin(dns.LIST_ID) | f.PHONE.isin(dns_phones)
removed = f[out]
reasons = removed.merge(dns, on='LIST_ID').Reason.value_counts()
f = f[~out]
count('After step 3: do-not-sample list removed (population)', f)

key = lambda s: s.str.upper().str.replace('&', 'AND').str.strip()
reg = pd.read_csv(INP / 'county_regions.csv')
f = f.assign(K=key(f.COUNTY)).merge(reg.assign(K=key(reg.county)), on='K', how='left', validate='m:1')
assert f.region.notna().all()

# ---------- 2. Allocation (section 4) ----------
y = pd.read_excel(INP / '2024_outcomes_by_stratum.xlsx', header=3)
y = {(r.Sector, r['Employees at location']): (r['Usable completes'], r['Mailed']) for _, r in y.iterrows()}
def moe(parts):
    """95% margin for a 50% proportion; parts = [(N, completes)], stratum-weighted, with fpc."""
    T = sum(N for N, _ in parts)
    return Z * math.sqrt(sum((N / T) ** 2 * .25 / n * (N - n) / (N - 1) for N, n in parts))
n0 = Z**2 * .25 / MARGIN**2
des = []
for s, z in STRATA:
    N = int(((f.SECTOR == s) & (f.SIZE == z)).sum()); c, m = y[s, z]
    need = up(n0 / (1 + (n0 - 1) / N)); calc = up(need * m / c)
    census = z == '50 or more' or calc > TAKE_ALL_OVER * N
    n = N if census else calc
    r = 0 if census else up(RESERVE * n)
    exp = n * c / m
    des.append(dict(s=s, z=z, N=N, need=need, yld=c / m, calc=calc, census=census, n=n, r=r, exp=exp, moe=moe([(N, exp)])))
main_n, res_n = sum(x['n'] for x in des), sum(x['r'] for x in des)
assert main_n + res_n + 1 <= KITS

# ---------- 3. Selection (section 5) ----------
# Main + reserve is one systematic draw; the reserve is then a systematic, random-start
# subset of that draw. So main alone, and main + reserve, are each equal-probability.
rng = np.random.default_rng(SEED)
def systematic(N, n):
    return np.floor((np.arange(n) + rng.random()) * N / n).astype(int)
picks = []
for x in des:
    g = f[(f.SECTOR == x['s']) & (f.SIZE == x['z'])].sort_values(['region', 'county', 'EMPL', 'LIST_ID'])
    if x['census']:
        g = g.assign(STATUS='Main', P=1.0, PR=1.0)
    else:
        t = x['n'] + x['r']
        g = g.iloc[systematic(x['N'], t)]
        st = np.array(['Main'] * t, dtype=object); st[systematic(t, x['r'])] = 'Reserve'
        g = g.assign(STATUS=st, P=x['n'] / x['N'], PR=t / x['N'])
    assert g.LIST_ID.is_unique and (g.STATUS == 'Main').sum() == x['n']
    picks.append(g)
p = pd.concat(picks, ignore_index=True)
p['SID'] = [str(100001 + i) for i in rng.permutation(len(p))]   # random order across all strata

# ---------- 4. Mail fields (section 8, Northside requirements) ----------
def label(name):
    if len(name) <= 40: return name
    for a, b in [(r'^The Historic (.+) Hotel and Event Center of (.+)$', r'The Historic \1 Hotel'),
                 (r' Mountain Resort Hotel and Conference Center$', ' Mountain Resort Hotel'),
                 (r' Hot Springs Resort and Convention Center$', ' Hot Springs Resort'),
                 (r' Lodge & Conference Center at (.+)$', r' Lodge - \1'),
                 (r' Steakhouse, Casino & Banquet Rooms$', ' Steakhouse & Casino'),
                 (r' Truck Plaza Restaurant and Card Room$', ' Truck Plaza Restaurant'),
                 (r' Extended Stay Hotel & Suites$', ' Extended Stay'),
                 (r', Suites & Indoor Water Park$', ' & Suites'),
                 (r' Family Restaurant, Lounge and Catering Hall$', ' Family Restaurant'),
                 (r' Old Country Italian Ristorante & Wine Bar$', ' Italian Ristorante & Wine Bar'),
                 (r' Grill at the (.+) Golf & Country Club$', r' Grill - \1 Golf Club'),
                 (r' Brewing Company Restaurant and Beer Garden$', ' Brewing Company Restaurant'),
                 (r' Mexican Restaurant - ', ' Mexican - '),
                 (r' Inn & Suites - ', ' Inn - ')]:
        new = re.sub(a, b, name)
        if new != name: break
    assert new != name and len(new) <= 40, name
    return new
p['LABEL'] = p.COMPANY_NAME.map(label)
mt = p.MAIL_STATE.eq('MT')
for a, b in [('ADDRESS', 'ADDRESS'), ('CITY', 'CITY'), ('STATE', 'STATE'), ('ZIP', 'ZIP')]:
    p['M_' + a] = np.where(mt, p['MAIL_' + b], p['LOC_' + b])
p['VER'] = np.where(p.SECTOR == 'Lodging', 'L', 'F')
p = p.sort_values('SID')
main = p[p.STATUS == 'Main']
hdr = ['SURVEY_ID', 'ATTN', 'COMPANY', 'ADDRESS', 'CITY', 'STATE', 'ZIP', 'VERSION']
rows = [[r.SID, 'Owner or General Manager', r.LABEL, r.M_ADDRESS, r.M_CITY, r.M_STATE, r.M_ZIP, r.VER] for r in main.itertuples()]
rows.append(['990001', 'Noah Walsh', 'Lolo Peak Research Group', '218 W Alder St Ste 3', 'Missoula', 'MT', '59802', 'F'])
for r in rows:
    assert all(v and len(v) <= m for v, m in zip(r, [6, 35, 40, 40, 28, 2, 5, 1])) and re.fullmatch(r'\d{5}', r[6]) and r[5] == 'MT'
with open(OUT / '26-2291_drop1.csv', 'w', newline='', encoding='utf-8') as fh:
    csv.writer(fh).writerows([hdr] + rows)

# ---------- 5. Workbook ----------
wb = openpyxl.Workbook()
HF, TH = PatternFill('solid', fgColor='1F4E5F'), Side(style='thin', color='BBBBBB')
def header(ws, r, vals):
    for j, v in enumerate(vals, 1):
        c = ws.cell(r, j, v); c.font = Font(bold=True, color='FFFFFF'); c.fill = HF
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if j < 3 else 'center')
def widths(ws, w):
    for j, v in enumerate(w, 1): ws.column_dimensions[get_column_letter(j)].width = v
def setup(ws, title):
    ws['A1'] = title; ws['A1'].font = Font(bold=True, size=14)
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.sheet_view.showGridLines = False
def notes(ws, r, items, ncol):
    for t in items:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=ncol)
        ws.cell(r, 1, t).alignment = Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 15.5 * math.ceil(len(t) / 135); r += 1

ws = wb.active; ws.title = 'Design table'
setup(ws, '2026 Seasonal Staffing and Worker Housing Survey: sample design')
ws['A2'] = 'Prepared for the Big Sky Hospitality Council by Lolo Peak Research Group. Counts are establishments in Montana.'
header(ws, 4, ['Sector', 'Employees at location', 'Population', 'Completes needed for ±10 points', '2024 yield (completes per piece mailed)',
               'Pieces mailed', 'Held in reserve', 'Share of population mailed', 'Base weight', 'Base weight if reserve is released', 'Completes we expect', 'Expected margin (± points)', 'How selected'])
ws.row_dimensions[4].height = 64
fm = {3: '#,##0', 5: '0.0%', 6: '#,##0', 8: '0.0%', 9: '0.000', 10: '0.000', 11: '#,##0', 12: '0.0'}
r = 5
def put(vals, bold=False):
    global r
    for j, v in enumerate(vals, 1):
        c = ws.cell(r, j, v); c.number_format = fm.get(j, 'General'); c.border = Border(bottom=TH)
        c.font = Font(bold=bold); c.alignment = Alignment(horizontal='left' if j in (1, 2, 13) else 'right', wrap_text=True, vertical='center')
        if bold: c.fill = PatternFill('solid', fgColor='E4EEF1')
    r += 1
def total(lbl, xs):
    N, n = sum(x['N'] for x in xs), sum(x['n'] for x in xs)
    put([lbl, 'All sizes', N, None, None, n, sum(x['r'] for x in xs), n / N, None, None, sum(x['exp'] for x in xs), 100 * moe([(x['N'], x['exp']) for x in xs]), None], True)
for sec in ('Lodging', 'Food and drink'):
    xs = [x for x in des if x['s'] == sec]
    for x in xs:
        wide = x['moe'] > .10
        put([sec, x['z'], x['N'], x['need'], x['yld'], x['n'], x['r'], x['n'] / x['N'], x['N'] / x['n'], x['N'] / (x['n'] + x['r']), x['exp'], 100 * x['moe'],
             ('Everyone; margin wider than 10' if wide else 'Everyone') if x['census'] else 'Sample'])
        if wide: ws.cell(r - 1, 12).font = Font(bold=True, color='B03A2E')
    total(sec + ' total', xs)
total('Montana', des)
notes(ws, r + 1, [
    'How to read this table',
    'Expected margin: if half of establishments answered "yes" to a question, the survey figure should land within this many points of the true figure, 95 times in 100. It assumes 2024 response rates hold and that those who reply resemble those who do not.',
    'Margins in red are wider than the 10-point goal. In those groups we are already mailing to every establishment, so mailing more is not possible; the margin depends on how many reply.',
    'Everyone is mailed where there are 50 or more employees, or where reaching the goal would take more than 80 percent of the group. These groups have no reserve.',
    'Sector and state margins combine the groups in proportion to their share of establishments, not their share of the mailing.',
    'Base weight: how many establishments each one mailed stands for. It is before any adjustment for non-response.',
    'Reserve: extra establishments, already chosen at random, that are mailed only if the February 1, 2027 review calls for it. Expected completes and margins do not count them.',
    f'Questionnaire kits: {main_n:,} main mailing + {res_n:,} reserve + 1 test piece = {main_n + res_n + 1:,} of {KITS:,} available.'], 13)
ws.cell(r + 1, 1).font = Font(bold=True)
widths(ws, [21, 14, 11, 13, 15, 10, 10, 12, 10, 13, 11, 11, 31])

ws = wb.create_sheet('Frame counts'); setup(ws, 'Frame counts, step by step')
header(ws, 3, ['Step', 'Records', 'Removed at this step'] + [f'{s}, {z}' for s, z in STRATA]); ws.row_dimensions[3].height = 48
for i, s in enumerate(steps):
    ws.append([s[0], s[1], steps[i - 1][1] - s[1] if i else None] + s[2:])
zero = f[f.EMPL == 0]
notes(ws, 9, [
    f'Do-not-sample list: {len(dns)} entries; {len(removed)} were still in the frame at step 3 (' + '; '.join(f'{k}: {v}' for k, v in reasons.items()) + f'). The other {len(dns) - len(removed)} had already left at steps 1 or 2.',
    f'{len(zero)} records in the final frame have a blank or zero employee count and are placed in 1 to 4, as the plan directs ({(zero.SECTOR == "Lodging").sum()} lodging, {(zero.SECTOR != "Lodging").sum()} food and drink).',
    'The first row includes out-of-scope codes, grouped by the first three digits of the NAICS code.'], 11)
widths(ws, [52, 10, 12] + [13] * 8)

cols = [('Survey ID', 'SID', 10), ('Sample', 'STATUS', 9), ('Sector', 'SECTOR', 15), ('Employees at location (stratum)', 'SIZE', 15), ('Selection probability, main', 'P', 13), ('Base weight, main', 'W', 11),
        ('Selection probability, main + reserve', 'PR', 14), ('Base weight if reserve released', 'WR', 14), ('Meridian LIST_ID', 'LIST_ID', 13), ('Business name', 'COMPANY_NAME', 46), ('Name on label', 'LABEL', 40),
        ('NAICS', 'NAICS', 9), ('Employees (list)', 'EMPL_HERE', 11), ('County', 'county', 16), ('Region', 'region', 15), ('Mail address', 'M_ADDRESS', 32), ('Mail city', 'M_CITY', 18), ('Mail state', 'M_STATE', 8), ('Mail ZIP', 'M_ZIP', 9), ('Version', 'VER', 8)]
p['W'], p['WR'] = 1 / p.P, 1 / p.PR
p['EMPL_HERE'] = pd.to_numeric(p.EMPL_HERE)
for name, st in [('Main sample', 'Main'), ('Reserve', 'Reserve')]:
    ws = wb.create_sheet(name); header(ws, 1, [c[0] for c in cols]); ws.row_dimensions[1].height = 48
    for row in p[p.STATUS == st][[c[1] for c in cols]].itertuples(index=False):
        v = [None if pd.isna(a) else a for a in row]
        if st == 'Reserve': v[4] = v[5] = None     # no main-sample weight for a reserve record
        ws.append(v)
        for j in (5, 6, 7, 8): ws.cell(ws.max_row, j).number_format = '0.0000'
    widths(ws, [c[2] for c in cols]); ws.freeze_panes = 'B2'; ws.auto_filter.ref = ws.dimensions
    ws.page_setup.orientation = 'landscape'; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToHeight = 0; ws.print_title_rows = '1:1'

ws = wb.create_sheet('Spread and draw notes'); setup(ws, 'Regional spread and draw notes')
header(ws, 3, ['Region', 'Population', 'Share of population', 'Main sample', 'Weighted share, main', 'Weighted share, main + reserve'])
ws.row_dimensions[3].height = 48
m = p[p.STATUS == 'Main']
for g in sorted(f.region.unique()):
    ws.append([g, int((f.region == g).sum()), (f.region == g).mean(), int((m.region == g).sum()), m.W[m.region == g].sum() / m.W.sum(), p.WR[p.region == g].sum() / p.WR.sum()])
    for j in (3, 5, 6): ws.cell(ws.max_row, j).number_format = '0.0%'
short = p[p.COMPANY_NAME != p.LABEL]
notes(ws, 11, [
    f'Random seed: {SEED} (NumPy default_rng).',
    'Draw: each sampled stratum is ordered by region, county, employees, then LIST_ID. Main and reserve are drawn together as one systematic sample with a random start; a systematic, random-start subset of that draw is set aside as the reserve.',
    'Completes needed = 96.04 / (1 + 95.04 / population), rounded up. Pieces mailed = completes needed / 2024 yield (unrounded), rounded up.',
    'On the Reserve tab the main-sample probability and weight are blank. If the whole reserve is released, the "main + reserve" columns apply to every record on both tabs.',
    f'{len(short)} selected names ({(short.STATUS == "Main").sum()} main) were over 40 characters and were shortened; both versions are on the sample tabs.'], 6)
widths(ws, [30, 18, 18, 18, 22, 24])
for q in range(11, 16): ws.row_dimensions[q].height = 34
wb.save(OUT / 'staffing_housing_2026_sample.xlsx')

for x in des: print({k: round(v, 3) if isinstance(v, float) else v for k, v in x.items()})
print('main', main_n, 'reserve', res_n, 'with seed', main_n + res_n + 1)
for s in steps: print(s)
print(short[['COMPANY_NAME', 'LABEL']].drop_duplicates().to_string())
hq = main[main.MAIL_STATE.eq('MT')].groupby(['MAIL_ADDRESS', 'MAIL_CITY']).size()
print('shared Montana mailing addresses:', hq[hq > 1].sort_values(ascending=False).head(5).to_dict())
print('names at top one:', main[main.MAIL_ADDRESS == hq.idxmax()[0]].COMPANY_NAME.head(5).tolist())
print('out-of-state head office replaced by street:', int((main.MAIL_STATE.notna() & main.MAIL_STATE.ne('MT')).sum()))
