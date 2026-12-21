# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cordero\_movement.py

[Open the file](output/cordero_movement.py) · Python code, 37 KB

```
"""
cordero_movement.py - ground movement along the Cordero Canyon main, from drone orthos

Writes the two PI-TN-031 (rev C) tables and a short check report:
    station_movement.csv   segment_status.csv   run_check.txt

TO RUN (Windows, Mac or Linux):
    python cordero_movement.py --data <folder with the inputs> --out <folder for the tables>
settings.json is read from beside this script unless you give --settings.

TO ADD A FLIGHT (no code to open):
    1. Put the new ortho (.tif) in the data folder.
    2. Add its row to flight_log.csv: at least flight, date and ortho_file.
    3. Run the same command again. Old flights stay in; order does not matter.
    4. Read run_check.txt. Anything beginning with "CHECK" needs a person to look.
    If pipe was replaced or ground regraded since the last flight, or a reference area has
    started to move, say so in settings.json first.

HOW IT WORKS
    1. Each ortho is put on the first flight's grid using its own georeference (pixel size and
       corner may differ), then shifted, turned and scaled to fit the first flight on the
       reference areas that are still. What is left is movement of the ground.
    2. Around each station many small patches of ground are followed from one flight to the next.
       Cars, shadows and ground across a crack disagree with their neighbours and are dropped;
       a smooth surface through the rest gives the movement at the pipe.
    3. The patches start from where the station has moved to, so it is the same ground each time.
    4. In repeating patterns (vine rows) the match nearest the surrounding ground's movement is used.
    5. Where the surface was rebuilt, movement is inferred from the station's own movement in the
       other intervals, scaled by how its neighbours moved in this one.
    6. Segment length is horizontal, station to station. The projection moves both ends on at
       their latest rate and works out the length at each step, so it is not a straight line.

Needs numpy, OpenCV, Pillow, openpyxl.
"""
import argparse
import csv
import datetime as dt
import json
import math
import os
import sys

import cv2
import numpy as np
import openpyxl
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
FT_US = 9003            # GeoTIFF code for US survey foot
R95 = 2.448             # 95% radius of a two-way error, in standard deviations
MIN_SD = 0.025          # smallest believable error of one station, ft (one direction)


class Stop(Exception):
    """A problem the person running this can fix; shown without a traceback."""


# ------------------------------------------------------------------ inputs

def day(text):
    if isinstance(text, (dt.datetime, dt.date)):
        return dt.date(text.year, text.month, text.day)
    text = str(text).strip()
    for f in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):      # Excel likes to rewrite dates
        try:
            return dt.datetime.strptime(text, f).date()
        except ValueError:
            pass
    raise Stop(f"cannot read the date '{text}'; use YYYY-MM-DD")


def read_flights(path, folder):
    flights = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            if not (r.get("date") or "").strip():
                continue
            f = os.path.join(folder, (r.get("ortho_file") or "").strip())
            if not os.path.isfile(f):
                raise Stop(f"flight {r.get('flight')}: ortho not found: {f}")
            flights.append({"name": r.get("flight"), "date": day(r["date"]), "file": f})
    flights.sort(key=lambda f: f["date"])
    if len(flights) < 2:
        raise Stop("the flight log needs at least two flights")
    if len({f["date"] for f in flights}) < len(flights):
        raise Stop("two rows in the flight log have the same date")
    return flights


def read_stationing(path):
    wb = openpyxl.load_workbook(path, data_only=True)

    def table(sheet, first):
        rows = [[c for c in r] for r in wb[sheet].iter_rows(values_only=True)]
        at = next(i for i, r in enumerate(rows) if r and str(r[0]).strip().lower() == first)
        head = [str(c).strip() if c is not None else "" for c in rows[at]]
        return [dict(zip(head, r)) for r in rows[at + 1:] if r[0] not in (None, "")]

    sta = [{"station": str(r["station"]).strip(), "e": float(r["easting_ft"]), "n": float(r["northing_ft"])}
           for r in table("Stations", "station")]
    seg = [{"segment": r["segment"], "from": str(r["from_sta"]).strip(), "to": str(r["to_sta"]).strip(),
            "material": str(r["material"]).strip()} for r in table("Segments", "segment")]
    return sta, seg


def read_areas(path):
    with open(path, encoding="utf-8") as fh:
        return {f["properties"]["area_id"]: np.array(f["geometry"]["coordinates"][0], float)[:, :2]
                for f in json.load(fh)["features"]}


def read_monuments(path, resets):
    """point -> list of unbroken runs, each an array of (day number, easting, northing)."""
    pts = {}
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            d = day(r["date"])
            run = int(r["point"] in resets and d >= day(resets[r["point"]]))
            pts.setdefault(r["point"], {}).setdefault(run, []).append(
                (d.toordinal(), float(r["easting_ft"]), float(r["northing_ft"])))
    return {k: [np.array(sorted(x)) for x in v.values()] for k, v in pts.items()}


class Grid:
    """The common working grid, the first flight's ground at a fixed pixel size."""

    def __init__(self, e0, n0, size, w, h):
        self.e0, self.n0, self.s, self.w, self.h = e0, n0, size, w, h

    def px(self, e, n):
        return (e - self.e0) / self.s - .5, (self.n0 - n) / self.s - .5


def open_ortho(path):
    im = Image.open(path)
    tag = im.tag_v2
    if 33550 not in tag or 33922 not in tag:
        raise Stop(f"{os.path.basename(path)} has no georeference; export it again as a GeoTIFF")
    sx, sy = tag[33550][0], tag[33550][1]
    i, j, _, x, y = tag[33922][:5]
    keys = tag.get(34735, ())
    keys = {keys[k]: keys[k + 3] for k in range(4, len(keys) - 3, 4)} if keys else {}
    if keys.get(3076, FT_US) != FT_US:
        raise Stop(f"{os.path.basename(path)} is not in US survey feet; export it in EPSG:2229")
    if keys.get(3072, 2229) not in (2229, 32767):
        raise Stop(f"{os.path.basename(path)} is in EPSG:{keys[3072]}; export it in EPSG:2229")
    if keys.get(1025, 1) == 2:          # corner given at the pixel centre
        i, j = i + .5, j + .5
    return np.asarray(im.convert("L"), np.float32), (x - i * sx, y + j * sy, sx, sy)


def resample(a, geo, grid, fit=None, origin=(0., 0.)):
    """Put ortho a on the grid. fit = (scale, turn, shift E, shift N) of a against the first flight."""
    e = grid.e0 + (np.arange(grid.w) + .5) * grid.s
    n = grid.n0 - (np.arange(grid.h) + .5) * grid.s
    e, n = np.meshgrid(e, n)
    if fit is not None:
        x, y = e - origin[0], n - origin[1]
        e, n = e + fit[0] * x - fit[1] * y + fit[2], n + fit[1] * x + fit[0] * y + fit[3]
    cx, cy = (e - geo[0]) / geo[2] - .5, (geo[1] - n) / geo[3] - .5
    if geo[2] < .8 * grid.s:            # finer ortho: soften before thinning out
        a = cv2.GaussianBlur(a, (0, 0), .5 * grid.s / geo[2])
    out = cv2.remap(a, cx.astype(np.float32), cy.astype(np.float32), cv2.INTER_CUBIC, borderValue=0)
    seen = (cx > 1) & (cy > 1) & (cx < a.shape[1] - 2) & (cy < a.shape[0] - 2)
    return out, seen


def even_light(a, size=10):
    """Flatten brightness and contrast so that ground in shadow matches ground in sun."""
    m = cv2.GaussianBlur(a, (0, 0), size)
    v = cv2.GaussianBlur((a - m) ** 2, (0, 0), size)
    return (a - m) / np.sqrt(v + 4)


# ------------------------------------------------------------------ matching

def match(a, b, col, row, half, reach, guess=(0., 0.), seen=None):
    """Find the patch of a centred on (col,row) in b, looking up to reach pixels from guess.
    Returns shift in columns and rows, strength of match (0-1), whether it ran into the edge."""
    c, r = int(round(col)), int(round(row))
    gc, gr = int(round(guess[0])), int(round(guess[1]))
    k = half + reach
    h, w = a.shape
    if min(r - half, c - half, r + gr - k, c + gc - k) < 0:
        return None
    if max(r + half, r + gr + k) >= h or max(c + half, c + gc + k) >= w:
        return None
    if seen is not None and not (seen[0][r - half, c - half] and seen[0][r + half, c + half]
                                 and seen[0][r - half, c + half] and seen[0][r + half, c - half]
                                 and seen[1][r + gr - half, c + gc - half] and seen[1][r + gr + half, c + gc + half]
                                 and seen[1][r + gr - half, c + gc + half] and seen[1][r + gr + half, c + gc - half]):
        return None
    cc = cv2.matchTemplate(b[r + gr - k:r + gr + k + 1, c + gc - k:c + gc + k + 1],
                           a[r - half:r + half + 1, c - half:c + half + 1], cv2.TM_CCOEFF_NORMED)
    i, j = np.unravel_index(cc.argmax(), cc.shape)
    p = float(cc[i, j])
    if not (0 < i < 2 * reach and 0 < j < 2 * reach):
        return j - reach + gc, i - reach + gr, p, True
    di = .5 * (cc[i - 1, j] - cc[i + 1, j]) / (cc[i - 1, j] - 2 * p + cc[i + 1, j])
    dj = .5 * (cc[i, j - 1] - cc[i, j + 1]) / (cc[i, j - 1] - 2 * p + cc[i, j + 1])
    return j + dj - reach + gc, i + di - reach + gr, p, False


def repeats(a, col, row, half, reach):
    """True if the ground around here looks like itself a few feet away (vine rows)."""
    c, r = int(round(col)), int(round(row))
    k = half + reach
    if min(r - k, c - k) < 0 or r + k >= a.shape[0] or c + k >= a.shape[1]:
        return False
    cc = cv2.matchTemplate(a[r - k:r + k + 1, c - k:c + k + 1], a[r - half:r + half + 1, c - half:c + half + 1],
                           cv2.TM_CCOEFF_NORMED)
    cc[reach - 5:reach + 6, reach - 5:reach + 6] = -1
    i, j = np.unravel_index(cc.argmax(), cc.shape)
    # a true repeat has a partner the same distance the other way
    return cc[i, j] > .45 and cc[2 * reach - i, 2 * reach - j] > .45


def patches_in(ring, step, margin):
    lo, hi = ring.min(0) + margin, ring.max(0) - margin
    out = [(e, n) for e in np.arange(lo[0], hi[0] + .01, step) for n in np.arange(lo[1], hi[1] + .01, step)
           if cv2.pointPolygonTest((ring - lo).astype(np.float32), (float(e - lo[0]), float(n - lo[1])), False) >= 0]
    return out or [tuple(ring[:-1].mean(0))]


def fit_to_first(first, other, seen, grid, areas, origin, m):
    """Shift, turn and scale of one ortho against the first, on still ground only."""
    pos, d, who = [], [], []
    half = int(round(8 / grid.s))
    for name, ring in areas.items():
        for e, n in patches_in(ring, 8, 8):
            s = match(first, other, *grid.px(e, n), half, int(round(5 / grid.s)), seen=seen)
            if s and s[2] > m["min_match"] and not s[3]:
                pos.append((e - origin[0], n - origin[1]))
                d.append((s[0] * grid.s, -s[1] * grid.s))
                who.append(name)
    if len(set(who)) < 2 or len(pos) < 8:
        raise Stop("too little still ground could be matched; check the ortho and the reference areas")
    x, y = np.array(pos).T
    z, o = np.zeros_like(x), np.ones_like(x)
    M = np.vstack([np.c_[x, -y, o, z], np.c_[y, x, z, o]])
    v = np.array(d).T.ravel()
    keep = np.ones(len(v), bool)
    for _ in range(10):
        p = np.linalg.lstsq(M[keep], v[keep], rcond=None)[0]
        r = v - M @ p
        keep = np.abs(r) < max(3 * 1.48 * np.median(np.abs(r)), .05)
    # patches inside one area share error, so count areas rather than patches when judging the fit
    sd = max(r[keep].std(), .03)
    cov = np.linalg.inv(M[keep].T @ M[keep]) * sd ** 2 * 4
    return p, cov, who


class Matcher:
    def __init__(self, grid, light, seen, m):
        self.g, self.im, self.seen, self.m = grid, light, seen, m
        self.half = int(round(m["patch_ft"] / 2 / grid.s))

    def wide(self, i, j, e, n):
        """First look, no expectation: strongest match over the full search distance."""
        g, got = self.g, []
        for de in (0, -10, 10):
            for dn in (0, -14, 14, -28, 28):
                s = match(self.im[i], self.im[j], *g.px(e + de, n + dn), self.half + 4,
                          int(round(self.m["search_ft"] / g.s)), seen=(self.seen[i], self.seen[j]))
                if s and s[2] > self.m["min_match"] and not s[3]:
                    got.append((s[0] * g.s, -s[1] * g.s, math.exp(-(de ** 2 + dn ** 2 / 4) / 200)))
        if len(got) < 4:
            return None
        got = np.array(got)
        near = np.hypot(got[:, None, 0] - got[None, :, 0], got[:, None, 1] - got[None, :, 1]) < .7
        score = near @ got[:, 2]
        k = score.argmax()
        if score[k] < .45 * got[:, 2].sum():
            return None
        return np.average(got[near[k], :2], axis=0, weights=got[near[k], 2])

    def vines(self, i, e, n):
        hits = [repeats(self.im[i], *self.g.px(e + a, n + b), int(round(12 / self.g.s)), int(round(11 / self.g.s)))
                for a in (-8, 0, 8) for b in (-12, 0, 12)]
        return sum(hits) >= 5        # a road edge alone gives up to 4 of the 9

    def close(self, i, j, e, n, guess):
        """Follow many small patches near the station and read the movement off a smooth surface."""
        g, got = self.g, []
        reach = int(round(2.5 / g.s))
        for de in np.arange(-21, 21.1, 3):
            for dn in np.arange(-80, 80.1, 4):
                s = match(self.im[i], self.im[j], *g.px(e + de, n + dn), self.half, reach,
                          (guess[0] / g.s, -guess[1] / g.s), (self.seen[i], self.seen[j]))
                if s and s[2] > self.m["min_match"] and not s[3]:
                    got.append((de, dn, s[0] * g.s, -s[1] * g.s))
        if len(got) < 25:
            return None
        q = np.array(got)
        x, y, d = q[:, 0], q[:, 1], q[:, 2:]
        w = np.exp(-.5 * (x / 9) ** 2 - .5 * (y / 40) ** 2)
        # best-supported sloping plane, judged near the station
        rng = np.random.default_rng(1)
        one = np.c_[np.ones_like(x), x, y]
        best, hold = -1, None
        for _ in range(400):
            t = rng.choice(len(x), 3, replace=False, p=w / w.sum())
            if abs(np.linalg.det(one[t])) < 40:
                continue
            c = np.linalg.solve(one[t], d[t])
            if np.abs(c[1:]).max() > .2:
                continue
            ok = np.hypot(*(d - one @ c).T) < .22
            sc = w[ok].sum()
            if sc > best:
                best, hold = sc, ok
        if hold is None:
            return None
        # then a gently curved surface through what agrees
        M = np.c_[one, x * x, x * y, y * y]
        ridge = np.diag([0, 0, 0, 1 / .002 ** 2, 1 / .0005 ** 2, 1 / .0003 ** 2]) * .06 ** 2
        for _ in range(6):
            W = w * hold
            N = M.T @ (M * W[:, None]) + ridge
            c = np.linalg.solve(N, M.T @ (d * W[:, None]))
            r = d - M @ c
            sd = max(1.48 * np.median(np.abs(r[hold])), .02)
            hold = np.hypot(*r.T) < max(3.5 * sd, .12)
        share = w[hold].sum() / w.sum()
        near = (hold & (np.hypot(x, y) < 15)).sum()
        if near < 4 or hold.sum() < 20 or share < .3:
            return None
        sd = np.sqrt((w[hold, None] * r[hold] ** 2).sum(0) / w[hold].sum())
        Ni = np.linalg.inv(N)
        lev = (Ni @ (M.T @ (M * (w * w * hold)[:, None])) @ Ni)[0, 0]
        overlap = (self.m["patch_ft"] / 3) * (self.m["patch_ft"] / 4)
        return c[0], np.sqrt(sd ** 2 * lev * overlap + MIN_SD ** 2)


# ------------------------------------------------------------------ stations

def measure_pair(mt, i, j, start, seed=None):
    """Movement of every station between flights i and j; start = where the station is in flight i."""
    n = len(start)
    vines = [mt.vines(i, *p) for p in start]
    if seed is None:
        seed = [None if vines[k] else mt.wide(i, j, *p) for k, p in enumerate(start)]
        have = [k for k in range(n) if seed[k] is not None]
        if len(have) < 2:
            raise Stop("almost nothing matched between two flights; check the ortho in the flight log")
        # one lone seed that disagrees with both sides is a false match
        for k in have[1:-1]:
            a, b = have[have.index(k) - 1], have[have.index(k) + 1]
            lo = np.minimum(seed[a], seed[b]) - 1.5
            hi = np.maximum(seed[a], seed[b]) + 1.5
            if ((seed[k] < lo) | (seed[k] > hi)).any():
                seed[k] = None
        have = [k for k in range(n) if seed[k] is not None]
        # vine rows and gaps: expect what the ground either side is doing
        seed = [seed[k] if seed[k] is not None else
                np.array([np.interp(k, have, [seed[h][c] for h in have]) for c in (0, 1)]) for k in range(n)]
    got = [mt.close(i, j, *start[k], seed[k]) if seed[k] is not None else None for k in range(n)]
    return got, vines


def infer(k, t, pairs):
    """Station k in interval t, from its other intervals scaled by how its neighbours moved in t."""
    others = [u for u in range(len(pairs)) if u != t and pairs[u][k] is not None and pairs[u][k][2] == "M"]
    others = sorted(others, key=lambda u: abs(u - t))[:2]
    if not others:
        return None

    def shape(s):
        if any(pairs[u][s] is None or pairs[u][s][2] != "M" for u in others):
            return None
        return sum(pairs[u][s][0] for u in others)

    def predict(s, skip):
        nb = [q for q in range(len(pairs[t])) if q not in skip and pairs[t][q] is not None and pairs[t][q][2] == "M"
              and shape(q) is not None and np.hypot(*shape(q)) > 1]
        nb = sorted(nb, key=lambda q: abs(q - s))[:8]
        if len(nb) < 4:
            return None
        ratio = [float(pairs[t][q][0] @ shape(q) / (shape(q) @ shape(q))) for q in nb]
        # straight-line trend of the ratio along the main
        c = np.polyfit(np.array(nb) - s, ratio, 1)
        return c[1] * shape(s)

    if shape(k) is None:
        return None
    gap = {q for q in range(len(pairs[t])) if pairs[t][q] is None or pairs[t][q][2] != "M"}
    p = predict(k, gap)
    if p is None:
        return None
    # how well would the same trick have done where the answer is known?
    err, noise = [], []
    for s in range(len(pairs[t])):
        if s in gap or abs(s - k) > 10 or shape(s) is None or np.hypot(*shape(s)) < 1:
            continue
        g = predict(s, gap | {s - 1, s, s + 1})
        if g is not None:
            err.append(g - pairs[t][s][0])
            noise.append(pairs[t][s][3])
    if len(err) < 4:
        return p, np.array([.2, .2])
    # the known answer has its own error, which is not the trick's fault
    sd = np.sqrt(np.maximum(np.mean(np.square(err), axis=0) - np.mean(np.square(noise), axis=0), .04 ** 2))
    return p, sd


# ------------------------------------------------------------------ segments

def length(p, q):
    return float(np.hypot(*(q - p)))


def days_until(p, q, vp, vq, L0, lim):
    """Days until the segment first reaches a limit, and which one (+1 lengthening, -1 shortening)."""
    t = np.arange(0, 3651, dtype=float)
    d = (q - p)[None, :] + t[:, None] * (vq - vp)[None, :]
    s = (np.hypot(d[:, 0], d[:, 1]) / L0 - 1) * 100
    for k in range(len(t)):
        side = 1 if s[k] >= lim["lengthening"] else -1 if -s[k] >= lim["shortening"] else 0
        if side:
            if k == 0:
                return 0., side
            edge = lim["lengthening"] if side > 0 else -lim["shortening"]
            return k - 1 + (edge - s[k - 1]) / (s[k] - s[k - 1]), side
    return None, 0


def run(data, out, cfg):
    m = cfg["matching"]
    name = cfg["files"]
    path = lambda f: f if os.path.isabs(f) else os.path.join(data, f)
    flights = read_flights(path(name["flight_log"]), data)
    sta, seg = read_stationing(path(name["stationing"]))
    areas = read_areas(path(name["reference_areas"]))
    not_used = cfg.get("reference_areas_not_used", {})
    used = {k: v for k, v in areas.items() if k not in not_used}
    if len(used) < 2:
        raise Stop("fewer than two reference areas are left to work from")
    log, checks = [], []
    say = log.append
    check = checks.append
    nf, ns = len(flights), len(sta)
    dates = [f["date"] for f in flights]
    say("Flights: " + ", ".join(f"{f['name']} {f['date']}" for f in flights))
    say("Reference areas used: " + ", ".join(used) + ". Not used: " +
        ("; ".join(f"{k} ({v})" for k, v in not_used.items()) or "none"))

    # --- orthos on one grid, fitted to the first flight
    raw = [open_ortho(f["file"]) for f in flights]
    a0, g0 = raw[0]
    s = float(m["work_pixel_ft"])
    grid = Grid(g0[0], g0[1], s, int(a0.shape[1] * g0[2] / s), int(a0.shape[0] * g0[3] / s))
    origin = np.mean([r[:-1].mean(0) for r in used.values()], axis=0)
    first, seen0 = resample(a0, g0, grid)
    light, seen = [even_light(first)], [seen0]
    covs = [np.zeros((4, 4))]
    say("\nFit of each ortho to the first, on the reference areas")
    for k in range(1, nf):
        plain, sn = resample(*raw[k], grid)
        p, cov, who = fit_to_first(light[0], even_light(plain), (seen0, sn), grid, used, origin, m)
        warped, sn = resample(*raw[k], grid, p, origin)
        light.append(even_light(warped))
        seen.append(sn)
        covs.append(cov)
        say(f"  {dates[k]}: shifted {p[2]:+.2f} ft E {p[3]:+.2f} ft N, turned {math.degrees(p[1]) * 60:+.1f} arc-min, "
            f"scale {p[0] * 1e6:+.0f} ppm; pixel {raw[k][1][2]:.4f} ft")
    mt = Matcher(grid, light, seen, m)

    def fit_sd(k, l, e, n):
        x, y = e - origin[0], n - origin[1]
        J = np.array([[x, -y, 1, 0], [y, x, 0, 1]])
        return np.sqrt(np.diag(J @ (covs[k] + covs[l]) @ J.T))

    say("\nMovement seen in each reference area, first flight to each later one (ft E, ft N; still ground = 0)")
    for k, ring in areas.items():
        row = []
        for j in range(1, nf):
            v = [match(light[0], light[j], *grid.px(e, n), int(8 / s), int(6 / s), seen=(seen[0], seen[j]))
                 for e, n in patches_in(ring, 8, 8)]
            v = np.array([(x[0] * s, -x[1] * s) for x in v if x and x[2] > m["min_match"] and not x[3]])
            if len(v) < 3:
                row.append("no match")
                if k in used:
                    check(f"reference area {k} could not be matched on {dates[j]}")
                continue
            v = np.median(v, axis=0)
            row.append(f"{v[0]:+.2f} {v[1]:+.2f}")
            if k in used and np.hypot(*v) > m["reference_tolerance_ft"]:
                check(f"reference area {k} is off by {np.hypot(*v):.2f} ft on {dates[j]}: it may have started to "
                      "move. If so add it to reference_areas_not_used in settings.json")
        say(f"  {k} {'used    ' if k in used else 'not used'}  " + "   ".join(row))

    # --- stations, interval by interval
    base = np.array([[x["e"], x["n"]] for x in sta])
    xs = {x["station"]: k for k, x in enumerate(sta)}
    ground = cfg.get("ground_changes", [])

    def rebuilt(k, i, j):
        for g in ground:
            if sta[k]["station"] in g["stations"] and dates[i] < day(g["to"]) and dates[j] > day(g["from"]):
                return g["reason"]
        return None

    pairs, notes, moved = [], [], np.zeros((ns, 2))
    vin = []
    for t in range(nf - 1):
        got, vines = measure_pair(mt, t, t + 1, base + moved)
        res, nt = [], []
        for k in range(ns):
            why = rebuilt(k, t, t + 1)
            if why or got[k] is None:
                res.append(None)
                nt.append(why or "ground hidden or changed between these flights")
            else:
                res.append((got[k][0], np.hypot(got[k][1], fit_sd(t, t + 1, *base[k])), "M", got[k][1]))
                nt.append("repeating vine rows: match nearest the surrounding ground used" if vines[k] else "")
        pairs.append(res)
        notes.append(nt)
        vin.append(vines)
        # where the next interval starts from (a missing station follows its neighbours for now)
        ok = [k for k in range(ns) if res[k] is not None]
        step = np.array([[np.interp(k, ok, [res[h][0][c] for h in ok]) for c in (0, 1)] for k in range(ns)])
        moved = moved + step
    for _ in range(2):
        for t in range(nf - 1):
            for k in range(ns):
                if pairs[t][k] is None:
                    g = infer(k, t, pairs)
                    if g:
                        pairs[t][k] = (g[0], np.hypot(g[1], fit_sd(t, t + 1, *base[k])), "I", g[1])
                        notes[t][k] += "; movement taken from its other flights and its neighbours"

    # --- first flight to latest, seen directly where possible
    L = nf - 1
    chain = [None] * ns
    for k in range(ns):
        if all(pairs[t][k] is not None for t in range(L)):
            chain[k] = (sum(pairs[t][k][0] for t in range(L)),
                        np.sqrt(sum(pairs[t][k][3] ** 2 for t in range(L))))
    whole, wnote, gaps = [None] * ns, [""] * ns, []
    if nf == 2:
        whole, wnote = pairs[0], notes[0]
    else:
        seeds = [c[0] if c else None for c in chain]
        direct, _ = measure_pair(mt, 0, L, base, seeds)
        for k in range(ns):
            fs = fit_sd(0, L, *base[k])
            why = rebuilt(k, 0, L)
            if direct[k] is not None and not why:
                gap = np.hypot(*(direct[k][0] - chain[k][0]))
                inferred = any(pairs[t][k][2] == "I" for t in range(L))
                if not inferred:
                    gaps.append(gap)
                if gap <= m["closure_tolerance_ft"] or inferred:
                    whole[k] = (direct[k][0], np.hypot(direct[k][1], fs), "M", direct[k][1])
                    wnote[k] = "repeating vine rows: match nearest the sum of the intervals used" if vin[0][k] else ""
                    continue
                why = f"direct match disagreed with the intervals by {gap:.1f} ft"
                check(f"station {sta[k]['station']}: {why}; the sum of the intervals was used")
            if chain[k]:
                whole[k] = (chain[k][0], np.hypot(chain[k][1], fs), "I", chain[k][1])
                wnote[k] = (why or "ground hidden or changed between these flights") + "; sum of the intervals"
            else:
                wnote[k] = why or "ground hidden or changed between these flights"

    os.makedirs(out, exist_ok=True)
    rows = []
    sets = [(t, t + 1, pairs[t], notes[t]) for t in range(L)] + ([(0, L, whole, wnote)] if nf > 2 else [])
    for i, j, res, nt in sets:
        for k in range(ns):
            head = [sta[k]["station"], dates[i].isoformat(), dates[j].isoformat()]
            if res[k] is None:
                rows.append(head + [""] * 5 + ["NODATA", nt[k]])
                continue
            e, n = (round(float(v), 2) + 0. for v in res[k][0])
            az = math.degrees(math.atan2(res[k][0][0], res[k][0][1])) % 360
            rows.append(head + [f"{e:.2f}", f"{n:.2f}", f"{np.hypot(*res[k][0]):.2f}", f"{round(az) % 360}",
                                f"{R95 * math.hypot(*res[k][1]) / math.sqrt(2):.2f}", "MEASURED" if res[k][2] == "M" else "INFERRED", nt[k]])
    write(out, "station_movement.csv", ["station", "from_date", "to_date", "dE_ft", "dN_ft", "mag_ft", "az_deg",
                                        "unc95_ft", "quality", "note"], rows)

    # --- segments
    changes = {}
    for c in cfg.get("pipe_changes", []):
        if day(c["in_service"]) <= dates[L]:
            for x in c["segments"]:
                changes[x] = c
    act, watch = cfg["status_days"]["act_within"], cfg["status_days"]["watch_within"]
    span = (dates[L] - dates[L - 1]).days
    srows = []
    for g in seg:
        a, b = xs[g["from"]], xs[g["to"]]
        ch = changes.get(g["segment"])
        mat = ch["material"] if ch else g["material"]
        if mat not in cfg["limits_pct"]:
            raise Stop(f"no limit in settings.json for material {mat} ({g['segment']})")
        lim = cfg["limits_pct"][mat]
        head = [g["segment"], g["from"], g["to"], mat]
        said = [ch["reason"] + ", counted from then"] if ch else []

        def position(k):
            """Where station k was when this pipe's count starts, where it is now, and the error between."""
            if not ch:
                return (base[k], base[k] + whole[k][0], whole[k][3], whole[k][2]) if whole[k] else None
            t0 = max(day(ch["in_service"]), dates[0])
            p, e, v, q = base[k].copy(), np.zeros(2), np.zeros(2), "M"
            for t in range(L):
                if pairs[t][k] is None:
                    return None
                after = min(max((dates[t + 1] - t0).days / (dates[t + 1] - dates[t]).days, 0.), 1.)
                p = p + (1 - after) * pairs[t][k][0]
                e = e + after * pairs[t][k][0]
                v += (after * pairs[t][k][3]) ** 2
                q = "I" if after > 0 and pairs[t][k][2] == "I" else q
            return p, p + e, np.sqrt(v), q

        pa, pb, va, vb = position(a), position(b), pairs[L - 1][a], pairs[L - 1][b]
        if pa is None or pb is None or va is None or vb is None:
            miss = [sta[k]["station"] for k, p, v in ((a, pa, va), (b, pb, vb)) if p is None or v is None]
            srows.append(head + ["", "", "", "", "", "UNRESOLVED", "; ".join(said + [
                f"no movement at {' and '.join(miss)}; survey those stations by GNSS now and at the next flight"])])
            continue
        L0, L1 = length(pa[0], pb[0]), length(pa[1], pb[1])
        el = L1 - L0
        ax = (pb[1] - pa[1]) / L1
        along = lambda sa, sb: 1.96 * math.sqrt(((ax * sa) ** 2 + (ax * sb) ** 2).sum())
        unc = along(pa[2], pb[2])           # only error along the pipe changes its length
        if ch:                              # movement may not be even in the interval the pipe was laid in
            for t in range(L):
                f = (dates[t + 1] - day(ch["in_service"])).days / (dates[t + 1] - dates[t]).days
                if 0 < f < 1:
                    unc = math.hypot(unc, .3 * f * (1 - f) * float(ax @ (pairs[t][b][0] - pairs[t][a][0])))
        v1, v2 = va[0] / span, vb[0] / span
        days, side = days_until(pa[1], pb[1], v1, v2, L0, lim)
        strain = 100 * el / L0
        if not side:
            side = 1 if el >= 0 else -1
        limit = lim["lengthening"] if side > 0 else lim["shortening"]
        last = L1 - length(pa[1] - va[0], pb[1] - vb[0])        # change in the latest interval
        last_unc = along(va[3], vb[3])
        still = abs(el) <= unc
        if still and abs(last) <= last_unc:                     # not measurably going anywhere
            days, side = None, 1 if el >= 0 else -1
            limit = lim["lengthening"] if side > 0 else lim["shortening"]
        status = ("ACT" if days is not None and days <= act else
                  "WATCH" if days is not None and days <= watch else "OK")
        if still:
            status = "OK"
        way = "lengthening" if side > 0 else "shortening"

        def nudged(k):
            """Days again, with the ends moved and the rate changed by their 95% error; k=+1 sooner, -1 later."""
            move, rate = ax * unc * side * k, ax * last_unc / span * side * k
            got = [days_until(pa[1], pb[1] + move, v1, v2, L0, lim), days_until(pa[1], pb[1], v1, v2 + rate, L0, lim)]
            got = [x if sd_ == side else None for x, sd_ in got]
            if None in got:
                return None
            return max(0., days + k * -1 * math.hypot(got[0] - days, got[1] - days))

        room = [lim["lengthening"] / 100 * L0, lim["shortening"] / 100 * L0]
        if still and unc >= min(room):      # the error is as big as the limit: no call either way
            status, days = "UNRESOLVED", None
            said.append("error is as large as the limit; GNSS on both ends now and at the next flight would settle it")
        elif still:
            said.append("no change that can be told from zero")
            if el + unc >= room[0] or unc - el >= room[1]:
                said.append("close enough to its limit to be worth a GNSS check at both ends")
        elif days == 0:
            said.append(f"{way}; past the limit")
        elif days is not None and days <= watch:
            lo, hi = nudged(1), nudged(-1)
            said.append(f"{way}; likely range {'0' if lo is None else format(lo, '.0f')} to "
                        + ("no set date" if hi is None else f"{hi:.0f} days"))
        elif days is not None:
            said.append(way if (el >= 0) == (side > 0) else
                        f"{'lengthened' if el >= 0 else 'shortened'} so far, {way} in the latest interval")
            lo = nudged(1)
            if lo is not None and lo <= watch:
                said.append(f"could be as soon as {lo:.0f} days")
        if "I" in (pa[3], pb[3]):
            said.append("part inferred across regraded ground")
        if g["segment"] in cfg.get("segment_notes", {}):
            said.append(cfg["segment_notes"][g["segment"]])
        srows.append(head + [f"{round(el, 2) + 0.:.2f}", f"{unc:.2f}", f"{round(strain, 2) + 0.:.2f}", f"{limit:.1f}",
                             "" if days is None else f"{days:.0f}", status, "; ".join(said)])
    write(out, "segment_status.csv", ["segment", "from_sta", "to_sta", "material", "elong_ft", "unc95_ft",
                                      "strain_pct", "limit_pct", "days_to_limit", "status", "note"], srows)

    # --- checks
    say("\nStations")
    for i, j, res, _ in sets:
        c = [sum(1 for r in res if r is not None and r[2] == q) for q in "MI"]
        say(f"  {dates[i]} to {dates[j]}: {c[0]} measured, {c[1]} inferred, {ns - sum(c)} no data")
    if gaps:
        say(f"  First-to-latest seen directly, against the sum of the intervals: typically {np.median(gaps):.2f} ft "
            f"apart, worst {max(gaps):.2f} ft")
    mon = path(name["monuments"]) if name.get("monuments") else None
    if mon and os.path.isfile(mon):
        monuments(mon, cfg, mt, dates, sets, say, check, fit_sd, pairs, base)
    say("\nSegments: " + ", ".join(f"{sum(r[9] == q for r in srows)} {q}"
                                     for q in ("ACT", "WATCH", "OK", "UNRESOLVED")))
    for r in srows:
        if r[9] in ("ACT", "WATCH", "UNRESOLVED"):
            say(f"  {r[9]:10} {r[0]} {r[1]}-{r[2]} {r[3]:5} {r[6]:>5}% of {r[7]}%, {r[8] or '-'} days; {r[10]}")
    text = ("RUN CHECK\n" + ("\n".join("CHECK  " + c for c in checks) if checks else "No problems found with the images, reference areas or monuments.") +
            "\n\n" + "\n".join(log) + "\n")
    with open(os.path.join(out, "run_check.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


def monuments(path, cfg, mt, dates, sets, say, check, fit_sd, pairs, base):
    """Independent check: the survey crew's monuments against the imagery at the same spots."""
    say("\nMonuments: movement by GNSS, read to the flight dates, against the imagery at the same spot (ft E, ft N)")
    worst = []
    pts = read_monuments(path, cfg.get("monument_resets", {}))
    o = [d.toordinal() for d in dates]
    for i, j, res, _ in sets:
        for k, runs in pts.items():
            g = next((r for r in runs if len(r) > 1 and r[0, 0] - 10 <= o[i] and o[j] <= r[-1, 0] + 10), None)
            if g is None:
                continue

            def at(t):
                return np.array([np.interp(t, g[:, 0], g[:, c]) for c in (1, 2)])

            move = at(o[j]) - at(o[i])
            s = mt.close(i, j, *at(o[i]), move)
            if s is None:
                say(f"  {dates[i]} to {dates[j]}  {k}: GNSS {move[0]:+.2f} {move[1]:+.2f}, imagery cannot see it")
                continue
            diff = np.hypot(*(s[0] - move))
            worst.append(diff)
            say(f"  {dates[i]} to {dates[j]}  {k}: GNSS {move[0]:+.2f} {move[1]:+.2f}, imagery {s[0][0]:+.2f} "
                f"{s[0][1]:+.2f}, apart {diff:.2f}")
            if diff > .35:
                check(f"monument {k}, {dates[i]} to {dates[j]}: GNSS and imagery are {diff:.2f} ft apart")
    if worst:
        say(f"  Typically {np.median(worst):.2f} ft apart, worst {max(worst):.2f} ft, {len(worst)} comparisons")


def write(out, name, head, rows):
    f = os.path.join(out, name)
    try:
        with open(f, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(head)
            w.writerows(rows)
    except PermissionError:
        raise Stop(f"{f} is open in another program; close it and run again")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Ground movement along the Cordero Canyon main (PI-TN-031 rev C tables).")
    ap.add_argument("--data", default=".", help="folder with the orthos, flight log, stationing and reference areas")
    ap.add_argument("--out", default=".", help="folder to write the tables to")
    ap.add_argument("--settings", default=os.path.join(here, "settings.json"))
    a = ap.parse_args()
    try:
        with open(a.settings, encoding="utf-8-sig") as fh:
            cfg = json.load(fh)
        run(a.data, a.out, cfg)
    except json.JSONDecodeError as e:
        sys.exit(f"STOPPED: settings.json has a typing mistake at line {e.lineno}: {e.msg}")
    except (Stop, FileNotFoundError) as e:
        sys.exit(f"STOPPED: {e}")


if __name__ == "__main__":
    main()
```

