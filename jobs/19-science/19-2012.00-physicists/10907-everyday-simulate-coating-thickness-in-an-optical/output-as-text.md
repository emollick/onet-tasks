# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BX4\_mask\_hanger\_answer.pdf

[Open the file](output/BX4_mask_hanger_answer.pdf) · PDF, 785 KB

```
--- page 1 of 3 ---
BX-4 uniformity, job 26-118    1 of 3
BX-4 uniformity: move the mask hangers
Job 26-118. For Regina Pena, ahead of the Tuesday, September 22 opening. cc Linda Myers.
Move both hangers on Tuesday. No new masks are needed. The existing masks bring both materials
inside ±1.0 % with the plate at 850 mm. The two masks go to different slots.
Mask
Move to
Expected
uniformity
Heights that stay
within ±1.0 %
Room from the
new slot
Tooling
factor
M1, G1 Ta2O5
slot 7
(800 mm)
±0.6 %
now ±2.1 %
787 to 810 mm
slots 5 to 8
13 mm down
10 mm up
106.8 %
M2, G2 SiO2
slot 9
(810 mm)
±0.3 %
now ±1.3 %
774 to 840 mm
slots 2 to 15
36 mm down
30 mm up (top slot)
153.4 %
Calculated nonuniformity against mask height, plate at 850 mm. Dots are hanger slots; green is inside the limit.
Nonuniformity is (max − min)/(max + min) over plate radius 90 to 370 mm.
Do not simply raise both masks by 50 mm. That restores the old 30 mm gap (slot 11) and looks like the
obvious fix, but it leaves Ta2O5 out of limit at ±1.4 %. The bare-plate coating is a little flatter at 850 than it
was at 800, so the same mask at the old gap corrects too much.
M1 is the one to watch. Slot 9 is right on the limit for Ta2O5, and slot 4 is over it. M2 is forgiving: anything
from slot 5 to slot 12 stays at about ±0.6 % or better.
How sure. These are predictions; nothing has been coated at the new slots yet. The same calculation
matches all 14 uniformity runs this year to about 0.2 %, which is the repeatability of the slide measurement.
Allowing for slide scatter, the plume fit and 1 mm on the heights, slot 7 should give Ta2O5 between ±0.55 and
±0.7 %, and slot 9 should give SiO2 between ±0.30 and ±0.35 %. This assumes each mask keeps its distance
from the plate axis (page 3). Run one check coating per gun before the job.

--- page 2 of 3 ---
BX-4 uniformity, job 26-118    2 of 3
What changed in July: the plate moved, the guns did not
Points are measured slides. Lines are one calculation with the same gun settings throughout; the
only thing changed between blue and orange is the plate height, 800 to 850 mm. The plume shape
comes from the bare-plate runs (top) alone, with one crystal calibration per gun for the whole year.
Gray is the 90 to 370 mm clear aperture. Run 26-0810 is left off because its crystal failed; its slide profile matches the
August line. 26-0809 sits 0.9 % low overall, about twice the usual crystal repeatability, with the same shape.
Did the gun change?
G1 Ta2O5
G2 SiO2
Plume exponent n, March → August bare plates
2.27 ± 0.03 → 2.33 ± 0.04
1.24 ± 0.03 → 1.21 ± 0.04
Slides against crystal, August vs. March–June, plate
height allowed for
−0.5 % (± 0.35 %)
0.0 % (± 0.1 %)
Plate height that best fits August masked slides
850 ± 1 mm
850 ± 1 mm
Masked nonuniformity, April and June: measured /
calculated
±0.76, ±0.80 / ±0.80 %
±0.56, ±0.49 / ±0.25 %*
Masked nonuniformity, August: measured / calculated
±2.04, ±2.14 / ±2.09 %
±1.32, ±1.18 / ±1.30 %
* Slide scatter of 0.2 % makes a very flat coating read worse than it is: a true ±0.25 % typically reads ±0.3 to ±0.6 %.
Why a higher plate tilts the coating. The masks stayed at 770 while the plate went up, so the gap grew
from 30 to 80 mm and each mask’s shadow spread outward. At 90 mm radius M1 now blocks 28.7 % of the
coating instead of 31.5 %; at 370 mm it blocks 12.1 % instead of 9.3 %. That is thick at the center and thin at
the edge.
Could a gun fault look like this? No. With the plate left at 800 in the calculation, the August masked slides
cannot be matched by changing the guns. The best change of plume shape misses by 1.6 % on G1 and 2.1 %
on G2, and the best sideways move of the gun by 1.0 % and 1.7 %, against 0.2 % slide scatter.

--- page 3 of 3 ---
BX-4 uniformity, job 26-118    3 of 3
What to expect at the new slots
Lines are calculated, points are the August slides. Dashed lines are the ±1.0 % limit; gray is the clear aperture.
Tuesday
1. M1 to slot 7, M2 to slot 9. Confirm with the height gauge: mask plane 800 and 810 mm above melt.
Clearance to the plate will be 50 and 40 mm.
2. Do not let M1 shift toward or away from the plate axis. Hold it to 1 mm. The flat inner edge of each
mask belongs 40 mm from the axis. M1 moved 2 mm inward would put Ta2O5 at ±1.1 %, out of limit. M2
can be 3 mm off either way and still pass.
3. Enter tooling: 106.8 % for G1, 153.4 % for G2, for thickness at 230 mm radius. Good to about 0.6 %.
They hold to 0.1 point for a slot or two either side, so a last-minute slot change does not need new factors.
Factors from before July (about 116 and 167) no longer apply.
4. Before the first layer, check two things in the controller. If it applies tooling to the rate as well, setpoints of
3 and 6 Å/s will run the guns slower than in the test runs; about 3.2 and 9.2 Å/s keep them the same. And if
any recipe thickness was already corrected by hand for 100 % tooling, take that correction out.
Check run on each gun, before Monday the 28th
One masked single layer per gun with the witness bar. From the 90 to 370 mm slides, expect a reading of
about ±0.45 to ±0.8 % for Ta2O5 and ±0.35 to ±0.65 % for SiO2, slide scatter included.
If the slides show
Do this
Over ±1.0 %, thick toward the center
Raise that mask one slot and repeat
Over ±1.0 %, thick toward the edge
Lower that mask one slot and repeat
Thickness at 230 mm differs from the final crystal
reading
New factor = factor in use × slide thickness ÷ crystal reading
What this rests on
Dimensions are from BX4-1100 rev F and the mask outlines from BX4-1141 rev C and BX4-1142 rev B. Plate
and crystal heights are taken as drawn (850 and 760 mm). Tooling uses every run with a good crystal reading,
seven for G1 and six for G2. It assumes the crystal head, its density and its Z-ratio settings are left alone. If
the plate height changes again on Tuesday, these slots need recalculating.
```

