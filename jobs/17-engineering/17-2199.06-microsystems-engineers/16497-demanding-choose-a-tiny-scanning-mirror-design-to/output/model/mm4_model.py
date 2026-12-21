#!/usr/bin/env python3
"""MM4 scan mirror down-select model.

HOW TO RUN     python3 mm4_model.py            (needs numpy, scipy, pandas; about a minute)
HOW TO CHANGE  Edit inputs.csv (every line carries its source) and run again. Nothing to edit here.
               Raw Tierra Alta, Run 1 and CFD data are read from data/.
WRITES         mm4_results.csv       all five concepts, at the drawn and at the set hinge length
               mm4_run1_check.csv    model against the 23 Run 1 die with a resonance reading, with ROM v7 beside it
               mm4_etch_lots.csv     etch loss and sidewall by lot, and what each lot would do to each concept
               mm4_sensitivity.csv   what moves the answer, for the pick and the fallback

METHOD, in the order of the code
 1 Etch      top width = drawn - loss; width falls with depth by 2 t tan(angle). Same loss opens each comb gap.
 2 Hinge     Torsion of the real trapezoid, by 2-D finite elements on the Prandtl stress function.
             Silicon is not isotropic: on a <110> hinge in a (100) wafer, shear across the hinge width uses
             C44 (79.6 GPa) and shear across its thickness uses (C11-C12)/2 (50.9 GPa).
 3 Scan f    f = k_f/(2 pi) sqrt(2 GK / (L J)). J has etched fingers and the metal. k_f comes from Run 1.
 4 Modes     Piston, sideways, in-plane rotation, rocking: two clamped beams carrying a rigid plate.
 5 Voltage   Energy per cycle: V = k_V theta sqrt(pi b w / C0). b = CFD damping with the comb part
             corrected to the etched gap, times k_b from Run 1 ring-down.
 6 Flatness  Plate bending under its own inertia: Ritz solution, anisotropic plate, fingers and metal as load.
 7 Curvature Stoney.
 8 Yield     Monte Carlo: lot-to-lot etch from DRIE-3 PCM lots, within-wafer from PG-12.
 9 Cost      Whole lots of 12 bought until enough good die are banked.
"""
import os
import numpy as np, pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
CON = ["MM4-A", "MM4-B", "MM4-C", "MM4-D", "MM4-E"]
EPS0 = 8.854e-12
NLOT, NDIE = 4000, 100          # Monte Carlo: lots, die per lot


def load_inputs():
    d = pd.read_csv(os.path.join(HERE, "inputs.csv"), comment="#", dtype=str)
    com, con = {}, {c: {} for c in CON}
    def num(x):
        try: return float(x)
        except ValueError: return x
    for _, r in d.iterrows():
        if isinstance(r.common, str): com[r.parameter] = num(r.common)
        else:
            for c in CON: con[c][r.parameter] = num(r[c])
    return com, con


# ---------------------------------------------------------------- 1 etch
def etch_lots(com, tool):
    p = pd.read_csv(os.path.join(HERE, "data/TA_PCM_DRIE_export_2025-02_2026-04.csv"))
    s = pd.read_csv(os.path.join(HERE, "data/TA_PCM_sidewall_xsection.csv"))
    p["loss"] = com["width_nominal_pcm"] - p.cd_top_20um_line
    s["ang"] = (s.angle_left_deg + s.angle_right_deg) / 2
    g = p.groupby("lot")
    out = pd.DataFrame(dict(etch_date=g.etch_date.first(), etch_tool=g.etch_tool.first(), layer_um=g.soi_nom_um.first(),
                            loss_um=g.loss.mean(), loss_sd_within_um=g.loss.std(), layer_meas_um=g.soi_thk_um.mean(),
                            angle_deg=s.groupby("lot").ang.mean())).reset_index()
    return out if tool is None else out[out.etch_tool == tool].reset_index(drop=True)


def gap_mean_inv(gap, loss, ang, t):
    """mean of 1/gap over depth; both walls of the gap lean back"""
    g1 = gap + loss; g2 = g1 + 2 * t * np.tan(np.radians(ang))
    return np.log(g2 / g1) / (g2 - g1)


