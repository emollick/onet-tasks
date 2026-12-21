# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-2019-07\_amendment\_2.docx

[Open the file](inputs/TR-2019-07_amendment_2.docx) · Word document, 37 KB

**COLOCATION AND EMERGENCY POWER AGREEMENT**

Amended and restated March 2, 2026. Agreement no. TR-2019-07, Amendment 2

Between Ridgecut Wireless, LLC, Chattanooga, Tennessee ("Ridgecut") and the Tri-Ridge Emergency Communications District (the "District"), for the Hogskin Gap relay site, HG-01 (the "Site").

**1. Definitions**

> 1.1 "District Equipment" means the paging and P25 repeater cabinet, its antennas and feedlines.
>
> 1.2 "District Service" means 48 V power to the District Equipment together with the network path between the District Equipment and the District's dispatch center. District Service is interrupted when either is lost for more than 30 seconds.
>
> 1.3 "Loss of Commercial Power" begins when utility power to the Site fails and ends when it has been restored and has stayed on for 30 minutes.
>
> 1.4 "Winter Season" means November 1 through March 31.

**2. Space and access**

> 2.1 Ridgecut provides one 19-inch cabinet position, one breaker on the DC panel and tower space as shown on the District's license.
>
> 2.2 The District's technicians may enter the Site at any hour. They will tell Ridgecut first unless there's an emergency.
>
> 2.3 Ridgecut will keep the road passable when it reasonably can. The parties understand that the road may be closed for several days by ice.

**3. Emergency power**

> 3.1 In the Winter Season Ridgecut will keep the Site able, at all times, to maintain District Service for at least 96 consecutive hours from a Loss of Commercial Power without anyone visiting the Site.
>
> 3.2 Ridgecut's own customers come second. Ridgecut will disconnect as much of its own equipment as is needed, in whatever order it chooses, before District Service is interrupted.
>
> 3.3 Ridgecut will not interrupt District Service to test or maintain its power system without 48 hours' notice. It will not test its power system between 6:00 and 8:00 p.m. on any day, when the District runs its nightly page test.
>
> 3.4 Ridgecut will tell the District in writing, by October 30 each year, how the 96 hours is met and anything that would prevent it.

**4. Notices during an outage**

> 4.1 Ridgecut's system will notify dispatch automatically within 15 minutes of a Loss of Commercial Power, and at once if the generator fails to start or stops on a fault.
>
> 4.2 Ridgecut's system will notify dispatch at least 8 hours before District Service is expected to be lost, so that the District can stage a portable repeater.

**5. Credits**

> 5.1 For each interruption of District Service longer than 15 minutes in the Winter Season, Ridgecut will credit one month's fee. After a second such interruption in one Winter Season the District may end this Agreement on 30 days' notice.
>
> 5.2 No credit is due where the District Equipment itself is at fault.

**6. Term and fee**

> 6.1 The term runs through February 28, 2029. The monthly fee is \$1,150, paid in advance.
>
> 6.2 Each party carries general liability insurance of at least \$1,000,000 for each occurrence.

[TABLE]

## ardent\_AC-48100\_manual\_ch5-7.pdf

