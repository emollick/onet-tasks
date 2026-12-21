#!/usr/bin/env python3
"""deckground.py - takes the vegetation out of one airborne lidar flight (RS-12 rev 2).

One command, one flight, unattended:

    python deckground.py --flight <delivery.zip> --rtk <shots.csv>
                         --monuments <monuments.xlsx> --stations <stations_2021.csv>
                         --settings settings.toml --out <folder>

How it works (the numbers match the section headings below)
  1. flight    point cloud and five-band image, straight from the delivery zip
  2. survey    ground shots; a session that misses its control checks is adjusted or left out.
               Monuments are read for the flight date and held back as checks
  3. cover     what is growing on each 2 ft pixel, learned from this flight's own shots.
               A pixel that looks like nowhere a shot was taken is not corrected
  4. fit       one least-squares adjustment for flight-line offsets and vegetation depth,
               then the same fit with blocks of shots left out, to show accuracy
  5. grid      local plane through the points at each 5 ft cell, less the fitted depth
  6. RS-12     section 5 tests at survey points, coverage, change since the last flight
  7. outputs   four grids, station rows, check points and a run report

Vegetation depth:
  pavement, gravel           zero
  bare soil, grass           b1 x (lidar spread above bare soil) + b2 x (greenness above bare soil)
  turf, ice plant, wet growth   one depth per separate patch. The lidar looks the same over thin and
                             thick ice plant, so a patch with no shots of its own is not corrected
  anything else              no shots, no correction, no elevation (RS-12 3.5)
"""
import argparse, csv, datetime as dt, os, re, struct, sys, tomllib, zipfile
from types import SimpleNamespace as NS

import numpy as np
from scipy import ndimage
from scipy.optimize import minimize
from scipy.spatial import cKDTree

# cover codes written to the cover layer (diagnostic, not one of the RS-12 layers)
COVERS = {1: "pavement", 2: "gravel", 3: "bare soil", 4: "grass", 5: "turf", 6: "ice plant",
          7: "wet growth", 8: "brush", 9: "open water", 10: "unsurveyed cover"}
CODE = {v: k for k, v in COVERS.items()}
BRUSH, WATER, UNSURVEYED = 8, 9, 10
SOFT = (3, 4, 5, 6, 7)          # covers that can be corrected, given shots
NC = len(COVERS) + 1
Z95 = 1.96

PRJ = ('PROJCS["NAD_1983_2011_StatePlane_California_V_FIPS_0405_Ft_US",GEOGCS["GCS_NAD_1983_2011",'
       'DATUM["D_NAD_1983_2011",SPHEROID["GRS_1980",6378137.0,298.257222101]],PRIMEM["Greenwich",0.0],'
       'UNIT["Degree",0.0174532925199433]],PROJECTION["Lambert_Conformal_Conic"],'
       'PARAMETER["False_Easting",6561666.66666667],PARAMETER["False_Northing",1640416.66666667],'
       'PARAMETER["Central_Meridian",-118.0],PARAMETER["Standard_Parallel_1",34.0333333333333],'
       'PARAMETER["Standard_Parallel_2",35.4666666666667],PARAMETER["Latitude_Of_Origin",33.5],'
       'UNIT["US survey foot",0.304800609601219]],'
       'VERTCS["NAVD_1988_Foot_US",VDATUM["North_American_Vertical_Datum_1988"],'
       'PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",1.0],UNIT["US survey foot",0.304800609601219]]')


# ------------------------------------------------------------------ 1. flight
def read_flight(path, cfg):
    """Delivery zip (or unpacked folder) -> points and image in grid feet."""
    if os.path.isdir(path):
        files = {n: open(os.path.join(path, n), "rb").read() for n in os.listdir(path)}
    else:
        with zipfile.ZipFile(path) as z:
            files = {n: z.read(n) for n in z.namelist()}

    def one(ext):
        hit = [n for n in files if n.lower().endswith(ext)]
        if len(hit) != 1:
            sys.exit(f"STOP: expected one {ext} file in {path}, found {len(hit)}")
        return hit[0], files[hit[0]]

    las_name, b = one(".las")
    if b[:4] != b"LASF":
        sys.exit(f"STOP: {las_name} is not a LAS file")
    doy, year = struct.unpack("<HH", b[90:94])
    off, = struct.unpack("<I", b[96:100])
    fmt, rec, n = struct.unpack("<BHI", b[104:111])
    if fmt & 0x3F > 3:
        sys.exit(f"STOP: LAS point format {fmt} not supported (formats 0 to 3 are)")
    s = struct.unpack("<6d", b[131:179])
    d = np.frombuffer(b, np.dtype({"names": ["x", "y", "z", "i", "f", "line"],
                                   "formats": ["<i4", "<i4", "<i4", "<u2", "u1", "<u2"],
                                   "offsets": [0, 4, 8, 12, 14, 18], "itemsize": rec}), n, off)
    date = dt.date(year, 1, 1) + dt.timedelta(days=doy - 1)
    m = re.search(r"(\d{4})-(\d\d)-(\d\d)", las_name)
    if m and dt.date(*map(int, m.groups())) != date:
        sys.exit(f"STOP: date in file name {las_name} and date in LAS header {date} differ")
    g = cfg["grid"]
    p = NS(x=d["x"] * s[0] + s[3] - g["west_ft"], y=d["y"] * s[1] + s[4] - g["south_ft"],
           z=d["z"] * s[2] + s[5], i=d["i"].astype(float), line=d["line"].astype(int),
           two=((d["f"] >> 3) & 7) > 1)

    _, h = one(".hdr")
    _, raw = one(".dat")
    h = h.decode("latin-1")
    key = lambda k: re.search(rf"^\s*{k}\s*=\s*(\{{[^}}]*\}}|\S+)", h, re.M | re.I).group(1).strip("{}")
    ns, nl, nb = int(key("samples")), int(key("lines")), int(key("bands"))
    if key("interleave").lower() != "bsq" or key("data type") != "12":
        sys.exit("STOP: image must be band sequential, unsigned 16-bit")
    mi = [v.strip() for v in key("map info").split(",")]
    px, west, north = float(mi[5]), float(mi[3]) - g["west_ft"], float(mi[4]) - g["south_ft"]
    wl = [float(v) for v in key("wavelength").split(",")]
    im = np.frombuffer(raw, ">u2" if key("byte order") == "1" else "<u2").reshape(nb, nl, ns)
    im = im / float(key("reflectance scale factor"))
    band = lambda w: im[int(np.argmin(np.abs(np.array(wl) - w)))][::-1]     # row 0 = south
    im = NS(green=band(560), red=band(668), edge=band(717), nir=band(842), px=px, west=west,
            south=north - nl * px, shape=(nl, ns))
    W, H = g["columns"] * g["cell_ft"], g["rows"] * g["cell_ft"]
    if im.west > 0.5 or im.south > 0.5 or im.west + ns * px < W - .5 or north < H - .5:
        sys.exit("STOP: the image does not cover the whole output grid")
    return p, im, date


