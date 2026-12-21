"""nf_verify.py - numerical checks of the solver, and the ditch backwater check at the north line."""
import numpy as np
from scipy.special import erfc
import scipy.sparse as sp, scipy.sparse.linalg as sla
import nf_data as D, nf_model as M, nf_calibrate as K

def _flat(par, stage, depth0, K_=1, **kw):
    """Single-row model with flat ground at El. 100, clay base everywhere, both ditches at `stage`."""
    ex, ey = M.row_grid(**kw)
    F = K.forcing(); q = D.fit_surface()[0]
    m = M.Model(ex, ey, q, F[4], par[None], [M.Layout("x")], xsand=9e9)
    m.zg = np.full_like(m.zg, 100.0); m.floor = [np.array([stage]), np.array([stage])]
    m.init(depth0)
    return m

def test_steady():
    """Recharge between two ditches: h^2 = hs^2 + (R/K) x (L - x) (Dupuit)."""
    kk, R = 20.0, 1e-4
    par = np.array([kk, kk, kk, kk, .1, .1, .1, .1, 0, 5, 1e4, 1e4, .1])
    m = _flat(par, 97.0, 2.5)
    for _ in range(12000): d = m.step(R, 0.0, 0.0)
    h = 100 - d[:, 0, 0] - (100 - M.PEAT_W)
    a, b = D.XA + 5, D.XB - 5
    i = (m.x > a) & (m.x < b)
    hs = 97 - (100 - M.PEAT_W)
    an = np.sqrt(hs ** 2 + R / kk * (m.x[i] - a) * (b - m.x[i]))
    out = float(m.ditch_gain(0, -9e9, 9e9)[0] + m.ditch_gain(1, -9e9, 9e9)[0])
    inn = R * (m.ex[-1] - m.ex[0] - 2 * D.DITCH_W)
    return float(np.abs(h[i] - an).max()), float(h[i].max() - hs), out / inn - 1

def test_transient():
    """Small sudden drop at a ditch: s = s0 erfc(x / sqrt(4 T t / S))."""
    kk, S, s0 = 20.0, .15, .05
    par = np.array([kk, kk, kk, kk, S, S, S, S, 0, 5, 1e4, 1e4, .1])
    m = _flat(par, 98.0 - s0, 2.0)
    T = kk * (M.PEAT_W - 2.0); res = []
    for t in range(1, 61):
        d = m.step(0.0, 0.0, 0.0)
        if t in (14, 60):
            i = (m.x < D.XA - 5) & (m.x > 300); x = D.XA - 5 - m.x[i]
            res.append(float(np.abs((d[i, 0, 0] - 2.0) - s0 * erfc(x / np.sqrt(4 * T * t / S))).max() / s0))
    return res

def test_split(par, q, days=120):
    """Split-implicit solver against a fully coupled sparse solve, existing ditches, summer 2025."""
    F = K.forcing(); st, p, win, eto, sf = F[:5]
    ex, ey = M.make_grid(xcap=110, ycap=150, first=6, growth=1.35)
    mk = lambda: M.Model(ex, ey, q, sf, par[None], [M.Layout("existing")])
    a, b = mk(), mk(); a.init(.3); b.init(.3)
    rise = D.rise_index(p, sf["n"], sf["R0"]); i0 = st.index.get_loc("2025-05-15")
    nx, ny = a.nx, a.ny; idx = np.arange(nx * ny).reshape(nx, ny)
    class Full(M.Model): pass
    def sweep_full(h, T, S):
        mask, cd = b.mask[:, :, 0], np.broadcast_to(b.cd, T.shape)[:, :, 0]
        T, S, h = T[:, :, 0], S[:, :, 0], h[:, :, 0]
        rx = np.where(mask, 1 / cd, .5 * b.dx[:, None] / T); ry = np.where(mask, 1 / cd, .5 * b.dy[None, :] / T)
        cx = b.dy[None, :] / (rx[:-1] + rx[1:]); cy = b.dx[:, None] / (ry[:, :-1] + ry[:, 1:])
        g = S * b.dx[:, None] * b.dy[None, :]; diag = g.copy(); I, J, V = [], [], []
        for c, p1, p2 in ((cx, idx[:-1], idx[1:]), (cy, idx[:, :-1], idx[:, 1:])):
            I += [p1.ravel(), p2.ravel()]; J += [p2.ravel(), p1.ravel()]; V += [-c.ravel()] * 2
            np.add.at(diag.ravel(), p1.ravel(), c.ravel()); np.add.at(diag.ravel(), p2.ravel(), c.ravel())
        mk_ = mask.ravel(); I, J, V = map(np.concatenate, (I, J, V)); V = np.where(mk_[I], 0, V)
        A = sp.csc_matrix((np.r_[V, np.where(mk_, 1, diag.ravel())], (np.r_[I, idx.ravel()], np.r_[J, idx.ravel()])))
        return sla.spsolve(A, np.where(mk_, h.ravel(), (g * h).ravel())).reshape(nx, ny)[:, :, None]
    calls = {"n": 0}
    def patched(h, T, S, w, dt, mask, cd):
        calls["n"] += 1
        if calls["n"] % 2:                 # replace the x sweep by the coupled solve, skip the y sweep
            return sweep_full(h, T, S)
        return h
    b._sweep = patched
    e = []
    for t in range(i0, i0 + days):
        da, db = a.step(win[t], eto[t], rise[t]), b.step(win[t], eto[t], rise[t])
        s = a.soil[:, :, 0]; e.append((da - db)[s][:, 0])
    e = np.concatenate(e)
    return float(np.sqrt((e ** 2).mean())), float(np.percentile(np.abs(e), 99))

