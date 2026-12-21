#!/usr/bin/env python3
"""
PGS-2287 trunk fiber: mode solver behind PGS-2287_calculation_workbook.xlsx

Usage:   python3 PGS-2287_modes.py <folder with the job records> <folder for results>
Needs:   numpy, scipy, pandas, openpyxl

Method (DP-014 Rev C, with the two changes noted as A and B below)
  - Scalar LP wave equation in a circular step-layered profile. The field in each layer is an
    exact pair of Bessel functions; psi and dpsi/dr are matched at each boundary.
  - Index n_i = n_s (1 + delta_i/100), n_s from Malitson's Sellmeier fit for fused silica.
  - A. The core delta of a pure-silica-core fiber is the value in the DRAWN fiber,
       slope x tension, not the rod certificate. Slope is fitted here from the RNF scans.
  - B. The outer medium is the overclad tube, entered as its own layer, not the rod cladding.
  - Where the overclad index is above the mode index (trials T-07, T-08) there is no guided mode.
    The complex propagation constant is found with an outgoing Hankel wave in the overclad and
    the imaginary part gives the leakage loss.

Each results file (.csv) is pasted unchanged into the workbook sheet of the same name.
Lengths in micrometers unless stated. Delta in percent of undoped silica.
"""
import itertools
import os
import sys

import numpy as np
import openpyxl
import pandas as pd
from scipy.optimize import brentq
from scipy.special import hankel1, iv, jv, kv, yv

# ---------------------------------------------------------------- design point (the release)
ROD, TUBE = "PR-2211", "FT-28"
ROD_OD = 25.3          # stretched rod OD, mm (clearance 0.7 mm in the 26 mm tube)
TENSION = 60           # draw tension, g
CLEAR = 0.7            # rod-to-tube clearance used for every combination in the screen, mm
FIBER_OD = 125.0
TOL_T, TOL_D, TOL_DELTA = 8.0, 0.01, 0.005   # tower capability: g, fraction, % delta
CUT_RATIO = 0.935      # DP-014 section 3


# ---------------------------------------------------------------- optics
def n_silica(lam):
    b = (0.6961663, 0.4079426, 0.8974794)
    c = (0.0684043, 0.1162414, 9.896161)
    return np.sqrt(1 + sum(bi * lam**2 / (lam**2 - ci**2) for bi, ci in zip(b, c)))


def pair(m, q2, r):
    """Two independent radial solutions and their derivatives at r."""
    if q2 > 0:
        q = np.sqrt(q2); x = q * r
        return (jv(m, x), q * (jv(m - 1, x) - m / x * jv(m, x)),
                yv(m, x), q * (yv(m - 1, x) - m / x * yv(m, x)))
    q = np.sqrt(-q2); x = q * r
    return (iv(m, x), q * (iv(m + 1, x) + m / x * iv(m, x)),
            kv(m, x), q * (-kv(m - 1, x) - m / x * kv(m, x)))


def coefficients(de, lam, a, deltas, m=0):
    """Layer coefficients for a trial effective delta de. a = boundary radii, inner to outer."""
    k = 2 * np.pi / lam; ns = n_silica(lam)
    q2 = [k * k * ns * ns * ((1 + d / 100)**2 - (1 + de / 100)**2) for d in deltas]
    c = [(1.0, 0.0)]
    for i, r in enumerate(a):
        u, up, v, vp = pair(m, q2[i], r)
        p = c[-1][0] * u + c[-1][1] * v
        dp = c[-1][0] * up + c[-1][1] * vp
        u, up, v, vp = pair(m, q2[i + 1], r)
        w = u * vp - up * v
        c.append(((p * vp - dp * v) / w, (u * dp - up * p) / w))
    return c, q2


def solve(lam, a, deltas, m=0, n=400):
    """Effective delta of the first guided mode of order m, or None."""
    f = lambda de: coefficients(de, lam, a, deltas, m)[0][-1][0]   # growing part outside = 0
    xs = np.linspace(max(deltas) - 1e-7, deltas[-1] + 1e-7, n)
    y0 = f(xs[0])
    for i in range(1, n):
        y = f(xs[i])
        if y * y0 < 0:
            return brentq(f, xs[i], xs[i - 1], xtol=1e-13)
        y0 = y
    return None


