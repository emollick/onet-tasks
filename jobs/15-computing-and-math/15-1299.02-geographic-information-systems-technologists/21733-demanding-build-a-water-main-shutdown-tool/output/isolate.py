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
    say("- If water is still coming after the last valve, run this again and add --bad and the valve "
        "number.", 2, 4)
    say(f"- Last visit on the valve log: {day(net.log_through) if net.log_through else '?'}. "
        f"Map files saved {', '.join(sorted({day(d) for d in file_days()}))}.", 2, 4)
    L.append(bar)
    return "\n".join(L)


def file_days():
    return [dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(INPUTS, f)))
            for f in ("water_mains.geojson", "system_valves.geojson", "customer_meters.csv",
                      "facilities.geojson", "hydrants.geojson")]


def desk_notes(net, r):
    out = []
    for f in supplies_off(net, r):
        out.append(f"{f['NAME']} ({f['FACID']}) is INSIDE the shutdown and is off as a supply. "
                   "Call the on-call supervisor now.")
    hit = stations_hit(net, r)
    for f in hit:
        s = (f"{f['NAME']} ({f['FACID']}) is inside the shutdown. Tell Operations before the "
             "valves are turned.")
        left = [g["FACID"] for g, a, b in net.stations if g not in hit and g["on"]
                and g["ZONE_OUT"] == f["ZONE_OUT"] and a in r["live"]]
        if f["on"] and left:
            s += (f" The {text(f['ZONE_OUT']).title()} zone then runs on {joined_txt(left)} alone. "
                  "Watch for low pressure calls.")
        out.append(s)
    for f, a, b in net.stations:
        if f["FTYPE"] == "BOOSTER" and f["on"] and f not in hit and a in r["live"]:
            ahead = net.flow({b: 1.0}, set(r["close"]), r["inside"])
            if not any(net.units[i] for i in ahead):
                out.append(f"{f['NAME']} ({f['FACID']}) will be pumping against closed valves. Have "
                           "Operations shut it down before the valves are turned.")
    for f, i in net.supplies:
        if not f["on"] and i in r["off"]:
            zone = text(f["ZONE_OUT"])
            out.append(f"{f['NAME']} ({f['FACID']}) is out of service, so nothing else holds up the "
                       f"{zone.title()} zone.")
    n, ids = net.one_feed(r)
    if n and not any("alone" in s for s in out):
        first = order(net, r, ids)[:2]
        road = text(net.mains[net.valve_at[first[0]][0]][0]["STREET"])
        out.append(f"With this shut, {n} customers who still have water have only one way left to get it, the "
                   f"main on {road} (past {' and '.join(first)}). Do not shut anything on that main until "
                   "this is fixed.")
    never = [v for v in r["close"] if net.valves[v].last is None]
    if never:
        out.append("Never exercised, may not hold: " + joined_txt(never) + ".")
    if net.notes:
        out.extend(net.notes[:4])
    old = (dt.datetime.now() - min(file_days())).days
    if old > STALE_DAYS:
        out.append(f"The map files are {old} days old. The export is supposed to be nightly. Use this, "
                   "but tell Asset Information.")
    return out


# ---- Command line ---------------------------------------------------------
USAGE = ("Type it like this:\n\n    python isolate.py 35.596007 -78.785775\n"
         "    python isolate.py 35.596007 -78.785775 --size 6\n"
         "    python isolate.py 35.596007 -78.785775 --size 6 --bad GV-0123")


def read_args(argv):
    nums, size, bad = [], None, []
    words = [w for a in argv for w in re.split(r"[,\s]+", a.replace("=", " ")) if w]
    i = 0
    while i < len(words):
        w = words[i].lower()
        if w in ("-h", "--help", "/?"):
            print(__doc__.strip())
            sys.exit(0)
        if w in ("--size", "-size"):
            s = re.sub(r"[^0-9.]", "", words[i + 1]) if i + 1 < len(words) else ""
            size = num(s)
            if not size:
                raise Plain("--size needs a number after it, like --size 6.\n\n" + USAGE)
            i += 2
            if i < len(words) and re.fullmatch(r'(in\.?|inch|inches|")', words[i].lower()):
                i += 1
        elif w in ("--bad", "-bad"):
            i += 1
            got = 0
            while i < len(words) and re.fullmatch(r"(?i)(gv-?)?\d{1,5}", words[i]):
                d = re.sub(r"\D", "", words[i])
                bad.append("GV-" + d.zfill(4))
                got, i = got + 1, i + 1
            if not got:
                raise Plain("--bad needs a valve number after it, like --bad GV-0123.\n\n" + USAGE)
        else:
            v = num(re.sub(r"[^0-9.\-]", "", w))
            if v is None:
                raise Plain(f"I do not know what '{words[i]}' means.\n\n" + USAGE)
            if re.search(r"w", w) and v > 0:
                v = -v
            nums.append(v)
            i += 1
    if len(nums) != 2:
        raise Plain("I need two numbers, the latitude and the longitude, in decimal degrees.\n\n" + USAGE)
    lat, lon = nums
    if 70 < abs(lat) < 90 and 30 < abs(lon) < 40:
        lat, lon = lon, lat                      # read off the phone backwards
    lat, lon = abs(lat), -abs(lon)               # the minus sign gets dropped
    if not (33.5 < lat < 37 and -85 < lon < -75):
        raise Plain(f"{nums[0]}, {nums[1]} is not in North Carolina. Read the numbers back to the crew. "
                    "It should look like 35.59 -78.78.")
    return lat, lon, size, bad


def main(argv):
    try:
        lat, lon, size, bad = read_args(argv)
        net = Network()
        for v in bad:
            if v not in net.valves:
                raise Plain(f"There is no valve {v} on the map. Check the number with the crew.")
            net.valves[v].mark_bad()
        out = page(net, solve(net, lat, lon, size))
        print(out.encode("ascii", "replace").decode())
        return 0
    except Plain as e:
        msg = str(e)
    except KeyboardInterrupt:
        return 1
    except Exception as e:
        msg = ("Something in the inputs folder is not the way this script expects, and it cannot give "
               f"you an answer you should trust. ({type(e).__name__}: {e})")
    print("=" * WIDTH)
    print("NO SHUTDOWN WORKED OUT")
    for para in msg.encode("ascii", "replace").decode().split("\n"):
        print(textwrap.fill(para, WIDTH) if not para.startswith(" ") else para)
    print("\nUse the paper map book and call the on-call supervisor if you cannot fix this quickly.")
    print("=" * WIDTH)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
