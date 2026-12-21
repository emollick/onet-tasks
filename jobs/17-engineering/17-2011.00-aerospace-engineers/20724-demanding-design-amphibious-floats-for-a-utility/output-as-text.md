# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## code/build\_all.sh

[Open the file](output/code/build_all.sh) · shell script, 1 KB

```
#!/bin/sh
# Rebuilds everything into ./out . Needs Python 3 (numpy, scipy, ezdxf, openpyxl, matplotlib, reportlab, pymupdf) and LibreOffice.
# E41_INPUTS is the folder with the source files (default ../inputs).
set -e
mkdir -p out
python3 run_results.py "$@"                # about 5 minutes; --keep-damage reuses the flooding cases in results.json
python3 drawings.py out/
python3 make_workbook.py out/raw.xlsx
soffice --headless --convert-to xlsx:"Calc MS Excel 2007 XML" --outdir out/calc out/raw.xlsx
mv out/calc/raw.xlsx out/E41_floats_calculations.xlsx; rm -r out/calc out/raw.xlsx
python3 make_note.py out/E41_floats_calculations.xlsx out/E41_floats_concept_note.pdf
```

## code/concept.py

[Open the file](output/code/concept.py) · Python code, 10 KB

```
"""E-41 amphibious float concept: geometry, weights and CG, flotation, clearances, gear, water loads, directional stability."""
import itertools, json, os
import numpy as np, openpyxl
from floatlib import Float, Seaplane, RHO
from tail import ventral, increment

IN = os.environ.get('E41_INPUTS', '../inputs')+'/'      # folder with the Escanaba and South Branch source files
C = dict(L=224.0, B=33.0, D=27.0, rig=2.5, FSs=65.5, WLk=-23.5, spacing=103.0, off=2.5, nose_x=27.0,
         bh=[39.5, 56.5, 73.5, 90.5, 108.5, 128.0, 155.2, 178.0],
         vent=(177.0, 192.0, 235.0, 238.0, 19.0), mtow=3800.0)
STEP = lambda c: .53*c['L']
CORNERS = [(3800, 42.0), (3800, 49.0), (3600, 40.4), (3600, 49.0), (2900, 35.0), (2900, 49.0)]
def fwdlim(w): return float(np.interp(w, [2900, 3600, 3800], [35, 40.4, 42]))
SEAT = dict(F=(37, 49), M=(68, 49), R=(98, 48.5), BAG=(121, 48), FUEL=(47.5, 83))

# ---- axes: airplane (FS, WL) <-> float keel axes (x from bow, z from keel baseline)
def to_keel(c, fs, wl):
    t = np.radians(c['rig']); dx, dz = fs-c['FSs'], wl-c['WLk']
    return STEP(c)+dx*np.cos(t)+dz*np.sin(t), -dx*np.sin(t)+dz*np.cos(t)
def to_plane(c, x, z):
    t = np.radians(c['rig']); dx = x-STEP(c)
    return c['FSs']+dx*np.cos(t)-z*np.sin(t), c['WLk']+dx*np.sin(t)+z*np.cos(t)

def landplane():
    w = openpyxl.load_workbook(IN+'E41_weight_and_balance_WB-41-31.xlsx')['Empty weight']
    return [(w.cell(r, 1).value, w.cell(r, 2).value, w.cell(r, 3).value, w.cell(r, 4).value) for r in range(5, 26)]
HULL_K = 0.03008          # lb per sq in of L(B+D), mean of the four aluminum amphibious sets as delivered
RIG_W = lambda W: 21.5968+0.0171138*W          # straight line through the same four sets
SYS_W = lambda W: 10.3065+0.00735144*W

def float_items(c, gear):
    L, B, D = c['L'], c['B'], c['D']; u = gear == 'up'; st = STEP(c)
    S = vent_geo(c)['S']
    it = [('Bare hulls, pair', HULL_K*L*(B+D))+to_plane(c, hull_cg(c)[0], hull_cg(c)[1]),
          ('Struts, spreader bars, wires, fork ends', RIG_W(3800), 40.0, 10.0),
          ('Cross-tubes between left and right pads (2)', 6.0, 40.0, 23.5),
          ('Water rudders, pump-outs, cleats, steps', SYS_W(3800))+to_plane(c, .62*L, .8*D),
          ('AG-380 main units (2)', 97.0)+to_plane(c, st+c['off']+7.5+13*u, -6+15*u),
          ('AG-380 nose units (2)', 67.0)+to_plane(c, c['nose_x']+5*u, -5+16*u),
          ('AG-380 hydraulic pack, lines, selector, lights', 27.0, 38.0, 33.0),
          ('Ventral fin and its fittings', 3.0+1.25*S, 209.0, 35.0),
          ('Fairings over landplane gear fittings', 3.0, 40.0, 25.0)]
    return it
def hull_cg(c):
    """centroid of the skin area (bottom, sides, deck) plus transoms ignored"""
    f = Float(c['L'], c['B'], c['D'], 130, 30, boxes=False, ds=4); P = f.hull; Q = np.roll(P, -1, 1)
    l = np.hypot(*(np.moveaxis(Q-P, -1, 0))); m = (P+Q)/2
    g = l*f.w[:, None]; return float((g.sum(1)*f.x).sum()/g.sum()), float((g*m[..., 1]).sum()/g.sum())
def empty(c, gear):
    rows = [r for r in landplane()[:17]]+float_items(c, gear)
    W = sum(r[1] for r in rows); return W, sum(r[1]*r[2] for r in rows)/W, sum(r[1]*r[3] for r in rows)/W, rows
def load(e, F=0, M=0, R=0, bag=0, gal=0, w=190):
    it = [(e[0], e[1], e[2]), (F*w,)+SEAT['F'], (M*w,)+SEAT['M'], (R*w,)+SEAT['R'], (bag,)+SEAT['BAG'], (6*gal,)+SEAT['FUEL']]
    W = sum(i[0] for i in it); return W, sum(i[0]*i[1] for i in it)/W, sum(i[0]*i[2] for i in it)/W

def wl_max(c, W):
    """highest CG WL that can go with a loaded weight W: tanks filled first, rest at seat height, gear up"""
    e = empty(c, 'up'); p = max(0, W-e[0]); f = min(480, max(0, p-190)); s = p-f
    return (e[0]*e[2]+f*83+s*49)/W

def make(c, ds=2.0):
    f = Float(c['L'], c['B'], c['D'], STEP(c)+c['off'], c['nose_x'], c['bh'], ds=ds); return f, Seaplane(f, c['spacing'])

def state(c, f, e):
    """clearances at a floating attitude"""
    n, d = e['n'], e['d']; P = lambda fs, wl, y=0: float(np.array([to_keel(c, fs, wl)[0], y, to_keel(c, fs, wl)[1]])@n-d)
    sp = c['spacing']/2; L = c['L']
    deck = {k: min(float(np.array([x, s*(sp)+0*s, f.at(np.array([x]))[0][5]])@n-d) for s in (-1, 1)) for k, x in (('bow', 0.5), ('step', STEP(c)), ('stern', L-.5))}
    v = c['vent']
    return dict(prop=min(P(-44, 52-41*np.cos(a), 41*np.sin(a)) for a in np.linspace(-.6, .6, 61)), deck=deck,
                vent=P(v[2], v[4]), tip=min(P(60, 87.5, y) for y in (-216, 216)), sill=min(P(54, 30.5, y) for y in (-21, 21)),
                draft=float(d-np.array([STEP(c), 0, 0])@n))

def intact(c):
    f, s = make(c); out = []
    for W, fs in CORNERS:
        x, z = to_keel(c, fs, wl_max(c, W)); e = s.equilibrium(W, np.array([x, 0, z]))
        out.append(dict(W=W, fs=fs, wl=wl_max(c, W), trim=e['trim'], GMt=e['GMt']/12, GMl=e['GMl']/12, **state(c, f, e)))
    return out
def damage(c, corners=CORNERS, reserve=True, ds=3.0, pairs=None):
    f, s = make(c, ds); out = []; N = len(c['bh'])+1
    for W, fs in corners:
        x, z = to_keel(c, fs, wl_max(c, W)); cg = np.array([x, 0, z]); e0 = s.equilibrium(W, cg)
        for p in pairs or itertools.combinations(range(N), 2):
            fl = (p, ()); e = s.equilibrium(W, cg, fl, (e0['trim'], 0))
            r = dict(W=W, fs=fs, pair=tuple(i+1 for i in p), ok=e['ok'], trim=e['trim'], heel=-e['heel'], GM=e['gm'].min()/12)
            if e['ok']:
                r.update(state(c, f, e))
                if reserve:
                    t = e['trim']; best = 0; rng = 0
                    for k in np.arange(1, 31, 1.5):
                        t, a = s.trimmed(W, cg, e['heel']-k, fl, t)
                        if -a < 0 or abs(t) > 25: break
                        best = max(best, -a*W/12); rng = k
                    r.update(rm=best, rng=rng)
            out.append(r)
    return out

def gear(c):
    xm = STEP(c)+c['off']+7.5; b = xm-c['nose_x']; out = []
    for W, fs in CORNERS:
        hi = wl_max(c, W); hs = [hi, 38.0]           # share is worst at the high CG for the mains, at the low CG for the nose
        r = dict(W=W, fs=fs)
        for k, wl in (('hi', hi), ('lo', 38.0)):
            x, z = to_keel(c, fs, wl); n = W*(xm-x)/b; r.update({'nose_'+k: n/2, 'main_'+k: (W-n)/2})
            if k == 'hi': r.update(tip=np.degrees(np.arctan((xm-x)/(z+14.5))), turn=np.degrees(np.arctan(c['spacing']/2/(z+14.5))), h=z+14.5,
                                    ramp_nose=W*((xm-x)-(z+14.5)*np.tan(np.arctan(1/9)))/b/W*100)
        out.append(r)
    return xm, b, out

def hangar(c):
    h = max(to_keel(c, fs, 113.5)[1] for fs in (216, 240))+16.0
    return h, 151-h

def water_loads(c):
    """14 CFR 23.527 and 23.529 at Amendment 23-62. Each float is an equivalent hull carrying half the weight, 23.525(c).
    K1 (Appendix I, Figure 2) is taken as 1.0 for the bow and stern cases, its largest value."""
    Vs = 54*np.sqrt(3800/3600); beta = np.arctan(6.1*c['D']/24/(15*c['B']/30)); n = .012*Vs**2/(np.tan(beta)**(2/3)*1900**(1/3))
    e = empty(c, 'up'); wf = sum(r[1] for r in e[3][17:] if r[0].startswith(('Bare', 'Water', 'AG-380 main', 'AG-380 nose')))/2
    rows = e[3]+[('five people, five seats', 950., 61.2, 48.9), ('bags', 80., 121., 48.), ('fuel', 3800-e[0]-1030, 47.5, 83.)]
    xg = sum(r[1]*r[2] for r in rows)/3800; zg = sum(r[1]*r[3] for r in rows)/3800
    ky = np.sqrt(sum(r[1]*((r[2]-xg)**2+(r[3]-zg)**2) for r in rows)/3800)
    xf, xa = to_keel(c, 6, 25.5)[0], to_keel(c, 74, 24)[0]; st = STEP(c)
    stern_post = c['L']; out = []
    for fs in (42.0, 49.0):
        xc = to_keel(c, fs, 45)[0]
        for nm, x in (('Step', xc), ('Bow', st/5), ('Stern', st+.85*(stern_post-st))):
            b = np.arctan2(*(lambda o: (o[3]-o[1], o[2]))(make(c)[0].at(np.array([x-1e-3]))[0])) if nm != 'Step' else beta
            rx = abs(x-xc)/ky; nn = .012*Vs**2/(np.tan(b)**(2/3)*1900**(1/3))/(1+rx**2)**(2/3); R = nn*1900
            I = wf*(nn+2/3)                            # inertia of the float itself acts against the water load
            xfl = .55*c['L']
            F = (R*(xa-x)-I*(xa-xfl))/(xa-xf); A = R-I-F
            out.append(dict(case=nm, fs=fs, x=x, beta=np.degrees(b), rx=rx, n=nn, R=R, inertia=I, fwd=F, aft=A))
    zsp = to_plane(c, st-60, 27.5)[1]
    return dict(Vs=Vs, beta=np.degrees(beta), n=n, R=n*1900, wf=wf, ky=ky, side=.25*np.tan(beta)*n*1900, xf=xf, xa=xa, cases=out)

def float_yaw(c):
    f = Float(c['L'], c['B'], c['D'], 130, 30, boxes=False, ds=2); A, _ = f._clip(f.hull, 0, 1, 0*f.x+1e4)
    V = (A*f.w).sum(); L = c['L']; deq = np.sqrt(4*A.max()/np.pi); fin = L/deq
    k = 0.91
    x1 = .95; x0 = (.378+.527*x1)*L; m = f.x < x0; S0 = np.interp(x0, f.x, A); xcg = to_keel(c, 49, 45)[0]
    pot = (A*f.w)[m].sum()-S0*(x0-xcg)
    Sb = 176.1*36*1728
    return dict(V=V/1728, fineness=fin, k=k, x0=x0, S0=S0, munk=-2*2*k*V/Sb, body=-2*2*k*pot/Sb)
def vent_geo(c):
    v = ventral(*c['vent']); return dict(v=v, **increment(v))

if __name__ == '__main__':
    c = C; f, s = make(c); cv = f.comp_volumes()*RHO
    print('L,B,D', c['L'], c['B'], c['D'], 'kl,kb,kd', f.kl, f.kb, f.kd, f.kd/f.kb, 'step', STEP(c), 'beam load', 1900/62.4/(c['B']/12)**3)
    print('net lb', cv.sum(), 'reserve', cv.sum()/1900-1, 'comp', np.round(cv/cv.mean(), 3))
    for g in ('down', 'up'):
        e = empty(c, g); print(g, [round(float(x), 2) for x in e[:3]])
    for r in e[3][17:]: print('  ', r[0], [round(float(x), 1) for x in r[1:]])
    print('hangar', hangar(c))
    for r in intact(c): print({k: (round(float(v), 1) if not isinstance(v, dict) else {a: round(b, 1) for a, b in v.items()}) for k, v in r.items()})
    xm, b, g = gear(c); print('main x', xm, 'base', b)
    for r in g: print({k: round(float(v), 1) for k, v in r.items()})
    wl=water_loads(c); print({k:v for k,v in wl.items() if k!='cases'}); [print({k:(v if isinstance(v,str) else round(float(v),2)) for k,v in r.items()}) for r in wl['cases']]; print(float_yaw(c)); print({k: v for k, v in vent_geo(c).items() if k != 'v'})
```

## code/drawings.py

[Open the file](output/code/drawings.py) · Python code, 24 KB

```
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

… (the rest is in the original file)
```

## code/dxfkit.py

[Open the file](output/code/dxfkit.py) · Python code, 8 KB

