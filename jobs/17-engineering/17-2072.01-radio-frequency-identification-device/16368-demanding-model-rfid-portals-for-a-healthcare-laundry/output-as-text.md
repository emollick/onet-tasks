# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## model/fit\_from\_trial.py

[Open the file](output/model/fit_from_trial.py) · Python code, 6 KB

```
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
```

## model/HOW\_TO\_RUN.txt

[Open the file](output/model/HOW_TO_RUN.txt) · text, 2 KB

```
RFID READING MODEL - HOW TO RUN IT

Once only
  1. Install Python 3 from python.org (tick "Add Python to PATH").
  2. Keep all the files in this folder together.

Each time
  1. Open RFID_model_inputs.xlsx. Change the cream cells. Save and close.
       Inputs sheet    the building, the linen, the radio. One value per line, with unit and source.
       Cases sheet     one row per run: pieces, speed, antennas, reader setting, RF Mode, session and so on.
     To try something new, copy a case row to the bottom and give it a new name in column A.
  2. Double-click Run_model.bat. The full list takes about 7 minutes.
     For one case only, open a command window in this folder and type:   python rfid_model.py D2
  3. Open RFID_model_results.xlsx. It is written over at every run, so save a copy under another name to keep it.

Other things it does
  python rfid_model.py --log  Shipping_lane_log.csv      works out the design cart and normal cart from a lane log
  python fit_from_trial.py  records.xlsx  reads.csv      shows where the fitted values came from (needs scipy as well)

Reading the results
  Mean pieces read         average over the carts simulated
  5th percentile cart      1 cart in 20 does this badly or worse
  Carts at or above target share of carts that reach the target on the Inputs sheet (99.5%)
  Wrong lane               pieces recorded at a lane the cart did not go through
  Warnings                 power over the US limit, or a setting the network port cannot supply

The same inputs always give the same answers. Change the seed on the Inputs sheet to see how much is chance.
Fewer carts per case runs faster; 200 is enough to compare two settings.
```

## model/rfid\_model.py

[Open the file](output/model/rfid_model.py) · Python code, 22 KB

