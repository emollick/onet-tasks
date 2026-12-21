#!/usr/bin/env python3
"""
Spontaneously breathing patient model (ARTL-M-07 rev D) on the Oconee OA-210
============================================================================

HOW TO RUN
  Keep this script in one folder with
      <job>_subjects.xlsx      subject sheet and recording log, as the PFT lab sends them
      the recording CSV files  named as in column "File" of the recording log
  Then:   python run_patient_model.py
  It writes <job>_patient_model.xlsx into the same folder (2 to 3 minutes).

  Needs Python 3.9 or later with numpy, scipy, pandas, openpyxl, matplotlib:
      python -m pip install numpy scipy pandas openpyxl matplotlib

FOR A NEW JOB OR A NEW MASK
  1. Make a new folder with this script, the new subject sheet and the new recordings.
     Mask dead space comes from the subject sheet (VDaw column), not from this script.
  2. Read the remarks in the recording log and enter any breath to be left out in
     LEAVE_OUT below. The script stops if a remark asks for it and there is no entry.
  3. Update REQUEST below. If the device or the settings grid changed, change DEVICE, IPAPS
     or CYCLES too.
     The S/T logic itself is in simulate().

Units inside the script: cmH2O, mL, s, flow in mL/s. Resistances are kept in cmH2O/(L/s)
and divided by 1000 where they are used.
"""
import math
import re
import sys
from io import BytesIO
from pathlib import Path

try:
    import numpy as np
    import pandas as pd
    from scipy.optimize import least_squares
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError as e:
    sys.exit(f"Missing Python package: {e.name}\n"
             "Run:  python -m pip install numpy scipy pandas openpyxl matplotlib")

# ---------------------------------------------------------------------------
# 1. SETTINGS
# ---------------------------------------------------------------------------

# Breaths to leave out, from the remarks in the recording log.
# (file, block): [(time inside the breath in s, number of breaths to leave out from there)]
LEAVE_OUT = {
    ("ART-26-031_S02.csv", "PASSIVE"): [(37.0, 2)],   # cough x2: that breath and the next
    ("ART-26-031_S03.csv", "CPAP4"):   [(213.2, 1)],  # sigh
}

# Shown under the title of every sheet. Update for a new request.
REQUEST = "request OA-210-TR-014 issue 2. Model: ARTL-M-07 rev D. Device: OA-210, S/T mode, firmware 2.3."

# Settings matrix (OA-210-TR-014 issue 2, section 3)
EPAP = 4.0
IPAPS = (10.0, 14.0, 18.0, 22.0)
CYCLES = (0.15, 0.25, 0.40)       # fraction of peak flow
FACTORY_CYCLE = 0.25

# Device behavior (OA-210-TR-014 issue 2, section 2; S/T mode, firmware 2.3)
DEVICE = dict(
    trigger_flow=2.0,    # L/min, rising through this in the expiratory phase
    lockout=0.300,       # s from cycle-off
    delay=0.050,         # s from trigger to start of pressure rise
    rise=0.150,          # s, linear EPAP to IPAP
    ti_min=0.4,          # s from trigger
    ti_max=2.0,          # s from trigger
    release=0.100,       # s, linear to EPAP from cycle-off
    backup=5.0,          # s since the last breath started
)

# Acceptance limits for the bench setting (OA-210-TR-014 section 5)
PACO2_RANGE = (35.0, 45.0)        # mmHg
VT_MAX_KG = 10.0                  # mL/kg predicted body weight

# Model constants and limits (ARTL-M-07 rev D)
K_CO2 = 15.0                      # mL/mmHg
F_MIN = 6.0                       # /min
DT = 0.001                        # s (M-07: 5 ms or less)
T_RUN = 30 * 60.0                 # s
T_AVG = 5 * 60.0                  # s
SETTLE_BAND = 1.0                 # mmHg
LIMIT_RMS = 0.5                   # cmH2O
LIMIT_VT = 10.0                   # %
LIMIT_PACO2 = 4.0                 # mmHg


# ---------------------------------------------------------------------------
# 2. READING THE FILES
# ---------------------------------------------------------------------------

def find_header(ws, first):
    """Row number of the header line whose first cell is `first`."""
    for row in range(1, 30):
        if str(ws.cell(row, 1).value).strip() == first:
            return row
    sys.exit(f"Sheet '{ws.title}': no header line starting with '{first}'.")


def read_job(folder):
    """Subject sheet and recording log."""
    from openpyxl import load_workbook
    books = [p for p in folder.glob("*_subjects.xlsx") if not p.name.startswith("~")]
    if len(books) != 1:
        sys.exit(f"Expected one *_subjects.xlsx in {folder}, found {len(books)}.")
    wb = load_workbook(books[0], data_only=True)
    job = books[0].name[:-len("_subjects.xlsx")]

    ws = wb["Subjects"]
    head = find_header(ws, "Subject")
    names = [str(c.value or "") for c in ws[head]]

    def col(start):
        hit = [i for i, n in enumerate(names) if n.lower().startswith(start.lower())]
        if len(hit) != 1:
            sys.exit(f"Subject sheet: expected one column starting '{start}', found {len(hit)}.")
        return hit[0]

    cols = dict(sex=col("Sex"), height=col("Height"), dx=col("Diagnosis"),
                paco2=col("PaCO2"), vco2=col("VCO2"), vd=col("VDaw"), fa=col("fA"),
                gp=col("Gp"), gf=col("Gf"))
    subjects = {}
    for row in ws.iter_rows(min_row=head + 1, values_only=True):
        if not row[0] or row[cols["paco2"]] is None:      # blank line or footnote
            continue
        s = {k: row[c] for k, c in cols.items()}
        s["gp"] /= 100.0                                  # %/mmHg to 1/mmHg
        s["gf"] /= 100.0
        if s["sex"] not in ("M", "F"):
            sys.exit(f"{row[0]}: sex must be M or F for predicted body weight.")
        s["pbw"] = (50.0 if s["sex"] == "M" else 45.5) + 2.3 * (s["height"] / 2.54 - 60)
        subjects[str(row[0])] = s

    ws = wb["Recording log"]
    head = find_header(ws, "File")
    names = [c.value for c in ws[head]]
    log = []
    for row in ws.iter_rows(min_row=head + 1, values_only=True):
        if row[0] and str(row[0]).lower().endswith(".csv"):
            log.append(dict(zip(names, row)))
    for r in log:
        text = r.get("Remarks") or ""
        if re.search(r"leave|exclude|omit|discard", text, re.I) and (r["File"], r["Block"]) not in LEAVE_OUT:
            sys.exit(f"The recording log says for {r['File']}, {r['Block']}: \"{text}\"\n"
                     "Enter the breath(s) in LEAVE_OUT at the top of the script and run again.")
    return job, subjects, log


