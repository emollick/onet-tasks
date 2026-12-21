# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## make\_picklist.py

[Open the file](output/make_picklist.py) · Python code, 48 KB

```
#!/usr/bin/env python3
"""
make_picklist.py   Cell 7 infeed vision, side plates BSP-1014
Turns one captured run into a robot pick list to CI-7-04 Rev D.

USE
    python make_picklist.py  <input folder>  <list to write>  [options]
    python make_picklist.py  D:\\runs\\0917  picklist_0917.csv  --overlay overlay_0917.pdf

THE INPUT FOLDER MUST HOLD (one of each; with several runs use --run)
    run_<run>_frames.tif       all frames of the run, in trigger order
    run_<run>_triggers.csv     trigger log, one line per frame
    cal_<date>_dotplate.png    dot plate DP-40 as seen by the camera as it is mounted now
    cal_<date>_touchup.csv     pointer touch-up of that plate, UFRAME 2
    cell7_config.json          released by Controls; read, never written
    BSP-1014-R.dxf             plate profile and holes

OPTIONS
    --overlay FILE.pdf         also draw one page per frame for the belt walk
    --run 0917                 which run, when the folder holds more than one
    --counts-per-mm VALUE      use this belt scale instead of the one measured in the run.
                               Only for a run with too few plates to measure it.

WHAT IT DOES
  1. Solves lens, height and tilt of the camera from the dot plate and the touch-up.
     The plate stands above the belt, so image points are NOT read off the dot plate plane:
     each feature is put at its own height (face of a plate on the belt, or rim of the flange).
  2. Finds the plates from bore, small holes and outline. Hole spacing tells flange up (face at
     belt height) from flange down (face 32 mm higher); hand follows from shape and side up.
  3. Follows the same plates from frame to frame. This gives the belt scale (counts/mm) and the
     belt direction in UFRAME 2 as they are now. The config scale is only compared with it.
  4. Codes each plate (E F H W S P) and plans the largest number of complete L+R sets.

It stops with "STOP:" and writes no list when the result could not be trusted. Lines that start
with "CHECK:" are for a person to look at before the list is loaded.

Needs Python 3 with NumPy, SciPy, OpenCV and Pillow. No network.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
from itertools import permutations

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageSequence
from scipy.optimize import least_squares

# ---- Part and gripper data (BSP-1014 Rev E, EOAT-71-03 Rev B). Right hand, flange up, seen from above.
FACE_T = 1.2                    # sheet thickness
FLANGE_H = 32.0                 # overall height
PICK_XY = np.array([14.0, -17.0])   # pick center from datum A
PICK_DEG = 56.0                 # tool +X from plate X axis
# ---- Dot plate DP-40
DOT_ROWS, DOT_COLS, DOT_PITCH = 15, 19, 40.0
# ---- Limits that stop the program or raise a CHECK
MAX_CAL_PX = 0.25               # dot plate residual, rms
MAX_TOUCH_MM = 0.5              # any one touch-up point
MAX_HEIGHT_DIFF = 0.05          # solved lens height against config
MAX_FIT_MM = 0.40               # hole pattern residual on one plate, rms
MAX_TRACK_MM = 1.0              # any one plate against the steady belt motion
SCALE_WARN = 0.001              # config counts/mm against measured (0.1 % is 1.7 mm at the pick line)
MIN_LINKS = 3                   # plates seen twice, needed to measure the belt scale
HOLE_NAMES = ["A", "38", "128", "218", "308", "B"]

CHECKS = []


def check(msg):
    CHECKS.append(msg)


def stop(msg):
    print("STOP: " + msg)
    print("No list was written.")
    sys.exit(2)


def wrap(a):
    """Angle into (-180, 180]."""
    a = (a + 180.0) % 360.0 - 180.0
    return 180.0 if a <= -180.0 else a


def rot(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[c, -s], [s, c]])


# ============================================================ input files
def one_file(folder, pattern, what):
    f = sorted(glob.glob(os.path.join(folder, pattern)))
    if not f:
        stop(f"{what} not found in {folder} ({pattern})")
    if len(f) > 1:
        stop(f"more than one {what} in {folder}: " + ", ".join(os.path.basename(x) for x in f))
    return f[0]


def read_inputs(folder, run):
    if not os.path.isdir(folder):
        stop(f"folder not found: {folder}")
    tif = one_file(folder, f"run_{run or '*'}_frames.tif", "frame file")
    run = re.match(r"run_(.+)_frames\.tif$", os.path.basename(tif)).group(1)
    trg = one_file(folder, f"run_{run}_triggers.csv", "trigger log")
    dot = one_file(folder, "cal_*_dotplate.png", "dot plate image")
    tch = one_file(folder, "cal_*_touchup.csv", "touch-up file")
    if os.path.basename(dot).split("_")[1] != os.path.basename(tch).split("_")[1]:
        stop("dot plate image and touch-up file are not from the same date")
    cfg = json.load(open(one_file(folder, "cell7_config.json", "config"), encoding="utf-8-sig"))

    frames = [np.array(p.convert("L")) for p in ImageSequence.Iterator(Image.open(tif))]
    with open(trg, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(l for l in fh if l.strip() and not l.lstrip().startswith("#")))
    num = [int(r["FRAME"]) for r in rows]
    enc = np.array([int(r["ENC_COUNT"]) for r in rows], float)
    if len(frames) != len(rows):
        stop(f"{len(frames)} frames in the image file but {len(rows)} lines in the trigger log")
    if num != list(range(1, len(num) + 1)):
        stop("frame numbers in the trigger log are not 1, 2, 3 ...")
    if len(frames) > 1 and np.any(np.diff(enc) <= 0):
        stop("encoder counts in the trigger log do not rise from frame to frame")
    w, h = cfg["camera"]["sensor_px"]
    for i, g in enumerate(frames):
        if g.shape != (h, w):
            stop(f"frame {i+1} is {g.shape[1]} x {g.shape[0]}, the config says {w} x {h}")
    cal = cv2.imdecode(np.fromfile(dot, np.uint8), cv2.IMREAD_GRAYSCALE)
    if cal is None or cal.shape != (h, w):
        stop("dot plate image cannot be read or has the wrong size")
    with open(tch, encoding="utf-8-sig", newline="") as fh:
        t = list(csv.DictReader(l for l in fh if l.strip() and not l.lstrip().startswith("#")))
    touch = np.array([[float(r[k]) for k in ("ROW", "COL", "X", "Y", "Z")] for r in t])
    prof, holes = read_dxf(one_file(folder, "BSP-1014-R.dxf", "plate profile"))
    return dict(run=run, frames=frames, enc=enc, cfg=cfg, cal=cal, touch=touch, prof=prof, holes=holes)


def read_dxf(path):
    """Closed PROFILE polyline and the six circles on HOLES. Plain text DXF, no library needed."""
    ln = open(path, encoding="utf-8", errors="replace").read().splitlines()
    pairs = [(ln[i].strip(), ln[i + 1].strip()) for i in range(0, len(ln) - 1, 2)]
    ents, cur, in_ent = [], None, False
    for k, (c, v) in enumerate(pairs):
        if c == "2" and pairs[k - 1] == ("0", "SECTION"):
            in_ent = v == "ENTITIES"
        if c == "0":
            cur = [v]
            if in_ent:
                ents.append(cur)
        elif cur is not None:
            cur.append((c, v))
    prof, circ = None, []
    for e in ents:
        d = e[1:]
        lay = next((v for c, v in d if c == "8"), "")
        if e[0] == "LWPOLYLINE" and lay == "PROFILE":
            prof = np.array([[float(v) for c, v in d if c == "10"], [float(v) for c, v in d if c == "20"]]).T
            if any(c == "42" and abs(float(v)) > 1e-9 for c, v in d):
                stop("the profile in the DXF has arc segments, this program expects straight ones")
        if e[0] == "CIRCLE" and lay == "HOLES":
            g = dict(d)
            circ.append((float(g["10"]), float(g["20"]), float(g["40"])))
    if prof is None or len(circ) != 6:
        stop("profile or the six holes not found in BSP-1014-R.dxf")
    circ = np.array(circ)
    a = circ[np.argmax(circ[:, 2])]
    rest = circ[circ[:, 2] < a[2]]
    b = rest[np.argmax(np.hypot(*(rest[:, :2] - a[:2]).T))]
    four = rest[np.any(rest != b, axis=1)]
    four = four[np.argsort(np.arctan2(four[:, 1], four[:, 0]) % (2 * np.pi))]
    return prof, np.vstack([a, four, b])


# ============================================================ camera
class Camera:
    """Pinhole camera with two radial terms. q = f, rvec(3), tvec(3), k1, k2, cx, cy"""

    def __init__(self, q):
        self.q = np.asarray(q, float)
        self.R = cv2.Rodrigues(self.q[1:4])[0]
        self.C = -self.R.T @ self.q[4:7]

    def project(self, P):
        P = np.atleast_2d(np.asarray(P, float))
        X = P @ self.R.T + self.q[4:7]
        x = X[:, :2] / X[:, 2:]
        r2 = (x ** 2).sum(1)
        return x * (1 + self.q[7] * r2 + self.q[8] * r2 ** 2)[:, None] * self.q[0] + self.q[9:11]

    def to_plane(self, uv, z):
        """Image points to UFRAME 2 X, Y on the plane Z = z."""
        d = (np.atleast_2d(np.asarray(uv, float)) - self.q[9:11]) / self.q[0]
        x = d.copy()
        for _ in range(12):
            r2 = (x ** 2).sum(1)
            x = d / (1 + self.q[7] * r2 + self.q[8] * r2 ** 2)[:, None]
        ray = np.c_[x, np.ones(len(x))] @ self.R
        s = (z - self.C[2]) / ray[:, 2]
        return self.C[:2] + ray[:, :2] * s[:, None]

    def set_view(self, shape):
        h, w = shape
        e = self.to_plane([[0, 0], [w, 0], [0, h], [w, h]], 0.0)
        self.x_range = (e[:, 0].min() - 200, e[:, 0].max() + 200)

    def near(self, pose):
        """False for a plate far outside the picture, where the lens terms no longer hold."""
        return self.x_range[0] < pose[0] < self.x_range[1]

    @property
    def tilt(self):
        return np.degrees(np.arccos(min(1.0, abs(self.R[2, 2]))))


def find_dots(im):
    _, t = cv2.threshold(im, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)
    cs, hier = cv2.findContours(t, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[-2:]
    out = []
    for i, c in enumerate(cs):
        if hier[0][i][3] >= 0 or not 200 < cv2.contourArea(c) < 1200:
            continue
        x, y, w, h = cv2.boundingRect(c)
        if x < 5 or y < 5 or x + w > im.shape[1] - 5 or y + h > im.shape[0] - 5 or max(w, h) > 1.6 * min(w, h):
            continue
        p = im[y - 4:y + h + 4, x - 4:x + w + 4].astype(float)
        bg = np.median(np.r_[p[0], p[-1], p[:, 0], p[:, -1]])
        wt = np.clip(bg - p, 0, None)
        wt[wt < 8] = 0
        yy, xx = np.mgrid[y - 4:y + h + 4, x - 4:x + w + 4]
        out.append([(wt * xx).sum() / wt.sum(), (wt * yy).sum() / wt.sum(), hier[0][i][2] >= 0])
    return np.array(out, float)


def calibrate(data):
    cfg, touch = data["cfg"], data["touch"]
    d = find_dots(data["cal"])
    o = d[d[:, 2] == 1][:, :2] if len(d) else d
    if len(o) != 4:
        stop(f"dot plate: found {len(o)} open dots, the plate has 4")
    # R1C1, R1C2, R1C3 in line, R2C1 square to them
    c1, c2, c3, r2 = min(permutations(o), key=lambda q: np.linalg.norm(q[0] + q[2] - 2 * q[1])
                         + abs((q[3] - q[0]) @ (q[1] - q[0])) / 60)
    idx = {(1, 1): c1, (1, 2): c2, (1, 3): c3, (2, 1): r2}
    pts = d[:, :2]
    for _ in range(60):
        k = np.array(list(idx), float)
        q = np.array(list(idx.values()))
        if len(k) >= 9:
            H = cv2.findHomography(k[:, ::-1].copy(), q, 0)[0]
        else:
            M = np.linalg.lstsq(np.c_[k[:, 1], k[:, 0], np.ones(len(k))], q, rcond=None)[0]
            H = np.vstack([M.T, [0, 0, 1]])
        lim, new = k.max() + 1, {}
        for r in range(1, DOT_ROWS + 1):
            for c in range(1, DOT_COLS + 1):
                if max(r, c) <= lim:
                    p = H @ [c, r, 1.0]
                    dist = np.linalg.norm(pts - p[:2] / p[2], axis=1)
                    if dist.min() < 14:
                        new[(r, c)] = pts[dist.argmin()]
        same = len(new) == len(idx)
        idx = new
        if same and lim > DOT_COLS:
            break
    if len(idx) < 0.9 * DOT_ROWS * DOT_COLS:
        stop(f"dot plate: only {len(idx)} of {DOT_ROWS*DOT_COLS} dots could be numbered")
    rc, uv = np.array(list(idx), float), np.array(list(idx.values()))

    # plate -> UFRAME 2 from the touch-up (rigid, row 1 to row 15 runs to -Y when the columns run to +X)
    plate = lambda r, c: np.c_[(c - 1) * DOT_PITCH, -(r - 1) * DOT_PITCH]
    tp = plate(touch[:, 0], touch[:, 1])
    fit = lambda p: (tp @ rot(p[0]).T + p[1:] - touch[:, 2:4]).ravel()
    best = min((least_squares(fit, [a, *(touch[:, 2:4] - tp @ rot(a).T).mean(0)]) for a in (0, 90, 180, 270)),
               key=lambda s: s.cost)
    tr = np.hypot(*best.fun.reshape(-1, 2).T)
    if tr.max() > MAX_TOUCH_MM:
        stop(f"touch-up point P[{tr.argmax()+1}] is {tr.max():.2f} mm off the dot plate grid, limit {MAX_TOUCH_MM}")
    z = touch[:, 4].mean()
    if np.ptp(touch[:, 4]) > 1.0:
        stop("touch-up heights differ by more than 1 mm, the dot plate was not level")
    W = np.c_[plate(rc[:, 0], rc[:, 1]) @ rot(best.x[0]).T + best.x[1:], np.full(len(rc), z)]

    h, w = data["cal"].shape
    f0 = cfg["camera"]["focal_length_nominal_mm"] / cfg["camera"]["pixel_um"] * 1000
    K = np.array([[f0, 0, (w - 1) / 2], [0, f0, (h - 1) / 2], [0, 0, 1.0]])
    _, rv, tv = cv2.solvePnP(W, uv, K, None)
    s = least_squares(lambda q: (Camera(q).project(W) - uv).ravel(),
                      np.r_[f0, rv.ravel(), tv.ravel(), 0, 0, K[0, 2], K[1, 2]], x_scale="jac")
    cam = Camera(s.x)
    cam.rms_px = float(np.sqrt((s.fun ** 2).mean()))
    cam.touch_rms, cam.touch_max, cam.dot_z = float(np.sqrt((tr ** 2).mean())), float(tr.max()), float(z)
    cam.n_dots = len(uv)
    cam.set_view((h, w))
    hc = cfg["camera"]["lens_height_above_belt_mm"]
    if cam.rms_px > MAX_CAL_PX:
        stop(f"dot plate residual {cam.rms_px:.2f} px, limit {MAX_CAL_PX}")
    if abs(cam.C[2] / hc - 1) > MAX_HEIGHT_DIFF:
        stop(f"solved lens height {cam.C[2]:.0f} mm does not agree with the config, {hc} mm")
    return cam


# ============================================================ finding plates in one frame
class Part:
    """Plate geometry. look = +1 seen as a right hand from flange side, -1 the mirror image."""

    def __init__(self, prof, holes):
        self.holes = holes
        n = np.linalg.norm(np.roll(prof, -1, 0) - prof, axis=1)
        pts = []
        for a, b, l in zip(prof, np.roll(prof, -1, 0), n):
            m = max(1, int(np.ceil(l / 2.0)))
            pts += [a + (b - a) * t / m for t in range(m)]
        self.prof = np.array(pts)                   # 2 mm or closer
        t = np.roll(self.prof, -1, 0) - np.roll(self.prof, 1, 0)
        t /= np.linalg.norm(t, axis=1)[:, None]
        area = 0.5 * np.sum(prof[:, 0] * np.roll(prof[:, 1], -1) - np.roll(prof[:, 0], -1) * prof[:, 1])
        self.normal = np.c_[t[:, 1], -t[:, 0]] * np.sign(area)   # outward
        self.area = abs(area)

    def place(self, xy, pose, look):
        return (xy * [1, look]) @ rot(pose[2]).T + pose[:2]


def levels(frames):
    """Grey levels of belt and plate over the whole run."""
    s = np.concatenate([g[::4, ::4].ravel() for g in frames])
    t = cv2.threshold(s.reshape(1, -1), 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[0]
    lo, hi = float(np.median(s[s <= t])), float(np.median(s[s > t]))
    if hi - lo < 40:
        stop("no contrast between belt and plates, check strobe and exposure")
    return lo, hi


def bilinear(g, uv):
    return cv2.remap(g, uv[:, 0].astype(np.float32).reshape(1, -1), uv[:, 1].astype(np.float32).reshape(1, -1),
                     cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[0].astype(float)


def fit_circle(p):
    A = np.c_[2 * p, np.ones(len(p))]
    s = np.linalg.lstsq(A, (p ** 2).sum(1), rcond=None)[0]
    r = np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2)
    return s[:2], r, np.hypot(*(p - s[:2]).T) - r


def find_bores(g, cam, lo, hi, Ra):
    """Large round dark openings in a bright face. Cut ones at the image edge are taken as well."""
    H, W = g.shape
    thr = (lo + hi) / 2
    cs = cv2.findContours((cv2.GaussianBlur(g, (3, 3), 0) < thr).astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[-2]
    out = []
    for c in cs:
        c = c[:, 0, :].astype(float)
        c = c[(c[:, 0] > 2) & (c[:, 0] < W - 3) & (c[:, 1] > 2) & (c[:, 1] < H - 3)]
        if len(c) < 60:
            continue
        ctr, r, e = fit_circle(cam.to_plane(c, FACE_T))
        e = np.abs(e)
        for _ in range(3):                          # lets go of belt lacing seen through the bore
            k = e < max(0.8, 2.5 * np.median(e))
            if k.sum() < 60:
                break
            ctr, r, _x = fit_circle(cam.to_plane(c[k], FACE_T))
            e = np.abs(np.hypot(*(cam.to_plane(c, FACE_T) - ctr).T) - r)
        if not 0.95 * Ra < r < 1.06 * Ra or np.mean(e < 0.8) < 0.75:
            continue
        th = np.linspace(0, 2 * np.pi, 240, endpoint=False)
        u = np.c_[np.cos(th), np.sin(th)]
        rr = np.arange(-4, 4.01, 0.25)
        prof = np.array([bilinear(g, cam.project(np.c_[ctr + u * (r + q), np.full(240, FACE_T)])) for q in rr]).T
        ok = np.ones(240, bool)
        edge = np.zeros((240, 2))
        for q in (-4, 4):
            p = cam.project(np.c_[ctr + u * (r + q), np.full(240, FACE_T)])
            ok &= (p[:, 0] > 1) & (p[:, 0] < W - 2) & (p[:, 1] > 1) & (p[:, 1] < H - 2)
        for i in np.where(ok)[0]:
            a, b = prof[i, :6].mean(), prof[i, -6:].mean()
            m = (a + b) / 2
            j = np.where((prof[i, :-1] < m) & (prof[i, 1:] >= m))[0]
            if b - a < 0.4 * (hi - lo) or len(j) != 1:
                ok[i] = False
                continue
            j = j[0]
            q = rr[j] + 0.25 * (m - prof[i, j]) / (prof[i, j + 1] - prof[i, j])
            edge[i] = ctr + u[i] * (r + q)
        if ok.sum() < 60:
            continue
        uv = cam.project(np.c_[edge[ok], np.full(ok.sum(), FACE_T)])
        if not any(np.linalg.norm(ctr - b["ctr"]) < 20 for b in out):
            out.append(dict(uv=uv, ctr=ctr, r=r, share=ok.mean()))
    return out


def find_small_holes(g, cam, lo, hi):
    """Dark spots the size of the 9 and 12 mm holes. Returns image centers."""
    H, W = g.shape
    thr = (lo + hi) / 2
    n, _, st, ce = cv2.connectedComponentsWithStats((g < thr).astype(np.uint8), connectivity=4)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if not (6 <= w <= 30 and 6 <= h <= 30) or a < 0.55 * w * h or max(w, h) > 1.7 * min(w, h):
            continue
        if x < 4 or y < 4 or x + w > W - 4 or y + h > H - 4:
            continue
        p = g[y - 3:y + h + 3, x - 3:x + w + 3].astype(float)
        ring = np.r_[p[0], p[-1], p[:, 0], p[:, -1]]
        if np.mean(ring > thr) < 0.9:               # must lie inside a bright face
            continue
        wt = np.clip(np.median(ring) - p, 0, None)
        wt[wt < 0.25 * (np.median(ring) - p.min())] = 0
        yy, xx = np.mgrid[y - 3:y + h + 3, x - 3:x + w + 3]
        out.append([(wt * xx).sum() / wt.sum(), (wt * yy).sum() / wt.sum()])
    return np.array(out, float).reshape(-1, 2)


def outline_score(fg, cam, part, pose, look):
    """Share of the outline with plate just inside it and no plate just outside it, rim at flange height."""
    H, W = fg.shape
    s = []
    for off in (-3.0, 7.0, 12.0):
        p = part.place(part.prof + part.normal * off, pose, look)
        z = FLANGE_H if off < 0 else 0.0            # outside, look past the foot of the flange
        uv = cam.project(np.c_[p, np.full(len(p), z)])
        ok = (uv[:, 0] >= 0) & (uv[:, 0] <= W - 1) & (uv[:, 1] >= 0) & (uv[:, 1] <= H - 1)
        v = bilinear(fg, uv)
        s.append(np.where(ok, v, np.nan))
    s = np.array(s)
    seen = ~np.isnan(s[0])
    if seen.sum() < 30:
        return 0.0
    out = np.nanmean(s[1:], axis=1)
    return float(np.mean(s[0][seen]) - out.mean())


def hole_state(g, cam, part, pose, look, z, lo, hi):
    """For the five small holes: 1 open, 0 no hole, -1 not in view."""
    H, W = g.shape
    st = []
    for x, y, r in part.holes[1:]:
        c = part.place(np.array([[x, y]]), pose, look)[0]
        th = np.linspace(0, 2 * np.pi, 24, endpoint=False)
        u = np.c_[np.cos(th), np.sin(th)]
        ring = cam.project(np.c_[c + u * (r + 2.0), np.full(24, z)])
        core = cam.project(np.c_[np.vstack([c + u * 0.5 * r, c]), np.full(25, z)])
        if ring.min() < 0 or ring[:, 0].max() > W - 1 or ring[:, 1].max() > H - 1:
            st.append(-1)
            continue
        a, b = np.median(bilinear(g, core)), np.median(bilinear(g, ring))
        st.append(1 if a < (lo + hi) / 2 and b - a > 0.35 * (hi - lo) else 0)
    return st


def in_view(cam, part, pose, look, shape, margin=1.0):
    """Least distance in px from the plate (rim and foot of flange) to the image edge; negative = cut."""
    H, W = shape
    d = []
    for z in (0.0, FLANGE_H):
        uv = cam.project(np.c_[part.place(part.prof, pose, look), np.full(len(part.prof), z)])
        d.append(np.min(np.r_[uv[:, 0], uv[:, 1], W - 1 - uv[:, 0], H - 1 - uv[:, 1]]))
    return min(d) - margin


def find_plates(g, cam, part, lo, hi):
    fg = (cv2.GaussianBlur(g, (5, 5), 0) > lo + 0.25 * (hi - lo)).astype(np.float32)
    small = find_small_holes(g, cam, lo, hi)
    model = part.holes[:, :2]
    plates = []
    for b in find_bores(g, cam, lo, hi, part.holes[0, 2]):
        best = None
        for up in (True, False):
            z = FACE_T if up else FLANGE_H
            ctr = fit_circle(cam.to_plane(b["uv"], z))[0]
            xy = cam.to_plane(small, z) if len(small) else np.zeros((0, 2))
            dist = np.hypot(*(xy - ctr).T) if len(xy) else np.zeros(0)
            for look in (1, -1):
                ang = [a for q, dd in zip(xy, dist) for k in range(1, 6)
                       if abs(dd - np.hypot(*model[k])) < 4.0
                       for a in [np.degrees(np.arctan2(*(q - ctr)[::-1]) - np.arctan2(model[k, 1] * look, model[k, 0]))]]
                if not ang:
                    ang = list(range(0, 360, 2))
                for a in {round(wrap(v), 0) for v in ang}:
                    pose = np.array([*ctr, a])
                    pair = []
                    for tol in (4.0, 2.5):
                        m = part.place(model[1:], pose, look)
                        pair = [(k + 1, int(np.argmin(np.hypot(*(xy - q).T)))) for k, q in enumerate(m)
                                if len(xy) and np.hypot(*(xy - q).T).min() < tol]
                        if not pair:
                            break
                        mi = model[[0] + [k for k, _ in pair]] * [1, look]
                        mw = np.vstack([ctr, xy[[j for _, j in pair]]])
                        s = least_squares(lambda p: ((mi @ rot(p[2]).T + p[:2] - mw)).ravel(), pose)
                        pose = np.array([s.x[0], s.x[1], wrap(s.x[2])])
                    if pair:
                        rms = float(np.sqrt((s.fun.reshape(-1, 2) ** 2).sum(1).mean()))
                    else:
                        rms = 9.0
                    sc = outline_score(fg, cam, part, pose, look)
                    # holes found, then outline, then how well the spacing fits at this height
                    tot = len(pair) * 0.5 + 3.0 * sc - 2.0 * min(rms, 3.0)
                    if best is None or tot > best["tot"]:
                        best = dict(tot=tot, up=up, look=look, pose=pose, rms=rms, score=sc, z=z,
                                    n=len(pair), bore_share=b["share"])
        if best is None or best["score"] < 0.45:
            continue
        best["hole"] = hole_state(g, cam, part, best["pose"], best["look"], best["z"], lo, hi)
        best["margin"] = in_view(cam, part, best["pose"], best["look"], g.shape)
        best["whole"] = best["margin"] >= 0
        best["hand"] = "R" if (best["look"] > 0) == best["up"] else "L"
        plates.append(best)
    return plates


# ============================================================ plates that show no bore
def region_mask(cam, part, pose, look, shape, grow=0.0):
    """Image area of a standing or lying plate: rim, foot and the wall between them."""
    m = np.zeros(shape, np.uint8)
    q = part.place(part.prof + part.normal * grow, pose, look)
    for z in (0.0, 10.0, 21.0, FLANGE_H):
        cv2.fillPoly(m, [np.round(cam.project(np.c_[q, np.full(len(q), z)])).astype(np.int32)], 1)
    return m


def fit_by_outline(comp, cam, part):
    """Plate pose from the outline alone, for a plate cut by the image edge or without its bore."""
    H, W = comp.shape
    ys, xs = np.nonzero(comp)
    cut = {"left": xs.min() <= 2, "right": xs.max() >= W - 3}
    small = cv2.resize(comp, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    if xs.max() - xs.min() < 12:
        return None

    def iou(p, look):
        m = np.zeros((H // 4, W // 4), np.uint8)
        q = part.place(part.prof, p, look)
        for z in (0.0, FLANGE_H):
            cv2.fillPoly(m, [np.round(cam.project(np.c_[q, np.full(len(q), z)]) / 4 * 16).astype(np.int32)], 1, shift=4)
        return (m & small).sum() / max(1, (m | small).sum())

    cs = cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[-2]
    w = cam.to_plane(max(cs, key=len)[:, 0, :], FLANGE_H)
    res = {}
    for look in (1, -1):
        c = []
        for a in range(0, 360, 4):
            q = part.place(part.prof, [0, 0, a], look)
            if cut["right"] and not cut["left"]:    # front end of the plate is in the picture
                t = w[w[:, 0].argmax()] - q[q[:, 0].argmax()]
            elif cut["left"] and not cut["right"]:
                t = w[w[:, 0].argmin()] - q[q[:, 0].argmin()]
            else:
                t = (w.min(0) + w.max(0)) / 2 - (q.min(0) + q.max(0)) / 2
            c.append((iou([*t, a], look), [*t, a]))
        c.sort(key=lambda v: -v[0])
        top = []
        for _s, p in c[:4]:
            p, s, st = np.array(p, float), _s, np.array([8.0, 8.0, 4.0])
            while st[0] > 0.4:
                moved = False
                for k in range(3):
                    for sg in (1, -1):
                        t = p.copy()
                        t[k] += sg * st[k]
                        v = iou(t, look)
                        if v > s:
                            p, s, moved = t, v, True
                if not moved:
                    st /= 2
            top.append((s, p))
        res[look] = max(top, key=lambda v: v[0])
    look = max(res, key=lambda k: res[k][0])
    return dict(iou=res[look][0], other=res[-look][0], pose=res[look][1], look=look)


# ============================================================ the run
def measure_motion(dets, enc, cfg_scale, override):
    """Belt travel per count along X and Y from plates seen in more than one frame."""
    strong = [(k, d) for k, ds in enumerate(dets) for d in ds if d["n"] >= 3]
    cand = []
    for i, (k1, d1) in enumerate(strong):
        for k2, d2 in strong[i + 1:]:
            if k2 > k1 and d1["hand"] == d2["hand"] and d1["up"] == d2["up"] \
                    and abs(wrap(d1["pose"][2] - d2["pose"][2])) < 1.0:
                dE = enc[k2] - enc[k1]
                a, b = (d2["pose"][:2] - d1["pose"][:2]) / dE
                if abs(a * cfg_scale - 1) < 0.10 and abs(b / a) < 0.05:
                    cand.append((a, b, d1, d2))
    if override:
        a0 = 1 / override
        cand = [c for c in cand if abs(c[0] / a0 - 1) < 0.01]
    elif cand:
        av = np.array([c[0] for c in cand])
        a0 = np.median(av[np.abs(av / av[np.argmax([(np.abs(av / v - 1) < 0.003).sum() for v in av])] - 1) < 0.003])
        cand = [c for c in cand if abs(c[0] / a0 - 1) < 0.005]
    if len(cand) < (1 if override else MIN_LINKS):
        stop(f"only {len(cand)} plates could be followed from frame to frame, {MIN_LINKS} are needed to measure the "
             "belt scale. Load more plates and capture again, or tape-measure the belt and use --counts-per-mm")
    b0 = np.median([c[1] for c in cand])
    return a0, b0, len(cand)


def build_tracks(dets, enc, a, b):
    tracks = []
    for strong in (True, False):
        for k, ds in enumerate(dets):
            for d in ds:
                if (d["n"] >= 3) != strong:
                    continue
                d["frame"] = k
                d["belt"] = d["pose"][:2] - np.array([a, b]) * (enc[k] - enc[0])
                near = [t for t in tracks if np.hypot(*(t["belt"] - d["belt"])) < (15 if strong else 40)]
                if near:
                    t = near[0]
                    if strong:
                        if t["hand"] != d["hand"] or t["up"] != d["up"]:
                            check(f"plate in frame {k+1} at X {d['pose'][0]:.0f} reads {d['hand']} "
                                  f"{'up' if d['up'] else 'down'}, but not in another frame. Look at it.")
                        t["obs"].append(d)
                else:
                    tracks.append(dict(belt=d["belt"], hand=d["hand"], up=d["up"], look=d["look"], obs=[d]))
    return tracks


def refine_motion(tracks, enc, a0, b0, override):
    """Least squares over all plates seen twice or more: one start point per plate, one belt motion."""
    T = [t for t in tracks if sum(o["n"] >= 3 for o in t["obs"]) >= 2]
    if not T:
        return a0, b0, dict(n=0, pairs=0, rms=np.nan, sd_scale=np.nan, max=np.nan)
    drop = set()
    for _ in range(3):
        sxx = np.zeros(2)
        see = 0.0
        obs = []
        for t in T:
            o = [v for v in t["obs"] if v["n"] >= 3 and id(v) not in drop]
            if len(o) < 2:
                continue
            e = np.array([enc[v["frame"]] for v in o])
            p = np.array([v["pose"][:2] for v in o])
            de, dp = e - e.mean(), p - p.mean(0)
            see += (de ** 2).sum()
            sxx += (de[:, None] * dp).sum(0)
            obs.append((o, de, dp))
        ab = sxx / see
        if override:
            ab[0] = 1 / override
        r = [(dp - de[:, None] * ab, o) for o, de, dp in obs]
        bad = [id(v) for e, o in r for q, v in zip(e, o) if np.hypot(*q) > MAX_TRACK_MM]
        if not bad:
            break
        drop |= set(bad)
    for t in T:
        for v in t["obs"]:
            if id(v) in drop:
                check(f"plate at X {v['pose'][0]:.0f}, Y {v['pose'][1]:.0f} in frame {v['frame']+1} does not follow the belt "
                      "within 1 mm. Plate moved, or encoder slipped. Do not run before this is cleared up.")
    e = np.vstack([q for q, _o in r])
    dof = max(1, len(e) - len(r) - 1)
    sd = np.sqrt((e[:, 0] ** 2).sum() / dof / see)
    return ab[0], ab[1], dict(n=len(r), pairs=len(e), rms=float(np.sqrt((e ** 2).sum(1).mean())),
                              max=float(np.hypot(*e.T).max()), sd_scale=sd / ab[0])


def leftovers(data, cam, part, tracks, lo, hi, a, b):
    """Anything bright that is no known plate: slugs, packing, a cut plate, a plate without bore."""
    enc, objects, new = data["enc"], [], []
    for k, g in enumerate(data["frames"]):
        fg = (cv2.GaussianBlur(g, (5, 5), 0) > lo + 0.25 * (hi - lo)).astype(np.uint8)
        for t in tracks:
            pose = [*(t["belt"] + np.array([a, b]) * (enc[k] - enc[0])), t["theta"]]
            if cam.near(pose):
                fg[region_mask(cam, part, pose, t["look"], fg.shape, 3.0) > 0] = 0
        fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
        n, lab, st, ce = cv2.connectedComponentsWithStats(fg)
        for i in range(1, n):
            x, y, w, h, _ = st[i]
            comp = (lab == i).astype(np.uint8)
            c = max(cv2.findContours(comp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[-2], key=len)[:, 0, :]
            q = cam.to_plane(c, 0.0).astype(np.float32)
            area = cv2.contourArea(q)
            if area < 400:
                continue
            M = q.mean(0)
            objects.append(dict(frame=k, cut=x <= 2 or x + w >= g.shape[1] - 2, area=area, comp=comp,
                                at=M, belt=M - np.array([a, b]) * (enc[k] - enc[0])))
    whole = [o for o in objects if not o["cut"]]
    for o in objects:
        if o["cut"] and any(np.hypot(*(w["belt"] - o["belt"])) < 100 for w in whole if w["frame"] != o["frame"]):
            continue                                    # same object is whole in another frame
        if not o["cut"] and o["area"] < 0.6 * part.area:
            continue                                    # slug or packing
        if o["cut"] and o["area"] < 1500:
            check(f"something is cut by the edge of frame {o['frame']+1} at X {o['at'][0]:.0f}, Y {o['at'][1]:.0f}. "
                  "Too little of it shows to tell. If it is a plate it is missing from the list (code E).")
            continue
        f = fit_by_outline(o["comp"], cam, part)
        if f is None or f["iou"] < 0.93:
            check(f"object in frame {o['frame']+1} at X {o['at'][0]:.0f}, Y {o['at'][1]:.0f} is not recognized. "
                  "It is not in the list. Look at it." + (" If it is a plate, the list lacks one row, code E."
                                                          if o["cut"] else ""))
            continue
        k = o["frame"]
        small = find_small_holes(data["frames"][k], cam, lo, hi)
        model = part.holes[1:, :2]
        best = None                                     # side up from hole spacing, if holes show
        for up in (True, False):
            z = FACE_T if up else FLANGE_H
            xy = cam.to_plane(small, z) if len(small) else np.zeros((0, 2))
            p = np.array(f["pose"], float)
            for tol in (8.0, 3.0):
                m = part.place(model, p, f["look"])
                pr = [(i, int(np.hypot(*(xy - v).T).argmin())) for i, v in enumerate(m)
                      if len(xy) and np.hypot(*(xy - v).T).min() < tol]
                if len(pr) < 2:
                    break
                mi, mw = model[[i for i, _ in pr]] * [1, f["look"]], xy[[j for _, j in pr]]
                s = least_squares(lambda v: (mi @ rot(v[2]).T + v[:2] - mw).ravel(), p)
                p = s.x
            if len(pr) >= 2:
                rms = float(np.sqrt((s.fun.reshape(-1, 2) ** 2).sum(1).mean()))
                if best is None or (len(pr), -rms) > (best["n"], -best["rms"]):
                    best = dict(n=len(pr), rms=rms, up=up, pose=np.array([p[0], p[1], wrap(p[2])]), z=z)
        d = best or dict(n=0, rms=9.0, up=None, pose=np.array(f["pose"]), z=FACE_T)
        d.update(look=f["look"], frame=k, score=f["iou"], nobore=not o["cut"])
        d["hole"] = hole_state(data["frames"][k], cam, part, d["pose"], d["look"], d["z"], lo, hi)
        d["margin"] = in_view(cam, part, d["pose"], d["look"], data["frames"][k].shape)
        d["whole"] = d["margin"] >= 0
        d["hand"] = None if d["up"] is None or f["iou"] - f["other"] < 0.01 else \
            ("R" if (d["look"] > 0) == d["up"] else "L")
        d["belt"] = d["pose"][:2] - np.array([a, b]) * (enc[k] - enc[0])
        near = [t for t in new if np.hypot(*(t["belt"] - d["belt"])) < 30]
        if near:
            near[0]["obs"].append(d)
            if d["whole"] and not near[0]["obs"][0]["whole"]:
                near[0].update(belt=d["belt"], theta=d["pose"][2], hand=d["hand"], up=d["up"], look=d["look"])
        else:
            new.append(dict(belt=d["belt"], theta=d["pose"][2], hand=d["hand"], up=d["up"], look=d["look"], obs=[d]))
    return new, len(whole)


def plan(rows, scale, pick):
    """Largest number of complete sets, then the widest time reserve. Exact, not greedy."""
    v = pick["belt_speed_mm_s"]
    need = {"L": pick["min_time_after_L_s"], "R": pick["min_time_after_R_s"]}
    c = sorted((r for r in rows if r["CODE"] == "S"), key=lambda r: r["ENC_PICK"])
    t = [r["ENC_PICK"] / scale / v for r in c]
    table = []                                          # per plate: (L, R) -> (reserve, previous, key before)
    for i, r in enumerate(c):
        add = (1, 0) if r["HAND"] == "L" else (0, 1)
        best = {add: (np.inf, None, None)}
        for j in range(i):
            res = t[i] - t[j] - need[c[j]["HAND"]]
            if res < 0:
                continue
            for (nl, nr), (q, _p, _k) in table[j].items():
                key, val = (nl + add[0], nr + add[1]), min(q, res)
                if key not in best or val > best[key][0]:
                    best[key] = (val, j, (nl, nr))
        table.append(best)
    sets, end, q = 0, None, None
    for i, tb in enumerate(table):
        for (nl, nr), (res, _p, _k) in tb.items():
            if nl == nr and (nl > sets or (nl == sets and sets and res > q)):
                sets, end, q = nl, i, res
    i, key = end, (sets, sets)
    while i is not None:
        c[i]["CODE"] = "P"
        _, i2, key2 = table[i][key]
        i, key = i2, key2
    return sets, q


def make_rows(data, cam, part, tracks, scale, a, b):
    enc, pk = data["enc"], data["cfg"]["pick"]
    rows = []
    for t in sorted(tracks, key=lambda t: -t["belt"][0]):
        r = dict(HAND=t["hand"] or "", CODE="", FRAME="", X_A="", Y_A="", THETA="", ENC_PICK="", Y_PICK="", R_PICK="",
                 track=t)
        rows.append(r)
        whole = sorted((o for o in t["obs"] if o["whole"]), key=lambda o: o["frame"])
        if not whole:
            r["CODE"] = "E"
            continue
        o = whole[0]
        if o["rms"] > MAX_FIT_MM or o["n"] < 2:
            check(f"plate at X {o['pose'][0]:.0f}, Y {o['pose'][1]:.0f} in frame {o['frame']+1}: hole pattern fits "
                  f"only to {o['rms']:.2f} mm on {o['n']} holes. Position is not reliable.")
        x, y, th = o["pose"]
        r.update(FRAME=o["frame"] + 1, X_A=round(x, 1) + 0.0, Y_A=round(y, 1) + 0.0, THETA=wrap(round(th, 1)) + 0.0)
        if not t["up"]:
            r["CODE"] = "F"
            continue
        px, py = part.place(PICK_XY[None], o["pose"], t["look"])[0]
        n = (pk["pick_line_x_mm"] - px) / a
        r["ENC_PICK"] = int(round(enc[o["frame"]] + n))
        r["Y_PICK"] = round(py + b * n, 1) + 0.0
        r["R_PICK"] = wrap(round(wrap(th + t["look"] * PICK_DEG), 1)) + 0.0
        # a hole counts as missing when no clear view of the plate shows it
        miss = [HOLE_NAMES[i + 1] for i in range(5)
                if not any(v["hole"][i] == 1 for v in t["obs"] if v["n"] >= 2) and o["hole"][i] == 0]
        miss = (["A"] if o.get("nobore") else []) + miss
        r["miss"] = miss
        if miss:
            r["CODE"] = "H"
        elif not pk["y_min_mm"] <= r["Y_PICK"] <= pk["y_max_mm"]:
            r["CODE"] = "W"
        else:
            r["CODE"] = "S"
    for i, r in enumerate(rows):
        r["SEQ"] = i + 1
    return rows


def check_lapped(rows, part):
    for i, r in enumerate(rows):
        for s in rows[i + 1:]:
            p, q = r["track"], s["track"]
            if abs(p["belt"][0] - q["belt"][0]) > 310:
                continue
            o = p["belt"] - 400
            m = []
            for t in (p, q):
                im = np.zeros((800, 800), np.uint8)
                g = part.place(part.prof, [*(t["belt"] - o), t["theta"]], t["look"])
                cv2.fillPoly(im, [np.round(g * 16).astype(np.int32)], 1, shift=4)
                m.append(im)
            lap = m[0] & m[1]
            if cv2.erode(lap, np.ones((5, 5), np.uint8)).sum() > 0 and "P" in (r["CODE"], s["CODE"]):
                check(f"SEQ {r['SEQ']} and SEQ {s['SEQ']} seem to be lapped. Pull them apart and capture again.")


# ============================================================ output
COLUMNS = ["SEQ", "HAND", "CODE", "FRAME", "X_A", "Y_A", "THETA", "ENC_PICK", "Y_PICK", "R_PICK"]


def write_list(path, rows):
    with open(path, "w", newline="", encoding="ascii") as fh:
        w = csv.writer(fh)
        w.writerow(COLUMNS)
        for r in rows:
            w.writerow([f"{r[c]:.1f}" if isinstance(r[c], float) else r[c] for c in COLUMNS])


COLORS = {"P": (60, 230, 90), "S": (90, 190, 255), "H": (255, 150, 40), "W": (255, 235, 60), "F": (255, 90, 220),
          "E": (235, 235, 235)}

… (the rest is in the original file)
```

