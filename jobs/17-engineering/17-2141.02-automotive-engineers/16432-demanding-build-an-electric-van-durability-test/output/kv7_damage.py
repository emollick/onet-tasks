#!/usr/bin/env python3
"""
Road load data to fatigue damage: rear chassis, KV7 and later variants.

Reads   the proving ground and public road .mat files, the fleet telematics
        workbook, and the trailing arm fatigue results (.csv).
Writes  damage per pass, damage per road mile, the customer target on each
        channel, peak loads, the samples removed as spikes, and the ratio of
        schedule damage to target.

KV7, with the four data files in ./inputs:
    python kv7_damage.py --data inputs --out damage_out

Other passes:
    python kv7_damage.py --data inputs --out damage_out --passes BB20=3400,CH15=2600,F814=850

Long wheelbase van (same channel names and file layout, new file names):
    python kv7_damage.py --pg LW_PG.mat --road LW_road.mat --telematics FT.xlsx \
                         --sn arm.csv --passes ... --out lw_out
Day 1 check passes: name the runs BB20_1, BB20_2, BB20_3 and so on in a .mat
file of the same layout and give it with --pg. Repeat passes are averaged.

If that van has other parts or gauges, edit CHANNELS and review every slope.

Needs Python 3.8+, numpy, scipy, openpyxl.

METHOD
  1  Engineering value = counts x gain + offset.
  2  Spikes: one-sample jumps on a strain gauge that no wheel force or damper
     channel saw are replaced by the mean of their neighbours. Real pothole
     hits move every channel and are kept. Every removal is listed.
  3  Rainflow, four-point method. The residue is closed on itself, because
     each surface and each road is repeated many times.
  4  Damage by Miner's rule on a straight log-log line, no endurance limit:
       welded details   slope 3, range only (as welded, no mean correction)
       trailing arm     slope fitted to the rig failures. Each cycle is turned
                        into the equivalent R = 0.1 amplitude by Smith-Watson-
                        Topper, so static strain counts. Absolute damage.
       wheel and damper forces   slope 5. No part curve applies to a force, so
                        these are for comparison only.
  5  Customer: each van's miles on each road, scaled to 8 years or 150,000
     miles, whichever comes first. Damage is added up van by van. The target is
     the 95th percentile van on that channel.
  6  Ratio = passes x damage per pass / target.

UNITS
  Damage is printed as "rough miles": 1.0 = the damage in one mile of the
  reference road (R4_LOCAL_ROUGH) on that channel. raw_per_ref_mile in
  targets.csv converts back to sum(range^slope), or to Miner damage for the arm.
"""
import argparse
import csv
import os
import re
import sys

import numpy as np
import openpyxl
from scipy.io import loadmat

# ---------------------------------------------------------------- settings --
# channel: (kind, slope).  kind "force", "weld" or "arm" (slope from the rig data)
CHANNELS = {
    "FZ_LR":   ("force", 5.0),
    "FX_LR":   ("force", 5.0),
    "FY_LR":   ("force", 5.0),
    "DMP_LR":  ("force", 5.0),
    "ARM_LR":  ("arm",   None),
    "HGR_LR":  ("weld",  3.0),
    "XMB_TOR": ("weld",  3.0),
    "BAT_BRK": ("weld",  3.0),
}
FORCE = [c for c, (kind, _) in CHANNELS.items() if kind == "force"]

# telematics column heading starts with -> road run in the .mat file
ROADS = {"R1": "R1_INTERSTATE", "R2": "R2_ARTERIAL", "R3": "R3_LOCAL_SMOOTH",
         "R4": "R4_LOCAL_ROUGH", "R5": "R5_YARD_CURB"}
REF_ROAD = "R4_LOCAL_ROUGH"

LIFE_YEARS = 8.0
LIFE_MILES = 150000.0
PERCENTILE = 95.0
MIN_DAYS = 90          # shorter logs do not describe a year of use
R_RIG = 0.1            # stress ratio of the arm fatigue test
SPIKE_FACTOR = 5.0     # one-sample jump, times the run's 99.9th percentile
PASSES = {"BB20": 3384, "CH15": 2538, "F814": 846}   # KV7 schedule


