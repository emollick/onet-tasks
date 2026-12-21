"""E-41 float concept drawings. Reads results.json for waterlines and weights, concept.py for geometry."""
import json, sys, numpy as np, ezdxf
from concept import *
from dxfkit import Sheet, plot
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out/'
c = C; R = json.load(open('results.json')); f, sea = make(c); ST = STEP(c); SP = c['spacing']/2; TH = np.radians(c['rig'])
XM = ST+c['off']+7.5; MB0 = ST+c['off']; MB1 = MB0+34; NX = c['nose_x']; NB0, NB1 = NX-11, NX+11
O = f.off; V = vent_geo(c)['v']
P = lambda x, z: tuple(float(v) for v in to_plane(c, x, z))
def waterplane(i):
    r = R['intact'][i]; n = Seaplane.n(r['trim'], 0); d = r['draft']+np.array([ST, 0, 0])@n
    return lambda x: (d-n[0]*x)/n[2]                 # z of the water surface at x in keel axes
W42, W49 = waterplane(0), waterplane(1)

def outline(s, views=('SIDE', 'TOP', 'FRONT'), tf=lambda x, y: (x, y), skip_gear=True):
    src = ezdxf.readfile(IN+'E41_outline_41-00-002F.dxf').modelspace()
    for e in src:
        if e.dxf.layer not in views: continue
        if e.dxftype() == 'LWPOLYLINE': s.pl([tf(*p) for p in e.get_points('xy')], 'AIRPLANE', e.closed)
        elif e.dxftype() == 'CIRCLE': s.circ(tf(e.dxf.center.x, e.dxf.center.y), e.dxf.radius, 'AIRPLANE', **({'linetype': 'DASHED'} if e.dxf.radius > 20 else {}))

def float_side(s, tf=P, gear='both', detail=True, bh=True):
    keel1 = [tf(x, z) for x, z in O[:13, :2]]; keel2 = [tf(x, z) for x, z in O[13:, :2]]
    deck = [tf(a, b) for a, b in O[:, [0, 5]]]; chine = [tf(a, b) for a, b in O[:, [0, 3]]]
    s.pl(keel1+keel2+deck[::-1], 'FLOAT', True)
    s.pl(chine[:13], 'FLOAT_FINE'); s.pl(chine[13:], 'FLOAT_FINE')
    s.pl([tf(a, b) for a, b in O[:, [0, 6]]], 'FLOAT_FINE')
    k = lambda x: f.at(np.array([x]))[0]
    for (x0, x1, t) in ((MB0, MB1, 15.0), (NB0, NB1, 18.0)):
        s.pl([tf(x0, k(x0)[1]), tf(x0, t), tf(x1, t), tf(x1, k(x1)[1])], 'WHEELBOX')
    if bh:
        for b in c['bh']: s.line(tf(b, k(b)[1]), tf(b, k(b)[6]), 'BULKHEAD')
    if gear in ('both', 'down'):
        m = tf(XM, -7.0); s.circ(m, 7.5, 'GEAR_DOWN'); s.circ(m, 3.0, 'GEAR_DOWN'); s.line(m, tf(XM+13, 9), 'GEAR_DOWN')
        n = tf(NX, -9.5); s.circ(n, 5.0, 'GEAR_DOWN'); s.circ(n, 1.5, 'GEAR_DOWN'); s.line(n, tf(NX-5, 12), 'GEAR_DOWN')
    if gear in ('both', 'up'):
        s.circ(tf(XM+13, 7.5), 7.5, 'GEAR_UP'); s.circ(tf(NX+5, 8.5), 5.0, 'GEAR_UP')

def rig_side(s, tf=lambda a, b: (a, b)):
    dk = lambda fs: to_plane(c, ST+(fs-c['FSs'])/np.cos(TH), f.at(np.array([ST+(fs-c['FSs'])/np.cos(TH)]))[0][5])[1]
    def strut(a, b, w=2.2):
        a, b = np.array(a, float), np.array(b, float); u = (b-a)/np.hypot(*(b-a)); n = np.array([-u[1], u[0]])*w/2
        s.pl([tf(*(a+n)), tf(*(b+n)), tf(*(b-n)), tf(*(a-n))], 'RIGGING', True)
    strut((6, 25.5), (6, dk(6))); strut((74, 24), (74, dk(74))); strut((72.5, 23), (9, dk(9)), 1.6)
    for fs in (6, 74): s.circ(tf(fs, dk(fs)), 1.75, 'RIGGING')
    for p in ((6, 25.5), (74, 24)): s.circ(tf(*p), 1.5, 'RIGGING')
    for p in ((6, 22.6), (74, 21.4)): s.circ(tf(*p), 1.0, 'NEW_ON_AIRPLANE')
    s.pl([tf(*p) for p in V], 'NEW_ON_AIRPLANE', True)
    s.pl([tf(*p) for p in ((45, 17), (61, 17), (61, 16), (45, 16))], 'RIGGING', True); s.line(tf(48, 16), tf(48, dk(48)), 'RIGGING'); s.line(tf(58, 16), tf(58, dk(58)), 'RIGGING')

