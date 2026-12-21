"""Builds the calculation workbook. Formulas are live; only the free-to-trim flotation and the fin lattice are pasted from results.json"""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter as CL
from concept import *
from floatlib import PARENT
R = json.load(open('results.json')); c = C; OUT = sys.argv[1] if len(sys.argv) > 1 else 'out/E41_floats_calculations.xlsx'
wb = Workbook(); wb.properties.creator = 'South Branch Float Engineering'; wb.remove(wb.active)
NAVY = '1F3A5F'; F = lambda **k: Font(name='Arial', size=k.pop('size', 10), **k)
HEAD = PatternFill('solid', fgColor='D9E2EC'); CODE = PatternFill('solid', fgColor='EAF3E6'); INP = PatternFill('solid', fgColor='FFF8DC')
thin = Side(style='thin', color='BFC7D0'); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
def sheet(n, title, sub, widths):
    w = wb.create_sheet(n); w.sheet_view.showGridLines = False
    w['A1'] = title; w['A1'].font = F(size=14, bold=True, color=NAVY); w['A2'] = sub; w['A2'].font = F(italic=True, color='555555')
    for i, x in enumerate(widths): w.column_dimensions[CL(i+1)].width = x
    w.page_setup.orientation = 'landscape'; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0; w.sheet_properties.pageSetUpPr.fitToPage = True
    return w
def put(w, ref, v, fmt=None, kind=None, bold=False, wrap=False, al=None, box=True):
    x = w[ref]; x.value = v; x.font = F(bold=bold, color={'in': '0000C0', 'code': '1B5E20'}.get(kind, '000000'))
    if kind == 'in': x.fill = INP
    if kind == 'code': x.fill = CODE
    if fmt: x.number_format = fmt
    if box: x.border = BOX
    if wrap or al: x.alignment = Alignment(wrap_text=wrap, vertical='top' if wrap else 'center', horizontal=al)
    return x
def head(w, r, vals, c0=1):
    for i, v in enumerate(vals):
        x = w.cell(r, c0+i, v); x.font = F(bold=True); x.fill = HEAD; x.border = BOX; x.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
def sec(w, r, t): w.cell(r, 1, t).font = F(bold=True, size=11, color=NAVY)
def name(n, ref): wb.defined_names[n] = DefinedName(n, attr_text=ref)
def note(w, r, t): w.cell(r, 1, t).font = F(italic=True, color='444444')
def flag(w, rng):
    w.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"OK"'], font=Font(color='1B5E20', bold=True)))
    w.conditional_formatting.add(rng, CellIsRule(operator='equal', formula=['"NO"'], font=Font(color='B00020', bold=True), fill=PatternFill('solid', bgColor='FBE3E4')))

# order of tabs
rm = sheet('Read me', 'E-41 amphibious floats: calculations behind the concept', 'For RFC-41-F-002. 20 March 2026, issue A. Inches, pounds, knots and U.S. gallons unless stated.', [34, 22, 92])
cp = sheet('Compliance', 'RFC-41-F-002, line by line', 'Values are linked to the calculation sheets.', [6, 42, 15, 15, 13, 12, 70])
ip = sheet('Inputs', 'Inputs', 'Blue on yellow is typed in. Change these and the live sheets follow. The green sheets come from the Python code and must be rerun.', [46, 14, 10, 76])
hw = sheet('Float records', 'What delivered floats actually weighed', 'From SB_float_weights_and_rigging.xlsx. Delivered weights are used, not concept estimates.', [26, 12, 12, 10, 10, 10, 13, 13, 13, 13, 14, 12, 12])
wt = sheet('Weights', 'Empty weight and CG on floats', 'Landplane items from WB-41-31. Flag 1 stays on the airplane, 0 comes off. Float item arms are turned from keel axes to FS and WL.', [50, 10, 10, 10, 8, 11, 11, 11, 11, 11, 11, 11, 11])
fl = sheet('Fuel and range', 'Fuel, payload and range on floats', 'Customer trip from the Northport visit notes. Speeds at 75 percent power, 5,000 ft.', [56, 14, 14, 14, 14, 14, 14, 14])
ld = sheet('Loading', 'Loading cases against the SM-118 limits', 'People at 190 lb unless typed otherwise. Gear down and gear up.', [52, 8, 8, 8, 8, 9, 11, 10, 10, 10, 10, 10, 10, 9])
st = sheet('Seating', 'Every way to seat up to five people', 'Aft check: 80 lb of bags, gear up, 30 minutes of fuel. Forward check: no bags, gear down, the worse of low fuel and as much fuel as weight allows.', [10, 10, 10, 12, 12, 12, 12, 12, 12, 12, 20])
ft = sheet('Flotation', 'Hull size, buoyancy and compartments', 'SB-12 offsets scaled. Wheel boxes are open to the water and are deducted.', [30, 12, 12, 12, 12, 12, 12, 12, 14])
sl = sheet('Sections', 'One float cut into 224 slices', 'Feeds Flotation, Weights, Water loads and Yaw stability.', [8]+[9]*30)
af = sheet('Afloat', 'Floating attitude and clearances, both floats sound', 'Trim and draft (green) from the Python code, free to trim. Clearances are live from them.', [12, 11, 11, 11, 11, 11, 12, 12, 12, 12, 12, 12, 12])
dm = sheet('Two flooded', 'Any two compartments of one float flooded', 'From the Python code (floatlib.py, concept.py). All 36 pairs at the six corners of the approved envelope, 216 cases.', [10, 10, 9, 9, 10, 10, 10, 14, 14, 14, 14, 14, 10])
cl = sheet('Clearances', 'Hangar, ramp, doors, container, tail', 'Live.', [60, 14, 14, 14, 60])
gr = sheet('Gear', 'Gear loads, tail sitting and turning over', 'Level hard surface, zero speed, airplane at its 2.5 degree nose-up ground attitude.', [42, 11, 11, 11, 11, 11, 12, 12, 12, 12, 12, 12, 12])
wl = sheet('Water loads', 'Loads at the four fittings, first look', '14 CFR 23.527 and 23.529 at Amendment 23-62. Detail stressing is later work.', [46, 12, 12, 12, 12, 12, 12, 12, 12, 12])
yw = sheet('Yaw stability', 'Directional stability at CG FS 49.0', 'Estimate. This is the least certain result in the concept. It must be settled by flight test.', [64, 14, 14, 14, 50])
ck = sheet('Checks', 'Checks on the code', 'Same quantity worked out two ways.', [56, 16, 16, 14, 50])

# ---------------- Inputs
r = 4; head(ip, r, ['Item', 'Value', 'Unit', 'Source or reason']); r += 1
def inp(lab, nm, v, unit, why, fmt='0.0##', formula=False):
    global r
    put(ip, f'A{r}', lab); put(ip, f'B{r}', v, fmt, None if formula else 'in'); put(ip, f'C{r}', unit); put(ip, f'D{r}', why, wrap=True); name(nm, f"Inputs!$B${r}"); r += 1
def isec(t):
    global r
    sec(ip, r, t); r += 1
isec('Concept dimensions (our choice)')
inp('Float length', 'Len_f', c['L'], 'in', 'R10 allows 226. 2 in kept for tolerance.')
inp('Float beam at chine', 'Beam_f', c['B'], 'in', 'Beam loading needs at least 32.7 in at 3,800 lb.')
inp('Float depth, keel baseline to deck edge at step', 'Dep_f', c['D'], 'in', 'Two flooded compartments set this, not the 80 percent rule.')
inp('Rig angle, keel baseline nose down from level line', 'RigDeg', c['rig'], 'deg', 'Delivered sets run 1.0 to 3.0. Larger angle raises the propeller and lowers the fin.')
inp('Step, fuselage station', 'StepFS', c['FSs'], 'in', 'Balances bow and stern flooding between the forward and aft CG limits.')
inp('Keel baseline at step, waterline', 'KeelWL', c['WLk'], 'in', 'Middle of the window between propeller clearance and hangar door.')
inp('Float spacing, centerline to centerline', 'Spacing', c['spacing'], 'in', '138.0 over the hulls is allowed by the ramp. 1.0 each side left for spray rails.')
inp('Main box front face aft of step', 'BoxOff', c['off'], 'in', 'IDS-380 allows 2.0 to 6.0.')
inp('Nose box center from bow', 'NoseX', c['nose_x'], 'in', 'IDS-380: deck half-breadth 8.0 or more over the box.')
for i, b in enumerate(c['bh']): inp(f'Bulkhead {i+1} from bow', f'BH_{i+1}', b, 'in', {0: '1.5 aft of the nose box.', 5: 'Meets the main box side walls. Under the aft strut.', 6: 'Rear face of the main box.'}.get(i, 'Set by the two-compartment cases.'))
v = c['vent']
for lab, nm, x, y in (('Ventral fin root leading edge', 'V1', v[0], float(vent_geo(c)['v'][0][1])), ('Ventral fin tip leading edge', 'V2', v[1], v[4]), ('Ventral fin tip trailing edge', 'V3', v[2], v[4]), ('Ventral fin root trailing edge', 'V4', v[3], float(vent_geo(c)['v'][3][1]))):
    inp(lab+', FS', nm+'_FS', x, 'in', 'Root carried on the machined frames at FS 196 and FS 214.'); inp(lab+', WL', nm+'_WL', y, 'in', 'Lower edge kept no lower than the line from the main tire to the float stern.' if y == v[4] else 'On the tailcone lower line.')
