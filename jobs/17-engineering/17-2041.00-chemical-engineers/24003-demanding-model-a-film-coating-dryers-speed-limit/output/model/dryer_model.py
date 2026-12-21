"""
Line 4 coating dryer model.

Follows one square metre of web through the five zones (or more) and predicts web
temperature, MEK profile through the coating, residual MEK, zone exhaust
concentration and the blister index.

Physics
-------
  * Coating: one-dimensional diffusion of MEK through a shrinking film, written in
    solids-mass coordinates so that the grid moves with the film:
        du/dt = d/dm ( D * c2^2 * du/dm )      u  = kg MEK / kg solids
                                               c2 = kg solids / m3 of film
    D is the Vrentas-Duda free-volume correlation of RDM-26-011 multiplied by a
    calibrated temperature correction (see CALIBRATION below).
  * Coating surface: Flory-Huggins equilibrium, gas-film mass transfer from the
    heat-transfer coefficient by the Chilton-Colburn analogy.
  * Web: lumped temperature, heated from both sides, cooled by evaporation.
  * Zone air: well mixed. Exhaust composition = zone air composition.

All quantities inside this file are SI. Plant units are converted in Case.
Calibrated constants are read from calibration.json (written by calibrate.py).
"""
import json
import os
from dataclasses import dataclass, field, replace
from typing import List, Optional

import numpy as np
from scipy.linalg.lapack import dgtsv

R = 8.314462
FT = 0.3048
CFM = FT**3 / 60.0                     # ft3/min -> m3/s
BTU = 5.678263                         # BTU/(h ft2 F) -> W/(m2 K)
P_STD, T_STD = 101325.0, 294.2611      # 14.696 psia, 70 F (EE-26-019)

# ---- Site (L4-DRY-001) -----------------------------------------------------
ELEVATION_FT = 1310.0
P_SITE = P_STD * (1 - 2.25577e-5 * ELEVATION_FT * FT) ** 5.25588   # Pa

# ---- Materials (RDM-26-011) ------------------------------------------------
M1, RHO1, CP1, HVAP = 0.07211, 805.0, 2250.0, 455e3     # MEK
RHO2, CP2 = 1150.0, 1700.0                              # dry coating solids
RHOB, CPB = 1390.0, 1250.0                              # polyester base
CHI = 0.40
D0, V1S, V2S, XI = 4.29e-4, 0.917, 0.850, 0.60
K11, K21T, K12, K22T = 1.10e-3, -92.0, 5.10e-4, -233.0
LFL = 0.014                                             # mole fraction (EE-26-019)

# ---- Gas film (literature values; scaled by calibrated f_k) ----------------
CP_AIR_MOLAR = 29.2                                     # J/(mol K)
LEWIS = 2.4                                             # MEK in air

# ---- Dryer (L4-DRY-001 Rev. 6) ---------------------------------------------
ZONE_FT = [20.0, 25.0, 25.0, 25.0, 30.0]
H_MFR = [13.2, 15.5, 16.9, 16.9, 16.2]                  # BTU/(h ft2 F), 100% fan
LFL_LIMIT = [40.0, 40.0, 40.0, 25.0, 25.0]              # % LFL, recipe limits
DAMPER_MIN = [950.0] * 5                                # acfm
DAMPER_MAX = [3800.0, 3000.0, 2200.0, 1800.0, 1800.0]   # acfm
PORT_A_FT, PORT_B_FT = 3.0, 1.0                         # after entry / before exit

# ---- Calibration -----------------------------------------------------------
_here = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CAL = dict(f_h=1.0, n_fan=0.7, f_k=1.0, lnD60=0.0, EcR=0.0)


def load_calibration(path=None):
    path = path or os.path.join(_here, "calibration.json")
    cal = dict(DEFAULT_CAL)
    if os.path.exists(path):
        with open(path) as f:
            cal.update(json.load(f)["best"])
    return cal