```
"""Drawing helpers: full size inch model space, sheet frame scaled around it, PDF plotted from the same DXF."""
import ezdxf, numpy as np
from ezdxf.enums import TextEntityAlignment as TA
from ezdxf.addons.drawing import RenderContext, Frontend, layout, pymupdf, config
LAYERS = {  # name: (aci, lineweight 1/100 mm, linetype)
 'AIRPLANE': (8, 25, 'CONTINUOUS'), 'FLOAT': (7, 50, 'CONTINUOUS'), 'FLOAT_FINE': (7, 25, 'CONTINUOUS'), 'BULKHEAD': (1, 35, 'CONTINUOUS'),
 'WHEELBOX': (30, 35, 'DASHED'), 'GEAR_DOWN': (7, 35, 'CONTINUOUS'), 'GEAR_UP': (8, 25, 'DASHED'), 'RIGGING': (7, 35, 'CONTINUOUS'),
 'NEW_ON_AIRPLANE': (1, 50, 'CONTINUOUS'), 'WATERLINE': (5, 35, 'CONTINUOUS'), 'GROUND': (34, 35, 'CONTINUOUS'), 'CENTER': (8, 18, 'CENTER'),
 'DIM': (7, 18, 'CONTINUOUS'), 'TEXT': (7, 18, 'CONTINUOUS'), 'SHEET': (7, 50, 'CONTINUOUS'), 'TABLE': (7, 18, 'CONTINUOUS'), 'HANGAR': (34, 50, 'CONTINUOUS')}
class Sheet:
    def __init__(s, scale, size=(44, 34), origin=(0, 0), th=.15):
        s.k = scale; s.size = size; s.o = origin; s.doc = ezdxf.new('R2018', setup=True); s.doc.header['$INSUNITS'] = 1; s.doc.header['$MEASUREMENT'] = 0
        s.doc.header['$LTSCALE'] = scale*.35
        s.m = s.doc.modelspace(); s.th = th*scale
        for n, (c, lw, lt) in LAYERS.items(): s.doc.layers.add(n, color=c, lineweight=lw, linetype=lt if lt == 'CONTINUOUS' else lt)
        s.doc.styles.add('SB', font='arial.ttf'); s.doc.styles.add('SBB', font='arialbd.ttf')
        d = s.doc.dimstyles.add('SB'); d.dxf.dimtxt = s.th*.95; d.dxf.dimasz = s.th*.9; d.dxf.dimexo = s.th*.5; d.dxf.dimexe = s.th*.5
        d.dxf.dimgap = s.th*.35; d.dxf.dimdec = 1; d.dxf.dimtad = 0; d.dxf.dimtih = 0; d.dxf.dimtoh = 0; d.dxf.dimlfac = 1; d.dxf.dimscale = 1; d.dxf.dimtxsty = 'SB'
        d.dxf.dimzin = 0; d.dxf.dimdsep = 46; d.dxf.dimlunit = 2; d.dxf.dimclrd = 8; d.dxf.dimclre = 8; d.dxf.dimclrt = 7; d.dxf.dimtix = 1
    def pl(s, pts, layer, close=False, **k): return s.m.add_lwpolyline([(float(a), float(b)) for a, b in pts], close=close, dxfattribs=dict(layer=layer, **k))
    def line(s, a, b, layer, **k): return s.m.add_line((float(a[0]), float(a[1])), (float(b[0]), float(b[1])), dxfattribs=dict(layer=layer, **k))
    def circ(s, c, r, layer, **k): return s.m.add_circle((float(c[0]), float(c[1])), r, dxfattribs=dict(layer=layer, **k))
    def text(s, p, t, h=1.0, al='L', rot=0, bold=False, layer='TEXT', **k):
        e = s.m.add_text(t, height=s.th*h, rotation=rot, dxfattribs=dict(layer=layer, style='SBB' if bold else 'SB', **k))
        e.set_placement((float(p[0]), float(p[1])), align={'L': TA.LEFT, 'C': TA.MIDDLE_CENTER, 'R': TA.RIGHT, 'ML': TA.MIDDLE_LEFT}[al]); return e
    def h(s, x1, x2, y, y1=None, y2=None, t='<>', **o):
        d = s.m.add_linear_dim(base=(0, float(y)), p1=(float(x1), float(y if y1 is None else y1)), p2=(float(x2), float(y if y2 is None else y2)), dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def v(s, y1, y2, x, x1=None, x2=None, t='<>', **o):
        d = s.m.add_linear_dim(base=(float(x), 0), p1=(float(x if x1 is None else x1), float(y1)), p2=(float(x if x2 is None else x2), float(y2)), angle=90, dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def al(s, p1, p2, dist=0, t='<>', **o):
        d = s.m.add_aligned_dim(p1=(float(p1[0]), float(p1[1])), p2=(float(p2[0]), float(p2[1])), distance=dist, dimstyle='SB', text=t, override=o, dxfattribs=dict(layer='DIM')); d.render(); return d
    def note(s, p, q, lines, h=.9, side='L'):
        """leader from p (arrow end) to q, text at q"""
        p = np.array(p, float); q = np.array(q, float); u = (p-q)/np.hypot(*(p-q)); n = np.array([-u[1], u[0]]); a = s.th*.8
        s.line(p, q, 'DIM', color=8); s.m.add_solid([p, p-u*a+n*a*.22, p-u*a-n*a*.22], dxfattribs=dict(layer='DIM', color=8))
        lines = [lines] if isinstance(lines, str) else lines; g = s.th*.45*(1 if side == 'L' else -1)
        for i, t in enumerate(lines): s.text((q[0]+g, q[1]-s.th*.4-i*s.th*1.45*h), t, h, 'L' if side == 'L' else 'R')
    def table(s, p, cols, rows, title=None, h=.85, rh=1.75, head=1):
        """cols: widths in text heights"""
        x0, y = p; H = s.th*rh*h; W = [c*s.th*h for c in cols]; tw = sum(W)
        if title: s.text((x0, y+H*.35), title, 1.1, bold=True)
        n = len(rows)
        for i in range(n+1):
            s.line((x0, y-i*H), (x0+tw, y-i*H), 'TABLE')
        x = x0
        for w in [0]+W:
            x += w; s.line((x, y), (x, y-n*H), 'TABLE')
        for i, r in enumerate(rows):
            x = x0
            for j, (c, w) in enumerate(zip(r, W)):
                num = not (i < head or j == 0) or (isinstance(c, (int, float)))
                t = c if isinstance(c, str) else f'{c:.2f}' if isinstance(c, float) else str(c)
                left = j == 0 or (isinstance(c, str) and len(c) > 12)
                yy = y-(i+.5)*H
                if left and i >= head: s.text((x+s.th*h*.4, yy), t, h, 'ML', bold=i < head)
                else: s.text((x+w/2, yy), t, h, 'C', bold=i < head)
                x += w
        return y-n*H
    def frame(s, title, sub, num, rows=(), notes=(), notes_at=None, note_w=None):
        k = s.k; ox, oy = s.o; w, hh = s.size; m = .5
        P = lambda x, y: (ox+x*k, oy+y*k)
        s.pl([P(0, 0), P(w, 0), P(w, hh), P(0, hh)], 'SHEET', True, color=9, lineweight=5); s.pl([P(m, m), P(w-m, m), P(w-m, hh-m), P(m, hh-m)], 'SHEET', True)
        tw, tt = 11.0, 3.3; x0 = w-m-tw
        s.pl([P(x0, m), P(x0, m+tt), P(w-m, m+tt)], 'SHEET')
        for y in (.65, 1.3, 2.35): s.line(P(x0, m+y), P(w-m, m+y), 'SHEET', lineweight=25)
        tx = lambda x, y, t, h, b=False: s.m.add_text(t, height=h*k, dxfattribs=dict(layer='TEXT', style='SBB' if b else 'SB')).set_placement(P(x0+x, m+y), align=TA.LEFT)
        tx(.15, 2.95, 'SOUTH BRANCH FLOAT ENGINEERING', .19, True); tx(.15, 2.52, 'E-41 AMPHIBIOUS FLOATS, CONCEPT FOR ESCANABA AIRCRAFT COMPANY, RFC-41-F-002', .12)
        tx(.15, 1.87, title, .25, True); tx(.15, 1.45, sub, .13)
        tx(.15, .97, f'SCALE 1:{k:g} ON {w} x {hh} IN SHEET', .13); tx(5.2, .97, 'INCHES, MODEL SPACE FULL SIZE', .13); tx(.15, .74, 'CONCEPT, NOT FOR MANUFACTURE', .12)
        tx(5.2, .74, '20 MARCH 2026, ISSUE A', .12)
        s.line(P(x0+5.05, m), P(x0+5.05, m+1.3), 'SHEET', lineweight=25); s.line(P(x0+8.2, m), P(x0+8.2, m+.65), 'SHEET', lineweight=25)
        tx(.15, .25, 'PREPARED:', .12); tx(5.2, .25, 'CHECKED:', .12); tx(8.35, .22, num, .22, True)
    def save(s, stem):
        s.doc.header['$EXTMIN'] = (s.o[0], s.o[1], 0); s.doc.header['$EXTMAX'] = (s.o[0]+s.size[0]*s.k, s.o[1]+s.size[1]*s.k, 0)
        s.doc.set_modelspace_vport(height=s.size[1]*s.k*1.02, center=(s.o[0]+s.size[0]*s.k/2, s.o[1]+s.size[1]*s.k/2))
        a = s.doc.audit(); assert not a.errors, a.errors[:3]
        s.doc.saveas(stem+'.dxf')
def plot(docs, out, page=None):
    """plot DXF files (path, size) to a multi page PDF"""
    import pymupdf as mu
    res = mu.open()
    for path, size in docs:
        doc = ezdxf.readfile(path)
        for n, f_ in (('SB', 'LiberationSans-Regular.ttf'), ('SBB', 'LiberationSans-Bold.ttf')): doc.styles.get(n).dxf.font = f_      # same widths as Arial
        be = pymupdf.PyMuPdfBackend(); ctx = RenderContext(doc)
        cfg = config.Configuration(background_policy=config.BackgroundPolicy.WHITE, color_policy=config.ColorPolicy.COLOR, lineweight_scaling=1.0, min_lineweight=.15)
        Frontend(ctx, be, config=cfg).draw_layout(doc.modelspace())
        pg = layout.Page(size[0], size[1], layout.Units.inch, margins=layout.Margins.all(0))
        res.insert_pdf(mu.open('pdf', be.get_pdf_bytes(pg, settings=layout.Settings(fit_page=True, scale=1))))
    res.set_metadata(dict(title='E-41 amphibious floats, concept drawings', author='', creator='', producer='')); res.save(out, deflate=True, garbage=3)
```

## code/floatlib.py

[Open the file](output/code/floatlib.py) · Python code, 9 KB

```
"""SB float geometry and free-to-trim hydrostatics. Units: inch, lb, degree.
Float axes: X aft from bow, Y from float centerline, Z up from keel baseline."""
import numpy as np
from scipy.optimize import brentq

RHO = 62.4/1728.0      # fresh water, lb/cu in (62.4 lb/cu ft is the figure on the SB-12 Scaling sheet)
PL, PB, PD, PSTEP = 200.0, 30.0, 24.0, 106.0
PARENT = np.array([   # X, keel Z, chine Y, chine Z, deck edge Y, deck edge Z, deck center Z
 [0,20.2,1.6,20.9,1.6,22.4,22.6],[5,14.8,5.4,18.6,4.6,23,23.4],[10,11.2,7.8,16.7,6.7,23.5,24.1],
 [20,6.5,10.8,13.6,9.3,24.1,25],[30,3.5,12.7,11.3,10.9,24.4,25.5],[40,1.7,13.9,9.5,12,24.5,25.7],
 [50,0.7,14.6,8.1,12.6,24.5,25.7],[60,0.2,15,7.2,12.9,24.4,25.6],[70,0,15,6.7,12.9,24.3,25.5],
 [80,0,15,6.4,12.9,24.2,25.4],[90,0,15,6.2,12.9,24.1,25.3],[100,0,15,6.1,12.9,24,25.2],
 [106,0,15,6.1,12.9,24,25.2],[106,1.5,15,7.6,12.9,24,25.2],[120,3.2,15,9.2,12.9,23.9,25.1],
 [130,4.4,14.8,10.2,12.7,23.7,24.9],[140,5.6,14.4,11.2,12.4,23.5,24.7],[150,6.8,13.7,12.1,11.8,23.2,24.4],
 [160,8,12.6,12.8,10.9,22.9,24],[170,9.2,11.1,13.4,9.7,22.6,23.5],[180,10.4,9,13.9,8,22.3,23],
 [190,11.6,6,14.2,5.5,22,22.5],[200,12.8,1.8,14.4,1.8,21.7,21.9]], float)
STEP_ROW = 12          # forward face of step; row 13 is the aft face


class Float:
    def __init__(s, L, B, D, main_x0, nose_xc, bulkheads=(), boxes=True, ds=1.0,
                 main=(34.0, 12.5, 15.0), nose=(22.0, 8.5, 18.0)):
        s.L, s.B, s.D = L, B, D
        s.kl, s.kb, s.kd = L/PL, B/PB, D/PD
        s.step = PSTEP*s.kl
        s.off = PARENT*np.array([s.kl, s.kd, s.kb, s.kd, s.kb, s.kd, s.kd])
        s.main_x0, s.nose_xc = main_x0, nose_xc
        s.boxes = []
        if boxes:
            s.boxes = [(main_x0, main_x0+main[0], main[1]/2, main[2]),
                       (nose_xc-nose[0]/2, nose_xc+nose[0]/2, nose[1]/2, nose[2])]
        s.bh = list(bulkheads)
        s._slices(ds)

    def at(s, x):
        """offsets at x (aft face at the step itself)"""
        o = s.off
        i = np.searchsorted(o[:, 0], x, side='right')-1
        i = np.clip(i, 0, len(o)-2)
        t = (x-o[i, 0])/(o[i+1, 0]-o[i, 0])
        return o[i]+(o[i+1]-o[i])*np.asarray(t)[..., None]

    def _slices(s, ds):
        brk = set(np.round(s.off[:, 0], 6)) | set(s.bh)
        for b in s.boxes: brk |= {b[0], b[1]}
        brk = sorted(brk)
        g = []
        a = 1/np.sqrt(3)                      # 2 point Gauss in each slice: exact for the quadratic section area
        for x0, x1 in zip(brk[:-1], brk[1:]):
            n = max(1, int(np.ceil((x1-x0)/(2*ds)))); h = (x1-x0)/n
            for k in range(n):
                m = x0+(k+.5)*h
                g += [(m-a*h/2, h/2), (m+a*h/2, h/2)]
        g = np.array(g); s.x, s.w = g[:, 0], g[:, 1]
        o = s.at(s.x); zk, yc, zc, ye, ze, zd = o[:, 1:].T
        z0 = 0*zk
        s.hull = np.stack([np.stack([z0, zk], -1), np.stack([yc, zc], -1), np.stack([ye, ze], -1), np.stack([z0, zd], -1),
                           np.stack([-ye, ze], -1), np.stack([-yc, zc], -1)], 1)
        s.vmask = np.zeros(len(s.x), bool)
        s.void = np.zeros((len(s.x), 6, 2))
        for (a0, a1, hw, zt) in s.boxes:
            m = (s.x > a0) & (s.x < a1); s.vmask |= m
            zb = zk+(zc-zk)*hw/yc
            P = np.stack([np.stack([z0, zk], -1), np.stack([z0+hw, zb], -1), np.stack([z0+hw, z0+zt], -1), np.stack([z0, z0+zt], -1),
                          np.stack([z0-hw, z0+zt], -1), np.stack([z0-hw, zb], -1)], 1)
            s.void[m] = P[m]
        s.comp = np.searchsorted(np.array(s.bh), s.x)

    @staticmethod
    def _clip(P, ny, nz, c):
        """area and first moments (y,z) of polygons P (n,k,2) below the line ny*y+nz*z=c (c: n)"""
        q = ny*ny+nz*nz
        ref = np.stack([ny*c/q, nz*c/q], -1)[:, None, :]
        A = P-ref; B = np.roll(P, -1, 1)-ref
        sa = A@np.array([ny, nz]); sb = B@np.array([ny, nz])
        den = np.where(np.abs(sa-sb) < 1e-12, 1.0, sa-sb)
        t = np.clip(sa/den, 0, 1)[..., None]
        X = A+(B-A)*t
        a = np.where((sa > 0)[..., None], X, A); b = np.where((sb > 0)[..., None], X, B)
        out = (sa > 0) & (sb > 0)
        cr = a[..., 0]*b[..., 1]-a[..., 1]*b[..., 0]; cr = np.where(out, 0, cr)/2
        ar = cr.sum(1)
        m = (cr[..., None]*(a+b)/3).sum(1)+ar[:, None]*ref[:, 0, :]
        return ar, m

    def volume(s, nx, ny, nz, d, flooded=()):
        """volume and first moments about float axes below plane n.r=d"""
        c = d-nx*s.x
        A, M = s._clip(s.hull, ny, nz, c)
        if s.vmask.any():
            k = s.vmask
            a2, m2 = s._clip(s.void[k], ny, nz, c[k])
            A = A.copy(); M = M.copy(); A[k] -= a2; M[k] -= m2
        w = s.w
        if len(flooded): w = np.where(np.isin(s.comp, list(flooded)), 0, w)
        V = (A*w).sum()
        return V, np.array([(A*w*s.x).sum(), (M[:, 0]*w).sum(), (M[:, 1]*w).sum()])

    def gross(s):
        V, _ = s.volume(0, 0, 1, 1e4); return V

    def comp_volumes(s):
        A, _ = s._clip(s.hull, 0, 1, 0*s.x+1e4)
        if s.vmask.any():
            a2, _ = s._clip(s.void[s.vmask], 0, 1, 0*s.x[s.vmask]+1e4); A = A.copy(); A[s.vmask] -= a2
        return np.array([(A*s.w)[s.comp == i].sum() for i in range(len(s.bh)+1)])


class Seaplane:
    """two floats at y=+/-sp/2. CG given in float axes (X from bow, Y from airplane centerline, Z from keel baseline)"""
    def __init__(s, fl, spacing): s.f, s.sp = fl, spacing

    def disp(s, n, d, flood=((), ())):
        V = 0; M = np.zeros(3)
        for side, fc in zip((-1, 1), flood):
            y0 = side*s.sp/2
            v, m = s.f.volume(n[0], n[1], n[2], d-n[1]*y0, fc)
            V += v; M += m+np.array([0, v*y0, 0])
        return V, M

    @staticmethod
    def n(trim, heel):
        """up vector in float axes. trim + bow up, heel + right (+Y) side down; deg"""
        t, h = np.radians(trim), np.radians(heel)
        return np.array([-np.sin(t), -np.sin(h)*np.cos(t), np.cos(h)*np.cos(t)])

    def level(s, W, trim, heel, flood=((), ()), d0=None):
        """waterplane height d that floats weight W at a given attitude: safeguarded secant/bisection"""
        n = s.n(trim, heel); V0 = W/RHO
        lo, hi = (d0-6, d0+6) if d0 is not None else (-60., 120.)
        f = lambda d: s.disp(n, d, flood)[0]-V0
        a, b = f(lo), f(hi)
        while a > 0: lo -= 40; a = f(lo)
        while b < 0:
            hi += 40; b = f(hi)
            if hi > 400: return None
        d = brentq(f, lo, hi, xtol=1e-5, rtol=1e-12)
        V, M = s.disp(n, d, flood)
        return n, d, M/V

    @staticmethod
    def dn(trim, heel):
        t, h = np.radians(trim), np.radians(heel)
        return (np.array([-np.cos(t), np.sin(h)*np.sin(t), -np.cos(h)*np.sin(t)]),
                np.array([0, -np.cos(h)*np.cos(t), -np.sin(h)*np.cos(t)]))

    def grad(s, p, W, cg, flood, d0=None):
        """arm of the weight/buoyancy couple about the trim and heel axes, in. This is the exact gradient per radian of the
        height of the CG above the center of buoyancy at constant displacement."""
        r = s.level(W, p[0], p[1], flood, d0); n, d, cb = r
        a, b = s.dn(*p); v = np.asarray(cg)-cb
        return np.array([v@a, v@b]), d, r

    def equilibrium(s, W, cg, flood=((), ()), start=(0., 0.), cap=2.0, tol=1e-4, nmax=150):
        """Follow the attitude downhill from 'start' to the first stable attitude (minimum potential energy at constant
        displacement). Newton steps, each capped at 'cap' degrees, so it cannot jump over a barrier."""
        p = np.array(start, float); e = 0.05; R = np.pi/180; ok = False; d = None
        for it in range(nmax):
            G, d, r = s.grad(p, W, cg, flood, d)
            ga = s.grad(p+[e, 0], W, cg, flood, d)[0]; gb = s.grad(p+[0, e], W, cg, flood, d)[0]
            H = np.column_stack([ga-G, gb-G])/(e*R); H = (H+H.T)/2
            ev, Q = np.linalg.eigh(H)
            step = -(Q@((Q.T@G)/np.maximum(np.abs(ev), 1.0)))/R
            k = np.abs(step).max()
            if k > cap: step *= cap/k
            if k < tol:
                ok = ev.min() > 0; break
            p = p+step
            if abs(p[1]) > 60 or abs(p[0]) > 45: break
        n, d, cb = r
        return dict(ok=bool(ok), trim=float(p[0]), heel=float(p[1]), n=n, d=d, cb=cb, gm=ev, GMt=H[1, 1], GMl=H[0, 0])

    def trimmed(s, W, cg, heel, flood, start):
        """fixed heel, free to trim: returns trim and righting arm in heel (in). + means it wants to heel further (+Y down) is
        negative here: value = d(height)/d(heel), so at heel beyond equilibrium a same-sign value is restoring."""
        t = start; e = 0.05; R = np.pi/180; d = None
        for _ in range(60):
            g, d, _r = s.grad((t, heel), W, cg, flood, d); g2 = s.grad((t+e, heel), W, cg, flood, d)[0]
            k = max(abs(g2[0]-g[0])/(e*R), 1.0); dt = np.clip(-g[0]/k/R, -2, 2)
            if abs(dt) < 1e-3: break
            t += dt
        return t, g[1]
```

