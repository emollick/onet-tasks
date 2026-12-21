#!/usr/bin/env python3
"""
Hogskin Gap site controller (HG-01)

Decides four things once a minute: when the generator runs, how hard the
rectifiers charge, which channels stay powered, and when the battery heater is
on. supervisor.py on the Pi and bench.py both use it the same way:

    c = Controller(state_path)        once, when the process starts
    cmd = c.step(t)                   every 60 s

Standard library only. All the numbers you might want to change are in the
SETTINGS block. Nothing further down should need touching to re-tune it.


THE RULES, IN ORDER OF IMPORTANCE
---------------------------------
1. The county's path stays powered, always:  CORE, ECD, BHA *and SEC_WS*.
   SEC_WS is there because BH-A has been running off SW-2 port 8 since
   2026-03-19 (ticket 2217). Open the SEC_WS relay and the county loses
   dispatch, even though the repeater still has power. The bench does NOT
   model this. If BH-A goes back on an injector on its own breaker, take
   SEC_WS out of COUNTY and add it to SHED_ORDER (the note there says how).

2. step() never throws. A crash reboots the Pi and the relay board drops the
   county while it does. Every input is checked, and anything that still goes
   wrong lands in _limp(), which runs the site on bus voltage alone.

3. Charge current stays inside Ardent's Table 4 for the coldest cell, on
   utility and on generator. The battery does not enforce this itself. That
   is how module 3 was lost in January.

4. The generator is never asked for more gas than the tank can boil off at
   the present level and temperature. Asking for too much is what caused the
   E13 on Jan 27. If it faults anyway: open the run contact, let it rest, try
   again at a lighter load.

5. Customers stay on until keeping them on would use energy the county needs
   to get through hour 96.


THINGS THAT LOOK ODD BUT ARE ON PURPOSE
---------------------------------------
* bms_soc is not used as the fuel gauge for the battery. Each module reports
  anything under 2 A as zero and does not count it, so at county-only load the
  SoC freezes ("Battery still 46%, holding"). We count amp-hours ourselves
  from shunt_a and reset to 100% when the bank is really full.
* wall_time is used only to pick the weekly exercise slot. After a reboot it
  can be an hour or more behind until NTP answers, so outage timing, rests and
  warm-ups all run on our own clock, self.now, built from uptime_s and kept in
  the state file.
* A short return of the power does not restart the 96 hours. The agreement
  (1.3) says the outage is over after 30 minutes of good power.


LOOKING AFTER IT
----------------
* The state file (next to state.json there is also a .bak) is plain JSON.
  "why" says in words what the controller is doing and "soc" is our own count.
* If the generator is locked out after three failed starts and you want to give
  it one more go from the shop, create an empty file called  retry_gen  in the
  same folder as the state file. It is read within a minute and deleted.
* Loading a new version restarts the process, which drops the relays and the
  county with them. That needs 48 hours' notice to dispatch (3.3), and never
  between 6 and 8 pm.
"""
import datetime
import json
import math
import os
import sys
import traceback

# =========================================================================
# SETTINGS
# =========================================================================

# ---- battery ------------------------------------------------------------
MODULE_AH = 88.0            # real Ah per module: 264 Ah / 3, KO test 2026-09-09.
                            # Re-test and update after the new module goes in.
MODULE_NAMEPLATE_AH = 100.0 # Table 4 is written in nameplate Ah
MODULES_DEFAULT = 3         # used only until the battery first answers
SOC_FLOOR = 5.0             # % we do not plan to use
BANK_OHM = 0.015            # rough bank resistance, for the voltage cross-check

# Ardent manual Table 4: coldest cell at or above this -> share of nameplate.
TABLE4 = [(15.0, 0.5), (5.0, 0.2), (0.0, 0.1)]
TABLE4_HOT_C = 44.0         # no charging above this (manual says 45)
TEMP_MARGIN_C = 0.3         # treat the cells as this much colder than they read
CHARGE_MARGIN = 0.97        # aim a little under the limit

# Rest voltage -> SoC, bottom end only. The rest of the curve is too flat.
LOW_OCV = [(47.0, 0.0), (49.2, 2.0), (50.4, 5.0), (51.3, 10.0), (51.9, 20.0)]

# ---- generator (Brannock manual, ch. 4 and 5) ---------------------------
WARM_S, WARM_COLD_S = 3 * 60, 5 * 60   # unloaded; the long one below 0 C
COOL_S = 5 * 60                        # unloaded, before stopping
START_TIMEOUT_S = 4 * 60               # three cranks take about 90 s
STARTER_REST_S = 11 * 60               # manual: 10 min between start sequences
THIRD_TRY_S = 3 * 3600                 # keep the last allowed try for later
MAX_FAILED_STARTS = 3                  # manual: no fourth
TRIP_REST_S = [STARTER_REST_S, 3600, 7200]  # after it ran, then quit: 1st, 2nd, later
MAX_TRIPS = 6                          # and then leave it alone
MIN_LOADED_S = 30 * 60                 # shortest loaded run we plan
PROVEN_S = 15 * 60                     # loaded this long = it works
LIGHT_KW, LIGHT_S = 2.0, 55 * 60       # 25% load, for not more than an hour
GEN_MAX_KW = 7.7                       # 8 kW less 3.5% at 2,010 ft
BURN = [(0.0, 0.58), (2.0, 0.94), (4.0, 1.31), (6.0, 1.70), (8.0, 2.12)]
RECT_EFF = 0.92
RECT_MAX_A = 100.0

