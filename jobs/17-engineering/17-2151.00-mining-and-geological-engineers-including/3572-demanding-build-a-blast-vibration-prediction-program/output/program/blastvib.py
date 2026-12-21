#!/usr/bin/env python3
"""
blastvib.py - ground vibration check for planned blasts, from this site's own records.

    python blastvib.py PLANNED.csv --data DATA_FOLDER [--out OUT_FOLDER]

Reads the blast, hole and seismograph records in DATA_FOLDER, works out how the site
carries vibration, then checks every shot in PLANNED.csv against the permit (MUP 14-0386-M2,
Conditions 12 to 15) and DS-04 Rev 6. A shot that fails is re-timed, decked and, only if
it must be, trimmed until it passes. See README.md.
"""
import argparse
import glob
import heapq
import math
import os
import re
import sys
from datetime import timedelta

import numpy as np
import pandas as pd
from scipy import optimize, stats

# ------------------------------------------------------------------------------------------
# Rules. Change these only when the permit or DS-04 changes.
# ------------------------------------------------------------------------------------------
PERMIT = dict(
    window_ms=8,            # Cond. 12: charges less than 8 ms apart count as one
    chance=0.05,            # Cond. 14: whole-blast chance of exceeding Cond. 13
    seis_within_ft=500.0,   # Cond. 15: seismograph at protected structures this close
    min_seismographs=3,     # Cond. 15
    # Cond. 13: USBM RI 8507 App. B Fig. B-1, flat low-frequency part, in/s
    wall_limit=dict(plaster=0.50, gypsum=0.75),
)
DS04 = dict(
    hole_ms_per_ft=(1.0, 4.0), row_ms_per_ft=(3.0, 6.0), deck_ms=(10, 50), total_ms=1000,
    collar_ft=9.0, deck_stem_ft=6.0, max_decks=2, pf_min=0.50, subdrill_ft=3.0,
    lb_per_ft=4.63,
)
PERMITTEE = "Dehesa"        # structures the receptor list says this company owns or leases are not protected
TONS_PER_CUYD = 2.25        # blast log, rock factor
GOOD_GAP_MS = 10            # when there is a choice, keep charges this far apart, not just 8
MATCH_MIN = 7.0             # a record belongs to a shot if within this many minutes of the log
CLOCK_TOL_MIN = 1.5         # ... and this close to the other seismographs on the same shot
AT_STRUCTURE_FT = 50.0      # a seismograph this close is "at" the structure
ALLUVIUM_LAYER, CONTROL_LAYER = "GEOL-QAL", "CONTROL"
COLS = ["Shot", "Hole", "Row", "Col", "Deck", "Easting", "Northing", "Burden_ft", "Spacing_ft",
        "Depth_ft", "Stem_ft", "Lb", "Fire_ms"]


class InputError(Exception):
    """Something in the input files that a person has to fix."""


# ------------------------------------------------------------------------------------------
# Reading the files
# ------------------------------------------------------------------------------------------
def find(folder, pattern, many=True):
    hits = sorted(f for f in glob.glob(os.path.join(folder, pattern))
                  if not os.path.basename(f).startswith("~$"))
    if not hits:
        raise InputError("No file named %s in %s" % (pattern, folder))
    if not many and len(hits) > 1:
        raise InputError("More than one %s in %s. Keep only the current one." % (pattern, folder))
    return hits if many else hits[0]