# -------------------------------------------------------------------- data --
def load_runs(path):
    """{run: {"x": {channel: values}, "miles":, "fs":}}. Channels found by name."""
    mat = loadmat(path, squeeze_me=True, struct_as_record=False)
    runs = {}
    for name, r in mat.items():
        if name.startswith("__"):
            continue
        eng = np.asarray(r.counts, float) * r.gain + r.offset
        names = [str(c).strip() for c in r.channel]
        missing = [c for c in list(CHANNELS) + ["SPEED"] if c not in names]
        if missing:
            sys.exit(f"{path}, {name}: channels missing: {missing}")
        x = {c: eng[:, names.index(c)].copy() for c in names}
        miles = float(r.distance_mi)
        from_speed = x["SPEED"].sum() / 3600.0 / float(r.fs_hz)
        if abs(from_speed - miles) > 0.02 * miles:
            print(f"  CHECK {name}: {miles} mi in file, {from_speed:.4f} mi from speed")
        if np.abs(np.asarray(r.counts, int)).max() >= 32767:
            print(f"  CHECK {name}: a channel is at full scale")
        runs[name] = {"x": x, "miles": miles, "fs": float(r.fs_hz), "id": str(r.run_id)}
    return runs


def remove_spikes(run_name, run):
    """Replace one-sample strain spikes that no force channel saw."""
    removed = []

    def jump(y):
        """Size of the one-sample excursion at each interior sample."""
        a, b = y[1:-1] - y[:-2], y[1:-1] - y[2:]
        return np.where(a * b > 0, np.minimum(abs(a), abs(b)), 0.0)

    steps = {c: np.abs(np.diff(run["x"][c])) for c in FORCE}
    limit = {c: np.percentile(s, 99.9) for c, s in steps.items()}
    for c, (kind, _) in CHANNELS.items():
        if kind == "force":
            continue
        y = run["x"][c]
        h = jump(y)
        for i in np.where(h > SPIKE_FACTOR * np.percentile(h, 99.9))[0] + 1:
            lo, hi = max(i - 3, 0), i + 3
            if any(steps[f][lo:hi].max() > limit[f] for f in FORCE):
                continue                      # a real hit: forces moved as well
            new = 0.5 * (y[i - 1] + y[i + 1])
            removed.append([run_name, c, round(i / run["fs"], 3), y[i], new])
            y[i] = new
    return removed


# ---------------------------------------------------------------- rainflow --
def turning_points(y):
    y = np.asarray(y, float)
    y = y[np.r_[True, np.diff(y) != 0]]
    if len(y) < 3:
        return y
    s = np.sign(np.diff(y))
    return y[np.r_[True, s[1:] != s[:-1], True]]


def _four_point(points):
    stack, cycles = [], []
    for p in points:
        stack.append(p)
        while len(stack) >= 4:
            a, b, c, d = stack[-4:]
            if abs(b - c) <= abs(a - b) and abs(b - c) <= abs(c - d):
                cycles.append((b, c))
                del stack[-3:-1]
            else:
                break
    return cycles, stack


def rainflow(y):
    """Ranges and maxima of all cycles in a history that repeats."""
    cycles, residue = _four_point(turning_points(y))
    closed, _ = _four_point(turning_points(residue + residue))
    c = np.array(cycles + closed)
    return np.abs(c[:, 0] - c[:, 1]), c.max(axis=1)


def self_test():
    """ASTM E1049 example, repeating history: ranges 3, 4, 7 and 9, once each."""
    r, _ = rainflow([-2, 1, -3, 5, -1, 3, -4, 4, -2])
    if sorted(r) != [3, 4, 7, 9]:
        sys.exit(f"rainflow self test failed: {sorted(r)}")


