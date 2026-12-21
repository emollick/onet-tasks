#!/usr/bin/env python3
"""
WSS job 26-0417, TC-2 transfer cask: source term, point-kernel dose rates, options, weight, CG.

Usage:   python3 WSS-1304_TC-2_shield_calc.py  <folder with the inputs>  <folder for results>
Needs:   numpy, openpyxl.  Runs in about two minutes
Reads:   WSS_shielding_data_library_r6.xlsx , TC-1_move_surveys_2025-26.csv
Writes:  results.json  (every number quoted in the calc note), options.csv, face_map.csv, benchmark.csv

Method (calc note sections 3 and 4)
  * Activation of the basket/capsule aluminium and 304, two-group: thermal flux x 2200 m/s sigma, and
    fission-spectrum sigma x [flux above 1 MeV / fraction of the U-235 fission spectrum above 1 MeV].
  * Volume source, smeared over the basket envelope.  Ray from each source node to the detector is walked
    through the true 3-D geometry (steps, gaps, bevels, drain) to get inches of lead / tungsten / steel.
  * Goldstein-Wilkins dose buildup.  B = mfp-weighted mean of the lead, tungsten and iron factors, each
    read at the TOTAL mfp.  Linear in mfp, linear in ln(E) (0.5 MeV row used below 0.5 MeV).
  * ANSI/ANS-6.1.1-1977 flux to dose.  mrem/h throughout.
  * Lead taken at 95 % of drawing thickness for TC-2 (DP-07 2.2), at gamma-scan thickness for TC-1.
All geometry in inches, kernel in cm.   z = 0 is the underside of the bottom plate.
"""
import csv, json, math, sys, datetime as dt
import numpy as np, openpyxl

INP = sys.argv[1] if len(sys.argv) > 1 else "inputs"
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
NA, CI, IN = 6.02214e23, 3.7e10, 2.54
D30, D100, D200 = 30/IN, 100/IN, 200/IN
WALL = 5.8          # ft, hold point to the lobby/dispatch wall line, scaled off HRI-SK-310 (1/4 in. = 1 ft)

# ---------------------------------------------------------------- 1. data library
_lib = openpyxl.load_workbook(f"{INP}/WSS_shielding_data_library_r6.xlsx", data_only=True)
_a = np.array([[c.value for c in r[:7]] for r in _lib["atten"].iter_rows(min_row=4, max_row=17)], float)
_col = dict(Pb=1, W=2, Fe=3, Al=4)
def mu(m, E):                                   # cm2/g, log-log
    return math.exp(np.interp(math.log(E), np.log(_a[:, 0]), np.log(_a[:, _col[m]])))
NODES = np.array([0, 1, 2, 4, 7, 10, 15, 20], float)
_b = {}
for r in _lib["buildup"].iter_rows(min_row=4, max_row=23, values_only=True):
    v = [1.0] + [x if isinstance(x, (int, float)) else None for x in r[2:9]]
    if v[-1] is None: v[-1] = v[-2] + (v[-2]-v[-3])          # W, 0.5 MeV, 20 mfp is blank in the library
    _b.setdefault(r[0], []).append(v)
def buildup_row(med, E):
    t = np.array(_b[med]); e = math.log(min(max(E, .5), 4))
    return np.array([np.interp(e, np.log([.5, 1, 2, 3, 4]), t[:, k]) for k in range(8)])
def B(row, x):
    y = np.interp(x, NODES, row); s = (row[-1]-row[-2])/5
    return np.where(x > 20, row[-1] + s*(x-20), y)
_f = np.array([[r[0].value, r[1].value] for r in _lib["flux_dose"].iter_rows(min_row=4, max_row=24)], float)
def flux_dose(E): return 1000*math.exp(np.interp(math.log(E), np.log(_f[:, 0]), np.log(_f[:, 1])))  # mrem/h
DEC, _c = {}, None
for r in _lib["decay"].iter_rows(min_row=4, max_row=42, values_only=True):
    if r[0]: _c = r[0]; DEC[_c] = dict(T=r[1]*dict(h=1, min=1/60, d=24, y=8766)[r[2]], lines=[])
    DEC[_c]["lines"].append((r[3], r[4]))