@dataclass
class Case:
    """One operating condition, in plant units."""
    dry_gsm: float                     # dry coat weight, g/m2
    solids: float                      # weight fraction solids at the die
    speed: float                       # m/min
    air_C: List[float]                 # supply air temperature by zone
    exh_acfm: List[float]              # exhaust by zone, actual ft3/min at duct temperature
    fan_pct: Optional[List[float]] = None    # default 100 in every zone
    base_um: float = 178.0             # base thickness
    width_m: float = 1.524             # coated width
    web_in_C: float = 23.0
    zone_ft: List[float] = field(default_factory=lambda: list(ZONE_FT))
    h_mfr: List[float] = field(default_factory=lambda: list(H_MFR))
    name: str = ""

    def __post_init__(self):
        if self.fan_pct is None:
            self.fan_pct = [100.0] * len(self.zone_ft)
        n = len(self.zone_ft)
        for k in ("air_C", "exh_acfm", "fan_pct", "h_mfr"):
            if len(getattr(self, k)) != n:
                raise ValueError(f"{k} needs {n} values, one per zone")
        if not 0.05 < self.solids < 0.95:
            raise ValueError("solids is a weight fraction, e.g. 0.32")

    def but(self, **kw):
        return replace(self, **kw)


def acfm_to_scfm(q, t_C):
    return q * (T_STD / (t_C + 273.15)) * (P_SITE / P_STD)


def scfm_to_acfm(q, t_C):
    return q / ((T_STD / (t_C + 273.15)) * (P_SITE / P_STD))


def psat(T):
    """MEK vapour pressure, Pa; T in K."""
    return 133.322 * 10 ** (7.06356 - 1261.339 / (T - 273.15 + 221.969))


def activity(u):
    """Flory-Huggins activity of MEK; u = kg MEK / kg solids."""
    u = np.maximum(u, 0.0)
    v1 = u / RHO1
    phi = v1 / (v1 + 1 / RHO2)
    q = 1 - phi
    return phi * np.exp(q + CHI * q * q)


def diffusivity_corr(u, T):
    """Vrentas-Duda correlation exactly as published in RDM-26-011, m2/s."""
    u = np.maximum(u, 0.0)
    w1 = u / (1 + u)
    w2 = 1 - w1
    v1 = u / RHO1
    phi = v1 / (v1 + 1 / RHO2)
    vfh = w1 * K11 * (K21T + T) + w2 * K12 * (K22T + T)
    d1 = D0 * np.exp(-(w1 * V1S + w2 * XI * V2S) / vfh)
    return 1e-4 * d1 * (1 - phi) ** 2 * (1 - 2 * CHI * phi)


def _grid(n, total, r=1.18):
    """Node positions in solids-mass coordinate, fine at the drying surface (m=0)."""
    d = r ** np.arange(n - 1)
    return np.concatenate([[0], np.cumsum(d)]) / d.sum() * total


def _time_fractions(n, r=1.05):
    """Step ends within a zone, as fractions; short steps after the zone entry."""
    d = r ** np.arange(n)
    return np.concatenate([[0], np.cumsum(d)]) / d.sum()


