# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## isolate.py

[Open the file](output/isolate.py) · Python code, 45 KB

```
"""
isolate.py - Emergency shutdown page for Dispatch, Holland Mill system.

    python isolate.py LAT LON
    python isolate.py LAT LON --size 6
    python isolate.py LAT LON --size 6 --bad GV-0123

LAT LON    the point off the crew's phone, decimal degrees
--size     main size in inches, when the crew can see the pipe
--bad      a valve the crew says is not holding. Reruns the shutdown without
           it (SOP D-14 section 5). Repeat it or separate with commas.

Reads the GIS export and the valve exercise log from the "inputs" folder next
to this file, every time it runs. Works the shutdown by SOP D-14 Rev. 5.
Needs Python 3.11 and openpyxl. No internet, no ArcGIS.
"""
import csv
import datetime as dt
import json
import math
import os
import re
import sys
import textwrap
from collections import defaultdict, deque

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = os.path.join(HERE, "inputs")

# ---- Figures the procedure or the memos set ------------------------------
JOIN_FT = 0.5          # GIS export notes: drawn ends land within half a foot
GPS_FT = 15.0          # Adam Ross 11/12/2026: phone point good to about 15 ft
REACH_FT = 20.0        # other mains and sections this close also get named
FAR_FT = 40.0          # farther from any main than this: warn
LOST_FT = 150.0        # farther than this: no answer
ZONE_GRADE = {"MAIN": 540.0, "HIGH": 620.0, "LOW": 450.0}   # E. Ray 11/4/2026
GRADE_SWING_FT = 5.0   # E. Ray 11/4/2026: normal-day movement
PEAK_HOUR = 2.1        # E. Ray 11/4/2026: peak hour over average use
PSI_PER_FT = 1 / 2.31
PSI_MIN, PSI_MAX = 30.0, 80.0   # ASSUMED acceptable service range. SOP D-14
                                # says "acceptable" and gives no numbers.
SHORT_TURNS = 0.80     # under 80% of the usual count = did not run full travel
STALE_DAYS = 3         # the export is nightly; older than this gets a warning
WIDTH = 96


class Plain(Exception):
    """A problem the desk can be told about in plain words."""


# ---- Lat/long to NC state plane, US survey feet (EPSG 2264) ---------------
def to_state_plane(lat, lon):
    """Lambert conformal conic, two standard parallels, GRS80."""
    a, f = 6378137.0, 1 / 298.257222101
    e = math.sqrt(2 * f - f * f)
    rad = math.radians
    p1, p2 = rad(34 + 20 / 60), rad(36 + 10 / 60)
    p0, l0 = rad(33.75), rad(-79.0)
    fe = 609601.2192024384                      # metres = 2,000,000 US ft

    def m(p):
        return math.cos(p) / math.sqrt(1 - (e * math.sin(p)) ** 2)

    def t(p):
        s = e * math.sin(p)
        return math.tan(math.pi / 4 - p / 2) / ((1 - s) / (1 + s)) ** (e / 2)

    n = (math.log(m(p1)) - math.log(m(p2))) / (math.log(t(p1)) - math.log(t(p2)))
    big_f = m(p1) / (n * t(p1) ** n)
    r, r0 = a * big_f * t(rad(lat)) ** n, a * big_f * t(p0) ** n
    th = n * (rad(lon) - l0)
    us = 3937 / 1200
    return (fe + r * math.sin(th)) * us, (r0 - r * math.cos(th)) * us


# ---- Geometry -------------------------------------------------------------
class Line:
    def __init__(self, pts):
        self.pts = [(float(p[0]), float(p[1])) for p in pts]
        self.at = [0.0]
        for (x1, y1), (x2, y2) in zip(self.pts, self.pts[1:]):
            self.at.append(self.at[-1] + math.hypot(x2 - x1, y2 - y1))
        self.length = self.at[-1]
        xs, ys = [p[0] for p in self.pts], [p[1] for p in self.pts]
        self.box = min(xs), min(ys), max(xs), max(ys)

    def box_dist(self, x, y):
        x0, y0, x1, y1 = self.box
        return math.hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1))

    def nearest(self, x, y, lo=None, hi=None):
        """(distance, feet along) of the closest spot, between lo and hi."""
        lo = 0.0 if lo is None else lo
        hi = self.length if hi is None else hi
        best = (float("inf"), lo)
        for i in range(len(self.pts) - 1):
            s0, s1 = self.at[i], self.at[i + 1]
            if s1 < lo or s0 > hi or s1 == s0:
                continue
            (x1, y1), (x2, y2) = self.pts[i], self.pts[i + 1]
            ln = s1 - s0
            s = ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / ln
            s = min(max(s, 0, lo - s0), ln, hi - s0)
            px, py = x1 + (x2 - x1) * s / ln, y1 + (y2 - y1) * s / ln
            d = math.hypot(x - px, y - py)
            if d < best[0]:
                best = (d, s0 + s)
        return best


# ---- Reading the folder ---------------------------------------------------
def _open(name, mode="r", **kw):
    path = os.path.join(INPUTS, name)
    if not os.path.isdir(INPUTS):
        raise Plain(f"There is no 'inputs' folder next to isolate.py. It should be {INPUTS}")
    if not os.path.isfile(path):
        raise Plain(f"The file {name} is missing from the inputs folder ({INPUTS}).")
    try:
        return open(path, mode, **kw)
    except PermissionError:
        raise Plain(f"{name} will not open. Somebody probably has it open in Excel. "
                    "Close it there and run this again.")


def read_features(name, need):
    with _open(name, encoding="utf-8-sig") as fh:
        try:
            data = json.load(fh)
            out = []
            for f in data["features"]:
                if f.get("geometry") and f["geometry"].get("coordinates"):
                    out.append((f["properties"], f["geometry"]))
        except (ValueError, KeyError, TypeError):
            raise Plain(f"{name} is damaged or only half copied. Get a fresh copy of the "
                        "nightly export.")
    if not out:
        raise Plain(f"{name} has nothing in it. Get a fresh copy of the nightly export.")
    gone = [k for k in need if k not in out[0][0]]
    if gone:
        raise Plain(f"{name} has lost a column this script needs: {', '.join(gone)}. "
                    "Call Asset Information.")
    return out


def vid(v):
    return re.sub(r"\s+", "", str(v or "")).upper()


def num(v, default=None):
    try:
        x = float(str(v).strip())
        return x if math.isfinite(x) else default
    except ValueError:
        return default


def text(v):
    return str(v if v is not None else "").strip()


def a_date(v):
    if isinstance(v, dt.datetime):
        return v.replace(tzinfo=None)
    if isinstance(v, dt.date):
        return dt.datetime(v.year, v.month, v.day)
    for fmt in ("%m/%d/%Y", "%Y-%m-%d", "%m/%d/%y", "%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M"):
        try:
            return dt.datetime.strptime(text(v), fmt)
        except ValueError:
            pass
    return None


def read_log():
    """Every visit on the valve exercise log, grouped by valve, oldest first."""
    try:
        import openpyxl
    except ImportError:
        raise Plain("Python on this PC is missing openpyxl, which reads the valve log. Call IT.")
    with _open("valve_exercise_log.xlsx", "rb") as fh:
        try:
            wb = openpyxl.load_workbook(fh, data_only=True)
            sheets = [list(ws.iter_rows(values_only=True)) for ws in wb.worksheets]
        except Exception:
            raise Plain("valve_exercise_log.xlsx will not read. It may be half saved or "
                        "open in Excel. Get a fresh copy from Earl Dunn's crew.")
    need = ("DATE", "VALVE ID", "RESULT", "TURNS", "FOUND", "LEFT")
    for rows in sheets:
        for i, row in enumerate(rows):
            head = [text(c).upper() for c in row]
            if "VALVE ID" not in head:
                continue
            gone = [k for k in need if k not in head]
            if gone:
                raise Plain("The valve log has lost a column this script needs: "
                            + ", ".join(gone) + ". Call Asset Information.")
            col = {h: j for j, h in enumerate(head) if h}
            visits, undated = defaultdict(list), []
            for k, r in enumerate(rows[i + 1:]):
                v = vid(r[col["VALVE ID"]])
                if not v:
                    continue
                when = a_date(r[col["DATE"]])
                if when is None:
                    undated.append(v)
                    continue
                entry = num(r[col["ENTRY"]], k) if "ENTRY" in col else k
                visits[v].append({
                    "date": when, "entry": entry, "turns": num(r[col["TURNS"]]),
                    "result": text(r[col["RESULT"]]).upper(),
                    "found": text(r[col["FOUND"]]).upper()[:1],
                    "left": text(r[col["LEFT"]]).upper()[:1],
                    "notes": text(r[col["NOTES"]]) if "NOTES" in col else ""})
            for v in visits:
                visits[v].sort(key=lambda q: (q["date"], q["entry"]))
            return visits, undated
    raise Plain("The valve log has no row of headings with VALVE ID in it. "
                "Was the wrong file saved over it?")


WHY = {"PAVED": "paved over or buried", "SPINS": "stem spins, gate does not move",
       "FRZ": "seized", "LEAKS": "closes but still passes water",
       "SHORT": "does not run its full travel", "MARKED": "marked bad on this run"}


def day(d):
    return f"{d.month}/{d.day}/{d.year}"


class Valve:
    """One valve: where it sits, whether it is open now, whether it will hold."""

    def __init__(self, p, visits, usual):
        self.id = vid(p["VALVEID"])
        self.size = num(p["SIZE_IN"], 0)
        self.use = text(p.get("USE")).upper()
        self.where = text(p.get("LOCATION")) or "no location on the map"
        self.normally_closed = text(p["NORMPOS"]).upper().startswith("C")
        self.last = visits[-1] if visits else None
        left = next((v["left"] for v in reversed(visits) if v["left"] in ("O", "C")), None)
        self.closed = (left == "C") if left else self.normally_closed
        self.usual = usual(self.size)
        self.fault = None
        if self.last:
            r, t = self.last["result"], self.last["turns"]
            if r in ("OK", "HARD"):
                if t is not None and t < SHORT_TURNS * self.usual:
                    self.fault = "SHORT"
            else:
                self.fault = r if r in WHY else (r or "BLANK")
        self.judge()

    def judge(self):
        # A gate that is seized or spinning in the closed position is stopping
        # the water where it sits. Nobody can open it, but it is an edge.
        self.stuck_shut = self.closed and self.fault in ("FRZ", "SPINS")
        self.holds = self.fault is None or self.stuck_shut
        self.works = self.fault is None

    def mark_bad(self):
        self.fault = "MARKED"
        self.judge()

    def repair(self):
        self.fault, self.closed = None, self.normally_closed
        self.judge()

    def why(self):
        if not self.fault:
            return ""
        s = WHY.get(self.fault, f"log code '{self.fault}' not known, not trusted")
        if self.fault == "SHORT":
            s += f", {self.last['turns']:.0f} turns of about {self.usual:.0f}"
        if self.stuck_shut:
            s += " in the CLOSED position"
        return s + (f" ({day(self.last['date'])})" if self.last and self.fault != "MARKED" else "")


# ---- The network ----------------------------------------------------------
class Network:
    """Mains cut into pieces at every valve, and what joins the pieces."""

    def __init__(self):
        self.notes = []
        self.load_mains()
        self.load_facilities()
        self.load_valves()
        self.cut_mains()
        self.join_pieces()
        self.load_customers()
        self.load_hydrants()

    def load_mains(self):
        self.mains = {}
        for p, g in read_features("water_mains.geojson",
                                  ("MAINID", "TYPE", "DIAM_IN", "MATERIAL", "STREET", "ZONE")):
            parts = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
            for i, pts in enumerate(parts):
                key = text(p["MAINID"]) + (f"/{i + 1}" if i else "")
                line = Line(pts)
                if key in self.mains:
                    self.notes.append(f"Main {key} is in the export twice. First one used.")
                elif line.length > 0:
                    self.mains[key] = (p, line)
        x, y = next(iter(self.mains.values()))[1].pts[0]
        if abs(x) <= 180 and abs(y) <= 90:
            raise Plain("The mains export is in degrees, not state plane feet. "
                        "Asset Information needs to re-export it.")

    def load_facilities(self):
        self.facs = []
        for p, g in read_features("facilities.geojson",
                                  ("FACID", "FTYPE", "NAME", "ZONE_IN", "ZONE_OUT", "STATUS")):
            self.facs.append({**p, "xy": tuple(map(float, g["coordinates"][:2])),
                              "on": text(p["STATUS"]).upper() == "IN SERVICE",
                              "FTYPE": text(p["FTYPE"]).upper()})

    def near_mains(self, x, y, reach):
        out = []
        for k, (p, line) in self.mains.items():
            if line.box_dist(x, y) <= reach:
                d, s = line.nearest(x, y)
                if d <= reach:
                    out.append((d, s, k))
        return sorted(out)

    def load_valves(self):
        visits, undated = read_log()
        self.log_through = max((v[-1]["date"] for v in visits.values()), default=None)
        counts = defaultdict(list)
        feats = read_features("system_valves.geojson",
                              ("VALVEID", "SIZE_IN", "NORMPOS", "LOCATION"))
        size = {vid(p["VALVEID"]): num(p["SIZE_IN"], 0) for p, g in feats}
        for v, vs in visits.items():
            for q in vs:
                if q["result"] in ("OK", "HARD") and q["turns"]:
                    counts[size.get(v)].append(q["turns"])

        def usual(s):
            """Usual full count for a size: what the log shows, else 3 x size + 2."""
            c = sorted(counts.get(s, []))
            return c[len(c) // 2] if len(c) >= 10 else 3 * s + 2

        self.valves, self.valve_at = {}, {}
        for p, g in feats:
            v = Valve(p, visits.get(vid(p["VALVEID"]), []), usual)
            x, y = g["coordinates"][:2]
            near = self.near_mains(x, y, 5.0)
            if not near:
                self.notes.append(f"{v.id} ({v.where}) is not drawn on any main. Left out.")
                continue
            # Two mains in reach: take the one whose street the location names.
            tie = [n for n in near if n[0] <= near[0][0] + 0.3 and n[0] <= 1.0]
            tie.sort(key=lambda n: (not v.where.upper().startswith(
                text(self.mains[n[2]][0]["STREET"]).upper() + ","), n[0]))
            d, s, k = (tie or near)[0]
            v.xy = (float(x), float(y))
            self.valves[v.id], self.valve_at[v.id] = v, (k, s)
        if undated:
            self.notes.append("Log lines with no readable date were skipped: "
                              + ", ".join(sorted(set(undated))[:6]) + ".")
        lost = sorted(set(visits) - set(size))
        if lost:
            self.notes.append("On the valve log but not on the map: " + ", ".join(lost[:6])
                              + (" and more." if len(lost) > 6 else "."))

    def cut_mains(self):
        self.pieces, self.of_main, self.valve_ends = [], defaultdict(list), {}
        on = defaultdict(list)
        for v, (k, s) in self.valve_at.items():
            on[k].append((s, v))
        for k, (p, line) in self.mains.items():
            lo = 0.0
            for s, v in sorted(on[k]) + [(line.length, None)]:
                self.of_main[k].append(len(self.pieces))
                self.pieces.append((k, lo, s))
                if v:
                    self.valve_ends[v] = (len(self.pieces) - 1, len(self.pieces))
                lo = s
        self.beside = defaultdict(list)          # piece -> [(valve, other piece)]
        for v, (a, b) in self.valve_ends.items():
            self.beside[a].append((v, b))
            self.beside[b].append((v, a))

    def piece_at(self, k, s):
        ids = self.of_main[k]
        for i in ids:
            if s < self.pieces[i][2]:
                return i
        return ids[-1]

    def join_pieces(self):
        """Joints where an end touches a main. Boosters and PRVs are one-way."""
        self.joined = defaultdict(set)
        self.stations = []                       # (facility, piece in, piece out)
        ends, at_station = defaultdict(list), {}
        for k, (p, line) in self.mains.items():
            for (x, y), i in ((line.pts[0], self.of_main[k][0]), (line.pts[-1], self.of_main[k][-1])):
                for f in self.facs:
                    if f["FTYPE"] not in ("SUPPLY", "TANK") and math.dist((x, y), f["xy"]) <= 2 * JOIN_FT:
                        ends[f["FACID"]].append((i, text(p["ZONE"])))
                        at_station[i, x, y] = f["FACID"]
        split = {}
        for f in self.facs:
            e = ends.get(f["FACID"], [])
            zi = [i for i, z in e if z == text(f["ZONE_IN"])]
            zo = [i for i, z in e if z == text(f["ZONE_OUT"])]
            if f["FTYPE"] in ("SUPPLY", "TANK"):
                continue
            if zi and zo and f["ZONE_IN"] != f["ZONE_OUT"]:
                self.stations.append((f, zi[0], zo[0]))
                split[f["FACID"]] = {self.pieces[i][0] for i in zi}, {self.pieces[i][0] for i in zo}
            else:
                self.notes.append(f"{f['FACID']} ({f['NAME']}) does not sit between two mains "
                                  "on the map. It was treated as plain open pipe.")
        for k, (p, line) in self.mains.items():
            for (x, y), i in ((line.pts[0], self.of_main[k][0]), (line.pts[-1], self.of_main[k][-1])):
                fac = split.get(at_station.get((i, x, y)))
                for d, s, j in self.near_mains(x, y, JOIN_FT + 0.01):
                    if j == k or (fac and ((k in fac[0]) != (j in fac[0])) and (k in fac[0] | fac[1])
                                  and (j in fac[0] | fac[1])):
                        continue
                    q = self.piece_at(j, s)
                    self.joined[i].add(q)
                    self.joined[q].add(i)
        self.by_station = defaultdict(list)      # piece -> [(facility, other, downstream?)]
        for f, a, b in self.stations:
            self.by_station[a].append((f, b, True))
            self.by_station[b].append((f, a, False))
        self.supplies = []
        for f in self.facs:
            if f["FTYPE"] in ("SUPPLY", "TANK"):
                near = self.near_mains(*f["xy"], 5.0)
                if near:
                    self.supplies.append((f, self.piece_at(near[0][2], near[0][1])))
                else:
                    self.notes.append(f"{f['FACID']} ({f['NAME']}) is not drawn on any main, "
                                      "so it was not counted as a supply.")
        if not any(f["on"] for f, i in self.supplies):
            raise Plain("The facilities export shows no supply or tank in service. "
                        "That cannot be right. Call Asset Information.")

    def load_customers(self):
        self.cust, lost = defaultdict(list), 0
        with _open("customer_meters.csv", encoding="utf-8-sig", newline="") as fh:
            rd = csv.DictReader(fh)
            need = ("ACCT", "SERVICE_ADDRESS", "UNITS", "CRIT", "STATUS", "MAINID", "X_FT",
                    "Y_FT", "ELEV_FT")
            gone = [k for k in need if k not in (rd.fieldnames or [])]
            if gone:
                raise Plain("customer_meters.csv has lost a column this script needs: "
                            + ", ".join(gone) + ". Call Asset Information.")
            for r in rd:
                if text(r["STATUS"]).upper() == "INACTIVE":
                    continue
                k, x, y = text(r["MAINID"]), num(r["X_FT"]), num(r["Y_FT"])
                if k not in self.mains:
                    near = self.near_mains(x, y, 100.0) if x and y else []
                    if not near:
                        lost += 1
                        continue
                    k = near[0][2]
                s = self.mains[k][1].nearest(x, y)[1] if x and y else 0.0
                addr = text(r["SERVICE_ADDRESS"])
                units = num(r["UNITS"], 1)
                self.cust[self.piece_at(k, s)].append({
                    "acct": text(r["ACCT"]), "addr": addr, "name": text(r.get("NAME")),
                    "street": re.sub(r"^\d+\S*\s+", "", addr) or "(no street)",
                    "units": int(units), "class": text(r.get("CLASS")).upper(),
                    "crit": text(r["CRIT"]).upper().startswith("Y"), "elev": num(r["ELEV_FT"]),
                    "gpd": num(r.get("AVG_GPD"), 0.0)})
        if lost:
            self.notes.append(f"{lost} active accounts are on a main that is not in the export "
                              "and could not be placed. They are not in the counts.")
        self.units = [sum(c["units"] for c in self.cust.get(i, ())) for i in range(len(self.pieces))]

    def load_hydrants(self):
        self.hyd = defaultdict(list)
        for p, g in read_features("hydrants.geojson", ("HYDID", "LEADID")):
            x, y = g["coordinates"][:2]
            k = text(p["LEADID"])
            if k not in self.mains:
                near = self.near_mains(x, y, 20.0)
                if not near:
                    self.notes.append(f"Hydrant {p['HYDID']} is not on any main. Left out.")
                    continue
                k = near[0][2]
            self.hyd[self.piece_at(k, self.mains[k][1].nearest(x, y)[1])].append(text(p["HYDID"]))

    # ---- SOP D-14 section 2: out from the break to valves that will hold
    def trace(self, start):
        inside, todo = {start}, [start]
        while todo:
            i = todo.pop()
            nxt = list(self.joined[i]) + [o for f, o, down in self.by_station[i]]
            nxt += [o for v, o in self.beside[i] if not self.valves[v].holds]
            for j in nxt:
                if j not in inside:
                    inside.add(j)
                    todo.append(j)
        edge, crossed = [], []
        for i in inside:
            for v, o in self.beside[i]:
                if o not in inside:
                    edge.append(v)
                elif not self.valves[v].holds:
                    crossed.append(v)
        return inside, sorted(set(edge)), sorted(set(crossed))

    # ---- SOP D-14 section 3: what still has an open route from a supply
    def flow(self, sources, shut=(), blocked=()):
        """Pieces water reaches from {piece: grade}, and the grade it arrives at."""
        grade, todo = {}, deque()
        for i, g in sources.items():
            if i not in blocked:
                grade[i] = g
                todo.append(i)
        while todo:
            i = todo.popleft()
            nxt = [(j, grade[i]) for j in self.joined[i]]
            nxt += [(o, grade[i]) for v, o in self.beside[i]
                    if not self.valves[v].closed and v not in shut]
            for f, o, down in self.by_station[i]:
                if down and f["on"]:
                    z = ZONE_GRADE.get(text(f["ZONE_OUT"]), grade[i])
                    nxt.append((o, min(z, grade[i]) if f["FTYPE"] == "PRV" else z))
            for j, g in nxt:
                if j not in grade and j not in blocked:
                    grade[j] = g
                    todo.append(j)
        return grade

    def served(self, shut=(), blocked=()):
        src = {i: ZONE_GRADE.get(text(f["ZONE_OUT"]), 0.0) for f, i in self.supplies if f["on"]}
        return self.flow(src, shut, blocked)

    def shutdown(self, start):
        inside, edge, crossed = self.trace(start)
        close = [v for v in edge if not self.valves[v].closed]
        confirm = [v for v in edge if self.valves[v].closed]
        live = self.served(set(close), inside)
        off = set(range(len(self.pieces))) - inside - set(live)
        return {"start": start, "inside": inside, "edge": edge, "crossed": crossed,
                "close": close, "confirm": confirm, "live": live, "off": off,
                "isolated": sum(self.units[i] for i in inside),
                "cutoff": sum(self.units[i] for i in off)}

    def one_feed(self, r, floor=100):
        """Customers still on who had two routes before this shutdown and now have one."""
        shut, on = set(r["close"]), sum(self.units[i] for i in r["live"])
        everyone = sum(self.units[i] for i in self.served())
        best, ids = 0, []
        for v, z in self.valves.items():
            a, b = self.valve_ends[v]
            if z.closed or z.use == "HYDRANT" or v in shut or a not in r["live"] or b not in r["live"]:
                continue
            lost = on - sum(self.units[i] for i in self.served(shut | {v}, r["inside"]))
            if lost >= max(floor, best):
                had = everyone - sum(self.units[i] for i in self.served({v}))
                if had < lost / 2:
                    best, ids = lost, (ids if lost == best else []) + [v]
        return best, ids

    # ---- SOP D-14 section 4
    def interconnects(self, r):
        """Every zone valve that touches this shutdown, judged."""
        out = []
        for v in sorted(self.valves):
            z = self.valves[v]
            if not z.closed:
                continue
            a, b = self.valve_ends[v]
            hit = [i for i in (a, b) if i in r["inside"]]
            dead = [i for i in (a, b) if i in r["off"]]
            live = [i for i in (a, b) if i in r["live"]]
            o = {"valve": v, "ok": False, "fed": 0, "pass": False}
            if hit and not dead and r["cutoff"]:
                o["why"] = "it opens into the shutdown itself and would feed the break"
            elif dead and not live:
                o["why"] = "both sides of it are out of water"
            elif dead and live:
                g0 = r["live"][live[0]]
                new = self.flow({dead[0]: g0}, set(r["close"]), r["inside"] | set(r["live"]))
                fed = [(c, new[i]) for i in new for c in self.cust.get(i, ())]
                o["fed"] = sum(c["units"] for c, g in fed)
                o["fed_hyd"] = sum(len(self.hyd.get(i, ())) for i in new)
                if not fed:
                    o["why"] = "no customers would come back on through it"
                else:
                    psi = [((g - c["elev"]) * PSI_PER_FT, c) for c, g in fed if c["elev"] is not None]
                    swing = GRADE_SWING_FT * PSI_PER_FT
                    o["grade"] = g0
                    o["lo"], o["hi"] = min(p for p, c in psi), max(p for p, c in psi)
                    o["n_low"] = sum(c["units"] for p, c in psi if p < PSI_MIN)
                    o["n_high"] = sum(c["units"] for p, c in psi if p > PSI_MAX)
                    o["gpd"] = sum(c["gpd"] for c, g in fed)
                    o["tight"] = o["lo"] - swing < PSI_MIN or o["hi"] + swing > PSI_MAX
                    o["psi_ok"] = not (o["n_low"] or o["n_high"]) and len(psi) == len(fed)
                    span = f"{o['lo']:.0f} to {o['hi']:.0f} psi"
                    bad = []
                    if not z.works:
                        bad.append(f"the valve does not work: {z.why()}")
                    if o["n_high"]:
                        bad.append(f"{o['n_high']} of the {o['fed']} customers it would feed go over "
                                   f"{PSI_MAX:.0f} psi (they would see {span})")
                    if o["n_low"]:
                        bad.append(f"{o['n_low']} of the {o['fed']} customers it would feed drop under "
                                   f"{PSI_MIN:.0f} psi (they would see {span})")
                    if len(psi) != len(fed):
                        bad.append("some meters have no elevation on file")
                    o["load"] = self.booster_load(r, g0, o["gpd"])
                    if o["load"] and o["load"][2] and o["load"][1] > o["load"][2] * o["load"][3]:
                        bad.append(f"{o['load'][0]['FACID']} cannot carry the extra load "
                                   f"({o['load'][1]:.0f} gpm at peak hour)")
                    o["ok"] = not bad
                    o["why"] = "; ".join(bad) or f"all {o['fed']} customers stay at {span}"
            else:
                continue
            out.append(o)
        return sorted(out, key=lambda o: (not o["ok"], -o["fed"]))


    def booster_load(self, r, grade, extra_gpd):
        """When the feeding zone has no tank in service, the booster carries it all."""
        here = {i for i, g in r["live"].items() if g == grade}
        if any(f["on"] and i in here for f, i in self.supplies):
            return None
        for f, a, b in self.stations:
            if f["FTYPE"] == "BOOSTER" and f["on"] and b in here:
                gpd = sum(c["gpd"] for i in here for c in self.cust.get(i, ()))
                m = re.search(r"(\d+)\s*x\s*(\d+)\s*gpm", text(f.get("REMARKS")), re.I)
                pumps, each = (int(m[1]), float(m[2])) if m else (0, 0.0)
                return f, (gpd + extra_gpd) * PEAK_HOUR / 1440, pumps, each
        return None


# ---- One run --------------------------------------------------------------
def size_txt(s):
    return f"{s:g} in."


def main_txt(net, k):
    p = net.mains[k][0]
    kind = "hydrant lead" if "HYDRANT" in text(p["TYPE"]).upper() else "main"
    return f"{size_txt(num(p['DIAM_IN'], 0))} {text(p['MATERIAL'])} {kind} on {text(p['STREET'])} ({k})"


def solve(net, lat, lon, size=None):
    """Find the main, work the shutdown, and work any other reading of the point."""
    x, y = to_state_plane(lat, lon)
    near = net.near_mains(x, y, LOST_FT)
    if not near:
        raise Plain(f"No main within {LOST_FT:.0f} ft of {lat:.6f}, {lon:.6f}. Read the point "
                    "back to the crew and check every digit. This tool covers Holland Mill only.")
    sized = [n for n in near if size is None or num(net.mains[n[2]][0]["DIAM_IN"]) == size]
    if not sized:
        have = "; ".join(f"{main_txt(net, k)}, {d:.0f} ft" for d, s, k in near[:4])
        raise Plain(f"The map has no {size_txt(size)} main within {LOST_FT:.0f} ft of that point. "
                    f"What it does have: {have}. Check the size with the crew, or run it again "
                    "without --size.")
    reach = max(REACH_FT, sized[0][0] + REACH_FT - GPS_FT)
    seen = []
    for d, s, k in sized:
        if d <= reach:
            for i in net.of_main[k]:
                _, lo, hi = net.pieces[i]
                di, si = net.mains[k][1].nearest(x, y, lo, hi)
                if di <= reach and hi > lo:
                    seen.append((di, abs(si - s), i, k, si))
    seen.sort()
    results = []
    for di, _, i, k, si in seen:
        if any(i in r["inside"] for r in results):
            continue                             # same shutdown, nothing to ask
        r = net.shutdown(i)
        r.update(main=k, dist=di, at=si)
        results.append(r)
    top = results[0]
    top["others"], top["xy"], top["point"], top["size"] = results[1:], (x, y), (lat, lon), size
    top["ties"] = net.interconnects(top)
    # What each untested valve would cost if it fails
    top["second"] = {}
    for v in top["close"]:
        z = net.valves[v]
        if z.last is None:
            z.holds = False
            again = net.shutdown(top["start"])
            z.holds = True
            top["second"][v] = ([w for w in again["close"] if w not in top["close"]],
                                again["isolated"] + again["cutoff"])
    return top


def order(net, r, ids):
    """Street valves first, then hydrant leads, nearest to the break first."""
    x, y = r["xy"]
    return sorted(ids, key=lambda v: (net.valves[v].use == "HYDRANT",
                                      math.dist((x, y), net.valves[v].xy)))


def people(net, r):
    return ([(c, "isolated") for i in sorted(r["inside"]) for c in net.cust.get(i, ())]
            + [(c, "cut off") for i in sorted(r["off"]) for c in net.cust.get(i, ())])


def critical(net, r):
    rank = {"MED": 0, "SCH": 1}
    return sorted(((c, how) for c, how in people(net, r) if c["crit"]),
                  key=lambda q: (rank.get(q[0]["class"], 2), -q[0]["gpd"]))


def streets(net, r):
    n = defaultdict(int)
    for c, how in people(net, r):
        n[c["street"]] += c["units"]
    return sorted(((s, u) for s, u in n.items() if u), key=lambda q: (-q[1], q[0]))


def hydrants(net, r):
    return (sorted(h for i in r["inside"] for h in net.hyd.get(i, ())),
            sorted(h for i in r["off"] for h in net.hyd.get(i, ())))


def supplies_off(net, r):
    return [f for f, i in net.supplies if f["on"] and i in r["inside"]]


def stations_hit(net, r):
    return [f for f, a, b in net.stations if a in r["inside"] or b in r["inside"]]


def ask(net, r):
    """What to ask the crew when the point fits more than one shutdown."""
    out = []
    for o in r["others"]:
        if o["main"] == r["main"]:
            between = [v for v, (a, b) in net.valve_ends.items()
                       if net.valve_at[v][0] == r["main"]
                       and min(o["at"], r["at"]) - REACH_FT <= net.valve_at[v][1]
                       <= max(o["at"], r["at"]) + REACH_FT
                       and net.valves[v].holds]
            between.sort(key=lambda v: abs(net.valve_at[v][1] - r["at"]))
            lead = f"Same main, but the far side of {between[0]}" if between else "Same main, next section"
            if between:
                lead += f" ({net.valves[between[0]].where})"
        else:
            lead = main_txt(net, o["main"])
        out.append((lead, o))
    return out


def joined_txt(ids):
    return ", ".join(ids)


def interconnect_lines(net, r):
    if not r["cutoff"]:
        t = "NOT NEEDED. Nobody is cut off outside the shutdown."
        return [t]
    good = [o for o in r["ties"] if o["ok"]]
    out = []
    for o in r["ties"]:
        z = net.valves[o["valve"]]
        head = f"{o['valve']} ({z.where}): "
        if o["ok"]:
            s = (f"YES, recommend. Opening it would put {o['fed']} of the {r['cutoff']} cut-off customers "
                 f"back on. {o['why'][0].upper() + o['why'][1:]}.")
            if o["tight"]:
                s += " That is close to the limit, so have the crew put a gauge on it."
            s += (" ON-CALL SUPERVISOR MUST APPROVE FIRST. Close it again before the repaired main "
                  "goes back in service.")
            if z.last is None:
                s += " This valve has never been exercised."
            if o["load"]:
                f, gpm, pumps, each = o["load"]
                s += (f" {f['FACID']} would be carrying everyone with no tank behind it, about {gpm:.0f} gpm "
                      "at peak hour" + (f" against {pumps} pumps of {each:.0f} gpm." if pumps else
                                        ". Ask Operations if it can."))
            out.append(head + s)
        else:
            out.append(head + "NO, because " + o["why"] + ".")
    if not r["ties"]:
        out.append("NO. No closed valve borders the customers who are cut off.")
    elif not good and len(out) > 1:
        out.insert(0, "NO. None of them can be used:")
    return out


def page(net, r, now=None):
    now = now or dt.datetime.now()
    L = []
    bar = "=" * WIDTH

    def say(s="", pad=2, hang=None):
        if not s:
            L.append("")
            return
        L.extend(textwrap.wrap(s, WIDTH, initial_indent=" " * pad,
                               subsequent_indent=" " * (pad + 2 if hang is None else hang),
                               break_on_hyphens=False))

    def head(s):
        L.append("")
        L.append(f"--- {s} " + "-" * max(3, WIDTH - len(s) - 5))

    L += [bar, f"EMERGENCY SHUTDOWN - HOLLAND MILL          run {day(now)} {now:%H:%M}"
               + (f"    crew says {size_txt(r['size'])}" if r["size"] else "    main size not given"), bar]
    marked = [v for v, z in net.valves.items() if z.fault == "MARKED"]
    if marked:
        say(f"RERUN with {joined_txt(marked)} marked bad.", 0, 2)
    say(f"BREAK: {main_txt(net, r['main'])}. The crew's point is {r['dist']:.0f} ft from it.", 0, 2)
    if r["dist"] > FAR_FT:
        say(f"** WARNING: {r['dist']:.0f} ft is a long way off. Have the crew read the point again "
            "before anyone turns a valve.", 0, 3)
    if r["others"]:
        say("** ASK THE CREW FIRST. A phone point is only good to about 15 ft, and these also fit. If "
            "it is one of these, the shutdown is different:", 0, 3)
        for lead, o in ask(net, r):
            c = order(net, r, o["close"])
            size = num(net.mains[o["main"]][0]["DIAM_IN"], 0)
            if o["main"] == r["main"]:
                rerun = "Have the crew walk well past that valve and read a new point"
            elif size != num(net.mains[r["main"]][0]["DIAM_IN"], 0):
                rerun = f"Run this again with --size {size:g}"
            else:
                rerun = "Have the crew read a new point right on that pipe"
            say(f"- {lead}: {len(c)} valve{'' if len(c) == 1 else 's'} to close"
                + (f" ({joined_txt(c)})" if len(c) <= 6 else "")
                + f", {o['isolated'] + o['cutoff']} customers out. {rerun}.", 3, 5)

    crit = critical(net, r)
    head("1. PHONE THESE BEFORE THE FIRST VALVE IS TURNED")
    for n, (c, how) in enumerate(crit, 1):
        say(f"{n}. {c['name'] or 'Acct ' + c['acct']}, {c['addr']} (acct {c['acct']}) - {how}")
    if crit:
        say("Phone numbers are not in the export. Use the critical account list.")
    if not crit:
        say("No critical accounts are out.")

    ids = order(net, r, r["close"])
    head(f"2. VALVES TO CLOSE ({len(ids)})")
    if ids:
        L.append(f"      {'VALVE':<9}{'KEY':<8}{'TURNS':<7}WHERE")
    for n, v in enumerate(ids, 1):
        z = net.valves[v]
        t = z.last["turns"] if z.last and z.last["turns"] else z.usual
        tail = ""
        if z.last is None:
            tail = "  ** NEVER EXERCISED"
        elif z.last["result"] == "HARD":
            tail = "  (turns hard, bring machine)"
        L.append(f"  {n:>2}. {v:<9}{size_txt(z.size):<8}{t:<7.0f}{z.where}{tail}")
    if not ids:
        say("None. Nothing open on the edge of this shutdown.")
    for v in order(net, r, r["confirm"]):
        z = net.valves[v]
        say(f"CONFIRM SHUT (already closed, do not turn): {v}, {size_txt(z.size)}, {z.where}."
            + (" Seized shut." if z.stuck_shut else ""))
    for v, (more, total) in r["second"].items():
        if more:
            say(f"If {v} will not hold: also close {joined_txt(order(net, r, more))} "
                f"({total} customers out).")
        else:
            say(f"If {v} will not hold, there is nothing more to close. What is behind it is a dead-end "
                "leg that is already out of water.")
    if r["crossed"]:
        say("Do not send the crew to these, the log says they will not hold: " + "; ".join(
            f"{v} {net.valves[v].why()}" for v in order(net, r, r["crossed"])) + ".")

    head("3. WHO IS OUT")
    say(f"ISOLATED {r['isolated']}  +  CUT OFF {r['cutoff']}  =  {r['isolated'] + r['cutoff']} CUSTOMERS")
    st = streets(net, r)
    if st:
        say(f"Door hangers, {len(st)} street{'s' if len(st) > 1 else ''}: "
            + ", ".join(f"{s} {u}" for s, u in st) + ".")
    big = [(c, how) for c, how in people(net, r) if c["units"] > 4]
    if big:
        say("Apartments in that count: " + "; ".join(
            f"{c['name']}, {c['addr']}, {c['units']} units, {how}" for c, how in big) + ".")

    hi, ho = hydrants(net, r)
    head(f"4. HYDRANTS OUT ({len(hi) + len(ho)}) - REPORT TO WAKE COUNTY FIRE COMMUNICATIONS")
    say(", ".join(sorted(hi + ho)) + "." if hi or ho else "None.")

    head("5. INTERCONNECT")
    for s in interconnect_lines(net, r):
        say(s)

    extra = desk_notes(net, r)
    head("6. KNOW THIS")
    for s in extra:
        say("- " + s, 2, 4)

… (the rest is in the original file)
```