## code/make\_note.py

[Open the file](output/code/make_note.py) · Python code, 23 KB

```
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

… (the rest is in the original file)
```

## code/make\_workbook.py

[Open the file](output/code/make_workbook.py) · Python code, 54 KB

```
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

… (the rest is in the original file)
```

## code/results.json

[Open the file](output/code/results.json) · JSON data, 114 KB

```
{
 "config": {
  "L": 224.0,
  "B": 33.0,
  "D": 27.0,
  "rig": 2.5,
  "FSs": 65.5,
  "WLk": -23.5,
  "spacing": 103.0,
  "off": 2.5,
  "nose_x": 27.0,
  "bh": [
   39.5,
   56.5,
   73.5,
   90.5,
   108.5,
   128.0,
   155.2,
   178.0
  ],
  "vent": [
   177.0,
   192.0,
   235.0,
   238.0,
   19.0
  ],
  "mtow": 3800.0
 },
 "step": 118.72,
 "kl": 1.12,
 "kb": 1.1,
 "kd": 1.125,
 "comp": [
  366.4823747815533,
  398.8413492284496,
  449.47219418998475,
  461.13986305664287,
  488.8385413183612,
  470.4989451207547,
  477.5824099319922,
  382.44292049459125,
  367.2795711862264
 ],
 "gross_noboxes": 4081.782204500001,
 "parent": 2945.0088055555616,
 "empty_down": {
  "W": 2649.305352972222,
  "fs": 41.00833362484399,
  "wl": 39.454622115653784,
  "items": [
   [
    "Wing panels, L & R, with ailerons and flaps",
    386.4,
    54.1,
    84.5
   ],
   [
    "Wing struts and fairings, L & R",
    39.2,
    44.8,
    55
   ],
   [
    "Fuselage shell, cabin structure, doors",
    359.8,
    60.6,
    47.5
   ],
   [
    "Tailcone (FS 142 to FS 236)",
    44.6,
    181,
    50
   ],
   [
    "Horizontal tail and elevator",
    47.3,
    221.5,
    57
   ],
   [
    "Fin and rudder",
    29.7,
    222,
    84
   ],
   [
    "Engine, 300 hp, dry, with accessories",
    478.5,
    -19,
    50.5
   ],
   [
    "Engine mount, baffles, exhaust, cowling",
    92.6,
    -16,
    48
   ],
   [
    "Propeller, three-blade 82 in, and spinner",
    80.6,
    -44,
    52
   ],
   [
    "Oil, 11 qt",
    20.6,
    -15,
    42
   ],
   [
    "Battery, box and cables",
    34.6,
    -4,
    40
   ],
   [
    "Electrical, avionics and panel",
    78.5,
    18.5,
    55.5
   ],
   [
    "Flight controls",
    33,
    64,
    50
   ],
   [
    "Fuel system, with 3 gal unusable",
    44.7,
    49,
    82
   ],
   [
    "Cabin interior and soundproofing",
    46.2,
    64,
    43
   ],
   [
    "Seats, six",
    72.6,
    66,
    39
   ],
   [
    "Exterior paint",
    16.4,
    84,
    57
   ],
   [
    "Bare hulls, pair",
    404.2752,
    54.208870837153995,
    -6.735334068013142
   ],
   [
    "Struts, spreader bars, wires, fork ends",
    86.62924,
    40.0,
    10.0
   ],
   [
    "Cross-tubes between left and right pads (2)",
    6.0,
    40.0,
    23.5
   ],
   [
    "Water rudders, pump-outs, cleats, steps",
    38.241972000000004,
    84.698633379999,
    -1.041191564546697
   ],
   [
    "AG-380 main units (2)",
    97.0,
    75.7521985400106,
    -29.058095455837787
   ],
   [
    "AG-380 nose units (2)",
    67.0,
    -25.914605946661315,
    -32.496011317057906
   ],
   [
    "AG-380 hydraulic pack, lines, selector, lights",
    27.0,
    38.0,
    33.0
   ],
   [
    "Ventral fin and its fittings",
    14.858940972222218,
    209.0,
    35.0
   ],
   [
    "Fairings over landplane gear fittings",
    3.0,
    40.0,
    25.0
   ]
  ]
 },
 "empty_up": {
  "W": 2649.305352972222,
  "fs": 41.56857662141186,
  "wl": 40.43382649285478,
  "items": [
   [
    "Wing panels, L & R, with ailerons and flaps",
    386.4,
    54.1,
    84.5
   ],
   [
    "Wing struts and fairings, L & R",
    39.2,
    44.8,
    55
   ],
   [
    "Fuselage shell, cabin structure, doors",
    359.8,
    60.6,
    47.5
   ],
   [
    "Tailcone (FS 142 to FS 236)",
    44.6,
    181,
    50
   ],
   [
    "Horizontal tail and elevator",
    47.3,
    221.5,
    57
   ],
   [
    "Fin and rudder",
    29.7,
    222,
    84
   ],
   [
    "Engine, 300 hp, dry, with accessories",
    478.5,
    -19,
    50.5
   ],
   [
    "Engine mount, baffles, exhaust, cowling",
    92.6,
    -16,
    48
   ],
   [
    "Propeller, three-blade 82 in, and spinner",
    80.6,
    -44,
    52
   ],
   [
    "Oil, 11 qt",
    20.6,
    -15,
    42
   ],
   [
    "Battery, box and cables",
    34.6,
    -4,
    40
   ],
   [
    "Electrical, avionics and panel",
    78.5,
    18.5,
    55.5
   ],
   [
    "Flight controls",
    33,
    64,
    50
   ],
   [
    "Fuel system, with 3 gal unusable",
    44.7,
    49,
    82
   ],
   [
    "Cabin interior and soundproofing",
    46.2,
    64,
    43
   ],
   [
    "Seats, six",
    72.6,
    66,
    39
   ],
   [
    "Exterior paint",
    16.4,
    84,
    57
   ],
   [
    "Bare hulls, pair",
    404.2752,
    54.208870837153995,
    -6.735334068013142
   ],
   [
    "Struts, spreader bars, wires, fork ends",
    86.62924,
    40.0,
    10.0
   ],
   [
    "Cross-tubes between left and right pads (2)",
    6.0,
    40.0,
    23.5
   ],
   [
    "Water rudders, pump-outs, cleats, steps",
    38.241972000000004,
    84.698633379999,
    -1.041191564546697
   ],
   [
    "AG-380 main units (2)",
    97.0,
    88.0855346100947,
    -13.50532009636055
   ],
   [
    "AG-380 nose units (2)",
    67.0,
    -21.61727503659741,
    -16.2931428349215
   ],
   [
    "AG-380 hydraulic pack, lines, selector, lights",
    27.0,
    38.0,
    33.0
   ],
   [
    "Ventral fin and its fittings",
    14.858940972222218,
    209.0,
    35.0
   ],
   [
    "Fairings over landplane gear fittings",
    3.0,
    40.0,
    25.0
   ]
  ]
 },
 "hullcg": [
  108.17088194754544,
  17.241221821511648
 ],
 "intact": [
  {
   "W": 3800,
   "fs": 42.0,
   "wl": 47.322523861324036,
   "trim": -0.7095334656562508,
   "GMt": 19.758722106678352,
   "GMl": 23.943166628628234,
   "prop": 20.50117146682548,
   "deck": {
    "bow": 6.391115006162725,
    "step": 9.594676771186176,
    "stern": 8.319971392858562
   },
   "vent": 19.780063993827856,
   "tip": 93.71439534770478,
   "sill": 36.92969452202355,
   "draft": 17.403252017814683
  },
  {
   "W": 3800,
   "fs": 49.0,
   "wl": 47.322523861324036,
   "trim": 0.8317173681210858,
   "GMt": 18.62165834246504,
   "GMl": 20.366928651244276,
   "prop": 23.257206177163816,
   "deck": {
    "bow": 9.42539197906241,
    "step": 9.448895161055107,
    "stern": 5.355778450618294
   },
   "vent": 15.029132878840878,
   "tip": 93.58376059377491,
   "sill": 37.02881222589667,
   "draft": 17.548257506045438
  },
  {
   "W": 3600,
   "fs": 40.4,
   "wl": 47.22933074250871,
   "trim": -0.8751876609825493,
   "GMt": 21.03446573497519,
   "GMl": 24.924900791615197,
   "prop": 20.693356263364063,
   "deck": {
    "bow": 6.553988294479868,
    "step": 10.099246677897149,
    "stern": 9.127556179240596
   },
   "vent": 20.779227431883537,
   "tip": 94.21368201876359,
   "sill": 37.40676810594837,
   "draft": 16.897592715960993
  },
  {
   "W": 3600,
   "fs": 49.0,
   "wl": 47.22933074250871,
   "trim": 0.9350708175001987,
   "GMt": 19.914541380147874,
   "GMl": 21.42768786961538,
   "prop": 23.949540984512822,
   "deck": {
    "bow": 10.136744009705623,
    "step": 9.946972092422548,
    "stern": 5.664941174904612
   },
   "vent": 15.218216933045799,
   "tip": 94.08067017838574,
   "sill": 37.54260048981374,
   "draft": 17.049428020954426
  },
  {
   "W": 2900,
   "fs": 35.0,
   "wl": 41.885934024819235,
   "trim": -1.3012634579013846,
   "GMt": 22.283101151612353,
   "GMl": 21.373660485293644,
   "prop": 21.772036524823715,
   "deck": {
    "bow": 7.557854828395303,
    "step": 11.981841141317812,
    "stern": 11.78956028613987
   },
   "vent": 23.933501558414218,
   "tip": 96.07956712825397,
   "sill": 39.217571483087056,
   "draft": 15.011193846131864
  },
  {
   "W": 2900,
   "fs": 49.0,
   "wl": 41.885934024819235,
   "trim": 1.2848544615896662,
   "GMt": 26.121888395353025,
   "GMl": 26.315954085856745,
   "prop": 26.361994701638096,
   "deck": {
    "bow": 12.613901232769122,
    "step": 11.70234164946629,
    "stern": 6.781067032587314
   },
   "vent": 15.927717333737396,
   "tip": 95.83008862802902,
   "sill": 39.35047044148047,
   "draft": 15.290869451584054
  }
 ],
 "gear": [
  128.72,
  101.72,
  [
   {
    "W": 3800,
    "fs": 42.0,
    "nose_hi": 567.6165591710976,
    "main_hi": 1332.3834408289024,
    "tip": 19.402571805854155,
    "turn": 30.832666444943282,
    "h": 86.28017211467987,
    "ramp_nose": 20.449972782300264,
    "nose_lo": 575.2121281949512,
    "main_lo": 1324.7878718050488
   },
   {
    "W": 3800,
    "fs": 49.0,
    "nose_hi": 436.9899238286014,
    "main_hi": 1463.0100761713986,
    "tip": 15.222472782661203,
    "turn": 30.92213494348979,
    "h": 85.97483640312252,
    "ramp_nose": 13.608239238356132,
    "nose_lo": 444.58549285245516,
    "main_lo": 1455.4145071475448
   },
   {
    "W": 3600,
    "fs": 40.4,
    "nose_hi": 566.1000050601763,
    "main_hi": 1233.8999949398237,
    "tip": 20.348807893821363,
    "turn": 30.839481201943283,
    "h": 86.25685871484828,
    "ramp_nose": 22.027963894214775,
    "nose_lo": 573.2238740633667,
    "main_lo": 1226.7761259366334
   },
   {
    "W": 3600,
    "fs": 49.0,
    "nose_hi": 414.06238738334616,
    "main_hi": 1385.937612616654,
    "tip": 15.240733196803564,
    "turn": 30.949509243812976,
    "h": 85.88173198350638,
    "ramp_nose": 13.622405540226271,
    "nose_lo": 421.18625638653646,
    "main_lo": 1378.8137436134634
   },
   {
    "W": 2900,
    "fs": 35.0,
    "nose_hi": 536.250203912426,
    "main_hi": 913.749796087574,
    "tip": 24.870021035419448,
    "turn": 32.39901696505872,
    "h": 81.15409241860709,
    "ramp_nose": 28.118123273622235,
    "nose_lo": 538.6664248048942,
    "main_lo": 911.3335751951058
   },
   {
    "W": 2900,
    "fs": 49.0,
    "nose_hi": 336.8727078633529,
    "main_hi": 1113.1272921366472,
    "tip": 16.35218737762573,
    "turn": 32.595119279449925,
    "h": 80.54342099549238,
    "ramp_nose": 14.434656185733985,
    "nose_lo": 339.288928755821,
    "main_lo": 1110.711071244179
   }
  ]
 ],
 "hangar": [
  146.30488855823145,
  4.695111441768546
 ],
 "water": {
  "Vs": 55.47972602672079,
  "beta": 22.582870099581488,
  "n": 5.352208857175494,
  "R": 10169.19682863344,
  "wf": 303.258586,
  "ky": 53.90509985766661,
  "side": 1057.365352068136,
  "xf": 61.41398079678092,
  "xa": 129.28383078329924,
  "cases": [
   {
    "case": "Step",
    "fs": 42.0,
    "x": 98.23029482735186,
    "beta": 22.582870099581488,
    "rx": 0.0,
    "n": 5.352208857175494,
    "R": 10169.19682863344,
    "inertia": 1825.275680670383,
    "fwd": 4489.251870271223,
    "aft": 3854.6692776918326
   },
   {
    "case": "Bow",
    "fs": 42.0,
    "x": 23.744,
    "beta": 33.67323745107747,
    "rx": 1.3818042267620083,
    "n": 1.9182705844953625,
    "R": 3644.714110541189,
    "inertia": 783.9044156861237,
    "fwd": 5597.380408829057,
    "aft": -2736.570713973992
   },
   {
    "case": "Stern",
    "fs": 42.0,
    "x": 208.208,
    "beta": 22.781374792973388,
    "rx": 2.0402096548014583,
    "n": 1.7802302753438644,
    "R": 3382.437523153342,
    "inertia": 742.0425067218376,
    "fwd": -3999.8693461250964,
    "aft": 6640.264362556602
   },
   {
    "case": "Step",
    "fs": 49.0,
    "x": 105.22363237842485,
    "beta": 22.582870099581488,
    "rx": 0.0,
    "n": 5.352208857175494,
    "R": 10169.19682863344,
    "inertia": 1825.275680670383,
    "fwd": 3441.4136024680483,
    "aft": 4902.507545495007
   },
   {
    "case": "Bow",
    "fs": 49.0,
    "x": 23.744,
    "beta": 33.67323745107747,
    "rx": 1.5115384739768083,
    "n": 1.7691950005683927,
    "R": 3361.470501079946,
    "inertia": 738.6959648973066,
    "fwd": 5160.979826622088,
    "aft": -2538.205290439448
   },
   {
    "case": "Stern",
    "fs": 49.0,
    "x": 208.208,
    "beta": 22.781374792973388,
    "rx": 1.9104754075866583,
    "n": 1.9087555098885167,
    "R": 3626.6354687881817,
    "inertia": 781.0188876151673,
    "fwd": -4287.334924632058,
    "aft": 7132.951505805072
   }
  ]
 },
 "yaw": {
  "V": 65.4131763541667,
  "fineness": 7.236659454857668,
  "k": 0.91,
  "x0": 196.8176,
  "S0": 256.48459329165706,
  "munk": -0.03755819955977771,
  "body": -0.02833436734438269
 },
 "vent": {
  "v": [
   [
    177.0,
    37.5375
   ],
   [
    192.0,
    19.0
   ],
   [
    235.0,
    19.0
   ],
   [
    238.0,
    51.0
   ]
  ],
  "S": 9.487152777777775,
  "fin_lattice": 616.223409059751,
  "k": 1.2800552338697595,

… (the rest is in the original file)
```

## code/run\_results.py

[Open the file](output/code/run_results.py) · Python code, 3 KB