```
#!/usr/bin/env python3
"""
RFID reading model for the shipping lanes, the soiled cart scale and the sort belt.
Wildcat Hills Healthcare Linen Cooperative, conditions CR-2026-11, quotation 26-0417.

Run it          python rfid_model.py                all cases in the input workbook
                python rfid_model.py D2 B2          only the cases named
                python rfid_model.py --log FILE     design cart and normal cart from a lane log (.csv)
Needs           Python 3.9 or later, numpy, openpyxl
Reads           RFID_model_inputs.xlsx   (same folder; every input, with unit and source)
Writes          RFID_model_results.xlsx  (same folder)

How it works, in one paragraph. Every tagged piece is given a place in the load and a tag quality drawn from
the spread measured on the bench. The cart is moved past the antennas an inch or two at a time. At each place the
power reaching the tag and the signal coming back are worked out from distance, antenna angle and the inches of
linen in the way. The reader is then stepped through time in 5 ms steps: one port at a time, so many tags per
second for the RF Mode, and a tag already read stays quiet as its session says. What is read is counted cart by
cart. The random numbers start from the seed in the input workbook, so the same inputs give the same answers.
"""
import csv, math, os, sys, time
import numpy as np
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = os.path.join(HERE, "RFID_model_inputs.xlsx")
RESULTS = os.path.join(HERE, "RFID_model_results.xlsx")
C_LIGHT = 299_792_458.0
INCH = 0.0254


# ------------------------------------------------------------------------------------------------ inputs
def read_inputs(path=INPUTS):
    wb = load_workbook(path, data_only=True)
    p = {}
    for row in wb["Inputs"].iter_rows(min_row=4, values_only=True):
        if row[0] and row[2] is not None:
            p[str(row[0]).strip()] = row[2]
    ant = {}
    for row in wb["Antennas"].iter_rows(min_row=4, values_only=True):
        if row[0]:
            ant[str(row[0]).strip()] = dict(circ=float(row[1]), lin=float(row[2]),
                                            pat=np.array([float(x) for x in row[3:12]] +
                                                         [max(float(row[2]) - 20.0, -60.0)] * 2))
    for a in ant.values():                                  # 90 deg and behind: not above the 80 deg figure
        a["pat"][9:] = np.minimum(a["pat"][9:], a["pat"][8])
    modes = {}
    for row in wb["RF modes"].iter_rows(min_row=4, values_only=True):
        if row[0] is not None:
            modes[int(row[0])] = dict(m=int(row[2]), blf=float(row[3]), tari=float(row[4]), sens=float(row[5]))
    for m in modes.values():
        m["rate"] = min(tags_per_second(m) * p["rate_efficiency"], p["rate_cap"])
    ws = wb["Cases"]
    head = [c.value for c in ws[3]]
    cases = []
    for row in ws.iter_rows(min_row=5, values_only=True):
        if row[0]:
            cases.append(dict(zip(head, row)))
    return p, ant, modes, cases


def tags_per_second(m):
    """Gen2 air-protocol time for one tag, best possible slot use (one tag per 2.72 slots). Times in us."""
    sym = m["m"] / m["blf"] * 1000.0
    tari = m["tari"]
    rtcal = 2.75 * tari
    bit = (1 + 1.75) / 2 * tari
    sync = 12.5 + tari + rtcal
    pre = 6 if m["m"] == 1 else 10                          # reply preamble, pilot tone off
    t1 = max(rtcal, 10_000.0 / m["blf"])
    t2 = 10_000.0 / m["blf"]
    rn16 = (pre + 16 + 1) * sym
    epc = (pre + 128 + 1) * sym                             # PC 16 + EPC 96 + CRC 16
    query_rep = sync + 4 * bit
    ack = sync + 18 * bit
    good = query_rep + t1 + rn16 + t2 + ack + t1 + epc + t2
    empty = query_rep + t1 + t2
    clash = query_rep + t1 + rn16 + t2
    return 1e6 / (good + empty + (math.e - 2) * clash)


# ------------------------------------------------------------------------------------------------ helpers
class Dice:
    """Only plain uniform numbers are drawn, so results do not depend on the numpy release."""
    def __init__(self, seed):
        self.g = np.random.Generator(np.random.PCG64(int(seed)))

    def u(self, n):
        return self.g.random(n)

    def normal(self, n):
        return np.sqrt(-2 * np.log(1 - self.g.random(n))) * np.cos(2 * np.pi * self.g.random(n))


def path_loss(r_in, mhz):
    return 20 * np.log10(4 * np.pi * r_in * INCH * mhz * 1e6 / C_LIGHT)


def linen_on_path(a, t, box):
    """Inches of the straight line antenna a -> tags t that lie inside a load box (lo, hi per axis)."""
    d = [t[i] - a[i] for i in range(3)]
    lo, hi = 0.0, 1.0
    for i in range(3):
        di = np.where(np.abs(d[i]) < 1e-9, 1e-9, d[i])
        t1, t2 = (box[i][0] - a[i]) / di, (box[i][1] - a[i]) / di
        lo, hi = np.maximum(lo, np.minimum(t1, t2)), np.minimum(hi, np.maximum(t1, t2))
    return np.maximum(hi - lo, 0) * np.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2)


def yes(v):
    return str(v or "").strip().upper().startswith("Y")


def power(case, p, ant):
    """Reader setting -> power at the antenna -> EIRP."""
    port = min(float(case["setting_dBm"]), 32.5 if yes(case["ps24"]) else p["poe_max_dBm"])
    loss = case["cable_ft"] * p["cable_dB_per_100ft"] / 100 + 2 * p["connector_dB"]
    a = ant[case["antenna"]]
    pa = port - loss
    return dict(port=port, loss=loss, ant=pa, eirp=pa + a["lin"], eirp_circ=pa + a["circ"])


def tag_threshold(pa, mode, p):
    """Power needed at the tag so that it both wakes and is heard (return = 2 x tag power - P - 8 dB)."""
    return max(p["tag_turn_on_dBm"], (mode["sens"] + p["return_loss_dB"] + pa) / 2)


# ------------------------------------------------------------------------------------------------ lanes, scale
def run_portal(case, p, ant, modes, carts_wanted, seed):
    """Moving carts in a lane, or one standing cart at a lane or at the scale."""
    mode, pw, a = modes[int(case["rf_mode"])], power(case, p, ant), ant[case["antenna"]]
    th = tag_threshold(pw["ant"], mode, p)
    damp = str(case["linen"]).lower() == "damp"
    off, att, sig = (p["damp_offset_dB"], p["damp_dB_per_in"], p["damp_sd_dB"]) if damp else \
                    (p["dry_offset_dB"], p["dry_dB_per_in"], p["dry_sd_dB"])
    L, W, H, Z0 = p["load_length_in"], p["load_width_in"], p["load_height_in"], p["load_floor_in"]
    run_in = float(case["beamA_to_antenna_in"])             # beam A to the antenna line
    half, lane2 = float(case["portal_width_in"]) / 2, p["lane_centres_in"]
    n, train = int(case["pieces"]), int(case["carts_in_train"] or 1)
    where = str(case["movement"]).upper()                   # PASS, STAND (own lane or scale), PARKED (other lane)
    both = yes(case["other_lane_busy"])
    v = float(case["speed_ft_s"] or 0) * 12                 # in/s
    slots = [float(s) for s in str(case["antenna_heights_in"]).replace("+", ",").split(",")]

    # ports: (reader number, lane of the port, y, z, faces +y or -y). Order: opposite sides in turn.
    def lane_ports(rdr, lane):
        y0, out = lane * lane2, []
        for i, z in enumerate(slots):
            for s in ((-1, 1) if i % 2 == 0 else (1, -1)):
                out.append((rdr, lane, y0 + s * half, z, -s))
        return out
    shared = yes(case["one_reader_both_lanes"])
    ports = lane_ports(0, 0)
    if shared:
        ports += lane_ports(0, 1)
    elif both:
        ports += lane_ports(1, 1)
    readers = [[k for k, q in enumerate(ports) if q[0] == r] for r in range(1 + max(q[0] for q in ports))]

    # carts: (lane, distance of nose behind the lead nose)
    if where == "PARKED":
        carts = [(1, 0.0)]
    else:
        carts = [(0, i * p["nose_to_nose_in"]) for i in range(train)]
        if both:
            carts += [(1, i * p["nose_to_nose_in"]) for i in range(train)]
    nc, N = len(carts), len(carts) * n
    cart = np.repeat(np.arange(nc), n)
    cy = np.array([c[0] * lane2 for c in carts])[cart]
    cx = np.array([c[1] for c in carts])[cart]
    home = np.array([c[0] for c in carts])[cart]

    grid = p["grid_in"]
    if where == "PASS":
        if str(case["trigger"]).lower().startswith("beam"):
            x0 = -run_in + v * p["trigger_delay_s"]
            x1 = p["beam_A_to_B_in"] - run_in + L + (train - 1) * p["nose_to_nose_in"]
        else:
            x0, x1 = -96.0, 96.0 + L + (train - 1) * p["nose_to_nose_in"]
        nose, seconds = np.arange(x0, x1 + grid, grid), (x1 - x0) / v
    else:
        nose, seconds = np.array([L / 2]), float(case["seconds"])

    staged = where == "PASS" and float(case["staged_s"] or 0) > 0 and not str(case["trigger"]).lower().startswith("beam")
    session, dual = str(case["session"]).upper().strip(), "B" in str(case["target"]).upper()
    dt, sw = p["time_step_s"], p["port_switch_s"]
    dwell = float(case["dwell_ms"]) / 1000
    pil = int(round(n * float(case["pillowcase_share"])))
    gang = p["bundle_loss_dB"] if yes(case["pillowcases_aligned"]) else 0.0
    wt = [math.sqrt(p[k]) for k in ("share_tag", "share_side", "share_pass")]

    read, own, wrong, early = [], [], [], []
    for rep in range(int(math.ceil(carts_wanted / (train if where == "PASS" else 1)))):
        d = Dice(seed * 100_003 + rep)
        ux, uy, uz = d.u(N) * L, (d.u(N) - 0.5) * W, Z0 + d.u(N) * H
        for c in range(nc):                                 # pillowcases travel in flat bundles of ten
            s = c * n
            for b in range(0, pil, 10):
                e = min(b + 10, pil)
                ux[s + b:s + e] = ux[s + b]; uy[s + b:s + e] = uy[s + b]
                uz[s + b:s + e] = np.minimum(uz[s + b] + 0.4 * np.arange(e - b), Z0 + H)
        is_pil = (np.arange(N) % n) < pil
        z_tag, z_pass = d.normal(N), d.normal(N)
        z_side = {-1: d.normal(N), 1: d.normal(N)}
        ok = np.zeros((len(ports), len(nose), N), bool)
        tx, ty, tz = nose[:, None] - cx - ux, cy + uy, uz
        for k, (_, pl, ay, az, face) in enumerate(ports):
            r = np.sqrt(tx ** 2 + (ty - ay) ** 2 + (tz - az) ** 2)
            ang = np.degrees(np.arccos(np.clip((ty - ay) * face / r, -1, 1)))
            z = wt[0] * z_tag + wt[1] * z_side[face] + wt[2] * z_pass
            at_tag = (pw["ant"] + np.interp(ang, ANGLES, a["pat"]) - path_loss(r, p["frequency_MHz"])
                      - off - sig * z - gang * is_pil)
            if yes(case["screen"]):
                at_tag = at_tag - p["screen_dB"] * ((ay < lane2 / 2) != (ty < lane2 / 2))
            i, j = np.nonzero(at_tag >= th)                 # linen only matters where there is power to lose
            nx, inch = nose[i], 0.0
            for lane, back in carts:
                yb = lane * lane2
                inch = inch + linen_on_path((0.0, ay, az), (tx[i, j], ty[j], tz[j]),
                                            ((nx - back - L, nx - back), (yb - W / 2, yb + W / 2), (Z0, Z0 + H)))
            live = at_tag[i, j] - att * inch >= th
            ok[k, i[live], j[live]] = True

        # the reader in time
        quiet_until = np.zeros(N)                           # time at which the tag will answer "A" again
        got = np.zeros(N, np.int8)                          # 1 = own lane, 2 = other lane
        before = np.zeros(N, bool)
        s1_hold = p["s1_min_s"] + d.u(N) * (p["s1_max_s"] - p["s1_min_s"])
        if staged:                                          # waits at the line with the reader running
            i0 = int(np.argmin(np.abs(nose + run_in + p["staging_to_beamA_in"])))
            before = ok[:, i0, :].any(axis=0)
            if session in ("S2", "S3"):
                quiet_until[before] = 1e9
            elif session == "S1":
                quiet_until[before] = (s1_hold * d.u(N))[before]
        state = [dict(i=0, left=dwell, wait=0.0, carry=0.0, tgt_b=False) for _ in readers]
        t = 0.0
        while t < seconds:
            xi = min(int(t * v / grid), len(nose) - 1) if where == "PASS" else 0
            for r, st in enumerate(state):
                if st["wait"] > 1e-9:
                    st["wait"] -= dt
                    continue
                k = readers[r][st["i"]]
                a_side = quiet_until <= t
                live = np.flatnonzero(ok[k, xi] & (~a_side if st["tgt_b"] else a_side))
                if len(live):
                    st["carry"] += mode["rate"] * dt
                    m = int(st["carry"]); st["carry"] -= m
                    if len(live) > m:
                        live = live[np.argsort(d.u(len(live)), kind="stable")[:m]]
                    new = live[got[live] == 0]
                    got[new] = np.where(home[new] == ports[k][1], 1, 2)
                    if st["tgt_b"]:
                        quiet_until[live] = 0
                    elif session == "S1":
                        quiet_until[live] = t + s1_hold[live]
                    elif session == "S0":
                        quiet_until[live] = t + st["left"]  # forgotten when the port, and the power, changes
                    else:
                        quiet_until[live] = 1e9             # S2, S3: quiet for the whole pass
                    st["left"] -= dt
                    if st["left"] > 1e-9:
                        continue
                elif dual and not st["tgt_b"]:
                    st["tgt_b"] = True
                    continue
                st.update(i=(st["i"] + 1) % len(readers[r]), left=dwell, wait=sw, tgt_b=False)
            t += dt
            # nothing left to find on a standing cart
            if where != "PASS" and session in ("S2", "S3") and not dual and not (ok[:, 0].any(0) & (quiet_until <= t)).any():
                break
        g2, b2 = got.reshape(nc, n), before.reshape(nc, n)
        for c, (lane, _) in enumerate(carts):
            if lane == 0 or where == "PARKED":
                read.append((g2[c] > 0).mean() * 100)
                own.append((g2[c] == 1).mean() * 100)
                wrong.append((g2[c] == 2).sum())
                early.append(((g2[c] > 0) | b2[c]).mean() * 100)
    return dict(read=np.array(read), own=np.array(own), wrong=np.array(wrong), early=np.array(early) if staged else None, pw=pw,
                rate=mode["rate"], seconds=seconds)


# ------------------------------------------------------------------------------------------------ sort belt
def run_belt(case, p, ant, modes, carts_wanted, seed):
    """Pieces pass one by one under the antennas. Every tag is taken under the full depth of linen."""
    mode, pw, a = modes[int(case["rf_mode"])], power(case, p, ant), ant[case["antenna"]]
    th = tag_threshold(pw["ant"], mode, p)
    off, att, sig = p["damp_offset_dB"], p["damp_dB_per_in"], p["damp_sd_dB"]
    n, v = int(case["pieces"]), float(case["speed_ft_s"]) * 12
    h = float(str(case["antenna_heights_in"]))              # above the belt
    ys = [-p["belt_antenna_offset_in"], p["belt_antenna_offset_in"]]
    cycle = len(ys) * (float(case["dwell_ms"]) / 1000 + p["port_switch_s"])
    need = max(int(math.ceil(v * cycle / 1.0)), 1)          # must be powered for a full turn of the ports
    xs = np.arange(-60, 61, 1.0)[:, None]
    wt = [math.sqrt(p[k]) for k in ("share_tag", "share_side", "share_pass")]
    own, stray = [], []
    for rep in range(carts_wanted):
        d = Dice(seed * 100_003 + rep)
        y, z = (d.u(n) - 0.5) * p["belt_width_in"], wt[0] * d.normal(n) + wt[1] * d.normal(n) + wt[2] * d.normal(n)
        hit = np.zeros(n, bool)
        for ya in ys:
            r = np.sqrt(xs ** 2 + (y - ya) ** 2 + h ** 2)
            g = np.interp(np.degrees(np.arccos(h / r)), ANGLES, a["pat"])
            lev = pw["ant"] + g - path_loss(r, p["frequency_MHz"]) - off - att * p["belt_linen_in"] * r / h - sig * z
            hit |= (lev >= th).sum(axis=0) >= need
        own.append(hit.mean() * 100)
        # a full soiled truck waiting beside the belt, no help taken from the wall
        dist = p["belt_wait_distance_in"] + d.u(n) * p["load_width_in"]
        g = np.interp(90.0, ANGLES, a["pat"])
        lev = pw["ant"] + g - path_loss(dist, p["frequency_MHz"]) - off - att * (dist - p["belt_wait_distance_in"]) - sig * z
        stray.append((lev >= th).sum())
    return dict(read=np.array(own), own=np.array(own), wrong=np.array(stray), early=None, pw=pw, rate=mode["rate"], seconds=n / p["belt_pieces_per_min"] * 60)


ANGLES = np.array([0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 180.0])


# ------------------------------------------------------------------------------------------------ reporting
def low5(x):
    """5th percentile cart: the cart that 5% of carts are worse than or equal to. An actual cart, not interpolated."""
    s = np.sort(x)
    return s[max(int(math.ceil(0.05 * len(s))) - 1, 0)]


def run_case(case, p, ant, modes):
    f = run_belt if str(case["movement"]).upper() == "BELT" else run_portal
    r = f(case, p, ant, modes, int(p["carts_per_case"]), int(p["seed"]))
    parked = str(case["movement"]).upper() == "PARKED"
    out = dict(case=case["case"], note=case["what"], port=r["pw"]["port"], ant=r["pw"]["ant"], eirp=r["pw"]["eirp"],
               circ=r["pw"]["eirp_circ"], rate=r["rate"], sec=r["seconds"], pieces=int(case["pieces"]), carts=len(r["own"]),
               mean=None, p5=None, share=None, own=None, early=None)
    # parked: pieces of the cart in lane 2 picked up by lane 1
    w = r["wrong"]
    out.update(stray=float(w.mean()), stray95=float(np.sort(w)[int(math.ceil(0.95 * len(w))) - 1]))
    if not parked:
        x = r["read"]
        out.update(own=float(r["own"].mean()), mean=float(x.mean()), p5=float(low5(x)), share=float((x >= p["target_pct"] - 1e-9).mean() * 100))
        if r["early"] is not None:
            out["early"] = float(r["early"].mean())
    warn = []
    if float(case["setting_dBm"]) > r["pw"]["port"] + 1e-9:
        warn.append("setting held to %.1f dBm by network power" % r["pw"]["port"])
    if r["pw"]["eirp"] > p["eirp_limit_dBm"] + 0.005:
        warn.append("EIRP over the %.0f dBm limit" % p["eirp_limit_dBm"])
    if r["pw"]["ant"] > p["conducted_limit_dBm"] + 0.005:
        warn.append("over %.0f dBm at the antenna" % p["conducted_limit_dBm"])
    out["warn"] = "; ".join(warn)
    return out


COLS = [("Case", "case", None), ("What was run", "note", None), ("Reader port, dBm", "port", "0.00"),
        ("Power at antenna, dBm", "ant", "0.0"), ("EIRP, dBm (linear gain)", "eirp", "0.0"),
        ("EIRP, dBm (circular gain)", "circ", "0.0"), ("Read rate, tags/s", "rate", "0"),
        ("Reading time, s", "sec", "0.00"), ("Pieces per cart", "pieces", "0"), ("Carts simulated", "carts", "0"),
        ("Mean pieces read, %", "mean", "0.00"), ("5th percentile cart, %", "p5", "0.00"),
        ("Carts at or above target, %", "share", "0.0"), ("Read and credited to its own lane, mean %", "own", "0.00"), ("Pieces credited to wrong lane, mean", "stray", "0.0"),
        ("Pieces credited to wrong lane, 95th percentile", "stray95", "0"),
        ("Read at the line or in the pass, mean %", "early", "0.00"), ("Warnings", "warn", None)]


def write_results(rows, path=RESULTS):
    wb = Workbook(); ws = wb.active; ws.title = "Results"
    ws["A1"] = "Results of rfid_model.py. Written over at every run."; ws["A1"].font = Font(bold=True, size=12)
    for j, (h, k, f) in enumerate(COLS, 1):
        c = ws.cell(3, j, h); c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3864")
        c.alignment = Alignment(wrap_text=True, vertical="center")
        for i, r in enumerate(rows, 4):
            x = ws.cell(i, j, r[k])
            x.alignment = Alignment(wrap_text=True, vertical="top")
            if f: x.number_format = f
        ws.column_dimensions[c.column_letter].width = {"note": 52, "warn": 40, "case": 8}.get(k, 13)
    ws.row_dimensions[3].height = 62; ws.freeze_panes = "C4"

… (the rest is in the original file)
```

