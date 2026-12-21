# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## kv7\_damage.py

[Open the file](output/kv7_damage.py) · Python code, 14 KB

```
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
```

## KV7\_durability\_schedule.xlsx

[Open the file](output/KV7_durability_schedule.xlsx) · Excel workbook, 74 KB

**Sheet: Schedule**

| KV7 rear chassis durability schedule |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Androscoggin Proving Ground, April 6 to May 29, 2026. Change the yellow passes in column D and everything on this page moves. |   |   |   |   |   |   |   |   |   |
| Result | Meets the target on all eight channels (seven on the track, one on the rig) and fits the booking |   |   |   |   |   |   |   |   |
| Passes and time |   |   |   |   |   |   |   |   |   |
| Surface | Code | KV5 passes (Ridgeline 2019) | KV7 passes | Minutes per cycle | Driving, h | kWh per cycle | Energy, kWh | Driving and charging, h | Why |
| Belgian block | BB20 | 1800 | 3384 | 2.6606 | 150.058 | 1.21 | 4094.64 | 239.072 | Sets the frame rail at the hanger bracket, the hardest channel to reach |
| Washboard | WB12 | 480 | 0 | 1.6515 | 0 | 0.461 | 0 | 0 | Dropped. Heats the dampers, little damage for its time |
| Frame twist | FT04 | 300 | 0 | 1.8273 | 0 | 0.249 | 0 | 0 | Dropped. The crossmember goes to the torsion rig (see Rig) |
| Chuckholes, 15 mph plates | CH15 | 0 | 2538 | 1.1818 | 49.9909 | 0.329 | 835.002 | 68.1431 | Replaces CH25. Also cools the dampers between BB20 pairs |
| Chuckholes, 25 mph plates | CH25 | 1020 | 0 | 1.1447 | 0 | 0.396 | 0 | 0 | Not used. Arm strain goes past yield and outside customer loads (see Options) |
| Patched concrete | PR30 | 960 | 0 | 2.2015 | 0 | 0.982 | 0 | 0 | Dropped. Little damage for its time |
| Undulating road | UR40 | 960 | 0 | 1.9515 | 0 | 0.95 | 0 | 0 | Dropped. Little damage for its time |
| Figure-eight pad | F814 | 540 | 846 | 0.9333 | 13.16 | 0.356 | 301.176 | 19.7073 | Wheel lateral force. Also cools the dampers |
| Brake lane | BR30 | 480 | 0 | 1.5348 | 0 | 0.591 | 0 | 0 | Dropped. Little damage for its time, and closed when wet |
| Total |   | 6540 | 6768 |   | 213.209 |   | 5230.82 | 326.923 |   |
| Damage against target |   |   |   |   |   |   |   |   |   |
| Location | Channel | Slope | Track / target | Rig / target | Verdict | Track time left, h |   |   | What it means |
| Wheel vertical | FZ\_LR | 5 | 1.4405 | - | Met on the track | 7.3508 |   |   | Needs 341 h of 348 h. Runs out if closures pass 11% |
| Wheel longitudinal | FX\_LR | 5 | 1.3888 | - | Met on the track |   |   |   |   |
| Wheel lateral | FY\_LR | 5 | 1.2196 | - | Met on the track | Other checks |   |   |   |
| Damper force | DMP\_LR | 5 | 1.5566 | - | Met on the track | Cooling minutes per BB20 pass |   | 1.1197 | Keep at 1.10 or more, spread through the loop. Below that the dampers run too hot |
| Trailing arm strain | ARM\_LR | 5.976 | 1.3482 | - | Met on the track | Loops the passes need |   | 846 | One loop is 4 BB20, 3 CH15, 1 F814 |
| Frame rail at hanger bracket | HGR\_LR | 3 | 1.0065 | - | Met on the track | Loops in the weekly plan |   | 846 | Matches the passes |
| No. 4 crossmember gusset | XMB\_TOR | 3 | 0.4176 | 1.0867 | Met on the rig |   |   |   |   |
| Battery cradle bracket | BAT\_BRK | 3 | 1.711 | - | Met on the track |   |   |   |   |
| Target 1.00 = 95th percentile customer over 8 years or 150,000 miles. Track and rig ratios are not added: they are different frames. |   |   |   |   |   |   |   |   |   |

**Sheet: Weekly plan**

| Weekly plan and running log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One loop = BB20, BB20, CH15, CH15, BB20, BB20, CH15, F814. One block = 12 loops = one battery charge. Enter the loops run in column F each evening. |   |   |   |   |   |   |   |   |   |   |
| Passes in one loop |   | Passes |   |   |   |   |   |   |   |   |
| Belgian block | BB20 | 4 |   |   |   |   |   |   |   |   |
| Chuckholes, 15 mph | CH15 | 3 |   |   |   |   |   |   |   |   |
| Figure-eight pad | F814 | 1 |   |   |   |   |   |   |   |   |
| Date | Week | Work in the bay | Planned loops | Planned total | Loops run | Total run | Behind plan, loops | Lowest track channel, planned total | Lowest track channel, run | Remarks (closures, faults, extra passes) |
| 2026-04-06 | 1 | Start-up check 07:30 to 10:30 | 12 | 12 |   |   |   | 0.0143 |   |   |
| 2026-04-07 | 1 |   | 24 | 36 |   |   |   | 0.0428 |   |   |
| 2026-04-08 | 1 |   | 24 | 60 |   |   |   | 0.0714 |   |   |
| 2026-04-09 | 1 |   | 24 | 84 |   |   |   | 0.0999 |   |   |
| 2026-04-10 | 1 | Inspection 14:30 to 18:30 | 18 | 102 |   |   |   | 0.1213 |   |   |
| 2026-04-13 | 2 |   | 24 | 126 |   |   |   | 0.1499 |   |   |
| 2026-04-14 | 2 |   | 24 | 150 |   |   |   | 0.1785 |   |   |
| 2026-04-15 | 2 |   | 24 | 174 |   |   |   | 0.207 |   |   |
| 2026-04-16 | 2 |   | 24 | 198 |   |   |   | 0.2356 |   |   |
| 2026-04-17 | 2 | Inspection 14:30 to 18:30 | 18 | 216 |   |   |   | 0.257 |   |   |
| 2026-04-21 | 3 |   | 24 | 240 |   |   |   | 0.2855 |   |   |
| 2026-04-22 | 3 |   | 24 | 264 |   |   |   | 0.3141 |   |   |
| 2026-04-23 | 3 |   | 24 | 288 |   |   |   | 0.3426 |   |   |
| 2026-04-24 | 3 | Inspection 14:30 to 18:30 | 18 | 306 |   |   |   | 0.364 |   |   |
| 2026-04-27 | 4 |   | 24 | 330 |   |   |   | 0.3926 |   |   |
| 2026-04-28 | 4 |   | 24 | 354 |   |   |   | 0.4212 |   |   |
| 2026-04-29 | 4 |   | 24 | 378 |   |   |   | 0.4497 |   |   |
| 2026-04-30 | 4 |   | 24 | 402 |   |   |   | 0.4783 |   |   |
| 2026-05-01 | 4 | Inspection 14:30 to 18:30 | 18 | 420 |   |   |   | 0.4997 |   |   |
| 2026-05-04 | 5 |   | 24 | 444 |   |   |   | 0.5282 |   |   |
| 2026-05-05 | 5 |   | 24 | 468 |   |   |   | 0.5568 |   |   |
| 2026-05-06 | 5 |   | 24 | 492 |   |   |   | 0.5853 |   |   |
| 2026-05-07 | 5 |   | 24 | 516 |   |   |   | 0.6139 |   |   |
| 2026-05-08 | 5 | Inspection 14:30 to 18:30 | 18 | 534 |   |   |   | 0.6353 |   |   |
| 2026-05-11 | 6 |   | 24 | 558 |   |   |   | 0.6638 |   |   |
| 2026-05-12 | 6 |   | 24 | 582 |   |   |   | 0.6924 |   |   |
| 2026-05-13 | 6 |   | 24 | 606 |   |   |   | 0.721 |   |   |
| 2026-05-14 | 6 |   | 24 | 630 |   |   |   | 0.7495 |   |   |
| 2026-05-15 | 6 | Inspection 14:30 to 18:30 | 18 | 648 |   |   |   | 0.7709 |   |   |
| 2026-05-18 | 7 |   | 24 | 672 |   |   |   | 0.7995 |   |   |
| 2026-05-19 | 7 |   | 24 | 696 |   |   |   | 0.828 |   |   |
| 2026-05-20 | 7 |   | 24 | 720 |   |   |   | 0.8566 |   |   |
| 2026-05-21 | 7 |   | 24 | 744 |   |   |   | 0.8851 |   |   |
| 2026-05-22 | 7 | Inspection 14:30 to 18:30 | 18 | 762 |   |   |   | 0.9065 |   |   |
| 2026-05-26 | 8 |   | 24 | 786 |   |   |   | 0.9351 |   |   |
| 2026-05-27 | 8 |   | 24 | 810 |   |   |   | 0.9636 |   |   |
| 2026-05-28 | 8 |   | 24 | 834 |   |   |   | 0.9922 |   |   |
| 2026-05-29 | 8 | Final inspection 14:30 to 18:30 | 12 | 846 |   |   |   | 1.0065 |   |   |
| Total |   |   | 846 |   | 0 |   |   |   |   |   |
| Red in column H: more than one full day behind. Use the recovery steps in the test method. Site closed Monday, April 20 and Monday, May 25. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Time**