## shutdown\_results.xlsx

[Open the file](output/shutdown_results.xlsx) · Excel workbook, 21 KB

**Sheet: Shutdowns**

| Ten past breaks, run as if each happened today |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked by isolate.py to SOP D-14 Rev. 5, with the main size from breaks\_to\_run.csv. Map export of 11/13/2026, valve log keyed to 11/6/2026, Summit standpipe (T-2) out of service. Customers are dwelling units and businesses. Inactive accounts count zero. |   |   |   |   |   |   |   |   |   |   |   |   |
| Work order | Where | Main the tool found | Valves to close, in the order to read them | Number of valves | Customers isolated | Customers cut off | Total out | Critical accounts to phone first | Hydrants out | Interconnect? | Why | What the desk should know |
| WO-23-11807 | Heron Ct, across from Memory Care entrance | 6 in. AC main on Heron Ct (WM-1169), 2 ft from the point | GV-0569, 6 in., Heron Ct, 6 ft W of Floodplain Ave<br>GV-0545, 6 in., Heron Ct, 5 ft E of Meander Ave<br>GV-0571, 6 in., Hydrant FH-287 lead, Heron Ct  (turns hard) | 3 | 17 | 0 | 17 | Creekside Memory Care, 1566 Heron Ct (isolated) | 1: FH-287 | No | Not needed. Nobody is cut off outside the shutdown. | Memory Care is tapped on the broken section itself, so nothing can put it back on until the repair is done. |
| WO-23-12230 | Spinner St between Spindle and Mill | 6 in. CI main on Spinner St (WM-1013), 3 ft from the point | GV-0169, 6 in., Mill Ave, 8 ft S of Spinner St<br>GV-0147, 6 in., Spindle Ave, 4 ft S of Spinner St<br>GV-0170, 6 in., Spinner St, 5 ft E of Mill Ave<br>GV-0150, 6 in., Spindle Ave, 8 ft S of Carder St<br>GV-0177, 6 in., Carder St, 6 ft W of Mill Ave<br>GV-0176, 6 in., Carder St, 6 ft E of Mill Ave … | 12 | 36 | 0 | 36 | None | 5: FH-190, FH-217, FH-229, FH-251, FH-278 | No | Not needed. Nobody is cut off outside the shutdown. | Five bad valves make this a 12-valve shutdown. With GV-0110 and GV-0171 repaired it is 5 valves and 23 customers.<br>Will not hold, do not send the crew: GV-0171 stem spins, gate does not move (9/29/2026); GV-0106 closes but still passes water (3/11/2026); GV-0110 does not run its full travel, 5 … |
| WO-24-00318 | Ashby Glen Blvd, uphill of the entrance sign | 8 in. DI main on Ashby Glen Blvd (WM-1312), 2 ft from the point | GV-0758, 8 in., Ashby Glen Blvd, 8 ft S of Holland Mill Rd<br>GV-0756, 8 in., Ashby Glen Blvd, 8 ft N of Ashby Glen Dr | 2 | 0 | 303 | 303 | Ashby Glen Child Development Ctr, 925 Ashby Glen Dr (cut off) | 24: FH-078, FH-080, FH-081, FH-082, FH-087, FH-092, FH-094, FH-095, FH-096, FH-097, FH-098, FH-099, FH-101, FH-103, FH-104, FH-105, FH-106, FH-108, FH-109, FH-111, FH-116, FH-117, FH-120, FH-121 | No | GV-0725: 303 of the 303 customers it would feed go over 80 psi (they would see 97 to 105 psi). | This main is the only feed to Ashby Glen. No valve repair on the list changes this one.<br>With this shut, 749 customers who still have water have only one way left to get it, the main on Gin House Easement (past GV-0558 and GV-0557). Do not shut anything on that main until this is fixed. |
| WO-24-00455 | Sorrell Rd about halfway up the hill | 8 in. DI main on Sorrell Rd (WM-1265), 3 ft from the point | GV-0601, 8 in., Sorrell Rd, 5 ft S of Sorrell Heights Dr<br>GV-0600, 8 in., Sorrell Rd, 8 ft N of Holland Mill Rd  (NEVER EXERCISED) | 2 | 0 | 228 | 228 | None | 20: FH-112, FH-114, FH-115, FH-119, FH-122, FH-124, FH-126, FH-127, FH-128, FH-129, FH-134, FH-138, FH-140, FH-143, FH-145, FH-150, FH-154, FH-155, FH-158, FH-159 | Yes, GV-0675 | GV-0675 (Overlook Dr, 8 ft W of Bridle Ave) would put all 228 cut-off customers back on from the High zone at 72 to 78 psi. Booster would carry about 291 gpm at peak hour against 2 pumps of 450. On-call supervisor must approve. Close to the 80 psi limit, so gauge it.<br>GV-0678: the valve does not … | The map shows GV-0678 (Paddock Connector) open. The log says it has been seized shut since 9/18/2025. If it were open, nobody would be cut off here.<br>If GV-0600 will not hold, also close GV-0577, GV-0581 (228 customers out). |
| WO-25-00731 | Eakes Landing Blvd, at the creek culvert | 8 in. DI main on Eakes Landing Blvd (WM-1355), 0 ft from the point | GV-0794, 8 in., Eakes Landing Blvd, 5 ft S of Eakes Landing Dr<br>GV-0788, 8 in., Eakes Landing Blvd, 5 ft N of Holland Mill Rd | 2 | 0 | 0 | 0 | None | 0 | No | Not needed. Nobody is cut off outside the shutdown. | With this shut, 402 customers who still have water have only one way left to get it, the main on Eakes Farm Rd (past GV-0192 and GV-0191). Do not shut anything on that main until this is fixed. |
| WO-25-01964 | Ridge Crossing Dr west of Ridge Church Rd | 8 in. AC main on Ridge Crossing Dr (WM-1109), 4 ft from the point | GV-0312, 8 in., Ridge Crossing Dr, 8 ft E of Escarpment Ave<br>GV-0349, 12 in., Ridge Church Rd, 7 ft N of Ridge Crossing Dr<br>GV-0346, 12 in., Ridge Church Rd, 5 ft S of Ridge Crossing Dr<br>GV-0347, 8 in., Ridge Crossing Dr, 5 ft E of Ridge Church Rd<br>GV-0350, 6 in., Hydrant FH-038 lead, Ridge … | 5 | 17 | 630 | 647 | Ridge Church Nursing &amp; Rehab, 534 Ridge Crossing Dr (cut off) | 56: FH-012, FH-013, FH-014, FH-015, FH-016, FH-017, FH-018, FH-019, FH-021, FH-022, FH-023, FH-025, FH-026, FH-027, FH-028, FH-029, FH-030, FH-032, FH-033, FH-035, FH-036, FH-038, FH-039, FH-040, FH-041, FH-043, FH-044, FH-045, FH-046, FH-048, FH-049, FH-050, FH-051, FH-053, FH-055, FH-057, FH-058, … | No | GV-0675: 613 of the 630 customers it would feed drop under 30 psi (they would see 16 to 31 psi).<br>GV-0725: 613 of the 630 customers it would feed drop under 30 psi (they would see 16 to 31 psi). | If T-2 were in service, 17 customers would be out, not 647.<br>Will not hold, do not send the crew: GV-0348 stem spins, gate does not move (9/8/2025).<br>Ridge Church booster station (BP-1) will be pumping against closed valves. Have Operations shut it down before the valves are turned.<br>Summit … |
| WO-25-02877 | Holland Mill Rd in front of mill houses, EB lane | 6 in. CI main on Holland Mill Rd (WM-1001), 12 ft from the point | GV-0112, 6 in., Holland Mill Rd, 8 ft W of Mill Ave<br>GV-0103, 6 in., Holland Mill Rd, 7 ft E of Loom Ave<br>GV-0104, 6 in., Hydrant FH-202 lead, Holland Mill Rd<br>GV-0105, 6 in., Hydrant FH-186 lead, Holland Mill Rd | 4 | 16 | 0 | 16 | None | 2: FH-186, FH-202 | No | Not needed. Nobody is cut off outside the shutdown. | The phone point is 3 ft from the 12 in. and 12 ft from the old 6 in. Without --size 6 the tool answers for the 12 in. and tells the desk to ask the crew. |
| WO-25-03340 | Flue Cured Way at hydrant | 6 in. DI hydrant lead on Flue Cured Way (WM-1466), 1 ft from the point | GV-0287, 8 in., Hand Tier Rd, 8 ft S of Flue Cured Way<br>GV-0289, 8 in., Hand Tier Rd, 8 ft N of Flue Cured Way<br>GV-0293, 6 in., Flue Cured Way, 7 ft E of Stringer Ave | 3 | 18 | 0 | 18 | None | 1: FH-292 | No | Not needed. Nobody is cut off outside the shutdown. | If the hydrant valve GV-0290 worked, it would be the only valve to close and no customer would be out.<br>Will not hold, do not send the crew: GV-0288 stem spins, gate does not move (3/31/2025); GV-0290 paved over or buried (4/23/2026). |
| WO-26-04412 | Gin House easement below the PRV vault | 12 in. DI main on Gin House Easement (WM-1165), 0 ft from the point | GV-0527, 12 in., Gin House Easement, 5 ft N of Creekside Dr<br>GV-0557, 12 in., Gin House Easement, 11 ft N of PRV-1 | 2 | 0 | 0 | 0 | None | 0 | No | Not needed. Nobody is cut off outside the shutdown. | GV-0556, the valve between the vault and the break, is seized open. That is why the closure moves above the vault.<br>Will not hold, do not send the crew: GV-0556 seized (3/13/2026).<br>Gin House PRV vault (PRV-1) is inside the shutdown. Tell Operations before the valves are turned. The Low zone … |
| WO-26-05290 | Weaver St near Bobbin | 6 in. CI main on Weaver St (WM-1019), 4 ft from the point | GV-0183, 6 in., Bobbin St, 7 ft N of Doffer St<br>GV-0190, 2 in., Remnant Ln, 6 ft E of Bobbin St  (NEVER EXERCISED)<br>GV-0163, 6 in., Doffer St, 6 ft W of Warp Ave<br>GV-0128, 6 in., Shuttle St, 4 ft E of Mill Ave<br>GV-0179, 6 in., Hydrant FH-275 lead, Weaver St<br>GV-0154, 6 in., Hydrant FH-268 … | 10 | 75 | 14 | 89 | None | 6: FH-220, FH-243, FH-247, FH-266, FH-268, FH-275 | No | No closed valve borders the customers who are cut off. | The 14 cut off are on Remnant Ln, a dead-end 2 in. leg off Bobbin St.<br>Will not hold, do not send the crew: GV-0158 does not run its full travel, 5 turns of about 20 (3/31/2026); GV-0181 does not run its full travel, 9 turns of about 20 (1/30/2026).<br>If GV-0190 will not hold, there is nothing … |
| All ten |   |   |   | 45 | 179 | 1175 | 1354 |   |   |   |   |   |