def read_block(folder, entry):
    """One block of a recording: time (s), Pmask (cmH2O), flow (mL/s, zero offset still in)."""
    path = folder / entry["File"]
    if not path.exists():
        sys.exit(f"Recording {path.name} is in the log but not in the folder.")
    d = pd.read_csv(path, comment="#")
    d = d[(d.block == entry["Block"]) & d.time_s.between(entry["From (s)"], entry["To (s)"])]
    if d.empty:
        sys.exit(f"{path.name}: no data for block {entry['Block']}.")
    return d.time_s.to_numpy(), d.Pmask_cmH2O.to_numpy(), d.flow_Lpm.to_numpy() * 1000 / 60


def integrate(t, q):
    return np.concatenate([[0.0], np.cumsum((q[1:] + q[:-1]) / 2 * np.diff(t))])


# ---------------------------------------------------------------------------
# 3. FITTING (M-07 sections 2 and 3)
# ---------------------------------------------------------------------------

def fit_passive(t, p, q, leave_out):
    """
    Least squares of  Pmask = V/C + R * flow  on all clean breaths together.

    The zero offset and the volume at the start of the block are solved in the same fit.
    That way nothing is assumed about the lung being empty or flow being zero at the end of
    expiration, which is not true for an obstructed patient. After a left-out stretch the
    volume is re-started, because the integral through a cough is not reliable.
    """
    lo, hi = np.percentile(p, [5, 95])
    level = lo + 0.1 * (hi - lo)
    starts = np.where((p[1:] > level) & (p[:-1] <= level))[0] + 1
    keep = np.ones(len(t), bool)
    part = np.zeros(len(t), int)
    left = []
    for when, count in leave_out:
        i = np.searchsorted(t[starts], when, side="right") - 1
        a = starts[i] if i >= 0 else 0
        b = starts[i + count] if i + count < len(starts) else len(t)
        keep[a:b] = False
        part[b:] += 1
        left.append((t[a], t[min(b, len(t) - 1)]))
    vol = integrate(t, q)
    offset = 0.0
    for _ in range(50):                       # R depends on the sign of the corrected flow
        qc = q - offset
        a = np.column_stack([vol, -(t - t[0]), np.maximum(qc, 0) / 1000, np.minimum(qc, 0) / 1000]
                            + [(part == k).astype(float) for k in np.unique(part[keep])])
        coef = np.linalg.lstsq(a[keep], p[keep], rcond=None)[0]
        new = coef[1] / coef[0]
        done = abs(new - offset) < 1e-6
        offset = new
        if done:
            break
    model = a @ coef
    model[~keep] = np.nan
    rms = float(np.sqrt(np.nanmean((p - model) ** 2)))
    n_breaths = len(starts) - sum(c for _, c in leave_out)
    return dict(C=1 / coef[0], Rinsp=coef[2], Rexp=coef[3], offset=offset, rms=rms,
                n_passive=n_breaths, left_passive=left), model


def effort_shape(t, t0, pmax, tr, tf):
    """Pmus profile, M-07 section 3."""
    u = np.asarray(t) - t0
    up = pmax * np.sin(np.pi / 2 * np.clip(u / tr, 0, 1))
    down = pmax * np.cos(np.pi / 2 * np.clip((u - tr) / tf, 0, 1))
    return np.where(u < 0, 0.0, np.where(u < tr, up, down))


