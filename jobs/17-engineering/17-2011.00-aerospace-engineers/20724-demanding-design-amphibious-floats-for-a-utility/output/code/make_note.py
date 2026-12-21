"""Concept note, PDF, four pages. Numbers come from the recalculated workbook."""
import sys, json, numpy as np, openpyxl, ezdxf
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from concept import *
from drawings import outline, xf, float_side, rig_side, W42, O, V
XL = sys.argv[1]; OUT = sys.argv[2]
w = openpyxl.load_workbook(XL, data_only=True); g = lambda s, r: w[s][r].value
def find(s_, lab, col='B'):
    for row in w[s_].iter_rows(min_col=1, max_col=1):
        if str(row[0].value or '').startswith(lab): return w[s_][f'{col}{row[0].row}'].value
    raise KeyError(lab)
FR = 'Fuel and range'
D = '/usr/share/fonts/truetype/liberation/LiberationSans-'
for n, f_ in (('A', 'Regular'), ('AB', 'Bold'), ('AI', 'Italic'), ('ABI', 'BoldItalic')): pdfmetrics.registerFont(TTFont(n, D+f_+'.ttf'))
pdfmetrics.registerFontFamily('A', normal='A', bold='AB', italic='AI', boldItalic='ABI')
NAVY = colors.HexColor('#1F3A5F'); GREY = colors.HexColor('#555555')
P = lambda n, **k: ParagraphStyle(n, fontName=k.pop('fontName', 'A'), **k)
H0 = P('h0', fontName='AB', fontSize=19, leading=23, textColor=NAVY, spaceAfter=2); SUB = P('sub', fontSize=9.5, leading=12, textColor=GREY, spaceAfter=8)
H1 = P('h1', fontName='AB', fontSize=13, leading=16, textColor=NAVY, spaceBefore=9, spaceAfter=4); BIG = P('big', fontSize=11, leading=15, spaceAfter=6); B = P('b', fontSize=9.6, leading=12.6, spaceAfter=5)
C_ = P('c', fontSize=8.5, leading=10.4); CB = P('cb', fontName='AB', fontSize=8.5, leading=10.4); CH = P('ch', fontName='AB', fontSize=8.8, leading=11, textColor=colors.white); CAP = P('cap', fontSize=8.5, leading=10.5, textColor=GREY, spaceAfter=6); T11 = P('t11', fontSize=10.3, leading=13)
def picture(path):
    """side view afloat, 3,800 lb, CG at forward limit"""
    src = ezdxf.readfile(IN+'E41_outline_41-00-002F.dxf').modelspace(); r = json.load(open('results.json'))['intact'][0]
    n = Seaplane.n(r['trim'], 0); tf = xf((n[0], n[2]), (STEP(c0), W42(STEP(c0))), (65, 0)); G = lambda a, b: tf(*to_keel(c0, a, b))
    fig, ax = plt.subplots(figsize=(7.0, 3.05)); fill = {0: '#DCE6F0', 1: '#C9D8E6', 2: '#C9D8E6', 4: '#C9D8E6'}; i = 0
    ax.axhspan(-34, 0, color='#CFE3F2', zorder=0)
    for e in src:
        if e.dxf.layer == 'SIDE' and e.dxftype() == 'LWPOLYLINE':
            q = np.array([G(*p) for p in e.get_points('xy')]); ax.fill(*q.T, color=fill[i], zorder=2) if i in fill else None; ax.plot(*q.T, color='#44546A', lw=.8, zorder=3); i += 1
    hull = [tf(x, z) for x, z in O[:, :2]]+[tf(a, b) for a, b in O[::-1, [0, 5]]]; h = np.array(hull+hull[:1]); ax.fill(*h.T, color='#F2F2F2', zorder=4); ax.plot(*h.T, color='k', lw=1.3, zorder=5)
    v_ = np.array([G(*p) for p in V]+[G(*V[0])]); ax.fill(*v_.T, color='#F4C7C3', zorder=4); ax.plot(*v_.T, color='#B00020', lw=1.1, zorder=5)
    for a, b in (((6, 25.5), (6, 1.4)), ((74, 24), (74, 3.8)), ((74, 24), (6, 1.4))): q = np.array([G(*a), G(*b)]); ax.plot(*q.T, color='k', lw=1.8, zorder=4)
    ax.axhline(0, color='#1F6FB2', lw=1, zorder=6)
    an = dict(fontsize=8, color='#222222', arrowprops=dict(arrowstyle='-', color='#777777', lw=.7), zorder=8)
    ax.annotate('New fin under the tail', xy=G(215, 30), xytext=(252, 22), va='center', **an); ax.annotate('Floats 18 ft 8 in long,\n9 watertight compartments each', xy=tf(200, 18), xytext=(196, -22), va='center', **an)
    ax.annotate('Wheels fold up\ninto the floats', xy=tf(40, 6), xytext=(-98, -21), va='center', **an); ax.annotate(f"{r['prop']:.1f} in from propeller\nto water", xy=(G(-44, 11)[0], 10), xytext=(-118, 22), va='center', **an)
    ax.set_aspect('equal'); ax.set_xlim(-125, 335); ax.set_ylim(-34, 152); ax.axis('off'); fig.subplots_adjust(0, 0, 1, 1); fig.savefig(path, dpi=260); plt.close(fig)