# ------------------------------------------------------------------ damage --
def fit_sn(path):
    """Least squares of log N on log amplitude. Run-outs are left out."""
    amp, life = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        head = None
        for row in csv.reader(f):
            if "strain_amp_ue" in row:
                head = row
            elif head and len(row) >= 4:
                d = dict(zip(head, row))
                if d["result"].strip().lower() == "failed":
                    amp.append(float(d["strain_amp_ue"]))
                    life.append(float(d["cycles"]))
    x, y = np.log10(amp), np.log10(life)
    b, a = np.polyfit(x, y, 1)
    s = np.sqrt(((y - a - b * x) ** 2).sum() / (len(x) - 2))
    return {"slope": -b, "logC": a, "s": s, "n": len(x), "lo": min(amp), "hi": max(amp)}


def damage(y, channel, sn):
    kind, slope = CHANNELS[channel]
    rng, top = rainflow(y)
    if kind == "arm":
        # SWT: sqrt(max x amplitude); at the rig's R, max = 2 amplitude / (1 - R)
        amp = np.sqrt(np.maximum(top, 0) * rng / 2 * (1 - R_RIG) / 2)
        return float((amp ** sn["slope"]).sum() / 10 ** sn["logC"])
    return float((rng ** slope).sum())


# ---------------------------------------------------------------- customer --
def load_vans(path):
    ws = openpyxl.load_workbook(path, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r[0] and str(r[0]).startswith("VIN"))
    head = [str(c) for c in rows[h]]
    col = {k: next(i for i, t in enumerate(head) if t.startswith(k)) for k in ROADS}
    iday = head.index("Days logged")
    vans = []
    for r in rows[h + 1:]:
        if r[0] is None or r[iday] is None:
            continue
        miles = np.array([float(r[col[k]]) for k in ROADS])
        vans.append({"vin": r[0], "fleet": r[1], "depot": r[2], "days": r[iday], "miles": miles})
    return vans


def life_miles(van):
    """Miles on each road over the design life."""
    per_year = van["miles"] / van["days"] * 365.25
    total = min(per_year.sum() * LIFE_YEARS, LIFE_MILES)
    return per_year / per_year.sum() * total