## model/RFID\_model\_inputs.xlsx

[Open the file](output/model/RFID_model_inputs.xlsx) · Excel workbook, 16 KB

**Sheet: Inputs**

| RFID reading model: inputs |   |   |   |   |
|---|---|---|---|---|
| Change the cream cells only. Do not change column A, the script looks names up there. Settings for each case are on the Cases sheet. |   |   |   |   |
| Name in the script | What it is | Value | Unit | Source |
|   | Run control |   |   |   |
| seed | Starting number for the random draw. Same seed and inputs, same answer. | 417 | - | Chosen; any whole number will do |
| carts\_per\_case | Carts simulated per case. Fewer runs faster but the 5th percentile is rougher. | 1000 | carts | Chosen. Mean repeats to about 0.01 to 0.1 points |
| target\_pct | Read share each cart must reach | 99.5 | % | CR-2026-11, 2.1 |
| grid\_in | Step of cart position | 2 | in | Chosen. 1 in gives the same D2 mean to within 0.03 points |
| time\_step\_s | Step of reader time; also the time an empty inventory round takes | 0.005 | s | Chosen |
|   | Building and cart |   |   |   |
| lane\_centres\_in | Lane 1 centre to lane 2 centre | 120 | in | M-214 rev C, 10 ft 0 in |
| load\_width\_in | Linen load, width | 28 | in | M-214 rev C, 2 ft 4 in |
| load\_height\_in | Linen load, height | 51 | in | M-214 rev C, 4 ft 3 in |
| load\_length\_in | Linen load, length | 55 | in | M-214 rev C, 4 ft 7 in |
| load\_floor\_in | Floor to bottom of load | 10 | in | M-214 rev C, 0 ft 10 in |
| nose\_to\_nose\_in | First cart nose to second cart nose | 77 | in | M-214 rev C, 6 ft 5 in. Lane log trains agree: 6.43 ft average |
| beam\_A\_to\_B\_in | Beam A to beam B | 72 | in | M-214 rev C, 6 ft 0 in |
| staging\_to\_beamA\_in | Staging line (cart nose) to beam A | 12 | in | M-214 rev C, 3 ft 0 in less 2 ft 0 in |
| trigger\_delay\_s | Beam A broken to reader transmitting | 0.1 | s | Assumed, not on the data sheet. Set up and checked at installation |
|   | Radio |   |   |   |
| frequency\_MHz | Frequency used for distance loss | 915 | MHz | Equipment data 1, band centre |
| poe\_max\_dBm | Highest port power on an 802.3af network port | 30 | dBm | Equipment data 1 |
| eirp\_limit\_dBm | Highest EIRP allowed, US 902 to 928 MHz | 36 | dBm | FCC rules, 47 CFR 15.247(b): 1 W into an antenna of up to 6 dBi. Worked with the gain to a linear tag; see section 7 of the report |
| conducted\_limit\_dBm | Highest power at the antenna, US 902 to 928 MHz | 30 | dBm | FCC rules, 47 CFR 15.247(b)(2), 50 or more hopping channels |
| cable\_dB\_per\_100ft | CX-240 cable loss | 7.6 | dB/100 ft | Equipment data 4 |
| connector\_dB | Loss per connector, two to a run | 0.1 | dB | Equipment data 4 |
| tag\_turn\_on\_dBm | Power that wakes the tag | -19 | dBm | Equipment data 3 |
| return\_loss\_dB | Fixed loss in the return signal | 8 | dB | Equipment data 3. Trial export agrees: weakest read expected -76.8 dBm, found -77.0 |
| port\_switch\_s | Change from one port to the next | 0.005 | s | Equipment data 1 |
| rate\_efficiency | Share of the calculated read rate reached in practice, all modes | 0.791 | - | Table read speed sheet: 241 tags/s measured in Mode 2, 305 calculated. Assumed the same in Modes 0, 1 and 3 |
| rate\_cap | Highest read rate of the reader | 1300 | tags/s | Equipment data 1 |
| s1\_min\_s | Session 1: shortest time a read tag stays quiet | 0.5 | s | EPC Gen2 standard |
| s1\_max\_s | Session 1: longest time a read tag stays quiet | 5 | s | EPC Gen2 standard |
| screen\_dB | Loss through and round the RS-88 screen, one way | 20 | dB | Equipment data 4. Trial: 0 pieces read through it |
|   | Linen and tags, fitted to our own measurements |   |   |   |
| dry\_offset\_dB | Average tag against a perfect one, no linen in front, dry | 4.48 | dB | Bench turn-on, 240 dry samples, +/- 0.5 |
| dry\_dB\_per\_in | Loss per inch of dry linen | 0.618 | dB/in | Bench turn-on, dry, +/- 0.07. Distance taken out |
| dry\_sd\_dB | Tag to tag spread, dry (standard deviation) | 4.83 | dB | Bench turn-on, dry, +/- 0.2 |
| damp\_offset\_dB | As above, damp at about 55% water | 7.09 | dB | Bench turn-on, 240 damp samples, +/- 0.7 |
| damp\_dB\_per\_in | Loss per inch of damp linen | 1.307 | dB/in | Bench turn-on, damp, +/- 0.10 |
| damp\_sd\_dB | Tag to tag spread, damp | 5.19 | dB | Bench turn-on, damp, +/- 0.3 |
| share\_tag | Part of the spread that stays with the tag, whichever antenna sees it | 0.25 | - | Fitted to repeat passes, L1 to L5, pillowcases left out. The three shares add to 1 |
| share\_side | Part that differs between left and right antennas | 0.5 | - | As above. Upper and lower antennas on one side are given no credit for this |
| share\_pass | Part that changes from pass to pass | 0.25 | - | As above |
| bundle\_loss\_dB | Extra loss for pillowcases stacked with all hems the same way | 8.3 | dB | Fitted to the 48 pillowcases in L1, L2 and L3 |
|   | Sort belt |   |   |   |
| belt\_width\_in | Belt width | 24 | in | Floor notes, soiled side |
| belt\_linen\_in | Linen in front of every tag. The worst case, three deep, is used for all. | 3 | in | Floor notes, soiled side |
| belt\_pieces\_per\_min | Feed rate | 40 | pieces/min | Floor notes, soiled side |
| belt\_antenna\_offset\_in | Each antenna, distance off the belt centre line | 6 | in | Our layout |
| belt\_wait\_distance\_in | Nearest side of a full waiting truck to the belt antennas | 120 | in | Assumed 10 ft. To be measured on site |

