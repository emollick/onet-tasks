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
MEANING = {"P": "pick", "S": "good, not picked", "H": "hole missing", "W": "outside Y window", "F": "flange down",
           "E": "never whole in view"}


def font(size, bold=False):
    for n in (("arialbd.ttf", "DejaVuSans-Bold.ttf") if bold else ("arial.ttf", "DejaVuSans.ttf")):
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size)
    except TypeError:
        return ImageFont.load_default()


def draw_overlay(path, data, cam, part, rows, a, b):
    """Letter landscape, one page per frame, picture as the camera sees it (downstream is to the left)."""
    S, X0, Y0, PW, PH = 1.45, 172, 112, 2200, 1700
    enc, pages = data["enc"], []
    H, W = data["frames"][0].shape
    for k, g in enumerate(data["frames"]):
        im = Image.fromarray(np.clip(g.astype(float) * 0.85, 0, 255).astype(np.uint8)).resize(
            (int(W * S), int(H * S)), Image.BILINEAR).convert("RGB")
        dr = ImageDraw.Draw(im)
        for r in rows:
            t = r["track"]
            o = next((v for v in t["obs"] if v["frame"] == k and v["n"] >= 3), None)
            pose = o["pose"] if o else np.array([*(t["belt"] + np.array([a, b]) * (enc[k] - enc[0])), t["theta"]])
            if not cam.near(pose):
                continue
            up = t["up"] is not False
            to = lambda xy, z: [tuple(v) for v in cam.project(np.c_[part.place(np.atleast_2d(xy), pose, t["look"]),
                                                                     np.full(len(np.atleast_2d(xy)), z)]) * S]
            rim = np.array(to(part.prof, FLANGE_H))
            inside = (rim[:, 0] > 0) & (rim[:, 0] < W * S) & (rim[:, 1] > 0) & (rim[:, 1] < H * S)
            if not inside.any():
                continue
            col = COLORS[r["CODE"]]
            dr.line([tuple(v) for v in rim] + [tuple(rim[0])], fill=col, width=5, joint="curve")
            if r["CODE"] == "P":
                th = np.linspace(0, 2 * np.pi, 40)
                R = rot(PICK_DEG)
                for u, v in ((70, 30), (70, -30), (-70, 30), (-70, -30)):
                    c = PICK_XY + R @ [u, v]
                    dr.line(to(c + 12.5 * np.c_[np.cos(th), np.sin(th)], FACE_T), fill=col, width=3)
                p0, p1 = to(np.array([PICK_XY, PICK_XY + R @ [95, 0]]), FACE_T)
                h1, h2 = to(np.array([PICK_XY + R @ [78, 8], PICK_XY + R @ [78, -8]]), FACE_T)
                dr.line([p0, p1], fill=(255, 60, 60), width=6)
                dr.polygon([p1, h1, h2], fill=(255, 60, 60))
                dr.line([p0[0] - 20, p0[1], p0[0] + 20, p0[1]], fill=(255, 255, 255), width=4)
                dr.line([p0[0], p0[1] - 20, p0[0], p0[1] + 20], fill=(255, 255, 255), width=4)
            text = f"{r['SEQ']} {r['CODE']}"
            f = font(40, True)
            bb = dr.textbbox((0, 0), text, font=f)
            bw, bh = bb[2] - bb[0] + 22, bb[3] - bb[1] + 18
            spots = np.array(to(np.array([[80, -32], [-78, 8], [0, 0], [-35, -80], [0, 72], [110, -5]]), FACE_T if up else FLANGE_H))
            ok = [(x, y) for x, y in spots if bw / 2 < x < W * S - bw / 2 and bh / 2 < y < H * S - bh / 2]
            if ok:
                cx, cy = ok[0]
            else:                                       # only a sliver shows
                cx, cy = rim[inside].mean(0)
            cx = min(max(cx, bw / 2 + 4), W * S - bw / 2 - 4)
            cy = min(max(cy, bh / 2 + 4), H * S - bh / 2 - 4)
            dr.rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], fill=(0, 0, 0), outline=col, width=3)
            dr.text((cx - bw / 2 + 11 - bb[0], cy - bh / 2 + 9 - bb[1]), text, font=f, fill=col)
        pg = Image.new("RGB", (PW, PH), "white")
        pg.paste(im, (X0, Y0))
        d = ImageDraw.Draw(pg)
        d.text((X0, 34), f"Cell 7   Run {data['run']}   Frame {k+1} of {len(data['frames'])}", font=font(44, True), fill="black")
        tx = f"Encoder count at trigger {int(enc[k]):,}"
        d.text((X0 + W * S - d.textlength(tx, font=font(34)), 42), tx, font=font(34), fill="black")
        ym = Y0 + H * S / 2
        d.polygon([(30, ym), (70, ym - 30), (70, ym + 30)], fill="black")
        d.line([70, ym, 115, ym], fill="black", width=14)
        lab = Image.new("RGB", (420, 44), "white")
        ld = ImageDraw.Draw(lab)
        ld.text((210 - ld.textlength("DOWNSTREAM, +X", font=font(32, True)) / 2, 2), "DOWNSTREAM, +X", font=font(32, True), fill="black")
        pg.paste(lab.rotate(90, expand=True), (50, int(ym - 480)))
        x = X0
        for c in "PSHWFE":
            s = f"{c}  {MEANING[c]}"
            d.rectangle([x, PH - 41, x + 24, PH - 17], fill=COLORS[c], outline="black")
            d.text((x + 34, PH - 46), s, font=font(27), fill="black")
            x += 34 + d.textlength(s, font=font(27)) + 32
        d.text((X0, PH - 86), "Plates to be picked: white cross = pick center, red arrow = tool +X, small rings = cups.   "
               "Label = SEQ and CODE.", font=font(27), fill="black")
        pages.append(pg)
    pages[0].save(path, save_all=True, append_images=pages[1:], resolution=200, quality=88,
                  title=f"Cell 7 run {data['run']} overlay")