# ---------------------------------------------------------------- 2 hinge torsion
def torsion(wt, wb, t, Gw, Gt, ny=28, nz=36):
    """wt, wb top/bottom width, t thickness [m]. Returns GK [N m2] and peak shear per unit twist rate [Pa m]."""
    c = np.linspace(-np.pi / 2, np.pi / 2, ny + 1); s = .3 * np.sin(c) + .4 * np.linspace(-.5, .5, ny + 1)
    c = np.linspace(-np.pi / 2, np.pi / 2, nz + 1); q = .3 * (np.sin(c) + 1) + .4 * np.linspace(0, 1, nz + 1)
    Y = s[:, None] * (wt + (wb - wt) * q[None, :]); Z = np.repeat(q[None, :] * t, ny + 1, 0)
    n = Y.size; id_ = np.arange(n).reshape(Y.shape)
    el = np.stack([id_[:-1, :-1], id_[1:, :-1], id_[1:, 1:], id_[:-1, 1:]], -1).reshape(-1, 4)
    xy = np.stack([Y.ravel()[el], Z.ravel()[el]], -1)
    Ke = np.zeros((len(el), 4, 4)); fe = np.zeros((len(el), 4)); g = 1 / np.sqrt(3)
    for a in (-g, g):
        for b in (-g, g):
            N = np.array([(1-a)*(1-b), (1+a)*(1-b), (1+a)*(1+b), (1-a)*(1+b)]) / 4
            dN = np.array([[-(1-b), 1-b, 1+b, -(1+b)], [-(1-a), -(1+a), 1+a, 1-a]]) / 4
            Jm = dN @ xy; det = np.linalg.det(Jm); B = np.linalg.solve(Jm, np.broadcast_to(dN, (len(el), 2, 4)))
            Ke += (np.einsum("ei,ej->eij", B[:, 0], B[:, 0]) / Gw + np.einsum("ei,ej->eij", B[:, 1], B[:, 1]) / Gt) * det[:, None, None]
            fe += 2 * N * det[:, None]
    K = coo_matrix((Ke.ravel(), (np.repeat(el, 4, 1).ravel(), np.tile(el, (1, 4)).ravel())), shape=(n, n)).tocsr()
    F = np.bincount(el.ravel(), fe.ravel(), n)
    fr = id_[1:-1, 1:-1].ravel(); phi = np.zeros(n); phi[fr] = spsolve(K[fr][:, fr].tocsc(), F[fr])
    P = phi.reshape(Y.shape)
    side = np.abs((P[1]-P[0]) / (Y[1]-Y[0]))
    face = np.abs((P[:, 1]-P[:, 0]) / (Z[:, 1]-Z[:, 0]))
    return F @ phi, max(side.max(), face.max())


# ---------------------------------------------------------------- 6 moving flatness
def plate_flatness(com, t, R, w_h, theta, f, N, Lf, wf, metal, deg=19):
    """largest departure from best-fit plane [m] over the aperture, plate bending under its own inertia"""
    c11, c12, c44 = (com[k] * 1e9 for k in ("C11", "C12", "C44"))
    q11, q12 = c11 - c12**2 / c11, c12 - c12**2 / c11                 # plane stress, crystal axes
    Q11 = (q11 + q12) / 2 + c44; Q12 = (q11 + q12) / 2 - c44; Q66 = (q11 - q12) / 2     # turned to <110>
    pw = lambda x, n: x**n if n >= 0 else 0 * x
    T = [(i, d - i) for d in range(1, deg + 1, 2) for i in range(0, d + 1, 2) if d > 1]
    x, w = np.polynomial.legendre.leggauss(40); r = (x + 1) / 2; a = np.arange(120) * 2 * np.pi / 120
    X = np.outer(r, np.cos(a)).ravel(); Y = np.outer(r, np.sin(a)).ravel(); W = np.repeat(w / 2 * r, 120) * 2 * np.pi / 120
    P = np.array([X**i * Y**j for i, j in T])
    xx = np.array([i*(i-1)*pw(X, i-2)*Y**j for i, j in T]); yy = np.array([j*(j-1)*X**i*pw(Y, j-2) for i, j in T])
    xy = np.array([i*j*pw(X, i-1)*pw(Y, j-1) for i, j in T])
    K = t**3/12/R**2*(Q11*((xx*W)@xx.T+(yy*W)@yy.T)+Q12*((xx*W)@yy.T+(yy*W)@xx.T)+4*Q66*(xy*W)@xy.T)
    acc = (2*np.pi*f)**2 * theta; m = com["rho_si"]*t + metal
    F = m*acc*R**3*(P*W)@Y; M = m*acc*R**4*np.sum(W*Y*Y)
    am = np.arccos(com["finger_y_min"]*1e-3/R); ph = np.pi/2+np.linspace(-am, am, 81); ph = np.r_[ph, ph+np.pi]
    mf = com["rho_si"]*Lf*wf*t*N/len(ph)
    for p in ph:                                                       # finger inertia, carried at the rim
        c, s = np.cos(p), np.sin(p); v = np.array([c**i*s**j for i, j in T]); dr = np.array([(i+j) for i, j in T])*v/R
        F += mf*acc*s*((R+Lf/2)*v+(R*Lf/2+Lf**2/3)*dr); M += mf*acc*s*s*((R+Lf/2)**2+Lf**2/12)
    g, wg = np.polynomial.legendre.leggauss(8); g = g*w_h/2; wg = wg*w_h/2; q = g/np.sum(wg*g*g)*M/2
    for sg in (1., -1.):                                               # hinge torque, spread over the hinge width
        for y, ww, qq in zip(g, wg, q): F -= ww*qq*np.array([sg**i*(y/R)**j for i, j in T])
    sc = np.sqrt(np.diag(K)); cf = np.linalg.solve(K/np.outer(sc, sc), F/sc)/sc
    u = np.linspace(-1, 1, 81); A, B = np.meshgrid(u, u); k = A**2+B**2 <= 1
    rr = com["flat_aperture"]*1e-3/2/R; A, B = A[k]*rr, B[k]*rr
    z = sum(ci*A**i*B**j for ci, (i, j) in zip(cf, T)); z -= np.sum(z*B)/np.sum(B*B)*B
    return np.abs(z).max()