| Track time |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Cycle = pass + return leg + turn and merge, from the Track User Guide 2026. |   |   |   |   |   |   |   |   |   |
| Time and energy for one cycle |   |   |   |   |   |   |   |   |   |
| Surface | Time on surface, s | Return leg, ft | Return speed, mph | Turn and merge, s | Minutes per cycle | Energy run, kWh | Cycles in energy run | kWh per cycle | Source run |
| BB20 | 76 | 2150 | 25 | 25 | 2.6606 | 4.84 | 4 | 1.21 | P-015 |
| WB12 | 40 | 1000 | 20 | 25 | 1.6515 | 4.61 | 10 | 0.461 | P-019 |
| FT04 | 41 | 420 | 10 | 40 | 1.8273 | 2.49 | 10 | 0.249 | P-024 |
| CH15 | 20 | 760 | 20 | 25 | 1.1818 | 3.29 | 10 | 0.329 | P-032 |
| CH25 | 13 | 900 | 20 | 25 | 1.1447 | 3.96 | 10 | 0.396 | P-036 |
| PR30 | 48 | 2600 | 30 | 25 | 2.2015 | 9.82 | 10 | 0.982 | P-040 |
| UR40 | 33 | 2600 | 30 | 25 | 1.9515 | 9.5 | 10 | 0.95 | P-044 |
| F814 | 56 | 0 |   | 0 | 0.9333 | 3.56 | 10 | 0.356 | P-048 |
| BR30 | 48 | 700 | 25 | 25 | 1.5348 | 5.91 | 10 | 0.591 | P-052 |
| Time available |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Where it comes from |   |   |   |   |   |   |
| Weekdays, April 6 to May 29 | 40 | days | Booking 26-0317 |   |   |   |   |   |   |
| Site holidays, April 20 and May 25 | 2 | days | Booking 26-0317 |   |   |   |   |   |   |
| Lane hours per day | 12 | h | 07:00 to 19:00, Track User Guide 1 |   |   |   |   |   |   |
| Daily inspection and torque check | 1 | h per day | Track User Guide 1. Inside lane hours |   |   |   |   |   |   |
| Lane hours booked | 456 | h |   |   |   |   |   |   |   |
| Chassis inspections | 8 | number | KV7-ENG-052 section 4: one in every week |   |   |   |   |   |   |
| Hours for each inspection | 4 | h | KV7-ENG-052 section 4 |   |   |   |   |   |   |
| Hours left for running and charging | 386 | h |   |   |   |   |   |   |   |
| Closures, share of hours | 0.09 |   | Track average for April and May, six seasons |   |   |   |   |   |   |
| Start-up check on day 1 | 3 | h | Our allowance |   |   |   |   |   |   |
| Time available | 348.26 | h |   |   |   |   |   |   |   |
| Time needed |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Where it comes from |   |   |   |   |   |   |
| Driving | 213.209 | h | Passes x minutes per cycle |   |   |   |   |   |   |
| Energy used | 5230.82 | kWh | Passes x kWh per cycle |   |   |   |   |   |   |
| Average charging power | 46 | kW | KV7-ENG-052 section 2: 50 kW charger, 10 to 80%, taper included |   |   |   |   |   |   |
| Charging | 113.713 | h | The charger is off overnight, so all charging is inside lane hours |   |   |   |   |   |   |
| Average energy per charge | 50 | kWh | Three charges a day: two between blocks and one part charge (evening or morning) |   |   |   |   |   |   |
| Overhead per charge | 6 | min | KV7-ENG-052 section 2 |   |   |   |   |   |   |
| Charge overhead | 10.4616 | h |   |   |   |   |   |   |   |
| Driver changes | 3.525 | h | 3 minutes in the middle of each 12-loop block. Other changes happen while charging |   |   |   |   |   |   |
| Time needed | 340.909 | h |   |   |   |   |   |   |   |
| Time left | 7.3508 | h |   |   |   |   |   |   |   |
| Closures at which the time runs out | 0.109 |   | Compare with the 9% average |   |   |   |   |   |   |

**Sheet: Damage**

