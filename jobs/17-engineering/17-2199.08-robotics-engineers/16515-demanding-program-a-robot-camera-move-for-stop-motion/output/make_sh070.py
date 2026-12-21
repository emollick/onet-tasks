#!/usr/bin/env python3
"""
TO MAKE THE MOVE FILE, OPEN A TERMINAL IN THIS FOLDER AND TYPE:     python3 make_sh070.py

Keep this program in the same folder as Michael's previs, Astrid's sheet, Steven's set list, Soo-ah's
lens numbers and the touch-offs (or beside a folder called "inputs" that holds them). It uses the
NEWEST touchoff_*.csv it finds, checks the whole move, and writes sh070_move.csv next to itself.
If any check fails it says why in plain words and does not write a move file.

Needs Python 3.9 or later and three add-ons, once:   python3 -m pip install numpy scipy openpyxl

After a new touch-off: save Logan's file here as touchoff_MMDD.csv, same layout as the 0611 one
(the date, "plinth hole:" and "active TCP:" in the top lines are read), and run the command again.

This is for sh070 only. All lengths in here are stage millimeters, all angles degrees.
"""
import argparse, csv, datetime, io, re, sys
from pathlib import Path
try:
    import numpy as np
    import openpyxl
    from scipy.interpolate import CubicSpline
except ImportError as e:
    sys.exit(f"Missing add-on: {e.name}.  Type:  python3 -m pip install numpy scipy openpyxl")


class Stop(Exception):
    """Something is wrong enough that no move file should be made."""


# ------------------------------------------------------------------ choices made for this shot
HOLE = 6              # the only floor plate hole where the arm can do this shot (see the note)
IMAGE_FLIP = 180      # camera hangs upside down; right way up, the wrist would scrape the table
LOCKS = [(1001, 1010), (1083, 1103), (1176, 1181)]     # Danielle, June 11, in Astrid's frame numbers
LOCK_MM, LOCK_DEG = 1.0, 0.1
DRIFT_LIMIT = 19.05   # 3/4 inch, Danielle
DRIFT_FROM, DRIFT_TO = 1010, 1083     # camera is exactly on Michael's path at both of these and outside
DRIFT_DIR = np.array([0.0, 0.0, -1.0])   # set axes: straight back, upstage, away from the tower
SET_GAP_AIM = 17.0    # room to leave between camera and set. The rule is 15; 2 spare for real life
# Where the arm goes between HOME and the shot, J1..J6. Upstage of the set, never over it.
VIA_IN = [[-116, -118, 145, -55, 25, 65]]
VIA_OUT = [[-200, -103, 142, 17, 84, 50], [-160, -102, 136, -15, 52, 38], [-116, -118, 145, -55, 25, 65]]

# ------------------------------------------------------------------ things in the stage log, not in the files
SCALE = 10.0 / 8.0                    # previs is story cm, set is 1:8, so 1 story cm = 1.25 mm on stage
TOWER_SHIFT = np.array([0, 0, -0.625]) * 25.4     # June 9: tower slid 5/8" upstage after set list rev B
M5_BAD_FROM = datetime.date(2026, 6, 9)           # June 9: M5 came up and was glued back; not where surveyed
TABLE_LAST_MOVED = datetime.datetime(2026, 6, 11, 7, 0)     # June 11, about 7 am: scrubber hit the table

# ------------------------------------------------------------------ cell sheet rev D and MP-118 rev B
DH_A = [0, -612.70, -571.55, 0, 0, 0]
DH_D = [180.70, 0, 0, 174.15, 119.85, 116.55]
DH_COS, DH_SIN = [0, 1, 1, 0, 0, 1], [1, 0, 0, 1, -1, 0]       # cos and sin of alpha 90 0 0 90 -90 0
J_MIN = np.array([-265, -180, -155, -200, -175, -190.0])
J_MAX = np.array([95, 0, 155, 120, 175, 190.0])
HOME = np.array([-90, -120, 130, -100, 90, 0.0])
HOLE_PITCH = 150.0                    # along base +Y
PROBE = 152.40
PHI = np.array([-6.0, 58.0, 72.5])    # phi mark on the optical axis, flange frame (X, Y, Z)
PARTS = [                             # name, frame, from, to, radius ("ring" = front ring, moves with focus)
    ("base column", 0, (0, 0, 0), (0, 0, 180.7), 95), ("shoulder", 1, (0, 0, 0), (0, 0, 176), 90),
    ("upper arm", 2, (612.7, 0, 176), (0, 0, 176), 75), ("elbow", 2, (0, 0, 176), (0, 0, 49), 70),
    ("forearm", 3, (571.55, 0, 49), (0, 0, 49), 60), ("wrist 1", 3, (0, 0, 49), (0, 0, 174), 50),
    ("wrist 2", 4, (0, 0, 0), (0, 0, 119.85), 48), ("wrist 3", 5, (0, 0, 0), (0, 0, 116.55), 45),
    ("camera body", 6, (-41, 58, 52), (29, 58, 52), 62), ("lens", 6, tuple(PHI), "ring", 42)]
