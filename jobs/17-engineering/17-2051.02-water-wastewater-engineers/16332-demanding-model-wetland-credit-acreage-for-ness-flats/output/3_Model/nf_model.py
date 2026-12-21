"""nf_model.py - daily water-table model of Ness Flats in plan view.

One layer of heads h(x, y, t) over soil whose transmissivity and storage depend on depth
to water (layered peat, sand below the peat on the east half).  Each step does:

  1. vertical: add rain + snowmelt, take evapotranspiration, spill ponded water above the
     surface-storage depth;
  2. ditches: set the stage in open reaches from the gauge-based record; in plugged reaches
     keep a water balance (seepage, rain, evaporation, inflow) capped at the plug crest;
  3. lateral: implicit Boussinesq flow, east-west then north-south (split-implicit), with
     volume carried conservatively through the layered storage curve.

Many runs (parameter sets and/or ditch layouts) are stepped together in the last array axis.
Pure numpy.  Units: ft, days.
"""
import numpy as np
import nf_data as D

# --------------------------------------------------------------- soil profile
Z1, Z2 = 1.0, 2.25            # base of fibric and hemic peat, ft below surface (mean of cores C-1 to C-4)
PEAT_W, PEAT_E = 7.24, 3.41   # mean peat thickness west / east of E 2640 (144 probes)
BASE_E = 10.0                 # base of sand, mean of the east-half auger holes

PNAMES = ["Kfib", "Khem", "Ksap", "Ksand", "Sfib", "Shem", "Ssap", "Ssand",
          "kc", "dET", "cA", "cB", "pond"]


# --------------------------------------------------------------- grid
def _grade(a, b, first, growth, cap):
    """Cell edges from a to b starting at `first` ft and growing to `cap`."""
    w, tot, L = [], 0.0, abs(b - a)
    s = first
    while tot + s < L - 1e-6:
        w.append(s); tot += s; s = min(s * growth, cap)
    w.append(L - tot)
    if len(w) > 1 and w[-1] < 0.5 * w[-2]:
        w[-2] += w[-1]; w.pop()
    w = np.array(w)
    return np.sign(b - a) * np.cumsum(w) + a


CAL_GRID = dict(xcap=70.0, ycap=75.0, first=5.0, growth=1.18)      # single-row calibration runs


def make_grid(xcap=40.0, ycap=45.0, first=4.0, growth=1.11, xw=-660.0, xe=6600.0, yn=6480.0):
    hw = D.DITCH_W / 2
    xa, xb = D.XA, D.XB
    ex = [xa - hw, xa + hw, xb - hw, xb + hw, 0.0, D.SIDE, D.XSAND, xw, xe]
    ex += list(_grade(xa - hw, 0, first, growth, xcap)) + list(_grade(0, xw, xcap, 1.5, 200))
    ex += list(_grade(xa + hw, D.XSAND, first, growth, xcap)) + list(_grade(xb - hw, D.XSAND, first, growth, xcap))
    ex += list(_grade(xb + hw, D.SIDE, first, growth, xcap)) + list(_grade(D.SIDE, xe, xcap, 1.5, 200))
    ex = np.unique(np.round(ex, 3))
    ey = [0.0] + list(_grade(0, 440, first, growth, 45))
    marks = [440]
    cuts = []
    for c, _ in D.PLUGS_A + D.PLUGS_B:
        cuts += [c - 30, c + 30]
    cuts += [D.YA_HEAD, D.SIDE - 50, D.SIDE - 20, D.SIDE, D.SIDE + 20, D.SIDE + 50, D.SIDE + 100, D.SIDE + 160, 2200.0, yn]
    for m in sorted(set(cuts)):
        if m <= marks[-1]:
            continue
        n = max(1, int(np.ceil((m - marks[-1]) / ycap - 1e-9)))
        marks += list(np.linspace(marks[-1], m, n + 1)[1:])
    ey = np.unique(np.round(ey + marks, 3))
    keep = np.ones(len(ey), bool)
    keep[1:-1] = np.diff(ey)[:-1] > 4.0
    ey = ey[keep]
    ey = np.r_[-10.0, ey]                       # row 0 is the JD-9 channel
    return ex, ey


