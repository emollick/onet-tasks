#!/usr/bin/env python3
"""Dig ticket screening routine, DP-14.

    python screen_tickets.py TICKET_FILE --facilities FOLDER --out FOLDER

Sorts every live ticket into CLEAR, LOCATE or REVIEW and writes
    screening_results_<week>.csv    one row per live ticket
    desk_map_<week>.html            the map page for the desk
    run_log_<week>.txt              what was read, what was assumed, what to check

Distances and rules are in settings.ini. See README.txt.

Design rule: CLEAR is answered with nobody looking, so anything the routine cannot
read or does not recognize ends in REVIEW, or stops the run. It never ends in CLEAR.
"""
import argparse
import configparser
import json
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import shapely
from pyproj import CRS, Transformer
from shapely import wkt
from shapely.geometry import LineString, MultiLineString, Point, Polygon
from shapely.ops import substring

HERE = Path(__file__).resolve().parent

# Everything is measured in State Plane Michigan South, NAD83, international feet.
# Ground feet. Not Web Mercator, where 25 "feet" at this latitude is 18.5 on the ground.
WORK_CRS = "EPSG:2253"
# Ticket longitude and latitude. WGS 84 and NAD83 are treated as the same, so the
# answer does not depend on which datum grids a desk machine happens to have.
TICKET_CRS = "EPSG:4269"

LAYERS = [("water_mains", "water main"), ("interceptors", "sewer interceptor"), ("structures", "structure")]
SOURCE_WORDS = {
    "GPS-RTK": "surveyed on the open trench",
    "AB-COGO": "taken from dimensioned as-built drawings",
    "HD-2004": "traced from old record maps in 2004",
    "SCHEM": "only sketched in from the system schematic and is not truly known",
    "UNPOSTED": "taken from the as-built posting log, because the pipe is built but not yet in GIS",
}
MATERIAL_WORDS = {"CI": "cast iron", "STL": "steel", "DI": "ductile iron", "PCCP": "prestressed concrete",
                  "RCP": "concrete", "RCB": "concrete box", "BRK": "brick"}
STATUS_WORDS = {"ACTIVE": "in service", "ABAND": "abandoned in place"}
TICKET_COLUMNS = ["TICKET_NO", "REV", "TYPE", "RECEIVED", "WORK_START", "EXCAVATOR", "WORK_TYPE", "ADDRESS",
                  "CROSS_ST", "CITY", "GEO_LAT", "GEO_LON", "GEOM_TYPE", "WORK_AREA_WKT", "WIDTH_FT",
                  "RADIUS_FT", "REMARKS"]
NEARBY_FT = 200     # facilities this close are listed for the technician on the map page


def mover(src, dst):
    """A function that takes a geometry from one coordinate system to another."""
    t = Transformer.from_crs(src, dst, always_xy=True)
    return lambda g: shapely.transform(g, lambda c: np.column_stack(t.transform(c[:, 0], c[:, 1])))


class Stop(Exception):
    """The run cannot give a safe answer."""


# ------------------------------------------------------------------ settings