def lp11_cutoff(a, deltas, lo=0.5, hi=3.5):
    """Theoretical LP11 cutoff: longest wavelength at which LP11 reaches the OUTER index, um."""
    g = lambda lam: coefficients(deltas[-1] + 1e-7, lam, a, deltas, 1)[0][-1][0]
    ls = np.linspace(hi, lo, 301); y0 = g(ls[0])
    for i in range(1, len(ls)):
        y = g(ls[i])
        if y * y0 < 0:
            return brentq(g, ls[i], ls[i - 1])
        y0 = y
    return None


def mode(lam, a, deltas, rmax=62.5, n=12501):
    """LP01 properties. Returns None if LP01 is not guided."""
    de = solve(lam, a, deltas)
    if de is None:
        return None
    c, q2 = coefficients(de, lam, a, deltas)
    r = np.linspace(1e-6, rmax, n); psi = np.zeros(n); dpsi = np.zeros(n)
    idx = np.searchsorted(a, r)
    for i in range(len(deltas)):
        s = idx == i
        u, up, v, vp = pair(0, q2[i], r[s])
        c1, c2 = c[i]
        if i == len(deltas) - 1:
            c1 = 0.0
        psi[s] = c1 * u + (c2 * v if c2 else 0)
        dpsi[s] = c1 * up + (c2 * vp if c2 else 0)
    integ = lambda y: np.trapezoid(y, r)
    i2, i4, idp = integ(psi**2 * r), integ(psi**4 * r), integ(dpsi**2 * r)
    gam = [integ(np.where(idx == i, psi**2 * r, 0)) / i2 for i in range(len(deltas))]
    k = 2 * np.pi / lam
    return dict(eff_delta=de, MFD=2 * np.sqrt(2 * i2 / idp), Aeff=2 * np.pi * i2**2 / i4,
                G_core=gam[0], G_clad=gam[1], G_over=gam[2] if len(gam) > 2 else 0.0,
                A2=c[-1][1]**2 / (2 * np.pi * i2), gamma=np.sqrt(-q2[-1]),
                beta=k * n_silica(lam) * (1 + de / 100),
                edge=float(np.interp(a[-1], r, psi)**2 / psi[0]**2))


def leakage(lam, a, deltas):
    """Loss of LP01 into an overclad whose index is above the mode, dB/km."""
    k = 2 * np.pi / lam; ns = n_silica(lam)
    b0 = k * ns * (1 + solve(lam, a[:-1], deltas[:-1]) / 100) + 0j

    def residual(b):
        q2 = [k * k * ns * ns * (1 + d / 100)**2 - b * b for d in deltas]
        q = np.sqrt(q2[0]); p, dp = jv(0, q * a[0]), -q * jv(1, q * a[0])
        w = np.sqrt(-q2[1])
        s = lambda r: (iv(0, w * r), w * iv(1, w * r), kv(0, w * r), -w * kv(1, w * r))
        u, up, v, vp = s(a[0]); wr = u * vp - up * v
        c1, c2 = (p * vp - dp * v) / wr, (u * dp - up * p) / wr
        u, up, v, vp = s(a[1]); p, dp = c1 * u + c2 * v, c1 * up + c2 * vp
        q = np.sqrt(q2[2]); h0, h1 = hankel1(0, q * a[1]), hankel1(1, q * a[1])
        return p * (-q * h1) / h0 - dp

    b1 = b0 * (1 + 1e-9); f0, f1 = residual(b0), residual(b1)
    for _ in range(60):
        if f1 == f0:
            break
        b2 = b1 - f1 * (b1 - b0) / (f1 - f0)
        b0, f0, b1 = b1, f1, b2; f1 = residual(b1)
        if abs(b1 - b0) < 1e-17 * abs(b1):
            break
    return 2 * abs(b1.imag) * 4.342945 * 1e9