isec('Airplane, 41-00-001 Rev D and SM-118')
for a in (('Maximum weight on floats', 'MTOW', 3800, 'lb', 'SM-118. S/N 41-0212 and up. Strut lug goes negative at 3,835 lb.'), ('Landplane maximum weight', 'MTOW_L', 3600, 'lb', '41-00-001'), ('Stall, flaps 40, at 3,600 lb', 'Vs_L', 54, 'kt', '41-00-001'), ('Cruise, 75 percent, landplane', 'V_L', 138, 'kt', '41-00-001'),
          ('Fuel flow, 75 percent', 'GPH', 15.5, 'gal/h', '41-00-001'), ('Usable fuel', 'FuelCap', 80, 'gal', '41-00-001'), ('Fuel weight', 'LbGal', 6.0, 'lb/gal', '41-00-001'), ('Rate of climb, landplane, sea level', 'ROC_L', 985, 'ft/min', '41-00-001'), ('Wing area', 'S_w', 176.1, 'sq ft', '41-00-001'), ('Span', 'b_w', 36.0, 'ft', '41-00-001'),
          ('Fin tip, waterline', 'FinWL', 113.5, 'in', 'Flat from FS 216 to FS 240'), ('Fin tip, forward end', 'FinFS', 216, 'in', 'Highest point once the airplane sits nose up'), ('Propeller disc, FS', 'PropFS', -44, 'in', '41-00-001'), ('Propeller tip at bottom, WL', 'PropWL', 11.0, 'in', 'Axis WL 52.0 less 41.0'), ('Door sill, WL', 'SillWL', 30.5, 'in', '41-00-001'),
          ('Cn-beta, landplane, CG FS 49.0', 'CnB_L', 0.071, '/rad', 'FT-41-22'), ('Aft CG limit', 'AftLim', 49.0, 'FS', 'SM-118'), ('Forward pad limit, down load', 'PadF', 7900, 'lb', 'SM-118, each'), ('Aft pad limit, down load', 'PadA', 9400, 'lb', 'SM-118, each'), ('Forward pad limit, side', 'SideF', 2650, 'lb', 'SM-118, each'), ('Aft pad limit, side', 'SideA', 2900, 'lb', 'SM-118, each')): inp(*a)
isec('AG-380 gear, IDS-380 Issue 4')
for a in (('Main box length', 'MB_L', 34.0, 'in', ''), ('Main box width', 'MB_W', 12.5, 'in', ''), ('Main box top above keel baseline', 'MB_T', 15.0, 'in', ''), ('Nose box length', 'NB_L', 22.0, 'in', ''), ('Nose box width', 'NB_W', 8.5, 'in', ''), ('Nose box top above keel baseline', 'NB_T', 18.0, 'in', ''), ('Main wheel aft of box front face', 'MW_off', 7.5, 'in', ''),
          ('Tire contact below keel, 3,800 lb', 'TireL', 14.5, 'in', ''), ('Tire contact below keel, empty', 'TireE', 16.0, 'in', ''), ('Main unit rated load', 'MainR', 1750, 'lb', 'Each'), ('Nose unit rated load', 'NoseR', 620, 'lb', 'Each'), ('Main unit weight', 'MainW', 48.5, 'lb', 'Each'), ('Nose unit weight', 'NoseW', 33.5, 'lb', 'Each'), ('Hydraulic pack, lines, selector, lights', 'PackW', 27.0, 'lb', 'Per airplane')): inp(*a)
isec('Customer, visit notes of 5 March 2026')
for a in (('Hangar door, clear height at low point', 'DoorH', 151.0, 'in', '12 ft 7 in'), ('Air wanted over the fin', 'DoorAir', 2.0, 'in', ''), ('Ramp between curbs', 'RampW', 144.0, 'in', '12 ft 0 in'), ('Clear each side of the hulls', 'RampC', 3.0, 'in', ''), ('Ramp slope, rise over run', 'RampS', '=1/9', '', '1 in 9'), ('Water depth at foot of ramp', 'RampD', 48, 'in', 'Over 4 ft all summer'),
          ('One way, Northport to the island', 'Leg', 31, 'nm', 'No fuel on the island'), ('Person', 'Pers', 190, 'lb', 'Customer weights and RFC'), ('Customer bags', 'BagC', 70, 'lb', ''), ('RFC bags', 'BagR', 80, 'lb', 'R4'), ('Start, taxi and takeoff', 'TxGal', 1.5, 'gal', 'Each takeoff. The customer trip has two.'), ('Reserve at 75 percent', 'ResH', 0.5, 'h', ''), ('RFC cruise time', 'ReqH', 3.0, 'h', 'R4')): inp(*a)
isec('Other')
for a in (('Fresh water', 'WaterD', 62.4, 'lb/cu ft', 'Figure on the SB-12 Scaling sheet'), ('Cross-tubes between pads, pair', 'TubeW', 6.0, 'lb', 'Assumed, 2.0 OD x 0.120 wall aluminum, 42 in long'), ('Fairings over landplane gear fittings', 'FairW', 3.0, 'lb', 'Assumed'), ('Ventral fin, per sq ft', 'VentW', 1.25, 'lb/sq ft', 'Assumed'), ('Ventral fin fittings', 'VentF', 3.0, 'lb', 'Assumed'), ('Low CG height used for nose load', 'WLlow', 38.0, 'WL', 'Below any loaded CG, so conservative')): inp(*a)
inp('Rig angle, radians', 'Rig', '=RADIANS(RigDeg)', 'rad', 'Calculated', '0.00000', True); inp('Step from bow, 0.53 L', 'StepX', '=0.53*Len_f', 'in', 'Scaling sheet', '0.00', True)
inp('Main wheel from bow', 'MainX', '=StepX+BoxOff+MW_off', 'in', 'Calculated', '0.00', True); inp('Wheelbase along keel', 'Base', '=MainX-NoseX', 'in', 'Calculated', '0.00', True); ip.freeze_panes = 'A5'

XK = lambda fs, w: f'(StepX+({fs}-StepFS)*COS(Rig)+({w}-KeelWL)*SIN(Rig))'
ZK = lambda fs, w: f'(-({fs}-StepFS)*SIN(Rig)+({w}-KeelWL)*COS(Rig))'
FSp = lambda x, z: f'=StepFS+({x}-StepX)*COS(Rig)-({z})*SIN(Rig)'
WLp = lambda x, z: f'=KeelWL+({x}-StepX)*SIN(Rig)+({z})*COS(Rig)'

# ---------------- Float records
src = openpyxl.load_workbook(IN+'SB_float_weights_and_rigging.xlsx').active
head(hw, 4, ['Design', 'Structure', 'Type', 'Airplane max weight', 'L', 'B', 'D', 'Hulls, pair, estimate', 'Hulls, pair, delivered', 'Rigging', 'Systems', 'Cruise loss, kt', 'Used here'])
for i in range(9):
    s = 4+i; q = 5+i; g = lambda k: src.cell(s, k).value
    for col, k in zip('ABCDEFGHIJKL', (1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16)): put(hw, f'{col}{q}', g(k), None, 'in')
    put(hw, f'M{q}', f'=IF(AND(B{q}="Aluminum",C{q}="Amphibious"),1,0)', '0')
head(hw, 16, ['Design', 'L x (B + D)', 'Delivered, lb per 1,000 sq in', 'Delivered / estimate'])
for i in range(9):
    q = 17+i; p = 5+i; put(hw, f'A{q}', f'=A{p}'); put(hw, f'B{q}', f'=E{p}*(F{p}+G{p})', '#,##0'); put(hw, f'C{q}', f'=I{p}/B{q}*1000', '0.00'); put(hw, f'D{q}', f'=I{p}/H{p}', '0.000')
sec(hw, 28, 'Used for the E-41 (aluminum amphibious sets only; SB-17 is carbon and is left out)')
rows = [('Hull weight, lb per 1,000 sq in of L x (B + D)', '=SUMPRODUCT(M5:M13,C17:C25)/SUM(M5:M13)', '0.00', 'HullK'), ('Rigging, lb per lb of airplane weight, slope', '=(SUM(M5:M13)*SUMPRODUCT(M5:M13,D5:D13,J5:J13)-SUMPRODUCT(M5:M13,D5:D13)*SUMPRODUCT(M5:M13,J5:J13))/(SUM(M5:M13)*SUMPRODUCT(M5:M13,D5:D13,D5:D13)-SUMPRODUCT(M5:M13,D5:D13)^2)', '0.00000', 'RigK'),
        ('Rigging, intercept, lb', '=(SUMPRODUCT(M5:M13,J5:J13)-RigK*SUMPRODUCT(M5:M13,D5:D13))/SUM(M5:M13)', '0.0', 'RigC'), ('Systems, slope', '=(SUM(M5:M13)*SUMPRODUCT(M5:M13,D5:D13,K5:K13)-SUMPRODUCT(M5:M13,D5:D13)*SUMPRODUCT(M5:M13,K5:K13))/(SUM(M5:M13)*SUMPRODUCT(M5:M13,D5:D13,D5:D13)-SUMPRODUCT(M5:M13,D5:D13)^2)', '0.00000', 'SysK'),
        ('Systems, intercept, lb', '=(SUMPRODUCT(M5:M13,K5:K13)-SysK*SUMPRODUCT(M5:M13,D5:D13))/SUM(M5:M13)', '0.0', 'SysC'), ('Cruise loss, mean, kt', '=SUMPRODUCT(M5:M13,L5:L13)/SUM(M5:M13)', '0.0', 'VLoss')]
for i, (a, b, f_, n_) in enumerate(rows):
    q = 29+i; put(hw, f'A{q}', a, wrap=True); put(hw, f'B{q}', b, f_, bold=True); name(n_, f"'Float records'!$B${q}")
note(hw, 36, 'The hull figure varies only from 29.8 to 30.3 across four amphibious sets, about 1 percent or 4 lb on this pair. Concept estimates ran 7 to 10 percent light.')