class Mirror:
    """one concept; loss [um], angle [deg], t [um] may be arrays"""
    def __init__(s, com, g, b_plate, b_comb, g_mesh, cal=(1, 1, 1), b_lp=None):
        s.c, s.g, s.bp, s.bc, s.gm, s.cal, s.blp = com, g, b_plate, b_comb, g_mesh, cal, b_lp
        s.Gw, s.Gt = com["C44"]*1e9, (com["C11"]-com["C12"])/2*1e9
        s.metal = (com["rho_Au"]*com["t_metal_Au"]+com["rho_Cr"]*com["t_metal_Cr"])*1e-9
        s.R = g["D_plate"]/2*1e-6
        lo, an, th = np.linspace(0, 3.2, 7), np.linspace(0, 1.8, 5), g["t"]+np.array([-1., -.35, .35, 1.])
        tab = np.array([[[torsion(*s.width(l, a, t), t*1e-6, s.Gw, s.Gt, 40, 50)[0] for t in th] for a in an] for l in lo])
        s._GK = RegularGridInterpolator((lo, an, th), np.log(tab), method="cubic")
    def width(s, loss, ang, t):
        wt = s.g["w_hinge"]-loss; return wt*1e-6, (wt-2*t*np.tan(np.radians(ang)))*1e-6
    def GK(s, loss, ang, t):
        p = np.stack(np.broadcast_arrays(np.clip(loss, 0, 3.2), np.clip(ang, 0, 1.8), np.clip(t, s.g["t"]-1, s.g["t"]+1)), -1)
        v = np.exp(s._GK(p)); return v if np.ndim(loss) or np.ndim(ang) or np.ndim(t) else float(v[0])
    def lost(s, loss, ang, t): return loss+t*np.tan(np.radians(ang))   # mean over depth, um
    def J(s, loss, ang, t):
        k = t/s.g["t"]; x = s.lost(loss, ang, t)
        return s.g["J_plate"]*k*(1-2*x*1e-6/s.R)+s.g["J_finger"]*k*(1-x/s.g["finger_width"])+s.metal*np.pi*s.R**4/4
    def mass(s, loss, ang, t):
        k = t/s.g["t"]; x = s.lost(loss, ang, t)
        return s.g["m_plate"]*k+s.g["m_finger"]*k*(1-x/s.g["finger_width"])+s.metal*np.pi*s.R**2
    def f(s, L, loss, ang, t):
        return s.cal[0]*np.sqrt(2*s.GK(loss, ang, t)/(L*1e-6)/s.J(loss, ang, t))/2/np.pi
    def modes(s, L, loss, ang, t):
        a, b = s.width(loss, ang, t); h = t*1e-6; L = L*1e-6; E = s.c["E_110"]*1e9; R = s.R
        Iz = h*(a**3+a*a*b+a*b*b+b**3)/48; Iy = h**3*(a*a+4*a*b+b*b)/36/(a+b)
        m = s.mass(loss, ang, t); J = s.J(loss, ang, t)
        Jz = s.g["Jz_total"]*t/s.g["t"]-s.g["J_finger"]*2*s.lost(loss, ang, t)/s.g["finger_width"]*.75+s.metal*np.pi*R**4/2
        rot = 8/L*(1+3*R/L+3*R*R/L**2); h_ = lambda k, i: np.sqrt(k/i)/2/np.pi
        return dict(piston=h_(24*E*Iy/L**3, m), sideways=h_(24*E*Iz/L**3, m), inplane_rot=h_(E*Iz*rot, Jz), rocking=h_(E*Iy*rot, Jz-J))
    def snap(s, L, V, loss, ang, t):
        """electrostatic over mechanical stiffness for in-plane rotation, drive held on at rest. Compare with Run 1."""
        a, b = s.width(loss, ang, t); L = L*1e-6; R = s.R; Iz = t*1e-6*(a**3+a*a*b+a*b*b+b**3)/48
        k = 8*s.c["E_110"]*1e9*Iz/L*(1+3*R/L+3*R*R/L**2); rr = R+s.g["finger_engaged"]*.5e-6
        return float(V**2*s.C0(loss, ang, t)*(gap_mean_inv(s.g["gap"], loss, ang, t)*1e6)**2*rr**2/k)
    def sideways_derated(s, L, V, theta, loss, ang, t):
        """sideways mode with hinge-end flex (0.42 w added length per end) and comb pull, averaged over a drive cycle"""
        f0 = s.modes(L, loss, ang, t)["sideways"]; w = (s.g["w_hinge"]-s.lost(loss, ang, t))
        k = (2*np.pi*f0)**2*s.mass(loss, ang, t)*(1+.84*w/L)**-3; am = np.arccos(s.c["finger_y_min"]*1e-3/s.R)
        x = np.linspace(0, 2*np.pi, 2001)[:-1]; th = np.abs(theta*np.sin(x)); on = np.sin(x)*np.cos(x) < 0     # on while swinging to centre
        eng = np.mean(on*np.clip(1-th*(s.R+s.g["finger_engaged"]*.5e-6)/(t*1e-6), 0, None))
        ke = V**2*s.C0(loss, ang, t)*(gap_mean_inv(s.g["gap"], loss, ang, t)*1e6)**2*(.5-np.sin(2*am)/4/am)*eng
        return float(np.sqrt(max(k-ke, 0)/s.mass(loss, ang, t))/2/np.pi)
    def C0(s, loss, ang, t): return EPS0*2*s.g["N_fingers"]*s.g["finger_engaged"]*1e-6*t*gap_mean_inv(s.g["gap"], loss, ang, t)
    def b_air(s, loss, ang, t): return s.cal[1]*(s.bp+s.bc*s.gm*gap_mean_inv(s.g["gap"], loss, ang, t))
    def volts(s, theta, f, loss, ang, t, low_p=False):
        b = s.cal[1]*s.blp if low_p else s.b_air(loss, ang, t)
        return s.cal[2]*theta*np.sqrt(np.pi*b*2*np.pi*f/s.C0(loss, ang, t))
    def tau(s, L, theta, loss, ang, t):
        a, b = s.width(loss, ang, t); return torsion(a, b, t*1e-6, s.Gw, s.Gt, 120, 120)[1]*theta/(L*1e-6)/1e6