c0 = C
def ground_picture(path):
    """left: entering the hangar. right: between the ramp curbs"""
    src = ezdxf.readfile(IN+'E41_outline_41-00-002F.dxf').modelspace(); fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.75), gridspec_kw=dict(width_ratios=[1.0, 1.02]))
    tf = xf((0, 1), (STEP(c0)+10, -16.0), (0, 0)); G = lambda a, b: tf(*to_keel(c0, a, b)); L = dict(color='#44546A', lw=.7)
    for e in src:
        if e.dxf.layer == 'SIDE' and e.dxftype() == 'LWPOLYLINE': a1.plot(*np.array([G(*p) for p in e.get_points('xy')]).T, **L)
        if e.dxf.layer == 'FRONT' and e.dxftype() == 'LWPOLYLINE': a2.plot(*np.array([(p[0]-560, p[1]-to_plane(c0, STEP(c0)+10, -14.5)[1]) for p in e.get_points('xy')]).T, **L)
    h = np.array([tf(x, z) for x, z in O[:, :2]]+[tf(a, b) for a, b in O[::-1, [0, 5]]]+[tf(*O[0, :2])]); a1.fill(*h.T, color='#F2F2F2'); a1.plot(*h.T, color='k', lw=1.1)
    a1.plot(*np.array([G(*p) for p in V]+[G(*V[0])]).T, color='#B00020', lw=1)
    for a, b in (((6, 25.5), (6, 1.4)), ((74, 24), (74, 3.8)), ((74, 24), (6, 1.4))): a1.plot(*np.array([G(*a), G(*b)]).T, color='k', lw=1.4)
    for x, z, r_ in ((STEP(c0)+10, -8.5, 7.5), (c0['nose_x'], -11, 5)): a1.add_patch(plt.Circle(tf(x, z), r_, fill=False, color='k', lw=1.1))
    t = G(216, 113.5); a1.plot([t[0]-25, t[0]+84], [151, 151], color='#8A5A2B', lw=3); a1.axhline(0, color='#8A5A2B', lw=1)
    a1.annotate('', xy=(t[0]+76, 0), xytext=(t[0]+76, 151), arrowprops=dict(arrowstyle='<->', color='#555555', lw=.8)); a1.text(t[0]+80, 75, 'door\n151.0', fontsize=7.5, va='center')
    a1.annotate('', xy=(t[0]+40, 0), xytext=(t[0]+40, t[1]), arrowprops=dict(arrowstyle='<->', color='#555555', lw=.8)); a1.text(t[0]+44, 75, f'fin\n{t[1]:.1f}', fontsize=7.5, va='center')
    a1.set_title('Through the hangar door, empty', fontsize=9, loc='left', fontweight='bold')
    q = O[12]; kz = to_plane(c0, STEP(c0), 0)[1]-to_plane(c0, STEP(c0)+10, -14.5)[1]
    for sg in (-1, 1):
        xc = sg*c0['spacing']/2; p = np.array([(xc+a, kz+b) for a, b in ((0, q[1]), (q[2], q[3]), (q[4], q[5]), (0, q[6]), (-q[4], q[5]), (-q[2], q[3]), (0, q[1]))]); a2.fill(*p.T, color='#F2F2F2'); a2.plot(*p.T, color='k', lw=1.1)
        a2.plot([xc-3, xc-3, xc+3, xc+3], [kz+3, 0, 0, kz+3], color='k', lw=1.1); a2.plot([sg*19, xc-sg*8], [63, 39], color='k', lw=1.4); a2.plot([sg*72, sg*72, sg*80, sg*80], [0, 6, 6, 0], color='#8A5A2B', lw=1.5)
    a2.plot([-44, 44], [39, 39], color='k', lw=1.4); a2.plot([-110, 110], [0, 0], color='#8A5A2B', lw=1)
    for y, x, tx in ((-13, 68, 'floats 136.0'), (-29, 72, 'between curbs 144.0')): a2.annotate('', xy=(-x, y), xytext=(x, y), arrowprops=dict(arrowstyle='<->', color='#555555', lw=.8)); a2.text(0, y, tx, fontsize=7.5, ha='center', va='center', bbox=dict(fc='w', ec='none', pad=1))
    a2.set_title('Up the ramp between the curbs', fontsize=9, loc='left', fontweight='bold')
    a1.set_xlim(-135, 265); a2.set_xlim(-190, 190)
    for a in (a1, a2): a.set_ylim(-38, 162); a.set_aspect('equal'); a.axis('off')
    fig.subplots_adjust(0, 0, 1, .92, wspace=.04); fig.savefig(path, dpi=260); plt.close(fig)