**Sheet: Antennas**

| Antenna gain to a linear tag by angle off axis, dBi |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Equipment data 26-0417, section 2. Behind the panel the model uses 20 dB below the on-axis figure, or the 80 degree figure if lower. |   |   |   |   |   |   |   |   |   |   |   |
| Antenna | Circular gain, dBic | Gain to a linear tag, dBi | 0 deg | 10 deg | 20 deg | 30 deg | 40 deg | 50 deg | 60 deg | 70 deg | 80 deg |
| AP-912C | 12 | 9 | 9 | 8.3 | 6 | 2 | -3.9 | -11 | -11 | -11 | -11 |
| AP-909C | 9 | 6 | 6 | 5.7 | 4.9 | 3.5 | 1.3 | -1.8 | -6.3 | -13 | -14 |
| AP-905C | 5.5 | 2.5 | 2.5 | 2.4 | 2.1 | 1.5 | 0.7 | -0.5 | -2.2 | -4.8 | -9.4 |

**Sheet: RF modes**

| RF Modes of the TR-440 and TR-880 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Equipment data 26-0417, section 1. The read rate is worked out by the script from columns C to E and the efficiency on the Inputs sheet. |   |   |   |   |   |
| RF Mode | Coding | Miller number (1 = FM0) | Link frequency, kHz | Tari, us | Receive sensitivity, dBm |
| 0 | FM0 | 1 | 640 | 6.25 | -70 |
| 1 | Miller 2 | 2 | 640 | 6.25 | -73 |
| 2 | Miller 4 | 4 | 320 | 12.5 | -79 |
| 3 | Miller 8 | 8 | 160 | 25 | -85 |

**Sheet: Cases**

