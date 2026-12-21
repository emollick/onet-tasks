# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build\_refrig\_work\_orders.py

[Open the file](output/build_refrig_work_orders.py) · Python code, 30 KB

```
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
```

## cleaning\_log.xlsx

[Open the file](output/cleaning_log.xlsx) · Excel workbook, 23 KB

**Sheet: Row counts**

| Row counts, raw to final |   |   |   |
|---|---|---|---|
| StoreServe is counted in work orders: 2,281 visit rows = 1,891 work orders. |   |   |   |
| Each row is counted once, under the first drop reason that fits. |   |   |   |
| Step | MaintLog (rows) | StoreServe (work orders) | Total |
| Raw export | 7024 | 1891 | 8915 |
| Dropped 1: Repeated rows | -46 | 0 | -46 |
| Dropped 2: Training tickets | -14 | -6 | -20 |
| Dropped 3: Other trades | -707 | -159 | -866 |
| Dropped 4: Planned maintenance | -2209 | -584 | -2793 |
| Dropped 5: Never real work | -217 | -72 | -289 |
| Dropped 6: Carried-over originals | -32 | 0 | -32 |
| Dropped 7: Outside the window | -27 | -38 | -65 |
| Final table | 3772 | 1032 | 4804 |

**Sheet: Flags**

| Rows in the final table with each flag |   |   |   |
|---|---|---|---|
| A row can carry more than one flag, so the flag counts add to more than the rows flagged. |   |   |   |
| Flag | MaintLog | StoreServe | Total |
| ASSET\_FROM\_TEXT | 123 | 21 | 144 |
| ASSET\_UNKNOWN | 43 | 0 | 43 |
| ASSET\_MISSING | 140 | 20 | 160 |
| PHONE\_IN | 49 | 0 | 49 |
| TIME\_CONFLICT | 98 | 0 | 98 |
| HOURS\_BAD | 14 | 0 | 14 |
| REFRIG\_OVER\_CHARGE | 14 | 0 | 14 |
| Rows with at least one flag | 464 | 41 | 505 |
| Rows with no flag | 3308 | 991 | 4299 |

**Sheet: Vendor spellings**

| MaintLog vendor spellings and the vendor ID each went to |   |   |   |   |
|---|---|---|---|---|
| StoreServe already stores the vendor ID, so it has no spellings to match. |   |   |   |   |
| vendor\_id | Vendor name | Spelling in MaintLog | Rows in raw export | Rows in final table |
| V-100 | Brannock In-House Maintenance | INHOUSE | 155 | 107 |
| V-100 | Brannock In-House Maintenance | In-House | 140 | 92 |
| V-100 | Brannock In-House Maintenance | in house tech | 136 | 92 |
| V-100 | Brannock In-House Maintenance | BRANNOCK MAINT | 132 | 91 |
| V-100 | Brannock In-House Maintenance | IN HOUSE | 126 | 84 |
| V-112 | Monongahela Refrigeration Services, Inc. | MONONGAHELA REFRIGERATION | 198 | 113 |
| V-112 | Monongahela Refrigeration Services, Inc. | Monongahela Refrigeration Services, Inc. | 197 | 118 |
| V-112 | Monongahela Refrigeration Services, Inc. | MONONGAHELA REFRIDGERATION | 195 | 120 |
| V-112 | Monongahela Refrigeration Services, Inc. | Monongahela Refrig Svcs | 195 | 120 |
| V-112 | Monongahela Refrigeration Services, Inc. | MON REFRIG | 182 | 110 |
| V-112 | Monongahela Refrigeration Services, Inc. | Mon. Refrigeration | 177 | 115 |
| V-118 | Beltz Commercial Refrigeration | Beltz Commercial Refrigeration | 324 | 205 |
| V-118 | Beltz Commercial Refrigeration | Beltz Commercial Refrig | 305 | 197 |
| V-118 | Beltz Commercial Refrigeration | BELTZ COMM REFRIG | 294 | 177 |
| V-118 | Beltz Commercial Refrigeration | Belts Refrigeration | 294 | 161 |
| V-118 | Beltz Commercial Refrigeration | BELTZ | 275 | 168 |
| V-123 | Tri-Borough Mechanical, LLC | Tri Borough Mechanical | 176 | 75 |
| V-123 | Tri-Borough Mechanical, LLC | TRI BORO MECH | 149 | 79 |
| V-123 | Tri-Borough Mechanical, LLC | TRIBORO MECHANICAL | 146 | 59 |
| V-123 | Tri-Borough Mechanical, LLC | Tri-Borough Mechanical LLC | 145 | 73 |
| V-123 | Tri-Borough Mechanical, LLC | TRI-BOROUGH MECH | 125 | 59 |
| V-131 | Laurel Ridge Cooling Co. | Laurel Ridge | 279 | 149 |
| V-131 | Laurel Ridge Cooling Co. | LAUREL RDG COOLING CO | 274 | 169 |
| V-131 | Laurel Ridge Cooling Co. | Laurel Ridge Cooling Co. | 267 | 162 |
| V-131 | Laurel Ridge Cooling Co. | LAUREL RIDGE COOLING | 265 | 164 |
| V-137 | Steelton Heating &amp; Air | STEELTON HTG &amp; AIR | 140 | 0 |
| V-137 | Steelton Heating &amp; Air | Steelton Heating | 109 | 0 |
| V-137 | Steelton Heating &amp; Air | STEELTON | 97 | 0 |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | CHARTIERS VALLEY REFRIG | 241 | 143 |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | Chartiers Refrigeration | 241 | 127 |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | CHARTIERS VLY REFRIGERATION | 237 | 139 |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | Chartiers Valley Ref &amp; Ice | 209 | 140 |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | CV REFRIG &amp; ICE | 208 | 139 |
| V-152 | Yough Mechanical Contractors | Yough Mechanical | 68 | 0 |
| V-152 | Yough Mechanical Contractors | YOUGH MECHANICAL CONTR | 60 | 0 |
| V-152 | Yough Mechanical Contractors | YOUGH MECH | 44 | 0 |
| (blank) | No vendor entered | (blank) | 219 | 25 |
| Total |   |   | 7024 | 3772 |