# ---------------------------------------------------------------- Run 1 correlation
def run1(com, con, cfd):
    d = pd.read_csv(os.path.join(HERE, "data/run1_LDV_results.csv")); lots = etch_lots(com, None).set_index("lot")
    p = pd.read_csv(os.path.join(HERE, "data/TA_PCM_DRIE_export_2025-02_2026-04.csv"))
    p = p[(p.lot == "TA25096") & p.wafer.isin([2, 7])]                 # the two wafers Run 1 die came from
    loss = com["width_nominal_pcm"]-p.cd_top_20um_line.mean(); t = p.soi_thk_um.mean(); ang = lots.loc["TA25096", "angle_deg"]
    A = con["MM4-A"]; r = cfd.loc[("RUN1", "air")]; rows = []          # Run 1 shares plate and comb with MM4-A
    for w, q in d.groupby("hinge_w_drawn_um"):
        g = dict(A, w_hinge=w, t=com["run1_t"], N_fingers=com["run1_N"], finger_engaged=com["run1_engaged"], gap=com["run1_gap"], finger_width=com["run1_finger_width"])
        m = Mirror(com, g, r.b_plate_Nms, r.b_comb_Nms, r.gap_um_as_meshed); L = com["run1_L"]
        fm, Q, V = q.f_scan_Hz.mean(), q.Q_ringdown_air.mean(), q.Vdrive_for_10deg_mech_V.mean()
        b = 2*np.pi*fm*m.J(loss, ang, t)/Q; m.cal = (1, b/m.b_air(loss, ang, t), 1)
        fp = float(m.f(L, loss, ang, t)); Vp = float(m.volts(np.radians(com["run1_theta"]), fm, loss, ang, t))
        a_, b_ = max(w, 50), min(w, 50); G = 169/2/1.28*1e9            # ROM v7 as sent: drawn width, isotropic, J drawn
        rom = np.sqrt(2*G*a_*b_**3*(1/3-.21*b_/a_*(1-(b_/a_)**4/12))*1e-24/L/1e-6/9.866e-14)/2/np.pi
        rows.append(dict(hinge_drawn_um=w, die=q.f_scan_Hz.count(), f_measured_Hz=fm, f_model_no_factor_Hz=fp, f_ratio=fm/fp, f_ratio_ROMv7=fm/rom,
                         Q_measured=Q, Q_from_CFD_alone=2*np.pi*fm*9.866e-14/r.b_total_Nms, b_measured_Nms=b, b_ratio_to_CFD_at_etched_gap=m.cal[1], V_measured=V, V_model=Vp, V_ratio=V/Vp,
                         V_ROMv7=np.radians(10)*np.sqrt(np.pi*r.b_total_Nms*2*np.pi*fm/2.071836e-12),
                         comb_snap_index=m.snap(L, V, loss, ang, t),
                         **{"predicted_mode_%s_Hz" % k: float(v) for k, v in m.modes(L, loss, ang, t).items()}))
    T = pd.DataFrame(rows); return T, (T.f_ratio.mean(), T.b_ratio_to_CFD_at_etched_gap.mean(), T.V_ratio.mean()), (loss, ang, t)