def row_grid(n=2600.0, **kw):
    """Single east-west row at northing n (used for calibration on the well transects)."""
    ex, _ = make_grid(**{**CAL_GRID, **kw})
    return ex, np.array([n - 0.5, n + 0.5])


# --------------------------------------------------------------- linear solver
def thomas(a, b, c, d):
    """Tridiagonal solve along axis 0, vectorised over the rest.  Overwrites c and d."""
    n = b.shape[0]
    c[0] /= b[0]; d[0] /= b[0]
    for i in range(1, n):
        m = 1.0 / (b[i] - a[i] * c[i - 1])
        c[i] *= m
        d[i] = (d[i] - a[i] * d[i - 1]) * m
    for i in range(n - 2, -1, -1):
        d[i] -= c[i] * d[i + 1]
    return d


# --------------------------------------------------------------- ditch layouts
class Layout:
    """Ditch arrangement.

    pools: for each lateral a list of (y_low, y_high, crest) from upstream to downstream.
    fills: for each lateral a list of (y_low, y_high) filled or plugged to bank level.
    jd9:   'existing' bed and stage, 'repaired' (bed lowered to the 1919 plan grade), or a number
           (repaired, plus that many feet).
    Any part of a lateral not in a pool or fill is open and drains at the recorded stage.
    """
    def __init__(self, name, poolsA=(), poolsB=(), fillA=(), fillB=(), jd9="existing"):
        self.name, self.pools, self.fills, self.jd9 = name, (list(poolsA), list(poolsB)), (list(fillA), list(fillB)), jd9


def plugged(plugs, top):
    h = D.PLUG_LEN / 2
    p = sorted(plugs)
    pools = []
    for i, (c, crest) in enumerate(p):
        hi = p[i + 1][0] - h if i + 1 < len(p) else top
        pools.append((c + h, hi, crest))
    return pools[::-1], [(c - h, c + h) for c, _ in p]


def layouts(jd9="repaired"):
    """The cases reported.  Hydraulics north of the section line follow from each layout."""
    bank = D.ws_lines()["Lateral_B_bank"]
    bank_n = bank[0] + bank[1] * D.SIDE
    pa, fa = plugged(D.PLUGS_A, D.YA_HEAD)
    pb, fb = plugged(D.PLUGS_B, D.YB_HEAD)
    pb2, fb2 = plugged(D.PLUGS_B[:2], D.YB_HEAD)
    crest = D.PLUGS_B[1][1]
    L = {}
    L["existing"] = Layout("existing", jd9="existing")
    L["plugs"] = Layout("plugs", pa, pb, fa, fb, jd9)
    L["backfill"] = Layout("backfill", (), [(D.SIDE, D.YB_HEAD, bank_n)], [(0, D.YA_HEAD)], [(0, D.SIDE)], jd9)
    L["recommended"] = Layout("recommended", (), [(2200.0, D.YB_HEAD, crest)], [(0, D.YA_HEAD)], [(0, 2200.0)], jd9)
    L["plugs_lower"] = Layout("plugs_lower", pa, pb2, fa, fb2, jd9)
    L["A_only"] = Layout("A_only", (), (), [(0, D.YA_HEAD)], (), jd9)
    for st in (1800.0, 2600.0):                       # shorter and longer fill, crest at bank level
        c = bank[0] + bank[1] * st
        L[f"fillB_{st:.0f}"] = Layout(f"fillB_{st:.0f}", (), [(st, D.YB_HEAD, c)], [(0, D.YA_HEAD)], [(0, st)], jd9)
    for st in (4000.0, 4600.0):                       # Hayes water piped under a longer fill (not proposed)
        L[f"piped_{st:.0f}"] = Layout(f"piped_{st:.0f}", (), (), [(0, D.YA_HEAD)], [(0, st)], jd9)
    L["no_project"] = Layout("no_project", jd9=jd9)
    return L


