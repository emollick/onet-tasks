#!/usr/bin/env python3
"""
Build one clean table of reactive refrigeration work orders from the MaintLog and
StoreServe exports, plus the cleaning log that goes with it.

    python build_refrig_work_orders.py --input-dir inputs --output-dir output

Reads   maintlog_wo_export.csv, storeserve_visit_export.csv, refrig_asset_register.xlsx,
        store_list.csv, wo_table_layout.xlsx  (from --input-dir)
Writes  refrig_work_orders_clean.csv, cleaning_log.xlsx  (to --output-dir)

Needs Python 3.9+, pandas and openpyxl.

Running another region
  - Put that region's files, with the same names, in a new input folder.
  - Priority, status, problem codes and vendor IDs are read from wo_table_layout.xlsx.
    Vendor *spellings* are in VENDOR_SPELLINGS below.
  - The run STOPS on a status or store number it does not know, because either would change
    which rows are kept. It only WARNS on an unknown vendor spelling, priority or problem
    code: the field is left blank, and new vendor spellings show as NOT MAPPED in the log.
  - STORE_TZ is Eastern. Change it for stores in another time zone.
"""
import argparse
import re
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------- settings
STORE_TZ = "America/New_York"
FIRST_DAY, LAST_DAY = "2023-01-01", "2025-12-31"      # opened date, inclusive, local time
TRAINING_STORE = "9999"
MAX_HOURS_PER_VISIT = 24
PHONE_IN_HOURS = 24
LB_PER = {"LB": 1.0, "KG": 2.2046226218, "OZ": 1 / 16}

# MaintLog vendor spellings. Compared in capitals with punctuation removed, so
# "Tri-Borough Mechanical LLC" and "TRI BOROUGH MECHANICAL, LLC" are the same entry.
VENDOR_SPELLINGS = {
    "V-100": ["INHOUSE", "IN HOUSE", "IN HOUSE TECH", "BRANNOCK MAINT"],
    "V-112": ["MONONGAHELA REFRIGERATION SERVICES INC", "MONONGAHELA REFRIGERATION",
              "MONONGAHELA REFRIDGERATION", "MONONGAHELA REFRIG SVCS", "MON REFRIG",
              "MON REFRIGERATION"],
    "V-118": ["BELTZ COMMERCIAL REFRIGERATION", "BELTZ COMMERCIAL REFRIG",
              "BELTZ COMM REFRIG", "BELTZ", "BELTS REFRIGERATION"],
    "V-123": ["TRI BOROUGH MECHANICAL LLC", "TRI BOROUGH MECHANICAL", "TRI BOROUGH MECH",
              "TRI BORO MECH", "TRIBORO MECHANICAL"],
    "V-131": ["LAUREL RIDGE COOLING CO", "LAUREL RIDGE COOLING", "LAUREL RDG COOLING CO",
              "LAUREL RIDGE"],
    "V-137": ["STEELTON HEATING AIR", "STEELTON HTG AIR", "STEELTON HEATING", "STEELTON"],
    "V-140": ["CHARTIERS VALLEY REFRIGERATION ICE", "CHARTIERS VALLEY REF ICE",
              "CHARTIERS VALLEY REFRIG", "CHARTIERS VLY REFRIGERATION",
              "CHARTIERS REFRIGERATION", "CV REFRIG ICE"],
    "V-152": ["YOUGH MECHANICAL CONTRACTORS", "YOUGH MECHANICAL CONTR", "YOUGH MECHANICAL",
              "YOUGH MECH"],
}

COLUMNS = ["wo_id", "source_system", "legacy_wo_no", "store_no", "asset_id", "asset_type",
           "asset_tag_raw", "status", "priority", "problem_code", "vendor_id", "opened_at",
           "arrived_at", "completed_at", "hours_to_arrive", "hours_to_complete", "visits",
           "labor_hours", "labor_cost", "parts_cost", "total_cost", "refrigerant_added_lb",
           "description", "dq_flags"]
DROP_REASONS = ["Repeated rows", "Training tickets", "Other trades", "Planned maintenance",
                "Never real work", "Carried-over originals", "Outside the window"]