## bx4\_thickness.py

[Open the file](output/bx4_thickness.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""
BX-4 film thickness vs. radius on the rotating plate.

HOW TO RUN
----------
Needs Python 3.8+ with numpy, scipy, openpyxl, ezdxf (matplotlib only for --plot).
Put this file next to the two mask DXFs and the run workbook, or point to them
with --data FOLDER.

  python bx4_thickness.py run                       both guns, bare and masked, with the heights stored below
  python bx4_thickness.py run --plate 850 --mask-g1 800 --mask-g2 810 --plot out.png --csv out.csv
  python bx4_thickness.py run --gun G1 --dxf-g1 new_M1.dxf --n-g1 2.3
  python bx4_thickness.py scan --plate 850          every hanger slot: uniformity, tooling, pass/fail, window
  python bx4_thickness.py fit                       refit plume exponent and crystal constant to bare-plate runs
  python bx4_thickness.py validate                  model against every run in the workbook

  Stored heights are the August 2026 setup (plate 850, both masks at 770, slot 1). After the hangers
  move, change mask_z in GUNS below.

  Something moved?   run/scan with the new --plate / --mask-g1 / --mask-g2.
  New mask outline?  --dxf-g1 / --dxf-g2 (closed polyline on layer OUTLINE, chamber coordinates).
                     To validate against runs made with it, add its name to MASK_FILES below.
  New bare runs?     add them to the workbook, run "fit", put the new n and K in GUNS below.

MODEL
-----
Point-by-point sum over the beam sweep (uniform disc at melt level). Each source point emits
cos^n(theta) about the vertical; a plate or crystal surface facing straight down at height h,
distance d, collects  h^(n+1) / d^(n+3).  The mask is a flat, opaque, zero-thickness sheet: its
outline is projected from each source point on to the plate, and the exact arc of each slide's
circle inside that shadow is removed. The result is averaged over plate rotation. No scattering.

Tooling factor (%) = 100 * K * (plate flux at the reference radius) / (flux at the crystal).
K is measured, one per material. It absorbs the crystal's book density and Z-ratio. It should not
depend on plate or mask height; if a later bare run moves it, the crystal or the plume has changed.
"""
import argparse
import csv
import os
import sys
from dataclasses import dataclass, replace

import numpy as np

# ---------------------------------------------------------------- chamber (BX4-1100 rev F), mm
PLATE_Z = 850.0                       # coated surface above melt. Was 800 before July 2026
CRYSTAL = (150.0, 500.0, 760.0)       # fixed to chamber, faces down
SLOTS = {i + 1: 770.0 + 5.0 * i for i in range(15)}   # hanger slot -> mask plane above melt
MIN_CLEARANCE = 10.0                  # mask plane to coated surface

# ---------------------------------------------------------------- job 26-118
CLEAR_APERTURE = (90.0, 370.0)        # plate radius that matters
REF_RADIUS = 230.0                    # where thickness is set
LIMIT = 1.0                           # +/- %, (max-min)/(max+min)

WORKBOOK = "BX4_uniformity_runs_2026.xlsx"
MASK_FILES = {"M1 rev C": "BX4-1141_M1_revC.dxf",     # name in run log -> outline
              "M2 rev B": "BX4-1142_M2_revB.dxf"}


@dataclass(frozen=True)
class Gun:
    name: str
    material: str
    x: float            # gun centre, mm from plate axis (y = 0)
    sweep: float        # beam sweep diameter at the melt, mm
    n: float            # plume exponent          ("fit" prints this)
    K: float            # crystal constant        ("fit" / "validate" print this)
    mask: str           # mask hanging now, key into MASK_FILES
    mask_z: float       # mask plane above melt, mm


# n: all three bare-plate runs per gun (Mar + Aug 2026).  K: every run with a good crystal reading.
GUNS = {
    "G1": Gun("G1", "Ta2O5", +310.0, 30.0, n=2.29, K=0.9736, mask="M1 rev C", mask_z=770.0),
    "G2": Gun("G2", "SiO2", -340.0, 50.0, n=1.23, K=0.9633, mask="M2 rev B", mask_z=770.0),
}


# ================================================================ geometry
def read_mask(path, layer="OUTLINE"):
    """Closed outline from a DXF as an (N, 2) array in mm. Arcs (bulges) are flattened to 0.05 mm."""
    import ezdxf
    from ezdxf import path as ezpath, units
    doc = ezdxf.readfile(path)
    polys = [e for e in doc.modelspace().query("LWPOLYLINE POLYLINE")
             if e.dxf.layer.upper() == layer.upper()]
    if len(polys) != 1:
        raise ValueError(f"{path}: expected one polyline on layer {layer}, found {len(polys)}")
    pts = np.array([(p.x, p.y) for p in ezpath.make_path(polys[0]).flattening(0.05)])
    if not np.allclose(pts[0], pts[-1]):
        raise ValueError(f"{path}: outline is not closed")
    if doc.units:                                     # 0 = unitless, taken as mm
        pts = pts * units.conversion_factor(doc.units, units.MM)
    return pts[:-1]


def source_points(gun, rings=3, spokes=10):
    """Equal-area points over the beam sweep."""
    rad = 0.5 * gun.sweep * np.sqrt((np.arange(rings) + 0.5) / rings)
    ang = 2 * np.pi * (np.arange(spokes) + 0.5) / spokes
    return gun.x + np.outer(rad, np.cos(ang)).ravel(), np.outer(rad, np.sin(ang)).ravel()


def _inside(poly, px, py):
    """Even-odd test: which points (px, py) lie inside poly."""
    x1, y1 = poly[:, 0], poly[:, 1]
    x2, y2 = np.roll(x1, -1), np.roll(y1, -1)
    px, py = np.asarray(px)[:, None], np.asarray(py)[:, None]
    span = (y1 > py) != (y2 > py)
    with np.errstate(divide="ignore", invalid="ignore"):
        hit = px < x1 + (py - y1) * (x2 - x1) / (y2 - y1)
    return (np.count_nonzero(span & hit, axis=1) % 2) == 1


def _blocked(poly, r, phi, F):
    """Part of the rotation integral that falls inside the shadow polygon, for each radius.
    phi: grid 0..2pi, F: cumulative flux along phi (one row per radius)."""
    total = F[:, -1]
    out = np.where(_inside(poly, r, np.zeros_like(r)), total, 0.0)     # state at phi = 0
    sign = 1.0 if np.sum(poly[:, 0] * np.roll(poly[:, 1], -1)
                         - np.roll(poly[:, 0], -1) * poly[:, 1]) > 0 else -1.0
    e = np.roll(poly, -1, axis=0) - poly
    A, B, C = np.sum(e * e, axis=1), np.sum(poly * e, axis=1), np.sum(poly * poly, axis=1)
    disc = B * B - A * (C - r[:, None] ** 2)                  # circle r against every edge
    root = np.sqrt(np.where(disc > 0, disc, np.nan))
    for s in (-1.0, 1.0):
        with np.errstate(invalid="ignore"):
            t = (s * root - B) / A
            i, j = np.nonzero((t >= 0) & (t < 1))
        q = poly[j] + t[i, j][:, None] * e[j]
        u = np.mod(np.arctan2(q[:, 1], q[:, 0]), 2 * np.pi) / (phi[1] - phi[0])
        k = np.minimum(u.astype(int), len(phi) - 2)
        Fx = F[i, k] + (u - k) * (F[i, k + 1] - F[i, k])
        # Counter-clockwise outline: where an edge runs outward across the circle (s = +1), a slide
        # moving to larger phi enters the shadow; where it runs inward (s = -1), the slide leaves it.
        np.add.at(out, i, s * sign * (total[i] - Fx))
    return out


def profile(gun, r, plate_z=PLATE_Z, mask_xy=None, mask_z=None, nphi=360):
    """Rotation-averaged flux at radii r (mm), arbitrary units. mask_xy=None means bare plate."""
    r = np.atleast_1d(np.asarray(r, float))
    if mask_xy is not None:
        mask_z = gun.mask_z if mask_z is None else mask_z
        if not 0 < mask_z < plate_z:
            raise ValueError(f"mask height {mask_z} must lie between the melt and the plate ({plate_z})")
    phi = np.linspace(0, 2 * np.pi, nphi + 1)
    px, py = np.outer(r, np.cos(phi)), np.outer(r, np.sin(phi))
    sx, sy = source_points(gun)
    total = np.zeros(len(r))
    for x, y in zip(sx, sy):
        d2 = (px - x) ** 2 + (py - y) ** 2 + plate_z ** 2
        f = plate_z ** (gun.n + 1) * d2 ** (-(gun.n + 3) / 2)
        F = np.zeros_like(f)
        F[:, 1:] = np.cumsum(0.5 * (f[:, 1:] + f[:, :-1]), axis=1) * (phi[1] - phi[0])
        total += F[:, -1]
        if mask_xy is not None:
            s = np.array([x, y])
            total -= _blocked(s + (mask_xy - s) * plate_z / mask_z, r, phi, F)
    return total / (2 * np.pi * len(sx))


def crystal_flux(gun):
    """Flux at the crystal, same units as profile(). Masks at 770 and up hang above the crystal."""
    cx, cy, cz = CRYSTAL
    sx, sy = source_points(gun)
    d2 = (cx - sx) ** 2 + (cy - sy) ** 2 + cz ** 2
    return float(np.mean(cz ** (gun.n + 1) * d2 ** (-(gun.n + 3) / 2)))


# ================================================================ results
APERTURE_R = np.arange(CLEAR_APERTURE[0], CLEAR_APERTURE[1] + 0.1, 2.0)


def nonuniformity(t):
    """+/- % : (max-min)/(max+min)."""
    t = np.asarray(t, float)
    return 100 * (np.nanmax(t) - np.nanmin(t)) / (np.nanmax(t) + np.nanmin(t))


def uniformity_at(gun, plate_z, mask_xy, mask_z):
    return nonuniformity(profile(gun, APERTURE_R, plate_z, mask_xy, mask_z))


def tooling(gun, plate_z=PLATE_Z, mask_xy=None, mask_z=None, r=REF_RADIUS):
    """Tooling factor in %: actual thickness at r / crystal reading x 100."""
    return 100 * gun.K * profile(gun, [r], plate_z, mask_xy, mask_z)[0] / crystal_flux(gun)


def window(gun, plate_z, mask_xy, limit=LIMIT, lo=None, hi=None):
    """Mask heights (low, best, high) that keep the clear aperture inside the limit."""
    lo = min(SLOTS.values()) if lo is None else lo
    hi = min(max(SLOTS.values()), plate_z - MIN_CLEARANCE) if hi is None else hi
    z = np.arange(lo, hi + 0.1, 1.0)
    u = np.array([uniformity_at(gun, plate_z, mask_xy, k) for k in z])
    i = int(np.argmin(u))
    if u[i] > limit:
        return None, z[i], None
    a = b = i
    while a > 0 and u[a - 1] <= limit:
        a -= 1
    while b < len(z) - 1 and u[b + 1] <= limit:
        b += 1
    low = z[a] if a == 0 else z[a] - (limit - u[a]) / (u[a - 1] - u[a])
    high = z[b] if b == len(z) - 1 else z[b] + (limit - u[b]) / (u[b + 1] - u[b])
    return low, z[i], high


# ================================================================ measured runs
def load_runs(path):
    """Run log + slide thicknesses. Returns a list of dicts. Non-numeric slides (NM) become NaN."""
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True)
    rows = list(wb["Thickness"].iter_rows(values_only=True))
    head = next(i for i, r in enumerate(rows) if str(r[0]).startswith("Radius (mm)"))
    body = [r for r in rows[head + 1:] if isinstance(r[0], (int, float))]
    radius = np.array([r[0] for r in body], float)
    num = lambda v: float(v) if isinstance(v, (int, float)) else np.nan
    slides = {rows[head][j]: np.array([num(r[j]) for r in body])
              for j in range(1, len(rows[head])) if rows[head][j]}
    runs = []
    for r in wb["Run log"].iter_rows(values_only=True):
        if r[0] in slides:
            runs.append(dict(run=r[0], date=r[1], gun=r[2], material=r[3],
                             mask=None if r[4] == "parked" else r[4], plate_z=float(r[5]),
                             mask_z=num(r[6]), crystal=num(r[7]), remarks=r[11],
                             r=radius, t=slides[r[0]]))
    return runs


def fit_n(gun, runs, sigma=0.002):
    """Least-squares plume exponent from bare runs; each run has its own free scale.
    sigma is the slide-to-slide repeatability. Returns n and its 1-sigma error."""
    from scipy.optimize import least_squares

    def resid(p):
        out = []
        for k in runs:
            q = k["t"] / profile(replace(gun, n=p[0]), k["r"], k["plate_z"])
            ok = np.isfinite(q)
            out.append((q[ok] / q[ok].mean() - 1) / sigma)
        return np.concatenate(out)
    s = least_squares(resid, [gun.n])
    return float(s.x[0]), float(1 / np.sqrt(np.sum(s.jac ** 2)))


def compare(gun, run, mask_xy):
    """Model scaled to one run. Returns model (nm), residual (%), K for that run (NaN if no crystal)."""
    m = profile(gun, run["r"], run["plate_z"], mask_xy if run["mask"] else None,
                run["mask_z"] if run["mask"] else None)
    scale = np.nanmean(run["t"] / m)
    return m * scale, 100 * (run["t"] / (m * scale) - 1), scale * crystal_flux(gun) / run["crystal"]


# ================================================================ command line
def find_file(name, folder):
    here = os.path.dirname(os.path.abspath(__file__))
    for d in ([folder] if folder else [".", here, "inputs", os.path.join(here, "..", "inputs")]):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    sys.exit(f"Cannot find {name}. Put it next to this script or use --data FOLDER.")


def setup(a):
    """Apply command-line inputs. Returns {gun name: (Gun, mask outline)}."""
    out = {}
    for name in ([a.gun] if a.gun else GUNS):
        g = GUNS[name]
        n, mz, dxf = (getattr(a, f"{k}_{name.lower()}") for k in ("n", "mask", "dxf"))
        g = replace(g, n=g.n if n is None else n, mask_z=g.mask_z if mz is None else mz)
        if n is not None:
            print(f"note: {name} tooling factors use K fitted with n = {GUNS[name].n}; run 'fit' for a matching K")
        out[name] = (g, read_mask(dxf or find_file(MASK_FILES[g.mask], a.data)))
        if a.cmd == "run" and a.plate - g.mask_z < MIN_CLEARANCE:
            print(f"WARNING: {name} mask is {a.plate - g.mask_z:g} mm from the plate; minimum is {MIN_CLEARANCE:g}")
        if g.mask_z < CRYSTAL[2]:
            print(f"WARNING: {name} mask is below the crystal; shadowing of the crystal is not modelled")
    return out


def cmd_run(a):
    r = np.arange(a.rmin, a.rmax + 1e-6, a.step)
    cols, res = {"radius_mm": r}, {}
    for name, (g, m) in setup(a).items():
        bare, masked = profile(g, r, a.plate), profile(g, r, a.plate, m)
        # thickness per 100 nm on the crystal
        k = 100 * g.K / crystal_flux(g)
        cols[f"{name}_{g.material}_bare"], cols[f"{name}_{g.material}_masked"] = bare * k, masked * k
        res[name] = (g, bare * k, masked * k)
        print(f"{name} {g.material}: plate {a.plate:g}, mask {g.mask_z:g}, n {g.n:g}   "
              f"nonuniformity over {CLEAR_APERTURE[0]:g}-{CLEAR_APERTURE[1]:g} mm: "
              f"bare +/-{nonuniformity(profile(g, APERTURE_R, a.plate)):.2f} %, "
              f"masked +/-{uniformity_at(g, a.plate, m, g.mask_z):.2f} %   "
              f"tooling at {REF_RADIUS:g} mm: bare {tooling(g, a.plate):.1f} %, "
              f"masked {tooling(g, a.plate, m, g.mask_z):.1f} %")
    print("\nThickness in nm for a 100 nm crystal reading (tooling at 100 %)")
    print("  ".join(f"{c:>16}" for c in cols))
    for row in zip(*cols.values()):
        print("  ".join(f"{v:16.2f}" for v in row))
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows([[f"{v:.4f}" for v in row] for row in zip(*cols.values())])
    if a.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, len(res), figsize=(5.5 * len(res), 4), squeeze=False)
        for x, (name, (g, bare, masked)) in zip(ax[0], res.items()):
            x.plot(r, bare, "--", label="mask parked")
            x.plot(r, masked, label=f"mask at {g.mask_z:g} mm")
            x.axvspan(*CLEAR_APERTURE, color="0.93", zorder=0)
            x.set(title=f"{name} {g.material}, plate at {a.plate:g} mm", xlabel="Plate radius (mm)",
                  ylabel="Thickness per 100 nm on crystal (nm)")
            x.legend()
        fig.tight_layout()
        fig.savefig(a.plot, dpi=150)


def cmd_scan(a):
    for name, (g, m) in setup(a).items():
        print(f"\n{name} {g.material}, plate {a.plate:g}, n {g.n:g}\n  slot   mask z   nonuniformity   tooling")
        for s, z in SLOTS.items():
            if a.plate - z < MIN_CLEARANCE:
                print(f"  {s:4d}   {z:6.0f}   under {MIN_CLEARANCE:g} mm clearance")
                continue
            u = uniformity_at(g, a.plate, m, z)
            print(f"  {s:4d}   {z:6.0f}     +/-{u:5.2f} %    {tooling(g, a.plate, m, z):6.1f} %"
                  f"{'' if u <= LIMIT else '   over limit'}")
        low, best, high = window(g, a.plate, m)
        print(f"  best {best:.0f} mm; " + ("no height meets the limit" if low is None else
              f"within +/-{LIMIT:g} % from {low:.1f} to {high:.1f} mm (travel and clearance limits included)"))


def cmd_fit(a):
    runs = load_runs(a.workbook or find_file(WORKBOOK, a.data))
    for name, (g, _) in setup(a).items():
        mine = [k for k in runs if k["gun"] == name]
        bare = [k for k in mine if not k["mask"]]
        print(f"\n{name} {g.material}")
        for k in bare:
            print("  {}  plate {:.0f}   n = {:.2f} +/- {:.2f}".format(k["run"], k["plate_z"], *fit_n(g, [k])))
        n, e = fit_n(g, bare)
        g = replace(g, n=n)
        K = [compare(g, k, read_mask(find_file(MASK_FILES[k["mask"]], a.data)) if k["mask"] else None)[2]
             for k in mine]
        print(f"  all bare runs           n = {n:.3f} +/- {e:.3f}")
        print(f"  all good crystal runs   K = {np.nanmean(K):.4f} (run to run {100*np.nanstd(K, ddof=1)/np.nanmean(K):.2f} %)")


def cmd_validate(a):
    runs = load_runs(a.workbook or find_file(WORKBOOK, a.data))
    print("run       mask      plate  mask z  measured +/-%  model +/-%  rms resid %     K")
    for name, (g, _) in setup(a).items():
        for k in (k for k in runs if k["gun"] == name):
            m = read_mask(find_file(MASK_FILES[k["mask"]], a.data)) if k["mask"] else None
            fitm, res, K = compare(g, k, m)
            ap = (k["r"] >= CLEAR_APERTURE[0]) & (k["r"] <= CLEAR_APERTURE[1])
            print(f"{k['run']}   {k['mask'] or 'parked':8}  {k['plate_z']:4.0f}   {k['mask_z']:5.0f}   "
                  f"{nonuniformity(k['t'][ap]):10.2f}  {nonuniformity(fitm[ap]):10.2f}  {np.sqrt(np.nanmean(res**2)):10.2f}"
                  f"    {K:.4f}")


def main():
    p = argparse.ArgumentParser(description="BX-4 film thickness vs. radius. See the top of this file.")
    p.add_argument("cmd", choices=["run", "scan", "fit", "validate"])
    p.add_argument("--plate", type=float, default=PLATE_Z, help="coated surface above melt, mm (%(default)s)")
    p.add_argument("--gun", choices=list(GUNS), help="one gun only (default both)")
    for g in GUNS.values():
        k = g.name.lower()
        p.add_argument(f"--mask-{k}", type=float, help=f"{g.name} mask plane above melt, mm ({g.mask_z:g})")
        p.add_argument(f"--dxf-{k}", help=f"{g.name} mask outline ({MASK_FILES[g.mask]})")
        p.add_argument(f"--n-{k}", type=float, help=f"{g.name} plume exponent ({g.n:g})")
    p.add_argument("--data", help="folder holding the DXFs and workbook")
    p.add_argument("--workbook", help="run workbook, for fit and validate")
    p.add_argument("--rmin", type=float, default=50)
    p.add_argument("--rmax", type=float, default=410)
    p.add_argument("--step", type=float, default=20)
    p.add_argument("--csv", help="run: write the table here")
    p.add_argument("--plot", help="run: write a plot here")
    a = p.parse_args()
    try:
        {"run": cmd_run, "scan": cmd_scan, "fit": cmd_fit, "validate": cmd_validate}[a.cmd](a)
    except ValueError as e:
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
```

## Email\_to\_Regina\_DRAFT.eml

[Open the file](output/Email_to_Regina_DRAFT.eml) · email, 1.0 MB

```
To: Regina Pena <rpena@castleisland-optics.com>
Cc: Linda Myers <lmyers@castleisland-optics.com>
Subject: BX-4 uniformity / job 26-118: move the hangers, no new masks

Regina,

Move the hangers on Tuesday. You don't need new masks, and you keep the September 28 slot.

  M1 (G1, Ta2O5): slot 7, 800 mm.  Expect about +/-0.6 %.  Tooling 106.8 %.
  M2 (G2, SiO2):  slot 9, 810 mm.  Expect about +/-0.3 %.  Tooling 153.4 %.

Please don't raise both masks by 50 mm to restore the old gap. That leaves Ta2O5 out of limit at +/-1.4 %.

Steven should keep M1 within 1 mm of its present distance from the plate axis when he re-hangs it. Millimeter for millimeter, that matters more than the height.

The guns have not changed. Page 2 of the attached is the one to show people: one calculation with the same gun settings matches the runs before and after July, with only the plate height changed.

These are calculated values, so please run one check coating per gun with the witness bar before the job starts. Page 3 says what to expect and what to do if it reads differently. It also has two controller settings to check before the first layer.

[Attachments: BX4_mask_hanger_answer.pdf]
```