def float_picture(path):
    fig, ax = plt.subplots(figsize=(7.0, 1.75)); f_ = make(c0)[0]; k = lambda x: f_.at(np.array([x]))[0]
    h = np.array([(x, z) for x, z in O[:, :2]]+[(a, b) for a, b in O[::-1, [0, 5]]]+[tuple(O[0, :2])]); ax.fill(*h.T, color='#F2F2F2'); ax.plot(*h.T, color='k', lw=1.2)
    for x0, x1, t in ((c0['nose_x']-11, c0['nose_x']+11, 18), (STEP(c0)+c0['off'], STEP(c0)+c0['off']+34, 15)): ax.fill([x0, x0, x1, x1], [k(x0)[1], t, t, k(x1)[1]], color='#CFE3F2'); ax.plot([x0, x0, x1, x1], [k(x0)[1], t, t, k(x1)[1]], color='#D9822B', lw=1, ls='--')
    b = [0]+c0['bh']+[c0['L']]
    for x in c0['bh']: ax.plot([x, x], [k(x)[1], k(x)[5]], color='#B00020', lw=1.2); ax.text(x, 29.5, f'{x:.1f}', fontsize=7.5, ha='center', color='#B00020')
    for i in range(9): ax.text((b[i]+b[i+1])/2, 22, str(i+1), fontsize=8.5, ha='center', va='center', fontweight='bold')
    for x, z, r_ in ((STEP(c0)+10, -7, 7.5), (c0['nose_x'], -9.5, 5)): ax.add_patch(plt.Circle((x, z), r_, fill=False, color='k', lw=1.1))
    ax.plot([-4, 228], [-14.5, -14.5], color='#8A5A2B', lw=1); ax.plot([118.7, 118.7], [-1, -9], color='#777777', lw=.7); ax.text(116, -10, 'step 118.7', fontsize=7.5, ha='right'); ax.text(0, 29.5, 'bow', fontsize=7.5, ha='center'); ax.text(224, 29.5, '224.0', fontsize=7.5, ha='center')
    ax.set_xlim(-6, 230); ax.set_ylim(-17, 34); ax.set_aspect('equal'); ax.axis('off'); fig.subplots_adjust(0, 0, 1, 1); fig.savefig(path, dpi=260); plt.close(fig)