**Sheet: No asset ID**

| Work orders with no asset ID (203) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| ASSET\_UNKNOWN (43): the tag is readable but is not in the asset register. |   |   |   |   |   |   |   |
| ASSET\_MISSING (160): no tag in the tag field or the description. |   |   |   |   |   |   |   |
| Work order | Store | Store name | Opened | Flag | Raw tag | Tag read as | Description |
| ML-390292 | 0048 | Monroeville | 2023-02-25 | ASSET\_MISSING |   |   | Lunchmeat case not holding temp, reading 52°F |
| ML-394577 | 0048 | Monroeville | 2023-06-20 | ASSET\_MISSING |   |   | OIL AROUND FITTINGS AT CHEESE CASE, LIKELY LEAK |
| ML-400258 | 0048 | Monroeville | 2023-11-01 | ASSET\_MISSING |   |   | Prepared foods case - see store mgr |
| ML-401463 | 0048 | Monroeville | 2023-12-06 | ASSET\_UNKNOWN | 0048-DC-39 | 0048-DC-39 | CASE AT 58F AND CLIMBING |
| ML-403221 | 0048 | Monroeville | 2024-01-23 | ASSET\_MISSING | none |   | BEVERAGE WALL CASE RUNNING WARM - 45 DEG, PRODUCT PULLED |
| ML-405435 | 0048 | Monroeville | 2024-03-23 | ASSET\_UNKNOWN | 0048MD48 | 0048-MD-48 | Wall case not holding temp, reading 54°F |
| ML-393379 | 0060 | Lawrenceville | 2023-05-23 | ASSET\_MISSING | N/A |   | Dairy multideck half the lights are out |
| ML-401966 | 0060 | Lawrenceville | 2023-12-19 | ASSET\_MISSING |   |   | Leak detector going off, rack |
| ML-419128 | 0060 | Lawrenceville | 2025-02-22 | ASSET\_MISSING |   |   | Frozen veg reach-in iced up Store mgr on site until 4 |
| ML-421401 | 0060 | Lawrenceville | 2025-04-25 | ASSET\_MISSING | UNK |   | Meat freezer - see store mgr |
| ML-390228 | 0069 | North Versailles | 2023-02-22 | ASSET\_UNKNOWN | 0069 DC 47 | 0069-DC-47 | Temps high on seafood case. Product moved to back cooler |
| ML-392771 | 0069 | North Versailles | 2023-05-06 | ASSET\_UNKNOWN | 0069 DC 33 | 0069-DC-33 | Deli meats case not defrosting, heater may be out |
| ML-405576 | 0069 | North Versailles | 2024-03-26 | ASSET\_MISSING | none |   | Ice build up on floor and coil, freezer box; parts on order per last visit |
| ML-408812 | 0069 | North Versailles | 2024-06-17 | ASSET\_UNKNOWN | 0069-IC-45 | 0069-IC-45 | Frozen seafood bunker case condenser fan motor bad. Tech was here last week for same thing |
| ML-417374 | 0069 | North Versailles | 2025-01-11 | ASSET\_MISSING |   |   | Motor room rack compressor tripped on oil failure |
| ML-419250 | 0069 | North Versailles | 2025-02-25 | ASSET\_MISSING |   |   | High temp seafood case, 57 deg at 6am check |
| ML-413399 | 0079 | Charleroi | 2024-09-24 | ASSET\_MISSING |   |   | DELI MEATS CASE WON'T COME DOWN BELOW 49; PARTS ON ORDER PER LAST VISIT |
| ML-417022 | 0079 | Charleroi | 2025-01-01 | ASSET\_UNKNOWN | 0079-IM-42 | 0079-IM-42 | Evap fan out on ice maker |
| ML-395043 | 0081 | South Side | 2023-06-30 | ASSET\_MISSING | ? |   | Temps high on seafood case. Product moved to back cooler |
| ML-396056 | 0081 | South Side | 2023-07-23 | ASSET\_MISSING |   |   | Sushi self contained case warm since open, 47° |
| ML-404256 | 0081 | South Side | 2024-02-21 | ASSET\_UNKNOWN | 0081-MD28 | 0081-MD-28 | Produce wet rack case not working |
| ML-413427 | 0081 | South Side | 2024-09-24 | ASSET\_MISSING |   |   | Bakery freezer iced up |
| ML-413866 | 0081 | South Side | 2024-10-04 | ASSET\_UNKNOWN | 0081-MD-33 | 0081-MD-33 | Ice build up on floor and coil, yogurt case |
| ML-414866 | 0081 | South Side | 2024-11-01 | ASSET\_MISSING |   |   | Leak detector going off, freezer box |
| ML-419958 | 0081 | South Side | 2025-03-20 | ASSET\_UNKNOWN | 0081-WF-23 | 0081-WF-23 | Bakery freezer door heater out, glass fogging |
| SS-1002086 | 0081 | South Side | 2025-08-23 | ASSET\_MISSING |   |   | LED strip flickering, dairy multideck |
| ML-392336 | 0085 | North Huntingdon | 2023-04-24 | ASSET\_UNKNOWN | 0085-MD-29 | 0085-MD-29 | WALL CASE NOT HOLDING TEMP, READING 49°F |
| ML-394910 | 0085 | North Huntingdon | 2023-06-28 | ASSET\_UNKNOWN | 0085-RK43 | 0085-RK-43 | Compressor rack sensor reading -- on display |
| ML-397283 | 0085 | North Huntingdon | 2023-08-15 | ASSET\_MISSING |   |   | COMPRESSOR RACK - HISSING AT COIL, SMELLS LIKE REFRIGERANT |
| ML-398522 | 0085 | North Huntingdon | 2023-09-13 | ASSET\_MISSING |   |   | Motor room rack compressor tripped on oil failure |
| ML-412165 | 0085 | North Huntingdon | 2024-08-25 | ASSET\_UNKNOWN | 0085-RF-45 | 0085-RF-45 | Ice build up on floor and coil, ice cream door case |
| ML-419131 | 0085 | North Huntingdon | 2025-02-22 | ASSET\_MISSING | UNK |   | Meat cooler running warm - 44 deg, product pulled Store mgr on site until 4 |
| ML-391414 | 0102 | Peters Twp | 2023-03-29 | ASSET\_MISSING | UNK |   | ICE CREAM NOVELTIES DOOR CASE STUCK IN DEFROST |
| ML-393411 | 0102 | Peters Twp | 2023-05-25 | ASSET\_MISSING |   |   | Beverage wall case warm since open, 58° |
| ML-396127 | 0102 | Peters Twp | 2023-07-25 | ASSET\_MISSING |   |   | Frost on product, case |
| ML-398148 | 0102 | Peters Twp | 2023-09-03 | ASSET\_MISSING |   |   | MOVE SHELF STANDARDS ON REACH-IN PER RESET |
| ML-397582 | 0104 | Whitehall | 2023-08-21 | ASSET\_MISSING | none |   | Bakery freezer running warm - 12 deg, product pulled. Tech was here last week for same thing |
| ML-398733 | 0104 | Whitehall | 2023-09-19 | ASSET\_UNKNOWN | 0104-IM-28 | 0104-IM-28 | Ice machine not making ice |
| ML-419200 | 0104 | Whitehall | 2025-02-24 | ASSET\_MISSING | N/A |   | Dairy cooler low on charge, find and repair leak |
| SS-1000220 | 0104 | Whitehall | 2025-06-09 | ASSET\_MISSING |   |   | EVAP FAN OUT ON MOTOR ROOM RACK |
| ML-393135 | 0126 | Crafton | 2023-05-17 | ASSET\_UNKNOWN | 0126-rk-26 | 0126-RK-26 | Nuisance alarm motor room rack, 3rd time this week |
| ML-393180 | 0126 | Crafton | 2023-05-18 | ASSET\_MISSING |   |   | Front-end beverage self contained case compressor tripping breaker |
| ML-394399 | 0126 | Crafton | 2023-06-16 | ASSET\_MISSING |   |   | Grocery freezer at 33F and climbing |
| ML-411026 | 0126 | Crafton | 2024-08-01 | ASSET\_UNKNOWN | 0126-WC-35 | 0126-WC-35 | MEAT COOLER FAN BLADE HITTING SHROUD |
| ML-393221 | 0153 | Squirrel Hill | 2023-05-19 | ASSET\_MISSING | ? |   | Juice wall case half the lights are out |
| ML-400443 | 0153 | Squirrel Hill | 2023-11-07 | ASSET\_MISSING |   |   | Dairy cooler running warm - 45 deg, product pulled |
| ML-401359 | 0153 | Squirrel Hill | 2023-12-03 | ASSET\_UNKNOWN | 0153-RF-25 | 0153-RF-25 | Frozen dinners door case warm since open, 15° |
| ML-404967 | 0153 | Squirrel Hill | 2024-03-10 | ASSET\_MISSING |   |   | Ice machine leaking water into aisle, slip hazard |
| ML-412711 | 0153 | Squirrel Hill | 2024-09-08 | ASSET\_MISSING | ? |   | Evap fan out on compressor rack |
| ML-422236 | 0153 | Squirrel Hill | 2025-05-17 | ASSET\_MISSING | UNK |   | Meat freezer not holding temp, reading 20°F |
| ML-395424 | 0156 | Brentwood | 2023-07-09 | ASSET\_MISSING | N/A |   | Freezer box - hissing at coil, smells like refrigerant |
| ML-396171 | 0156 | Brentwood | 2023-07-25 | ASSET\_MISSING | ? |   | Cooler door won't close |
| ML-397453 | 0156 | Brentwood | 2023-08-18 | ASSET\_MISSING | UNK |   | Frozen pizza reach-in not defrosting, heater may be out |
| ML-405457 | 0156 | Brentwood | 2024-03-23 | ASSET\_MISSING |   |   | Evap fan out on produce wet rack wall case |
| ML-418087 | 0156 | Brentwood | 2025-01-30 | ASSET\_MISSING | none |   | FROZEN PIZZA DOOR CASE RUNNING WARM - 14 DEG, PRODUCT PULLED |
| ML-414600 | 0166 | Robinson Twp | 2024-10-25 | ASSET\_MISSING | N/A |   | Deli meats service case iced up |