# ---------------- Sections (slices)
heads = ['Slice', 'x0', 'x1', 'Mid x', 'Row', 'Part', 'Keel Z', 'Chine Y', 'Chine Z', 'Deck Y', 'Deck Z', 'Deck CL Z', 'Section, sq in', 'Main box, sq in', 'Nose box, sq in', 'Girth, in', 'Girth x Z']+[f'Comp {i}' for i in range(1, 10)]
head(sl, 4, heads)
OFF = 'Flotation!'; o0, o1 = 8, 30
for i in range(224):
    q = 5+i
    put(sl, f'A{q}', i+1, '0'); put(sl, f'B{q}', f'=(A{q}-1)*Len_f/224', '0.00'); put(sl, f'C{q}', f'=A{q}*Len_f/224', '0.00'); put(sl, f'D{q}', f'=(B{q}+C{q})/2', '0.00')
    put(sl, f'E{q}', f'=MATCH(D{q},Flotation!$B${o0}:$B${o1},1)', '0'); put(sl, f'F{q}', f'=(D{q}-INDEX(Flotation!$B${o0}:$B${o1},E{q}))/(INDEX(Flotation!$B${o0}:$B${o1},E{q}+1)-INDEX(Flotation!$B${o0}:$B${o1},E{q}))', '0.000')
    for col, k in zip('GHIJKL', 'CDEFGH'): put(sl, f'{col}{q}', f'=INDEX(Flotation!${k}${o0}:${k}${o1},E{q})*(1-F{q})+INDEX(Flotation!${k}${o0}:${k}${o1},E{q}+1)*F{q}', '0.00')
    put(sl, f'M{q}', f'=H{q}*(I{q}-G{q})+(H{q}+J{q})*(K{q}-I{q})+J{q}*(L{q}-K{q})', '0.0')
    for col, w_, t_ in (('N', 'MB_W', 'MB_T'), ('O', 'NB_W', 'NB_T')): put(sl, f'{col}{q}', f'={w_}*({t_}-G{q}-(I{q}-G{q})*({w_}/4)/H{q})', '0.0')
    a = f'SQRT(H{q}^2+(I{q}-G{q})^2)'; b = f'SQRT((H{q}-J{q})^2+(K{q}-I{q})^2)'; d = f'SQRT(J{q}^2+(L{q}-K{q})^2)'
    put(sl, f'P{q}', f'=2*({a}+{b}+{d})', '0.0'); put(sl, f'Q{q}', f'={a}*(G{q}+I{q})+{b}*(I{q}+K{q})+{d}*(K{q}+L{q})', '0')
    for k in range(9):
        lo = '0' if k == 0 else f'BH_{k}'; hi = 'Len_f' if k == 8 else f'BH_{k+1}'
        put(sl, f'{CL(18+k)}{q}', f'=M{q}*MAX(0,MIN(C{q},{hi})-MAX(B{q},{lo}))-N{q}*MAX(0,MIN(C{q},{hi},StepX+BoxOff+MB_L)-MAX(B{q},{lo},StepX+BoxOff))-O{q}*MAX(0,MIN(C{q},{hi},NoseX+NB_L/2)-MAX(B{q},{lo},NoseX-NB_L/2))', '0.0')
sl.freeze_panes = 'E5'; LS = 228
# ---------------- Flotation
sec(ft, 4, 'Offsets, one float, outside of skin (parent x factors)')
head(ft, 7, ['Station', 'X', 'Keel Z', 'Chine Y', 'Chine Z', 'Deck Y', 'Deck Z', 'Deck CL Z']); head(ft, 7, ['Parent X', 'Keel Z', 'Chine Y', 'Chine Z', 'Deck Y', 'Deck Z', 'Deck CL Z'], 11)
for k in range(11, 18): ft.column_dimensions[CL(k)].width = 10
sec(ft, 5, ''); ft['A5'] = 'Length, beam, depth factor'; put(ft, 'B5', '=Len_f/200', '0.0000'); put(ft, 'C5', '=Beam_f/30', '0.0000'); put(ft, 'D5', '=Dep_f/24', '0.0000'); ft['A5'].font = F()
for i, row in enumerate(PARENT):
    q = o0+i; put(ft, f'A{q}', 'bow' if i == 0 else 'step, fwd face' if i == 12 else 'step, aft face' if i == 13 else 'stern' if i == 22 else '')
    for col, v_ in zip('KLMNOPQ', row): put(ft, f'{col}{q}', float(v_), '0.0', 'in')
    for col, s_, k_ in zip('BCDEFGH', 'KLMNOPQ', '$B$5 $D$5 $C$5 $D$5 $C$5 $D$5 $D$5'.split()): put(ft, f'{col}{q}', f'={s_}{q}*{k_}', '0.00')
q = 33; sec(ft, q, 'Compartments'); head(ft, q+1, ['Compartment', 'From x', 'To x', 'Volume, cu ft', 'Buoyancy, lb', 'Percent of mean'])
for k in range(9):
    p = q+2+k; put(ft, f'A{p}', k+1); put(ft, f'B{p}', 0 if k == 0 else f'=BH_{k}', '0.0'); put(ft, f'C{p}', '=Len_f' if k == 8 else f'=BH_{k+1}', '0.0')
    put(ft, f'D{p}', f'=SUM(Sections!{CL(18+k)}5:{CL(18+k)}{LS})/1728', '0.00'); put(ft, f'E{p}', f'=D{p}*WaterD', '0'); put(ft, f'F{p}', f'=E{p}/AVERAGE($E$35:$E$43)', '0%')
put(ft, 'A44', 'Total', bold=True); put(ft, 'D44', '=SUM(D35:D43)', '0.00', bold=True); put(ft, 'E44', '=SUM(E35:E43)', '#,##0', bold=True); name('NetLb', 'Flotation!$E$44')
sec(ft, 46, 'Checks'); head(ft, 47, ['Item', 'Value', 'Low', 'High', 'Result'])
rows = [('Each float carries, lb', '=MTOW/2', None, None, '#,##0'), ('Buoyancy needed, 180 percent (23.751(a)(1))', '=1.8*MTOW/2', None, None, '#,##0'), ('Reserve over load carried', '=NetLb/(MTOW/2)-1', 0.8, None, '0.0%'), ('Length factor', '=B5', .92, 1.13, '0.000'), ('Beam factor', '=C5', .9, 1.13, '0.000'), ('Depth factor', '=D5', .9, 1.15, '0.000'), ('Depth / beam factor', '=D5/C5', .93, 1.07, '0.000'),
        ('Beam loading', '=MTOW/2/(WaterD*(Beam_f/12)^3)', 1.05, 1.5, '0.000'), ('Compartments, number', '=COUNT(D35:D43)', 4, None, '0'), ('Smallest compartment / mean', '=MIN(F35:F43)', None, None, '0%'), ('Largest compartment / mean', '=MAX(F35:F43)', None, None, '0%'), ('Buoyancy lost to wheel boxes, lb', '=(SUM(Sections!M5:M228)*Len_f/224/1728-D44)*WaterD', None, None, '0')]
for i, (a, b, lo, hi, f_) in enumerate(rows):
    p = 48+i; put(ft, f'A{p}', a, wrap=True); put(ft, f'B{p}', b, f_); put(ft, f'C{p}', lo, f_); put(ft, f'D{p}', hi, f_); put(ft, f'E{p}', f'=IF(AND(OR(C{p}="",B{p}>=C{p}),OR(D{p}="",B{p}<=D{p})),"OK","NO")' if lo is not None or hi is not None else '')
flag(ft, 'E48:E60'); ft.column_dimensions['A'].width = 40
note(ft, 61, '23.751(b) asks for at least four compartments of about equal volume. The end compartments are the smallest because flooding an end pair is the hardest case.')

# ---------------- Weights
head(wt, 4, ['Landplane item', 'Weight', 'FS', 'WL', 'Flag', 'Kept, lb', 'FS moment', 'WL moment'])
LP = landplane()
for i, (a, w_, x_, z_) in enumerate(LP):
    q = 5+i; put(wt, f'A{q}', a); put(wt, f'B{q}', w_, '0.0', 'in'); put(wt, f'C{q}', x_, '0.0', 'in'); put(wt, f'D{q}', z_, '0.0', 'in'); put(wt, f'E{q}', 1 if i < 17 else 0, '0', 'in')
    put(wt, f'F{q}', f'=B{q}*E{q}', '0.0'); put(wt, f'G{q}', f'=F{q}*C{q}', '#,##0'); put(wt, f'H{q}', f'=F{q}*D{q}', '#,##0')
put(wt, 'A26', 'Landplane empty, as weighed', bold=True); put(wt, 'B26', '=SUM(B5:B25)', '#,##0.0', bold=True); put(wt, 'C26', '=SUMPRODUCT(B5:B25,C5:C25)/B26', '0.00'); put(wt, 'D26', '=SUMPRODUCT(B5:B25,D5:D25)/B26', '0.00')
put(wt, 'A27', 'Landplane with wheel gear removed', bold=True); put(wt, 'B27', '=SUM(F5:F25)', '#,##0.0', bold=True); put(wt, 'C27', '=SUM(G5:G25)/B27', '0.00'); put(wt, 'D27', '=SUM(H5:H25)/B27', '0.00')
head(wt, 30, ['Float item', 'Weight', 'x, gear down', 'z, gear down', '', 'x, gear up', 'z, gear up', 'FS down', 'WL down', 'FS up', 'WL up'])
K = [('Bare hulls, pair', '=HullK/1000*Len_f*(Beam_f+Dep_f)', "=SUMPRODUCT(Sections!D5:D228,Sections!P5:P228)/SUM(Sections!P5:P228)", "=SUM(Sections!Q5:Q228)/SUM(Sections!P5:P228)", None, None),
     ('Struts, spreader bars, wires, fork ends', '=RigC+RigK*MTOW', None, None, 40, 10), ('Cross-tubes between left and right pads', '=TubeW', None, None, 40, 23.5), ('Water rudders, pump-outs, cleats, steps', '=SysC+SysK*MTOW', '=0.62*Len_f', '=0.8*Dep_f', None, None),
     ('AG-380 main units', '=2*MainW', '=MainX', -6, '+13', '+15'), ('AG-380 nose units', '=2*NoseW', '=NoseX', -5, '+5', '+16'), ('AG-380 hydraulic pack, lines, selector, lights', '=PackW', None, None, 38, 33),
     ('Ventral fin and its fittings', "=VentF+VentW*'Yaw stability'!B6", None, None, 209, 35), ('Fairings over landplane gear fittings', '=FairW', None, None, 40, 25)]