## Cordero\_note\_to\_Evelyn.docx

[Open the file](output/Cordero_note_to_Evelyn.docx) · Word document, 103 KB

To: Evelyn Tanaka 12 November 2026 Based on drone flights 4 August to 5 November 2026

**Two places need a crew before the next flight on 3 December.** The squeezed stretch at Sta 19+60 to 20+20 is partly past our limit already and should have a crew this week. The pulled stretch at Sta 12+70 to 13+00 should have one by 20 November. Both lie between BV-112 and PRV-9, the length shut and bypassed in September, so one shutdown could cover both.

[TABLE]

The other 35 segments are OK under the PI-TN-031 rules. **Please also have PRV-9 looked at this week**, for the reason below.

##### What the ground is doing

(picture: Feet of ground movement at each station since 4 August, with crew and watch stretches shaded)

West of 12+89 nothing is moving. East of it the hillside is sliding south, by 6 ft at 13+00 and 11 ft between 15+70 and 17+20. It is now going about 1.6 inches a day at its fastest, up from 1.4 in August. The pipe is pulled or squeezed where fast ground meets slower ground.

**The slide is wider than our map.** From 20+50 to PRV-9 the ground has gone 1.5 ft south, though the 2024 map calls that side still. If the PRV-9 vault is not moving with it, the pipe is being pushed sideways at the vault wall, where the seal already weeps (WO 26-0809). Survey the vault now rather than waiting for seal parts.