def lam(n): return math.log(2)/DEC[n]["T"]
AW = dict(Na=22.990, Mg=24.305, Al=26.982, Si=28.085, Cr=51.996, Mn=54.938, Fe=55.845, Co=58.933, Ni=58.693, Cu=63.546, Zn=65.38)
REAC = []
for r in _lib["xs_thermal"].iter_rows(min_row=4, max_row=18, values_only=True):
    e = r[0].split("-")[0]
    if e in AW and r[2] in DEC: REAC.append((e, r[1]/100, r[3], "th", r[2], r[0]+"(n,g)"))
for r in _lib["xs_fast"].iter_rows(min_row=5, max_row=12, values_only=True):
    e = r[0].split("-")[0]
    if r[3] in DEC: REAC.append((e, r[1]/100, r[5]/1000, "f", r[3], r[0]+r[2]))
RHO = dict(Pb=11.34, W=17.0, Fe=7.93); LBIN = dict(Pb=.4097, W=.6142, Fe=.2865)

# ---------------------------------------------------------------- 2. source term
def _watt(a, b, n=40000):
    E = np.linspace(a, b, n); y = np.exp(-E/.988)*np.sinh(np.sqrt(2.249*E)); return float(((y[1:]+y[:-1])/2*np.diff(E)).sum())
F1 = _watt(1, 20)/_watt(0, 20)                    # fraction of the fission spectrum above 1 MeV
FLUX = {"C-4": (2.9e13, 6.5e12), "B-2/B-5": (4.1e13, 1.0e13)}        # thermal, >1 MeV
COMP = {"Al": dict(Al=97.7, Mg=.95, Si=.62, Fe=.31, Cu=.27, Zn=.12, Mn=.06, Cr=.11, Co=.0011),   # Co: fitted, see note
        "SS": dict(Si=.41, Fe=70.9, Cu=.38, Mn=1.62, Cr=18.2, Ni=8.1)}
TARGET = {"C-4": {"Lu-177": 15.3, "Yb-177": 32.5, "Yb-175": 1.34, "Yb-169": .043},
          "B-2/B-5": {"Lu-177": 21.6, "Yb-177": 46.0, "Yb-175": 1.9, "Yb-169": .06}}
def activate(mass, mat, pos, tirr, tc, years=0, duty=0, f=1.0, only=None):
    """Ci at tc hours after shutdown.  years>0 = reused part: nuclides with T1/2 > 20 d build up at average duty."""
    th, f1 = FLUX[pos]; phi = dict(th=th*f, f=f1/F1*f); out = {}
    for e, ab, s, k, p, tag in REAC:
        w = COMP[mat].get(e, 0)/100
        if not w or (only and tag != only): continue
        l = lam(p)
        sat = duty*(1-math.exp(-l*years*8766)) if years and DEC[p]["T"] > 480 else 1-math.exp(-l*tirr)
        out[p] = out.get(p, 0) + mass*w/AW[e]*NA*ab*s*1e-24*phi[k]*sat*math.exp(-l*tc)/CI
    return out
def merge(*d):
    o = {}
    for x in d:
        for k, v in x.items(): o[k] = o.get(k, 0)+v
    return o
def rb6(tc, years=5.0, oxide=True, capsules=6):
    p = "B-2/B-5"
    s = merge(activate(640, "Al", p, 144, tc, years, .79), activate(88*capsules, "Al", p, 144, tc),
              activate(31, "SS", p, 144, tc, years, .79, .15))
    return merge(s, {k: 6*v*math.exp(-lam(k)*tc) for k, v in TARGET[p].items()}) if oxide else s
def rb3(tc, caps=3, tirr=144, years=1.5, oxide=True):
    p = "C-4"
    s = merge(activate(395, "Al", p, tirr, tc, years, .52), activate(88*caps, "Al", p, tirr, tc),
              activate(24, "SS", p, tirr, tc, years, .52, .15))
    return merge(s, {k: caps*v*math.exp(-lam(k)*tc) for k, v in TARGET[p].items()}) if oxide and caps else s

