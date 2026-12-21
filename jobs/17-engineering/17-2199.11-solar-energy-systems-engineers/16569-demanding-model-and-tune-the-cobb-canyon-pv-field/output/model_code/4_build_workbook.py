"""Step 4. Write the results workbook from the two result files.
usage: python 4_build_workbook.py <inputs folder> <output.xlsx>"""
import sys, pickle
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter as CL
from cobb_pv import *
OUT = sys.argv[2] if len(sys.argv) > 2 else 'results.xlsx'
R = pickle.load(open(os.path.join(HERE, 'results_2025.pkl'), 'rb')); T = pickle.load(open(os.path.join(HERE, 'results_typical.pkl'), 'rb')); P = load_params()
NAVY, GREY, YEL, GRN = '1F3A5F', 'E9EDF2', 'FFF2B3', 'DDEFD9'
thin = Side(style='thin', color='BFC7D1'); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
wb = Workbook()


def sheet(name, title, note, widths):
    ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False
    ws['A1'] = title; ws['A1'].font = Font(bold=True, size=14, color=NAVY)
    n = note if isinstance(note, list) else [note]
    for i, t in enumerate(n):
        c = ws.cell(2 + i, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
        ws.merge_cells(start_row=2 + i, start_column=1, end_row=2 + i, end_column=len(widths))
        ws.row_dimensions[2 + i].height = 15.5 * (1 + int(len(t) * 1.08 // sum(widths)))
    for i, w in enumerate(widths): ws.column_dimensions[CL(i + 1)].width = w
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws, 3 + len(n)


def head(ws, r, vals, c0=1):
    for i, v in enumerate(vals):
        c = ws.cell(r, c0 + i, v); c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=NAVY)
        c.alignment = Alignment(wrap_text=True, horizontal='center', vertical='center'); c.border = BOX


def row(ws, r, vals, fmt=None, bold=False, fill=None, c0=1):
    for i, v in enumerate(vals):
        if isinstance(v, np.generic): v = v.item()
        c = ws.cell(r, c0 + i, v); c.border = BOX; c.font = Font(bold=bold)
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='left' if isinstance(v, str) and not v.startswith('=') else None, indent=1 if isinstance(v, str) and i and not v.startswith('=') else 0)
        if fmt and i < len(fmt) and fmt[i]: c.number_format = fmt[i]
        if fill: c.fill = PatternFill('solid', fgColor=fill)


def sub(ws, r, t):
    ws.cell(r, 1, t).font = Font(bold=True, size=12, color=NAVY)


M1, M0, D0, PC, SG, SD = '#,##0.0', '#,##0', '$#,##0', '0.0%', '+#,##0.0;-#,##0.0;0.0', '+$#,##0;-$#,##0;$0'
e_plan, v_plan = T['plan_total']; e0, v0 = T['base']

# ============================================================ 1 Summary
ws, r = sheet('Summary', 'Cobb Canyon PV: results at a glance', 'Typical-year figures are the mean of 10 runs: one weather year, each with the rain record of 2016 to 2025. Energy is at the NGOM meter. 2026 values from the finance workbook.', [52, 15, 15, 15, 15, 17, 52])
sub(ws, r, 'Figure for the FY 2026-27 budget book'); r += 1
row(ws, r, ['Typical full year with the plan running', round(e_plan), round(v_plan, -2)], [None, '#,##0" MWh"', D0], True, YEL); r += 1
row(ws, r, ['Typical full year, field as it stands today, no washes', round(e0), round(v0, -2)], [None, '#,##0" MWh"', D0]); r += 1
row(ws, r, ['2019 report (board figure now in use)', 2016], [None, '#,##0" MWh"']); r += 2
sub(ws, r, 'The plan, one step at a time (typical year)'); r += 1
head(ws, r, ['Step', 'MWh after step', 'Value after step', 'Cost', 'Gain in value', 'First-year net']); r += 1; s0 = r
for i, (n, e, v, c) in enumerate(T['build']):
    row(ws, r, [n, e, v, c, f'=C{r}-C{r-1}' if i else None, f'=E{r}-D{r}' if i else None], [None, M1, D0, D0, SD, SD]); r += 1
row(ws, r, ['Plan total', f'=B{r-1}', f'=C{r-1}', f'=SUM(D{s0}:D{r-1})', f'=SUM(E{s0+1}:E{r-1})', f'=SUM(F{s0+1}:F{r-1})'], [None, M1, D0, D0, SD, SD], True, GRN); tot = r; r += 1
row(ws, r, ['Left of the $8,800', None, None, f'=8800-D{tot}'], [None, None, None, D0]); r += 2
sub(ws, r, 'Simple payback, one-time items'); r += 1
head(ws, r, ['Item', 'Cost', 'Gain per year', 'Payback, months']); r += 1
for k, i in (('Terrain license, Zone C', 2), ('Terrain license, Zone B', 3), ('INV-4 string find and repair', 4)):
    row(ws, r, [k, f'=D{s0+i}', f'=E{s0+i}', f'=12*B{r}/C{r}'], [None, D0, D0, '0.0']); r += 1
r += 1; sub(ws, r, "Palomar's four suggestions and the price list"); r += 1
head(ws, r, ['Item', 'Answer', 'MWh a year', 'Value a year', 'Cost', 'Reason']); ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7); r += 1
oa = T['one_at']; dr = T['drop']; b_ = T['build']; st = [(y[1] - x[1], y[2] - x[2]) for x, y in zip(b_[:-1], b_[1:])]   # free, C, B, string, wash
nb = oa['Palomar 1: backtracking off, all zones']; un = T['unity_on_plan']
for v in [
    ('1. Turn backtracking off in all zones', 'No', nb[0], nb[1], 0, 'More light reaches the panels, but a thin shadow along the bottom cells stops a whole string. Shade costs far more than the 1% Palomar allowed.'),
    ('2. Set inverters to unity power factor', 'No', un[0], un[1], 0, 'Interconnection agreement C-2 fixes 0.95. Changing it without written approval is a material breach. Gain shown is what approval would add to the plan.'),
    ('3. Drop the summer wash', 'No', -dr['One wash'][0], -dr['One wash'][1], -1900, 'The performance ratio looks flat because the light sensor gets as dirty as the panels. Judged by the lab mast, panels lost about 0.1% a day and recovered at the wash.'),
    ('4. Terrain option, Zones B and C', 'Yes', st[1][0] + st[2][0], st[1][1] + st[2][1], 5200, 'Gain is over the best free setting in the same zones.'),
    ('4. Terrain option, Zone A', 'No', T['A_license_on_plan'][0], T['A_license_on_plan'][1], 2600, 'Nearly flat. The free change of gcr to 0.395 gets almost all of it.'),
    ('T-2 Tracker parameter changes', 'Yes', None, None, 0, 'Free. See tab Tracker settings.'),
    ('W-1 Array wash', 'One', dr['One wash'][0], dr['One wash'][1], 1900, 'August 18, 2026. A second wash needs $1,650 above the $8,800: see tab Wash dates.'),
    ('E-1 DC string fault find and repair', 'Yes', st[3][0], st[3][1], 1450, 'INV-4 has run on 14 of 15 strings since June 17, 2025, 10:15.'),
    ('E-2 Inverter parameter change', 'No', None, None, 0, 'See suggestion 2.'),
    ('E-3 Per-MPPT current reading', 'Yes', None, None, 0, 'Free. Do it at INV-4 before E-1. The input reading about two thirds of the others has the dead string.'),
    ('S-1 Light sensor recalibration', 'No', 0, 0, 540, 'After the July wash the sensor agreed with the lab mast within 0.5%.'),
    ('S-2 Sensor dome wipe', 'Yes', None, None, 0, 'Free. Ask for it at every monthly visit, so that dust on the panels shows up in the performance ratio.'),
    ('R-1 Drone infrared survey', 'No', 0, 0, 1700, 'The only fault in the records is the INV-4 string, and E-3 finds it at no charge.')]:
    row(ws, r, v, [None, None, SG, SD, D0]); ws.row_dimensions[r].height = 46 if len(v[5]) > 135 else 31 if len(v[5]) > 68 else 17
    ws.cell(r, 7).border = BOX; ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=7); r += 1