CAMERA = ("camera body", "lens")
GAP_ARM_SET, GAP_CAM_SET, GAP_CAM_ARM = 30.0, 15.0, 40.0
PLAYER_STEP = 2.500                   # player refuses more than this between rows
OUR_STEP = 2.400
SPEED = 6.0                           # deg/s


# ================================================================== reading the files
def find_folder(given):
    here = Path(__file__).resolve().parent
    tries = [Path(given)] if given else [here, here / "inputs", here.parent / "inputs"]
    for d in tries:
        if (d / "sh070_cam_v07.csv").exists():
            return d
    raise Stop("Cannot find sh070_cam_v07.csv. Put this program in the folder with the other files.")


def read_previs(folder):
    rows = []
    for line in (folder / "sh070_cam_v07.csv").read_text().splitlines():
        if line[:1].isdigit():
            rows.append([float(x) for x in line.split(",")])
    a = np.array(rows)
    if np.abs(a[:, 6]).max() > 1e-6:
        raise Stop("Michael's camera has roll in it. This program assumes a level horizon.")
    return a


def read_sheet(folder):
    """Astrid's sheet: frame list, and where the frames were added at the porch."""
    ws = openpyxl.load_workbook(folder / "sh070_xsheet.xlsx", data_only=True).active
    frames, hold = [], None
    for r in ws.iter_rows(min_row=6, values_only=True):
        if isinstance(r[0], (int, float)):
            frames.append(int(r[0]))
            m = re.match(r"HOLD \+(\d+)x", str(r[5] or ""))
            if m:
                hold = (int(r[0]), int(m.group(1)))
    if hold is None or frames != list(range(frames[0], frames[-1] + 1)):
        raise Stop("Cannot read the frame list or the added hold from Astrid's sheet.")
    return frames, hold


def read_set(folder):
    """Steven's boxes in mm as {name: (lo, hi, stands on)}, tower in its June 9 place; and the markers."""
    wb = openpyxl.load_workbook(folder / "sh070_set_list_revB.xlsx", data_only=True)
    ws = wb["Keep-outs (in)"]
    if "rev B" not in str(ws["A1"].value):
        raise Stop("This set list is not rev B. The tower correction in this program was for rev B only.")
    boxes = {}
    for r in ws.iter_rows(min_row=6, values_only=True):
        if r[0] and all(isinstance(v, (int, float)) for v in r[2:8]):
            lo, hi = np.array(r[2:8:2], float) * 25.4, np.array(r[3:9:2], float) * 25.4
            if r[0].startswith("Water tower"):
                lo, hi = lo + TOWER_SHIFT, hi + TOWER_SHIFT
            boxes[r[0]] = (lo, hi, r[1])
    if len(boxes) != 12 or sum(n.startswith("Water tower") for n in boxes) != 2:
        raise Stop("Expected 12 items on Steven's set list, two of them the water tower.")
    marks = {r[0]: np.array(r[1:4], float) for r in wb["Markers (mm)"].iter_rows(min_row=5, values_only=True) if r[0]}
    return boxes, marks


class Lens:
    """Soo-ah's bench sheet: entrance pupil and front ring, mm forward of the phi mark, against barrel mark."""
    def __init__(self, folder):
        ws = openpyxl.load_workbook(folder / "lens_50macro_bench.xlsx", data_only=True).active
        t = [(0.0 if r[0] == "inf" else 1.0 / r[0], r[1], r[3]) for r in ws.iter_rows(min_row=6, values_only=True)
             if r[0] == "inf" or (isinstance(r[0], (int, float)) and isinstance(r[1], (int, float)))]
        t = np.array(sorted(t))
        self.closest = 1 / t[-1, 0]
        self._pupil, self._ring = CubicSpline(t[:, 0], t[:, 1]), CubicSpline(t[:, 0], t[:, 2])

    def pupil(self, mark): return self._pupil(1 / np.asarray(mark, float))
    def ring(self, mark): return self._ring(1 / np.asarray(mark, float))

    def mark_for(self, dist):
        """Barrel mark (m, from the phi mark) that focuses `dist` mm in front of the entrance pupil."""
        m = np.asarray(dist, float) / 1000 + 0.1
        for _ in range(40):
            m = (dist + self.pupil(m)) / 1000
        return m