## overlay\_0917.pdf

[Open the file](output/overlay_0917.pdf) · PDF, 4.7 MB

13 drawn or scanned pages (4,786 KB).

## picklist\_0917.csv

[Open the file](output/picklist_0917.csv) · CSV table, 1 KB

| SEQ | HAND | CODE | FRAME | X\_A | Y\_A | THETA | ENC\_PICK | Y\_PICK | R\_PICK |
|---|---|---|---|---|---|---|---|---|---|
| 1 | L | E |   |   |   |   |   |   |   |
| 2 | L | F | 1 | 798.0 | 128.2 | -132.1 |   |   |   |
| 3 | R | F | 1 | 617.2 | -86.1 | -152.8 |   |   |   |
| 4 | R | P | 1 | 513.9 | 145.7 | -85.1 | 1862298 | 141.4 | -29.1 |
| 5 | R | H | 2 | 598.1 | -60.5 | -110.7 | 1865627 | -57.0 | -54.7 |
| 6 | L | W | 2 | 539.3 | 178.3 | -109.3 | 1865903 | 170.2 | -165.3 |
| 7 | L | H | 3 | 695.0 | 131.3 | -168.3 | 1868663 | 121.6 | 135.7 |
| 8 | L | P | 4 | 524.5 | -157.4 | -45.5 | 1874247 | -144.7 | -101.5 |
| 9 | L | W | 4 | 419.2 | 150.4 | 112.3 | 1875785 | 168.7 | 56.3 |
| 10 | L | S | 5 | 716.9 | -157.6 | 42.2 | 1876640 | -126.1 | -13.8 |
| 11 | L | P | 5 | 601.8 | 36.9 | 100.4 | 1878022 | 58.1 | 44.4 |
| 12 | L | F | 6 | 418.2 | 55.5 | 106.9 |   |   |   |
| 13 | L | P | 7 | 447.7 | -133.0 | -165.4 | 1884853 | -141.5 | 138.6 |
| 14 | R | S | 8 | 643.0 | -78.4 | 134.8 | 1886859 | -46.5 | -169.2 |
| 15 | L | P | 8 | 450.5 | -52.1 | 139.3 | 1889103 | -44.3 | 83.3 |
| 16 | R | W | 9 | 777.3 | 179.2 | 21.1 | 1890504 | 177.4 | 77.1 |
| 17 | L | S | 9 | 615.4 | -25.5 | 75.7 | 1892517 | 2.7 | 19.7 |
| 18 | R | P | 9 | 399.9 | -101.0 | 157.3 | 1894682 | -68.0 | -146.7 |
| 19 | R | F | 10 | 633.3 | 115.0 | 10.3 |   |   |   |
| 20 | L | S | 10 | 511.2 | -138.0 | 20.5 | 1897539 | -106.2 | -35.5 |
| 21 | R | P | 10 | 433.7 | 46.2 | -135.2 | 1898644 | 60.1 | -79.2 |
| 22 | L | S | 11 | 497.0 | -135.4 | 61.5 | 1901995 | -103.8 | 5.5 |
| 23 | R | P | 11 | 385.4 | 148.8 | -128.6 | 1903296 | 160.5 | -72.6 |
| 24 | R | S | 12 | 681.3 | -66.4 | -46.5 | 1904177 | -78.4 | 9.5 |
| 25 | R | W | 12 | 474.1 | 196.7 | -38.4 | 1906293 | 185.9 | 17.6 |
| 26 | L | P | 12 | 406.2 | -5.5 | -141.5 | 1907006 | -15.8 | 162.5 |
| 27 | R | S | 13 | 620.2 | 157.7 | -69.6 | 1909046 | 148.9 | -13.6 |
| 28 | L | S | 13 | 501.2 | -100.8 | 35.7 | 1910151 | -67.7 | -20.3 |
| 29 | R | P | 13 | 404.9 | 95.9 | -140.8 | 1911389 | 112.2 | -84.8 |
| 30 | R | E |   |   |   |   |   |   |   |