for i, (a, w_, x_, z_, p1, p2) in enumerate(K):
    q = 31+i; put(wt, f'A{q}', a); put(wt, f'B{q}', w_, '0.0')
    if x_ is not None:
        put(wt, f'C{q}', x_, '0.0'); put(wt, f'D{q}', z_, '0.0', 'in' if isinstance(z_, int) else None); put(wt, f'F{q}', f'=C{q}{p1 or ""}', '0.0'); put(wt, f'G{q}', f'=D{q}{p2 or ""}', '0.0')
        put(wt, f'H{q}', FSp(f'C{q}', f'D{q}'), '0.0'); put(wt, f'I{q}', WLp(f'C{q}', f'D{q}'), '0.0'); put(wt, f'J{q}', FSp(f'F{q}', f'G{q}'), '0.0'); put(wt, f'K{q}', WLp(f'F{q}', f'G{q}'), '0.0')
    else:
        put(wt, f'H{q}', p1, '0.0', 'in'); put(wt, f'I{q}', p2, '0.0', 'in'); put(wt, f'J{q}', f'=H{q}', '0.0'); put(wt, f'K{q}', f'=I{q}', '0.0')
put(wt, 'A40', 'Added for floats', bold=True); put(wt, 'B40', '=SUM(B31:B39)', '0.0', bold=True)
head(wt, 42, ['Empty on floats', 'Weight', 'FS', 'WL'])
for q, lab, a, b, nm in ((43, 'Gear down', 'H', 'I', 'D'), (44, 'Gear up', 'J', 'K', 'U')):
    put(wt, f'A{q}', lab, bold=True); put(wt, f'B{q}', '=B27+B40', '#,##0.0', bold=True); put(wt, f'C{q}', f'=(B27*C27+SUMPRODUCT(B31:B39,{a}31:{a}39))/B{q}', '0.00', bold=True); put(wt, f'D{q}', f'=(B27*D27+SUMPRODUCT(B31:B39,{b}31:{b}39))/B{q}', '0.00', bold=True)
    name('FSe_'+nm, f'Weights!$C${q}'); name('WLe_'+nm, f'Weights!$D${q}')
name('We', 'Weights!$B$43'); put(wt, 'A45', 'Useful load at maximum weight', bold=True); put(wt, 'B45', '=MTOW-We', '#,##0.0', bold=True); name('Useful', 'Weights!$B$45')
put(wt, 'A46', 'More than the landplane'); put(wt, 'B46', '=We-B26', '#,##0.0')
note(wt, 48, 'Hull, rigging and systems weights are delivered figures. Gear is the maker\'s weighed figure. The number of bulkheads in the delivered sets is not in our records, so nine compartments could add a few pounds.')
note(wt, 49, 'Arms of rigging, fin and fairings are scaled from the layout. Seats: all six stay. Taking out the unused rear seat would give back 12.1 lb.')

# ---------------- Fuel and range
sec(fl, 4, 'Customer trip, Northport to the island and back, five people'); V = []
def fr(q, a, b, f_='0.0', nm=None, bold=False):
    put(fl, f'A{q}', a); put(fl, f'B{q}', b, f_, bold=bold)
    if nm: name(nm, f"'Fuel and range'!$B${q}")
fr(5, 'Cruise on floats, kt', '=V_L-VLoss', '0.0', 'V_F'); fr(6, 'Cruise time, both ways, h', '=2*Leg/V_F', '0.00'); fr(7, 'One way, minutes', '=Leg/V_F*60', '0'); fr(8, 'Cruise fuel, gal', '=B6*GPH'); fr(9, 'Start, taxi and takeoff, two times, gal', '=2*TxGal'); fr(10, 'Reserve, gal', '=ResH*GPH', '0.00', 'ResGal')
fr(11, 'Fuel to load, gal', '=B8+B9+B10', '0.0', 'TripGal', True); fr(12, 'Takeoff weight, lb', '=We+5*Pers+BagC+TripGal*LbGal', '#,##0', 'TripW', True); fr(13, 'Below maximum weight, lb', '=MTOW-TripW', '0', 'TripM', True); fr(14, 'Same, gal', '=TripM/LbGal'); fr(15, 'Same, minutes at 75 percent', '=B14/GPH*60', '0')
sec(fl, 17, 'RFC requirement R4')
fr(18, 'Fuel for 3.0 h, reserve and one takeoff, gal', '=ReqH*GPH+ResGal+TxGal', '0.00'); fr(19, 'Useful load needed, lb', '=5*Pers+BagR+B18*LbGal', '#,##0.0'); fr(20, 'Useful load available, lb', '=Useful', '#,##0.0'); fr(21, 'Over maximum weight by, lb', '=B19-B20', '0', 'R4over', True)
fr(22, 'Fuel that can be carried with five people and 80 lb, gal', '=(MTOW-We-5*Pers-BagR)/LbGal', '0.0', 'R4gal'); fr(23, 'Cruise time left after takeoff and reserve, h', '=(R4gal-TxGal-ResGal)/GPH', '0.00', 'R4h', True); fr(24, 'Short of 3.0 h by, h', '=ReqH-R4h', '0.00', None, True); fr(25, 'Short by, gal', '=B18-R4gal', '0.0')
fr(26, 'Distance in that time, still air, nm', '=R4h*V_F', '0')
sec(fl, 28, 'What can be traded: 80 lb of bags, one takeoff, 30 minute reserve, tanks limited to 80 gal')
head(fl, 29, ['People on board', 'Number', 'Fuel, gal', 'Cruise time, h', 'Distance, nm', 'Takeoff weight', '3.0 h met'])
for i in range(5):
    q = 30+i; n = 5-i; put(fl, f'A{q}', f'Pilot and {n-1} passenger{"s" if n != 2 else ""}' if n > 1 else 'Pilot alone'); put(fl, f'B{q}', n, '0', 'in'); put(fl, f'C{q}', f'=MIN(FuelCap,(MTOW-We-B{q}*Pers-BagR)/LbGal)', '0.0'); put(fl, f'D{q}', f'=(C{q}-TxGal-ResGal)/GPH', '0.0#'); put(fl, f'E{q}', f'=D{q}*V_F', '0')
    put(fl, f'F{q}', f'=We+B{q}*Pers+BagR+C{q}*LbGal', '#,##0'); put(fl, f'G{q}', f'=IF(D{q}>=ReqH,"OK","NO")')
flag(fl, 'G30:G34')
sec(fl, 37, 'Speeds and climb, rough check only'); fr(38, 'Stall, flaps 40, at maximum weight, kt', '=Vs_L*SQRT(MTOW/MTOW_L)', '0.0', 'Vs_F'); put(fl, 'C38', '61 max, 23.49'); 
fr(39, 'Power at propeller at 75 percent, 0.82 efficiency, hp', '=0.75*300*0.82'); fr(40, 'Dynamic pressure at landplane cruise, lb/sq ft (TAS, 5,000 ft)', '=0.5*0.002048*(V_L*1.6878)^2'); fr(41, 'Same on floats', '=0.5*0.002048*(V_F*1.6878)^2')
fr(42, 'Parasite drag area, landplane, sq ft', '=(B39*550/(V_L*1.6878)-MTOW_L^2/(B40*PI()*b_w^2*0.75))/B40', '0.00'); fr(43, 'Same on floats', '=(B39*550/(V_F*1.6878)-MTOW^2/(B41*PI()*b_w^2*0.75))/B41', '0.00')
fr(44, 'Extra power at 80 kt, sea level, hp', '=((B43-B42)*0.5*0.002377*(80*1.6878)^2+(MTOW^2-MTOW_L^2)/(0.5*0.002377*(80*1.6878)^2*PI()*b_w^2*0.75))*80*1.6878/550'); fr(45, 'Rate of climb on floats, sea level, ft/min', '=(ROC_L*MTOW_L/33000-B44)*33000/MTOW', '0', 'ROC_F'); fr(46, 'Climb gradient', '=ROC_F/(80*101.27)', '0.0%'); put(fl, 'C46', '6.7% min, 23.65')
note(fl, 48, 'Takeoff performance is later work. The climb figure assumes 80 kt, 0.82 propeller efficiency and Oswald factor 0.75.')
fl.column_dimensions['C'].width = 18

# ---------------- Loading
FL = lambda w: f'IF({w}<=2900,35,IF({w}<=3600,35+({w}-2900)*5.4/700,40.4+({w}-3600)*1.6/200))'
head(ld, 4, ['Case', 'Front, incl. pilot', 'Middle', 'Rear', 'Bags, lb', 'Fuel, gal', 'Weight', 'CG gear down', 'CG gear up', 'Fwd limit', 'Aft limit', 'Fwd margin', 'Aft margin', 'Result'])
cases = [('CUSTOMER TRIP, SEATED BY THE RULE', None), ('Ramp, Northport, outbound', 2, 2, 1, '=BagC', '=TripGal'), ('After takeoff', 2, 2, 1, '=BagC', '=TripGal-TxGal'), ('Landing at the island', 2, 2, 1, '=BagC', '=TripGal-TxGal-Leg/V_F*GPH'), ('After takeoff from the island', 2, 2, 1, '=BagC', '=TripGal-2*TxGal-Leg/V_F*GPH'), ('Landing at Northport, 30 minutes left', 2, 2, 1, '=BagC', '=ResGal'), ('Pilot alone back from the island, reserve fuel', 1, 0, 0, 0, '=ResGal'),
         ('PILOT ALONE TO GREEN BAY', None), ('Full tanks', 1, 0, 0, 0, '=FuelCap'), ('Landing, 30 minutes left', 1, 0, 0, 0, '=ResGal'),
         ('RFC USEFUL LOAD, R4', None), ('As written, 3.0 h fuel', 2, 2, 1, '=BagR', '=ReqH*GPH+ResGal+TxGal'), ('Fuel cut to 3,800 lb', 2, 2, 1, '=BagR', '=R4gal'), ('Same, landing', 2, 2, 1, '=BagR', '=ResGal'), ('Three passengers, fuel to 3,800 lb', 2, 2, 0, '=BagR', '=(MTOW-We-4*Pers-BagR)/LbGal'), ('Two passengers, 3.0 h fuel', 2, 1, 0, '=BagR', '=ReqH*GPH+ResGal+TxGal'),
         ('SEATING THE RULE FORBIDS', None), ('Four passengers, two in rear, front seat empty', 1, 2, 2, '=BagC', '=TripGal'), ('Four passengers, two in rear, one in middle', 2, 1, 2, '=BagC', '=TripGal'), ('Three passengers, front seat empty', 1, 2, 1, '=BagR', '=ResGal')]