##### How far you can lean on these numbers

**Movement: firmly.** It matches the survey crew’s monuments to within 0.13 ft in all 22 comparisons. **Which places are in trouble: firmly**, except that 19+90 to 20+20 is close to the line between Crew and Watch. **Dates: as a guide.** They assume the last month’s pace holds, and a wet spell could shorten them.

The regraded ground at 17+20 to 18+10 could not be followed from September to October, so I estimated that month from its neighbours. Two OK stretches are near enough to their limits to merit a survey shot at each end: 16+90 to 17+20 and 20+20 to 20+50. Pulled and squeezed figures are good to about 0.3% of length. Stretch from before 4 August is not counted, and they are averages over 30 ft, so the strain right at a tear is worse. Take the limits seriously: by these figures the old pipe that broke near 17+62 in September was at about 1.5%, right at its limit.

## run\_check.txt

[Open the file](output/run_check.txt) · text, 4 KB

```
RUN CHECK
No problems found with the images, reference areas or monuments.

Flights: CS-05 2026-08-04, CS-06 2026-09-02, CS-07 2026-10-06, CS-08 2026-11-05
Reference areas used: RA-1, RA-2, RA-3. Not used: RA-4 (ground is moving: monument GM-6 beside it moved 1.8 ft south, 27 Jul to 9 Nov 2026); RA-5 (ground is moving: goes south with RA-4, RA-6 and GM-6; limit drawn Feb 2024 is out of date); RA-6 (ground is moving: goes south with RA-4, RA-5 and GM-6; limit drawn Feb 2024 is out of date)

Fit of each ortho to the first, on the reference areas
  2026-09-02: shifted +0.73 ft E -0.28 ft N, turned -1.5 arc-min, scale +110 ppm; pixel 0.5000 ft
  2026-10-06: shifted -0.86 ft E +0.40 ft N, turned +1.4 arc-min, scale -206 ppm; pixel 0.5000 ft
  2026-11-05: shifted +0.29 ft E +1.29 ft N, turned -2.5 arc-min, scale +219 ppm; pixel 0.4921 ft

Movement seen in each reference area, first flight to each later one (ft E, ft N; still ground = 0)
  RA-1 used      -0.02 +0.01   +0.02 +0.01   +0.00 -0.01
  RA-2 used      +0.02 -0.01   +0.00 -0.02   +0.01 -0.03
  RA-3 used      -0.00 -0.02   -0.02 -0.00   -0.02 +0.01
  RA-4 not used  -0.04 -0.43   +0.09 -1.00   -0.05 -1.47
  RA-5 not used  -0.09 -0.45   -0.06 -0.95   -0.10 -1.48
  RA-6 not used  -0.08 -0.55   +0.05 -1.31   -0.11 -1.85

Stations
  2026-08-04 to 2026-09-02: 41 measured, 0 inferred, 0 no data
  2026-09-02 to 2026-10-06: 37 measured, 4 inferred, 0 no data
  2026-10-06 to 2026-11-05: 41 measured, 0 inferred, 0 no data
  2026-08-04 to 2026-11-05: 37 measured, 4 inferred, 0 no data
  First-to-latest seen directly, against the sum of the intervals: typically 0.03 ft apart, worst 0.06 ft

Monuments: movement by GNSS, read to the flight dates, against the imagery at the same spot (ft E, ft N)
  2026-08-04 to 2026-09-02  GM-1: GNSS -0.01 -0.01, imagery -0.01 -0.01, apart 0.00
  2026-08-04 to 2026-09-02  GM-2: GNSS +0.01 +0.01, imagery +0.01 -0.02, apart 0.02
  2026-08-04 to 2026-09-02  GM-3: GNSS -0.10 -2.61, imagery -0.09 -2.65, apart 0.04
  2026-08-04 to 2026-09-02  GM-4: GNSS -0.21 -2.77, imagery -0.21 -2.80, apart 0.03
  2026-08-04 to 2026-09-02  GM-5: GNSS -0.15 -2.28, imagery -0.16 -2.17, apart 0.10
  2026-08-04 to 2026-09-02  GM-6: GNSS -0.05 -0.48, imagery -0.05 -0.44, apart 0.04
  2026-09-02 to 2026-10-06  GM-1: GNSS +0.01 +0.03, imagery +0.01 +0.02, apart 0.01
  2026-09-02 to 2026-10-06  GM-2: GNSS -0.03 +0.01, imagery -0.02 +0.05, apart 0.04
  2026-09-02 to 2026-10-06  GM-3: GNSS -0.07 -3.00, imagery -0.07 -2.87, apart 0.13
  2026-09-02 to 2026-10-06  GM-5: GNSS -0.16 -2.58, imagery -0.08 -2.52, apart 0.10
  2026-09-02 to 2026-10-06  GM-6: GNSS -0.00 -0.54, imagery +0.06 -0.51, apart 0.07
  2026-10-06 to 2026-11-05  GM-1: GNSS +0.01 -0.01, imagery -0.01 -0.01, apart 0.02
  2026-10-06 to 2026-11-05  GM-2: GNSS -0.02 -0.01, imagery -0.02 -0.04, apart 0.03
  2026-10-06 to 2026-11-05  GM-3: GNSS -0.11 -2.97, imagery -0.10 -3.03, apart 0.06
  2026-10-06 to 2026-11-05  GM-4: GNSS -0.22 -3.16, imagery -0.25 -3.16, apart 0.03
  2026-10-06 to 2026-11-05  GM-5: GNSS -0.21 -2.57, imagery -0.23 -2.59, apart 0.03
  2026-10-06 to 2026-11-05  GM-6: GNSS -0.06 -0.56, imagery -0.11 -0.53, apart 0.06
  2026-08-04 to 2026-11-05  GM-1: GNSS +0.00 +0.02, imagery -0.01 -0.02, apart 0.04
  2026-08-04 to 2026-11-05  GM-2: GNSS -0.05 +0.00, imagery -0.02 -0.00, apart 0.03
  2026-08-04 to 2026-11-05  GM-3: GNSS -0.28 -8.58, imagery -0.29 -8.57, apart 0.02
  2026-08-04 to 2026-11-05  GM-5: GNSS -0.52 -7.43, imagery -0.53 -7.39, apart 0.04
  2026-08-04 to 2026-11-05  GM-6: GNSS -0.11 -1.57, imagery -0.07 -1.47, apart 0.10
  Typically 0.04 ft apart, worst 0.13 ft, 22 comparisons

Segments: 3 ACT, 3 WATCH, 34 OK, 0 UNRESOLVED
  ACT        S10 12+70-13+00 HDPE   1.93% of 3.0%, 22 days; lengthening; likely range 16 to 29 days
  WATCH      S25 17+20-17+50 HDPE   1.33% of 3.0%, 50 days; new HDPE laid 24 Sep 2026 (WO 26-0781), counted from then; lengthening; likely range 35 to 72 days; part inferred across regraded ground
  WATCH      S26 17+50-17+80 HDPE   1.35% of 3.0%, 49 days; new HDPE laid 24 Sep 2026 (WO 26-0781), counted from then; lengthening; likely range 34 to 69 days; part inferred across regraded ground
  WATCH      S32 19+30-19+60 HDPE  -1.29% of 2.0%, 45 days; shortening; likely range 19 to 155 days
  ACT        S33 19+60-19+90 HDPE  -2.29% of 2.0%, 0 days; shortening; past the limit
  ACT        S34 19+90-20+20 HDPE  -1.49% of 2.0%, 27 days; shortening; likely range 9 to 59 days
```