| Damage per pass, per road mile, and by surface |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit: rough miles. 1.0 is the damage in one mile of rough local road (R4) on that channel. Values come from kv7\_damage.py. |   |   |   |   |   |   |   |   |
| Damage in one pass |   |   |   |   |   |   |   |   |
| Surface | FZ\_LR | FX\_LR | FY\_LR | DMP\_LR | ARM\_LR | HGR\_LR | XMB\_TOR | BAT\_BRK |
| BB20 | 4.6604 | 0.6938 | 0.2723 | 7.7993 | 5.5055 | 7.5453 | 8.8286 | 12.8929 |
| WB12 | 0.4185 | 0.0925 | 0.0127 | 4.3305 | 0.6411 | 1.4827 | 0.0989 | 4.5941 |
| FT04 | 0.0064 | 0.2009 | 0 | 0.0001 | 0.0163 | 0.1488 | 11.719 | 0.0067 |
| CH15 | 2.6919 | 12.353 | 0.099 | 1.0261 | 1.9149 | 0.901 | 1.3879 | 0.6589 |
| CH25 | 12.7798 | 176.874 | 0.3627 | 4.5201 | 11.8328 | 5.1426 | 6.4015 | 10.1415 |
| PR30 | 0.2207 | 0.0061 | 0.0583 | 0.7425 | 0.5368 | 1.1589 | 2.1577 | 2.1559 |
| UR40 | 0.1253 | 0.0002 | 0.0137 | 0.3287 | 0.2498 | 0.8633 | 0.2788 | 0.2314 |
| F814 | 0.0182 | 0.0001 | 76.596 | 0.0004 | 0.1063 | 0.7962 | 0.2315 | 0.0158 |
| BR30 | 0.0006 | 0.0276 | 0.0033 | 0.0011 | 0.0036 | 0.0221 | 0.056 | 0.0263 |
| Day 1 check factor | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Factor = track ratio from kv7\_damage.py with the day 1 passes / the October ratio in row 39. It scales every surface on that channel. |   |   |   |   |   |   |   |   |
| Damage in one road mile |   |   |   |   |   |   |   |   |
| Road | FZ\_LR | FX\_LR | FY\_LR | DMP\_LR | ARM\_LR | HGR\_LR | XMB\_TOR | BAT\_BRK |
| R1\_INTERSTATE | 0.0096 | 0.0002 | 0.0278 | 0.0052 | 0.0249 | 0.0564 | 0.0446 | 0.0794 |
| R2\_ARTERIAL | 0.0461 | 0.0041 | 0.3091 | 0.0659 | 0.0581 | 0.1161 | 0.0956 | 0.1224 |
| R3\_LOCAL\_SMOOTH | 0.0148 | 0.0152 | 0.4192 | 0.04 | 0.0309 | 0.1127 | 0.1772 | 0.088 |
| R4\_LOCAL\_ROUGH | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| R5\_YARD\_CURB | 0.1422 | 4.2887 | 0.8808 | 0.385 | 0.2244 | 1.3639 | 18.3755 | 1.008 |
| Schedule damage by surface |   |   |   |   |   |   |   |   |
| Surface | FZ\_LR | FX\_LR | FY\_LR | DMP\_LR | ARM\_LR | HGR\_LR | XMB\_TOR | BAT\_BRK |
| BB20 | 15770.9 | 2347.72 | 921.321 | 26392.9 | 18630.7 | 25533.1 | 29876 | 43629.6 |
| WB12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| FT04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CH15 | 6831.99 | 31351.9 | 251.164 | 2604.19 | 4860.07 | 2286.62 | 3522.59 | 1672.22 |
| CH25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PR30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UR40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F814 | 15.3697 | 0.0719 | 64800.2 | 0.3569 | 89.8985 | 673.579 | 195.869 | 13.4002 |
| BR30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Track total | 22618.3 | 33699.7 | 65972.7 | 28997.4 | 23580.7 | 28493.3 | 33594.4 | 45315.2 |
| Customer target | 15701.7 | 24265 | 54092.4 | 18628.4 | 17490.3 | 28309.9 | 80442.1 | 26484.4 |
| Track / target | 1.4405 | 1.3888 | 1.2196 | 1.5566 | 1.3482 | 1.0065 | 0.4176 | 1.711 |
| Raw damage in one rough mile | 5665920000 | 5800160 | 845420 | 69659900 | 0 | 481346000 | 12507300 | 260148000 |
| Slope | 5 | 5 | 5 | 5 | 5.976 | 3 | 3 | 3 |
| Raw damage: sum of range to the power of the slope, in kN or µε. For ARM\_LR it is Miner damage on the median rig line. |   |   |   |   |   |   |   |   |

**Sheet: Customer**

