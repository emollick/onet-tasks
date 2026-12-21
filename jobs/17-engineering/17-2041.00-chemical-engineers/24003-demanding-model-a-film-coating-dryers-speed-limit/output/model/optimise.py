"""
Finds the fastest recipe that keeps every limit, for a given coat weight and base.

Variables: line speed, air temperature and exhaust of each zone.
The limits are checked at the wet corner of the specification (highest coat weight,
lowest solids) by default, because that corner is inside the customer's ranges.
"""
from dataclasses import dataclass, field
from typing import List
import numpy as np
from scipy.optimize import linprog
import dryer_model as dm


@dataclass
class Limits:
    residual_mg: float = 225.0       # design value; 250 is the release limit in any lane
    blister: float = 0.90            # design value; bubbles expected above 1.0
    web_C: float = 99.0              # design value; 100 is the process limit
    exh_total_scfm: float = 6500.0   # EE-26-019 mode A
    air_min_C: List[float] = field(default_factory=lambda: [30.0] * 5)
    air_max_C: List[float] = field(default_factory=lambda: [59.0, 130.0, 130.0, 130.0, 130.0])
    exh_min: List[float] = field(default_factory=lambda: list(dm.DAMPER_MIN))
    exh_max: List[float] = field(default_factory=lambda: list(dm.DAMPER_MAX))
    lfl_pct: List[float] = field(default_factory=lambda: [39.5, 39.5, 39.5, 25.0, 25.0])


GRID = dict(nodes=16, steps=20)          # coarse grid, within 0.5% of the fine one


def margins(o, lim, weights=True):
    """Constraint margins of one result, scaled; all must be >= 0."""
    return np.concatenate([
        [np.log(lim.residual_mg / max(o["residual_mg"], 1e-3))],
        4 * (lim.blister - np.array(o["blister_by_zone"])),
        (lim.web_C - np.array(o["web_max_by_zone"])) / 10,
        (np.array(lim.lfl_pct) - np.array(o["lfl_pct"])) / 10,
        [(lim.exh_total_scfm - o["exh_scfm_total"]) / 1000]])


def optimise(template, lim=None, cal=None, min_exhaust_at=None, maxiter=80, verbose=False):
    """
    template        a Case giving coat weight, solids, base and zones; its own speed, air
                    temperatures and exhaust flows are the start point.
    min_exhaust_at  None: maximise speed.  A speed in m/min: hold that speed and find the
                    recipe that needs the least total exhaust (scfm).
    Method: successive linear programming with a trust region.
    Returns (Case, result), or (None, None) if no recipe was found that keeps the limits.
    """
    lim = lim or Limits()
    n = len(template.zone_ft)
    ext = lambda a: list(a) + [a[-1]] * (n - len(a))          # extra zones copy the last one
    lim = Limits(lim.residual_mg, lim.blister, lim.web_C, lim.exh_total_scfm, *map(ext, (
        lim.air_min_C, lim.air_max_C, lim.exh_min, lim.exh_max, lim.lfl_pct)))
    vlo, vhi = (8.0, 75.0) if min_exhaust_at is None else (min_exhaust_at,) * 2
    lo = np.concatenate([[vlo], lim.air_min_C, lim.exh_min])
    hi = np.concatenate([[vhi], lim.air_max_C, lim.exh_max])
    sc = np.concatenate([[4.0], [10.0] * n, [400.0] * n])      # full trust region
    step = np.concatenate([[0.02], [0.05] * n, [1.0] * n])
    PEN = 100.0

    def case(x):
        return template.but(speed=float(x[0]), air_C=list(map(float, x[1:1 + n])),
                            exh_acfm=list(map(float, x[1 + n:])))

    def evaluate(x, grad=True):
        xs = [x] + ([x + step * (np.arange(len(x)) == i) for i in range(len(x))] if grad else [])
        outs = dm.simulate_many([case(a) for a in xs], cal, **GRID)
        M = np.array([margins(o, lim) for o in outs])
        return (M[0], ((M[1:] - M[0]) / step[:, None]).T) if grad else M[0]

    if min_exhaust_at is None:
        gain = lambda x, m: x[0]
        dgain = lambda J: np.eye(len(lo))[0]
    else:                                                     # last margin is -exhaust/1000
        gain = lambda x, m: 10 * m[-1]
        dgain = lambda J: 10 * J[-1]
    merit = lambda x, m: gain(x, m) - PEN * np.maximum(-m, 0).sum()

    x = np.clip(np.concatenate([[template.speed], template.air_C, template.exh_acfm]), lo, hi)
    m, J = evaluate(x)
    tr, f = 1.0, merit(x, m)
    for it in range(maxiter):
        # LP in the step d and one slack per margin
        k = len(m)
        c = np.concatenate([-dgain(J), np.full(k, PEN)])
        A = np.hstack([-J, -np.eye(k)])
        bnd = list(zip(np.maximum(lo - x, -tr * sc), np.minimum(hi - x, tr * sc))) + [(0, None)] * k
        r = linprog(c, A_ub=A, b_ub=m, bounds=bnd, method="highs")
        xn = np.clip(x + r.x[:len(x)], lo, hi)
        fn = merit(xn, evaluate(xn, False))
        if fn > f + 1e-5:
            big = fn - f
            x = xn
            m, J = evaluate(x)
            f = merit(x, m)
            tr = min(1.0, tr * 1.6)
            if big < 2e-4 and tr < 0.1:
                break
        else:
            tr *= 0.5
            if tr < 1e-3:
                break
        if verbose:
            print(it, round(tr, 4), np.round(x, 1), round(f, 3), flush=True)
    if m.min() < -3e-3:
        return None, None
    best = case(x)
    return best, dm.simulate(best, cal)