FLAGS = ["ASSET_FROM_TEXT", "ASSET_UNKNOWN", "ASSET_MISSING", "PHONE_IN", "TIME_CONFLICT",
         "HOURS_BAD", "REFRIG_OVER_CHARGE"]

warnings_seen = []


def warn(msg):
    warnings_seen.append(msg)
    print("WARNING:", msg, file=sys.stderr)


# ---------------------------------------------------------------- reading
def read_csv_text(path, encoding):
    """Everything as text, so leading zeros, 'N/A' and blanks survive as exported."""
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding=encoding)


def read_codes(path):
    """Codes sheet -> {(field, system): {raw code in capitals: clean value}}."""
    maps = {}
    sheet = pd.read_excel(path, sheet_name="Codes", dtype=str, keep_default_na=False)
    for _, row in sheet.iterrows():
        clean = "(drop)" if row["Clean value"].startswith("(drop") else row["Clean value"]
        for system in ("MaintLog", "StoreServe"):
            if not row[system]:
                continue
            for code in row[system].split(","):
                code = code.strip().upper()
                maps.setdefault((row["Field"], system), {})[
                    "" if code == "(BLANK)" else code] = clean
    return maps


def read_stores(path):
    """{any store number, 4 digits: current store number}, {current number: store name}."""
    s = read_csv_text(path, "utf-8-sig")
    current = s["store_no"].str.zfill(4)
    lookup = dict(zip(current, current))
    for new, old in zip(current, s["former_store_no"]):
        if old:
            old = old.zfill(4)
            if old in lookup:
                sys.exit(f"STOP: former store number {old} is also in use as a store number")
            lookup[old] = new
    return lookup, dict(zip(current, s["store_name"]))


# ---------------------------------------------------------------- field parsers
def parse_maintlog_time(col):
    """Store local time in either of the two MaintLog formats. 1/1/1900 means never filled in."""
    t = pd.to_datetime(col, format="%m/%d/%Y %I:%M %p", errors="coerce")
    t = t.fillna(pd.to_datetime(col, format="%Y-%m-%d %H:%M", errors="coerce"))
    bad = t.isna() & (col.str.strip() != "")
    if bad.any():
        sys.exit(f"STOP: {bad.sum()} MaintLog times in {col.name} not understood, "
                 f"e.g. {col[bad].iloc[0]!r}")
    t = t.where(t.dt.year > 1900)
    # Clock changes: take the first pass through a repeated hour, move a skipped hour forward.
    return t.dt.tz_localize(STORE_TZ, ambiguous=[True] * len(t), nonexistent="shift_forward")


def parse_utc(col):
    t = pd.to_datetime(col.where(col != ""), format="%Y-%m-%dT%H:%M:%SZ", utc=True)
    return t.dt.tz_convert(STORE_TZ)


def parse_money(text):
    """'$1,204.50' -> 1204.5, '(85.00)' or '-85.00' -> -85, blank -> None."""
    t = text.strip().replace("$", "").replace(",", "")
    if not t:
        return None
    return -float(t[1:-1]) if t.startswith("(") and t.endswith(")") else float(t)


def parse_hours(text):
    """'1.75' or '1:45' -> 1.75, blank -> None."""
    t = text.strip()
    if not t:
        return None
    if ":" in t:
        h, m = t.split(":")
        return int(h) + int(m) / 60
    return float(t)


def parse_refrigerant(text):
    """Free text -> pounds. No unit = pounds. Blank = not recorded.
    '0', 'none' and 'N/A' were all typed in by someone, so they count as none added."""
    t = text.strip().lower()
    if not t:
        return None
    if t in ("none", "n/a", "na"):
        return 0.0
    num = r"(\d+(?:\.\d+)?)"
    if m := re.fullmatch(num + r"\s*(?:lbs?\.?|#)?", t):                        # 20, 20 lb, 20#
        return float(m[1])
    if m := re.fullmatch(num + r"\s*oz\.?", t):                                # 12 oz
        return float(m[1]) / 16
    if m := re.fullmatch(num + r"\s*(?:lbs?\.?|#)\s*" + num + r"\s*oz\.?", t):  # 3 lb 8 oz
        return float(m[1]) + float(m[2]) / 16
    sys.exit(f"STOP: refrigerant amount not understood: {text!r}")