def collapse(rod_od, core0, od0, tube_id, tube_od):
    """Preform OD (mm), core and rod-cladding diameter in a 125 um fiber. Glass area conserved."""
    pre = np.sqrt(rod_od**2 + tube_od**2 - tube_id**2)
    return pre, FIBER_OD * core0 * rod_od / od0 / pre, FIBER_OD * rod_od / pre


# ---------------------------------------------------------------- records
def read_records(folder):
    f = lambda s: os.path.join(folder, s)
    rods, tubes = {}, {}
    wb = openpyxl.load_workbook(f("glass_stock_2026-11-06.xlsx"), data_only=True)
    for r in wb["Core rods"].iter_rows(min_row=5, values_only=True):
        if r[0]: rods[r[0]] = dict(core=r[2], clad=r[3], core_d=r[4], od=r[5], qty=r[7])
    for r in wb["Overclad tubes"].iter_rows(min_row=5, values_only=True):
        if r[0]: tubes[r[0]] = dict(delta=r[2], id=r[3], od=r[4], qty=r[6])
    trials = {}
    wb = openpyxl.load_workbook(f("tower2_trials_2026.xlsx"), data_only=True)
    for r in wb["Trial log"].iter_rows(min_row=5, values_only=True):
        if r[0]: trials[r[0]] = dict(rod=r[2], tube=r[4], T=r[5], core=r[9], clad=r[10])
    rnf = pd.read_csv(f("trial_RNF_profiles.csv"), comment="#")
    spec = pd.read_csv(f("trial_spectral_loss.csv"), comment="#")
    return rods, tubes, trials, rnf, spec