# ================================================================== arm geometry
def chain(q):
    """Frames 0..6 in the base frame for joint rows q (n,6). Each is (n,4,4)."""
    q = np.radians(np.atleast_2d(q))
    T = np.tile(np.eye(4), (len(q), 1, 1))
    out = [T]
    for i in range(6):
        T = T @ dh(i, q[:, i])
        out.append(T)
    return out


def dh(i, ang):
    c, s, ca, sa = np.cos(ang), np.sin(ang), DH_COS[i], DH_SIN[i]
    M = np.zeros((len(ang), 4, 4))
    M[:, 0] = np.stack([c, -s * ca, s * sa, DH_A[i] * c], 1)
    M[:, 1] = np.stack([s, c * ca, -c * sa, DH_A[i] * s], 1)
    M[:, 2, 1], M[:, 2, 2], M[:, 2, 3], M[:, 3, 3] = sa, ca, DH_D[i], 1
    return M


def joints_for(T):
    """Closed-form joint angles for flange poses T, in HOME's arm configuration, followed continuously."""
    p, R = T[:, :3, 3], T[:, :3, :3]
    w = p - DH_D[5] * R[:, :, 2]
    with np.errstate(invalid="ignore"):
        q1 = np.arctan2(w[:, 1], w[:, 0]) + np.arccos(DH_D[3] / np.hypot(w[:, 0], w[:, 1])) + np.pi / 2
        s1, c1 = np.sin(q1), np.cos(q1)
        q5 = np.arccos((p[:, 0] * s1 - p[:, 1] * c1 - DH_D[3]) / DH_D[5])
        q6 = np.arctan2(-R[:, 0, 1] * s1 + R[:, 1, 1] * c1, R[:, 0, 0] * s1 - R[:, 1, 0] * c1)
        M = np.linalg.inv(dh(0, q1)) @ T @ np.linalg.inv(dh(4, q5) @ dh(5, q6))
        x, y, a2, a3 = M[:, 0, 3], M[:, 1, 3], DH_A[1], DH_A[2]
        q3 = np.arccos((x * x + y * y - a2 * a2 - a3 * a3) / (2 * a2 * a3))
        q2 = np.arctan2(y, x) - np.arctan2(a3 * np.sin(q3), a2 + a3 * np.cos(q3))
        q4 = np.arctan2(M[:, 1, 0], M[:, 0, 0]) - q2 - q3
    q = np.degrees(np.stack([q1, q2, q3, q4, q5, q6], 1))
    if np.isnan(q).any():
        raise Stop("The arm cannot reach part of this move. Has the table or the plinth moved a long way?")
    q = np.unwrap(q, period=360, axis=0)
    for j in range(6):                                  # pick the whole turn that stays inside the soft limits
        turns = [k for k in (0, -360, 360, -720, 720) if q[:, j].min() + k >= J_MIN[j] and q[:, j].max() + k <= J_MAX[j]]
        if not turns:
            raise Stop(f"J{j + 1} would leave its soft limits. Is the touch-off right, and the plinth in hole {HOLE}?")
        q[:, j] += turns[0]
    return q