# ============================================================ 2 Tracker settings
ws, r = sheet('Tracker settings', 'TC-400 settings to key in on Monday, March 2, 2026', [
    'For Adam Riley. Yellow cells change. Everything else stays as in the February 6 export. Changes take effect at the next midnight, so March 3 is the first day.',
    'Zones B and C: use Table 1 only if the controller shows the terrain option as licensed for that zone. If it does not, use Table 2 for that zone, then key in Table 1 the day the license is live. Never key gcr 0.390 in B or C without the license: the controller would then ignore the slope and the field would lose energy.'], [30, 17, 17, 17, 60])
F = lambda v: '%.1f' % v
def settings(r, vals, changed):
    head(ws, r, ['Parameter', 'Zone A', 'Zone B', 'Zone C', 'Note']); r += 1
    for v in vals:
        row(ws, r, v, [None, *[v[-1]] * 3][:1])
        for k in range(1, 4):
            c = ws.cell(r, 1 + k); c.alignment = Alignment(horizontal='center', vertical='center')
            if v[0] == 'gcr': c.number_format = '0.000'
            elif isinstance(v[k], float): c.number_format = '0.0'
            if (v[0], k) in changed: c.fill = PatternFill('solid', fgColor=YEL); c.font = Font(bold=True)
        ws.row_dimensions[r].height = 31 if len(str(v[4])) > 62 else 16
        r += 1
    return r