def tbl(rows, widths, head=True, st=C_, pad=3, hst=CH):
    t = Table([[Paragraph(str(x), hst if head and i == 0 else st) for x in r] for i, r in enumerate(rows)], colWidths=[x*inch for x in widths], repeatRows=1 if head else 0)
    s = [('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#BFC7D0')), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), pad), ('BOTTOMPADDING', (0, 0), (-1, -1), pad), ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5)]
    if head: s.append(('BACKGROUND', (0, 0), (-1, 0), NAVY))
    t.setStyle(TableStyle(s)); return t
def page(cv, d):
    cv.saveState(); cv.setFont('A', 8); cv.setFillColor(GREY); cv.drawString(.8*inch, .5*inch, 'South Branch Float Engineering   |   E-41 amphibious floats, concept note   |   RFC-41-F-002   |   20 March 2026, issue A'); cv.drawRightString(7.7*inch, .5*inch, f'Page {d.page} of 4'); cv.restoreState()
doc = BaseDocTemplate(OUT, pagesize=(8.5*inch, 11*inch), leftMargin=.8*inch, rightMargin=.8*inch, topMargin=.65*inch, bottomMargin=.75*inch, title='E-41 amphibious floats, concept note', author='')
doc.addPageTemplates(PageTemplate(frames=[Frame(.8*inch, .72*inch, 6.9*inch, 9.65*inch, 0, 0, 0, 0)], onPage=page))
v = {k: g(FR, f'B{k}') for k in range(5, 47) if isinstance(g(FR, f'B{k}'), (int, float))}
R4over, R4h, spare, tripW = v[21], v[23], v[13], v[12]; hrs = [(g(FR, f'A{q}'), g(FR, f'D{q}'), g(FR, f'E{q}')) for q in range(30, 34)]
fin = find('Clearances', 'Fin tip above floor'); prop = g('Afloat', 'H12'); heel = g('Two flooded', 'H7'); CnT = g('Yaw stability', 'B27'); We = g('Weights', 'B43'); res = g('Flotation', 'B50')
S = []
# ---------------------------------------------------------------- page 1
S += [Paragraph('The E-41 on floats at Northport Bay', H0), Paragraph('Concept note for the Escanaba Aircraft Company management review, 27 March 2026', SUB)]
S += [Paragraph(f'<b>The E-41 on floats will do Northport Bay\'s work.</b> It will carry the pilot, four passengers and 70 lb of bags from Northport to the island and back without refueling. Each way takes about {v[7]:.0f} minutes. It lands at home with 30 minutes of fuel in the tanks. It rolls up their ramp on its own wheels and goes through their hangar door with {151-fin:.1f} inches over the fin.', BIG)]
S += [Paragraph(f'<b>One requirement cannot be met.</b> You asked for five people, 80 lb of bags and fuel for three hours. That load is {R4over:.0f} lb more than the airframe can take. With five people and 80 lb of bags the airplane can fly for {R4h:.1f} hours, about {v[26]:.0f} nautical miles, and still have its reserve. Northport\'s round trip is 62 nautical miles.', BIG)]
picture('/tmp/e41_pic.png'); S += [Image('/tmp/e41_pic.png', 6.6*inch, 6.6*3.05/7*inch), Paragraph('The E-41 afloat at its maximum weight of 3,800 lb. New fin shown in red.', CAP)]
S += [Paragraph('<b>We recommend changing the three-hour figure, not the airplane.</b> It came from the landplane brochure. Northport told us they would give up fuel before a passenger, because a seat earns $140 each way. The airplane can still fly three hours with two passengers aboard:', BIG)]
t = tbl([['On board, with 80 lb of bags', 'Flying time before reserve', 'Distance, still air']]+[[a, f'{h_:.1f} hours', f'{round(n_, -1) if n_ > 100 else n_:.0f} nautical miles'] for a, h_, n_ in hrs[:3]], [2.6, 2.1, 2.0], st=T11, pad=2.5); S += [t, Spacer(1, 8)]
S += [Paragraph('<b>What Northport will notice.</b> The airplane cruises at about 121 knots, 17 slower than on wheels, which adds two minutes each way to the island. The seats must be filled from the front, with no more than one person in the back row. The island trip leaves only '+f'{spare:.0f} lb to spare, so float weight has to be watched through design.', BIG)]
S += [Paragraph('<b>We need four decisions on 27 March:</b> change the three-hour requirement (R4), accept the seating rule, approve a flight test of the new fin, which is the one result we cannot yet prove, and have your Structures group confirm two points on the float fittings. With those, the hull size, bulkheads and attachment points can be released for tooling.', BIG), PageBreak()]
# ---------------------------------------------------------------- page 2
S += [Paragraph('The RFC, line by line', H1), Paragraph('Every check was made at all six corners of the SM-118 weight and CG limits, because the whole area is to be approved. Inches and pounds.', B)]
ok = '<font color="#1B5E20"><b>Met</b></font>'; no = '<font color="#B00020"><b>Not met</b></font>'; op = '<font color="#B26A00"><b>Open</b></font>'
MX, NS = g('Gear', 'G11'), g('Gear', 'H11'); dm = g('Two flooded', 'H8')
rows = [['No.', 'Subject', 'Result', 'Status'],
 ['R1', 'Floats', 'Twin riveted aluminum floats from the SB-12 lines, 224.0 long, 33.0 beam, 27.0 deep. All factors and the beam loading (1.46 against 1.50) are inside the towing tests.', ok],
 ['R2', 'Regulations', f'Each float has {res*100:.0f}% reserve buoyancy with the wheel boxes counted as flooded; 80% is required. With any two compartments of a float flooded the airplane stays upright and leans {heel:.1f} deg at most, in all 216 cases. The propeller clears the water by {prop:.1f}; 18 is required. Stall is {v[38]:.1f} kt against 61. Spray, water handling and full structure still have to be shown in certification.', ok+' for concept'],
 ['R3', 'Weight', '3,800 lb, as SM-118 allows from S/N 41-0212. There is no room above it.', ok],
 ['R4', 'Useful load', f'Needs {v[19]+.01:,.0f} lb. The airplane has {v[20]:,.0f} lb. <b>Over by {R4over:.0f} lb, or {v[25]:.1f} gal, or {v[24]:.1f} hours.</b> See page 4.', no],
 ['R5', 'Loading', f"Customer trip: inside the limits gear up and down, with {g('Compliance', 'C13'):.1f} to spare at the aft limit. With 80 lb of bags and fuel cut to 3,800 lb: {g('Compliance', 'C14'):.1f} to spare. Pilot alone with full tanks needs no ballast. Rule for the pilot: <b>fill the seat beside the pilot first, never more than one person in the rear row, heaviest people forward.</b>", ok+' with the rule'],
 ['R6', 'Landing gear', f"AG-380. Highest static loads: main {MX:,.0f} of 1,750, nose {NS:.0f} of 620. At the aft limit on the 1 in 9 ramp, nose up, {g('Gear', 'L11')*100:.0f}% of the weight stays on the nose wheels. Turnover angle {g('Gear', 'B16'):.0f} deg; 63 is the usual limit.", ok],
 ['R7', 'Hangar and ramp', f'Fin tip {fin:.1f} above the floor, empty. The door is 151.0 and Northport wants 2.0 of air, so {149-fin:.1f} is left. Floats are 136.0 over the chines; 138.0 fits between the curbs with 3 each side. The spray rails may use the last 2.0.', ok],
 ['R8', 'Directional stability', f'A fixed fin of 9.5 sq ft under the tailcone, on the frames at FS 196 and FS 214. Our estimate is {CnT:.3f} per rad against 0.071 for the landplane. The range of the estimate is {g("Yaw stability", "B28"):.3f} to {g("Yaw stability", "B29"):.3f}, so this is not proven. See page 4.', op],
 ['R9', 'Attachment', f"The four SM-118 fittings and no others. First-look water loads: forward {g('Water loads', 'I23'):,.0f} of 7,900, aft {g('Water loads', 'J23'):,.0f} of 9,400. A cross-tube is needed between the left and right fittings at each station. Two points for Structures, page 4.", ok+' with cross-tubes'],
 ['R10', 'Shipping', '224.0 long. 2.0 kept for tolerance inside the 226 limit.', ok],
 ['R11', 'Doors', f"All struts stay 2.5 below the doors, so they open fully. The deck is {find('Clearances', 'Deck to door sill'):.1f} below the sill. One step at WL 17.0 splits that into two rises of about 14.", ok]]