… (147 more rows in the original file)

**Sheet: Notes**

| How unclear cases were handled |   |   |
|---|---|---|
| Case | Rows | What was done |
| Refrigerant typed as N/A | 226 | Counted as 0, the same as 'none' and '0'. Only a blank field is treated as not recorded. |
| Carried-over tickets, refrigerant blank in both systems | 14 | 0, following the StoreServe rule that a blank visit means none was added. In MaintLog the field was never filled in, so these zeros are less certain: SS-1000002, SS-1000005, SS-1000007, SS-1000009, SS-1000013, SS-1000015, SS-1000020, SS-1000021, SS-1000022, SS-1000023, SS-1000035, SS-1000036, … |
| Carried-over tickets in the final table | 31 | Opened time is from MaintLog. Everything else is from the StoreServe ticket. |
| TIME\_CONFLICT, arrival blanked | 6 | Arrival was more than 24 hours before opened. If the completion was also before opened, it is blank too. |
| TIME\_CONFLICT, completion blanked | 98 | Completion was before opened or before arrived. The original times are in the raw export. |
| REFRIG\_OVER\_CHARGE | 14 | Compares the total for the work order, rounded to 0.01 lb, with charge\_lb. |

## refrig\_work\_orders\_clean.csv

[Open the file](output/refrig_work_orders_clean.csv) · CSV table, 1.1 MB