# ================================================================== where the set is, from a touch-off
def read_touchoff(path, marks):
    """Set position in the base frame (R, t), the hole it was done from, when, and a report."""
    text = path.read_text()
    when = re.search(r"touch-off\s+(\d{4}-\d\d-\d\d)\s*(?:@(\d\d:\d\d))?", text)
    hole = re.search(r"plinth hole:\s*([1-7])", text)
    tcp = re.search(r"active TCP:\s*(\w+)\s*\[([^\]]*)\]", text)
    if not (when and hole and tcp):
        raise Stop(f"{path.name}: cannot find the date, 'plinth hole:' or 'active TCP:' in the top lines.")
    when = datetime.datetime.fromisoformat(f"{when.group(1)} {when.group(2) or '00:00'}")
    tcp_off = np.array([float(v) for v in tcp.group(2).split(",")])[:3]
    tip = {}
    for line in text.splitlines():
        v = [x.strip() for x in line.split(",")]
        if v[0] in marks:
            n = np.array(v[2:11], float)
            F = chain(n[:6])[6][0]
            # Work from the joints, so it does not matter which TCP was switched on. The XYZ on the pendant
            # must still agree with the joints and the TCP named in the file, or something was miscopied.
            if np.linalg.norm(F[:3, 3] + F[:3, :3] @ tcp_off - n[6:9]) > 0.5:
                raise Stop(f"{path.name}: {v[0]} XYZ does not match its joint angles and the active TCP. Check the copying.")
            tip[v[0]] = F[:3, 3] + PROBE * F[:3, 2]
    use = [m for m in tip if not (m == "M5" and when.date() >= M5_BAD_FROM)]
    if len(use) < 3:
        raise Stop(f"{path.name}: needs at least three good markers (M5 does not count any more).")
    P, Q = np.array([marks[m] for m in use]), np.array([tip[m] for m in use])
    U, _, Vt = np.linalg.svd((P - P.mean(0)).T @ (Q - Q.mean(0)))
    R = Vt.T @ np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
    t = Q.mean(0) - R @ P.mean(0)
    miss = {m: float(np.linalg.norm(R.T @ (tip[m] - t) - marks[m])) for m in tip}
    worst = max(use, key=lambda m: miss[m])
    if miss[worst] > 0.5:
        raise Stop(f"{path.name}: the markers do not fit Steven's survey ({worst} is out by {miss[worst]:.1f} mm). "
                   "One of them has moved or was touched badly. Touch them again.")
    return dict(name=path.name, when=when, hole=int(hole.group(1)), tcp=tcp.group(1), use=use, miss=miss, R=R, t=t)


def in_hole(touch, hole):
    """Same set, seen from the arm when the plinth is in another hole."""
    return touch["R"], touch["t"] - np.array([0, HOLE_PITCH * (hole - touch["hole"]), 0])


# ================================================================== Michael's camera
class Previs:
    """Michael's camera at any (also fractional) frame of Astrid's sheet: position and the point it looks at, set axes."""
    def __init__(self, a, frames, hold):
        self.hold_at, self.added = hold
        if frames[0] != a[0, 0] or frames[-1] != a[-1, 0] + self.added:
            raise Stop("Astrid's sheet and Michael's previs do not have matching frame counts.")
        rx, ry = np.radians(a[:, 4]), np.radians(a[:, 5])
        look = np.stack([-np.sin(ry) * np.cos(rx), np.sin(rx), -np.cos(ry) * np.cos(rx)], 1)     # camera looks down -Z
        pos = a[:, 1:4] * SCALE
        Y = np.hstack([pos, pos + look * (a[:, 8] * SCALE)[:, None]])
        # Split at the still stretches so a smooth curve cannot ripple into a hold.
        f, self.parts, i = a[:, 0], [], 0
        still = np.abs(np.diff(a[:, 1:6], axis=0)).max(1) < 1e-9
        while i < len(f) - 1:
            j = i
            while j < len(f) - 1 and still[j] == still[i]:
                j += 1
            if not still[i]:
                self.parts.append((f[i], f[j], CubicSpline(f[i:j + 1], Y[i:j + 1], bc_type="clamped")))
            i = j
        if not any(a0 <= self.hold_at <= b0 for a0, b0 in zip([p[1] for p in self.parts], [p[0] for p in self.parts[1:]])):
            raise Stop("The frames Astrid added are not where Michael's camera stands still.")

    def at(self, sheet):
        sheet = np.asarray(sheet, float)
        f = np.where(sheet <= self.hold_at, sheet, np.maximum(self.hold_at, sheet - self.added))   # sheet -> previs
        out = np.zeros((len(f), 6))
        for k, (a, b, curve) in enumerate(self.parts):
            use = (f >= a) if k else np.ones(len(f), bool)
            out[use] = curve(np.clip(f[use], a, b))
        return out[:, :3], out[:, 3:]


def drift_shape(sheet, peak):
    """0 at both ends, 1 at the peak, no corner anywhere."""
    u = np.clip((np.asarray(sheet, float) - DRIFT_FROM) / (DRIFT_TO - DRIFT_FROM), 0, 1)
    c = (peak - DRIFT_FROM) / (DRIFT_TO - DRIFT_FROM)
    return (u / c) ** (6 * c) * ((1 - u) / (1 - c)) ** (6 * (1 - c))