ground_picture('/tmp/e41_g.png'); S += [tbl(rows, [.42, 1.05, 4.48, .95]), Spacer(1, 12), Image('/tmp/e41_g.png', 6.7*inch, 6.7*2.75/7*inch), Paragraph('At Northport. Inches. The airplane sits 2.5 deg nose up on its wheels.', CAP)]
S += [PageBreak()]
# ---------------------------------------------------------------- page 3
S += [Paragraph('The concept', H1)]
bh = ', '.join(f'{b:g}' if b != 128 else '128.0' for b in c0['bh'])
rows = [['Item', 'Dimension'], ['Hull', '224.0 long, 33.0 beam at the chine, 27.0 deep at the step. Step 118.7 from the bow.'], ['Watertight bulkheads', 'Eight, at '+', '.join(f'{b:.1f}' for b in c0['bh'])+' from the bow. Nine compartments, each within 15% of the mean.'],
        ['Position', 'Step at FS 65.5, keel at WL -23.5. Keel 2.5 deg nose down from the airplane level line. Float centerlines at BL 51.5.'], ['Landing gear', 'Nose box center 27.0 from the bow. Main box front face 2.5 aft of the step. Wheelbase 101.7, track 103.0.'],
        ['Added to the airplane', 'Fin under the tailcone, 9.5 sq ft. Cross-tubes at FS 6 and FS 74. Hydraulic pack under the front seats. Fairings on the old gear fittings. Seating placard.'], ['Empty weight', f'{We:,.0f} lb, which is {g("Weights", "B46"):.0f} lb more than the landplane. CG FS {g("Weights", "C43"):.1f} gear down, FS {g("Weights", "C44"):.1f} gear up.']]