# ---------------------------------------------------------------- 8, 9 yield and cost
def gross_die(com, g):
    px, py = g["die_x"]+com["street"]/1e3, g["die_y"]+com["street"]/1e3; R = com["wafer_dia"]/2-com["edge_excl"]; best = 0
    for ox in np.linspace(0, 1, 21)[:-1]:
        for oy in np.linspace(0, 1, 21)[:-1]:
            i, j = np.arange(-60, 60), np.arange(-60, 60)
            x = np.maximum(abs((i+ox)*px-g["die_x"]/2), abs((i+ox)*px+g["die_x"]/2))[:, None]
            y = np.maximum(abs((j+oy)*py-g["die_y"]/2), abs((j+oy)*py+g["die_y"]/2))[None, :]
            best = max(best, int((x*x+y*y <= R*R).sum()))
    return best


def draw(com, g, lots, seed=1, loss_mean=None, accept=True):
    rng = np.random.default_rng(seed); mu = lots.loss_um.mean() if loss_mean is None else loss_mean
    sd = lots.loss_um.std()*com["sigma_lot_scale"]; b, a = np.polyfit(lots.loss_um, lots.angle_deg, 1)
    res = np.std(lots.angle_deg-(a+b*lots.loss_um), ddof=2)
    z = rng.standard_normal(8*NLOT); z = z[abs(mu+z*sd-com["loss_typical"]) <= com["lot_accept"]][:NLOT] if accept and sd > 0 else z[:NLOT]   # out-of-limit lots are refused, not paid for
    lot = (mu+sd*z)[:, None]; ang = a+b*lot+res*rng.standard_normal((NLOT, 1))
    if sd == 0: ang = ang*0+a+b*mu
    loss = lot+com["loss_within_3s"]/3*rng.standard_normal((NLOT, NDIE)); t = g["t"]+com["thk_within_3s"]/3*rng.standard_normal((NLOT, NDIE))
    return loss, np.broadcast_to(ang, loss.shape), t


def cost(com, g, lot_yield, gross, low_p, wafer_test=True, seed=2):
    k = "lp" if low_p else "air"; fy, py = com["final_yield"], com[f"pkg_{k}_yield"]
    waste = 1 if wafer_test else 1/lot_yield.mean()                   # untested: out-of-range die are packaged, then found at final test
    need = com["volume"]/fy/py; rng = np.random.default_rng(seed)
    per = com["wafers_per_lot"]*gross*com["die_yield"]
    got = np.zeros(4000); n = np.zeros(4000)
    for _ in range(600):
        m = got < need
        if not m.any(): break
        got[m] += per*rng.choice(lot_yield, m.sum()); n[m] += 1
    if (got < need).any(): return dict(cost=np.nan, lots=np.nan, p1=0., cost90=np.nan, need=need, per=per)
    W = com["wafers_per_lot"]*(g["wafer_price"]+com["wafer_test"]*wafer_test+com["dicing"])
    fixed = com["mask_set"]+com[f"pkg_{k}_tool"]; var = waste*(need*com[f"pkg_{k}_price"]+com["volume"]/fy*com["final_test"])
    c = (fixed+n*W+var)/com["volume"]
    return dict(cost=c.mean(), lots=n.mean(), p1=(n == 1).mean(), cost90=np.quantile(c, .9), need=need, per=per, nre=fixed/com["volume"],
                wafers=n.mean()*W/com["volume"], assembly=need*com[f"pkg_{k}_price"]/com["volume"], test=com["final_test"]/fy)


