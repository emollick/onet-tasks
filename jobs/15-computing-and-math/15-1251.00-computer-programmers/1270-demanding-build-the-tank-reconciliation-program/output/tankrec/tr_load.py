"""Loading of the interface files (TR-114 section 3).

Files may come late, twice, or in any order, so nothing here depends on another
file having been loaded first, and a record already held is never added again.
"""
import csv
import datetime as dt
import fnmatch
import hashlib
import io
import os
import re
import zipfile

import openpyxl

from tr_db import business_day, now, site_code, stamp

KINDS = [
    ("master", "site_tank_master*.xlsx"),
    ("charts", "tank_charts*.csv"),
    ("polls", "atg_polls_*.zip"),
    ("totals", "pump_totals_*.csv"),
    ("bol", "bol_lines_*.csv"),
    ("service log", "service_log*.xlsx"),
]


class BadFile(Exception):
    pass


def kind_of(name):
    for kind, pattern in KINDS:
        if fnmatch.fnmatch(name.lower(), pattern):
            return kind
    return None


def load_folder(con, folder, log):
    """Loads every interface file in folder. Returns the number of problems."""
    if not os.path.isdir(folder):
        log.error("Folder not found: %s", folder)
        return 1
    found = []
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not os.path.isfile(path) or name.startswith("~$"):
            continue
        kind = kind_of(name)
        if kind is None:
            log.info("%s: not an interface file, left alone", name)
        elif kind == "service log":
            log.info("%s: technicians' log, not read by the program (TR-114 section 5)", name)
        else:
            found.append((kind, name, path))
    if not found:
        log.error("No interface files in %s", folder)
        return 1
    order = [k for k, _ in KINDS]
    found.sort(key=lambda f: (order.index(f[0]), f[1]))
    problems = new = 0
    for kind, name, path in found:
        try:
            with open(path, "rb") as f:
                data = f.read()
            sha = hashlib.sha256(data).hexdigest()
            if con.execute("SELECT 1 FROM files WHERE sha256=?", (sha,)).fetchone():
                log.info("%s: already loaded, nothing to do", name)
                continue
            with con:  # one transaction for each file: all of it or none of it
                cur = con.execute(
                    "INSERT INTO files (name, sha256, kind, loaded_at, added, known, rejected)"
                    " VALUES (?,?,?,?,0,0,0)", (name, sha, kind, now()))
                file_id = cur.lastrowid
                added, known, rejects = LOADERS[kind](con, name, data, log)
                if added + known == 0:
                    raise BadFile("no usable records in the file")
                con.execute("UPDATE files SET added=?, known=?, rejected=? WHERE file_id=?",
                            (added, known, len(rejects), file_id))
                con.executemany("INSERT OR IGNORE INTO rejects VALUES (?,?,?,?,?)",
                                [(file_id, name, str(ln), why, text) for ln, why, text in rejects])
            new += 1
            log.info("%s: %d records added, %d already held, %d rejected",
                     name, added, known, len(rejects))
            for ln, why, text in rejects:
                log.error("%s line %s rejected: %s: %s", name, ln, why, text)
            problems += len(rejects)
        except (BadFile, OSError, zipfile.BadZipFile, KeyError, ValueError, UnicodeError) as e:
            problems += 1
            log.error("%s: NOT LOADED: %s: %s", name, type(e).__name__, e)
    if not new and not problems:
        log.warning("Nothing new in %s", folder)
    return problems


# ---------------------------------------------------------------- master, charts

def _sheet(wb, name, need):
    if name not in wb.sheetnames:
        raise BadFile("sheet %s is missing" % name)
    rows = list(wb[name].iter_rows(values_only=True))
    head = [str(c).strip() if c is not None else "" for c in rows[0]]
    for n in need:
        if n not in head:
            raise BadFile("column %s is missing from sheet %s" % (n, name))
    return [dict(zip(head, r)) for r in rows[1:] if any(c is not None for c in r)]