float_picture('/tmp/e41_f.png'); S += [tbl(rows, [1.4, 5.5]), Spacer(1, 8), Image('/tmp/e41_f.png', 6.8*inch, 1.7*inch), Paragraph('One float. Bulkheads in red, inches from the bow. Wheel boxes in blue are open to the water.', CAP)]
S += [Paragraph('What set the size', H1),
 Paragraph('<b>Hull and bulkheads.</b> Flooding set the hull size. A hull of 206 in would meet the 80% buoyancy rule. Even with nine compartments it would roll over if the two end compartments of a float flooded with the CG at a limit. With five or six compartments the largest hull the towing tests allow rolls over as well. Nine compartments in a 224 in hull stay upright in every case. In the worst one, the two bow compartments at 2,900 lb and FS 35.0, '+f'{dm:,.0f} lb ft of righting moment is left. One 190 lb person stepping from the centerline to a float uses {g("Two flooded", "H9"):.0f}.', B),
 Paragraph(f'<b>Height under the airplane.</b> The hangar door pushes the floats up and the propeller pushes them down. With the keel at WL -23.5 there is {149-fin:.1f} to spare at the door and {prop-18:.1f} at the propeller. The rig angle makes this possible. On its wheels the airplane sits 2.5 deg nose up, which lowers the fin by nearly 7. With floats set level it would not fit the door.', B),
 Paragraph('<b>Fore and aft.</b> The step position balances bow flooding at the forward limit against stern flooding at the aft limit. Moving the floats aft also moves the loaded CG aft, and the seating rule has only '+f'{g("Compliance", "C14"):.1f} to spare.', B),
 Paragraph('<b>Weight.</b> We used what our floats weighed when delivered, not what we estimated beforehand. Our estimates have run 7 to 10% light on aluminum amphibious sets. The carbon set was left out.', B),
 Paragraph('Assumptions', H1),
 Paragraph('1. Cruise loss on floats is 17 kt, the mean of our four aluminum amphibious sets (16 to 18).<br/>2. The island trip uses two takeoff allowances of 1.5 gal, one at each end, in still air.<br/>3. Wheel boxes fill completely and the wheels displace nothing.<br/>4. Spray rails stay within 1.0 of the chine. The SB-12 offsets leave them off.<br/>5. Fin, cross-tubes and fairings weigh 24 lb together. This is our estimate.<br/>6. Our records do not give the number of bulkheads in past floats. Nine compartments may add a few pounds.<br/>7. Ramp curb height was not measured. The chines are more than 20 above the ground, so a normal curb clears.', B), PageBreak()]