| Customer target, van by van |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Miles from telematics query FT-2291, scaled to the design life. Damage in rough miles, added up for each van. Yellow cells are inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Design life, years |   |   | 8 |   | Vans used |   |   | 82 |   |   |   |   |   |   |   |
| Design life, miles |   |   | 150000 |   | Vans that reach the mileage limit first |   |   | 43 |   |   |   |   |   |   |   |
| Customer percentile |   |   | 0.95 |   | Van 704418 is left out: a 14-day holiday loaner does not describe a year of use. |   |   |   |   |   |   |   |   |   |   |
| Shortest log used, days |   |   | 90 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Target |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Median van |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Highest van |
| VIN last 6 | Fleet | Depot | Days logged | R1 mi | R2 mi | R3 mi | R4 mi | R5 mi | Miles per year | Years in design life | R1 life mi | R2 life mi | R3 life mi | R4 life mi | R5 life mi |
| 357605 | Beacon Linen Service | Chelsea MA | 215 | 679.1 | 3312.2 | 3387.8 | 971.8 | 217.7 | 14556.7 | 8 | 9229.44 | 45015.1 | 46042.6 | 13207.4 | 2958.69 |
| 370359 | Beacon Linen Service | Chelsea MA | 232 | 1102.4 | 4514.1 | 3750.7 | 761.7 | 309.7 | 16434 | 8 | 13884.5 | 56854.3 | 47239.4 | 9593.48 | 3900.62 |
| 676164 | Beacon Linen Service | Chelsea MA | 224 | 715.2 | 2695.9 | 3243.5 | 560.1 | 169.7 | 12040.9 | 8 | 9329.53 | 35167.1 | 42310.3 | 7306.3 | 2213.68 |
| 751982 | Beacon Linen Service | Chelsea MA | 229 | 712.9 | 2935.7 | 2796.3 | 511.2 | 119.1 | 11284.8 | 8 | 9096.48 | 37459 | 35680.3 | 6522.82 | 1519.7 |
| 755814 | Beacon Linen Service | Chelsea MA | 342 | 1052.5 | 3848.1 | 3609.9 | 971.8 | 225.9 | 10368.2 | 8 | 8992.41 | 32877.6 | 30842.5 | 8302.92 | 1930.06 |
| 850249 | Beacon Linen Service | Chelsea MA | 232 | 755.7 | 3373.6 | 4079.3 | 599.3 | 169.2 | 14133.1 | 8 | 9517.91 | 42489.9 | 51378.1 | 7548.08 | 2131.04 |
| 944964 | Beacon Linen Service | Chelsea MA | 282 | 919.7 | 3522.3 | 3260.1 | 822.3 | 157.4 | 11244.8 | 8 | 9529.66 | 36497 | 33780.2 | 8520.43 | 1630.93 |
| 979292 | Beacon Linen Service | Chelsea MA | 263 | 1076.8 | 4080.7 | 3800.4 | 1116.5 | 299.9 | 14407.7 | 8 | 11963.5 | 45337.7 | 42223.5 | 12404.6 | 3331.97 |
| 992539 | Beacon Linen Service | Chelsea MA | 225 | 746.7 | 3088.4 | 3060.7 | 669.3 | 252.9 | 12691.2 | 8 | 9697.14 | 40108 | 39748.3 | 8691.98 | 3284.33 |
| 178883 | Beacon Linen Service | Worcester MA | 232 | 2401.6 | 3828.6 | 2916.9 | 414.5 | 78.4 | 15176.8 | 8 | 30247.7 | 48220.6 | 36737.9 | 5220.56 | 987.434 |
| 262092 | Beacon Linen Service | Worcester MA | 302 | 2367.5 | 6340.1 | 4190 | 541.1 | 187.5 | 16480 | 8 | 22906.7 | 61343.6 | 40540.3 | 5235.41 | 1814.16 |
| 477920 | Beacon Linen Service | Worcester MA | 260 | 2756.3 | 6181.1 | 4425.7 | 526.3 | 161.7 | 19739.1 | 7.5991 | 29424.4 | 65985.2 | 47245.8 | 5618.42 | 1726.2 |
| 622854 | Beacon Linen Service | Worcester MA | 302 | 2937.8 | 5089.7 | 3665.1 | 790.4 | 163.2 | 15294.8 | 8 | 28424.7 | 49245.4 | 35461.7 | 7647.51 | 1579.04 |
| 741405 | Beacon Linen Service | Worcester MA | 281 | 3137.1 | 5630.6 | 5825.1 | 613.4 | 209.8 | 20038.1 | 7.4858 | 30524.5 | 54786.6 | 56679.1 | 5968.47 | 2041.39 |
| 979681 | Beacon Linen Service | Worcester MA | 305 | 3086.2 | 5009.4 | 3743.8 | 1167.6 | 181.8 | 15794.1 | 8 | 29566.8 | 47991.7 | 35866.8 | 11186 | 1741.7 |
| 137344 | Northgate Bakery Dist. | Albany NY | 318 | 20551.2 | 9154.3 | 3348.3 | 431.4 | 64.3 | 38534.4 | 3.8926 | 91884.5 | 40928.9 | 14970.3 | 1928.79 | 287.486 |
| 238892 | Northgate Bakery Dist. | Albany NY | 286 | 17463.6 | 11164.3 | 3851.5 | 543.2 | 79.6 | 42274.8 | 3.5482 | 79134.9 | 50590.1 | 17452.8 | 2461.47 | 360.701 |
| 378726 | Northgate Bakery Dist. | Albany NY | 269 | 16201.5 | 7624.8 | 2632 | 385.9 | 82.2 | 36560.8 | 4.1027 | 90254.4 | 42475.8 | 14662.2 | 2149.75 | 457.915 |
| 385449 | Northgate Bakery Dist. | Albany NY | 288 | 20039.7 | 7601.3 | 2892.4 | 407.8 | 59 | 39315.4 | 3.8153 | 96965.7 | 36780.2 | 13995.4 | 1973.21 | 285.482 |
| 506163 | Northgate Bakery Dist. | Albany NY | 260 | 18706.6 | 9627.7 | 2416.5 | 463.3 | 57.4 | 43930.4 | 3.4145 | 89729.9 | 46181.2 | 11591.2 | 2222.31 | 275.331 |
| 734780 | Northgate Bakery Dist. | Albany NY | 288 | 18064.2 | 9560.1 | 3020.5 | 342.7 | 58.4 | 39373.3 | 3.8097 | 87278.2 | 46190.2 | 14593.7 | 1655.77 | 282.163 |
| 824271 | Northgate Bakery Dist. | Albany NY | 253 | 14620.9 | 6181.3 | 2287 | 588.8 | 50.7 | 34256.6 | 4.3787 | 92425.4 | 39074.8 | 14457.2 | 3722.07 | 320.498 |
| 867378 | Northgate Bakery Dist. | Albany NY | 219 | 14372.2 | 5486.4 | 2173.9 | 290.3 | 48.5 | 37311 | 4.0203 | 96365.9 | 36786.4 | 14576 | 1946.47 | 325.193 |
| 158307 | Northgate Bakery Dist. | Portland ME | 257 | 12491.4 | 7442.1 | 2828.6 | 388.4 | 75.9 | 33009.5 | 4.5441 | 80671.6 | 48062.3 | 18267.6 | 2508.35 | 490.175 |
| 184441 | Northgate Bakery Dist. | Portland ME | 291 | 20514.8 | 6878.3 | 2890.3 | 508.5 | 73.5 | 38740.8 | 3.8719 | 99698 | 33427.2 | 14046.3 | 2471.21 | 357.196 |
| 257204 | Northgate Bakery Dist. | Portland ME | 311 | 17121.9 | 10375.2 | 3702.7 | 467.6 | 84 | 37290 | 4.0225 | 80887.3 | 49014.5 | 17492.3 | 2209.04 | 396.833 |
| 297727 | Northgate Bakery Dist. | Portland ME | 223 | 15641.8 | 7774.4 | 2596.3 | 307 | 65.9 | 43216.4 | 3.4709 | 88923 | 44197.2 | 14759.9 | 1745.28 | 374.639 |
| 353758 | Northgate Bakery Dist. | Portland ME | 302 | 16193.6 | 8706.5 | 3976.2 | 812.1 | 132.9 | 36067 | 4.1589 | 81453.2 | 43793.4 | 20000.1 | 4084.83 | 668.482 |
| 529288 | Northgate Bakery Dist. | Portland ME | 288 | 21134.3 | 6361.3 | 2656.1 | 486 | 75.9 | 38951.9 | 3.8509 | 103216 | 31067.5 | 12971.9 | 2373.54 | 370.683 |
| 593113 | Northgate Bakery Dist. | Portland ME | 248 | 12829.2 | 6540.6 | 3028 | 506.4 | 70.4 | 33836.6 | 4.4331 | 83761.2 | 42703.2 | 19769.7 | 3306.26 | 459.638 |
| 782702 | Northgate Bakery Dist. | Portland ME | 267 | 11262.7 | 6315.9 | 2437.4 | 393.3 | 46.8 | 27983.5 | 5.3603 | 82586.9 | 46313.1 | 17872.9 | 2883.98 | 343.174 |
| 198240 | Old Colony Uniform | Brockton MA | 232 | 5085.4 | 7282 | 3887.7 | 423.7 | 228 | 26617.3 | 5.6354 | 45118.5 | 64607.1 | 34492.3 | 3759.14 | 2022.85 |
| 302775 | Old Colony Uniform | Brockton MA | 230 | 2910.4 | 5790.7 | 3602 | 349.9 | 101.9 | 20255.3 | 7.4055 | 34226.8 | 68099.7 | 42360.2 | 4114.89 | 1198.36 |
| 333092 | Old Colony Uniform | Brockton MA | 246 | 3277.2 | 5816 | 3758.5 | 476.7 | 121.1 | 19969.2 | 7.5116 | 36550.1 | 64864.9 | 41917.9 | 5316.55 | 1350.61 |
| 394095 | Old Colony Uniform | Brockton MA | 251 | 3562.3 | 6183.5 | 3598.9 | 373.1 | 69.2 | 20062.6 | 7.4766 | 38757.2 | 67275.3 | 39155.4 | 4059.26 | 752.883 |
| 449433 | Old Colony Uniform | Brockton MA | 290 | 4809.3 | 8372.8 | 4272.6 | 469.6 | 201.7 | 22829.4 | 6.5705 | 39798.9 | 69288.3 | 35357.5 | 3886.13 | 1669.15 |
| 653519 | Old Colony Uniform | Brockton MA | 281 | 3899.2 | 5454.3 | 3300.1 | 384.3 | 98.3 | 17074.7 | 8 | 40546.1 | 56717 | 34316.3 | 3996.17 | 1022.18 |
| 666131 | Old Colony Uniform | Brockton MA | 268 | 2355.1 | 3528.5 | 2393.2 | 177.4 | 79.8 | 11630.8 | 8 | 25677.6 | 38471.2 | 26093 | 1934.19 | 870.058 |
| 849909 | Old Colony Uniform | Brockton MA | 233 | 3250.8 | 4579.8 | 2995.2 | 434.8 | 102.4 | 17812.6 | 8 | 40767.5 | 57434.2 | 37562.1 | 5452.73 | 1284.18 |
| 207973 | Old Colony Uniform | New Haven CT | 333 | 3124.7 | 5998 | 4018.1 | 851.7 | 197.2 | 15563.9 | 8 | 27418.5 | 52631.1 | 35257.9 | 7473.48 | 1730.39 |
| 266431 | Old Colony Uniform | New Haven CT | 217 | 2295.3 | 4476.1 | 3520 | 290.4 | 96 | 17972.7 | 8 | 30907.2 | 60272.6 | 47398.3 | 3910.36 | 1292.68 |
| 434177 | Old Colony Uniform | New Haven CT | 293 | 4261 | 6814.6 | 5184.5 | 692.8 | 120.4 | 21283.4 | 7.0478 | 37435.6 | 59870.7 | 45549.2 | 6086.7 | 1057.79 |
| 498769 | Old Colony Uniform | New Haven CT | 312 | 4317.4 | 6049.1 | 4502.9 | 359.1 | 134.6 | 17985.2 | 8 | 40434.1 | 56652.1 | 42171.4 | 3363.11 | 1260.58 |
| 706796 | Old Colony Uniform | New Haven CT | 302 | 4252.1 | 6283.5 | 4885.3 | 647.4 | 151.8 | 19617.2 | 7.6464 | 39322.5 | 58108.5 | 45178.2 | 5987.02 | 1403.81 |
| 753298 | Old Colony Uniform | New Haven CT | 316 | 3447.4 | 5883.1 | 4789.8 | 506.9 | 199.8 | 17137.9 | 8 | 31877.5 | 54400.1 | 44290.5 | 4687.22 | 1847.52 |
| 397445 | Pilgrim Parcel | Everett MA | 248 | 740.3 | 5329.4 | 4556.3 | 1079.3 | 189.7 | 17518.7 | 8 | 8722.41 | 62792.4 | 53683.5 | 12716.6 | 2235.09 |
| 404913 | Pilgrim Parcel | Everett MA | 288 | 1014.6 | 5741.5 | 6478.7 | 1334.4 | 205.5 | 18737.7 | 8 | 10294 | 58252.3 | 65731.8 | 13538.6 | 2084.97 |
| 416302 | Pilgrim Parcel | Everett MA | 271 | 901.7 | 4866.8 | 3982.3 | 859.6 | 301.9 | 14707.4 | 8 | 9722.39 | 52475.2 | 42938.3 | 9268.45 | 3255.17 |
| 470785 | Pilgrim Parcel | Everett MA | 218 | 550 | 3747.3 | 3722.1 | 695.8 | 180.9 | 14905 | 8 | 7372.02 | 50227.6 | 49889.8 | 9326.27 | 2424.72 |
| 479255 | Pilgrim Parcel | Everett MA | 217 | 1109.9 | 4349 | 5815 | 900.2 | 222.7 | 20866 | 7.1887 | 13429.7 | 52622.5 | 70360.9 | 10892.3 | 2694.65 |