def load_master(con, name, data, log):
    wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    sites = _sheet(wb, "Sites", ["site", "name"])
    tanks = _sheet(wb, "Tanks", ["site", "tank", "product", "capacity_gal", "diameter_in", "remarks"])
    disps = _sheet(wb, "Dispensers", ["site", "disp", "grades", "remarks"])
    for r in sites:
        con.execute("INSERT OR REPLACE INTO sites VALUES (?,?,?,?,?,?)",
                    (site_code(r["site"]), r["name"], r.get("address"), r.get("town"),
                     r.get("hours"), r.get("console")))
    groups = {}
    for r in tanks:  # "T3-T4 siphon bar": the two stand at one level and are one unit
        m = re.search(r"T(\d+)\s*-\s*T(\d+)\s+siphon", str(r["remarks"] or ""), re.I)
        if m:
            pair = sorted(int(x) for x in m.groups())
            for t in pair:
                groups[site_code(r["site"]), t] = "+".join(map(str, pair))
    for r in tanks:
        s, t = site_code(r["site"]), int(r["tank"])
        con.execute("INSERT OR REPLACE INTO tanks VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (s, t, r["product"], float(r["capacity_gal"]), float(r["diameter_in"]),
                     r.get("construction"), str(r.get("installed") or ""),
                     r.get("release detection of record"), r["remarks"], groups.get((s, t), str(t))))
    for r in disps:
        con.execute("INSERT OR REPLACE INTO dispensers VALUES (?,?,?,?)",
                    (site_code(r["site"]), str(r["disp"]).strip(), r["grades"], r["remarks"]))
    return len(sites) + len(tanks) + len(disps), 0, []


def _csv_rows(data, need):
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = data.decode("cp1252")
    rd = csv.DictReader(io.StringIO(text, newline=""))
    head = [h.strip() for h in (rd.fieldnames or [])]
    rd.fieldnames = head
    for n in need:
        if n not in head:
            raise BadFile("column %s is missing" % n)
    for r in rd:
        # A short or long row means the line was cut or run together.
        bad = None in r or any(r[n] is None for n in need)
        yield rd.line_num, r, bad


def _raw(r):
    return ",".join(str(v) for v in r.values())


def load_charts(con, name, data, log):
    n, bad = 0, []
    for line, r, short in _csv_rows(data, ["site", "tank", "height_in", "gallons"]):
        try:
            if short:
                raise ValueError("wrong number of columns")
            con.execute("INSERT OR REPLACE INTO charts VALUES (?,?,?,?)",
                        (site_code(r["site"]), int(r["tank"]), float(r["height_in"]), float(r["gallons"])))
            n += 1
        except ValueError as e:
            bad.append((line, str(e), _raw(r)))
    return n, 0, bad


# ---------------------------------------------------------------- totalizers, bills

def _time(s):
    return dt.datetime.strptime(s.strip(), "%m/%d/%Y %H:%M")


def load_totals(con, name, data, log):
    added = known = 0
    bad = []
    for line, r, short in _csv_rows(data, ["site", "disp", "grade", "read_dt", "totalizer_gal"]):
        try:
            if short:
                raise ValueError("wrong number of columns")
            t, v = _time(r["read_dt"]), float(r["totalizer_gal"])
            if not 0 <= v < 1000000:
                raise ValueError("totalizer outside 0 to 999,999.9")
            c = con.execute(
                "INSERT OR IGNORE INTO totals (site,disp,grade,read_at,bday,value,file,line)"
                " VALUES (?,?,?,?,?,?,?,?)",
                (site_code(r["site"]), r["disp"].strip(), r["grade"].strip().upper(), stamp(t),
                 business_day(t).isoformat(), v, name, line))
            added += c.rowcount
            known += 1 - c.rowcount
        except ValueError as e:
            bad.append((line, str(e), _raw(r)))
    return added, known, bad


BOL_COLUMNS = ["bol_no", "rev", "load_dt", "rack", "site", "product", "gross_gal", "temp_f",
               "api", "net_gal_60", "truck", "driver", "entered", "status"]