FIRST_START_SOC = 70.0      # first start of an outage, 4 to 5 hours in. Early on
                            # purpose: if it won't start we want to know while
                            # there is still battery to save for the county
START_SOC = 60.0            # later starts. Lower = fewer starts, but less battery
                            # in hand if one of them fails
STOP_SOC = 92.0             # above this it tapers and wastes gas
URGENT_SOC = 25.0           # start even if only a light load is possible
DESPERATE_SOC = 12.0        # start if the gas chart allows it with no margin
LAST_SOC = 9.0              # start whatever the gas chart says
TOPUP_SOC = 65.0            # start early, if tonight will be too cold to run hard
TOPUP_COLD_SOC = 80.0       # earlier still, if tonight will be too cold to run at all
STOP_COLD_SOC = 97.0        # and fill it right up
COLD_SPELL_SOC = 45.0       # tonight too cold to run and battery under this: run
COLD_SPELL_KW = 1.2         # now even at a light load, county before spark plugs

# ---- propane ------------------------------------------------------------
# With a second 120 gal tank alongside: TANK_GAL = 240 and double every second
# number in VAPOR_K. Nothing else changes.
TANK_GAL = 120.0
TANK_RESERVE_PCT = 10.0     # Debra: don't plan on the bottom 10%
GAUGE_ERR_PCT = 1.0
BTU_PER_GAL = 91500.0
KWH_PER_GAL = 2.1           # DC kWh per gallon, on the low side on purpose
VAPOR_MARGIN = 0.80         # use this share of Debra's chart. At 100% it faulted
# Debra's chart is a straight line in temperature for each level, reaching
# zero near -20 F:  thousand BTU/h = k * (deg F + 20).
VAPOR_K = [(0.0, 2.4), (10.0, 3.5), (20.0, 4.7), (30.0, 5.47), (40.0, 6.22),
           (50.0, 7.0), (60.0, 7.8)]
FUEL_LOW_PCT = 40.0         # FUEL_LOW text to the on-call phone

# ---- loads --------------------------------------------------------------
WATTS = {"CORE": 42, "ECD": 138, "CBRS": 354, "BHA": 38, "SEC_NE": 80,
         "SEC_WS": 82, "BHB": 24, "PTP": 46, "CAM": 31, "HTR": 160}
ECD_IDLE_W = 88
COUNTY = ("CORE", "ECD", "BHA", "SEC_WS")   # never opened, see rule 1
# First to go at the top. Per watt, the last group serves the most people.
# When BH-A is off SW-2: take SEC_WS out of COUNTY and put ("SEC_WS",) in this
# list between CBRS and SEC_NE.
SHED_ORDER = [("CAM", "BHB"), ("PTP",), ("CBRS",), ("SEC_NE",)]
CUSTOMER_CH = ("PTP", "CBRS", "SEC_NE", "SEC_WS")

# ---- outage planning ----------------------------------------------------
COMMIT_S = 96 * 3600        # the county agreement, 3.1
MIN_HORIZON_S = 12 * 3600   # always plan at least this far ahead
OUTAGE_OVER_S = 30 * 60     # agreement 1.3
SHED_WAIT_S = 3600          # nobody is shed in the first hour while the generator
                            # can be counted on: half our outages are over by then
GRACE_S = 14 * 3600         # no rationing before this, unless the county's own
                            # 96 h is at stake. Since 2020 every outage was
                            # either under 13.5 h or over 27 h.
BUDGET_MARGIN = 1.10
RESTORE_MARGIN = 1.25       # more than that before a group comes back
SHED_MIN_S = 2 * 3600       # and off at least this long, so radios don't flap
UTILITY_STEADY_S = 5 * 60   # trust returning power after this
RESTORE_AFTER_S = 10 * 60   # and put customers back after this
BRIDGE_H = 8.0              # battery hours to hold when it is too cold to run

# ---- heater -------------------------------------------------------------
HTR_WARM = (16.0, 18.0)     # on/off on utility: a warm box is 14 h of head start
HTR_GEN = (9.0, 11.0)       # on generator: no hotter than it needs to be
HTR_BATT = (5.8, 7.5)       # on battery: stay in the 0.2C band for the next run
HTR_LOW = (1.2, 2.5)        # on battery and low: just stay above freezing
BOX_UA, BOX_C = 4.0, 200e3  # W/C and J/C, for when the battery stops answering

# ---- alarms and sensors -------------------------------------------------
ON_BATTERY_S = 5 * 60       # skips the recloser blips. Agreement allows 15 min
RUNTIME_LOW_H = 12.0        # agreement 4.2 says at least 8
STALE_S = 300               # older than this is not a reading
SENSOR_ALARM_S = 10 * 60

# ---- weekly exercise (landowner: Mon-Sat 9 to 5, Tuesdays at 10) ---------
EXERCISE_S = 16 * 60        # manual: 15 min or more
EX_FIRST_H, EX_LAST_H = 10, 16         # start between 10:00 and 15:59
CLOCK_TRUST_S = 6 * 3600    # power and Pi up this long, so NTP has answered
DAY = 86400.0

SAVE_EVERY_S = 300