… (34 more rows and more columns in the original file)

**Sheet: Rig**

| No. 4 crossmember on the Worcester frame torsion rig |   |   |   |
|---|---|---|---|
| Spare frame KV7-F2. The track cannot reach this target in eight weeks. Yellow cells are inputs. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Frame twist amplitude, plus and minus | 1.5 | deg | Inside the checked range (1.0 to 1.5). FT04 peaks at 1.4, the recorded customer yard at 1.25 |
| Gauge strain | 104 | µε per deg | FP-25-1187 section 4, KV7-P3 bare frame on the same rig |
| Strain range per cycle | 312 | µε |   |
| Slope | 3 |   | As-welded fillet. No fatigue data held, standard weld slope |
| Damage per cycle | 30371328 | µε^slope |   |
| Customer target | 1,006,113,697,938.67 | µε^slope | 95th percentile customer, same basis as the track |
| Cycles for 1.00 | 33127.1 | cycles |   |
| Cycles to run | 36000 | cycles | Round number above the target. Changes the ratio below |
| Rig / target | 1.0867 |   |   |
| Frequency | 0.5 | Hz | Rig plate: continuous duty to 2.0 deg |
| Running time | 20 | h |   |
| Weld checks | 6 | number | Every 6,000 cycles, one hour each |
| Running and checks | 26 | h | About 3.5 shifts of 8 h. Ask for 5 working days with fitting and strip-down |
| Other twist settings |   |   |   |
| Amplitude, deg | Cycles for 1.00 | Hours at 0.5 Hz | Comment |
| 1.25 | 57243.6 | 31.802 | Same peak as the recorded customer yard |
| 1.5 | 33127.1 | 18.4039 | Recommended |
| 2 | 13975.5 | 7.7642 | Rig limit. Above the checked strain range and 60% above the recorded customer peak |

**Sheet: Options**

| Other schedules, on the same KV7 target |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Passes are inputs. Ratios and hours recalculate. |   |   |   |   |   |   |
| Surface | Recommended track schedule | Ridgeline KV5 schedule as it stands | Everything on the track, no CH25 | Everything on the track, with CH25 |   |   |
| BB20 | 3384 | 1800 | 3396 | 0 |   |   |
| WB12 | 0 | 480 | 0 | 0 |   |   |
| FT04 | 0 | 300 | 4092 | 3968 |   |   |
| CH15 | 2538 | 0 | 1710 | 0 |   |   |
| CH25 | 0 | 1020 | 0 | 5290 |   |   |
| PR30 | 0 | 960 | 0 | 0 |   |   |
| UR40 | 0 | 960 | 0 | 0 |   |   |
| F814 | 846 | 540 | 693 | 682 |   |   |
| BR30 | 0 | 480 | 0 | 0 |   |   |
| Driving and charging, h | 337.384 | 332.4 | 460.62 | 311.325 |   |   |
| Time available, h | 348.26 | 348.26 | 348.26 | 348.26 |   |   |
| Damage / target |   |   |   |   |   |   |
| Wheel vertical (FZ\_LR) | 1.4405 | 1.3992 | 1.3036 | 4.308 |   |   |
| Wheel longitudinal (FX\_LR) | 1.3888 | 7.4916 | 1.0015 | 38.5931 |   |   |
| Wheel lateral (FY\_LR) | 1.2196 | 0.782 | 1.0015 | 1.0012 |   |   |
| Damper force (DMP\_LR) | 1.5566 | 1.1679 | 1.5161 | 1.2836 |   |   |
| Trailing arm strain (ARM\_LR) | 1.3482 | 1.3211 | 1.2642 | 3.5867 |   |   |
| Frame rail at hanger bracket (HGR\_LR) | 1.0065 | 0.7759 | 1.0005 | 1.001 |   |   |
| No. 4 crossmember gusset (XMB\_TOR) | 0.4176 | 0.354 | 1.0003 | 1.001 |   |   |
| Battery cradle bracket (BAT\_BRK) | 1.711 | 1.4375 | 1.6972 | 2.0271 |   |   |
| Verdict | Use this, with the crossmember on the rig | Short on three channels, and CH25 takes the arm past yield | Does not fit, before any allowance for damper heat | Fits, but longitudinal damage is near 40 times the target and the arm goes past yield |   |   |
| Highest load on each surface against the customer roads |   |   |   |   |   |   |
| Channel | Highest on customer roads | BB20 | CH15 | CH25 | F814 | CH25 / roads |
| Wheel vertical (FZ\_LR) | 72.32 | 62.56 | 84.33 | 115.99 | 45.37 | 1.6038 |
| Wheel longitudinal (FX\_LR) | 14.42 | 8.91 | 25.03 | 43.96 | 1.35 | 3.0485 |
| Wheel lateral (FY\_LR) | 9.02 | 4.38 | 4.68 | 6.55 | 20.29 | 0.7262 |
| Damper force (DMP\_LR) | 13.88 | 14.37 | 15.96 | 22.3 | 3.43 | 1.6066 |
| Trailing arm strain (ARM\_LR) | 2003 | 1755 | 2217.5 | 3053.5 | 1552 | 1.5245 |
| Frame rail at hanger bracket (HGR\_LR) | 463 | 425.5 | 523 | 960.75 | 517.25 | 2.0751 |
| No. 4 crossmember gusset (XMB\_TOR) | 130.25 | 79.5 | 78.75 | 145 | 47.5 | 1.1132 |
| Battery cradle bracket (BAT\_BRK) | 302.25 | 336.5 | 363.25 | 619.25 | 186.75 | 2.0488 |
| Largest reading either way, kN or µε. Arm yield is 560 MPa minimum / 206 GPa = 2,718 µε. CH25 reads 3,054 µε and CH15 2,218 µε. CH15 is 1.7 times the recorded roads lengthwise and F814 is 2.3 times sideways. About 7 miles of road were recorded, so a life on the road will hold higher peaks than … |   |   |   |   |   |   |
| If the slope is different: track / target with the recommended passes |   |   |   |   |   |   |
| Channel | Slope used | Slope 3 | Slope 4 | Slope 5 | Slope 6 | Slope 7 |
| Wheel vertical (FZ\_LR) | 5 | 1.33 | 1.47 | 1.44 | 1.44 | 1.49 |
| Wheel longitudinal (FX\_LR) | 5 | 0.77 | 0.92 | 1.39 | 2.23 | 3.54 |
| Wheel lateral (FY\_LR) | 5 | 0.25 | 0.53 | 1.22 | 2.77 | 6.13 |
| Damper force (DMP\_LR) | 5 | 1.3 | 1.56 | 1.56 | 1.53 | 1.52 |
| Trailing arm strain (ARM\_LR) | 5.976 | 0.43 | 0.9 | 1.24 | 1.35 | 1.35 |
| Frame rail at hanger bracket (HGR\_LR) | 3 | 1.01 | 1.24 | 1.33 | 1.41 | 1.53 |
| No. 4 crossmember gusset (XMB\_TOR) | 3 | 0.42 | 0.28 | 0.16 | 0.09 | 0.05 |
| Battery cradle bracket (BAT\_BRK) | 3 | 1.71 | 2.79 | 3.76 | 4.95 | 6.56 |
| Fixed values, run from the load data on February schedule passes. The three welds are read at the weld itself, so slopes 3 to 5 are the range that matters there, and the two on the track stay above 1.00. |   |   |   |   |   |   |
| Wheel longitudinal and lateral force drop below 1.00 at slopes of 4 and less. No part curve applies to a force channel, so treat those two as indicative. The rig is at 1.09 at slope 3 and higher at any steeper slope. |   |   |   |   |   |   |