def flange_for(eye, target, lens, pose):
    """Flange poses that put the lens's entrance pupil at `eye`, aimed at `target`, level, hung upside down."""
    v = target - eye
    d = np.linalg.norm(v, axis=1)
    z = v / d[:, None]
    right = np.cross(z, [0, 1.0, 0])
    right /= np.linalg.norm(right, axis=1)[:, None]
    up = np.cross(right, z)
    s = -1.0 if IMAGE_FLIP == 180 else 1.0
    Rs = np.stack([-s * right, s * up, z], 2)           # tool +Y is camera top, tool +X is camera left
    mark = lens.mark_for(d)
    off = np.tile(PHI, (len(d), 1))
    off[:, 2] += lens.pupil(mark)
    o = eye - np.einsum("nij,nj->ni", Rs, off)
    T = np.tile(np.eye(4), (len(d), 1, 1))
    T[:, :3, :3], T[:, :3, 3] = pose[0] @ Rs, o @ pose[0].T + pose[1]
    return T, mark


# ================================================================== clearances
def seg_box(P, Q, lo, hi):
    d, a, b = Q - P, np.zeros(len(P)), np.ones(len(P))
    def out(t):
        x = P + t[:, None] * d
        return x - np.clip(x, lo, hi)
    for _ in range(30):                                 # distance to a box is bowl-shaped along a line: bisect its slope
        m = (a + b) / 2
        up = (out(m) * d).sum(1) > 0
        a, b = np.where(up, a, m), np.where(up, m, b)
    return np.linalg.norm(out((a + b) / 2), axis=1)


def seg_seg(P1, Q1, P2, Q2):
    d1, d2, r = Q1 - P1, Q2 - P2, P1 - P2
    a, e, f = (d1 * d1).sum(1), (d2 * d2).sum(1), (d2 * r).sum(1)
    c, b = (d1 * r).sum(1), (d1 * d2).sum(1)
    den = a * e - b * b
    s = np.where(den > 1e-9, np.clip((b * f - c * e) / np.maximum(den, 1e-9), 0, 1), 0)
    t = (b * s + f) / e
    s = np.where(t < 0, np.clip(-c / a, 0, 1), np.where(t > 1, np.clip((b - c) / a, 0, 1), s))
    t = np.clip(t, 0, 1)
    return np.linalg.norm(P1 + s[:, None] * d1 - P2 - t[:, None] * d2, axis=1)


def part_lines(frames, mark, lens, only=None):
    out = {}
    for name, k, a, b, r in PARTS:
        if only and name not in only:
            continue
        T = frames[k]
        n = len(T)
        A = np.tile(np.array(a, float), (n, 1))
        B = np.tile(PHI if b == "ring" else np.array(b, float), (n, 1))
        if b == "ring":
            B[:, 2] += lens.ring(mark)
        out[name] = [np.einsum("nij,nj->ni", T[:, :3, :3], X) + T[:, :3, 3] for X in (A, B)] + [r]
    return out


def gaps_to_set(lines, boxes, pose, light_poses):
    """{(part, item): gap}. Things on the table move with the table. Lights stand on the floor or the grid, so
    they are checked where the list puts them for every touch-off on file, and the smallest gap is kept."""
    out = {}
    for name, (A, B, r) in lines.items():
        if name == "base column":
            continue
        for item, (lo, hi, stands) in boxes.items():
            poses = [pose] if stands == "Table" else light_poses
            out[name, item] = np.min([seg_box((A - t) @ R, (B - t) @ R, lo, hi) for R, t in poses], axis=0) - r
    return out


def gaps_to_arm(lines):
    return {(c, a): seg_seg(*lines[c][:2], *lines[a][:2]) - lines[c][2] - lines[a][2]
            for c in CAMERA for a in ("base column", "shoulder", "upper arm", "forearm")}


# ================================================================== building the move
def choose_drift(cam, lens, boxes, pose, lights):
    """Smallest drift past the tower that leaves SET_GAP_AIM, and the frame to peak on."""
    f = np.arange(DRIFT_FROM, DRIFT_TO + 0.01, 0.25)
    eye, tgt = cam.at(f)
    def gap(amount, peak):
        e = eye + amount * drift_shape(f, peak)[:, None] * DRIFT_DIR
        T, mark = flange_for(e, tgt, lens, pose)
        g = gaps_to_set(part_lines([None] * 6 + [T], mark, lens, CAMERA), boxes, pose, lights)
        return np.min(list(g.values()))
    before = gap(0.0, 1046)
    if before >= SET_GAP_AIM:
        return 0.0, 1046, before
    best = (np.inf, 1046)
    for peak in range(1042, 1053, 2):
        if best[0] < np.inf and gap(best[0] - 0.02, peak) < SET_GAP_AIM:
            continue                                    # this peak cannot beat what we have
        lo, hi = 0.0, DRIFT_LIMIT
        if gap(hi, peak) < SET_GAP_AIM:
            continue
        while hi - lo > 0.005:
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if gap(mid, peak) >= SET_GAP_AIM else (mid, hi)
        best = (hi, peak)
    if best[0] == np.inf:
        raise Stop("The camera cannot clear the set inside Danielle's 3/4 inch. Has the tower or the table moved again?")
    return best[0], best[1], before