[Open the file](inputs/ardent_AC-48100_manual_ch5-7.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ardent Cell AC-48100  Installation and Operation
Ardent Cell, doc 48100-IOM rev F, chapters 5 to 7
Page 21
5 Charging and discharging
5.1 Ratings, per module at 25 °C
Item
Value
Nominal voltage / capacity
51.2 V (16 cells in series) / 100 Ah
Charge voltage
55.2 V. No float stage is needed. Holding at 55.2 V is permitted
Maximum continuous discharge
100 A
Minimum discharge voltage
44.8 V. The module opens its discharge path at 43.2 V or at 2.70 V on any cell
Internal resistance
Less than 45 mΩ
Modules in parallel
Up to 8, same age and firmware
5.2 Charge current limit by cell temperature (Table 4)
Use the coldest cell reported. C is the nameplate capacity of the modules on line: 0.1C is 10 A for one module.
Coldest cell
Maximum charge current
Below 0 °C
0. Do not charge
0 to below 5 °C
0.1C
5 to below 15 °C
0.2C
15 to 45 °C
0.5C
Above 45 °C
0. Do not charge
The battery management system protects the module against immediate hazard only. It opens the charge path at -10
°C and at 55 °C. It does not enforce Table 4. Charging in excess of Table 4 causes permanent loss of capacity, is
not reported as a fault, and is excluded from warranty.
Discharge is permitted from -20 °C to 55 °C. At 0 °C expect about 92% of the capacity available at 25 °C, at -10 °C
about 80%.
5.3 State of charge by voltage
Open-circuit voltage changes by less than 1.5 V between 20% and 90%. Table 5 is for a module at rest for two hours
or more at 25 °C.
State of charge
100%
90%
70%
50%
30%
20%
10%
5%
Rest voltage, V
54.4
53.4
53.1
52.7
52.3
51.9
51.3
50.4

--- page 2 of 2 ---
Ardent Cell AC-48100  Installation and Operation
Ardent Cell, doc 48100-IOM rev F, chapters 5 to 7
Page 22
6 Module communications
6.1 Registers read by most plant controllers
Register
Content
Scale
Remarks
0x0010
Module voltage
0.01 V
0x0011
Module current
0.1 A, signed
Positive is charge. See 6.3
0x0012
State of charge
0.1%
See 6.3
0x0013
State of health
1%
Updated at full charge after a discharge below 20%
0x0015
Coldest cell
0.1 °C, signed
0x0016
Warmest cell
0.1 °C, signed
0x001A
Status bits
-
Bit 0 charge path open, bit 1 discharge path open, bit 4
balancing
0x0030
Cycle count
1
6.2 Bus
RS-485, 9600 8N1, address by rotary switch. Terminate at both ends. Poll no faster than once a second per module.
A module that is switched off or removed does not answer. The others are not affected.
6.3 Current measurement and state of charge
Module current is measured on an internal shunt of ±200 A range. To avoid accumulating offset during storage, a
reading of less than 2.0 A in either direction is reported as zero and is not counted toward state of charge. State of
charge is set to 100% when the module has been held at 55.2 V and current has fallen below 2 A, and to 3% when
any cell falls below 3.00 V at rest or 2.80 V under load.
Calendar self-discharge is under 3% a month.
7 Maintenance
Check torque on the bus terminals yearly (8 N·m). Bring every module to full charge at least once every 60 days.
Where capacity must be known, discharge from 100% at a constant 0.2C to 48.0 V and record ampere-hours.
Replace a module below 70%.
Modules of different capacity may remain in parallel provided they are the same model. Available capacity of the bank
is the sum of the modules. The weakest module should not be more than 15 points below the strongest.
7.1 Returning a module
Switch the module off, remove the comms lead, then positive, then negative. Move the terminator if the removed
module was last on the bus. Set the remaining modules to consecutive addresses.
```

## bench.py

[Open the file](inputs/bench.py) · Python code, 9 KB

```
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
```

## brannock\_BG8\_manual\_ch4-7.pdf

[Open the file](inputs/brannock_BG8_manual_ch4-7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Brannock BG8 LP standby generator  Owner's Manual
Brannock Power, BG8-OM 11/22, chapters 4 to 7
Page 14
4 Remote start and operation
4.1 Two-wire start
Closing the RUN contact starts the engine. Opening it stops the engine at once. The BG8 control does not time
warm-up or cool-down in two-wire mode. The external control must do both and must operate the load contactor.
Cranking. The control cranks for 15 s, rests 15 s and repeats, three cranks in all. If the engine has not started it shuts
down on E02.
Warm-up. Run unloaded for at least 3 minutes before applying load, 5 minutes below 0 °C.
Cool-down. Remove load and run 5 minutes before stopping.
Clearing a fault. Open the RUN contact for 2 minutes. The fault clears and the engine may be started again. Let the
starter cool 10 minutes between start sequences. After three failed sequences, stop and find the cause. A fourth will
usually flatten the cranking battery.
4.2 Loading
The engine tolerates light load for short periods. Avoid running for more than an hour at a time below 25% of rated
output, which fouls plugs and dilutes oil. Frequent short runs are harder on the engine than fewer long ones: plan on
at least 30 minutes loaded per start.
4.3 Exercise
If the built-in exerciser is disabled, start the engine and run it for 15 minutes at least every 7 days. Any run of 15
minutes or more counts.
5 Fuel
Load
Electrical output
Propane, gal/h
No load
0 kW
0.58
25%
2 kW
0.94
50%
4 kW
1.31
75%
6 kW
1.70
100%
8 kW
2.12
Liquid gallons of HD-5 propane, vapor withdrawal. Supply pressure at the unit 10 to 14 in. w.c. at all loads. Derate
output 3.5% for each 1,000 ft above 1,000 ft.

--- page 2 of 2 ---
Brannock BG8 LP standby generator  Owner's Manual
Brannock Power, BG8-OM 11/22, chapters 4 to 7
Page 15
6 Shutdown codes
Code
Condition
Likely causes
E01
Low oil pressure
Oil level, sender
E02
Overcrank, engine did not start
No fuel, weak cranking battery, spark, choke plate stuck
E04
Overspeed, above 4,200 rpm
Governor linkage, sudden loss of load
E06
High oil temperature
Blocked cooling air, high ambient
E09
Low cranking battery
Charger, battery age, cold
E11
Under-voltage
Regulator, winding, brush
E13
Underspeed, below 3,400 rpm for 10 s under
load
Overload. Low fuel pressure. Blocked air filter. Fouled plugs.
Governor
E15
Loss of speed signal
Magnetic pickup, wiring
7 Service schedule
Interval
Work
Monthly
Look for leaks, nests, damaged wiring. Check oil level
Every 100 h or yearly
Oil and filter, inspect air filter, inspect plugs
Every 250 h
Replace plugs and air filter, check valve clearance (cold, 0.004 in.)
Every 2 years
Replace cranking battery, inspect regulator vent and sediment trap
Cranking battery: group 26R, 540 CCA. Oil: SAE 5W-30 synthetic below 5 °C.
```

## current\_controller.py

[Open the file](inputs/current_controller.py) · Python code, 1 KB

```
"""
hogskin controller, what is running up there today
LW / KO  first version 2019 for the AGM bank, ported to the new dicts Sept 2026

Start the generator when the bus is low, stop when it is full.
"""
START_V = 50.6      # was 47.0 on the AGMs, raised when the lithium went in
STOP_V = 55.1
SHED_V = 49.6       # drop CBRS
HTR_ON_C = 2.0
HTR_OFF_C = 6.0


class Controller:
    def __init__(self, state_path):
        self.run = False
        self.shed = False
        self.htr = False

    def step(self, t):
        v = t["bus_v"]
        if t["utility_ok"]:
            self.run = False
            self.shed = False
        else:
            if v < START_V:
                self.run = True
            if v >= STOP_V and t["rect_a"] < 30:
                self.run = False
            if v < SHED_V:
                self.shed = True

        if t["batt_temp_c"] < HTR_ON_C:
            self.htr = True
        if t["batt_temp_c"] > HTR_OFF_C:
            self.htr = False

        return {
            "gen_run": self.run,
            "xfer_gen": self.run and not t["utility_ok"],
            "rect_limit_a": 100,
            "relays": {
                "CORE": True, "ECD": True, "CBRS": not self.shed, "BHA": True,
                "SEC_NE": True, "SEC_WS": True, "BHB": True, "PTP": True,
                "CAM": True, "HTR": self.htr,
            },
            "alarms": ["ON_BATTERY"] if not t["utility_ok"] else [],
        }
```

## hogskin\_site\_book.xlsx

[Open the file](inputs/hogskin_site_book.xlsx) · Excel workbook, 20 KB

**Sheet: Site**

| HG-01 Hogskin Gap relay site |   |   |
|---|---|---|
| Site book. Keep it current. Last full walk-through LW 2025-11-06 |   |   |
| Item | Detail | Notes |
| Location | Hogskin Gap, Walden's Ridge, 2,010 ft | Locked gate at the county road, then 3.1 mi of gravel. North-facing, holds ice |
| Structure | 120 ft guyed tower, 8x10 equipment shelter, battery box and generator on outside pads |   |
| Utility | 120/240 V single phase, end of a 6.4 mi radial feeder | Transfer contactor on the rectifier input, operated by xfer\_gen, interlocked |
| DC plant | 48 V nominal bus, 2 x 50 A rectifiers, 92% efficient | Input is utility, or the generator when xfer\_gen is on |
| Battery | Ardent Cell AC-48100, 4 x 100 Ah in parallel, installed 2023-06 | In the insulated outdoor box with a 160 W heater pad. 404 Ah at commissioning test |
| Generator | Brannock BG8 LP, 8 kW, two-wire start | Built-in exerciser turned off 2023-06 so it doesn't fight the controller |
| Propane | 120 gal vertical tank, single, owned by us | Gauge reads percent of water capacity. Remote monitor on it belongs to the gas company |
| Controller | Pi 4 on the CORE breaker, 10-relay board, Modbus gateway | supervisor.py calls the controller every 60 s |
| Tenant | Tri-Ridge Emergency Communications District | VHF paging and P25 repeater, audio and control over our IP link to dispatch |
| Land | Leased. Landowner lives 900 ft below the pad | Generator testing Mon-Sat 9 to 5 only. Outage running is exempt |

**Sheet: DC panel**

| 48 V DC distribution panel |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev 2025-11-06 LW. All ten relays are normally-open contacts, energize to close |   |   |   |   |   |
| CH | Name in code | Breaker A | Label on panel | Typical W | Feeds |
| 1 | CORE | 5 | CORE | 42 | Router, SW-1, Pi, Modbus gateway |
| 2 | ECD | 15 | COUNTY REPEATER | 88 idle, 310 keyed, about 130 average | Tri-Ridge repeater cabinet. Do not open without calling dispatch |
| 3 | CBRS | 15 | CBRS A/B/C | 354 | Three CBRS base radios |
| 4 | BHA | 5 | BH-A INJ | 38 | Injector for BH-A, licensed 11 GHz backhaul to downtown |
| 5 | SEC\_NE | 5 | SW-3 N/E | 80 | SW-3 and what it powers |
| 6 | SEC\_WS | 5 | SW-2 W/S | 82 | SW-2 and what it powers |
| 7 | BHB | 5 | BH-B INJ | 24 | Injector for BH-B, 5 GHz backup backhaul |
| 8 | PTP | 5 | 60G BIZ | 46 | 60 GHz business link |
| 9 | CAM | 5 | CAM/LIGHT/FAN | 31 | Gate and pad cameras, shelter light, stir fan |
| 10 | HTR | 10 | BATT HTR | 160 | Battery box heater pad. Pad has its own cut-out at 25 C |

**Sheet: Switch ports**

| Switch port map |   |   |   |   |   |
|---|---|---|---|---|---|
| Update when you move a cable, please. KO |   |   |   |   |   |
| Switch | Port | Connected to | Power out | Last changed | Notes |
| SW-1 | 1 | Router LAN | - | 2025-03-11 |   |
| SW-1 | 2 | ECD repeater control/audio (VLAN 40) | - | 2025-03-11 | County's demarc is the patch panel, port 2 |
| SW-1 | 3 | Pi | - | 2025-03-11 |   |
| SW-1 | 4 | Modbus gateway | - | 2025-03-11 |   |
| SW-1 | 5 | CBRS A | - | 2025-03-11 |   |
| SW-1 | 6 | CBRS B | - | 2025-03-11 |   |
| SW-1 | 7 | CBRS C | - | 2025-03-11 |   |
| SW-1 | 8 | BH-B, data side of injector | - | 2025-03-11 | Path to Dunlap Road water tank. Far end runs on a battery there, about 6 h, no generator |
| SW-1 | 9 | 60G BIZ | - | 2025-08-02 |   |
| SW-1 | 10 | Uplink to SW-2 | - | 2025-03-11 |   |
| SW-1 | 11 | Uplink to SW-3 | - | 2025-03-11 |   |
| SW-1 | 12 | open | - | 2026-03-19 |   |
| SW-2 | 1 | SEC-W radio | 48 V PoE | 2025-03-11 |   |
| SW-2 | 2 | SEC-S radio | 48 V PoE | 2025-03-11 |   |
| SW-2 | 3 | open | off | 2025-03-11 |   |
| SW-2 | 4 | open | off | 2025-03-11 |   |
| SW-2 | 5 | open | off | 2025-03-11 |   |
| SW-2 | 6 | Uplink to SW-1 | - | 2025-03-11 |   |
| SW-2 | 7 | open | off | 2025-03-11 |   |
| SW-2 | 8 | BH-A | 48 V PoE+ | 2026-03-19 | KO, ticket 2217 |
| SW-3 | 1 | SEC-N radio | 48 V PoE | 2025-03-11 |   |
| SW-3 | 2 | SEC-E radio | 48 V PoE | 2025-03-11 |   |
| SW-3 | 3 | open | off | 2025-03-11 |   |
| SW-3 | 4 | open | off | 2025-03-11 |   |
| SW-3 | 5 | open | off | 2025-03-11 |   |
| SW-3 | 6 | Uplink to SW-1 | - | 2025-03-11 |   |
| SW-3 | 7 | Gate camera | 48 V PoE | 2025-11-06 |   |
| SW-3 | 8 | open | off | 2025-03-11 |   |

**Sheet: IO**

| Controller inputs and outputs |   |   |   |   |
|---|---|---|---|---|
| Matches supervisor.py as of 2026-09-21. KO |   |   |   |   |
| Dir | Field | Units | Comes from / goes to | Notes |
| in | wall\_time | text, local | Pi system clock | No clock battery on the Pi. On boot it comes up at the last hourly save until NTP answers, and NTP is across the backhaul |
| in | uptime\_s | s | Pi | Starts at 0 on every boot |
| in | utility\_ok | bool | Phase monitor, direct input |   |
| in | outdoor\_c | deg C | Probe on north wall, direct input |   |
| in | gen\_state | text | Generator, Modbus | OFF, CRANK, RUN or FAULT |
| in | gen\_code | text | Generator, Modbus | Code from the generator manual, empty if none |
| in | gen\_age\_s | s | Gateway | Seconds since the generator last answered a poll |
| in | tank\_pct | % | Float gauge, direct input | +/- 1 |
| in | bus\_v | V | DC plant monitor, Modbus |   |
| in | load\_a | A | DC plant monitor, Modbus | All ten channels together |
| in | shunt\_a | A | DC plant monitor, Modbus | Shunt on the battery bus bar. + is charging. Good to 0.1 A |
| in | rect\_a | A | DC plant monitor, Modbus | Both rectifiers together |
| in | plant\_age\_s | s | Gateway | Seconds since the DC plant monitor last answered |
| in | bms\_soc | % | Battery, Modbus | Average of the modules that answer |
| in | bms\_a | A | Battery, Modbus | Sum of the modules. + is charging |
| in | bms\_modules | count | Battery, Modbus | Modules on line |
| in | batt\_temp\_c | deg C | Battery, Modbus | Coldest cell |
| in | bms\_age\_s | s | Gateway | Seconds since the battery last answered. Gateway keeps handing out the last good values in the meantime, same for the other two |
| out | gen\_run | bool | Relay to the two-wire start | True closes the run contact |
| out | xfer\_gen | bool | Relay to the transfer contactor | True puts the rectifier input on the generator, False on utility |
| out | rect\_limit\_a | A, 0 to 100 | DC plant monitor, Modbus | Ceiling on total rectifier output. Works on utility or generator. Plant monitor keeps the last value it was given |
| out | relays | dict of bool | Relay board | One entry for each name on the DC panel tab |
| out | alarms | list of text | Texts to the on-call phone, and dispatch for the first four | ON\_BATTERY, GEN\_FAIL, ECD\_RUNTIME\_LOW, LOAD\_SHED, FUEL\_LOW, SENSOR\_FAULT, CTRL\_FAULT |
| note | step() |   | supervisor.py | If step() throws or takes over 5 s the supervisor exits and the watchdog reboots the Pi, about 40 s. The relay board drops out while that happens |
| note | state\_path |   | supervisor.py | /var/lib/hogskin/state.json, on the SSD, survives a reboot. We don't use it today |

**Sheet: Customers**

| Customers served from HG-01 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Billing export 2026-10-02, CS |   |   |   |   |   |   |
| Account | Sector | Type | Service address | Plan | Add-on | Notes |
| RW-10406 | CBRS | Res | 3334 Dunlap Rd | Ridge 25 |   |   |
| RW-10415 | CBRS | Res | 3095 Henson Bluff Dr | Ridge 25 | voice |   |
| RW-10419 | CBRS | Res | 804 Fishtrap Rd | Ridge 50 |   |   |
| RW-10423 | CBRS | Res | 4614 Fishtrap Rd | Ridge 25 | voice |   |
| RW-10425 | CBRS | Res | 4875 Hogskin Gap Rd | Ridge 100 | voice |   |
| RW-10432 | CBRS | Res | 1911 Hogskin Gap Rd | Ridge 100 |   |   |
| RW-10437 | CBRS | Res | 1281 Twin Sinks Rd | Ridge 25 | voice |   |
| RW-10442 | CBRS | Res | 1580 Stillhouse Ln | Ridge 100 | voice |   |
| RW-10446 | CBRS | Res | 898 Twin Sinks Rd | Ridge 100 |   |   |
| RW-10447 | CBRS | Biz | 1787 Cedar Glade Ln | Ridge 100 | voice |   |
| RW-10454 | CBRS | Res | 3914 Henson Bluff Dr | Ridge 50 |   |   |
| RW-10459 | CBRS | Gov | 1572 Mowbray Spur | Ridge 100 |   | Hogskin Gap VFD station 2. Hall wifi, and the alerting tablet. Pagers are on the county VHF, not us |
| RW-10464 | CBRS | Res | 4155 Barker Camp Rd | Ridge 100 |   |   |
| RW-10469 | CBRS | Biz | 699 Stillhouse Ln | Ridge 100 |   |   |
| RW-10472 | CBRS | Res | 1345 Cedar Glade Ln | Ridge 50 |   |   |
| RW-10474 | CBRS | Res | 4794 Barker Camp Rd | Ridge 50 |   |   |
| RW-10482 | CBRS | Biz | 3837 Stillhouse Ln | Ridge 25 |   |   |
| RW-10490 | CBRS | Res | 597 Mowbray Spur | Ridge 100 |   |   |
| RW-10498 | CBRS | Res | 3260 Dunlap Rd | Ridge 50 |   |   |
| RW-10506 | CBRS | Res | 1476 Henson Bluff Dr | Ridge 25 |   |   |
| RW-10507 | CBRS | Res | 2454 Old Coal Incline Rd | Ridge 100 |   |   |
| RW-10514 | CBRS | Res | 4167 Stillhouse Ln | Ridge 25 |   |   |
| RW-10521 | CBRS | Res | 2376 Old Coal Incline Rd | Ridge 50 | voice |   |
| RW-10526 | CBRS | Res | 3039 Dunlap Rd | Ridge 50 |   |   |
| RW-10529 | CBRS | Res | 1543 Old Coal Incline Rd | Ridge 25 |   |   |
| RW-10530 | CBRS | Res | 1593 Laurel Branch Rd | Ridge 50 |   |   |
| RW-10533 | CBRS | Res | 4479 Barker Camp Rd | Ridge 100 | voice |   |
| RW-10539 | CBRS | Res | 4322 Henson Bluff Dr | Ridge 100 |   |   |
| RW-10547 | CBRS | Res | 3314 Fishtrap Rd | Ridge 50 |   |   |
| RW-10549 | CBRS | Res | 3380 Hogskin Gap Rd | Ridge 25 |   |   |
| RW-10553 | CBRS | Res | 1429 Stillhouse Ln | Ridge 50 | voice | Home oxygen, has her own generator. Call first if down more than a day |
| RW-10554 | CBRS | Res | 101 Henson Bluff Dr | Ridge 25 | voice |   |
| RW-10556 | CBRS | Res | 308 Stillhouse Ln | Ridge 25 | voice |   |
| RW-10563 | CBRS | Res | 2166 Barker Camp Rd | Ridge 100 |   |   |
| RW-10571 | CBRS | Res | 1044 Cedar Glade Ln | Ridge 50 |   |   |
| RW-10579 | CBRS | Res | 803 Old Coal Incline Rd | Ridge 25 |   |   |
| RW-10584 | CBRS | Res | 1422 Twin Sinks Rd | Ridge 25 |   |   |
| RW-10593 | CBRS | Res | 1300 Mowbray Spur | Ridge 100 |   |   |
| RW-10602 | CBRS | Res | 845 Mowbray Spur | Ridge 50 | voice |   |
| RW-10608 | CBRS | Res | 3013 Pickett Cove Rd | Ridge 100 | voice |   |
| RW-10617 | CBRS | Res | 1927 Henson Bluff Dr | Ridge 25 |   |   |
| RW-10624 | CBRS | Res | 1737 Twin Sinks Rd | Ridge 50 |   |   |
| RW-10625 | CBRS | Res | 2388 Cedar Glade Ln | Ridge 50 |   |   |
| RW-10631 | CBRS | Res | 2963 Barker Camp Rd | Ridge 25 |   |   |
| RW-10633 | CBRS | Res | 3950 Pickett Cove Rd | Ridge 50 |   |   |
| RW-10641 | CBRS | Biz | 115 Cedar Glade Ln | Ridge 100 |   |   |
| RW-10643 | CBRS | Res | 3282 Mowbray Spur | Ridge 25 |   |   |
| RW-10646 | CBRS | Res | 2823 Stillhouse Ln | Ridge 100 |   |   |
| RW-10654 | CBRS | Res | 795 Mowbray Spur | Ridge 25 |   |   |
| RW-10657 | CBRS | Res | 1338 Henson Bluff Dr | Ridge 50 |   |   |
| RW-10665 | CBRS | Res | 1377 Twin Sinks Rd | Ridge 100 |   |   |
| RW-10666 | CBRS | Res | 941 Twin Sinks Rd | Ridge 100 |   |   |
| RW-10673 | CBRS | Res | 1828 Hogskin Gap Rd | Ridge 50 |   |   |
| RW-10678 | CBRS | Res | 2070 Henson Bluff Dr | Ridge 50 |   |   |
| RW-10687 | CBRS | Res | 1173 Hogskin Gap Rd | Ridge 100 |   |   |
| RW-10695 | CBRS | Biz | 4333 Fishtrap Rd | Ridge 100 |   |   |
| RW-10704 | CBRS | Res | 4388 Twin Sinks Rd | Ridge 25 |   |   |

… (161 more rows in the original file)

## hogskin\_site\_log.csv

[Open the file](inputs/hogskin_site_log.csv) · CSV table, 9 KB

| when | who | ticket | entry |
|---|---|---|---|
| 2024-11-04 10:15 | LW |   | Winter check. Tank 74%, oil ok, plugs ok. Moved exercise to Tuesday mornings, 10:00, landowner asked |
| 2024-11-14 08:37 | KO |   | Monthly config backup |
| 2024-11-19 13:30 | KO | 1988 | SEC-S radio firmware 5.3.1 to 5.4.0, 4 min down |
| 2024-11-23 11:17 | KO |   | Radio firmware, SEC-W, 3 min down |
| 2024-11-24 04:13 | KO |   | Outage over, 82 min. Battery carried it |
| 2024-12-03 09:40 | LW |   | Gate chain cut, replaced. Two new keys, one to the county |
| 2024-12-04 09:05 | KO |   | SEC-W customer slow, retuned channel, fine now |
| 2024-12-14 08:13 | KO |   | CBRS C restarted, sync lost |
| 2024-12-20 11:47 | KO |   | Pi update, controller stopped 2 min |
| 2024-12-28 13:36 | CS |   | Landowner called, gate left open. Closed it |
| 2025-01-08 15:43 | KO |   | Pi update, controller stopped 2 min |
| 2025-01-10 16:20 | KO | 2004 | Short outage, 38 min. Battery carried it. Nobody noticed |
| 2025-01-17 16:12 | CS |   | Landowner called, gate left open. Closed it |
| 2025-01-21 08:50 | LW |   | Ice on the gravel above the second switchback, turned around. Will try Friday |
| 2025-01-27 17:17 | KO |   | SEC-S customer slow, retuned channel, fine now |
| 2025-02-01 12:34 | KO |   | CBRS B restarted, sync lost |
| 2025-02-08 10:06 | CS |   | Disconnect, moved away, SEC-N |
| 2025-02-11 11:05 | SB | 2021 | Climbed. SEC-W bracket retorqued, BH-B dish realigned, -58 both ways |
| 2025-02-15 16:09 | KO |   | CBRS B restarted, sync lost |
| 2025-02-26 08:40 | KO |   | SEC-W customer slow, retuned channel, fine now |
| 2025-03-04 10:16 | LW |   | Exercise ran, no issues |
| 2025-03-11 15:45 | KO |   | Mapped every switch port while I was up here. It's in the site book |
| 2025-03-15 13:01 | KO |   | Monthly config backup |
| 2025-03-19 12:29 | KO |   | Monthly config backup |
| 2025-03-26 09:35 | KO |   | Monthly config backup |
| 2025-03-26 12:35 | KO |   | Outage over, 305 min. Battery carried it |
| 2025-04-02 10:30 | LW |   | Generator annual: oil, filter, air filter. 212 h |
| 2025-04-10 14:10 | KO |   | Monthly config backup |
| 2025-04-26 14:04 | KO |   | Pi update, controller stopped 2 min |
| 2025-05-06 10:20 | LW |   | Exercise ran, oil ok |
| 2025-05-08 14:10 | KO | 2059 | CBRS B high temp alarm, cleared itself |
| 2025-05-10 10:21 | CS |   | Landowner called, gate left open. Closed it |
| 2025-05-15 16:44 | KO |   | CBRS A restarted, sync lost |
| 2025-05-26 08:21 | CS |   | Disconnect, moved away, SEC-W |
| 2025-06-05 08:11 | CS |   | New install off SEC-W, 80 Mbps at the house |
| 2025-06-10 10:20 | LW |   | Exercise ran, oil ok |
| 2025-06-16 16:19 | KO |   | RS-485 timeout on battery, 4 min, cleared |
| 2025-06-17 09:20 | LW |   | Mowed pad and path. Wasps in the generator louver, sprayed |
| 2025-06-20 14:49 | LW |   | Dropped off filter and oil, all quiet |
| 2025-06-30 13:26 | CS |   | Disconnect, moved away, SEC-S |
| 2025-07-09 14:02 | KO |   | Radio firmware, SEC-W, 3 min down |
| 2025-07-17 12:44 | KO |   | RS-485 timeout on battery, 4 min, cleared |
| 2025-07-25 16:23 | KO |   | Radio firmware, SEC-N, 3 min down |
| 2025-07-30 17:49 | CS |   | Disconnect, moved away, SEC-W |
| 2025-08-02 12:00 | KO | 2102 | 60 GHz link up for clinic and stone yard |
| 2025-08-07 11:48 | KO |   | Monthly config backup |
| 2025-08-12 10:19 | LW |   | Exercise ran, oil ok |
| 2025-08-23 14:39 | KO |   | RS-485 timeout on battery, 4 min, cleared |
| 2025-08-29 09:58 | KO |   | SEC-E customer slow, retuned channel, fine now |
| 2025-09-04 15:57 | CS |   | Disconnect, moved away, SEC-S |
| 2025-09-08 17:06 | KO |   | Pi update, controller stopped 2 min |
| 2025-09-15 13:15 | LW |   | County radio tech on site for yearly PM, 2 h. I stayed with him |
| 2025-09-17 10:54 | KO |   | Monthly config backup |
| 2025-09-26 11:34 | KO |   | Pi update, controller stopped 2 min |
| 2025-09-29 08:13 | KO |   | Outage over, 88 min. Battery carried it |
| 2025-10-03 12:29 | KO |   | RS-485 timeout on battery, 4 min, cleared |
| 2025-10-11 15:25 | KO |   | SEC-S customer slow, retuned channel, fine now |
| 2025-10-17 13:26 | CS |   | New install off SEC-W, 31 Mbps at the house |
| 2025-10-30 22:55 | KO |   | Outage over, 499 min. Battery carried it |

… (74 more rows in the original file)

## hogskin\_telemetry\_jan24-29.csv

[Open the file](inputs/hogskin_telemetry_jan24-29.csv) · CSV table, 108 KB

| wall\_time | uptime\_s | utility\_ok | outdoor\_c | gen\_state | gen\_code | tank\_pct | bus\_v | load\_a | shunt\_a | rect\_a | bms\_soc | bms\_a | bms\_modules | batt\_temp\_c | bms\_age\_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-24 18:00 | 1914900 | 1 | -0.3 | OFF |   | 42.0 | 55.2 | 15.3 | 0.0 | 15.3 | 100 | 0.0 | 4 | 7.3 | 6 |
| 2026-01-24 18:05 | 1915200 | 1 | -0.4 | OFF |   | 42.0 | 55.2 | 15.8 | 0.0 | 15.8 | 100 | 0.0 | 4 | 7.2 | 6 |
| 2026-01-24 18:10 | 1915500 | 1 | -0.5 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 7.2 | 6 |
| 2026-01-24 18:15 | 1915800 | 1 | -0.6 | OFF |   | 42.0 | 55.2 | 14.5 | 0.0 | 14.5 | 100 | 0.0 | 4 | 7.1 | 6 |
| 2026-01-24 18:20 | 1916100 | 1 | -0.5 | OFF |   | 42.0 | 55.2 | 14.6 | 0.0 | 14.6 | 100 | 0.0 | 4 | 7.1 | 6 |
| 2026-01-24 18:25 | 1916400 | 1 | -0.5 | OFF |   | 42.0 | 55.2 | 15.3 | 0.0 | 15.3 | 100 | 0.0 | 4 | 7.1 | 6 |
| 2026-01-24 18:30 | 1916700 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 15.9 | 0.0 | 15.9 | 100 | 0.0 | 4 | 7.0 | 6 |
| 2026-01-24 18:35 | 1917000 | 1 | -0.5 | OFF |   | 42.0 | 55.2 | 16.2 | 0.0 | 16.2 | 100 | 0.0 | 4 | 7.0 | 6 |
| 2026-01-24 18:40 | 1917300 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 15.4 | 0.0 | 15.4 | 100 | 0.0 | 4 | 6.9 | 6 |
| 2026-01-24 18:45 | 1917600 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 6.9 | 6 |
| 2026-01-24 18:50 | 1917900 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 14.6 | 0.0 | 14.6 | 100 | 0.0 | 4 | 6.8 | 6 |
| 2026-01-24 18:55 | 1918200 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 6.8 | 6 |
| 2026-01-24 19:00 | 1918500 | 1 | -0.6 | OFF |   | 42.0 | 55.2 | 14.6 | 0.0 | 14.6 | 100 | 0.0 | 4 | 6.7 | 6 |
| 2026-01-24 19:05 | 1918800 | 1 | -0.7 | OFF |   | 42.0 | 55.2 | 14.5 | 0.0 | 14.5 | 100 | 0.0 | 4 | 6.7 | 6 |
| 2026-01-24 19:10 | 1919100 | 1 | -0.8 | OFF |   | 42.0 | 55.2 | 14.3 | 0.0 | 14.3 | 100 | 0.0 | 4 | 6.6 | 6 |
| 2026-01-24 19:15 | 1919400 | 1 | -0.9 | OFF |   | 42.0 | 55.2 | 14.5 | 0.0 | 14.5 | 100 | 0.0 | 4 | 6.6 | 6 |
| 2026-01-24 19:20 | 1919700 | 1 | -0.9 | OFF |   | 42.0 | 55.2 | 14.3 | 0.0 | 14.3 | 100 | 0.0 | 4 | 6.6 | 6 |
| 2026-01-24 19:25 | 1920000 | 1 | -1.0 | OFF |   | 42.0 | 55.2 | 14.3 | 0.0 | 14.3 | 100 | 0.0 | 4 | 6.5 | 6 |
| 2026-01-24 19:30 | 1920300 | 1 | -0.9 | OFF |   | 42.0 | 55.2 | 15.8 | 0.0 | 15.8 | 100 | 0.0 | 4 | 6.5 | 6 |
| 2026-01-24 19:35 | 1920600 | 1 | -1.1 | OFF |   | 42.0 | 55.2 | 14.4 | 0.0 | 14.4 | 100 | 0.0 | 4 | 6.4 | 6 |
| 2026-01-24 19:40 | 1920900 | 1 | -0.9 | OFF |   | 42.0 | 55.2 | 16.1 | 0.0 | 16.1 | 100 | 0.0 | 4 | 6.4 | 6 |
| 2026-01-24 19:45 | 1921200 | 1 | -1.0 | OFF |   | 42.0 | 55.2 | 14.2 | 0.0 | 14.2 | 100 | 0.0 | 4 | 6.3 | 6 |
| 2026-01-24 19:50 | 1921500 | 1 | -1.0 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 6.3 | 6 |
| 2026-01-24 19:55 | 1921800 | 1 | -1.1 | OFF |   | 42.0 | 55.2 | 15.6 | 0.0 | 15.6 | 100 | 0.0 | 4 | 6.2 | 6 |
| 2026-01-24 20:00 | 1922100 | 1 | -1.1 | OFF |   | 42.0 | 55.2 | 15.3 | 0.0 | 15.3 | 100 | 0.0 | 4 | 6.2 | 6 |
| 2026-01-24 20:05 | 1922400 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 15.4 | 0.0 | 15.4 | 100 | 0.0 | 4 | 6.2 | 6 |
| 2026-01-24 20:10 | 1922700 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 14.4 | 0.0 | 14.4 | 100 | 0.0 | 4 | 6.1 | 6 |
| 2026-01-24 20:15 | 1923000 | 1 | -1.3 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 6.1 | 6 |
| 2026-01-24 20:20 | 1923300 | 1 | -1.3 | OFF |   | 42.0 | 55.2 | 14.9 | 0.0 | 14.9 | 100 | 0.0 | 4 | 6.0 | 6 |
| 2026-01-24 20:25 | 1923600 | 1 | -1.3 | OFF |   | 42.0 | 55.2 | 15.4 | 0.0 | 15.4 | 100 | 0.0 | 4 | 6.0 | 6 |
| 2026-01-24 20:30 | 1923900 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 14.5 | 0.0 | 14.5 | 100 | 0.0 | 4 | 5.9 | 6 |
| 2026-01-24 20:35 | 1924200 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 16.3 | 0.0 | 16.3 | 100 | 0.0 | 4 | 5.9 | 6 |
| 2026-01-24 20:40 | 1924500 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 14.7 | 0.0 | 14.7 | 100 | 0.0 | 4 | 5.9 | 6 |
| 2026-01-24 20:45 | 1924800 | 1 | -1.2 | OFF |   | 42.0 | 55.2 | 14.6 | 0.0 | 14.6 | 100 | 0.0 | 4 | 5.8 | 6 |
| 2026-01-24 20:50 | 1925100 | 1 | -1.4 | OFF |   | 42.0 | 55.2 | 15.5 | 0.0 | 15.5 | 100 | 0.0 | 4 | 5.8 | 6 |
| 2026-01-24 20:55 | 1925400 | 1 | -1.5 | OFF |   | 42.0 | 55.2 | 15.1 | 0.0 | 15.1 | 100 | 0.0 | 4 | 5.7 | 6 |
| 2026-01-24 21:00 | 1925700 | 1 | -1.6 | OFF |   | 42.0 | 55.2 | 15.3 | 0.0 | 15.3 | 100 | 0.0 | 4 | 5.7 | 6 |
| 2026-01-24 21:05 | 1926000 | 1 | -1.5 | OFF |   | 42.0 | 55.2 | 15.4 | 0.0 | 15.4 | 100 | 0.0 | 4 | 5.6 | 6 |
| 2026-01-24 21:10 | 1926300 | 1 | -1.7 | OFF |   | 42.0 | 55.2 | 17.2 | 0.0 | 17.2 | 100 | 0.0 | 4 | 5.6 | 6 |
| 2026-01-24 21:15 | 1926600 | 1 | -1.7 | OFF |   | 42.0 | 55.2 | 14.3 | 0.0 | 14.3 | 100 | 0.0 | 4 | 5.6 | 6 |
| 2026-01-24 21:20 | 1926900 | 1 | -1.7 | OFF |   | 42.0 | 55.2 | 15.0 | 0.0 | 15.0 | 100 | 0.0 | 4 | 5.5 | 6 |
| 2026-01-24 21:24 | 1927140 | 0 | -1.8 | OFF |   | 42.0 | 54.23 | 15.2 | -15.2 | 0.0 | 99.9 | -15.2 | 4 | 5.5 | 6 |
| 2026-01-24 21:25 | 1927200 | 0 | -1.7 | OFF |   | 42.0 | 54.22 | 14.9 | -14.9 | 0.0 | 99.9 | -14.9 | 4 | 5.5 | 6 |
| 2026-01-24 21:27 | 1927320 | 1 | -1.8 | OFF |   | 42.0 | 55.2 | 15.8 | 1.5 | 17.4 | 100 | 0.0 | 4 | 5.5 | 6 |
| 2026-01-24 21:30 | 1927500 | 1 | -1.7 | OFF |   | 42.0 | 55.2 | 14.3 | 1.4 | 15.6 | 100 | 0.0 | 4 | 5.4 | 6 |
| 2026-01-24 21:35 | 1927800 | 1 | -1.9 | OFF |   | 42.0 | 55.2 | 15.6 | 1.2 | 16.7 | 100 | 0.0 | 4 | 5.4 | 6 |
| 2026-01-24 21:38 | 1927980 | 0 | -1.9 | OFF |   | 42.0 | 54.2 | 16.2 | -16.2 | 0.0 | 99.9 | -16.2 | 4 | 5.4 | 6 |
| 2026-01-24 21:40 | 1928100 | 0 | -1.9 | OFF |   | 42.0 | 54.17 | 16.5 | -16.5 | 0.0 | 99.8 | -16.5 | 4 | 5.3 | 6 |
| 2026-01-24 21:45 | 1928400 | 0 | -1.9 | OFF |   | 42.0 | 54.11 | 15.8 | -15.8 | 0.0 | 99.5 | -15.8 | 4 | 5.3 | 6 |
| 2026-01-24 21:50 | 1928700 | 0 | -2.0 | OFF |   | 42.0 | 54.05 | 14.9 | -14.9 | 0.0 | 99.2 | -14.9 | 4 | 5.3 | 6 |
| 2026-01-24 21:55 | 1929000 | 0 | -2.0 | OFF |   | 42.0 | 53.99 | 14.7 | -14.7 | 0.0 | 98.8 | -14.7 | 4 | 5.2 | 6 |
| 2026-01-24 22:00 | 1929300 | 0 | -2.0 | OFF |   | 42.0 | 53.92 | 14.9 | -14.9 | 0.0 | 98.5 | -14.9 | 4 | 5.2 | 6 |
| 2026-01-24 22:05 | 1929600 | 0 | -1.9 | OFF |   | 42.0 | 53.86 | 14.7 | -14.7 | 0.0 | 98.2 | -14.7 | 4 | 5.1 | 6 |
| 2026-01-24 22:10 | 1929900 | 0 | -2.0 | OFF |   | 42.0 | 53.8 | 14.7 | -14.7 | 0.0 | 97.9 | -14.7 | 4 | 5.1 | 6 |
| 2026-01-24 22:15 | 1930200 | 0 | -2.1 | OFF |   | 42.0 | 53.74 | 14.9 | -14.9 | 0.0 | 97.6 | -14.9 | 4 | 5.1 | 6 |
| 2026-01-24 22:20 | 1930500 | 0 | -2.2 | OFF |   | 42.0 | 53.67 | 15.4 | -15.4 | 0.0 | 97.3 | -15.4 | 4 | 5.0 | 6 |
| 2026-01-24 22:25 | 1930800 | 0 | -2.2 | OFF |   | 42.0 | 53.62 | 15.4 | -15.4 | 0.0 | 96.9 | -15.4 | 4 | 5.0 | 6 |
| 2026-01-24 22:30 | 1931100 | 0 | -2.1 | OFF |   | 42.0 | 53.6 | 15.9 | -15.9 | 0.0 | 96.6 | -15.9 | 4 | 4.9 | 6 |
| 2026-01-24 22:35 | 1931400 | 0 | -2.0 | OFF |   | 42.0 | 53.59 | 14.8 | -14.8 | 0.0 | 96.3 | -14.8 | 4 | 4.9 | 6 |

… (1,271 more rows and more columns in the original file)

## hogskin\_utility\_outages.csv

[Open the file](inputs/hogskin_utility_outages.csv) · CSV table, 4 KB

| id | start\_local | end\_local | minutes | coop\_cause |
|---|---|---|---|---|
| HG-001 | 2020-10-09 08:24 | 2020-10-09 08:25 | 1 | Recloser |
| HG-002 | 2020-10-21 06:10 | 2020-10-21 16:35 | 625 | Wind |
| HG-003 | 2020-10-26 13:02 | 2020-10-26 17:40 | 278 | Equipment |
| HG-004 | 2020-11-18 22:35 | 2020-11-18 22:39 | 4 | Recloser |
| HG-005 | 2020-12-06 14:04 | 2020-12-06 14:47 | 43 | Tree on line |
| HG-006 | 2020-12-25 02:40 | 2020-12-25 14:28 | 708 | Snow, tree on line |
| HG-007 | 2021-01-15 03:17 | 2021-01-15 03:40 | 23 | Lightning |
| HG-008 | 2021-01-23 12:02 | 2021-01-23 13:35 | 93 | Animal |
| HG-009 | 2021-02-08 22:03 | 2021-02-08 22:06 | 3 | Recloser |
| HG-010 | 2021-02-15 23:10 | 2021-02-18 02:34 | 3084 | Ice on line |
| HG-011 | 2021-02-18 02:41 | 2021-02-18 02:50 | 9 | Restoration switching |
| HG-012 | 2021-03-31 22:56 | 2021-04-01 01:53 | 177 | Lightning |
| HG-013 | 2021-05-14 02:15 | 2021-05-14 02:19 | 4 | Recloser |
| HG-014 | 2021-06-15 06:40 | 2021-06-15 16:20 | 580 | Wind |
| HG-015 | 2021-07-23 02:00 | 2021-07-23 03:17 | 77 | Unknown |
| HG-016 | 2021-08-08 07:09 | 2021-08-08 08:32 | 83 | Tree on line |
| HG-017 | 2021-08-23 20:55 | 2021-08-23 20:59 | 4 | Recloser |
| HG-018 | 2021-09-17 12:44 | 2021-09-17 13:52 | 68 | Animal |
| HG-019 | 2021-10-04 02:05 | 2021-10-04 02:08 | 3 | Recloser |
| HG-020 | 2022-02-09 07:33 | 2022-02-09 07:38 | 5 | Recloser |
| HG-021 | 2022-03-29 21:44 | 2022-03-29 22:44 | 60 | Tree on line |
| HG-022 | 2022-04-10 20:15 | 2022-04-10 20:18 | 3 | Recloser |
| HG-023 | 2022-05-13 23:24 | 2022-05-13 23:28 | 4 | Recloser |
| HG-024 | 2022-05-27 21:09 | 2022-05-27 21:44 | 35 | Lightning |
| HG-025 | 2022-10-07 21:55 | 2022-10-07 22:00 | 5 | Recloser |
| HG-026 | 2022-10-29 18:47 | 2022-10-29 20:34 | 107 | Unknown |
| HG-027 | 2022-12-23 06:12 | 2022-12-23 15:18 | 546 | Wind / rolling curtailment |
| HG-028 | 2022-12-24 05:31 | 2022-12-24 06:45 | 74 | Rolling curtailment |
| HG-029 | 2023-01-05 08:37 | 2023-01-05 09:32 | 55 | Lightning |
| HG-030 | 2023-02-03 22:55 | 2023-02-04 00:49 | 114 | Lightning |
| HG-031 | 2023-03-25 14:22 | 2023-03-26 17:34 | 1632 | Wind, broken pole |
| HG-032 | 2023-03-26 17:50 | 2023-03-26 18:04 | 14 | Restoration switching |
| HG-033 | 2023-04-13 14:25 | 2023-04-13 14:28 | 3 | Recloser |
| HG-034 | 2023-04-30 23:37 | 2023-05-01 05:02 | 325 | Equipment |
| HG-035 | 2023-05-12 12:36 | 2023-05-12 19:51 | 435 | Tree on line |
| HG-036 | 2023-08-20 22:34 | 2023-08-20 22:38 | 4 | Recloser |
| HG-037 | 2023-09-05 04:35 | 2023-09-05 06:26 | 111 | Animal |
| HG-038 | 2023-09-10 23:58 | 2023-09-11 01:25 | 87 | Lightning |
| HG-039 | 2023-11-06 18:26 | 2023-11-06 20:44 | 138 | Tree on line |
| HG-040 | 2023-11-28 14:50 | 2023-11-28 15:46 | 56 | Lightning |
| HG-041 | 2024-01-16 05:48 | 2024-01-17 15:30 | 2022 | Ice, tree on line |
| HG-042 | 2024-01-17 15:41 | 2024-01-17 15:47 | 6 | Recloser |
| HG-043 | 2024-01-17 15:58 | 2024-01-17 16:29 | 31 | Restoration switching |
| HG-044 | 2024-05-27 23:40 | 2024-05-28 02:09 | 149 | Tree on line |
| HG-045 | 2024-06-04 21:01 | 2024-06-04 21:58 | 57 | Tree on line |
| HG-046 | 2024-06-19 06:11 | 2024-06-19 06:12 | 1 | Recloser |
| HG-047 | 2024-09-27 08:55 | 2024-09-27 22:13 | 798 | Tree on line |
| HG-048 | 2024-11-24 02:51 | 2024-11-24 04:13 | 82 | Unknown |
| HG-049 | 2024-12-20 09:41 | 2024-12-20 09:43 | 2 | Recloser |
| HG-050 | 2025-01-10 15:31 | 2025-01-10 16:09 | 38 | Vehicle hit pole |
| HG-051 | 2025-03-26 07:30 | 2025-03-26 12:35 | 305 | Equipment |
| HG-052 | 2025-06-30 01:29 | 2025-06-30 01:32 | 3 | Recloser |
| HG-053 | 2025-08-21 23:04 | 2025-08-21 23:09 | 5 | Recloser |
| HG-054 | 2025-09-29 06:45 | 2025-09-29 08:13 | 88 | Unknown |
| HG-055 | 2025-10-30 14:36 | 2025-10-30 22:55 | 499 | Wind |
| HG-056 | 2025-11-10 23:32 | 2025-11-11 00:57 | 85 | Animal |
| HG-057 | 2025-11-25 13:55 | 2025-11-25 15:07 | 72 | Unknown |
| HG-058 | 2025-12-04 05:17 | 2025-12-04 05:18 | 1 | Recloser |
| HG-059 | 2025-12-17 21:08 | 2025-12-17 23:24 | 136 | Lightning |

… (12 more rows in the original file)

## propane\_winter\_plan.eml

[Open the file](inputs/propane_winter_plan.eml) · email, 2 KB

```
From: Debra Matthews <debra@valleyheadgas.net>
To: Luis Wheeler <luis@ridgecutwireless.net>
Cc: Russell Santiago <russell@ridgecutwireless.net>
Date: Tue, 29 Sep 2026 10:42:00 -0400
Subject: RE: Hogskin Gap tank, acct 4471, winter plan

Luis,

Here's where the tank account stands going into winter.

Tank is the 120 gallon vertical, serial VG-120-88312, yours. Monitor on it
calls us at 25% and that's when you go on the truck list. We get there
inside five working days of the call if the road is open. If it isn't, you
wait like everybody else up there, I'm sorry. We can set the call point
anywhere you like, it's just a number in the monitor. Each stop is the same
$48 trip fee no matter how much we pump, and you're locked at $2.79 a gallon
through March 31 for up to 600 gallons.

Last fill was August 19, 75% to 80%. Monitor says 79% this morning.

I wouldn't plan on the bottom 10% of any tank. Regulators get unhappy
down there.

You asked Pete for the vapor chart for that size tank when he was out, so
here it is. It's straight out of the handbook, thousands of BTU per hour
a tank this size will make, steady draw:

  liquid level     -10 F     0 F    10 F    20 F
      60%            78      156     234     312
      50%            70      140     210     281
      40%            62      125     187     250
      30%            55      109     164     218
      20%            47       94     140     187
      10%            35       70     105     140

Textbook figures, dry clean tank in still air. Frost on the shell makes
it worse.

A second tank alongside would run you $1,180 set and piped, two to three
weeks out right now. Say the word.

Thanks,
Debra Matthews
Valley Head Gas & Appliance
423-555-0148


On Mon, Sep 28, 2026 at 4:15 PM Luis Wheeler <luis@ridgecutwireless.net> wrote:
> Hi Debra, can you send over where we are on the Hogskin tank before it
> gets cold? Level, when you come out, what it costs. And did Pete ever find
> that chart I asked him about in the spring?
>
> Luis
```

## replay\_jan2026.csv

[Open the file](inputs/replay_jan2026.csv) · CSV table, 244 KB

| time | outdoor\_c | utility\_ok | ecd\_w |
|---|---|---|---|
| 2026-01-24 12:00 | 1.5 | 1 | 133 |
| 2026-01-24 12:01 | 1.5 | 1 | 248 |
| 2026-01-24 12:02 | 1.5 | 1 | 162 |
| 2026-01-24 12:03 | 1.5 | 1 | 97 |
| 2026-01-24 12:04 | 1.5 | 1 | 112 |
| 2026-01-24 12:05 | 1.4 | 1 | 105 |
| 2026-01-24 12:06 | 1.5 | 1 | 131 |
| 2026-01-24 12:07 | 1.5 | 1 | 117 |
| 2026-01-24 12:08 | 1.4 | 1 | 102 |
| 2026-01-24 12:09 | 1.4 | 1 | 111 |
| 2026-01-24 12:10 | 1.3 | 1 | 150 |
| 2026-01-24 12:11 | 1.3 | 1 | 112 |
| 2026-01-24 12:12 | 1.3 | 1 | 111 |
| 2026-01-24 12:13 | 1.3 | 1 | 163 |
| 2026-01-24 12:14 | 1.3 | 1 | 129 |
| 2026-01-24 12:15 | 1.3 | 1 | 146 |
| 2026-01-24 12:16 | 1.4 | 1 | 93 |
| 2026-01-24 12:17 | 1.4 | 1 | 151 |
| 2026-01-24 12:18 | 1.4 | 1 | 154 |
| 2026-01-24 12:19 | 1.3 | 1 | 130 |
| 2026-01-24 12:20 | 1.3 | 1 | 119 |
| 2026-01-24 12:21 | 1.3 | 1 | 137 |
| 2026-01-24 12:22 | 1.4 | 1 | 161 |
| 2026-01-24 12:23 | 1.3 | 1 | 155 |
| 2026-01-24 12:24 | 1.4 | 1 | 93 |
| 2026-01-24 12:25 | 1.4 | 1 | 212 |
| 2026-01-24 12:26 | 1.4 | 1 | 111 |
| 2026-01-24 12:27 | 1.4 | 1 | 110 |
| 2026-01-24 12:28 | 1.4 | 1 | 138 |
| 2026-01-24 12:29 | 1.4 | 1 | 199 |
| 2026-01-24 12:30 | 1.4 | 1 | 101 |
| 2026-01-24 12:31 | 1.4 | 1 | 170 |
| 2026-01-24 12:32 | 1.4 | 1 | 98 |
| 2026-01-24 12:33 | 1.4 | 1 | 115 |
| 2026-01-24 12:34 | 1.4 | 1 | 119 |
| 2026-01-24 12:35 | 1.4 | 1 | 131 |
| 2026-01-24 12:36 | 1.5 | 1 | 97 |
| 2026-01-24 12:37 | 1.4 | 1 | 95 |
| 2026-01-24 12:38 | 1.4 | 1 | 100 |
| 2026-01-24 12:39 | 1.4 | 1 | 91 |
| 2026-01-24 12:40 | 1.3 | 1 | 103 |
| 2026-01-24 12:41 | 1.3 | 1 | 150 |
| 2026-01-24 12:42 | 1.4 | 1 | 131 |
| 2026-01-24 12:43 | 1.4 | 1 | 122 |
| 2026-01-24 12:44 | 1.4 | 1 | 145 |
| 2026-01-24 12:45 | 1.4 | 1 | 147 |
| 2026-01-24 12:46 | 1.4 | 1 | 113 |
| 2026-01-24 12:47 | 1.4 | 1 | 104 |
| 2026-01-24 12:48 | 1.4 | 1 | 131 |
| 2026-01-24 12:49 | 1.4 | 1 | 153 |
| 2026-01-24 12:50 | 1.4 | 1 | 94 |
| 2026-01-24 12:51 | 1.4 | 1 | 107 |
| 2026-01-24 12:52 | 1.3 | 1 | 144 |
| 2026-01-24 12:53 | 1.3 | 1 | 97 |
| 2026-01-24 12:54 | 1.3 | 1 | 151 |
| 2026-01-24 12:55 | 1.3 | 1 | 112 |
| 2026-01-24 12:56 | 1.2 | 1 | 189 |
| 2026-01-24 12:57 | 1.2 | 1 | 94 |
| 2026-01-24 12:58 | 1.2 | 1 | 195 |

… (8,582 more rows in the original file)