# ------------------------------------------------------------------ open-channel check
def backwater(crest, y_pool, flow_cfs, n=None, b=4.0, z=0.95, top_len=30.0):
    """Standard-step profile in Lateral B from a fill or plug at y_pool to the north line.

    Returns rise of the water surface at the north line above normal depth (ft)."""
    ws, bed = D.ws_lines()["Lateral_B"], D.ws_lines()["Lateral_B_bed"]; S0 = bed[1]
    geo = lambda y: (y * (b + z * y), b + 2 * y * np.sqrt(1 + z * z))
    q = lambda y, n: 1.486 / n * geo(y)[0] * (geo(y)[0] / geo(y)[1]) ** (2 / 3) * np.sqrt(S0)
    if n is None:                          # roughness that reproduces the recorded dry-weather depth and flow
        n = q(0.55, 1.0) / 0.083
    lo, hi = .01, 6.0
    for _ in range(60):
        mid = .5 * (lo + hi); lo, hi = (mid, hi) if q(mid, n) < flow_cfs else (lo, mid)
    yn = .5 * (lo + hi)
    head = (flow_cfs / (2.6 * top_len)) ** (2 / 3)        # broad-crested spill over the fill top
    wse, x = crest + head, y_pool; y = max(wse - (bed[0] + bed[1] * x), yn)
    dx = 10.0
    while x < D.SIDE - 1e-6:
        Sf = (flow_cfs / q(max(y, yn), n)) ** 2 * S0
        y = max(y - (S0 - Sf) * dx, yn); x += dx
    return n, yn, head, y - yn

# ------------------------------------------------------------------ prospectus equation (comment 4)
def van_schilfgaarde(K_, f_, ditch, barrier, drop=1.0, days=14.0, perim=3.0):
    """Lateral effect (half the drain spacing, ft) for the water table to fall `drop` ft from the surface in `days`.

    Equivalent depth below the ditch from Hooghoudt, iterated with the spacing."""
    m0, m1, below, S = ditch, ditch - drop, barrier - ditch, 200.0
    r = perim / np.pi
    for _ in range(100):
        ratio = below / S
        de = below / (1 + ratio * (8 / np.pi * np.log(below / r) - 3.4)) if ratio < .3 else S / (8 / np.pi * (np.log(S / r) - 1.15))
        S = np.sqrt(9 * K_ * days * de / (f_ * np.log(m0 * (2 * de + m1) / (m1 * (2 * de + m0)))))
    return S / 2

def lateral_effect(par):
    """Prospectus inputs, then fitted soils: thickness-weighted K, porosity of the top foot, mean ditch depth."""
    p = dict(zip(M.PNAMES, par)); A, B = (D.sheet(n).dropna(subset=["Bank El."]) for n in ("Lateral_A", "Lateral_B"))
    dep = [float((s["Field ground El."] - s["Ditch bed El."]).mean()) for s in (A, B)]
    top = p["Kfib"] * M.Z1 + p["Khem"] * (M.Z2 - M.Z1)
    KW = (top + p["Ksap"] * (M.PEAT_W - M.Z2)) / M.PEAT_W
    KE = (top + p["Ksap"] * (M.PEAT_E - M.Z2) + p["Ksand"] * (M.BASE_E - M.PEAT_E)) / M.BASE_E
    return [["Prospectus inputs", 1.8, .15, 4.5, 7.0, van_schilfgaarde(1.8, .15, 4.5, 7.0)],
            ["Lateral A, fitted soils", KW, p["Sfib"], dep[0], M.PEAT_W, van_schilfgaarde(KW, p["Sfib"], dep[0], M.PEAT_W)],
            ["Lateral B, fitted soils", KE, p["Sfib"], dep[1], M.BASE_E, van_schilfgaarde(KE, p["Sfib"], dep[1], M.BASE_E)]]