**Sheet: Repair list**

| Valve repairs: what to buy and what was left off |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interruptions a year are for the whole Holland Mill system, by E. Ray's memo of 11/4/2026. One interruption is one customer out of water once. Prices are Tar River quote TR-2611-08. "In this package" columns fix the valves one after another down the list. For valves left off, they show the valve … |   |   |   |   |   |   |   |   |   |   |   |   |
| Decision | Valve | Location | What is wrong (last visit) | Quote item | Work | Cost | Fixed alone: a year before | Fixed alone: a year after | In this package: a year before | In this package: a year after | In this package: drop a year | Why |
| BUY |   |   |   | 1 | Mobilization, one release, one visit | 2500 |   |   |   |   |   | One purchase order, one visit. |
| BUY | GV-0348 | Ridge Crossing Dr, 5 ft W of Ridge Church Rd | Stem spins, gate does not move (9/8/2025) | 3 | Dig up, replace stem, nut and bonnet parts | 3900 | 141.532 | 130.863 | 141.532 | 130.863 | 10.6683 | With T-2 down, this valve is why a Ridge Crossing break west of the booster main takes out the whole High zone. Worth almost nothing once T-2 is back. See Basis tab. |
| BUY | GV-0678 | Paddock Connector, 4 ft W of Pack House Rd | Seized in the CLOSED position (9/18/2025) | 7 | Cut out and replace 8 in. gate valve | 11400 | 141.532 | 132.995 | 130.863 | 122.327 | 8.5367 | Seized shut. Opening it gives Sorrell Heights (228 customers) its second feed back. |
| BUY | GV-0110 | Mill Ave, 6 ft S of Holland Mill Rd | Does not run its full travel, 5 turns of about 20 (6/19/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 138.174 | 122.327 | 118.969 | 3.358 | Best value per dollar on the list. Starts breaking up the five-valve cluster at Holland Mill Rd and Mill Ave. |
| BUY | GV-0171 | Spinner St, 4 ft W of Mill Ave | Stem spins, gate does not move (9/29/2026) | 3 | Dig up, replace stem, nut and bonnet parts | 3900 | 141.532 | 137.808 | 118.969 | 118.127 | 0.8413 | With GV-0110 it finishes that cluster. |
| BUY | GV-0511 | Kingfisher Way, 6 ft W of Oxbow Ave | Does not run its full travel, 8 turns of about 20 (7/16/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 140.779 | 118.127 | 117.375 | 0.7527 | Splits the 33-customer Kingfisher Way shutdown. |
| BUY | GV-0127 | Carder St, 8 ft E of Loom Ave | Does not run its full travel, 6 turns of about 20 (3/18/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 140.989 | 117.375 | 116.832 | 0.5424 | Splits the Carder St and Loom Ave shutdown. |
| BUY | GV-0158 | Weaver St, 6 ft E of Warp Ave | Does not run its full travel, 5 turns of about 20 (3/31/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.532 | 116.832 | 116.832 | 0 | Works only as a pair with GV-0181. Either one alone changes nothing. |
| BUY | GV-0181 | Bobbin St, 8 ft S of Doffer St | Does not run its full travel, 9 turns of about 20 (1/30/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.532 | 116.832 | 112.82 | 4.0128 | Second half of the pair. Together they take an 89-customer shutdown on Weaver St to 15. |
| TOTAL |   |   |   |   | Eight valves and mobilization | 26450 |   |   | 141.532 | 112.82 | 28.7122 | System total before and after the package |
|   |   |   |   |   | Budget | 26500 |   |   |   |   |   |   |
|   |   |   |   |   | Left over | 50 |   |   |   |   |   |   |
| BAD VALVES LEFT OFF, most useful next buy first |   |   |   |   |   |   |   |   |   |   |   |   |
| Decision | Valve | Location | What is wrong (last visit) | Quote item | Work | Cost | Fixed alone: a year before | Fixed alone: a year after | In this package: a year before | In this package: a year after | In this package: drop a year | Why |
| Left off | GV-0139 | Doffer St, 7 ft W of Mill Ave | Seized (8/26/2025) | 6 | Cut out and replace 6 in. gate valve | 9200 | 141.532 | 141.083 | 112.82 | 112.371 | 0.4489 | Cutting out a 6 in. valve costs too much for the gain. |
| Left off | GV-0248 | Auctioneer Ln, 6 ft W of Golden Leaf Dr | Does not run its full travel, 5 turns of about 20 (6/27/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.181 | 112.82 | 112.469 | 0.351 | First one to add if \$950 turns up, for example if another valve does not seat and is not billed. |
| Left off | GV-0140 | Mill Ave, 6 ft N of Doffer St | Paved over or buried (10/8/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.321 | 112.82 | 112.609 | 0.2108 | Small gain, and the \$50 left will not cover it. |
| Left off | GV-0247 | Auctioneer Ln, 8 ft E of Golden Leaf Dr | Paved over or buried (2/7/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.359 | 112.82 | 112.647 | 0.1728 | Small gain, and the \$50 left will not cover it. |
| Left off | GV-0239 | Leaf House Rd, 7 ft W of Golden Leaf Dr | Does not run its full travel, 5 turns of about 20 (7/30/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.363 | 112.82 | 112.651 | 0.1687 | Small gain, and the \$50 left will not cover it. |
| Left off | GV-0946 | Dragonfly Ln, 8 ft W of Floodplain Ave | Does not run its full travel, 5 turns of about 20 (6/8/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.368 | 112.82 | 112.656 | 0.1636 | Small gain, and the \$50 left will not cover it. |
| Left off | GV-0562 | Floodplain Ave, 6 ft N of Dragonfly Ln | Closes but still passes water (10/14/2026) | 6 | Cut out and replace 6 in. gate valve | 9200 | 141.532 | 141.374 | 112.82 | 112.662 | 0.1577 | Cutting out a 6 in. valve costs too much for the gain. |
| Left off | GV-0428 | Cotton Gin Rd, 8 ft S of Overlook Dr | Stem spins, gate does not move (8/4/2025) | 3 | Dig up, replace stem, nut and bonnet parts | 3900 | 141.532 | 141.466 | 112.82 | 112.754 | 0.0655 | Very small gain. Few customers on either side. |
| Left off | GV-0291 | Stringer Ave, 8 ft S of Flue Cured Way | Paved over or buried (8/19/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.484 | 112.82 | 112.772 | 0.0474 | Very small gain. Few customers on either side. |
| Left off | GV-0111 | Holland Mill Rd, 7 ft E of Mill Ave | Seized (1/22/2025) | 6 | Cut out and replace 6 in. gate valve | 9200 | 141.532 | 138.188 | 112.82 | 112.801 | 0.0184 | GV-0110 and GV-0171 next to it already get nearly all of this for \$4,850. |
| Left off | GV-0691 | Columbine Ave, 4 ft N of Trillium Trl | Does not run its full travel, 7 turns of about 20 (6/19/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.52 | 112.82 | 112.808 | 0.0113 | Very small gain. Few customers on either side. |
| Left off | GV-0288 | Flue Cured Way, 6 ft W of Hand Tier Rd | Stem spins, gate does not move (3/31/2025) | 3 | Dig up, replace stem, nut and bonnet parts | 3900 | 141.532 | 141.523 | 112.82 | 112.811 | 0.0091 | Very small gain. Few customers on either side. |
| Left off | GV-0109 | Hydrant FH-229 lead, Holland Mill Rd | Paved over or buried (6/2/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.508 | 112.82 | 112.811 | 0.0085 | Hydrant valve. Small gain. |
| Left off | GV-0510 | Kingfisher Way, 5 ft E of Oxbow Ave | Does not run its full travel, 6 turns of about 20 (11/17/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 140.784 | 112.82 | 112.811 | 0.0081 | Its neighbor GV-0511 across Oxbow Ave already gets nearly all of this. |
| Left off | GV-0941 | Dragonfly Ln, 4 ft W of Meander Ave | Does not run its full travel, 9 turns of about 20 (11/5/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.529 | 112.82 | 112.816 | 0.0032 | Very small gain. Few customers on either side. |
| Left off | GV-0833 | Pontoon Ct, 7 ft W of Rudder Ave | Does not run its full travel, 6 turns of about 20 (2/12/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.53 | 112.82 | 112.817 | 0.0023 | Very small gain. Few customers on either side. |
| Left off | GV-0290 | Hydrant FH-292 lead, Flue Cured Way | Paved over or buried (4/23/2026) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.53 | 112.82 | 112.818 | 0.0016 | Very small gain. Few customers on either side. |
| Left off | GV-0542 | Hydrant FH-254 lead, Kingfisher Way | Paved over or buried (2/28/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.531 | 112.82 | 112.818 | 0.0012 | Very small gain. Few customers on either side. |
| Left off | GV-0101 | Loom Ave, 8 ft N of Carder St | Does not run its full travel, 6 turns of about 20 (4/22/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.259 | 112.82 | 112.82 | 0 | Its neighbor GV-0127 already gets all of this. |
| Left off | GV-0202 | Pack House Rd, 8 ft N of Leaf House Rd | Does not run its full travel, 8 turns of about 26 (8/11/2026) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.532 | 112.82 | 112.82 | 0 | No customers are out when the mains beside it break. |
| Left off | GV-0385 | Escarpment Ave, 8 ft S of Blackjack Rd | Does not run its full travel, 6 turns of about 20 (10/31/2025) | 4 | Clear and work with power exerciser until it seats | 950 | 141.532 | 141.532 | 112.82 | 112.82 | 0 | No customers are out when the mains beside it break. |
| Left off | GV-0585 | Bobbin St, 7 ft N of Holland Mill Rd | Paved over or buried (8/22/2025) | 2 | Expose box, raise to grade, patch, exercise | 1650 | 141.532 | 141.532 | 112.82 | 112.82 | 0 | No customers are out when the mains beside it break. |
| Left off | GV-0106 | Mill Ave, 8 ft N of Carder St | Closes but still passes water (3/11/2026) | 6 | Cut out and replace 6 in. gate valve | 9200 | 141.532 | 138.001 | 112.82 | 112.82 | 0 | GV-0110 and GV-0171 next to it already get all of this for \$4,850. |
| Left off | GV-0556 | Gin House Easement, 11 ft S of PRV-1 | Seized (3/13/2026) | 8 | Cut out and replace 12 in. gate valve | 18600 | 141.532 | 141.532 | 112.82 | 112.82 | 0 | Nobody is out when the main here breaks, so no change in customers. It would keep the PRV vault in service during a break below it. |
| TOTAL |   |   |   |   | All 24 left off | 84250 |   |   | 112.82 | 111.511 | 1.3089 | System total if every bad valve were fixed |

**Sheet: Basis**

| How the figures were worked, and what they rest on |   |   |   |   |   |
|---|---|---|---|---|---|
| For anyone checking the numbers on the first two tabs. |   |   |   |   |   |
| Package compared | Cost | T-2 down (as exported) | T-2 back in service |   | Note |
| System today, interruptions a year |   | 141.532 | 102.314 |   | The T-2 contract return date is 2/26/2027 |
| A. Recommended eight valves: total after | 26450 | 112.82 | 84.2649 |   | On the Repair list tab |
| A. Drop a year |   | 28.7122 | 18.0492 |   | Best for the money with T-2 down |
| B. Drop GV-0348, add GV-0140, GV-0239, GV-0248: total after | 26100 | 122.757 | 83.5398 |   | Ten valves |
| B. Drop a year |   | 18.7744 | 18.7744 |   | Best for the money with T-2 back |
| A better than B by, a year |   | 9.9378 | -0.7252 |   | A leads by about 0.9 over the five weeks before T-2 returns, then gives back about 0.7 a year |
| Past break | Customers out today | Out with the eight fixed | Valves today | Valves with the eight fixed | Street |
| WO-23-11807 | 17 | 17 | 3 | 3 | Heron Ct, across from Memory Care entrance |
| WO-23-12230 | 36 | 23 | 12 | 5 | Spinner St between Spindle and Mill |
| WO-24-00318 | 303 | 303 | 2 | 2 | Ashby Glen Blvd, uphill of the entrance sign |
| WO-24-00455 | 228 | 0 | 2 | 2 | Sorrell Rd about halfway up the hill |
| WO-25-00731 | 0 | 0 | 2 | 2 | Eakes Landing Blvd, at the creek culvert |
| WO-25-01964 | 647 | 17 | 5 | 3 | Ridge Crossing Dr west of Ridge Church Rd |
| WO-25-02877 | 16 | 16 | 4 | 4 | Holland Mill Rd in front of mill houses, EB lane |
| WO-25-03340 | 18 | 18 | 3 | 3 | Flue Cured Way at hydrant |
| WO-26-04412 | 0 | 0 | 2 | 2 | Gin House easement below the PRV vault |
| WO-26-05290 | 89 | 15 | 10 | 4 | Weaver St near Bobbin |
| All ten | 1354 | 409 | 45 | 30 |   |
| Pipe | Miles on the map | Breaks per 100 mi a year | Expected breaks a year | Actual 2016-2025, per year | Note |
| CI, 6 in. | 3.8103 | 34 | 1.2955 | 1.4 |   |
| AC, 6 in. | 12.7193 | 14 | 1.7807 | 1.7 |   |
| AC, 8 in. | 1.6261 | 11 | 0.1789 | 0.2 |   |
| DI, all sizes | 9.6433 | 5 | 0.4822 | 0.6 |   |
| PVC, all sizes | 14.2866 | 3 | 0.4286 | 0.4 |   |
| GALV, 2 in. | 0.549 | 62 | 0.3403 | 0.3 |   |
| Total | 42.6346 |   | 4.5062 | 4.6 | The pooled rates land close to Holland Mill's own history. |
| Judgment calls |   |   |   |   |   |
| - A valve logged OK or HARD that turned less than 80% of the usual count for its size is treated as not holding. There are 15, at 5 to 9 turns where about 20 is normal, or 8 where 26 is normal. No latest reading falls between 45% and 85%, so the cutoff is not a close call. |   |   |   |   |   |
| - GV-0678 is seized in the closed position. The map still lists it as open. It is treated as shut, which is how it sits, and as open once replaced. |   |   |   |   |   |
| - The 38 valves with no line on the log are counted as good, as SOP D-14 says. |   |   |   |   |   |
| - SOP D-14 says "acceptable service pressure" and gives no figures. 30 to 80 psi was used, at the zone grades in E. Ray's memo. All three pressure answers on tab 1 hinge on it: 97 to 105 psi and 16 to 31 psi fail, 72 to 78 psi passes. |   |   |   |   |   |
| - Boosters and PRVs pass water one way when working out who still has a route to a supply. The shutdown trace goes through them both ways, as the SOP says. |   |   |   |   |   |
| - Every combination of the 32 bad valves that fits in \$24,000 (\$26,500 less \$2,500 mobilization) was covered in the search, including neighbors that only help as a pair. |   |   |   |   |   |
| - The counts and yearly totals were worked a second time with separately written code. They matched for all ten breaks and for both totals. |   |   |   |   |   |
| - The map leaves a 6 ft gap between two main ends in two places: Otter Slide Rd (WM-1174 and WM-1175) and Bright Leaf Dr (WM-1057 and WM-1058). By the export rules they are not joined. If they are joined in the ground, the same eight valves still get about the same drop (28.7). |   |   |   |   |   |

## valve\_repair\_memo.docx

[Open the file](output/valve_repair_memo.docx) · Word document, 40 KB

**Longleaf Water Service Company**

**MEMO**

**To:** Douglas Garrett, Distribution Superintendent; Donald Gilbert

**From:** Noah Harper, GIS Technologist

**Cc:** Debra Dixon, Asset Information Manager

**Date:** November 20, 2026

**Re:** Valve repairs to buy for Holland Mill, and what the shutdown tool shows

##### What to sign

Donald, please sign one purchase order to Tar River Valve & Tap for **\$26,450** on quote TR-2611-08. It repairs the eight valves below in one visit and leaves \$50 of the \$26,500. The quote expires January 31, 2027. The earliest start is January 11.

When a valve will not close, the crew has to go out to the next one, and more people lose water. By Emma Ray’s method, main breaks at Holland Mill now cost about 142 customer interruptions a year. One interruption is one customer losing water once. With these eight fixed it is about 113, a drop of **28.7 a year, or 20%**.

| **Valve** | **Where**                            | **What is wrong**          | **Work (quote item)**   | **Cost**     | **Drop a year** |
|-----------|--------------------------------------|----------------------------|-------------------------|--------------|-----------------|
| GV-0348   | Ridge Crossing Dr at Ridge Church Rd | Stem spins                 | New stem and nut (3)    | \$3,900      | 10.7            |
| GV-0678   | Paddock Connector at Pack House Rd   | Seized shut                | Replace 8 in. valve (7) | \$11,400     | 8.5             |
| GV-0110   | Mill Ave at Holland Mill Rd          | Stops short, 5 of 20 turns | Power exerciser (4)     | \$950        | 3.4             |
| GV-0171   | Spinner St at Mill Ave               | Stem spins                 | New stem and nut (3)    | \$3,900      | 0.8             |
| GV-0511   | Kingfisher Way at Oxbow Ave          | Stops short, 8 of 20 turns | Power exerciser (4)     | \$950        | 0.8             |
| GV-0127   | Carder St at Loom Ave                | Stops short, 6 of 20 turns | Power exerciser (4)     | \$950        | 0.5             |
| GV-0158   | Weaver St at Warp Ave                | Stops short, 5 of 20 turns | Power exerciser (4)     | \$950        | 4.0 (pair)      |
| GV-0181   | Bobbin St at Doffer St               | Stops short, 9 of 20 turns | Power exerciser (4)     | \$950        | in pair         |
|           | Mobilization, one visit              |                            | \(1\)                   | \$2,500      |                 |
| **Total** |                                      |                            |                         | **\$26,450** | **28.7**        |

##### Why this set

There are 32 bad valves. After the \$2,500 mobilization, no other combination that fits the money takes out more interruptions.

- **Two valves are two thirds of it.** GV-0348 is the reason a break today on Ridge Crossing Dr, west of Ridge Church Rd, takes water from all 647 customers in the High zone (Ridge Crossing and the streets above it). GV-0678 is seized shut, though our map shows it open. Replacing it gives Sorrell Heights (228 customers) its second feed back.

- **Five are cheap.** The crews logged them “OK”, but they stopped at 5 to 9 turns where 20 is normal, so the gate is not closing. I counted them as bad. Tar River bills each one only if it then closes fully. If one does not, put that \$950 toward GV-0248 on the same visit.

- **Two that look good are not worth buying.** GV-0106 and GV-0111 at Holland Mill Rd and Mill Ave cost \$9,200 each. Fixing GV-0110 and GV-0171 beside them gets nearly all of the same benefit for \$4,850.

##### One thing to know before you sign: the Summit tank

The method counts the Summit standpipe as off, because it is drained for recoating until February 26, 2027. GV-0348 earns its 10.7 a year only while the tank is down. Once the tank is back it is worth almost nothing, and the package is worth 18.0 a year, not 28.7. The other choice is to drop GV-0348 and buy GV-0140, GV-0239 and GV-0248, for \$26,100. That is worth 18.8 a year with the tank back, but a Ridge Crossing break before then would still take out the High zone, including Ridge Church Nursing & Rehab.

**I recommend keeping GV-0348.** The other set gains only 0.7 a year once the tank is back, and would need more than a year to catch up. If the tank work runs late, or the tank comes down again, GV-0348 is the valve we will want. Ask Tar River to do it first.

##### What the ten past breaks show

I ran all ten as if each happened today, then again with the eight valves fixed. Customers out across the ten drop from 1,354 to 409.

| **Work order** | **Break**              | **Valves to close** | **Out today** | **Out with eight fixed** | **What stands out today**                              |
|----------------|------------------------|---------------------|---------------|--------------------------|--------------------------------------------------------|
| WO-23-11807    | Heron Ct               | 3                   | 17            | 17                       | Memory Care is on the broken section                   |
| WO-23-12230    | Spinner St             | 12                  | 36            | 23                       | Five bad valves in the way. Fixed, it takes 5 closures |
| WO-24-00318    | Ashby Glen Blvd        | 2                   | 303           | 303                      | Only feed to Ashby Glen. Child care center is out      |
| WO-24-00455    | Sorrell Rd             | 2                   | 228           | 0                        | Interconnect GV-0675 can put all 228 back on           |
| WO-25-00731    | Eakes Landing Blvd     | 2                   | 0             | 0                        | 402 customers left on one feed                         |
| WO-25-01964    | Ridge Crossing Dr      | 5                   | 647           | 17                       | Whole High zone and the nursing home out               |
| WO-25-02877    | Holland Mill Rd, 6 in. | 4                   | 16            | 16                       | Tool needs the size to tell it from the 12 in.         |
| WO-25-03340    | Flue Cured Way         | 3                   | 18            | 18                       | Hydrant valve is paved over                            |
| WO-26-04412    | Gin House easement     | 2                   | 0             | 0                        | Seized valve, so the PRV vault goes off too            |
| WO-26-05290    | Weaver St              | 10                  | 89            | 15                       | Two bad valves in the way. Fixed, it takes 4 closures  |

An interconnect is a valve kept closed between two pressure zones. Opening one helps in one of the ten, Sorrell Rd, at 72 to 78 psi and with the on-call supervisor’s approval. At Ashby Glen it would push homes to 97 to 105 psi. At Ridge Crossing it would leave 613 of the 630 cut-off customers under 30 psi, some as low as 16. No valve repair helps Ashby Glen, which has one 8 in. feed.

##### Where Dispatch should not lean on the tool

- **Which pipe broke.** The 6 in. and 12 in. mains on Holland Mill Rd are about 15 ft apart, and so is the error on a phone. If the page says ASK THE CREW FIRST, do that before reading out any valve.

- **Whether a valve will really hold.** 38 valves have never been exercised. The SOP says count them, so the tool does, and marks them. If water keeps coming, rerun it with --bad and the valve number.

- **Valves moved since the last log.** It knows only what is on the valve log and the nightly export. A valve left shut for other work will not show until it is logged. When the Summit tank returns, the export has to say IN SERVICE or the tool will overcount.

- **Interconnect pressure.** SOP D-14 says “acceptable” and gives no numbers. I used 30 to 80 psi with no allowance for heavy demand or a fire. **Douglas, please confirm that range or give me yours.** If your top limit is under 78 psi, the Sorrell Rd answer becomes no.

- **Who to phone.** It names the critical accounts but has no phone numbers, because the export has none. Dispatch needs its own list at the desk.

Every figure, and all 24 valves left off, is in shutdown_results.xlsx.
