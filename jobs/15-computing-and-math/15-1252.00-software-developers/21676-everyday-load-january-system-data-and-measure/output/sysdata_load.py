#!/usr/bin/env python3
"""Load one month of sysdata extracts and write the monthly pull.

    python sysdata_load.py 2026-02

Reads job_history_202602.csv, iface_hourly_202602.csv and host_perf_202602.csv,
loads them into sysdata.db, then writes sysdata_pull_2026-02.xlsx. Everything is
looked for, and written, in the folder this script is in unless told otherwise:

    --extracts DIR       where the CSVs are
    --db FILE            database to use
    --out DIR            where to write the workbook
    --requirements FILE  Carolyn's requirements list. Without this, the highest-numbered
                         laurel_gap_requirements_v*.xlsx next to the CSVs is used if it is
                         at least as new as the one already loaded; otherwise the table
                         stays as it is.
    --by NAME            name for load_log.loaded_by (default: your login)
    --pull-only          write the workbook for a month already loaded; changes no data

Safe to run twice. Rows are matched on their key, so a second run of the same files
changes nothing. Re-running an old month after the next one is loaded is also safe: where
the two overlap, the later extract's rows are kept. All the loading is one transaction, so
if anything is wrong with a file the database is left as it was.

If an extract has a route, job or server the database doesn't know, the load stops and
names it. Add it to the lists just below and run again.

The queries behind each tab are in sysdata_queries.sql. Needs Python 3.9+ and openpyxl
(on Windows also tzdata).
"""
import argparse
import csv
import getpass
import re
import sqlite3
import sys
from collections import defaultdict
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

# --- Reference rows added since the database was set up. Applied on every load if missing. ---
NEW_ROUTES = [  # route name in the extract, interface ID, first seen
    ("MERCH_WMS_ORD2", "IF030", "2026-01-17"),   # integration upgrade, Sat 17 Jan 2026
]
NEW_JOBS = [    # job name, description, stage, in the nightly stream (1/0)
    ("WAVEDEL", "Wave build - deli", "WAVE", 1),  # from 12 Jan 2026
]
NEW_HOSTS = [   # host name, role, cores, memory GB
]

HERE = Path(__file__).resolve().parent
EASTERN = ZoneInfo("America/New_York")
UTC_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

# file prefix -> (table, key columns, value columns, time column, expected header)
EXTRACTS = {
    "job_history": ("job_run", ["run_no"],
                    ["job_name", "ops_day", "start_utc", "end_utc", "status", "rc", "cpu_sec", "recs_out"],
                    "start_utc", "RunNo,JobName,StartTime,EndTime,Status,RC,CPUSec,RecsOut"),
    "iface_hourly": ("interface_hour", ["interface_id", "hour_utc"],
                     ["msgs", "records", "errors", "avg_ms", "max_ms", "max_depth"],
                     "hour_utc", "HourStartUTC,Route,Msgs,Records,Errors,AvgMs,MaxMs,MaxDepth"),
    "host_perf": ("host_hour", ["host_name", "hour_utc"],
                  ["cpu_avg_pct", "mem_used_gb", "disk_used_gb", "disk_alloc_gb"],
                  "hour_utc", "HourStartUTC,Host,CpuAvgPct,MemUsedGB,DiskUsedGB,DiskAllocGB"),
}

REQUIREMENT_TABLE = """
CREATE TABLE IF NOT EXISTS requirement (  -- Laurel Gap requirements, C. Hill
  req_id TEXT PRIMARY KEY, list_order INTEGER NOT NULL, area TEXT,
  applies_to TEXT NOT NULL,               -- as written in the list
  interface_id TEXT REFERENCES interface, -- filled when applies_to is an interface
  host_name TEXT REFERENCES host,         -- filled when applies_to is a server
  measure TEXT NOT NULL, how_measured TEXT,
  growth_factor REAL, depth_limit INTEGER, finish_by TEXT,  -- her "Growth factor / limit / time" column
  must_be TEXT NOT NULL CHECK (must_be IN ('at least', 'at most')),
  target REAL NOT NULL, unit TEXT, owner TEXT, list_version INTEGER NOT NULL)"""


class Stop(Exception):
    """Something the person running this has to look at. Nothing has been loaded."""


# ---------------------------------------------------------------- months and times

