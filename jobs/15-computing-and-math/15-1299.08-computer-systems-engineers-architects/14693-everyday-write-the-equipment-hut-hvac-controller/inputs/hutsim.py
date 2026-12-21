#!/usr/bin/env python3
"""
hutsim.py - runs a hut controller against a model of the Grabill hut.

  python3 hutsim.py --controller hut_controller.py --sites sites.json \
                    --replay replay_2026-06-27_to_30.csv --out grb_replay.csv

Only GRB is modelled. The controller gets the same calls it gets on the RTU (see the
docstring in hut_controller_template.py): HutController(site, cfg, store), then
step(now, mono, inp) every 5 s.

The trace has a row every minute, plus a row on any scan where an output, the mode, the
lead or the alarm list changes. Times in the trace are UTC, with local alongside.

Options for trying other things
  --events FILE        csv with header  t_utc,tag,value,duration_s
                       forces an input tag to a value for that long, e.g.
                         2026-06-27T18:00:00Z,SMOKE,1,600
                         2026-06-27T20:00:00Z,T2,bad,3600
                       (bad = failed loop, comes in as None)
  --restart-at T_UTC   restarts the controller app at that time (45 s with relays open).
                       Can be given more than once.
  --gen-fail           generator does not start

Model notes: two-node thermal model, constants fitted to the June trend by eye. Good
enough for sequencing, not for sizing. The generator drops out and stays out until the
mains returns if it is loaded past 90 % for 10 s or sees two compressors start within
10 s of each other.

S. Grant, 2 July 2026
"""
import argparse
import bisect
import csv
import importlib.util
import json
import random
from collections import Counter, deque
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

SCAN_S = 5
LOCAL = ZoneInfo("America/Indiana/Indianapolis")

# ---- Grabill plant ------------------------------------------------------------
IT_HEAT_BTUH = 23600.0      # 118 A at 54 V, plus rectifier loss
UA = 120.0                  # walls, roof, door, BTU/h/F
SOLAR = 2800.0              # roof and west wall on a clear hot day, BTU/h
C_AIR = 900.0               # air, racks, ducts, BTU/F
C_MASS = 9000.0             # slab and walls
H_MASS = 2000.0             # air to slab and walls, BTU/h/F
SENS_95 = 22000.0           # one unit, sensible BTU/h at 95 F outdoor
ECON_CFM = 1000.0
EXH_CFM = 600.0
HEAT_BTUH = 17060.0         # 5 kW strip
COMP_KW_95 = 2.9
FAN_KW = 0.4
GEN_KW = 17.0
GEN_START_S = 20            # mains lost to generator carrying the hut
RETRANSFER_S = 600          # mains must be good this long before the ATS goes back
RECT_KW = 6.93
RECHARGE_KW = 2.35          # for the first two hours after an outage starts

RELAYS = ["COOL_A", "FAN_A", "HEAT_A", "ECON_A",
          "COOL_B", "FAN_B", "HEAT_B", "ECON_B", "EXH"]