def vendor_key(text):
    return " ".join(re.sub(r"[^A-Z0-9 ]", " ", text.upper()).split())


def one_line(text):
    return " ".join(text.split())


def sum_all(values):
    """Total over visits, or None if there are no visits or any visit is missing its value."""
    values = list(values)
    return None if not values or any(pd.isna(v) for v in values) else float(sum(values))


# ---------------------------------------------------------------- load each system
# Both loaders return one row per raw unit (MaintLog row / StoreServe work order), same columns,
# with a 'drop' column holding the first drop reason that fits.
def first_reason(df, tests):
    reason = pd.Series("", index=df.index)
    for name, hit in tests:
        reason[(reason == "") & hit] = name
    return reason


def check_status(raw_status, status_map, system):
    unknown = sorted(set(raw_status) - set(status_map))
    if unknown:
        sys.exit(f"STOP: {system} status not in the Codes sheet: {unknown}")


def outside_window(opened):
    day = opened.dt.strftime("%Y-%m-%d")
    return (day < FIRST_DAY) | (day > LAST_DAY)


def load_maintlog(path, codes):
    raw = read_csv_text(path, "cp1252")
    up = lambda c: raw[c].str.strip().str.upper()
    status_map = {**codes["status", "MaintLog"]}
    check_status(up("STATUS"), status_map, "MaintLog")

    repeated = raw.duplicated()
    again = raw[~repeated]["WO_NUM"].duplicated()
    if again.any():
        sys.exit(f"STOP: {again.sum()} MaintLog numbers appear on rows that are not identical")

    visits = raw["TRIPS"].replace("", "0").astype(int)
    df = pd.DataFrame({
        "wo_id": "ML-" + raw["WO_NUM"], "source_system": "MAINTLOG", "legacy_wo_no": "",
        "wo_num": raw["WO_NUM"], "store_raw": raw["STORE"].str.strip().str.zfill(4),
        "asset_tag_raw": raw["EQUIP_TAG"], "status_raw": up("STATUS"),
        "priority_raw": up("PRI"), "problem_raw": up("PROB_CD"),
        "vendor_raw": raw["VENDOR"],
        "opened": parse_maintlog_time(raw["OPENED"]),
        "arrived": parse_maintlog_time(raw["ARRIVED"]),
        "completed": parse_maintlog_time(raw["COMPLETED"]),
        "visits": visits,
        "labor_hours": raw["LABOR_HRS"].map(parse_hours),
        "labor_cost": raw["LABOR_AMT"].map(parse_money),
        "parts_cost": raw["PARTS_AMT"].map(parse_money),
        "refrigerant": raw["REFRIG_ADDED"].map(parse_refrigerant),
        "refrigerant_raw": raw["REFRIG_ADDED"],
        "description": raw["DESCR"].map(one_line),
    })
    df["hours_bad"] = df["labor_hours"] > MAX_HOURS_PER_VISIT * visits.clip(lower=1)
    df["drop"] = first_reason(df, [
        ("Repeated rows", repeated),
        ("Training tickets", df["store_raw"] == TRAINING_STORE),
        ("Other trades", up("TRADE") != "REFR"),
        ("Planned maintenance", up("WO_TYPE") == "PM"),
        ("Never real work", df["status_raw"].isin(["VOID", "CANC", "DUP"])),
        ("Carried-over originals", df["status_raw"] == "XFER"),
        ("Outside the window", outside_window(df["opened"])),
    ])
    return df