def month_start(month):
    return datetime.strptime(month, "%Y-%m").date()


def add_months(month, n):
    d = month_start(month)
    years, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    return f"{years:04d}-{m + 1:02d}"


def month_name(month):
    return month_start(month).strftime("%B %Y")


def to_utc(local, fold=0):
    """Naive Eastern datetime -> UTC text."""
    return local.replace(tzinfo=EASTERN, fold=fold).astimezone(timezone.utc).strftime(UTC_FORMAT)


def extract_begins(month):
    """Each extract reaches back to 6 pm Eastern the evening before its month."""
    return to_utc(datetime.combine(month_start(month) - timedelta(days=1), time(18)))


def ops_day(local):
    """Noon to noon Eastern, named for the day it starts."""
    return (local - timedelta(hours=12)).date().isoformat()


# ---------------------------------------------------------------- reading the extracts

def read_csv(path, header):
    if not path.exists():
        raise Stop(f"{path} is not there. (For a month that is already loaded, use --pull-only.)")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != header.split(","):
            raise Stop(f"{path.name}: the columns have changed.\n  expected {header}\n"
                       f"  found    {','.join(reader.fieldnames or [])}")
        return list(reader)


def number(text, kind=float):
    text = (text or "").strip()
    return None if text == "" else kind(text)


def check_known(names, known, what, list_name, path):
    unknown = sorted(set(names) - set(known))
    if unknown:
        raise Stop(f"{path.name}: unknown {what} {', '.join(unknown)}. "
                   f"Add it to {list_name} near the top of sysdata_load.py and run again.")


def job_rows(rows, con, path):
    known = {r[0] for r in con.execute("SELECT job_name FROM job")}
    check_known((r["JobName"] for r in rows), known, "job", "NEW_JOBS", path)
    out, running = {}, []
    for r in rows:
        run_no = int(r["RunNo"])
        if run_no in out:
            raise Stop(f"{path.name}: RunNo {run_no} is in the file twice.")
        if r["Status"] not in ("OK", "FAIL", "CANC"):
            raise Stop(f"{path.name}: RunNo {run_no} has status {r['Status']!r}; expected OK, FAIL or CANC.")
        if not r["EndTime"].strip():       # still going when the extract was cut
            running.append(f"{r['JobName']} ({run_no})")
            continue
        start = datetime.strptime(r["StartTime"], "%m/%d/%Y %H:%M:%S")
        end = datetime.strptime(r["EndTime"], "%m/%d/%Y %H:%M:%S")
        start_utc, end_utc = to_utc(start), to_utc(end)
        if end_utc < start_utc:            # ran through the hour that repeats in November
            end_utc = to_utc(end, fold=1)
        if end_utc < start_utc:
            raise Stop(f"{path.name}: RunNo {run_no} ends before it starts.")
        out[run_no] = (run_no, r["JobName"], ops_day(start), start_utc, end_utc, r["Status"],
                       number(r["RC"], int), number(r["CPUSec"]), number(r["RecsOut"], int))
    if running:
        print(f"  NOTE: no end time yet, not loaded: {', '.join(running)}. The next extract should have them.")
    return list(out.values())


def interface_rows(rows, con, path):
    alias = dict(con.execute("SELECT route_name, interface_id FROM interface_alias"))
    check_known((r["Route"] for r in rows), alias, "route", "NEW_ROUTES", path)
    seen, parts = set(), defaultdict(list)
    for r in rows:
        if (r["Route"], r["HourStartUTC"]) in seen:
            raise Stop(f"{path.name}: {r['Route']} at {r['HourStartUTC']} is in the file twice.")
        seen.add((r["Route"], r["HourStartUTC"]))
        parts[alias[r["Route"]], r["HourStartUTC"]].append(
            [int(r[c]) for c in ("Msgs", "Records", "Errors", "AvgMs", "MaxMs", "MaxDepth")])
    out = []
    for key, p in parts.items():           # two routes for one interface are two parts of the hour
        if len(p) == 1:
            out.append((*key, *p[0]))
            continue
        msgs, records, errors = (sum(x[i] for x in p) for i in range(3))
        avg_ms = int(sum(x[0] * x[3] for x in p) / msgs + 0.5) if msgs else max(x[3] for x in p)
        out.append((*key, msgs, records, errors, avg_ms, max(x[4] for x in p), max(x[5] for x in p)))
    return out


