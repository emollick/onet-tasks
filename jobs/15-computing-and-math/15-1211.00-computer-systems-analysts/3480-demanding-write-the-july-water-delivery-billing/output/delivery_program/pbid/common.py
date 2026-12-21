"""Settings, small helpers and the exceptions list."""
import configparser
import csv
import datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent
SETTINGS = HOME / "settings"
POSTED = HOME / "posted"
QUARTER = dt.timedelta(minutes=15)
CFS_HOURS_TO_AF = 3600 / 43560
MEASURED, CORRECTED, ESTIMATED = "MEASURED", "CORRECTED", "ESTIMATED"


class Stop(Exception):
    """Something the person running the program has to put right. Plain English."""


def rounded(x, places=2):
    """Round half up, the way people do it (Python on its own rounds half to even)."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(round(x, 9))).quantize(q, rounding=ROUND_HALF_UP))


def parse_when(text, what):
    text = str(text).strip()
    for f in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%m/%d/%Y %H:%M", "%m/%d/%Y",
              "%m/%d/%y %H:%M", "%m/%d/%y"):
        try:
            return dt.datetime.strptime(text, f)
        except ValueError:
            pass
    raise Stop(f"{what}: cannot read the date '{text}'. Write it like 2026-08-14 06:00.")


def read_csv(path):
    if not path.exists():
        raise Stop(f"The settings file {path} is missing. Restore it from the copy IT keeps.")
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if k is not None}
                for r in csv.DictReader(f)
                if any((v or "").strip() for v in r.values() if isinstance(v, str))]


class Station:
    """One station's description, from a given date on."""

    def __init__(self, row):
        what = f"settings/stations.csv, station {row['station']}"
        self.number = int(row["station"])
        self.lateral = row["lateral"]
        self.start = parse_when(row["from_date"], what)
        self.width = float(row["throat_ft"])
        self.depth_a = float(row["ha_sensor_below_crest_ft"])
        self.has_hb = row["has_hb"].lower().startswith("y")
        self.depth_b = float(row["hb_sensor_below_crest_ft"]) if self.has_hb else 0.0


class Settings:
    def __init__(self):
        c = configparser.ConfigParser(interpolation=None)
        if not c.read(SETTINGS / "settings.ini", encoding="utf-8-sig"):
            raise Stop(f"The settings file {SETTINGS / 'settings.ini'} is missing.")
        self.c = c
        n = lambda s, k: float(c[s][k])
        try:
            self.order_band = n("billing rules", "order_band_percent")
            self.estimated_run = n("billing rules", "estimated_run_percent")
            self.mi_per_cfs = n("units", "miners_inches_per_cfs")
            self.utc = dt.timedelta(hours=n("units", "hours_behind_utc"))
            self.min_head = n("flume", "minimum_head_ft")
            k = "checks"
            self.gauge_tol = n(k, "gauge_tolerance_ft")
            self.gauge_ok = n(k, "gauge_agrees_ft")
            self.gauge_visits = int(n(k, "gauge_visits_needed"))
            self.steady = n(k, "steady_water_ft")
            self.after_on = dt.timedelta(minutes=n(k, "minutes_after_on"))
            self.clock_tol = n(k, "clock_tolerance_minutes")
            self.stuck = int(n(k, "stuck_quarter_hours"))
            self.no_run_af = n(k, "no_run_water_af")
            self.hours_off = n(k, "hours_off_percent")
            self.big_diff = n(k, "big_difference_percent")
            words = lambda k: [w.strip().lower() for w in c["gate log words"][k].split(",") if w.strip()]
            self.moved_words = words("gate_moved")
            self.meter_words = words("current_meter")
            self.files = dict(c["input files"])
        except (KeyError, ValueError) as e:
            raise Stop(f"settings.ini has a line missing or a number that cannot be read: {e}")
        self.stations = {}
        for r in read_csv(SETTINGS / "stations.csv"):
            s = Station(r)
            self.stations.setdefault(s.number, []).append(s)
        for v in self.stations.values():
            v.sort(key=lambda s: s.start)
        self.submergence = sorted((float(r["hb_over_ha"]), float(r["share_of_free_flow"]))
                                  for r in read_csv(SETTINGS / "submergence.csv"))
        self.adjustments = []
        for r in read_csv(SETTINGS / "adjustments.csv"):
            what = r["what"].upper()
            if what not in ("HA_OFFSET", "HB_OFFSET", "FLOW_CFS", "NO_GAUGE_CHECK"):
                raise Stop(f"settings/adjustments.csv: '{r['what']}' is not one of HA_OFFSET, HB_OFFSET, "
                           "FLOW_CFS, NO_GAUGE_CHECK. See README.txt.")
            try:
                self.adjustments.append(dict(
                    station=int(r["station"]), start=parse_when(r["from"], "adjustments.csv"),
                    end=parse_when(r["to"], "adjustments.csv"), what=what,
                    value=float(r["value"] or 0), reason=r["reason"], by=r["asked_by"]))
            except ValueError:
                raise Stop(f"settings/adjustments.csv: cannot read a number in the line for station {r['station']}.")

    def station(self, number, when):
        best = self.stations[number][0]
        for s in self.stations[number]:
            if s.start <= when:
                best = s
        return best

    def lateral(self, number):
        return self.stations[number][-1].lateral

    def rates(self, year):
        c = self.c["charges"]
        try:
            return float(c[f"base_rate_{year}"]), float(c[f"excess_rate_{year}"])
        except KeyError:
            raise Stop(f"There are no {year} water charges in settings.ini. Add base_rate_{year} and "
                       f"excess_rate_{year} under [charges], then run again.")

    def adjust(self, station, when, what):
        return [a for a in self.adjustments if a["station"] == station and a["what"] == what
                and a["start"] < when <= a["end"]]


class Exceptions:
    """The list Bobby works through. urgent=True goes to the top."""

    def __init__(self):
        self.rows = []

    def add(self, station, start, end, found, did, who, urgent=False):
        self.rows.append(dict(station=station, start=start, end=end, found=found, did=did,
                              who=who, urgent=urgent))

    def in_month(self, first, last):
        far = dt.datetime(1900, 1, 1)
        keep = [r for r in self.rows
                if (r["start"] is None or r["start"] < last) and (r["end"] is None or r["end"] > first)]
        return sorted(keep, key=lambda r: (not r["urgent"], str(r["station"]) if r["station"] else "~",
                                           r["start"] or far))


def hm(t):
    return f"{t:%b} {t.day} {t:%H:%M}"