## segment\_status.csv

[Open the file](output/segment_status.csv) · CSV table, 4 KB

| segment | from\_sta | to\_sta | material | elong\_ft | unc95\_ft | strain\_pct | limit\_pct | days\_to\_limit | status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | 10+00 | 10+30 | WSP | 0.00 | 0.08 | 0.00 | 0.5 |   | OK | no change that can be told from zero |
| S02 | 10+30 | 10+60 | WSP | 0.03 | 0.08 | 0.09 | 0.5 |   | OK | no change that can be told from zero |
| S03 | 10+60 | 10+90 | WSP | -0.02 | 0.08 | -0.05 | 0.5 |   | OK | no change that can be told from zero |
| S04 | 10+90 | 11+20 | WSP | 0.03 | 0.08 | 0.09 | 0.5 |   | OK | no change that can be told from zero |
| S05 | 11+20 | 11+50 | WSP | -0.01 | 0.08 | -0.03 | 0.5 |   | OK | no change that can be told from zero |
| S06 | 11+50 | 11+80 | WSP | -0.03 | 0.08 | -0.10 | 0.5 |   | OK | no change that can be told from zero |
| S07 | 11+80 | 12+10 | WSP | 0.01 | 0.08 | 0.02 | 0.5 |   | OK | no change that can be told from zero |
| S08 | 12+10 | 12+40 | HDPE | 0.04 | 0.08 | 0.12 | 3.0 |   | OK | no change that can be told from zero |
| S09 | 12+40 | 12+70 | HDPE | -0.03 | 0.08 | -0.10 | 2.0 |   | OK | no change that can be told from zero |
| S10 | 12+70 | 13+00 | HDPE | 0.58 | 0.08 | 1.93 | 3.0 | 22 | ACT | lengthening; likely range 16 to 29 days |
| S11 | 13+00 | 13+30 | HDPE | -0.06 | 0.09 | -0.20 | 2.0 |   | OK | no change that can be told from zero |
| S12 | 13+30 | 13+60 | HDPE | 0.05 | 0.10 | 0.17 | 3.0 |   | OK | no change that can be told from zero |
| S13 | 13+60 | 13+90 | HDPE | 0.03 | 0.13 | 0.09 | 3.0 |   | OK | no change that can be told from zero |
| S14 | 13+90 | 14+20 | RJDIP | -0.13 | 0.13 | -0.45 | 1.5 | 553 | OK | shortened so far, lengthening in the latest interval |
| S15 | 14+20 | 14+50 | RJDIP | -0.05 | 0.09 | -0.17 | 1.0 |   | OK | no change that can be told from zero |
| S16 | 14+50 | 14+80 | RJDIP | -0.03 | 0.08 | -0.11 | 1.0 |   | OK | no change that can be told from zero |
| S17 | 14+80 | 15+10 | RJDIP | 0.00 | 0.10 | 0.01 | 1.5 |   | OK | no change that can be told from zero |
| S18 | 15+10 | 15+40 | RJDIP | -0.02 | 0.14 | -0.06 | 1.0 |   | OK | no change that can be told from zero |
| S19 | 15+40 | 15+70 | RJDIP | -0.13 | 0.16 | -0.42 | 1.0 |   | OK | no change that can be told from zero |
| S20 | 15+70 | 16+00 | RJDIP | 0.00 | 0.16 | 0.01 | 1.5 |   | OK | no change that can be told from zero |
| S21 | 16+00 | 16+30 | RJDIP | -0.09 | 0.14 | -0.32 | 1.0 |   | OK | no change that can be told from zero |
| S22 | 16+30 | 16+60 | RJDIP | 0.10 | 0.11 | 0.34 | 1.5 |   | OK | no change that can be told from zero |
| S23 | 16+60 | 16+90 | RJDIP | -0.07 | 0.08 | -0.22 | 1.0 |   | OK | no change that can be told from zero |
| S24 | 16+90 | 17+20 | RJDIP | -0.15 | 0.16 | -0.49 | 1.0 |   | OK | no change that can be told from zero; close enough to its limit to be worth a GNSS check at both ends; part inferred across regraded ground |
| S25 | 17+20 | 17+50 | HDPE | 0.41 | 0.10 | 1.33 | 3.0 | 50 | WATCH | new HDPE laid 24 Sep 2026 (WO 26-0781), counted from then; lengthening; likely range 35 to 72 days; part inferred across regraded ground |
| S26 | 17+50 | 17+80 | HDPE | 0.41 | 0.10 | 1.35 | 3.0 | 49 | WATCH | new HDPE laid 24 Sep 2026 (WO 26-0781), counted from then; lengthening; likely range 34 to 69 days; part inferred across regraded ground |
| S27 | 17+80 | 18+10 | RJDIP | 0.07 | 0.20 | 0.23 | 1.5 |   | OK | no change that can be told from zero; part inferred across regraded ground |
| S28 | 18+10 | 18+40 | RJDIP | 0.03 | 0.15 | 0.09 | 1.5 |   | OK | no change that can be told from zero; part inferred across regraded ground |
| S29 | 18+40 | 18+70 | RJDIP | 0.00 | 0.09 | -0.01 | 1.0 |   | OK | no change that can be told from zero |
| S30 | 18+70 | 19+00 | RJDIP | 0.07 | 0.09 | 0.25 | 1.5 |   | OK | no change that can be told from zero |
| S31 | 19+00 | 19+30 | RJDIP | 0.01 | 0.09 | 0.03 | 1.5 |   | OK | no change that can be told from zero |
| S32 | 19+30 | 19+60 | HDPE | -0.39 | 0.09 | -1.29 | 2.0 | 45 | WATCH | shortening; likely range 19 to 155 days |
| S33 | 19+60 | 19+90 | HDPE | -0.68 | 0.09 | -2.29 | 2.0 | 0 | ACT | shortening; past the limit |
| S34 | 19+90 | 20+20 | HDPE | -0.45 | 0.09 | -1.49 | 2.0 | 27 | ACT | shortening; likely range 9 to 59 days |
| S35 | 20+20 | 20+50 | WSP | 0.06 | 0.08 | 0.22 | 0.5 |   | OK | no change that can be told from zero; close enough to its limit to be worth a GNSS check at both ends |
| S36 | 20+50 | 20+80 | WSP | -0.04 | 0.08 | -0.13 | 0.5 |   | OK | no change that can be told from zero |
| S37 | 20+80 | 21+10 | WSP | 0.00 | 0.08 | 0.00 | 0.5 |   | OK | no change that can be told from zero |
| S38 | 21+10 | 21+40 | WSP | -0.01 | 0.09 | -0.02 | 0.5 |   | OK | no change that can be told from zero |
| S39 | 21+40 | 21+70 | WSP | 0.00 | 0.08 | 0.01 | 0.5 |   | OK | no change that can be told from zero |
| S40 | 21+70 | 22+00 | WSP | -0.01 | 0.08 | -0.04 | 0.5 |   | OK | no change that can be told from zero; assumes PRV-9 vault moves with the ground; survey the vault (weep at west wall, WO 26-0809) |