sub(ws, r, 'Before you start: save a copy of the current export.'); r += 2
sub(ws, r, 'Table 1. Zone A, and Zones B and C with the terrain license live'); r += 1
r = settings(r, [('rows', '1-10', '11-20', '21-30', ''), ('inverters', 'INV-1, INV-2', 'INV-3, INV-4', 'INV-5, INV-6', ''),
    ('terrain_option', 'not_licensed', 'licensed', 'licensed', 'Set by Palomar under price item T-1, not keyed'),
    ('gcr', .395, .390, .390, 'Was 0.352 in all zones'),
    ('cross_slope_deg', 0., -3.5, -6.5, 'MINUS in B and C: the ground falls toward the west. Was 0.0'),
    ('max_angle_deg', 52., 52., 52., 'No change'), ('backtrack_enable', 'true', 'true', 'true', 'No change. Do not turn off'),
    ('axis_azimuth_deg', 180., 180., 180., 'No change'), ('axis_tilt_deg', 0., 0., 0., 'No change. Survey shows 0.3 deg, too small to matter, and the guide does not give its sign'),
    ('night_stow_deg', 0., 0., 0., 'No change'), ('wind_stow_mps', 18., 18., 18., 'No change')], {('gcr', 1), ('gcr', 2), ('gcr', 3), ('cross_slope_deg', 2), ('cross_slope_deg', 3), ('terrain_option', 2), ('terrain_option', 3)}); r += 1
sub(ws, r, 'Table 2. Zones B and C only while the terrain license is NOT live (Zone A as in Table 1)'); r += 1
r = settings(r, [('gcr', .395, .315, .255, 'Best setting the controller can use without the slope'), ('cross_slope_deg', 0., 0., 0., 'The controller uses 0 without a license'), ('all other parameters', 'as Table 1', 'as Table 1', 'as Table 1', '')],
             {('gcr', 1), ('gcr', 2), ('gcr', 3)}); r += 1
sub(ws, r, 'Check: expected TRK command on March 3 (minus = facing east)'); r += 1
c = ws.cell(r, 1, 'Mean over the 15 minutes ending at the time shown, Pacific Standard Time, the same way the historian stores TRK. Expect agreement within 1 deg on March 3. The angles drift by about 1 deg a day, so recompute if the first clear day is after March 5. In B and C the first angles after sunrise sit close to level or slightly west. That is right for ground that falls to the west. The historian stores one TRK value for the whole field today. Log each zone separately from March 3 on.')
c.alignment = Alignment(wrap_text=True, vertical='top'); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5); ws.row_dimensions[r].height = 64; r += 1
head(ws, r, ['Interval ending, March 3', 'Zone A', 'Zone B', 'Zone C', 'Zones B and C on Table 2 settings (B / C)']); r += 1
for h in [*pd.date_range('2026-03-03 07:15', '2026-03-03 09:15', freq='15min'), *pd.date_range('2026-03-03 15:00', '2026-03-03 17:30', freq='15min')]:
    u = pd.DatetimeIndex([h + pd.Timedelta(hours=8) - pd.Timedelta(minutes=m) for m in (12.5, 7.5, 2.5)]); z, a = sun_position(u)
    th = np.degrees(np.arctan2(-np.sin(np.radians(z)) * np.sin(np.radians(a)), np.cos(np.radians(z))))
    g = lambda q, s: round(float(controller_angle(th, q, s, 52.).mean()), 1)
    row(ws, r, [h.strftime('%-I:%M %p'), g(.395, 0.), g(.39, -3.5), g(.39, -6.5), f'{g(.315, 0.):.1f} / {g(.255, 0.):.1f}'], [None, '0.0', '0.0', '0.0'])
    for k in range(2, 6): ws.cell(r, k).alignment = Alignment(horizontal='center')
    r += 1