q = 5
for x in cases:
    if x[1] is None: sec(ld, q, x[0]); q += 1; continue
    put(ld, f'A{q}', x[0]); [put(ld, f'{k}{q}', v_, '0' if k != 'F' else '0.0', 'in' if not isinstance(v_, str) else None) for k, v_ in zip('BCDEF', x[1:])]
    mom = f'(B{q}*37+C{q}*68+D{q}*98)*Pers+E{q}*121+F{q}*LbGal*47.5'
    put(ld, f'G{q}', f'=We+(B{q}+C{q}+D{q})*Pers+E{q}+F{q}*LbGal', '#,##0'); put(ld, f'H{q}', f'=(We*FSe_D+{mom})/G{q}', '0.00'); put(ld, f'I{q}', f'=(We*FSe_U+{mom})/G{q}', '0.00'); put(ld, f'J{q}', '='+FL(f'G{q}'), '0.00'); put(ld, f'K{q}', '=AftLim', '0.00')
    put(ld, f'L{q}', f'=MIN(H{q},I{q})-J{q}', '0.00'); put(ld, f'M{q}', f'=K{q}-MAX(H{q},I{q})', '0.00'); put(ld, f'N{q}', f'=IF(AND(L{q}>=0,M{q}>=0,G{q}<=MTOW+0.01),"OK","NO")'); q += 1
flag(ld, f'N5:N{q}'); note(ld, q+1, 'The R4 case as written fails on weight only. The three cases under the last heading are there to show why the rule is needed.'); note(ld, q+2, 'Seat arms: front 37.0, middle 68.0, rear 98.0, bags 121.0, fuel 47.5 (WB-41-31).'); ld.freeze_panes = 'B5'

# ---------------- Seating
head(st, 4, ['Front, incl. pilot', 'Middle', 'Rear', 'Weight, aft check', 'CG, aft check', 'Aft margin', 'Fwd margin, low fuel', 'Fwd margin, most fuel', 'Inside limits', 'Rule allows', 'Rule safe'])
q = 5
for f_ in (1, 2):
    for m in (0, 1, 2):
        for n in (0, 1, 2):
            if f_+m+n > 5: continue
            put(st, f'A{q}', f_, '0', 'in'); put(st, f'B{q}', m, '0', 'in'); put(st, f'C{q}', n, '0', 'in'); mm = f'(A{q}*37+B{q}*68+C{q}*98)*Pers'; ww = f'(We+(A{q}+B{q}+C{q})*Pers)'
            put(st, f'D{q}', f'={ww}+80+ResGal*LbGal', '#,##0'); put(st, f'E{q}', f'=(We*FSe_U+{mm}+80*121+ResGal*LbGal*47.5)/D{q}', '0.00'); put(st, f'F{q}', f'=AftLim-E{q}', '0.00')
            for col, g_ in (('G', 'ResGal*LbGal'), ('H', f'MIN(FuelCap*LbGal,MTOW-{ww})')): w2 = f'({ww}+{g_})'; put(st, f'{col}{q}', f'=(We*FSe_D+{mm}+{g_}*47.5)/{w2}-{FL(w2)}', '0.00')
            put(st, f'I{q}', f'=IF(AND(F{q}>=0,G{q}>=0,H{q}>=0),"yes","no")'); put(st, f'J{q}', f'=IF(AND(OR(A{q}=2,B{q}+C{q}=0),C{q}<=1),"yes","no")'); put(st, f'K{q}', f'=IF(AND(J{q}="yes",I{q}="no"),"NO","OK")'); q += 1
flag(st, f'K5:K{q}')
note(st, q+1, 'Rule: fill the seat beside the pilot first. Never more than one person in the rear row. Heaviest people forward. Work out the CG if bags are over 80 lb.')
note(st, q+2, 'Some patterns the rule forbids are inside the limits by a small amount. The rule is kept short so that a pilot can use it at the dock.')

# ---------------- Afloat
head(af, 4, ['Weight', 'CG FS', 'CG WL used', 'Trim, deg nose up', 'Draft at step', 'GM across, ft', 'GM fore and aft, ft', 'Propeller to water', 'Over 18 by', 'Bow deck', 'Stern deck', 'Ventral fin to water', 'Result'])
for i, d in enumerate(R['intact']):
    q = 5+i; put(af, f'A{q}', d['W'], '#,##0', 'in'); put(af, f'B{q}', d['fs'], '0.0', 'in'); f_ = f'MIN(480,MAX(0,A{q}-We-Pers))'; put(af, f'C{q}', f'=(We*WLe_U+{f_}*83+(MAX(0,A{q}-We)-{f_})*49)/A{q}', '0.0')
    for col, k in (('D', 'trim'), ('E', 'draft'), ('F', 'GMt'), ('G', 'GMl')): put(af, f'{col}{q}', round(d[k], 4), '0.00' if col != 'F' and col != 'G' else '0.0', 'code')
    P_ = lambda x, z: f'((({z})*COS(RADIANS(D{q}))-(({x})-StepX)*SIN(RADIANS(D{q})))-E{q})'
    put(af, f'H{q}', '='+P_(XK('PropFS', 'PropWL'), ZK('PropFS', 'PropWL')), '0.0', bold=True); put(af, f'I{q}', f'=H{q}-18', '0.0'); put(af, f'J{q}', '='+P_('0.5', 'Sections!K5'), '0.0'); put(af, f'K{q}', '='+P_('Len_f-0.5', 'Sections!K228'), '0.0'); put(af, f'L{q}', '='+P_(XK('V3_FS', 'V3_WL'), ZK('V3_FS', 'V3_WL')), '0.0'); put(af, f'M{q}', f'=IF(H{q}>=18,"OK","NO")')
flag(af, 'M5:M10'); name('PropMin', 'Afloat!$H$12'); put(af, 'G12', 'Least', bold=True); put(af, 'H12', '=MIN(H5:H10)', '0.0', bold=True)
note(af, 14, '18 in is the figure in 23.925(c). Least clearance is at 3,800 lb with the CG on the forward limit.')
note(af, 15, 'CG height is the highest that can go with each weight: tanks filled first, people at seat height. A lower CG makes every number better.')
note(af, 16, 'A common seaplane guide asks for a GM across of 4 times the cube root of the displacement in cu ft, 15.7 ft here. It is not in Part 23.'); put(af, 'A17', '=4*(MTOW/WaterD)^(1/3)', '0.0'); put(af, 'B17', 'ft, guide value', box=False)
# ---------------- Two flooded
D = R['damage']; n0 = 13; n1 = n0+len(D)-1
sec(dm, 4, 'Summary'); rows = [('Cases run', f'=COUNT(A{n0}:A{n1})', '0'), ('Cases that stay upright', f'=COUNTIF(M{n0}:M{n1},"OK")', '0'), ('Largest heel, deg', f'=MAX(F{n0}:F{n1})', '0.0'), ('Least righting moment in reserve, lb ft', f'=MIN(H{n0}:H{n1})', '#,##0'), ('Needed if one 190 lb person steps from the centerline to a float, lb ft', '=Pers*Spacing/2/12', '#,##0')]
for i, (a, b, f_) in enumerate(rows): dm.cell(5+i, 1, a).font = F(); put(dm, f'H{5+i}', b, f_, bold=True)
name('FloodN', "'Two flooded'!$H$5"); name('FloodOK', "'Two flooded'!$H$6"); name('FloodHeel', "'Two flooded'!$H$7"); name('FloodRM', "'Two flooded'!$H$8"); name('FloodNeed', "'Two flooded'!$H$9")
head(dm, 12, ['Weight', 'CG FS', 'Flooded A', 'Flooded B', 'Trim, deg nose up', 'Heel to flooded side, deg', 'Least GM, ft', 'Righting moment in reserve, lb ft', 'Further heel before it runs out, deg (b)', 'Low point of bow deck', 'Low point of stern deck', 'Door sill above water', 'Upright'])
for i, d in enumerate(D):
    q = n0+i
    for col, v_, f_ in zip('ABCDEFGHIJKL', (d['W'], d['fs'], d['pair'][0], d['pair'][1], d['trim'], d['heel'], d['GM'], d['rm'], d['rng'], d['deck']['bow'], d['deck']['stern'], d['sill']), ('#,##0', '0.0', '0', '0', '0.0', '0.0', '0.0', '#,##0', '0.0', '0.0', '0.0', '0.0')): put(dm, f'{col}{q}', round(v_, 3), f_, 'code')
    put(dm, f'M{q}', 'OK' if d['ok'] else 'NO', None, 'code')
flag(dm, f'M{n0}:M{n1}'); dm.freeze_panes = f'A{n0}'; dm.auto_filter.ref = f'A12:M{n1}'
note(dm, n1+2, 'Method: the flooded length carries nothing. The airplane settles, heels and trims until the CG is in line with the center of buoyancy. The attitude found is the first stable one reached from upright.'); note(dm, n1+3, '(b) Heel was stepped 1.5 deg at a time up to 30 deg with trim free. The figure is the last step that still rights itself. The moment is the largest found on the way.')
note(dm, n1+4, 'Deck points are given at the low side. A negative number means that corner of the deck is under water. Hatches and pump-outs must be watertight.')

