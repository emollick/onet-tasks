# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## xsfr\_config.ini

[Open the file](output/xsfr_config.ini) · INI file, 4 KB

```
# xsfr_config.ini - settings for xsfr_encode.py. Keep this file in the same folder as the program.
# All times are UTC. Lines starting with # are comments.

[station]
identifier = XSFR
# SFR-MET-002 issue 5, 9 October 2026
field_elevation_ft = 1312
barometer_elevation_ft = 1354
# True direction the vane's 0-degree mark points to.
vane_zero_true_deg = 352.4
# Local STANDARD time minus UTC, hours (sets the midnight report that carries the 24-hour max/min).
lst_offset_h = -6
# PWX1 is a precipitation discriminator, so AO2.
ao_group = AO2

[files]
logger_name = XSFR_Met1min_{day}.dat
pwx_name = XSFR_PWX_{day}.csv
# Unbroken earlier days to read before the first day asked for. At least 1 is needed for the
# 24-hour groups and sea-level pressure; more lets the program know of a sensor still iced from earlier.
lead_in_days = 7

[schedule]
metar_minute = 53

[coding]
# ICD section 3
freezing_rain_hz = 39967
fog_spread_c = 2.2
calm_kt = 2
# ICD 4.2: lowest approach minimums
speci_vis_minimum_sm = 0.5
speci_ceiling_minimum_ft = 200
# yes = send SLPppp. no = send SLPNO in every METAR (until the reduction has been checked).
send_sea_level_pressure = yes
# visibility = FMH-1 table for snow. rate = same rate limits as rain.
snow_intensity_from = visibility
# Pressure tendency: smallest bend or turn (hPa) that counts when picking the 0-8 character code.
tendency_turn_hpa = 0.2
tendency_bend_hpa = 0.5

[limits]
# Values outside these are treated as missing: low, high.
air_temp_c = -40, 60
# The humidity sensor reads a little over 100 in fog. Up to the high limit counts as saturated (100).
humidity_pct = 0, 105
pressure_hpa = 850, 1080
wind_ms = 0, 100
direction_deg = 0, 360
rain_in = 0, 2
visibility_sm = 0, 100
rate_mmh = 0, 500
ice_hz = 38000, 41000

[averages]
# One-minute values needed in a 5-minute mean (temperature, humidity).
five_minute_needs = 4
# Minutes that may be missing from the hour (peak wind) or the 6 or 24 hours (max/min, rain totals)
# before that group is left out.
max_missing_min = 15

[wind_check]
# A minute is bad if the vane shows no scatter at all (SD at or below stuck_sd_deg) with the propeller
# turning at stuck_speed_ms or more. This many in a row and the sensor is out until shown to be free.
stuck_sd_deg = 0.05
stuck_speed_ms = 1.0
stuck_minutes = 3
# Propeller stopped for this many minutes while the vane swings (SD above) = propeller iced.
prop_stopped_minutes = 10
prop_stopped_sd_deg = 3.0
# Propeller AND vane completely motionless at or below 0 C for this long = iced, not calm.
# Short limit if rain or snow fell in the last 6 hours, long limit if not. A free sensor in a real calm
# still twitches: on 19 November the longest motionless spell was 11 minutes.
still_minutes_after_precip = 30
still_minutes_dry = 60
# Back in service after this many minutes in a row with vane and propeller both moving,
# or after thaw_minutes above thaw_temp_c with both seen to move.
free_minutes = 10

[gauge_check]
# The gauge is not heated. A tip counts only if PWX1 had rain or snow in the last tip_lag_min minutes.
tip_lag_min = 15
# Gauge is out if PWX1 has seen this many tips' worth of water since the last tip and none came.
# First figure at or below 0 C (ice in the funnel), second above 0 C (blocked funnel).
missed_tips_cold = 2
missed_tips_warm = 5
# A dry spell this long restarts the count.
dry_reset_min = 60
# Back in service after thaw_minutes above thaw_temp_c with no tips (nothing still dripping through).

[thaw]
thaw_temp_c = 1.0
thaw_minutes = 60

[service_log]
# Work on a sensor, copied from the range tech log and changed to UTC. One line per entry:
#   entry = wind or rain | from | to | note
# Data stamped from..to are not used, and the sensor counts as good again right after "to".
# Only make an entry if the log says the sensor was working when the person left it.
# The checks above run whether or not there are entries here.
T1218-T1219 = wind | 2026-11-18 17:41 | 2026-11-18 17:49 | mast lowered, vane and propeller freed and moved by hand
T1221 = rain | 2026-11-18 20:43 | 2026-11-18 20:44 | funnel clear, bucket tipped by hand
```

## XSFR\_cover\_note.docx

[Open the file](output/XSFR_cover_note.docx) · Word document, 38 KB

#### XSFR coded reports, 17 to 19 November 2026: first run

To: Janet Graham From: Rachel Guerrero All times are UTC

The program runs, and xsfr_obs.txt is its output with no hand edits: 71 METARs and 46 SPECIs. **Two things need checking before Pawnee gets the file:** sea-level pressure (decision 1) and the FMH-1 rules (decision 2). Also tell Pawnee that a report with no wind group on the 18th means the wind sensor was iced, not that it was calm.

##### What was left out or thrown away

[TABLE]

**Kept on purpose:** the calm winds on the 19th, 0453 to 1444. The vane and propeller were still twitching in the data, and T1223 says both turned at a touch. Humidity just over 100% in that fog is coded as saturated.

##### What you have to decide before 1 December

1.  **Sea-level pressure.** I used the standard reduction with the 12-hour mean temperature, but we have no approved station table to check it against. Get it checked with the Weather Service, or send SLPNO until it is (one line in the config file). I would not release it unchecked. The altimeter setting does not depend on this.

2.  **FMH-1.** There was no copy in the folder, so I coded its rules from working knowledge. Have someone check the output against the book, above all the 10-knot gust test, PRESRR (I used 0.02 in over 20 minutes) and the pressure-change code.

3.  **When freezing rain ends.** The ICD only says when it begins. I hold it until the rain stops or changes, or the temperature goes above 0.0. Without that, the ice detector melting itself clean would have added 25 false SPECIs on the 18th. If you agree, it should go in the ICD.

4.  **Snow intensity.** I graded it by visibility, as FMH-1 does. The ICD can be read as using the precipitation rate. By rate, all the snow would be light and the 1425 and 1509 SPECIs would go away. I recommend visibility; the config file can switch it.

5.  **Who keeps the service log.** Finished sensor work goes in the config file, in UTC, with start and end times. The program catches icing without it. With no entries for these days, no bad data got through, but 1753 lost its wind and 2053 kept PNO. A late entry also changes reports already sent, so decide whether those are reissued.

6.  **How it runs live.** The program turns files into a report file. Nothing yet runs it every minute or sends the reports. Someone has to own that. The day before the first day must be in the input folder, or the 12- and 24-hour items are left out.

7.  **The next ice storm.** Neither the wind sensor nor the gauge is heated, and we lost 8 1/2 hours of wind when it mattered. Either accept that and tell customers, or fit heated sensors.

## xsfr\_encode.py

[Open the file](output/xsfr_encode.py) · Python code, 41 KB