# ============================================================ 3 Wash dates
ws, r = sheet('Wash dates', 'Wash dates to book in 2026', 'Dates allow for weekday 05:00 starts, the four-week booking notice, the plant shutdown (March 23 to 27), the Clearwell No. 2 recoat with no hydrant water (July 13 to August 14), the state inspection (October 19 to 21) and public holidays.', [44, 22, 18, 18, 18, 18])
head(ws, r, ['What', 'Date', 'Book by', 'MWh gained', 'Value gained', 'Net of $1,900 each']); r += 1
o = T['one']; g = lambda d: o.loc[pd.Timestamp(d)]
row(ws, r, ['BOOK: one full-field wash', 'Tue, Aug 18, 2026', 'Tue, Jul 21, 2026', g('2026-08-18')['MWh'], g('2026-08-18')['$'], f'=E{r}-1900'], [None, None, None, M1, D0, D0], True, GRN); r += 1
row(ws, r, ['Backup if the recoat runs late or H-12 is not back', 'Tue, Aug 25, 2026', 'Agree when booking', g('2026-08-25')['MWh'], g('2026-08-25')['$'], f'=E{r}-1900'], [None, None, None, M1, D0, D0]); r += 2
t_ = ['The best single date would be August 3, but there is no hydrant water then. August 17 is the first open day and models $49 better than August 18. The extra day lets you confirm on Monday that hydrant H-12 is back before a 05:00 start.',
      'If the rain gauge shows 0.20 in or more in one day in the two weeks before, postpone: rain of that size has cleaned the array.']
for x in t_:
    ws.cell(r, 1, x).alignment = Alignment(wrap_text=True, vertical='top'); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6); ws.row_dimensions[r].height = 32; r += 1
r += 1; sub(ws, r, 'Only if the extra $1,650 is approved by Friday, June 5: two washes in place of the one above'); r += 1
head(ws, r, ['What', 'Date', 'Book by', 'MWh gained', 'Value gained', 'Net of $1,900 each']); r += 1
w2 = T['second_wash']
row(ws, r, ['First wash', 'Tue, Jul 7, 2026', 'Tue, Jun 9, 2026'], None); r += 1
row(ws, r, ['Second wash', 'Wed, Sep 9, 2026', 'Wed, Aug 12, 2026'], None); r += 1
row(ws, r, ['Both washes together', None, None, g('2026-08-18')['MWh'] + w2[0], g('2026-08-18')['$'] + w2[1], f'=E{r}-3800'], [None, None, None, M1, D0, D0], True); r += 1
row(ws, r, ['Added by the second wash', None, None, w2[0], w2[1], f'=E{r}-1900'], [None, None, None, M1, D0, D0]); r += 1
row(ws, r, ['Added by a third wash (best dates found)', None, None, None, T['sens'].wash3[0], f'=E{r}-1900'], [None, None, None, M1, D0, D0]); r += 2
sub(ws, r, 'What one wash is worth on each open day (plan settings, mean of 10 rain years)'); r += 1
head(ws, r, ['Date', 'Weekday', 'MWh gained', 'Value gained', 'Net of $1,900']); r += 1
for d, q in o.iterrows():
    row(ws, r, [d.to_pydatetime(), d.strftime('%a'), q['MWh'], q['$'], f'=D{r}-1900'], ['mmm d, yyyy', None, M1, D0, '$#,##0;-$#,##0'], fill=GRN if d == pd.Timestamp('2026-08-18') else None)
    ws.cell(r, 1).alignment = Alignment(horizontal='left'); r += 1

# ============================================================ 4 2025 check
ws, r = sheet('2025 model vs measured', '2025: modeled against measured', [
    'Inverter figures are AC energy at the inverter terminals, for the 15-minute intervals the historian recorded. November 10 to 13 is left out (gateway down). Model inputs: lab-mast light, row 3 panel temperature, the as-built survey, the rain gauge and the O&M log.',
    f"15-minute fit: mean absolute error {R['mae']:.2f} kW per inverter, root-mean-square {R['rmse']:.2f} kW, on units that run up to 118.75 kW. All intervals are in model_code/modeled_vs_measured_2025_15min.csv."], [12] + [10.5] * 21)