# ---------------- Clearances
head(cl, 4, ['Item', 'Value', 'Limit', 'Margin', 'Basis']); q = 5
def crow(a, b, lim, sign, basis, nm=None, f_='0.0'):
    global q
    put(cl, f'A{q}', a, wrap=True); put(cl, f'B{q}', b, f_, bold=True); put(cl, f'C{q}', lim, f_)
    put(cl, f'D{q}', None if lim is None else (f'=C{q}-B{q}' if sign < 0 else f'=B{q}-C{q}'), f_); put(cl, f'E{q}', basis, wrap=True)
    if nm: name(nm, f'Clearances!$B${q}')
    q += 1
sec(cl, q, 'Hangar, airplane empty, keel level'); q += 1
crow('Fin tip above floor', '='+ZK('FinFS', 'FinWL')+'+TireE', '=DoorH-DoorAir', -1, 'Door 151.0 at the low point less 2.0 of air. Tires 16.0 below keel when empty.', 'FinHt')
crow('Same if the floats were set level with the airplane', '=FinWL-KeelWL+TireE', '=DoorH-DoorAir', -1, 'Shows what the rig angle is worth')
crow('Wing span through the door', '=b_w*12', '=44*12+2', -1, 'Door 44 ft 2 in')
sec(cl, q, 'Ramp'); q += 1
crow('Over the chines', '=Spacing+Beam_f', '=RampW-2*RampC', -1, '12 ft 0 in between curbs less 3 in each side', 'OverCh'); crow('Over the spray rails at 1.0 each side', '=OverCh+2', '=RampW-2*RampC', -1, 'SB-12 offsets leave the rail flare off')
crow('Depth to float clear of the ramp foot, gear down', '=MAX(Afloat!E5:E10)+TireE+Base*SIN(RADIANS(1.5))', '=RampD', -1, 'Draft plus unloaded tires plus nose-down trim'); crow('Keel above ground at the ramp crest', '=TireL-Base/4*RampS', 0, 1, 'Crest halfway between the wheels')
sec(cl, q, 'Doors and boarding'); q += 1
crow('Float deck at the door, WL', f"=KeelWL+(54-StepFS)*SIN(Rig)+27.0*COS(Rig)", None, 1, 'FS 54, deck edge 27.0 above keel baseline'); crow('Deck to door sill', f'=SillWL-B{q-1}', None, 1, 'One step between, at WL 17.0. Two rises of 13 to 14 in.', 'Rise'); crow('Deck inboard edge to cabin side', '=Spacing/2-14.2-22', None, 1, 'Bridged by the step at BL 26 to 36'); crow('Door lower edge above the highest float strut', '=28.0-25.5', 0, 1, 'Nothing of ours is in the door sweep. Door line WL 28.0 in 41-00-002.')
sec(cl, q, 'Shipping'); q += 1
crow('Hull length', '=Len_f', 226, -1, 'R10'); crow('Hull beam', '=Beam_f', 92, -1, '20 ft container door, about 92 in wide')
sec(cl, q, 'Gear boxes'); q += 1
crow('Deck half-breadth at front of nose box', '=INDEX(Sections!J5:J228,INT((NoseX-NB_L/2)*224/Len_f)+1)', 8.0, 1, 'IDS-380'); crow('Main box front face aft of step', '=BoxOff', 2.0, 1, 'IDS-380, 2.0 to 6.0'); crow('Nose box rear face to bulkhead 1', '=BH_1-NoseX-NB_L/2', 0, 1, 'Box stays inside compartment 1')
sec(cl, q, 'Tail, on wheels at 3,800 lb'); q += 1
crow('Nose-up rotation before the float stern touches, deg', '=DEGREES(ATAN((Flotation!C30+TireL)/(Len_f-MainX)))', None, 1, 'From the main tire contact', 'SternA'); crow('Nose-up rotation before the ventral fin touches, deg', '=DEGREES(ATAN(('+ZK('V3_FS', 'V3_WL')+'+TireL)/('+XK('V3_FS', 'V3_WL')+'-MainX)))', '=SternA', 1, 'Must be more than the stern')
cl.column_dimensions['C'].width = 12

# ---------------- Gear
head(gr, 4, ['Corner of the envelope', 'Weight', 'CG FS', 'High CG WL', 'CG to main wheel', 'CG above ground', 'Main, each', 'Nose, each', 'Main, % of rating', 'Nose, % of rating', 'Tail-sitting angle, deg', 'Nose load left on ramp, % of weight', 'Result'])
for i, (W_, fs) in enumerate(CORNERS):
    q = 5+i; put(gr, f'A{q}', ('Forward' if fs < 49 else 'Aft')+' limit'); put(gr, f'B{q}', W_, '#,##0', 'in'); put(gr, f'C{q}', fs, '0.0', 'in'); put(gr, f'D{q}', f'=Afloat!C{q}', '0.0')
    put(gr, f'E{q}', f'=MainX-{XK(f"C{q}", f"D{q}")}', '0.0'); put(gr, f'F{q}', f'={ZK(f"C{q}", f"D{q}")}+TireL', '0.0'); put(gr, f'G{q}', f'=B{q}*(1-E{q}/Base)/2', '#,##0'); put(gr, f'H{q}', f'=B{q}*(MainX-{XK(f"C{q}", "WLlow")})/Base/2', '#,##0')
    put(gr, f'I{q}', f'=G{q}/MainR', '0%'); put(gr, f'J{q}', f'=H{q}/NoseR', '0%'); put(gr, f'K{q}', f'=DEGREES(ATAN(E{q}/F{q}))', '0.0'); put(gr, f'L{q}', f'=(E{q}-F{q}*RampS)/Base', '0.0%'); put(gr, f'M{q}', f'=IF(AND(G{q}<=MainR,H{q}<=NoseR,L{q}>0),"OK","NO")')
put(gr, 'A11', 'Worst', bold=True); put(gr, 'G11', '=MAX(G5:G10)', '#,##0', bold=True); put(gr, 'H11', '=MAX(H5:H10)', '#,##0', bold=True); put(gr, 'I11', '=MAX(I5:I10)', '0%', bold=True); put(gr, 'J11', '=MAX(J5:J10)', '0%', bold=True); put(gr, 'K11', '=MIN(K5:K10)', '0.0', bold=True); put(gr, 'L11', '=MIN(L5:L10)', '0.0%', bold=True)
name('MainMax', 'Gear!$G$11'); name('NoseMax', 'Gear!$H$11'); name('TailA', 'Gear!$K$11'); flag(gr, 'M5:M10')
sec(gr, 13, 'Turning over sideways'); put(gr, 'A14', 'CG above ground, highest'); put(gr, 'B14', '=MAX(F5:F10)', '0.0'); put(gr, 'A15', 'Track'); put(gr, 'B15', '=Spacing', '0.0'); put(gr, 'A16', 'Turnover angle, deg (63 or less)'); put(gr, 'B16', '=DEGREES(ATAN(B14/(B15/2)))', '0.0', bold=True); name('TurnA', 'Gear!$B$16'); put(gr, 'A17', 'Side pull to lift a wheel, g'); put(gr, 'B17', '=B15/2/B14', '0.00')
note(gr, 18, 'The nose wheels are on the same track as the mains, so the tipping line is the float centerline. 63 deg is the usual design limit, not a Part 23 figure.')
sec(gr, 20, 'People boarding with no pilot, gear down'); head(gr, 21, ['Case', 'Rear seats', 'Bags', 'On aft deck', 'Deck FS', 'Weight', 'CG FS', 'CG WL', 'CG to main wheel', 'Level', 'On ramp'])
for i, (a, n, bg, dk) in enumerate((('Two in rear seats, 80 lb bags', 2, 80, 0), ('Same, 180 lb bags, one person at the stern', 2, 180, 1), ('Empty airplane, two people at the stern', 0, 0, 2))):
    q = 22+i; put(gr, f'A{q}', a, wrap=True); put(gr, f'B{q}', n, '0', 'in'); put(gr, f'C{q}', bg, '0', 'in'); put(gr, f'D{q}', dk, '0', 'in'); put(gr, f'E{q}', 160, '0', 'in'); put(gr, f'F{q}', f'=We+(B{q}+D{q})*Pers+C{q}', '#,##0')
    put(gr, f'G{q}', f'=(We*FSe_D+B{q}*Pers*98+C{q}*121+D{q}*Pers*E{q})/F{q}', '0.0'); put(gr, f'H{q}', f'=(We*WLe_D+B{q}*Pers*48.5+C{q}*48+D{q}*Pers*42)/F{q}', '0.0'); put(gr, f'I{q}', f'=MainX-{XK(f"G{q}", f"H{q}")}', '0.0')
    put(gr, f'J{q}', f'=IF(I{q}>0,"OK","NO")'); put(gr, f'K{q}', f'=IF(I{q}>({ZK(f"G{q}", f"H{q}")}+TireL)*RampS,"OK","NO")')
flag(gr, 'J22:K24')

# ---------------- Water loads
def wr(q, a, b, f_='0.00', nm=None, n_=''):
    put(wl, f'A{q}', a, wrap=True); put(wl, f'B{q}', b, f_); wl[f'C{q}'] = n_; wl[f'C{q}'].font = F(italic=True, color='444444')
    if nm: name(nm, f"'Water loads'!$B${q}")