## settings.json

[Open the file](output/settings.json) · JSON data, 2 KB

```
{
  "_about": "Settings for cordero_movement.py. Everything here is plain text; edit with Notepad. Lines starting with _ are comments.",

  "files": {
    "flight_log": "flight_log.csv",
    "stationing": "main_stationing.xlsx",
    "reference_areas": "reference_areas.geojson",
    "monuments": "monuments_gnss.csv"
  },

  "_reference_areas_not_used": "Areas that must NOT be treated as still ground, with the reason. Every run re-checks the areas that are used.",
  "reference_areas_not_used": {
    "RA-4": "ground is moving: monument GM-6 beside it moved 1.8 ft south, 27 Jul to 9 Nov 2026",
    "RA-5": "ground is moving: goes south with RA-4, RA-6 and GM-6; limit drawn Feb 2024 is out of date",
    "RA-6": "ground is moving: goes south with RA-4, RA-5 and GM-6; limit drawn Feb 2024 is out of date"
  },

  "_pipe_changes": "Pipe replaced since the stationing sheet was issued. Stretch is counted from in_service.",
  "pipe_changes": [
    {
      "segments": ["S25", "S26"],
      "material": "HDPE",
      "in_service": "2026-09-24",
      "reason": "new HDPE laid 24 Sep 2026 (WO 26-0781)"
    }
  ],

  "_ground_changes": "Places where the surface itself was rebuilt, so before/after photos cannot be matched there.",
  "ground_changes": [
    {
      "stations": ["17+20", "17+50", "17+80", "18+10"],
      "from": "2026-09-21",
      "to": "2026-09-25",
      "reason": "surface stripped and regraded 23-25 Sep (WO 26-0781A)"
    }
  ],

  "_monument_resets": "Monuments re-set at a new spot. No movement is computed across the reset.",
  "monument_resets": { "GM-4": "2026-09-25" },

  "_segment_notes": "Standing remarks added to the note column of segment_status.csv.",
  "segment_notes": {
    "S40": "assumes PRV-9 vault moves with the ground; survey the vault (weep at west wall, WO 26-0809)"
  },

  "_limits_pct": "PI-TN-031 rev C, section 4",
  "limits_pct": {
    "WSP":   { "lengthening": 0.5, "shortening": 0.5 },
    "RJDIP": { "lengthening": 1.5, "shortening": 1.0 },
    "HDPE":  { "lengthening": 3.0, "shortening": 2.0 }
  },

  "_status_days": "PI-TN-031 rev C, section 5",
  "status_days": { "act_within": 30, "watch_within": 90 },

  "_matching": "Image matching. These should not need changing. Raise search_ft if flights are more than about 3 months apart.",
  "matching": {
    "work_pixel_ft": 0.5,
    "patch_ft": 10.0,
    "search_ft": 12.0,
    "min_match": 0.6,
    "reference_tolerance_ft": 0.15,
    "closure_tolerance_ft": 0.35
  }
}
```