def travel(points):
    """Pass rows through the given joint positions, corners rounded, first and last exact."""
    pts = np.array(points, float)
    rows = [pts[:1]]
    for a, b in zip(pts[:-1], pts[1:]):
        n = int(np.ceil(np.abs(b - a).max() / 2.2))
        rows.append(a + np.arange(1, n + 1)[:, None] / n * (b - a))
    r = np.vstack(rows)
    half = [min(i, len(r) - 1 - i, 5) for i in range(len(r))]
    return np.array([r[i - h:i + h + 1].mean(0) for i, h in enumerate(half)])


def build(cam, frames, lens, pose, amount, peak):
    """Rows as (type, frame, joints, focus)."""
    f = np.arange(frames[0], frames[-1] + 0.01, 0.125)  # follow the true path finely; keep only what the player needs
    eye, tgt = cam.at(f)
    T, mark = flange_for(eye + amount * drift_shape(f, peak)[:, None] * DRIFT_DIR, tgt, lens, pose)
    q = joints_for(T)
    rows = [("P", "", j, mark[0]) for j in travel([HOME, *VIA_IN, q[0]])[:-1]]
    for i in range(0, len(f), 8):
        rows.append(("X", int(round(f[i])), q[i], mark[i]))
        if i + 8 < len(f):
            step = np.abs(q[i + 8] - q[i]).max()
            for parts in (1, 2, 4, 8):
                idx = np.arange(i, i + 9, 8 // parts)
                if np.abs(np.diff(q[idx], axis=0)).max() <= OUR_STEP:
                    break
            else:
                raise Stop(f"The arm would have to move {step:.0f} degrees between two frames near {f[i]:.0f}.")
            rows += [("P", "", q[k], mark[k]) for k in idx[1:-1]]
    rows += [("P", "", j, mark[-1]) for j in travel([q[-1], *VIA_OUT, HOME])[1:]]
    return rows


def as_text(rows, made_by):
    n_x = sum(r[0] == "X" for r in rows)
    s = io.StringIO()
    s.write(f"#shot=sh070\n#hole={HOLE}\n#image_flip={IMAGE_FLIP}\n#exposures={n_x}\n#rows={len(rows)}\n#made_by={made_by}\n")
    s.write("row,type,frame,J1,J2,J3,J4,J5,J6,focus_m\n")
    for i, (kind, fr, q, m) in enumerate(rows, 1):
        s.write(f"{i},{kind},{fr}," + ",".join(f"{v + 0.0:.3f}" for v in np.round(q, 3)) + f",{m:.3f}\n")
    return s.getvalue()


# ================================================================== checking the finished text, as the player will read it
def check(text, cam, frames, lens, boxes, pose, lights):
    head = dict(l[1:].split("=", 1) for l in text.splitlines() if l.startswith("#"))
    rows = list(csv.DictReader(l for l in text.splitlines() if not l.startswith("#")))
    q = np.array([[float(r[f"J{j}"]) for j in range(1, 7)] for r in rows])
    focus = np.array([float(r["focus_m"]) for r in rows])
    isx = np.array([r["type"] == "X" for r in rows])
    fx = np.array([int(r["frame"]) for r in rows if r["type"] == "X"])
    bad, rep = [], {}

    # --- what the player refuses
    if np.abs(q[0] - HOME).max() > 0 or np.abs(q[-1] - HOME).max() > 0: bad.append("does not start and end at HOME")
    if (q < J_MIN).any() or (q > J_MAX).any(): bad.append("a joint is outside its soft limits")
    rep["step"] = np.abs(np.diff(q, axis=0)).max()
    if rep["step"] > PLAYER_STEP: bad.append(f"a joint moves {rep['step']:.3f} degrees in one row")
    if fx.tolist() != frames: bad.append("frames are missing, repeated or out of order")
    if int(head["exposures"]) != isx.sum() or int(head["rows"]) != len(rows): bad.append("header counts are wrong")
    if focus.min() < lens.closest: bad.append("focus is closer than the lens can go")
    if joint_signs(q) != {(1, 1, 1)}: bad.append("the arm changes configuration during the move")

    # --- clearances, sampled at least every 0.2 degree along the straight lines between rows
    qq, mm, at = [], [], []
    for i in range(len(q) - 1):
        n = max(1, int(np.ceil(np.abs(q[i + 1] - q[i]).max() / 0.2)))
        s = np.arange(n)[:, None] / n
        qq.append(q[i] + s * (q[i + 1] - q[i])); mm.append(focus[i] + s[:, 0] * (focus[i + 1] - focus[i])); at += [i] * n
    qq, mm, at = np.vstack(qq + [q[-1:]]), np.concatenate(mm + [focus[-1:]]), np.array(at + [len(q) - 1])
    lines = part_lines(chain(qq), mm, lens)
    label = np.zeros(len(q), int); label[isx] = fx; label = np.maximum.accumulate(label)
    last = np.flatnonzero(isx)[-1]
    def where(k):
        i = at[k]
        if i == last and np.abs(qq[k] - q[i]).max() < 1e-9: return f"frame {fx[-1]}"
        return "on the way out" if label[i] == 0 else "on the way home" if i >= last else f"frame {label[i]}"
    gaps = {**gaps_to_set(lines, boxes, pose, lights), **gaps_to_arm(lines)}
    rep["gaps"] = []
    for (p, item), g in gaps.items():
        need = GAP_CAM_ARM if item in ("base column", "shoulder", "upper arm", "forearm") else GAP_CAM_SET if p in CAMERA else GAP_ARM_SET
        k = int(g.argmin())
        rep["gaps"].append((g[k] - need, g[k], need, p, item, where(k)))
        if g[k] < need: bad.append(f"{p} comes within {g[k]:.1f} mm of {item}, needs {need:.0f} ({where(k)})")
    rep["gaps"].sort()

    # --- what the camera sees, worked back from the joints in the file
    T = chain(q[isx])[6]
    R = pose[0].T @ T[:, :3, :3]
    off = np.tile(PHI, (len(T), 1)); off[:, 2] += lens.pupil(focus[isx])
    eye = (T[:, :3, 3] - pose[1]) @ pose[0] + np.einsum("nij,nj->ni", R, off)
    eye0, tgt0 = cam.at(fx)
    want = (tgt0 - eye0) / np.linalg.norm(tgt0 - eye0, axis=1)[:, None]
    to_tgt = tgt0 - eye; dist = np.linalg.norm(to_tgt, axis=1)
    angle = lambda a, b: np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b), axis=1), (a * b).sum(1)))
    rep["off"] = np.linalg.norm(eye - eye0, axis=1)
    center = angle(R[:, :, 2], to_tgt / dist[:, None])
    flip = -1 if int(head["image_flip"]) == 180 else 1
    roll = np.degrees(np.arctan2(R[:, 1, 0], flip * R[:, 1, 1]))        # height of tool X, with tool Y the right way up
    sharp = np.abs(focus[isx] * 1000 - lens.pupil(focus[isx]) - dist)
    rep["frames"], rep["center"], rep["roll"], rep["sharp"] = fx, center.max(), np.abs(roll).max(), sharp.max()
    if center.max() > 0.02: bad.append("center of frame is not on Michael's center")
    if np.abs(roll).max() > 0.02: bad.append("horizon is not level")
    if sharp.max() > 1.0: bad.append("focus is off the center of frame")
    if rep["off"].max() > DRIFT_LIMIT: bad.append("camera is more than 3/4 inch off Michael's path")
    rep["locks"] = []
    for a, b in LOCKS:
        s = (fx >= a) & (fx <= b)
        turn = np.hypot(angle(R[s][:, :, 2], want[s]), roll[s])
        rep["locks"].append((a, b, rep["off"][s].max(), turn.max()))
        if rep["off"][s].max() > LOCK_MM or turn.max() > LOCK_DEG: bad.append(f"frames {a}-{b} are not Michael's view")

    # --- how long the arm itself takes
    sec = np.abs(np.diff(q, axis=0)).max(1) / SPEED
    first = np.flatnonzero(isx)[0]
    rep["time"] = (sec[:first].sum(), sec[first:last].sum() + 2.0 * isx.sum(), sec[last:].sum())
    rep["limit"] = np.minimum(q - J_MIN, J_MAX - q).min(0)
    rep["rows"], rep["x"] = len(rows), int(isx.sum())
    return bad, rep