class Settings:
    def __init__(self, path):
        cp = configparser.ConfigParser(interpolation=None, inline_comment_prefixes=None)
        cp.optionxform = str
        if not cp.read(path, encoding="utf-8-sig"):
            raise Stop(f"Settings file not found: {path}")
        try:
            r = cp["rules"]
            self.conflict = float(r["conflict_ft"])
            self.locate = {k: float(v) for k, v in cp["locate_within_ft"].items()}
            self.review = {k: float(v) for k, v in cp["review_within_ft"].items()}
            self.screened = self._words(r["screened_status"])
            self.not_in_ground = self._words(r["not_in_ground_status"])
            self.unknown_as = r["unknown_source_as"].strip()
            self.address_gap = float(r["address_gap_ft"])
            self.missing_size = float(r["missing_size_in"])
            p = cp["posting_log"]
            self.built = self._words(p["built_stages"])
            self.part_built = self._words(p["part_built_stages"])
            self.not_started = self._words(p["not_started_stages"])
            self.beyond = self._patterns(cp["remarks"]["goes_beyond"])
            self.harmless = self._patterns(cp["remarks"]["harmless"])
            self.everyday = self._patterns(cp["remarks"]["everyday"])
            self.files = dict(cp["files"])
            self.colors = dict(cp["colors"])
        except (KeyError, ValueError, re.error) as e:
            raise Stop(f"settings.ini has a missing or unreadable entry: {e}")
        for k in list(SOURCE_WORDS) + [self.unknown_as]:
            if k not in self.locate:
                raise Stop(f"settings.ini: [locate_within_ft] has no line for {k}.")
        for k, v in self.locate.items():
            if not v >= self.conflict:
                raise Stop(f"settings.ini: LOCATE distance for {k} is {v:g} ft, below the {self.conflict:g} ft "
                           "that DP-14 defines as in conflict.")
        for k, v in self.review.items():
            if k not in self.locate:
                raise Stop(f"settings.ini: [review_within_ft] names {k}, which has no LOCATE distance.")
            if not v >= self.locate[k]:
                raise Stop(f"settings.ini: REVIEW distance for {k} is shorter than its LOCATE distance.")

    @staticmethod
    def _words(s):
        return [w.strip().upper() for w in s.split(",") if w.strip()]

    @staticmethod
    def _patterns(s):
        return [re.compile(x.strip()) for x in s.splitlines() if x.strip()]

    def source(self, src):
        return src if src in self.locate and src != "UNPOSTED" else self.unknown_as


# ------------------------------------------------------------------ facilities

def crs_of(sr, name):
    """Coordinate system from the file's own spatialReference block.

    The layers are NOT all in the same feet. 2253 is international feet; 102690 is
    US survey feet. Reading one as the other moves a line 27 ft east or west.
    """
    for code in (sr.get("latestWkid"), sr.get("wkid")):
        for authority in ("EPSG", "ESRI"):
            if code:
                try:
                    return CRS.from_authority(authority, int(code))
                except Exception:
                    pass
    raise Stop(f"{name}: no usable spatialReference. Cannot place this layer.")


def load_facilities(folder, st, log):
    rows = []
    for key, kind in LAYERS:
        path = Path(folder) / st.files[key]
        if not path.exists():
            raise Stop(f"Facility file not found: {path}")
        doc = json.loads(path.read_text(encoding="utf-8-sig"))
        if doc.get("error") or "features" not in doc:
            raise Stop(f"{path.name} is not a feature layer query result.")
        if doc.get("exceededTransferLimit") or doc.get("properties", {}).get("exceededTransferLimit"):
            raise Stop(f"{path.name} is incomplete: the server cut the query short. Extract it again.")
        if not doc["features"]:
            raise Stop(f"{path.name} has no features in it.")
        crs = crs_of(doc.get("spatialReference", {}), path.name)
        move = None if crs == CRS.from_user_input(WORK_CRS) else mover(crs, WORK_CRS)
        log(f"  {path.name}: {len(doc['features'])} features, {crs.name} ({crs.axis_info[0].unit_name})"
            + (", converted to international feet" if move else ""))
        n_size = n_src = n_status = 0
        for f in doc["features"]:
            a, g = f["attributes"], f.get("geometry") or {}
            fid = a.get("FACILITY_ID")
            if g.get("paths"):
                parts = [p for p in g["paths"] if len(p) > 1]
                geom = LineString(parts[0]) if len(parts) == 1 else MultiLineString(parts)
            elif g.get("rings"):
                geom = shapely.union_all([shapely.make_valid(Polygon(r)) for r in g["rings"]])
            else:
                raise Stop(f"{path.name}: {fid} has no geometry.")
            if move:
                geom = move(geom)
            half, size = 0.0, ""
            if key != "structures":
                box = a.get("SHAPE_CD") == "BOX"
                inches = a.get("WIDTH_IN") if box else a.get("DIAM_IN")
                if not inches:
                    inches = st.missing_size
                    n_size += 1
                half = inches / 24.0                # half the width, in feet
                size = f"{inches:g} in {MATERIAL_WORDS.get(a.get('MATERIAL'), a.get('MATERIAL') or '')}".strip()
            status = (a.get("STATUS") or "").strip().upper()
            src = (a.get("SRC") or "").strip().upper()
            in_ground = status not in st.not_in_ground
            if in_ground:
                n_status += status not in st.screened
                n_src += src not in st.locate
            name = re.sub(r"\bMH\b", "MANHOLE", (a.get("NAME") or a.get("STRUCT_TYPE") or kind).strip())
            rows.append(dict(id=fid, layer=key, kind=kind, name=name, size=size, half=half, status=status,
                             src=src, cls=st.source(src), year=a.get("INSTALL_YR"), cip=a.get("CIP_NO"),
                             in_ground=in_ground, geom=geom))
        for n, what in ((n_size, f"with no size on record. Treated as {st.missing_size:g} in wide"),
                        (n_src, f"with an unknown record source. Treated as {st.unknown_as}"),
                        (n_status, "with an unknown STATUS. Screened, to be safe")):
            if n:
                log(f"    CHECK: {n} facilities {what}.")
    fac = pd.DataFrame(rows)
    twice = fac.id[fac.id.duplicated()].tolist()
    if twice:
        log(f"    CHECK: FACILITY_ID used more than once: {', '.join(map(str, twice[:10]))}")
    return fac