# ---------------------------------------------------------------- 3. geometry
VOID, PB, WA, FE, SRC = 0, 1, 2, 3, 4
class Cask:
    """regs = [(material, r0, r1, z0, z1)], first match wins.  pipes = [(p0, p1, bore radius, outer radius)]."""
    bevels = (0, 0); pipes = []; valve = None; pbf = 1.0
    def material(s, P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; r = np.hypot(x, y)
        m = np.full(r.shape, -1, np.int8)
        if s.valve is not None and s.pipes:
            a, b, rv = s.valve; m[(x > a) & (x < b) & (y*y+(z-s.pipes[0][0][2])**2 < rv*rv)] = FE
        for wall in (0, 1):
            for p0, p1, ri, ro in s.pipes:
                a = np.array(p0, float); d = np.array(p1, float)-a; L = np.linalg.norm(d); d /= L
                q = P-a; t = q@d; rr = np.sqrt(np.maximum((q*q).sum(-1)-t*t, 0))
                m[(m == -1) & (t >= 0) & (t <= L) & (rr < (ro if wall else ri))] = FE if wall else VOID
        for mt, r0, r1, z0, z1 in s.regs:
            m[(m == -1) & (r >= r0) & (r < r1) & (z >= z0) & (z < z1)] = mt
        m[m == -1] = VOID
        for b, h in ((s.bevels[0], z), (s.bevels[1], s.H-z)):       # 45 degree bevels in 3/8 plate
            if b:
                e = r-h-(s.Ro-b)
                m[(e > -.375*math.sqrt(2)) & (e <= 0) & (h >= 0) & (m > 0)] = FE
                m[(e > 0) & (h >= 0) & (r > s.Ro-b)] = VOID
        return m
    def volumes(s, n=.0125):
        r = np.arange(n/2, s.Ro, n); z = np.arange(n/2, s.Htot, n); Z, R = np.meshgrid(z, r)
        p, s.pipes = s.pipes, []; m = s.material(np.stack([R, 0*R, Z], -1)); s.pipes = p
        dv = 2*math.pi*R*n*n; rho = np.array([0, LBIN["Pb"], LBIN["W"], LBIN["Fe"], 0])[m]
        s.lb = {k: float((dv*rho*(m == i)).sum()) for k, i in (("Pb", PB), ("W", WA), ("Fe", FE))}
        s.metal = sum(s.lb.values()); s.cg = float((dv*rho*Z).sum()/s.metal); return s.metal

class TC1(Cask):                                  # WSS-1187-GA rev 2, as-built gamma-scan lead
    def __init__(s, side=4.15, bot=3.95, lid=4.40):
        s.zf, s.H = 4.875, 24.875; s.zt = s.zf+14.5; s.Ro = 6.875; s.Htot = s.H; s.src = (1.75, s.zf, s.zf+13)
        zf, zt, H, R = s.zf, s.zt, s.H, s.Ro
        s.regs = [(SRC, 0, 1.75, zf, zf+13), (VOID, 0, 2, zf, zt), (FE, 2, 2.25, zf-.375, zt), (FE, 0, 2.25, zf-.375, zf), (FE, 0, 2.75, zt, zt+.5),
                  (VOID, 2.75, 2.84375, zt, zt+5), (PB, 0, 2.75, zt+.5, zt+.5+lid), (VOID, 0, 2.75, zt+.5+lid, zt+5), (FE, 0, R, H-.5, H), (FE, 0, R, 0, .5),
                  (VOID, 0, R, .5, 4.5-bot), (PB, 2.25, 2.25+side, .5, H-.5), (PB, 0, 2.25, .5, zf-.375), (FE, 6.5, R, .5, H-.5)]
        s.pipes = [((2, 0, zf+.45), (R+1.2, 0, zf+.45), .412, .525)]; s.valve = (R+1.2, R+2.1, .65)
        s.rho_src = (659+42+15+24)/(math.pi*1.75**2*13*IN**3)
class TC2(Cask):
    def __init__(s, ring_od=8.625, side=3.375, bot=4.75, lid=5.25, bevel=2.0, drain=True, pbf=.95, hold=17, upper=8.75, sk=.1875):
        s.ring_od, s.side, s.bot, s.lidt, s.pbf, s.hold = ring_od, side, bot, lid, pbf, hold
        rr = ring_od/2 if ring_od else 2.75
        s.Ri = rr+side; s.Ro = s.Ri+.375; s.zf = .5+bot+.375; s.zt = s.zf+15.5; s.H = s.zt+.5+lid; s.Htot = s.H+.5
        s.bevels = (bevel, bevel); s.src = (2.25, s.zf, s.zf+14); s.rho_src = (1168+84+30+31)/(math.pi*2.25**2*14*IN**3)
        rl, ru, g, fl = 2.875, upper/2, .09375, 5.75                 # plug radii, clearance, lid flange radius; sk = skin and liner wall
        zs = s.zs = s.zt+2.375; zt, H, zf = s.zt, s.H, s.zf
        R = [(SRC, 0, 2.25, zf, zf+14), (VOID, 0, 2.5, zf, zt), (FE, 2.5, 2.75, zf-.375, zt), (FE, 0, 2.75, zf-.375, zf),
             (FE, 0, fl, H, s.Htot), (FE, 0, rl, zt, zt+.5), (PB, 0, rl-sk, zt+.5, zs+sk), (FE, rl-sk, rl, zt+.5, zs), (FE, rl-sk, ru, zs, zs+sk),
             (PB, 0, ru-sk, zs+sk, H), (FE, ru-sk, ru, zs+sk, H), (VOID, rl, rl+g, zt, zs-g), (VOID, rl, ru+g, zs-g, zs), (VOID, ru, ru+g, zs-g, H),
             (FE, 2.75, rl+g+sk, zt-sk, zt), (FE, rl+g, rl+g+sk, zt-sk, zs-g), (FE, rl+g, ru+g+sk, zs-g-sk, zs-g), (FE, ru+g, ru+g+sk, zs-g-sk, H),
             (FE, 0, s.Ro, H-.5, H), (FE, 0, s.Ro, 0, .5)]
        if ring_od: R += [(VOID, 2.75, 2.8125, zf, zf+14), (WA, 2.8125, rr, zf, zf+14)]
        s.regs = R+[(PB, 0, s.Ri, .5, H-.5), (FE, s.Ri, s.Ro, 0, H)]
        if drain:                                                  # 3/8 NPS sch 40: down 1.60 in, then a level chord falling 1/4 in
            zb = zf-1.6; s.pipes = [((2.2, 0, zf), (2.2, 0, zb), .2465, .3375), ((2.2, -.25, zb), (2.2, s.Ro, zb-.25), .2465, .3375)]
            s.exit = (2.2, math.sqrt(s.Ro**2-2.2**2), zb-.25)
    def points(s):
        zm = s.zf+7; R = s.Ro
        return {"side 30 cm": (-(R+D30), 0, zm), "side 1 m": (-(R+D100), 0, zm), "side 2 m": (-(R+D200), 0, zm), "chair 9.5 ft": (-114., 0, zm), "wall 5.8 ft": (-WALL*12, 0, zm),
                "lid 30 cm": (0, 0, s.Htot+D30), "bottom 30 cm": (0, 0, -D30)}

# ---------------------------------------------------------------- 4. point kernel
def nodes(src, nr=4, nth=8, nz=14):
    R, z0, z1 = src
    r = R*np.sqrt((np.arange(nr)+.5)/nr); t = 2*math.pi*(np.arange(nth)+.5)/nth; z = z0+(z1-z0)*(np.arange(nz)+.5)/nz
    r, t, z = (a.ravel() for a in np.meshgrid(r, t, z, indexing="ij"))
    return np.stack([r*np.cos(t), r*np.sin(t), z], 1), np.full(len(r), 1/len(r))
_lines = {}
def line(E):
    if E not in _lines:
        _lines[E] = (mu("Pb", E), mu("W", E), mu("Fe", E), mu("Al", E), buildup_row("Lead", E), buildup_row("Tungsten", E), buildup_row("Iron", E), flux_dose(E))
    return _lines[E]
def response(c, det, n=(4, 8, 14), step=.03, w=None, src=None):
    """mrem/h per Ci of each nuclide, at one detector point"""
    S, w0 = (src, w) if src is not None else nodes(c.src, *n); w = w0 if w is None else w
    d = np.array(det, float)-S; L = np.linalg.norm(d, axis=1); k = int(L.max()/step)+1; s = (np.arange(k)+.5)/k
    x = np.zeros((len(S), 5))
    for i in range(0, len(S), 150):
        q = slice(i, i+150); m = c.material(S[q, None]+d[q, None]*s[None, :, None])
        for j in range(1, 5): x[q, j] = (m == j).sum(1)*L[q]/k*IN
    out = {}
    for nuc, v in DEC.items():
        t = 0.
        for E, y in v["lines"]:
            mp, mw, mf, ma, bp, bw, bf, fd = line(E)
            a, b, e = x[:, PB]*mp*RHO["Pb"]*c.pbf, x[:, WA]*mw*RHO["W"], x[:, FE]*mf*RHO["Fe"]+x[:, SRC]*ma*c.rho_src
            T = a+b+e+1e-12
            t += (CI*y*w*(a*B(bp, T)+b*B(bw, T)+e*B(bf, T))/T*np.exp(-T)/(4*math.pi*(L*IN)**2)).sum()*fd
        out[nuc] = float(t)
    return out
def rate(resp, act): return sum(resp.get(n, 0)*a for n, a in act.items())

# ---------------------------------------------------------------- 5. use factors
F_SIDE, F_LID = 1.10, 1.20                        # measured/calculated on TC-1, floor 1.10 (DP-07 2.3)
STEPS = [(3, 24), (2, 15), (27, 9.5), (4, 12), (3, 18)]   # HRI-SK-310 table 1
T_EFF = sum(t*(9.5/d)**2 for t, d in STEPS)/60    # h at 9.5 ft giving the same dose as the whole move
T_WALL = sum(t*WALL**2/(d*d-9.5**2+WALL**2) for t, d in STEPS)/60   # same, for the spot on the dispatch side of the wall
MOVES, BKG = 96, (5.4+6.1+5.8)/3*4
def use(r):
    """r = calculated mrem/h dict.  Returns factored rates, dispatcher and technician mrem/yr"""
    q = {k: v*(F_LID if k.startswith("lid") else F_SIDE) for k, v in r.items()}
    if "wall 5.8 ft" in q: q["wall, mrem in the hour"] = T_WALL*q["wall 5.8 ft"]
    q["dispatcher"] = MOVES*T_EFF*q["chair 9.5 ft"]
    q["tech"] = MOVES/3*(6*q["lid 30 cm"]+8*q["side 30 cm"]+20*q["side 1 m"]+54*q["side 2 m"])/60
    return q
def gross(metal): return (metal+130)*1.03+2.9      # DP-07 3.1, 3.2 + basket with capsules 1,313 g
ELEV = 495+230

# ================================================================ run
if __name__ == "__main__":
    R = dict(F1=F1, T_eff=T_EFF, T_wall=T_WALL, bkg=BKG); P = print
    # ---- benchmark on TC-1
    t1 = TC1(); zm = t1.zf+6.5; Ro = t1.Ro
    pts = {"side_30cm": (-(Ro+D30), 0, zm), "side_1m": (-(Ro+D100), 0, zm), "lid_center_30cm": (0, 0, t1.H+D30), "bottom_30cm": (0, 0, -D30)}
    K1 = {k: response(t1, p) for k, p in pts.items()}; R["K_TC1"] = K1
    rows = list(csv.DictReader(open(f"{INP}/TC-1_move_surveys_2025-26.csv").read().splitlines()[3:])); bm = []
    for r in rows:
        g = lambda k: dt.datetime.strptime(r[k], "%m/%d/%y %H:%M")
        t = (g("survey_time")-g("rx_shutdown")).total_seconds()/3600; yr = (g("rx_shutdown")-dt.datetime(2023, 11, 6)).days/365.25
        a = rb3(t, int(r["capsules"]), float(r["irrad_h"]), yr, r["of_which_blank"] == "0")
        o = dict(move=r["move_no"], t=t, yr=yr)
        for k in pts:
            c = rate(K1[k], a); o[k+"_calc"] = c; o[k+"_Mn56"] = K1[k]["Mn-56"]*a["Mn-56"]; o[k+"_Na24"] = K1[k]["Na-24"]*a["Na-24"]
            if r[k]: o[k+"_meas"] = float(r[k]); o[k+"_MC"] = float(r[k])/c
        bm.append(o)
    R["MC"] = {}
    for k in pts:
        e = [o[k+"_MC"] for o in bm if k+"_MC" in o and o["t"] < 15]; l = [o[k+"_MC"] for o in bm if k+"_MC" in o and o["t"] >= 15]
        X = np.array([[o[k+"_Na24"], o[k+"_Mn56"], o[k+"_calc"]-o[k+"_Na24"]-o[k+"_Mn56"]] for o in bm if k+"_meas" in o]); y = np.array([o[k+"_meas"] for o in bm if k+"_meas" in o])
        A = X/y[:, None]; f, res, *_ = np.linalg.lstsq(A, np.ones(len(y)), rcond=None); sd = np.sqrt(np.diag(np.linalg.inv(A.T@A))*res[0]/(len(y)-3))
        nm = [o[k+"_meas"]/(o[k+"_calc"]-o[k+"_Mn56"]) for o in bm if k+"_meas" in o]
        R["MC"][k] = dict(noMn=float(np.mean(nm)), noMn_sd=float(np.std(nm, ddof=1)), early=float(np.mean(e)), late=float(np.mean(l)), late_sd=float(np.std(l, ddof=1)), n_late=len(l), fit=[list(map(float, f)), list(map(float, sd))])
        P("M/C", k, R["MC"][k])
    with open(f"{OUT}/benchmark.csv", "w", newline="") as fh:
        ks = sorted({k for o in bm for k in o}); wr = csv.DictWriter(fh, ks); wr.writeheader(); wr.writerows(bm)
    a12 = rb3(12.8); dr = []                         # TC-1 drain: closed ball valve, averaged over a 3 in. RO-20 chamber
    for y in (-1.2, -.6, 0, .6, 1.2):
        for z in (-1.2, -.6, 0, .6, 1.2):
            if y*y+z*z < 2.2: dr.append(rate(response(t1, (Ro+D30, y, t1.zf+.45+z), n=(6, 16, 28)), a12))
    R["TC1_drain_calc"] = float(np.mean(dr)); t1.volumes(); R["TC1_weight"] = t1.metal
    f1 = TC1(4.25, 4.0, 4.5); f1.volumes(); R["TC1_weight_dwg"] = f1.metal; P("TC-1 drain calc", np.mean(dr), "weight", t1.metal, f1.metal)
    R["act_RB3_12"] = rb3(12); R["act_RB6_0"] = rb6(0); R["act_RB6_17"] = rb6(17)
    # ---- options
    nucs = list(rb6(12)); lg = lambda xs, ys, x: math.exp(np.interp(x, xs, np.log(ys)))
    tl, tb, ts = np.arange(4, 7.6, .5), np.arange(3.5, 7.1, .5), np.arange(2, 7.1, .5)
    Kl = [response(TC2(lid=x, drain=False), TC2(lid=x).points()["lid 30 cm"]) for x in tl]
    Kb = [response(TC2(bot=x, drain=False), TC2(bot=x).points()["bottom 30 cm"]) for x in tb]
    sk = ["side 30 cm", "side 1 m", "side 2 m", "chair 9.5 ft"]; opts = []
    for name, od in (("none", None), ("A", 7.625), ("B", 8.625), ("C", 9.625)):
        Ks = {k: [response(c, c.points()[k]) for c in (TC2(od, side=x, drain=False) for x in ts)] for k in sk}
        for h in range(12, 21):
            a = rb6(h); best = None
            b = next(x for x in np.arange(4, 7.1, .125) if F_SIDE*lg(tb, [rate(q, a) for q in Kb], x) < 95)
            for s in np.arange(2, 7.01, .125):
                q = {k: lg(ts, [rate(v, a) for v in Ks[k]], s) for k in sk}
                if MOVES*T_EFF*F_SIDE*q["chair 9.5 ft"] > 100-BKG: continue
                for l in np.arange(4, 7.51, .125):
                    q["lid 30 cm"] = lg(tl, [rate(v, a) for v in Kl], l); q["bottom 30 cm"] = lg(tb, [rate(v, a) for v in Kb], b); u = use(q)
                    if u["tech"] < 500 and u["lid 30 cm"] < 95:
                        c = TC2(od, s, b, l); W = gross(c.volumes())
                        if best is None or W < best["cask_lb"]:
                            best = dict(ring=name, hold_h=h, side_in=s, bottom_in=b, lid_in=l, OD=2*c.Ro, cask_lb=W, elevator_lb=W+ELEV, dispatcher=u["dispatcher"], tech=u["tech"], bottom=u["bottom 30 cm"])
                        break
                if best and s > best["side_in"]+.5: break
            opts.append(best); P({k: (round(float(v), 2) if not isinstance(v, str) else v) for k, v in best.items()})
    R["options"] = [{k: (v if isinstance(v, str) else float(v)) for k, v in o.items()} for o in opts]
    with open(f"{OUT}/options.csv", "w", newline="") as fh: wr = csv.DictWriter(fh, opts[0].keys()); wr.writeheader(); wr.writerows(R["options"])
    # ---- what HRI pictured: TC-1 plus 1/2 in. of lead all round, TC-2 cavity, 12 h
    def case(c, h):
        u = use({k: rate(response(c, p), rb6(h)) for k, p in c.points().items()}); c.volumes(); u["cask_lb"] = gross(c.metal); u["elev"] = u["cask_lb"]+ELEV; return {k: float(v) for k, v in u.items()}
    R["pictured_12h"] = case(TC2(None, 4.75, 4.5, 5.0), 12); P("pictured", R["pictured_12h"])
    # ---- selected design
    c = TC2(); H = c.hold; a = rb6(H); Kf = {k: response(c, p) for k, p in c.points().items()}; R["K_TC2"] = Kf
    raw = {k: rate(v, a) for k, v in Kf.items()}; R["raw"] = raw; R["final"] = case(c, H); R["by_nuclide"] = {k: {n: Kf[k][n]*a[n]/raw[k] for n in a} for k in raw}
    R["dims"] = dict(zf=c.zf, zt=c.zt, zs=c.zs, H=c.H, Htot=c.Htot, Ro=c.Ro, Ri=c.Ri, exit=c.exit, lb=c.lb, metal=c.metal, cg=c.cg)
    P("FINAL", R["final"], R["dims"])
    R["hold_scan"] = {h: {k: float(v) for k, v in use({k: rate(v, rb6(h)) for k, v in Kf.items()}).items()} for h in range(12, 25)}
    be = TC2(pbf=1.0); rb = {k: rate(response(be, p), {n: v for n, v in a.items() if n != "Mn-56"}) for k, p in c.points().items()}
    mk = {"side 30 cm": "side_30cm", "side 1 m": "side_1m", "side 2 m": "side_1m", "chair 9.5 ft": "side_1m", "wall 5.8 ft": "side_1m", "lid 30 cm": "lid_center_30cm", "bottom 30 cm": "bottom_30cm"}
    b1 = {k: v*R["MC"][mk[k]]["noMn"]/(F_LID if k[0] == "l" else F_SIDE) for k, v in rb.items()}; R["best_estimate"] = {k: float(v) for k, v in use(b1).items()}; P("best estimate", R["best_estimate"])
    ar = rb6(24, oxide=False, capsules=0); ur = use({k: rate(v, ar) for k, v in Kf.items()}); tr = sum(t*(9.5/d)**2 for t, d in STEPS if t != 27)/60
    R["return_24h"] = dict(full=ur["dispatcher"], nohold=ur["dispatcher"]*tr/T_EFF, bottom=ur["bottom 30 cm"], side=ur["side 30 cm"]); P("return", R["return_24h"])
    # numerical checks: finer mesh; source lumped in plates and capsules instead of smeared
    fine = {k: rate(response(c, p, n=(6, 16, 28), step=.015), a) for k, p in c.points().items()}; R["fine"] = fine
    S, _ = nodes(c.src, 5, 12, 28); z = S[:, 2]-c.zf; r = np.hypot(S[:, 0], S[:, 1])
    wp = ((z < .5) | (z > 13.5) | (abs(z-7) < .5))*1.; wc = ((r > .65) & (r < 2.05) & (((z > .5) & (z < 6.5)) | ((z > 7.5) & (z < 13.5))))*1.
    w = (350*wp/wp.sum()+818*wc/wc.sum())/1168; R["lumped"] = {k: rate(response(c, p, src=S, w=w), a)/raw[k] for k, p in c.points().items()}; P("lumped/smeared", R["lumped"])
    # whole-surface map, 30 cm from the nearest metal
    fm = []
    for zz in np.arange(2, c.H-1.9, 1.): fm.append(("side", -(c.Ro+D30), zz))
    for th in range(0, 91, 10):
        C, Sg = math.cos(math.radians(th)), math.sin(math.radians(th))
        rc, o = (c.Ro, 2.) if th < 45 else (c.Ro-2, 0.)
        fm += [("bottom bevel", -(rc+D30*C), o-D30*Sg), ("top bevel", -(rc+D30*C), c.H-o+D30*Sg)]
    for f in (.5,): fm += [("bottom bevel", -(c.Ro-1+D30*.7071), 1-D30*.7071), ("top bevel", -(c.Ro-1+D30*.7071), c.H-1+D30*.7071)]
    for rr in np.arange(0, c.Ro-1.9, .5): fm += [("bottom", rr, -D30), ("lid/top", -rr, (c.Htot if rr < 6 else c.H)+D30)]
    fm = [(n, x, z, F_SIDE*rate(response(c, (x, 0, z)), a)*(F_LID/F_SIDE if n[:3] in ("lid", "top") else 1)) for n, x, z in fm]
    ex = c.exit
    for dx in (-2, -1, 0, 1, 2):
        for dz in (-2, -1, 0, 1, 2, 4): fm.append(("drain outlet", dx, dz, F_SIDE*rate(response(c, (ex[0]+dx, ex[1]+D30, ex[2]+dz)), a)))
    with open(f"{OUT}/face_map.csv", "w", newline="") as fh: wr = csv.writer(fh); wr.writerow(["face", "x_in", "z_in", "mrem_h_at_30cm_factored"]); wr.writerows(fm)
    R["face_max"] = {n: float(max(f[3] for f in fm if f[0] == n)) for n in {f[0] for f in fm}}; P("face max", R["face_max"])
    # drain bends: hand albedo estimate from the unshielded rate at the inlet
    nd, wn = nodes(c.src, 6, 12, 28); d = np.linalg.norm(nd-np.array([2.2, 0, c.zf-.05]), axis=1)*IN
    open_ = sum(sum(y*flux_dose(E) for E, y in DEC[n]["lines"])*v*CI for n, v in a.items())*float((wn/(4*math.pi*d*d)).sum())
    rb_ = .2465*IN; A = math.pi*rb_**2; L1, L2 = 1.6*IN, 7.7*IN+30
    R["drain_scatter"] = dict(inlet=open_, outlet30=F_SIDE*open_*(rb_/L1)**2/2*.10*(A*math.sqrt(2))/L2**2); P("drain scatter", R["drain_scatter"])
    json.dump(R, open(f"{OUT}/results.json", "w"), indent=1, default=float)