**Sheet: Basis**

| Basis, sources and assumptions |   |   |   |
|---|---|---|---|
| What changed from the Ridgeline KV5 method |   |   |   |
| Item | Ridgeline KV5 | KV7 schedule | Effect |
| Slope | 5 on all channels | 3 on the three welds, 5.98 on the arm from the Blackstone results, 5 on forces | With slope 5 the KV5 passes look three times over target at the hanger bracket. At slope 3 they reach 0.78 |
| Customer | 95th percentile mileage with the average road mix | Damage added up for each van, then the 95th percentile on each channel | The highest-mileage vans are highway vans. The most damaged are urban parcel and linen vans |
| Life | 8 years | 8 years or 150,000 miles, whichever comes first | 43 of 82 vans reach 150,000 miles first. Ignoring the limit raises the targets by 1 to 33% |
| Chuckholes | CH25 | CH15 | CH25 reads 3,054 µε on the arm, past yield. The driver called hard contact on run P-035 |
| Track time | Fuel stop, 10 min a day | Charging inside lane hours, about 3 h a day | One third of the working time |
| Kept from Ridgeline: surface names and codes, the Belgian block as the base, repeated identical blocks with inspections between, cycle times, and the rule of 1.0 or more on every channel. |   |   |   |
| Assumptions |   |   |   |
| The load data are for the left rear corner. The right side is taken as equal: CH15 alternates sides and F814 turns both ways. |   |   |   |
| KV5 diesel routes stand in for KV7 routes. Every road mile is taken at full test weight, which is severe for vans that run part loaded. |   |   |   |
| Each surface and road is described by one recorded pass. Day 1 check passes compare this with the van as it is now. |   |   |   |
| Return legs on the access road add no damage. They were not recorded. |   |   |   |
| No endurance limit is used. Small cycles count on both the road and the track. |   |   |   |
| Three arm strain spikes on the public road runs were removed: R-004 at 114.085 s, R-011 at 76.710 s and 169.355 s. Each is one sample that no other channel saw. Left in, they raise the arm target 2.8 times. |   |   |   |
| Braking reads positive on FX\_LR, while the report says negative is rearward. If the brake part of the signal has the wrong sign, the FX ratio rises from 1.39 to about 3.5, so the schedule is safe either way. Fort Point needs to settle it. |   |   |   |
| Damper heat: fitted to the October soak (35 to 119 °C in 8 passes) and the cool-down (105 to 44 °C in 10 minutes). In the loop the peak is estimated at about 104 °C at 12 °C outside, and about 114 °C at 22 °C. The 90 °C rule in the method covers warm days. |   |   |   |
| Moving from lane to lane is taken to fit inside the Guide's turn and merge time. Time the first block: 182 minutes of driving is the plan. |   |   |   |
| Trailing arm fatigue line, Blackstone TR-0881 rev B |   |   |   |
| Specimen | Strain amplitude, µε | Cycles | Result |
| TA-01 | 1150 | 109600 | failed |
| TA-02 | 1150 | 114600 | failed |
| TA-03 | 1150 | 101700 | failed |
| TA-04 | 1050 | 247900 | failed |
| TA-05 | 1050 | 204500 | failed |
| TA-06 | 1050 | 277100 | failed |
| TA-07 | 950 | 508600 | failed |
| TA-08 | 950 | 363200 | failed |
| TA-09 | 950 | 576800 | failed |
| TA-10 | 860 | 580400 | failed |
| TA-11 | 860 | 524600 | failed |
| TA-12 | 860 | 596000 | failed |
| TA-13 | 780 | 1171000 | failed |
| TA-14 | 780 | 1541600 | failed |
| TA-15 | 690 | 5000000 | suspended (not in the fit) |
| TA-16 | 690 | 5000000 | suspended (not in the fit) |
| Slope of the fit | 5.9761 | R = 0.1. 14 failures |   |
| Arm damage, customer | 0.158 | Miner sum on the median line. 1.0 is the median failure |   |
| Arm damage, track | 0.213 | The arm is not expected to crack in this test |   |
| Sources |   |   |   |
| Load data: FP-25-1187 Rev A, KV7\_RLDA\_ProvingGround\_Oct2025.mat, KV7\_RLDA\_PublicRoad\_Oct2025.mat, KV7\_RLDA\_run\_log.csv |   |   |   |
| Vehicle, battery, inspection: KV7-ENG-052 rev C |   |   |   |
| Customer miles: FT-2291, 83 vans, 82 used |   |   |   |
| Track: Track User Guide 2026 issue 1, booking 26-0317 |   |   |   |
| KV5 schedule: Ridgeline RTA-19-044 |   |   |   |

## KV7\_test\_method.docx

[Open the file](output/KV7_test_method.docx) · Word document, 79 KB