def load_storeserve(path, codes, maintlog):
    raw = read_csv_text(path, "utf-8-sig")
    key = "Work Order #"
    check_status(raw["Status"].str.upper(), codes["status", "StoreServe"], "StoreServe")

    ticket_cols = ["Legacy Ref", "Store", "Trade", "Type", "Priority", "Category", "Asset Tag",
                   "Description", "Status", "Created (UTC)", "Completed (UTC)", "Provider ID"]
    varies = (raw.groupby(key)[ticket_cols].nunique() > 1).any(axis=1)
    if varies.any() or raw.duplicated([key, "Visit #"]).any():
        sys.exit("STOP: StoreServe ticket columns differ between visits, or a visit is repeated")

    # Visit level -> one row per ticket. A ticket with no visit yet has one row, Visit # blank.
    v = raw[raw["Visit #"] != ""].copy()
    v["check_in"] = parse_utc(v["Check In (UTC)"])
    v["minutes"] = pd.to_numeric(v["Labor Minutes"])
    v["labor"] = v["Labor Cost"].map(parse_money)
    v["parts"] = v["Parts Cost"].map(parse_money)
    unit = v["Refrigerant UOM"].str.strip().str.upper()
    qty = pd.to_numeric(v["Refrigerant Qty"])
    if (qty.notna() & ~unit.isin(LB_PER)).any():
        sys.exit("STOP: StoreServe refrigerant unit not understood")
    v["lb"] = (qty * unit.map(LB_PER)).fillna(0.0)        # blank on a visit = none added
    g = v.groupby(key)
    per_ticket = pd.DataFrame({
        "visits": g.size(), "arrived": g["check_in"].min(),
        "labor_hours": g["minutes"].agg(sum_all) / 60,
        "labor_cost": g["labor"].agg(sum_all), "parts_cost": g["parts"].agg(sum_all),
        "refrigerant": g["lb"].sum(),
        "hours_bad": g["minutes"].agg(sum_all) / 60 > MAX_HOURS_PER_VISIT * g.size(),
    })

    t = raw.drop_duplicates(key).set_index(key, drop=False).join(per_ticket)
    t.index.name = None
    # Carried-over tickets show the load time as created; the real one is in MaintLog.
    ml = maintlog[maintlog["drop"] != "Repeated rows"].set_index("wo_num")
    legacy = t["Legacy Ref"]
    lost = legacy[(legacy != "") & ~legacy.isin(ml.index)]
    if len(lost):
        sys.exit(f"STOP: Legacy Ref not found in MaintLog: {list(lost)[:10]}")
    opened = parse_utc(t["Created (UTC)"])
    carried = legacy != ""
    opened[carried] = legacy[carried].map(ml["opened"])
    xfer = set(ml.index[ml["status_raw"] == "XFER"])
    if xfer != set(legacy[carried]):
        warn(f"{len(xfer ^ set(legacy[carried]))} MaintLog XFER tickets and StoreServe "
             f"Legacy Refs do not pair up")

    df = pd.DataFrame({
        "wo_id": "SS-" + t[key], "source_system": "STORESERVE", "legacy_wo_no": legacy,
        "wo_num": t[key], "store_raw": t["Store"].str.strip().str.zfill(4),
        "asset_tag_raw": t["Asset Tag"], "status_raw": t["Status"].str.upper(),
        "priority_raw": t["Priority"].str.upper(), "problem_raw": t["Category"].str.upper(),
        "vendor_raw": t["Provider ID"],
        "opened": opened, "arrived": t["arrived"], "completed": parse_utc(t["Completed (UTC)"]),
        "visits": t["visits"].fillna(0).astype(int),
        "labor_hours": t["labor_hours"], "labor_cost": t["labor_cost"],
        "parts_cost": t["parts_cost"], "refrigerant": t["refrigerant"],
        "refrigerant_raw": "", "description": t["Description"].map(one_line),
        "hours_bad": t["hours_bad"].fillna(False).astype(bool),
    })
    df["drop"] = first_reason(df, [
        ("Training tickets", df["store_raw"] == TRAINING_STORE),
        ("Other trades", t["Trade"] != "Refrigeration"),
        ("Planned maintenance", t["Type"] == "Planned"),
        ("Never real work", df["status_raw"] == "CANCELLED"),
        ("Outside the window", outside_window(df["opened"])),
    ])
    return df.reset_index(drop=True), len(raw)