sub(ws, r, 'Revenue meter, MWh (model covers all hours, including the data gap)'); r += 1
head(ws, r, ['Month', 'Measured', 'Modeled', 'Difference', '% diff.']); r += 1; a = r
for i in range(12): row(ws, r, [MON[i], R['meter'][i], R['mall'][i], f'=C{r}-B{r}', f'=D{r}/B{r}'], [None, M1, M1, SG, '+0.0%;-0.0%;0.0%']); r += 1
row(ws, r, ['Year', f'=SUM(B{a}:B{r-1})', f'=SUM(C{a}:C{r-1})', f'=C{r}-B{r}', f'=D{r}/B{r}'], [None, M1, M1, SG, '+0.0%;-0.0%;0.0%'], True, GREY)
ch = BarChart(); ch.type = 'col'; ch.title = 'Energy at the meter, MWh'; ch.add_data(Reference(ws, min_col=2, max_col=3, min_row=a - 1, max_row=a + 11), titles_from_data=True); ch.set_categories(Reference(ws, min_col=1, min_row=a, max_row=a + 11))
ch.height, ch.width = 7.6, 19; ch.y_axis.delete = False; ch.x_axis.delete = False; ch.legend.position = 'b'; ch.series[0].graphicalProperties.solidFill = '9AA7B5'; ch.series[1].graphicalProperties.solidFill = NAVY; ws.add_chart(ch, f'G{a-1}'); r += 2
sub(ws, r, 'Each inverter, MWh'); r += 1
head(ws, r, ['Month'] + [f'INV-{j} {k}' for j in range(1, 7) for k in ('meas.', 'model', '% diff.')]); ws.row_dimensions[r].height = 32; r += 1; a = r
for i in range(12):
    v = [MON[i]]
    for j in range(6):
        c = 2 + 3 * j; v += [R['me'][i, j], R['mm'][i, j], f'={CL(c+1)}{r}/{CL(c)}{r}-1']
    row(ws, r, v, [None] + ['0.00', '0.00', '+0.0%;-0.0%;0.0%'] * 6); r += 1
v = ['Year']
for j in range(6):
    c = 2 + 3 * j; v += [f'=SUM({CL(c)}{a}:{CL(c)}{r-1})', f'=SUM({CL(c+1)}{a}:{CL(c+1)}{r-1})', f'={CL(c+1)}{r}/{CL(c)}{r}-1']
row(ws, r, v, [None] + [M1, M1, '+0.0%;-0.0%;0.0%'] * 6, True, GREY)

# ============================================================ 5 Losses
ws, r = sheet('Loss breakdown', 'From 2,016 MWh to 1,818 MWh', 'The model starts from the 2019 assumptions. One thing changes at a time, each on top of the one before. The order affects the size of single steps a little, not the total.', [60, 14, 14, 78])
head(ws, r, ['Step', 'MWh after step', 'Change', 'Source or basis']); r += 1; a = r
why = ['CM-19-0388, long-term average at the meter', 'Re-run of the 2019 case here comes within 0.2% of the report', 'Report used a fixed 29 W/m2K. The 2025 back-of-panel sensor shows 25 + 6.9 x wind speed', 'Mast light in 2025 was 1,898 kWh/m2 (typical 1,852)',
       'Survey: 17.06 ft between rows. Design: 18 ft 8 in. Trackers still set for the design spacing', 'Survey: 0.5 deg (A), 3.5 deg (B) and 6.5 deg (C), falling west. Costs energy in the morning, gains some back in the afternoon',
       'Model fit. Agrees with the January 2026 tests: 12 strings averaged 95.5% of nameplate. 2019 allowed 1.5%', 'Panels lose 0.10% a day until rain of about 0.2 in or a wash. Average loss in 2025 was 4.3%', 'Agreement C-2: power factor 0.95 x 125 kVA = 118.75 kW', 'Contactor failure, rainy week', 'Historian: output drops by one fifteenth from 10:15 and stays there', 'Meter less model']
for i, ((n, v), y) in enumerate(zip(R['walk'], why)):
    row(ws, r, [n, v, f'=B{r}-B{r-1}' if i else None, y], [None, M1, SG], i in (0, len(why) - 1), GREY if i in (0,) else None); ws.row_dimensions[r].height = 31; r += 1
row(ws, r, ['Check: sum of the changes', f'=B{a}+SUM(C{a+1}:C{r-1})', f'=SUM(C{a+1}:C{r-1})', 'Equals the 2025 meter total, 1,817.7 MWh'], [None, M1, SG], True, GREY); r += 2
sub(ws, r, 'Row spacing, slope and tracker settings together, by zone, 2025'); r += 1
head(ws, r, ['Zone', 'Lost, MWh', 'Recoverable with the new settings', 'Note']); ws.row_dimensions[r].height = 46; r += 1; b = r
for z, l, q in zip('ABC', R['layout_zone'], R['recover_zone']):
    row(ws, r, [f'Zone {z}', -l, q], [None, M1, M1]); r += 1
