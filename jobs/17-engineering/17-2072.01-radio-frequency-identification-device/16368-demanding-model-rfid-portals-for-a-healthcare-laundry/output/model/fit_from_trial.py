#!/usr/bin/env python3
"""
Where the fitted numbers in RFID_model_inputs.xlsx come from. Not needed to run the model.
    python fit_from_trial.py  Trial_26-0417_records.xlsx  Trial_lane1_reads_2026-05-19_20.csv
Needs numpy, openpyxl, scipy. Prints: bench loss, loss per inch and spread (dry, damp); the read rate measured on
the tables; how the spread divides between tag, side and pass; the loss in an aligned pillowcase bundle; and how long
Session 2 kept tags quiet on pass L2-3.
"""
import csv, sys
from datetime import datetime
import numpy as np
from openpyxl import load_workbook
from scipy.optimize import minimize, brentq
from scipy.stats import norm
import rfid_model as rm

p, ant, modes, _ = rm.read_inputs()
wb = load_workbook(sys.argv[1], data_only=True)

# 1. Bench. Response at y means turn-on between y-0.5 and y; 10.0 means 10.0 or less; NR means above 32.5.
rows = [r for r in wb["Bench turn-on"].iter_rows(min_row=3, values_only=True) if r[0]]
dry = np.array([r[1] == "dry" for r in rows]); d = np.array([float(r[2]) for r in rows])
nr = np.array([str(r[3]) == "NR" for r in rows]); y = np.array([0 if str(r[3]) == "NR" else float(r[3]) for r in rows])
cable = 6 * p["cable_dB_per_100ft"] / 100 + 2 * p["connector_dB"]
base = p["tag_turn_on_dBm"] - ant["AP-912C"]["lin"] + rm.path_loss(78 + d, p["frequency_MHz"]) + cable
hi = np.where(nr, np.inf, y); lo = np.where(nr, 32.5, np.where(y == 10, -np.inf, y - 0.5))

def bench(sel):
    def nll(t):
        mu = base[sel] + t[0] + t[1] * d[sel]
        return -np.log(np.maximum(norm.cdf((hi[sel] - mu) / t[2]) - norm.cdf((lo[sel] - mu) / t[2]), 1e-300)).sum()
    return minimize(nll, [5, 1, 5], method="Nelder-Mead", options=dict(maxiter=5000, xatol=1e-5, fatol=1e-7)).x