def test_window(com):
    """limits at wafer test that keep R3 at -20 to +50 C and full amplitude"""
    up = max(0, com["tcf_per_10C"]/10*(com["T_cold"]-com["T_test"])); dn = min(0, com["tcf_per_10C"]/10*(com["T_hot"]-com["T_test"]))
    return com["f_lo"]/(1+dn-com["amp_shift"]), com["f_hi"]/(1+up+com["amp_shift"])


def evaluate(com, g, m, lots, L, theta, gross, pkg="auto", **kw):
    lo, hi = test_window(com); mu = lots.loss_um.mean() if kw.get("loss_mean") is None else kw["loss_mean"]
    b, a = np.polyfit(lots.loss_um, lots.angle_deg, 1); ang = a+b*mu; t = g["t"]
    r = dict(L_um=L, f_mean_process_Hz=float(m.f(L, mu, ang, t)))
    ls, an, th = draw(com, g, lots, loss_mean=kw.get("loss_mean")); F = m.f(L, ls, an, th); ok = (F >= lo) & (F <= hi); Y = ok.mean(1)
    Fu = m.f(L, *draw(com, g, lots, loss_mean=kw.get("loss_mean"), accept=False))   # Cpk: measured lot spread as it stands, no lots removed
    r["f_lot_sigma_Hz"] = Fu.mean(1).std(); r["f_total_sigma_Hz"] = Fu.std(); r["Cpk_R9"] = min(com["f_hi"]-Fu.mean(), Fu.mean()-com["f_lo"])/3/Fu.std()
    r["yield_frequency"] = Y.mean(); r["yield_worst_10pct_lots"] = np.quantile(Y, .1)
    md = m.modes(L, mu, ang, t); f0 = r["f_mean_process_Hz"]; bd = com["mode_band"]; bad = []
    L3 = [(x, m.f(L, x, a+b*x, t), m.modes(L, x, a+b*x, t)) for x in np.linspace(mu-.8, mu+.8, 17)]
    L3 = [q for q in L3 if com["f_lo"] <= q[1] <= com["f_hi"]] or [(mu, f0, md)]
    r["V_air"] = float(m.volts(theta, f0, mu, ang, t)); r["V_low_pressure"] = float(m.volts(theta, f0, mu, ang, t, True))
    r["Q_air"] = 2*np.pi*f0*m.J(mu, ang, t)/m.b_air(mu, ang, t); r["Q_low_pressure"] = 2*np.pi*f0*m.J(mu, ang, t)/(m.cal[1]*m.blp)
    V = m.volts(theta, F, ls, an, th); r["V_air_worst_shipped"] = float(np.quantile(V[ok], .999)) if ok.sum() > 100 else np.nan
    r["flat_nm"] = plate_flatness(com, t*1e-6, m.R, (g["w_hinge"]-m.lost(mu, ang, t))*1e-6, theta, f0, g["N_fingers"], g["finger_length"]*1e-6,
                                  (g["finger_width"]-m.lost(mu, ang, t))*1e-6, m.metal)*1e9
    r["flat_worst_shipped_nm"] = r["flat_nm"]*(com["f_hi"]/f0)**2*(t/(t-com["thk_within_3s"]))**2
    M = (com["C11"]+com["C12"]-2*com["C12"]**2/com["C11"])*1e9; tf = (com["t_metal_Au"]+com["t_metal_Cr"])*1e-9
    roc = lambda sg, tt: M*(tt*1e-6)**2/6/(sg*1e6)/tf
    r["roc_m"] = roc(com["sigma_metal"], t); r["roc_worst_20C_m"] = roc(com["sigma_metal"]+com["sigma_metal_tol"], t-com["thk_within_3s"])
    r["roc_nominal_cold_m"] = roc(com["sigma_metal"]+com["Au_biaxial"]*com["dCTE"]*(20-com["T_cold"])*1e-3, t)
    bow = (com["flat_aperture"]*.5e-3)**2/4/r["roc_m"]*1e9               # resting bow, rim of aperture above its own best-fit plane
    r["flat_plus_resting_bow_nm"] = r["flat_nm"]+bow
    r["tau_MPa"] = m.tau(L, theta, mu, ang, t); r["tau_worst_MPa"] = m.tau(L, theta, mu-.6, a+b*(mu-.6), t)
    r["gap_rule_um"] = max(3, t/15)
    lowp = (max(r["V_air"], np.nan_to_num(r["V_air_worst_shipped"])) > com["V_max"]) if pkg == "auto" else pkg == "low"
    r["package"] = "5 mbar" if lowp else "air"; r["V_as_packaged"] = r["V_low_pressure"] if lowp else r["V_air"]
    r["sideways_derated_over_scan"] = m.sideways_derated(L, r["V_as_packaged"], theta, mu, ang, t)/f0
    for k, v in md.items():                                            # R4 judged on the plain and the derated ratio: both must clear
        r[f"mode_{k}_Hz"] = float(v); r[f"mode_{k}_over_scan"] = float(v)/f0
        for z in [q[2][k]/q[1] for q in L3+[(mu, f0, md)]]+([r["sideways_derated_over_scan"]] if k == "sideways" else []):
            why = "below scan" if z < 1 else "within 10 % of scan" if z < 1+bd else "within 10 % of drive" if 2*(1-bd) <= z <= 2*(1+bd) else None
            if why and (k, why) not in bad: bad.append((k, why))
    r["R4_problem"] = "; ".join(f"{k} {w}" for k, w in bad)
    r["comb_snap_index"] = m.snap(L, r["V_as_packaged"], mu, ang, t)
    c = cost(com, g, Y, gross, lowp, kw.get("wafer_test", True)); r["gross_die_per_wafer"] = gross; r["die_started"] = c["need"]
    r["good_die_per_lot_before_frequency"] = c["per"]; r["lots_expected"] = c["lots"]; r["p_one_lot_enough"] = c["p1"]
    for k in ("nre", "wafers", "assembly", "test", "cost", "cost90"): r[{"cost": "cost_per_module", "cost90": "cost_p90"}.get(k, "cost_"+k)] = c.get(k, np.nan)
    P = lambda x: "pass" if x else "FAIL"
    inr = com["f_lo"] <= r["f_mean_process_Hz"] <= com["f_hi"]
    r["R1"] = "pass at %.2f deg" % np.degrees(theta); r["R2"] = P(f0 >= com["f_lo"]); r["R3"] = "pass with 100 % screen" if inr else "FAIL: mean outside range"
    r["R4"] = P(not bad); r["R5"] = P(r["V_as_packaged"] <= com["V_max"]); r["R6"] = P(r["flat_worst_shipped_nm"] <= com["flat_max"])
    r["R7"] = P(r["roc_worst_20C_m"] >= com["roc_min"]); r["R8"] = P(r["tau_MPa"] <= com["tau_max"])
    r["R9"] = P(r["Cpk_R9"] >= com["cpk_min"]); r["R10"] = P(r["cost_per_module"] <= com["cost_max"])
    return r