wr(5, 'Stall, landing flap, kt', '=Vs_F', '0.0'); wr(6, 'Deadrise at step, deg', '=DEGREES(ATAN((Flotation!E20-Flotation!C20)/Flotation!D20))', '0.0', 'Beta'); wr(7, 'Weight on each float as an equivalent hull, lb', '=MTOW/2', '#,##0', None, '23.525(c)')
wr(8, 'Step load factor', '=0.012*B5^2/(TAN(RADIANS(Beta))^(2/3)*B7^(1/3))', '0.00', 'n_w', 'C1 = 0.012'); wr(9, 'Water load on each float, step landing, lb', '=n_w*B7', '#,##0', 'Rstep'); wr(10, 'Weight of one float with gear, lb', '=(Weights!B31+Weights!B34+Weights!B35+Weights!B36)/2', '0', 'Wfl'); wr(11, 'Radius of gyration in pitch, in', round(R['water']['ky'], 2), '0.0', 'ky', 'from the code, all weight items'); wl['B11'].fill = CODE
wr(12, 'Forward pad, along keel from bow', '='+XK('6', '25.5'), '0.0', 'xF'); wr(13, 'Aft pad, along keel from bow', '='+XK('74', '24'), '0.0', 'xA')
head(wl, 16, ['Case, symmetrical', 'CG FS', 'Load at x', 'Deadrise', 'rx', 'Load factor', 'Water load', 'Float inertia', 'Forward pad', 'Aft pad'])
q = 17
for fs in (42.0, 49.0):
    for nm in ('Step', 'Bow', 'Stern'):
        put(wl, f'A{q}', nm+' landing'); put(wl, f'B{q}', fs, '0.0', 'in'); xc = XK(f'B{q}', '45'); put(wl, f'C{q}', '='+{'Step': xc, 'Bow': 'StepX/5', 'Stern': 'StepX+0.85*(Len_f-StepX)'}[nm], '0.0')
        put(wl, f'D{q}', '=Beta' if nm == 'Step' else f'=DEGREES(ATAN((INDEX(Sections!I5:I228,INT(C{q}*224/Len_f)+1)-INDEX(Sections!G5:G228,INT(C{q}*224/Len_f)+1))/INDEX(Sections!H5:H228,INT(C{q}*224/Len_f)+1)))', '0.0'); put(wl, f'E{q}', f'=ABS(C{q}-{xc})/ky', '0.00')
        put(wl, f'F{q}', f'=0.012*Vs_F^2/(TAN(RADIANS(D{q}))^(2/3)*(MTOW/2)^(1/3))/(1+E{q}^2)^(2/3)', '0.00'); put(wl, f'G{q}', f'=F{q}*MTOW/2', '#,##0'); put(wl, f'H{q}', f'=Wfl*(F{q}+2/3)', '#,##0')
        put(wl, f'I{q}', f'=(G{q}*(xA-C{q})-H{q}*(xA-0.55*Len_f))/(xA-xF)', '#,##0'); put(wl, f'J{q}', f'=G{q}-H{q}-I{q}', '#,##0'); q += 1
put(wl, 'A23', 'Largest, lb', bold=True); put(wl, 'I23', '=MAX(I17:I22)', '#,##0', bold=True); put(wl, 'J23', '=MAX(J17:J22)', '#,##0', bold=True); put(wl, 'A24', 'SM-118 limit, lb'); put(wl, 'I24', '=PadF', '#,##0'); put(wl, 'J24', '=PadA', '#,##0'); put(wl, 'A25', 'Used'); put(wl, 'I25', '=I23/I24', '0%'); put(wl, 'J25', '=J23/J24', '0%'); put(wl, 'A26', 'Opposite direction, lb'); put(wl, 'I26', '=MIN(I17:I22)', '#,##0'); put(wl, 'J26', '=MIN(J17:J22)', '#,##0')
name('FwdPad', "'Water loads'!$I$23"); name('AftPad', "'Water loads'!$J$23")
sec(wl, 28, 'Side load'); wr(29, 'Unsymmetrical landing, side load at one float, lb', '=0.25*TAN(RADIANS(Beta))*Rstep', '#,##0', 'SideLd', '23.529. Shared by a forward and an aft pad.')
wr(30, 'Strut side thrust per lb of vertical load', '=(Spacing/2-19)/(25.5-(KeelWL+Dep_f+0.5))', '0.00', 'Thr', 'float centerline to pad, over pad to deck height'); wr(31, 'Side thrust at aft pad without a cross-tube, lb', '=Thr*AftPad', '#,##0', 'NoTube', 'SM-118 allows 2,900, so the cross-tubes are needed')
wr(32, 'Cross-tube buckling load, 2.0 x 0.120, 42 in, pinned, lb', '=PI()^2*10500000*PI()/64*(2^4-1.76^4)/42^2', '#,##0', None, 'aluminum')
for i, t in enumerate(('K1 in Appendix I, Figure 2 is taken as 1.0 for bow and stern cases, its largest value, so those loads are high.', 'SM-118 gives one vertical limit per pad, called down load. Some cases reverse the load. Escanaba Structures should confirm the limit in the other direction.', 'The cross-tube joins the left and right fork ends below the belly. Left and right thrust cancel in it and the pads see only the outside side load.')): note(wl, 34+i, t)

# ---------------- Yaw
def yr(q, a, b, f_='0.0000', nm=None, n_='', kind=None):
    put(yw, f'A{q}', a, wrap=True); put(yw, f'B{q}', b, f_, kind); put(yw, f'C{q}', n_, box=False); yw[f'C{q}'].font = F(italic=True, color='444444')
    if nm: name(nm, f"'Yaw stability'!$B${q}")
sec(yw, 4, 'Ventral fin')
yr(6, 'Area below the tailcone, sq ft', '=ABS((V1_FS*V2_WL-V2_FS*V1_WL)+(V2_FS*V3_WL-V3_FS*V2_WL)+(V3_FS*V4_WL-V4_FS*V3_WL)+(V4_FS*43-200*V4_WL)+(200*V1_WL-V1_FS*43))/288', '0.00', 'Sv', 'Fifth corner is the tailcone break at FS 200, WL 43.0')
yr(7, 'Mean depth, in', '=Sv*144/(V4_FS-V1_FS)', '0.0', 'dv'); yr(8, 'Arm behind CG FS 49.0, ft', '=((V1_FS+V2_FS)/2+((V3_FS+V4_FS)/2-(V1_FS+V2_FS)/2)/4+6-49)/12', '0.0', 'lv', 'Center of pressure 6 in aft of quarter chord, close to the lattice result')
yr(9, 'Aspect ratio, 1.55 x depth squared / area', '=1.55*(dv/12)^2/Sv', '0.00'); yr(10, 'Side-force slope, low, per rad', '=2*PI()*B9/(2+SQRT(B9^2+4))', '0.00', None, 'Fin acting alone below the tailcone'); yr(11, 'Cn-beta from fin, low', '=B10*Sv*lv/(S_w*b_w)', '0.0000', 'CnVlo')
yr(12, 'Cn-beta from fin, high', round(R['vent']['dCn'], 4), '0.0000', 'CnVhi', 'Vortex lattice, fin with the tailcone as a plate, from tail.py', 'code'); yr(13, 'Cn-beta from fin, used', '=(CnVlo+CnVhi)/2', '0.0000', 'CnV', 'Mean of the two')
sec(yw, 15, 'Floats'); yr(16, 'Volume of both floats, cu ft', '=2*SUM(Sections!M5:M228)*Len_f/224/1728', '0.0'); yr(17, 'Length / equivalent diameter', '=Len_f/SQRT(4*MAX(Sections!M5:M228)/PI())', '0.00'); yr(18, 'Apparent mass factor k2 - k1', 0.91, '0.00', None, 'Munk, for that slenderness', 'in')
yr(19, 'Cn-beta from floats, high: full Munk moment', '=-2*B18*B16/(S_w*b_w)', '0.0000', 'CnFhi'); yr(20, 'Flow breaks away at x, in', '=(0.378+0.527*0.95)*Len_f', '0.0', None, 'DATCOM body method'); yr(21, 'Section there, sq in', '=INDEX(Sections!M5:M228,INT(B20*224/Len_f)+1)', '0')
yr(22, 'Cn-beta from floats, used', f'=-2*2*B18*(SUMPRODUCT((Sections!C5:C228<=B20)*Sections!M5:M228)*Len_f/224-B21*(B20-{XK("49", "45")}))/1728/(S_w*b_w)', '0.0000', 'CnF', 'Same, stopping where the flow breaks away')
sec(yw, 24, 'Airplane on floats, CG FS 49.0'); yr(25, 'Landplane, FT-41-22', '=CnB_L', '0.000'); yr(26, 'With floats, no ventral fin', '=CnB_L+CnF', '0.0000'); yr(27, 'With floats and ventral fin, used', '=CnB_L+CnF+CnV', '0.0000', 'CnTot', 'R8 asks for 0.071 or more'); yr(28, 'Worst end of both estimates', '=CnB_L+CnFhi+CnVlo', '0.0000', 'CnLow'); yr(29, 'Best end', '=CnB_L+CnF+CnVhi', '0.0000'); yr(30, 'Share of the landplane value at the worst end', '=CnLow/CnB_L', '0%')
note(yw, 32, 'Taking off the wheel gear should help a little. It is left out. The fin slope of 2.9 per rad in 41-00-001 is for the fin in the sidewash above the tailcone and is not used for the ventral fin.')

# ---------------- Checks
head(ck, 4, ['Quantity', 'Workbook or second method', 'Code', 'Difference', 'How']); q = 5
def k_(a, b, v_, f_, how):
    global q
    put(ck, f'A{q}', a); put(ck, f'B{q}', b, f_); put(ck, f'C{q}', round(v_, 5), f_, 'code'); put(ck, f'D{q}', f'=B{q}/C{q}-1' if abs(v_) > 1e-9 else '', '0.00%'); put(ck, f'E{q}', how, wrap=True); q += 1