# ---------------------------------------------------------------- assets
class AssetFinder:
    """Reads tags such as 0104-RK-03, O104 rk 3, 104-RK-3, RK03 or '0104-WC-01 (deli)'."""

    def __init__(self, register, store_lookup):
        self.type_of = dict(zip(register["asset_id"], register["type_code"]))
        self.stores = store_lookup
        codes = "|".join(sorted(register["type_code"].unique()))
        core = rf"(?:([O\d]\d{{1,3}})[\s_-]?)?({codes})[\s_-]?(\d{{1,2}})"
        self.whole = re.compile(rf"#?{core}\s*(?:\(.*\))?")
        self.inside = re.compile(rf"(?<![A-Z0-9-]){core}(?![A-Z0-9])")

    def _build(self, m, store):
        prefix = (m[1] or store).replace("O", "0").zfill(4)
        return f"{self.stores.get(prefix, prefix)}-{m[2]}-{int(m[3]):02d}"

    def find(self, tag, description, store):
        """-> asset_id, tag as read, flag"""
        m = self.whole.fullmatch(tag.strip().upper())
        if m:
            found, flag = self._build(m, store), ""
        else:
            in_text = {self._build(m, store) for m in self.inside.finditer(description.upper())}
            if not in_text:
                return "", "", "ASSET_MISSING"
            if len(in_text) > 1:
                # More than one machine named: do not choose between them.
                return "", ", ".join(sorted(in_text)), "ASSET_UNKNOWN"
            found, flag = in_text.pop(), "ASSET_FROM_TEXT"
        if found in self.type_of and found[:4] == store:
            return found, found, flag
        return "", found, "ASSET_UNKNOWN"


# ---------------------------------------------------------------- shared cleaning
def map_code(series, mapping, label):
    out = series.map(mapping)
    if out.isna().any():
        warn(f"{label} not in the Codes sheet, left blank: {sorted(set(series[out.isna()]))}")
    return out


def hours_between(start, end):
    return ((end - start).dt.total_seconds() / 3600 + 1e-9).round(2)      # exact halves round up


def clean(rows, codes, store_lookup, finder, charge, vendor_ids):
    df = rows.copy()
    unknown = sorted(set(df["store_raw"]) - set(store_lookup))
    if unknown:
        sys.exit(f"STOP: store numbers not in store_list.csv: {unknown}")
    df["store_no"] = df["store_raw"].map(store_lookup)

    for field, raw in (("status", "status_raw"), ("priority", "priority_raw"),
                       ("problem_code", "problem_raw")):
        mapping = {k: v for s in ("MaintLog", "StoreServe") for k, v in codes[field, s].items()}
        df[field] = map_code(df[raw], mapping, field)
    df["vendor_id"] = df["vendor_raw"].map(lambda x: vendor_ids(x) or "")

    hits = [finder.find(*x) for x in zip(df["asset_tag_raw"], df["description"], df["store_no"])]
    df[["asset_id", "tag_as_read", "asset_flag"]] = pd.DataFrame(hits, index=df.index)
    df["asset_type"] = df["asset_id"].map(finder.type_of).fillna("")

    # Times. Comparisons against a missing time are False, so missing is never a conflict.
    early = (df["opened"] - df["arrived"]).dt.total_seconds() / 3600
    too_early = early > PHONE_IN_HOURS
    phone_in = (early > 0) & ~too_early
    done_early = ((df["completed"] < df["arrived"])
                  | ((df["completed"] < df["opened"]) & ~phone_in))
    df["arrived"] = df["arrived"].mask(too_early)
    df["completed"] = df["completed"].mask(done_early | (df["status"] == "OPEN"))
    df["hours_to_arrive"] = hours_between(df["opened"], df["arrived"]).mask(phone_in, 0.0)
    df["hours_to_complete"] = hours_between(df["opened"], df["completed"])

    df["labor_hours"] = df["labor_hours"].mask(df["hours_bad"])
    for c in ("labor_hours", "labor_cost", "parts_cost", "refrigerant"):
        df[c] = df[c].round(2)
    df["total_cost"] = (df["labor_cost"] + df["parts_cost"]).round(2)
    over = df["refrigerant"] > df["asset_id"].map(charge)

    tests = {"PHONE_IN": phone_in, "TIME_CONFLICT": too_early | done_early,
             "HOURS_BAD": df["hours_bad"], "REFRIG_OVER_CHARGE": over}
    for f in FLAGS:
        df[f] = tests[f] if f in tests else df["asset_flag"] == f
    df["dq_flags"] = [";".join(f for f, on in zip(FLAGS, r) if on)
                      for r in df[FLAGS].itertuples(index=False)]
    return df.sort_values(["opened", "wo_id"], kind="stable").reset_index(drop=True)