## release\_note\_0917.docx

[Open the file](output/release_note_0917.docx) · Word document, 40 KB

**Release note: pick list, Cell 7, run 0917**

To: Charlotte Harper, Automation Supervisor From: Robotics Technician WO 26-1246 September 18, 2026

**The list may be loaded on Monday, but only after the belt scale in cell7_config.json is corrected and the checks below pass.** The scale in use, 10.63 counts/mm, is 2.5 % too high. A position worked out with it is 37 to 42 mm wrong at the pick line; the limit is 3 mm. The list already uses the correct scale. The robot controller does not have it yet.

**The run yields 5 complete sets** (5 L and 5 R). This is the count for Soo-ah Moreno. Each missed pick costs one set.

##### At the cell on Monday, in this order

1.  **Config.** Controls loads the new belt scale on the robot controller and the vision PC (request 1). Without it, do not run.

2.  **Belt, before anything moves.** Encoder reads 1,845,900 within 10 counts. If it was powered down and lost the count, capture again. Dwight King walks the belt with the overlay: every plate where it is shown, none moved. Tag 0463 is his and he is on second shift, so its removal for first shift has to be arranged.

3.  **Pointer, belt standing.** UTOOL 9 over the locator hole of SEQ 4, first line of the table.

4.  **Jog forward to 1,858,000** at run speed, with the hand tach on the belt: 100 mm/s, and not over 105. Stop, then pointer again, lines 2 and 3 of the table.