def load_posting_log(folder, st, fac, log):
    """Pipe that is in the ground but not yet posted to GIS."""
    path = Path(folder) / st.files["posting_log"]
    if not path.exists():
        raise Stop(f"As-built posting log not found: {path}. Without it, new pipe that is not in GIS would be missed.")
    ws = openpyxl.load_workbook(path, data_only=True).active
    table = [list(r) for r in ws.iter_rows(values_only=True)]
    top = next((i for i, r in enumerate(table) if r and str(r[0]).strip() == "CIP no."), None)
    if top is None:
        raise Stop(f"{path.name}: heading row 'CIP no.' not found.")
    head = [str(c).strip() if c is not None else "" for c in table[top]]
    need = ["CIP no.", "Project", "System", "Size (in)", "Stage", "Posted to GIS", "Begin E", "Begin N",
            "End E", "End N", "Notes"]
    missing = [c for c in need if c not in head]
    if missing:
        raise Stop(f"{path.name}: column not found: {', '.join(missing)}")
    rows = []
    for r in table[top + 1:]:
        d = dict(zip(head, r))
        cip = d["CIP no."]
        if not cip or d["Posted to GIS"]:
            continue
        stage = str(d["Stage"] or "").strip().upper()
        if any(stage.startswith(s) for s in st.not_started):
            continue
        notes = str(d["Notes"] or "")
        xy = [d[k] for k in ("Begin E", "Begin N", "End E", "End N")]
        if any(v is None for v in xy):
            log(f"  {cip} {d['Project']}: {d['Stage']}, not posted, no coordinates, so NOT screened. Log says: {notes or 'nothing'}")
            continue
        line = LineString([xy[:2], xy[2:]])
        extent = "full length"
        if stage in st.part_built:
            m = re.search(r"laid.*?sta\s*(\d+)\+(\d\d)\s*to\s*(\d+)\+(\d\d)", notes, re.I)
            if m:
                a, b = int(m[1]) * 100 + int(m[2]), int(m[3]) * 100 + int(m[4])
                line = substring(line, min(a, b), max(a, b))
                extent = f"Sta {m[1]}+{m[2]} to {m[3]}+{m[4]} only. CHECK that no more has been laid. Log says: {notes}"
            else:
                extent = "full length, because the laid stations could not be read from the log"
        nums = re.findall(r"[\d.]+", str(d["Size (in)"] or ""))
        inches = float(nums[0]) if nums else st.missing_size
        sewer = str(d["System"]).strip().lower().startswith("sew")
        log(f"  {cip} {d['Project']}: {d['Stage']}, not posted. Screened, {extent}")
        rows.append(dict(id=cip, layer="interceptors" if sewer else "water_mains",
                         kind="sewer interceptor" if sewer else "water main", name=str(d["Project"]).strip(),
                         size="" if f"{inches:g} in" in str(d["Project"]) else f"{inches:g} in", half=inches / 24.0, status="ACTIVE", src="UNPOSTED", cls="UNPOSTED",
                         year=None, cip=cip, in_ground=True, geom=line))
    return pd.concat([fac, pd.DataFrame(rows)], ignore_index=True) if rows else fac


# ------------------------------------------------------------------ tickets