row(ws, r, ['Field', f'=SUM(B{b}:B{r-1})', f'=SUM(C{b}:C{r-1})', 'The rest is the price of the closer rows and cannot be recovered'], [None, M1, M1], True, GREY); r += 2
sub(ws, r, 'Typical year: what still separates the plan from 2,016 MWh'); r += 1
head(ws, r, ['Step', 'MWh after step', 'Change', '']); r += 1
for i, (n, v) in enumerate(T['gap']): row(ws, r, [n, v, f'=B{r}-B{r-1}' if i else None], [None, M1, SG]); r += 1

# ============================================================ 6 Options
ws, r = sheet('Options', 'Every option, ranked the way Finance ranks them', f'First-year value less first-year cost, against a typical year with the field as it stands and no washes ({e0:,.1f} MWh, ${v0:,.0f}). All {len(T["combos"])} combinations. Green is the recommended plan: the best that fits in $8,800.', [20, 20, 20, 12, 9, 12, 13, 11, 13, 13, 11])
sub(ws, r, 'One change at a time, from the starting point'); r += 1
head(ws, r, ['Change', '', '', 'MWh gained', '', 'Value gained', 'Cost', 'First-year net']); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3); r += 1
for k, (e, v, c) in oa.items():
    row(ws, r, [k, None, None, e, None, v, c, f'=F{r}-G{r}'], [None, None, None, SG, None, SD, D0, SD]); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3); r += 1
r += 1; sub(ws, r, 'All combinations'); r += 1
row(ws, r, ['Starting value', v0, 'Budget', 8800], [None, D0, None, D0]); rb = r; r += 1
head(ws, r, ['Zone A', 'Zone B', 'Zone C', 'INV-4 string repaired', 'Washes', 'MWh', 'Value', 'Cost', 'Gain in value', 'First-year net', 'Fits $8,800']); ws.row_dimensions[r].height = 32; r += 1; hdr = r - 1
best = T['combos'][T['combos'].fits].index[0]
for i, q in T['combos'].iterrows():
    row(ws, r, [q['Zone A'], q['Zone B'], q['Zone C'], q['INV-4 string repaired'], q['Washes'], q['MWh'], q['value'], q['cost'], f'=G{r}-$B${rb}', f'=I{r}-H{r}', f'=IF(H{r}<=$D${rb},"yes","no")'], [None] * 5 + [M1, D0, D0, SD, SD], i == best, GRN if i == best else None)
    ws.row_dimensions[r].height = 15.5; r += 1
ws.auto_filter.ref = f'A{hdr}:K{r-1}'

# ============================================================ 7 Sweep
ws, r = sheet('Tracker setting sweep', 'How the tracker settings were chosen', [
    'Change from today in a typical year, no washes, one value of gcr at a time. With a license, the slope offset is added to the survey slope of each zone (A -0.5, B -3.5, C -6.5).',
    'Survey gives collector width / row spacing = 2.008 m / 5.200 m = 0.386. The controller makes no allowance for survey tolerance, so the recommended 0.390 sits one step above that. Going under costs more than going over. Zone A has no license, so its best value is one step higher, 0.395, to cover its 0.5 degree slope.'], [14, 9, 12, 12, 12, 12, 12, 12, 12])
head(ws, r, ['Option', 'gcr', 'Slope offset, deg', 'A, MWh', 'B, MWh', 'C, MWh', 'A, $', 'B, $', 'C, $']); ws.row_dimensions[r].height = 32; r += 1
for _, q in T['sweep'].iterrows():
    row(ws, r, list(q.values), [None, '0.000', '+0.0;-0.0;0.0', SG, SG, SG, SD, SD, SD])
    if q.option == 'no license':
        for col, gg in ((7, .395), (8, .315), (9, .255)):
            if abs(q.gcr - gg) < 1e-6: ws.cell(r, col).fill = PatternFill('solid', fgColor=GRN)
    elif q.offset == 0 and abs(q.gcr - .39) < 1e-6:
        for col in (8, 9): ws.cell(r, col).fill = PatternFill('solid', fgColor=GRN)
    r += 1