def sheet1():
    s = Sheet(24, (44, 34), (-178, -640), .16)
    # ---- side
    outline(s); float_side(s); rig_side(s)
    s.line((-100, 52), (285, 52), 'CENTER'); s.text((-98, 55), 'THRUST LINE WL 52.0', .8)
    for wf, lab, i in ((W42, 'WATERLINE, 3,800 LB, CG FS 42.0', 0), (W49, 'WATERLINE, 3,800 LB, CG FS 49.0', 1)):
        a, b = P(-22, wf(-22)), P(265, wf(265)); s.line(a, b, 'WATERLINE'); s.text((b[0]+3, b[1]-1.5+(i*2-1)*1.6), lab, .8)
    a, b = P(-22, -14.5), P(265, -14.5); s.line(a, b, 'GROUND'); s.text((b[0]+3, b[1]-1.5), 'GROUND LINE, 3,800 LB (TIRES 14.5 BELOW KEEL)', .8)
    a, b = P(90, -16.0), P(265, -16.0); s.line(a, b, 'GROUND', linetype='DASHED'); s.text((b[0]+3, b[1]-5.5), 'GROUND LINE, EMPTY (16.0 BELOW KEEL)', .8)
    s.text((90, 152), 'LEFT SIDE VIEW', 1.4, 'C', bold=True); s.text((90, 144), 'AIRPLANE LEVEL.  X = FS, Y = WL', .9, 'C')
    # dims below
    g = -58; bow = P(0, O[0, 1]); stern = P(c['L'], O[-1, 1]); nose = P(NX, -14.5); main = P(XM, -14.5)
    s.h(nose[0], main[0], g, nose[1], main[1], 'WHEELBASE <>'); s.h(bow[0], c['FSs'], g-10, bow[1], c['WLk'], '<> BOW TO STEP'); s.h(c['FSs'], stern[0], g-10, c['WLk'], stern[1])
    s.h(6, 74, g-20, 25.5, 24, 'FITTINGS <>'); s.h(196, 214, g-10, V[1][1], V[1][1], '<>')
    s.h(bow[0], stern[0], g-30, bow[1], stern[1], 'HULL <> LEVEL WITH THE AIRPLANE (224.0 ALONG KEEL)')
    for fs, l, dx in ((-44, 'FS -44.0', 0), (nose[0], f'FS {nose[0]:.1f}', 0), (6, 'FS 6.0', 0), (c['FSs'], f"FS {c['FSs']:.1f}", -2), (74, 'FS 74.0', 0), (main[0], f'FS {main[0]:.1f}', 6), (stern[0], f'FS {stern[0]:.1f}', 0), (196, 'FS 196', 0), (214, 'FS 214', 0)):
        s.text((fs+dx, -102), l, .8, 'C', rot=90)
    s.text((-85, -102), 'STATIONS', .8, 'C')
    xk = to_keel(c, -44, 11)[0]; w = P(xk, W42(xk)); yy = -86
    s.v(w[1], 11, yy, w[0], -44, '<>'); s.text((yy-4, 3), 'PROPELLER TO', .8, 'R'); s.text((yy-4, -3), 'WATER, CG FS 42.0', .8, 'R')
    s.v(c['WLk'], 25.5, -78, c['FSs'], 6, '<>', dimtix=0) if False else s.v(c['WLk'], 25.5, 108, c['FSs'], 74, '<>')
    s.v(0, 113.5, 328, 320, 240, 'FIN TIP WL <>'); s.line((318, 0), (332, 0), 'CENTER')
    s.note(P(ST, 0), (96, -50), [f"STEP: FS {c['FSs']}, WL {c['WLk']}"])
    s.note(P(186, 0), (198, -13), [])
    s.text((200, -12.5), 'KEEL BASELINE 2.5 DEG NOSE DOWN', .85); s.text((200, -18.5), 'FROM AIRPLANE LEVEL LINE', .85)
    s.line(P(-12, 0), P(255, 0), 'CENTER')
    s.note(((V[0][0]+V[2][0])/2+8, 30), (262, 34), ['VENTRAL FIN, NEW', f"{vent_geo(c)['S']:.1f} SQ FT, ON FRAMES", 'FS 196 AND FS 214'])
    s.note((6, 22.6), (-84, 34), ['CROSS-TUBE BETWEEN', 'L AND R PADS, NEW', '(ALSO AT FS 74)'], side='R')
    s.note((60, 17), (118, 14), ['BOARDING STEP WL 17.0'])
    # ---- plan
    y0 = -330; s.line((-110, y0), (285, y0), 'CENTER')
    for sg in (-1, 1):
        yb = y0+sg*SP
        X = lambda x, z: P(x, z)[0]
        for col, zc, lay in ((2, 3, 'FLOAT'), (4, 5, 'FLOAT_FINE')):
            pts = [(X(r[0], r[zc]), yb+r[col]) for r in O]; pts += [(X(r[0], r[zc]), yb-r[col]) for r in O[::-1]]; s.pl(pts, lay, True)
        for x0, x1, hw, t in ((MB0, MB1, 6.25, 15), (NB0, NB1, 4.25, 18)): s.pl([(X(x0, t), yb-hw), (X(x1, t), yb-hw), (X(x1, t), yb+hw), (X(x0, t), yb+hw)], 'WHEELBOX', True)
        for b in c['bh']:
            o = f.at(np.array([b]))[0]; s.line((X(b, 15), yb-o[2]), (X(b, 15), yb+o[2]), 'BULKHEAD')
        s.line((-75, yb), (185, yb), 'CENTER')
        for fs, bl in ((6, 19), (74, 21)): s.circ((fs, y0+sg*bl), 1.5, 'RIGGING'); s.line((fs, y0+sg*bl), (fs, yb-sg*8), 'RIGGING', linetype='DASHED')
    for fs, bl in ((6, 19), (74, 21)):
        for e in (-1.75, 1.75): s.line((fs+e, y0-SP+8), (fs+e, y0+SP-8), 'RIGGING')
        s.line((fs-3.2, y0-bl), (fs-3.2, y0+bl), 'NEW_ON_AIRPLANE')
    s.text((90, -92+560-1030), '', 1)
    s.v(y0-SP, y0+SP, -84, -75, -75, 'FLOAT SPACING <>'); s.v(y0-SP-16.5, y0+SP+16.5, -108, 30, 30, 'OVER CHINES <>'); s.v(-546, -114, -138, 40, 40, 'SPAN <>')
    s.v(y0-69, y0+69, 262, 236, 236, '<>'); s.h(bow[0], stern[0], -568, y0-SP, y0-SP, 'HULL 224.0 ALONG KEEL', dimtix=1)
    s.note((100, y0-66), (140, y0-112), ['FLOATS 33.0 BEAM, 9 WATERTIGHT', 'COMPARTMENTS EACH, SEE SHEET C3'])
    s.text((200, -520), 'PLAN VIEW', 1.4, 'C', bold=True); s.text((200, -528), 'X = FS, Y = BL - 330', .9, 'C')
    # ---- front: sections at the step, forward hull behind, looking aft
    x0 = 560; s.line((x0, -62), (x0, 135), 'CENTER')
    zz = lambda x, z: P(x, z)[1]
    for sg in (-1, 1):
        xc = x0+sg*SP
        o = O[12]; sec = [(0, o[1]), (o[2], o[3]), (o[4], o[5]), (0, o[6]), (-o[4], o[5]), (-o[2], o[3])]
        s.pl([(xc+a, zz(ST, b)) for a, b in sec], 'FLOAT', True)
        for r in (O[3], O[5]):
            s.pl([(xc-r[2], zz(r[0], r[3])), (xc, zz(r[0], r[1])), (xc+r[2], zz(r[0], r[3]))], 'FLOAT_FINE')
        zc = zz(XM, -7); s.pl([(xc-3, zc-7.5), (xc+3, zc-7.5), (xc+3, zc+7.5), (xc-3, zc+7.5)], 'GEAR_DOWN', True)
        zn = zz(NX, -9.5)
        for e in (-4.2, .7): s.pl([(xc+e, zn-5), (xc+e+3.5, zn-5), (xc+e+3.5, zn+5), (xc+e, zn+5)], 'GEAR_UP', True)
        dk = zz(ST-60, 27.5)
        s.pl([(x0+sg*19-1.1, 25.5), (xc-sg*8-1.1, dk), (xc-sg*8+1.1, dk), (x0+sg*19+1.1, 25.5)], 'RIGGING', True)
        s.circ((x0+sg*19, 25.5), 1.5, 'RIGGING')
        s.pl([(x0+sg*26, 17), (x0+sg*36, 17), (x0+sg*36, 16), (x0+sg*26, 16)], 'RIGGING', True)
        s.pl([(x0+sg*(72+v), P(XM, -14.5)[1]+u) for u, v in ((0, 0), (6, 0), (6, 6), (0, 6))], 'HANGAR', True)
    for e in (-1.75, 1.75): s.line((x0-SP+10, dk+e), (x0+SP-10, dk+e), 'RIGGING')
    for e in (-1, 1): s.line((x0-19, 22.6+e), (x0+19, 22.6+e), 'NEW_ON_AIRPLANE')
    s.pl([(x0-1, 51), (x0-1, 19), (x0+1, 19), (x0+1, 51)], 'NEW_ON_AIRPLANE')
    wl = P(ST, W42(ST))[1]; s.line((x0-130, wl), (x0+130, wl), 'WATERLINE'); s.text((x0+134, wl-1.5), 'WATERLINE AT STEP, 3,800 LB', .8)
    gl = P(XM, -14.5)[1]; s.line((x0-130, gl), (x0+130, gl), 'GROUND'); s.text((x0+134, gl-1.5), 'GROUND LINE AT MAIN WHEELS', .8)
    s.h(x0-SP, x0+SP, -60, gl, gl, 'WHEEL TRACK = SPACING <>'); s.h(x0-SP-16.5, x0+SP+16.5, -73, -16, -16, 'OVER CHINES <>'); s.h(x0-72, x0+72, -86, gl, gl, 'RAMP CURBS 144.0 (CUSTOMER)')
    s.v(wl, 11, 400, x0-60, x0, 'PROP TO WATER, SEE SIDE VIEW', dimtix=0) if False else None
    s.h(x0-19, x0+19, 8.5, 25.5, 25.5, '38.0'); 
    s.note((x0+SP-6, 10), (700, 34), ['FORWARD STRUT. PAD AT BL 19.0.', 'AFT PAD AT BL 21.0.'])
    s.text((x0, 152), 'FRONT VIEW, LOOKING AFT', 1.4, 'C', bold=True); s.text((x0, 144), 'X = BL + 560, Y = WL.  FLOAT SECTION AT STEP', .9, 'C')
    # ---- tables
    e = R['empty_up']; i0 = R['intact']
    rows = [('ITEM', 'VALUE'), ('FLOAT LENGTH x BEAM x DEPTH', '224.0 x 33.0 x 27.0'), ('STEP, FROM BOW / AIRPLANE', f"X 118.7 / FS {c['FSs']}, WL {c['WLk']}"), ('KEEL BASELINE TO LEVEL LINE', '2.5 DEG NOSE DOWN'),
            ('FLOAT CENTERLINES', f"BL +/- {SP}"), ('OVER CHINES', '136.0 (138.0 OVER SPRAY RAILS, MAX)'), ('GEAR', 'KISHWAUKEE AG-380'), ('MAXIMUM WEIGHT', '3,800 LB, LAND AND WATER'),
            ('EMPTY WEIGHT, FLOATS FITTED', f"{e['W']:.0f} LB, CG FS {e['fs']:.1f} GEAR UP"), ('PROPELLER TO WATER, WORST CG', f"{min(r['prop'] for r in i0):.1f} (18.0 REQUIRED)"),
            ('FIN TIP ABOVE FLOOR, EMPTY', f"{R['hangar'][0]:.1f} (149.0 ALLOWED)"), ('BUOYANCY, EACH FLOAT, NET OF BOXES', f"{sum(R['comp']):.0f} LB ({sum(R['comp'])/19-100:.0f}% RESERVE)")]
    yb = s.table((330, -122), (33, 33), rows, 'PRINCIPAL DATA', h=1.1)
    rows = [('ADDED TO THE AIRPLANE', 'WHERE'), ('VENTRAL FIN, 9.5 SQ FT, FIXED', 'TAILCONE FRAMES FS 196, 214'), ('CROSS-TUBE BETWEEN L AND R PADS (2)', 'BELOW BELLY AT FS 6 AND FS 74'), ('HYDRAULIC PACK, SELECTOR, LIGHTS', 'UNDER FRONT SEATS, FS 38, WL 33'),
            ('FAIRINGS ON OLD GEAR FITTINGS', 'CABIN BELLY AND FIREWALL'), ('SEATING PLACARD', 'INSTRUMENT PANEL AND REAR ROW')]
    yb2 = s.table((330, yb-22), (35, 31), rows, 'CHANGES TO THE AIRPLANE (SHOWN RED)', h=1.1)
    n = ['1. AIRPLANE OUTLINE FROM 41-00-002 REV F, LANDING GEAR REMOVED. VIEWS USE THE SAME ORIGINS AS THAT FILE.',
         '2. KEEL, WATER AND GROUND LINES ARE INCLINED 2.5 DEG TO THE LEVEL LINE, EXCEPT THAT WATERLINES ALSO CARRY THE STATIC TRIM.',
         '3. CLEARANCES ARE MEASURED NORMAL TO THE WATER OR GROUND. ATTITUDES ON WATER, APRON AND RAMP ARE ON SHEET C2.',
         '4. FLOAT STATION X IS ALONG THE KEEL BASELINE FROM THE BOW. STEP X 118.72 = 0.53 L.',
         '5. STRUT AND SPREADER BAR SIZES ARE INDICATIVE. PAD LOCATIONS ARE PER SM-118 AND ARE FIXED.']
    for i, t in enumerate(n): s.text((330, yb2-24-i*8), t, .95)
    s.text((330, yb2-13), 'NOTES', 1.1, bold=True)
    dk = lambda fs: ST+(fs-c['FSs'])/np.cos(TH)+np.tan(TH)*27.3
    pt = lambda lab, bl, p: (lab, f'{p[0]:.1f}', bl, f'{p[1]:.1f}')
    rows = [('POINT', 'FS', 'BL +/-', 'WL'), ('FORWARD PAD (SM-118)', '6.0', '19.0', '25.5'), ('AFT PAD (SM-118)', '74.0', '21.0', '24.0'), pt('FORWARD STRUT AT DECK', '43.5', P(dk(6), 27.5)), pt('AFT STRUT AT DECK', '43.5', P(dk(74), 26.9)),
            pt('BOW, KEEL', '51.5', P(0, O[0, 1])), pt('STEP, KEEL', '51.5', P(ST, 0)), pt('STERN, KEEL', '51.5', P(c['L'], O[-1, 1])), pt('NOSE AXLE, DOWN', '51.5', P(NX, -9.5)), pt('MAIN AXLE, DOWN', '51.5', P(XM, -7.0)), ('BOARDING STEP', '45.0 TO 61.0', '26 TO 36', '17.0')]
    rows += [(n_, f'{p[0]:.1f}', '0.0', f'{p[1]:.1f}') for n_, p in zip(('VENTRAL FIN ROOT, FORWARD', 'VENTRAL FIN TIP, FORWARD', 'VENTRAL FIN TIP, AFT', 'VENTRAL FIN ROOT, AFT'), V)]
    s.table((330, yb2-80), (28, 12, 11, 11), rows, 'LAYOUT POINTS, AIRPLANE AXES', h=1.0)
    s.frame('GENERAL ARRANGEMENT', 'E-41 ON AMPHIBIOUS FLOATS, SIDE, PLAN AND FRONT', 'C1')
    s.save(OUT+'E41_floats_C1_general_arrangement')

