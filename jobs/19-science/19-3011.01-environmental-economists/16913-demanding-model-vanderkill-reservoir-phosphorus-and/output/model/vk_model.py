"""The coupled water-sediment model of SWS-26-041, vectorised over parameter draws.

  dP/dt = [L + R*A]/V - (s + Q/V)*P                P  ug/L, L kg/yr, Q million m3/yr, V million m3
  dM/dt = phi*s*P*V/A - b*M - R                    M  g/m2, R g/m2/yr, A km2
  R     = r*M*P^q/(m^q + P^q)
Units: 1 kg in 1 million m3 = 1 ug/L, and 1 g/m2 over 1 km2 = 1000 kg. Steps are 1/48 year (Heun),
driven by monthly flow and load.
"""
import numpy as np
from vk_data import V, A, A1, A2, YEARS

NSUB = 4
PN = ["s", "m", "q", "M0", "r", "phi", "b", "P0", "g"]   # g = multiplier on grab-sample loads


def gate(P, m, q):
    """Share of the maximum release reached at water phosphorus P."""
    return 1.0 / (1.0 + np.exp(np.clip(q * (np.log(m) - np.log(P)), -60, 60)))


def month_step(P, M, L, Q, p, cut=1.0, nsub=NSUB):
    """Advance one month. L and Q are ANNUAL RATES in that month. M may hold zones on axis 0;
    'p["c"]' then gives each zone's share of settling per unit area. Returns P, M, mean P."""
    dt = 1 / 12 / nsub
    zones = M.ndim > np.ndim(P)
    wz = p.get("wz")
    def f(P_, M_):
        k = p["r"] * cut * gate(P_, p["m"], p["q"])
        Mbar = (wz * M_).sum(0) if zones else M_
        dP = (L + 1000 * k * Mbar * A) / V - (p["s"] + Q / V) * P_
        inflow = p["phi"] * p["s"] * P_ * V / A / 1000
        dM = (p["c"] * inflow if zones else inflow) - (p["b"] + k) * M_
        return dP, dM
    acc = 0.0
    for _ in range(nsub):
        a1, c1 = f(P, M)
        a2, c2 = f(P + dt * a1, M + dt * c1)
        Pn = np.maximum(P + dt * (a1 + a2) / 2, 0.5)
        M = np.maximum(M + dt * (c1 + c2) / 2, 0.0)
        acc = acc + (P + Pn) / 2 * dt
        P = Pn
    return P, M, acc * 12


def hindcast(p, t, nsub=NSUB, last=2025):
    """Run 1989-'last' on the recorded loads. Returns month-mean P [month, draw], July M by year, end state."""
    Q = t.Q.values * 12
    Lg, Lo, Lw = (t.Ltrib_raw * t.grab).values * 12, (t.Ltrib_raw * (1 - t.grab)).values * 12, t.Ltil.values * 12
    P, M = np.array(p["P0"], float), np.array(p["M0"], float)
    n = (last - YEARS[0] + 1) * 12
    out, Mj = [], []
    for i in range(n):
        P, M, mean = month_step(P, M, Lg[i] * p["g"] + Lo[i] + Lw[i], Q[i], p, nsub=nsub)
        out.append(mean)
        if i % 12 == 6:
            Mj.append(M)
    return np.array(out), np.array(Mj), P, M


# ---------- stability ----------
def load_for_P(P, M, p, Qbar):
    """External load (kg/yr) that holds P steady with the sediment stock frozen at M."""
    R = p["r"] * M * gate(P, p["m"], p["q"])
    return (p["s"] + Qbar / V) * P * V - 1000 * R * A


def folds(M, p, Qbar, grid=np.linspace(5, 150, 2901)):
    """Critical loads with sediment frozen at M. Returns (tip load, P at tip, return load, P at return),
    or NaNs where the curve has no fold (P then rises smoothly with load)."""
    L = load_for_P(grid, M, p, Qbar)
    d = np.diff(L)
    dn = np.where((d[:-1] > 0) & (d[1:] <= 0))[0]
    up = np.where((d[:-1] <= 0) & (d[1:] > 0))[0]
    if len(dn) == 0:
        return (np.nan,) * 4
    i, j = dn[0] + 1, (up[0] + 1 if len(up) else -1)
    return L[i], grid[i], L[j], grid[j]


def long_run_states(Lext, p, Qbar, grid=np.linspace(3, 200, 19701)):
    """Steady states of the whole system (sediment free to adjust) at constant load, with stability."""
    k = p["r"] * gate(grid, p["m"], p["q"])
    M = p["phi"] * p["s"] * grid * V / A / 1000 / (p["b"] + k)
    h = (Lext + 1000 * k * M * A) / V - (p["s"] + Qbar / V) * grid
    idx = np.where(np.sign(h[:-1]) != np.sign(h[1:]))[0]
    res = []
    for i in idx:
        P, M_ = grid[i], M[i]
        def rhs(x):
            kk = p["r"] * gate(x[0], p["m"], p["q"])
            return np.array([(Lext + 1000 * kk * x[1] * A) / V - (p["s"] + Qbar / V) * x[0],
                             p["phi"] * p["s"] * x[0] * V / A / 1000 - (p["b"] + kk) * x[1]])
        x0, J = np.array([P, M_]), np.zeros((2, 2))
        for j in range(2):
            e = np.zeros(2); e[j] = 1e-4 * x0[j]
            J[:, j] = (rhs(x0 + e) - rhs(x0 - e)) / (2 * e[j])
        res.append((P, M_, bool(np.linalg.eigvals(J).real.max() < 0)))
    return res


def run_constant(p, Lext, Qbar, P0, M0, years, shape_Q=None, shape_L=None):
    """Deterministic run at a constant (or year-indexed) load. Returns annual mean P and end-year M."""
    P, M = np.array(P0, float), np.array(M0, float)
    Ps, Ms = [], []
    for y in range(years):
        Ly = Lext[y] if np.ndim(Lext) else Lext
        Qy = Qbar[y] if np.ndim(Qbar) else Qbar
        tot = 0
        for i in range(12):
            l = Ly * (12 * shape_L[i] if shape_L is not None else 1)
            qv = Qy * (12 * shape_Q[i] if shape_Q is not None else 1)
            P, M, a = month_step(P, M, l, qv, p)
            tot += a / 12
        Ps.append(tot); Ms.append(M)
    return np.array(Ps), np.array(Ms)
