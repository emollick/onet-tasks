"""Shared routines for the PX-5 tool: reading files, standardising scans, prediction.

Used by px5_predict.py (daily use) and build_models.py (model building).
Needs only numpy, scipy, pandas and openpyxl.
"""
import json
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.ndimage import convolve1d
from scipy.optimize import least_squares
from scipy.signal import savgol_filter

WL = np.arange(1100, 2201, 2).astype(float)          # PX-5 wavelength axis, nm

# Wavelengths used by the models. 1680-1810 nm is left out: the C-H band there is above 2 AU in
# the 5 mm cell, beyond the linear range of the analyzer and flattened by stray light.
USED = ((WL >= 1330) & (WL <= 1680)) | ((WL >= 1810) & (WL <= 2180))
CS2_FIT = ((WL >= 1110) & (WL <= 1680)) | ((WL >= 1800) & (WL <= 2190))
CH = (WL >= 1150) & (WL <= 1250)                      # C-H band used to scale for path length
PEAK = (WL >= 1715) & (WL <= 1735)                    # strongest C-H band, used to find bubbles

BUBBLE_AU = 2.3      # a full 5 mm cell gives 2.5 to 2.6 AU here; scans with bubbles give 1.4 to 1.7
CHECK = "CS-2"


# ---------------------------------------------------------------- reading
def read_scans(path):
    """PX-5 export -> (table of scan details, absorbance matrix)."""
    d = pd.read_csv(path)
    need = ["scan_id", "sample_id", "scan_no", "scanned_at"]
    miss = [c for c in need if c not in d.columns]
    if miss:
        raise ValueError("The scan file has no column " + ", ".join(miss) + ".")
    cols = [str(int(w)) for w in WL]
    if any(c not in d.columns for c in cols):
        raise ValueError("The scan file does not hold absorbance at 1100 to 2200 nm, every 2 nm.")
    info = d[need].copy()
    info["sample_id"] = info["sample_id"].astype(str).str.strip()
    info["scanned_at"] = pd.to_datetime(info["scanned_at"])
    return info, d[cols].to_numpy(float)


def read_log(path):
    """Sample log -> one table, all sheets together, short column names."""
    names = {"sample id": "id", "run": "run", "stage": "stage", "feed": "feed", "sequence": "seq",
             "gc total": "tot", "gc free": "fg", "methanol": "meoh", "water": "water",
             "cell temp": "temp", "remarks": "remarks"}
    out = []
    for _, d in pd.read_excel(path, sheet_name=None).items():
        ren = {}
        for c in d.columns:
            for k, v in names.items():
                if str(c).strip().lower().startswith(k):
                    ren[c] = v
        d = d.rename(columns=ren)
        if {"id", "run", "stage", "feed", "seq"} <= set(d.columns):
            out.append(d[[c for c in names.values() if c in d.columns]])
    if not out:
        raise ValueError("No sheet of the sample log has Sample ID, Run, Stage, Feed and Sequence.")
    d = pd.concat(out, ignore_index=True)
    d = d[d["id"].notna()].copy()
    for c in ("id", "run", "stage", "feed", "seq"):
        d[c] = d[c].fillna("").astype(str).str.strip()
    return d


def feed_codes(text):
    """'F-02 70 / F-09 30' -> ['F-02', 'F-09']"""
    return [p.split()[0] for p in str(text).split("/") if p.strip()]


# ---------------------------------------------------------------- check standard CS-2
def fit_cs2(x, ref):
    """Shift (nm), path ratio and leftover misfit (mAU) of a CS-2 scan against the reference scan."""
    spl = CubicSpline(WL, ref)
    tilt = (WL - 1600) / 500

    def miss(p):
        return (x - p[1] * spl(WL - p[0]) - p[2] - p[3] * tilt)[CS2_FIT]

    r = least_squares(miss, [0.0, 1.0, 0.0, 0.0], x_scale=[0.1, 0.01, 0.01, 0.01])
    return float(r.x[0]), float(r.x[1]), float(1000 * np.std(miss(r.x)))