def fastest(dry_gsm, solids, base_um=178.0, zone6_ft=0.0, lim=None, cal=None, log=print):
    """
    Fastest recipe for a coating, searched from several start points (the search is local,
    so a single start can stop short). Returns (Case, result) or (None, None).
    """
    lim = lim or Limits()
    E = lim.exh_total_scfm
    zf, hm = list(dm.ZONE_FT), list(dm.H_MFR)
    if zone6_ft > 0:
        zf.append(zone6_ft); hm.append(dm.H_MFR[-1])
    n = len(zf)
    # speed guess: the solvent that the exhaust can carry at about 30% LFL on average
    load = dry_gsm * 1e-3 * (1 - solids) / solids * 1.524 / 60 / dm.M1                  # mol/s per m/min
    v0 = 0.30 * dm.LFL * dm.P_STD * E * dm.CFM / (dm.R * dm.T_STD) / load
    hot, cool = (.36, .25, .16, .115, .115), (.40, .24, .14, .11, .11)
    shapes = [([58, 78, 82, 98, 98], hot, 0.80),        # hot front: best for heavy coats
              ([45, 60, 70, 90, 98], hot, 0.90),
              ([58, 40, 52, 92, 98], cool, 0.95),       # cool middle: best when exhaust is short
              ([32, 42, 56, 96, 98], cool, 0.95)]
    best = (None, None)
    for air, share, f in shapes:
        air, share = list(air), np.array(share)
        if n == 6:
            air = air[:3] + [0.6 * air[2] + 0.4 * air[3]] + air[3:]
            share = np.append(share, .115) / 1.115
        q = np.clip([dm.scfm_to_acfm(E * k, t) for k, t in zip(share, air)],
                    (list(lim.exh_min) + [950.0])[:n], (list(lim.exh_max) + [1800.0])[:n])
        t = dm.Case(dry_gsm, solids, float(np.clip(f * v0, 10, 70)), air, list(map(float, q)),
                    base_um=base_um, zone_ft=zf, h_mfr=hm, name="fastest recipe")
        c, o = optimise(t, lim, cal)
        if log:
            log(f"  start at {np.round(air)} C, {t.speed:.0f} m/min -> "
                + (f"{c.speed:.1f} m/min" if c else "no recipe found"))
        if c and (best[0] is None or c.speed > best[0].speed):
            best = (c, o)
    # polish: restart from slightly displaced copies of the best recipe until nothing is gained
    for _ in range(3):
        if best[0] is None:
            break
        b, v0 = best[0], best[0].speed
        for dT, dv in ((0, 0), (-3, -2), (3, 2), ("smooth", -1)):
            air = ([float(np.mean(b.air_C[max(i - 1, 0):i + 2])) for i in range(n)] if dT == "smooth"
                   else [x + dT for x in b.air_C])
            c, o = optimise(b.but(speed=b.speed + dv, air_C=air), lim, cal)
            if c and c.speed > best[0].speed:
                best = (c, o)
        if log:
            log(f"  polished -> {best[0].speed:.1f} m/min")
        if best[0].speed < v0 + 0.05:
            break
    return best


if __name__ == "__main__":
    import argparse
    import run_case
    p = argparse.ArgumentParser(description="Fastest recipe that keeps every design limit")
    p.add_argument("--coat", type=float, default=26.2, help="dry coat, g/m2 (use the top of the range)")
    p.add_argument("--solids", type=float, default=0.31, help="weight fraction (use the bottom of the range)")
    p.add_argument("--base", type=float, default=178.0, help="base thickness, um")
    p.add_argument("--exhaust", type=float, default=6500.0, help="total exhaust allocation, scfm")
    p.add_argument("--zone6", type=float, default=0.0, help="length of an added sixth zone, ft")
    a = p.parse_args()
    c, o = fastest(a.coat, a.solids, a.base, a.zone6, Limits(exh_total_scfm=a.exhaust),
                   log=lambda m: print(m, flush=True))
    if c is None:
        print("no recipe found")
    else:
        print(f"\nspeed {c.speed:.1f} m/min\nair C      ", np.round(c.air_C, 1), "\nexhaust acfm", np.round(c.exh_acfm))
        for k, v in run_case.row(o, dict(run_case.LIMITS, exh_total_scfm=a.exhaust + 1)).items():
            print(f"  {k:24s} {v:.2f}" if isinstance(v, float) else f"  {k:24s} {v}")