def setup():
    com, con = load_inputs(); cfd = pd.read_csv(os.path.join(HERE, "data/damping_cfd_export.csv")).set_index(["geometry", "ambient"])
    R1, cal, _ = run1(com, con, cfd); M = {}
    for c in CON:
        a = cfd.loc[(c, "air")]; M[c] = Mirror(com, con[c], a.b_plate_Nms, a.b_comb_Nms, a.gap_um_as_meshed, cal, cfd.loc[(c, "low_pressure")].b_total_Nms)
    theta = np.radians(com["fov_usable"]/4/np.sqrt(1-com["speed_fraction"]**2))
    return com, con, cfd, R1, cal, M, theta


def solve_L(com, g, m, lots, loss_mean=None):
    if g["L_set"] != "auto": return g["L_set"]
    mu = lots.loss_um.mean() if loss_mean is None else loss_mean; b, a = np.polyfit(lots.loss_um, lots.angle_deg, 1)
    mid = (com["f_lo"]+com["f_hi"])/2; L = g["L_drawn"]*(float(m.f(g["L_drawn"], mu, a+b*mu, g["t"]))/mid)**2
    return round(L/com["L_round"])*com["L_round"]


def sensitivity(com, con, cfd, cal, M, theta, lots, res, G, concepts=("MM4-D", "MM4-A")):
    rows = []
    for c in concepts:
        g, m, L = con[c], M[c], res[c+" set"]["L_um"]; mu = lots.loss_um.mean()
        def go(name, com_=None, L_=L, pkg="auto", mir=m, lots_=lots, **kw):
            r = evaluate(dict(com, **(com_ or {})), g, mir, lots_, L_, theta, G[c], pkg, **kw)
            rows.append(dict(concept=c, case=name, **{k: r[k] for k in ("L_um", "f_mean_process_Hz", "Cpk_R9", "yield_frequency", "p_one_lot_enough", "lots_expected", "V_air", "V_air_worst_shipped",
                        "V_low_pressure", "mode_sideways_over_scan", "sideways_derated_over_scan", "R4", "package", "cost_per_module", "cost_p90")}))
        go("base")
        for k in (1.5, 2): go(f"lot-to-lot etch spread x {k}", dict(sigma_lot_scale=k))
        for d in (-.4, -.2, .2, .4): go(f"mean etch loss {d:+.1f} um from the eight-lot mean", loss_mean=mu+d)
        go("mean etch loss of the four 50 um lots only", loss_mean=lots.loss_um[lots.layer_um == 50].mean())
        go("mean etch loss of the two 75 um lots only", loss_mean=lots.loss_um[lots.layer_um == 75].mean())
        go("lot acceptance tightened to +/- 0.5 um", dict(lot_accept=.5))
        go("DRIE-1 etch (withdrawn)", dict(loss_typical=.5, lot_accept=.4), lots_=etch_lots(com, "DRIE-1"))
        for d in (-50, 50): go(f"hinge length {d:+d} um", L_=L+d)
        go("no guard band at wafer test", dict(amp_shift=0, tcf_per_10C=0))
        go("no wafer-level test; bad die found at final test", wafer_test=False)
        a, r1 = cfd.loc[(c, "air")], cfd.loc[("RUN1", "air")]
        e = Mirror(com, dict(con["MM4-A"]), r1.b_plate_Nms, r1.b_comb_Nms, r1.gap_um_as_meshed, cal); l1 = etch_lots(com, None).set_index("lot").loc["TA25096"]
        comb1 = r1.b_comb_Nms*4*gap_mean_inv(4, l1.loss_um, l1.angle_deg, 50); kp = (cal[1]*(r1.b_plate_Nms+comb1)-comb1)/r1.b_plate_Nms
        go("all extra damping put on the plate, none on the comb", mir=Mirror(com, g, a.b_plate_Nms*kp/cal[1], a.b_comb_Nms/cal[1], a.gap_um_as_meshed, cal, m.blp))
        go("air damping +10 % (hot air and larger swing)", mir=Mirror(com, g, m.bp, m.bc, m.gm, (cal[0], cal[1]*1.1, cal[2]), m.blp))
        go("sealed in air", pkg="air"); go("sealed at 5 mbar", pkg="low")
    c, g, m = "MM4-E", con["MM4-E"], M["MM4-E"]              # can a compromise length save E?
    for l in (785, 825, 865, 890): go(f"E at {l} um", L_=l, mir=m)
    return pd.DataFrame(rows)