5.  **Gripper.** Check UTOOL 4 on the pin. The last check in the log is May 6.

6.  **Load the list with the belt stopped and start from there.** No jog back. SEQ 4 is picked about 4 s after start, the last plate (SEQ 29) at about 51 s.

| **Encoder count** | **Pointer over locator hole (datum B) of** | **X, UFRAME 2** | **Y, UFRAME 2** | **What it proves**                   |
|-------------------|--------------------------------------------|-----------------|-----------------|--------------------------------------|
| 1,845,900         | SEQ 4                                      | 494.3           | 32.9            | Camera calibration, plates not moved |
| 1,858,000         | SEQ 4                                      | 1661.0          | 41.3            | Belt scale and direction             |
| 1,858,000         | SEQ 7                                      | 921.5           | 110.9           | The same, second plate               |

If the belt stops at another count, add 0.0964 mm to X for each count over. **More than 2 mm off at any point: do not run; capture again.** Until the run is done, nobody re-teaches UFRAME 2, tracks or tensions the belt, or touches the camera. Any of these voids the list.

##### Why 5 sets and not more

| **Code** | **Plates** | **SEQ**                              | **Reason**                                                           |
|----------|------------|--------------------------------------|----------------------------------------------------------------------|
| P        | 10         | 4, 8, 11, 13, 15, 18, 21, 23, 26, 29 | Picked                                                               |
| S        | 8          | 10, 14, 17, 20, 22, 24, 27, 28       | Good, but too close behind another pick, or no partner               |
| W        | 4          | 6, 9, 16, 25                         | Cross the pick line at Y +168.7 to +185.9; the window ends at +165.0 |
| F        | 4          | 2, 3, 12, 19                         | Flange down                                                          |
| H        | 2          | 5, 7                                 | A 9 mm hole was not punched                                          |
| E        | 2          | 1, 30                                | First and last plate, never whole in a picture                       |