def read_tickets(path):
    t = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    missing = [c for c in TICKET_COLUMNS if c not in t.columns]
    if missing:
        raise Stop(f"{Path(path).name}: column not found: {', '.join(missing)}")
    t = t.apply(lambda c: c.str.strip())
    bad = t[~t.REV.str.fullmatch(r"\d+") | ~t.TICKET_NO.str.fullmatch(r"\d{10,}")]
    if len(bad):
        raise Stop(f"{Path(path).name}: {len(bad)} rows have no readable ticket number or revision, first at line "
                   f"{bad.index[0] + 2}. If the file was opened and saved in Excel, use the original.")
    t["REV"] = t.REV.astype(int)
    return t


def live_tickets(path, earlier, log):
    """One record per live ticket: latest revision, not cancelled, with the work area
    from the latest revision that carried one."""
    week = read_tickets(path)
    everything = pd.concat([read_tickets(p) for p in earlier] + [week], ignore_index=True) if earlier else week
    in_week = set(week.TICKET_NO)
    everything = everything[everything.TICKET_NO.isin(in_week)]
    unique = everything.drop_duplicates(TICKET_COLUMNS)
    live, cancelled = [], []
    carried = 0
    for no, g in unique.groupby("TICKET_NO", sort=True):
        g = g.sort_values(["REV", "RECEIVED"], kind="stable")       # not file order: revisions arrive out of order
        last = g.iloc[-1]
        if last.TYPE == "CANC":
            cancelled.append(dict(no=no, when=last.RECEIVED, why=last.REMARKS))
            continue
        rec = last.to_dict()
        rec["problems"] = []
        if (g.REV == last.REV).sum() > 1:
            rec["problems"].append(("TICKET", f"Revision {last.REV} was sent more than once with different content."))
        drawn = g[g.WORK_AREA_WKT != ""]
        src = drawn.iloc[-1] if len(drawn) else last
        for c in ("GEOM_TYPE", "WORK_AREA_WKT", "WIDTH_FT", "RADIUS_FT"):
            rec[c] = src[c]
        rec["geom_rev"] = int(src.REV)
        carried += bool(len(drawn)) and src.REV != last.REV
        # A remark about the drawing still counts when only the date has changed since.
        rec["live_remarks"] = [x for x in dict.fromkeys(g[g.REV >= src.REV].REMARKS) if x]
        rec["sent"] = [dict(rev=int(x.REV), type=x.TYPE, when=x.RECEIVED, start=x.WORK_START, remarks=x.REMARKS)
                       for x in g.itertuples()]
        live.append(rec)
    log(f"  {Path(path).name}: {len(week)} transmissions, {len(week) - len(week.drop_duplicates(TICKET_COLUMNS))} repeats dropped, "
        f"{len(in_week)} tickets, {len(cancelled)} cancelled, {len(live)} live")
    if carried:
        log(f"  {carried} live tickets were revised without a new drawing. The last drawing sent was used.")
    return live, cancelled


def number(s):
    try:
        v = float(s)
        return v if np.isfinite(v) else None
    except ValueError:
        return None


def work_area(rec, project):
    """The ground the excavator will disturb, in working feet, and anything wrong with it."""
    problems = rec["problems"]
    lat, lon = number(rec["GEO_LAT"]), number(rec["GEO_LON"])
    rec["address_pt"] = project(Point(lon, lat)) if lat is not None and lon is not None else None
    area = None
    if not rec["WORK_AREA_WKT"]:
        problems.append(("DRAWING", "No work area was sent with this ticket."))
    else:
        try:
            raw = project(wkt.loads(rec["WORK_AREA_WKT"]))
            if raw.is_empty or not np.isfinite(raw.bounds).all():
                raise ValueError("empty or off the map")
            kind = raw.geom_type.replace("Multi", "")
            if kind == "LineString":
                w = number(rec["WIDTH_FT"])
                if not w or w <= 0:
                    problems.append(("DRAWING", "The work area is a line with no width."))
                    w = 1
                area = raw.buffer(w / 2, cap_style="flat", join_style="mitre")
            elif kind == "Point":
                r = number(rec["RADIUS_FT"])
                if not r or r <= 0:
                    problems.append(("DRAWING", "The work area is a point with no radius."))
                    r = 1
                area = raw.buffer(r, quad_segs=32)
            elif kind == "Polygon":
                area = raw
                if not raw.is_valid:
                    problems.append(("DRAWING", "The drawn outline crosses itself. It was tested as the full shape around its corners."))
                    area = raw.convex_hull
            else:
                raise ValueError(kind)
            if area.is_empty or area.area <= 0:
                raise ValueError("no area")
        except Exception:
            problems.append(("DRAWING", "The work area could not be read."))
            area = None
    if rec["address_pt"] is None:
        problems.append(("ADDRESS", "The ticket has no address point to check the drawing against."))
    elif area is not None:
        gap = area.distance(rec["address_pt"])
        rec["address_gap"] = gap
        if gap > rec["st"].address_gap:
            problems.append(("ADDRESS", f"The drawn work area is {far(gap)} from the address given ({rec['ADDRESS']}). One of them is wrong."))
    if area is None:        # nothing to measure from but the address
        area = rec["address_pt"].buffer(1) if rec["address_pt"] is not None else None
        rec["by_address"] = True
    return area