rng = np.random.default_rng(1)
if __name__ == "__main__":
    for name, sel in (("dry", np.flatnonzero(dry)), ("damp", np.flatnonzero(~dry))):
        b = bench(sel); se = np.array([bench(rng.choice(sel, len(sel))) for _ in range(100)]).std(0)
        print("%-5s loss at the surface %.2f dB (+/- %.2f)  per inch %.3f dB (+/- %.3f)  spread %.2f dB (+/- %.2f)"
              % (name, b[0], se[0], b[1], se[1], b[2], se[2]))
        if name == "dry": off, att, sig = b

    # 2. Table read rate, straight line through zero up to the last count below 318.
    t = [r for r in wb["Table read speed"].iter_rows(min_row=3, values_only=True) if r[0] is not None]
    num = sum(r[0] * r[k] for r in t for k in (1, 2, 3) if r[k] < 318)
    den = sum(r[0] ** 2 for r in t for k in (1, 2, 3) if r[k] < 318)
    ideal = rm.tags_per_second(modes[2])
    print("read rate Mode 2: %.0f tags/s measured, %.0f by the timing sum, efficiency %.3f" % (num / den, ideal, num / den / ideal))

    # 3. Trial passes: how often each piece was read over the repeat passes.
    item = {}; load = {}
    for r in wb["Load list"].iter_rows(min_row=2, values_only=True):
        if r[0]: item[r[1]] = r[2]; load.setdefault(r[0], []).append(r[1])
    reads, when = {}, {}
    for r in csv.DictReader(open(sys.argv[2], newline="")):
        reads.setdefault(r["pass"], set()).add(r["epc"])
        when.setdefault(r["pass"], {})[r["epc"]] = datetime.fromisoformat(r["time"])
    cnt4, cnt3, pil = np.zeros(5), np.zeros(4), []
    for ld, tags in load.items():
        ps = [q for q in reads if q.startswith(ld) and q != "L2-3"]
        for e in tags:
            k = sum(e in reads[q] for q in ps)
            if item[e] != "pillowcase": (cnt4 if len(ps) == 4 else cnt3)[k] += 1
            elif ld in ("L1", "L2", "L3"): pil.append(k / len(ps))
    # best margin on each side of the cart, before tag spread, for 40,000 places in the load
    N, dice = 40000, rm.Dice(11)
    L, W, H, Z0 = (p[k] for k in ("load_length_in", "load_width_in", "load_height_in", "load_floor_in"))
    ux, uy, uz = dice.u(N) * L, (dice.u(N) - .5) * W, Z0 + dice.u(N) * H
    pa = 31.5 - cable; th = rm.tag_threshold(pa, modes[2], p); M = []
    for side in (-1, 1):
        best, ay = np.full(N, -99.0), side * 67 / 2
        for nose in np.arange(-24, 110, 3.0):
            tx = nose - ux; r = np.sqrt(tx ** 2 + (uy - ay) ** 2 + (uz - 36) ** 2)
            g = np.interp(np.degrees(np.arccos((uy - ay) * -side / r)), rm.ANGLES, ant["AP-912C"]["pat"])
            inch = rm.linen_on_path((0.0, ay, 36.0), (tx, uy, uz), ((nose - L, nose), (-W / 2, W / 2), (Z0, Z0 + H)))
            best = np.maximum(best, pa + g - rm.path_loss(r, p["frequency_MHz"]) - off - att * inch - th)
        M.append(best)
    zt, z1, z2 = (dice.normal(N) for _ in range(3)); zp = [dice.normal(N) for _ in range(4)]
    def times(side, pas, extra=0.0):
        a, b, c = np.sqrt(max(1 - side - pas, 0)) * zt, np.sqrt(side), np.sqrt(pas)
        return sum(((M[0] - extra > sig * (a + b * z1 + c * q)) | (M[1] - extra > sig * (a + b * z2 + c * q))).astype(int) for q in zp)
    best = None
    for pas in np.arange(0.05, 0.5, 0.05):
        for side in np.arange(0.0, 1.0 - pas + 1e-9, 0.05):
            h = np.bincount(times(side, pas), minlength=5) / N + 1e-5
            h3 = np.array([h[k] * (4 - k) / 4 + h[k + 1] * (k + 1) / 4 for k in range(4)])
            s = (cnt4 * np.log(h)).sum() + (cnt3 * np.log(h3)).sum()
            if best is None or s > best[0]: best = (s, side, pas, h)
    _, side, pas, h = best
    print("spread shared out: tag %.2f, side %.2f, pass %.2f" % (1 - side - pas, side, pas))
    print("   pieces (not pillowcases) read 0,1,2,3,4 times of 4:  trial", np.round(cnt4 / cnt4.sum() * 100, 1), " model", np.round(h * 100, 1))
    print("   bench spread and distances only, no trial data: %.1f%% read if both sides see a tag alike, %.1f%% if they do not; trial %.1f%%"
          % (times(0, 0).mean() * 25, times(1, 0).mean() * 25, ((cnt4 * np.arange(5)).sum() + (cnt3 * np.arange(4)).sum()) / (4 * cnt4.sum() + 3 * cnt3.sum()) * 100))
    target = np.mean(pil)
    x = brentq(lambda q: times(side, pas, q).mean() / 4 - target, 0, 20, xtol=0.02)
    print("aligned pillowcases: %.1f%% read in L1 to L3, so %.1f dB extra loss" % (target * 100, x))

    # 4. Session 2 memory, passes L2-2 and L2-3
    a, b = reads["L2-2"], reads["L2-3"]
    gaps = [(when["L2-3"][e] - when["L2-2"][e]).total_seconds() for e in a & b]
    first, last = min(when["L2-3"].values()), max(when["L2-2"].values())
    print("L2-3: of %d pieces read on L2-2, %d answered again; %d of the %d missed on L2-2 were read. Last read of L2-2 to first of L2-3: %.0f s"
          % (len(a), len(a & b), len(b - a), 318 - len(a), (first - last).total_seconds()))