def read_table(path, sheet, key):
    """Read a sheet whose header row starts with `key`, skipping title rows above it."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    rows = [i for i in range(len(raw)) if str(raw.iat[i, 0]).strip() == key]
    if not rows:
        raise InputError("%s, sheet %s: no header row starting with '%s'" % (path, sheet, key))
    t = raw.iloc[rows[0] + 1:].copy()
    t.columns = [str(c).strip() for c in raw.iloc[rows[0]]]
    return t[t[key].notna()].reset_index(drop=True)


def in_polygon(x, y, poly):
    inside, n = False, len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def distance_to_line(pts, line):
    """Shortest distance from each point to a polyline."""
    pts, best = np.atleast_2d(pts), None
    for a, b in zip(line[:-1], line[1:]):
        a, b = np.asarray(a, float), np.asarray(b, float)
        u = np.clip(((pts - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
        d = np.hypot(*(pts - (a + u[:, None] * (b - a))).T)
        best = d if best is None else np.minimum(best, d)
    return best


class Site:
    """Site plan, receptor list, and the state plane to mine grid conversion."""

    def __init__(self, folder):
        import ezdxf
        self.plan_file = find(folder, "*.dxf", many=False)
        msp = ezdxf.readfile(self.plan_file).modelspace()
        self.lines, self.alluvium, mon = {}, [], []
        for e in msp.query("LWPOLYLINE"):
            pts = [(float(p[0]), float(p[1])) for p in e.get_points("xy")]
            self.lines.setdefault(e.dxf.layer, []).append(pts)
            if e.dxf.layer == ALLUVIUM_LAYER:
                self.alluvium.append(pts)
        for e in msp.query("TEXT"):
            m = re.match(r"^(\S+)" + r"\s+(-?\d+\.?\d*)" * 4 + r"\s*$", e.dxf.text)
            if e.dxf.layer == CONTROL_LAYER and m:
                mon.append([float(v) for v in m.groups()[1:]])
        if len(mon) < 2:
            raise InputError("Site plan: need two or more monuments with both grids, layer CONTROL")
        if not self.alluvium:
            raise InputError("Site plan: no alluvium outline on layer " + ALLUVIUM_LAYER)
        mon = np.array(mon)
        mine, sp = mon[:, :2], mon[:, 2:]
        self.mc, self.sc = mine.mean(0), sp.mean(0)
        a, b = sp - self.sc, mine - self.mc
        ss = (a ** 2).sum()
        p = (a * b).sum() / ss
        q = (a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]).sum() / ss
        self.rot = np.array([[p, q], [-q, p]])
        self.misfit = float(np.hypot(*(self.to_mine(sp) - mine).T).max())
        self.scale, self.angle = math.hypot(p, q), math.degrees(math.atan2(q, p))
        if self.misfit > 0.5 or abs(self.scale - 1) > 0.001:
            raise InputError("Site plan monuments do not fit: misfit %.2f ft" % self.misfit)
        self.extent = np.array([mine.min(0) - 5000, mine.max(0) + 5000])
        self._receptors(folder)

    def to_mine(self, xy):
        """Convert to mine grid. Values already in mine grid are left alone."""
        xy = np.atleast_2d(np.asarray(xy, float)).copy()
        sp = xy[:, 0] > 1e6
        xy[sp] = (xy[sp] - self.sc) @ self.rot + self.mc
        return xy

    def on_site(self, xy):
        return bool(((xy >= self.extent[0]) & (xy <= self.extent[1])).all())

    def ground(self, xy):
        return "alluvium" if any(in_polygon(xy[0], xy[1], p) for p in self.alluvium) else "rock"

    def _receptors(self, folder):
        self.receptor_file = find(folder, "Receptors*.xlsx", many=False)
        self.receptors = []
        for _, r in read_table(self.receptor_file, 0, "ID").iterrows():
            notes, build = str(r.get("Notes", "")), str(r.get("Construction", "")).lower()
            rec = dict(id=str(r["ID"]), name=str(r["Name"]), xy=None, line=None, basis="")
            if pd.isna(r["Easting"]):
                layer = re.search(r"layer\s+([A-Za-z0-9_-]+)", notes)
                level = re.search(r"([\d.]+)\s*in/s", notes)
                if not layer or layer.group(1) not in self.lines or not level:
                    raise InputError("%s has no coordinates, and its notes do not give a site plan "
                                     "layer and an agreed in/s level" % rec["id"])
                rec.update(kind="utility", line=self.lines[layer.group(1)],
                           limit=float(level.group(1)), basis="Level agreed by the owner")
                mid = [p for ln in rec["line"] for p in ln]
                rec["ground"] = "alluvium" if any(self.ground(p) == "alluvium" for p in mid) else "rock"
            else:
                rec["xy"] = self.to_mine([r["Easting"], r["Northing"]])[0]
                rec["ground"] = self.ground(rec["xy"])
                if re.search(r"(owned|leased) by " + PERMITTEE, notes, re.I):
                    rec.update(kind="not protected", limit=None, basis="Permittee's own structure, Cond. 10")
                else:
                    wall = "plaster" if "plaster" in build else (
                        "gypsum" if re.search("gypsum|drywall", build) else None)
                    rec.update(kind="protected", limit=PERMIT["wall_limit"][wall or "plaster"],
                               basis="RI 8507 Fig. B-1, %s" % (
                                   {"plaster": "plaster on lath", "gypsum": "gypsum board"}.get(
                                       wall, "walls not stated, plaster assumed")))
            self.receptors.append(rec)

    def distance(self, rec, xy):
        if rec["line"] is not None:
            return np.min([distance_to_line(xy, ln) for ln in rec["line"]], axis=0)
        return np.hypot(*(np.atleast_2d(xy) - rec["xy"]).T)


def read_holes(path, site):
    """A loading and timing file, 2025 column layout. Returns the table and any notices."""
    t = pd.read_csv(path, dtype={"Shot": str, "Deck": str})
    t.columns = [c.strip() for c in t.columns]
    missing = [c for c in COLS if c not in t.columns]
    if missing:
        raise InputError("%s: missing column(s) %s" % (path, ", ".join(missing)))
    t = t[COLS].dropna(how="all").copy()
    for c in COLS[5:] + ["Hole", "Row", "Col"]:
        v = pd.to_numeric(t[c], errors="coerce")
        if v.isna().any():
            raise InputError("%s: %s is blank or not a number on line %d"
                             % (path, c, int(np.where(v.isna())[0][0]) + 2))
        t[c] = v
    if (t[["Lb", "Depth_ft", "Burden_ft", "Spacing_ft"]] <= 0).any().any():
        raise InputError("%s: a depth, weight, burden or spacing is zero or less" % path)
    if t["Shot"].isna().any():
        raise InputError("%s: a line has no shot number" % path)
    t["Shot"] = t["Shot"].str.strip()
    t["Deck"] = t["Deck"].fillna("-").str.strip().str.upper()
    for c in ("Hole", "Row", "Col"):
        t[c] = t[c].astype(int)
    notes = []
    for shot, g in t.groupby("Shot", sort=False):
        if (g["Easting"] > 1e6).any():
            t.loc[g.index, ["Easting", "Northing"]] = np.round(site.to_mine(g[["Easting", "Northing"]].values), 1)
            notes.append("%s: hole coordinates were in state plane, converted to mine grid" % shot)
    return t.reset_index(drop=True), notes


# ------------------------------------------------------------------------------------------
# Charge weight per delay
# ------------------------------------------------------------------------------------------
def weight_per_delay(t, lb):
    """Cond. 12. Largest total weight in any span shorter than 8 ms, and which charges."""
    t, lb = np.asarray(t, float), np.asarray(lb, float)
    best, who = -1.0, None
    for x in np.unique(t):
        k = (t >= x) & (t < x + PERMIT["window_ms"])
        if lb[k].sum() > best:
            best, who = float(lb[k].sum()), np.where(k)[0]
    return best, who


# ------------------------------------------------------------------------------------------
# The 2025 (and later) records: what happened at each seismograph on each shot
# ------------------------------------------------------------------------------------------
class Records:
    def __init__(self, folder, site, corrections):
        self.site, self.notes = site, []
        self.corr = self._corrections(corrections)
        # blast log
        log = pd.concat([read_table(f, 0, "Shot") for f in find(folder, "Blast_Log*.xlsx")])
        log = log.drop_duplicates("Shot", keep="last").copy()
        log["Shot"] = log["Shot"].astype(str).str.strip()
        log["when"] = [pd.Timestamp(str(d)[:10] + " " + str(t)[:5]) for d, t in zip(log["Date"], log["Time"])]
        self.log = log.set_index("Shot").sort_values("when")
        # hole files
        parts = []
        for f in find(folder, "Hole_Loading_Timing*.csv"):
            t, n = read_holes(f, site)
            parts.append(t)
            self.notes += n
        self.converted = set(n.split(":")[0] for n in self.notes)
        self.holes = {s: g for s, g in pd.concat(parts).groupby("Shot", sort=False)}
        # stations
        books = find(folder, "Seismograph_Field_Log*.xlsx")
        st = pd.concat([read_table(f, "Stations", "Station") for f in books]).drop_duplicates("Station", keep="last")
        self.stations = {}
        for _, r in st.iterrows():
            xy = site.to_mine([r["Easting"], r["Northing"]])[0]
            self.stations[str(r["Station"])] = dict(xy=xy, ground=site.ground(xy), where=str(r["Where"]))
        dep = pd.concat([read_table(f, "Deployments", "Serial") for f in books])
        dep["From"], dep["To"] = pd.to_datetime(dep["From"]), pd.to_datetime(dep["To"])
        self.dep = dep.sort_values("From").drop_duplicates(["Serial", "Station", "From"], keep="last")
        vis = pd.concat([read_table(f, "Visits", "Date") for f in books])
        vis["when"] = [pd.Timestamp(str(d)[:10] + " " + str(t)[:5]) for d, t in zip(vis["Date"], vis["Time"])]
        self.visits = vis
        self._events(folder)
        self._match()
        self._pairs()

    @staticmethod
    def _corrections(path):
        cols = ["Serial", "From", "To", "Action", "Value", "Reason", "Source"]
        if not path:
            return pd.DataFrame(columns=cols)
        c = pd.read_csv(path)
        if [x for x in cols if x not in c.columns]:
            raise InputError("%s: needs the columns %s" % (path, ", ".join(cols)))
        bad = set(c["Action"]) - {"CLOCK_ADD_MIN", "SET_ASIDE"}
        if bad:
            raise InputError("%s: unknown Action %s" % (path, ", ".join(map(str, bad))))
        c["From"], c["To"] = pd.to_datetime(c["From"]), pd.to_datetime(c["To"])
        return c

    def serial_at(self, station, when):
        """Serial number at a station on a date, or None."""
        d = self.dep[(self.dep["Station"] == station) & (self.dep["From"] <= when)
                     & (self.dep["To"].isna() | (when < self.dep["To"]))]
        return None if d.empty else str(d.iloc[-1]["Serial"])

    def station_of(self, serial, when):
        d = self.dep[(self.dep["Serial"] == serial) & (self.dep["From"] <= when)
                     & (self.dep["To"].isna() | (when < self.dep["To"]))]
        return None if d.empty else str(d.iloc[-1]["Station"])

    def _events(self, folder):
        ev = pd.concat([pd.read_csv(f, dtype=str) for f in find(folder, "Seismograph_Events*.csv")]).drop_duplicates()
        ev["raw"] = pd.to_datetime(ev["Date"] + " " + ev["Time"], format="%m/%d/%Y %H:%M:%S")
        chk = ev[ev["EventType"] == "SelfCheck"].copy()
        self.n_checks = len(chk)
        self.check = {(s, d.date()): (str(r).strip().lower() == "passed", float(tl), str(r)) for s, d, r, tl in
                      zip(chk["Serial"], chk["raw"], chk["SensorCheck"], chk["TrigLevel_ips"])}
        self.last_check = chk.groupby("Serial")["raw"].max().to_dict()
        w = ev[ev["EventType"] != "SelfCheck"].copy().reset_index(drop=True)
        ch = ["Tran", "Vert", "Long"]
        for c in ch:
            w[c] = pd.to_numeric(w[c + "_ips"])
            w[c + "f"] = [float(str(x).replace(">", "")) for x in w[c + "Freq_Hz"]]
        w["PPV"] = w[ch].max(axis=1)                       # Cond. 13: largest component, not the vector sum
        top = w[ch].values.argmax(axis=1)
        w["PeakComp"] = [ch[i] for i in top]
        w["Freq"] = w[[c + "f" for c in ch]].values[np.arange(len(w)), top]
        w["Range"] = pd.to_numeric(w["GeoRange_ips"])
        w["clipped"] = w["PPV"] >= 0.999 * w["Range"]
        w["when"], w["clock"] = w["raw"], ""
        for _, c in self.corr[self.corr["Action"] == "CLOCK_ADD_MIN"].iterrows():
            k = (w["Serial"] == c["Serial"]) & (w["raw"] >= c["From"]) & (w["raw"] < c["To"])
            w.loc[k, "when"] = w.loc[k, "raw"] + timedelta(minutes=float(c["Value"]))
            w.loc[k, "clock"] = "Clock corrected %+d min. " % int(c["Value"])
        w["Station"] = [self.station_of(s, d) or "" for s, d in zip(w["Serial"], w["when"])]
        self.ev = w

    def _aside(self, serial, when):
        c = self.corr[(self.corr["Action"] == "SET_ASIDE") & (self.corr["Serial"] == serial)
                      & (self.corr["From"] <= when) & (when < self.corr["To"])]
        return None if c.empty else c.iloc[0]

    def _match(self):
        """Tie each triggered record to a shot by time, then by agreement between seismographs."""
        w, t = self.ev, self.log["when"]
        near, off = [], []
        for x in w["when"]:
            d = (x - t).dt.total_seconds() / 60
            i = int(np.argmin(np.abs(d.values)))
            near.append(t.index[i])
            off.append(float(d.iloc[i]))
        w["near"], w["off"] = near, off
        k = w["off"].abs() <= MATCH_MIN
        m = w[k].copy()
        unit = pd.Series(0.0, index=m.index)
        shot = unit.copy()
        for _ in range(10):                                 # unit clock error and log time error, by medians
            shot = (m["off"] - unit).groupby(m["near"]).transform("median")
            unit = (m["off"] - shot).groupby([m["Serial"], m["Station"]]).transform("median")
        w["resid"] = np.nan
        w.loc[m.index, "resid"] = m["off"] - shot - unit
        w["Shot"] = np.where(k & (w["resid"].abs() <= CLOCK_TOL_MIN), w["near"], "")
        for _, g in w[w["Shot"] != ""].groupby(["Shot", "Station"]):
            if len(g) > 1:
                w.loc[g["resid"].abs().sort_values().index[1:], "Shot"] = ""
        for s, g in w[w["Shot"] == ""].groupby("Serial"):
            n = int(((g["off"].abs() - 60).abs() <= MATCH_MIN).sum())
            if n >= 3:
                self.notes.append("%s: %d records sit about 1 hour from a shot. Check its clock" % (s, n))
        use, why = [], []
        for _, r in w.iterrows():
            u, reason = "Set aside", ""
            if r["EventType"] != "Waveform":
                reason = "Not a waveform record"
            elif not r["Station"]:
                reason = "Seismograph was not assigned to a station on this date"
            elif not r["Shot"]:
                v = self.visits[(self.visits["Station"] == r["Station"])
                                & ((self.visits["when"] - r["when"]).abs() <= pd.Timedelta(minutes=15))]
                tap = len(v) and r["Freq"] >= 60
                reason = ("Not a blast: sensor tapped at the service visit (%s)" % v.iloc[0]["when"].strftime("%H:%M")
                          if tap else "Not a blast: no shot at this time. Nearest is %s, %s away"
                          % (r["near"], "%.0f min" % abs(r["off"]) if abs(r["off"]) < 600
                             else "%.1f days" % (abs(r["off"]) / 1440)))
            elif r["Shot"] not in self.holes:
                reason = "Shot has no hole file, so distance and charge per delay are unknown"
            elif self._aside(r["Serial"], r["when"]) is not None:
                reason = str(self._aside(r["Serial"], r["when"])["Reason"])
            elif not self.check.get((r["Serial"], r["when"].date()), (True,))[0]:
                reason = "Sensor self-check was failing on this date"
            elif r["clipped"]:
                u, reason = "Relied on, minimum only", ("Peak reached the %.2f in/s range setting. The true peak is "
                                                        "higher, so it is used as 'at least'" % r["Range"])
            else:
                u = "Relied on"
            use.append(u)
            why.append((r["clock"] + reason).strip())
        w["Use"], w["Reason"] = use, why

    def _pairs(self):
        """One line for every shot at every station: the reading, or why there is none."""
        rows = []
        first = {(r["Shot"], r["Station"]): r for _, r in self.ev[self.ev["Shot"] != ""].iterrows()}
        self.shots = {}
        for shot, lg in self.log.iterrows():
            g = self.holes.get(shot)
            if g is None:
                self.shots[shot] = None
                continue
            xy = g[["Easting", "Northing"]].values
            W, _ = weight_per_delay(g["Fire_ms"], g["Lb"])
            self.shots[shot] = dict(W=W, xy=xy, n=g["Hole"].nunique(), lb=float(g["Lb"].sum()),
                                    decked=bool((g["Deck"] != "-").any()), ok=self.site.on_site(xy))
        for shot, info in self.shots.items():
            when = self.log.loc[shot, "when"]
            for name, s in self.stations.items():
                r = dict(Shot=shot, When=when, Station=name, Ground=s["ground"], D=np.nan, W=np.nan, SD=np.nan,
                         y=np.nan, kind=None, Freq=np.nan, Use="Not used", Reason="", Serial=None,
                         Decked=bool(info and info["decked"]))
                r["Serial"] = serial = self.serial_at(name, when)
                if info is not None:
                    r["D"] = float(np.hypot(*(info["xy"] - s["xy"]).T).min())
                    r["W"], r["SD"] = info["W"], r["D"] / math.sqrt(info["W"])
                e = first.get((shot, name))
                if e is not None:
                    r.update(Serial=e["Serial"], y=e["PPV"], Freq=e["Freq"], Use=e["Use"], Reason=e["Reason"])
                    if e["Use"] == "Relied on":
                        r["kind"] = 0
                    elif e["Use"].startswith("Relied on"):
                        r["kind"] = 1
                    r["seen"] = True
                    rows.append(r)
                    continue
                r["seen"] = False
                day = when.date()
                a = None if serial is None else self._aside(serial, when)
                today = self.check.get((serial, day))
                nxt = self.check.get((serial, day + timedelta(days=1)))
                last = self.last_check.get(serial)
                if info is None:
                    r["Reason"] = "Shot has no hole file"
                elif serial is None:
                    r["Reason"] = "No seismograph at this station"
                elif a is not None:
                    r["Reason"] = str(a["Reason"])
                elif today is None or (nxt is None and last is not None and day < last.date()):
                    r["Reason"] = "Seismograph was not running: daily self-check missing"
                elif not today[0]:
                    r["Reason"] = "Sensor self-check was failing: " + today[2]
                else:
                    r.update(y=today[1], kind=-1, Use="Relied on, below trigger",
                             Reason="Seismograph was working and did not trigger, so the peak was below %.3f in/s"
                                    % today[1])
                rows.append(r)
        self.pairs = pd.DataFrame(rows)
        for shot, info in self.shots.items():
            if info is not None and not info["ok"]:
                k = self.pairs["Shot"] == shot
                self.pairs.loc[k, ["kind", "Use"]] = [None, "Not used"]
                self.pairs.loc[k, "Reason"] = "Hole coordinates are not on this site"
                self.ev.loc[self.ev["Shot"] == shot, ["Use", "Reason"]] = [
                    "Set aside", "Hole coordinates are not on this site"]
                self.notes.append("%s: hole coordinates are not on this site. Shot not used" % shot)

    def live_stations(self):
        """Stations with a seismograph still assigned at the end of the records."""
        d = self.dep[self.dep["To"].isna()]
        return {str(s): str(n) for s, n in zip(d["Station"], d["Serial"]) if str(s) in self.stations}


# ------------------------------------------------------------------------------------------
# The site curve
# ------------------------------------------------------------------------------------------
def _loglik(p, X, y, kind):
    k = X.shape[1]
    s = math.exp(p[k])
    z = (y - X @ p[:k]) / s
    return -float(np.where(kind == 0, stats.norm.logpdf(z) - p[k],
                           np.where(kind < 0, stats.norm.logcdf(z), stats.norm.logsf(z))).sum())


class Curve:
    """ln PPV = a + b ln(D / W^power) + c (on alluvium), normal scatter.

    Fitted by maximum likelihood so a working seismograph that did not trigger counts as
    'below the trigger' and a clipped peak counts as 'at least the range'.
    """
    X0 = math.log(60.0)

    def __init__(self, pairs, power=0.5, split_slope=False, only=None, deck_term=False):
        t = pairs[pairs["kind"].notna()]
        if only:
            t = t[t["Ground"] == only]
        self.power, self.split, self.only, self.deck_term = power, split_slope, only, deck_term
        kind = t["kind"].astype(float).values
        self.x0 = self.X0 if power == 0.5 else math.log(250.0)
        y = np.log(t["y"].astype(float).values)
        sd = (t["D"] / t["W"] ** power).astype(float).values
        X = np.array([self._row(s, g, k) for s, g, k in zip(sd, t["Ground"], t["Decked"])])
        self.k, self.n = X.shape[1], int((kind == 0).sum())
        if self.n < 20:
            raise InputError("Only %d usable readings. That is too few for a site curve" % self.n)
        start = np.r_[np.linalg.lstsq(X[kind == 0], y[kind == 0], rcond=None)[0], -1.0]
        f = lambda p: _loglik(p, X, y, kind)
        r = optimize.minimize(f, start, method="BFGS")
        self.p, self.nll = r.x, float(r.fun)
        m, e = len(self.p), 1e-3
        H, I = np.zeros((m, m)), np.eye(m) * e
        for i in range(m):
            for j in range(m):
                H[i, j] = (f(self.p + I[i] + I[j]) - f(self.p + I[i] - I[j])
                           - f(self.p - I[i] + I[j]) + f(self.p - I[i] - I[j])) / (4 * e * e)
        self.cov = np.linalg.inv(H)
        self.df = self.n - self.k
        self.s = math.exp(self.p[-1]) * math.sqrt(self.n / self.df)   # small-sample correction
        self.count = {g: int(((t["Ground"] == g) & (kind == 0)).sum()) for g in ("rock", "alluvium")}
        self.sd_min = {g: float(sd[(t["Ground"] == g).values & (kind >= 0)].min()) if
                       ((t["Ground"] == g).values & (kind >= 0)).any() else None for g in ("rock", "alluvium")}
        self.d_min = {g: float(t.loc[(t["Ground"] == g) & (kind >= 0), "D"].min()) for g in ("rock", "alluvium")}

    def _row(self, sd, ground, decked):
        x, q = math.log(sd) - self.x0, float(ground == "alluvium")
        if self.only:
            return [1.0, x]
        return [1.0, x, q] + ([q * x] if self.split else []) + ([float(decked)] if self.deck_term else [])

    def predict(self, D, W, ground, decked):
        """Mean and standard error of ln(PPV) for one new shot."""
        g = np.r_[self._row(D / W ** self.power, ground, decked), 0.0]
        return float(g @ self.p), math.sqrt(self.s ** 2 + float(g @ self.cov @ g))

    def levels(self, D, W, ground, decked=False):
        mu, se = self.predict(D, W, ground, decked)
        return math.exp(mu), math.exp(mu + stats.t.ppf(1 - PERMIT["chance"], self.df) * se)

    def chance(self, D, W, ground, limit, decked=False):
        mu, se = self.predict(D, W, ground, decked)
        return float(stats.t.sf((math.log(limit) - mu) / se, self.df))

    def deck_factor(self):
        """How decked shots run against the curve: best figure and 95% range."""
        b, e = self.p[-2], math.sqrt(self.cov[-2, -2])
        return math.exp(b), math.exp(b - 1.96 * e), math.exp(b + 1.96 * e)

    @property
    def n_slope(self):
        return -self.p[1]

    def K(self, ground):
        b = self.p[1] + (self.p[3] if self.split and ground == "alluvium" else 0)
        c = self.p[2] if (not self.only and ground == "alluvium") else 0
        return math.exp(self.p[0] + c - b * self.x0)


def ri8507(freq, plaster):
    """RI 8507 App. B Fig. B-1, in/s at a given frequency (Hz)."""
    flat = PERMIT["wall_limit"]["plaster" if plaster else "gypsum"]
    return min(max(min(flat, 2 * math.pi * freq * 0.030), 2 * math.pi * freq * 0.008), 2.0)


# ------------------------------------------------------------------------------------------
# Checking one shot
# ------------------------------------------------------------------------------------------
def tons(shot):
    h = shot.drop_duplicates("Hole")
    return float((h["Burden_ft"] * h["Spacing_ft"] * (h["Depth_ft"] - DS04["subdrill_ft"]) / 27 * TONS_PER_CUYD).sum())


def ds04_check(shot):
    """Every DS-04 Rev 6 limit. Returns [(item, limit, found, ok)]."""
    out, first = [], shot.sort_values("Fire_ms").drop_duplicates("Hole")
    key = {(r.Row, r.Col): r for r in first.itertuples()}
    add = lambda a, b, c, ok: out.append((a, b, c, bool(ok)))
    rng = lambda v, u: "none" if not len(v) else ("%g %s" % (min(v), u) if min(v) == max(v)
                                                 else "%g to %g %s" % (min(v), max(v), u))
    # hole to hole
    hh, ok = [], True
    for (r, c), h in key.items():
        nxt = [c2 for (r2, c2) in key if r2 == r and c2 > c]
        if nxt:
            g = min(nxt) - c
            d = abs(key[(r, min(nxt))].Fire_ms - h.Fire_ms)
            lo, hi = [x * h.Spacing_ft * g for x in DS04["hole_ms_per_ft"]]
            hh.append(d)
            ok &= lo <= d <= hi
    s, b = float(shot["Spacing_ft"].iloc[0]), float(shot["Burden_ft"].iloc[0])
    add("Hole-to-hole delay", "%g to %g ms" % tuple(x * s for x in DS04["hole_ms_per_ft"]), rng(hh, "ms"), ok)
    # row to row, same deck and first charge
    rr, ok, orphan = [], True, []
    deck = {(r.Row, r.Col, r.Deck): r.Fire_ms for r in shot.itertuples()}
    for (r, c), h in key.items():
        if r == min(k[0] for k in key):
            continue
        f = key.get((r - 1, c))
        if f is None:
            orphan.append(h.Hole)
            continue
        lo, hi = [x * h.Burden_ft for x in DS04["row_ms_per_ft"]]
        ds = [h.Fire_ms - f.Fire_ms] + [deck[(r, c, k)] - deck[(r - 1, c, k)] for k in "TB"
                                        if (r, c, k) in deck and (r - 1, c, k) in deck]
        rr += ds
        ok &= all(lo <= d <= hi for d in ds)
    add("Row-to-row delay", "%g to %g ms" % tuple(x * b for x in DS04["row_ms_per_ft"]), rng(rr, "ms"), ok)
    # decks
    dd, okd, okw, okn = [], True, True, True
    for _, g in shot.groupby("Hole"):
        k = sorted(g["Deck"])
        if k == ["-"]:
            continue
        if k != ["B", "T"]:
            okn = False
            continue
        dd.append(abs(int(g["Fire_ms"].iloc[0]) - int(g["Fire_ms"].iloc[1])))
        okw &= g["Lb"].nunique() == 1
    okd = all(DS04["deck_ms"][0] <= d <= DS04["deck_ms"][1] for d in dd)
    add("Delay between decks", "%d to %d ms" % DS04["deck_ms"], rng(dd, "ms") if dd else "no decks", okd)
    add("Charges in a hole", "one (-), or two equal (T and B)",
        "two" if dd else "one", okn and okw)
    span = shot["Fire_ms"].max() - shot["Fire_ms"].min()
    add("First charge to last", "%d ms or less" % DS04["total_ms"], "%g ms" % span, span <= DS04["total_ms"])
    whole = (shot["Fire_ms"] == shot["Fire_ms"].round()).all() and (shot["Fire_ms"] >= 0).all()
    add("Programming step", "1 ms", "whole ms" if whole else "not whole ms", whole)
    add("Collar stemming", "%g ft or more" % DS04["collar_ft"], rng(shot["Stem_ft"], "ft"),
        (shot["Stem_ft"] >= DS04["collar_ft"]).all())
    # column weight and powder factor
    h = shot.groupby("Hole").agg(lb=("Lb", "sum"), d=("Depth_ft", "first"), st=("Stem_ft", "first"),
                                 n=("Deck", "size"), b=("Burden_ft", "first"), s=("Spacing_ft", "first"))
    full = (h["d"] - h["st"] - DS04["deck_stem_ft"] * (h["n"] - 1)) * DS04["lb_per_ft"]
    off = h["lb"] - full
    add("Full column, no short loads", "within 2 lb of %g lb/ft" % DS04["lb_per_ft"],
        "%+.1f to %+.1f lb" % (off.min() + 0.0, off.max() + 0.0), (off.abs() <= 2).all())
    pf = h["lb"] / (h["b"] * h["s"] * (h["d"] - DS04["subdrill_ft"]) / 27)
    add("Powder factor, each hole", "%.2f lb/cu yd or more" % DS04["pf_min"], "lowest %.2f" % pf.min(),
        (pf >= DS04["pf_min"]).all())
    add("No hole behind an empty hole", "none", "none" if not orphan else
        "hole(s) " + ", ".join(map(str, orphan[:8])), not orphan)
    return out


def evaluate(shot, site, curve):
    """Vibration at every structure for one shot as given."""
    h = shot.drop_duplicates("Hole")
    xy = h[["Easting", "Northing"]].values
    W, who = weight_per_delay(shot["Fire_ms"], shot["Lb"])
    decked = bool((shot["Deck"] != "-").any())
    rows, total = [], 0.0
    for rec in site.receptors:
        d = site.distance(rec, xy)
        i = int(np.argmin(d))
        D = float(d[i])
        mid, hi = curve.levels(D, W, rec["ground"], decked)
        r = dict(id=rec["id"], name=rec["name"], ground=rec["ground"], kind=rec["kind"], basis=rec["basis"],
                 D=D, hole=int(h["Hole"].iloc[i]), SD=D / math.sqrt(W), expected=mid, high=hi, limit=rec["limit"],
                 chance=None, ok=None, beyond=False)
        if rec["limit"] is not None:
            r["chance"] = curve.chance(D, W, rec["ground"], rec["limit"], decked)
            r["ok"] = r["chance"] <= PERMIT["chance"]
            total += r["chance"]
            r["beyond"] = r["SD"] < (curve.sd_min[rec["ground"]] or 1e9)
        rows.append(r)
    limited = [r for r in rows if r["chance"] is not None]
    gov = max(limited, key=lambda r: r["chance"])
    who = shot.iloc[who]
    return dict(W=W, decked=decked, together=who, rows=rows, total=total, gov=gov, ok=total <= PERMIT["chance"],
                holes=len(h), charges=len(shot), tons=tons(shot), lb=float(shot["Lb"].sum()),
                span=int(shot["Fire_ms"].max() - shot["Fire_ms"].min()))


# ------------------------------------------------------------------------------------------
# Finding a version that passes
# ------------------------------------------------------------------------------------------
def deck_up(shot):
    """Split every column into two equal charges, upper deck T and lower deck B."""
    h = shot.drop_duplicates("Hole")
    col = h["Depth_ft"] - DS04["collar_ft"] - DS04["deck_stem_ft"]
    out = []
    for k in "TB":
        p = h.copy()
        p["Deck"], p["Stem_ft"] = k, DS04["collar_ft"]
        p["Lb"] = (col * DS04["lb_per_ft"] / 2).round().astype(int)
        out.append(p)
    vol = h["Burden_ft"] * h["Spacing_ft"] * (h["Depth_ft"] - DS04["subdrill_ft"]) / 27
    lean = set(h["Hole"][(2 * out[0]["Lb"] / vol < DS04["pf_min"]) | (col <= 0)])
    return pd.concat(out).sort_values(["Hole", "Deck"], ascending=[True, False]), lean


def find_timing(shot, max_lb):
    """Best even pattern (hole delay, row delay, deck delay) with no more than max_lb per 8 ms."""
    s, b = float(shot["Spacing_ft"].iloc[0]), float(shot["Burden_ft"].iloc[0])
    drawn = shot.attrs["drawn"]
    c = shot["Col"].values
    front = drawn[drawn["Row"] == drawn["Row"].min()].sort_values("Fire_ms")
    forward = front["Col"].iloc[0] <= front["Col"].iloc[-1]        # keep the end it ties in from
    ci = (c - c.min()) if forward else (c.max() - c)
    ri = shot["Row"].values - shot["Row"].min()
    low = (shot["Deck"].values == "B").astype(int)
    a = np.arange(math.ceil(DS04["hole_ms_per_ft"][0] * s), math.floor(DS04["hole_ms_per_ft"][1] * s) + 1)
    r = np.arange(math.ceil(DS04["row_ms_per_ft"][0] * b), math.floor(DS04["row_ms_per_ft"][1] * b) + 1)
    d = np.arange(DS04["deck_ms"][0], DS04["deck_ms"][1] + 1) if low.any() else np.array([0])
    A, R, K = [g.ravel() for g in np.meshgrid(a, r, d, indexing="ij")]
    T = A[:, None] * ci + R[:, None] * ri + K[:, None] * low
    T -= T.min(axis=1, keepdims=True)
    keep = T.max(axis=1) <= DS04["total_ms"]
    if not keep.any():
        return None
    A, R, K, T = A[keep], R[keep], K[keep], T[keep]
    o = np.argsort(T, axis=1, kind="stable")
    ts, lb = np.take_along_axis(T, o, 1), shot["Lb"].values.astype(float)[o]
    gap = np.diff(ts, axis=1).min(axis=1) if ts.shape[1] > 1 else np.full(len(ts), 99)
    W, n = lb.copy(), ts.shape[1]
    for j in range(1, n):
        hit = (ts[:, j:] - ts[:, :-j]) < PERMIT["window_ms"]
        if not hit.any():
            break
        W[:, :-j] += np.where(hit, lb[:, j:], 0)
    W = W.max(axis=1)
    good = np.where(W <= max_lb)[0]
    if not len(good):
        return None
    rows = drawn.groupby("Row")["Fire_ms"].min().sort_index().diff().dropna()
    lo, hi = r[0], r[-1]
    want = float(rows.median()) if len(rows) and lo <= rows.median() <= hi else (lo + hi) / 2.0
    score = sorted(good, key=lambda i: (W[i], -min(gap[i], GOOD_GAP_MS), abs(R[i] - want) // 5, ts[i, -1], A[i], K[i]))
    i = score[0]
    out = shot.copy()
    out["Fire_ms"] = T[i].astype(int)
    return out, dict(hole=int(A[i]), row=int(R[i]), deck=int(K[i]) if low.any() else None, gap=int(gap[i]),
                     forward=bool(forward))


def redesign(drawn, site, curve):
    """Fewest holes left out; for the same count, single columns before decks.

    Works outward from the hole nearest the structure that governs. That hole has to go if
    the shot fails even with one charge per 8 ms, and DS-04 says what must go with it.
    """
    pos = {int(r.Hole): (int(r.Row), int(r.Col)) for r in drawn.drop_duplicates("Hole").itertuples()}
    everything = frozenset(pos)
    decked = set(drawn["Deck"]) != {"-"}
    heap, seen, tick, ladder = [(0, 0, everything)], {everything}, 0, {}

    def cuts(hole, loaded):
        r, c = pos[hole]
        left = frozenset(h for h in loaded if pos[h][0] >= r and pos[h][1] <= c)
        right = frozenset(h for h in loaded if pos[h][0] >= r and pos[h][1] >= c)
        back = frozenset(h for h in loaded if pos[h][0] > r) | {hole}
        return [left, right, back]

    while heap:
        out_n, _, loaded = heapq.heappop(heap)
        base = drawn[drawn["Hole"].isin(loaded)].copy()
        options = [("same", base, set())]
        if not decked:
            d, lean = deck_up(base)
            options.append(("decks", d, lean))
        drop = set()
        for name, t, lean in options:
            if lean:
                drop.add(min(lean))
                continue
            t.attrs["drawn"] = drawn
            floor = t.copy()
            floor["Fire_ms"] = np.arange(len(t)) * 50              # every charge on its own
            e = evaluate(floor, site, curve)
            step = ladder.get(out_n)
            if step is None or e["total"] < step["total"]:
                ladder[out_n] = dict(out=out_n, loading=name, decked=e["decked"], W=e["W"], D=e["gov"]["D"], id=e["gov"]["id"],
                                     ground=e["gov"]["ground"], limit=e["gov"]["limit"], total=e["total"],
                                     tons=e["tons"], n=len(loaded), note="")
            if not e["ok"]:
                drop.add(e["gov"]["hole"])
                continue
            lo, hi = e["W"], e["W"] * 12                           # heaviest charge per delay that still passes
            for _ in range(30):
                m = (lo + hi) / 2
                p = sum(curve.chance(r["D"], m, r["ground"], r["limit"], e["decked"]) for r in e["rows"] if r["limit"] is not None)
                lo, hi = (m, hi) if p <= PERMIT["chance"] else (lo, m)
            hit = find_timing(t, lo)
            if hit and all(x[3] for x in ds04_check(hit[0])):
                final, pat = hit
                pat.update(loading=name, left_out=sorted(everything - loaded))
                return final[COLS], pat, [ladder[k] for k in sorted(ladder)]
            ladder[out_n]["note"] = "No timing inside DS-04 keeps the charges apart"
            ends = sorted(loaded, key=lambda h: pos[h])
            drop |= {ends[-1], ends[0]}
        for hole in drop:
            for cut in cuts(hole, loaded):
                nxt = loaded - cut
                if nxt and nxt not in seen:
                    seen.add(nxt)
                    tick += 1
                    heapq.heappush(heap, (len(everything) - len(nxt), tick, nxt))
    return None, None, [ladder[k] for k in sorted(ladder)]


# ------------------------------------------------------------------------------------------
# Output
# ------------------------------------------------------------------------------------------
def pct(p):
    return "-" if p is None else ("<0.1%" if p < 0.001 else "%.1f%%" % (100 * p))


def write_shot(shot, path):
    """DS-04 loading and timing file: one line for each charge, empty holes not in it."""
    o = shot[COLS].copy()
    for c in ("Burden_ft", "Spacing_ft", "Lb", "Fire_ms"):
        if (o[c] == o[c].round()).all():
            o[c] = o[c].astype(int)
    o.to_csv(path, index=False, float_format="%.1f")
    return path


def monitors(e, rec):
    """Cond. 15: structures within 500 ft of a loaded hole, and the seismograph there."""
    out, live = [], rec.live_stations()
    for r in e["rows"]:
        if r["kind"] != "protected" or r["D"] > PERMIT["seis_within_ft"]:
            continue
        xy = next(q["xy"] for q in rec.site.receptors if q["id"] == r["id"])
        near = [s for s in live if np.hypot(*(rec.stations[s]["xy"] - xy)) <= AT_STRUCTURE_FT]
        out.append((r["id"], r["name"], r["D"], near[0] if near else None))
    return out


def holds(mon, caution):
    """Things that must be settled before a passing shot is fired."""
    return ["Seismograph at %s" % m[0] for m in mon if m[3] is None] + (["Deck question"] if caution else [])


def verdict(e, rules, mon, caution=None):
    if not (e["ok"] and all(x[3] for x in rules)):
        return "NO GO"
    return "GO WHEN HOLDS CLEAR" if holds(mon, caution) else "GO"


def say(name, e, rules, mon, caution=None):
    print("\n%s" % name)
    print("  %d holes, %d charges, %s lb, %s tons, %d ms first to last" % (
        e["holes"], e["charges"], format(int(e["lb"]), ","), format(int(round(e["tons"], -2)), ","), e["span"]))
    g = e["together"]
    print("  Charge per delay: %d lb%s" % (e["W"], "" if len(g) == 1 else "  (%d charges inside 8 ms: holes %s)" % (
        len(g), ", ".join("%d%s at %d ms" % (h, "" if d == "-" else d, t) for h, d, t in zip(g["Hole"], g["Deck"], g["Fire_ms"])))))
    print("  %-5s %-26s %8s %9s %9s %9s %8s  %s" % ("", "Structure", "Feet", "Expected", "95% level", "Allowed", "Chance", ""))
    for r in e["rows"]:
        print("  %-5s %-26s %8.0f %9.2f %9.2f %9s %8s  %s" % (
            r["id"], r["name"][:26], r["D"], r["expected"], r["high"], "%.2f" % r["limit"] if r["limit"] else "none",
            pct(r["chance"]), "not protected" if r["ok"] is None else ("go" if r["ok"] else "NO GO")))
    print("  Chance for the whole shot: %s (limit 5%%)" % pct(e["total"]))
    for item, limit, found, ok in rules:
        if not ok:
            print("  DS-04 FAIL: %s is %s, limit %s" % (item, found, limit))
    for i, n, d, s in mon:
        print("  Seismograph needed at %s %s (%.0f ft): %s" % (i, n, d, s + " is there, confirm it is working" if s
                                                               else "NONE THERE. Do not fire until one is in"))
    v = verdict(e, rules, mon, caution)
    if caution and v != "NO GO":
        print("  " + caution)
    print("  ==> %s%s" % (v, ": " + "; ".join(holds(mon, caution)) if v.startswith("GO WHEN") else ""))


def deck_caution(shot, rec, curve):
    """Warn when a decked design would fail if it ran above the curve as past decked shots did."""
    if curve.deck_term or not (shot["Deck"] != "-").any() or rec.pairs[rec.pairs["kind"] == 0].query("Decked").empty:
        return None
    c = Curve(rec.pairs, deck_term=True)
    f, e = c.deck_factor(), evaluate(shot, rec.site, c)
    if e["total"] <= PERMIT["chance"]:
        return None
    return ("CAUTION, decks. Past decked shots ran %.2f times the site curve (95%% range %.2f to %.2f). The curve does not carry that. "
            "If it holds here the chance for the whole shot is %s, not %s."
            % (f[0], f[1], f[2], pct(e["total"]), pct(evaluate(shot, rec.site, curve)["total"])))


def alternatives(rec):
    """The same question asked of the data in other reasonable ways."""
    p = rec.pairs
    trig = p[p["kind"] == 0]
    out = [("Decked shots on their own readings", Curve(p, deck_term=True)),
           ("Clipped records left out", Curve(p[p["kind"] != 1])),
           ("Separate slope for each ground", Curve(p, split_slope=True)),
           ("Each ground fitted alone", {g: Curve(p, only=g) for g in ("rock", "alluvium")}),
           ("Cube root of the charge (fits worse)", Curve(p, power=1 / 3.0)),
           ("Triggered records only (reads low)", Curve(trig))]
    return out


def chart(rec, curve, finals, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    fig, ax = plt.subplots(figsize=(9.6, 6.2), dpi=150)
    p, x = rec.pairs, np.geomspace(8, 300, 80)
    for g, col in (("rock", "#1f4e79"), ("alluvium", "#c55a11")):
        q = p[(p["Ground"] == g)]
        ax.scatter(q["SD"][q["kind"] == 0], q["y"][q["kind"] == 0], s=17, color=col, alpha=.75, lw=0,
                   label="%s, measured (%d)" % (g.capitalize(), (q["kind"] == 0).sum()))
        if (q["kind"] == 1).any():
            ax.scatter(q["SD"][q["kind"] == 1], q["y"][q["kind"] == 1], s=42, marker="^", facecolor="none", edgecolor=col,
                       label="%s, clipped, at least (%d)" % (g.capitalize(), (q["kind"] == 1).sum()))
        ax.scatter(q["SD"][q["kind"] == -1], q["y"][q["kind"] == -1] * (.93 if g == "rock" else .87), s=14, marker="|",
                   color=col, alpha=.6, label="%s, no trigger, below (%d)" % (g.capitalize(), (q["kind"] == -1).sum()))
        lv = np.array([curve.levels(v, 1.0, g) for v in x])
        ax.plot(x, lv[:, 0], color=col, lw=1.4, label="%s, expected" % g.capitalize())
        ax.plot(x, lv[:, 1], color=col, lw=1.4, ls="--", label="%s, 95%% level" % g.capitalize())
    for name, e in finals:
        r = e["gov"]
        ax.scatter([r["SD"]], [r["limit"]], marker="D", s=52, color="k", zorder=5)
        ax.annotate("%s limit at %s" % (name, r["id"]), (r["SD"], r["limit"]), xytext=(9, 7), textcoords="offset points",
                    fontsize=9, fontweight="bold")
    ax.set(xscale="log", yscale="log", xlim=(8, 300), ylim=(.03, 5), xlabel="Scaled distance, nearest hole, ft / sqrt(lb in 8 ms)",
           ylabel="Peak particle velocity, largest component, in/s")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: "%g" % v))
    ax.set_xticks([10, 20, 50, 100, 200])
    ax.grid(True, which="both", lw=.3, color="#bbbbbb")
    ax.legend(fontsize=7.5, ncol=2, loc="upper right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def workbook(path, rec, curve, results, planned_name):
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    wb.properties.creator = ""
    PC = '[<0.001]"<0.1%";0.0%'
    head, thin = PatternFill("solid", fgColor="1F3864"), Side(style="thin", color="BFBFBF")
    green, red, amber = [PatternFill("solid", fgColor=c) for c in ("C6E0B4", "F8CBAD", "FFE699")]

    def sheet(title, heading, sub, first=False):
        ws = wb.active if first else wb.create_sheet()
        ws.title = title
        ws["A1"], ws["A1"].font = heading, Font(name="Calibri", bold=True, size=14)
        for i, s in enumerate(sub):
            ws.cell(2 + i, 1, s).font = Font(name="Calibri", color="404040")
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.oddFooter.center.text = title + ", page &P of &N"
        return ws, len(sub) + 3

    def table(ws, r0, cols, rows, fmt=None, widths=None, freeze=True, wrap=()):
        for j, c in enumerate(cols, 1):
            x = ws.cell(r0, j, c)
            x.font, x.fill = Font(name="Calibri", bold=True, color="FFFFFF"), head
            x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if j in wrap else "center", indent=int(j in wrap))
            x.border = Border(thin, thin, thin, thin)
        for i, row in enumerate(rows, r0 + 1):
            for j, v in enumerate(row, 1):
                if isinstance(v, (float, np.floating)) and (v != v):
                    v = None
                elif isinstance(v, np.generic):
                    v = v.item()
                x = ws.cell(i, j, v)
                x.border = Border(thin, thin, thin, thin)
                side = ("left" if j in wrap else None) if j in wrap or not isinstance(v, str) else (
                    "left" if len(v) > 24 else "center")
                x.alignment = Alignment(vertical="top", wrap_text=j in wrap, horizontal=side, indent=int(j in wrap))
                if fmt and fmt.get(j) and v is not None and not isinstance(v, str):
                    x.number_format = fmt[j]
                if isinstance(v, str):
                    if v in ("NO GO", "FAIL"):
                        x.fill = red
                    elif v in ("GO", "go", "pass"):
                        x.fill = green
                    elif v.startswith("GO WHEN"):
                        x.fill = amber
        for j, w in enumerate(widths or [], 1):
            ws.column_dimensions[get_column_letter(j)].width = w
        if freeze:
            ws.freeze_panes = ws.cell(r0 + 1, 1)
            ws.print_title_rows = "%d:%d" % (r0, r0)
        return r0 + len(rows) + 1

    deck = Curve(rec.pairs, deck_term=True)
    versions = [(s,) + v for s, res in results.items() for v in res["versions"]]
    # ---- Summary
    ws, r = sheet("Summary", "Barrett Ridge Quarry: vibration design of planned shots",
                  ["MUP 14-0386-M2 Conditions 12 to 15 and DS-04 Rev 6. Ground vibration only. Planned shots: " + planned_name,
                   "The chance is for the whole shot: the chances at all structures and the water main added together. Limit 5%. Fallback figures include the extra that past decked shots ran above the curve."], True)
    rows = []
    for s, v, t, e, rules, mon, ca in versions:
        g = e["gov"]
        rows.append([s, v, e["holes"], int(round(e["tons"], -2)), int(e["W"]), e["span"], g["id"] + " " + g["name"],
                     g["expected"], g["high"], g["limit"], e["total"],
                     "pass" if all(x[3] for x in rules) else "FAIL", verdict(e, rules, mon, ca),
                     "; ".join(holds(mon, ca)) if verdict(e, rules, mon, ca) != "NO GO" else None])
    r = table(ws, r, ["Shot", "Version", "Holes loaded", "Tons", "Lb per 8 ms", "First to last, ms", "Structure that governs",
                      "Expected, in/s", "95% level, in/s", "Allowed, in/s", "Chance, whole shot", "DS-04", "Result", "Open holds"], rows,
              {4: "#,##0", 8: "0.00", 9: "0.00", 10: "0.00", 11: PC}, [9, 13, 8, 9, 8, 9, 25, 10, 10, 10, 10, 8, 24, 24], False, (7, 14))
    r += 1
    ws.cell(r, 1, "What changes and what has to happen before firing").font = Font(name="Calibri", bold=True, size=12)
    lines = []
    for s, res in results.items():
        pat = res["pattern"]
        final = res["final"]
        if pat:
            a = res["versions"][0][2]
            txt = "%s: %d ms hole to hole, %d ms row to row" % (s, pat["hole"], pat["row"])
            txt += ", two equal decks per hole, lower deck %d ms after upper" % pat["deck"] if pat["deck"] else ", loading as drawn"
            txt += ". Charges are never closer than %d ms. " % pat["gap"] if pat["gap"] >= PERMIT["window_ms"] else ". "
            txt += "All drilled holes are loaded." if not pat["left_out"] else "Left empty and capped: holes %s (%d). Cost %s tons." % (
                ", ".join(map(str, pat["left_out"])), len(pat["left_out"]),
                format(int(round(a["tons"], -2) - round(final[2]["tons"], -2)), ","))
            lines.append(txt)
        elif res["versions"][0][2]["ok"] and all(x[3] for x in res["versions"][0][3]):
            lines.append("%s: fire as drawn." % s)
        else:
            lines.append("%s: no version inside DS-04 meets the permit. Do not fire." % s)
        for i, n, d, st in final[4]:
            lines.append("%s: %s %s is %.0f ft from a loaded hole, so a seismograph must be there (Cond. 15). %s" % (
                s, i, n, d, "Station %s is there; confirm it is working." % st if st else "None is there now. Do not fire until one is in."))
        if any(x["beyond"] for x in final[2]["rows"]):
            lines.append("%s: scaled distance at %s is closer than any reading on that ground. See Basis." % (
                s, ", ".join(x["id"] for x in final[2]["rows"] if x["beyond"])))
    for s, res in results.items():
        c = res["final"][5]
        if c:
            lines.append("%s: %s%s" % (s, c, " The fallback version carries it: %d holes, %s tons." % (
                res["fallback"][0][2]["holes"], format(int(round(res["fallback"][0][2]["tons"], -2)), ",")) if res["fallback"] else ""))
    lines.append("Every shot needs at least three working seismographs (Cond. 15).")
    for i, l in enumerate(lines, r + 1):
        ws.cell(i, 1, l).alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=14)
        ws.row_dimensions[i].height = 15 * (1 + len(l) // 165)
    # ---- Structures
    ws, r = sheet("Structures", "Every structure, every version",
                  ["Expected = even chance of more or less. 95% level = one shot in twenty would go over it. "
                   "Distance is from the nearest loaded hole."])
    rows = [[s, v, x["id"], x["name"], x["ground"], x["D"], x["hole"], int(e["W"]), x["SD"], x["expected"], x["high"],
             x["limit"] if x["limit"] else "none", x["basis"], x["chance"] if x["chance"] is not None else "n/a",
             "n/a" if x["ok"] is None else ("go" if x["ok"] else "NO GO")]
            for s, v, t, e, rules, mon, ca in versions for x in e["rows"]]
    table(ws, r, ["Shot", "Version", "ID", "Structure", "Ground", "Distance, ft", "Nearest hole", "Lb per 8 ms", "Scaled distance",
                  "Expected, in/s", "95% level, in/s", "Allowed, in/s", "Basis of allowed level", "Chance of exceeding", "Result"], rows,
          {6: "#,##0", 9: "0.0", 10: "0.00", 11: "0.00", 12: "0.00", 14: PC},
          [9, 14, 6, 25, 10, 10, 9, 9, 10, 10, 10, 10, 34, 11, 9], True, (4, 13))
    # ---- DS-04
    ws, r = sheet("DS-04 check", "DS-04 Rev 6, every limit", ["Rows with FAIL stop the shot."])
    table(ws, r, ["Shot", "Version", "Item", "Limit", "Found", "Result"],
          [[s, v, a, b, c, "pass" if ok else "FAIL"] for s, v, t, e, rules, mon, ca in versions for a, b, c, ok in rules],
          None, [9, 14, 30, 32, 26, 10], True, (3, 4, 5))
    # ---- Holes left out
    trimmed = [(s, res) for s, res in results.items() if res["pattern"] and res["pattern"]["left_out"]]
    alts = alternatives(rec)
    freq = {g: rec.pairs[(rec.pairs["kind"] == 0) & (rec.pairs["Ground"] == g)]["Freq"].astype(float).values for g in ("rock", "alluvium")}
    if trimmed:
        ws, r = sheet("Holes left out", "Why not fewer holes left out",
                      ["Each line is the best that can be done with that many holes empty, at the lightest loading DS-04 allows and every charge 8 ms or more apart.",
                       "The design uses the column headed 'Chance, whole shot'. The columns to its right ask the same question of the records in other ways, to show how firm the answer is. The fallback uses the decked-shot column."])
        rows = []
        for s, res in trimmed:
            more = []
            if res["fallback"]:                                    # carry on down to the fallback
                for q in res["fallback"][2]:
                    if q["out"] > res["ladder"][-1]["out"]:
                        q = dict(q, total=curve.chance(q["D"], q["W"], q["ground"], q["limit"]), note="Not needed")
                        more.append(q)
                if more:
                    more[-1]["note"] = "Fallback"
            for q in res["ladder"] + more:
                row = [s, q["out"], q["n"], int(round(q["tons"], -2)), "decked" if q["loading"] == "decks" else "as drawn",
                       int(q["W"]), q["id"], q["D"], q["total"]]
                for nm, c in alts:
                    c = c[q["ground"]] if isinstance(c, dict) else c
                    row.append(c.chance(q["D"], q["W"], q["ground"], q["limit"], q["decked"]))
                pl = next(x for x in rec.site.receptors if x["id"] == q["id"])
                row.append(float(np.mean([curve.chance(q["D"], q["W"], q["ground"], ri8507(f, "plaster" in pl["basis"]), q["decked"])
                                          for f in freq[q["ground"]]])) if pl["kind"] == "protected" else None)
                row.append(("Used" if q["total"] <= PERMIT["chance"] else "Over 5%") if not q["note"] else q["note"])
                rows.append(row)
        table(ws, r, ["Shot", "Holes empty", "Holes loaded", "Tons", "Loading", "Lb per 8 ms", "Governs", "Distance, ft", "Chance, whole shot"]
              + [a[0] for a in alts] + ["Allowed level raised with frequency", "Outcome"], rows,
              dict([(4, "#,##0"), (8, "#,##0")] + [(j, PC) for j in range(9, 17)]),
              [9, 8, 8, 9, 10, 8, 9, 10, 11, 13, 12, 13, 12, 13, 14, 14, 12], False)
    # ---- Site curve
    ws, r = sheet("Site curve", "How this site carries vibration", ["PPV = K x (D / sqrt W)^-n, with W the most weight in any 8 ms and D the distance from the nearest hole. From the records listed in this workbook."])
    p = rec.pairs
    both = Curve(p, split_slope=True)
    lr = 2 * (curve.nll - both.nll)
    over = known = 0
    for _, q in p[p["kind"].notna()].iterrows():
        hi = curve.levels(q["D"], q["W"], q["Ground"], q["Decked"])[1]
        if q["kind"] == 0 or (q["kind"] == -1 and q["y"] <= hi) or (q["kind"] == 1 and q["y"] > hi):
            if hi >= 0.05:
                known += 1
                over += bool(q["kind"] >= 0 and q["y"] > hi)
    cub = Curve(p, power=1 / 3.0)
    dq, df = p[p["Decked"] & (p["kind"] >= 0)], deck.deck_factor()
    on = lambda g: ", ".join([k for k, v in rec.stations.items() if v["ground"] == g] + [x["id"] for x in rec.site.receptors if x["ground"] == g])
    info = [("K on rock", curve.K("rock"), "0.0", "Outside the alluvium outline on the site plan: " + on("rock")),
            ("K on alluvium", curve.K("alluvium"), "0.0", "Inside the alluvium outline on the site plan: " + on("alluvium")),
            ("Alluvium over rock, same shot and scaled distance", math.exp(curve.p[2]), "0.00", "Times as strong"),
            ("n, both grounds", curve.n_slope, "0.000", "Separate slopes fit no better (p = %.2f)" % stats.chi2.sf(max(lr, 0), 1)),
            ("Scatter, standard deviation of ln PPV", curve.s, "0.000", "About two readings in three fall within a factor of %.2f of expected" % math.exp(curve.s)),
            ("Readings used at full value", curve.n, "0", "%d on rock, %d on alluvium" % (curve.count["rock"], curve.count["alluvium"])),
            ("Clipped readings, used as 'at least'", int((p["kind"] == 1).sum()), "0", "Peak reached the range setting"),
            ("No trigger, used as 'below'", int((p["kind"] == -1).sum()), "0", "Seismograph proved working by its daily self-checks"),
            ("Closest scaled distance measured, rock", curve.sd_min["rock"], "0.0", "Nearest reading %.0f ft from a hole" % curve.d_min["rock"]),
            ("Closest scaled distance measured, alluvium", curve.sd_min["alluvium"], "0.0", "Nearest reading %.0f ft from a hole" % curve.d_min["alluvium"]),
            ("Back-check: readings above the 95% level", over / float(known), "0.0%", "%d of %d where the answer is known. 5%% would be perfect" % (over, known)),
            ("Decked shots against the curve", df[0], "0.00", "Times as strong as the curve says. %d shots, %d readings; 95%% range %.2f to %.2f. %s" % (
                dq["Shot"].nunique(), len(dq), df[1], df[2], "Included in this run" if curve.deck_term else "Not in the curve. The fallback version carries it")),
            ("Square root against cube root scaling", cub.nll - curve.nll, "0.0", "Log-likelihood in favor of square root" if cub.nll > curve.nll else "Log-likelihood; negative favors cube root")]
    table(ws, r, ["Item", "Value", "Note"], [[a, b, d] for a, b, c, d in info], None, [48, 12, 84], False, (1, 3))
    for i, (a, b, c, d) in enumerate(info, r + 1):
        ws.cell(i, 2).number_format = c
    r += len(info) + 2
    for q in ["95%% level = exp[ ln K - n ln(SD) + t x se ], t one-sided with %d degrees of freedom. se = sqrt(scatter^2 + uncertainty of the curve at that point)." % curve.df,
              "Chance of exceeding = probability that one new shot goes over the allowed level on the same distribution."]:
        ws.cell(r, 1, q)
        r += 1
    img = os.path.join(os.path.dirname(os.path.abspath(path)), "_chart.png")
    chart(rec, curve, [(s, res["final"][2]) for s, res in results.items()], img)
    pic = Image(img)
    pic.width, pic.height = 864, 558
    ws.add_image(pic, "A%d" % (r + 1))
    ws.page_setup.fitToHeight = 1
    # ---- Record list
    ev, c = rec.ev, rec.ev["Use"].value_counts()
    ws, r = sheet("Record list", "Every triggered seismograph record, relied on or set aside (Condition 14)",
                  ["%d records: %s. Daily self-checks (%d) are not vibration records and are not listed." % (
                      len(ev), ", ".join("%d %s" % (n, k.lower()) for k, n in c.items()), rec.n_checks),
                   "Working seismographs that did not trigger are also relied on. They are on the next sheet."])
    pr = rec.pairs.set_index(["Shot", "Station"])
    rows = []
    for i, (_, e) in enumerate(ev.sort_values("when").iterrows(), 1):
        k = (e["Shot"], e["Station"])
        q = pr.loc[k] if e["Shot"] and k in pr.index else None
        rows.append([i, e["File"], e["Serial"], e["Station"], e["raw"].to_pydatetime(), e["Shot"] or None, e["Tran"], e["Vert"], e["Long"],
                     e["PPV"], ">100" if str(e[e["PeakComp"] + "Freq_Hz"]).startswith(">") else e["Freq"], e["Range"],
                     None if q is None else q["D"], None if q is None else q["W"], None if q is None else q["SD"], e["Use"], e["Reason"]])
    last = table(ws, r, ["No.", "File", "Serial", "Station", "Date and time on the record", "Shot", "Tran, in/s", "Vert, in/s", "Long, in/s", "Peak, in/s",
                         "Freq at peak, Hz", "Range, in/s", "Distance, ft", "Lb per 8 ms", "Scaled distance", "Use", "Reason"], rows,
                 {5: "mm/dd/yyyy hh:mm:ss", 7: "0.000", 8: "0.000", 9: "0.000", 10: "0.000", 12: "0.00", 13: "#,##0", 14: "0", 15: "0.0"},
                 [6, 29, 10, 8, 20, 8, 8, 8, 8, 8, 9, 8, 10, 8, 9, 24, 70], True, (17,))
    ws.auto_filter.ref = "A%d:Q%d" % (r, last - 1)
    # ---- No trigger
    q = p[~p["seen"]]
    ws, r = sheet("No-trigger list", "Shots with no record at a station, and what that means",
                  ["%d shot-and-station pairs: %d where the seismograph was working and did not trigger (relied on), %d that could not be used." % (
                      len(q), (q["kind"] == -1).sum(), (q["kind"] != -1).sum())])
    last = table(ws, r, ["Shot", "Date and time", "Station", "Serial", "Distance, ft", "Lb per 8 ms", "Scaled distance", "Peak was below, in/s", "Use", "Reason"],
                 [[a["Shot"], a["When"].to_pydatetime(), a["Station"], a["Serial"], a["D"], a["W"], a["SD"], a["y"], a["Use"], a["Reason"]] for _, a in q.iterrows()],
                 {2: "mm/dd/yyyy hh:mm", 5: "#,##0", 6: "0", 7: "0.0", 8: "0.000"}, [9, 17, 9, 11, 10, 9, 10, 12, 25, 80], True, (10,))
    ws.auto_filter.ref = "A%d:J%d" % (r, last - 1)
    # ---- Shots
    ws, r = sheet("Past shots", "Charge per delay, recounted for every past shot",
                  ["The blast log gives the heaviest single charge. Condition 12 counts every charge inside 8 ms together, so the site curve uses the recount."])
    rows = []
    for s, l in rec.log.iterrows():
        i = rec.shots[s]
        note = "No hole file. Not used" if i is None else ("Hole file was in state plane, converted" if s in rec.converted else "")
        if i is not None and abs(i["lb"] - float(l["Total lb"])) > 1:
            note += " Hole file and log totals differ"
        rows.append([s, l["when"].to_pydatetime(), l["Bench"], l["Holes"], l["Total lb"], None if i is None else i["lb"], l["Max lb/delay"],
                     None if i is None else i["W"], int((p[(p["Shot"] == s)]["kind"] >= 0).sum()), note.strip()])
    table(ws, r, ["Shot", "Date and time", "Bench", "Holes", "Total lb, log", "Total lb, hole file", "Lb/delay, log", "Lb per 8 ms, recounted",
                  "Records relied on", "Note"], rows, {2: "mm/dd/yyyy hh:mm", 5: "#,##0", 6: "#,##0"}, [9, 17, 9, 8, 11, 11, 10, 12, 11, 44], True, (10,))
    # ---- Basis
    ws, r = sheet("Basis", "What the answers rest on", [])
    r = 3
    live = rec.live_stations()
    rows = [("Condition 12", "Charges less than 8 ms apart are added together. Exactly 8 ms apart is counted as separate."),
            ("Condition 13", "Peak is the largest of the three components, not the vector sum. Allowed level is the flat, low-frequency part of RI 8507 Figure B-1: 0.50 in/s for plaster on lath, 0.75 in/s for gypsum board. "
             "The higher levels the figure allows at higher frequency are not claimed, because frequency cannot be promised ahead of a shot."),
            ("Mixed walls", "A building with any plaster on lath is held to the plaster level."),
            ("Condition 14", "The 5% is for the whole blast, so the chances at all structures are added. The margin covers shot-to-shot scatter and the uncertainty of the curve."),
            ("Ground", "Rock or alluvium is read from the geology on the site plan (%s), not from the nearest seismograph." % os.path.basename(rec.site.plan_file)),
            ("Coordinates", "State plane to mine grid by the monuments on the site plan: rotation %.4f degrees, scale %.6f, largest misfit %.3f ft." % (rec.site.angle, rec.site.scale, rec.site.misfit)),
            ("Distance", "From the nearest loaded hole to the structure point in the receptor list, or to the nearest point on the water main line. The building outlines on the site plan are all the same size and are treated as symbols."),
            ("Matching", "A record belongs to a shot if it is within %g minutes of the logged time after clock corrections and within %g minutes of the other seismographs that recorded the same shot." % (MATCH_MIN, CLOCK_TOL_MIN)),
            ("No trigger", "Used as 'below the trigger level' only when the daily self-check passed on the day of the shot and ran again the next day."),
            ("Timing", "Redesigns use one hole delay, one row delay and one deck delay, and keep the end the shot ties in from. When there is a choice, charges are kept up to %d ms apart." % GOOD_GAP_MS),
            ("Tons", "Burden x spacing x (depth - %g ft) / 27 x %.2f tons per cu yd, the blast log basis." % (DS04["subdrill_ft"], TONS_PER_CUYD))]
    for s, res in results.items():
        for x in res["final"][2]["rows"]:
            if x["beyond"]:
                rows.append(("%s at %s" % (s, x["id"]), "The design is at scaled distance %.1f, %.0f ft from the nearest hole. The closest reading on %s is scaled distance %.1f, at %.0f ft. "
                             "The curve is carried inward on the slope both grounds share%s. A seismograph at %s will test it." % (
                                 x["SD"], x["D"], x["ground"], curve.sd_min[x["ground"]], curve.d_min[x["ground"]],
                                 "; readings on rock cover this range" if x["ground"] != "rock" and curve.sd_min["rock"] <= x["SD"] else "", x["name"])))
    for _, c in rec.corr.iterrows():
        rows.append(("Correction, %s" % c["Serial"], "%s to %s: %s. %s" % (c["From"].strftime("%m/%d/%Y %H:%M"), c["To"].strftime("%m/%d/%Y %H:%M"), str(c["Reason"]).rstrip("."), c["Source"])))
    rows += [("Notice", n) for n in rec.notes]
    rows.append(("Seismographs", "Assigned at the end of the records: " + ", ".join("%s (%s)" % k for k in sorted(live.items()))))
    table(ws, r, ["Item", "Basis"], rows, None, [24, 125], False, (1, 2))
    for i, (_, b) in enumerate(rows, r + 1):
        ws.row_dimensions[i].height = 15 * (1 + len(b) // 128)
    wb.save(path)
    os.remove(img)


# ------------------------------------------------------------------------------------------
def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Check planned shots against the vibration permit, from site records.")
    ap.add_argument("planned", help="planned shot file, DS-04 columns, one or more shots")
    ap.add_argument("--data", default=os.path.join(here, "data"), help="folder with the site records (default: data, beside this program)")
    ap.add_argument("--corrections", default=os.path.join(here, "site_corrections.csv"), help="seismograph corrections file")
    ap.add_argument("--out", default="out", help="folder for the workbook and the loading files (default: out)")
    ap.add_argument("--book", default="vibration_results.xlsx", help="workbook file name")
    ap.add_argument("--shot", action="append", help="only this shot number (can repeat)")
    ap.add_argument("--check-only", action="store_true", help="check as drawn, do not look for a version that passes")
    a = ap.parse_args(argv)
    if not os.path.exists(a.planned):
        raise InputError("Planned shot file not found: " + a.planned)
    if not os.path.exists(a.corrections):
        raise InputError("Corrections file not found: " + a.corrections)
    site = Site(a.data)
    rec = Records(a.data, site, a.corrections)
    curve = Curve(rec.pairs, deck_term=False)
    if min(curve.count.values()) < 10:
        raise InputError("Fewer than 10 readings on rock or on alluvium. No curve for that ground")
    print("Site curve from %d readings, %d clipped, %d no-trigger" % (curve.n, (rec.pairs["kind"] == 1).sum(), (rec.pairs["kind"] == -1).sum()))
    print("  Rock:     PPV = %5.1f x SD^-%.2f" % (curve.K("rock"), curve.n_slope))
    print("  Alluvium: PPV = %5.1f x SD^-%.2f" % (curve.K("alluvium"), curve.n_slope))
    planned, notes = read_holes(a.planned, site)
    for n in rec.notes + notes:
        print("  Notice: " + n)
    shots = list(planned["Shot"].unique())
    if a.shot:
        bad = [s for s in a.shot if s not in shots]
        if bad:
            raise InputError("Not in the planned file: " + ", ".join(bad))
        shots = a.shot
    os.makedirs(a.out, exist_ok=True)
    results, stop = {}, False
    for s in shots:
        t = planned[planned["Shot"] == s].copy().reset_index(drop=True)
        if t.duplicated(["Hole", "Deck"]).any() or t.drop_duplicates("Hole").duplicated(["Row", "Col"]).any():
            raise InputError("%s: the same hole, or row and column, appears twice" % s)
        if not site.on_site(t[["Easting", "Northing"]].values):
            raise InputError("%s: hole coordinates are not on this site" % s)
        e, rules = evaluate(t, site, curve), ds04_check(t)
        mon, ca = monitors(e, rec), deck_caution(t, rec, curve)
        say("SHOT %s AS DRAWN" % s, e, rules, mon, ca)
        res = results[s] = dict(versions=[("As drawn", t, e, rules, mon, ca)], pattern=None, ladder=[], fallback=None)
        res["final"] = res["versions"][0]
        final = t if verdict(e, rules, mon) != "NO GO" else None
        if final is None and not a.check_only:
            print("\n  Looking for a version that passes...")
            final, pat, res["ladder"] = redesign(t, site, curve)
            if final is not None:
                e, rules = evaluate(final, site, curve), ds04_check(final)
                mon, ca = monitors(e, rec), deck_caution(final, rec, curve)
                res["pattern"] = pat
                res["final"] = ("To be fired", final, e, rules, mon, ca)
                res["versions"].append(res["final"])
                say("SHOT %s TO BE FIRED" % s, e, rules, mon, ca)
                print("  Timing: %d ms hole to hole, %d ms row to row%s. Closest two charges: %d ms" % (
                    pat["hole"], pat["row"], ", lower deck %d ms after upper" % pat["deck"] if pat["deck"] else "", pat["gap"]))
                print("  Left empty: %s" % (", ".join(map(str, pat["left_out"])) or "none"))
            else:
                print("  No version inside DS-04 meets the permit. Do not fire this shot.")
        if final is not None:
            print("  Loading file: " + write_shot(final, os.path.join(a.out, "%s_loading_timing.csv" % s)))
        if final is not None and ca and not a.check_only:
            print("\n  Looking for a version that still passes with decks running above the curve...")
            dc = Curve(rec.pairs, deck_term=True)
            fb, pat, lad = redesign(t, site, dc)
            if fb is None:
                print("  None found.")
            else:
                e, rules = evaluate(fb, site, dc), ds04_check(fb)
                mon = monitors(e, rec)
                v = ("Fallback", fb, e, rules, mon, None)
                res["versions"].append(v)
                res["fallback"] = (v, pat, lad)
                say("SHOT %s FALLBACK (levels include %.2f for decks)" % (s, dc.deck_factor()[0]), e, rules, mon)
                print("  Left empty: %s" % ", ".join(map(str, pat["left_out"])))
                os.makedirs(os.path.join(a.out, "fallback"), exist_ok=True)
                print("  Fallback file: " + write_shot(fb, os.path.join(
                    a.out, "fallback", "%s_FALLBACK_%d_holes.csv" % (s, e["holes"]))))
        stop |= final is None
    book = os.path.join(a.out, a.book)
    workbook(book, rec, curve, results, os.path.basename(a.planned))
    print("\nWorkbook: " + book)
    return 1 if stop else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except InputError as err:
        print("STOPPED. " + str(err), file=sys.stderr)
        sys.exit(2)