def fit_efforts(t, p, q, fit, leave_out):
    """
    Pmus(t) from the CPAP block, then the M-07 shape fitted to every clean effort.
    The volume constant is set per effort from "Pmus is zero over the last 0.5 s before
    the effort starts". Efforts cut off by the start or end of the block are not used.
    """
    fs = 1 / np.median(np.diff(t))
    qc = q - fit["offset"]
    vol = integrate(t, qc)
    pmus = vol / fit["C"] + np.where(qc > 0, fit["Rinsp"], fit["Rexp"]) * qc / 1000 - p

    # rough position of each effort
    smooth = pd.Series(pmus).rolling(5, center=True, min_periods=1).mean()
    base = smooth.rolling(int(4 * fs), center=True, min_periods=1).quantile(0.15)
    z = (smooth - base).to_numpy()
    level = 0.35 * np.percentile(z, 97)
    ups = np.where((z[1:] > level) & (z[:-1] <= level))[0] + 1

    rows = []
    for i, k in enumerate(ups):
        t0 = t[k] - 0.15
        end = t[ups[i + 1]] - 0.3 if i + 1 < len(ups) else t[-1]
        if end - t0 < 1.3:                                   # cut off by the end of the block
            continue
        est = None
        for _ in range(15):
            if t0 - 0.5 < t[0] - 1e-9:
                est = None
                break
            zero = pmus[(t >= t0 - 0.5) & (t < t0)].mean()
            w = (t >= t0 - 0.5) & (t < min(end, t0 + 1.8))
            est = least_squares(lambda a: effort_shape(t[w], *a) - (pmus[w] - zero),
                                [t0, (pmus[w] - zero).max(), 0.75, 0.25], x_scale=[0.1, 1, 0.1, 0.1],
                                bounds=([t0 - 0.4, 0, 0.1, 0.05], [t0 + 0.4, 80, 2.5, 1.5])).x
            moved = abs(est[0] - t0)
            t0 = est[0]
            if moved < 1e-3:
                break
        if est is not None:
            rows.append([*est, zero])
    e = pd.DataFrame(rows, columns=["t0", "pmax", "tr", "tf", "zero"])
    e["cycle"] = e.t0.shift(-1) - e.t0                       # to the next effort
    e["vt"] = [np.maximum(qc[(t >= a) & (t < a + c)], 0).sum() / fs if c == c else np.nan
               for a, c in zip(e.t0, e.cycle)]
    e["clean"] = True
    left = []
    for when, count in leave_out:
        i = int(np.searchsorted(e.t0, when, side="right")) - 1
        e.loc[i:i + count - 1, "clean"] = False
        left.append((e.t0[i], e.t0[i] + e.cycle.iloc[i:i + count].sum()))
    c = e[e.clean]
    fit.update(Pmax=c.pmax.mean(), Tr=c.tr.mean(), Tf=c.tf.mean(), f=60 / c.cycle.mean(),
               n_efforts=len(c), n_cycles=int(c.cycle.notna().sum()), vt_meas=c.vt.mean(),
               left_cpap=left)
    return e, pmus, qc


# ---------------------------------------------------------------------------
# 4. SIMULATION (M-07 sections 1, 4, 5, 6; OA-210-TR-014 section 2)
# ---------------------------------------------------------------------------

def simulate(fit, s, ipap=None, cycle=None, epap=EPAP, dt=DT, trace_from=None):
    """
    One 30 min run. ipap=None is CPAP at EPAP without support.
    Volume is stepped with the exact solution of the one-compartment equation for the
    pressure at the middle of the step.
    """
    dev = DEVICE
    c = fit["C"]
    ri, re_ = fit["Rinsp"] / 1000, fit["Rexp"] / 1000        # cmH2O/(mL/s)
    ki, ke = 1 - math.exp(-dt / (ri * c)), 1 - math.exp(-dt / (re_ * c))
    tr, tf, half_pi = fit["Tr"], fit["Tf"], math.pi / 2
    trig = dev["trigger_flow"] * 1000 / 60
    eps = 1e-9

    v = c * epap                     # relaxed at EPAP
    pa = s["paco2"]                  # resting blood gas
    efforts = []                     # [start, Pmax, intrinsic PEEP, breaths triggered]
    breaths = []                     # [start, kind, Vt, PaCO2 at start, Ti]
    trace = []
    next_effort, te, pmax = 0.0, 0.0, 0.0
    inspiring = filling = False
    t_breath, t_off, p_off = 0.0, -99.0, epap
    peak = q_prev = waiting = 0.0    # waiting = volume inspired just before the trigger

    def mask(x):
        if ipap is None:
            return epap
        if inspiring:
            return epap + (ipap - epap) * min(1.0, max(0.0, (x - t_breath - dev["delay"]) / dev["rise"]))
        return p_off + (epap - p_off) * min(1.0, (x - t_off) / dev["release"])

    def muscle(x):
        u = x - te
        if u < tr:
            return pmax * math.sin(half_pi * u / tr)
        if u < tr + tf:
            return pmax * math.cos(half_pi * (u - tr) / tf)
        return 0.0

    def close_breath(now):
        """CO2 update for the breath that ends when the next one starts."""
        nonlocal pa
        if breaths:
            start, _, vt = breaths[-1][:3]
            minutes = (now - start) / 60
            va = max(0.0, (vt - s["vd"]) * (1 - s["fa"])) / 1000 / minutes       # L/min BTPS
            pa += minutes * (s["vco2"] - va * pa / 0.863) / K_CO2

    for i in range(int(round(T_RUN / dt))):
        t = i * dt
        if t >= next_effort - eps:
            te = next_effort
            if ipap is None:                                  # on CPAP a breath is an effort
                close_breath(te)
                breaths.append([te, "effort", 0.0, pa, 0.0])
            rise = pa - s["paco2"]
            pmax = max(0.0, fit["Pmax"] * (1 + s["gp"] * rise))
            efforts.append([te, pmax, v / c - epap, 0])
            next_effort = te + 60 / max(F_MIN, fit["f"] * (1 + s["gf"] * rise))

        drive = mask(t) + muscle(t) - v / c
        q = drive / (ri if drive > 0 else re_)

        if ipap is not None:
            if inspiring:
                peak = max(peak, q)
                ti = t - t_breath
                if (ti >= dev["ti_min"] - eps and q <= cycle * peak) or ti >= dev["ti_max"] - eps:
                    p_off = mask(t)
                    inspiring, t_off = False, t
                    breaths[-1][4] = ti
            else:
                kind = None
                if q > trig >= q_prev and t - t_off >= dev["lockout"] - eps:
                    kind = "triggered"
                elif t - t_breath >= dev["backup"] - eps:
                    kind = "timed"
                if kind:
                    close_breath(t)
                    breaths.append([t, kind, waiting, pa, 0.0])
                    inspiring = filling = True
                    t_breath, peak = t, q
                    if kind == "triggered":
                        efforts[-1][3] += 1
            q_prev = q
            if q <= 0:
                waiting = 0.0
                if not inspiring:
                    filling = False

        if trace_from is not None and t >= trace_from:
            trace.append((t, mask(t), q * 0.06, v))

        # volume step
        tm = t + dt / 2
        target = c * (mask(tm) + muscle(tm))
        dv = (target - v) * (ki if target > v else ke)
        v += dv
        if dv > 0:
            if ipap is None or filling:
                breaths[-1][2] += dv
            else:
                waiting += dv

    return summarize(fit, s, ipap, cycle, breaths, efforts), breaths, efforts, trace


