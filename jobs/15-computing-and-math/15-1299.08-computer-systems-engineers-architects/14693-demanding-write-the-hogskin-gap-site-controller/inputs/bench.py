#!/usr/bin/env python3
"""
Hogskin Gap bench                                   K. Oliver, rev 4, 2026-09-21

Runs a controller against a replay of a storm, one step a minute, and writes
every step to a CSV.

    python bench.py current_controller.py
    python bench.py controller.py --tank 42 --cap 400 --modules 4 --out run.csv

The controller file needs a class called Controller:

    c = Controller(state_path)        called once when the process starts
    cmd = c.step(t)                   called every 60 s

t and cmd are the same dicts supervisor.py uses on the Pi at the site, so
whatever runs here drops straight in up there. Every field is on the "IO"
tab of hogskin_site_book.xlsx.

What it is: an energy, heat and fuel balance. Battery, rectifiers, battery box,
burn curve off the generator sheet, weather and utility from the replay.
What it isn't: the real site. Gauges read true, the generator always starts
and keeps running, the radios always boot. Nothing here looks at whether
you're inside the limits in the manuals, that's on you; it's all in the CSV.
"""
import argparse
import csv
import importlib.util
import os
import tempfile

# ---- site numbers -------------------------------------------------------
CAP_AH = 400.0          # battery bank, Ah (nameplate)
MODULES = 4
TANK_GAL = 120.0        # water capacity; gauge % is percent of this
TANK_START = 42.0       # gauge %, what it read going into the January storm
RECT_MAX_A = 100.0      # two 50 A rectifiers
RECT_EFF = 0.92
ABSORB_V = 55.2
HEATER_W = 160.0
BOX_UA = 4.0            # W per deg C, battery box to outdoors
BOX_C = 200e3           # J per deg C, batteries plus box
BATT_T0 = 11.0          # deg C in the box at the start of the replay

# channel: (watts, subscribers). ECD watts come from the replay.
CHANNELS = {
    "CORE": (42, 0), "ECD": (None, 0), "CBRS": (354, 57), "BHA": (38, 0),
    "SEC_NE": (80, 88), "SEC_WS": (82, 71), "BHB": (24, 0), "PTP": (46, 2),
    "CAM": (31, 0), "HTR": (HEATER_W, 0),
}
BURN = [(0.0, 0.58), (2.0, 0.94), (4.0, 1.31), (6.0, 1.70), (8.0, 2.12)]  # kW, gal/h
OCV = [(0, 47.0), (2, 49.2), (5, 50.4), (10, 51.3), (20, 51.9), (30, 52.3), (50, 52.7),
       (70, 53.1), (90, 53.4), (97, 53.8), (100, 54.4)]
DT_H = 1.0 / 60.0