# --------------------------------------------------------------- model
class Model:
    def __init__(self, ex, ey, q_surface, stagefit, par, lays, nsub=1, dz=0.0, xsand=D.XSAND):
        """par: array (K, len(PNAMES)); lays: list of K Layout objects."""
        self.ex, self.ey = ex, ey
        self.x, self.y = 0.5 * (ex[1:] + ex[:-1]), 0.5 * (ey[1:] + ey[:-1])
        self.dx, self.dy = np.diff(ex), np.diff(ey)
        nx, ny, K = len(self.x), len(self.y), len(par)
        self.nx, self.ny, self.K, self.nsub = nx, ny, K, nsub
        self.row = ny == 1
        P = {n: np.asarray(par)[:, i].astype(float) for i, n in enumerate(PNAMES)}
        self.P = P
        X, Y = np.meshgrid(self.x, self.y, indexing="ij")
        self.zg2 = D.surface(q_surface, X, np.maximum(Y, 0.0)) + dz
        if self.row:
            self.zg2 = D.row_surface(q_surface, self.x)[:, None] + dz
        self.zg = self.zg2[:, :, None]
        xs = np.broadcast_to(np.asarray(xsand, float), (K,))
        east = (self.x[:, None, None] > xs[None, None, :])
        self.b3 = np.where(east, PEAT_E, PEAT_W) - Z2
        self.b4 = np.where(east, BASE_E - PEAT_E, 0.0)
        self.S1, self.S2, self.S3 = P["Sfib"], P["Shem"], P["Ssap"]
        self.S4 = np.where(east, P["Ssand"], P["Ssap"])
        self.W1 = self.S1 * Z1
        self.W2 = self.W1 + self.S2 * (Z2 - Z1)
        self.W3 = self.W2 + self.S3 * self.b3
        self.z3 = Z2 + self.b3
        self.cd = np.where(east, P["cB"], P["cA"])           # ditch-face conductance, ft/day per ft of head
        # ---- ditch cells
        t = stagefit["table"]; ws = D.ws_lines()
        self.n_rise, self.R0 = stagefit["n"], stagefit["R0"]
        offA = t.base_ws["SG-A"] - (ws["Lateral_A"][0] + ws["Lateral_A"][1] * 2600)
        offB = np.mean([t.base_ws["SG-B"] - (ws["Lateral_B"][0] + ws["Lateral_B"][1] * 2600),
                        t.base_ws["SG-BN"] - (ws["Lateral_B"][0] + ws["Lateral_B"][1] * 5280)])
        offJ = np.mean([t.base_ws["SG-J1"] - (ws["JD9"][0] + ws["JD9"][1] * D.XA),
                        t.base_ws["SG-J2"] - (ws["JD9"][0] + ws["JD9"][1] * D.XB)])
        self.ix = [int(np.argmin(abs(self.x - D.XA))), int(np.argmin(abs(self.x - D.XB)))]
        yy = self.y
        self.floor = [ws["Lateral_A"][0] + offA + ws["Lateral_A"][1] * yy, ws["Lateral_B"][0] + offB + ws["Lateral_B"][1] * yy]
        self.bed = [ws["Lateral_A_bed"][0] + ws["Lateral_A_bed"][1] * yy, ws["Lateral_B_bed"][0] + ws["Lateral_B_bed"][1] * yy]
        self.coef = [t.coef["SG-A"], 0.5 * (t.coef["SG-B"] + t.coef["SG-BN"])]
        self.coefJ = 0.5 * (t.coef["SG-J1"] + t.coef["SG-J2"])
        jd = ws["JD9"][0] + offJ + ws["JD9"][1] * self.x
        drop = (ws["JD9_bed"][0] + ws["JD9_bed"][1] * self.x) - (ws["JD9_plan_bed"][0] + ws["JD9_plan_bed"][1] * self.x)
        self.jd9_lowering = drop
        # jd9: 'existing', 'repaired' (bed to 1919 plan grade, same water depth), or repaired plus a number (extra ft)
        low = lambda j: 0.0 * drop if j == "existing" else drop + (0.0 if j == "repaired" else float(j))
        self.stageJ = np.stack([jd - low(L.jd9) for L in lays], axis=-1)
        # masks: ditch[ilat][ny,K]
        self.mask = np.zeros((nx, ny, K), bool)
        self.lat_open, self.M, self.crest, self.pool = [], [], [], []
        for i, (ixc, head) in enumerate(zip(self.ix, (D.YA_HEAD, D.YB_HEAD))):
            op = np.zeros((ny, K), bool)
            npool = max([len(L.pools[i]) for L in lays] + [1])
            M = np.zeros((npool, ny, K), bool); cr = np.full((npool, K), np.nan)
            for k, L in enumerate(lays):
                o = (yy > 0) & (yy < head)
                for lo, hi in L.fills[i]:
                    o &= ~((yy > lo) & (yy < hi))
                op[:, k] = o
                for j, (lo, hi, c) in enumerate(L.pools[i]):
                    M[j, :, k] = o & (yy > lo) & (yy < hi); cr[j, k] = c
            self.mask[ixc] = op
            self.lat_open.append(op); self.M.append(M); self.crest.append(cr)
            self.pool.append(np.where(np.isnan(cr), 0.0, cr))
        self.anypool = [bool(m.any()) for m in self.M]
        if not self.row:
            self.mask[:, 0, :] = True
        self.soil = ~self.mask
        self.Q_hayes = 7200.0         # ft3/day entering at the north line in dry weather (0.083 cfs, 13 readings)
        self.h = None

    # storage curve: deficit W (ft of water below saturation) <-> depth d (ft)
    def W_of(self, d):
        return np.where(d <= 0, d,
               np.where(d <= Z1, self.S1 * d,
               np.where(d <= Z2, self.W1 + self.S2 * (d - Z1),
               np.where(d <= self.z3, self.W2 + self.S3 * (d - Z2), self.W3 + self.S4 * (d - self.z3)))))

    def d_of(self, W):
        return np.where(W <= 0, W,
               np.where(W <= self.W1, W / self.S1,
               np.where(W <= self.W2, Z1 + (W - self.W1) / self.S2,
               np.where(W <= self.W3, Z2 + (W - self.W2) / self.S3, self.z3 + (W - self.W3) / self.S4))))

    def S_of(self, d):
        return np.where(d <= Z1, self.S1, np.where(d <= Z2, self.S2, np.where(d <= self.z3, self.S3, self.S4)))

    def T_of(self, d):
        P = self.P
        T = P["Kfib"] * np.clip(Z1 - d, 0, Z1)
        T += P["Khem"] * np.clip(Z2 - d, 0, Z2 - Z1)
        T += P["Ksap"] * np.minimum(np.maximum(self.z3 - d, 0.02), self.b3)
        T += P["Ksand"] * np.minimum(np.maximum(self.z3 + self.b4 - d, 0.0), self.b4)
        return T

    def init(self, depth=0.3):
        self.W = self.W_of(np.full((self.nx, self.ny, self.K), depth))

    def step(self, rain, eto, rise, dt=1.0):
        """Advance one day.  Returns depth to water (ft)."""
        P, soil = self.P, self.soil
        n = self.nsub; dts = dt / n
        for _ in range(n):
            W = self.W
            # 1 vertical
            W = W - rain / n
            d = self.d_of(W)
            f = np.clip(1.0 - d / P["dET"], 0.0, 1.0)
            W = W + P["kc"] * eto / n * f
            W = np.maximum(W, -P["pond"])              # spill above surface storage
            d = self.d_of(W)
            h = self.zg - d
            T = self.T_of(d); S = self.S_of(d)
            # 2 ditch stages
            for i, ixc in enumerate(self.ix):
                op = self.lat_open[i]
                st = self.floor[i][:, None] + self.coef[i] * rise
                st = np.broadcast_to(st, op.shape)
                if self.anypool[i]:
                    st = self._pools(i, ixc, h, T, rain / n, eto / n, st, dts)
                h[ixc] = np.where(op, st, h[ixc])
            if not self.row:
                h[:, 0, :] = self.stageJ + self.coefJ * rise
            h0 = h.copy()
            # 3 lateral: x then y
            h = self._sweep(h, T, S, self.dx[:, None, None], dts, self.mask, self.cd)
            if not self.row:
                tr = lambda a: np.swapaxes(a, 0, 1)
                h = tr(self._sweep(tr(h), tr(T), tr(S), self.dy[:, None, None], dts, tr(self.mask),
                                   tr(np.broadcast_to(self.cd, T.shape))))
            self.W = np.where(soil, W - S * (h - h0), W)
            self.h = h
        return self.zg - np.where(soil, self.zg - self.d_of(self.W), self.h)

    def _sweep(self, h, T, S, w, dt, mask, cd):
        cd = np.broadcast_to(cd, T.shape)
        r = np.where(mask, 1.0 / cd, 0.5 * w / T)
        c = 1.0 / (r[:-1] + r[1:])
        g = S * w / dt
        b = g.copy(); lo = np.zeros_like(b); up = np.zeros_like(b)
        b[:-1] += c; b[1:] += c
        lo[1:] = -c; up[:-1] = -c
        rhs = g * h
        # ditch cells: head fixed
        b[mask] = 1.0; lo[mask] = 0.0; up[mask] = 0.0; rhs = np.where(mask, h, rhs)
        return thomas(lo, b, up, rhs)

    def _face(self, ixc, T):
        """Conductance (ft2/day per ft of ditch) from the ditch to the soil cell on each side."""
        cw = 1.0 / (0.5 * self.dx[ixc - 1] / T[ixc - 1] + 1.0 / self.cd[ixc - 1])
        ce = 1.0 / (0.5 * self.dx[ixc + 1] / T[ixc + 1] + 1.0 / self.cd[ixc + 1])
        return cw, ce

    def _pools(self, i, ixc, h, T, rain, eto, normal, dt):
        """Water balance of each ponded reach, upstream to downstream, level capped at the crest."""
        cw, ce = self._face(ixc, T)
        dy = self.dy[:, None]
        g = (cw + ce) * dy
        gh = (cw * h[ixc - 1] + ce * h[ixc + 1]) * dy
        low = self.bed[i][:, None] if i == 0 else normal      # A: bed (no inflow).  B: flowing stage from Hayes.
        low = np.broadcast_to(low, g.shape)
        st = normal.copy()
        over = 0.0 if i == 0 else self.Q_hayes
        inflow = np.full(self.K, over)
        for j in range(self.M[i].shape[0]):
            m = self.M[i][j]
            if not m.any():
                continue
            s0 = self.pool[i][j]
            wet = m & (s0[None, :] > low)
            area = np.maximum((wet * dy).sum(0) * 8.0, 400.0)
            Gs, GH = (wet * g).sum(0), (wet * gh).sum(0)
            dry = ((m & ~wet) * np.maximum(gh - g * low, 0.0)).sum(0)
            s1 = (area / dt * s0 + GH + dry + inflow + (rain - eto) / dt * area) / (area / dt + Gs)
            cr = self.crest[i][j]
            has = ~np.isnan(cr)
            s = np.minimum(s1, np.where(has, cr, 0.0))
            spill = np.maximum(GH - Gs * s + dry + inflow + (rain - eto) / dt * area - area / dt * (s - s0), 0.0)
            inflow = np.where(has, np.where(s1 > cr, spill, 0.0), inflow)
            self.pool[i][j] = np.where(has, s, 0.0)
            st = np.where(m, np.maximum(s[None, :], low), st)
        return st

    def ditch_gain(self, i, ylo=0.0, yhi=D.SIDE):
        """Ground-water seepage into a lateral within the section, ft3/day."""
        ixc = self.ix[i]; d = self.d_of(self.W); T = self.T_of(d); hh = self.zg - d
        cw, ce = self._face(ixc, T)
        q = cw * (hh[ixc - 1] - self.h[ixc]) + ce * (hh[ixc + 1] - self.h[ixc])
        yy = (self.y > ylo) & (self.y < yhi)
        return (q * self.lat_open[i] * self.dy[:, None])[yy].sum(0)