```
"""Runs every calculation that is not live in the workbook and writes results.json"""
import json, sys, time
from concept import *
def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, np.ndarray): return clean(o.tolist())
    if isinstance(o, np.bool_): return bool(o)
    if isinstance(o, np.generic): return o.item()
    return o
def voxel(c, W, e, cg, flood, h=0.5):
    """independent check: fill both floats with small cubes, count those below the waterplane"""
    f = make(c)[0]; xs = np.arange(h/2, c['L'], h); ys = np.arange(-c['B']/2+h/2, c['B']/2, h); zs = np.arange(h/2, 30, h)
    Y, Z = np.meshgrid(ys, zs, indexing='ij'); o = f.at(xs); V = 0; M = np.zeros(3); edges = [0]+c['bh']+[c['L']+1]
    for side, fc in ((-1, flood[0]), (1, flood[1])):
        for x, (X, zk, yc, zc, ye, ze, zd) in zip(xs, o):
            if any(edges[k] <= x < edges[k+1] for k in fc): continue
            a = np.abs(Y); half = np.where(Z <= zc, yc*np.clip((Z-zk)/(zc-zk), 0, 1), yc+(ye-yc)*(Z-zc)/(ze-zc))
            ok = (a <= half) & (Z >= zk) & (Z <= np.where(a <= ye, zd+(ze-zd)*a/ye, ze))
            for (x0, x1, hw, zt) in f.boxes:
                if x0 < x < x1: ok &= ~((a < hw) & (Z < zt))
            y = Y+side*c['spacing']/2; ok &= (e['n'][0]*x+e['n'][1]*y+e['n'][2]*Z) < e['d']
            V += ok.sum(); M += np.array([ok.sum()*x, y[ok].sum(), Z[ok].sum()])
    cb = M/V; lever = np.linalg.norm(np.cross(np.asarray(cg)-cb, e['n']))
    return dict(buoyancy=V*h**3*RHO, cb=cb, lever=lever)
if __name__ == '__main__':
    t = time.time(); c = C; f, s = make(c)
    R = dict(config=c, step=STEP(c), kl=f.kl, kb=f.kb, kd=f.kd, comp=f.comp_volumes()*RHO)
    R['gross_noboxes'] = Float(c['L'], c['B'], c['D'], 130, 30, boxes=False).gross()*RHO
    p = Float(200, 30, 24, 108, 30, boxes=False); R['parent'] = p.gross()*RHO
    for g in ('down', 'up'):
        e = empty(c, g); R['empty_'+g] = dict(W=e[0], fs=e[1], wl=e[2], items=e[3])
    R['hullcg'] = hull_cg(c)
    R['intact'] = intact(c); R['gear'] = gear(c); R['hangar'] = hangar(c); R['water'] = water_loads(c)
    R['yaw'] = float_yaw(c); R['vent'] = vent_geo(c)
    R['damage'] = json.load(open('results.json'))['damage'] if '--keep-damage' in sys.argv else damage(c)
    R['checks'] = []
    for W, fs, fl in ((3800, 42., ((), ())), (3800, 49., ((7, 8), ())), (2900, 35., ((0, 1), ()))):
        x, z = to_keel(c, fs, wl_max(c, W)); cg = np.array([x, 0, z]); e0 = s.equilibrium(W, cg); e = s.equilibrium(W, cg, fl, (e0['trim'], 0))
        v = voxel(c, W, e, cg, fl); R['checks'].append(dict(W=W, fs=fs, flood=[i+1 for i in fl[0]], trim=e['trim'], heel=-e['heel'], **v))
    json.dump(clean(R), open('results.json', 'w'), indent=1); print('seconds', time.time()-t)
    D = R['damage']; print(len(D), all(d['ok'] for d in D), min(D, key=lambda d: d['GM']), min(D, key=lambda d: d.get('rm', 0)), min(D, key=lambda d: d.get('rng', 0)), max(D, key=lambda d: d['heel']))
    for k in R['checks']: print(k)
```

## code/tail.py

[Open the file](output/code/tail.py) · Python code, 3 KB

```
"""Directional stability increment of a ventral fin, vortex lattice on the side silhouette aft of FS 160, calibrated on the
flight test fin slope (2.9 per rad on 19.2 sq ft)."""
import numpy as np
from vlm import panels, solve
FIN = [(172,64.6),(190,69),(216,113.5),(240,113.5),(247,84),(246,53)]
LOW = [(160,33.5),(200,43),(236,51)]; TOP = [(160,68.0),(188,63.5),(236,60)]
def xl(z, pts): z_=[p[1] for p in pts]; x_=[p[0] for p in pts]; o=np.argsort(z_); return np.interp(z, np.array(z_)[o], np.array(x_)[o])
def strips(vent=None, fin=True, body=True, nc=8, dz=3.0):
    """vent: list of 4 points (root LE, tip LE, tip TE, root TE) in FS, WL"""
    P=[]
    def add(z0,z1,l0,l1,t0,t1):
        P.extend(panels((l0,l1),(t0,t1),(z0,z1),nc,max(1,int(round((z1-z0)/dz)))))
    if vent:
        rl,tl,tt,rt=vent
        vl=lambda z: np.interp(z,[tl[1],rl[1]],[tl[0],rl[0]]); vt=lambda z: np.interp(z,[tt[1],rt[1]],[tt[0],rt[0]])
        zt=tl[1]; zs=sorted({zt,33.5,rl[1],43.0,rt[1]})
        for z0,z1 in zip(zs[:-1],zs[1:]):
            m=(z0+z1)/2; e=1e-6
            if m<33.5: add(z0,z1,vl(z0),vl(z1),vt(z0),vt(z1))
            else: add(z0,z1,160,160,vt(z0),vt(z1))
    else:
        for z0,z1 in ((33.5,43.),(43.,51.)): add(z0,z1,160,160,xl(z0+1e-6,LOW)+2,xl(z1-1e-6,LOW))
    add(51.,60.,160,160,236,240)
    if fin:
        add(60.,69.,172,190,246,246.5); add(69.,84.,190,190+26*15/44.5,246.5,247); add(84.,113.5,190+26*15/44.5,216,247,240)
    return P
def yaw(vent=None, fin=True, xcg=49.0):
    P=strips(vent,fin); F,x=solve(P); return F.sum()/144, (F*(x-xcg)).sum()/1728     # sq ft/rad, cu ft/rad
def area(v): x=np.array([p[0] for p in v]); z=np.array([p[1] for p in v]); return abs((x*np.roll(z,-1)-z*np.roll(x,-1)).sum())/288
def low(x): return np.interp(x,[p[0] for p in LOW],[p[1] for p in LOW])
def ventral(xr0, xt0, xt1, xr1, zt): return [(xr0,low(xr0)),(xt0,zt),(xt1,zt),(xr1,low(xr1))]
def increment(v):
    Y0,N0=yaw(None,False); Y1,N1=yaw(None,True); Y2,N2=yaw(v,True)
    k=2.9*19.2*(219-49)/12/(N1-N0)                  # test / lattice
    poly=v[:1]+v[1:]
    S=area([v[0],v[1],v[2],v[3],(200,43.0)] if v[0][0]<200 else v)
    return dict(S=S, fin_lattice=(N1-N0), k=k, dN=N2-N1, dCn=(N2-N1)/(176.1*36), dCn_k=(N2-N1)*k/(176.1*36), Yfin=Y1-Y0, Yv=Y2-Y1)
if __name__=='__main__':
    for v in (ventral(178,190,234,236,24),ventral(178,192,234,236,20),ventral(172,190,236,236,18),ventral(184,196,234,236,20),ventral(178,192,234,236,16)):
        r=increment(v); print(v,{a:round(float(b),4) for a,b in r.items()}, 'slope/S',round(r['Yv']/r['S'],2),'arm',r['dN']/r['Yv']*12)
```

## code/vlm.py

[Open the file](output/code/vlm.py) · Python code, 2 KB

```
"""Small planar vortex lattice for the fin, tailcone side plate and ventral fin (all in the plane of symmetry)."""
import numpy as np
def panels(le, te, z, nc, ns):
    """strip between z[0] and z[1]; le, te: x at each end. returns panel corner x/z"""
    P = []
    for j in range(ns):
        e0, e1 = j/ns, (j+1)/ns
        z0, z1 = z[0]+(z[1]-z[0])*e0, z[0]+(z[1]-z[0])*e1
        l0, l1 = le[0]+(le[1]-le[0])*e0, le[0]+(le[1]-le[0])*e1
        t0, t1 = te[0]+(te[1]-te[0])*e0, te[0]+(te[1]-te[0])*e1
        for i in range(nc):
            c0, c1 = (t0-l0)/nc, (t1-l1)/nc
            P.append((l0+(i+.25)*c0, z0, l1+(i+.25)*c1, z1, (l0+l1)/2+(i+.75)*(c0+c1)/2, (z0+z1)/2))
    return P
def solve(P):
    """unit sideslip; returns side force slope (per rad, as area) and bound vortex mid x for each panel"""
    P = np.array(P); n = len(P)
    xa, za, xb, zb, xc, zc = [P[:, k] for k in range(6)]
    X = xc[:, None]; Z = zc[:, None]
    def seg(x1, z1, x2, z2):                      # planar Biot-Savart normal component, unit circulation
        rx1, rz1, rx2, rz2 = X-x1, Z-z1, X-x2, Z-z2
        cr = rx1*rz2-rz1*rx2; n1 = np.hypot(rx1, rz1); n2 = np.hypot(rx2, rz2)
        dot = (x2-x1)*(rx1/n1-rx2/n2)+(z2-z1)*(rz1/n1-rz2/n2)
        return np.where(np.abs(cr) < 1e-9, 0, dot/(4*np.pi*np.where(np.abs(cr) < 1e-9, 1, cr)))
    far = 1e5
    A = seg(xa, za, xb, zb)+seg(xb, zb, xb+far, zb)+seg(xa+far, za, xa, za)
    g = np.linalg.solve(A, np.ones(n))
    F = 2*g*(zb-za); s = np.sign(F.sum())
    return F*s, (xa+xb)/2
if __name__ == '__main__':
    for AR in (1, 2, 6):                           # rectangular wing check
        F, x = solve(panels((0, 0), (1, 1), (0, AR), 4, 24)); print(AR, F.sum()/AR, 2*np.pi*AR/(2+np.sqrt(AR**2+4)))
```

## E41\_floats\_C1\_general\_arrangement.dxf

[Open the file](output/E41_floats_C1_general_arrangement.dxf) · CAD drawing (DXF), 165 KB

```
Drawing with 388 objects on the layers 0, Defpoints, AIRPLANE, FLOAT, FLOAT_FINE, BULKHEAD, WHEELBOX, GEAR_DOWN, GEAR_UP, RIGGING, NEW_ON_AIRPLANE, WATERLINE, GROUND, CENTER, DIM, TEXT, SHEET, TABLE, HANGAR
Text in the drawing:
THRUST LINE WL 52.0
WATERLINE, 3,800 LB, CG FS 42.0
WATERLINE, 3,800 LB, CG FS 49.0
GROUND LINE, 3,800 LB (TIRES 14.5 BELOW KEEL)
GROUND LINE, EMPTY (16.0 BELOW KEEL)
LEFT SIDE VIEW
AIRPLANE LEVEL.  X = FS, Y = WL
FS -44.0
FS -25.5
FS 6.0
FS 65.5
FS 74.0
FS 76.1
FS 170.1
FS 196
FS 214
STATIONS
PROPELLER TO
WATER, CG FS 42.0
STEP: FS 65.5, WL -23.5
KEEL BASELINE 2.5 DEG NOSE DOWN
FROM AIRPLANE LEVEL LINE
VENTRAL FIN, NEW
9.5 SQ FT, ON FRAMES
FS 196 AND FS 214
CROSS-TUBE BETWEEN
L AND R PADS, NEW
(ALSO AT FS 74)
BOARDING STEP WL 17.0

FLOATS 33.0 BEAM, 9 WATERTIGHT
COMPARTMENTS EACH, SEE SHEET C3
PLAN VIEW
X = FS, Y = BL - 330
WATERLINE AT STEP, 3,800 LB
GROUND LINE AT MAIN WHEELS
FORWARD STRUT. PAD AT BL 19.0.
AFT PAD AT BL 21.0.
FRONT VIEW, LOOKING AFT
X = BL + 560, Y = WL.  FLOAT SECTION AT STEP
PRINCIPAL DATA
ITEM
VALUE
FLOAT LENGTH x BEAM x DEPTH
224.0 x 33.0 x 27.0
STEP, FROM BOW / AIRPLANE
X 118.7 / FS 65.5, WL -23.5
KEEL BASELINE TO LEVEL LINE
2.5 DEG NOSE DOWN
FLOAT CENTERLINES
BL +/- 51.5
OVER CHINES
136.0 (138.0 OVER SPRAY RAILS, MAX)
GEAR
KISHWAUKEE AG-380
MAXIMUM WEIGHT
3,800 LB, LAND AND WATER
EMPTY WEIGHT, FLOATS FITTED
2649 LB, CG FS 41.6 GEAR UP
PROPELLER TO WATER, WORST CG
20.5 (18.0 REQUIRED)
FIN TIP ABOVE FLOOR, EMPTY
146.3 (149.0 ALLOWED)
BUOYANCY, EACH FLOAT, NET OF BOXES
3863 LB (103% RESERVE)
CHANGES TO THE AIRPLANE (SHOWN RED)
ADDED TO THE AIRPLANE
WHERE
VENTRAL FIN, 9.5 SQ FT, FIXED
TAILCONE FRAMES FS 196, 214
CROSS-TUBE BETWEEN L AND R PADS (2)
BELOW BELLY AT FS 6 AND FS 74
HYDRAULIC PACK, SELECTOR, LIGHTS
UNDER FRONT SEATS, FS 38, WL 33
FAIRINGS ON OLD GEAR FITTINGS
CABIN BELLY AND FIREWALL
SEATING PLACARD
INSTRUMENT PANEL AND REAR ROW
1. AIRPLANE OUTLINE FROM 41-00-002 REV F, LANDING GEAR REMOVED. VIEWS USE THE SAME ORIGINS AS THAT FILE.
2. KEEL, WATER AND GROUND LINES ARE INCLINED 2.5 DEG TO THE LEVEL LINE, EXCEPT THAT WATERLINES ALSO CARRY THE STATIC TRIM.
3. CLEARANCES ARE MEASURED NORMAL TO THE WATER OR GROUND. ATTITUDES ON WATER, APRON AND RAMP ARE ON SHEET C2.
4. FLOAT STATION X IS ALONG THE KEEL BASELINE FROM THE BOW. STEP X 118.72 = 0.53 L.
5. STRUT AND SPREADER BAR SIZES ARE INDICATIVE. PAD LOCATIONS ARE PER SM-118 AND ARE FIXED.
NOTES
LAYOUT POINTS, AIRPLANE AXES
POINT
FS
BL +/-
WL
FORWARD PAD (SM-118)
6.0
19.0
25.5
AFT PAD (SM-118)
74.0
21.0
24.0
FORWARD STRUT AT DECK
6.0
43.5
1.4
AFT STRUT AT DECK
74.0
43.5
3.8
BOW, KEEL
-54.1
51.5
-6.0
STEP, KEEL
65.5
51.5
-23.5
STERN, KEEL
170.1
51.5
-4.5
NOSE AXLE, DOWN
-25.7
51.5
-37.0
MAIN AXLE, DOWN
75.8
51.5
-30.1
BOARDING STEP
45.0 TO 61.0
26 TO 36
17.0
VENTRAL FIN ROOT, FORWARD
177.0
0.0
37.5
VENTRAL FIN TIP, FORWARD
192.0
0.0
19.0
VENTRAL FIN TIP, AFT
235.0
0.0
19.0
VENTRAL FIN ROOT, AFT
238.0
0.0
51.0
SOUTH BRANCH FLOAT ENGINEERING
E-41 AMPHIBIOUS FLOATS, CONCEPT FOR ESCANABA AIRCRAFT COMPANY, RFC-41-F-002
GENERAL ARRANGEMENT
E-41 ON AMPHIBIOUS FLOATS, SIDE, PLAN AND FRONT
SCALE 1:24 ON 44 x 34 IN SHEET
INCHES, MODEL SPACE FULL SIZE
CONCEPT, NOT FOR MANUFACTURE
20 MARCH 2026, ISSUE A
PREPARED:
CHECKED:
C1
```

## E41\_floats\_C2\_attitudes.dxf

[Open the file](output/E41_floats_C2_attitudes.dxf) · CAD drawing (DXF), 125 KB

```
Drawing with 186 objects on the layers 0, Defpoints, AIRPLANE, FLOAT, FLOAT_FINE, BULKHEAD, WHEELBOX, GEAR_DOWN, GEAR_UP, RIGGING, NEW_ON_AIRPLANE, WATERLINE, GROUND, CENTER, DIM, TEXT, SHEET, TABLE, HANGAR
Text in the drawing:
A.  ENTERING THE NORTHPORT HANGAR, EMPTY
ON ITS OWN WHEELS, TIRES 16.0 BELOW KEEL, KEEL LEVEL.
AIRPLANE SITS 2.5 DEG NOSE UP, WHICH LOWERS THE FIN.
DOOR HEADER, LOW POINT
CG EMPTY
B.  AFLOAT, 3,800 LB, CG AT FORWARD LIMIT FS 42.0
TRIM 0.7 DEG NOSE DOWN ON THE KEEL. THIS IS THE WORST CASE FOR THE PROPELLER.
GEAR UP.
18.0 REQUIRED
DRAFT AT STEP
CG AT AFT LIMIT FS 49.0: TRIM 0.8 DEG NOSE UP, PROPELLER TO WATER 23.3, STERN DECK 5.4 ABOVE WATER.
C.  ON THE 1 IN 9 RAMP, NOSE UP, 3,800 LB, CG AT AFT LIMIT FS 49.0
THE CG STAYS AHEAD OF THE MAIN WHEELS, SO THE AIRPLANE DOES NOT SIT BACK ON ITS TAIL.
RAMP, 6.3 DEG
CG
D.  BETWEEN THE RAMP CURBS, LOOKING AFT
4.0 CLEAR EACH SIDE AT THE CHINES, 3.0 REQUIRED.
SPRAY RAILS MAY TAKE UP TO 1.0 PER SIDE. CURB HEIGHT NOT GIVEN, SHOWN AS 6 IN.
SOUTH BRANCH FLOAT ENGINEERING
E-41 AMPHIBIOUS FLOATS, CONCEPT FOR ESCANABA AIRCRAFT COMPANY, RFC-41-F-002
ATTITUDES ON WATER, APRON AND RAMP
CLEARANCES AT THE CUSTOMER BASE
SCALE 1:24 ON 44 x 34 IN SHEET
INCHES, MODEL SPACE FULL SIZE
CONCEPT, NOT FOR MANUFACTURE
20 MARCH 2026, ISSUE A
PREPARED:
CHECKED:
C2
```

## E41\_floats\_C3\_float\_lines.dxf

[Open the file](output/E41_floats_C3_float_lines.dxf) · CAD drawing (DXF), 200 KB