| wo\_id | source\_system | legacy\_wo\_no | store\_no | asset\_id | asset\_type | asset\_tag\_raw | status | priority | problem\_code | vendor\_id | opened\_at | arrived\_at | completed\_at | hours\_to\_arrive | hours\_to\_complete |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ML-388506 | MAINTLOG |   | 0174 | 0174-DC-03 | DC | 0174-DC-03 | COMPLETE | 4 | FAN\_MOTOR | V-100 | 2023-01-01T07:33:00-05:00 | 2023-01-05T07:28:00-05:00 | 2023-01-06T11:12:00-05:00 | 95.92 | 123.65 |
| ML-388515 | MAINTLOG |   | 0060 | 0060-WC-01 | WC | 0060-WC-01 | COMPLETE | 3 | DRAIN\_WATER | V-123 | 2023-01-01T09:03:00-05:00 | 2023-01-07T13:06:00-05:00 | 2023-01-07T15:03:00-05:00 | 148.05 | 150.00 |
| ML-388516 | MAINTLOG |   | 0153 | 0153-WC-04 | WC | 0153-WC-04 (deli) | COMPLETE | 2 | ICING\_DEFROST | V-118 | 2023-01-01T11:10:00-05:00 | 2023-01-02T10:15:00-05:00 | 2023-01-02T11:12:00-05:00 | 23.08 | 24.03 |
| ML-388523 | MAINTLOG |   | 0330 | 0330-WF-01 | WF | 0330-WF-01 | COMPLETE | 4 | ICING\_DEFROST | V-112 | 2023-01-01T11:22:00-05:00 | 2023-01-04T14:57:00-05:00 | 2023-01-04T16:42:00-05:00 | 75.58 | 77.33 |
| ML-388531 | MAINTLOG |   | 0321 | 0321-RK-01 | RK | 0321-RK-01 | COMPLETE | 2 | TEMP\_HIGH | V-123 | 2023-01-01T14:53:00-05:00 | 2023-01-02T07:49:00-05:00 | 2023-01-30T10:09:00-05:00 | 16.93 | 691.27 |
| ML-388535 | MAINTLOG |   | 0461 | 0461-IC-01 | IC | 0902-IC-01 | COMPLETE | 3 | TEMP\_HIGH | V-112 | 2023-01-02T09:48:00-05:00 | 2023-01-06T09:31:00-05:00 | 2023-01-06T11:49:00-05:00 | 95.72 | 98.02 |
| ML-388538 | MAINTLOG |   | 0376 | 0376-RK-02 | RK | 0376-RK-02 | COMPLETE | 4 | FAN\_MOTOR | V-123 | 2023-01-02T12:36:00-05:00 | 2023-01-06T14:01:00-05:00 | 2023-01-06T15:43:00-05:00 | 97.42 | 99.12 |
| ML-388539 | MAINTLOG |   | 0381 | 0381-RK-01 | RK | 0381-RK-01 | COMPLETE | 4 | FAN\_MOTOR | V-118 | 2023-01-02T16:49:00-05:00 | 2023-01-05T11:59:00-05:00 | 2023-01-05T15:59:00-05:00 | 67.17 | 71.17 |
| ML-388567 | MAINTLOG |   | 0438 | 0438-RF-05 | RF | 0438-RF-05 | COMPLETE | 2 | LIGHTING | V-112 | 2023-01-03T11:17:00-05:00 | 2023-01-03T15:20:00-05:00 | 2023-01-08T12:16:00-05:00 | 4.05 | 120.98 |
| ML-388568 | MAINTLOG |   | 0156 | 0156-MD-08 | MD | 0156-MD-08 | COMPLETE | 4 | FAN\_MOTOR | V-118 | 2023-01-03T12:41:00-05:00 | 2023-01-06T16:21:00-05:00 | 2023-01-06T18:51:00-05:00 | 75.67 | 78.17 |
| ML-388572 | MAINTLOG |   | 0438 | 0438-RK-02 | RK | 0438\_RK\_02 | COMPLETE | 3 | NOISE | V-140 | 2023-01-03T20:10:00-05:00 | 2023-01-06T13:21:00-05:00 | 2023-01-06T15:58:00-05:00 | 65.18 | 67.80 |
| ML-388582 | MAINTLOG |   | 0085 | 0085-DC-02 | DC | 0085-DC-02 (prepared) | COMPLETE | 4 | DRAIN\_WATER | V-131 | 2023-01-04T06:02:00-05:00 | 2023-01-07T10:05:00-05:00 | 2023-01-07T11:35:00-05:00 | 76.05 | 77.55 |
| ML-388586 | MAINTLOG |   | 0060 | 0060-RF-04 | RF | 0060-RF-04 | COMPLETE | 3 | FAN\_MOTOR | V-123 | 2023-01-04T08:13:00-05:00 | 2023-01-05T12:26:00-05:00 | 2023-01-05T15:14:00-05:00 | 28.22 | 31.02 |
| ML-388591 | MAINTLOG |   | 0466 | 0466-MD-05 | MD | 0905-MD-05 | COMPLETE | 1 | TEMP\_HIGH | V-112 | 2023-01-04T11:53:00-05:00 | 2023-01-04T15:10:00-05:00 | 2023-01-04T16:47:00-05:00 | 3.28 | 4.90 |
| ML-388605 | MAINTLOG |   | 0104 | 0104-WC-03 | WC | 0104-WC-03 | COMPLETE | 2 | ICING\_DEFROST | V-140 | 2023-01-05T05:55:00-05:00 | 2023-01-05T15:04:00-05:00 | 2023-01-05T16:41:00-05:00 | 9.15 | 10.77 |
| ML-388618 | MAINTLOG |   | 0069 | 0069-MD-08 | MD | 0069-MD-08 | COMPLETE | 2 | FAN\_MOTOR | V-112 | 2023-01-05T06:28:00-05:00 | 2023-01-05T21:20:00-05:00 | 2023-03-07T09:43:00-05:00 | 14.87 | 1467.25 |
| ML-388624 | MAINTLOG |   | 0166 | 0166-WC-02 | WC | 0166-WC-02 | COMPLETE | 2 | TEMP\_HIGH | V-131 | 2023-01-05T08:43:00-05:00 | 2023-01-05T14:29:00-05:00 | 2023-01-05T18:26:00-05:00 | 5.77 | 9.72 |
| ML-388626 | MAINTLOG |   | 0104 | 0104-IC-01 | IC | 0104-IC-01 | COMPLETE | 3 | ICING\_DEFROST | V-100 | 2023-01-05T13:14:00-05:00 | 2023-01-07T14:36:00-05:00 | 2023-01-07T15:58:00-05:00 | 49.37 | 50.73 |
| ML-388627 | MAINTLOG |   | 0252 | 0252-WC-01 | WC | 0252-WC-01 | COMPLETE | 2 | NOISE | V-100 | 2023-01-05T14:40:00-05:00 | 2023-01-06T08:37:00-05:00 |   | 17.95 |   |
| ML-388632 | MAINTLOG |   | 0224 | 0224-DC-01 | DC | 0224-DC-01 | COMPLETE | 3 | ICING\_DEFROST | V-118 | 2023-01-06T04:24:00-05:00 |   | 2023-03-08T18:45:00-05:00 |   | 1478.35 |
| ML-388648 | MAINTLOG |   | 0048 | 0048-RK-02 | RK | 0048-RK-2 | COMPLETE | 3 | CONTROLS\_ALARM | V-140 | 2023-01-06T06:40:00-05:00 | 2023-01-07T14:58:00-05:00 | 2023-01-07T18:55:00-05:00 | 32.30 | 36.25 |
| ML-388657 | MAINTLOG |   | 0102 | 0102-RF-06 | RF | 0102-RF-06 | COMPLETE | 3 | ICING\_DEFROST | V-112 | 2023-01-06T07:55:00-05:00 | 2023-01-07T13:14:00-05:00 | 2023-01-07T16:29:00-05:00 | 29.32 | 32.57 |
| ML-388661 | MAINTLOG |   | 0278 | 0278-DC-03 | DC | 0278-DC-03 (seafood) | COMPLETE | 2 | TEMP\_HIGH | V-140 | 2023-01-06T12:58:00-05:00 | 2023-01-06T17:44:00-05:00 | 2023-03-06T12:09:00-05:00 | 4.77 | 1415.18 |
| ML-388663 | MAINTLOG |   | 0234 | 0234-WC-02 | WC | WC-02 | COMPLETE | 3 | TEMP\_HIGH | V-112 | 2023-01-06T14:30:00-05:00 | 2023-01-08T08:02:00-05:00 | 2023-01-08T09:02:00-05:00 | 41.53 | 42.53 |
| ML-388681 | MAINTLOG |   | 0427 | 0427-WC-03 | WC | 0427-WC-03 | COMPLETE | 2 | TEMP\_HIGH | V-140 | 2023-01-07T07:48:00-05:00 | 2023-01-07T19:57:00-05:00 | 2023-01-07T21:45:00-05:00 | 12.15 | 13.95 |
| ML-388684 | MAINTLOG |   | 0308 | 0308-WC-04 | WC | 0308-WC-04 | COMPLETE | 3 | ICING\_DEFROST | V-131 | 2023-01-07T08:11:00-05:00 |   |   |   |   |
| ML-388686 | MAINTLOG |   | 0190 | 0190-DC-02 | DC | 0190-DC-2 | COMPLETE | 3 | NOISE | V-118 | 2023-01-07T09:25:00-05:00 | 2023-01-08T13:54:00-05:00 | 2023-01-08T15:54:00-05:00 | 28.48 | 30.48 |
| ML-388700 | MAINTLOG |   | 0156 | 0156-WC-02 | WC | 0156-WC-02 | COMPLETE | 2 | DOOR\_GASKET | V-123 | 2023-01-08T08:32:00-05:00 | 2023-01-08T13:00:00-05:00 | 2023-01-08T14:33:00-05:00 | 4.47 | 6.02 |
| ML-388713 | MAINTLOG |   | 0319 | 0319-RK-02 | RK | 0319-RK-02 | COMPLETE | 2 | CONTROLS\_ALARM | V-140 | 2023-01-08T11:39:00-05:00 | 2023-01-08T15:30:00-05:00 |   | 3.85 |   |
| ML-388720 | MAINTLOG |   | 0296 | 0296-WC-01 | WC | 0296-WC-01 | COMPLETE | 2 | TEMP\_HIGH | V-112 | 2023-01-08T12:39:00-05:00 | 2023-01-09T09:34:00-05:00 | 2023-01-09T11:52:00-05:00 | 20.92 | 23.22 |
| ML-388744 | MAINTLOG |   | 0104 | 0104-RK-03 | RK | 0104\_RK\_03 | COMPLETE | 1 | LEAK\_REFRIG | V-140 | 2023-01-09T08:15:00-05:00 | 2023-01-09T10:06:00-05:00 | 2023-01-09T12:39:00-05:00 | 1.85 | 4.40 |
| ML-388771 | MAINTLOG |   | 0321 | 0321-MD-08 | MD | 0321MD08 | COMPLETE | 3 | ICING\_DEFROST | V-131 | 2023-01-10T10:58:00-05:00 | 2023-01-11T13:03:00-05:00 | 2023-01-16T18:13:00-05:00 | 26.08 | 151.25 |
| ML-388772 | MAINTLOG |   | 0366 |   |   | N/A | COMPLETE | 1 | FAN\_MOTOR | V-140 | 2023-01-10T12:48:00-05:00 | 2023-01-10T17:07:00-05:00 | 2023-01-22T18:55:00-05:00 | 4.32 | 294.12 |
| ML-388801 | MAINTLOG |   | 0439 | 0439-RF-02 | RF | 0439-RF-02 | COMPLETE | 3 | DOOR\_GASKET | V-131 | 2023-01-11T13:33:00-05:00 | 2023-01-15T09:45:00-05:00 | 2023-01-15T12:30:00-05:00 | 92.20 | 94.95 |
| ML-388822 | MAINTLOG |   | 0376 | 0376-RK-02 | RK | 0376-RK-02 | COMPLETE | 2 | TEMP\_HIGH | V-123 | 2023-01-12T07:03:00-05:00 | 2023-01-12T17:28:00-05:00 | 2023-01-12T20:01:00-05:00 | 10.42 | 12.97 |
| ML-388825 | MAINTLOG |   | 0048 | 0048-RK-01 | RK | 0048-RK-01 | COMPLETE | 3 | CONTROLS\_ALARM | V-140 | 2023-01-12T07:21:00-05:00 | 2023-01-14T11:42:00-05:00 | 2023-01-14T12:49:00-05:00 | 52.35 | 53.47 |
| ML-388829 | MAINTLOG |   | 0329 | 0329-RK-03 | RK | 0329-RK-03 | COMPLETE | 4 | CONTROLS\_ALARM | V-140 | 2023-01-12T15:59:00-05:00 | 2023-01-19T08:50:00-05:00 | 2023-01-19T11:23:00-05:00 | 160.85 | 163.40 |
| ML-388835 | MAINTLOG |   | 0438 | 0438-MD-08 | MD | 0438-MD-08 | COMPLETE | 2 | TEMP\_HIGH | V-140 | 2023-01-12T17:56:00-05:00 | 2023-01-13T07:37:00-05:00 |   | 13.68 |   |
| ML-388841 | MAINTLOG |   | 0190 | 0190-PC-02 | PC | 0190-PC-02 | COMPLETE | 3 | LIGHTING | V-118 | 2023-01-13T08:54:00-05:00 | 2023-01-14T11:35:00-05:00 | 2023-01-14T13:42:00-05:00 | 26.68 | 28.80 |
| ML-388850 | MAINTLOG |   | 0351 | 0351-RF-04 | RF | 0351-RF-04 | COMPLETE | 3 | TEMP\_HIGH | V-118 | 2023-01-13T09:56:00-05:00 | 2023-01-16T07:08:00-05:00 | 2023-03-17T08:52:00-04:00 | 69.20 | 1509.93 |
| ML-388851 | MAINTLOG |   | 0102 | 0102-RF-02 | RF | 0102-RF-02 | COMPLETE | 1 | TEMP\_HIGH | V-112 | 2023-01-13T13:49:00-05:00 | 2023-01-13T18:32:00-05:00 | 2023-01-13T20:05:00-05:00 | 4.72 | 6.27 |
| ML-388854 | MAINTLOG |   | 0104 | 0104-MD-08 | MD | 0104 MD 08 | COMPLETE | 3 | LIGHTING | V-118 | 2023-01-13T23:56:00-05:00 | 2023-01-18T11:56:00-05:00 |   | 108.00 |   |
| ML-388865 | MAINTLOG |   | 0345 | 0345-MD-05 | MD | 0345-MD-05 | COMPLETE | 3 | LIGHTING | V-118 | 2023-01-14T09:30:00-05:00 | 2023-01-15T08:33:00-05:00 | 2023-01-15T09:48:00-05:00 | 23.05 | 24.30 |
| ML-388867 | MAINTLOG |   | 0197 | 0197-WC-03 | WC | 0197-WC-03 | COMPLETE | 2 | ICING\_DEFROST | V-131 | 2023-01-14T10:28:00-05:00 | 2023-01-14T22:26:00-05:00 |   | 11.97 |   |
| ML-388870 | MAINTLOG |   | 0166 | 0166-WC-03 | WC | 0166-WC-03 | COMPLETE | 2 | FAN\_MOTOR | V-131 | 2023-01-14T19:03:00-05:00 | 2023-01-15T09:58:00-05:00 | 2023-02-13T14:12:00-05:00 | 14.92 | 715.15 |
| ML-388890 | MAINTLOG |   | 0329 | 0329-RF-01 | RF | 0329-RF-1 | COMPLETE | 4 | FAN\_MOTOR | V-140 | 2023-01-15T08:37:00-05:00 | 2023-01-16T16:59:00-05:00 | 2023-01-16T17:44:00-05:00 | 32.37 | 33.12 |
| ML-388899 | MAINTLOG |   | 0335 | 0335-WC-01 | WC | 0335-WC-1 | COMPLETE | 3 | DOOR\_GASKET | V-140 | 2023-01-15T17:59:00-05:00 | 2023-01-16T08:44:00-05:00 | 2023-01-16T12:36:00-05:00 | 14.75 | 18.62 |
| ML-388900 | MAINTLOG |   | 0329 | 0329-WC-03 | WC | 0329-WC-03 | COMPLETE | 4 | NOISE | V-140 | 2023-01-16T04:42:00-05:00 | 2023-01-19T12:47:00-05:00 | 2023-03-03T08:50:00-05:00 | 80.08 | 1108.13 |
| ML-388928 | MAINTLOG |   | 0079 | 0079-PC-03 | PC | O079-PC-03 | COMPLETE | 2 | COMPRESSOR | V-118 | 2023-01-16T06:21:00-05:00 | 2023-01-16T10:21:00-05:00 | 2023-01-16T12:48:00-05:00 | 4.00 | 6.45 |
| ML-388936 | MAINTLOG |   | 0060 | 0060-MD-05 | MD | 0060-MD-05 | COMPLETE | 4 | LIGHTING | V-123 | 2023-01-16T11:36:00-05:00 | 2023-01-21T10:49:00-05:00 | 2023-01-21T11:37:00-05:00 | 119.22 | 120.02 |
| ML-388938 | MAINTLOG |   | 0319 | 0319-WF-01 | WF | 0319-WF-01 | COMPLETE | 3 | FAN\_MOTOR | V-140 | 2023-01-16T18:41:00-05:00 | 2023-01-18T08:36:00-05:00 | 2023-01-18T09:21:00-05:00 | 37.92 | 38.67 |
| ML-388945 | MAINTLOG |   | 0439 | 0439-WC-05 | WC | WC-05 | COMPLETE | 2 | TEMP\_HIGH | V-131 | 2023-01-16T20:12:00-05:00 | 2023-01-17T21:35:00-05:00 | 2023-03-22T10:41:00-04:00 | 25.38 | 1549.48 |
| ML-388962 | MAINTLOG |   | 0210 | 0210-RK-01 | RK | 0210-RK-01 | COMPLETE | 1 | LEAK\_REFRIG | V-140 | 2023-01-17T11:18:00-05:00 | 2023-01-17T13:39:00-05:00 | 2023-01-17T15:16:00-05:00 | 2.35 | 3.97 |
| ML-388976 | MAINTLOG |   | 0376 | 0376-DC-03 | DC | 0376-DC-03 | COMPLETE | 2 | TEMP\_HIGH | V-123 | 2023-01-18T06:47:00-05:00 | 2023-01-18T11:11:00-05:00 | 2023-02-17T12:05:00-05:00 | 4.40 | 725.30 |
| ML-388978 | MAINTLOG |   | 0270 | 0270-DC-01 | DC | 0270-DC-01 | COMPLETE | 3 | DRAIN\_WATER | V-112 | 2023-01-18T08:40:00-05:00 | 2023-01-20T14:48:00-05:00 | 2023-02-19T15:30:00-05:00 | 54.13 | 774.83 |
| ML-388995 | MAINTLOG |   | 0102 | 0102-RK-02 | RK | 0102-RK-02 | COMPLETE | 4 | OTHER | V-112 | 2023-01-18T13:57:00-05:00 | 2023-01-23T10:03:00-05:00 | 2023-01-23T11:30:00-05:00 | 116.10 | 117.55 |
| ML-389026 | MAINTLOG |   | 0102 | 0102-RF-06 | RF | 0102-RF-06 | COMPLETE | 4 | ICING\_DEFROST | V-112 | 2023-01-20T09:39:00-05:00 | 2023-01-26T11:54:00-05:00 | 2023-01-26T15:16:00-05:00 | 146.25 | 149.62 |
| ML-389028 | MAINTLOG |   | 0308 | 0308-WC-04 | WC | 0308-WC-04 | COMPLETE | 2 | TEMP\_HIGH | V-131 | 2023-01-20T10:25:00-05:00 | 2023-01-20T18:21:00-05:00 | 2023-01-20T19:36:00-05:00 | 7.93 | 9.18 |
| ML-389035 | MAINTLOG |   | 0081 | 0081-WC-01 | WC | 0081-WC-01 | COMPLETE | 2 | TEMP\_HIGH | V-140 | 2023-01-20T20:36:00-05:00 | 2023-01-22T07:56:00-05:00 | 2023-01-22T10:08:00-05:00 | 35.33 | 37.53 |

… (4,745 more rows and more columns in the original file)