The limit is the robot’s rack time, not the plates. 18 of the 30 plates are good and in reach (10 L, 8 R), but at 100 mm/s no more than 10 of them can be picked with 2.9 s after each L and 3.4 s after each R. I checked every combination: 6 sets are not possible and only this one gives 5. Even with all 28 whole plates good and in reach it would still be 5. The tightest pick, SEQ 26, has 0.18 s to spare, so the plan holds up to 105 mm/s. A slower belt would give more (6 sets at 66 mm/s, 7 at 63), but that needs a change to CI-7-04 and a new list.

##### Accuracy at the pick

**In the list: within 0.5 mm and 0.2°.** This rests on: 11 pointer touch-ups that fit the dot plate to 0.15 mm rms, 0.26 mm worst; 24 plates seen in two or three frames, which follow one steady belt motion to 0.01 mm; and the hole spacing of the plates, which matches the drawing to about 0.01 %, which also confirms the belt height.

**At the cup: I expect within 1.5 mm and 0.5°**, against limits of 3 mm and 2°. The extra 1 mm is my allowance for UTOOL 4, valve timing (10 ms is 1 mm of belt) and belt speed. None of these can be measured from the files, and no pick has been made with this list. The pointer check and the first pick are the proof.

##### What I found in the setup

- **Belt scale.** The head pulley was relagged on August 26, from 1/8 to 3/16 in. (WO 26-1163). The pulley is larger, so there are fewer counts per mm. The scale was last taped on March 10 and not checked after. Please add a belt scale check to any work on the head pulley or encoder.