```
#!/usr/bin/env python3
"""Turn XSFR one-minute files into METAR and SPECI reports.

    python xsfr_encode.py <input folder> <first day> <last day> <output file>

Days are YYYYMMDD (UTC). Follows SFR-MET-004 Rev C (the ICD) and FMH-1.
Station constants and settings are in xsfr_config.ini, next to this file.
Python 3 standard library only.

A report uses only data stamped at or before its own time. What was left out, and why, is listed on
the screen after the run.
"""
import configparser
import csv
import math
import os
import sys
from collections import namedtuple
from datetime import datetime, timedelta

CONFIG_NAME = "xsfr_config.ini"
MINUTE = timedelta(minutes=1)
KT_PER_MS = 3600.0 / 1852.0
INHG_PER_HPA = 1.0 / 33.8638866667
FT_TO_M = 0.3048
MM_PER_TIP = 0.254                      # 0.01 inch, the resolution of the coded groups
TYPES = {"RA", "SN"}                    # the only precipitation PWX1 reports, besides NP

# ICD section 3. The first entry stands for M1/4, anything under 0.25.
VISIBILITY = [(0.25, "1/4"), (0.5, "1/2"), (0.75, "3/4"), (1.0, "1"), (1.25, "1 1/4"),
              (1.5, "1 1/2"), (1.75, "1 3/4"), (2.0, "2"), (2.5, "2 1/2"), (3.0, "3"),
              (4.0, "4"), (5.0, "5"), (6.0, "6"), (7.0, "7"), (8.0, "8"), (9.0, "9"), (10.0, "10")]


# ---------------------------------------------------------------- small helpers

def round_half_up(x):
    """FMH-1 rounding: 1.5 -> 2, -1.5 -> -1, -2.6 -> -3."""
    return int(math.floor(x + 0.5 + 1e-9))


def round_down(x):
    """FMH-1 rounds pressures down to the next reportable value."""
    return int(math.floor(x + 1e-9))


def nearest_low(x, step):
    """Nearest multiple of step; halfway goes to the lower value (FMH-1, cloud heights)."""
    return int(math.ceil(x / float(step) - 0.5 - 1e-9)) * step


def angle_between(a, b):
    return abs((a - b + 180.0) % 360.0 - 180.0)


def mean(values):
    return sum(values) / float(len(values))


def stop(message):
    sys.exit("xsfr_encode: " + message)


# ---------------------------------------------------------------- settings

ServiceEntry = namedtuple("ServiceEntry", "name sensor start end note")


class Settings(object):
    def __init__(self, path):
        cp = configparser.ConfigParser(interpolation=None)
        cp.optionxform = str
        if not cp.read(path, encoding="utf-8"):
            stop("cannot find " + path)
        try:
            self.load(cp)
        except (configparser.Error, ValueError) as err:
            stop("problem in %s: %s" % (path, err))

    def load(self, cp):
        st = cp["station"]
        self.ident = st["identifier"].strip()
        self.field_m = st.getfloat("field_elevation_ft") * FT_TO_M
        self.baro_m = st.getfloat("barometer_elevation_ft") * FT_TO_M
        self.baro_ft = st.getfloat("barometer_elevation_ft")
        self.vane_zero = st.getfloat("vane_zero_true_deg")
        self.lst_offset = st.getfloat("lst_offset_h")
        self.ao = st["ao_group"].strip()
        self.logger_name = cp["files"]["logger_name"].strip()
        self.pwx_name = cp["files"]["pwx_name"].strip()
        self.lead_in_days = cp["files"].getint("lead_in_days")
        self.metar_minute = cp["schedule"].getint("metar_minute")
        co = cp["coding"]
        self.fz_hz = co.getfloat("freezing_rain_hz")
        self.fog_spread = co.getfloat("fog_spread_c")
        self.calm_kt = co.getint("calm_kt")
        self.vis_limits = [3.0, 2.0, 1.0, co.getfloat("speci_vis_minimum_sm")]
        self.ceiling_limits = [3000, 1500, 1000, 500, co.getint("speci_ceiling_minimum_ft")]
        self.send_slp = co.getboolean("send_sea_level_pressure")
        self.snow_by = co["snow_intensity_from"].strip().lower()
        if self.snow_by not in ("visibility", "rate"):
            raise ValueError("snow_intensity_from must be visibility or rate")
        self.turn = co.getfloat("tendency_turn_hpa")
        self.bend = co.getfloat("tendency_bend_hpa")
        self.limits = {}
        for key, text in cp["limits"].items():
            low, high = text.split(",")
            self.limits[key] = (float(low), float(high))
        self.need5 = cp["averages"].getint("five_minute_needs")
        self.max_missing = cp["averages"].getint("max_missing_min")
        w = cp["wind_check"]
        self.stuck_sd = w.getfloat("stuck_sd_deg")
        self.stuck_ms = w.getfloat("stuck_speed_ms")
        self.stuck_min = w.getint("stuck_minutes")
        self.prop_min = w.getint("prop_stopped_minutes")
        self.prop_sd = w.getfloat("prop_stopped_sd_deg")
        self.still_precip = w.getint("still_minutes_after_precip")
        self.still_dry = w.getint("still_minutes_dry")
        self.free_min = w.getint("free_minutes")
        g = cp["gauge_check"]
        self.tip_lag = g.getint("tip_lag_min")
        self.missed_cold = g.getfloat("missed_tips_cold")
        self.missed_warm = g.getfloat("missed_tips_warm")
        self.dry_reset = g.getint("dry_reset_min")
        self.thaw_c = cp["thaw"].getfloat("thaw_temp_c")
        self.thaw_min = cp["thaw"].getint("thaw_minutes")
        self.service = []
        if cp.has_section("service_log"):
            for name, text in cp["service_log"].items():
                parts = [p.strip() for p in text.split("|")]
                if len(parts) < 3 or parts[0] not in ("wind", "rain"):
                    raise ValueError("service_log entry %s: need wind or rain | from | to | note" % name)
                start, end = [datetime.strptime(p, "%Y-%m-%d %H:%M") for p in parts[1:3]]
                if end < start:
                    raise ValueError("service_log entry %s ends before it starts" % name)
                self.service.append(ServiceEntry(name, parts[0], start, end, " ".join(parts[3:])))


# ---------------------------------------------------------------- reading the files

class Minute(object):
    """One minute of data. None means missing."""
    __slots__ = ("logger", "temp", "rh", "pres", "ws", "wmax", "wmin", "wdir", "wsd", "rain",
                 "vis", "ptype", "rate", "ice", "ts", "sky")

    def __init__(self):
        self.logger = False
        for name in self.__slots__[1:]:
            setattr(self, name, None)


NO_DATA = Minute()


def number(text, limits):
    try:
        x = float(text)
    except (TypeError, ValueError):
        return None
    return x if limits[0] <= x <= limits[1] else None      # also drops NaN


def parse_sky(text):
    """'BKN2340 OVC4780' -> [('BKN', 2340), ('OVC', 4780)]; CLR -> []; unreadable -> None."""
    text = (text or "").strip().upper()
    if text == "CLR":
        return []
    layers = []
    for part in text.split():
        amount = part[:2] if part.startswith("VV") else part[:3]
        height = part[len(amount):]
        if amount not in ("FEW", "SCT", "BKN", "OVC", "VV") or not height.isdigit():
            return None
        layers.append((amount, int(height)))
    return layers or None


def read_table(path, header_start):
    """Rows as dictionaries, keyed by the column names on the line that starts with header_start."""
    rows, names = [], None
    with open(path, "r", encoding="ascii", errors="replace", newline="") as f:
        for row in csv.reader(f):
            if names is None:
                if row and row[0].strip() == header_start:
                    names = [c.strip() for c in row]
            elif row:
                rows.append(dict(zip(names, row)))
    if names is None:
        stop("%s has no line starting with %s" % (path, header_start))
    return rows


def read_logger(path, data, lim):
    columns = (("temp", "AirTC_Avg", "air_temp_c"), ("rh", "RH_Avg", "humidity_pct"),
               ("pres", "BP_hPa_Avg", "pressure_hpa"), ("ws", "WS_ms_Avg", "wind_ms"),
               ("wmax", "WS_ms_Max", "wind_ms"), ("wmin", "WS_ms_Min", "wind_ms"),
               ("wdir", "WD_deg_Avg", "direction_deg"), ("wsd", "WD_deg_SD", "direction_deg"),
               ("rain", "Rain_in_Tot", "rain_in"))
    for row in read_table(path, "TIMESTAMP"):
        try:
            t = datetime.strptime(row["TIMESTAMP"][:19], "%Y-%m-%d %H:%M:%S")
        except (TypeError, ValueError):
            continue                    # units and process lines, or a damaged stamp
        m = data.setdefault(t, Minute())
        m.logger = True
        for attr, column, key in columns:
            setattr(m, attr, number(row.get(column), lim[key]))


def read_pwx(path, data, lim):
    for row in read_table(path, "utc"):
        try:
            t = datetime.strptime(row["utc"].strip().rstrip("Z"), "%Y-%m-%dT%H:%M:%S")
        except (AttributeError, ValueError):
            continue
        m = data.setdefault(t, Minute())
        m.vis = number(row.get("vis_sm"), lim["visibility_sm"])
        ptype = (row.get("ptype") or "").strip().upper()
        m.ptype = ptype if ptype in TYPES or ptype == "NP" else None
        m.rate = number(row.get("rate_mmh"), lim["rate_mmh"])
        m.ice = number(row.get("ice_hz"), lim["ice_hz"])
        ts = number(row.get("ts_flag"), (0, 1))
        m.ts = None if ts is None else ts == 1
        m.sky = parse_sky(row.get("sky"))


def load(folder, first, last, cfg):
    """Read the days asked for and the unbroken run of days before them. Returns data, first minute, warnings."""
    def paths(day):
        stamp = day.strftime("%Y%m%d")
        return [os.path.join(folder, n.format(day=stamp)) for n in (cfg.logger_name, cfg.pwx_name)]

    start = first
    while (first - start).days < cfg.lead_in_days and all(map(os.path.isfile, paths(start - timedelta(1)))):
        start -= timedelta(1)
    warnings = []
    if start == first:
        warnings.append("no files for the day before %s: groups that look back have less to go on"
                        % first.strftime("%Y%m%d"))
    data, day, found = {}, start, 0
    while day <= last:
        for path, reader in zip(paths(day), (read_logger, read_pwx)):
            if os.path.isfile(path):
                reader(path, data, cfg.limits)
                found += 1
            else:
                warnings.append("file not found: " + path)
        day += timedelta(1)
    if not found or not data:
        stop("no data files for those days in " + folder)
    return data, start, warnings


# ---------------------------------------------------------------- sensor checks

class Checks(object):
    """Minute-by-minute checks on the two sensors that ice up. Never looks ahead."""

    def __init__(self, data, cfg):
        self.data, self.cfg = data, cfg
        self.wind_ok = set()            # minutes whose wind can be used
        self.tips = {}                  # minutes with gauge catch that counts, hundredths of an inch
        self.precip = set()             # minutes with precipitation
        self.unmeasured = set()         # minutes with precipitation the gauge did not measure
        self.notes = []                 # (time, text)
        # wind
        self.wind_out = None            # None, or 'iced' / 'still'
        self.stuck_run = self.prop_run = self.still_run = self.free_run = 0
        self.still_dir = None
        self.moves = []                 # minutes since the sensor went out in which both parts moved
        self.thaw_run = 0
        # gauge
        self.gauge_out = False
        self.seen_mm = 0.0              # PWX1 water since the last tip (used only as a blockage check)
        self.since_tip = []
        self.dry_run = 0
        self.no_tip_run = 0
        self.last_precip = None
        self.last_pwx = None
        self.rejected = []

    def note(self, t, text):
        self.notes.append((t, text))

    def service(self, sensor, t):
        """(entry covering t, entry that ended in the minute before t)"""
        now = done = None
        for e in self.cfg.service:
            if e.sensor == sensor:
                if e.start <= t <= e.end:
                    now = e
                elif e.end == t - MINUTE:
                    done = e
        return now, done

    def step(self, t, temp5):
        m = self.data.get(t, NO_DATA)
        if temp5 is not None:
            self.thaw_run = self.thaw_run + 1 if temp5 > self.cfg.thaw_c else 0
        if m.ptype is not None:
            self.last_pwx = t
        if m.ptype in TYPES:
            self.precip.add(t)
            self.last_precip = t
        self.step_wind(t, m, temp5)
        self.step_gauge(t, m, temp5)

    def step_wind(self, t, m, temp5):
        cfg = self.cfg
        now, done = self.service("wind", t)
        if done:
            if self.wind_out:
                self.note(t, "wind back in service (service log %s)" % done.name)
            self.wind_out = None
            self.stuck_run = self.prop_run = self.still_run = self.free_run = 0
        if None in (m.ws, m.wmax, m.wmin, m.wdir, m.wsd):
            self.free_run = 0
            return
        if now:
            return
        freezing = temp5 is not None and temp5 <= 0.0
        quiet = m.wsd <= cfg.stuck_sd
        stuck = quiet and m.ws >= cfg.stuck_ms
        self.stuck_run = self.stuck_run + 1 if stuck else 0
        self.prop_run = self.prop_run + 1 if m.wmax == 0 and m.wsd > cfg.prop_sd and freezing else 0
        if quiet and m.wmax == 0 and freezing:
            same = self.still_dir is not None and angle_between(m.wdir, self.still_dir) <= 0.3
            self.still_run = self.still_run + 1 if same else 1
            if not same:
                self.still_dir = m.wdir
        else:
            self.still_run, self.still_dir = 0, None
        both = m.wsd > cfg.stuck_sd and m.wmax > 0
        self.free_run = self.free_run + 1 if both and m.wmin > 0 else 0

        if self.wind_out:
            if both:
                self.moves.append(t)
            hour_ago = t - timedelta(minutes=60)
            thawed = self.thaw_run >= cfg.thaw_min and sum(x > hour_ago for x in self.moves) >= 3
            if self.free_run >= cfg.free_min or thawed or (self.wind_out == "still" and both):
                self.note(t, "wind back in service (vane and propeller moving freely)")
                self.wind_out = None
                for k in range(self.free_run):
                    self.wind_ok.add(t - k * MINUTE)
            return
        wet = self.last_precip is not None and t - self.last_precip <= timedelta(hours=6)
        if self.stuck_run >= cfg.stuck_min:
            self.wind_out = "iced"
            self.note(t - (cfg.stuck_min - 1) * MINUTE, "wind out: vane stuck with the propeller turning")
        elif self.prop_run >= cfg.prop_min:
            self.wind_out = "iced"
            self.note(t, "wind out: propeller stopped with the vane swinging")
        elif self.still_run >= (cfg.still_precip if wet else cfg.still_dry):
            self.wind_out = "iced" if wet else "still"
            self.note(t, "wind out: vane and propeller motionless below freezing")
        if self.wind_out:
            self.moves = []
        elif not stuck:
            self.wind_ok.add(t)

    def step_gauge(self, t, m, temp5):
        cfg = self.cfg
        now, done = self.service("rain", t)
        if done:
            if self.gauge_out:
                self.note(t, "rain gauge back in service (service log %s)" % done.name)
            self.gauge_out = False
            self.seen_mm, self.since_tip, self.no_tip_run = 0.0, [], 0
        tip = 0 if m.rain is None else round_half_up(m.rain * 100)
        wet_now = m.ptype in TYPES
        self.no_tip_run = 0 if tip else self.no_tip_run + 1
        lag = timedelta(minutes=cfg.tip_lag)
        recent = self.last_precip is not None and t - self.last_precip <= lag
        pwx_known = self.last_pwx is not None and t - self.last_pwx <= lag

        if tip:
            if now:
                self.rejected.append((t, tip, "work on gauge"))
            elif self.gauge_out:
                self.rejected.append((t, tip, "gauge out"))
            elif pwx_known and not recent:
                self.rejected.append((t, tip, "no precipitation at PWX1"))
            else:
                self.tips[t] = tip
                self.seen_mm, self.since_tip = 0.0, []

        if wet_now:
            self.dry_run = 0
            if not tip:
                self.seen_mm += (m.rate or 0.0) / 60.0
            self.since_tip.append(t)
            if m.rain is None or now or self.gauge_out:
                self.unmeasured.add(t)
        else:
            self.dry_run += 1
            if self.dry_run >= cfg.dry_reset:
                self.seen_mm, self.since_tip = 0.0, []

        if self.gauge_out:
            if self.thaw_run >= cfg.thaw_min and self.no_tip_run >= cfg.thaw_min and not wet_now:
                self.gauge_out = False
                self.seen_mm, self.since_tip = 0.0, []
                self.note(t, "rain gauge back in service (thawed, nothing dripping through)")
            return
        missed = self.seen_mm / MM_PER_TIP
        freezing = temp5 is not None and temp5 <= 0.0
        if m.ptype == "SN":
            self.gauge_out = True
            self.unmeasured.add(t)
            self.note(t, "rain gauge out: snow into an unheated gauge")
        elif missed >= (cfg.missed_cold if freezing else cfg.missed_warm):
            self.gauge_out = True
            self.unmeasured.update(self.since_tip)
            self.note(t, "rain gauge out: rain falling and no tips" + (", below freezing" if freezing else ""))


# ---------------------------------------------------------------- the encoder

Report = namedtuple("Report", "time kind text reasons left_out")


class Encoder(object):
    def __init__(self, data, cfg, start, end):
        self.data, self.cfg, self.start, self.end = data, cfg, start, end
        self.checks = Checks(data, cfg)
        self.temp5, self.rh5, self.wind2 = {}, {}, {}
        self.ptype = None               # coded type now: '', RA, FZRA, SN; None before any data
        self.ts = None
        self.events = []                # (time, RA/FZRA/SN/TS, B/E)
        self.unsure = []                # times a begin or end fell in a break in the PWX1 data
        self.pwx_gap = False
        self.shifts = []                # (time met, time began)
        self.shifting = False
        self.shift_floor = start
        self.last = None                # what the last report said, for the SPECI tests
        self.last_metar = None
        self.missed = []

    def at(self, t):
        return self.data.get(t, NO_DATA)

    # ---- means

    def five_minute(self, t, name):
        vals = [getattr(self.at(t - k * MINUTE), name) for k in range(5)]
        vals = [v for v in vals if v is not None]
        return mean(vals) if len(vals) >= self.cfg.need5 else None

    def two_minute_wind(self, t):
        """(true direction, speed in whole knots) or None."""
        pair = (t, t - MINUTE)
        if any(x not in self.checks.wind_ok for x in pair):
            return None
        east = north = speed = 0.0
        for x in pair:
            m = self.at(x)
            a = math.radians(m.wdir + self.cfg.vane_zero)
            east += m.ws * math.sin(a)
            north += m.ws * math.cos(a)
            speed += m.ws / 2.0
        return math.degrees(math.atan2(east, north)) % 360.0, round_half_up(speed * KT_PER_MS)

    def dew_point(self, temp, rh):
        """Over water, also below freezing (FMH-1). Humidity a little over 100 counts as 100."""
        if temp is None or rh is None or rh <= 0:
            return None
        g = math.log(min(rh, 100.0) / 100.0) + 17.625 * temp / (243.04 + temp)
        return min(temp, 243.04 * g / (17.625 - g))

    # ---- pressure

    def altimeter(self, pres):
        """Standard-atmosphere altimeter setting (ASOS form), inches. The height is the barometer's own."""
        return ((pres * INHG_PER_HPA) ** 0.1903 + 1.313e-5 * self.cfg.baro_ft) ** (1.0 / 0.1903)

    def column(self, pres, height_m, temp, dew, mid_lapse_m):
        """Pressure at the bottom of a column height_m deep (Manual of Barometry reduction)."""
        es = 6.1094 * math.exp(17.625 * dew / (243.04 + dew))
        h = self.cfg.field_m
        ch = 2.8322e-9 * h * h + 2.225e-5 * h + 0.10743
        tmv = 273.15 + temp + 0.0065 * mid_lapse_m / 2.0 + es * ch
        return pres * 10.0 ** (0.0148275 * height_m / tmv)

    def sea_level(self, t):
        """Reduced with the mean of the temperature now and 12 hours ago. No plateau correction."""
        pres, now, then = self.at(t).pres, self.temp5.get(t), self.temp5.get(t - timedelta(hours=12))
        dew = self.dew_point(now, self.rh5.get(t))
        if None in (pres, now, then, dew):
            return None
        return self.column(pres, self.cfg.baro_m, (now + then) / 2.0, dew, self.cfg.field_m)

    def rapid(self, t):
        """0.06 inch per hour or more, and 0.02 inch or more in all: 0.02 inch in the last 20 minutes."""
        now, before = self.at(t).pres, self.at(t - timedelta(minutes=20)).pres
        if now is None or before is None:
            return None
        change = self.altimeter(now) - self.altimeter(before)
        return "PRESRR" if change >= 0.02 else "PRESFR" if change <= -0.02 else None

    def tendency(self, t):
        series = [self.at(t - timedelta(minutes=k)).pres for k in range(180, -1, -1)]
        if series[0] is None or series[-1] is None:
            return None
        first, final = series[0], series[-1]
        vals = [v for v in series if v is not None]
        tenths = round_half_up(abs(final - first) * 10)
        peak = max(vals) - max(first, final)
        dip = min(first, final) - min(vals)
        mid = series[90]
        bend = None if mid is None else (final - mid) - (mid - first)
        turn, big = self.cfg.turn, self.cfg.bend
        if tenths == 0:
            code = 0 if peak >= turn and peak >= dip else 5 if dip >= turn else 4
        elif final > first:
            if peak >= turn and peak >= dip:
                code = 0
            elif dip >= turn or (bend is not None and bend >= big):
                code = 3
            else:
                code = 1 if bend is not None and bend <= -big else 2
        else:
            if dip >= turn and dip >= peak:
                code = 5
            elif peak >= turn or (bend is not None and bend <= -big):
                code = 8
            else:
                code = 6 if bend is not None and bend >= big else 7
        return "5%d%03d" % (code, tenths)

    # ---- things that begin and end

    def step_weather(self, t):
        m = self.at(t)
        if m.ptype is None:
            self.pwx_gap = True
        else:
            temp, new = self.temp5.get(t), m.ptype
            if new == "NP":
                new = ""
            elif new == "RA":
                going = self.ptype == "FZRA"
                if temp is None:
                    freezing = going
                else:
                    iced = m.ice is not None and m.ice <= self.cfg.fz_hz
                    # The detector melts itself clean every cycle, so once freezing rain has begun it
                    # goes on until the rain stops, changes, or the temperature is above 0.0.
                    freezing = temp <= 0.0 and (iced or going)
                new = "FZRA" if freezing else "RA"
            if self.ptype is not None and new != self.ptype:
                if self.pwx_gap:
                    self.unsure.append(t)
                else:
                    if self.ptype:
                        self.events.append((t, self.ptype, "E"))
                    if new:
                        self.events.append((t, new, "B"))
            self.ptype = new
            self.pwx_gap = False
        if m.ts is not None:
            if self.ts is not None and m.ts != self.ts:
                if self.at(t - MINUTE).ts is None:
                    self.unsure.append(t)
                else:
                    self.events.append((t, "TS", "B" if m.ts else "E"))
            self.ts = m.ts

    def step_shift(self, t):
        """Wind shift: 45 degrees or more in under 15 minutes, 10 knots or more throughout."""
        now = self.wind2.get(t)
        if now is None or now[1] < 10:
            self.shifting = False
            self.shift_floor = t
            return False
        if self.shifting:               # same shift still going; wait for the wind to settle
            before = self.wind2.get(t - 2 * MINUTE)
            if before and angle_between(now[0], before[0]) <= 15.0:
                self.shifting = False
                self.shift_floor = t
            return False
        for k in range(1, 15):
            x = t - k * MINUTE
            ref = self.wind2.get(x)
            if x < self.shift_floor or ref is None or ref[1] < 10:
                return False
            if angle_between(now[0], ref[0]) >= 45.0:
                self.shifts.append((t, x + MINUTE))
                self.shifting = True
                return True
        return False

    # ---- coded elements

    def weather_group(self, t, vis_value, spread):
        """Present weather and obscuration. Returns (text, complete)."""
        m = self.at(t)
        complete = m.ptype is not None and m.ts is not None
        groups = []
        kind = self.ptype if m.ptype is not None else ""
        mark = ""
        if kind:
            if kind == "SN" and self.cfg.snow_by == "visibility":
                if vis_value is None:
                    complete = False
                else:
                    mark = "+" if vis_value <= 0.25 else "" if vis_value <= 0.5 else "-"
            elif m.rate is None:
                complete = False
            else:
                inches = m.rate / 25.4
                mark = "+" if inches > 0.30 else "" if inches > 0.10 else "-"
            if kind == "RA" and m.ice is None and (self.temp5.get(t) is None or self.temp5[t] <= 0.0):
                complete = False        # cannot tell rain from freezing rain
            if m.ts and kind == "FZRA":  # one descriptor per group, thunderstorm first
                groups.extend(["TS", mark + kind])
            else:
                groups.append(mark + ("TS" if m.ts else "") + kind)
        elif m.ts:
            groups.append("TS")
        if vis_value is not None and vis_value < 7.0:
            if spread is None:
                complete = False
            elif spread <= self.cfg.fog_spread + 1e-9:
                if vis_value > 0.5:
                    groups.append("BR")
                else:
                    groups.append("FZFG" if self.temp5[t] < 0.0 else "FG")
            elif not kind and m.ptype is not None:
                groups.append("HZ")
        return " ".join(groups), complete, mark

    @staticmethod
    def visibility(vis):
        """(value used in the SPECI tests, coded text)"""
        if vis < 0.25:
            return 0.0, "M1/4SM"
        best = VISIBILITY[0]
        for item in VISIBILITY:
            if abs(item[0] - vis) < abs(best[0] - vis) - 1e-9:      # halfway stays with the lower
                best = item
        return best[0], best[1] + "SM"

    @staticmethod
    def sky(layers):
        """Reportable layers [(amount, feet)] after FMH-1 rounding, at most three."""
        out = []
        for amount, feet in layers:
            step = 100 if feet <= 5000 else 500 if feet <= 10000 else 1000
            feet = nearest_low(feet, step)
            if out and out[-1][1] == feet:
                out[-1] = (amount, feet)
            else:
                out.append((amount, feet))
        if len(out) > 3:
            ceilings = [x for x in out if x[0] in ("BKN", "OVC", "VV")]
            out = out[:3] if not ceilings or ceilings[0] in out[:3] else out[:2] + ceilings[:1]
        return out

    @staticmethod
    def signed(value, width, minus, plus=""):
        return (minus if value < 0 else plus) + "%0*d" % (width, abs(value))

    def clock(self, when, report_time):
        same = (when.date(), when.hour) == (report_time.date(), report_time.hour)
        return when.strftime("%M" if same else "%H%M")

    def observe(self, t):
        """Everything the SPECI tests and the body need at minute t."""
        m = self.at(t)
        ob = {"vis": None, "layers": None, "ceiling": None, "wind": self.wind2.get(t)}
        if m.vis is not None:
            ob["vis"], ob["vis_text"] = self.visibility(m.vis)
        if m.sky is not None:
            ob["layers"] = self.sky(m.sky)
            ceilings = [h for a, h in ob["layers"] if a in ("BKN", "OVC", "VV")]
            ob["ceiling"] = ceilings[0] if ceilings else 99999
            ob["low_layer"] = any(h < 1000 for a, h in ob["layers"] if a != "VV")
        temp = self.temp5.get(t)
        ob["dew"] = self.dew_point(temp, self.rh5.get(t))
        spread = None if ob["dew"] is None else temp - ob["dew"]
        ob["wx"], ob["wx_ok"], ob["mark"] = self.weather_group(t, ob["vis"], spread)
        ob["ptype"] = None if m.ptype is None else self.ptype
        ob["ts"] = m.ts
        return ob

    # ---- SPECI tests, against the last report sent

    def speci_reasons(self, ob, shift):
        last, why = self.last, []

        def crossed(new, old, limits):
            return [x for x in limits if (new < x) != (old < x)]

        if shift:
            why.append("wind shift")
        if ob["vis"] is not None and last["vis"] is not None and \
                crossed(ob["vis"], last["vis"], self.cfg.vis_limits):
            why.append("visibility")
        if ob["ceiling"] is not None and last["ceiling"] is not None:
            if crossed(ob["ceiling"], last["ceiling"], self.cfg.ceiling_limits):
                why.append("ceiling")
            if ob["low_layer"] and not last["low_layer"]:
                why.append("layer below 1,000 ft")
        if ob["ts"] is not None and last["ts"] is not None and ob["ts"] != last["ts"]:
            why.append("thunderstorm " + ("began" if ob["ts"] else "ended"))
        if ob["ptype"] is not None and last["ptype"] is not None:
            for kind in ("FZRA", "SN"):
                a, b = last["ptype"] == kind, ob["ptype"] == kind
                if a != b:
                    why.append(kind + (" began" if b else " ended"))
                elif b and ob["mark"] != last["mark"]:
                    why.append(kind + " intensity")
        return why

    # ---- sums and extremes over a period

    def minutes(self, t, count):
        return [t - k * MINUTE for k in range(count) if t - k * MINUTE >= self.start]

    def rain_total(self, t, count):
        """('none' | 'unknown' | 'missing' | 'amount', hundredths) for the count minutes ending at t."""
        span = self.minutes(t, count)
        c = self.checks
        if any(x in c.unmeasured for x in span):
            return "unknown", 0
        lost = count - len(span) + sum(self.at(x).ptype is None for x in span)
        if lost > self.cfg.max_missing:
            return "missing", 0
        total = sum(c.tips.get(x, 0) for x in span)
        if not total and not any(x in c.precip for x in span):
            return "none", 0
        return "amount", total

    def extremes(self, t, count):
        vals = [self.temp5.get(x) for x in self.minutes(t, count)]
        vals = [v for v in vals if v is not None]
        if count - len(vals) > self.cfg.max_missing:
            return None
        return tuple(self.signed(round_half_up(v * 10), 3, "1", "0") for v in (max(vals), min(vals)))

    # ---- one report

    def build(self, t, kind, ob, reasons):
        cfg, c, m = self.cfg, self.checks, self.at(t)
        metar = kind == "METAR"
        since = self.last_metar or self.start - MINUTE
        left, flag = [], [False]

        def leave_out(text):
            left.append(text)
            flag[0] = True

        body = [kind, cfg.ident, t.strftime("%d%H%MZ"), "AUTO"]

        # wind
        wind = ob["wind"]
        if wind is None:
            leave_out("wind")
        elif wind[1] <= cfg.calm_kt:
            body.append("00000KT")
        else:
            ten = [x for x in self.minutes(t, 10) if x in c.wind_ok]
            peak = max(self.at(x).wmax for x in ten) * KT_PER_MS
            lull = min(self.at(x).wmin for x in ten) * KT_PER_MS
            gust = "G%02d" % round_half_up(peak) if peak - lull >= 10.0 - 1e-9 else ""
            body.append("%03d%02d%sKT" % ((round_half_up(wind[0] / 10.0) * 10) % 360 or 360, wind[1], gust))
            if len(ten) < 10:
                left.append("note: gust test had only %d of 10 minutes" % len(ten))

        # visibility, weather, sky
        if ob["vis"] is None:
            leave_out("visibility")
        else:
            body.append(ob["vis_text"])
        if ob["wx"]:
            body.append(ob["wx"])
        if not ob["wx_ok"]:
            leave_out("present weather (all or part)")
        if ob["layers"] is None:
            leave_out("sky")
        elif not ob["layers"]:
            body.append("CLR")
        else:
            body.extend("%s%03d" % (a, h // 100) for a, h in ob["layers"])

        # temperature and dew point
        temp, dew, tgroup = self.temp5.get(t), ob["dew"], None
        if temp is None:
            leave_out("temperature and dew point")
        else:
            tenths = round_half_up(temp * 10)
            text = self.whole(temp, tenths) + "/"
            tgroup = "T" + self.signed(tenths, 3, "1", "0")
            if dew is None:
                leave_out("dew point")
            else:
                dtenths = round_half_up(dew * 10)
                text += self.whole(dew, dtenths)
                tgroup += self.signed(dtenths, 3, "1", "0")
            body.append(text)
        if m.pres is None:
            leave_out("altimeter")
        else:
            body.append("A%04d" % round_down(self.altimeter(m.pres) * 100))

        # remarks, FMH-1 order
        rmk = ["RMK", cfg.ao]
        span = self.minutes(t, int((t - since).total_seconds() // 60))
        if metar:
            good = [x for x in span if x in c.wind_ok]
            if good:
                top = max(good, key=lambda x: (self.at(x).wmax, x))
                kt = round_half_up(self.at(top).wmax * KT_PER_MS)
                if kt > 25:
                    if len(span) - len(good) > cfg.max_missing:
                        leave_out("peak wind (wind out for %d of %d min)" % (len(span) - len(good), len(span)))
                    else:
                        d = (round_half_up((self.at(top).wdir + cfg.vane_zero) / 10.0) * 10) % 360 or 360
                        rmk.append("PK WND %03d%02d/%s" % (d, kt, self.clock(top, t)))
        shifts = [b for met, b in self.shifts if met > since]
        if shifts:
            rmk.append("WSHFT " + self.clock(shifts[-1], t))
        for kinds in (("RA", "FZRA", "SN"), ("TS",)):
            order, text = [], {}
            for when, what, edge in self.events:
                if when > since and what in kinds:
                    if what not in text:
                        order.append(what)
                        text[what] = what
                    text[what] += edge + self.clock(when, t)
            if order:
                rmk.append("".join(text[k] for k in order))
        if any(x > since for x in self.unsure):
            leave_out("a begin or end time (break in PWX1 data)")
        fast = self.rapid(t)
        if fast:
            rmk.append(fast)
        if metar:
            slp = self.sea_level(t)
            if not cfg.send_slp:
                rmk.append("SLPNO")
            elif slp is None:
                rmk.append("SLPNO")
                leave_out("sea-level pressure")
            else:
                rmk.append("SLP%03d" % (round_down(slp * 10) % 1000))

        state, total = self.rain_total(t, len(span))
        pno = c.gauge_out or state == "unknown"
        if pno:
            left.append("hourly rain (PNO)")
        elif state == "amount":
            rmk.append("P%04d" % total)
        if metar:
            rmk.extend(self.long_groups(t, tgroup, left, leave_out))
        elif tgroup:
            rmk.append(tgroup)
        if pno:
            rmk.append("PNO")
        if flag[0]:
            rmk.append("$")
        return Report(t, kind, " ".join(body + rmk), reasons, left)

    @staticmethod
    def whole(value, tenths):
        """Whole degrees for the body. M goes with the sign of the value in tenths, so it matches the T group."""
        return ("M" if tenths < 0 else "") + "%02d" % abs(round_half_up(value))

    def long_groups(self, t, tgroup, left, leave_out):
        """6RRRR, 7RRRR, T, 1, 2, 4 and 5 groups, for the METARs that carry them."""
        out = []
        hour = (t + timedelta(minutes=60 - self.cfg.metar_minute)).hour     # the hour the report is for
        local = (hour + self.cfg.lst_offset) % 24
        if hour % 3 == 0:
            span = 6 if hour % 6 == 0 else 3
            state, total = self.rain_total(t, span * 60)
            if state == "unknown":
                out.append("6////")
                left.append("%d-hour rain coded 6////" % span)
            elif state == "missing":
                leave_out("%d-hour rain" % span)
            elif state == "amount":
                out.append("6%04d" % total)
        if hour == 12:
            state, total = self.rain_total(t, 1440)
            if state == "unknown":
                out.append("7////")
                left.append("24-hour rain coded 7////")
            elif state == "missing":
                leave_out("24-hour rain")
            elif total:
                out.append("7%04d" % total)
        if tgroup:
            out.append(tgroup)
        if hour % 6 == 0:
            pair = self.extremes(t, 360)
            if pair:
                out.extend(["1" + pair[0], "2" + pair[1]])
            else:
                leave_out("6-hour max and min temperature")
        if local == 0:
            pair = self.extremes(t, 1440)
            if pair:
                out.append("4" + pair[0] + pair[1])
            else:
                leave_out("24-hour max and min temperature")
        if hour % 3 == 0:
            text = self.tendency(t)
            if text:
                out.append(text)
            else:
                leave_out("3-hour pressure change")
        return out

    # ---- run

    def run(self):
        reports, t = [], self.start + MINUTE
        while t <= self.end:
            self.temp5[t] = self.five_minute(t, "temp")
            self.rh5[t] = self.five_minute(t, "rh")
            self.checks.step(t, self.temp5[t])
            self.wind2[t] = self.two_minute_wind(t)
            self.step_weather(t)
            shift = self.step_shift(t)
            metar = t.minute == self.cfg.metar_minute
            if not self.at(t).logger:
                if metar:
                    self.missed.append(t)
                t += MINUTE
                continue                # no logger record: no METAR (ICD 4.1), and any SPECI waits
            ob = self.observe(t)
            reasons = [] if metar or self.last is None else self.speci_reasons(ob, shift)
            if metar or reasons:
                reports.append(self.build(t, "METAR" if metar else "SPECI", ob, reasons))
                previous = self.last or {}
                # An element missing from this report is still compared with the last value that was sent.
                for keys in (("vis",), ("ceiling", "low_layer"), ("ts",), ("ptype", "mark")):
                    if ob[keys[0]] is None and previous:
                        for k in keys:
                            ob[k] = previous.get(k)
                self.last = ob
                if metar:
                    self.last_metar = t
            t += MINUTE
        return reports


# ---------------------------------------------------------------- command line

def main(argv):
    if len(argv) != 5:
        stop("use: python xsfr_encode.py <input folder> <first day> <last day> <output file>")
    folder, first, last, out_path = argv[1:]
    try:

… (the rest is in the original file)
```