```
Drawing with 501 objects on the layers 0, Defpoints, AIRPLANE, FLOAT, FLOAT_FINE, BULKHEAD, WHEELBOX, GEAR_DOWN, GEAR_UP, RIGGING, NEW_ON_AIRPLANE, WATERLINE, GROUND, CENTER, DIM, TEXT, SHEET, TABLE, HANGAR
Text in the drawing:
GROUND
3,800 LB
KEEL Z 0
CG FS 42.0
CG FS 49.0
PROFILE
LEFT SIDE, KEEL BASELINE LEVEL.  X FROM BOW, Z FROM KEEL BASELINE
COMP 1
COMP 2
COMP 3
COMP 4
COMP 5
COMP 6
COMP 7
COMP 8
COMP 9
BH1
X 39.5
BH2
X 56.5
BH3
X 73.5
BH4
X 90.5
BH5
X 108.5
BH6
X 128.0
BH7
X 155.2
BH8
X 178.0
FWD SPREADER BAR AND STRUT, X 60.4 (FS 6.0)
AFT SPREADER BAR AND STRUT, X 128.4 (FS 74.0)
PLAN
BOTH FLOATS THE SAME.  SPREADER BARS RUN INBOARD (UP THE SHEET IS INBOARD ON THE LEFT FLOAT)
SECTION AT NOSE BOX
X 27.0
SECTION AT STEP, FWD FACE
X 118.7
DEADRISE 22.6 DEG
STEP HEIGHT 1.69
SECTION AT MAIN WHEEL
X 128.7
FORWARD
AFT
BODY PLAN
ALL STATIONS IN THE TABLE
SECTIONS
SAME SCALE, LOOKING AFT, Y FROM FLOAT CENTERLINE
OFFSETS, ONE FLOAT, OUTSIDE OF SKIN
STATION
X
KEEL Z
CHN Y
CHN Z
DECK Y
DECK Z
CL Z
BOW
0.00
22.72
1.76
23.51
1.76
25.20
25.43
1
5.60
16.65
5.94
20.93
5.06
25.88
26.32
2
11.20
12.60
8.58
18.79
7.37
26.44
27.11
3
22.40
7.31
11.88
15.30
10.23
27.11
28.12
4
33.60
3.94
13.97
12.71
11.99
27.45
28.69
5
44.80
1.91
15.29
10.69
13.20
27.56
28.91
6
56.00
0.79
16.06
9.11
13.86
27.56
28.91
7
67.20
0.23
16.50
8.10
14.19
27.45
28.80
8
78.40
0.00
16.50
7.54
14.19
27.34
28.69
9
89.60
0.00
16.50
7.20
14.19
27.22
28.57
10
100.80
0.00
16.50
6.98
14.19
27.11
28.46
11
112.00
0.00
16.50
6.86
14.19
27.00
28.35
STEP F
118.72
0.00
16.50
6.86
14.19
27.00
28.35
STEP A
118.72
1.69
16.50
8.55
14.19
27.00
28.35
13
134.40
3.60
16.50
10.35
14.19
26.89
28.24
14
145.60
4.95
16.28
11.47
13.97
26.66
28.01
15
156.80
6.30
15.84
12.60
13.64
26.44
27.79
16
168.00
7.65
15.07
13.61
12.98
26.10
27.45
17
179.20
9.00
13.86
14.40
11.99
25.76
27.00
18
190.40
10.35
12.21
15.08
10.67
25.43
26.44
19
201.60
11.70
9.90
15.64
8.80
25.09
25.88
20
212.80
13.05
6.60
15.97
6.05
24.75
25.31
STERN
224.00
14.40
1.98
16.20
1.98
24.41
24.64
SB-12 x 1.120 (X), 1.100 (Y), 1.125 (Z). CHN = CHINE.
WATERTIGHT COMPARTMENTS
NO.
FROM X
TO X
NET LB
% OF MEAN
1
0.0
39.5
366
85
2
39.5
56.5
399
93
3
56.5
73.5
449
105
4
73.5
90.5
461
107
5
90.5
108.5
489
114
6
108.5
128.0
470
110
7
128.0
155.2
478
111
8
155.2
178.0
382
89
9
178.0
224.0
367
86
TOTAL
0.0
224.0
3863

WHEEL BOXES DEDUCTED. 3,420 LB REQUIRED.
NOTES
1. WHEEL BOXES AND AXLES PER KISHWAUKEE
    IDS-380 ISSUE 4. OPEN AT HULL BOTTOM, NO DOORS.
2. BH1 IS 1.5 AFT OF THE NOSE BOX. BH6 MEETS THE
    MAIN BOX SIDE WALLS AND CLOSES OVER ITS TOP.
    BH7 IS THE REAR FACE OF THE MAIN BOX.
3. BULKHEADS WATERTIGHT TO THE DECK, NO LIMBER
    HOLES. STEP AND FWD STRUT FRAMES NOT WATERTIGHT.
4. SPRAY RAIL FLARE NOT SHOWN, 1.0 MAX PAST CHINE.
5. 224.0 LEAVES 2.0 INSIDE THE 226 SHIPPING LIMIT.
SOUTH BRANCH FLOAT ENGINEERING
E-41 AMPHIBIOUS FLOATS, CONCEPT FOR ESCANABA AIRCRAFT COMPANY, RFC-41-F-002
FLOAT, LINES AND ARRANGEMENT
ONE FLOAT, LEFT AND RIGHT ALIKE, FROM SB-12 LINES
SCALE 1:8 ON 44 x 34 IN SHEET
INCHES, MODEL SPACE FULL SIZE
CONCEPT, NOT FOR MANUFACTURE
20 MARCH 2026, ISSUE A
PREPARED:
CHECKED:
C3
```

## E41\_floats\_calculations.xlsx

[Open the file](output/E41_floats_calculations.xlsx) · Excel workbook, 206 KB

**Sheet: Read me**

| E-41 amphibious floats: calculations behind the concept |   |
|---|---|
| For RFC-41-F-002. 20 March 2026, issue A. Inches, pounds, knots and U.S. gallons unless stated. |   |
| Main results, linked |   |
| Empty weight on floats, lb | 2649.25 |
| Useful load at 3,800 lb, lb | 1150.75 |
| Customer trip, takeoff weight, lb | 3781.4 |
| Customer trip, spare weight, lb | 18.599 |
| R4 as written, over weight by, lb | 213.748 |
| Five people and 80 lb, cruise time, h | 0.7016 |
| Cruise on floats, kt | 121 |
| Color code |   |
| Typed in |   |
| Live formula |   |
| From the Python code | Not live. Rerun the code if hull, bulkheads, position or weight change. |
| Sheets |   |
| Compliance | RFC-41-F-002, line by line |
| Inputs | Inputs |
| Float records | What delivered floats actually weighed |
| Weights | Empty weight and CG on floats |
| Fuel and range | Fuel, payload and range on floats |
| Loading | Loading cases against the SM-118 limits |
| Seating | Every way to seat up to five people |
| Flotation | Hull size, buoyancy and compartments |
| Sections | One float cut into 224 slices |
| Afloat | Floating attitude and clearances, both floats sound |
| Two flooded | Any two compartments of one float flooded |
| Clearances | Hangar, ramp, doors, container, tail |
| Gear | Gear loads, tail sitting and turning over |
| Water loads | Loads at the four fittings, first look |
| Yaw stability | Directional stability at CG FS 49.0 |
| Checks | Checks on the code |
| Assumptions |   |
| 1. The whole area inside the SM-118 limits is to be approved, so every check is made at all six corners. |   |
| 2. Wheel boxes fill with water. Air trapped in them and the volume of the wheels are ignored. |   |
| 3. Two takeoffs are charged on the customer trip, one at each end. Still air. |   |
| 4. Cruise loss is 17 kt, the mean of four delivered aluminum amphibious sets (16 to 18). |   |
| 5. Volumes are to the outside of the skin, as in the SB-12 table. |   |
| 6. Cross-tube, fairing and ventral fin weights (about 24 lb in all) are estimates. All other float weights come from delivered sets or the gear maker. |   |
| 7. The 63 deg turnover limit, the GM guide and the one-person righting moment are design guides, not Part 23 figures. |   |
| 8. Customer airplanes are S/N 41-0230 or later, so SM-118 applies (41-0212 and up). |   |
| Code (folder "code") |   |
| floatlib.py: float geometry and free-to-trim flotation. vlm.py, tail.py: ventral fin. concept.py: dimensions and all checks. run\_results.py: runs everything, about 5 minutes. |   |
| make\_workbook.py, drawings.py, dxfkit.py, make\_note.py: write the workbook, the drawings and the note from results.json. |   |

**Sheet: Compliance**

| RFC-41-F-002, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Values are linked to the calculation sheets. |   |   |   |   |   |   |
| No. | Test | Result | Limit | Margin | Status | Remark |
| R1 | Length, beam, depth and loading inside the towing test range | inside | inside |   | OK | Factors 1.120, 1.100, 1.125. Beam loading 1.46 against 1.50. |
| R2 | Buoyancy reserve, each float, boxes deducted | 1.0332 | 0.8 | 0.2332 | OK | 23.751(a)(1). Sized by the next line, not by this one. |
| R2 | Any two compartments flooded, cases upright | 216 | 216 | 0 | OK | 23.751(a)(2). Six corners of the envelope, all 36 pairs. |
| R2 | Propeller to water at worst CG, in | 20.5012 | 18 | 2.5012 | OK | 23.925(c) |
| R2 | Stall at 3,800 lb, kt | 55.4797 | 61 | 5.5203 | OK | 23.49 |
| R2 | Climb gradient, rough | 0.0946 | 0.067 | 0.0276 | OK | 23.65, seaplanes and amphibians |
| R3 | Maximum weight, lb | 3800 | 3800 | 0 | OK | SM-118. No room above it. |
| R4 | Useful load with five people, 80 lb and 3.0 h, lb | 1364.5 | 1150.75 | -213.748 | NO | NOT MET. With five people and 80 lb the airplane has fuel for 0.7 h and reserve. |
| R5 | Customer trip, least CG margin, gear up or down, in | 0.7396 | 0 | 0.7396 | OK | Seating rule needed. |
| R5 | R4 load with fuel cut to 3,800 lb, least CG margin, in | 0.5444 | 0 | 0.5444 | OK |   |
| R5 | Pilot alone, full tanks, least CG margin, in | 3.4832 | 0 | 3.4832 | OK | No ballast needed. |
| R6 | Main unit load, lb | 1463.01 | 1750 | 286.989 | OK | Aft limit, 3,800 lb |
| R6 | Nose unit load, lb | 575.212 | 620 | 44.7879 | OK | Forward limit, 3,800 lb |
| R6 | Nose load left on the 1 in 9 ramp, % of weight | 0.1361 | 0 | 0.1361 | OK | Does not sit on its tail. |
| R6 | Turnover angle, deg | 59.1675 | 63 | 3.8325 | OK | Usual design limit |
| R7 | Fin tip above hangar floor, in | 146.305 | 149 | 2.6951 | OK | After the 2 in of air the customer asked for |
| R7 | Width over chines on the ramp, in | 136 | 138 | 2 | OK | Spray rails may use the 2 in. |
| R8 | Cn-beta at FS 49.0, per rad | 0.0755 | 0.071 | 0.0045 | OPEN | Middle estimate is above the limit, but the range runs from 0.050 to 0.091. Open until flight test. |
| R9 | Forward pad, lb | 5591.74 | 7900 | 2308.26 | OK | First look, bow landing |
| R9 | Aft pad, lb | 7119.33 | 9400 | 2280.67 | OK | First look, stern landing |
| R10 | Hull length, in | 224 | 226 | 2 | OK |   |
| R11 | Door sweep clear above struts, in | 2.5 | 0 | 2.5 | OK | One step between deck and sill. |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on yellow is typed in. Change these and the live sheets follow. The green sheets come from the Python code and must be rerun. |   |   |   |
| Item | Value | Unit | Source or reason |
| Concept dimensions (our choice) |   |   |   |
| Float length | 224 | in | R10 allows 226. 2 in kept for tolerance. |
| Float beam at chine | 33 | in | Beam loading needs at least 32.7 in at 3,800 lb. |
| Float depth, keel baseline to deck edge at step | 27 | in | Two flooded compartments set this, not the 80 percent rule. |
| Rig angle, keel baseline nose down from level line | 2.5 | deg | Delivered sets run 1.0 to 3.0. Larger angle raises the propeller and lowers the fin. |
| Step, fuselage station | 65.5 | in | Balances bow and stern flooding between the forward and aft CG limits. |
| Keel baseline at step, waterline | -23.5 | in | Middle of the window between propeller clearance and hangar door. |
| Float spacing, centerline to centerline | 103 | in | 138.0 over the hulls is allowed by the ramp. 1.0 each side left for spray rails. |
| Main box front face aft of step | 2.5 | in | IDS-380 allows 2.0 to 6.0. |
| Nose box center from bow | 27 | in | IDS-380: deck half-breadth 8.0 or more over the box. |
| Bulkhead 1 from bow | 39.5 | in | 1.5 aft of the nose box. |
| Bulkhead 2 from bow | 56.5 | in | Set by the two-compartment cases. |
| Bulkhead 3 from bow | 73.5 | in | Set by the two-compartment cases. |
| Bulkhead 4 from bow | 90.5 | in | Set by the two-compartment cases. |
| Bulkhead 5 from bow | 108.5 | in | Set by the two-compartment cases. |
| Bulkhead 6 from bow | 128 | in | Meets the main box side walls. Under the aft strut. |
| Bulkhead 7 from bow | 155.2 | in | Rear face of the main box. |
| Bulkhead 8 from bow | 178 | in | Set by the two-compartment cases. |
| Ventral fin root leading edge, FS | 177 | in | Root carried on the machined frames at FS 196 and FS 214. |
| Ventral fin root leading edge, WL | 37.5375 | in | On the tailcone lower line. |
| Ventral fin tip leading edge, FS | 192 | in | Root carried on the machined frames at FS 196 and FS 214. |
| Ventral fin tip leading edge, WL | 19 | in | Lower edge kept no lower than the line from the main tire to the float stern. |
| Ventral fin tip trailing edge, FS | 235 | in | Root carried on the machined frames at FS 196 and FS 214. |
| Ventral fin tip trailing edge, WL | 19 | in | Lower edge kept no lower than the line from the main tire to the float stern. |
| Ventral fin root trailing edge, FS | 238 | in | Root carried on the machined frames at FS 196 and FS 214. |
| Ventral fin root trailing edge, WL | 51 | in | On the tailcone lower line. |
| Airplane, 41-00-001 Rev D and SM-118 |   |   |   |
| Maximum weight on floats | 3800 | lb | SM-118. S/N 41-0212 and up. Strut lug goes negative at 3,835 lb. |
| Landplane maximum weight | 3600 | lb | 41-00-001 |
| Stall, flaps 40, at 3,600 lb | 54 | kt | 41-00-001 |
| Cruise, 75 percent, landplane | 138 | kt | 41-00-001 |
| Fuel flow, 75 percent | 15.5 | gal/h | 41-00-001 |
| Usable fuel | 80 | gal | 41-00-001 |
| Fuel weight | 6 | lb/gal | 41-00-001 |
| Rate of climb, landplane, sea level | 985 | ft/min | 41-00-001 |
| Wing area | 176.1 | sq ft | 41-00-001 |
| Span | 36 | ft | 41-00-001 |
| Fin tip, waterline | 113.5 | in | Flat from FS 216 to FS 240 |
| Fin tip, forward end | 216 | in | Highest point once the airplane sits nose up |
| Propeller disc, FS | -44 | in | 41-00-001 |
| Propeller tip at bottom, WL | 11 | in | Axis WL 52.0 less 41.0 |
| Door sill, WL | 30.5 | in | 41-00-001 |
| Cn-beta, landplane, CG FS 49.0 | 0.071 | /rad | FT-41-22 |
| Aft CG limit | 49 | FS | SM-118 |
| Forward pad limit, down load | 7900 | lb | SM-118, each |
| Aft pad limit, down load | 9400 | lb | SM-118, each |
| Forward pad limit, side | 2650 | lb | SM-118, each |
| Aft pad limit, side | 2900 | lb | SM-118, each |
| AG-380 gear, IDS-380 Issue 4 |   |   |   |
| Main box length | 34 | in |   |
| Main box width | 12.5 | in |   |
| Main box top above keel baseline | 15 | in |   |
| Nose box length | 22 | in |   |
| Nose box width | 8.5 | in |   |
| Nose box top above keel baseline | 18 | in |   |
| Main wheel aft of box front face | 7.5 | in |   |
| Tire contact below keel, 3,800 lb | 14.5 | in |   |

… (31 more rows in the original file)

**Sheet: Float records**