def main(src, dst):
    os.makedirs(dst, exist_ok=True)
    out = lambda rows, name: pd.DataFrame(rows).to_csv(os.path.join(dst, name + ".csv"), index=False)
    rods, tubes, trials, rnf, spec = read_records(src)

    # 1. Core delta per gram of draw tension, pure-silica cores, line through zero
    psc = [t for t in trials if rods[trials[t]["rod"]]["core"] == 0]
    T = np.array([trials[t]["T"] for t in psc], float)
    d = np.array([rnf.loc[rnf.radius_um <= 4.0, t].mean() for t in psc])
    slope = float((T * d).sum() / (T * T).sum())
    print(f"core delta slope = {slope:.6f} % per g")
    core_delta = lambda rod, ten: rods[rod]["core"] or slope * ten

    def trial_profile(t):
        q = trials[t]; rod = rods[q["rod"]]; do = tubes[q["tube"]]["delta"]
        core = slope * q["T"] if rod["core"] == 0 else rod["core"]
        if q["clad"] is None:                       # germania core, silica all the way out
            return [q["core"] / 2], [core, 0.0]
        return [q["core"] / 2, q["clad"] / 2], [core, rod["clad"], do]

    # 2. Trials: modes, cutoff and bend terms, for comparison with what was measured
    rows = []
    for t in trials:
        a, D = trial_profile(t)
        if D[-1] > D[-2] + 0.2: continue              # T-07, T-08: leaky, handled in 4
        co = lp11_cutoff(a, D)
        for lam in (1.55, 1.625):
            rows.append(dict(trial=t, wavelength_um=lam, core_delta=D[0], LP11_cutoff_nm=co * 1e3,
                             **mode(lam, a, D)))
    out(rows, "Trial_modes")

    # 3. Rayleigh weight X = sum of Gamma_i (1 + 0.44 dGe + 0.41 |dF|) at every measured wavelength
    lam_all = spec.wavelength_nm.values / 1e3
    tab = {"wavelength_nm": spec.wavelength_nm.values}
    for t in trials:
        a, D = trial_profile(t)
        if D[-1] > D[-2] + 0.2: a, D = a[:1], D[:2]
        w = [1 + 0.44 * x if x > 0.1 else 1 - 0.41 * x for x in D]; w[0] = w[0] if D[0] > 0.1 else 1.0
        # draw-induced strain is not fluorine, so a pure-silica core keeps weight 1
        col = []
        for l in lam_all:
            m = mode(l, a, D, n=4001)
            col.append(sum(g * wi for g, wi in zip((m["G_core"], m["G_clad"], m["G_over"]), w)))
        tab[t] = col
    out(tab, "Rayleigh_weight")

    # 4. Leakage of T-07 and T-08 into the undoped overclad
    tab = {"wavelength_nm": spec.wavelength_nm.values}
    for t in ("T-07", "T-08"):
        a, D = trial_profile(t)
        tab[t] = [leakage(l, a, D) for l in lam_all]
    out(tab, "Leakage")

    # 5. Every rod on hand in every tube on hand, 48 to 152 g
    rows = []
    for rod, tube in itertools.product(rods, tubes):
        if not rods[rod]["qty"] or not tubes[tube]["qty"]: continue
        R, U = rods[rod], tubes[tube]
        ro = U["id"] - CLEAR
        pre, dc, dr = collapse(ro, R["core_d"], R["od"], U["id"], U["od"])
        for ten in range(48, 153, 8):
            a = [dc / 2, dr / 2]; D = [core_delta(rod, ten), R["clad"], U["delta"]]
            row = dict(rod=rod, tube=tube, tension_g=ten)
            if abs(D[1] - D[2]) < 1e-9: a, D = a[:1], D[:2]
            if D[-1] > D[0]:                        # overclad above the core: always leaky
                row.update(state="leaky", leak_1550=leakage(1.55, a, D))
            else:
                m1, m2 = mode(1.55, a, D), mode(1.625, a, D)
                if m1 is None or m2 is None:
                    row.update(state="not guided")
                else:
                    co = lp11_cutoff(a, D)
                    row.update(state="guided", leak_1550=0.0, LP11_cutoff_nm=co * 1e3 if co else 3500,
                               **{k + "_1550": v for k, v in m1.items()},
                               **{k + "_1625": v for k, v in m2.items()})
            rows.append(row)
    out(rows, "Screen_modes")

    # 6. The release: wavelengths, tension sweep, limits of manufacture
    R, U = rods[ROD], tubes[TUBE]
    pre, dc, dr = collapse(ROD_OD, R["core_d"], R["od"], U["id"], U["od"])
    print(f"preform {pre:.3f} mm, core {dc:.3f} um, rod cladding {dr:.3f} um, core delta {slope*TENSION:.4f} %")

    def case(ten, s=(0, 0, 0, 0)):                  # s = core size, core, cladding, overclad signs
        f = 1 + TOL_D * s[0]
        return ([dc / 2 * f, dr / 2 * f],
                [slope * ten + TOL_DELTA * s[1], R["clad"] + TOL_DELTA * s[2], U["delta"] + TOL_DELTA * s[3]])

    a, D = case(TENSION); co = lp11_cutoff(a, D) * 1e3
    out([dict(wavelength_um=l, LP11_cutoff_nm=co, **mode(l, a, D))
         for l in (1.5035, 1.510, 1.5165, 1.550, 1.625)], "Design_modes")

    def both(a, D):
        m1, m2 = mode(1.55, a, D), mode(1.625, a, D)
        return dict(LP11_cutoff_nm=lp11_cutoff(a, D) * 1e3,
                    **{k + "_1550": v for k, v in m1.items()}, **{k + "_1625": v for k, v in m2.items()})

    rows = []
    for ten in range(40, 101, 2):
        for tag, s, dt in (("nominal", (0, 0, 0, 0), 0), ("stow limit", (-1, -1, 1, 1), TOL_T),
                           ("loss limit", (1, -1, 1, 1), -TOL_T)):
            rows.append(dict(set_tension_g=ten, case=tag, tension_g=ten + dt, **both(*case(ten + dt, s))))
    out(rows, "Sweep_modes")

    rows = []
    for s in itertools.product((-1, 1), repeat=5):
        ten = TENSION + TOL_T * s[0]
        rows.append(dict(tension_g=ten, core_size=s[1], core_index=s[2], clad_index=s[3],
                         over_index=s[4], **both(*case(ten, s[1:]))))
    out(rows, "Limit_modes")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
