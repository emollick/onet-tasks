"""
East Grounds weekly West Nile virus (WNV) report, built to SOP-DM-04 rev. 3

HOW TO RUN (every Thursday)
  1. Put this script, corrections.csv and the five files named under SETTINGS in one folder.
     Save the new exports over the old ones. Never edit the exports themselves.
  2. Open a terminal in that folder and run, for week 33:
         python east_grounds_weekly.py --week 33
     Without --week it uses REPORT_WEEK below. Add --data FOLDER or --out FOLDER if the
     inputs or results live somewhere else.
  3. It writes the season workbook (.xlsx) and the vector index chart (.png).
  4. If it stops, it lists the records that do not join or do not make sense. Add one line per
     problem to corrections.csv, with the reason, and run it again. No results are written
     until every record joins. Warnings do not stop it; they head the Data notes tab.

First time only:  pip install pandas openpyxl matplotlib      (Python 3.9 or later)

corrections.csv columns
  source     trap_log, bench or lab
  record_id  the ID as it appears in the export: an event ID, or for the lab also a ClientPoolID
  field      the column to change, spelled as in the export
  old_value  what the export says now (the line is applied only if this still matches)
  new_value  what it should say
  reason     why, and how you know
"""

import argparse
import math
import re
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# ------------------------------------------------------------------ SETTINGS
REPORT_WEEK = 32            # MMWR week; --week on the command line overrides it
SEASON_YEAR = 2026
FIRST_WEEK = 21             # first trapping week of the season

TRAP_LOG = "trap_log_2026.csv"
BENCH_SHEET = "ID_bench_sheet_2026.xlsx"
LAB_RESULTS = "lab_pool_results_2026.csv"
REFERENCE = "reference_tables.xlsx"
CORRECTIONS = "corrections.csv"
ISSUED_TABLE = "interim_table_wk21-26_issued.xlsx"   # checked against if present; not required

# SOP section 6 action levels
WATCH, RESPONSE = 0.25, 0.50
SITE_DENSITY_LEVEL2 = 50    # CPR per gravid trap-night
# SOP section 4 pool rules
MAX_POOL, MAX_POOLS_OF_A_KIND = 50, 3

TRAPS = {"GRV": "G", "LT": "L", "BGS": "B"}
TRAP_NAMES = {"GRV": "Gravid", "LT": "CDC light", "BGS": "BG-Sentinel"}
INDEX_PAIRS = [("CPR", "GRV"), ("SAL", "LT")]        # group and the trap it is paired with
BENCH_OTHER_COLUMNS = {"EVENT ID", "ID DATE", "ID'D BY", "BF", "MALES", "NOTES"}
CHI2_95 = 3.841458820694124                          # 95% point of chi-square, 1 df


# ------------------------------------------------------------------ HELPERS
class Problems:
    """Collects errors (stop the run) and notes (go to the Data notes tab)."""
    def __init__(self):
        self.errors, self.warnings, self.notes = [], [], []

    def error(self, text):
        self.errors.append(text)

    def warn(self, text, done="Check before issuing.", week=None, site=None, record=None):
        self.warnings.append(("Warning", week, site, record, text, done))

    def note(self, kind, week, site, record, found, done):
        self.notes.append((kind, week, site, record, found, done))

    def stop_if_errors(self):
        if self.errors:
            print(f"\nSTOPPED: {len(self.errors)} problem(s). No results written.\n")
            for e in self.errors:
                print("  - " + e)
            print("\nFix by adding a line to corrections.csv (see the top of the script), "
                  "then run again.")
            sys.exit(1)


def week_one_start(year):
    """Sunday that begins MMWR week 1: the week that contains 4 January."""
    jan4 = pd.Timestamp(year, 1, 4)
    return jan4 - pd.Timedelta(days=(jan4.dayofweek + 1) % 7)


def mmwr_week(date):
    return (date.normalize() - week_one_start(SEASON_YEAR)).days // 7 + 1


def week_dates(week):
    start = week_one_start(SEASON_YEAR) + pd.Timedelta(days=7 * (week - 1))
    return start, start + pd.Timedelta(days=6)


def short_date(d):
    return f"{d:%b} {d.day}"


def clean_id(raw):
    """'stv-g-0527', 'STVG0527' -> 'STV-G-0527'. Anything else comes back as typed."""
    s = re.sub(r"[^A-Z0-9]", "", str(raw).upper())
    m = re.fullmatch(r"([A-Z]{3})([GLB])(\d{4})", s)
    return "-".join(m.groups()) if m else str(raw).strip()


def week_from_id(event_id):
    """Week implied by the month and day in an event ID, or None."""
    m = re.fullmatch(r"[A-Z]{3}-[GLB]-(\d\d)(\d\d)", event_id)
    try:
        return mmwr_week(pd.Timestamp(SEASON_YEAR, int(m.group(1)), int(m.group(2))))
    except (AttributeError, ValueError):
        return None


def after_report_week(event_id, week):
    w = week_from_id(event_id)
    return w is not None and w > week


def parse_datetime(text):
    """The tablet app changed date format at version 4.2.0, so accept both."""
    for fmt in ("%Y-%m-%d %H:%M", "%m/%d/%Y %H:%M", "%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M:%S"):
        try:
            return pd.to_datetime(text, format=fmt)
        except ValueError:
            pass
    return pd.NaT


def read_csv(path):
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return pd.read_csv(path, dtype=str, keep_default_na=False, encoding=enc)
        except UnicodeDecodeError:
            continue
    sys.exit(f"Cannot read {path}")


def need_columns(df, columns, filename):
    missing = [c for c in columns if c not in df.columns]
    if missing:
        sys.exit(f"STOPPED: {filename} has no column(s) {missing}. Has the export format changed?")


# ------------------------------------------------------------------ INFECTION RATES (SOP section 4)
def pool_loglik(p, pools):
    """Log likelihood of rate p. pools = [(females, is_positive), ...]"""
    total = 0.0
    for n, positive in pools:
        log_all_negative = n * math.log1p(-p)
        total += math.log(-math.expm1(log_all_negative)) if positive else log_all_negative
    return total