*Van KV7-P3. Androscoggin Proving Ground, booking 26-0317, April 6 to May 29, 2026. Spare frame KV7-F2, Worcester. Crew pages start on page 2.*

#### Recommendation

**Run 846 loops of three surfaces on the track, and test the No. 4 crossmember on your frame torsion rig in Worcester.** Between them, all eight channels reach the target: a 95th percentile customer over 8 years or 150,000 miles, whichever comes first. The track cannot do the crossmember in this booking. Without the 25 mph chuckholes, that would take 461 hours and there are 348.

| **Damage / target (1.00 needed)** | **Track** | **Rig** |     | **Damage / target (1.00 needed)** | **Track** | **Rig** |
|-----------------------------------|-----------|---------|-----|-----------------------------------|-----------|---------|
| Wheel vertical                    | 1.44      |         |     | Trailing arm strain               | 1.35      |         |
| Wheel longitudinal                | 1.39      |         |     | Frame rail at hanger bracket      | 1.01      |         |
| Wheel lateral                     | 1.22      |         |     | **No. 4 crossmember gusset**      | 0.42      | 1.09    |
| Damper force                      | 1.56      |         |     | Battery cradle bracket            | 1.71      |         |

##### Basis

- **Customer.** We added up the damage for each of 82 fleet vans and took the 95th percentile on each channel. Urban parcel and linen vans set the target. The high-mileage highway vans do not.

- **Slopes.** Welds use slope 3 and the arm uses 6.0 from the Blackstone results. Ridgeline used 5 everywhere. At slope 5 the old schedule looks three times over target at the hanger bracket. At slope 3 it reaches 0.78. Wheel and damper forces keep slope 5, for comparison only: at slope 4, longitudinal and lateral would drop to 0.92 and 0.53.

- **What stays from Ridgeline.** Belgian block as the base, the figure-eight, the surface codes, and repeated blocks with an inspection between. As it stands, the old schedule is short on three KV7 channels.

- **What goes.** The 25 mph chuckholes take the arm past yield (3,054 µε read, 2,718 µε yield), so we use the 15 mph plates. Frame twist moves to the rig. Washboard, patched concrete, undulating road and brake lane do too little damage for their time.

- **Time.** The plan needs 341 of 348 hours, after 9% for weather. A third of the running time is charging. If closures pass 11%, the test ends short, and the hanger bracket is the first to miss.

##### What we need from Worcester

| **What**                                                               | **How long**   | **When**                                            |
|------------------------------------------------------------------------|----------------|-----------------------------------------------------|
| Frame torsion rig, frame KV7-F2 and one rig technician                 | 5 working days | March 16 to 20. Keep March 23 to 27 as a spare week |
| Crack check of KV7-P3 at the four places in section 5, before it ships | Half a day     | By April 1                                          |
| Four rear shocks and two trailing arms, sent with the van              | Eight weeks    | At the track by April 3                             |
| An MPI or dye penetrant inspector at the track                         | 4 hours a week | Fridays, 14:30 to 18:30, eight times                |
| One person who can decide the same day what to do about a crack        | On call        | April 6 to May 29                                   |

#### 1. Before the first loop

| **Item**               | **Set to**                                                                                                                         |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| **Weight**             | 19,480 lb gross and 13,460 lb on the rear axle, as in October. Weigh on arrival. Never above 13,500 lb rear                        |
| **Tires, ride height** | 225/70R19.5 at 95 psi cold. Air springs at ride height                                                                             |
| **Rear shocks**        | Fit a new pair. Both went through the October heat soak and the log shows only the left one changed. Two spares remain             |
| **Damper temperature** | One sensor on each rear shock body, shown in the cab                                                                               |
| **Strain gauges**      | Arm, rail at hanger, crossmember and battery bracket on the October positions. Check zero and shunt. Refit any that are dead       |
| **Chuckhole plates**   | 15 mph set. Ask the track by Thursday, April 2. Check the plates before the first pass                                             |
| **Paperwork**          | Driver list and insurance certificate to the track by March 20                                                                     |
| **Crew**               | Two drivers and one technician on every shift. Two hours at the wheel is the limit. Someone stays with the van whenever it charges |

**Start-up check, Monday, April 6, 07:30 to 10:30.** Record three passes each of BB20, CH15 and F814. Run them through kv7_damage.py and divide the ratio on each channel by the October ratio. Enter these factors in row 15 of the Damage sheet. If a track channel drops below 1.00, the test engineer resets the passes before the next day. If a factor is above 1.25 or below 0.80, find the cause before running: tires, ride height, shocks or gauges.

#### 2. Running order

**One loop is eight passes in this order. One block is 12 loops, run on one battery charge.** A block takes about 3 hours 5 minutes.

(picture)

| **Surface**            | **Speed on surface** | **Return** | **Time, min** | **Passes in a block** | **Passes in the test** | **Notes**                                   |
|------------------------|----------------------|------------|---------------|-----------------------|------------------------|---------------------------------------------|
| **BB20 Belgian block** | 20 mph               | 25 mph     | 2.7           | 48                    | 3,384                  | Two in a row at most. Heats the shocks      |
| **CH15 Chuckholes**    | 15 mph               | 20 mph     | 1.2           | 36                    | 2,538                  | 15 mph plates only. One vehicle on the lane |
| **F814 Figure-eight**  | 14 mph               | None       | 0.9           | 12                    | 846                    | One pass is four full figure-eights         |

- Hold speed within 1 mph. A pass outside that does not count. Write it in the remarks and drive it again.

- Drive lanes in the posted direction. Call the tower before changing lanes.

- Change drivers after loop 6. The next change happens at the charge.

- Battery: each loop uses about 5.5%. From 80%, expect 47% after loop 6 and 14% after loop 12. Do not go below 10%.

##### Damper temperature rule

Read both rear shocks before every BB20 pair. Use the hotter one.

| **Reading**            | **Do this**                                                                            |
|------------------------|----------------------------------------------------------------------------------------|
| **90 °C or less**      | Drive the pair                                                                         |
| **Above 90 °C**        | Drive one F814, read again, and repeat until it is 90 °C or less. Log the extra passes |
| **110 °C at any time** | No more BB20 until it is 90 °C or less. Tell the test engineer                         |
| **115 °C at any time** | Stop. Follow section 6                                                                 |

In October the shock reached 105 °C after six BB20 passes in a row and leaked at 119 °C. In this loop we expect peaks near 104 °C at 12 °C outside. On days above about 18 °C the extra passes will be needed.

#### 3. The day and the week

| **Time**  | **Monday to Thursday: 24 loops**                                        | **Time** | **Friday: 18 loops**                                                    |
|-----------|-------------------------------------------------------------------------|----------|-------------------------------------------------------------------------|
| **07:00** | Track office inspection. Cold tire pressures                            | 07:00    | Track office inspection. Cold tire pressures                            |
| **07:30** | Charge from 50% to 80%                                                  | 07:30    | Charge from 50% to 80%                                                  |
| **08:20** | Block 1, loops 1 to 12                                                  | 08:20    | Block 1, loops 1 to 12                                                  |
| **11:25** | Charge to 80%. Tire and underside check                                 | 11:25    | Charge to 47%. Tire and underside check                                 |
| **13:10** | Block 2, loops 13 to 24                                                 | 12:20    | Half block, loops 13 to 18                                              |
| **16:15** | Charge to 50%, no higher. Underside check                               | 13:55    | Charge to 50% at most, then move to the bay                             |
| **17:15** | Spare: catch-up loops (up to 4)                                         | 14:30    | Four-hour chassis inspection. No charging in the bay                    |
| **18:30** | Walk-round and wheel torque. Log. Park in the fenced bay at 50% or less | 18:30    | Walk-round and wheel torque. Log. Park in the fenced bay at 50% or less |