- **The belt runs 0.41° off UFRAME 2 X**, 7 mm of Y per meter, or 11 to 12 mm between picture and pick. UFRAME 2 was retaught off the shimmed rail on August 28. The list allows for it; without that, SEQ 8 and 13 would wrongly be refused and SEQ 6 and 9 wrongly accepted. Maintenance should look at rail and tracking, but after this run.

- **The dot plate stood 25.4 mm above the belt** on its blocks. Read at that height, pick centers would be up to 4 mm off. The program corrects for it from the touch-up Z, so the touch-up file must always go with its dot plate image. Repeat both after any camera move.

- **Belt speed at capture** works out at 58 mm/s from the trigger log, not 100. This does not harm the list, but it is why the speed is measured in step 4.

- **Frame 9 came late**, 5,214 counts after frame 8 instead of 4,150. The pictures confirm the count and no plate was missed. The cause is not in the files.

- **SEQ 5 and SEQ 7** will go round again through the return tote. Take them out after the run.

##### The program on later runs

python make_picklist.py \<input folder\> picklist\_\<run\>.csv --overlay overlay\_\<run\>.pdf. The overlay is optional. It measures the belt scale from each run and compares it with the config. It stops without a list if calibration or scale cannot be trusted, and prints CHECK lines for anything a person must look at first. I tested it on run 0917 and on altered copies of it (frames removed, holes filled in, darker picture), not on a second real run.

##### Requests to forward

[TABLE]