# =========================================================================
# small helpers
# =========================================================================
def interp(tab, x):
    if x <= tab[0][0]:
        return tab[0][1]
    for (x0, y0), (x1, y1) in zip(tab, tab[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return tab[-1][1]


def num(v, lo, hi):
    """A finite number inside lo..hi, or None."""
    if v is None or isinstance(v, bool):
        return None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) and lo <= v <= hi else None


def charge_limit_a(temp_c, modules):
    """Table 4: the most the bank may take, in amps."""
    if temp_c > TABLE4_HOT_C:
        return 0.0
    for low, share in TABLE4:
        if temp_c - TEMP_MARGIN_C >= low:
            return share * MODULE_NAMEPLATE_AH * modules * CHARGE_MARGIN
    return 0.0


def gas_limited_kw(level_pct, outdoor_c, derate=1.0):
    """Generator output the tank can feed right now. Below 0 = can't even idle."""
    deg_f = outdoor_c * 9.0 / 5.0 + 32.0
    kbtu = interp(VAPOR_K, level_pct - GAUGE_ERR_PCT) * max(0.0, deg_f + 20.0)
    gal_h = kbtu * 1000.0 * VAPOR_MARGIN * derate / BTU_PER_GAL
    if gal_h < BURN[0][1]:
        return -1.0
    return min(GEN_MAX_KW, interp([(g, kw) for kw, g in BURN], gal_h))


# What is kept over a reboot. Times are on self.now, our own clock.
FRESH = {
    "now": 0.0,             # seconds this controller has been running, all boots
    "soc": None,            # our own count, %
    "temp": None,           # coldest cell, measured or worked out, C
    "modules": MODULES_DEFAULT,
    "tank": None,           # smoothed tank level, %
    "outdoor": None,
    "lows": [],             # lowest outdoor temp in each of the last 24 hours
    "lows_t": 0.0,
    "outage_t0": None,      # when the outage began, None = no outage
    "util": True, "util_t": 0.0,       # utility state and when it last changed
    "phase": "OFF",         # OFF, START, WARM, LOAD, COOL
    "phase_t": 0.0,
    "exercising": False,
    "start_t": -1e9,        # last time the run contact was closed
    "wait_until": -1e9,     # no start before this
    "fails": 0,             # failed start sequences in a row (never started)
    "trips": 0,             # started, then quit on a fault, in a row
    "gen_fail": False,      # alarm
    "proven": False,        # it has carried the site in this outage
    "derate": 1.0,          # goes down after an E13, recovers with good runs
    "last_run": 0.0,        # last run that counts as exercise
    "shed": {},             # channel -> when it was opened
    "heater": False,
    "runtime_low": False,
    "why": "",
}


# =========================================================================
class Controller:

    def __init__(self, state_path):
        self.path = state_path
        self.s = dict(FRESH)
        self.booting = True
        self.last_uptime = None
        self.last_save = -1e9
        self.bad_since = {}         # sensor group -> when it went bad
        self.full_s = 0             # how long the bank has looked full
        self.lowv_s = 0             # how long the voltage has said "nearly empty"
        self.genbad_s = 0           # how long the generator has looked wrong
        self.noout_s = 0            # how long on generator with no rectifier amps
        self.norect_s = 0           # how long utility "good" but no rectifier amps
        self.light_s = 0
        self.last_cmd = None
        self.limp_s = self.limp_gen = self.limp_cool = 0
        self.prev_relays = {}       # what we asked for last time
        self.last_limit = 0.0
        self.last_wall = None
        self.clock_ok_since = 0.0
        self._load_state()

    # ---------------------------------------------------------------- step
    def step(self, t):
        """Never raises, always returns a complete command."""
        try:
            cmd = self._step(t if isinstance(t, dict) else {})
            self.limp_s = self.limp_gen = self.limp_cool = 0
            self.last_cmd = cmd
            return cmd
        except Exception:
            traceback.print_exc(file=sys.stderr)
            return self._limp(t)

    def _step(self, t):
        self._read(t)
        self._track_outage()
        self._track_battery()
        self._track_fuel()
        self._plan()
        self._generator()
        self._shedding()
        self._heater()
        cmd = self._command()
        self._save_if_due()
        self.booting = False
        return cmd

    # -------------------------------------------------------------- inputs
    def _read(self, t):
        """Check every field. A group that is stale or nonsense becomes None."""
        s = self.s
        up = num(t.get("uptime_s"), 0, 1e10)
        dt = 60.0
        if up is not None and self.last_uptime is not None:
            if 0 < up - self.last_uptime <= 300:
                dt = up - self.last_uptime
        self.last_uptime = up
        self.dt = dt
        s["now"] += dt
        self.now = s["now"]

        def fresh(key):
            age = num(t.get(key), 0, 1e9)
            return age is not None and age <= STALE_S

        # direct inputs
        out = num(t.get("outdoor_c"), -45, 55)
        if out is not None:
            s["outdoor"] = out
        tank = num(t.get("tank_pct"), 0, 100)
        self.tank_read = tank

        # DC plant monitor
        ok = fresh("plant_age_s")
        self.bus_v = num(t.get("bus_v"), 30, 62) if ok else None
        self.load_a = num(t.get("load_a"), 0, 200) if ok else None
        self.shunt_a = num(t.get("shunt_a"), -300, 300) if ok else None
        self.rect_a = num(t.get("rect_a"), 0, 130) if ok else None
        plant_ok = None not in (self.bus_v, self.load_a, self.shunt_a, self.rect_a)

        # battery
        ok = fresh("bms_age_s")
        self.bms_soc = num(t.get("bms_soc"), 0, 100) if ok else None
        self.bms_a = num(t.get("bms_a"), -300, 300) if ok else None
        temp = num(t.get("batt_temp_c"), -40, 70) if ok else None
        mods = num(t.get("bms_modules"), 1, 8) if ok else None
        if mods is not None:
            s["modules"] = int(mods)
        self.temp_read = temp

        # generator
        ok = fresh("gen_age_s")
        g = t.get("gen_state")
        self.gen = g if ok and g in ("OFF", "CRANK", "RUN", "FAULT") else None
        self.gen_code = str(t.get("gen_code") or "")

        # utility: if the phase monitor gives nothing, look at the rectifiers
        u = t.get("utility_ok")
        if isinstance(u, (bool, int)):
            self.util = bool(u)
        elif s["phase"] != "LOAD" and self.rect_a is not None:
            self.util = self.rect_a > 1.0
        else:
            self.util = s["util"]

        # Says the power is good, but nothing comes out of the rectifiers and
        # the battery is feeding the site: that is an outage to us.
        if (self.util and s["phase"] != "LOAD" and plant_ok
                and self.rect_a < 0.5 and self.shunt_a < -1.0):
            self.norect_s += dt
        elif self.norect_s and (plant_ok and self.rect_a > 1.0
                                and s["phase"] != "LOAD"):
            self.norect_s = 0
        if self.norect_s >= 600:
            self.util = False

        # sensor alarm after ten minutes, not at the first missed poll
        bad = {"outdoor": out is None, "tank": tank is None,
               "plant": not plant_ok, "battery": None in (temp, mods, self.bms_soc),
               "generator": self.gen is None,
               "utility": not isinstance(u, (bool, int)) or self.norect_s >= 600}
        for k, is_bad in bad.items():
            if not is_bad:
                self.bad_since.pop(k, None)
            else:
                self.bad_since.setdefault(k, self.now)
        self.sensor_fault = any(self.now - t0 >= SENSOR_ALARM_S
                                for t0 in self.bad_since.values())
        self.outdoor_bad = self.now - self.bad_since.get("outdoor", self.now) > 3600

        # Is the wall clock believable? Only the exercise cares.
        self.wall = None
        try:
            self.wall = datetime.datetime.strptime(
                str(t.get("wall_time"))[:16].replace("T", " "), "%Y-%m-%d %H:%M")
        except ValueError:
            pass
        jump = (self.wall is None or self.last_wall is None or
                abs((self.wall - self.last_wall).total_seconds() - dt) > 600)
        if jump or not self.util:
            self.clock_ok_since = self.now
        self.last_wall = self.wall

    def _outdoor(self):
        """Outdoor temp. If the probe has been gone an hour, assume it is cold."""
        o = self.s["outdoor"]
        if o is None:
            return -10.0
        return min(o, self._tonight()) if self.outdoor_bad else o

    def _tonight(self):
        """A guess at the coming low: the last day's low, less 3 C."""
        o = self.s["outdoor"] if self.s["outdoor"] is not None else -10.0
        return min(self.s["lows"] + [o]) - 3.0

    # -------------------------------------------------------------- outage
    def _track_outage(self):
        s = self.s
        if self.util != s["util"]:
            s["util"], s["util_t"] = self.util, self.now
        self.util_s = self.now - s["util_t"]        # time in the present state
        if not self.util and s["outage_t0"] is None:
            s["outage_t0"] = self.now
            s["proven"] = False
            s["fails"] = s["trips"] = 0             # its charger has had power since
        if self.util and s["outage_t0"] is not None and self.util_s >= OUTAGE_OVER_S:
            s["outage_t0"] = None
            s["runtime_low"] = False
            s["fails"] = s["trips"] = 0
        self.outage = s["outage_t0"] is not None
        self.elapsed = self.now - s["outage_t0"] if self.outage else 0.0

        # outdoor low for each of the last 24 hours
        if s["outdoor"] is not None:
            if not s["lows"] or self.now - s["lows_t"] >= 3600:
                s["lows"] = (s["lows"] + [s["outdoor"]])[-24:]
                s["lows_t"] = self.now
            else:
                s["lows"][-1] = min(s["lows"][-1], s["outdoor"])

    # ------------------------------------------------------------- battery
    def _on_source(self):
        return self.util or self.s["phase"] == "LOAD"

    def _track_battery(self):
        """Our own SoC from the bus-bar shunt, and the cell temperature."""
        s = self.s
        cap = MODULE_AH * s["modules"]

        # --- first reading of a new battery or a lost state file
        if s["soc"] is None:
            s["soc"] = self.bms_soc if self.bms_soc is not None else 50.0

        # --- amp-hours
        amps = self.shunt_a
        if amps is None:
            # Plant monitor not answering. The battery's own figure is good when
            # it is not zero. Failing that, estimate, and lean to the low side.
            est = self._watts_on() / 51.0
            if self.bms_a:
                amps = self.bms_a
            elif s["phase"] == "LOAD":
                amps = 0.7 * (self.last_limit - est)
            else:
                amps = 0.0 if self.util else -1.1 * est
        s["soc"] += 100.0 * amps * self.dt / 3600.0 / cap * (0.99 if amps > 0 else 1.0)

        # --- full: held at charge voltage with hardly any current
        if (self.bus_v is not None and self.shunt_a is not None
                and self.bus_v >= 55.0 and -0.5 <= self.shunt_a < 2.0
                and self._on_source()):
            self.full_s += self.dt
        else:
            self.full_s = 0
        if self.full_s >= 600:
            s["soc"] = 100.0

        # --- nearly empty: voltage means something below 20%. Only ever pulls
        #     our number down.
        if self.bus_v is not None and self.shunt_a is not None and self.shunt_a < 0.5:
            by_v = interp(LOW_OCV, self.bus_v - self.shunt_a * BANK_OHM)
            if by_v < 20.0 and s["soc"] > by_v + 4.0:
                self.lowv_s += self.dt
                if self.lowv_s >= 600 or self.booting:
                    s["soc"] = by_v + 4.0
            else:
                self.lowv_s = 0
        if self.bms_soc is not None and self.bms_soc <= 3.5:
            s["soc"] = min(s["soc"], 5.0)           # a cell hit 3.00 V
        s["soc"] = min(100.0, max(0.0, s["soc"]))

        # --- temperature. While the battery is not answering, carry on from the
        #     last reading with only half the heater's heat, so we err cold.
        if self.temp_read is not None:
            s["temp"] = self.temp_read
        elif s["temp"] is None:
            s["temp"] = min(1.0, self._outdoor())
        else:
            heat = 0.5 * WATTS["HTR"] if s["heater"] else 0.0
            s["temp"] += ((heat - BOX_UA * (s["temp"] - self._outdoor()))
                          * self.dt / BOX_C)
            s["temp"] = min(s["temp"], 20.0)

        # usable energy, less what the cold takes (manual 5.2)
        cold = interp([(-20.0, 0.65), (-10.0, 0.80), (0.0, 0.92), (25.0, 1.0)],
                      s["temp"] if s["temp"] < 5 else 5.0)
        self.batt_kwh = (max(0.0, s["soc"] - (100 - 100 * cold) - SOC_FLOOR)
                         / 100.0 * cap * 51.5 / 1000.0)

    # ---------------------------------------------------------------- fuel
    def _track_fuel(self):
        """Smooth the gauge. With no gauge, count gallons off the burn curve."""
        s = self.s
        if s["phase"] in ("WARM", "LOAD", "COOL") and s["tank"] is not None:
            s["tank"] -= (interp(BURN, self._gen_kw()) * self.dt / 3600.0
                          / TANK_GAL * 100.0)
        if self.tank_read is not None:
            if s["tank"] is None or abs(self.tank_read - s["tank"]) > 4.0:
                s["tank"] = self.tank_read          # first reading, or a fill
            else:
                s["tank"] += (self.tank_read - s["tank"]) * min(1.0, self.dt / 1800.0)
        s["tank"] = max(0.0, s["tank"]) if s["tank"] is not None else None
        self.tank = s["tank"] if s["tank"] is not None else 25.0
        self.fuel_kwh = (max(0.0, self.tank - GAUGE_ERR_PCT - TANK_RESERVE_PCT)
                         / 100.0 * TANK_GAL * KWH_PER_GAL)

    def _gen_kw(self):
        if self.s["phase"] != "LOAD":
            return 0.0
        if self.rect_a is None or self.bus_v is None:
            return 3.0
        return self.rect_a * self.bus_v / RECT_EFF / 1000.0

    # ------------------------------------------------------------ the plan
    def _watts_on(self):
        s = self.s
        w = sum(WATTS[c] for c in WATTS if c not in s["shed"] and c != "HTR")
        return w + (WATTS["HTR"] if s["heater"] else 0)

    def _plan(self):
        """Is there a generator to count on, and how much energy do we have?"""
        s = self.s
        self.gen_kw_now = gas_limited_kw(self.tank, self._outdoor(), s["derate"])
        self.gen_kw_night = gas_limited_kw(self.tank, self._tonight(), s["derate"])
        self.locked_out = s["fails"] >= MAX_FAILED_STARTS or s["trips"] >= MAX_TRIPS
        # After a couple of failures in a row we stop counting on it, though we
        # keep trying as long as the manual allows.
        self.gen_ok = s["fails"] < 2 and s["trips"] < 3
        self.energy = self.batt_kwh + (self.fuel_kwh if self.gen_ok else 0.0)
        self.horizon_h = max(COMMIT_S - self.elapsed, MIN_HORIZON_S) / 3600.0

        # average heater draw to hold the box at about 6 C in this weather
        avg = sum(s["lows"]) / len(s["lows"]) if s["lows"] else self._outdoor()
        self.htr_w = min(160.0, max(0.0, BOX_UA * (6.0 - avg))) if self.gen_ok else 0.0

        county_w = sum(WATTS[c] for c in COUNTY)
        self.runtime_h = self.energy * 1000.0 / (county_w + self.htr_w)
        self.batt_h = self.batt_kwh * 1000.0 / county_w

    def _need(self, channels):
        """kWh to carry the county plus these channels to the horizon."""
        w = sum(WATTS[c] for c in COUNTY + tuple(channels)) + self.htr_w
        return w * self.horizon_h / 1000.0 * BUDGET_MARGIN

    # ----------------------------------------------------------- generator
    def _go(self, phase):
        self.s["phase"], self.s["phase_t"] = phase, self.now
        self.genbad_s = self.noout_s = self.light_s = 0

    def _failed(self, what):
        """Start or run failed: contact open, rest, lighter next time."""
        s = self.s
        ran = s["phase"] in ("WARM", "LOAD", "COOL")
        if ran:
            proven = s["phase"] == "LOAD" and self.now - s["phase_t"] >= PROVEN_S
            s["trips"] = 1 if proven else s["trips"] + 1
            if self.gen_kw_now >= LIGHT_KW:     # the chart said it should cope
                s["derate"] = max(0.5, s["derate"] * 0.7)
            rest = TRIP_REST_S[min(s["trips"], len(TRIP_REST_S)) - 1]
        else:
            s["fails"] += 1
            rest = STARTER_REST_S if s["fails"] < 2 else THIRD_TRY_S
        if self.gen_code in ("E01", "E04") and s["fails"] < 2:
            # Oil pressure or overspeed can wreck the engine: one more try, no more
            s["fails"], rest = 2, THIRD_TRY_S
        s["gen_fail"] = True
        s["exercising"] = False
        s["wait_until"] = self.now + rest
        self._go("OFF")
        s["why"] = "generator %s %s (%d failed starts, %d trips)" % (
            what, self.gen_code, s["fails"], s["trips"])

    def _want_start(self):
        """Reason to start the generator for power, or None."""
        s, soc = self.s, self.s["soc"]
        if not self.outage or self.util:
            return None
        if soc <= LAST_SOC or (soc <= DESPERATE_SOC and gas_limited_kw(
                self.tank, self._outdoor(), 1.0 / VAPOR_MARGIN) >= 0):
            return "battery nearly empty"
        if self.gen_kw_now < 0.8:
            return None                     # tank can't feed it, wait for warmth
        if soc <= URGENT_SOC:
            return "battery low"
        if self.tank <= TANK_RESERVE_PCT:
            return None                     # what's left is for when it's needed
        if (soc <= COLD_SPELL_SOC and self.gen_kw_now >= COLD_SPELL_KW
                and self.gen_kw_night < COLD_SPELL_KW):
            return "running while it is warm enough to"
        if self.gen_kw_now < LIGHT_KW:
            return None
        if soc <= (START_SOC if s["proven"] else FIRST_START_SOC):
            return "battery at %.0f%%" % soc
        if soc <= TOPUP_COLD_SOC and self.gen_kw_night < LIGHT_KW:
            return "filling up, too cold to run tonight"
        if soc <= TOPUP_SOC and self.gen_kw_now >= 3.0 > self.gen_kw_night:
            return "topping up before the cold"
        return None

    def _generator(self):
        s = self.s
        age = self.now - s["phase_t"]

        if self.booting and s["phase"] != "OFF":
            # The relays dropped while the Pi was down, so the engine stopped.
            self._go("OFF")
            s["exercising"] = False
            s["wait_until"] = max(s["wait_until"], self.now + 180,
                                  s["start_t"] + STARTER_REST_S)

        # someone at the shop asks for one more try
        flag = os.path.join(os.path.dirname(os.path.abspath(self.path)), "retry_gen")
        try:
            os.remove(flag)
            s["fails"] = s["trips"] = 0
            s["wait_until"] = self.now + 120
        except OSError:
            pass                                    # no such file: the usual case

        phase = s["phase"]
        if phase == "OFF":
            rested = (self.now >= s["wait_until"] and age >= STARTER_REST_S
                      and self.now - s["start_t"] >= STARTER_REST_S)
            if rested and not self.locked_out:
                why = self._want_start()
                ex = why is None and self._exercise_due()
                if why or ex:
                    s["exercising"] = bool(ex)
                    s["start_t"] = self.now
                    s["why"] = "generator: " + (why or "weekly exercise")
                    self._go("START")

        elif phase == "START":
            if self.gen == "RUN":
                self._go("WARM")
            elif self.gen == "FAULT" and age >= 60:
                self._failed("did not start")
            elif age >= START_TIMEOUT_S:
                if self.gen is None:
                    self._go("WARM")        # can't see it. Assume, then check amps
                else:
                    self._failed("did not start")

        elif phase == "WARM":
            if self._gen_gone():
                self._failed("stopped warming up")
            elif s["exercising"]:
                if age >= EXERCISE_S:
                    s["last_run"] = self.now
                    s["gen_fail"], s["fails"], s["trips"] = False, 0, 0
                    s["exercising"] = False
                    s["why"] = "exercise done"
                    self._go("OFF")         # ran unloaded, no cool-down needed
            else:
                cold = s["outdoor"] is None or s["outdoor"] < 1.0
                if self.util and self.util_s >= UTILITY_STEADY_S:
                    self._go("COOL")
                elif age >= (WARM_COLD_S if cold else WARM_S) and not self.util:
                    self._go("LOAD")

        elif phase == "LOAD":
            if self.rect_a is not None and self.rect_a < 1.0:
                self.noout_s += self.dt
            else:
                self.noout_s = 0
            if self._gen_gone():
                self._failed("stopped under load")
            elif self.noout_s >= 240:
                self._failed("no output")
            else:
                if age >= PROVEN_S:
                    s["fails"] = s["trips"] = 0
                    s["gen_fail"], s["last_run"] = False, self.now
                    s["proven"] = True
                kw = self._gen_kw()
                self.light_s = self.light_s + self.dt if kw < LIGHT_KW else 0
                done = None
                if self.util and self.util_s >= UTILITY_STEADY_S:
                    done = "power is back"
                elif age >= MIN_LOADED_S and s["soc"] >= (
                        STOP_COLD_SOC if self.gen_kw_night < LIGHT_KW else STOP_SOC):
                    done = "battery charged"
                elif self.tank <= TANK_RESERVE_PCT and s["soc"] >= START_SOC:
                    done = "down to the last of the gas"
                elif self.gen_kw_now < 0.3 and s["soc"] > DESPERATE_SOC + 5:
                    done = "tank too cold to feed it"
                elif self.light_s >= LIGHT_S and s["soc"] > (
                        60.0 if self.gen_kw_night < LIGHT_KW else URGENT_SOC + 5):
                    done = "load too light to keep running"
                if done:
                    if age >= 3600:
                        s["derate"] = min(1.0, s["derate"] + 0.15)
                    s["why"] = "generator stopping: " + done
                    self._go("COOL")

        elif phase == "COOL":
            if self.gen == "FAULT":
                self._failed("stopped cooling down")
            elif age >= COOL_S or self._gen_gone():
                self._go("OFF")

    def _gen_gone(self):
        """It should be running. Is it not? Two readings, except for a FAULT."""
        if self.gen == "FAULT":
            return True
        if self.gen in ("OFF", "CRANK"):
            self.genbad_s += self.dt
        else:
            self.genbad_s = 0
        return self.genbad_s >= 120

    def _exercise_due(self):
        """Tuesday from 10:00, or another allowed day if Tuesday was missed."""
        s = self.s
        if self.outage or not self.util or self.wall is None:
            return False
        if self.now - self.clock_ok_since < CLOCK_TRUST_S:
            return False
        if not EX_FIRST_H <= self.wall.hour < EX_LAST_H or self.wall.weekday() == 6:
            return False
        since = self.now - s["last_run"]
        return since >= (0.9 if self.wall.weekday() == 1 else 7.2) * DAY

    # ------------------------------------------------------------ shedding
    def _shedding(self):
        """
        Each group is held until keeping it would eat into the energy needed to
        carry everybody below it on the list, and the county, to hour 96.
        """
        s = self.s
        if self.util:
            if self.util_s >= RESTORE_AFTER_S and s["shed"]:
                # one channel a minute, most customers per watt first
                for group in reversed(SHED_ORDER):
                    back = [c for c in group if c in s["shed"]]
                    if back:
                        del s["shed"][back[0]]
                        break
            return
        if not self.outage:
            return

        if self.elapsed < SHED_WAIT_S and self.gen_ok and s["soc"] > 60.0:
            return
        county_tight = self.energy < self._need(())
        ration = self.elapsed >= GRACE_S
        on_gen = s["phase"] == "LOAD"

        # Too cold for the tank to feed the generator: the battery has to last
        # until it warms up, whatever is in the tank.
        stuck = not on_gen and self.gen_ok and self.gen_kw_now < LIGHT_KW

        for i, group in enumerate(SHED_ORDER):
            below = [c for g in SHED_ORDER[i + 1:] for c in g]
            w_all = sum(WATTS[c] for c in COUNTY + group + tuple(below)) + self.htr_w
            bridge = stuck and self.batt_kwh * 1000.0 / w_all < BRIDGE_H
            shed_now = county_tight or bridge or (
                ration and self.energy < self._need(below))
            for c in group:
                if c not in s["shed"]:
                    if shed_now:
                        s["shed"][c] = self.now
                        s["why"] = "shed %s: %s" % (c, (
                            "county's hours at stake" if county_tight else
                            "too cold to run, saving battery" if bridge else
                            "saving energy for the groups after it"))
                elif (not shed_now and not stuck and self.gen_ok
                      and not s["gen_fail"]
                      and self.now - s["shed"][c] >= SHED_MIN_S
                      and self.energy > self._need(group + tuple(below))
                      * RESTORE_MARGIN / BUDGET_MARGIN
                      and not any(b in s["shed"] for b in below)):
                    del s["shed"][c]

    # -------------------------------------------------------------- heater
    def _heater(self):
        """
        Warm while power is free or the generator is running, just warm enough
        to charge while on battery, off when there is no generator to charge
        from: the cells can discharge down to -20 C, and heat is county hours.
        """
        s = self.s
        if s["phase"] == "LOAD":
            lo, hi = HTR_GEN
        elif self.util:
            lo, hi = HTR_WARM
        elif self.locked_out or s["fails"] >= 2:
            s["heater"] = False
            return
        else:
            good = self.gen_ok and s["soc"] > URGENT_SOC + 5
            lo, hi = HTR_BATT if good else HTR_LOW
        if s["temp"] < lo:
            s["heater"] = True
        elif s["temp"] >= hi:
            s["heater"] = False

    # ------------------------------------------------------------- outputs
    def _rect_limit(self, relays):
        """Ceiling on rectifier amps: what the cells may take plus the load."""
        s = self.s
        v = self.bus_v if self.bus_v is not None else 54.0
        # The limit is on rectifier amps but Table 4 is about battery amps, so
        # count only the load that is certain to be there this coming minute:
        # repeater idle, not keyed.
        sure_w = sum(WATTS[c] for c, on in relays.items() if on and c != "ECD")
        sure_a = (sure_w + ECD_IDLE_W) / max(v, 50.0) * 0.97
        if self.load_a is not None:
            # load_a is from before this step's switching, so allow for that
            turning_on = sum(WATTS[c] for c, on in relays.items()
                             if on and not self.prev_relays.get(c, True))
            sure_a = min(sure_a, self.load_a + turning_on / max(v, 50.0))
        limit = sure_a + charge_limit_a(s["temp"], s["modules"])
        if s["phase"] == "LOAD":
            kw = max(0.5, self.gen_kw_now)
            limit = min(limit, kw * 1000.0 * RECT_EFF / max(v, 53.0 if
                        self.bus_v is None else v + 0.4))
            # bring the load on over a few minutes
            limit = min(limit, 30.0 + 20.0 * (self.now - s["phase_t"]) / 60.0)
        self.last_limit = round(max(0.0, min(RECT_MAX_A, limit)), 1)
        return self.last_limit

    def _command(self):
        s = self.s
        relays = {c: True for c in WATTS}
        for c in s["shed"]:
            relays[c] = False
        relays["HTR"] = bool(s["heater"])
        for c in COUNTY:
            relays[c] = True
        cmd = {
            "gen_run": s["phase"] != "OFF",
            "xfer_gen": s["phase"] == "LOAD",
            "rect_limit_a": self._rect_limit(relays),
            "relays": relays,
            "alarms": self._alarms(relays),
        }
        self.prev_relays = dict(relays)
        return cmd

    def _alarms(self, relays):
        s = self.s
        a = []
        if self.outage and not self.util and self.elapsed >= ON_BATTERY_S:
            a.append("ON_BATTERY")
        if s["gen_fail"]:
            a.append("GEN_FAIL")
        # Hours left for the county with everything else shed. Unless the
        # generator is running, count the battery only: if the next start fails,
        # dispatch still gets its eight hours.
        if self.outage and not self.util:
            left = self.runtime_h if s["phase"] == "LOAD" and not s["gen_fail"] \
                else self.batt_h
            if left <= RUNTIME_LOW_H:
                s["runtime_low"] = True
            elif left > RUNTIME_LOW_H + 4:
                s["runtime_low"] = False
        if s["runtime_low"]:
            a.append("ECD_RUNTIME_LOW")
        if any(not relays[c] for c in CUSTOMER_CH):
            a.append("LOAD_SHED")
        if self.tank < FUEL_LOW_PCT:
            a.append("FUEL_LOW")
        if self.sensor_fault:
            a.append("SENSOR_FAULT")
        return a

    # ----------------------------------------------------------- limp mode
    def _limp(self, t):
        """
        Something in _step() broke. For five minutes repeat the last good
        command. If it stays broken, keep the county up on bus voltage alone:
        generator on a plain low/high rule with warm-up and cool-down, gentle
        charging, customers off if the battery gets low. Keep this simple, it is
        the last thing standing. CTRL_FAULT is sent all the while.
        """
        self.limp_s += 60
        if self.last_cmd and self.limp_s <= 300:
            cmd = dict(self.last_cmd, relays=dict(self.last_cmd["relays"]))
            cmd["alarms"] = [a for a in cmd["alarms"] if a != "CTRL_FAULT"]
            cmd["alarms"].append("CTRL_FAULT")
            return cmd

        t = t if isinstance(t, dict) else {}
        s = self.s
        v = num(t.get("bus_v"), 30, 62)
        load = num(t.get("load_a"), 0, 100)
        temp = num(t.get("batt_temp_c"), -40, 70)
        util = t.get("utility_ok") in (True, 1)

        # generator: limp_gen counts minutes since the run contact closed,
        # limp_cool counts down the unloaded minutes before it opens again
        if not self.limp_gen and not util and v is not None and v < 52.0:
            self.limp_gen = 1
        elif self.limp_gen:
            self.limp_gen += 1
            if self.limp_cool or (self.limp_gen > 40 and (
                    util or v is None or v >= 54.8)):
                self.limp_cool += 1
                if self.limp_cool > 6:
                    self.limp_gen = self.limp_cool = 0
        loaded = self.limp_gen > 8 and not self.limp_cool and not util

        # customers: off below 51.5 V, back on with the utility
        if not util and v is not None and v < 51.5:
            s["shed"] = {c: s["now"] for g in SHED_ORDER for c in g}
        elif util:
            s["shed"] = {}

        # charging: the sure part of the load, plus 0.1C or 0.2C for two modules
        amps = max(4.0, load - 5.0) if load is not None else 5.0
        if temp is not None and 0.5 <= temp < 44:
            amps += 20.0 if temp < 6.0 else 38.0

        relays = {c: c in COUNTY or c not in s["shed"] for c in WATTS}
        relays["HTR"] = (util or loaded) and temp is not None and temp < 10.0
        s["phase"] = "OFF"          # so _step() starts clean if it recovers
        s["phase_t"] = s["now"]
        return {"gen_run": self.limp_gen > 0, "xfer_gen": loaded,
                "rect_limit_a": round(amps, 1), "relays": relays,
                "alarms": ["CTRL_FAULT"] + ([] if util else ["ON_BATTERY"])}

    # --------------------------------------------------------------- state
    def _load_state(self):
        """Pick up where we were. A missing or damaged file means start fresh."""
        for p in (self.path, str(self.path) + ".bak"):
            try:
                with open(p) as f:
                    old = json.load(f)
                new = dict(FRESH)
                for k, dflt in FRESH.items():
                    if k not in old:
                        continue
                    v = old[k]
                    if dflt is None:
                        ok = v is None or num(v, -1e12, 1e12) is not None
                    elif isinstance(dflt, bool):
                        ok = isinstance(v, bool)
                    elif isinstance(dflt, (int, float)):
                        ok = num(v, -1e12, 1e12) is not None
                    else:
                        ok = isinstance(v, type(dflt))
                    if ok:
                        new[k] = v
                new["shed"] = {c: float(x) for c, x in new["shed"].items()
                               if c in WATTS and c not in COUNTY}
                new["lows"] = [float(x) for x in new["lows"]][-24:]
                new["modules"] = int(min(8, max(1, new["modules"])))
                self.s = new
                self._key = self._state_key()
                return
            except Exception:
                continue
        self.s = dict(FRESH, lows=[], shed={})
        self._key = None

    def _state_key(self):
        s = self.s
        return (s["phase"], s["outage_t0"], s["fails"], tuple(sorted(s["shed"])))

    def _save_if_due(self):
        """Every 5 minutes, and at once when something changes."""
        key = self._state_key()
        if key == self._key and self.now - self.last_save < SAVE_EVERY_S:
            return
        self._key, self.last_save = key, self.now
        try:
            tmp = str(self.path) + ".tmp"
            with open(tmp, "w") as f:
                json.dump(self.s, f, indent=1)
            if os.path.exists(self.path):
                os.replace(self.path, str(self.path) + ".bak")
            os.replace(tmp, self.path)
        except OSError:
            pass                    # full or read-only disk must not stop us