def summarize(fit, s, ipap, cycle, breaths, efforts):
    """Means over the last 5 min, definitions of M-07 section 7."""
    start = T_RUN - T_AVG
    b = [x for x in breaths if x[0] >= start]
    e = [x for x in efforts if x[0] >= start]
    done_b, done_e = b[:-1], e[:-1]                          # last one is not complete
    vt = float(np.mean([x[2] for x in done_b]))
    rate = 60 * len(done_b) / (b[-1][0] - b[0][0])
    pa = float(np.mean([x[3] for x in b]))
    active = [x for x in done_e if x[1] > 0]                 # not counted when Pmax is zero
    off = [i for i, x in enumerate(breaths) if abs(x[3] - pa) > SETTLE_BAND]
    if not off:
        settle = 0.0
    elif breaths[off[-1]][0] >= start:
        settle = None                                        # not steady
    else:
        settle = breaths[off[-1] + 1][0] / 60
    r = dict(ipap=ipap, cycle=cycle, vt=vt, vt_kg=vt / s["pbw"], rate=rate, mv=vt * rate / 1000,
             paco2=pa, peepi=float(np.mean([x[2] for x in done_e])),
             pmax=float(np.mean([x[1] for x in done_e])),
             effort_rate=60 * len(done_e) / (e[-1][0] - e[0][0]),
             settle=settle, ti=float(np.mean([x[4] for x in done_b])))
    r["effort"] = 100 * r["pmax"] / fit["Pmax"]
    if ipap is None:
        r.update(missed=None, timed=None, acceptable=None, why="Reference")
        return r
    lost = next((x for x in efforts[:-1] if x[1] > 0 and x[3] == 0), None)
    r["first_missed"] = dict(t=lost[0] / 60, pmax=lost[1], peepi=lost[2]) if lost else None
    r["missed"] = 100 * sum(x[3] == 0 for x in active) / len(active) if active else None
    r["timed"] = sum(x[1] == "timed" for x in b)
    why = []
    if not PACO2_RANGE[0] <= pa <= PACO2_RANGE[1]:
        why.append(f"PaCO2 {pa:.1f}" if abs(pa - PACO2_RANGE[0]) > .05 and abs(pa - PACO2_RANGE[1]) > .05
                   else f"PaCO2 {pa:.2f}")
    if r["vt_kg"] > VT_MAX_KG:
        why.append(f"Vt {r['vt_kg']:.1f} mL/kg")
    if r["missed"]:
        why.append(f"{r['missed']:.0f} % missed efforts")
    if r["timed"]:
        why.append(f"{r['timed']} timed breaths")
    r["acceptable"] = not why
    r["why"] = "; ".join(why)
    return r


def pick_setting(runs):
    """OA-210-TR-014 section 5: lowest IPAP with an acceptable run, then nearest to 25 %."""
    for ipap in IPAPS:
        good = [r for r in runs if r["ipap"] == ipap and r["acceptable"]]
        if good:
            return min(good, key=lambda r: abs(r["cycle"] - FACTORY_CYCLE))
    return None


def explain(fit, pick, runs):
    """One line for the workbook on why this setting, and why not the factory cycling."""
    if pick is None:
        return "No setting in the grid meets all the criteria."
    ip = f"IPAP {pick['ipap']:.0f}"
    lower = [r for r in runs if r["ipap"] and r["ipap"] < pick["ipap"]]
    below = ""
    if lower:
        best = min(lower, key=lambda r: abs(r["paco2"] - sum(PACO2_RANGE) / 2))
        below = (f"No lower IPAP is acceptable (closest is IPAP {best['ipap']:.0f} at "
                 f"{100 * best['cycle']:.0f} %: {best['why']}).")
    if pick["cycle"] == FACTORY_CYCLE:
        return f"{below} Factory cycling is acceptable at {ip}.".strip()

    level = [r for r in runs if r["ipap"] == pick["ipap"]]
    fac = next(r for r in level if r["cycle"] == FACTORY_CYCLE)
    factory, chosen = f"{100 * FACTORY_CYCLE:.0f} %", f"{100 * pick['cycle']:.0f} %"
    text = f"Factory {factory} fails at {ip}: {fac['why']}. "
    lost = fac["first_missed"]
    if lost and fac["ti"] > pick["ti"]:
        text += (f"This patient empties slowly (Rexp x C = {fit['Rexp'] * fit['C'] / 1000:.1f} s), and {factory} lets the breaths "
                 f"run longer and trap more air while effort fades with falling PaCO2. After {lost['t']:.1f} min an effort of "
                 f"{lost['pmax']:.1f} cmH2O can no longer overcome {lost['peepi']:.1f} cmH2O intrinsic PEEP, and the backup rate "
                 f"takes over. {chosen} ends the breath at {pick['ti']:.2f} s, intrinsic PEEP stays at {pick['peepi']:.1f} cmH2O "
                 f"and every effort triggers. ")
    if sum(r["acceptable"] for r in level) == 1:
        text += f"{chosen} is the only acceptable cycling at {ip}. "
    return (text + below).strip()


# ---------------------------------------------------------------------------
# 5. PLOTS
# ---------------------------------------------------------------------------

MEAS, MODEL = "#8a8f98", "#c0392b"


def png(fig):
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=130)
    plt.close(fig)
    buf.seek(0)
    return buf