def to_output(df):
    stamp = lambda s: s.map(lambda t: "" if pd.isna(t) else t.isoformat(timespec="seconds"))
    two = lambda s: s.map(lambda x: "" if pd.isna(x) else f"{x + 0.0:.2f}")
    out = df.copy()
    for new, old in (("opened_at", "opened"), ("arrived_at", "arrived"),
                     ("completed_at", "completed")):
        out[new] = stamp(df[old])
    for c in ("hours_to_arrive", "hours_to_complete", "labor_hours", "labor_cost",
              "parts_cost", "total_cost"):
        out[c] = two(df[c])
    out["refrigerant_added_lb"] = two(df["refrigerant"])
    return out[COLUMNS].fillna("")


def self_check(out, finder, store_names):
    """Last look at the table before it is written. Any failure stops the run."""
    flag = lambda f: out["dq_flags"].str.split(";").map(lambda x: f in x)
    no_asset = out["asset_id"] == ""
    checks = {
        "one row per work order": out["wo_id"].is_unique,
        "carried-over numbers used once": out.loc[out.legacy_wo_no != "", "legacy_wo_no"].is_unique,
        "carried-over originals are gone":
            not set("ML-" + out.loc[out.legacy_wo_no != "", "legacy_wo_no"]) & set(out["wo_id"]),
        "stores on the list": out["store_no"].isin(store_names).all(),
        "assets in the register": out.loc[~no_asset, "asset_id"].isin(finder.type_of).all(),
        "asset belongs to the store":
            (out.loc[~no_asset, "asset_id"].str[:4] == out.loc[~no_asset, "store_no"]).all(),
        "blank asset always flagged":
            (no_asset == (flag("ASSET_UNKNOWN") | flag("ASSET_MISSING"))).all(),
        "open tickets have no completion":
            (out.loc[out.status == "OPEN", "completed_at"] == "").all(),
        "hours never negative": not out[["hours_to_arrive", "hours_to_complete",
                                         "labor_hours"]].apply(lambda c: c.str.startswith("-")).any().any(),
        "opened in the window": out["opened_at"].str[:10].between(FIRST_DAY, LAST_DAY).all(),
    }
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        sys.exit(f"STOP: self-check failed: {failed}")


# ---------------------------------------------------------------- log workbook
def add_sheet(wb, name, title, header, rows, widths, notes=(), bold_rows=(), filter_=False):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name="Calibri", bold=True, size=13)
    r = 2
    for n in notes:
        ws.cell(r, 1, n).font = Font(name="Calibri", italic=True, color="555555")
        r += 1
    r += 1
    head = r
    for c, h in enumerate(header, 1):
        cell = ws.cell(head, c, h)
        cell.font = Font(name="Calibri", bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        numeric = bool(rows) and not isinstance(rows[0][c - 1], str)
        cell.alignment = Alignment(wrap_text=True, vertical="center",
                                   horizontal="right" if numeric else "left")
    for i, row in enumerate(rows):
        for c, value in enumerate(row, 1):
            cell = ws.cell(head + 1 + i, c, value)
            if isinstance(value, str):
                cell.data_type = "s"                 # never let text become a formula
                cell.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left",
                                           indent=1 if c == 3 and name == "Notes" else 0)
            else:
                cell.number_format = "#,##0"
                cell.alignment = Alignment(vertical="top")
            if i in bold_rows:
                cell.font = Font(name="Calibri", bold=True)
    for c, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.freeze_panes = ws.cell(head + 1, 1)
    if filter_:
        ws.auto_filter.ref = f"A{head}:{get_column_letter(len(header))}{head + len(rows)}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{head}:{head}"
    return ws