def load_bol(con, name, data, log):
    added = known = 0
    bad, seen = [], {}
    for line, r, short in _csv_rows(data, BOL_COLUMNS):
        try:
            if short:
                raise ValueError("wrong number of columns")
            key = (r["bol_no"].strip(), int(r["rev"] or 0), stamp(_time(r["load_dt"])),
                   r["rack"].strip(), site_code(r["site"]), r["product"].strip().upper(),
                   float(r["gross_gal"]), float(r["temp_f"] or "nan"), float(r["api"] or "nan"),
                   float(r["net_gal_60"]), r["truck"].strip(), r["driver"].strip(),
                   dt.datetime.strptime(r["entered"].strip(), "%m/%d/%Y").date().isoformat(),
                   r["status"].strip().upper())
            key = tuple("" if k != k else k for k in key)  # blank, not NULL, so repeats are seen
            if not key[0]:
                raise ValueError("no bill of lading number")
            c = con.execute(
                "INSERT OR IGNORE INTO bol (bol_no,rev,load_at,rack,site,product,gross,temp,api,net,"
                "truck,driver,entered,status,file,line) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                key + (name, line))
            added += c.rowcount
            known += 1 - c.rowcount
            if key in seen:
                con.execute(
                    "INSERT OR IGNORE INTO bol_repeats SELECT bol_id, ?, ? FROM bol WHERE"
                    " bol_no=? AND rev=? AND load_at=? AND rack=? AND site=? AND product=? AND"
                    " gross=? AND temp=? AND api=? AND net=? AND truck=? AND driver=? AND"
                    " entered=? AND status=?", (name, line) + key)
            seen[key] = line
        except ValueError as e:
            bad.append((line, str(e), _raw(r)))
    return added, known, bad


# ---------------------------------------------------------------- console polls

DATE = r"([A-Z]{3}\s+\d{1,2},\s+\d{4}\s+\d{1,2}:\d\d\s+[AP]M)"
NUM = r"\s+(-?\d+(?:\.\d+)?)"
RE_STAMP = re.compile(r"^\s*" + DATE + r"\s*$")
RE_SITE = re.compile(r"^\s*PLATEAU CREEK\s+(\d+)\s*$")
RE_TANK = re.compile(r"^\s*(\d+)\s+(\S.*?)" + NUM * 6 + r"\s*$")
RE_HEAD = re.compile(r"^T\s*(\d+):")
RE_DELV = re.compile(r"^\s*(END|START):\s*" + DATE + NUM * 5 + r"\s*$")


def _console_time(s):
    return dt.datetime.strptime(re.sub(r"\s+", " ", s), "%b %d, %Y %I:%M %p")


def parse_poll(text):
    p = {"site": None, "at": None, "tanks": [], "drops": [],
         "complete": "POLL COMPLETE" in text}
    part, tank, end = "", None, None
    for ln in text.splitlines():
        if ln.startswith("I20"):
            part = ln[:4]
        elif p["at"] is None and RE_STAMP.match(ln):
            p["at"] = _console_time(RE_STAMP.match(ln).group(1))
        elif RE_SITE.match(ln):
            p["site"] = site_code(RE_SITE.match(ln).group(1))
        elif part == "I201" and RE_TANK.match(ln):
            g = RE_TANK.match(ln).groups()
            p["tanks"].append((int(g[0]), g[1]) + tuple(float(x) for x in g[2:]))
        elif part == "I202":
            if RE_HEAD.match(ln):
                tank, end = int(RE_HEAD.match(ln).group(1)), None
            elif RE_DELV.match(ln):
                g = RE_DELV.match(ln).groups()
                v = (_console_time(g[1]),) + tuple(float(x) for x in g[2:])
                if g[0] == "END":
                    end = v
                elif end is not None:
                    p["drops"].append((tank, v, end))
                    end = None
    return p


def load_polls(con, name, data, log):
    added = known = 0
    bad = []
    z = zipfile.ZipFile(io.BytesIO(data))
    if z.testzip():
        raise BadFile("damaged member %s" % z.testzip())
    for member in sorted(z.namelist()):
        if member.endswith("/"):
            continue
        raw = z.read(member)
        p = parse_poll(raw.decode("ascii", "replace"))
        if p["site"] is None or p["at"] is None or (p["complete"] and not p["tanks"]):
            bad.append((member, "not a readable console capture", raw[:60].decode("ascii", "replace")))
            continue
        sha = hashlib.sha256(raw).hexdigest()
        c = con.execute(
            "INSERT OR IGNORE INTO polls (site,taken_at,bday,complete,sha,file,member) VALUES (?,?,?,?,?,?,?)",
            (p["site"], stamp(p["at"]), business_day(p["at"]).isoformat(), int(p["complete"]), sha, name, member))
        if not c.rowcount:
            known += 1
            continue
        added += 1
        con.executemany("INSERT OR REPLACE INTO poll_tanks VALUES (?,?,?,?,?,?,?,?,?)",
                        [(c.lastrowid,) + t for t in p["tanks"]])
        if p["complete"]:
            con.executemany(
                "INSERT OR IGNORE INTO deliveries VALUES (?,?,?,?,?,?,?,?,?,?)",
                [(p["site"], t, stamp(s[0]), stamp(e[0]), s[1], e[1], s[5], e[5], name, member)
                 for t, s, e in p["drops"]])
    return added, known, bad


LOADERS = {"master": load_master, "charts": load_charts, "polls": load_polls,
           "totals": load_totals, "bol": load_bol}