def far(ft):
    return f"{ft:,.0f} ft" if ft < 2640 else f"{ft / 5280:.1f} miles"


def beyond_remark(text, st):
    t = re.sub(r"\s+", " ", text.upper())
    for p in st.harmless:
        t = p.sub(" ", t)
    return any(p.search(t) for p in st.beyond)


# ------------------------------------------------------------------ screening

def describe(f):
    bits = [x for x in (f["size"], f["kind"]) if x]
    name = re.sub(r"\bMc(\w)", lambda m: "Mc" + m[1].upper(), f["name"].title()) if f["name"].isupper() else f["name"]
    s = f"{f['id']} ({name}, {' '.join(bits)}"
    if f["kind"] == "structure":
        s = f"{f['id']} ({f['name'].lower()}"
    return s + (", abandoned in place)" if f["status"] == "ABAND" else ")")


def screen(live, fac, st):
    """Adds DISPOSITION, REASON, FACILITY_ID, DISTANCE_FT and the map page details."""
    project = mover(TICKET_CRS, WORK_CRS)
    gnd = fac[fac.in_ground].reset_index(drop=True)
    geoms = np.array(gnd.geom.values)
    half = gnd.half.values
    loc = gnd.cls.map(st.locate).values.astype(float)
    rev = np.maximum(loc, gnd.cls.map(lambda c: st.review.get(c, 0)).values.astype(float))
    is_struct = (gnd.layer == "structures").values
    for rec in live:
        rec["st"] = st
        area = work_area(rec, project)
        problems = rec["problems"]
        emergency = rec["TYPE"] == "EMER"
        if rec["TYPE"] not in ("NORM", "EMER"):
            problems.append(("TICKET", f"Ticket type '{rec['TYPE']}' is not one the routine knows."))
        for r in rec["live_remarks"]:
            if beyond_remark(r, st):
                problems.append(("REMARK", f"The caller says the work goes beyond the drawn area: \"{r}\"."))
        rec["area"] = area
        if area is None:
            rec.update(DISPOSITION="REVIEW", FACILITY_ID="", DISTANCE_FT=None, nearby=[], hit=None,
                       why=sorted({p[0] for p in problems}), REASON=" ".join(p[1] for p in problems))
            continue
        d = np.maximum(shapely.distance(area, geoms) - half, 0.0)

        def pick(mask):
            """Closest of these. If several are inside the work area: the pipe with most length in it."""
            idx = np.where(mask)[0]
            near = idx[d[idx] <= d[idx].min() + 1e-9]
            if len(near) > 1:
                inside = shapely.length(shapely.intersection(area, geoms[near]))
                near = sorted(near, key=lambda i: (is_struct[i], -inside[list(near).index(i)], gnd.id[i]))
            return int(near[0])

        in_loc, in_rev = d <= loc, d <= rev
        if in_loc.any():
            disp, i = "LOCATE", pick(in_loc)
        elif in_rev.any():
            disp, i = "REVIEW", pick(in_rev)
        else:
            disp, i = ("REVIEW" if problems or emergency else "CLEAR"), pick(np.ones(len(d), bool))
        f, di = gnd.loc[i], float(d[i])
        what = describe(f)
        where = f"{what} is inside or touching the work area." if di < 0.05 else f"The work area is {di:,.1f} ft from {what}."
        spot = "the area as drawn"
        if rec.get("by_address"):
            spot = "the address given"
            where = where.replace("The work area is", "The address given is").replace("the work area", "the address given")
        why, say = [], []
        if disp == "LOCATE":
            why.append({"UNPOSTED": "NEW PIPE", "SCHEM": "SCHEMATIC"}.get(f.cls, "PIPE"))
            say.append(f"{where} Its position was {SOURCE_WORDS[f.cls]}. Crews are sent within {loc[i]:g} ft.")
            others = int(in_loc.sum()) - 1
            if others:
                say.append(f"{others} other {'facility is' if others == 1 else 'facilities are'} also within distance.")
            if emergency:
                say.append("Emergency ticket.")
            say += ["Also: " + p[1] for p in problems]
            why += [p[0] for p in problems]
        else:
            if emergency:
                why.append("EMERGENCY")
                say.append("Emergency ticket. These are never cleared automatically.")
            say += [p[1] for p in problems]
            why += [p[0] for p in problems]
            if "ADDRESS" in why and rec["address_pt"] is not None:
                da = np.maximum(shapely.distance(rec["address_pt"], geoms) - half, 0.0)
                k = int(da.argmin())
                say.append(f"At the address itself the nearest facility is {gnd.id[k]}, {far(da[k])} away.")
            if in_rev.any():
                why.append("NEW PIPE" if f.cls == "UNPOSTED" else "SCHEMATIC")
                say.append(f"{where} Its position was {SOURCE_WORDS[f.cls]}. The map cannot settle a ticket between {loc[i]:g} and {rev[i]:g} ft from it.")
            elif disp == "REVIEW":
                say.append(f"Nearest facility to {spot}: {what}, {far(di)} away.")
            else:
                why.append("CLEAR")
                say.append(f"No Authority facility within its screening distance. The nearest is {what}, {far(di)} away.")
        rec.update(DISPOSITION=disp, REASON=" ".join(say), FACILITY_ID=f.id, DISTANCE_FT=round(di, 1),
                   why=list(dict.fromkeys(why)), emergency=emergency)
        close = [j for j in np.argsort(d, kind="stable") if d[j] <= NEARBY_FT][:12]
        if i not in close:
            close = [i] + close
        rec["nearby"] = [(gnd.id[j], round(float(d[j]), 1), bool(in_loc[j]), bool(in_rev[j])) for j in close]
        line = shapely.shortest_line(area, geoms[i])
        if half[i] and line.length > half[i]:
            line = substring(line, 0, line.length - half[i])
        rec["tie"] = list(line.coords) if di > 0 else None
    return live