def interp(tab, x):
    if x <= tab[0][0]:
        return tab[0][1]
    for (x0, y0), (x1, y1) in zip(tab, tab[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return tab[-1][1]


class Plant:
    def __init__(self, tank_pct, cap_ah, modules):
        self.cap, self.modules = cap_ah, modules
        self.ah = cap_ah
        self.temp = BATT_T0
        self.gal = TANK_GAL * tank_pct / 100.0
        self.gen = "OFF"
        self.gen_min = 0
        self.uptime = 0
        self.dead = False
        self.relays = {ch: True for ch in CHANNELS if ch != "HTR"}
        self.relays["HTR"] = False
        self.v, self.load_a, self.rect_a, self.batt_a = 54.4, 15.0, 15.0, 0.0
        self.starts = 0

    @property
    def soc(self):
        return 100.0 * self.ah / self.cap

    def telemetry(self, row):
        return {
            "wall_time": row["time"], "uptime_s": self.uptime,
            "utility_ok": row["utility_ok"], "outdoor_c": row["outdoor_c"],
            "gen_state": self.gen, "gen_code": "", "gen_age_s": 4,
            "tank_pct": round(100.0 * self.gal / TANK_GAL, 1),
            "bus_v": round(self.v, 2), "load_a": round(self.load_a, 1),
            "shunt_a": round(self.batt_a, 1), "rect_a": round(self.rect_a, 1),
            "plant_age_s": 3,
            "bms_soc": round(self.soc, 1), "bms_a": round(self.batt_a, 1),
            "bms_modules": self.modules, "batt_temp_c": round(self.temp, 1),
            "bms_age_s": 6,
        }

    def advance(self, row, cmd):
        self.uptime += 60
        self.relays.update({k: bool(v) for k, v in cmd["relays"].items()})

        # generator: run contact in, about a minute of cranking, then running
        if cmd["gen_run"]:
            if self.gen == "OFF":
                self.gen, self.starts = "CRANK", self.starts + 1
            elif self.gen == "CRANK" and self.gal > 0:
                self.gen = "RUN"
            elif self.gal <= 0:
                self.gen = "CRANK"          # out of gas
        else:
            self.gen = "OFF"

        on_gen = bool(cmd["xfer_gen"]) and self.gen == "RUN"
        source = on_gen or (bool(row["utility_ok"]) and not cmd["xfer_gen"])

        watts = 0.0
        for ch, (w, _) in CHANNELS.items():
            if self.relays[ch]:
                watts += row["ecd_w"] if w is None else w
        if self.dead:
            watts = 0.0

        ocv = interp(OCV, self.soc)
        self.load_a = watts / max(self.v, 44.0)
        if source:
            taper = 200.0 if self.soc < 90 else max(0.0, (100.0 - self.soc) * 8.0)
            limit = max(0.0, min(RECT_MAX_A, float(cmd["rect_limit_a"])))
            self.rect_a = min(limit, self.load_a + taper)
            absorbing = self.rect_a < limit - 0.5 or self.soc >= 99.9
        else:
            self.rect_a, absorbing = 0.0, False
        self.batt_a = self.rect_a - self.load_a
        self.v = ABSORB_V if absorbing else min(ABSORB_V, ocv + self.batt_a * 0.011)
        self.ah += self.batt_a * DT_H * (0.99 if self.batt_a > 0 else 1.0)
        self.ah = min(self.cap, self.ah)
        if self.ah <= 0.01 * self.cap:      # pack opens, site goes dark
            self.ah, self.dead = max(self.ah, 0.0), True
        if self.dead and source and self.rect_a > 5:
            self.dead = False

        heat = HEATER_W if (self.relays["HTR"] and not self.dead) else 0.0
        heat += self.batt_a ** 2 * 0.011
        self.temp += (heat - BOX_UA * (self.temp - row["outdoor_c"])) * 60.0 / BOX_C

        kw = self.rect_a * self.v / RECT_EFF / 1000.0 if on_gen else 0.0
        if self.gen == "RUN":
            self.gen_min += 1
            self.gal = max(0.0, self.gal - interp(BURN, kw) * DT_H)
        return kw


def load_replay(path):
    with open(path, newline="") as f:
        return [{"time": r["time"], "outdoor_c": float(r["outdoor_c"]),
                 "utility_ok": r["utility_ok"] == "1", "ecd_w": float(r["ecd_w"])}
                for r in csv.DictReader(f)]


def load_controller(path):
    spec = importlib.util.spec_from_file_location("controller_under_test", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Controller


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("controller")
    ap.add_argument("--replay", default=os.path.join(here, "replay_jan2026.csv"))
    ap.add_argument("--tank", type=float, default=TANK_START)
    ap.add_argument("--cap", type=float, default=CAP_AH)
    ap.add_argument("--modules", type=int, default=MODULES)
    ap.add_argument("--out", default="run.csv")
    a = ap.parse_args()

    rows = load_replay(a.replay)
    plant = Plant(a.tank, a.cap, a.modules)
    ctl = load_controller(a.controller)(
        os.path.join(tempfile.mkdtemp(), "state.json"))

    county_down = 0
    cust_min = {ch: 0 for ch, (_, n) in CHANNELS.items() if n}
    min_soc, min_temp, max_chg = 100.0, 99.0, 0.0
    with open(a.out, "w", newline="") as f:
        w = None
        for row in rows:
            t = plant.telemetry(row)
            cmd = ctl.step(t)
            kw = plant.advance(row, cmd)
            r = plant.relays
            county = r["ECD"] and r["CORE"] and r["BHA"] and not plant.dead
            county_down += not county
            for ch in cust_min:
                if plant.dead or not (r["CORE"] and r[ch]):
                    cust_min[ch] += 1
            min_soc, min_temp = min(min_soc, plant.soc), min(min_temp, plant.temp)
            max_chg = max(max_chg, plant.batt_a)
            rec = {"time": row["time"], "outdoor_c": row["outdoor_c"],
                   "utility_ok": int(row["utility_ok"]), "gen": plant.gen,
                   "xfer_gen": int(bool(cmd["xfer_gen"])), "gen_kw": round(kw, 2),
                   "tank_pct": round(100 * plant.gal / TANK_GAL, 2),
                   "rect_limit_a": round(float(cmd["rect_limit_a"]), 1),
                   "rect_a": round(plant.rect_a, 1), "load_a": round(plant.load_a, 1),
                   "batt_a": round(plant.batt_a, 1), "bus_v": round(plant.v, 2),
                   "soc": round(plant.soc, 1), "batt_temp_c": round(plant.temp, 2),
                   "county_up": int(county)}
            rec.update({"r_" + k: int(v) for k, v in r.items()})
            rec["alarms"] = " ".join(cmd.get("alarms", []))
            if w is None:
                w = csv.DictWriter(f, fieldnames=list(rec))
                w.writeheader()
            w.writerow(rec)

    ch = sum(CHANNELS[c][1] * m for c, m in cust_min.items()) / 60.0
    used = TANK_GAL * a.tank / 100 - plant.gal
    print(f"tank {a.tank:.0f}% at start, {100*plant.gal/TANK_GAL:.1f}% at end, {used:.1f} gal used")
    print(f"generator: {plant.starts} starts, {plant.gen_min/60:.1f} h")
    print(f"battery: low {min_soc:.1f}% SoC, coldest {min_temp:.1f} C, peak charge {max_chg:.0f} A")
    print(f"county link down {county_down} min")
    print(f"customer-hours down {ch:.0f}  " +
          " ".join(f"{c}={m/60:.1f}h" for c, m in cust_min.items()))


if __name__ == "__main__":
    main()