def host_rows(rows, con, path):
    known = {r[0].lower(): r[0] for r in con.execute("SELECT host_name FROM host")}
    check_known((r["Host"].lower() for r in rows), known, "server", "NEW_HOSTS", path)
    out = {}
    for r in rows:
        key = (known[r["Host"].lower()], r["HourStartUTC"])
        if key in out:
            raise Stop(f"{path.name}: {r['Host']} at {r['HourStartUTC']} is in the file twice.")
        out[key] = (*key, *(number(r[c]) for c in ("CpuAvgPct", "MemUsedGB", "DiskUsedGB", "DiskAllocGB")))
    return list(out.values())


READERS = {"job_history": job_rows, "iface_hourly": interface_rows, "host_perf": host_rows}


def check_period(prefix, times, month, path):
    """Catch a file that is named for one month and holds another, or was cut short."""
    if not times:
        raise Stop(f"{path.name} has no rows.")
    begins, next_begins = extract_begins(month), extract_begins(add_months(month, 1))
    next_noon = to_utc(datetime.combine(month_start(add_months(month, 1)), time(12)))
    if min(times) < begins or max(times) > next_noon:
        raise Stop(f"{path.name} runs from {min(times)} to {max(times)}, which is outside {month_name(month)}.")
    if max(times) < next_begins:
        raise Stop(f"{path.name} stops at {max(times)}, before the end of {month_name(month)}.")


# ---------------------------------------------------------------- loading

def upsert(con, table, keys, values, rows, keep_existing_from, time_col):
    """Insert or update on the key. Returns (new, changed).

    Rows at or after keep_existing_from belong to a later extract that is already
    loaded, so there an existing row is left alone.
    """
    cols = keys + values
    insert = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))}) "
    update = (insert + f"ON CONFLICT ({', '.join(keys)}) DO UPDATE SET "
              + ", ".join(f"{c} = excluded.{c}" for c in values)
              + " WHERE " + " OR ".join(f"{table}.{c} IS NOT excluded.{c}" for c in values))
    keep = insert + f"ON CONFLICT ({', '.join(keys)}) DO NOTHING"
    t = cols.index(time_col)
    later = [r for r in rows if keep_existing_from and r[t] >= keep_existing_from]
    current = [r for r in rows if not (keep_existing_from and r[t] >= keep_existing_from)]

    count = lambda: con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    rows_before, changes_before = count(), con.total_changes
    con.executemany(update, current)
    con.executemany(keep, later)
    new = count() - rows_before
    return new, con.total_changes - changes_before - new


def load_extract(con, prefix, month, folder, who):
    table, keys, values, time_col, header = EXTRACTS[prefix]
    path = folder / f"{prefix}_{month.replace('-', '')}.csv"
    raw = read_csv(path, header)
    try:
        rows = READERS[prefix](raw, con, path)
    except (ValueError, TypeError) as e:
        raise Stop(f"{path.name}: can't read a value: {e}")
    t = (keys + values).index(time_col)
    check_period(prefix, [r[t] for r in rows], month, path)

    following = add_months(month, 1)
    next_file = f"{prefix}_{following.replace('-', '')}.csv"
    next_loaded = con.execute("SELECT 1 FROM load_log WHERE source_file = ?", (next_file,)).fetchone()
    new, changed = upsert(con, table, keys, values, rows,
                          extract_begins(following) if next_loaded else None, time_col)

    # One load_log row per file. Loading the same file again only touches it if something changed.
    stamp = datetime.now(timezone.utc).strftime(UTC_FORMAT)
    logged = con.execute("SELECT load_id, rows_read FROM load_log WHERE source_file = ?", (path.name,)).fetchone()
    if logged is None:
        con.execute("INSERT INTO load_log (source_file, target_table, loaded_at_utc, rows_read, loaded_by) "
                    "VALUES (?, ?, ?, ?, ?)", (path.name, table, stamp, len(raw), who))
    elif new or changed or logged[1] != len(raw):
        con.execute("UPDATE load_log SET loaded_at_utc = ?, rows_read = ?, loaded_by = ? WHERE load_id = ?",
                    (stamp, len(raw), who, logged[0]))
    print(f"  {path.name}: {len(raw):,} rows read, {new:,} new, {changed:,} updated in {table}")