| Cases. One row is one run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To try something new, copy a row to the bottom, give it a new name in column A, change the cream cells and run. Lengths in inches from the floor, or from the belt. Sources: Schedule A for the case; lane log May 11 to 23 for pieces, speeds and the pillowcase share (0.258 on tugged carts; 48 of 318 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| case | run | what | movement | linen | pieces | carts\_in\_train | speed\_ft\_s | seconds | pillowcase\_share | pillowcases\_aligned | staged\_s | other\_lane\_busy | screen | antenna | antenna\_heights\_in |
| Case | Run with the full list? Y/N | What it is | PASS = carts go through. STAND = cart stands at the antennas. PARKED = cart stands in the other lane. BELT | dry / damp | Pieces per cart | Carts in train | Speed, ft/s | Seconds standing | Pillowcases, share of pieces | Pillowcase hems all one way? Y = as first shift, N = every other one turned | Seconds at the staging line first (only matters if reader always on) | Same train in the other lane at the same time? Y/N | RS-88 screen? Y/N | Antenna | Antenna centres, in. Every height is fitted on both sides |
| A1 | Y | May trial, loads L1 to L3 (first shift) | PASS | dry | 318 | 1 | 3 |   | 0.151 | Y | 0 | N | N | AP-912C | 36 |
| A2 | Y | May trial, loads L4 and L5 (second shift) | PASS | dry | 318 | 1 | 3 |   | 0.151 | N | 0 | N | N | AP-912C | 36 |
| A3 | Y | May trial, loaded cart parked in lane 2, no screen | PARKED | dry | 318 | 1 | 0 | 30 | 0.151 | Y | 0 | N | N | AP-912C | 36 |
| A4 | Y | May trial, loaded cart parked in lane 2, screen up | PARKED | dry | 318 | 1 | 0 | 30 | 0.151 | Y | 0 | N | Y | AP-912C | 36 |
| B1 | Y | Quotation, normal hand-pushed cart, other lane empty | PASS | dry | 330 | 1 | 3.14 |   | 0.258 | Y | 0 | N | N | AP-912C | 36 |
| B2 | Y | Quotation, design cart, other lane empty | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | N | AP-912C | 36 |
| B3 | Y | Quotation, design cart, both lanes working | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | Y | N | AP-912C | 36 |
| B4 | Y | Quotation, design cart that stood at the staging line first | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 60 | N | N | AP-912C | 36 |
| B5 | Y | Quotation, design cart, with the PS-24 supply it leaves out | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | N | AP-912C | 36 |
| C0 | Y | Recommended, RF Mode 0, as first shift packs now | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| C1 | Y | Recommended, RF Mode 1, as first shift packs now | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| C2 | Y | Recommended, RF Mode 2, as first shift packs now | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| C3 | Y | Recommended, RF Mode 3, as first shift packs now | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| D1 | Y | Recommended, as first shift packs now | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| D2 | Y | Recommended, every other pillowcase turned | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | N | 0 | N | Y | AP-909C | 22,49 |
| D3 | Y | Recommended, normal hand-pushed cart, pillowcases turned | PASS | dry | 330 | 1 | 3.14 |   | 0.258 | N | 0 | N | Y | AP-909C | 22,49 |
| D4 | Y | Recommended, design trains in both lanes at once, pillowcases turned | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | N | 0 | Y | Y | AP-909C | 22,49 |
| D5 | Y | As D2 in RF Mode 2 with the train slowed to 2.5 ft/s through the lane | PASS | dry | 482 | 2 | 2.5 |   | 0.258 | N | 0 | N | Y | AP-909C | 22,49 |
| D6 | Y | As D2 with the posts set 4 ft 6 in face to face | PASS | dry | 482 | 2 | 6.23 |   | 0.258 | N | 0 | N | Y | AP-909C | 22,49 |
| D7 | Y | As D3 with the posts set 4 ft 6 in face to face | PASS | dry | 330 | 1 | 3.14 |   | 0.258 | N | 0 | N | Y | AP-909C | 22,49 |
| E1 | Y | Quotation at the soiled scale | STAND | damp | 220 | 1 | 0 | 15 | 0 | N | 0 | N | N | AP-912C | 36 |
| E2 | Y | Best at the soiled scale inside \$12,000 for both points | STAND | damp | 220 | 1 | 0 | 15 | 0 | N | 0 | N | N | AP-909C | 36 |
| E3 | Y | Soiled scale, four antennas (over the \$12,000 by \$487) | STAND | damp | 220 | 1 | 0 | 15 | 0 | N | 0 | N | N | AP-909C | 22,49 |
| E4 | Y | Soiled scale, six antennas on an 8-port reader, cost set aside | STAND | damp | 220 | 1 | 0 | 15 | 0 | N | 0 | N | N | AP-909C | 22,36,49 |
| F1 | Y | Recommended radio, no screen, cart parked in lane 2 | PARKED | dry | 330 | 1 | 0 | 30 | 0.258 | Y | 0 | N | N | AP-909C | 22,49 |
| F2 | Y | Recommended, screen up, cart parked in lane 2 | PARKED | dry | 330 | 1 | 0 | 30 | 0.258 | Y | 0 | N | Y | AP-909C | 22,49 |
| G1 | Y | Recommended at the sort belt, one soiled truck | BELT | damp | 220 | 1 | 1 |   | 0 | N | 0 | N | N | AP-909C | 18 |

… (more columns in the original file)

## model/RFID\_model\_results.xlsx

[Open the file](output/model/RFID_model_results.xlsx) · Excel workbook, 9 KB

**Sheet: Results**

| Results of rfid\_model.py. Written over at every run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case | What was run | Reader port, dBm | Power at antenna, dBm | EIRP, dBm (linear gain) | EIRP, dBm (circular gain) | Read rate, tags/s | Reading time, s | Pieces per cart | Carts simulated | Mean pieces read, % | 5th percentile cart, % | Carts at or above target, % | Read and credited to its own lane, mean % | Pieces credited to wrong lane, mean | Pieces credited to wrong lane, 95th percentile |
| A1 | May trial, loads L1 to L3 (first shift) | 31.5 | 30.844 | 39.844 | 42.844 | 241.272 | 6.8611 | 318 | 1000 | 93.7277 | 89.6226 | 0 | 93.7277 | 0 | 0 |
| A2 | May trial, loads L4 and L5 (second shift) | 31.5 | 30.844 | 39.844 | 42.844 | 241.272 | 6.8611 | 318 | 1000 | 96.7544 | 94.9686 | 0 | 96.7544 | 0 | 0 |
| A3 | May trial, loaded cart parked in lane 2, no screen | 31.5 | 30.844 | 39.844 | 42.844 | 241.272 | 30 | 318 | 1000 |   |   |   |   | 164.25 | 181 |
| A4 | May trial, loaded cart parked in lane 2, screen up | 31.5 | 30.844 | 39.844 | 42.844 | 241.272 | 30 | 318 | 1000 |   |   |   |   | 0.831 | 2 |
| B1 | Quotation, normal hand-pushed cart, other lane empty | 30 | 27.672 | 36.672 | 39.672 | 241.272 | 6.5552 | 330 | 1000 | 85.6609 | 80 | 0 | 52.36 | 109.893 | 125 |
| B2 | Quotation, design cart, other lane empty | 30 | 27.672 | 36.672 | 39.672 | 241.272 | 4.3339 | 482 | 1000 | 64.1633 | 60.3734 | 0 | 36.1197 | 135.17 | 156 |
| B3 | Quotation, design cart, both lanes working | 30 | 27.672 | 36.672 | 39.672 | 241.272 | 4.3339 | 482 | 1000 | 41.7556 | 36.0996 | 0 | 27.2338 | 69.995 | 102 |
| B4 | Quotation, design cart that stood at the staging line first | 30 | 27.672 | 36.672 | 39.672 | 241.272 | 4.3339 | 482 | 1000 | 55.0797 | 45.8506 | 0 | 35.4828 | 94.457 | 132 |
| B5 | Quotation, design cart, with the PS-24 supply it leaves out | 31.5 | 29.172 | 38.172 | 41.172 | 241.272 | 4.3339 | 482 | 1000 | 68.1035 | 63.6929 | 0 | 36.5245 | 152.211 | 177 |
| C0 | Recommended, RF Mode 0, as first shift packs now | 32.25 | 29.922 | 35.922 | 38.922 | 1018.74 | 2.6287 | 482 | 1000 | 95.5894 | 93.361 | 0.1 | 95.5894 | 0 | 0 |
| C1 | Recommended, RF Mode 1, as first shift packs now | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 2.6287 | 482 | 1000 | 97.1504 | 95.4357 | 0.4 | 97.1504 | 0 | 0 |
| C2 | Recommended, RF Mode 2, as first shift packs now | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 2.6287 | 482 | 1000 | 59.795 | 54.7718 | 0 | 59.795 | 0 | 0 |
| C3 | Recommended, RF Mode 3, as first shift packs now | 32.25 | 29.922 | 35.922 | 38.922 | 70.9717 | 2.6287 | 482 | 1000 | 18.361 | 16.5975 | 0 | 18.361 | 0 | 0 |
| D1 | Recommended, as first shift packs now | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 2.6287 | 482 | 1000 | 97.1504 | 95.4357 | 0.4 | 97.1504 | 0 | 0 |
| D2 | Recommended, every other pillowcase turned | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 2.6287 | 482 | 1000 | 99.7975 | 99.3776 | 92.8 | 99.7975 | 0 | 0 |
| D3 | Recommended, normal hand-pushed cart, pillowcases turned | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 3.2705 | 330 | 1000 | 99.8279 | 99.3939 | 89.9 | 99.8279 | 0 | 0 |
| D4 | Recommended, design trains in both lanes at once, pillowcases turned | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 2.6287 | 482 | 1000 | 99.8058 | 99.3776 | 94 | 99.8056 | 0.001 | 0 |
| D5 | As D2 in RF Mode 2 with the train slowed to 2.5 ft/s through the lane | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 6.7 | 482 | 1000 | 99.9027 | 99.5851 | 99 | 99.9027 | 0 | 0 |
| D6 | As D2 with the posts set 4 ft 6 in face to face | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 2.6287 | 482 | 1000 | 99.9008 | 99.5851 | 99.2 | 99.9008 | 0 | 0 |
| D7 | As D3 with the posts set 4 ft 6 in face to face | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 3.2705 | 330 | 1000 | 99.9233 | 99.697 | 97.7 | 99.9233 | 0 | 0 |
| E1 | Quotation at the soiled scale | 30 | 27.672 | 36.672 | 39.672 | 241.272 | 15 | 220 | 1000 | 32.7564 | 27.2727 | 0 | 32.7564 | 0 | 0 |
| E2 | Best at the soiled scale inside \$12,000 for both points | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 15 | 220 | 1000 | 56.8691 | 51.3636 | 0 | 56.8691 | 0 | 0 |
| E3 | Soiled scale, four antennas (over the \$12,000 by \$487) | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 15 | 220 | 1000 | 68.0945 | 62.7273 | 0 | 68.0945 | 0 | 0 |
| E4 | Soiled scale, six antennas on an 8-port reader, cost set aside | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 15 | 220 | 1000 | 69.8186 | 64.5455 | 0 | 69.8186 | 0 | 0 |
| F1 | Recommended radio, no screen, cart parked in lane 2 | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 30 | 330 | 1000 |   |   |   |   | 85.786 | 98 |
| F2 | Recommended, screen up, cart parked in lane 2 | 32.25 | 29.922 | 35.922 | 38.922 | 730.301 | 30 | 330 | 1000 |   |   |   |   | 0.043 | 0 |
| G1 | Recommended at the sort belt, one soiled truck | 32.25 | 29.922 | 35.922 | 38.922 | 241.272 | 330 | 220 | 1000 | 99.9814 | 100 | 99.9 | 99.9814 | 0.043 | 0 |

… (more columns in the original file)

## model/Run\_model.bat

[Open the file](output/model/Run_model.bat) · BAT file, 1 KB

```
@echo off
rem Double-click to run every case. First run on a new computer fetches two free add-ons and needs the internet.
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py) || (set PY=python)
%PY% -c "import numpy, openpyxl" >nul 2>nul || %PY% -m pip install numpy openpyxl
%PY% rfid_model.py %*
pause
```

## RFID\_model\_report\_26-0417.docx

[Open the file](output/RFID_model_report_26-0417.docx) · Word document, 98 KB

To: Diane Hamilton, Director of Operations, Wildcat Hills Healthcare Linen Cooperative  
From: RFID desk, Panhandle Scale & Controls, Bridgeport  
Date: June 18, 2026 Subject: Quotation 26-0417 and conditions CR-2026-11

#### 1. Recommendation

**Do not buy quotation 26-0417 as written.** On your design cart (482 pieces at 6.23 ft/s, two carts to a train) it reads 64.2% of the pieces, not 99.5%. It also credits 135 pieces of each cart to the other lane. At the soiled scale it reads 32.8%. Its power setting is over the US radio limit.

**Buy the changed list at \$11,291.** That is \$3,473 more than the quotation and \$709 under your limit. Two things must change on your side: first shift turns every other pillowcase, and soiled linen is read at the sort belt instead of the scale.

|                         | **Shipping, lanes 1 and 2**                                                                                                                        | **Soiled linen, at the head of the sort belt**                                                                    |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Reader**              | Two TR-440, one for each lane, each on a PS-24 supply                                                                                              | One TR-440 on a PS-24 supply                                                                                      |
| **Antennas**            | Eight AP-909C, four to a lane                                                                                                                      | Two AP-909C on one BR-2 bracket                                                                                   |
| **Positions**           | Both sides of the lane at 1 ft 10 in and 4 ft 1 in. Antenna line 3 ft past beam A, not 2 ft. Posts 5 ft 7 in apart, or 4 ft 6 in if the tug clears | Side by side 18 in above the belt, facing down, each 6 in off the centre line                                     |
| **Reader setting**      | 32.25 dBm. That gives 29.9 dBm at the antenna and 35.9 dBm EIRP (radiated power as the FCC counts it). The limits are 30 and 36                    | The same                                                                                                          |
| **RF Mode**             | Mode 1                                                                                                                                             | Mode 2                                                                                                            |
| **Session**             | Session 2, target A, 100 ms a port                                                                                                                 | Session 2, target A, 50 ms a port                                                                                 |
| **Start and stop**      | Started when a cart breaks either beam, stopped 2 seconds after both clear. Not left running                                                       | Runs from when the truck number is keyed until the belt is clear. Let the belt clear before keying the next truck |
| **Also needed**         | One RS-88 screen between the lanes, centred on the new antenna line                                                                                | Full trucks wait at least 8 ft from the antennas                                                                  |
| **Change on your side** | First shift turns every other pillowcase end for end, as second shift does now. This lifts the design cart from 97.2% to 99.8%                     | Count at the belt, by the truck number the sorter already keys                                                    |

(picture)

#### 2. What it achieves

|                                                 | **Your condition** | **Quotation** | **Recommended** |
|-------------------------------------------------|--------------------|---------------|-----------------|
| **Shipping, design cart: mean pieces read**     |                    | 64.2%         | 99.8%           |
| **Shipping: 5th percentile cart**               |                    | 60.4%         | 99.4%           |
| **Shipping: carts at 99.5% or better**          | every cart         | none          | 93 in 100       |
| **Pieces credited to the wrong lane, per cart** | 1 or fewer         | 135           | 0               |
| **Soiled linen: mean pieces read**              |                    | 32.8% (scale) | 99.98% (belt)   |
| **Soiled linen: trucks at 99.5% or better**     | every truck        | none          | 999 in 1,000    |

The 5th percentile cart is the one that 1 cart in 20 equals or does worse than.

**Condition 2.1 is not fully met in shipping.** Seven design carts in 100 fall short, most of them by one piece; so do ten normal hand-pushed carts in 100. Nothing inside section 5 brings every cart to 99.5%. Three things narrow the gap:

- **Set the posts closer, at no cost.** At 4 ft 6 in face to face, not 5 ft 7 in, 99 design carts in 100 pass and the 5th percentile cart reads 99.6%. This is the best figure inside section 5. Pedro must first confirm that the tug clears. If it does, set them there.

- **Check each cart against the packing screen before you bill.** You already type a count for each cart. A cart whose lane count is short gets corrected, so a missed piece does not become a wrong invoice.

- **What would meet the need instead: slow the tug to 2.5 ft/s through the lane and use RF Mode 2.** At the drawn post width 99 carts in 100 pass; with the closer posts, 999 in 1,000. It adds about 4 seconds a train, under a minute and a half in your busiest logged window (19 tug trips). It breaks condition 5.1, so it is your choice.

**Why the soiled count has to leave the scale.** Each 3 dB halves the signal. Damp linen takes 1.3 dB an inch, twice what dry linen takes, and there are 14 inches of it to the middle of a truck. Within your budget the best the scale can do is 56.9%. Six antennas reach 69.8%. On the belt no piece has more than about 3 inches over it, and the truck number still ties each piece to its cart and hospital.

#### 3. Why each item is on the list

| **Item**                    | **Qty** | **Amount**   | **Why, and what happens without it**                                                                                                                                   |
|-----------------------------|---------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **TR-440 reader, lanes**    | 2       | \$3,390      | A reader uses one antenna at a time. One reader shared by both lanes drops the design cart to 85.9% when both lanes work at once, which the log shows on 1 pass in 20. |
| **PS-24 supply, lanes**     | 2       | \$144        | Your network ports hold the reader to 30.0 dBm. Cable loses 2.3 dB. Without the supply, 69 carts in 100 pass, not 93.                                                  |
| **AP-909C antenna, lanes**  | 8       | \$1,752      | With two to a lane, 2 carts in 100 pass. The AP-912C quoted has a narrow beam that misses the corners: 85 in 100, and \$70 more each.                                  |
| **CX-240 cable set, lanes** | 8       | \$512        | One to each antenna.                                                                                                                                                   |
| **PST-8 post**              | 4       | \$1,540      | One each side of each lane, as quoted. Each holds two antennas.                                                                                                        |
| **RS-88 screen**            | 1       | \$1,480      | Without it, lane 1 picks up 86 pieces from a cart standing in lane 2. With it, almost none (0.04).                                                                     |
| **TR-440 reader, belt**     | 1       | \$1,695      | The soiled read point. It was already in the quotation, at the scale.                                                                                                  |
| **PS-24 supply, belt**      | 1       | \$72         | Trucks that fall short go from 11 in 1,000 to 1.                                                                                                                       |
| **AP-909C antenna, belt**   | 2       | \$438        | With one antenna, 18 trucks in 1,000 fall short. With two, 1.                                                                                                          |
| **CX-240 cable set, belt**  | 2       | \$128        | One to each antenna.                                                                                                                                                   |
| **BR-2 bracket**            | 1       | \$140        | Holds both belt antennas. Replaces two posts at the scale (\$770).                                                                                                     |
| **Total**                   |         | **\$11,291** | **At quotation prices, good to July 31. Tax, installation, beam wiring and software are extra.**                                                                       |

If the board wants it cheaper, only two things can come off at small cost to the result: the second belt antenna with its cable (\$283), or the belt supply (\$72). Everything in the lanes is needed.

#### 4. How the model works

The model gives every piece a place in the load and a tag quality taken from Paul’s bench tests. It moves the cart past the antennas and works out, at each inch or two, whether enough power reaches each tag through the linen and whether the reader can hear the answer. It then steps the reader through time, one antenna at a time, at the number of tags a second the RF Mode allows. It does this for 1,000 carts a case and counts what each cart missed. It is a Python script. All inputs are in one workbook with units and sources, and the same inputs return the same answers. The full list takes about 7 minutes.

A piece can be missed in two ways, and they pull against each other. The tag may be too deep or badly turned, or the cart may be gone before the reader gets round to it. The design train brings 468 tags a second. Your design cart, with pillowcases turned, shows the trade:

| **RF Mode**                               | **0**  | **1**      | **2 (quoted)** | **3** |
|-------------------------------------------|--------|------------|----------------|-------|
| **Tags read per second**                  | 1,019  | 730        | 241            | 71    |
| **Pieces read, pillowcases turned**       | 99.55% | **99.80%** | 61.1%          | 18.4% |
| **Pieces read, packed as now (C0 to C3)** | 95.6%  | **97.2%**  | 59.8%          | 18.4% |

The main numbers and where they came from (the rest are in the input workbook, each with its source):

| **Input**                       | **Value**                      | **Source**                                                                                                |
|---------------------------------|--------------------------------|-----------------------------------------------------------------------------------------------------------|
| **Design cart**                 | 482 pieces, 6.23 ft/s          | 95th percentile of 468 tugged outbound carts in your lane log, beams 6 ft apart                           |
| **Normal hand-pushed cart**     | 330 pieces, 3.14 ft/s          | Median of 110 carts for pieces, 105 for speed. Pedro’s 3 beam tests left out; 5 carts had no beam B       |
| **Pillowcases**                 | 25.8% of pieces                | Tugged outbound carts in the lane log. The trial loads had only 15%                                       |
| **Loss in linen**               | 0.62 dB an inch dry, 1.31 damp | Paul’s bench tests, 480 tags, fitted with the distance taken out                                          |
| **Tag to tag spread**           | 4.8 dB dry, 5.2 damp           | The same bench tests                                                                                      |
| **Loss in bundled pillowcases** | 8.3 dB                         | Trial loads L1 to L3: 76.9% of pillowcases read, against 96.9% of the rest                                |
| **Read speed, Mode 2**          | 241 tags a second              | Paul’s table runs. The timing rules give 305, so the model uses 79% of the calculated speed in every mode |

#### 5. How well it matches the May trial

|                                       | **Trial**    | **Model**  | **Was the trial used to set it?**                                        |
|---------------------------------------|--------------|------------|--------------------------------------------------------------------------|
| **L1 to L3, first shift, 12 passes**  | 93.9%        | 93.7%      | Yes. The pillowcase loss and the split of tag spread were set from these |
| **L4 and L5, second shift, 6 passes** | 97.1%        | 96.8%      | In part. Not the pillowcases                                             |
| **Cart parked in lane 2, no screen**  | 182.5 pieces | 164 pieces | No                                                                       |
| **Cart parked in lane 2, screen up**  | 0 pieces     | 0.8 pieces | No                                                                       |

From the bench tests and the distances alone, with no trial data, the model put everything except pillowcases between 95.4% and 97.9%. The trial gave 96.9%. Carts vary more in the model than they did in the trial (its 5th percentile for L1 to L3 is 89.6%; the lowest pass was 93.1%).

**The odd pass, L2-3 (52 of 318 read), was not a fault.** A tag read in Session 2 stays quiet for a while. That cart went back through 18 seconds after it was read, and 250 of the 299 tags were still quiet. A reader left running, as quoted, would do the same to carts waiting at your staging line. That is why the beams start it. If a cart must go through again, wait 3 minutes; trial passes that far apart read normally.

**The trial ran over the legal limit.** It put out 39.8 dBm EIRP against a limit of 36, so its settings cannot be installed. The quotation comes to 36.7 dBm, or 38.2 if it had included the supply its setting needs. Those are our errors.

#### 6. What drives the result

| **Design cart, pillowcases turned, posts 5 ft 7 in**                         | **Mean read** | **Carts at 99.5%** |
|------------------------------------------------------------------------------|---------------|--------------------|
| **As recommended**                                                           | **99.80%**    | **93 in 100**      |
| Pillowcases left as first shift packs them                                   | 97.15%        | under 1 in 100     |
| Reader in Mode 1 manages 650 tags a second, not 730                          | 99.76%        | 88 in 100          |
| Reader in Mode 1 manages 515 a second                                        | 98.59%        | 30 in 100          |
| Linen 25% harder to get through, as in a tighter-packed cart                 | 99.39%        | 44 in 100          |
| Antenna line left 2 ft past beam A                                           | 99.57%        | 66 in 100          |
| FCC approval counts the antenna’s circular gain (setting drops to 29.25 dBm) | 99.50%        | 54 in 100          |
| Posts set at 4 ft 6 in                                                       | 99.90%        | 99 in 100          |

#### 7. How sure we are

**Sure:** the quotation fails, the scale cannot do the job, the screen is needed and the pillowcases must be turned. No reasonable change to an input alters any of these. **Fairly sure:** the 99.8%. Refitting the bench data 60 times moved it between 99.7% and 99.9%, and the share of carts passing between 82 and 99 in 100. **Not yet measured:** four things. We ask the board to approve the money on June 23, and we will hold the order until these are done:

1.  **Mode 1 read speed.** Paul timed only Mode 2; 730 a second is calculated from it. If the time lost on each tag is fixed, not in proportion, it would be about 515. Spread 318 pieces on the tables again. All must be read within 0.49 seconds (650 a second). If not, use Mode 2 with the tug at 2.5 ft/s.

2.  **A full cart.** The heaviest trial load was 318 pieces. Run five different loads of about 480, pillowcases turned, at tug speed with the recommended antennas. The model expects 5 misses in the 2,400 pieces. More than 8 means we look again before ordering.

3.  **Reader approval.** We take the 36 dBm limit against the gain to a linear tag (6 dBi), the usual way for these readers. We will confirm it on the TR-440’s FCC grant. If the grant reads otherwise, the setting drops to 29.25 dBm: 54 carts in 100 pass at the drawn posts, 85 with the posts closer.

4.  **Site checks by Pedro.** Tug clearance at 4 ft 6 in; the posts and screen 1 ft nearer the dock and still clear of the forklift route; waiting trucks 8 ft or more from the belt antennas.

**What we assumed.** The load fills the truck outline whatever the count. The reader starts 0.1 second after the beam breaks. Every soiled piece lies under the full 3 inches. No loaded soiled cart has been tested; those figures rest on the damp bench samples.

**One limit of the model.** It counts each piece on its own cart. In service the reader knows only that a piece left with the train. The software has to tie pieces to a cart or hospital order, and that must be in the software quotation.

## Schedule\_A\_cases.xlsx

[Open the file](output/Schedule_A_cases.xlsx) · Excel workbook, 15 KB

**Sheet: Schedule A**

| Schedule A to CR-2026-11: cases to be run in the model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wildcat Hills Healthcare Linen Cooperative. Issue 2, 5 June 2026. Do not renumber or rename. Add lines below F2 if more cases are needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Read point | Equipment and settings | Load and movement | Reader setting, dBm | Power at antenna, dBm | EIRP, dBm | RF Mode | Session and target | Pieces per cart | Speed, ft/s | Mean pieces read, % | 5th percentile cart, % | Carts at or above 99.5%, % | Pieces credited from other lane, per passage | Meets 2.1 / 2.2? (Y/N) |
| A1 | Lane 1, May trial | As run in the trial | Loads L1 to L3, hand-pushed. Measured result beside modelled. | 31.5 | 30.8 | 39.8 | 2 | S2, target A | 318 | 3 | 93.7 (trial 93.9) | 89.6 (trial lowest 93.1) | 0.0 (trial 0) | 0 | 2.1 N / 2.2 Y |
| A2 | Lane 1, May trial | As run in the trial | Loads L4 and L5, hand-pushed. Measured result beside modelled. | 31.5 | 30.8 | 39.8 | 2 | S2, target A | 318 | 3 | 96.8 (trial 97.1) | 95.0 (trial lowest 96.2) | 0.0 (trial 0) | 0 | 2.1 N / 2.2 Y |
| B1 | Shipping | As quotation 26-0417 | Normal hand-pushed cart, other lane empty | 30 | 27.7 | 36.7 | 2 | S2, target A | 330 | 3.14 | 85.66 | 80 | 0 | 110 | 2.1 N / 2.2 N |
| B2 | Shipping | As quotation 26-0417 | Design cart, other lane empty | 30 | 27.7 | 36.7 | 2 | S2, target A | 482 | 6.23 | 64.16 | 60.37 | 0 | 135 | 2.1 N / 2.2 N |
| C0 | Shipping | Your recommended antennas and power, RF Mode 0 | Design cart, other lane empty, packed as first shift packs now | 32.25 | 29.9 | 35.9 | 0 | S2, target A | 482 | 6.23 | 95.59 | 93.36 | 0.1 | 0 | 2.1 N / 2.2 Y |
| C1 | Shipping | Your recommended antennas and power, RF Mode 1 | Design cart, other lane empty, packed as first shift packs now | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 482 | 6.23 | 97.15 | 95.44 | 0.4 | 0 | 2.1 N / 2.2 Y |
| C2 | Shipping | Your recommended antennas and power, RF Mode 2 | Design cart, other lane empty, packed as first shift packs now | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 482 | 6.23 | 59.8 | 54.77 | 0 | 0 | 2.1 N / 2.2 Y |
| C3 | Shipping | Your recommended antennas and power, RF Mode 3 | Design cart, other lane empty, packed as first shift packs now | 32.25 | 29.9 | 35.9 | 3 | S2, target A | 482 | 6.23 | 18.36 | 16.6 | 0 | 0 | 2.1 N / 2.2 Y |
| D1 | Shipping | Your recommended equipment and settings | Design cart, other lane empty, packed as first shift packs now | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 482 | 6.23 | 97.15 | 95.44 | 0.4 | 0 | 2.1 N / 2.2 Y |
| D2 | Shipping | Your recommended equipment and settings | Design cart, with any change on our side you recommend | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 482 | 6.23 | 99.8 | 99.38 | 92.8 | 0 | 2.1 N / 2.2 Y |
| E1 | Soiled cart scale | As quotation 26-0417 | Soiled cart per section 4 | 30 | 27.7 | 36.7 | 2 | S2, target A | 220 | 0 | 32.76 | 27.27 | 0 | n/a | 2.1 N / 2.2 n/a |
| E2 | Soiled cart scale | Best reachable at the scale within section 5 | Soiled cart per section 4 | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 220 | 0 | 56.87 | 51.36 | 0 | n/a | 2.1 N / 2.2 n/a |
| F1 | Shipping | Your recommended antennas and power, no screen | Lane 1 empty, normal loaded cart parked in lane 2 for 30 s | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 330 | 0 | n/a | n/a | n/a | 86 | 2.1 n/a / 2.2 N |
| F2 | Shipping | Your recommended equipment and settings | Lane 1 empty, normal loaded cart parked in lane 2 for 30 s | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 330 | 0 | n/a | n/a | n/a | 0.04 | 2.1 n/a / 2.2 Y |
| A3 | Lane 1, May trial | As run in the trial | Lane 1 empty, loaded cart parked in lane 2 for 30 s, no screen. Measured beside modelled. | 31.5 | 30.8 | 39.8 | 2 | S2, target A | 318 | 0 | n/a | n/a | n/a | 164 (trial 182.5) | 2.1 n/a / 2.2 N |
| A4 | Lane 1, May trial | As run in the trial, RS-88 screen up | Lane 1 empty, loaded cart parked in lane 2 for 30 s. Measured beside modelled. | 31.5 | 30.8 | 39.8 | 2 | S2, target A | 318 | 0 | n/a | n/a | n/a | 0.8 (trial 0) | 2.1 n/a / 2.2 Y |
| B3 | Shipping | As quotation 26-0417 | Design cart, same train in the other lane at the same time | 30 | 27.7 | 36.7 | 2 | S2, target A | 482 | 6.23 | 41.76 | 36.1 | 0 | 70 | 2.1 N / 2.2 N |
| B4 | Shipping | As quotation 26-0417, reader always on | Design cart that has waited a minute at the staging line | 30 | 27.7 | 36.7 | 2 | S2, target A | 482 | 6.23 | 55.08 | 45.85 | 0 | 94 | 2.1 N / 2.2 N |
| B5 | Shipping | As quotation 26-0417 with the PS-24 supply it leaves out | Design cart, other lane empty | 31.5 | 29.2 | 38.2 | 2 | S2, target A | 482 | 6.23 | 68.1 | 63.69 | 0 | 152 | 2.1 N / 2.2 N |
| D3 | Shipping | Your recommended equipment and settings | Normal hand-pushed cart, pillowcases turned | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 330 | 3.14 | 99.83 | 99.39 | 89.9 | 0 | 2.1 N / 2.2 Y |
| D4 | Shipping | Your recommended equipment and settings | Design cart, pillowcases turned, same train in the other lane at the same time | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 482 | 6.23 | 99.81 | 99.38 | 94 | 0 | 2.1 N / 2.2 Y |
| D5 | Shipping | Recommended equipment, RF Mode 2 | Design cart, pillowcases turned, tug slowed to 2.5 ft/s through the lane (outside section 5) | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 482 | 2.5 | 99.9 | 99.59 | 99 | 0 | 2.1 Y / 2.2 Y |
| D6 | Shipping | Recommended, posts set 4 ft 6 in face to face | Design cart, pillowcases turned, other lane empty | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 482 | 6.23 | 99.9 | 99.59 | 99.2 | 0 | 2.1 Y / 2.2 Y |
| D7 | Shipping | Recommended, posts set 4 ft 6 in face to face | Normal hand-pushed cart, pillowcases turned | 32.25 | 29.9 | 35.9 | 1 | S2, target A | 330 | 3.14 | 99.92 | 99.7 | 97.7 | 0 | 2.1 Y / 2.2 Y |
| E3 | Soiled cart scale | As E2 with four antennas (1 ft 10 in and 4 ft 1 in) | Soiled cart per section 4 | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 220 | 0 | 68.09 | 62.73 | 0 | n/a | 2.1 N / 2.2 n/a |
| E4 | Soiled cart scale | As E2 with six antennas and a TR-880 | Soiled cart per section 4 | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 220 | 0 | 69.82 | 64.55 | 0 | n/a | 2.1 N / 2.2 n/a |
| G1 | Sort belt (soiled) | Your recommended equipment and settings for soiled linen | One soiled truck, 220 damp pieces, fed at 40 a minute, belt 60 ft per minute | 32.25 | 29.9 | 35.9 | 2 | S2, target A | 220 | 1 | 99.98 | 100 | 99.9 | 0.04 | 2.1 Y / 2.2 Y |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every figure is from the model in the model folder: 1,000 carts a line, seed 417. The case names are the same there. Lines below F2 are added. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L, M and N count pieces read by any antenna of the reader. O counts pieces read at a lane the cart did not go through, mean per cart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P: 2.1 is marked Y when the 5th percentile cart is at 99.5% or better. Column N shows how many carts fall short even so. No case reaches 99.5% on every cart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G: EIRP is worked with the gain to a linear tag. With the circular gain it is 3 dB higher on every line; see section 7 of the report. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C and D lines: four AP-909C a lane at 1 ft 10 in and 4 ft 1 in, both sides, posts 5 ft 7 in face to face, antenna line 3 ft past beam A, one reader a lane started by the beams, port dwell 100 ms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| J and K: lane log May 11 to 23. 95th percentile of 468 tugged outbound carts; median of 110 hand-pushed carts (105 with a speed). Three beam tests and all inbound carts left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Equipment list**

| Equipment list for the recommendation, at quotation 26-0417 prices |   |   |   |   |   |
|---|---|---|---|---|---|
| Read point | Item | Quantity | Price each, \$ | Amount, \$ | Why it is on the list |
| Shipping lanes 1 and 2 | TR-440 reader | 2 | 1695 | 3390 | One for each lane. A reader uses one antenna at a time. Sharing one between both lanes drops the design cart to 85.9% when both lanes are working. |
| Shipping lanes 1 and 2 | PS-24 supply | 2 | 72 | 144 | The network port gives 30 dBm; the setting is 32.25 to make up cable loss. Without it 69 carts in 100 reach 99.5%, not 93. Plugs into the 120 V outlet. |
| Shipping lanes 1 and 2 | AP-909C antenna | 8 | 219 | 1752 | Four a lane, low and high on each side. With two a lane only 2 carts in 100 reach 99.5%. The wider beam does better than the AP-912C quoted and costs \$70 less each. |
| Shipping lanes 1 and 2 | CX-240/28 cable set, 28 ft | 8 | 64 | 512 | One for each antenna. |
| Shipping lanes 1 and 2 | PST-8 portal post | 4 | 385 | 1540 | One each side of each lane, as quoted. Each holds two antennas. |
| Shipping lanes 1 and 2 | RS-88 lane screen | 1 | 1480 | 1480 | Between the lanes. Without it lane 1 picks up 86 pieces from a cart standing in lane 2. With it, none on 95 carts in 100. The limit is 1. |
| Shipping subtotal |   |   |   | 8818 |   |
| Sort belt (soiled) | TR-440 reader | 1 | 1695 | 1695 | Reads soiled linen at the sort belt, in place of the scale. |
| Sort belt (soiled) | PS-24 supply | 1 | 72 | 72 | Full power through 28 ft of cable. Without it 11 trucks in 1,000 fall short; with it, 1. |
| Sort belt (soiled) | AP-909C antenna | 2 | 219 | 438 | Side by side over the belt. With one, 18 trucks in 1,000 fall short; with two, 1. |
| Sort belt (soiled) | CX-240/28 cable set, 28 ft | 2 | 64 | 128 | One for each antenna. |
| Sort belt (soiled) | BR-2 conveyor bracket | 1 | 140 | 140 | Holds both antennas 18 in above the belt. Replaces two posts at the scale (\$770). |
| Sort belt subtotal |   |   |   | 2473 |   |
| Equipment total |   |   |   | 11291 | Before Nebraska sales tax and installation. Prices hold to July 31, 2026. |
| Limit, CR-2026-11 5.4 |   |   |   | 12000 |   |
| Left under the limit |   |   |   | 709 |   |
| Quotation 26-0417 rev A |   |   |   | 7818 |   |
| More than the quotation |   |   |   | 3473 |   |
| Taken off the quotation: six AP-912C antennas, and the two posts, reader position and settings at the soiled scale. |   |   |   |   |   |
| Not in these prices: installation, network drops, the software interface, wiring the beam contacts to the readers, and moving beam or screen if needed. |   |   |   |   |   |
| Percentages are for the design cart with pillowcases turned (case D2), or for one soiled truck at the belt (case G1), with that one item changed. |   |   |   |   |   |