def process(folder, run=None, override=None):
    data = read_inputs(folder, run)
    cam = calibrate(data)
    part = Part(data["prof"], data["holes"])
    lo, hi = levels(data["frames"])
    dets = [find_plates(g, cam, part, lo, hi) for g in data["frames"]]
    cs = data["cfg"]["encoder"]["counts_per_mm"]
    a, b, _ = measure_motion(dets, data["enc"], cs, override)
    for _ in range(2):
        CHECKS.clear()
        tracks = build_tracks(dets, data["enc"], a, b)
        a, b, mo = refine_motion(tracks, data["enc"], a, b, override)
    for t in tracks:
        o = next((v for v in t["obs"] if v["whole"]), max(t["obs"], key=lambda v: (v["n"], v["margin"])))
        t["belt"] = o["pose"][:2] - np.array([a, b]) * (data["enc"][o["frame"]] - data["enc"][0])
        t["theta"] = o["pose"][2]
    more, other = leftovers(data, cam, part, tracks, lo, hi, a, b)
    tracks += more
    scale = 1 / a
    if abs(cs / scale - 1) > SCALE_WARN:
        check(f"belt scale: config {cs:.3f} counts/mm, this run measures {scale:.3f} ({(cs/scale-1)*100:+.1f} %). "
              "The list uses the measured value. The robot controller must have it too before the list is run.")
    rows = make_rows(data, cam, part, tracks, scale, a, b)
    sets, reserve = plan(rows, scale, data["cfg"]["pick"])
    check_lapped(rows, part)
    return dict(data=data, cam=cam, part=part, rows=rows, sets=sets, reserve=reserve, a=a, b=b, scale=scale,
                motion=mo, other=other)


def main():
    ap = argparse.ArgumentParser(description="Cell 7 pick list from one captured run (CI-7-04 Rev D).")
    ap.add_argument("folder", help="folder with the input files")
    ap.add_argument("list", help="name of the pick list to write, e.g. picklist_0917.csv")
    ap.add_argument("--overlay", metavar="PDF", help="also write the overlay, one page per frame")
    ap.add_argument("--run", help="run number, when the folder holds more than one run")
    ap.add_argument("--counts-per-mm", type=float, help="belt scale to use instead of the measured one")
    o = ap.parse_args()
    for p in (o.list, o.overlay):
        if p and re.match(r"(run_|cal_|cell7_|BSP-)", os.path.basename(p), re.I):
            stop(f"{p} has the name of an input file. Name the list picklist_<run>.csv")
    try:
        if os.path.exists(o.list):
            os.remove(o.list)                           # never leave an old list behind a failed run
    except OSError:
        stop(f"{o.list} is open in another program. Close it and start again.")
    s = process(o.folder, o.run, o.counts_per_mm)
    cam, mo, rows = s["cam"], s["motion"], s["rows"]
    if os.path.basename(o.list) != f"picklist_{s['data']['run']}.csv":
        check(f"CI-7-04 wants the name picklist_{s['data']['run']}.csv for this run")
    write_list(o.list, rows)
    if o.overlay:
        draw_overlay(o.overlay, s["data"], cam, s["part"], rows, s["a"], s["b"])

    print(f"Run {s['data']['run']}: {len(s['data']['frames'])} frames, {len(rows)} plates, {s['other']} sightings of other objects")
    print(f"Camera:  dot plate {cam.n_dots} dots, {cam.rms_px:.3f} px rms; touch-up {cam.touch_rms:.2f} mm rms, "
          f"{cam.touch_max:.2f} worst; dots at Z {cam.dot_z:.1f}; lens {cam.C[2]:.0f} mm above belt, tilt {cam.tilt:.1f} deg")
    print(f"Belt:    {s['scale']:.3f} counts/mm measured on {mo['n']} plates seen twice or more; config "
          f"{s['data']['cfg']['encoder']['counts_per_mm']:.3f}; travel {np.degrees(np.arctan2(s['b'], s['a'])):+.2f} deg to X; "
          f"plates follow within {mo['max']:.2f} mm")
    print("Codes:   " + "  ".join(f"{c} {sum(r['CODE'] == c for r in rows)}" for c in "PSHWFE"))
    for r in rows:
        if r.get("miss"):
            print(f"         SEQ {r['SEQ']}: no hole at {', '.join(r['miss'])} (degrees on BSP-1014, A bore, B locator)")
    print(f"Sets:    {s['sets']} complete" + (f", tightest pick has {s['reserve']:.2f} s to spare" if s["sets"] else ""))
    p = [r["ENC_PICK"] for r in rows if r["CODE"] == "P"]
    if p:
        print(f"Start:   belt must stand below count {min(p)} with the plates untouched since capture")
    for c in CHECKS:
        print("CHECK:   " + c)
    print(f"Written: {o.list}" + (f", {o.overlay}" if o.overlay else ""))


if __name__ == "__main__":
    main()