def simulate_many(cases, cals=None, nodes=30, steps=60):
    """
    Run a list of cases (all with the same number of zones) together.

    cals: None (use calibration.json), one dict for all cases, or a list of dicts.
    Integration is by a two-stage, second-order, L-stable implicit Runge-Kutta method with
    Newton iteration. The cases are stacked into one tridiagonal system for speed.
    """
    B = len(cases)
    if cals is None:
        cals = load_calibration()
    if isinstance(cals, dict):
        cals = [cals] * B
    nz = len(cases[0].zone_ft)
    if any(len(c.zone_ft) != nz for c in cases):
        raise ValueError("all cases in one call need the same number of zones")
    col = lambda f: np.array([f(c) for c in cases], float)
    cp = lambda k: np.array([c[k] for c in cals], float)
    f_h, n_fan, f_k, lnD60, EcR = (cp(k) for k in
                                   ("f_h", "n_fan", "f_k", "lnD60", "EcR"))
    N = nodes
    ms = col(lambda c: c.dry_gsm) * 1e-3
    xi = _grid(N, 1.0)
    dm = np.diff(xi)[None, :] * ms[:, None]
    w = np.empty(N)
    w[0], w[-1] = np.diff(xi)[0] / 2, np.diff(xi)[-1] / 2
    w[1:-1] = (np.diff(xi)[1:] + np.diff(xi)[:-1]) / 2
    cv = w[None, :] * ms[:, None]
    cap_dry = RHOB * CPB * col(lambda c: c.base_um) * 1e-6 + ms * CP2
    v = col(lambda c: c.speed) / 60.0
    area = v * col(lambda c: c.width_m)                          # m2/s of coated web

    def gfun(u, T):
        c2 = 1 / (u / RHO1 + 1 / RHO2)
        fac = np.exp(lnD60 - EcR * (1 / T - 1 / 333.15))
        return diffusivity_corr(u, T[:, None]) * fac[:, None] * c2 * c2

    def flux(u0, T, yb, kmol):
        ys = activity(u0) * psat(T) / P_SITE
        # log-mean (Stefan flow) driving force, continued linearly above ys = 0.9
        lg = np.where(ys < 0.9, -np.log(1 - np.minimum(ys, 0.9)),
                      2.302585 + 10 * (ys - 0.9))
        return M1 * kmol * (np.log(1 - yb) + lg)

    def stage(bu, bT, a, u, T, h, Ta, yb, kmol):
        """Solve u = bu + a*f(u,T), T = bT + a*fT(u,T) by Newton iteration."""
        for it in range(10):
            eu = 1e-6 * np.maximum(u, 1e-4)
            g = gfun(u, T)
            gp = (gfun(u + eu, T) - g) / eu
            du = u[:, 1:] - u[:, :-1]
            gm = 0.5 * (g[:, 1:] + g[:, :-1]) / dm
            f = gm * du                                          # toward the surface
            fl = -gm + 0.5 * gp[:, :-1] * du / dm                # d f / d u_i
            fr = gm + 0.5 * gp[:, 1:] * du / dm                  # d f / d u_i+1
            j = flux(u[:, 0], T, yb, kmol)
            ju = (flux(u[:, 0] + eu[:, 0], T, yb, kmol) - j) / eu[:, 0]
            jT = (flux(u[:, 0], T + 1e-3, yb, kmol) - j) / 1e-3
            C = cap_dry + CP1 * (cv * u).sum(1)
            # temperature equation, linear in dT and du0
            rT = C * (bT - T) + a * (2 * h * (Ta - T) - HVAP * j)
            kT = C + a * (2 * h + HVAP * jT)
            # species equations
            r = cv * (bu - u)
            r[:, :-1] += a[:, None] * f
            r[:, 1:] -= a[:, None] * f
            r[:, 0] -= a * (j + jT * rT / kT)
            d = cv.copy()
            d[:, :-1] -= a[:, None] * fl
            d[:, 1:] += a[:, None] * fr
            d[:, 0] += a * (ju - jT * a * HVAP * ju / kT)
            up = np.zeros_like(d); lo = np.zeros_like(d)
            up[:, :-1] = -a[:, None] * fr
            lo[:, 1:] = a[:, None] * fl
            x = dgtsv(lo.ravel()[1:], d.ravel(), up.ravel()[:-1], r.ravel())[3]
            x = x.reshape(B, N)
            dT = (rT - a * HVAP * ju * x[:, 0]) / kT
            u = np.maximum(u + x, 0.1 * u)                       # damped
            T = T + np.clip(dT, -8, 8)
            if np.abs(x).max() < 1e-7 and np.abs(dT).max() < 1e-5:
                return u, T
        return None

    frac = _time_fractions(steps)
    gam = 1 - 1 / np.sqrt(2)

    def advance(u, T, dt, args, depth=0):
        """One time step; halves itself if the Newton iteration fails."""
        a = gam * dt
        s1 = stage(u, T, a, u, T, *args)
        if s1 is not None:
            bu = u + (1 - gam) / gam * (s1[0] - u)
            bT = T + (1 - gam) / gam * (s1[1] - T)
            s2 = stage(bu, bT, a, s1[0], s1[1], *args)
            if s2 is not None:
                return s2
        if depth > 8:
            raise RuntimeError("time step failed; check the inputs of the cases")
        u, T = advance(u, T, dt / 2, args, depth + 1)
        return advance(u, T, dt / 2, args, depth + 1)

    def march(u, T, L, h, Ta, yb, kmol):
        us, Ts = [u], [T]
        tz = L / v
        for k in range(steps):
            dt = tz * (frac[k + 1] - frac[k])
            u, T = advance(u, T, dt, (h, Ta, yb, kmol))
            us.append(u); Ts.append(T)
        return np.array(us), np.array(Ts)

    solids = col(lambda c: c.solids)
    u = np.repeat(((1 - solids) / solids)[:, None], N, axis=1)
    T = col(lambda c: c.web_in_C) + 273.15
    outs = [dict(case=c, portA=[], portB=[], lfl_pct=[], evap_g_s=[], h_W=[],
                 mek_exit_gsm=[], web_exit_C=[], blister_by_zone=[],
                 web_max_by_zone=[]) for c in cases]
    acc = [dict(x=[], T=[], mek=[], bl=[]) for _ in cases]
    x0 = np.zeros(B)
    yb = np.full(B, 0.005)
    for z in range(nz):
        L = col(lambda c: c.zone_ft[z]) * FT
        Ta = col(lambda c: c.air_C[z]) + 273.15
        h = f_h * col(lambda c: c.h_mfr[z]) * BTU * (
            col(lambda c: c.fan_pct[z]) / 100) ** n_fan
        kmol = f_k * h / (CP_AIR_MOLAR * LEWIS ** (2 / 3))       # mol/(m2 s)
        n_exh = P_SITE * col(lambda c: c.exh_acfm[z]) * CFM / (R * Ta)   # mol/s
        before = (cv * u).sum(1)

        # zone air balance: find the zone concentration that the evaporation supports
        a = yb.copy()
        for it in range(8):
            us, Ts = march(u, T, L, h, Ta, a, kmol)
            fa = (before - (cv * us[-1]).sum(1)) * area / M1 / n_exh - a
            if np.abs(fa).max() < 2e-6:
                break
            if it == 0:
                new = a + fa
            else:
                den = fa - fo
                slope = np.where(np.abs(den) > 1e-14, (a - ao) / np.where(
                    np.abs(den) > 1e-14, den, 1.0), -1.0)
                new = a - fa * np.clip(slope, -1.5, -0.05)
            ao, fo = a, fa
            a = np.clip(new, 0.0, 0.25)
        yb = a
        mek = (us * cv[None]).sum(2)                             # time, case
        bl = (activity(us) * psat(Ts)[:, :, None] / P_SITE).max(axis=2)
        for i in range(B):
            xs = frac * L[i]
            t_i = Ts[:, i] - 273.15
            o = outs[i]
            ev = (mek[0, i] - mek[-1, i]) * area[i]
            o["portA"].append(float(np.interp(PORT_A_FT * FT, xs, t_i)))
            o["portB"].append(float(np.interp(L[i] - PORT_B_FT * FT, xs, t_i)))
            o["evap_g_s"].append(1e3 * ev)
            o["lfl_pct"].append(100 * ev / M1 / n_exh[i] / LFL)
            o["h_W"].append(h[i])
            o["mek_exit_gsm"].append(1e3 * mek[-1, i])
            o["web_exit_C"].append(t_i[-1])
            o["blister_by_zone"].append(float(bl[:, i].max()))
            o["web_max_by_zone"].append(float(t_i.max()))
            q = acc[i]
            q["x"].append(x0[i] + xs); q["T"].append(t_i)
            q["mek"].append(1e3 * mek[:, i]); q["bl"].append(bl[:, i])
        u, T = us[-1], Ts[-1]
        x0 = x0 + L
    for i, (o, q, c) in enumerate(zip(outs, acc, cases)):
        o["x_m"] = np.concatenate(q["x"])
        o["web_C"] = np.concatenate(q["T"])
        o["mek_gsm"] = np.concatenate(q["mek"])
        o["blister_profile"] = np.concatenate(q["bl"])
        o["residual_mg"] = 1e3 * o["mek_exit_gsm"][-1]
        o["blister"] = max(o["blister_by_zone"])
        o["web_max_C"] = max(o["web_max_by_zone"])
        o["exh_scfm"] = [acfm_to_scfm(a, t) for a, t in zip(c.exh_acfm, c.air_C)]
        o["exh_scfm_total"] = float(sum(o["exh_scfm"]))
        o["fed_g_s"] = 1e3 * ms[i] * (1 - solids[i]) / solids[i] * area[i]
    return outs


def simulate(case, cal=None, **kw):
    """Run one case. Returns a dict of results in plant units."""
    return simulate_many([case], cal, **kw)[0]
