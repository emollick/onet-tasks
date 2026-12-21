"""Loads the inputs folder into capability.sqlite. Needs openpyxl and PyYAML."""
import csv
import hashlib
import pathlib
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import openpyxl
import yaml

EASTERN = ZoneInfo("America/New_York")
FMT = "%Y-%m-%d %H:%M:%S"


def utc_from_z(s):                           # 2025-09-07T15:06:27Z
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").strftime(FMT)


def utc_from_local(s):                       # server local time, Eastern
    if not s:
        return None
    t = datetime.strptime(s, FMT)
    a, b = (t.replace(tzinfo=EASTERN, fold=k).astimezone(timezone.utc) for k in (0, 1))
    if a != b:
        raise SystemExit(f"{s} falls in the hour the clocks change and could be either of two times")
    return a.strftime(FMT)


def put(con, table, rows):
    rows = list(rows)
    con.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    return len(rows)


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def flatten(d, prefix=""):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from flatten(v, prefix + k + ".")
        else:
            yield prefix + k, ",".join(map(str, v)) if isinstance(v, list) else str(v)


def load_exports(con, src):
    """Our own exports. Returns {file: (table, rows)}."""
    n = {}
    hours = []                               # one row per stretch between clock changes
    t = datetime(2014, 1, 1, tzinfo=timezone.utc)
    while t.year < 2031:
        off = int(t.astimezone(EASTERN).utcoffset().total_seconds() // 3600)
        if not hours or hours[-1][1] != off:
            hours.append((t.strftime(FMT), off))
        t += timedelta(hours=1)
    put(con, "utc_offset", [(a, hours[i + 1][0] if i + 1 < len(hours) else "9999", o)
                            for i, (a, o) in enumerate(hours)])

    farms = read(src / "farms.csv")
    n["farms.csv"] = ("farm", put(con, "farm", [
        (r["farm_id"], r["farm_name"], r["county"], r["premises_id"].strip().upper(), r["type"],
         r["status"], r["enrolled_on"]) for r in farms]))
    put(con, "farm_contact", [(r["farm_id"], k, r[f"contact_{k}"], r[f"phone_{k}"])
                              for r in farms for k in (1, 2, 3) if r[f"phone_{k}"]])
    n["houses.csv"] = ("house", put(con, "house", [tuple(r.values()) for r in read(src / "houses.csv")]))

    seen, rows = set(), []
    for r in sorted(read(src / "alarm_log.csv"), key=lambda r: (r["received_at"], int(r["log_id"]))):
        key = (r["controller_id"], r["boot"], r["seq"])
        dead = r["raised_at"].startswith("2000-01-01")
        rows.append((int(r["log_id"]), utc_from_z(r["received_at"]), r["controller_id"], int(r["boot"]),
                     int(r["seq"]), r["msg"], r["kind"], None if dead else utc_from_z(r["raised_at"]),
                     r["raised_at"], int(r["incident_id"]) if r["incident_id"] else None, int(key in seen)))
        seen.add(key)
    n["alarm_log.csv"] = ("alarm_message", put(con, "alarm_message", rows))

    n["dial_attempts.csv"] = ("dial_attempt", put(con, "dial_attempt", [
        (r["call_ref"], int(r["incident_id"]), r["farm_id"], int(r["contact_no"]), int(r["pass_no"]), r["phone"],
         utc_from_local(r["queued_at"]), utc_from_local(r["started_at"]), r["outcome"],
         utc_from_local(r["ack_at"]), r["queued_at"], r["started_at"], r["ack_at"] or None)
        for r in read(src / "dial_attempts.csv")]))
    n["trunk_cdr.csv"] = ("trunk_call", put(con, "trunk_call", [
        (int(r["cdr_id"]), r["trunk_group"], r["client_ref"] or None, r["from_number"], r["to_number"],
         r["invite_utc"], r["ring_utc"] or None, r["answer_utc"] or None, r["end_utc"],
         int(r["sip_code"]), int(r["bill_sec"])) for r in read(src / "trunk_cdr.csv")]))
    for p in sorted(src.glob("loadtest_*.csv")):
        n[p.name] = ("loadtest_call", put(con, "loadtest_call", [tuple(r.values()) for r in read(p)]))

    n["dispatcher.yaml"] = ("setting", put(con, "setting",
                            flatten(yaml.safe_load((src / "dispatcher.yaml").read_text()))))
    notes, head = [], None
    for line in (src / "CHANGELOG.md").read_text().splitlines():
        m = re.match(r"## (r\d+) - (\S+) \((.+)\)", line)
        if m:
            head = m.groups()
        elif head and line.startswith("- "):
            notes.append(list(head) + [line[2:].strip()])
        elif head and line.startswith("  ") and line.strip():
            notes[-1][3] += " " + line.strip()
    n["CHANGELOG.md"] = ("release_note", put(con, "release_note", notes))
    return n


def load_prospect(con, customer, path):
    """A grower list in the Harpers Ford layout. For another customer's layout, change the column
    names here; the tables take any customer."""
    book = openpyxl.load_workbook(path, data_only=True, read_only=True)

    def rows(sheet, first):
        head = None
        for r in book[sheet].iter_rows(values_only=True):
            if head is None:
                head = r if r and r[0] == first else None
            elif r[0] is not None:
                yield dict(zip(head, r))

    txt = lambda v: str(v).strip() if v is not None and str(v).strip() else None
    ours = dict(con.execute("SELECT premises_id, farm_id FROM farm"))
    farms = list(rows("Farms", "HFP farm no."))
    put(con, "prospect_farm", [
        (customer, r["HFP farm no."], txt(r["Farm name"]), txt(r["County"]), txt(r["Complex"]),
         txt(r["Premises ID"]).upper(), r["Houses"], ours.get(txt(r["Premises ID"]).upper())) for r in farms])
    put(con, "prospect_contact", [
        (customer, r["HFP farm no."], k, txt(r[f"{o} call"]), txt(r[f"{o} call phone"]))
        for r in farms for k, o in ((1, "1st"), (2, "2nd"), (3, "3rd")) if txt(r[f"{o} call phone"])])
    put(con, "prospect_house", [
        (customer, r["HFP farm no."], r["House"], txt(r["Width x length (ft)"]), txt(r["Controller"]),
         {"Cellular": "cell", "Wired": "wired"}[r["Connection"]], r["Power-fail delay (sec)"],
         r["Temp/vent delay (sec)"], r["Check-in interval (min)"]) for r in rows("Houses", "HFP farm no.")])
    put(con, "prospect_note", [(customer, r[0]) for r in book["Notes"].iter_rows(values_only=True) if r[0]])
    return {path.name: ("prospect_farm", len(farms))}


def load_files(con, src, loaded):
    for p in sorted(src.iterdir()):
        if p.is_file():
            table, rows = loaded.get(p.name, (None, None))     # read by a person, not loaded
            con.execute("INSERT INTO source_file VALUES (?,?,?,?)",
                        (p.name, hashlib.sha256(p.read_bytes()).hexdigest(), table, rows))