def parse_t(s):
    return datetime.strptime(s.strip(), "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc).timestamp()


def fmt_t(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Store:
    def __init__(self):
        self._text = "{}"
        self.saves = 0

    def load(self):
        return json.loads(self._text)

    def save(self, d):
        self._text = json.dumps(d)
        self.saves += 1


class Replay:
    def __init__(self, path):
        self.t, self.oat, self.rh, self.mains = [], [], [], []
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                self.t.append(parse_t(r["ts_utc"]))
                self.oat.append(float(r["oat_f"]) if r["oat_f"] else None)
                self.rh.append(float(r["oa_rh_pct"]) if r["oa_rh_pct"] else None)
                self.mains.append(int(r["mains"]))

    def at(self, t):
        i = max(0, bisect.bisect_right(self.t, t) - 1)
        return self.oat[i], self.rh[i], self.mains[i]


def load_events(path):
    ev = []
    if path:
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                t0 = parse_t(r["t_utc"])
                v = r["value"].strip().lower()
                v = None if v == "bad" else float(v)
                tag = r["tag"].strip()
                if v is not None and tag not in ("T1", "T2", "OAT", "OARH"):
                    v = int(v)
                ev.append((t0, t0 + float(r["duration_s"]), tag, v))
    return ev


def load_controller(path):
    spec = importlib.util.spec_from_file_location("hut_controller", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.HutController


def main():
    ap = argparse.ArgumentParser(description="Run a hut controller against the GRB model")
    ap.add_argument("--controller", required=True)
    ap.add_argument("--sites", required=True)
    ap.add_argument("--replay", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--events")
    ap.add_argument("--restart-at", action="append", default=[])
    ap.add_argument("--gen-fail", action="store_true")
    a = ap.parse_args()

    cls = load_controller(a.controller)
    with open(a.sites) as f:
        cfg = json.load(f)["GRB"]
    rp = Replay(a.replay)
    events = load_events(a.events)
    restarts = deque(sorted(parse_t(s) for s in a.restart_at))
    rng = random.Random(1187)

    store = Store()
    ctl = cls("GRB", cfg, store)
    t0 = rp.t[0]
    boot = t0
    down_until = None

    air, mass = 78.5, 78.0
    oat_phys = 75.0
    comp = {"A": 0, "B": 0}
    last_stop = {"A": -1e9, "B": -1e9}
    last_start = {"A": -1e9, "B": -1e9}
    on_gen, gen_tripped = False, False
    mains_lost = mains_back = outage_start = None
    overload = 0
    relays = {k: 0 for k in RELAYS}
    shown = {"LEAD": "", "MODE": "", "ALARMS": []}

    starts, run_s = Counter(), Counter()
    kwh = 0.0
    over85 = 0
    t_max, t_sum, n = -99.0, 0.0, 0
    short, trips, both_on_gen = 0, 0, 0

    fo = open(a.out, "w", newline="")
    w = csv.writer(fo)
    w.writerow(["ts_utc", "ts_local", "t1_f", "t2_f", "oat_f", "oa_rh_pct", "mains", "gen_on",
                "fb_a", "fb_b"] + [k.lower() for k in RELAYS] + ["lead", "mode", "alarms"])
    last_sig = None

    t = t0
    while t <= rp.t[-1]:
        # --- supply
        oat, rh, mains = rp.at(t)
        if oat is not None:
            oat_phys = oat
        brk = False
        if not mains:
            mains_back = None
            if mains_lost is None:
                mains_lost = t
                if outage_start is None:
                    outage_start = t
            if not on_gen and not a.gen_fail and not gen_tripped \
                    and t - mains_lost >= GEN_START_S:
                on_gen = True
        else:
            mains_lost = None
            if on_gen:
                if mains_back is None:
                    mains_back = t
                if t - mains_back >= RETRANSFER_S:
                    on_gen, brk = False, True      # ATS break, shorter than a scan
            else:
                gen_tripped = False
        live = bool(mains or on_gen)

        # --- inputs
        inp = {
            "T1": round(air + 0.7 + rng.gauss(0, 0.06), 1),
            "T2": round(air - 0.7 + rng.gauss(0, 0.06), 1),
            "OAT": oat, "OARH": rh,
            "MAINS": mains, "GEN_ON": int(on_gen),
            "SMOKE": 0, "H2_LO": 0, "H2_HI": 0,
            "FB_A": comp["A"] if live and not brk else 0,
            "FB_B": comp["B"] if live and not brk else 0,
            "SVC_A": 0, "SVC_B": 0, "RESET": 0,
        }
        for e0, e1, tag, v in events:
            if e0 <= t < e1:
                inp[tag] = v

        # --- controller
        if restarts and t >= restarts[0]:
            restarts.popleft()
            down_until = t + 45
            ctl = None
        if down_until is not None and t >= down_until:
            down_until = None
            boot = t
            ctl = cls("GRB", cfg, store)
        if ctl is None:
            relays = {k: 0 for k in RELAYS}
            shown = {"LEAD": "", "MODE": "RESTART", "ALARMS": []}
        else:
            out = ctl.step(t, t - boot, dict(inp))
            relays = {k: int(bool(out[k])) for k in RELAYS}
            shown = {k: out[k] for k in ("LEAD", "MODE", "ALARMS")}

        # --- compressors
        for u in "AB":
            want = relays["COOL_" + u] if live else 0
            if brk and comp[u]:
                comp[u] = 0
                last_stop[u] = t - 1
            if want and not comp[u]:
                if t - last_stop[u] < 180:
                    short += 1
                starts[u] += 1
                last_start[u] = t
            elif comp[u] and not want:
                last_stop[u] = t
            comp[u] = want

        # --- load
        kw_hvac = 0.0
        for u in "AB":
            if comp[u]:
                kw_hvac += COMP_KW_95 * (1 + 0.009 * (oat_phys - 95))
                run_s[u] += SCAN_S
            if live and relays["FAN_" + u]:
                kw_hvac += FAN_KW
            if live and relays["HEAT_" + u]:
                kw_hvac += 5.0
        kwh += kw_hvac * SCAN_S / 3600
        if on_gen:
            rech = RECHARGE_KW if outage_start and t - outage_start < 7200 else 0.0
            overload = overload + SCAN_S if RECT_KW + rech + kw_hvac > 0.9 * GEN_KW else 0
            twin = comp["A"] and comp["B"] and abs(last_start["A"] - last_start["B"]) <= 10
            if comp["A"] and comp["B"]:
                both_on_gen += SCAN_S
            if overload >= 10 or twin:
                trips += 1
                on_gen, gen_tripped, overload = False, True, 0
        elif mains:
            outage_start, overload = None, 0

        # --- thermal
        dt = SCAN_S / 3600
        hour = datetime.fromtimestamp(t, LOCAL).hour
        q = IT_HEAT_BTUH + UA * (oat_phys - air) + (SOLAR if 9 <= hour < 19 and oat_phys > 82 else 0)
        for u in "AB":
            fan = live and relays["FAN_" + u]
            if comp[u] and fan:
                q -= SENS_95 * (1 - 0.006 * (oat_phys - 95))
            if fan and relays["ECON_" + u]:
                q -= 1.08 * ECON_CFM * (air - oat_phys)
            if fan and relays["HEAT_" + u]:
                q += HEAT_BTUH
        if relays["EXH"]:
            q -= 1.08 * EXH_CFM * (air - oat_phys)
        flow = H_MASS * (air - mass)
        air += (q - flow) * dt / C_AIR
        mass += flow * dt / C_MASS

        t_max, t_sum, n = max(t_max, air), t_sum + air, n + 1
        over85 += SCAN_S if air > 85 else 0

        # --- trace
        alarms = ";".join(sorted(shown["ALARMS"]))
        sig = (tuple(relays.values()), shown["LEAD"], shown["MODE"], alarms)
        if sig != last_sig or (t - t0) % 60 == 0:
            last_sig = sig
            w.writerow([fmt_t(t), datetime.fromtimestamp(t, LOCAL).strftime("%Y-%m-%d %H:%M:%S")]
                       + ["" if inp[k] is None else inp[k] for k in
                          ("T1", "T2", "OAT", "OARH", "MAINS", "GEN_ON", "FB_A", "FB_B")]
                       + [relays[k] for k in RELAYS] + [shown["LEAD"], shown["MODE"], alarms])
        t += SCAN_S
    fo.close()

    print(f"GRB  {fmt_t(t0)} to {fmt_t(rp.t[-1])}")
    print(f"  hut temperature     avg {t_sum / n:.1f} F, max {t_max:.1f} F, {over85 / 60:.0f} min above 85 F")
    for u in "AB":
        print(f"  compressor {u}        {run_s[u] / 3600:.1f} h, {starts[u]} starts")
    print(f"  HVAC energy         {kwh:.1f} kWh")
    print(f"  restarts < 3 min    {short}")
    print(f"  generator trips     {trips}")
    print(f"  both on generator   {both_on_gen / 60:.1f} min")
    print(f"  flash writes        {store.saves}")


if __name__ == "__main__":
    main()