# ---------------------------------------------------------------- page 4
S += [Paragraph('What has to be settled', H1),
 Paragraph(f'<b>R4, useful load. Change the requirement.</b> As written it needs a takeoff weight of {3800+R4over:,.0f} lb. SM-118 gives 3,800, and the front strut lug goes negative at about 3,835. Lighter floats would not close the gap: hulls in carbon would save about 126 lb, and R1 asks for aluminum. We recommend this wording:', B),
 Paragraph('<i>"Pilot and four passengers at 190 lb each, 80 lb of baggage, and fuel for 0.7 hours at 75 percent power plus a 30 minute reserve. Pilot and two passengers with 80 lb of baggage and fuel for 3.0 hours plus the same reserve. Allow 1.5 gal for start, taxi and takeoff."</i>', P('q', fontSize=9.6, leading=12.6, leftIndent=16, rightIndent=16, spaceAfter=5)),
 Paragraph(f'With three passengers the airplane flies {g(FR, "D31"):.1f} hours, 24 lb short of the three-hour fuel. If five people for three hours has to stay, the airplane needs new front struts and a new weight study before any float tooling is ordered. At Northport, three-hour fuel would mean leaving two passengers behind, or $560 a round trip.', B),
 Paragraph('<b>R8, directional stability. Test the fin early.</b> We have no test data for a fin under this tailcone, or for how much these floats take away. Our middle estimates say the floats cost 0.028 and the fin returns 0.033. At the bad end of both, the airplane would have about 71% of the landplane value. Fly the new fin on an E-41 landplane first and repeat the sideslips of FT-41-22. That measures the fin before there are any floats. The floats are then measured on the first float airplane. If it falls short, the fin can grow forward toward FS 160. It cannot go deeper without touching the ground before the float sterns do. None of this changes the hull tooling.', B),
 Paragraph('<b>R9, fittings. Two points for Structures.</b> First, the struts lean outward, so they squeeze the left and right fittings toward each other with more than the 2,900 lb side limit. We put a tube between the two fork ends at each station, outside the skin, to carry that thrust. Second, SM-118 gives one vertical limit, called down load. Water loads push up on the fittings, and in a bow or stern landing one of them is pulled the other way by up to '+f'{-min(g("Water loads", "I26"), g("Water loads", "J26")):,.0f} lb. Please ask Mr. Abebe to confirm the cross-tubes and the limits in both directions.', B),
 Paragraph(f'<b>Weight control.</b> The island trip leaves {spare:.0f} lb, about {v[14]:.0f} gal or {v[15]:.0f} minutes. Every 6 lb of float growth takes one gallon. We propose a limit of 404 lb for the bare hull pair in the contract. If weight does grow, taking out the second rear seat gives back 12 lb and enforces the seating rule.', B),
 Paragraph('What can be released for tooling', H1),
 Paragraph('Once R4 is changed and Structures has agreed the fittings, these dimensions are fixed: hull length, beam and depth, the eight bulkheads, both wheel boxes, the strut points and the attachment geometry. The fin size and the strut sizes are not fixed and do not hold up the hull.', B)]
rows = [['Decision or action', 'Who', 'When'], ['Change R4 to the wording above', 'Management review', '27 March'], ['Accept the seating rule and its placard. Northport has said seats can be assigned', 'Management review', '27 March'], ['Approve a landplane flight test of the new fin', 'Management review', '27 March'], ['Confirm the cross-tubes and the fitting limits in both directions', 'Escanaba Structures', 'Before tooling'], ['Number and weight of bulkheads, spray rail width, hull weight limit', 'South Branch', 'Before tooling']]
S += [tbl(rows, [4.3, 1.5, 1.1]), Spacer(1, 6), Paragraph('Supporting files: drawings C1 to C3 (PDF and DXF), workbook E41_floats_calculations.xlsx, and the code folder. Sheet names in the workbook match the subjects above.', CAP)]
doc.build(S)