k_('Net buoyancy of one float, lb', '=NetLb', sum(R['comp']), '#,##0.0', '224 slices here, two-point Gauss in the code'); k_('Empty weight on floats, lb', '=We', R['empty_up']['W'], '#,##0.0', ''); k_('Empty CG, gear up', '=FSe_U', R['empty_up']['fs'], '0.00', ''); k_('Empty CG, gear down', '=FSe_D', R['empty_down']['fs'], '0.00', '')
k_('Fin tip above floor, in', '=FinHt', R['hangar'][0], '0.00', ''); k_('Least propeller clearance, in', '=PropMin', min(r_['prop'] for r_ in R['intact']), '0.00', ''); k_('Largest nose unit load, lb', '=NoseMax', max(r_['nose_lo'] for r_ in R['gear'][2]), '#,##0.0', ''); k_('Largest main unit load, lb', '=MainMax', max(r_['main_hi'] for r_ in R['gear'][2]), '#,##0.0', '')
k_('Largest forward pad load, lb', '=FwdPad', max(r_['fwd'] for r_ in R['water']['cases']), '#,##0', ''); k_('Largest aft pad load, lb', '=AftPad', max(r_['aft'] for r_ in R['water']['cases']), '#,##0', ''); k_('Cn-beta from floats', '=CnF', R['yaw']['body'], '0.0000', ''); k_('Ventral fin area, sq ft', '=Sv', R['vent']['S'], '0.00', ''); k_('SB-12 parent, buoyancy of one float, lb', 2945.0, R['parent'], '#,##0', 'Parent on 2,900 lb airplane has 103 percent reserve, as expected for a delivered float')
q += 1; sec(ck, q, 'Flooded attitudes checked by counting half-inch cubes below the water'); q += 1; head(ck, q, ['Case', 'Buoyancy counted, lb', 'Weight, lb', 'Difference', 'Arm of the weight and buoyancy couple, in (should be near zero)']); q += 1
for d in R['checks']:
    put(ck, f'A{q}', f"{d['W']:,} lb, CG FS {d['fs']}, flooded {d['flood'] or 'none'}, trim {d['trim']:.1f}, heel {abs(d['heel']):.1f} deg"); put(ck, f'B{q}', round(d['buoyancy'], 1), '#,##0', 'code'); put(ck, f'C{q}', d['W'], '#,##0'); put(ck, f'D{q}', f'=B{q}/C{q}-1', '0.00%'); put(ck, f'E{q}', round(d['lever'], 3), '0.000', 'code'); q += 1

# ---------------- Compliance
head(cp, 4, ['No.', 'Test', 'Result', 'Limit', 'Margin', 'Status', 'Remark'])
T = [('R1', 'Length, beam, depth and loading inside the towing test range', '=IF(COUNTIF(Flotation!E51:E55,"OK")=5,"inside","outside")', 'inside', None, '@', 'ok', 'Factors 1.120, 1.100, 1.125. Beam loading 1.46 against 1.50.'),
     ('R2', 'Buoyancy reserve, each float, boxes deducted', '=NetLb/(MTOW/2)-1', .8, 1, '0%', None, '23.751(a)(1). Sized by the next line, not by this one.'), ('R2', 'Any two compartments flooded, cases upright', '=FloodOK', '=FloodN', 1, '0', None, '23.751(a)(2). Six corners of the envelope, all 36 pairs.'), ('R2', 'Propeller to water at worst CG, in', '=PropMin', 18, 1, '0.0', None, '23.925(c)'), ('R2', 'Stall at 3,800 lb, kt', '=Vs_F', 61, -1, '0.0', None, '23.49'), ('R2', 'Climb gradient, rough', "='Fuel and range'!B46", .067, 1, '0.0%', None, '23.65, seaplanes and amphibians'),
     ('R3', 'Maximum weight, lb', '=MTOW', 3800, -1, '#,##0', None, 'SM-118. No room above it.'), ('R4', 'Useful load with five people, 80 lb and 3.0 h, lb', "='Fuel and range'!B19", '=Useful', -1, '#,##0', None, 'NOT MET. With five people and 80 lb the airplane has fuel for 0.7 h and reserve.'),
     ('R5', 'Customer trip, least CG margin, gear up or down, in', '=MIN(Loading!L6:M11)', 0, 1, '0.00', None, 'Seating rule needed.'), ('R5', 'R4 load with fuel cut to 3,800 lb, least CG margin, in', '=MIN(Loading!L17:M18)', 0, 1, '0.00', None, ''), ('R5', 'Pilot alone, full tanks, least CG margin, in', '=MIN(Loading!L13:M14)', 0, 1, '0.00', None, 'No ballast needed.'),
     ('R6', 'Main unit load, lb', '=MainMax', '=MainR', -1, '#,##0', None, 'Aft limit, 3,800 lb'), ('R6', 'Nose unit load, lb', '=NoseMax', '=NoseR', -1, '#,##0', None, 'Forward limit, 3,800 lb'), ('R6', 'Nose load left on the 1 in 9 ramp, % of weight', '=Gear!L11', 0, 1, '0.0%', None, 'Does not sit on its tail.'), ('R6', 'Turnover angle, deg', '=TurnA', 63, -1, '0.0', None, 'Usual design limit'),
     ('R7', 'Fin tip above hangar floor, in', '=FinHt', '=DoorH-DoorAir', -1, '0.0', None, 'After the 2 in of air the customer asked for'), ('R7', 'Width over chines on the ramp, in', '=OverCh', '=RampW-2*RampC', -1, '0.0', None, 'Spray rails may use the 2 in.'), ('R8', 'Cn-beta at FS 49.0, per rad', '=CnTot', '=CnB_L', 1, '0.000', None, 'Middle estimate is above the limit, but the range runs from 0.050 to 0.091. Open until flight test.'),
     ('R9', 'Forward pad, lb', '=FwdPad', '=PadF', -1, '#,##0', None, 'First look, bow landing'), ('R9', 'Aft pad, lb', '=AftPad', '=PadA', -1, '#,##0', None, 'First look, stern landing'), ('R10', 'Hull length, in', '=Len_f', 226, -1, '0.0', None, ''), ('R11', 'Door sweep clear above struts, in', '=28-25.5', 0, 1, '0.0', None, 'One step between deck and sill.')]
for i, (n, a, b, lim, sg, f_, s_, rem) in enumerate(T):
    q = 5+i; put(cp, f'A{q}', n, bold=True); put(cp, f'B{q}', a, wrap=True); put(cp, f'C{q}', b, f_, bold=True); put(cp, f'D{q}', lim, f_); put(cp, f'E{q}', f'={"D%d-C%d" if sg == -1 else "C%d-D%d"}' % (q, q) if sg else '', f_); put(cp, f'F{q}', '=IF(C%d=D%d,"OK","NO")' % (q, q) if s_ else f'=IF(E{q}>=-0.0001,"OK","NO")', al='center'); put(cp, f'G{q}', rem, wrap=True)
    if n == 'R8': cp[f'F{q}'] = 'OPEN'; cp[f'F{q}'].font = F(bold=True, color='B26A00')
flag(cp, 'F5:F30'); cp.freeze_panes = 'A5'

# ---------------- Read me
sec(rm, 4, 'Main results, linked'); rows = [('Empty weight on floats, lb', '=We', '#,##0'), ('Useful load at 3,800 lb, lb', '=Useful', '#,##0'), ('Customer trip, takeoff weight, lb', '=TripW', '#,##0'), ('Customer trip, spare weight, lb', '=TripM', '0'), ('R4 as written, over weight by, lb', '=R4over', '0'), ('Five people and 80 lb, cruise time, h', '=R4h', '0.0'), ('Cruise on floats, kt', '=V_F', '0')]
for i, (a, b, f_) in enumerate(rows): put(rm, f'A{5+i}', a); put(rm, f'B{5+i}', b, f_, bold=True)
sec(rm, 14, 'Color code'); put(rm, 'A15', 'Typed in', None, 'in'); put(rm, 'A16', 'Live formula'); put(rm, 'A17', 'From the Python code', None, 'code'); rm['B17'] = 'Not live. Rerun the code if hull, bulkheads, position or weight change.'; rm['B17'].font = F()
sec(rm, 19, 'Sheets'); rows = [(w.title, w['A1'].value) for w in wb.worksheets[1:]]
for i, (a, b) in enumerate(rows): put(rm, f'A{20+i}', a); rm[f'A{20+i}'].hyperlink = f"#'{a}'!A1"; rm[f'A{20+i}'].font = F(color='0563C1', underline='single'); rm[f'B{20+i}'] = b; rm[f'B{20+i}'].font = F()
q = 20+len(rows)+1; sec(rm, q, 'Assumptions'); A = ['The whole area inside the SM-118 limits is to be approved, so every check is made at all six corners.', 'Wheel boxes fill with water. Air trapped in them and the volume of the wheels are ignored.', 'Two takeoffs are charged on the customer trip, one at each end. Still air.', 'Cruise loss is 17 kt, the mean of four delivered aluminum amphibious sets (16 to 18).', 'Volumes are to the outside of the skin, as in the SB-12 table.', 'Cross-tube, fairing and ventral fin weights (about 24 lb in all) are estimates. All other float weights come from delivered sets or the gear maker.', 'The 63 deg turnover limit, the GM guide and the one-person righting moment are design guides, not Part 23 figures.', 'Customer airplanes are S/N 41-0230 or later, so SM-118 applies (41-0212 and up).']
for i, t in enumerate(A): rm[f'A{q+1+i}'] = f'{i+1}. {t}'; rm[f'A{q+1+i}'].font = F()
q += len(A)+2; sec(rm, q, 'Code (folder "code")')
for i, t in enumerate(['floatlib.py: float geometry and free-to-trim flotation. vlm.py, tail.py: ventral fin. concept.py: dimensions and all checks. run_results.py: runs everything, about 5 minutes.', 'make_workbook.py, drawings.py, dxfkit.py, make_note.py: write the workbook, the drawings and the note from results.json.']): rm[f'A{q+1+i}'] = t; rm[f'A{q+1+i}'].font = F()
wb.save(OUT)