# --------------------------------------------------------------------- run --
def write(path, head, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


def surface(run_name):
    """BB20_2 is the second pass on BB20."""
    return re.sub(r"_\d+$", "", run_name)


def parse_passes(text):
    out = {}
    for part in text.split(","):
        k, v = part.split("=")
        out[k.strip()] = float(v)
    return out


def main():
    ap = argparse.ArgumentParser(description="Road load data to fatigue damage")
    ap.add_argument("--data", default="inputs", help="folder with the KV7 files")
    ap.add_argument("--pg")
    ap.add_argument("--road")
    ap.add_argument("--telematics")
    ap.add_argument("--sn")
    ap.add_argument("--passes", help="BB20=3384,CH15=2538,...")
    ap.add_argument("--keep-spikes", action="store_true", help="to see what spikes do")
    ap.add_argument("--out", default="damage_out")
    a = ap.parse_args()
    f = lambda given, name: given or os.path.join(a.data, name)
    pg_file = f(a.pg, "KV7_RLDA_ProvingGround_Oct2025.mat")
    rd_file = f(a.road, "KV7_RLDA_PublicRoad_Oct2025.mat")
    ft_file = f(a.telematics, "KV5_fleet_telematics_FT-2291.xlsx")
    sn_file = f(a.sn, "BF_arm_rig_fatigue_TR-0881.csv")
    passes = parse_passes(a.passes) if a.passes else PASSES

    self_test()
    os.makedirs(a.out, exist_ok=True)
    sn = fit_sn(sn_file)
    print(f"Arm fatigue line: slope {sn['slope']:.2f}, log10 C {sn['logC']:.3f}, "
          f"{sn['n']} failures, s(log N) {sn['s']:.3f}")

    pg, road = load_runs(pg_file), load_runs(rd_file)
    unknown = [k for k in passes if k not in {surface(e) for e in pg}]
    absent = [k for k in ROADS.values() if k not in road]
    if unknown or absent:
        sys.exit(f"passes for surfaces not in the data: {unknown}; roads missing: {absent}")

    spikes, peaks = [], []
    for name, run in {**pg, **road}.items():
        if not a.keep_spikes:
            spikes += remove_spikes(name, run)
        for c in CHANNELS:
            y = run["x"][c]
            peaks.append([name, c, round(y.min(), 2), round(y.max(), 2)])
    print(f"Spikes removed: {len(spikes)}")
    for s in spikes:
        print(f"  {s[0]:16s} {s[1]} at {s[2]} s: {s[3]:.0f} -> {s[4]:.0f}")

    ch = list(CHANNELS)
    repeats = {}                                  # BB20_1, BB20_2 -> BB20
    for e, r in pg.items():
        repeats.setdefault(surface(e), []).append([damage(r["x"][c], c, sn) for c in ch])
    raw_pass = {e: np.mean(v, axis=0) for e, v in repeats.items()}
    raw_mile = {e: np.array([damage(r["x"][c], c, sn) for c in ch]) / r["miles"]
                for e, r in road.items()}
    ref = raw_mile[REF_ROAD]
    per_pass = {e: v / ref for e, v in raw_pass.items()}
    per_mile = {e: v / ref for e, v in raw_mile.items()}

    vans = load_vans(ft_file)
    used = [v for v in vans if v["days"] >= MIN_DAYS]
    for v in vans:
        if v["days"] < MIN_DAYS:
            print(f"Van {v['vin']} left out: {v['days']} days logged")
    mile_matrix = np.array([per_mile[r] for r in ROADS.values()])       # road x channel
    van_damage = np.array([life_miles(v) @ mile_matrix for v in used])  # van x channel
    target = np.percentile(van_damage, PERCENTILE, axis=0)
    track = sum(n * per_pass[e] for e, n in passes.items())
    ratio = track / target

    write(os.path.join(a.out, "damage_per_pass.csv"), ["surface"] + ch,
          [[e] + [f"{x:.6g}" for x in v] for e, v in per_pass.items()])
    write(os.path.join(a.out, "damage_per_road_mile.csv"), ["road"] + ch,
          [[e] + [f"{x:.6g}" for x in v] for e, v in per_mile.items()])
    write(os.path.join(a.out, "targets.csv"),
          ["channel", "slope", "target_rough_miles", "raw_per_ref_mile", "track", "ratio"],
          [[c, round(CHANNELS[c][1] or sn["slope"], 3), f"{target[i]:.6g}", f"{ref[i]:.6g}",
            f"{track[i]:.6g}", round(ratio[i], 4)] for i, c in enumerate(ch)])
    write(os.path.join(a.out, "vans.csv"), ["vin", "fleet", "depot", "days"] + ch,
          [[v["vin"], v["fleet"], v["depot"], v["days"]] + [f"{x:.6g}" for x in van_damage[i]]
           for i, v in enumerate(used)])
    write(os.path.join(a.out, "peaks.csv"), ["run", "channel", "min", "max"], peaks)
    write(os.path.join(a.out, "spikes_removed.csv"),
          ["run", "channel", "time_s", "was", "now"], spikes)

    print(f"\n{len(used)} vans, {PERCENTILE:.0f}th percentile, {LIFE_YEARS:.0f} years or "
          f"{LIFE_MILES:,.0f} miles. Passes: {passes}\n")
    print(f"{'channel':9s}{'slope':>7s}{'target':>10s}{'track':>10s}{'ratio':>8s}   (rough miles)")
    for i, c in enumerate(ch):
        low = "  below 1.0" if ratio[i] < 1 else ""
        print(f"{c:9s}{CHANNELS[c][1] or sn['slope']:7.2f}{target[i]:10.0f}{track[i]:10.0f}"
              f"{ratio[i]:8.2f}{low}")
    i = ch.index("ARM_LR")
    print(f"\nArm, Miner damage on the median rig line: customer {target[i] * ref[i]:.2f}, "
          f"track {track[i] * ref[i]:.2f}")
    print(f"Tables are in {a.out}")


if __name__ == "__main__":
    main()