def write_log(path, ml, ss, ss_raw_rows, final, vendor_ids, vendor_names, store_names):
    wb = Workbook()
    wb.remove(wb.active)
    is_ml = final["source_system"] == "MAINTLOG"

    # 1 row counts
    rows = [("Raw export", len(ml), len(ss), len(ml) + len(ss))]
    for i, reason in enumerate(DROP_REASONS, 1):
        a, b = int((ml["drop"] == reason).sum()), int((ss["drop"] == reason).sum())
        rows.append((f"Dropped {i}: {reason}", -a, -b, -(a + b)))
    rows.append(("Final table", int(is_ml.sum()), int((~is_ml).sum()), len(final)))
    for c in (1, 2, 3):
        assert sum(r[c] for r in rows[:-1]) == rows[-1][c], "row counts do not reconcile"
    ws = add_sheet(wb, "Row counts", "Row counts, raw to final",
              ["Step", "MaintLog (rows)", "StoreServe (work orders)", "Total"], rows,
              [38, 18, 24, 14],
              [f"StoreServe is counted in work orders: {ss_raw_rows:,} visit rows = {len(ss):,} work orders.",
               "Each row is counted once, under the first drop reason that fits."],
              bold_rows=(0, len(rows) - 1))

    # 2 flags
    rows = [(f, int((final[f] & is_ml).sum()), int((final[f] & ~is_ml).sum()),
             int(final[f].sum())) for f in FLAGS]
    some = final["dq_flags"] != ""
    rows.append(("Rows with at least one flag", int((some & is_ml).sum()),
                 int((some & ~is_ml).sum()), int(some.sum())))
    rows.append(("Rows with no flag", int((~some & is_ml).sum()), int((~some & ~is_ml).sum()),
                 int((~some).sum())))
    add_sheet(wb, "Flags", "Rows in the final table with each flag",
              ["Flag", "MaintLog", "StoreServe", "Total"], rows, [32, 14, 14, 14],
              ["A row can carry more than one flag, so the flag counts add to more than the rows flagged."],
              bold_rows=(len(FLAGS), len(FLAGS) + 1))

    # 3 vendors
    used = final[is_ml]["vendor_raw"].value_counts()
    rows = []
    for spelling, n in ml["vendor_raw"].value_counts().items():
        vid = vendor_ids(spelling)
        label = vid or ("(blank)" if not spelling.strip() else "NOT MAPPED")
        rows.append((label, vendor_names.get(vid, "No vendor entered" if label == "(blank)" else ""),
                     spelling or "(blank)", int(n), int(used.get(spelling, 0))))
    rows.sort(key=lambda r: (r[0] == "(blank)", r[0] != "NOT MAPPED", r[0], -r[3], r[2]))
    rows.append(("Total", "", "", sum(r[3] for r in rows), sum(r[4] for r in rows)))
    add_sheet(wb, "Vendor spellings", "MaintLog vendor spellings and the vendor ID each went to",
              ["vendor_id", "Vendor name", "Spelling in MaintLog", "Rows in raw export",
               "Rows in final table"], rows, [12, 42, 42, 18, 18],
              ["StoreServe already stores the vendor ID, so it has no spellings to match."],
              bold_rows=(len(rows) - 1,))

    # 4 no asset
    x = final[final["asset_id"] == ""].sort_values(["store_no", "opened", "wo_id"])
    rows = [(a.wo_id, a.store_no, store_names[a.store_no], a.opened.strftime("%Y-%m-%d"),
             "ASSET_UNKNOWN" if a.ASSET_UNKNOWN else "ASSET_MISSING",
             a.asset_tag_raw, a.tag_as_read, a.description) for a in x.itertuples()]
    add_sheet(wb, "No asset ID", f"Work orders with no asset ID ({len(rows):,})",
              ["Work order", "Store", "Store name", "Opened", "Flag", "Raw tag", "Tag read as",
               "Description"], rows, [13, 8, 20, 12, 18, 22, 14, 80],
              [f"ASSET_UNKNOWN ({int(x['ASSET_UNKNOWN'].sum())}): the tag is readable but is not in the asset register.",
               f"ASSET_MISSING ({int(x['ASSET_MISSING'].sum())}): no tag in the tag field or the description."],
              filter_=True)

    # 5 notes
    na = final["refrigerant_raw"].str.strip().str.upper() == "N/A"
    ml_by_num = ml[ml["drop"] != "Repeated rows"].set_index("wo_num")
    c = final[(final["legacy_wo_no"] != "") & (final["visits"] > 0) & (final["refrigerant"] == 0)]
    orig = ml_by_num.loc[c["legacy_wo_no"]]
    c = c[((orig["visits"] > 0) & (orig["refrigerant_raw"].str.strip() == "")).values]
    no_visit_done = final[(final["status"] == "COMPLETE") & (final["visits"] == 0)]
    conflict = final["TIME_CONFLICT"]
    rows = [
        ("Refrigerant typed as N/A", int(na.sum()),
         "Counted as 0, the same as 'none' and '0'. Only a blank field is treated as not recorded."),
        ("Carried-over tickets, refrigerant blank in both systems", len(c),
         "0, following the StoreServe rule that a blank visit means none was added. In MaintLog the "
         "field was never filled in, so these zeros are less certain: " + ", ".join(c["wo_id"])),
        ("Carried-over tickets in the final table", int((final["legacy_wo_no"] != "").sum()),
         "Opened time is from MaintLog. Everything else is from the StoreServe ticket."),
        ("Complete with no visit on record", len(no_visit_done),
         "Closed in StoreServe with no visit rows and no completed time. Kept as COMPLETE with 0 visits: "
         + ", ".join(no_visit_done["wo_id"])),
        ("TIME_CONFLICT, arrival blanked", int((conflict & final["arrived"].isna()).sum()),
         "Arrival was more than 24 hours before opened. If the completion was also before opened, "
         "it is blank too."),
        ("TIME_CONFLICT, completion blanked", int((conflict & final["completed"].isna()).sum()),
         "Completion was before opened or before arrived. The original times are in the raw export."),
        ("REFRIG_OVER_CHARGE", int(final["REFRIG_OVER_CHARGE"].sum()),
         "Compares the total for the work order, rounded to 0.01 lb, with charge_lb."),
    ]
    rows = [r for r in rows if r[1]]
    rows += [("Warning from this run", "", w) for w in warnings_seen]
    add_sheet(wb, "Notes", "How unclear cases were handled", ["Case", "Rows", "What was done"],
              rows, [48, 10, 100])
    wb.save(path)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Build the clean refrigeration work order table.")
    ap.add_argument("--input-dir", type=Path, default=Path("inputs"))
    ap.add_argument("--output-dir", type=Path, default=Path("output"))
    args = ap.parse_args()
    src, dst = args.input_dir, args.output_dir
    dst.mkdir(parents=True, exist_ok=True)

    layout = src / "wo_table_layout.xlsx"
    codes = read_codes(layout)
    vendors = pd.read_excel(layout, sheet_name="Vendors", dtype=str)
    vendor_names = dict(zip(vendors["vendor_id"], vendors["vendor_name"]))
    stores, store_names = read_stores(src / "store_list.csv")
    register = pd.read_excel(src / "refrig_asset_register.xlsx",
                             dtype={"asset_id": str, "store_no": str, "type_code": str})
    charge = register.set_index("asset_id")["charge_lb"]
    finder = AssetFinder(register, stores)

    spelling_to_id = {vendor_key(n): i for i, n in vendor_names.items()}
    spelling_to_id.update({s: i for i, names in VENDOR_SPELLINGS.items() for s in names
                           if i in vendor_names})

    def vendor_ids(text):
        text = text.strip()
        return text if text in vendor_names else spelling_to_id.get(vendor_key(text))

    ml = load_maintlog(src / "maintlog_wo_export.csv", codes)
    ss, ss_raw_rows = load_storeserve(src / "storeserve_visit_export.csv", codes, ml)
    new = sorted({v for v in pd.concat([ml["vendor_raw"], ss["vendor_raw"]])
                  if v.strip() and not vendor_ids(v)})
    if new:
        warn(f"vendor spellings not mapped, vendor_id left blank: {new}")

    kept = pd.concat([ml[ml["drop"] == ""], ss[ss["drop"] == ""]], ignore_index=True)
    final = clean(kept, codes, stores, finder, charge, vendor_ids)
    out = to_output(final)
    self_check(out, finder, store_names)

    out.to_csv(dst / "refrig_work_orders_clean.csv", index=False, encoding="utf-8",
               lineterminator="\n")
    write_log(dst / "cleaning_log.xlsx", ml, ss, ss_raw_rows, final, vendor_ids, vendor_names,
              store_names)
    print(f"{len(out):,} work orders written to {dst / 'refrig_work_orders_clean.csv'}")


if __name__ == "__main__":
    main()