def cs2_states(info, A, ref, jump_nm=0.20, jump_path=0.008):
    """Group CS-2 sessions into analyzer states. A new state starts when a session moves by more
    than jump_nm or jump_path from the running mean, as after the service of 17 November 2026."""
    q = np.where((info.sample_id == CHECK).to_numpy())[0]
    if len(q) == 0:
        return []
    states = []
    for day, ix in pd.Series(q).groupby(info.scanned_at.iloc[q].dt.normalize().to_numpy()):
        f = np.array([fit_cs2(A[i], ref) for i in ix])
        m = f.mean(0)
        if states:
            s = states[-1]
            if abs(m[0] - np.mean(s["shift_all"])) <= jump_nm and abs(m[1] - np.mean(s["path_all"])) <= jump_path:
                s["shift_all"] += list(f[:, 0]); s["path_all"] += list(f[:, 1]); s["rms_all"] += list(f[:, 2])
                s["last"] = day
                continue
        states.append(dict(start=day, last=day, shift_all=list(f[:, 0]), path_all=list(f[:, 1]), rms_all=list(f[:, 2])))
    for s in states:
        s["shift"], s["path"], s["rms"] = (float(np.mean(s[k])) for k in ("shift_all", "path_all", "rms_all"))
        s["n"] = len(s["shift_all"])
    return states


def state_for(states, when):
    """State in force at a scan time: the last one that started on or before that day."""
    ok = [s for s in states if s["start"] <= pd.Timestamp(when).normalize()]
    return ok[-1] if ok else states[0]


def to_reference(x, shift, path):
    """Put a scan on the wavelength scale and path length of the reference state."""
    return CubicSpline(WL, x)(WL + shift) / path


# ---------------------------------------------------------------- bench scan -> PX-5 scan
FINE = np.arange(1100, 2220.1, 0.5)


def bench_to_px5(wn, x, shift, fwhm, path, stray):
    """What the PX-5 would read for a sample scanned on the bench instrument: wavenumber to
    wavelength, longer path, wider slit, stray light, wavelength offset."""
    f = CubicSpline(1e7 / wn, x)(np.clip(FINE, None, 1e7 / wn[-1])) * path
    k = np.arange(-40, 40.5, 0.5)
    g = np.exp(-0.5 * (k / (fwhm / 2.35482)) ** 2)
    t = convolve1d(10 ** (-f), g / g.sum(), mode="nearest")
    y = -np.log10(np.maximum((t + stray) / (1 + stray), 1e-6))
    return CubicSpline(FINE, y)(WL - shift)


# ---------------------------------------------------------------- treatment before the models
def features(M, ch_ref):
    """First derivative (22 nm window), scaled on the 1210 nm C-H band, used wavelengths only."""
    M = np.atleast_2d(M)
    s = savgol_filter(M, 15, 2, deriv=1, axis=1)[:, CH] @ ch_ref / (ch_ref @ ch_ref)
    return savgol_filter(M, 11, 2, deriv=1, axis=1)[:, USED] / s[:, None]


def project(F, V):
    """Take out the directions in which only the instrument or the cell fill changes."""
    return F - (F @ V.T) @ V


def total_from(bound, meoh, stage, seq, rules):
    """Total = bound glycerin from NIR + free glycerin from the rule for that stage and sequence."""
    r = [rules[s + "/" + q] for s, q in zip(stage, seq)]
    return np.array([b + k["a"] + k["b"] * max(m, 0) for b, m, k in zip(bound, meoh, r)])


class Models:
    """Fitted models, read from px5_models.json."""

    def __init__(self, path):
        with open(path, encoding="utf-8") as fh:
            self.d = json.load(fh)
        self.ref = np.array(self.d["cs2_reference"])
        self.ch = np.array(self.d["ch_reference"])
        self.V = np.array(self.d["fill_directions"])

    def prepare(self, M):
        return project(features(M, self.ch), self.V)

    def spectrum_check(self, P, group):
        """Distance from the calibration samples, 1.0 = limit. Returns the larger of two ratios."""
        o = self.d["outlier"][group]
        L = np.array(o["loadings"]); z = P - np.array(o["mean"]); t = z @ L.T
        q = ((z - t @ L) ** 2).sum(1) / o["q_limit"]
        h = ((t ** 2) / np.array(o["var"])).sum(1) / o["t_limit"]
        return np.maximum(q, h)

    def predict(self, P, group, prop):
        m = self.d["models"][group][prop]
        return P @ np.array(m["coef"]) + m["intercept"]