def plot_fit(name, s, d):
    """Measured against model for one subject: passive block, effort, CPAP flow."""
    fit = d["fit"]
    fig = plt.figure(figsize=(11.5, 6.6), layout="constrained")
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15])
    ax = fig.add_subplot(gs[0, :])
    t, p, model = d["passive"]
    ax.plot(t, p, color=MEAS, lw=2.6, label="measured")
    ax.plot(t, model, color=MODEL, lw=1.0, label="model")
    for a, b in fit["left_passive"]:
        ax.axvspan(a, b, color="#f3e6c4", lw=0)
        ax.text((a + b) / 2, p.max() * 1.07, "left out", ha="center", va="bottom", fontsize=8)
    ax.set(xlim=(t[0], t[-1]), ylim=(0, p.max() * 1.22), xlabel="Time (s)", ylabel="Pmask (cmH2O)")
    ax.set_title(f"PASSIVE block: mask pressure, RMS difference {fit['rms']:.2f} cmH2O", fontsize=10, loc="left")
    ax.legend(loc="lower right", ncol=2, fontsize=8, framealpha=1)

    e, (tc, pmus, qc) = d["efforts"], d["cpap"]
    longest = float(e[e.clean].cycle.max())
    grid = np.arange(-0.5, longest, 0.01)
    ax1, ax2 = fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])
    first = True
    for r in e[e.clean].itertuples():
        w = (tc >= r.t0 - 0.5) & (tc < r.t0 + min(longest, r.cycle if r.cycle == r.cycle else longest))
        lab = "measured, each effort" if first else None
        ax1.plot(tc[w] - r.t0, pmus[w] - r.zero, color=MEAS, lw=0.5, alpha=0.6, label=lab)
        ax2.plot(tc[w] - r.t0, qc[w] * 0.06, color=MEAS, lw=0.5, alpha=0.6, label=lab)
        first = False
    ax1.plot(grid, effort_shape(grid, 0, fit["Pmax"], fit["Tr"], fit["Tf"]), color=MODEL, lw=1.8,
             label="model, mean parameters")
    ax1.set_title(f"CPAP4 block: Pmus, {fit['n_efforts']} clean efforts", fontsize=10, loc="left")
    ax1.set(xlabel="Time from start of effort (s)", ylabel="Pmus (cmH2O)", xlim=(-0.5, longest))
    tt, qq = d["cpap_trace"]
    ax2.plot(tt, qq, color=MODEL, lw=1.8, label="model, CPAP 4 run")
    ax2.axhline(0, color="k", lw=0.5)
    ax2.set_title(f"CPAP4 block: patient flow, Vt {fit['vt_meas']:.0f} measured, "
                  f"{d['runs'][0]['vt']:.0f} mL model", fontsize=10, loc="left")
    ax2.set(xlabel="Time from start of effort (s)", ylabel="Flow (L/min)", xlim=(-0.5, longest))
    for a in (ax1, ax2):
        a.legend(fontsize=8)
    for a in (ax, ax1, ax2):
        a.grid(alpha=0.25)
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle(f"{name}  {s['dx']}", fontsize=12, fontweight="bold", x=0.01, ha="left")
    return png(fig)


def plot_settling(subjects, results):
    n = len(subjects)
    fig, axes = plt.subplots(1, n, figsize=(3.6 * n, 3.0), sharey=True, squeeze=False, layout="constrained")
    for ax, name in zip(axes[0], subjects):
        d = results[name]
        ax.grid(alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlabel("Time (min)")
        if d["pick"] is None:
            ax.set_title(f"{name}: no acceptable setting", fontsize=10, loc="left")
            continue
        r = d["pick"]
        b = [x for x in d["pick_breaths"] if x[0] <= 600]
        ax.axhspan(r["paco2"] - SETTLE_BAND, r["paco2"] + SETTLE_BAND, color="#d9e6f2", lw=0)
        ax.plot([x[0] / 60 for x in b], [x[3] for x in b], color="#1f4e79", lw=1.4)
        if r["settle"] is not None:
            ax.axvline(r["settle"], color=MODEL, lw=1, ls="--")
        ax.set(xlim=(0, 10))
        ax.set_title(f"{name}: IPAP {r['ipap']:.0f}, {100 * r['cycle']:.0f} %", fontsize=10, loc="left")
    axes[0][0].set_ylabel("PaCO2 (mmHg)")
    return png(fig)


# ---------------------------------------------------------------------------
# 6. WORKBOOK
# ---------------------------------------------------------------------------

THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD = PatternFill("solid", fgColor="DCE6F1")
GOOD = PatternFill("solid", fgColor="E2EFDA")
PICK = PatternFill("solid", fgColor="FFE699")
BAD = PatternFill("solid", fgColor="F8CBAD")


def put(ws, row, col, value, fmt=None, bold=False, fill=None, align="center", box=True, wrap=True):
    if isinstance(value, (np.floating, np.integer)):
        value = value.item()
    c = ws.cell(row, col, value)
    if fmt:
        c.number_format = fmt
    c.font = Font(name="Calibri", size=11, bold=bold)
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=wrap)
    if fill:
        c.fill = fill
    if box:
        c.border = BOX
    return c


def title(ws, text, sub):
    ws["A1"] = text
    ws["A1"].font = Font(name="Calibri", size=14, bold=True)
    ws["A2"] = sub
    ws["A2"].font = Font(name="Calibri", size=10, color="595959")
    ws.sheet_view.showGridLines = False


def page(ws, landscape=True):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.oddFooter.center.text = "&A, page &P of &N"


def add_table(ws, row, rows, subjects, results, width_note=None):
    """Parameter table: one line per quantity, one column per subject."""
    for label, unit, get, fmt in rows:
        if get is None:                                       # section heading
            put(ws, row, 1, label, bold=True, fill=HEAD, align="left")
            put(ws, row, 2, "Unit", bold=True, fill=HEAD)
            for j, n in enumerate(subjects):
                put(ws, row, 3 + j, n, bold=True, fill=HEAD)
        else:
            put(ws, row, 1, label, align="left")
            put(ws, row, 2, unit)
            for j, n in enumerate(subjects):
                val = get(subjects[n], results[n])
                fill = {"PASS": GOOD, "FAIL": BAD}.get(val)
                put(ws, row, 3 + j, val, fmt, fill=fill)
        row += 1
    return row