r += 1; row(ws, r, ['Rotation limit', 'deg', '', '', '', '', 'A, $', 'B, $', 'C, $'], None, True, GREY); r += 1
for mx in (45, 48, 50, 52): row(ws, r, ['plan settings', mx, None, None, None, None, *T[f'limit{mx}']], [None, None, None, None, None, None, SD, SD, SD]); r += 1

# ============================================================ 8 Budget
ws, r = sheet('Budget figure', 'Generation and value for the FY 2026-27 budget book', 'Typical full year with the plan running: new tracker settings, licenses in Zones B and C, INV-4 string repaired, one wash on August 18. 2026 values held flat, as the finance sheet asks.', [12] + [13] * 8)
Q = T['monthly'].copy(); Q['kwh'] *= e_plan * 1000 / Q['kwh'].values.sum(); per = ['On-peak', 'Off-peak', 'Super off-peak']
head(ws, r, ['Month', 'On-peak, kWh', 'Off-peak, kWh', 'Super off-peak, kWh', 'Total, kWh', 'On-peak, $/kWh', 'Off-peak, $/kWh', 'Super off-peak, $/kWh', 'Value']); ws.row_dimensions[r].height = 32; r += 1; a = r
for i in range(12):
    su = 6 <= i + 1 <= 10
    row(ws, r, [MON[i]] + [Q['kwh'][k][i + 1] for k in per] + [f'=SUM(B{r}:D{r})'] + ([.302, .148, .096] if su else [.218, .131, .089]) + [f'=SUMPRODUCT(B{r}:D{r},F{r}:H{r})'], [None, M0, M0, M0, M0, '0.000', '0.000', '0.000', D0]); r += 1
row(ws, r, ['Year'] + [f'=SUM({c}{a}:{c}{r-1})' for c in 'BCDE'] + [None] * 3 + [f'=SUM(I{a}:I{r-1})'], [None, M0, M0, M0, M0, None, None, None, D0], True, GREY); y = r; r += 2
row(ws, r, ['Budget book', 'MWh', f'=ROUND(E{y}/1000,0)', 'Value', f'=ROUND(I{y},-2)'], [None, None, M0, None, D0], True, YEL); r += 2
yy, uu = T['plan_years'], T['plan_years_usd']
for x in [f'Across the ten rain records the plan year runs from {yy.min():,.0f} to {yy.max():,.0f} MWh (${uu.min():,.0f} to ${uu.max():,.0f}). That is dust alone. The 2019 report puts weather from year to year at 2.4% (one standard deviation), about 46 MWh.',
          'The figure is for the field in its 2025-26 condition. Panels age about 0.5% a year, so take off roughly 10 MWh for each later year.']:
    ws.cell(r, 1, x).alignment = Alignment(wrap_text=True, vertical='top'); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=9); ws.row_dimensions[r].height = 32; r += 1

# ============================================================ 9 Dust
ws, r = sheet('Dust evidence', 'Dust in 2025: panels and the row 3 light sensor against the lab mast', [
    'The lab mast is wiped every Monday, so it stays clean. Column B compares the row 3 sensor with the light the mast says should arrive. Column C does the same for the inverters, using unclipped intervals only. Column D is the model.',
    'Both fall together and recover together after rain or the July 22 wash. Palomar divides energy by the row 3 sensor, so the dust cancels out and the performance ratio looks flat.'], [14, 16, 16, 16, 12])
head(ws, r, ['Day', 'Light sensor / mast', 'Inverters / clean model', 'Model cleanliness', 'Rain, in']); ws.row_dimensions[r].height = 32; r += 1; a = r
nn = lambda x: None if x is None or not np.isfinite(x) else round(float(x), 4)
for d in pd.date_range('2025-01-01', '2025-12-31'):
    row(ws, r, [d.to_pydatetime(), nn(R['sens'].get(d)), nn(R['arr'].get(d)), nn(R['clean'].get(d)), float(R['rain'][d])], ['mmm d', '0.0%', '0.0%', '0.0%', '0.00']); r += 1
lc = LineChart(); lc.title = 'Light getting through, 2025'; lc.add_data(Reference(ws, min_col=2, max_col=4, min_row=a - 1, max_row=r - 1), titles_from_data=True); lc.set_categories(Reference(ws, min_col=1, min_row=a, max_row=r - 1))
lc.y_axis.scaling.min = .85; lc.y_axis.scaling.max = 1.03; lc.height, lc.width = 10, 24; lc.y_axis.number_format = '0%'; lc.x_axis.number_format = 'mmm'; lc.x_axis.tickLblSkip = 31; lc.x_axis.tickMarkSkip = 31; lc.y_axis.delete = False; lc.x_axis.delete = False; lc.legend.position = 'b'
for s_, col in zip(lc.series, ('E08E45', '4C86A8', NAVY)): s_.graphicalProperties.line.solidFill = col; s_.graphicalProperties.line.width = 15000; s_.smooth = False
ws.add_chart(lc, f'G{a}')