# ------------------------------------------------------------------ outputs

def week_label(path):
    m = re.search(r"\d{4}-\d{2}-\d{2}_\d{4}-\d{2}-\d{2}", Path(path).stem)
    return m[0] if m else Path(path).stem


def write_results(live, path):
    out = pd.DataFrame([{k: r[k] for k in ("TICKET_NO", "REV", "DISPOSITION", "REASON", "FACILITY_ID", "DISTANCE_FT")}
                        for r in live])
    out.to_csv(path, index=False, float_format="%.1f", encoding="utf-8", lineterminator="\r\n")
    return out


def write_map(live, cancelled, fac, st, label, path):
    origin = np.floor(np.array(shapely.total_bounds(np.array(fac.geom.values)))[:2])

    def flat(coords):
        return [round(float(v), 1) for x, y, *_ in coords for v in (x - origin[0], y - origin[1])]

    def rings(g):
        if g.geom_type == "Polygon":
            return [flat(g.exterior.coords)] + [flat(r.coords) for r in g.interiors]
        if g.geom_type.startswith("Multi") or g.geom_type == "GeometryCollection":
            return [x for p in g.geoms for x in rings(p)]
        return [flat(g.coords)]

    data = dict(
        label=label, colors=st.colors, locate=st.locate,
        review=st.review, sources=SOURCE_WORDS, statuses=STATUS_WORDS,
        fac=[dict(id=f.id, l=f.layer, k=f.kind, n=f["name"], s=f["size"], h=round(f.half, 2), st=f.status, src=f.src,
                  c=f.cls, y=None if pd.isna(f.year) else int(f.year), g=bool(f.in_ground), p=rings(f.geom))
             for _, f in fac.iterrows()],
        tickets=[dict(no=r["TICKET_NO"], rev=r["REV"], d=r["DISPOSITION"], r=r["REASON"], f=r["FACILITY_ID"],
                      ft=r["DISTANCE_FT"], why=r["why"], em=r["TYPE"] == "EMER", ex=r["EXCAVATOR"], wt=r["WORK_TYPE"],
                      ad=r["ADDRESS"], cr=r["CROSS_ST"], ci=r["CITY"], start=r["WORK_START"], got=r["RECEIVED"],
                      grev=r["geom_rev"], rem=r["live_remarks"], sent=r["sent"], near=r["nearby"],
                      p=rings(r["area"]) if r["area"] is not None else [],
                      a=flat(r["address_pt"].coords) if r["address_pt"] is not None else None,
                      tie=flat(r["tie"]) if r.get("tie") else None)
                 for r in live],
        cancelled=cancelled)
    page = (HERE / "map_template.html").read_text(encoding="utf-8")
    blob = json.dumps(data, separators=(",", ":")).replace("</", "<\\/").replace(" ", " ").replace(" ", " ")
    if page.count("/*DATA*/null") != 1:
        raise Stop("map_template.html has been altered: the data marker is missing.")
    Path(path).write_text(page.replace("/*DATA*/null", blob), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sort dig tickets into CLEAR, LOCATE and REVIEW (DP-14).")
    ap.add_argument("tickets", help="the week's ticket file (CSV)")
    ap.add_argument("--facilities", required=True, help="folder with the three facility layers and the posting log")
    ap.add_argument("--out", default=".", help="folder for the results (default: here)")
    ap.add_argument("--earlier", nargs="*", default=[], help="earlier weeks' ticket files, to find the drawing "
                    "for a ticket that was only re-dated this week")
    ap.add_argument("--settings", default=str(HERE / "settings.ini"))
    a = ap.parse_args(argv)
    lines = []

    def log(s=""):
        print(s)
        lines.append(s)

    try:
        if int(shapely.__version__.split(".")[0]) < 2:
            raise Stop(f"This machine has shapely {shapely.__version__}. The routine needs version 2.0 or later.")
        st = Settings(a.settings)
        label = week_label(a.tickets)
        log(f"Dig ticket screening, {label}")
        log("Distances, ft: " + ", ".join(f"{k} {v:g}" + (f" (REVIEW to {st.review[k]:g})" if k in st.review else "")
                                          for k, v in st.locate.items()))
        log("\nFacilities")
        fac = load_facilities(a.facilities, st, log)
        log("\nBuilt but not posted (from the posting log)")
        fac = load_posting_log(a.facilities, st, fac, log)
        log("\nTickets")
        if not Path(a.tickets).exists():
            raise Stop(f"Ticket file not found: {a.tickets}")
        live, cancelled = live_tickets(a.tickets, a.earlier, log)
        if not live:
            raise Stop("No live tickets in this file.")
        screen(live, fac, st)
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        res = write_results(live, out / f"screening_results_{label}.csv")
        write_map(live, cancelled, fac, st, label, out / f"desk_map_{label}.html")
    except Stop as e:
        print(f"\nSTOPPED. No results were written.\n{e}", file=sys.stderr)
        return 2
    log("\nResult")
    n = res.DISPOSITION.value_counts()
    for k in ("CLEAR", "LOCATE", "REVIEW"):
        log(f"  {k:7s}{n.get(k, 0):5d}  {n.get(k, 0) / len(res):6.1%}")
    odd = [(r["TICKET_NO"], x) for r in live if r["DISPOSITION"] == "CLEAR" for x in r["live_remarks"]
           if not any(p.search(x.upper()) for p in st.everyday + st.harmless)]
    if odd:
        log("\nCLEAR tickets with a remark the routine has not been told about. Read these and, if one")
        log("means more digging than was drawn, add its wording to settings.ini:")
        for no, x in odd:
            log(f"  {no}  {x}")
    (out / f"run_log_{label}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWritten to {out.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