def main():
    com, con, cfd, R1, cal, M, theta = setup(); lots = etch_lots(com, com["etch_tool"]); res = {}
    print(f"mirror amplitude {np.degrees(theta):.2f} deg; test window {test_window(com)[0]:.0f}-{test_window(com)[1]:.0f} Hz; k_f {cal[0]:.4f} k_b {cal[1]:.3f} k_V {cal[2]:.3f}")
    print(f"{com['etch_tool']} lots: loss {lots.loss_um.mean():.3f} +/- {lots.loss_um.std():.3f} um, angle {lots.angle_deg.mean():.3f} deg")
    G = {c: gross_die(com, con[c]) for c in CON}
    for c in CON:
        L = solve_L(com, con[c], M[c], lots)
        for tag, l in (("drawn", con[c]["L_drawn"]), ("set", L)):
            res[f"{c} {tag}"] = evaluate(com, con[c], M[c], lots, l, theta, G[c]); res[f"{c} {tag}"]["L_change_um"] = l-con[c]["L_drawn"]
            res[f"{c} {tag}"]["L_within_outline_limit"] = "yes" if abs(l-con[c]["L_drawn"]) <= com["L_change_max"] else "NO"
    T = pd.DataFrame(res); T.index.name = "quantity"; T.to_csv(os.path.join(HERE, "mm4_results.csv"), float_format="%.5g")
    R1.to_csv(os.path.join(HERE, "mm4_run1_check.csv"), index=False, float_format="%.5g")
    al = etch_lots(com, None)
    for c in CON: al[f"f_{c}_at_set_L_Hz"] = [float(M[c].f(res[f"{c} set"]["L_um"], l, a, con[c]["t"])) for l, a in zip(al.loss_um, al.angle_deg)]
    sensitivity(com, con, cfd, cal, M, theta, lots, res, G).to_csv(os.path.join(HERE, "mm4_sensitivity.csv"), index=False, float_format="%.5g")
    al.to_csv(os.path.join(HERE, "mm4_etch_lots.csv"), index=False, float_format="%.5g")
    pd.set_option("display.width", 250); print(T.to_string(float_format=lambda x: f"{x:.4g}")); print(R1.T.to_string()); print(al.to_string())
    return com, con, cfd, cal, M, theta, lots, res, G, T, al


if __name__ == "__main__": main()
