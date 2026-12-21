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