def write_workbook(path, job, subjects, results):
    wb = Workbook()
    names = list(subjects)
    n_col = 2 + len(names)
    sub = f"Job {job}, {REQUEST}"

    # --- Bench settings ---
    ws = wb.active
    ws.title = "Bench settings"
    title(ws, "Bench setting for each patient", sub)
    P = lambda key: (lambda s, d: d["pick"][key] if d["pick"] else None)
    R = lambda key: (lambda s, d: d["fit"][key])
    missing = lambda v, word: word if v is None else v
    rows = [
        ("Picked setting", "", None, None),
        ("Diagnosis", "", lambda s, d: s["dx"], None),
        ("IPAP", "cmH2O", P("ipap"), "0"),
        ("EPAP", "cmH2O", lambda s, d: EPAP, "0"),
        ("Cycle-off", "% of peak", lambda s, d: 100 * d["pick"]["cycle"] if d["pick"] else None, "0"),
        ("PaCO2 settling time", "min", lambda s, d: missing(d["pick"]["settle"], "not steady") if d["pick"] else None, "0.0"),
        ("Predicted at this setting (last 5 min)", "", None, None),
        ("Steady PaCO2", "mmHg", P("paco2"), "0.0"),
        ("Tidal volume", "mL", P("vt"), "0"),
        ("Tidal volume", "mL/kg PBW", P("vt_kg"), "0.0"),
        ("Delivered breath rate", "/min", P("rate"), "0.0"),
        ("Minute ventilation", "L/min", P("mv"), "0.0"),
        ("Intrinsic PEEP", "cmH2O", P("peepi"), "0.0"),
        ("Missed efforts", "%", lambda s, d: missing(d["pick"]["missed"], "no effort") if d["pick"] else None, "0"),
        ("Timed breaths in last 5 min", "count", P("timed"), "0"),
        ("Simulator: lung", "", None, None),
        ("Compliance C", "mL/cmH2O", R("C"), "0.0"),
        ("Rinsp", "cmH2O/(L/s)", R("Rinsp"), "0.0"),
        ("Rexp", "cmH2O/(L/s)", R("Rexp"), "0.0"),
        ("Simulator: effort at start of run (rest)", "", None, None),
        ("Pmax", "cmH2O", R("Pmax"), "0.0"),
        ("Effort rate", "/min", R("f"), "0.0"),
        ("Tr (same throughout)", "s", R("Tr"), "0.00"),
        ("Tf (same throughout)", "s", R("Tf"), "0.00"),
        ("Simulator: effort once settled at this setting", "", None, None),
        ("Pmax", "cmH2O", P("pmax"), "0.0"),
        ("Pmax, % of rest", "%", P("effort"), "0"),
        ("Effort rate", "/min", P("effort_rate"), "0.0"),
    ]
    row = add_table(ws, 4, rows, subjects, results)
    for r_ in (6, 7, 8, 9):
        for c_ in range(3, n_col + 1):
            ws.cell(r_, c_).fill = PICK
            ws.cell(r_, c_).font = Font(name="Calibri", size=11, bold=True)
    ws.row_dimensions[5].height = 48
    row += 1
    put(ws, row, 1, "Why this setting", bold=True, fill=HEAD, align="left")
    ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=n_col)
    for c_ in range(2, n_col + 1):
        ws.cell(row, c_).fill, ws.cell(row, c_).border = HEAD, BOX
    for n in names:
        row += 1
        text = explain(results[n]["fit"], results[n]["pick"], results[n]["runs"])
        put(ws, row, 1, n, bold=True, align="left")
        put(ws, row, 2, text, align="left")
        ws.merge_cells(start_row=row, start_column=2, end_row=row, end_column=n_col)
        for c_ in range(3, n_col + 1):
            ws.cell(row, c_).border = BOX
        ws.row_dimensions[row].height = 16 * max(1, math.ceil(len(text) / 88)) + 4
    row += 2
    ws.row_dimensions[row].height = 20
    put(ws, row, 1, "PaCO2 at the picked setting, first 10 min. Band: 1 mmHg either side of the final "
        "5 min mean. Dashed: settling time.", bold=True, align="left", box=False, wrap=False)
    img = Image(BytesIO(results["_settling"].getvalue()))
    ratio = img.height / img.width
    img.width, img.height = 900, 900 * ratio
    ws.add_image(img, f"A{row + 2}")
    ws.column_dimensions["A"].width = 44
    ws.column_dimensions["B"].width = 14
    for j in range(len(names)):
        ws.column_dimensions[get_column_letter(3 + j)].width = 18
    page(ws, landscape=False)
    ws.page_setup.fitToHeight = 1

    # --- Fit and checks ---
    ws = wb.create_sheet("Fit and checks")
    title(ws, "Fitted numbers and M-07 checks", sub)
    ref = lambda key: (lambda s, d: d["runs"][0][key])
    dvt = lambda s, d: 100 * (d["runs"][0]["vt"] / d["fit"]["vt_meas"] - 1)
    dpa = lambda s, d: d["runs"][0]["paco2"] - s["paco2"]
    verdict = lambda f, lim: (lambda s, d: "PASS" if abs(f(s, d)) <= lim else "FAIL")
    rms = lambda s, d: d["fit"]["rms"]
    spans = lambda k: (lambda s, d: "; ".join(f"{a:.1f} to {b:.1f} s" for a, b in d["fit"][k]) or "none")
    rows = [
        ("From the PASSIVE block", "", None, None),
        ("Compliance C", "mL/cmH2O", R("C"), "0.0"),
        ("Rinsp", "cmH2O/(L/s)", R("Rinsp"), "0.00"),
        ("Rexp", "cmH2O/(L/s)", R("Rexp"), "0.00"),
        ("Pneumotach zero offset removed", "L/min", lambda s, d: d["fit"]["offset"] * 0.06, "+0.00;-0.00"),
        ("Breaths used", "count", R("n_passive"), "0"),
        ("Left out", "", spans("left_passive"), None),
        ("From the CPAP4 block", "", None, None),
        ("Pmax at rest", "cmH2O", R("Pmax"), "0.00"),
        ("Tr", "s", R("Tr"), "0.000"),
        ("Tf", "s", R("Tf"), "0.000"),
        ("Resting rate", "/min", R("f"), "0.0"),
        ("Efforts used", "count", R("n_efforts"), "0"),
        ("Left out", "", spans("left_cpap"), None),
        ("M-07 check 1: passive fit", "", None, None),
        (f"RMS measured minus model (limit {LIMIT_RMS} cmH2O)", "cmH2O", rms, "0.00"),
        ("Result", "", verdict(rms, LIMIT_RMS), None),
        ("M-07 check 2: CPAP 4 run, tidal volume", "", None, None),
        ("Measured, mean of clean efforts", "mL", R("vt_meas"), "0"),
        ("Model", "mL", ref("vt"), "0"),
        (f"Difference (limit {LIMIT_VT:.0f} %)", "%", dvt, "+0.0;-0.0;0.0"),
        ("Result", "", verdict(dvt, LIMIT_VT), None),
        ("M-07 check 3: CPAP 4 run, PaCO2", "", None, None),
        ("Resting blood gas", "mmHg", lambda s, d: s["paco2"], "0.0"),
        ("Model", "mmHg", ref("paco2"), "0.0"),
        (f"Difference (limit {LIMIT_PACO2:.0f} mmHg)", "mmHg", dpa, "+0.0;-0.0;0.0"),
        ("Result", "", verdict(dpa, LIMIT_PACO2), None),
        ("From the subject sheet", "", None, None),
        ("Sex", "", lambda s, d: s["sex"], None),
        ("Height", "cm", lambda s, d: s["height"], "0"),
        ("Predicted body weight (Devine)", "kg", lambda s, d: s["pbw"], "0.0"),
        ("VCO2", "mL/min STPD", lambda s, d: s["vco2"], "0"),
        ("VDaw, airway + mask", "mL", lambda s, d: s["vd"], "0"),
        ("fA, alveolar dead space fraction", "", lambda s, d: s["fa"], "0.00"),
        ("Gp, effort response", "%/mmHg", lambda s, d: 100 * s["gp"], "0.0"),
        ("Gf, rate response", "%/mmHg", lambda s, d: 100 * s["gf"], "0.0"),
    ]
    add_table(ws, 4, rows, subjects, results)
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 14
    for j in range(len(names)):
        ws.column_dimensions[get_column_letter(3 + j)].width = 18
    ws.freeze_panes = "C4"
    page(ws, landscape=False)
    ws.page_setup.fitToHeight = 1

    # --- Fit plots ---
    ws = wb.create_sheet("Fit plots")
    title(ws, "Measured against model", sub)
    row = 4
    from openpyxl.worksheet.pagebreak import Break
    for i, n in enumerate(names):
        img = Image(BytesIO(results[n]["plot"].getvalue()))
        ratio = img.height / img.width
        img.width, img.height = 1000, 1000 * ratio
        ws.add_image(img, f"A{row}")
        row += math.ceil(img.height / 20) + 2
        if i % 2 == 1 and i + 1 < len(names):
            ws.row_breaks.append(Break(id=row - 1))
    ws.print_area = f"A1:P{row}"
    page(ws, landscape=False)

    # --- All runs ---
    ws = wb.create_sheet("All runs")
    n_runs = sum(len(results[n]["runs"]) for n in names)
    title(ws, f"All {n_runs} runs", f"Means over the last {T_AVG / 60:.0f} min of a {T_RUN / 60:.0f} min run, EPAP {EPAP:g} cmH2O. Yellow: picked for the bench. "
          f"Acceptable: PaCO2 {PACO2_RANGE[0]:g} to {PACO2_RANGE[1]:g} mmHg, Vt no more than {VT_MAX_KG:g} mL/kg, "
          "no missed efforts, no timed breaths.")
    heads = ["Run", "Patient", "Mode", "IPAP (cmH2O)", "Cycle-off (% of peak)", "Vt (mL)", "Vt (mL/kg PBW)",
             "Breath rate (/min)", "Minute vent. (L/min)", "PaCO2 (mmHg)", "Intrinsic PEEP (cmH2O)",
             "Effort (% of rest)", "Missed efforts (%)", "Timed breaths (count)", "Settling time (min)",
             "Acceptable", "Fails on"]
    for j, h in enumerate(heads):
        put(ws, 4, 1 + j, h, bold=True, fill=HEAD)
    ws.row_dimensions[4].height = 48
    row, number = 5, 1
    for n in names:
        for r in results[n]["runs"]:
            cpap = r["ipap"] is None
            vals = [(number, "0"), (n, None), ("CPAP" if cpap else "S/T", None),
                    ("none" if cpap else r["ipap"], "0"), ("none" if cpap else 100 * r["cycle"], "0"),
                    (r["vt"], "0"), (r["vt_kg"], "0.0"), (r["rate"], "0.0"), (r["mv"], "0.0"),
                    (r["paco2"], "0.0"), (r["peepi"], "0.0"), (r["effort"], "0"),
                    ("n/a" if cpap else "no effort" if r["missed"] is None else r["missed"], "0"),
                    ("n/a" if cpap else r["timed"], "0"),
                    ("not steady" if r["settle"] is None else r["settle"], "0.0"),
                    ("reference" if cpap else "yes" if r["acceptable"] else "no", None),
                    ("" if cpap else r["why"], None)]
            fill = PICK if r is results[n]["pick"] else None
            for j, (val, fmt) in enumerate(vals):
                f = fill or (GOOD if j == 15 and r["acceptable"] else None)
                c = put(ws, row, 1 + j, val, fmt, fill=f, bold=fill is not None,
                        align="left" if j == 16 else "center", wrap=False)
                if cpap:
                    c.border = Border(left=THIN, right=THIN, bottom=THIN, top=Side(style="medium", color="7F7F7F"))
            row += 1
            number += 1
    ws.auto_filter.ref = f"A4:{get_column_letter(len(heads))}{row - 1}"
    for j, w in enumerate([6, 9, 8, 11, 12, 9, 11, 11, 11, 10, 12, 10, 11, 10, 11, 12, 50]):
        ws.column_dimensions[get_column_letter(1 + j)].width = w
    ws.freeze_panes = "F5"
    ws.print_title_rows = "4:4"
    page(ws)

    # --- Notes ---
    ws = wb.create_sheet("Notes")
    title(ws, "How the request and M-07 were read", sub)
    notes = [
        ("Zero offset", "Solved together with C, Rinsp, Rexp and the starting lung volume in the passive fit, and used for "
         "the whole recording. No assumption that flow reaches zero at end expiration."),
        ("Effort parameters", "The M-07 shape is fitted to each clean effort; the table gives the means. A left-out sigh also "
         "leaves out the pause after it, so it does not slow the resting rate."),
        ("Trigger", "Flow must rise through +2 L/min after the 300 ms lockout."),
        ("Backup timer", "Counts from the trigger of the last breath (for a timed breath, from the moment it is given). "
         "Ti min and Ti max for timed breaths count from the same moment."),
        ("Tidal volume", "All volume inspired in the breath, including the small part before the trigger."),
        ("Missed efforts", "An effort that gets only a timed breath counts as missed. \"no effort\": Pmax is zero throughout the "
         "last 5 min, so there is nothing to miss (M-07 section 7)."),
        ("Settling time", "From the start of the run at rest, not from the end of a previous setting."),
        ("Time step", f"{1000 * DT:g} ms."),
    ]
    for i, (a, b) in enumerate(notes):
        put(ws, 4 + i, 1, a, bold=True, align="left")
        put(ws, 4 + i, 2, b, align="left")
        ws.row_dimensions[4 + i].height = 16 * math.ceil(len(b) / 100) + 4
    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 105
    page(ws)

    try:
        wb.save(path)
    except PermissionError:
        sys.exit(f"Cannot write {path.name}. Close it in Excel and run again.")