| What delivered floats actually weighed |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From SB\_float\_weights\_and\_rigging.xlsx. Delivered weights are used, not concept estimates. |   |   |   |   |   |   |   |   |   |   |   |   |
| Design | Structure | Type | Airplane max weight | L | B | D | Hulls, pair, estimate | Hulls, pair, delivered | Rigging | Systems | Cruise loss, kt | Used here |
| SB-08 | Aluminum | Straight | 2200 | 176 | 28 | 20.5 | 237 | 251 | 46 | 17 | 9 | 0 |
| SB-09 | Aluminum | Amphibious | 2550 | 186 | 29 | 22.5 | 263 | 289 | 66 | 30 | 16 | 1 |
| SB-10 | Aluminum | Straight | 3350 | 206 | 31.5 | 25 | 323 | 346 | 61 | 24 | 11 | 0 |
| SB-12 | Aluminum | Straight | 2900 | 200 | 30 | 24 | 305 | 320 | 58 | 23 | 10 | 0 |
| SB-14 | Aluminum | Amphibious | 3500 | 212 | 32.5 | 26 | 345 | 376 | 81 | 35 | 17 | 1 |
| SB-15 | Aluminum | Straight | 2950 | 196 | 30.5 | 23.5 | 292 | 312 | 55 | 22 | 10 | 0 |
| SB-17 | Carbon/epoxy | Amphibious | 3600 | 214 | 33 | 26 | 227 | 261 | 83 | 36 | 16 | 0 |
| SB-19 | Aluminum | Amphibious | 4200 | 232 | 35 | 28 | 406 | 438 | 94 | 42 | 18 | 1 |
| SB-21 | Aluminum | Amphibious | 3050 | 198 | 31 | 24.5 | 307 | 328 | 73 | 32 | 17 | 1 |
| Design | L x (B + D) | Delivered, lb per 1,000 sq in | Delivered / estimate |   |   |   |   |   |   |   |   |   |
| SB-08 | 8536 | 29.4049 | 1.0591 |   |   |   |   |   |   |   |   |   |
| SB-09 | 9579 | 30.1702 | 1.0989 |   |   |   |   |   |   |   |   |   |
| SB-10 | 11639 | 29.7276 | 1.0712 |   |   |   |   |   |   |   |   |   |
| SB-12 | 10800 | 29.6296 | 1.0492 |   |   |   |   |   |   |   |   |   |
| SB-14 | 12402 | 30.3177 | 1.0899 |   |   |   |   |   |   |   |   |   |
| SB-15 | 10584 | 29.4785 | 1.0685 |   |   |   |   |   |   |   |   |   |
| SB-17 | 12626 | 20.6716 | 1.1498 |   |   |   |   |   |   |   |   |   |
| SB-19 | 14616 | 29.9672 | 1.0788 |   |   |   |   |   |   |   |   |   |
| SB-21 | 10989 | 29.848 | 1.0684 |   |   |   |   |   |   |   |   |   |
| Used for the E-41 (aluminum amphibious sets only; SB-17 is carbon and is left out) |   |   |   |   |   |   |   |   |   |   |   |   |
| Hull weight, lb per 1,000 sq in of L x (B + D) | 30.0758 |   |   |   |   |   |   |   |   |   |   |   |
| Rigging, lb per lb of airplane weight, slope | 0.0171 |   |   |   |   |   |   |   |   |   |   |   |
| Rigging, intercept, lb | 21.5968 |   |   |   |   |   |   |   |   |   |   |   |
| Systems, slope | 0.0074 |   |   |   |   |   |   |   |   |   |   |   |
| Systems, intercept, lb | 10.3065 |   |   |   |   |   |   |   |   |   |   |   |
| Cruise loss, mean, kt | 17 |   |   |   |   |   |   |   |   |   |   |   |
| The hull figure varies only from 29.8 to 30.3 across four amphibious sets, about 1 percent or 4 lb on this pair. Concept estimates ran 7 to 10 percent light. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weights**

| Empty weight and CG on floats |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Landplane items from WB-41-31. Flag 1 stays on the airplane, 0 comes off. Float item arms are turned from keel axes to FS and WL. |   |   |   |   |   |   |   |   |   |   |
| Landplane item | Weight | FS | WL | Flag | Kept, lb | FS moment | WL moment |   |   |   |
| Wing panels, L &amp; R, with ailerons and flaps | 386.4 | 54.1 | 84.5 | 1 | 386.4 | 20904.2 | 32650.8 |   |   |   |
| Wing struts and fairings, L &amp; R | 39.2 | 44.8 | 55 | 1 | 39.2 | 1756.16 | 2156 |   |   |   |
| Fuselage shell, cabin structure, doors | 359.8 | 60.6 | 47.5 | 1 | 359.8 | 21803.9 | 17090.5 |   |   |   |
| Tailcone (FS 142 to FS 236) | 44.6 | 181 | 50 | 1 | 44.6 | 8072.6 | 2230 |   |   |   |
| Horizontal tail and elevator | 47.3 | 221.5 | 57 | 1 | 47.3 | 10477 | 2696.1 |   |   |   |
| Fin and rudder | 29.7 | 222 | 84 | 1 | 29.7 | 6593.4 | 2494.8 |   |   |   |
| Engine, 300 hp, dry, with accessories | 478.5 | -19 | 50.5 | 1 | 478.5 | -9091.5 | 24164.2 |   |   |   |
| Engine mount, baffles, exhaust, cowling | 92.6 | -16 | 48 | 1 | 92.6 | -1481.6 | 4444.8 |   |   |   |
| Propeller, three-blade 82 in, and spinner | 80.6 | -44 | 52 | 1 | 80.6 | -3546.4 | 4191.2 |   |   |   |
| Oil, 11 qt | 20.6 | -15 | 42 | 1 | 20.6 | -309 | 865.2 |   |   |   |
| Battery, box and cables | 34.6 | -4 | 40 | 1 | 34.6 | -138.4 | 1384 |   |   |   |
| Electrical, avionics and panel | 78.5 | 18.5 | 55.5 | 1 | 78.5 | 1452.25 | 4356.75 |   |   |   |
| Flight controls | 33 | 64 | 50 | 1 | 33 | 2112 | 1650 |   |   |   |
| Fuel system, with 3 gal unusable | 44.7 | 49 | 82 | 1 | 44.7 | 2190.3 | 3665.4 |   |   |   |
| Cabin interior and soundproofing | 46.2 | 64 | 43 | 1 | 46.2 | 2956.8 | 1986.6 |   |   |   |
| Seats, six | 72.6 | 66 | 39 | 1 | 72.6 | 4791.6 | 2831.4 |   |   |   |
| Exterior paint | 16.4 | 84 | 57 | 1 | 16.4 | 1377.6 | 934.8 |   |   |   |
| Main landing gear: spring legs, wheels, tires, brakes | 146.8 | 57.5 | 13.5 | 0 | 0 | 0 | 0 |   |   |   |
| Main gear fairings and steps | 11.4 | 55 | 14 | 0 | 0 | 0 | 0 |   |   |   |
| Nose landing gear: fork, oleo, wheel, tire, steering | 53.6 | -9 | 18 | 0 | 0 | 0 | 0 |   |   |   |
| Nose wheel fairing | 4.6 | -9 | 9 | 0 | 0 | 0 | 0 |   |   |   |
| Landplane empty, as weighed | 2121.7 | 36.9822 | 53.231 |   |   |   |   |   |   |   |
| Landplane with wheel gear removed | 1905.3 | 36.6981 | 57.6248 |   |   |   |   |   |   |   |
| Float item | Weight | x, gear down | z, gear down |   | x, gear up | z, gear up | FS down | WL down | FS up | WL up |
| Bare hulls, pair | 404.218 | 108.17 | 17.2399 |   | 108.17 | 17.2399 | 54.2085 | -6.7367 | 54.2085 | -6.7367 |
| Struts, spreader bars, wires, fork ends | 86.629 |   |   |   |   |   | 40 | 10 | 40 | 10 |
| Cross-tubes between left and right pads | 6 |   |   |   |   |   | 40 | 23.5 | 40 | 23.5 |
| Water rudders, pump-outs, cleats, steps | 38.2419 | 138.88 | 21.6 |   | 138.88 | 21.6 | 84.6986 | -1.0412 | 84.6986 | -1.0412 |
| AG-380 main units | 97 | 128.72 | -6 |   | 141.72 | 9 | 75.7522 | -29.0581 | 88.0855 | -13.5053 |
| AG-380 nose units | 67 | 27 | -5 |   | 32 | 11 | -25.9146 | -32.496 | -21.6173 | -16.2931 |
| AG-380 hydraulic pack, lines, selector, lights | 27 |   |   |   |   |   | 38 | 33 | 38 | 33 |
| Ventral fin and its fittings | 14.8589 |   |   |   |   |   | 209 | 35 | 209 | 35 |
| Fairings over landplane gear fittings | 3 |   |   |   |   |   | 40 | 25 | 40 | 25 |
| Added for floats | 743.948 |   |   |   |   |   |   |   |   |   |
| Empty on floats | Weight | FS | WL |   |   |   |   |   |   |   |
| Gear down | 2649.25 | 41.008 | 39.4554 |   |   |   |   |   |   |   |
| Gear up | 2649.25 | 41.5682 | 40.4346 |   |   |   |   |   |   |   |
| Useful load at maximum weight | 1150.75 |   |   |   |   |   |   |   |   |   |
| More than the landplane | 527.548 |   |   |   |   |   |   |   |   |   |
| Hull, rigging and systems weights are delivered figures. Gear is the maker's weighed figure. The number of bulkheads in the delivered sets is not in our records, so nine compartments could add a few pounds. |   |   |   |   |   |   |   |   |   |   |
| Arms of rigging, fin and fairings are scaled from the layout. Seats: all six stay. Taking out the unused rear seat would give back 12.1 lb. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fuel and range**

| Fuel, payload and range on floats |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Customer trip from the Northport visit notes. Speeds at 75 percent power, 5,000 ft. |   |   |   |   |   |   |
| Customer trip, Northport to the island and back, five people |   |   |   |   |   |   |
| Cruise on floats, kt | 121 |   |   |   |   |   |
| Cruise time, both ways, h | 0.5124 |   |   |   |   |   |
| One way, minutes | 15.3719 |   |   |   |   |   |
| Cruise fuel, gal | 7.9421 |   |   |   |   |   |
| Start, taxi and takeoff, two times, gal | 3 |   |   |   |   |   |
| Reserve, gal | 7.75 |   |   |   |   |   |
| Fuel to load, gal | 18.6921 |   |   |   |   |   |
| Takeoff weight, lb | 3781.4 |   |   |   |   |   |
| Below maximum weight, lb | 18.599 |   |   |   |   |   |
| Same, gal | 3.0998 |   |   |   |   |   |
| Same, minutes at 75 percent | 11.9993 |   |   |   |   |   |
| RFC requirement R4 |   |   |   |   |   |   |
| Fuel for 3.0 h, reserve and one takeoff, gal | 55.75 |   |   |   |   |   |
| Useful load needed, lb | 1364.5 |   |   |   |   |   |
| Useful load available, lb | 1150.75 |   |   |   |   |   |
| Over maximum weight by, lb | 213.748 |   |   |   |   |   |
| Fuel that can be carried with five people and 80 lb, gal | 20.1253 |   |   |   |   |   |
| Cruise time left after takeoff and reserve, h | 0.7016 |   |   |   |   |   |
| Short of 3.0 h by, h | 2.2984 |   |   |   |   |   |
| Short by, gal | 35.6247 |   |   |   |   |   |
| Distance in that time, still air, nm | 84.8976 |   |   |   |   |   |
| What can be traded: 80 lb of bags, one takeoff, 30 minute reserve, tanks limited to 80 gal |   |   |   |   |   |   |
| People on board | Number | Fuel, gal | Cruise time, h | Distance, nm | Takeoff weight | 3.0 h met |
| Pilot and 4 passengers | 5 | 20.1253 | 0.7016 | 84.8976 | 3800 | NO |
| Pilot and 3 passengers | 4 | 51.792 | 2.7446 | 332.102 | 3800 | NO |
| Pilot and 2 passengers | 3 | 80 | 4.5645 | 552.307 | 3779.25 | OK |
| Pilot and 1 passenger | 2 | 80 | 4.5645 | 552.307 | 3589.25 | OK |
| Pilot alone | 1 | 80 | 4.5645 | 552.307 | 3399.25 | OK |
| Speeds and climb, rough check only |   |   |   |   |   |   |
| Stall, flaps 40, at maximum weight, kt | 55.4797 | 61 max, 23.49 |   |   |   |   |
| Power at propeller at 75 percent, 0.82 efficiency, hp | 184.5 |   |   |   |   |   |
| Dynamic pressure at landplane cruise, lb/sq ft (TAS, 5,000 ft) | 55.5521 |   |   |   |   |   |
| Same on floats | 42.7083 |   |   |   |   |   |
| Parasite drag area, landplane, sq ft | 6.4673 |   |   |   |   |   |
| Same on floats | 9.0418 |   |   |   |   |   |
| Extra power at 80 kt, sea level, hp | 19.186 |   |   |   |   |   |
| Rate of climb on floats, sea level, ft/min | 766.543 |   |   |   |   |   |
| Climb gradient | 0.0946 | 6.7% min, 23.65 |   |   |   |   |
| Takeoff performance is later work. The climb figure assumes 80 kt, 0.82 propeller efficiency and Oswald factor 0.75. |   |   |   |   |   |   |

**Sheet: Loading**

| Loading cases against the SM-118 limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| People at 190 lb unless typed otherwise. Gear down and gear up. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Front, incl. pilot | Middle | Rear | Bags, lb | Fuel, gal | Weight | CG gear down | CG gear up | Fwd limit | Aft limit | Fwd margin | Aft margin | Result |
| CUSTOMER TRIP, SEATED BY THE RULE |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ramp, Northport, outbound | 2 | 2 | 1 | 70 | 18.6921 | 3781.4 | 47.8546 | 48.2472 | 41.8512 | 49 | 6.0034 | 0.7528 | OK |
| After takeoff | 2 | 2 | 1 | 70 | 17.1921 | 3772.4 | 47.8555 | 48.2489 | 41.7792 | 49 | 6.0763 | 0.7511 | OK |
| Landing at the island | 2 | 2 | 1 | 70 | 13.2211 | 3748.57 | 47.8578 | 48.2537 | 41.5886 | 49 | 6.2692 | 0.7463 | OK |
| After takeoff from the island | 2 | 2 | 1 | 70 | 11.7211 | 3739.57 | 47.8586 | 48.2555 | 41.5166 | 49 | 6.342 | 0.7445 | OK |
| Landing at Northport, 30 minutes left | 2 | 2 | 1 | 70 | 7.75 | 3715.75 | 47.8609 | 48.2604 | 41.326 | 49 | 6.5349 | 0.7396 | OK |
| Pilot alone back from the island, reserve fuel | 1 | 0 | 0 | 0 | 7.75 | 2885.75 | 40.8487 | 41.3631 | 35 | 49 | 5.8487 | 7.6369 | OK |
| PILOT ALONE TO GREEN BAY |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full tanks | 1 | 0 | 0 | 0 | 80 | 3319.25 | 41.7174 | 42.1645 | 38.2342 | 49 | 3.4832 | 6.8355 | OK |
| Landing, 30 minutes left | 1 | 0 | 0 | 0 | 7.75 | 2885.75 | 40.8487 | 41.3631 | 35 | 49 | 5.8487 | 7.6369 | OK |
| RFC USEFUL LOAD, R4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As written, 3.0 h fuel | 2 | 2 | 1 | 80 | 55.75 | 4013.75 | 48.0172 | 48.387 | 43.71 | 49 | 4.3073 | 0.613 | NO |
| Fuel cut to 3,800 lb | 2 | 2 | 1 | 80 | 20.1253 | 3800 | 48.0463 | 48.4369 | 42 | 49 | 6.0463 | 0.5631 | OK |
| Same, landing | 2 | 2 | 1 | 80 | 7.75 | 3725.75 | 48.0572 | 48.4556 | 41.406 | 49 | 6.6512 | 0.5444 | OK |
| Three passengers, fuel to 3,800 lb | 2 | 2 | 0 | 80 | 51.792 | 3800 | 45.5213 | 45.9119 | 42 | 49 | 3.5213 | 3.0881 | OK |
| Two passengers, 3.0 h fuel | 2 | 1 | 0 | 80 | 55.75 | 3633.75 | 44.3589 | 44.7674 | 40.67 | 49 | 3.6889 | 4.2326 | OK |
| SEATING THE RULE FORBIDS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Four passengers, two in rear, front seat empty | 1 | 2 | 2 | 70 | 18.6921 | 3781.4 | 50.9196 | 51.3122 | 41.8512 | 49 | 9.0684 | -2.3122 | NO |
| Four passengers, two in rear, one in middle | 2 | 1 | 2 | 70 | 18.6921 | 3781.4 | 49.362 | 49.7545 | 41.8512 | 49 | 7.5108 | -0.7545 | NO |
| Three passengers, front seat empty | 1 | 2 | 1 | 80 | 7.75 | 3535.75 | 48.6514 | 49.0712 | 39.9043 | 49 | 8.7471 | -0.0712 | NO |
| The R4 case as written fails on weight only. The three cases under the last heading are there to show why the rule is needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Seat arms: front 37.0, middle 68.0, rear 98.0, bags 121.0, fuel 47.5 (WB-41-31). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Seating**

| Every way to seat up to five people |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Aft check: 80 lb of bags, gear up, 30 minutes of fuel. Forward check: no bags, gear down, the worse of low fuel and as much fuel as weight allows. |   |   |   |   |   |   |   |   |   |   |
| Front, incl. pilot | Middle | Rear | Weight, aft check | CG, aft check | Aft margin | Fwd margin, low fuel | Fwd margin, most fuel | Inside limits | Rule allows | Rule safe |
| 1 | 0 | 0 | 2965.75 | 43.5112 | 5.4888 | 5.8487 | 3.4832 | yes | yes | OK |
| 1 | 0 | 1 | 3155.75 | 46.7919 | 2.2081 | 8.0234 | 5.0648 | yes | no | OK |
| 1 | 0 | 2 | 3345.75 | 49.6999 | -0.6999 | 9.6773 | 6.3049 | no | no | OK |
| 1 | 1 | 0 | 3155.75 | 44.9856 | 4.0144 | 6.1702 | 3.4405 | yes | no | OK |
| 1 | 1 | 1 | 3345.75 | 47.9962 | 1.0038 | 7.9319 | 4.7641 | yes | no | OK |
| 1 | 1 | 2 | 3535.75 | 50.6833 | -1.6833 | 9.3388 | 6.524 | no | no | OK |
| 1 | 2 | 0 | 3345.75 | 46.2926 | 2.7074 | 6.1865 | 3.2232 | yes | no | OK |
| 1 | 2 | 1 | 3535.75 | 49.0712 | -0.0712 | 7.6893 | 5.024 | no | no | OK |
| 1 | 2 | 2 | 3725.75 | 51.5664 | -2.5664 | 8.8697 | 7.549 | no | no | OK |
| 2 | 0 | 0 | 3155.75 | 43.1192 | 5.8808 | 4.2552 | 1.7621 | yes | yes | OK |
| 2 | 0 | 1 | 3345.75 | 46.2358 | 2.7642 | 6.1284 | 3.1719 | yes | yes | OK |
| 2 | 0 | 2 | 3535.75 | 49.0174 | -0.0174 | 7.6344 | 4.974 | no | no | OK |
| 2 | 1 | 0 | 3345.75 | 44.5321 | 4.4679 | 4.383 | 1.631 | yes | yes | OK |
| 2 | 1 | 1 | 3535.75 | 47.4053 | 1.5947 | 5.9849 | 3.474 | yes | yes | OK |
| 2 | 1 | 2 | 3725.75 | 49.9855 | -0.9855 | 7.2541 | 5.999 | no | no | OK |
| 2 | 2 | 0 | 3535.75 | 45.7932 | 3.2068 | 4.3355 | 1.974 | yes | yes | OK |
| 2 | 2 | 1 | 3725.75 | 48.4556 | 0.5444 | 5.6906 | 4.499 | yes | yes | OK |
| Rule: fill the seat beside the pilot first. Never more than one person in the rear row. Heaviest people forward. Work out the CG if bags are over 80 lb. |   |   |   |   |   |   |   |   |   |   |
| Some patterns the rule forbids are inside the limits by a small amount. The rule is kept short so that a pilot can use it at the dock. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Flotation**