def add_reference_rows(con):
    con.executemany("INSERT OR IGNORE INTO interface_alias VALUES (?, ?, ?)", NEW_ROUTES)
    con.executemany("INSERT OR IGNORE INTO job VALUES (?, ?, ?, ?)", NEW_JOBS)
    con.executemany("INSERT OR IGNORE INTO host VALUES (?, ?, ?, ?)", NEW_HOSTS)


# ---------------------------------------------------------------- Carolyn's list

def list_version(path):
    m = re.search(r"_v(\d+)$", path.stem)
    return int(m.group(1)) if m else 0


def load_requirements(con, folder, given):
    if given:
        if not given.exists():
            raise Stop(f"{given} is not there.")
        path = given
    else:
        found = sorted(folder.glob("laurel_gap_requirements_v*.xlsx"), key=list_version)
        path = found[-1] if found else None
    con.execute(REQUIREMENT_TABLE)
    loaded = con.execute("SELECT max(list_version) FROM requirement").fetchone()[0]
    if path is None:
        if loaded is None:
            raise Stop("The requirements list isn't in the database yet. Put laurel_gap_requirements_v3.xlsx "
                       "next to the extracts or point --requirements at it.")
        return
    version = list_version(path)
    if not given and loaded is not None and version < loaded:
        return

    ws = load_workbook(path, data_only=True)["Requirements"]
    rows = list(ws.iter_rows(values_only=True))
    top = next((i for i, r in enumerate(rows) if r[0] == "Req ID"), None)
    if top is None:
        raise Stop(f"{path.name}: no 'Req ID' heading on the Requirements sheet.")
    interfaces = dict(con.execute("SELECT name, interface_id FROM interface"))
    hosts = {r[0] for r in con.execute("SELECT host_name FROM host")}
    out = []
    for r in rows[top + 1:]:
        if not r[0]:
            continue
        q = dict(zip(rows[top], r))
        target_of, measure = q["Applies to"], q["Measure"]
        if target_of not in interfaces and target_of not in hosts and target_of != "Nightly stream":
            raise Stop(f"{path.name}: {q['Req ID']} applies to {target_of!r}, which isn't an interface or server.")
        extra, growth, depth, finish = q["Growth factor / limit / time"], None, None, None
        if isinstance(extra, (time, datetime)):
            finish = extra.strftime("%H:%M")
        elif isinstance(extra, str):
            finish = extra.strip().zfill(5)
        elif measure == "Hours with a backed-up queue":
            depth = extra
        else:
            growth = extra
        out.append((q["Req ID"], len(out) + 1, q["Area"], target_of, interfaces.get(target_of),
                    target_of if target_of in hosts else None, measure, q["How it is measured"],
                    growth, depth, finish, q["Must be"], q["Target"], q["Unit"], q["Owner"], version))
    before = con.execute("SELECT * FROM requirement ORDER BY list_order").fetchall()
    if before != out:
        con.execute("DELETE FROM requirement")
        con.executemany(f"INSERT INTO requirement VALUES ({', '.join('?' * 16)})", out)
    print(f"  {path.name}: {len(out)} requirements{'' if before != out else ', no change'}")


# ---------------------------------------------------------------- the workbook