## station\_movement.csv

[Open the file](output/station_movement.csv) · CSV table, 12 KB

| station | from\_date | to\_date | dE\_ft | dN\_ft | mag\_ft | az\_deg | unc95\_ft | quality | note |
|---|---|---|---|---|---|---|---|---|---|
| 10+00 | 2026-08-04 | 2026-09-02 | 0.00 | 0.00 | 0.00 | 155 | 0.07 | MEASURED |   |
| 10+30 | 2026-08-04 | 2026-09-02 | -0.03 | -0.03 | 0.04 | 217 | 0.07 | MEASURED |   |
| 10+60 | 2026-08-04 | 2026-09-02 | 0.03 | 0.01 | 0.04 | 77 | 0.07 | MEASURED |   |
| 10+90 | 2026-08-04 | 2026-09-02 | -0.02 | 0.03 | 0.04 | 330 | 0.07 | MEASURED |   |
| 11+20 | 2026-08-04 | 2026-09-02 | 0.00 | 0.00 | 0.00 | 245 | 0.07 | MEASURED |   |
| 11+50 | 2026-08-04 | 2026-09-02 | -0.01 | 0.00 | 0.01 | 282 | 0.07 | MEASURED |   |
| 11+80 | 2026-08-04 | 2026-09-02 | -0.01 | -0.01 | 0.01 | 229 | 0.07 | MEASURED |   |
| 12+10 | 2026-08-04 | 2026-09-02 | -0.01 | 0.00 | 0.01 | 243 | 0.07 | MEASURED |   |
| 12+40 | 2026-08-04 | 2026-09-02 | 0.00 | 0.00 | 0.01 | 325 | 0.07 | MEASURED |   |
| 12+70 | 2026-08-04 | 2026-09-02 | -0.02 | 0.00 | 0.02 | 278 | 0.07 | MEASURED |   |
| 13+00 | 2026-08-04 | 2026-09-02 | -0.04 | -1.83 | 1.83 | 181 | 0.08 | MEASURED |   |
| 13+30 | 2026-08-04 | 2026-09-02 | -0.05 | -1.92 | 1.92 | 182 | 0.08 | MEASURED |   |
| 13+60 | 2026-08-04 | 2026-09-02 | -0.08 | -2.05 | 2.05 | 182 | 0.08 | MEASURED |   |
| 13+90 | 2026-08-04 | 2026-09-02 | -0.03 | -2.31 | 2.31 | 181 | 0.09 | MEASURED |   |
| 14+20 | 2026-08-04 | 2026-09-02 | -0.05 | -2.56 | 2.56 | 181 | 0.07 | MEASURED |   |
| 14+50 | 2026-08-04 | 2026-09-02 | -0.10 | -2.83 | 2.83 | 182 | 0.07 | MEASURED |   |
| 14+80 | 2026-08-04 | 2026-09-02 | -0.17 | -3.03 | 3.04 | 183 | 0.08 | MEASURED |   |
| 15+10 | 2026-08-04 | 2026-09-02 | -0.14 | -3.23 | 3.23 | 183 | 0.11 | MEASURED | repeating vine rows: match nearest the surrounding ground used |
| 15+40 | 2026-08-04 | 2026-09-02 | -0.18 | -3.25 | 3.25 | 183 | 0.12 | MEASURED | repeating vine rows: match nearest the surrounding ground used |
| 15+70 | 2026-08-04 | 2026-09-02 | -0.23 | -3.39 | 3.40 | 184 | 0.11 | MEASURED | repeating vine rows: match nearest the surrounding ground used |
| 16+00 | 2026-08-04 | 2026-09-02 | -0.25 | -3.40 | 3.41 | 184 | 0.12 | MEASURED | repeating vine rows: match nearest the surrounding ground used |
| 16+30 | 2026-08-04 | 2026-09-02 | -0.24 | -3.43 | 3.44 | 184 | 0.10 | MEASURED | repeating vine rows: match nearest the surrounding ground used |
| 16+60 | 2026-08-04 | 2026-09-02 | -0.23 | -3.42 | 3.43 | 184 | 0.08 | MEASURED |   |
| 16+90 | 2026-08-04 | 2026-09-02 | -0.24 | -3.45 | 3.46 | 184 | 0.08 | MEASURED |   |
| 17+20 | 2026-08-04 | 2026-09-02 | -0.24 | -3.34 | 3.34 | 184 | 0.08 | MEASURED |   |
| 17+50 | 2026-08-04 | 2026-09-02 | -0.23 | -2.94 | 2.95 | 185 | 0.08 | MEASURED |   |
| 17+80 | 2026-08-04 | 2026-09-02 | -0.19 | -2.56 | 2.57 | 184 | 0.08 | MEASURED |   |
| 18+10 | 2026-08-04 | 2026-09-02 | -0.18 | -2.37 | 2.37 | 184 | 0.09 | MEASURED |   |
| 18+40 | 2026-08-04 | 2026-09-02 | -0.16 | -2.29 | 2.29 | 184 | 0.09 | MEASURED |   |
| 18+70 | 2026-08-04 | 2026-09-02 | -0.21 | -2.16 | 2.17 | 185 | 0.09 | MEASURED |   |
| 19+00 | 2026-08-04 | 2026-09-02 | -0.11 | -2.05 | 2.05 | 183 | 0.09 | MEASURED |   |
| 19+30 | 2026-08-04 | 2026-09-02 | -0.14 | -1.92 | 1.93 | 184 | 0.09 | MEASURED |   |
| 19+60 | 2026-08-04 | 2026-09-02 | -0.16 | -1.55 | 1.56 | 186 | 0.09 | MEASURED |   |
| 19+90 | 2026-08-04 | 2026-09-02 | -0.07 | -0.83 | 0.83 | 185 | 0.09 | MEASURED |   |
| 20+20 | 2026-08-04 | 2026-09-02 | -0.09 | -0.53 | 0.54 | 189 | 0.09 | MEASURED |   |
| 20+50 | 2026-08-04 | 2026-09-02 | -0.05 | -0.47 | 0.48 | 187 | 0.09 | MEASURED |   |
| 20+80 | 2026-08-04 | 2026-09-02 | -0.06 | -0.45 | 0.45 | 188 | 0.09 | MEASURED |   |
| 21+10 | 2026-08-04 | 2026-09-02 | -0.08 | -0.45 | 0.45 | 190 | 0.09 | MEASURED |   |
| 21+40 | 2026-08-04 | 2026-09-02 | -0.08 | -0.46 | 0.47 | 190 | 0.10 | MEASURED |   |
| 21+70 | 2026-08-04 | 2026-09-02 | -0.08 | -0.48 | 0.49 | 189 | 0.10 | MEASURED |   |
| 22+00 | 2026-08-04 | 2026-09-02 | -0.07 | -0.46 | 0.46 | 189 | 0.10 | MEASURED |   |
| 10+00 | 2026-09-02 | 2026-10-06 | -0.04 | 0.02 | 0.04 | 296 | 0.08 | MEASURED |   |
| 10+30 | 2026-09-02 | 2026-10-06 | 0.01 | 0.04 | 0.04 | 16 | 0.08 | MEASURED |   |
| 10+60 | 2026-09-02 | 2026-10-06 | -0.04 | -0.01 | 0.04 | 256 | 0.08 | MEASURED |   |
| 10+90 | 2026-09-02 | 2026-10-06 | 0.00 | 0.00 | 0.00 | 63 | 0.08 | MEASURED |   |
| 11+20 | 2026-09-02 | 2026-10-06 | 0.01 | 0.03 | 0.03 | 22 | 0.08 | MEASURED |   |
| 11+50 | 2026-09-02 | 2026-10-06 | 0.00 | 0.02 | 0.02 | 12 | 0.08 | MEASURED |   |
| 11+80 | 2026-09-02 | 2026-10-06 | -0.03 | 0.01 | 0.03 | 285 | 0.08 | MEASURED |   |
| 12+10 | 2026-09-02 | 2026-10-06 | -0.02 | 0.03 | 0.04 | 324 | 0.08 | MEASURED |   |
| 12+40 | 2026-09-02 | 2026-10-06 | -0.01 | 0.02 | 0.02 | 342 | 0.09 | MEASURED |   |
| 12+70 | 2026-09-02 | 2026-10-06 | 0.01 | 0.01 | 0.02 | 50 | 0.08 | MEASURED |   |
| 13+00 | 2026-09-02 | 2026-10-06 | -0.01 | -2.02 | 2.02 | 180 | 0.08 | MEASURED |   |
| 13+30 | 2026-09-02 | 2026-10-06 | -0.02 | -2.06 | 2.06 | 180 | 0.09 | MEASURED |   |
| 13+60 | 2026-09-02 | 2026-10-06 | -0.01 | -2.29 | 2.29 | 180 | 0.09 | MEASURED |   |
| 13+90 | 2026-09-02 | 2026-10-06 | 0.03 | -2.52 | 2.52 | 179 | 0.11 | MEASURED |   |
| 14+20 | 2026-09-02 | 2026-10-06 | -0.09 | -2.75 | 2.75 | 182 | 0.10 | MEASURED |   |
| 14+50 | 2026-09-02 | 2026-10-06 | -0.06 | -3.00 | 3.00 | 181 | 0.09 | MEASURED |   |
| 14+80 | 2026-09-02 | 2026-10-06 | -0.05 | -3.31 | 3.32 | 181 | 0.10 | MEASURED |   |
| 15+10 | 2026-09-02 | 2026-10-06 | -0.11 | -3.46 | 3.46 | 182 | 0.12 | MEASURED | repeating vine rows: match nearest the surrounding ground used |

… (105 more rows in the original file)
