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
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)


def from_log(path, spacing_ft=6.0):
    """Design cart and normal cart from the lane log, CR-2026-11 section 3."""
    def sec(s):
        h, m, x = s.split(":"); return int(h) * 3600 + int(m) * 60 + float(x)
    use = {"TUG": ([], []), "HAND": ([], [])}; left = dict(inbound=0, test=0, no_beam_B=0)
    pc, tot = {"TUG": 0, "HAND": 0}, {"TUG": 0, "HAND": 0}
    for r in csv.DictReader(open(path, newline="")):
        if r["direction"] != "OUT": left["inbound"] += 1; continue
        if r["cart_no"] == "TEST" or int(r["total_pcs"]) == 0: left["test"] += 1; continue
        use[r["mover"]][0].append(int(r["total_pcs"])); pc[r["mover"]] += int(r["pillowcase"]); tot[r["mover"]] += int(r["total_pcs"])
        if r["beam_A"] and r["beam_B"]: use[r["mover"]][1].append(spacing_ft / abs(sec(r["beam_B"]) - sec(r["beam_A"])))
        else: left["no_beam_B"] += 1
    print("Left out:", left, "(a cart with no beam B keeps its piece count)")
    for k, q, name in (("TUG", 95, "Design cart (95th percentile)"), ("HAND", 50, "Normal hand-pushed cart (median)")):
        n, s = use[k]
        print("%-34s %4.0f pieces (%d carts)   %.2f ft/s (%d carts)" % (name, np.percentile(n, q), len(n), np.percentile(s, q), len(s)))
    print("Pillowcases, share of pieces: tugged carts %.3f, hand-pushed carts %.3f" % (pc["TUG"] / tot["TUG"], pc["HAND"] / tot["HAND"]))


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--log":
        return from_log(sys.argv[2])
    p, ant, modes, cases = read_inputs()
    want = [x.upper() for x in sys.argv[1:]]
    cases = [c for c in cases if (str(c["case"]).upper() in want if want else yes(c["run"]))]
    if not cases:
        sys.exit("No case found. Case names are in column A of the Cases sheet.")
    print("%-5s %8s %8s %7s %8s %8s %8s %8s" % ("Case", "Port dBm", "Ant dBm", "EIRP", "Read %", "5th %", ">=99.5 %", "Wrong ln"))
    rows, t0 = [], time.time()
    for c in cases:
        try:
            r = run_case(c, p, ant, modes)
        except (KeyError, TypeError, ValueError) as e:
            sys.exit("Case %s: an input is missing or not understood (%s). Check the row in the Cases sheet." % (c["case"], e))
        rows.append(r)
        f = lambda x, s: "-" if x is None else s % x
        print("%-5s %8.2f %8.2f %7.2f %8s %8s %8s %8.2f  %s" % (r["case"], r["port"], r["ant"], r["eirp"], f(r["mean"], "%.2f"),
              f(r["p5"], "%.2f"), f(r["share"], "%.1f"), r["stray"], r["warn"]), flush=True)
    try:
        write_results(rows)
        print("\nWritten to %s in %.0f s" % (os.path.basename(RESULTS), time.time() - t0))
    except PermissionError:
        print("\nClose RFID_model_results.xlsx in Excel and run again: the file could not be written.")


if __name__ == "__main__":
    main()