## xsfr\_obs.txt

[Open the file](output/xsfr_obs.txt) · text, 11 KB

```
METAR XSFR 170053Z AUTO 17009KT 10SM CLR 16/10 A2988 RMK AO2 SLP118 T01600101
METAR XSFR 170153Z AUTO 16010KT 10SM CLR 15/10 A2987 RMK AO2 SLP114 T01530102
METAR XSFR 170253Z AUTO 17009KT 10SM CLR 15/10 A2986 RMK AO2 SLP110 T01460100 57011
METAR XSFR 170353Z AUTO 17009KT 10SM CLR 14/10 A2985 RMK AO2 SLP105 T01390098
METAR XSFR 170453Z AUTO 17009KT 10SM CLR 13/10 A2984 RMK AO2 SLP099 T01320096
METAR XSFR 170553Z AUTO 17008KT 10SM CLR 13/10 A2983 RMK AO2 SLP094 T01270097 10166 20127 402080074 57013
METAR XSFR 170653Z AUTO 19007KT 10SM CLR 12/09 A2981 RMK AO2 SLP089 T01200095
METAR XSFR 170753Z AUTO 18007KT 10SM CLR 12/09 A2981 RMK AO2 SLP086 T01150093
METAR XSFR 170853Z AUTO 19007KT 10SM CLR 11/09 A2979 RMK AO2 SLP081 T01110095 57011
METAR XSFR 170953Z AUTO 24005KT 10SM CLR 11/09 A2978 RMK AO2 SLP079 T01070093
METAR XSFR 171053Z AUTO 19006KT 10SM CLR 10/09 A2977 RMK AO2 SLP076 T01020094
SPECI XSFR 171106Z AUTO 18006KT 8SM BKN008 10/09 A2976 RMK AO2 T01010092
METAR XSFR 171153Z AUTO 18008KT 4SM BR OVC009 10/09 A2976 RMK AO2 SLP074 70005 T00970089 10126 20097 57011
METAR XSFR 171253Z AUTO 18008KT 4SM BR OVC009 10/09 A2974 RMK AO2 SLP069 T00980090
SPECI XSFR 171306Z AUTO 18009KT 4SM BR OVC010 10/09 A2974 RMK AO2 T01000094
METAR XSFR 171353Z AUTO 18011KT 5SM BR OVC012 11/10 A2973 RMK AO2 SLP063 T01080101
SPECI XSFR 171424Z AUTO 18012KT 7SM OVC015 11/10 A2972 RMK AO2 T01140102
METAR XSFR 171453Z AUTO 18013KT 9SM OVC020 12/10 A2971 RMK AO2 SLP057 T01190101 57016
SPECI XSFR 171536Z AUTO 18016G22KT 10SM OVC030 13/11 A2970 RMK AO2 T01350107
METAR XSFR 171553Z AUTO 19015G19KT 10SM BKN031 14/11 A2969 RMK AO2 SLP050 T01410110
METAR XSFR 171653Z AUTO 19018G28KT 10SM BKN034 17/12 A2968 RMK AO2 PK WND 19028/52 SLP044 T01660119
METAR XSFR 171753Z AUTO 19019G26KT 10SM BKN031 19/13 A2966 RMK AO2 PK WND 20028/13 SLP036 T01920128 10192 20094 57015
METAR XSFR 171853Z AUTO 20017G28KT 10SM BKN034 21/13 A2965 RMK AO2 PK WND 19030/29 SLP030 T02100128
METAR XSFR 171953Z AUTO 20020G29KT 10SM SCT040 23/14 A2963 RMK AO2 PK WND 20036/41 SLP023 T02280138
METAR XSFR 172053Z AUTO 21021G27KT 10SM SCT043 24/15 A2962 RMK AO2 PK WND 20030/1957 SLP017 T02400146 57015
SPECI XSFR 172133Z AUTO 27019G29KT 10SM BKN034 OVC065 23/13 A2961 RMK AO2 WSHFT 32 T02270134
SPECI XSFR 172136Z AUTO 33023G30KT 10SM TS BKN033 OVC065 21/13 A2962 RMK AO2 WSHFT 32 TSB36 T02090131
SPECI XSFR 172142Z AUTO 34025G34KT 10SM TS BKN027 OVC060 17/12 A2964 RMK AO2 WSHFT 32 TSB36 PRESRR T01650120
SPECI XSFR 172147Z AUTO 34027G43KT 2 1/2SM TSRA BKN024 OVC041 14/12 A2965 RMK AO2 WSHFT 32 RAB43 TSB36 PRESRR P0001 T01430118
SPECI XSFR 172149Z AUTO 34028G43KT 1 3/4SM TSRA BKN023 OVC040 14/12 A2966 RMK AO2 WSHFT 32 RAB43 TSB36 PRESRR P0002 T01380115
METAR XSFR 172153Z AUTO 35029G43KT 1 1/2SM +TSRA BR BKN022 OVC040 13/11 A2967 RMK AO2 PK WND 34043/47 WSHFT 32 RAB43 TSB36 PRESRR SLP046 P0008 T01270106
SPECI XSFR 172215Z AUTO 35026G34KT 2SM TSRA BR BKN020 OVC037 11/09 A2971 RMK AO2 PRESRR P0027 T01100090
SPECI XSFR 172224Z AUTO 35025G37KT 3SM TSRA BR BKN019 OVC036 10/09 A2973 RMK AO2 PRESRR P0030 T01040086
SPECI XSFR 172226Z AUTO 35025G37KT 3SM RA BR BKN019 OVC036 10/08 A2973 RMK AO2 TSE26 PRESRR P0031 T01030085
METAR XSFR 172253Z AUTO 35022G31KT 6SM -RA BR BKN016 OVC034 09/07 A2977 RMK AO2 PK WND 34040/05 TSE26 PRESRR SLP086 P0034 T00860070
SPECI XSFR 172321Z AUTO 35024G30KT 9SM OVC014 07/06 A2980 RMK AO2 RAE12 P0001 T00740059
METAR XSFR 172353Z AUTO 35019G30KT 10SM OVC012 06/05 A2983 RMK AO2 PK WND 35033/04 RAE12 SLP107 P0001 60043 T00630049 10242 20063 53068
METAR XSFR 180053Z AUTO 01020G26KT 10SM OVC011 05/04 A2985 RMK AO2 PK WND 35031/11 SLP118 T00510038
METAR XSFR 180153Z AUTO 01020G28KT 8SM -RA OVC010 04/03 A2988 RMK AO2 PK WND 36029/0054 RAB41 SLP128 P0001 T00410029
SPECI XSFR 180203Z AUTO 01018G26KT 7SM -RA OVC009 04/03 A2989 RMK AO2 P0000 T00400028
METAR XSFR 180253Z AUTO 36018G26KT 6SM -RA BR OVC009 03/02 A2991 RMK AO2 PK WND 36030/33 SLP137 P0002 60003 T00320020 52028
METAR XSFR 180353Z AUTO 01019G25KT 5SM -RA BR OVC008 02/01 A2994 RMK AO2 PK WND 36029/07 SLP146 P0002 T00220012
METAR XSFR 180453Z AUTO 36020G28KT 5SM BR OVC007 01/00 A2997 RMK AO2 PK WND 01028/20 RAE37 SLP153 P0001 T00130004
METAR XSFR 180553Z AUTO 02023G30KT 4SM -RA BR OVC006 00/M01 A2999 RMK AO2 PK WND 02030/52 RAB40 SLP162 P0001 60007 T00041005 10062 20004 402420004 52027
SPECI XSFR 180611Z AUTO 01020G30KT 4SM -FZRA BR OVC006 M00/M01 A3000 RMK AO2 RAE11FZRAB11 P0002 T10011009
METAR XSFR 180653Z AUTO 02018G25KT 3SM -FZRA BR OVC005 M00/M01 A3002 RMK AO2 PK WND 01030/06 RAE11FZRAB11 SLP169 P0005 T10041013
SPECI XSFR 180703Z AUTO 01018G25KT 2 1/2SM -FZRA BR OVC005 M01/M01 A3002 RMK AO2 P0000 T10051014
SPECI XSFR 180744Z AUTO 02019G26KT 2SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 T10111020 PNO
SPECI XSFR 180746Z AUTO 02018G26KT 1 3/4SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 T10111020 PNO
METAR XSFR 180753Z AUTO 01019G27KT 1 3/4SM FZRA BR OVC005 M01/M02 A3004 RMK AO2 PK WND 02027/50 SLP175 T10121022 PNO
METAR XSFR 180853Z AUTO 01021G28KT 1 3/4SM FZRA BR OVC005 M02/M03 A3006 RMK AO2 PK WND 02028/51 SLP183 6//// T10181027 52022 PNO
SPECI XSFR 180932Z AUTO 1 3/4SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 T10211030 PNO $
METAR XSFR 180953Z AUTO 1 3/4SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 SLP200 T10221031 PNO $
SPECI XSFR 181001Z AUTO 2SM -FZRA BR OVC005 M02/M03 A3008 RMK AO2 T10231032 PNO $
SPECI XSFR 181021Z AUTO 2 1/2SM -FZRA BR OVC004 M02/M03 A3009 RMK AO2 T10241033 PNO $
METAR XSFR 181053Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3011 RMK AO2 SLP212 T10271035 PNO $
METAR XSFR 181153Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3013 RMK AO2 SLP222 6//// 7//// T10321041 10003 21032 52021 PNO $
METAR XSFR 181253Z AUTO 2 1/2SM -FZRA BR OVC004 M03/M04 A3015 RMK AO2 SLP230 T10341044 PNO $
SPECI XSFR 181318Z AUTO 2 1/2SM -SN BR OVC004 M04/M05 A3015 RMK AO2 FZRAE18SNB18 T10361048 PNO $
SPECI XSFR 181328Z AUTO 1 3/4SM -SN BR OVC004 M04/M05 A3016 RMK AO2 FZRAE18SNB18 T10361049 PNO $
METAR XSFR 181353Z AUTO 1SM -SN BR OVC004 M04/M05 A3016 RMK AO2 FZRAE18SNB18 SLP238 T10371050 PNO $
SPECI XSFR 181359Z AUTO 3/4SM -SN BR OVC004 M04/M05 A3017 RMK AO2 T10371050 PNO $
SPECI XSFR 181425Z AUTO 1/2SM SN FZFG OVC004 M04/M05 A3017 RMK AO2 T10381052 PNO $
METAR XSFR 181453Z AUTO 1/2SM SN FZFG OVC004 M04/M05 A3018 RMK AO2 SLP245 6//// T10391053 52018 PNO $
SPECI XSFR 181509Z AUTO 3/4SM -SN BR OVC004 M04/M05 A3018 RMK AO2 T10381052 PNO $
SPECI XSFR 181520Z AUTO 1SM -SN BR OVC004 M04/M05 A3019 RMK AO2 T10361051 PNO $
METAR XSFR 181553Z AUTO 1 3/4SM -SN BR OVC004 M03/M05 A3020 RMK AO2 SLP251 T10311047 PNO $
SPECI XSFR 181555Z AUTO 2SM -SN BR OVC004 M03/M05 A3020 RMK AO2 T10311047 PNO $
SPECI XSFR 181603Z AUTO 2SM -SN BR OVC005 M03/M05 A3020 RMK AO2 T10301046 PNO $
SPECI XSFR 181614Z AUTO 3SM -SN BR OVC006 M03/M05 A3020 RMK AO2 T10291045 PNO $
SPECI XSFR 181622Z AUTO 4SM BR OVC007 M03/M05 A3021 RMK AO2 SNE22 T10281045 PNO $
SPECI XSFR 181639Z AUTO 6SM BR OVC010 M02/M04 A3021 RMK AO2 SNE22 T10251044 PNO $
METAR XSFR 181653Z AUTO 9SM OVC011 M02/M04 A3022 RMK AO2 SNE22 SLP257 T10231043 PNO $
SPECI XSFR 181703Z AUTO 10SM OVC015 M02/M04 A3022 RMK AO2 T10211042 PNO $
SPECI XSFR 181727Z AUTO 10SM SCT029 M02/M04 A3023 RMK AO2 T10151039 PNO $
METAR XSFR 181753Z AUTO 34014KT 10SM SCT035 M01/M03 A3023 RMK AO2 SLP263 6//// T10081034 11008 21039 52017 PNO
METAR XSFR 181853Z AUTO 34013G20KT 10SM CLR 01/M03 A3025 RMK AO2 SLP267 T00061029 PNO
METAR XSFR 181953Z AUTO 33012KT 10SM CLR 02/M03 A3026 RMK AO2 SLP271 T00161025 PNO
METAR XSFR 182053Z AUTO 34012KT 10SM CLR 02/M02 A3027 RMK AO2 SLP275 T00221024 52013
METAR XSFR 182153Z AUTO 33011KT 10SM CLR 02/M02 A3029 RMK AO2 SLP281 T00171025
METAR XSFR 182253Z AUTO 33010KT 10SM CLR 01/M03 A3030 RMK AO2 SLP286 T00091030
METAR XSFR 182353Z AUTO 32009KT 10SM CLR M00/M04 A3031 RMK AO2 SLP293 T10021036 10024 21008 52013
METAR XSFR 190053Z AUTO 31007KT 10SM CLR M01/M04 A3032 RMK AO2 SLP295 T10101040
METAR XSFR 190153Z AUTO 31006KT 10SM CLR M02/M05 A3033 RMK AO2 SLP299 T10171046
METAR XSFR 190253Z AUTO 31005KT 10SM CLR M02/M05 A3033 RMK AO2 SLP302 T10231049 52006
METAR XSFR 190353Z AUTO 30003KT 10SM CLR M03/M05 A3034 RMK AO2 SLP303 T10311054
METAR XSFR 190453Z AUTO 00000KT 10SM CLR M03/M06 A3034 RMK AO2 SLP305 T10351055
METAR XSFR 190553Z AUTO 00000KT 10SM CLR M04/M06 A3035 RMK AO2 SLP307 T10411059 11002 21041 400241041 52006
METAR XSFR 190653Z AUTO 00000KT 10SM CLR M05/M06 A3035 RMK AO2 SLP307 T10461060
METAR XSFR 190753Z AUTO 00000KT 10SM CLR M05/M06 A3036 RMK AO2 SLP308 T10501060
METAR XSFR 190853Z AUTO 00000KT 9SM CLR M06/M06 A3037 RMK AO2 SLP311 T10561060 52005
SPECI XSFR 190941Z AUTO 00000KT 2 1/2SM BR CLR M06/M06 A3036 RMK AO2 T10571058
METAR XSFR 190953Z AUTO 00000KT 2 1/2SM BR CLR M06/M06 A3036 RMK AO2 SLP310 T10571057
SPECI XSFR 190958Z AUTO 00000KT 1 3/4SM BR CLR M06/M06 A3036 RMK AO2 T10581058
SPECI XSFR 191009Z AUTO 00000KT 3/4SM BR CLR M06/M06 A3036 RMK AO2 T10581058
SPECI XSFR 191015Z AUTO 00000KT 1/2SM FZFG VV002 M06/M06 A3036 RMK AO2 T10581058
SPECI XSFR 191038Z AUTO 00000KT 1/4SM FZFG VV002 M06/M06 A3036 RMK AO2 T10591059
METAR XSFR 191053Z AUTO 00000KT 1/4SM FZFG VV002 M06/M06 A3036 RMK AO2 SLP310 T10601060
SPECI XSFR 191118Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3036 RMK AO2 T10611061
METAR XSFR 191153Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3036 RMK AO2 SLP311 7//// T10631063 11041 21063 57003
METAR XSFR 191253Z AUTO 00000KT M1/4SM FZFG VV001 M06/M06 A3035 RMK AO2 SLP310 T10611061
SPECI XSFR 191330Z AUTO 00000KT 1/4SM FZFG VV002 M05/M05 A3035 RMK AO2 T10531053
SPECI XSFR 191347Z AUTO 00000KT 1/2SM FZFG VV002 M05/M05 A3035 RMK AO2 T10491049
METAR XSFR 191353Z AUTO 00000KT 1/2SM FZFG VV002 M05/M05 A3035 RMK AO2 SLP309 T10481048
SPECI XSFR 191405Z AUTO 00000KT 1/2SM FZFG CLR M05/M05 A3035 RMK AO2 T10461046
SPECI XSFR 191418Z AUTO 00000KT 1SM BR CLR M04/M04 A3035 RMK AO2 T10431043
SPECI XSFR 191444Z AUTO 00000KT 2SM BR CLR M04/M04 A3035 RMK AO2 T10381040
METAR XSFR 191453Z AUTO 23003KT 2 1/2SM BR CLR M04/M04 A3035 RMK AO2 SLP307 T10361039 57002
SPECI XSFR 191503Z AUTO 22003KT 3SM BR CLR M03/M04 A3035 RMK AO2 T10341038
METAR XSFR 191553Z AUTO 21006KT 10SM CLR M01/M03 A3033 RMK AO2 SLP298 T10131028
METAR XSFR 191653Z AUTO 21008KT 10SM CLR 01/M02 A3031 RMK AO2 SLP289 T00111021
METAR XSFR 191753Z AUTO 22010KT 10SM CLR 04/M01 A3028 RMK AO2 SLP279 T00381012 10038 21064 57022
METAR XSFR 191853Z AUTO 23012KT 10SM CLR 06/M01 A3026 RMK AO2 SLP270 T00581010
METAR XSFR 191953Z AUTO 22013KT 10SM SCT110 08/M01 A3024 RMK AO2 SLP261 T00751012
METAR XSFR 192153Z AUTO 23012KT 10SM SCT110 07/M01 A3019 RMK AO2 SLP247 T00701015
METAR XSFR 192253Z AUTO 22010KT 10SM SCT110 06/M02 A3017 RMK AO2 SLP241 T00581017
METAR XSFR 192353Z AUTO 21009KT 10SM SCT110 05/M02 A3015 RMK AO2 SLP235 T00461020 10085 20039 $
```