After a low overnight charge, the morning charge takes up to 50 minutes longer. Take it from the spare time. The charger is on only from the end of the morning inspection until lane close. Charge between 10% and 80%.

| **Week** | **Dates**       | **Days** | **Loops** | **Total loops** | **Hanger damage / target** | **Notes**                                                            |
|----------|-----------------|----------|-----------|-----------------|----------------------------|----------------------------------------------------------------------|
| **1**    | Apr 6 to 10     | 5        | 102       | 102             | 0.12                       | Start-up check Monday, 12 loops that day                             |
| **2**    | Apr 13 to 17    | 5        | 114       | 216             | 0.26                       |                                                                      |
| **3**    | Apr 21 to 24    | 4        | 90        | 306             | 0.36                       | Closed Monday, April 20                                              |
| **4**    | Apr 27 to May 1 | 5        | 114       | 420             | 0.50                       | Halfway review with Quaboag                                          |
| **5**    | May 4 to 8      | 5        | 114       | 534             | 0.64                       |                                                                      |
| **6**    | May 11 to 15    | 5        | 114       | 648             | 0.77                       |                                                                      |
| **7**    | May 18 to 22    | 5        | 114       | 762             | 0.91                       |                                                                      |
| **8**    | May 26 to 29    | 4        | 84        | 846             | 1.01                       | Closed Monday, May 25. Friday is 12 loops, then the final inspection |

##### If the test falls behind

1.  Use closures. Charge during them, except in lightning, and bring the Friday inspection forward.

2.  Run up to four loops in the evening spare time.

3.  At 24 loops behind (one full day), the test engineer tells Quaboag and reworks the passes in the workbook.

4.  Do not raise speeds, fit the 25 mph plates, skip an inspection or relax the damper rule.

5.  If May 29 comes first, report the share of the target reached. Each 10 loops is worth 0.012 on the hanger bracket.

#### 4. Checks while running

| **When**                               | **Check**                                                                                                                                  | **Limit**                                            |
|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| **Every loop**                         | Both damper temperatures, battery charge, new noises, steering and ride                                                                    | Damper rule, 10% charge                              |
| **Every charge (36 chuckhole passes)** | Tires for cuts, bulges and rim damage. Shocks for leaks. Air springs, arms, brackets and battery cradle from below. Loose or missing parts | Track rule: tires at least every 50 chuckhole passes |
| **Every morning**                      | Tire pressure cold. Gauge zeros                                                                                                            | 95 psi. Zero within 50 µε of day 1                   |
| **Every day, loop 1**                  | Record the four strain gauges. Compare the largest range on each surface with day 1                                                        | Within 10%                                           |
| **Every evening**                      | Wheel torque. Loops and extra passes into column F and the remarks of the Weekly plan sheet                                                | Quaboag torque specification                         |

The 1 mph, 10%, 50 µε and 110 °C limits are our judgment. Review them after the first week.

#### 5. Weekly chassis inspection, 4 hours, bay 2

- Clean, then dye penetrant or MPI on both sides at four places: **air spring hanger bracket weld, No. 4 crossmember gussets, battery cradle brackets, trailing arm web.**

- Check torque marks on suspension, shock and bracket bolts. Check bushings, ride height, brake pads and tire tread.

- Shunt check on all gauges. Photograph each place every week from the same spot, with the loop count in the picture.

- The van goes to the certification build next, so note any other wear or damage.

#### 6. What stops the test

| **If you see**                                                          | **Do this**                                                                                                                                                                                           | **Who restarts** |
|-------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| **Smoke, hissing, battery warning or battery heat**                     | Stop in the nearest gravel run-off. Leave the van. Go 100 ft upwind. Call the tower, channel 3                                                                                                        | Quaboag          |
| **A crack of any length in a chassis part**                             | Stop. Mark the ends, measure, photograph, record the loop count. Call the test engineer and Quaboag the same day. No welding until Quaboag decides. That part's result stands at the loops it reached | Quaboag          |
| **A part falls off, a new knock, or a change in handling**              | Stop and call the tower. Inspect in the bay                                                                                                                                                           | Test engineer    |
| **Strain range off by more than 10%, or zero moved by more than 50 µε** | Stop. Inspect that place for cracks first, then check the gauge                                                                                                                                       | Test engineer    |
| **Damper at 115 °C, or a leak**                                         | Stop. Cool down. Change both rear shocks if one leaks. A shock is a wear part and does not fail the chassis test                                                                                      | Test engineer    |
| **Tire damage or a loose wheel nut**                                    | Stop. Replace or re-torque, then check again after one loop                                                                                                                                           | Technician       |
| **Wrong chuckhole plates, or speed above 16 mph there**                 | Stop. Check tires, rims, shocks and arm before running on                                                                                                                                             | Test engineer    |
| **Standing water, ice or lightning**                                    | Leave the lanes when the tower calls. No charging in lightning                                                                                                                                        | Tower            |

#### 7. Crossmember test on the Worcester rig

The track gives the crossmember only 0.42 of its target. The rig gives 1.09 on a spare frame made with production weld settings. Run it in March, so that a weak weld is known before the van goes to the track.

| **Step** | **What to do**                                                                                                                                                                                                             | **Day** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| **1**    | Crack check frame KV7-F2 at all No. 4 crossmember gussets. Mount it as KV7-P3 was mounted in October. Fit a gauge 10 mm from the gusset weld toe, in the XMB_TOR position                                                  | 1       |
| **2**    | Twist to plus and minus 1.0 and 1.5 degrees. Expect 104 µε per degree. Then set the angle to read plus and minus 156 µε, about 1.5 degrees, centered on zero. Stay at 1.6 degrees or less and ask us if that is not enough | 2       |
| **3**    | Run 36,000 cycles at 0.5 Hz, 20 hours in all. Keep the strain within 5%                                                                                                                                                    | 2 to 5  |
| **4**    | Stop every 6,000 cycles for dye penetrant or MPI at all gussets. About one hour each time                                                                                                                                  | 2 to 5  |
| **5**    | Stop at any crack, or if strain changes by more than 5%. Record cycles, length and place, and call us the same day                                                                                                         | Any     |
| **6**    | Final crack check with the frame off load. Keep the frame                                                                                                                                                                  | 5       |

#### 8. What counts as a pass

The track test passes when 846 loops are complete, every track channel in the workbook is at 1.00 or more, and no inspection finds a crack in the chassis. The rig test passes at 36,000 cycles with no crack at a gusset. Both are needed. Shocks, tires and brake pads may be changed on the way.

The result covers fatigue of the rear chassis. It does not cover corrosion, misuse such as a curb strike at speed, or the front of the van. Loads were measured on the left rear, and the right is taken as equal.

#### 9. What a pass means, for the fleet council

We cannot support "90% reliability with 90% confidence". That would take 22 vans, each running the full schedule without a failure. One van that passes shows 90% reliability with only 10% confidence. Please use this instead:

| **A pass will mean that one KV7 van on the track and one spare frame on a test rig have taken the rear chassis fatigue damage calculated for a 95th percentile customer over 8 years or 150,000 miles, whichever comes first, without cracking; with one sample of each, it does not prove a reliability percentage.** |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