def xf(up, p0, at):
    """map keel axes (x,z) so that 'up' is vertical on the sheet and keel point p0 lands at 'at'"""
    nx, nz = up; tx, tz = nz, -nx
    return lambda x, z: (at[0]+(x-p0[0])*tx+(z-p0[1])*tz, at[1]+(x-p0[0])*nx+(z-p0[1])*nz)

def sheet2():
    s = Sheet(24, (44, 34), (0, 0), .16)
    def plane(tf, gear, title, at, lines):
        g = lambda a, b: tf(*to_keel(c, a, b))
        outline(s, ('SIDE',), g); float_side(s, tf, gear, bh=False); rig_side(s, g)
        s.text(at, title, 1.4, bold=True)
        for i, t in enumerate(lines): s.text((at[0], at[1]-9-i*6.6), t, .9)
        return g
    # A hangar
    gy = 520; tf = xf((0, 1), (XM, -16.0), (215, gy)); h, cl = R['hangar']
    g = plane(tf, 'down', 'A.  ENTERING THE NORTHPORT HANGAR, EMPTY', (40, 770), ['ON ITS OWN WHEELS, TIRES 16.0 BELOW KEEL, KEEL LEVEL.', 'AIRPLANE SITS 2.5 DEG NOSE UP, WHICH LOWERS THE FIN.'])
    s.line((40, gy), (510, gy), 'GROUND'); ft = g(216, 113.5); hd = gy+151
    s.pl([(ft[0]-9, hd), (ft[0]-9, hd+14), (ft[0]+7, hd+14), (ft[0]+7, hd)], 'HANGAR', True); s.text((ft[0]+12, hd+5), 'DOOR HEADER, LOW POINT', .9)
    s.v(gy, ft[1], 445, 440, ft[0]+4, 'FIN TIP <>'); s.v(gy, hd, 480, 440, ft[0]+8, 'CLEAR HEIGHT 151.0 (12 FT 7 IN)')
    s.v(ft[1], hd, ft[0]-40, ft[0]-3, ft[0]-9, '<>', dimtix=0)
    cg = g(R['empty_down']['fs'], R['empty_down']['wl']); s.circ(cg, 3, 'CENTER'); s.text((cg[0]+5, cg[1]-2), 'CG EMPTY', .8)
    s.h(tf(NX, -16)[0], 215, gy-18, gy, gy, 'WHEELBASE <>'); kb = tf(60, 0); s.v(gy, kb[1], 60, 80, kb[0]-30, '16.0')
    # B afloat
    r = R['intact'][0]; n = Seaplane.n(r['trim'], 0); wy = 560; o = np.array([ST, 0, W42(ST)]); tf = xf((n[0], n[2]), (ST, W42(ST)), (735, wy))
    g = plane(tf, 'up', 'B.  AFLOAT, 3,800 LB, CG AT FORWARD LIMIT FS 42.0', (575, 770), [f"TRIM {abs(r['trim']):.1f} DEG NOSE DOWN ON THE KEEL. THIS IS THE WORST CASE FOR THE PROPELLER.", 'GEAR UP.'])
    s.line((560, wy), (1030, wy), 'WATERLINE'); pb = g(-44, 11)
    s.v(wy, pb[1], pb[0]-32, pb[0]-32, pb[0], '<>'); s.text((pb[0]-42, wy-12), '18.0 REQUIRED', .8, 'C')
    st = tf(ST, 0); s.v(st[1], wy, st[0]+118, st[0], st[0]+112, '<>'); s.text((st[0]+126, wy-12), 'DRAFT AT STEP', .85)
    r49 = R['intact'][1]; s.text((575, wy-44), f"CG AT AFT LIMIT FS 49.0: TRIM {r49['trim']:.1f} DEG NOSE UP, PROPELLER TO WATER {r49['prop']:.1f}, STERN DECK {r49['deck']['stern']:.1f} ABOVE WATER.", .9)
    # C on the ramp, side
    rp = np.arctan(1/9); up = (-np.sin(rp), np.cos(rp)); gp = (250, 215); tf = xf(up, (XM, -14.5), gp)
    g = plane(tf, 'down', 'C.  ON THE 1 IN 9 RAMP, NOSE UP, 3,800 LB, CG AT AFT LIMIT FS 49.0', (40, 425), ['THE CG STAYS AHEAD OF THE MAIN WHEELS, SO THE AIRPLANE DOES NOT SIT BACK ON ITS TAIL.'])
    a, b = (gp[0]-205, gp[1]+205*np.tan(rp)), (gp[0]+150, gp[1]-150*np.tan(rp)); s.line(a, b, 'GROUND'); s.text((b[0]-62, b[1]-6), 'RAMP, 6.3 DEG', .9)
    cg = g(49, 47.3); s.circ(cg, 3, 'NEW_ON_AIRPLANE'); s.line(cg, (cg[0], gp[1]-34), 'CENTER'); s.line(gp, (gp[0], gp[1]-34), 'CENTER'); s.text((cg[0]+5, cg[1]+2), 'CG', .9)
    s.h(cg[0], gp[0], gp[1]-30, gp[1]-20, gp[1]-20, '<>', dimtix=0)
    # D ramp section
    x0 = 790; y0 = 250; s.line((x0, y0-25), (x0, y0+156), 'CENTER')
    tz = lambda y: y-P(XM, -14.5)[1]+y0
    outline(s, ('FRONT',), lambda x, y: (x-560+x0, tz(y)))
    zz = lambda x, z: tz(P(x, z)[1])
    for sg in (-1, 1):
        xc = x0+sg*SP; q = O[12]; s.pl([(xc+a, zz(ST, b)) for a, b in ((0, q[1]), (q[2], q[3]), (q[4], q[5]), (0, q[6]), (-q[4], q[5]), (-q[2], q[3]))], 'FLOAT', True)
        zc = zz(XM, -7); s.pl([(xc-3, y0), (xc+3, y0), (xc+3, y0+15), (xc-3, y0+15)], 'GEAR_DOWN', True)
        s.pl([(x0+sg*19, tz(25.5)), (xc-sg*8, zz(ST-60, 27.5))], 'RIGGING')
        s.pl([(x0+sg*72, y0), (x0+sg*72, y0+6), (x0+sg*78, y0+6), (x0+sg*78, y0)], 'HANGAR', True)
    s.line((x0-110, y0), (x0+110, y0), 'GROUND'); dk = zz(ST-60, 27.5); s.line((x0-SP+10, dk), (x0+SP-10, dk), 'RIGGING')
    s.h(x0-72, x0+72, y0-38, y0, y0, 'BETWEEN CURBS 144.0'); s.h(x0-68, x0+68, y0-22, zz(ST, 7), zz(ST, 7), 'OVER CHINES <>')
    s.text((575, 425), 'D.  BETWEEN THE RAMP CURBS, LOOKING AFT', 1.4, bold=True)
    for i, t in enumerate(('4.0 CLEAR EACH SIDE AT THE CHINES, 3.0 REQUIRED.', 'SPRAY RAILS MAY TAKE UP TO 1.0 PER SIDE. CURB HEIGHT NOT GIVEN, SHOWN AS 6 IN.')): s.text((575, 416-i*6.6), t, .9)
    s.frame('ATTITUDES ON WATER, APRON AND RAMP', 'CLEARANCES AT THE CUSTOMER BASE', 'C2')
    s.save(OUT+'E41_floats_C2_attitudes')