# ============================================================ 10 Assumptions
ws, r = sheet('Assumptions', 'Assumptions, checks and open points', 'Values marked "fit" come from the 2025 records. The rest are from the file named or are assumed.', [46, 26, 96])
head(ws, r, ['Item', 'Value', 'Basis']); r += 1
for v in [('Row spacing and slope', '5.200 m; 0.5 / 3.5 / 6.5 deg', 'As-built survey, October 2020. Every row is modeled at its surveyed position'),
          ('Shade on a string', f"lost over {P['cell_m']*100:.0f} cm", f"Fit. Nothing is lost in the first {P['edge_m']*100:.1f} cm (frame edge). After that beam light falls to zero as one cell row is covered. Matches the cell size, 158.75 mm. All 28 panels of a string are shaded alike, so bypass diodes do not help"),
          ('Panel condition', f"{P['dc_factor']:.3f} of nameplate", 'Fit. String tests give 0.955 x 0.99 for mismatch = 0.945'),
          ('DC wiring loss', '1.2% at full sun', '2019 report'), ('Meter / inverter energy', '0.985', 'Meter over logged energy, every month of 2025 but November'),
          ('Dust', '0.10% a day, straight line', 'Fit. Same rate all year. The log mentions haul trucks from April 28, but neither the sensor nor the inverters show a faster rate after that date'),
          ('Rain that cleans', '0.20 in or more in a day', 'In 2025, 0.12 in did not clean and 0.21 in did. 0.20 is assumed within that range'),
          ('Dust beyond 115 dry days', 'same straight line', '2025 data stop at 115 days. The case without a wash needs up to about 275. See the case that stops at 120 days below'),
          ('INV-4', '14 of 15 strings since June 17, 2025', 'Historian. The log says the unit stopped from 08:20 to 10:15, but the historian shows it running throughout and losing one string at 10:15. The alarm may have cleared because the faulty string was disconnected. Ask Adam which one. An insulation fault should be found and repaired before the string is reconnected. Strings 05 and 08 tested good in January'),
          ('String repair cost', '$1,450', 'Assumes parts stay within the $200 included and the fault is one string'),
          ('License timing', 'live before the new fiscal year', 'Typical-year figures assume the plan runs for a full year. Calendar 2026 will gain less'),
          ('Power factor', '0.95 stays', 'Interconnection agreement C-2'),
          ('Dust control stops July 13 to August 14', 'not modeled', 'More dust in that window would raise the value of the August 18 wash'),
          ('Wash and wipe', 'cleans fully, same day', 'As seen on July 22, 2025. Hydrant water (about 5,900 gal) is not costed'),
          ('Holidays avoided', 'federal', 'Assumed for contractor bookings'),
          ('Typical-year light', 'file as supplied', 'Beam light is recomputed from global less diffuse, so the three columns agree. The 2025 year averaged to hours gives the same total as the 15-minute run within 0.01%'),
          ('Wind stow', 'not modeled', '15-minute mean wind in 2025 never passed 4.9 m/s, against an 18 m/s gust limit')]:
    row(ws, r, v); ws.row_dimensions[r].height = 16 * max(1, int(np.ceil(len(v[2]) / 88)), int(np.ceil(len(v[1]) / 23))) + 2; r += 1
r += 1; sub(ws, r, 'If the dust assumptions are wrong'); r += 1
head(ws, r, ['Case', 'Plan, MWh', 'Added value: first wash / second wash / third wash (each costs $1,900)']); r += 1
for _, q in T['sens'].iterrows(): row(ws, r, [q.case, q.plan_MWh, f'${q.wash1:,.0f} / ${q.wash2:,.0f} / ${q.wash3:,.0f}'], [None, M0]); ws.cell(r, 2).alignment = Alignment(horizontal='left'); r += 1

del wb['Sheet']
for ws in wb:
    for rw in ws.iter_rows():
        for c in rw:
            f = c.font; c.font = Font(name='Calibri', size=f.size if f.size and f.size > 11 else 10.5, bold=f.bold, color=f.color)
wb.save(OUT)