def at_pixel(im, a, x, y):
    c = np.clip(((np.asarray(x) - im.west) // im.px).astype(int), 0, im.shape[1] - 1)
    r = np.clip(((np.asarray(y) - im.south) // im.px).astype(int), 0, im.shape[0] - 1)
    return a[r, c]


# ------------------------------------------------------------------ 2. survey
def read_rtk(path, flight_date, cfg, gap, log):
    """All shots, with sessions that missed control adjusted. Shots near the flight
    build the correction; the rest (inside check_window_days) only check it."""
    sv, g = cfg["survey"], cfg["grid"]
    S = []
    for r in csv.DictReader(open(path, newline="", encoding="utf-8-sig")):
        code = r["code"].strip()
        cover = "control" if code.startswith("CK") else next(
            (v for k, v in sorted(cfg["codes"].items(), key=lambda t: -len(t[0])) if code.startswith(k)), None)
        if cover is None:
            log(f"  shot {r['pt']}: field code '{code}' is not in settings, left out")
            continue
        S.append(NS(pt=r["pt"], date=dt.date.fromisoformat(r["date"]), session=r["date"] + " " + r["session"],
                    time=r["time"], x=float(r["easting_ft"]) - g["west_ft"], y=float(r["northing_ft"]) - g["south_ft"],
                    z=float(r["elev_ft"]), code=code, cover=cover, cp=code[2:].strip()))
    # control value = mean over sessions that both opened and closed on control and agree
    ses = {}
    for s in S:
        ses.setdefault(s.session, []).append(s)
    ck = {k: sorted((s for s in v if s.cover == "control"), key=lambda s: s.time) for k, v in ses.items()}
    closed = {k for k, c in ck.items() if len(c) >= 2 and np.ptp([s.z for s in c if s.cp == c[0].cp]) <= sv["control_tolerance_ft"]}
    ref = {}
    for k in closed:
        for s in ck[k]:
            ref.setdefault(s.cp, []).append(s.z)
    ck_sd = max(float(np.sqrt(np.mean([np.var(v, ddof=1) for v in ref.values() if len(v) > 1] or [.02 ** 2]))), .015)
    ref = {k: np.mean(v) for k, v in ref.items()}
    hard_gap = lambda s: gap(s) if s.cover in cfg["covers"]["hard"] else None      # lidar minus shot
    good = [(s, hard_gap(s)) for k in closed for s in ses[k] if hard_gap(s) is not None]

    def shift(s):
        """How far shot s stands above what closed-session shots on the same surface imply."""
        near = [v for q, v in good if q.cover == s.cover and np.hypot(q.x - s.x, q.y - s.y) < 150]
        return None if hard_gap(s) is None or len(near) < 3 else float(np.mean(near) - hard_gap(s))
    offset, bad = {}, set()
    for k in sorted(ses):
        miss = [s.z - ref[s.cp] for s in ck[k] if s.cp in ref]
        if not miss:
            log(f"  session {k}: no usable control check. LEFT OUT.")
            bad.add(k)
            continue
        mean = float(np.mean(miss))
        if k in closed and abs(mean) <= sv["control_tolerance_ft"]:
            log(f"  session {k}: {len(ses[k])} shots, {len(miss)} control checks, mean miss {mean:+.3f} ft. Used as observed.")
            offset[k] = 0.0
            continue
        # A missed check alone does not say when the error began. Hard ground does: the lidar
        # surface carries the level from shots in closed sessions to shots in this one, and
        # the shift must be the same early and late in the session.
        rep = sorted((s.time, shift(s)) for s in ses[k] if shift(s) is not None)
        if len(rep) < 4:
            log(f"  session {k}: control missed by {mean:+.3f} ft and fewer than 4 hard-surface shots to confirm it. LEFT OUT.")
            bad.add(k)
            continue
        v = np.array([r[1] for r in rep])
        h = len(v) // 2
        early, late = v[:h].mean(), v[h:].mean()
        # weighted by how well each repeats: control checks against hard-surface shots
        vc = ck_sd ** 2 * (1 / len(miss) + .5)
        vh = max(np.std(v, ddof=1), .03) ** 2 / len(v)
        est = float((mean / vc + v.mean() / vh) / (1 / vc + 1 / vh))
        if max(abs(early - est), abs(late - est), abs(mean - est)) > sv["confirm_tolerance_ft"]:
            log(f"  session {k}: control {mean:+.3f}, early repeats {early:+.3f}, late repeats {late:+.3f}: not one steady shift. LEFT OUT.")
            bad.add(k)
            continue
        offset[k] = est
        log(f"  session {k}: {len(ses[k])} shots. Control missed by {mean:+.3f} ft; {len(v)} hard-surface shots show "
            f"{v.mean():+.3f} (early {early:+.3f}, late {late:+.3f}). Steady shift, so {est:.3f} ft SUBTRACTED from every shot in it.")
    use, check = [], []
    for s in S:
        if s.cover == "control" or s.session in bad:
            continue
        s.z -= offset[s.session]
        days = abs((s.date - flight_date).days)
        (use if days <= sv["window_days"] else check if days <= sv["check_window_days"] else []).append(s)
    return use, check


def read_monuments(path, flight_date, cfg, log):
    """Monument cap elevation on the flight date. Held back as checks, never fitted."""
    from openpyxl import load_workbook
    sv, g = cfg["survey"], cfg["grid"]
    wb = load_workbook(path, data_only=True)
    rows = list(wb["Readings"].iter_rows(values_only=True))
    i0 = next(i for i, r in enumerate(rows) if r and str(r[0]).strip() == "Date")
    names = [str(v).strip() if v else "" for v in rows[i0]]
    read = {n: [] for n in names if re.fullmatch(r"SM-\d+", n)}
    for r in rows[i0 + 1:]:
        if isinstance(r[0], dt.datetime):
            for n, v in zip(names, r):
                if n in read and isinstance(v, (int, float)):
                    read[n].append((r[0].date(), float(v)))
    out = []
    for r in wb["Monuments"].iter_rows(min_row=2, values_only=True):
        n = str(r[0]).strip() if r[0] else ""
        if n not in read:
            continue
        R = sorted(read[n])
        before = [q for q in R if q[0] <= flight_date]
        after = [q for q in R if q[0] >= flight_date]
        z = None
        if before and after and (after[0][0] - before[-1][0]).days <= sv["monument_gap_days"]:
            (d0, z0), (d1, z1) = before[-1], after[0]
            if abs(z1 - z0) <= sv["monument_jump_ft"]:
                z = z0 if d0 == d1 else z0 + (z1 - z0) * (flight_date - d0).days / (d1 - d0).days
        if z is None and R:
            q = min(R, key=lambda q: abs((q[0] - flight_date).days))
            if abs((q[0] - flight_date).days) <= sv["monument_nearest_days"]:
                z = q[1]
        if z is None:
            log(f"  {n}: no reading near {flight_date}, not used" + (f" (last read {R[-1][0]})" if R else ""))
            continue
        out.append(NS(pt=n, x=float(r[1]) - g["west_ft"], y=float(r[2]) - g["south_ft"], z=z, cover=None, session="monument"))
    return out


# ------------------------------------------------------------------ local surface
class Surface:
    """Local plane through the points around a place, as weights on the points. Because the
    result is a weighted sum, line offsets and vegetation depth can be solved through it."""

    def __init__(self, p, cfg):
        self.p, self.c = p, cfg["surface"]
        self.tree = cKDTree(np.c_[p.x, p.y])
        self.like = self.c["like_max"]
        self.grad = None                                   # set after the first pass
        self.cell = cfg["grid"]["cell_ft"]

    def window(self, x, y, group, smooth, ndvi=None):
        """Indices of points of the same group in the window, and weights giving the
        plane value at (x, y). Returns None where there are too few points."""
        c, p = self.c, self.p
        ru = rv = c["smooth_window_ft"] if smooth else c["rough_window_ft"]
        ux, uy = 1.0, 0.0
        if self.grad is not None and not smooth:
            r, k = min(int(y // self.cell), self.grad[0].shape[0] - 1), min(int(x // self.cell), self.grad[0].shape[1] - 1)
            gx, gy = self.grad[0][r, k], self.grad[1][r, k]
            s = np.hypot(gx, gy)
            if s > 1e-6:
                t = np.clip(s / c["steep_slope"] - .33, 0, .67) / .67
                ux, uy = gx / s, gy / s
                ru += t * (c["slope_window_ft"] - ru)
                rv += t * (c["contour_window_ft"] - rv)
        tries = [(1, True), (1.4, True), (1, False), (1.4, False), (2, False)]
        for grow, like in (tries if ndvi is not None and group == 2 else [(1, False), (1.4, False), (2, False)]):
            q = np.array(self.tree.query_ball_point([x, y], max(ru, rv) * grow), dtype=int)
            q = q[p.group[q] == group]
            if like:                                       # stay on the same side of a cover edge
                q = q[(p.ndvi_hi[q] - ndvi < self.like) & (ndvi - p.ndvi_lo[q] < self.like)]
            dx, dy = p.x[q] - x, p.y[q] - y
            m = ((dx * ux + dy * uy) / ru) ** 2 + ((dy * ux - dx * uy) / rv) ** 2 <= grow ** 2
            q, dx, dy = q[m], dx[m], dy[m]
            if len(q) < c["min_points"]:
                continue
            A = np.c_[np.ones(len(q)), dx, dy]
            P = np.linalg.pinv(A)
            if P[0] @ P[0] <= c["max_leverage"]:           # more would be extrapolating
                return q, P[0], P, A
        return None


def roughness(p, ndvi_c, surf, rows, cols, cfg, px_ndvi, px_r, px_c):
    """Spread of the points about the local plane, pooled over neighbouring cells of like
    greenness. Taller standing grass gives a wider spread. Also returns the number of points behind it."""
    c = cfg["grid"]["cell_ft"]
    SS, DF, N = np.zeros((rows, cols)), np.zeros((rows, cols)), np.full((rows, cols), np.nan)
    for r in range(rows):
        for k in range(cols):
            w = surf.window((k + .5) * c, (r + .5) * c, 2, False, ndvi_c[r, k])
            if w is None:
                continue
            q, a, P, A = w
            if len(q) >= 14:                               # allow for curved ground (berms, crests)
                A = np.c_[A, A[:, 1] ** 2, A[:, 1] * A[:, 2], A[:, 2] ** 2]
            e = p.z0[q] - A @ np.linalg.lstsq(A, p.z0[q], rcond=None)[0]
            SS[r, k], DF[r, k], N[r, k] = e @ e, max(len(q) - A.shape[1], 1), p.ndvi[q].mean()
    # pool at each pixel over the 3 x 3 cells around it, weighting cells whose
    # greenness matches that pixel; where few points are that close, over 5 x 5
    overlap = np.pi * cfg["surface"]["rough_window_ft"] ** 2 / c ** 2     # windows share points
    nl = surf.like / 3.5
    best = None
    for reach in (1, 2):
        num, den = np.zeros(px_ndvi.shape), np.full(px_ndvi.shape, 1e-9)
        for dr in range(-reach, reach + 1):
            for dk in range(-reach, reach + 1):
                r, k = px_r + dr, px_c + dk
                ok = ((r >= 0) & (r < rows))[:, None] & ((k >= 0) & (k < cols))[None, :]
                ix = np.ix_(np.clip(r, 0, rows - 1), np.clip(k, 0, cols - 1))
                w = np.nan_to_num(np.exp(-.5 * ((N[ix] - px_ndvi) / nl) ** 2)) * ok
                num += w * SS[ix]
                den += w * DF[ix]
        v, d = np.sqrt(num / den), den / overlap
        best = (v, d) if best is None else tuple(np.where(best[1] < cfg["surface"]["pool_min"], b, a) for a, b in zip(best, (v, d)))
    return best


# ------------------------------------------------------------------ 3. cover
def build_cover(p, im, shots, cfg, log):
    """Label every pixel with the surveyed cover it looks like, or say that none fits."""
    cm = cfg["cover_map"]
    med = lambda a: ndimage.median_filter(a, 3, mode="nearest")
    G, R, E, N = med(im.green), med(im.red), med(im.edge), med(im.nir)
    ndvi, ndre = (N - R) / (N + R), (N - E) / (N + E)
    ndvi_s = ndimage.uniform_filter(ndvi, 3, mode="nearest")
    water = (G - N) / (G + N) > cm["water_green_nir_index"]
    hard = (ndvi < cm["hard_max_ndvi"]) & ~water

    # brush: pixels near two-return pulses that have the colour of two-return pulses
    tall = np.zeros_like(water)
    X, Y = np.meshgrid(im.west + (np.arange(im.shape[1]) + .5) * im.px, im.south + (np.arange(im.shape[0]) + .5) * im.px)
    if p.two.sum() >= 20:
        t = cKDTree(np.c_[p.x[p.two], p.y[p.two]])
        dist = t.query(np.c_[X.ravel(), Y.ravel()])[0].reshape(X.shape)
        v = at_pixel(im, ndvi_s, p.x[p.two], p.y[p.two])
        c = np.median(v)
        tol = cm["tall_tolerance"] * max(1.48 * np.median(np.abs(v - c)), .006)
        tall = ((dist < cm["tall_reach_ft"]) & (np.abs(ndvi_s - c) < tol)) | (dist < im.px)
        tall = ndimage.binary_dilation(ndimage.binary_closing(tall, iterations=2) | tall)
        tall &= ~water
    # mean return strength on a pixel-sized map, two-return pulses left out
    ok = ~p.two
    t = cKDTree(np.c_[p.x[ok], p.y[ok]])
    nb = t.query(np.c_[X.ravel(), Y.ravel()], k=12)[1]
    inten = p.i[ok][nb].mean(1).reshape(X.shape)

    soft = ~(water | tall | hard)
    label = np.zeros(im.shape, int)
    feat = np.dstack([ndvi_s / .03, ndre / .03, inten / 12, R / .02])
    train = [s for s in shots if s.cover not in cfg["covers"]["hard"]]
    n_by = {c: sum(s.cover == c for s in train) for c in {s.cover for s in train}}
    few = {c for c, n in n_by.items() if n < cfg["survey"]["min_shots_per_cover"]}
    for c in sorted(few):
        log(f"  {c}: only {n_by[c]} shots this flight. " + ("Used with the grass shots; its accuracy figure rests on few points"
            if c == "bare soil" else "NOT CORRECTED"))
    train = [s for s in train if s.cover not in few or s.cover == "bare soil"]
    if train:
        F = np.array([at_pixel(im, feat, s.x, s.y) for s in train])
        lab = np.array([CODE[s.cover] for s in train])
        k = min(3, len(train))
        nn = cKDTree(F).query(feat[soft], k=k)[1].reshape(-1, k)
        vote = np.array([np.bincount(v, minlength=NC) for v in lab[nn]])
        label[soft] = np.where(vote.max(1) > 1, vote.argmax(1), lab[nn[:, 0]])
        # bare soil against grass is a matter of greenness alone: half way between the two sets of shots
        v = {c: [at_pixel(im, ndvi_s, s.x, s.y) for s in train if s.cover == c] for c in ("bare soil", "grass")}
        if v["bare soil"] and v["grass"]:
            cut = (np.median(v["bare soil"]) + np.percentile(v["grass"], 5)) / 2
            m = np.isin(label, (3, 4))
            label[m] = np.where(ndvi_s[m] < cut, 3, 4)
        meas = [CODE[c] for c in cfg["covers"]["measured"]]
        for group in [meas] + [[CODE[c]] for c in cfg["covers"]["constant"]]:
            v = [at_pixel(im, ndvi_s, s.x, s.y) for s in train if CODE[s.cover] in group]
            m = np.isin(label, group)
            if not v:
                continue
            mg = cm["ndvi_margin" if group == meas else "ndvi_margin_constant"]
            lo, hi = min(v) - mg, max(v) + mg
            new = m & ((ndvi_s > hi) | ((ndvi_s < lo) if group != meas else False))
            label[new] = UNSURVEYED
            log(f"  {' and '.join(COVERS[g] for g in group)}: shots cover greenness (NDVI) {min(v):.3f} to {max(v):.3f}; "
                f"{100 * new.sum() / label.size:.1f}% of the grid looks like it but is outside that range")
    else:
        label[soft] = UNSURVEYED
    # pavement and gravel need no shots to be read, only to be checked; split by brightness
    label[hard] = np.where(G[hard] < .13, CODE["pavement"], CODE["gravel"])
    label[tall], label[water] = BRUSH, WATER
    bare = [at_pixel(im, ndvi, s.x, s.y) for s in shots if s.cover == "bare soil"]
    return NS(label=label, ndvi=ndvi, bare_ndvi=float(np.median(bare)) if bare else None)


def tidy(label, min_px, keep):
    """Patches smaller than min_px take the label around them (mixed edge pixels, noise)."""
    out = label.copy()
    drop = np.zeros(label.shape, bool)
    for v in np.unique(label):
        if v in keep:
            continue
        lab, n = ndimage.label(label == v, np.ones((3, 3)))
        size = np.bincount(lab.ravel())
        drop |= (lab > 0) & (size[lab] < min_px)
    # a thin fringe between two covers is mixed colour, not a new cover
    un = label == UNSURVEYED
    wet = un | (label == WATER)                            # a margin round open water is judged with the water
    drop |= un & ~ndimage.binary_dilation(ndimage.binary_opening(wet, np.ones((5, 5))), iterations=2)
    idx = ndimage.distance_transform_edt(drop | np.isin(label, keep), return_distances=False, return_indices=True)
    out[drop] = label[idx[0], idx[1]][drop]
    return out


# ------------------------------------------------------------------ 4. fit
class Model:
    """Unknowns in one adjustment: an offset per flight line, b1 and b2 for bare soil and
    grass, one depth per surveyed patch of turf and of ice plant."""

    def __init__(self, p, lines, patches):
        self.lines, self.patches = lines, patches
        self.names = [f"line {l} offset" for l in lines] + ["b1 spread", "b2 greenness"] + [f"depth {COVERS[c]} patch {i}" for c, i in patches]
        n = len(self.names)
        self.F = np.zeros((len(p.x), n))                   # what each unknown adds to each point
        for j, l in enumerate(lines):
            self.F[p.line == l, j] = 1
        j = len(lines)
        m = np.isin(p.cover, (3, 4))
        self.F[m, j], self.F[m, j + 1] = p.spread[m], p.green[m]
        for i, (c, k) in enumerate(patches):
            self.F[(p.cover == c) & (p.patch == k), j + 2 + i] = 1


def equations(shots, surf, model, grid_smooth):
    """Lidar surface at each shot minus the shot = line offset + vegetation depth there."""
    A, b, keep = [], [], []
    for s in shots:
        w = surf.window(s.x, s.y, s.group, s.group == 1 or grid_smooth(s.x, s.y), s.ndvi)
        if w is None:
            continue
        q, a = w[0], w[1]
        A.append(a @ model.F[q])
        b.append(a @ surf.p.z[q] - s.z)
        s.srel = float(surf.p.srel[q].mean()) if s.group == 2 else 0.0
        keep.append(s)
    return np.array(A), np.array(b), keep


def overlaps(p, surf, model, cfg):
    """Where two lines cross the same smooth ground, their difference ties the lines."""
    A, b = [], []
    g = cfg["grid"]
    size = 2 * g["cell_ft"]
    ok = (p.smooth) & (p.group > 0)
    key = (p.y // size).astype(int) * 1000 + (p.x // size).astype(int)
    order = np.argsort(key[ok], kind="stable")
    idx = np.where(ok)[0][order]
    for block in np.split(idx, np.where(np.diff(key[idx]))[0] + 1):
        ls = [(l, block[p.line[block] == l]) for l in model.lines]
        ls = [(l, q) for l, q in ls if len(q) >= 12]
        for (l0, q0), (l1, q1) in zip(ls, ls[1:]):
            if len(np.unique(p.cover[np.r_[q0, q1]])) > 1:
                continue
            x0, y0 = p.x[block].mean(), p.y[block].mean()
            f = lambda q: np.linalg.pinv(np.c_[np.ones(len(q)), p.x[q] - x0, p.y[q] - y0])[0] @ p.z[q]
            row = np.zeros(len(model.names))
            row[model.lines.index(l1)], row[model.lines.index(l0)] = 1, -1
            A.append(row)
            b.append(f(q1) - f(q0))
    return np.array(A).reshape(-1, len(model.names)), np.array(b)


def solve(A, b, sd, Ao, bo, sd_o):
    """Weighted least squares with gross errors down-weighted (Huber, 2.5 sigma)."""
    M, y, s = np.vstack([A, Ao]), np.r_[b, bo], np.r_[sd, np.full(len(bo), sd_o)]
    used = np.abs(M).sum(0) > 1e-9
    w = np.ones(len(y))
    for _ in range(15):
        W = w / s ** 2
        C = np.linalg.pinv((M[:, used] * W[:, None]).T @ M[:, used])
        x = C @ (M[:, used] * W[:, None]).T @ y
        r = np.abs(y - M[:, used] @ x) / s
        w = np.where(r > 2.5, 2.5 / np.maximum(r, 1e-9), 1)
    X, V = np.full(M.shape[1], np.nan), np.full((M.shape[1],) * 2, np.nan)
    X[used] = x
    V[np.ix_(used, used)] = C
    return X, V


def scatter(dep, res, known, floor):
    """Spread of residuals: sd^2 = s0^2 + (k x depth)^2 + the part already known from how few
    points the lidar spread itself was measured on."""
    v = lambda t: np.exp(2 * t[0]) + (t[1] * dep) ** 2 + known
    f = lambda t: np.sum(np.log(v(t)) + res ** 2 / v(t))
    t = minimize(f, [np.log(max(res.std(), floor)), .1], method="Nelder-Mead").x
    return max(float(np.exp(t[0])), floor), abs(float(t[1]))


# ------------------------------------------------------------------ main
def run(a):
    cfg = tomllib.load(open(a.settings, "rb"))
    g, lim, cm, sv = cfg["grid"], cfg["limits"], cfg["cover_map"], cfg["survey"]
    rows, cols, cell = g["rows"], g["columns"], g["cell_ft"]
    lines_out = []

    def log(t=""):
        print(t)
        lines_out.append(t)

    p, im, date = read_flight(a.flight, cfg)
    log(f"DECKGROUND RUN REPORT, flight of {date}")
    log(f"  {len(p.x):,} points, flight lines {sorted(set(p.line.tolist()))}")
    ndvi_raw = ndimage.median_filter((im.nir - im.red) / (im.nir + im.red), 3)
    wet_raw = (im.green - im.nir) / (im.green + im.nir) > cm["water_green_nir_index"]
    p.cover = np.where((at_pixel(im, ndvi_raw, p.x, p.y) < cm["hard_max_ndvi"]) & ~at_pixel(im, wet_raw, p.x, p.y), 1, 0)
    p.group = np.where(p.two, 0, p.cover)
    p.smooth = p.cover == 1
    # 2. survey. Quick line levelling first, so that spread is not inflated where lines overlap
    L = sorted(set(p.line.tolist()))
    p.z0 = p.z.copy()
    surf = Surface(p, cfg)
    tmp = NS(lines=L, names=L)
    Ao, bo = overlaps(p, surf, tmp, cfg)
    if len(bo) == 0 and len(L) > 1:
        log("  no smooth overlap between lines: lines tied by ground shots only")
    if len(bo):
        rel = np.zeros(len(L))
        for j in range(1, len(L)):
            m = Ao[:, j] == 1
            rel[j] = rel[j - 1] + (np.median(bo[m]) if m.any() else 0)
        p.z0 = p.z - rel[np.searchsorted(L, p.line)]

    def gap(s):
        w = surf.window(s.x, s.y, 1, True)
        return None if w is None else float(w[1] @ p.z0[w[0]] - s.z)
    log("\nSURVEY DATA")
    shots, check = read_rtk(a.rtk, date, cfg, gap, log)
    log(f"  {len(shots)} shots within {sv['window_days']} days of the flight build the correction; "
        f"{len(check)} from other dates only check it")
    if not shots:
        sys.exit("STOP: no ground shots near this flight. RS-12 3.5: nothing to support a correction, none made.")
    monuments = read_monuments(a.monuments, date, cfg, log)
    log(f"  {len(monuments)} monuments have a reading for this date. All are held back as checks.")

    log("\nCOVER")
    cov = build_cover(p, im, shots, cfg, log)
    if cov.bare_ndvi is None:
        log("  no bare soil shots this flight: greenness is measured from the least green grass shot instead")
        v = [at_pixel(im, cov.ndvi, s.x, s.y) for s in shots if s.cover == "grass"]
        cov.bare_ndvi = float(min(v)) if v else 0.0
    p.cover = at_pixel(im, cov.label, p.x, p.y)
    p.ndvi = at_pixel(im, cov.ndvi, p.x, p.y)
    # image and lidar may be out of register, so a point near a cover edge could belong to either side
    e = cfg["surface"]["register_ft"]
    near = np.array([at_pixel(im, cov.ndvi, p.x + dx, p.y + dy) for dx in (-e, 0, e) for dy in (-e, 0, e)])
    p.ndvi_lo, p.ndvi_hi = near.min(0), near.max(0)
    p.group = np.where(p.cover <= 2, 1, np.where(np.isin(p.cover, SOFT + (UNSURVEYED,)), 2, 0))
    p.group[p.two] = 0
    p.smooth = p.cover <= 2

    # spread, two passes: the second uses windows stretched along contours on steep ground
    def first_surface():
        Z = np.full((rows, cols), np.nan)
        for r in range(rows):
            for k in range(cols):
                i = int(at_pixel(im, cov.label, (k + .5) * cell, (r + .5) * cell))
                w = surf.window((k + .5) * cell, (r + .5) * cell, 1 if i <= 2 else 2, i <= 2, float(at_pixel(im, cov.ndvi, (k + .5) * cell, (r + .5) * cell)))
                if w is not None:
                    Z[r, k] = w[1] @ p.z0[w[0]]
        idx = ndimage.distance_transform_edt(np.isnan(Z), return_distances=False, return_indices=True)
        return Z[idx[0], idx[1]]
    # greenness that separates one stand from the next, from this flight's own range bare to grass
    v = [at_pixel(im, cov.ndvi, s.x, s.y) for s in shots if s.cover in cfg["covers"]["measured"]]
    sf = cfg["surface"]
    if v:
        surf.like = float(np.clip(sf["like_share"] * (max(v) - min(v)), sf["like_min"], sf["like_max"]))
    Z = ndimage.median_filter(first_surface(), 3, mode="nearest")
    gy, gx = np.gradient(ndimage.gaussian_filter(Z, .8, mode="nearest"), cell)
    surf.grad = (gx, gy)
    ndvi_c = at_pixel(im, cov.ndvi, *np.meshgrid((np.arange(cols) + .5) * cell, (np.arange(rows) + .5) * cell))
    pxr = np.clip(((im.south + (np.arange(im.shape[0]) + .5) * im.px) // cell).astype(int), 0, rows - 1)
    pxc = np.clip(((im.west + (np.arange(im.shape[1]) + .5) * im.px) // cell).astype(int), 0, cols - 1)
    sp_raw, sp_n = roughness(p, ndvi_c, surf, rows, cols, cfg, cov.ndvi, pxr, pxc)
    cellof = lambda x, y: (min(int(y // cell), rows - 1), min(int(x // cell), cols - 1))
    bs = [at_pixel(im, sp_raw, s.x, s.y) for s in shots if s.cover == "bare soil"]
    floor = max(np.nanmedian(bs), cfg["surface"]["noise_ft"]) if bs else cfg["surface"]["noise_ft"]
    sp_px = np.maximum(np.nan_to_num(sp_raw) - floor, -.01)

    # turf and ice plant must also be as smooth as the surveyed turf and ice plant
    cx, cy = (np.arange(cols) + .5) * cell, (np.arange(rows) + .5) * cell
    for c in cfg["covers"]["constant"]:
        v = [at_pixel(im, sp_px, s.x, s.y) for s in shots if s.cover == c]
        if v:
            # the smoothest spot of the same cover within two cells, so that the edge of a
            # smooth patch is not judged by the taller cover beside it
            same = np.where(cov.label == CODE[c], sp_px, np.inf)
            w = 2 * int(round(2 * cell / im.px)) + 1
            near = ndimage.minimum_filter(same, w, mode="nearest")
            cov.label[(cov.label == CODE[c]) & (near > np.median(v) + cm["roughness_margin_ft"])] = UNSURVEYED
    v = [at_pixel(im, sp_px, s.x, s.y) for s in shots if s.cover in cfg["covers"]["measured"]]
    s_max = max(v) if v else 0.0
    # an unsurveyed patch is grown by one pixel and small leftovers are returned to their surroundings
    cov.label = tidy(cov.label, cm["patch_min_cells"] * (cell / im.px) ** 2, (BRUSH, WATER))
    un = ndimage.binary_closing(cov.label == UNSURVEYED, iterations=2) & ~np.isin(cov.label, (BRUSH, WATER, 1, 2))
    if un.any():
        un |= ndimage.binary_dilation(un, iterations=2) & np.isin(cov.label, SOFT)
    cov.label[un] = UNSURVEYED

    # separate patches of turf and ice plant; one with no shots of its own cannot be corrected
    patch = np.zeros(im.shape, int)
    patches = []
    for c in cfg["covers"]["constant"]:
        c = CODE[c]
        lab, n = ndimage.label(cov.label == c, np.ones((3, 3)))
        for i in range(1, n + 1):
            k = sum(1 for s in shots if CODE[s.cover] == c and at_pixel(im, lab, s.x, s.y) == i)
            area = (lab == i).sum() * im.px ** 2
            log(f"  {COVERS[c]} patch {i}: {area:,.0f} sq ft, {k} shots" +
                ("" if k >= sv["min_shots_per_cover"] else
                 f". NOT CORRECTED: needs {sv['min_shots_per_cover']} shots of its own, the lidar cannot see its depth"))
            if k >= sv["min_shots_per_cover"]:
                patches.append((c, i))
                patch[lab == i] = i
            else:
                cov.label[lab == i] = UNSURVEYED
    p.cover = at_pixel(im, cov.label, p.x, p.y)
    p.patch = at_pixel(im, patch, p.x, p.y)
    p.group = np.where(p.cover <= 2, 1, np.where(np.isin(p.cover, SOFT), 2, 0))
    p.group[p.two] = 0
    pr, pc = np.clip((p.y // cell).astype(int), 0, rows - 1), np.clip((p.x // cell).astype(int), 0, cols - 1)
    p.spread, p.green = at_pixel(im, sp_px, p.x, p.y), p.ndvi - cov.bare_ndvi
    p.srel = 1 / (2 * np.maximum(at_pixel(im, sp_n, p.x, p.y), 5))      # relative variance of a spread from so many points
    spread = at_pixel(im, sp_px, *np.meshgrid(cx, cy))
    p.smooth = (p.cover <= 2) | np.isin(p.cover, (5, 6)) | ((p.cover == 3) & (p.spread < .05))
    labels = np.array([cov.label[np.ix_(pxr == r, pxc == k)].ravel() for r in range(rows) for k in range(cols)], dtype=object)
    share = np.array([np.bincount(v.astype(int), minlength=NC) / len(v) for v in labels]).reshape(rows, cols, NC)
    cover = share.argmax(2)
    for c, t in COVERS.items():
        log(f"  {t:17s}{100 * (cover == c).mean():6.2f}% of cells")

    def smooth_at(x, y):
        r, k = cellof(x, y)
        return cover[r, k] in (3, 4) and spread[r, k] < .04 and p_green_cell[r, k] < .06
    gs = np.zeros((rows, cols)); gn = np.zeros((rows, cols))
    np.add.at(gs, (pr, pc), p.green); np.add.at(gn, (pr, pc), 1)
    p_green_cell = gs / np.maximum(gn, 1)

    # ---- 4. fit
    log("\nFIT (one least-squares adjustment)")
    model = Model(p, L, patches)

    def usable(ss, why=None):
        out = []
        for s in ss:
            lab = int(at_pixel(im, cov.label, s.x, s.y))
            s.lab, s.group, s.ndvi = lab, 1 if lab <= 2 else 2, float(at_pixel(im, cov.ndvi, s.x, s.y))
            if lab > 2 and lab not in SOFT:
                if why is not None:
                    why.append((s.pt, COVERS[lab]))
                continue
            out.append(s)
        return out
    lost = []
    A, b, used = equations(usable(shots, lost), surf, model, smooth_at)
    for pt, w in lost:
        log(f"  shot {pt} falls in {w}: not used")
    Ao, bo = overlaps(p, surf, model, cfg)
    kind = np.array([0 if s.lab <= 2 else {3: 3, 4: 1, 7: 4}.get(s.lab, 2) for s in used])
    nl = len(L)
    sd = np.array([.05, .10, .08, .06, .10])[kind]
    depth = lambda M, X: M[:, nl:] @ np.nan_to_num(X[nl:])
    par = {}
    srel = np.array([s.srel for s in used])
    known = lambda M, X: (M[:, nl] * np.nan_to_num(X[nl])) ** 2 * srel
    for _ in range(3):
        X, V = solve(A, b, sd, Ao, bo, .06)
        e = b - A @ np.nan_to_num(X)
        D = depth(A, X)
        for k in range(5):
            m = kind == k
            if m.sum() >= 5:
                par[k] = scatter(D[m], e[m], known(A, X)[m], .03) if k == 1 else (max(float(np.sqrt(np.mean(e[m] ** 2))), .03), 0.0)
            else:
                par.setdefault(k, (.05 if k == 0 else .08, 0.0))
            sd[m] = np.sqrt(par[k][0] ** 2 + (par[k][1] * D[m]) ** 2 + known(A, X)[m])
    for nme, x, v in zip(model.names, X, np.diag(V)):
        log(f"  {nme:27s}{x:+7.3f}  (95% +/- {Z95 * np.sqrt(v):.3f})" if np.isfinite(x) else f"  {nme:27s}   not supported by the data")
    log(f"  {len(b)} ground shots and {len(bo)} line-overlap comparisons. Tallest surveyed stand has lidar spread {s_max:.2f} ft.")

    # ---- cross-validation: leave out every shot in a block, refit all unknowns, predict
    blk_ft = sv["left_out_block_ft"]
    blk = np.array([int(s.x // blk_ft) * 1000 + int(s.y // blk_ft) for s in used])
    pred = np.full(len(used), np.nan)
    for t in np.unique(blk):
        m = blk == t
        Xk, _ = solve(A[~m], b[~m], sd[~m], Ao, bo, .06)
        missing = (~np.isfinite(Xk)) & (np.abs(A[m]).sum(0) > 1e-6)
        if not missing.any():
            pred[m] = b[m] - A[m] @ np.nan_to_num(Xk)
    for k in range(5):
        m = (kind == k) & np.isfinite(pred)
        if m.sum() >= 5:
            par[k] = scatter(depth(A[m], X), pred[m], known(A, X)[m], .03) if k == 1 else (max(float(np.sqrt(np.mean(pred[m] ** 2))), .03), 0.0)

    # ---- 5. grid
    ground, corr, unc = (np.full((rows, cols), np.nan) for _ in range(3))
    reason = np.full((rows, cols), "", dtype=object)
    supported = share[:, :, 1:8].sum(2)
    Vf = np.nan_to_num(V)

    def estimate(x, y, grp, sm):
        w = surf.window(x, y, grp, sm, float(at_pixel(im, cov.ndvi, x, y)))
        if w is None:
            return None
        q, wt = w[0], w[1]
        row = wt @ model.F[q]
        raw = wt @ p.z[q]
        gr = raw - row @ np.nan_to_num(X)
        k = 0 if grp == 1 else {3: 3, 4: 1, 7: 4}.get(int(np.median(p.cover[q])), 2)
        d = row[nl:] @ np.nan_to_num(X[nl:])
        res = p.z[q] - model.F[q] @ np.nan_to_num(X)
        var = row @ Vf @ row + par[k][0] ** 2 + (par[k][1] * d) ** 2
        if grp == 2:
            var += (row[nl] * np.nan_to_num(X[nl])) ** 2 * float(p.srel[q].mean())
        # thin data: the fit's own noise counts once it exceeds what the shots already showed
        var += max(float(np.sum(wt ** 2)) - .08, 0) * float(np.var(res))
        return gr, raw - gr, Z95 * np.sqrt(var), k
    for r in range(rows):
        for k in range(cols):
            if supported[r, k] < 1 - cm["mixed_cell_share"]:
                reason[r, k] = COVERS[int(share[r, k, 8:].argmax() + 8)]
                continue
            c6 = int(share[r, k, 1:8].argmax() + 1)
            cover[r, k] = c6
            grp = 1 if c6 <= 2 else 2
            e = estimate(cx[k], cy[r], grp, grp == 1 or smooth_at(cx[k], cy[r]))
            if e is None and 0 < share[r, k, 1:3].sum() < supported[r, k]:      # half road, half not: try the other half
                grp = 3 - grp
                c6 = int(share[r, k, 1:3].argmax() + 1 if grp == 1 else share[r, k, 3:8].argmax() + 3)
                cover[r, k] = c6
                e = estimate(cx[k], cy[r], grp, grp == 1)
            if e is None:
                reason[r, k] = "too few points"
                continue
            ground[r, k], corr[r, k], unc[r, k], _ = e
            limit = Z95 * (lim["rmse_hard_ft"] if c6 <= 3 else lim["rmse_vegetated_ft"])
            if c6 in (3, 4) and spread[r, k] > cm["roughness_ratio"] * s_max:
                reason[r, k] = "taller than any surveyed stand"
            elif unc[r, k] > limit:
                reason[r, k] = "uncertainty over limit"
    status = (reason == "").astype(int)

    # ---- 6. RS-12 tests. Check at survey points, with the surface evaluated at the point itself
    def at_point(s):
        r, k = cellof(s.x, s.y)
        s.cell_ok = bool(status[r, k])
        s.grid_cover = COVERS[int(cover[r, k])] if s.cell_ok else (reason[r, k] or "?")
        s.err = np.nan
        lab = int(at_pixel(im, cov.label, s.x, s.y))
        bad = lab > 2 and lab not in SOFT
        if not s.cell_ok or bad:
            s.cell_ok = s.cell_ok and not bad
            return s
        grp = 1 if lab <= 2 else 2
        e = estimate(s.x, s.y, grp, grp == 1 or smooth_at(s.x, s.y))
        if e is None:
            s.cell_ok = False
        else:
            s.err, s.depth, s.u = e[0] - s.z, e[1], e[2]
        return s
    cv = []
    for s, e in zip(used, pred):
        at_point(s)
        s.err = e                                          # this shot was left out of the fit that predicted it
        s.test = "left-out block"
        if s.cell_ok and np.isfinite(s.err):
            cv.append(s)
    chk = []
    for s in check:
        at_point(s); s.test = "other-date shot"
        if s.cell_ok:
            chk.append(s)
    mon = [at_point(s) for s in monuments]
    for s in mon:
        s.test = "monument"
    log("\nACCURACY in accepted cells, corrected ground minus survey, ft. No point here was used in the fit that predicted it.")
    log(f"  {'cover':12s}{'test':18s}{'points':>7s}{'RMSE':>7s}{'mean':>7s}{'worst':>7s}{'inside 95% band':>17s}")
    pts = cv + chk + [s for s in mon if s.cell_ok]
    for s in pts:
        s.where = s.cover if s.cover else s.grid_cover
    for c in list(CODE)[:7]:
        for t in ("left-out block", "other-date shot", "monument"):
            e = np.array([s.err for s in pts if s.where == c and s.test == t])
            if len(e):
                u = np.array([s.u for s in pts if s.where == c and s.test == t])
                log(f"  {c:12s}{t:18s}{len(e):7d}{np.sqrt(np.mean(e ** 2)):7.3f}{e.mean():+7.3f}{e[np.abs(e).argmax()]:+7.2f}"
                    f"{100 * np.mean(np.abs(e) <= u):15.0f}%")
    zl = p.z - np.nan_to_num(X[:nl])[np.searchsorted(L, p.line)]
    top = lambda s: float(np.median(zl[np.hypot(p.x - s.x, p.y - s.y) < 4.5]))
    log("\nMONUMENTS on the flight date (all held back from the fit)")
    for s in mon:
        log(f"  {s.pt}  cap {s.z:8.2f}  " + (f"corrected ground minus cap {s.err:+.2f} ft, in {s.grid_cover}" if s.cell_ok
                                             else f"cell not accepted: {s.grid_cover}. Uncorrected lidar surface stands {top(s) - s.z:.2f} ft above the cap"))
    m = p.cover == WATER
    if m.sum() > 10:
        z = zl[m]
        log(f"  open water: lowest quarter of the returns lie near {np.percentile(z, 12):.2f} ft, taken as the water surface")

    log("\nRS-12 SECTION 5")
    hard = [s for s in pts if s.where in ("pavement", "gravel", "bare soil")]

    def verdict(tag, sel, limit):
        tests = [(t, [s.err for s in sel if s.test == t]) for t in ("left-out block", "other-date shot", "monument")]
        tests = [(t, np.sqrt(np.mean(np.square(e))), len(e)) for t, e in tests if e]
        ok = all(r <= limit for t, r, n in tests if n >= 5)
        log(f"  {tag}: " + ("MET" if ok and tests else "NOT MET" if tests else "NOT SHOWN (no survey)") + f", limit {limit:.2f}. " +
            "; ".join(f"{t} {r:.2f} on {n}" for t, r, n in tests))
    verdict("5.1 pavement, gravel, bare soil", hard, lim["rmse_hard_ft"])
    for c in ("grass", "turf", "ice plant", "wet growth"):
        sel = [s for s in pts if s.where == c]
        if sel or (cover[reason == ""] == CODE[c]).any():
            verdict(f"5.2 {c}", sel, lim["rmse_vegetated_ft"])
    for c in (BRUSH, UNSURVEYED, WATER):
        n = (reason == COVERS[c]).sum()
        if n:
            log(f"  5.2 {COVERS[c]}: NOT SHOWN, no survey in it. No cell accepted ({n} cells, {100 * n / (rows * cols):.1f}% of the grid)")
    sh = status.mean()
    log(f"  5.3 accepted share: {100 * sh:.1f}% of {rows * cols} cells, limit {100 * lim['accepted_share']:.0f}%. " +
        ("MET" if sh >= lim["accepted_share"] else "NOT MET. Accuracy (5.1, 5.2) was held, not coverage."))
    for t in sorted(set(reason.ravel()) - {""}):
        log(f"       not accepted, {t}: {(reason == t).sum()} cells, {100 * (reason == t).mean():.1f}%")

    # ---- 7. outputs
    grids, diag = os.path.join(a.out, "grids"), os.path.join(a.out, "diagnostics")
    os.makedirs(grids, exist_ok=True)
    os.makedirs(diag, exist_ok=True)
    base = os.path.join(grids, f"DeckC_{date}_")
    ground, corr, unc = (np.round(v, 3) for v in (ground, corr, unc))
    write_asc(base + "elevation", ground, g)
    write_asc(base + "correction", corr, g)
    write_asc(base + "uncertainty", unc, g)
    write_asc(base + "status", status, g, "%d")
    write_asc(os.path.join(diag, f"DeckC_{date}_cover"), np.where(supported < 1 - cm["mixed_cell_share"], share[:, :, 8:].argmax(2) + 8, cover), g, "%d")

    # 5.4 against any earlier flight already in the output folder
    for n in sorted(os.listdir(grids)):
        m = re.fullmatch(r"DeckC_(\d{4}-\d\d-\d\d)_elevation\.asc", n)
        if not m or dt.date.fromisoformat(m.group(1)) >= date:
            continue
        d0 = dt.date.fromisoformat(m.group(1))
        months = (date - d0).days / 30.44
        e0, s0 = read_asc(os.path.join(grids, n)), read_asc(os.path.join(grids, n.replace("elevation", "status")))
        if not os.path.exists(os.path.join(diag, n.replace("elevation", "cover"))):
            continue
        c0 = read_asc(os.path.join(diag, n.replace("elevation", "cover")))
        log(f"  5.4 change since {d0} ({months:.1f} months), cells accepted in both, comparison only:")
        if months >= lim["change_months"]:
            log("      more than six months apart, limit does not apply")
        fam = lambda c: np.where(np.isin(c, (3, 4)), 3, c)
        for c, t in ((1, "pavement"), (2, "gravel"), (3, "bare soil and grass"), (5, "turf"), (6, "ice plant"), (7, "wet growth")):
            mm = (s0 == 1) & (status == 1) & (fam(cover) == c) & (fam(c0) == c)
            splits = [(t, mm)] if c != 3 else [("bare soil (both)", mm & (cover == 3) & (c0 == 3)), ("grass (either date)", mm & ~((cover == 3) & (c0 == 3)))]
            for t2, m2 in splits:
                if m2.any():
                    med = np.median((ground - e0)[m2])
                    log(f"      {t2:20s}{med:+.3f} ft, {m2.sum()} cells. " + ("MET" if abs(med) <= lim["change_ft"] else "NOT MET"))

    write_stations(a, date, cfg, ground, corr, unc, status, reason, log)
    with open(os.path.join(diag, f"DeckC_{date}_checkpoints.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["point", "easting_ft", "northing_ft", "surveyed_elev_ft", "cover", "test", "corrected_minus_survey_ft", "u95_ft", "correction_ft", "in_accepted_cell"])
        for s in cv + chk + mon:
            w.writerow([s.pt, f"{s.x + g['west_ft']:.2f}", f"{s.y + g['south_ft']:.2f}", f"{s.z:.3f}", s.cover or s.grid_cover, s.test] +
                       ([f"{s.err:.3f}", f"{s.u:.3f}", f"{s.depth:.3f}", "yes"] if s.cell_ok else ["", "", "", "no"]))
    with open(os.path.join(diag, f"DeckC_{date}_run_report.txt"), "w") as f:
        f.write("\n".join(lines_out) + "\n")


def write_asc(path, a, g, fmt="%.3f"):
    nd = g["nodata"]
    v = np.where(np.isnan(a.astype(float)), nd, a)[::-1]
    with open(path + ".asc", "w") as f:
        f.write(f"ncols {g['columns']}\nnrows {g['rows']}\nxllcorner {g['west_ft']:.1f}\nyllcorner {g['south_ft']:.1f}\n"
                f"cellsize {g['cell_ft']:.1f}\nNODATA_value {nd:.0f}\n")
        for r in v:
            f.write(" ".join("-9999" if x == nd else fmt % x for x in r) + "\n")
    with open(path + ".prj", "w") as f:
        f.write(PRJ)


def read_asc(path):
    a = np.loadtxt(path, skiprows=6)[::-1]
    return np.where(a == -9999, np.nan, a)


def write_stations(a, date, cfg, ground, corr, unc, status, reason, log):
    """Bilinear from the four surrounding cell centres of the delivered grids."""
    g, lim = cfg["grid"], cfg["limits"]
    rows, cols, c = g["rows"], g["columns"], g["cell_ft"]
    head = ["station", "flight_date", "corrected_ground_elev_ft", "correction_removed_ft", "uncertainty_95_ft",
            "accepted", "settlement_since_2021_ft", "over_1.00_ft"]
    path = os.path.join(a.out, "DeckC_results.csv")
    old = []
    if os.path.exists(path):
        old = [r for r in list(csv.reader(open(path)))[1:] if r[1] != str(date)]
    new = []
    log("\nSTATIONS")
    for s in csv.DictReader(open(a.stations, newline="", encoding="utf-8-sig")):
        x, y = float(s["easting_ft"]) - g["west_ft"], float(s["northing_ft"]) - g["south_ft"]
        u, v = x / c - .5, y / c - .5
        k0, r0 = int(np.clip(np.floor(u), 0, cols - 2)), int(np.clip(np.floor(v), 0, rows - 2))
        fu, fv = np.clip(u - k0, 0, 1), np.clip(v - r0, 0, 1)
        w = np.array([[(1 - fv) * (1 - fu), (1 - fv) * fu], [fv * (1 - fu), fv * fu]])
        box = (slice(r0, r0 + 2), slice(k0, k0 + 2))
        need = w > 1e-9
        own = (min(int(y // c), rows - 1), min(int(x // c), cols - 1))
        ok = bool((status[box][need] == 1).all())
        if not np.isnan(ground[box][need]).any():
            e, d, un = (float((w * np.nan_to_num(q[box])).sum()) for q in (ground, corr, unc))
        else:
            e = d = un = None
        why = "" if ok else next(t for t in [reason[own]] + list(reason[box].ravel()) if t)
        sett, over = None, "cannot tell"
        if ok:
            e2 = round(e, 2)
            sett = float(s["elev_2021_ft"]) - e2
            us = float(np.hypot(un, Z95 * lim["station_2021_se_ft"]))
            over = "yes" if sett - us > lim["action_level_ft"] else "no" if sett + us < lim["action_level_ft"] else "cannot tell"
        f = lambda t: "" if t is None else f"{t:.2f}"
        new.append([s["station"], str(date), f(e), f(d), f(un), "yes" if ok else "no", f(sett), over])
        log(f"  {s['station']}  " + (f"ground {e:8.2f}  removed {d:+5.2f}  +/-{un:.2f}  " if e is not None else "no elevation                         ") +
            (f"settlement {sett:+.2f}  over: {over}" if ok else f"NOT ACCEPTED ({why})"))
    allr = sorted(old + new, key=lambda r: (r[1], r[0]))
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(allr)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Vegetation correction of one lidar flight to RS-12 rev 2")
    ap.add_argument("--flight", required=True, help="delivery zip, or the folder it was unpacked to")
    ap.add_argument("--rtk", required=True, help="RTK shots CSV (all campaigns in one file)")
    ap.add_argument("--monuments", required=True, help="monument workbook, sheets Readings and Monuments")
    ap.add_argument("--stations", required=True, help="2021 station elevations CSV")
    ap.add_argument("--settings", required=True)
    ap.add_argument("--out", required=True, help="output folder; keep the same one for every flight")
    run(ap.parse_args())