def bisect(f, lo, hi):
    """Root of f between lo and hi, where f changes sign once."""
    f_lo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (f_lo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def infection_rate(pools):
    """MIR, MLE and 95% profile-likelihood limits, as proportions. None if no pools."""
    if not pools:
        return dict(pools=0, tested=0, positive=0, mir=None, mle=None, lower=None, upper=None)
    tested = sum(n for n, _ in pools)
    positive = sum(1 for _, pos in pools if pos)
    out = dict(pools=len(pools), tested=tested, positive=positive, mir=positive / tested)
    eps = 1e-12
    if positive == 0:                      # MLE is 0; likelihood is (1-p)^tested
        out.update(mle=0.0, lower=0.0, upper=-math.expm1(-CHI2_95 / 2 / tested))
        return out
    if positive == len(pools):             # every pool positive: the likelihood rises to p = 1
        mle, peak = 1.0, 0.0
    else:
        def score(p):                      # zero at the MLE for pools of unequal size
            return sum(n / -math.expm1(n * math.log1p(-p)) for n, pos in pools if pos) - tested
        mle = bisect(score, eps, 1 - eps)
        peak = pool_loglik(mle, pools)

    def drop(p):
        return 2 * (peak - pool_loglik(p, pools)) - CHI2_95
    out.update(mle=mle, lower=bisect(drop, eps, min(mle, 1 - eps)),
               upper=1.0 if mle == 1.0 else bisect(drop, mle, 1 - eps))
    return out


# ------------------------------------------------------------------ READ THE INPUTS
def read_reference(path):
    sites = pd.read_excel(path, sheet_name="Sites").dropna(subset=["site_code"])
    species = pd.read_excel(path, sheet_name="Species").dropna(subset=["bench_code"])
    status = pd.read_excel(path, sheet_name="Status codes").dropna(subset=["status"])
    mean5 = pd.read_excel(path, sheet_name="5-yr mean")
    mean5["mmwr_week"] = pd.to_numeric(mean5["mmwr_week"], errors="coerce")
    mean5 = mean5.dropna(subset=["mmwr_week"]).set_index("mmwr_week").astype(float)
    mean5.index = mean5.index.astype(int)
    return sites, species, status, mean5


def read_bench(path, species_codes, log):
    """Stack every monthly tab. Tabs can differ in their species columns, so go by the header."""
    rows = []
    for ws in load_workbook(path, data_only=True).worksheets:
        header = None
        for n, cells in enumerate(ws.iter_rows(values_only=True), start=1):
            first = str(cells[0]).strip() if cells[0] is not None else ""
            if first.upper() == "EVENT ID":
                header = [str(c).strip() if c is not None else "" for c in cells]
                unknown = [h for h in header if h and h.upper() not in BENCH_OTHER_COLUMNS
                           and h not in species_codes]
                if unknown:
                    sys.exit(f"STOPPED: bench sheet tab {ws.title} has column(s) {unknown} that are "
                             f"not in the species table of {REFERENCE}.")
                continue
            if header is None or all(c is None for c in cells):
                continue
            if first.lower().startswith("week of") and all(c is None for c in cells[1:]):
                continue                                   # week divider
            if not first:
                log.error(f"Bench sheet tab {ws.title} row {n} has entries but no event ID.")
                continue
            row = {h: c for h, c in zip(header, cells) if h}
            row.update(tab=ws.title, row=n)
            rows.append(row)
        if header is None:
            log.warn(f"Bench sheet tab {ws.title} has no 'Event ID' header row and was not read.")
    return pd.DataFrame(rows)


def apply_corrections(path, tables, log):
    """Apply corrections.csv to the tables in memory. The export files are not touched."""
    corr = read_csv(path)
    need_columns(corr, ["source", "record_id", "field", "old_value", "new_value", "reason"], path.name)
    id_columns = {"trap_log": ["event_id"], "bench": ["Event ID"], "lab": ["CollectionID", "ClientPoolID"]}

    def same(a, b):
        a = "" if a is None or pd.isna(a) else str(a).strip()
        b = str(b).strip()
        try:
            return float(a) == float(b)
        except ValueError:
            return a.upper() == b.upper()

    # find all matches first, so that one correction cannot hide another
    todo = []
    for i, c in corr.iterrows():
        line = f"corrections.csv line {i + 2} ({c.record_id})"
        if not "".join(c).strip():
            continue
        if c.source not in tables:
            log.error(f"{line}: source must be trap_log, bench or lab, not '{c.source}'.")
            continue
        df = tables[c.source]
        if c.field not in df.columns:
            log.error(f"{line}: there is no column '{c.field}' in the {c.source} export.")
            continue
        if not c.reason.strip():
            log.error(f"{line}: no reason given. The SOP asks for one beside each correction.")
            continue
        hit = pd.Series(False, index=df.index)
        for col in id_columns[c.source]:
            hit |= df[col].map(lambda v: same(v, c.record_id))
        hit &= df[c.field].map(lambda v: same(v, c.old_value))
        if not hit.any():
            log.warn(f"{line} matched nothing in the {c.source} export, so it was not applied.",
                     "Check whether the export has since been fixed, or the line is mistyped.",
                     record=c.record_id)
            continue
        todo.append((c, hit))
    for c, hit in todo:
        df = tables[c.source]
        if df[c.field].dtype != object:
            df[c.field] = df[c.field].astype(object)
        new = c.new_value
        if c.source == "bench" and re.fullmatch(r"-?\d+(\.\d+)?", new.strip()):
            new = float(new)
        df.loc[hit, c.field] = new
        eid = clean_id(c.new_value)
        if week_from_id(eid) is None:
            eid = clean_id(c.record_id)
        log.note("Correction", week_from_id(eid), eid[:3] if week_from_id(eid) else None, c.record_id,
                 f"{c.source}, {c.field}: {c.old_value} changed to {c.new_value} "
                 f"({int(hit.sum())} row{'s' if hit.sum() > 1 else ''}). {c.reason}",
                 "Corrected from corrections.csv; export not edited.")


# ------------------------------------------------------------------ CLEAN AND JOIN
def clean_trap_log(raw, sites, status, week, log):
    t = raw.copy()
    t["event_id"] = t["event_id"].map(clean_id)
    t["set_dt"] = t["set_dt"].map(parse_datetime)
    t["pickup_text"] = t["pickup_dt"]
    t["pickup_dt"] = t["pickup_dt"].map(parse_datetime)
    t["synced_at"] = pd.to_datetime(t["synced_at"], errors="coerce")

    # latest sync is the record
    t["_order"] = range(len(t))
    t = t.sort_values(["synced_at", "_order"])
    for eid, g in t[t.duplicated("event_id", keep=False)].groupby("event_id"):
        if after_report_week(eid, week):
            continue
        old, new = g.iloc[0], g.iloc[-1]
        changed = [f"{c} {old[c] or '(blank)'} to {new[c] or '(blank)'}"
                   for c in ("set_dt", "pickup_dt", "nights", "status", "catch_bag", "notes")
                   if str(old[c]) != str(new[c])]
        log.note("Duplicate sync removed", week_from_id(eid), eid[:3], eid,
                 f"Synced {len(g)} times. " + ("Latest sync changed " + "; ".join(changed) + "."
                                               if changed else "Copies identical."),
                 f"Kept the sync of {new['synced_at']:%Y-%m-%d %H:%M}; removed {len(g) - 1}.")
    t = t.drop_duplicates("event_id", keep="last")

    # a trap that was not set takes its scheduled set date
    t["date"] = t["pickup_dt"].where(t["status"] != "NS", t["set_dt"])
    t["week"] = [mmwr_week(d) if pd.notna(d) else None for d in t["date"]]
    keep = [not (w > week if pd.notna(w) else after_report_week(e, week))
            for w, e in zip(t["week"], t["event_id"])]
    t = t[keep].copy()

    valid = dict(zip(status["status"], status["valid_for_abundance"].str.strip().str.lower() == "yes"))
    known_sites = set(sites["site_code"])
    for _, r in t.iterrows():
        where = f"Trap log {r.event_id}"
        if r.site_code not in known_sites:
            log.error(f"{where}: site '{r.site_code}' is not in the site table.")
        if r.trap_type not in TRAPS:
            log.error(f"{where}: trap type '{r.trap_type}' is not GRV, LT or BGS.")
        if r.status not in valid:
            log.error(f"{where}: status '{r.status}' is not in the status table.")
        if r.catch_bag not in ("Y", "N"):
            log.error(f"{where}: catch_bag is '{r.catch_bag}', expected Y or N.")
        if pd.isna(r.date):
            log.error(f"{where}: cannot read the date ('{r.pickup_text}').")
            continue
        expected = f"{r.site_code}-{TRAPS.get(r.trap_type, '?')}-{r.date:%m%d}"
        if r.event_id != expected:
            log.error(f"{where}: the ID does not match its site, trap and pickup date ({expected}).")
        if r.status != "NS":
            nights = (r.pickup_dt.normalize() - r.set_dt.normalize()).days if pd.notna(r.set_dt) else None
            if str(r.nights).strip() != str(nights):
                log.error(f"{where}: nights is '{r.nights}' but the set and pickup dates give {nights}.")
            elif nights < 1:
                log.error(f"{where}: {nights} trap-nights. Check the set and pickup dates.")
    log.stop_if_errors()
    t["nights"] = t["nights"].astype(int)
    t["week"] = t["week"].astype(int)
    t["valid"] = t["status"].map(valid)
    if not (t["week"] == week).any():
        sys.exit(f"STOPPED: the trap log has no collections for week {week}. Is the new export in place?")
    early = t[t["week"] < FIRST_WEEK]
    if len(early):
        log.warn(f"{len(early)} collections are before week {FIRST_WEEK} and are not reported.",
                 "Check FIRST_WEEK in the script settings.")

    # were all scheduled traps logged?
    logged = set(zip(t["week"], t["site_code"], t["trap_type"]))
    for w in range(FIRST_WEEK, week + 1):
        for _, s in sites.iterrows():
            for trap in [x.strip() for x in str(s["traps"]).split(",")]:
                if (w, s["site_code"], trap) not in logged:
                    log.warn(f"No {TRAP_NAMES.get(trap, trap)} record in the trap log for {s['site_code']} "
                             f"in week {w}.", "No trap-nights counted. Ask the crew.", w, s["site_code"])
    return t


def clean_bench(raw, trap_log, species_codes, week, log):
    b = raw.copy()
    b["event_id"] = b["Event ID"].map(clean_id)
    b = b[[not after_report_week(e, week) for e in b["event_id"]]].copy()
    for original, eid in zip(b["Event ID"], b["event_id"]):
        if str(original) != eid and str(original).strip().upper() == eid:
            log.note("ID tidied", week_from_id(eid), eid[:3], str(original),
                     "Bench sheet event ID typed in lower case.", f"Read as {eid}.")
    for col in [c for c in b.columns if c in species_codes] + ["BF", "Males"]:
        bad = b[col].map(lambda v: v is not None and not pd.isna(v)
                         and not (isinstance(v, (int, float)) and v >= 0 and float(v).is_integer()))
        for _, r in b[bad].iterrows():
            log.error(f"Bench sheet {r['Event ID']} (tab {r.tab} row {r.row}): {col} is "
                      f"'{r[col]}', not a whole number.")
        b.loc[bad, col] = 0
        b[col] = pd.to_numeric(b[col]).fillna(0).astype(int)
    for eid, g in b[b.duplicated("event_id", keep=False)].groupby("event_id"):
        places = ", ".join(f"{r.tab} row {r.row}" for r in g.itertuples())
        log.error(f"Bench sheet {eid} appears {len(g)} times ({places}).")
    known = dict(zip(trap_log["event_id"], trap_log["catch_bag"]))
    for _, r in b.iterrows():
        if r.event_id not in known:
            log.error(f"Bench sheet {r['Event ID']} (tab {r.tab} row {r.row}) is not in the trap log.")
        elif known[r.event_id] == "N":
            log.error(f"Bench sheet {r['Event ID']} has counts, but the trap log says catch_bag = N.")
    for eid, bag in known.items():
        if bag == "Y" and eid not in set(b["event_id"]):
            log.error(f"Trap log {eid} has a catch (catch_bag = Y) but no bench sheet row.")
    return b


def clean_lab(raw, trap_log, species, week, log):
    p = raw.copy()
    p["event_id"] = p["CollectionID"].map(clean_id)
    p = p[[not after_report_week(e, week) for e in p["event_id"]]].copy()
    group = dict(zip(species["lab_name"].dropna(), species.loc[species["lab_name"].notna(), "report_group"]))
    info = trap_log.set_index("event_id")
    for _, r in p.iterrows():
        where = f"Lab pool {r.ClientPoolID} ({r.CollectionID})"
        if r.event_id not in info.index:
            log.error(f"{where}: the collection is not in the trap log.")
        if r.Species not in group:
            log.error(f"{where}: species '{r.Species}' is not a lab name in the species table.")
        if r.WNV_Result not in ("Negative", "POSITIVE", "Inconclusive", "Not tested"):
            log.error(f"{where}: result '{r.WNV_Result}' is not one the SOP covers.")
        if not re.fullmatch(r"[1-9]\d*", r.NumFemales.strip()):
            log.error(f"{where}: NumFemales is '{r.NumFemales}'.")
        if not re.fullmatch(r"[1-9]\d*", r.ReportVer.strip()):
            log.error(f"{where}: ReportVer is '{r.ReportVer}'.")
    for pid, g in p.groupby("ClientPoolID"):
        if g["ReportVer"].duplicated().any():
            log.error(f"Lab pool {pid}: the same report version appears twice.")
        if len(g[["event_id", "Species", "NumFemales"]].drop_duplicates()) > 1:
            log.error(f"Lab pool {pid}: collection, species or number changes between versions.")
    log.stop_if_errors()

    p["ReportVer"] = p["ReportVer"].astype(int)
    p["NumFemales"] = p["NumFemales"].astype(int)
    p["group"] = p["Species"].map(group)
    for c in ("week", "site_code", "trap_type", "status", "valid"):
        p[c] = p["event_id"].map(info[c])
    p = p.sort_values(["ClientPoolID", "ReportVer"])
    final = p.drop_duplicates("ClientPoolID", keep="last").copy()
    for _, r in p[p.duplicated("ClientPoolID", keep="last")].iterrows():
        f = final[final["ClientPoolID"] == r.ClientPoolID].iloc[0]
        log.note("Superseded result removed", r.week, r.site_code, r.ClientPoolID,
                 f"{r.event_id}, {r.group}, {r.NumFemales} female{'s' if r.NumFemales > 1 else ''}: version {r.ReportVer} {r.WNV_Result}.",
                 f"Replaced by version {f.ReportVer}: {f.WNV_Result}.")
    final["used"] = final["WNV_Result"].isin(["Negative", "POSITIVE"])
    final["positive"] = final["WNV_Result"] == "POSITIVE"
    for _, r in final[~final["used"]].iterrows():
        log.note("Pool left out", r.week, r.site_code, r.ClientPoolID,
                 f"{r.event_id}, {r.group}, {r.NumFemales} female{'s' if r.NumFemales > 1 else ''}: final "
                 f"result {r.WNV_Result}" + (f" ({r.Comment})." if r.Comment else "."),
                 "Left out of infection rates, the index and site status.")
    return final


def cross_check_pools(b, pools, species, trap_log, log):
    """Females pooled should equal females counted, less blood-fed. Differences are warnings."""
    testable = species[species["sent_for_testing"].astype(str).str.lower().str.startswith("yes")].copy()
    testable["min"] = testable["sent_for_testing"].astype(str).str.extract(r"(\d+)")[0].fillna(1).astype(int)
    main_cpr = species.loc[species["bench_code"] == "CXPR", "lab_name"].iloc[0]
    # pipiens and restuans have no lab name of their own: they are pooled as pipiens/restuans
    testable["lab_name"] = testable["lab_name"].fillna(main_cpr)
    info = trap_log.set_index("event_id")
    sent = pools.groupby(["event_id", "Species"])["NumFemales"].agg(["sum", "count", "max"])
    differences = 0
    for _, r in b.iterrows():
        for name, g in testable.groupby("lab_name", sort=False):
            count = sum(r.get(c, 0) for c in g["bench_code"])
            if name == main_cpr:
                count -= r["BF"]
            if count < g["min"].min():
                count = 0
            expected = min(count, MAX_POOL * MAX_POOLS_OF_A_KIND)
            got = sent.loc[(r.event_id, name)] if (r.event_id, name) in sent.index else None
            total = int(got["sum"]) if got is not None else 0
            if total != expected:
                differences += 1
                log.warn(f"{r.event_id} {name}: bench sheet gives {expected} females to pool, lab reports "
                         f"{total}." + (" No pools back yet?" if total == 0 else ""),
                         "Check the bench count or the lab report.", info.at[r.event_id, "week"],
                         r.event_id[:3], r.event_id)
            elif got is not None and (got["max"] > MAX_POOL or got["count"] > MAX_POOLS_OF_A_KIND):
                log.warn(f"{r.event_id} {name}: {int(got['count'])} pools, largest {int(got['max'])}. The SOP "
                         f"allows {MAX_POOLS_OF_A_KIND} pools of up to {MAX_POOL}.",
                         week=info.at[r.event_id, "week"], site=r.event_id[:3], record=r.event_id)
    if differences == 0:
        log.note("Check", None, None, None, "Females counted on the bench sheet, less blood-fed Culex, against "
                 "females in the lab pools, for every collection and lab species.", "All agree.")


# ------------------------------------------------------------------ CALCULATIONS
def build_abundance(trap_log, b, species, week):
    """Females per trap-night for every week, trap type and report group. OK collections only."""
    groups = list(dict.fromkeys(species["report_group"]))
    names = {g: " / ".join(species.loc[species["report_group"] == g, "species"]) for g in groups}
    names["CPR"] = "Culex pipiens/restuans group, incl. damaged Culex"
    codes = {g: [c for c in species.loc[species["report_group"] == g, "bench_code"] if c in b] for g in groups}
    counts = b.set_index("event_id")
    grouped = pd.DataFrame({g: counts[codes[g]].sum(axis=1) for g in groups})
    v = trap_log[trap_log["valid"]].join(grouped, on="event_id")
    v[groups] = v[groups].fillna(0)                  # valid trap, nothing caught: a true zero
    rows = []
    for w in range(FIRST_WEEK, week + 1):
        for trap in TRAPS:
            x = v[(v["week"] == w) & (v["trap_type"] == trap)]
            nights = int(x["nights"].sum())
            for g in groups:
                females = int(x[g].sum())
                rows.append(dict(week=w, trap_type=trap, group=g, name=names[g], collections=len(x),
                                 nights=nights, females=females,
                                 density=females / nights if nights else None))
    return pd.DataFrame(rows), v


def program_level(vi):
    if vi is None:
        return "no data"
    return "Response" if vi >= RESPONSE else "Watch" if vi >= WATCH else "Routine"


def build_weekly(abundance, pools, mean5, week):
    a = abundance.set_index(["week", "trap_type", "group"])
    rows, footnotes = [], []
    for w in range(FIRST_WEEK, week + 1):
        start, end = week_dates(w)
        r = {"MMWR week": w, "Dates": f"{short_date(start)} - {short_date(end)}"}
        for g, trap, trap_label, per in (("CPR", "GRV", "Gravid", "gravid"), ("SAL", "LT", "Light", "light"),
                                         ("ALB", "BGS", "BGS", "BGS")):
            x = a.loc[(w, trap, g)]
            r[f"{trap_label} trap-nights"] = int(x["nights"])
            r[f"{g} females"] = int(x["females"])
            r[f"{g} per {per} night"] = x["density"] if x["nights"] else None
        rates = {}
        for g in ("CPR", "SAL"):
            x = pools[(pools["week"] == w) & (pools["group"] == g) & pools["used"]]
            k = rates[g] = infection_rate(list(zip(x["NumFemales"].tolist(), x["positive"].tolist())))
            r.update({f"{g} pools tested": k["pools"], f"{g} females tested": k["tested"],
                      f"{g} pools positive": k["positive"]})
            for label, key in (("MIR", "mir"), ("MLE", "mle"), ("MLE lower", "lower"), ("MLE upper", "upper")):
                r[f"{g} {label}"] = None if k[key] is None else k[key] * 1000
        vi = 0.0
        for g, trap in INDEX_PAIRS:
            density = a.loc[(w, trap, g), "density"]
            if rates[g]["mle"] is None:
                footnotes.append(f"Week {w}: no {g} pools tested, so {g} adds nothing to the vector index.")
            elif pd.isna(density):
                footnotes.append(f"Week {w}: no valid {TRAP_NAMES[trap].lower()} collections, so the vector "
                                 f"index cannot be calculated.")
                vi = None
            elif vi is not None:
                vi += density * rates[g]["mle"]
        r["Vector index"] = vi
        five = mean5.loc[w] if w in mean5.index else None
        for label, col in (("5-yr mean CPR per gravid night", "CPR_per_gravid_night"),
                           ("5-yr mean CPR MLE", "CPR_MLE_per_1000"), ("5-yr mean vector index", "vector_index")):
            r[label] = None if five is None else five[col]
        r["Program level"] = program_level(vi)
        rows.append(r)
    return pd.DataFrame(rows, dtype=object), footnotes


def build_site_status(valid, pools, sites, week):
    rows = []
    for _, s in sites.iterrows():
        code = s["site_code"]
        x = valid[(valid["site_code"] == code) & (valid["week"] == week) & (valid["trap_type"] == "GRV")]
        density = x["CPR"].sum() / x["nights"].sum() if len(x) else None
        pos = pools[(pools["site_code"] == code) & pools["positive"] & pools["group"].isin(["CPR", "SAL"])
                    & pools["week"].isin([week - 1, week])]
        n = len(pos)
        high = density is not None and density >= SITE_DENSITY_LEVEL2
        level = 3 if n >= 2 else 2 if n == 1 or high else 1
        why = [f"{r.group} {r.event_id}, week {r.week}" for r in pos.itertuples()]
        basis = []
        if why:
            basis.append(f"{n} positive pool{'s' if n > 1 else ''}: "
                         + "; ".join(f"{k} (x{why.count(k)})" if why.count(k) > 1 else k
                                     for k in dict.fromkeys(why)))
        if high:
            basis.append(f"CPR at or above {SITE_DENSITY_LEVEL2} per gravid trap-night")
        if density is None:
            basis.append("no valid gravid collection this week, level set from pools alone")
        rows.append(dict(code=code, name=s["site_name"], ward=int(s["ward"]), density=density, positives=n,
                         level=level, starred=density is None,
                         action={3: "Adulticide consult", 2: "Larvicide and source check", 1: "Routine"}[level],
                         basis=". ".join(t[0].upper() + t[1:] for t in basis) or "Neither rule met"))
    return sorted(rows, key=lambda r: -r["level"])      # highest level first, then site-table order


def compare_with_issued(path, weekly, log):
    """Numbers already sent out should not move. Compare at the rounding they were issued with."""
    ws = load_workbook(path, data_only=True).active
    rows = list(ws.iter_rows(values_only=True))
    h = next((i for i, r in enumerate(rows) if r[0] == "MMWR week"), None)
    if h is None:
        log.warn(f"{path.name}: no 'MMWR week' header row found, so it was not compared.")
        return
    mine = weekly.set_index("MMWR week")
    n = bad = 0
    weeks = []
    for r in rows[h + 1:]:
        if not isinstance(r[0], int) or r[0] not in mine.index:
            continue
        weeks.append(r[0])
        for label, issued in zip(rows[h][1:], r[1:]):
            if label not in mine.columns or not isinstance(issued, (int, float)):
                continue
            now = mine.at[r[0], label]
            places = 3 if label == "Vector index" else 1 if " per " in label else 2 if " M" in label else 0
            n += 1
            if now is None or abs(now - issued) > 0.5 * 10 ** -places + 1e-9:
                bad += 1
                log.warn(f"Week {r[0]} {label}: issued as {issued}, now "
                         f"{'no data' if now is None else round(now, places)}.",
                         "An issued number has changed. Find out why before sending.", r[0])
    if weeks and not bad:
        log.note("Check", None, None, None, f"Weeks {min(weeks)}-{max(weeks)} against the issued table "
                 f"({path.name}), {n} values.", "All agree at the issued rounding.")


# ------------------------------------------------------------------ WORKBOOK (SOP section 7)
HEAD_FILL = PatternFill("solid", fgColor="DDE7E0")
LEVEL_FILL = {"Watch": "FCE8B2", "Response": "F4B6A6", 2: "FCE8B2", 3: "F4B6A6"}
THIN = Side(style="thin", color="9AA8A0")


def write_sheet(wb, title, heading, sub, columns, rows, freeze, notes=(), wrap=()):
    """columns = [(header, width, number format or None), ...]"""
    ws = wb.create_sheet(title)
    ws["A1"], ws["A2"] = heading, sub
    ws["A1"].font, ws["A2"].font = Font(name="Calibri", bold=True, size=13), Font(name="Calibri", size=10, color="555555")
    for j, (name, width, _) in enumerate(columns, start=1):
        c = ws.cell(4, j, name)
        c.font, c.fill = Font(name="Calibri", bold=True, size=10), HEAD_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        c.border = Border(bottom=THIN)
        ws.column_dimensions[get_column_letter(j)].width = width
    ws.row_dimensions[4].height = 44
    for i, row in enumerate(rows, start=5):
        for j, value in enumerate(row, start=1):
            if value is not None and not isinstance(value, str) and pd.isna(value):
                value = None
            if isinstance(value, pd.Timestamp):
                value = value.to_pydatetime()
            elif hasattr(value, "item"):
                value = value.item()
            c = ws.cell(i, j, value)
            fmt = columns[j - 1][2]
            if fmt and not isinstance(value, str):
                c.number_format = fmt
            c.alignment = Alignment(wrap_text=j in wrap, vertical="top" if wrap else None,
                                    horizontal="center" if columns[j - 1][0] == "MMWR week" else None)
    for k, text in enumerate(notes, start=len(rows) + 6):
        ws.cell(k, 1, text).font = Font(name="Calibri", size=10, color="555555")
    ws.freeze_panes = freeze
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "4:4"
    return ws


def write_workbook(path, week, weekly, footnotes, site_rows, abundance, trap_log, b, pools, sites, species, log):
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = ""
    name = dict(zip(sites["site_code"], sites["site_name"]))
    span = f"Weeks {FIRST_WEEK}-{week}, {SEASON_YEAR}"
    _, end = week_dates(week)
    prev = week - 1

    # Weekly index
    def fmt(col):
        if "vector index" in col.lower():
            return "0.000"
        if "MIR" in col or "MLE" in col:
            return "0.00"
        return "0.0" if " per " in col else "0"
    widths = {"Dates": 16, "Program level": 12}
    cols = [(c, widths.get(c, 10.5), None if c in widths else fmt(c)) for c in weekly.columns]
    rows = [[("no data" if v is None and not c.startswith("5-yr") else v) for c, v in zip(weekly.columns, r)]
            for r in weekly.itertuples(index=False)]
    notes = footnotes + [
        f"Program level from the vector index before rounding: Routine below {WATCH:.2f}, Watch {WATCH:.2f} to below "
        f"{RESPONSE:.2f}, Response {RESPONSE:.2f} or more.",
        "MLE limits are the 95% profile-likelihood interval. Cells hold unrounded values and show the rounding in the SOP.",
        "CPR = Culex pipiens, Cx. restuans, the combined category and damaged Culex. SAL = Cx. salinarius. "
        "ALB = Aedes albopictus (not in the index)."]
    ws = write_sheet(wb, "Weekly index", f"East Grounds Partnership: West Nile surveillance {SEASON_YEAR}, weekly index",
                     f"Weeks {FIRST_WEEK}-{week}, collections through {end:%B} {end.day}. Infection rates are per 1,000 females.",
                     cols, rows, "C5", notes)
    for i in range(5, 5 + len(rows)):
        c = ws.cell(i, len(cols))
        c.alignment = Alignment(horizontal="center")
        if c.value in LEVEL_FILL:
            c.fill = PatternFill("solid", fgColor=LEVEL_FILL[c.value])

    # Site status
    rows = [[r["code"], r["name"], r["ward"], "no data" if r["density"] is None else r["density"], r["positives"],
             f"{r['level']}*" if r["starred"] else r["level"], r["action"], r["basis"]] for r in site_rows]
    notes = ["Level 3: two or more positive CPR or SAL pools in the two weeks. Level 2: one positive pool, or CPR at "
             f"{SITE_DENSITY_LEVEL2} or more per gravid trap-night in the report week. Level 1: neither.",
             "Positive pools from failed traps count, as in the infection rates."]
    if any(r["starred"] for r in site_rows):
        notes.insert(0, "* No valid gravid collection in the report week; level set from pools alone.")
    ws = write_sheet(wb, "Site status", f"Site status, week {week} ({' - '.join(short_date(d) for d in week_dates(week))}, {SEASON_YEAR})",
                     f"Positive pools are counted over weeks {prev} and {week} combined. Highest level first.",
                     [("Site", 8, None), ("Name", 34, None), ("Ward", 7, "0"), ("CPR per gravid trap-night", 13, "0.0"),
                      (f"Positive pools, weeks {prev}-{week}", 13, "0"), ("Level", 8, "0"), ("Action", 26, None),
                      ("Basis", 70, None)], rows, "C5", notes, wrap=(8,))
    for i, r in enumerate(site_rows, start=5):
        for j in (3, 4, 5, 6):
            ws.cell(i, j).alignment = Alignment(horizontal="center", vertical="top")
        ws.cell(i, 6).font = Font(name="Calibri", bold=True)
        if r["level"] in LEVEL_FILL:
            ws.cell(i, 6).fill = PatternFill("solid", fgColor=LEVEL_FILL[r["level"]])

    # Abundance
    write_sheet(wb, "Abundance", "Females per trap-night by week, trap type and report group",
                f"{span}. OK collections only; a valid trap that caught nothing counts as zero.",
                [("MMWR week", 9, "0"), ("Trap type", 9, None), ("Report group", 9, None), ("Species in group", 48, None),
                 ("Valid collections", 11, "0"), ("Trap-nights", 11, "0"), ("Females", 10, "0"),
                 ("Females per trap-night", 12, "0.0")],
                [[*r[:-1], "no data" if pd.isna(r[-1]) else r[-1]] for r in abundance.itertuples(index=False)], "A5")

    # Collections
    codes = [c for c in species["bench_code"] if c in b.columns]
    females = dict(zip(b["event_id"], b[codes].sum(axis=1)))
    bloodfed = dict(zip(b["event_id"], b["BF"]))
    site_order = {s: i for i, s in enumerate(sites["site_code"])}
    trap_order = {k: i for i, k in enumerate(TRAPS)}
    t = trap_log.assign(_s=trap_log["site_code"].map(site_order), _t=trap_log["trap_type"].map(trap_order))
    t = t[t["week"] >= FIRST_WEEK].sort_values(["week", "date", "_s", "_t"],
                                               key=lambda s: s.dt.normalize() if s.name == "date" else s)
    dt = "yyyy-mm-dd hh:mm"
    write_sheet(wb, "Collections", "Clean trap log, one row per collection",
                f"{span}. {len(t)} collections, {int(t['valid'].sum())} valid for abundance. A trap not set takes its scheduled set date.",
                [("Event ID", 13, None), ("MMWR week", 8, "0"), ("Site", 7, None), ("Site name", 32, None),
                 ("Trap type", 8, None), ("Trap ID", 11, None), ("Set", 16, dt), ("Pickup", 16, dt),
                 ("Trap-nights", 8, "0"), ("Status", 8, None), ("Valid for abundance", 11, None), ("Catch bag", 8, None),
                 ("Females, all species", 10, "0"), ("Blood-fed Culex (not pooled)", 12, "0"), ("Tech", 7, None),
                 ("Field notes", 56, None)],
                [[r.event_id, r.week, r.site_code, name[r.site_code], r.trap_type, r.trap_id, r.set_dt, r.pickup_dt,
                  r.nights, r.status, "Yes" if r.valid else "No", r.catch_bag, females.get(r.event_id, 0),
                  bloodfed.get(r.event_id, 0), r.tech, r.notes or None] for r in t.itertuples()], "B5")

    # Counts
    sp = species.set_index("bench_code")
    bench = b.set_index("event_id")
    rows = [[r.event_id, r.week, r.site_code, r.trap_type, "Yes" if r.valid else "No", c, sp.at[c, "species"],
             sp.at[c, "report_group"], int(bench.at[r.event_id, c])]
            for r in t.itertuples() if r.event_id in bench.index for c in codes if bench.at[r.event_id, c] > 0]
    write_sheet(wb, "Counts", "Clean bench counts, one row per collection and species code",
                f"{span}. Females only. Species not seen in a collection have no row. Blood-fed Culex are included in the counts.",
                [("Event ID", 13, None), ("MMWR week", 8, "0"), ("Site", 7, None), ("Trap type", 8, None),
                 ("Valid for abundance", 11, None), ("Species code", 10, None), ("Species", 31, None),
                 ("Report group", 9, None), ("Females", 9, "0")], rows, "B5")

    # Pools
    day = "yyyy-mm-dd"
    lab_date = lambda s: pd.to_datetime(s, format="%d-%b-%y", errors="coerce") if s else None
    x = pools[pools["week"] >= FIRST_WEEK]
    write_sheet(wb, "Pools", "Pools, final result only",
                f"{span}. {len(x)} pools, {int(x['used'].sum())} used in the rates, {int(x['positive'].sum())} positive.",
                [("Pool ID", 10, None), ("Lab no.", 11, None), ("Event ID", 13, None), ("MMWR week", 8, "0"),
                 ("Site", 7, None), ("Trap type", 8, None), ("Trap status", 8, None), ("Species (lab)", 24, None),
                 ("Report group", 9, None), ("Females", 9, "0"), ("Received", 11, day), ("Tested", 11, day),
                 ("Ct", 8, "0.00"), ("Final result", 13, None), ("Report version", 9, "0"), ("Used in rates", 8, None),
                 ("Lab comment", 30, None)],
                [[r.ClientPoolID, r.LabNo, r.event_id, r.week, r.site_code, r.trap_type, r.status, r.Species, r.group,
                  r.NumFemales, lab_date(r.DateReceived), lab_date(r.DateTested), float(r.WNV_Ct) if r.WNV_Ct else None,
                  r.WNV_Result, r.ReportVer, "Yes" if r.used else "No", r.Comment or None] for r in x.itertuples()], "B5")

    # Data notes
    order = ["Correction", "ID tidied", "Duplicate sync removed", "Superseded result removed", "Pool left out",
             "Invalid collection", "Check", "Reading the inputs"]
    notes = log.warnings + sorted(log.notes, key=lambda n: (order.index(n[0]), n[1] or 0))
    tally = ", ".join(f"{k.lower()} {sum(n[0] == k for n in notes)}" for k in order[:6])
    write_sheet(wb, "Data notes", "Data notes",
                f"{span}. {len(log.warnings)} warning(s). Rows below: {tally}.",
                [("Type", 25, None), ("MMWR week", 8, "0"), ("Site", 7, None), ("Record", 14, None),
                 ("What was found", 82, None), ("What was done", 56, None)], [list(n) for n in notes], "A5",
                wrap=(5, 6))
    for ws in wb:
        if ws.title not in ("Weekly index", "Site status"):
            ws.auto_filter.ref = f"A4:{get_column_letter(ws.max_column)}{ws.max_row}"
    save(lambda: wb.save(path), path)


def save(action, path):
    try:
        action()
    except PermissionError:
        sys.exit(f"STOPPED: cannot write {path}. Is it open in another program? Close it and run again.")


# ------------------------------------------------------------------ CHART
def draw_chart(path, weekly, week):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = ["DejaVu Sans"]
    green, grey = "#1B6B5A", "#7A7A7A"
    x = weekly["MMWR week"].astype(int).tolist()
    vi = [math.nan if v is None else v for v in weekly["Vector index"]]
    five = [math.nan if v is None else v for v in weekly["5-yr mean vector index"]]
    now, usual = vi[-1], five[-1]

    fig, ax = plt.subplots(figsize=(12, 6.75), dpi=200)
    fig.subplots_adjust(left=0.07, right=0.855, top=0.83, bottom=0.17)
    top = max([v for v in vi + five if not math.isnan(v)] + [RESPONSE]) * 1.15
    right = x[-1] + 0.35
    for y, label in ((WATCH, f"Watch, {WATCH:.2f}"), (RESPONSE, f"Response, {RESPONSE:.2f}")):
        ax.axhline(y, color="#B5651D", lw=1.2, ls=(0, (5, 4)), zorder=1)
        ax.text(x[0] - 0.25, y + top * 0.012, label, color="#B5651D", fontsize=12, va="bottom")
    ax.plot(x, five, color=grey, lw=2.5, marker="o", ms=5, zorder=2, clip_on=False)
    ax.plot(x, vi, color=green, lw=3.5, marker="o", ms=8, zorder=3, clip_on=False)

    # label the line ends, nudged apart if they would overlap
    y1, y2 = (now if not math.isnan(now) else 0), (usual if not math.isnan(usual) else None)
    if y2 is not None and abs(y1 - y2) < top * 0.13:
        mid, half = (y1 + y2) / 2, top * 0.065
        y1, y2 = (mid + half, mid - half) if y1 >= y2 else (mid - half, mid + half)
        shift = max(0, top * 0.03 - min(y1, y2))
        y1, y2 = y1 + shift, y2 + shift
    ax.text(right, y1, f"{SEASON_YEAR}\n" + ("no data" if math.isnan(now) else f"{now:.3f}"),
            color=green, fontsize=14, fontweight="bold", va="center")
    if y2 is not None:
        ax.text(right, y2, f"Five-year mean\n{usual:.3f}", color="#5F5F5F", fontsize=13, va="center")

    if math.isnan(now):
        title = f"No vector index for week {week}"
    else:
        title = f"West Nile vector index was {now:.3f} in week {week}"
        level = program_level(now)
        if not math.isnan(usual) and usual > 0:
            ratio = now / usual
            title += (f", {ratio:.1f} times the five-year mean" if ratio >= 1.05 else
                      ", about the five-year mean" if ratio > 0.95 else ", below the five-year mean")
        ax.set_title(f"East Grounds, {SEASON_YEAR} season, weeks {x[0]} to {week}. "
                     f"Program level for week {week}: {level}.",
                     loc="left", fontsize=13, color="#444444", pad=10)
    fig.text(0.07, 0.925, title, fontsize=18, fontweight="bold", color="#222222", ha="left")
    ax.set_xlim(x[0] - 0.4, x[-1] + 0.2)
    ax.set_ylim(0, top)
    ax.set_xticks(x, [f"{w}\n{short_date(week_dates(w)[0])}" for w in x], fontsize=11)
    ax.tick_params(axis="y", labelsize=12)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.1f}")
    ax.tick_params(length=0)
    ax.tick_params(axis="x", pad=8)
    ax.set_xlabel("MMWR week and the Sunday it begins", fontsize=12, labelpad=8)
    ax.set_ylabel("Vector index", fontsize=12)
    ax.grid(axis="y", color="#E6E6E6", lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.text(0.07, 0.025, "Vector index: estimated infected Culex females per trap-night (abundance x infection rate). "
             f"Five-year mean: {SEASON_YEAR - 5}-{SEASON_YEAR - 1}, same ten sites.", fontsize=10.5, color="#666666")
    save(lambda: fig.savefig(path), path)
    plt.close(fig)


# ------------------------------------------------------------------ MAIN
def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="East Grounds weekly West Nile report (SOP-DM-04)")
    ap.add_argument("--week", type=int, default=REPORT_WEEK, help=f"MMWR report week (default {REPORT_WEEK})")
    ap.add_argument("--data", type=Path, default=here, help="folder with the exports (default: script folder)")
    ap.add_argument("--corrections", type=Path, default=here / CORRECTIONS, help="corrections list (.csv)")
    ap.add_argument("--out", type=Path, default=here, help="folder for the results (default: script folder)")
    a = ap.parse_args()
    week = a.week
    if not FIRST_WEEK <= week <= 53:
        sys.exit(f"STOPPED: week {week} is outside the season (it starts in week {FIRST_WEEK}).")
    for f in [a.data / x for x in (TRAP_LOG, BENCH_SHEET, LAB_RESULTS, REFERENCE)] + [a.corrections]:
        if not f.exists():
            sys.exit(f"STOPPED: cannot find {f}")

    log = Problems()
    sites, species, status, mean5 = read_reference(a.data / REFERENCE)
    codes = list(species["bench_code"])
    raw_log, raw_lab = read_csv(a.data / TRAP_LOG), read_csv(a.data / LAB_RESULTS)
    need_columns(raw_log, ["event_id", "site_code", "trap_type", "trap_id", "set_dt", "pickup_dt", "nights", "status",
                           "catch_bag", "tech", "notes", "synced_at"], TRAP_LOG)
    need_columns(raw_lab, ["LabNo", "ClientPoolID", "CollectionID", "Species", "NumFemales", "DateReceived",
                           "DateTested", "WNV_Ct", "WNV_Result", "ReportVer", "Comment"], LAB_RESULTS)
    raw_bench = read_bench(a.data / BENCH_SHEET, codes, log)
    apply_corrections(a.corrections, {"trap_log": raw_log, "bench": raw_bench, "lab": raw_lab}, log)

    trap_log = clean_trap_log(raw_log, sites, status, week, log)
    b = clean_bench(raw_bench, trap_log, codes, week, log)
    pools = clean_lab(raw_lab, trap_log, species, week, log)
    cross_check_pools(b, pools, species, trap_log, log)

    meaning = dict(zip(status["status"], status["meaning"]))
    used = pools[pools["used"]].groupby("event_id").size()
    for r in trap_log[~trap_log["valid"]].itertuples():
        n = used.get(r.event_id, 0)
        log.note("Invalid collection", r.week, r.site_code, r.event_id,
                 f"{TRAP_NAMES[r.trap_type]} trap, status {r.status}: {meaning[r.status]}."
                 + (f" Field note: {r.notes}." if r.notes else ""),
                 "Females and trap-nights left out of abundance. "
                 + (f"Its {n} tested pool{'s' if n > 1 else ''} still used." if n else "No tested pools."))
    log.note("Reading the inputs", None, None, None, "A species with no column on a bench sheet tab (for example AEJAP on "
             "MAY-JUN).", "Read as none seen, the same as a blank.")

    abundance, valid = build_abundance(trap_log, b, species, week)
    weekly, footnotes = build_weekly(abundance, pools, mean5, week)
    site_rows = build_site_status(valid, pools, sites, week)
    if (a.data / ISSUED_TABLE).exists():
        compare_with_issued(a.data / ISSUED_TABLE, weekly, log)

    a.out.mkdir(parents=True, exist_ok=True)
    book = a.out / f"East_Grounds_season_{SEASON_YEAR}_wk{FIRST_WEEK}-{week}.xlsx"
    chart = a.out / f"East_Grounds_vector_index_{SEASON_YEAR}_wk{week}.png"
    write_workbook(book, week, weekly, footnotes, site_rows, abundance, trap_log, b, pools, sites, species, log)
    draw_chart(chart, weekly, week)

    last = weekly.iloc[-1]
    vi = last["Vector index"]
    print(f"Week {week}: vector index {'no data' if vi is None else f'{vi:.3f}'}, {last['Program level']}")
    for r in site_rows:
        d = "no data" if r["density"] is None else f"{r['density']:.1f}"
        print(f"  {r['code']}  level {r['level']}{'*' if r['starred'] else ' '}  CPR {d:>7}  positive pools {r['positives']}")
    for w in log.warnings:
        print("  WARNING: " + w[4])
    print(f"Checks against bench counts and issued table: {len(log.warnings)} warning(s)")
    print(f"Wrote {book.name}\nWrote {chart.name}")


if __name__ == "__main__":
    main()