DATE_TIME, DATE, WHOLE = "yyyy-mm-dd hh:mm", "yyyy-mm-dd", "#,##0"
# tab -> (title after the month, first unfrozen cell, {column: (width, number format)})
TABS = {
    "Interfaces": ("interfaces (local calendar month, hours in Eastern)", "C4", {
        "ID": (8, None), "Interface": (24, None), "Unit": (15, None), "Hours with traffic": (10, WHOLE),
        "Records": (13, WHOLE), "Peak hour records": (12, WHOLE), "Peak hour starts": (17, DATE_TIME),
        "p95 hour records": (12, WHOLE), "Rated records/hr": (12, WHOLE), "Peak % of rated": (10, "0.0%"),
        "Errors": (9, WHOLE), "Error rate": (10, "0.000%"), "Max queue depth": (10, WHOLE)}),
    "Batch": ("batch jobs (by ops day)", "C4", {
        "Job": (11, None), "Description": (30, None), "Stage": (10, None), "In stream": (8, None),
        "Ops days run": (9, WHOLE), "Attempts": (9, WHOLE), "Failed or cancelled attempts": (12, WHOLE),
        "First-attempt success": (11, "0.0%"), "Median elapsed (min)": (11, "0.0"),
        "Max elapsed (min)": (11, "0.0"), "Latest finish": (17, DATE_TIME),
        "Ops day of latest finish": (13, DATE)}),
    "Stream": ("nightly stream by ops day", "B4", {
        "Ops day": (12, DATE), "Day": (6, None), "Order lines at cutoff": (12, WHOLE),
        "Stream start": (17, DATE_TIME), "Waves complete": (17, DATE_TIME), "Labels complete": (17, DATE_TIME),
        "Load plan complete": (17, DATE_TIME), "Stream end": (17, DATE_TIME), "Window (min)": (10, "0.0")}),
    "Hosts": ("hosts (local calendar month)", "C4", {
        "Host": (12, None), "Role": (30, None), "Hours sampled": (9, WHOLE), "p95 CPU % all hours": (10, "0.0"),
        "p95 CPU % peak window": (11, "0.0"), "Max hourly CPU %": (10, "0.0"),
        "Max memory % of installed": (12, "0.0%"), "Disk allocated GB, month end": (13, WHOLE),
        "Disk used GB, month end": (12, "#,##0.0"), "Growth since prior month end GB": (14, "#,##0.0"),
        "Disk % used, month end": (11, "0.0%")}),
}
REQUIREMENT_WIDTHS = {
    "Req ID": 8, "Area": 14, "Applies to": 22, "Measure": 33, "Growth factor / limit / time": 13, "Unit": 9,
    "Two months before": 11, "Month before": 11, "This month": 11, "Must be": 9, "Target": 9, "Margin": 11,
    "Met or not met": 11, "Owner": 10}
HEAD_FONT, HEAD_FILL = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F4E5F")


def read_queries():
    path = HERE / "sysdata_queries.sql"
    if not path.exists():
        raise Stop(f"{path} is missing. It has to sit next to this script.")
    parts = re.split(r"(?m)^-- name: *(\w+) *$", path.read_text(encoding="utf-8"))
    return dict(zip(parts[1::2], parts[2::2]))


def run_query(con, sql, month):
    cur = con.execute(sql, {"month": month})
    return [d[0] for d in cur.description], cur.fetchall()


def as_excel(value, head, fmt):
    if value is None:
        return None
    if fmt in (DATE, DATE_TIME):
        return datetime.fromisoformat(value)
    if head.endswith("(min)"):
        return round(value, 1)
    return value


def new_sheet(wb, name, title, headers, widths, freeze):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name="Calibri", size=12, bold=True)
    for c, (head, width) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(3, c, head)
        cell.font, cell.fill = HEAD_FONT, HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(c)].width = width
    ws.row_dimensions[3].height = 48
    ws.freeze_panes = freeze
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "3:3"
    return ws


def requirement_format(unit, target):
    if unit == "%":
        return "0.000%" if target < 0.01 else "0.0%"
    return {"ratio": "0.00", "minutes": "0.0", "CPU %": "0.0"}.get(unit, "General")


def requirements_tab(wb, con, sql, month, title):
    heads, rows = run_query(con, sql, month)
    col = {h: i for i, h in enumerate(heads)}
    months = {"Two months before": add_months(month, -2), "Month before": add_months(month, -1), "This month": month}
    # leave out a month that was never loaded (before November 2025)
    drop = {h for h in months if h != "This month" and all(r[col[h]] is None for r in rows)}
    shown = [h for h in heads if h not in drop]
    short = month_start(month).strftime("%B")
    labels = {**{h: month_name(m) for h, m in months.items()},
              "Margin": f"{short} margin", "Met or not met": f"{short}: met or not met"}
    ws = new_sheet(wb, "Requirements", title, [labels.get(h, h) for h in shown],
                   [REQUIREMENT_WIDTHS[h] for h in shown], "C4")
    version = con.execute("SELECT max(list_version) FROM requirement").fetchone()[0]
    note = (f"Requirements list version {version}. Margin is in the unit of the measure (percentage points for %): "
            "positive = clears the target, negative = short.")
    if "2025-11" in {m for h, m in months.items() if h not in drop}:
        note += " November 2025 data starts on the 3rd."
    ws["A2"] = note
    for n, row in enumerate(rows, 4):
        fmt = requirement_format(row[col["Unit"]], row[col["Target"]])
        signed = f"+{fmt};-{fmt};{fmt}" if fmt != "General" else fmt
        for c, h in enumerate(shown, 1):
            cell = ws.cell(n, c, row[col[h]])
            if h in months or h == "Target":
                cell.number_format = fmt
            elif h == "Margin":
                cell.number_format = signed
            elif h == "Growth factor / limit / time":
                cell.alignment = Alignment(horizontal="right")
                cell.number_format = WHOLE if isinstance(cell.value, int) else "0.00"
            elif h in ("Unit", "Must be", "Met or not met", "Owner"):
                cell.alignment = Alignment(horizontal="left", indent=1)
            if h == "Met or not met" and cell.value != "Met":
                cell.font = Font(name="Calibri", bold=True, color="9C0006")
    missing = [r[0] for r in rows if r[col["This month"]] is None]
    if missing:
        print(f"  NOTE: no {month_name(month)} value for {', '.join(missing)}. Check the wording in the "
              "Measure column against the requirements query.")