| Hull size, buoyancy and compartments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SB-12 offsets scaled. Wheel boxes are open to the water and are deducted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Offsets, one float, outside of skin (parent x factors) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Length, beam, depth factor | 1.12 | 1.1 | 1.125 |   |   |   |   |   |   |   |   |   |   |   |
| Station | X | Keel Z | Chine Y | Chine Z | Deck Y | Deck Z | Deck CL Z | Parent X | Keel Z | Chine Y | Chine Z | Deck Y | Deck Z | Deck CL Z |
| bow | 0 | 22.725 | 1.76 | 23.5125 | 1.76 | 25.2 | 25.425 | 0 | 20.2 | 1.6 | 20.9 | 1.6 | 22.4 | 22.6 |
|   | 5.6 | 16.65 | 5.94 | 20.925 | 5.06 | 25.875 | 26.325 | 5 | 14.8 | 5.4 | 18.6 | 4.6 | 23 | 23.4 |
|   | 11.2 | 12.6 | 8.58 | 18.7875 | 7.37 | 26.4375 | 27.1125 | 10 | 11.2 | 7.8 | 16.7 | 6.7 | 23.5 | 24.1 |
|   | 22.4 | 7.3125 | 11.88 | 15.3 | 10.23 | 27.1125 | 28.125 | 20 | 6.5 | 10.8 | 13.6 | 9.3 | 24.1 | 25 |
|   | 33.6 | 3.9375 | 13.97 | 12.7125 | 11.99 | 27.45 | 28.6875 | 30 | 3.5 | 12.7 | 11.3 | 10.9 | 24.4 | 25.5 |
|   | 44.8 | 1.9125 | 15.29 | 10.6875 | 13.2 | 27.5625 | 28.9125 | 40 | 1.7 | 13.9 | 9.5 | 12 | 24.5 | 25.7 |
|   | 56 | 0.7875 | 16.06 | 9.1125 | 13.86 | 27.5625 | 28.9125 | 50 | 0.7 | 14.6 | 8.1 | 12.6 | 24.5 | 25.7 |
|   | 67.2 | 0.225 | 16.5 | 8.1 | 14.19 | 27.45 | 28.8 | 60 | 0.2 | 15 | 7.2 | 12.9 | 24.4 | 25.6 |
|   | 78.4 | 0 | 16.5 | 7.5375 | 14.19 | 27.3375 | 28.6875 | 70 | 0 | 15 | 6.7 | 12.9 | 24.3 | 25.5 |
|   | 89.6 | 0 | 16.5 | 7.2 | 14.19 | 27.225 | 28.575 | 80 | 0 | 15 | 6.4 | 12.9 | 24.2 | 25.4 |
|   | 100.8 | 0 | 16.5 | 6.975 | 14.19 | 27.1125 | 28.4625 | 90 | 0 | 15 | 6.2 | 12.9 | 24.1 | 25.3 |
|   | 112 | 0 | 16.5 | 6.8625 | 14.19 | 27 | 28.35 | 100 | 0 | 15 | 6.1 | 12.9 | 24 | 25.2 |
| step, fwd face | 118.72 | 0 | 16.5 | 6.8625 | 14.19 | 27 | 28.35 | 106 | 0 | 15 | 6.1 | 12.9 | 24 | 25.2 |
| step, aft face | 118.72 | 1.6875 | 16.5 | 8.55 | 14.19 | 27 | 28.35 | 106 | 1.5 | 15 | 7.6 | 12.9 | 24 | 25.2 |
|   | 134.4 | 3.6 | 16.5 | 10.35 | 14.19 | 26.8875 | 28.2375 | 120 | 3.2 | 15 | 9.2 | 12.9 | 23.9 | 25.1 |
|   | 145.6 | 4.95 | 16.28 | 11.475 | 13.97 | 26.6625 | 28.0125 | 130 | 4.4 | 14.8 | 10.2 | 12.7 | 23.7 | 24.9 |
|   | 156.8 | 6.3 | 15.84 | 12.6 | 13.64 | 26.4375 | 27.7875 | 140 | 5.6 | 14.4 | 11.2 | 12.4 | 23.5 | 24.7 |
|   | 168 | 7.65 | 15.07 | 13.6125 | 12.98 | 26.1 | 27.45 | 150 | 6.8 | 13.7 | 12.1 | 11.8 | 23.2 | 24.4 |
|   | 179.2 | 9 | 13.86 | 14.4 | 11.99 | 25.7625 | 27 | 160 | 8 | 12.6 | 12.8 | 10.9 | 22.9 | 24 |
|   | 190.4 | 10.35 | 12.21 | 15.075 | 10.67 | 25.425 | 26.4375 | 170 | 9.2 | 11.1 | 13.4 | 9.7 | 22.6 | 23.5 |
|   | 201.6 | 11.7 | 9.9 | 15.6375 | 8.8 | 25.0875 | 25.875 | 180 | 10.4 | 9 | 13.9 | 8 | 22.3 | 23 |
|   | 212.8 | 13.05 | 6.6 | 15.975 | 6.05 | 24.75 | 25.3125 | 190 | 11.6 | 6 | 14.2 | 5.5 | 22 | 22.5 |
| stern | 224 | 14.4 | 1.98 | 16.2 | 1.98 | 24.4125 | 24.6375 | 200 | 12.8 | 1.8 | 14.4 | 1.8 | 21.7 | 21.9 |
| Compartments |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compartment | From x | To x | Volume, cu ft | Buoyancy, lb | Percent of mean |   |   |   |   |   |   |   |   |   |
| 1 | 0 | 39.5 | 5.874 | 366.535 | 0.8539 |   |   |   |   |   |   |   |   |   |
| 2 | 39.5 | 56.5 | 6.3912 | 398.813 | 0.9291 |   |   |   |   |   |   |   |   |   |
| 3 | 56.5 | 73.5 | 7.2029 | 449.462 | 1.0471 |   |   |   |   |   |   |   |   |   |
| 4 | 73.5 | 90.5 | 7.39 | 461.139 | 1.0743 |   |   |   |   |   |   |   |   |   |
| 5 | 90.5 | 108.5 | 7.8339 | 488.838 | 1.1389 |   |   |   |   |   |   |   |   |   |
| 6 | 108.5 | 128 | 7.5485 | 471.024 | 1.0974 |   |   |   |   |   |   |   |   |   |
| 7 | 128 | 155.2 | 7.6535 | 477.576 | 1.1126 |   |   |   |   |   |   |   |   |   |
| 8 | 155.2 | 178 | 6.1291 | 382.457 | 0.891 |   |   |   |   |   |   |   |   |   |
| 9 | 178 | 224 | 5.8859 | 367.283 | 0.8557 |   |   |   |   |   |   |   |   |   |
| Total |   |   | 61.9091 | 3863.13 |   |   |   |   |   |   |   |   |   |   |
| Checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Low | High | Result |   |   |   |   |   |   |   |   |   |   |
| Each float carries, lb | 1900 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buoyancy needed, 180 percent (23.751(a)(1)) | 3420 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reserve over load carried | 1.0332 | 0.8 |   | OK |   |   |   |   |   |   |   |   |   |   |
| Length factor | 1.12 | 0.92 | 1.13 | OK |   |   |   |   |   |   |   |   |   |   |
| Beam factor | 1.1 | 0.9 | 1.13 | OK |   |   |   |   |   |   |   |   |   |   |
| Depth factor | 1.125 | 0.9 | 1.15 | OK |   |   |   |   |   |   |   |   |   |   |
| Depth / beam factor | 1.0227 | 0.93 | 1.07 | OK |   |   |   |   |   |   |   |   |   |   |
| Beam loading | 1.4641 | 1.05 | 1.5 | OK |   |   |   |   |   |   |   |   |   |   |
| Compartments, number | 9 | 4 |   | OK |   |   |   |   |   |   |   |   |   |   |
| Smallest compartment / mean | 0.8539 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest compartment / mean | 1.1389 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buoyancy lost to wheel boxes, lb | 219.211 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23.751(b) asks for at least four compartments of about equal volume. The end compartments are the smallest because flooding an end pair is the hardest case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sections**

| One float cut into 224 slices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds Flotation, Weights, Water loads and Yaw stability. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slice | x0 | x1 | Mid x | Row | Part | Keel Z | Chine Y | Chine Z | Deck Y | Deck Z | Deck CL Z | Section, sq in | Main box, sq in | Nose box, sq in | Girth, in |
| 1 | 0 | 1 | 0.5 | 1 | 0.0893 | 22.1826 | 2.1332 | 23.2815 | 2.0546 | 25.2603 | 25.5054 | 11.1346 | -109.905 | -44.8566 | 12.8984 |
| 2 | 1 | 2 | 1.5 | 1 | 0.2679 | 21.0978 | 2.8796 | 22.8194 | 2.6439 | 25.3808 | 25.6661 | 19.86 | -99.5764 | -37.1301 | 17.1731 |
| 3 | 2 | 3 | 2.5 | 1 | 0.4464 | 20.0129 | 3.6261 | 22.3574 | 3.2332 | 25.5013 | 25.8268 | 31.1187 | -87.9175 | -28.7883 | 21.4719 |
| 4 | 3 | 4 | 3.5 | 1 | 0.625 | 18.9281 | 4.3725 | 21.8953 | 3.8225 | 25.6219 | 25.9875 | 44.9108 | -75.6095 | -20.1463 | 25.7822 |
| 5 | 4 | 5 | 4.5 | 1 | 0.8036 | 17.8433 | 5.1189 | 21.4333 | 4.4118 | 25.7424 | 26.1482 | 61.2363 | -62.9362 | -11.3355 | 30.099 |
| 6 | 5 | 6 | 5.5 | 1 | 0.9821 | 16.7585 | 5.8654 | 20.9712 | 5.0011 | 25.8629 | 26.3089 | 80.0953 | -50.0372 | -2.4203 | 34.4198 |
| 7 | 6 | 7 | 6.5 | 2 | 0.1607 | 15.9991 | 6.3643 | 20.5815 | 5.4313 | 25.9654 | 26.4516 | 95.3103 | -40.6143 | 4.0024 | 37.519 |
| 8 | 7 | 8 | 7.5 | 2 | 0.3393 | 15.2759 | 6.8357 | 20.1998 | 5.8438 | 26.0658 | 26.5922 | 111.113 | -31.5861 | 10.1442 | 40.4824 |
| 9 | 8 | 9 | 8.5 | 2 | 0.5179 | 14.5527 | 7.3071 | 19.8181 | 6.2562 | 26.1663 | 26.7328 | 128.123 | -22.5562 | 16.2867 | 43.4461 |
| 10 | 9 | 10 | 9.5 | 2 | 0.6964 | 13.8295 | 7.7786 | 19.4364 | 6.6688 | 26.2667 | 26.8734 | 146.34 | -13.5252 | 22.4298 | 46.4099 |
| 11 | 10 | 11 | 10.5 | 2 | 0.875 | 13.1062 | 8.25 | 19.0547 | 7.0812 | 26.3672 | 27.0141 | 165.765 | -4.4931 | 28.5734 | 49.3738 |
| 12 | 11 | 12 | 11.5 | 3 | 0.0268 | 12.4584 | 8.6684 | 18.6941 | 7.4466 | 26.4556 | 27.1396 | 184.224 | 3.6703 | 34.1104 | 52.0266 |
| 13 | 12 | 13 | 12.5 | 3 | 0.1161 | 11.9863 | 8.963 | 18.3827 | 7.702 | 26.5158 | 27.23 | 198.371 | 9.7948 | 38.2265 | 53.9534 |
| 14 | 13 | 14 | 13.5 | 3 | 0.2054 | 11.5142 | 9.2577 | 18.0713 | 7.9573 | 26.5761 | 27.3204 | 213.037 | 15.9052 | 42.336 | 55.8807 |
| 15 | 14 | 15 | 14.5 | 3 | 0.2946 | 11.0421 | 9.5523 | 17.7599 | 8.2127 | 26.6364 | 27.4108 | 228.221 | 22.0026 | 46.4395 | 57.8082 |
| 16 | 15 | 16 | 15.5 | 3 | 0.3839 | 10.57 | 9.847 | 17.4485 | 8.468 | 26.6967 | 27.5012 | 243.925 | 28.0883 | 50.5377 | 59.7361 |
| 17 | 16 | 17 | 16.5 | 3 | 0.4732 | 10.0979 | 10.1416 | 17.1372 | 8.7234 | 26.7569 | 27.5916 | 260.148 | 34.1632 | 54.6309 | 61.6643 |
| 18 | 17 | 18 | 17.5 | 3 | 0.5625 | 9.6258 | 10.4362 | 16.8258 | 8.9787 | 26.8172 | 27.682 | 276.889 | 40.2284 | 58.7195 | 63.5928 |
| 19 | 18 | 19 | 18.5 | 3 | 0.6518 | 9.1537 | 10.7309 | 16.5144 | 9.2341 | 26.8775 | 27.7724 | 294.15 | 46.2846 | 62.804 | 65.5215 |
| 20 | 19 | 20 | 19.5 | 3 | 0.7411 | 8.6816 | 11.0255 | 16.203 | 9.4895 | 26.9377 | 27.8628 | 311.929 | 52.3324 | 66.8846 | 67.4504 |
| 21 | 20 | 21 | 20.5 | 3 | 0.8304 | 8.2095 | 11.3202 | 15.8916 | 9.7448 | 26.998 | 27.9532 | 330.227 | 58.3727 | 70.9617 | 69.3795 |
| 22 | 21 | 22 | 21.5 | 3 | 0.9196 | 7.7374 | 11.6148 | 15.5802 | 10.0002 | 27.0583 | 28.0436 | 349.045 | 64.4059 | 75.0356 | 71.3089 |
| 23 | 22 | 23 | 22.5 | 4 | 0.0089 | 7.2824 | 11.8987 | 15.2769 | 10.2457 | 27.1155 | 28.13 | 367.677 | 70.2249 | 78.964 | 73.1684 |
| 24 | 23 | 24 | 23.5 | 4 | 0.0982 | 6.981 | 12.0853 | 15.0459 | 10.4029 | 27.1456 | 28.1802 | 380.33 | 74.1696 | 81.6077 | 74.399 |
| 25 | 24 | 25 | 24.5 | 4 | 0.1875 | 6.6797 | 12.2719 | 14.8148 | 10.56 | 27.1758 | 28.2305 | 393.195 | 78.109 | 84.2488 | 75.6298 |
| 26 | 25 | 26 | 25.5 | 4 | 0.2768 | 6.3783 | 12.4585 | 14.5838 | 10.7171 | 27.2059 | 28.2807 | 406.271 | 82.0431 | 86.8876 | 76.8609 |
| 27 | 26 | 27 | 26.5 | 4 | 0.3661 | 6.077 | 12.6451 | 14.3528 | 10.8743 | 27.236 | 28.3309 | 419.56 | 85.9723 | 89.5241 | 78.0923 |
| 28 | 27 | 28 | 27.5 | 4 | 0.4554 | 5.7757 | 12.8317 | 14.1218 | 11.0314 | 27.2662 | 28.3811 | 433.061 | 89.8968 | 92.1585 | 79.3239 |
| 29 | 28 | 29 | 28.5 | 4 | 0.5446 | 5.4743 | 13.0183 | 13.8907 | 11.1886 | 27.2963 | 28.4314 | 446.774 | 93.8167 | 94.7907 | 80.5558 |
| 30 | 29 | 30 | 29.5 | 4 | 0.6339 | 5.173 | 13.2049 | 13.6597 | 11.3457 | 27.3265 | 28.4816 | 460.699 | 97.7324 | 97.4209 | 81.7879 |
| 31 | 30 | 31 | 30.5 | 4 | 0.7232 | 4.8717 | 13.3915 | 13.4287 | 11.5029 | 27.3566 | 28.5318 | 474.837 | 101.644 | 100.049 | 83.0202 |
| 32 | 31 | 32 | 31.5 | 4 | 0.8125 | 4.5703 | 13.5781 | 13.1977 | 11.66 | 27.3867 | 28.582 | 489.186 | 105.551 | 102.676 | 84.2528 |
| 33 | 32 | 33 | 32.5 | 4 | 0.9018 | 4.269 | 13.7647 | 12.9666 | 11.8171 | 27.4169 | 28.6323 | 503.747 | 109.455 | 105.3 | 85.4856 |
| 34 | 33 | 34 | 33.5 | 4 | 0.9911 | 3.9676 | 13.9513 | 12.7356 | 11.9743 | 27.447 | 28.6825 | 518.521 | 113.355 | 107.923 | 86.7185 |
| 35 | 34 | 35 | 34.5 | 5 | 0.0804 | 3.7748 | 14.0761 | 12.5498 | 12.0872 | 27.459 | 28.7056 | 528.66 | 115.964 | 109.654 | 87.5598 |
| 36 | 35 | 36 | 35.5 | 5 | 0.1696 | 3.594 | 14.1939 | 12.369 | 12.1953 | 27.4691 | 28.7257 | 538.356 | 118.426 | 111.285 | 88.358 |
| 37 | 36 | 37 | 36.5 | 5 | 0.2589 | 3.4132 | 14.3118 | 12.1882 | 12.3033 | 27.4791 | 28.7458 | 548.14 | 120.885 | 112.913 | 89.1567 |
| 38 | 37 | 38 | 37.5 | 5 | 0.3482 | 3.2324 | 14.4296 | 12.0074 | 12.4113 | 27.4892 | 28.7658 | 558.012 | 123.341 | 114.541 | 89.9559 |
| 39 | 38 | 39 | 38.5 | 5 | 0.4375 | 3.0516 | 14.5475 | 11.8266 | 12.5194 | 27.4992 | 28.7859 | 567.973 | 125.793 | 116.166 | 90.7556 |
| 40 | 39 | 40 | 39.5 | 5 | 0.5268 | 2.8708 | 14.6654 | 11.6458 | 12.6274 | 27.5093 | 28.806 | 578.022 | 128.243 | 117.791 | 91.5557 |
| 41 | 40 | 41 | 40.5 | 5 | 0.6161 | 2.69 | 14.7832 | 11.465 | 12.7354 | 27.5193 | 28.8261 | 588.16 | 130.689 | 119.414 | 92.3563 |
| 42 | 41 | 42 | 41.5 | 5 | 0.7054 | 2.5092 | 14.9011 | 11.2842 | 12.8435 | 27.5294 | 28.8462 | 598.386 | 133.132 | 121.035 | 93.1573 |
| 43 | 42 | 43 | 42.5 | 5 | 0.7946 | 2.3283 | 15.0189 | 11.1033 | 12.9515 | 27.5394 | 28.8663 | 608.7 | 135.573 | 122.656 | 93.9588 |
| 44 | 43 | 44 | 43.5 | 5 | 0.8839 | 2.1475 | 15.1368 | 10.9225 | 13.0596 | 27.5494 | 28.8864 | 619.103 | 138.011 | 124.275 | 94.7607 |
| 45 | 44 | 45 | 44.5 | 5 | 0.9732 | 1.9667 | 15.2546 | 10.7417 | 13.1676 | 27.5595 | 28.9065 | 629.594 | 140.446 | 125.892 | 95.563 |
| 46 | 45 | 46 | 45.5 | 6 | 0.0625 | 1.8422 | 15.3381 | 10.5891 | 13.2413 | 27.5625 | 28.9125 | 637.127 | 142.196 | 127.041 | 96.1385 |
| 47 | 46 | 47 | 46.5 | 6 | 0.1518 | 1.7417 | 15.4069 | 10.4484 | 13.3002 | 27.5625 | 28.9125 | 643.393 | 143.653 | 127.988 | 96.6172 |
| 48 | 47 | 48 | 47.5 | 6 | 0.2411 | 1.6413 | 15.4756 | 10.3078 | 13.3591 | 27.5625 | 28.9125 | 649.689 | 145.108 | 128.934 | 97.0964 |
| 49 | 48 | 49 | 48.5 | 6 | 0.3304 | 1.5408 | 15.5444 | 10.1672 | 13.418 | 27.5625 | 28.9125 | 656.016 | 146.562 | 129.879 | 97.5762 |
| 50 | 49 | 50 | 49.5 | 6 | 0.4196 | 1.4404 | 15.6131 | 10.0266 | 13.477 | 27.5625 | 28.9125 | 662.373 | 148.013 | 130.823 | 98.0566 |
| 51 | 50 | 51 | 50.5 | 6 | 0.5089 | 1.34 | 15.6819 | 9.8859 | 13.5359 | 27.5625 | 28.9125 | 668.76 | 149.463 | 131.767 | 98.5374 |
| 52 | 51 | 52 | 51.5 | 6 | 0.5982 | 1.2395 | 15.7506 | 9.7453 | 13.5948 | 27.5625 | 28.9125 | 675.178 | 150.911 | 132.71 | 99.0188 |
| 53 | 52 | 53 | 52.5 | 6 | 0.6875 | 1.1391 | 15.8194 | 9.6047 | 13.6538 | 27.5625 | 28.9125 | 681.626 | 152.358 | 133.652 | 99.5007 |
| 54 | 53 | 54 | 53.5 | 6 | 0.7768 | 1.0386 | 15.8881 | 9.4641 | 13.7127 | 27.5625 | 28.9125 | 688.105 | 153.803 | 134.593 | 99.9832 |
| 55 | 54 | 55 | 54.5 | 6 | 0.8661 | 0.9382 | 15.9569 | 9.3234 | 13.7716 | 27.5625 | 28.9125 | 694.614 | 155.246 | 135.534 | 100.466 |
| 56 | 55 | 56 | 55.5 | 6 | 0.9554 | 0.8377 | 16.0256 | 9.1828 | 13.8305 | 27.5625 | 28.9125 | 701.153 | 156.687 | 136.474 | 100.95 |
| 57 | 56 | 57 | 56.5 | 7 | 0.0446 | 0.7624 | 16.0796 | 9.0673 | 13.8747 | 27.5575 | 28.9075 | 706.133 | 157.795 | 137.191 | 101.318 |