# ---------------------------------------------------------------------------
# 7. MAIN
# ---------------------------------------------------------------------------

def main():
    folder = Path(__file__).resolve().parent
    job, subjects, log = read_job(folder)
    results = {}
    for name, s in subjects.items():
        mine = {r["Block"]: r for r in log if Path(r["File"]).stem.endswith("_" + name)}
        if not {"PASSIVE", "CPAP4"} <= set(mine):
            sys.exit(f"{name}: the recording log needs a PASSIVE and a CPAP4 line.")
        skip = lambda b: LEAVE_OUT.get((mine[b]["File"], b), [])

        t, p, q = read_block(folder, mine["PASSIVE"])
        fit, model = fit_passive(t, p, q, skip("PASSIVE"))
        tc, pc, qraw = read_block(folder, mine["CPAP4"])
        efforts, pmus, qc = fit_efforts(tc, pc, qraw, fit, skip("CPAP4"))
        d = dict(fit=fit, passive=(t, p, model), efforts=efforts, cpap=(tc, pmus, qc))
        print(f"{name}: C {fit['C']:.1f}  Rinsp {fit['Rinsp']:.1f}  Rexp {fit['Rexp']:.1f}  "
              f"Pmax {fit['Pmax']:.1f}  Tr {fit['Tr']:.2f}  Tf {fit['Tf']:.2f}  f {fit['f']:.1f}", flush=True)

        ref, _, eff, trace = simulate(fit, s, trace_from=T_RUN - 15)
        start, stop = eff[-2][0], eff[-1][0]                  # one complete effort, plus 0.5 s before
        one = [x for x in trace if start - 0.5 <= x[0] < stop]
        d["cpap_trace"] = [x[0] - start for x in one], [x[2] for x in one]
        d["runs"], kept = [ref], {}
        for ipap in IPAPS:
            for cyc in CYCLES:
                r, breaths, _, _ = simulate(fit, s, ipap, cyc)
                d["runs"].append(r)
                kept[id(r)] = breaths
        d["pick"] = pick_setting(d["runs"])
        d["pick_breaths"] = kept.get(id(d["pick"]))
        d["plot"] = plot_fit(name, s, d)

        checks = dict(rms=fit["rms"] <= LIMIT_RMS,
                      vt=abs(100 * (ref["vt"] / fit["vt_meas"] - 1)) <= LIMIT_VT,
                      paco2=abs(ref["paco2"] - s["paco2"]) <= LIMIT_PACO2)
        bad = [k for k, ok in checks.items() if not ok]
        print(f"    M-07 checks: {'all pass' if not bad else 'FAIL on ' + ', '.join(bad)}")
        k = d["pick"]
        print("    pick: " + (f"IPAP {k['ipap']:.0f}, cycling {100 * k['cycle']:.0f} %, PaCO2 {k['paco2']:.1f}"
                              if k else "no acceptable setting"), flush=True)
        results[name] = d
    results["_settling"] = plot_settling(subjects, results)
    out = folder / f"{job}_patient_model.xlsx"
    write_workbook(out, job, subjects, results)
    print(f"Written: {out}")


if __name__ == "__main__":
    main()