def write_pull(con, month, out_dir):
    for prefix in EXTRACTS:
        name = f"{prefix}_{month.replace('-', '')}.csv"
        if not con.execute("SELECT 1 FROM load_log WHERE source_file = ?", (name,)).fetchone():
            raise Stop(f"{name} hasn't been loaded, so there is no {month_name(month)} to pull.")
    queries = read_queries()
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.title = f"sysdata pull {month}"
    wb.properties.creator = None
    lead = f"Henry Fork Wholesale Grocers - sysdata pull - {month_name(month)} - "
    for tab, (title, freeze, columns) in TABS.items():
        heads, rows = run_query(con, queries[tab.lower()], month)
        ws = new_sheet(wb, tab, lead + title, heads, [columns[h][0] for h in heads], freeze)
        formats = [columns[h][1] for h in heads]
        for n, row in enumerate(rows, 4):
            for c, (value, head, fmt) in enumerate(zip(row, heads, formats), 1):
                cell = ws.cell(n, c, as_excel(value, head, fmt))
                if fmt:
                    cell.number_format = fmt
    if con.execute("SELECT 1 FROM sqlite_master WHERE name = 'requirement'").fetchone():
        requirements_tab(wb, con, queries["requirements"], month, lead + "Laurel Gap requirements")
    path = out_dir / f"sysdata_pull_{month}.xlsx"
    try:
        wb.save(path)
    except PermissionError:
        raise Stop(f"Can't write {path}. Is it open in Excel? Close it and run again with --pull-only.")
    print(f"  wrote {path}")


# ----------------------------------------------------------------

def main():
    p = argparse.ArgumentParser(description="Load a month of sysdata extracts and write the monthly pull.")
    p.add_argument("month", help="month to load, e.g. 2026-02")
    p.add_argument("--extracts", type=Path, default=HERE, help="folder with the CSVs (default: next to this script)")
    p.add_argument("--db", type=Path, default=HERE / "sysdata.db", help="default: sysdata.db next to this script")
    p.add_argument("--out", type=Path, default=HERE, help="folder for the workbook (default: next to this script)")
    p.add_argument("--requirements", type=Path, help="requirements list to load (.xlsx)")
    p.add_argument("--by", default=None, help="name for load_log (default: your login)")
    p.add_argument("--pull-only", action="store_true", help="write the workbook only; change no data")
    a = p.parse_args()
    if not re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])", a.month):
        p.error("month should look like 2026-02")
    if not a.db.exists():
        sys.exit(f"STOPPED: {a.db} is not there.")

    con = sqlite3.connect(a.db)
    try:
        if not a.pull_only:
            print(f"Loading {month_name(a.month)} into {a.db}")
            con.execute("PRAGMA foreign_keys = ON")
            with con:                      # all or nothing
                con.execute("BEGIN IMMEDIATE")
                add_reference_rows(con)
                for prefix in EXTRACTS:
                    load_extract(con, prefix, a.month, a.extracts, a.by or getpass.getuser())
                load_requirements(con, a.extracts, a.requirements)
        print(f"Writing the {month_name(a.month)} pull")
        write_pull(con, a.month, a.out)
    except (Stop, sqlite3.Error) as e:
        sys.exit(f"STOPPED: {e}")
    finally:
        con.close()


if __name__ == "__main__":
    main()