… (167 more rows and more columns in the original file)

**Sheet: Afloat**

| Floating attitude and clearances, both floats sound |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trim and draft (green) from the Python code, free to trim. Clearances are live from them. |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight | CG FS | CG WL used | Trim, deg nose up | Draft at step | GM across, ft | GM fore and aft, ft | Propeller to water | Over 18 by | Bow deck | Stern deck | Ventral fin to water | Result |
| 3800 | 42 | 47.3232 | -0.7095 | 17.4033 | 19.7587 | 23.9432 | 20.5012 | 2.5012 | 6.3911 | 8.3199 | 19.7799 | OK |
| 3800 | 49 | 47.3232 | 0.8317 | 17.5483 | 18.6217 | 20.3669 | 23.2571 | 5.2571 | 9.4253 | 5.3558 | 15.0291 | OK |
| 3600 | 40.4 | 47.2301 | -0.8752 | 16.8976 | 21.0345 | 24.9249 | 20.6933 | 2.6933 | 6.554 | 9.1276 | 20.7793 | OK |
| 3600 | 49 | 47.2301 | 0.9351 | 17.0494 | 19.9145 | 21.4277 | 23.9496 | 5.9496 | 10.1368 | 5.6649 | 15.2182 | OK |
| 2900 | 35 | 41.8875 | -1.3013 | 15.0112 | 22.2831 | 21.3737 | 21.772 | 3.772 | 7.5578 | 11.7896 | 23.9336 | OK |

… (the rest is in the original file)

## E41\_floats\_concept\_note.pdf

[Open the file](output/E41_floats_concept_note.pdf) · PDF, 391 KB

```
--- page 1 of 4 ---
South Branch Float Engineering   |   E-41 amphibious floats, concept note   |   RFC-41-F-002   |   20 March 2026, issue A
Page 1 of 4
The E-41 on floats at Northport Bay
Concept note for the Escanaba Aircraft Company management review, 27 March 2026
The E-41 on floats will do Northport Bay's work. It will carry the pilot, four passengers and 70 lb of
bags from Northport to the island and back without refueling. Each way takes about 15 minutes. It
lands at home with 30 minutes of fuel in the tanks. It rolls up their ramp on its own wheels and goes
through their hangar door with 4.7 inches over the fin.
One requirement cannot be met. You asked for five people, 80 lb of bags and fuel for three hours.
That load is 214 lb more than the airframe can take. With five people and 80 lb of bags the airplane
can fly for 0.7 hours, about 85 nautical miles, and still have its reserve. Northport's round trip is 62
nautical miles.
The E-41 afloat at its maximum weight of 3,800 lb. New fin shown in red.
We recommend changing the three-hour figure, not the airplane. It came from the landplane
brochure. Northport told us they would give up fuel before a passenger, because a seat earns $140
each way. The airplane can still fly three hours with two passengers aboard:
On board, with 80 lb of bags
Flying time before reserve
Distance, still air
Pilot and 4 passengers
0.7 hours
85 nautical miles
Pilot and 3 passengers
2.7 hours
330 nautical miles
Pilot and 2 passengers
4.6 hours
550 nautical miles
What Northport will notice. The airplane cruises at about 121 knots, 17 slower than on wheels,
which adds two minutes each way to the island. The seats must be filled from the front, with no more
than one person in the back row. The island trip leaves only 19 lb to spare, so float weight has to be
watched through design.
We need four decisions on 27 March: change the three-hour requirement (R4), accept the seating
rule, approve a flight test of the new fin, which is the one result we cannot yet prove, and have your
Structures group confirm two points on the float fittings. With those, the hull size, bulkheads and
attachment points can be released for tooling.

--- page 2 of 4 ---
South Branch Float Engineering   |   E-41 amphibious floats, concept note   |   RFC-41-F-002   |   20 March 2026, issue A
Page 2 of 4
The RFC, line by line
Every check was made at all six corners of the SM-118 weight and CG limits, because the whole area is to be
approved. Inches and pounds.
No.
Subject
Result
Status
R1
Floats
Twin riveted aluminum floats from the SB-12 lines, 224.0 long, 33.0 beam, 27.0
deep. All factors and the beam loading (1.46 against 1.50) are inside the towing
tests.
Met
R2
Regulations
Each float has 103% reserve buoyancy with the wheel boxes counted as flooded;
80% is required. With any two compartments of a float flooded the airplane stays
upright and leans 3.2 deg at most, in all 216 cases. The propeller clears the water
by 20.5; 18 is required. Stall is 55.5 kt against 61. Spray, water handling and full
structure still have to be shown in certification.
Met for
concept
R3
Weight
3,800 lb, as SM-118 allows from S/N 41-0212. There is no room above it.
Met
R4
Useful load
Needs 1,365 lb. The airplane has 1,151 lb. Over by 214 lb, or 35.6 gal, or 2.3
hours. See page 4.
Not met
R5
Loading
Customer trip: inside the limits gear up and down, with 0.7 to spare at the aft limit.
With 80 lb of bags and fuel cut to 3,800 lb: 0.5 to spare. Pilot alone with full tanks
needs no ballast. Rule for the pilot: fill the seat beside the pilot first, never more
than one person in the rear row, heaviest people forward.
Met with the
rule
R6
Landing gear
AG-380. Highest static loads: main 1,463 of 1,750, nose 575 of 620. At the aft limit
on the 1 in 9 ramp, nose up, 14% of the weight stays on the nose wheels. Turnover
angle 59 deg; 63 is the usual limit.
Met
R7
Hangar and
ramp
Fin tip 146.3 above the floor, empty. The door is 151.0 and Northport wants 2.0 of
air, so 2.7 is left. Floats are 136.0 over the chines; 138.0 fits between the curbs with
3 each side. The spray rails may use the last 2.0.
Met
R8
Directional
stability
A fixed fin of 9.5 sq ft under the tailcone, on the frames at FS 196 and FS 214. Our
estimate is 0.076 per rad against 0.071 for the landplane. The range of the
estimate is 0.050 to 0.091, so this is not proven. See page 4.
Open
R9
Attachment
The four SM-118 fittings and no others. First-look water loads: forward 5,592 of
7,900, aft 7,119 of 9,400. A cross-tube is needed between the left and right fittings
at each station. Two points for Structures, page 4.
Met with
cross-tubes
R10
Shipping
224.0 long. 2.0 kept for tolerance inside the 226 limit.
Met
R11
Doors
All struts stay 2.5 below the doors, so they open fully. The deck is 27.5 below the
sill. One step at WL 17.0 splits that into two rises of about 14.
Met
At Northport. Inches. The airplane sits 2.5 deg nose up on its wheels.

--- page 3 of 4 ---
South Branch Float Engineering   |   E-41 amphibious floats, concept note   |   RFC-41-F-002   |   20 March 2026, issue A
Page 3 of 4
The concept
Item
Dimension
Hull
224.0 long, 33.0 beam at the chine, 27.0 deep at the step. Step 118.7 from the bow.
Watertight bulkheads
Eight, at 39.5, 56.5, 73.5, 90.5, 108.5, 128.0, 155.2, 178.0 from the bow. Nine compartments, each
within 15% of the mean.
Position
Step at FS 65.5, keel at WL -23.5. Keel 2.5 deg nose down from the airplane level line. Float
centerlines at BL 51.5.
Landing gear
Nose box center 27.0 from the bow. Main box front face 2.5 aft of the step. Wheelbase 101.7, track
103.0.
Added to the airplane
Fin under the tailcone, 9.5 sq ft. Cross-tubes at FS 6 and FS 74. Hydraulic pack under the front seats.
Fairings on the old gear fittings. Seating placard.
Empty weight
2,649 lb, which is 528 lb more than the landplane. CG FS 41.0 gear down, FS 41.6 gear up.
One float. Bulkheads in red, inches from the bow. Wheel boxes in blue are open to the water.
What set the size
Hull and bulkheads. Flooding set the hull size. A hull of 206 in would meet the 80% buoyancy rule. Even with nine
compartments it would roll over if the two end compartments of a float flooded with the CG at a limit. With five or six
compartments the largest hull the towing tests allow rolls over as well. Nine compartments in a 224 in hull stay upright
in every case. In the worst one, the two bow compartments at 2,900 lb and FS 35.0, 1,297 lb ft of righting moment is
left. One 190 lb person stepping from the centerline to a float uses 815.
Height under the airplane. The hangar door pushes the floats up and the propeller pushes them down. With the
keel at WL -23.5 there is 2.7 to spare at the door and 2.5 at the propeller. The rig angle makes this possible. On its
wheels the airplane sits 2.5 deg nose up, which lowers the fin by nearly 7. With floats set level it would not fit the
door.
Fore and aft. The step position balances bow flooding at the forward limit against stern flooding at the aft limit.
Moving the floats aft also moves the loaded CG aft, and the seating rule has only 0.5 to spare.
Weight. We used what our floats weighed when delivered, not what we estimated beforehand. Our estimates have
run 7 to 10% light on aluminum amphibious sets. The carbon set was left out.
Assumptions
1. Cruise loss on floats is 17 kt, the mean of our four aluminum amphibious sets (16 to 18).
2. The island trip uses two takeoff allowances of 1.5 gal, one at each end, in still air.
3. Wheel boxes fill completely and the wheels displace nothing.
4. Spray rails stay within 1.0 of the chine. The SB-12 offsets leave them off.
5. Fin, cross-tubes and fairings weigh 24 lb together. This is our estimate.
6. Our records do not give the number of bulkheads in past floats. Nine compartments may add a few pounds.
7. Ramp curb height was not measured. The chines are more than 20 above the ground, so a normal curb clears.

--- page 4 of 4 ---
South Branch Float Engineering   |   E-41 amphibious floats, concept note   |   RFC-41-F-002   |   20 March 2026, issue A
Page 4 of 4
What has to be settled
R4, useful load. Change the requirement. As written it needs a takeoff weight of 4,014 lb. SM-118 gives 3,800, and
the front strut lug goes negative at about 3,835. Lighter floats would not close the gap: hulls in carbon would save
about 126 lb, and R1 asks for aluminum. We recommend this wording:
"Pilot and four passengers at 190 lb each, 80 lb of baggage, and fuel for 0.7 hours at 75 percent power plus a
30 minute reserve. Pilot and two passengers with 80 lb of baggage and fuel for 3.0 hours plus the same
reserve. Allow 1.5 gal for start, taxi and takeoff."
With three passengers the airplane flies 2.7 hours, 24 lb short of the three-hour fuel. If five people for three hours has
to stay, the airplane needs new front struts and a new weight study before any float tooling is ordered. At Northport,
three-hour fuel would mean leaving two passengers behind, or $560 a round trip.
R8, directional stability. Test the fin early. We have no test data for a fin under this tailcone, or for how much these
floats take away. Our middle estimates say the floats cost 0.028 and the fin returns 0.033. At the bad end of both, the
airplane would have about 71% of the landplane value. Fly the new fin on an E-41 landplane first and repeat the
sideslips of FT-41-22. That measures the fin before there are any floats. The floats are then measured on the first
float airplane. If it falls short, the fin can grow forward toward FS 160. It cannot go deeper without touching the ground
before the float sterns do. None of this changes the hull tooling.
R9, fittings. Two points for Structures. First, the struts lean outward, so they squeeze the left and right fittings
toward each other with more than the 2,900 lb side limit. We put a tube between the two fork ends at each station,
outside the skin, to carry that thrust. Second, SM-118 gives one vertical limit, called down load. Water loads push up
on the fittings, and in a bow or stern landing one of them is pulled the other way by up to 4,279 lb. Please ask Mr.
Abebe to confirm the cross-tubes and the limits in both directions.
Weight control. The island trip leaves 19 lb, about 3 gal or 12 minutes. Every 6 lb of float growth takes one gallon.
We propose a limit of 404 lb for the bare hull pair in the contract. If weight does grow, taking out the second rear seat
gives back 12 lb and enforces the seating rule.
What can be released for tooling
Once R4 is changed and Structures has agreed the fittings, these dimensions are fixed: hull length, beam and depth,
the eight bulkheads, both wheel boxes, the strut points and the attachment geometry. The fin size and the strut sizes
are not fixed and do not hold up the hull.
Decision or action
Who
When
Change R4 to the wording above
Management review
27 March
Accept the seating rule and its placard. Northport has said seats can be
assigned
Management review
27 March
Approve a landplane flight test of the new fin
Management review
27 March
Confirm the cross-tubes and the fitting limits in both directions
Escanaba Structures
Before tooling
Number and weight of bulkheads, spray rail width, hull weight limit
South Branch
Before tooling
Supporting files: drawings C1 to C3 (PDF and DXF), workbook E41_floats_calculations.xlsx, and the code folder. Sheet names in
the workbook match the subjects above.
```

## E41\_floats\_drawings\_C1-C3.pdf

[Open the file](output/E41_floats_drawings_C1-C3.pdf) · PDF, 1.2 MB

3 drawn or scanned pages (1,268 KB).