def sheet3():
    s = Sheet(8, (44, 34), (-40, -188), .15); L = c['L']; k = lambda x: f.at(np.array([x-1e-6 if abs(x-ST) < .03 else x]))[0]
    I = lambda x, z: (x, z)
    # profile
    float_side(s, I, 'both'); s.line((-10, 0), (L+10, 0), 'CENTER'); s.line((-10, -14.5), (L+10, -14.5), 'GROUND'); s.text((L+12, -14), 'GROUND', .8); s.text((L+12, -16), '3,800 LB', .8); s.text((L+12, -.5), 'KEEL Z 0', .8)
    for wf, t in ((W42, 'CG FS 42.0'), (W49, 'CG FS 49.0')): s.line((-8, wf(-8)), (L+10, wf(L+10)), 'WATERLINE'); s.text((L+12, wf(L+12)-.5), t, .8)
    s.text((0, 49), 'PROFILE', 1.5, bold=True); s.text((18, 49), 'LEFT SIDE, KEEL BASELINE LEVEL.  X FROM BOW, Z FROM KEEL BASELINE', .9)
    b = [0]+c['bh']+[L]
    for i in range(len(b)-1): s.h(b[i], b[i+1], 35, 27 if i else 25, 27 if i < len(b)-2 else 25); s.text(((b[i]+b[i+1])/2, 39.5), f'COMP {i+1}', .85, 'C')
    for i, x in enumerate(c['bh']): s.text((x-.5, 43.4), f'BH{i+1}', .85, 'C', bold=True); s.text((x-.5, 41.6), f'X {x:.1f}', .8, 'C')
    s.h(NB0, NB1, -19.5, 0, 0, 'NOSE BOX <>'); s.h(0, NB0, -19.5, 20, 0); s.h(NX, XM, -24.5, -14.5, -14.5, 'WHEELBASE <>'); s.h(0, NX, -24.5, 20, -14.5)
    s.h(ST, MB0, -19.5, 0, 0, '<>', dimtix=0); s.h(MB0, MB1, -19.5, 0, 0, 'MAIN BOX <>'); s.h(0, ST, -29.5, 20, 0, 'STEP <> (0.53 L)'); s.h(XM, XM+13, -24.5, -14.5, -14.5, '<>')
    s.h(0, L, -34.5, 20, 14.4, 'LENGTH <>')
    s.v(0, O[12, 5], -14, -3, ST, 'DEPTH <> AT STEP'); s.v(-14.5, 0, -7, -7, -7, '<>'); s.v(0, 18, NB1+4, NB1, NB1, '<>'); s.v(0, 15, MB1+4, MB1, MB1, '<>')
    # plan
    py = -72; X = lambda r: r
    for col, lay in ((2, 'FLOAT'), (4, 'FLOAT_FINE')): s.pl([(r[0], py+r[col]) for r in O]+[(r[0], py-r[col]) for r in O[::-1]], lay, True)
    s.line((-8, py), (L+8, py), 'CENTER'); s.line((ST, py-16.5), (ST, py+16.5), 'FLOAT_FINE')
    for x0, x1, hw in ((MB0, MB1, 6.25), (NB0, NB1, 4.25)): s.pl([(x0, py-hw), (x1, py-hw), (x1, py+hw), (x0, py+hw)], 'WHEELBOX', True)
    for x in c['bh']: s.line((x, py-k(x)[2]), (x, py+k(x)[2]), 'BULKHEAD')
    s.v(py-16.5, py+16.5, L+14, 100, 100, 'BEAM <> AT CHINE'); s.v(py-k(ST)[4], py+k(ST)[4], -8, 90, 90, 'DECK <>'); s.v(py-6.25, py+6.25, MB1+6, MB1, MB1, '<>'); s.v(py-4.25, py+4.25, NB1+3.2, NB1, NB1, '<>')
    for fs, bl in ((6, 'FWD'), (74, 'AFT')):
        x = to_keel(c, fs, 0)[0] if False else ST+(fs-c['FSs'])/np.cos(TH)+np.tan(TH)*27.3
        for e in (-1.75, 1.75): s.line((x+e, py-11), (x+e, py+26), 'RIGGING')
        s.text((x, py+27.6), f'{bl} SPREADER BAR AND STRUT, X {x:.1f} (FS {fs}.0)', .85, 'C')
    s.text((0, py+33), 'PLAN', 1.5, bold=True); s.text((12, py+33), 'BOTH FLOATS THE SAME.  SPREADER BARS RUN INBOARD (UP THE SHEET IS INBOARD ON THE LEFT FLOAT)', .9)
    # sections
    sy = -138
    def sec(x, cx, name, box=None, lay='FLOAT'):
        r = k(x); hb = None
        s.pl([(cx-r[4], sy+r[5]), (cx-r[2], sy+r[3]), (cx, sy+r[1]), (cx+r[2], sy+r[3]), (cx+r[4], sy+r[5]), (cx, sy+r[6])], lay, True)
        s.line((cx, sy-3), (cx, sy+32), 'CENTER')
        if box:
            hw, t = box; zb = r[1]+(r[3]-r[1])*hw/r[2]; s.pl([(cx-hw, sy+zb), (cx-hw, sy+t), (cx+hw, sy+t), (cx+hw, sy+zb)], 'WHEELBOX')
            s.h(cx-hw, cx+hw, sy+t+3.2, sy+t, sy+t); s.v(sy, sy+t, cx+r[2]+5, cx+hw, cx+hw)
        s.text((cx, sy-22), name, 1.0, 'C', bold=True); s.text((cx, sy-25), f'X {x:.1f}', .9, 'C'); return r
    r = sec(NX, 10, 'SECTION AT NOSE BOX', (4.25, 18)); s.circ((10, sy-9.5), .6, 'GEAR_DOWN')
    for e in (-4.2, .7): s.pl([(10+e, sy-14.5), (10+e+3.5, sy-14.5), (10+e+3.5, sy-4.5), (10+e, sy-4.5)], 'GEAR_DOWN', True)
    r = sec(ST, 60, 'SECTION AT STEP, FWD FACE'); ra = O[13]; s.pl([(60-ra[2], sy+ra[3]), (60, sy+ra[1]), (60+ra[2], sy+ra[3])], 'FLOAT_FINE', linetype='DASHED')
    s.h(60-16.5, 60+16.5, sy-7, sy+r[3], sy+r[3]); s.h(60-r[4], 60+r[4], sy+34, sy+r[5], sy+r[5]); s.v(sy, sy+r[5], 60+23, 60, 60+r[4]); s.v(sy, sy+r[3], 60-21, 60, 60-16.5); s.note((60-9, sy+3.9), (60-19, sy-12.5), [f"DEADRISE {R['water']['beta']:.1f} DEG"]); s.text((60, sy-17.6), f'STEP HEIGHT {ra[1]:.2f}', .85, 'C')
    r = sec(XM, 110, 'SECTION AT MAIN WHEEL', (6.25, 15)); s.pl([(107, sy-14.5), (113, sy-14.5), (113, sy+.5), (107, sy+.5)], 'GEAR_DOWN', True)
    s.line((-8, sy-14.5), (130, sy-14.5), 'GROUND'); s.line((-8, sy), (132, sy), 'CENTER')
    # body plan
    cx = 168
    for i, r in enumerate(O):
        sg = 1 if i <= 12 else -1
        s.pl([(cx, sy+r[1]), (cx+sg*r[2], sy+r[3]), (cx+sg*r[4], sy+r[5]), (cx, sy+r[6])], 'FLOAT' if i in (12, 13) else 'FLOAT_FINE')
    s.line((cx, sy-3), (cx, sy+33), 'CENTER'); s.text((cx+9, sy-6), 'FORWARD', .85, 'C'); s.text((cx-9, sy-6), 'AFT', .85, 'C')
    s.text((cx, sy-22), 'BODY PLAN', 1.0, 'C', bold=True); s.text((cx, sy-25), 'ALL STATIONS IN THE TABLE', .9, 'C')
    s.text((-8, sy+42), 'SECTIONS', 1.5, bold=True); s.text((12, sy+42), 'SAME SCALE, LOOKING AFT, Y FROM FLOAT CENTERLINE', .9)
    # tables right hand side
    x0 = 254; rows = [('STATION', 'X', 'KEEL Z', 'CHN Y', 'CHN Z', 'DECK Y', 'DECK Z', 'CL Z')]
    for i, r in enumerate(O): rows.append((('BOW' if i == 0 else 'STEP F' if i == 12 else 'STEP A' if i == 13 else 'STERN' if i == len(O)-1 else str(i if i < 13 else i-1)), *[float(v) for v in r]))
    y = s.table((x0, 74), (7.2, 6, 5.8, 6.2, 6.2, 6, 6, 6.2), rows, 'OFFSETS, ONE FLOAT, OUTSIDE OF SKIN')
    s.text((x0, y-2.4), 'SB-12 x 1.120 (X), 1.100 (Y), 1.125 (Z). CHN = CHINE.', .8)
    cv = R['comp']; m = sum(cv)/len(cv)
    rows = [('NO.', 'FROM X', 'TO X', 'NET LB', '% OF MEAN')]+[(f'{i+1}', f'{b[i]:.1f}', f'{b[i+1]:.1f}', f'{cv[i]:.0f}', f'{cv[i]/m*100:.0f}') for i in range(len(cv))]+[('TOTAL', '0.0', f'{L:.1f}', f'{sum(cv):.0f}', '')]
    y = s.table((x0, y-12), (7, 7, 7, 8, 10), rows, 'WATERTIGHT COMPARTMENTS')
    s.text((x0, y-2.4), f'WHEEL BOXES DEDUCTED. 3,420 LB REQUIRED.', .8)
    n = ['NOTES', '1. WHEEL BOXES AND AXLES PER KISHWAUKEE', '    IDS-380 ISSUE 4. OPEN AT HULL BOTTOM, NO DOORS.', '2. BH1 IS 1.5 AFT OF THE NOSE BOX. BH6 MEETS THE', '    MAIN BOX SIDE WALLS AND CLOSES OVER ITS TOP.', '    BH7 IS THE REAR FACE OF THE MAIN BOX.',
         '3. BULKHEADS WATERTIGHT TO THE DECK, NO LIMBER', '    HOLES. STEP AND FWD STRUT FRAMES NOT WATERTIGHT.', '4. SPRAY RAIL FLARE NOT SHOWN, 1.0 MAX PAST CHINE.', '5. 224.0 LEAVES 2.0 INSIDE THE 226 SHIPPING LIMIT.']
    for i, t in enumerate(n): s.text((x0, y-9-i*2.2), t, 1.1 if i == 0 else .82, bold=i == 0)
    s.frame('FLOAT, LINES AND ARRANGEMENT', 'ONE FLOAT, LEFT AND RIGHT ALIKE, FROM SB-12 LINES', 'C3')
    s.save(OUT+'E41_floats_C3_float_lines')

if __name__ == '__main__':
    sheet1(); sheet2(); sheet3()
    plot([(OUT+n+'.dxf', (44, 34)) for n in ('E41_floats_C1_general_arrangement', 'E41_floats_C2_attitudes', 'E41_floats_C3_float_lines')], OUT+'E41_floats_drawings_C1-C3.pdf')