def joint_signs(q):
    """Shoulder, elbow and wrist side for every row; must stay HOME's, (1, 1, 1)."""
    T = chain(q)
    w = T[4][:, :3, 3]                                   # wrist center side of the shoulder
    ahead = -(w[:, 0] * np.cos(np.radians(q[:, 0])) + w[:, 1] * np.sin(np.radians(q[:, 0])))
    return set(zip(np.sign(ahead).astype(int), np.sign(q[:, 2]).astype(int), np.sign(q[:, 4]).astype(int)))


# ================================================================== run
def main():
    ap = argparse.ArgumentParser(description="Makes sh070_move.csv.")
    ap.add_argument("folder", nargs="?", help="folder with the input files (normally not needed)")
    ap.add_argument("--date", default=datetime.date.today().isoformat(), help="date for the file header")
    arg = ap.parse_args()
    out = Path(__file__).resolve().parent / "sh070_move.csv"
    try:
        folder = find_folder(arg.folder)
        frames, hold = read_sheet(folder)
        cam, lens = Previs(read_previs(folder), frames, hold), Lens(folder)
        boxes, marks = read_set(folder)
        touches = sorted((read_touchoff(p, marks) for p in folder.glob("touchoff_*.csv")), key=lambda t: t["when"])
        if not touches or touches[-1]["when"] < TABLE_LAST_MOVED:
            raise Stop("There is no touch-off from after the table was knocked on June 11.")
        now = touches[-1]
        if len(touches) > 1:
            jump = np.linalg.norm(in_hole(now, HOLE)[1] - in_hole(touches[-2], HOLE)[1])
            if jump > 75:
                raise Stop(f"{now['name']} puts the set {jump:.0f} mm from where {touches[-2]['name']} had it. "
                           "Is the plinth hole number at the top of the file right?")
        pose, lights = in_hole(now, HOLE), [in_hole(t, HOLE) for t in touches]
        amount, peak, before = choose_drift(cam, lens, boxes, pose, lights)
        text = as_text(build(cam, frames, lens, pose, amount, peak), f"y.lucas {arg.date}")
        bad, rep = check(text, cam, frames, lens, boxes, pose, lights)
        if bad:
            raise Stop("The finished move failed its checks:\n  - " + "\n  - ".join(bad))
    except Stop as e:
        print(f"\nNO MOVE FILE MADE.\n{e}")
        if out.exists():
            old = out.with_name("sh070_move_OLD_do_not_load.csv")
            out.replace(old)
            print(f"The earlier move file has been renamed {old.name} so nobody loads it by mistake.")
        sys.exit(1)
    with open(out, "w", newline="\n") as fh:
        fh.write(text)

    inch = lambda mm: f'{mm:.1f} mm ({mm / 25.4:.2f}")'
    print(f"Wrote {out.name}: {rep['x']} frames, {rep['rows']} rows, plinth hole {HOLE}, image flip {IMAGE_FLIP}.")
    print(f"Touch-off used: {now['name']}, from hole {now['hole']}, active TCP {now['tcp']}, markers {', '.join(now['use'])}"
          f" (fit within {max(now['miss'][m] for m in now['use']):.2f} mm).")
    if "M5" in now["miss"] and "M5" not in now["use"]:
        print(f"  M5 not used: it sits {now['miss']['M5']:.1f} mm from where Steven surveyed it.")
    print(f"Past the tower: Michael's own path leaves {inch(before)}. Camera drifts up to {inch(rep['off'].max())}, most at "
          f"frame {rep['frames'][rep['off'].argmax()]}; off his path only between {DRIFT_FROM} and {DRIFT_TO}.")
    for a, b, mm, deg in rep["locks"]:
        print(f"Locked {a}-{b}: within {mm:.3f} mm and {deg:.4f} deg of Michael.")
    print(f"Every frame: center within {rep['center']:.4f} deg, roll {rep['roll']:.4f} deg, focus within {rep['sharp']:.2f} mm.")
    print(f"Biggest joint step {rep['step']:.3f} deg. Closest to a soft limit: " +
          ", ".join(f"J{j + 1} {v:.1f}" for j, v in enumerate(rep["limit"])) + " deg.")
    print("Tightest places (gap / needed):")
    for _, g, need, p, item, w in rep["gaps"][:8]:
        print(f"  {g:6.1f} / {need:.0f} mm   {p} to {item}, {w}")
    a, b, c = rep["time"]
    print(f"Arm time: {a:.0f} s from HOME to the first frame, {b / 60:.1f} min for the frames with no animating, {c:.0f} s home.")
    if now["hole"] != HOLE:
        print(f"\n*** FOR THE EMPTY-PORCH RUN ONLY. This touch-off was done from hole {now['hole']} and the plinth has to move to hole {HOLE}.\n"
              f"*** Move it, touch off M1, M3 and M6 again from hole {HOLE}, and run this again before the first real frame.")


if __name__ == "__main__":
    main()
