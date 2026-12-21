#!/usr/bin/env python3
"""
BI-2291  Roll salesmart.db forward to fiscal 2026 and load Period 1 (Jan 4 to Jan 31, 2026).

Takes the database as supplied to the database as delivered.

    python bi2291_roll_forward.py --db salesmart.db --inputs inputs/

Needs Python 3.8+ and openpyxl. The --inputs folder holds, under their supplied names:
    pos_legacy_p01.csv   pos_tenderline_p01.csv   inventory_weekly_p01.csv   FY26_Sales_Plan_Approved.xlsx

Running it twice
    Everything happens in one transaction: it all goes in, or none of it does. The change is recorded in
    schema_change. If it is already there, the script checks the database, reports, and writes nothing.

When Store 125's missing day (Jan 25) arrives
    Save it in the inputs folder as pos_tenderline_p01_<anything>.csv, same layout, and run with --reload.
    That replaces the Period 1 facts and the Period 1 exceptions and touches nothing else.

Fiscal 2025 is closed. Before committing, the script proves that published_scorecard is unchanged, that every
view returns exactly what it returned before for fiscal 2024 and 2025, and that fiscal 2025 in v_scorecard still
equals published_scorecard. If any of these fails it rolls back.
"""
import argparse, collections, csv, datetime as dt, glob, hashlib, os, sqlite3, sys
from decimal import Decimal, ROUND_HALF_UP

CHANGE_ID = "BI-2291"
# Date stamp for schema_change and etl_log: the release date of this change, not a clock time, so that the same
# inputs always give the same database.
RELEASE = "2026-02-06"
P1_START, P1_END = dt.date(2026, 1, 4), dt.date(2026, 1, 31)
P1_WEEKS = (202601, 202602, 202603, 202604)
OPEN_END = "9999-12-31"

# ---- D. Tesfaye memo, December 12, 2025 -------------------------------------------------------------------------
DISTRICT = {"D1": "Central", "D2": "West", "D3": "South", "D4": "Plains"}
# store_no, new district, first day. Lamar and Houston move at Period 2.
MOVES = [(119, "D4", "2026-01-04"), (127, "D4", "2026-01-04"), (128, "D4", "2026-01-04"), (129, "D4", "2026-01-04"),
         (108, "D1", "2026-01-04"), (110, "D1", "2026-01-04"), (122, "D3", "2026-01-04"), (126, "D2", "2026-01-04"),
         (118, "D4", "2026-02-01"), (121, "D1", "2026-02-01")]
RELOCATION = dict(old=114, new=133, last_day="2026-01-03", first_day="2026-01-04", sqft=36000)
CLOSURE = dict(store=109, last_day="2026-01-21")

# ---- Tenderline class -> mart department. None = money held for someone else, not net sales ---------------------
CLASS_MAP = [
    ("101", 10, "Bagged feed and mineral"), ("102", 10, "Hay and bulk feed"), ("201", 20, "Animal health"),
    ("301", 30, "Pet food"), ("302", 30, "Pet supplies"), ("401", 40, "Fence, posts and gates"),
    ("402", 40, "Tanks, feeders and farm hardware"), ("501", 50, "Tools and hardware"), ("601", 60, "Workwear"),
    ("602", 60, "Footwear"), ("701", 70, "Stoves, heaters and pellets"), ("702", 70, "Seasonal goods"),
    ("801", 80, "Lawn, garden and seed"), ("802", 80, "Tractor and trailer parts"),
    ("851", 85, "Rental, repair and sharpening"), ("853", 85, "Delivery charges"),
    ("855", 70, "LP cylinder exchange and refill. Vendor default is 85; the mart carries LP gas in 70"),
    ("901", None, "Gift card activation and reload: a liability until redeemed"),
    ("902", None, "Round-Up donation: held for the FFA Foundation"),
    ("903", None, "State permits at face value: swept by the state agency"),
    ("951", 95, "Housewares, toys and candy")]

# ---- Days when the same tickets were keyed on both systems (POS cutover log). One copy is kept: the legacy one, -----
#      because it is complete (Tenderline has no lane 3 at Store 112 on Jan 11 and 12) and already in mart terms.
PARALLEL = [(103, "2026-01-11", "2026-01-13"), (106, "2026-01-11", "2026-01-13"), (112, "2026-01-11", "2026-01-13"),
            (119, "2026-01-11", "2026-01-13"), (115, "2026-01-18", "2026-01-20")]
# Both systems on the same lanes the same day, but one after the other, so both count.
SWITCH_DAY = {(127, "2026-01-20")}
# Days with no sales that the log explains.
DARK = {(126, "2026-01-24"): "Ice. Store did not open.", (128, "2026-01-24"): "Ice. Store did not open."}

# ==================================================================================================================
DDL = """
CREATE TABLE IF NOT EXISTS schema_change(change_id TEXT PRIMARY KEY, applied_on TEXT NOT NULL, description TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS ref_comparison_week(week_key INTEGER PRIMARY KEY, ly_week_key INTEGER, basis TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS ref_store_comp(store_no INTEGER PRIMARY KEY, comp_store_no INTEGER NOT NULL, comp_open_date TEXT NOT NULL, note TEXT);
CREATE TABLE IF NOT EXISTS ref_pos_class(class_id TEXT PRIMARY KEY, dept_no INTEGER, in_net_sales INTEGER NOT NULL, note TEXT);
CREATE TABLE IF NOT EXISTS ref_pos_parallel(store_no INTEGER NOT NULL, date_from TEXT NOT NULL, date_to TEXT NOT NULL, system_kept TEXT NOT NULL, PRIMARY KEY(store_no, date_from));
CREATE TABLE IF NOT EXISTS etl_exception(store_no INTEGER NOT NULL, bus_date TEXT NOT NULL, kind TEXT NOT NULL, system TEXT NOT NULL, net_sales_c INTEGER, tickets INTEGER, detail TEXT NOT NULL, PRIMARY KEY(store_no, bus_date, kind, system));
"""

VIEWS = {}
VIEWS["v_store_week_ly"] = """CREATE VIEW v_store_week_ly AS
-- BI-2291. One row per store and week, with the store row and week that are its LY, and the comp flag.
-- LY week comes from ref_comparison_week. LY store is the same store by ref_store_comp, whatever its number or district was.
-- From fiscal 2026 a store that traded LY but not this year keeps its LY: traded = 0.
WITH x AS (SELECT t.store_key, t.week_key, t.days_traded, r.comp_store_no, r.comp_open_date
           FROM fact_store_week t JOIN dim_store s ON s.store_key = t.store_key JOIN ref_store_comp r ON r.store_no = s.store_no)
SELECT t.store_key, t.week_key, w.fiscal_year, w.fiscal_period, c.ly_week_key, l.store_key AS ly_store_key, 1 AS traded,
       CASE WHEN t.days_traded >= 5
             AND l.days_traded >= 5
             AND date(t.comp_open_date,'+392 days') <= w.week_start
            THEN 1 ELSE 0 END AS is_comp
FROM x t
JOIN dim_fiscal_week w ON w.week_key = t.week_key
LEFT JOIN ref_comparison_week c ON c.week_key = t.week_key
LEFT JOIN x l ON l.comp_store_no = t.comp_store_no AND l.week_key = c.ly_week_key
UNION ALL
SELECT (SELECT s.store_key FROM dim_store s JOIN ref_store_comp r ON r.store_no = s.store_no
        WHERE r.comp_store_no = l.comp_store_no AND s.eff_from <= w.week_end ORDER BY s.eff_from DESC LIMIT 1),
       w.week_key, w.fiscal_year, w.fiscal_period, c.ly_week_key, l.store_key, 0, 0
FROM dim_fiscal_week w
JOIN ref_comparison_week c ON c.week_key = w.week_key
JOIN x l ON l.week_key = c.ly_week_key
WHERE w.fiscal_year >= 2026
  AND w.week_key IN (SELECT week_key FROM fact_store_week)
  AND NOT EXISTS (SELECT 1 FROM x t WHERE t.week_key = w.week_key AND t.comp_store_no = l.comp_store_no)"""

VIEWS["v_comp_flag"] = """CREATE VIEW v_comp_flag AS
-- one row per store and week; LY = same store, comparison week a year earlier (see v_store_week_ly)
-- A. Schmidt 2024-02, revised 2025-01; BI-2291 2026-02
SELECT store_key, week_key, fiscal_year, fiscal_period, ly_week_key, is_comp FROM v_store_week_ly"""

VIEWS["v_comp_week"] = """CREATE VIEW v_comp_week AS
-- one row per store, week and department with TY and LY side by side
-- BI-2291: from fiscal 2026, LY with no TY beside it is kept, with TY at zero
SELECT f.store_key, f.week_key, c.fiscal_year, c.fiscal_period, f.dept_no, c.is_comp,
       f.net_sales_c, f.cogs_c, l.net_sales_c AS ly_sales_c, l.cogs_c AS ly_cogs_c
FROM fact_sales_week f
JOIN v_store_week_ly c ON c.store_key = f.store_key AND c.week_key = f.week_key
LEFT JOIN fact_sales_week l ON l.store_key = c.ly_store_key AND l.week_key = c.ly_week_key AND l.dept_no = f.dept_no
UNION ALL
SELECT c.store_key, c.week_key, c.fiscal_year, c.fiscal_period, l.dept_no, c.is_comp, 0, 0, l.net_sales_c, l.cogs_c
FROM v_store_week_ly c
JOIN fact_sales_week l ON l.store_key = c.ly_store_key AND l.week_key = c.ly_week_key
WHERE c.fiscal_year >= 2026
  AND NOT EXISTS (SELECT 1 FROM fact_sales_week f WHERE f.store_key = c.store_key AND f.week_key = c.week_key AND f.dept_no = l.dept_no)"""

VIEWS["v_tickets_week"] = """CREATE VIEW v_tickets_week AS
SELECT c.store_key, c.week_key, c.fiscal_year, c.fiscal_period, COALESCE(t.tickets, 0) AS tickets, l.tickets AS ly_tickets
FROM v_store_week_ly c
LEFT JOIN fact_store_week t ON t.store_key = c.store_key AND t.week_key = c.week_key
LEFT JOIN fact_store_week l ON l.store_key = c.ly_store_key AND l.week_key = c.ly_week_key"""

VIEWS["v_gmroi"] = """CREATE VIEW v_gmroi AS
-- gross margin over the trailing weeks / average week-end inventory at cost over the same weeks
-- Fiscal 2025 and earlier: last 12 periods, as published. Period 12 of fiscal 2025 therefore covers 53 weeks.
-- Fiscal 2026 on (BI-2291): the last 52 weeks, per the metric definition, with every store's history under the
-- district and store number it had in the period reported.
WITH gm AS (SELECT store_key, week_key, SUM(net_sales_c - cogs_c) AS gm_c FROM fact_sales_week GROUP BY store_key, week_key),
b AS (SELECT g.store_key, g.week_key, w.week_end, w.fiscal_year*12 + w.fiscal_period AS pseq, g.gm_c, i.inv_cost_c, s.district_id, s.store_no, r.comp_store_no
      FROM gm g JOIN fact_store_week i ON i.store_key = g.store_key AND i.week_key = g.week_key
      JOIN dim_fiscal_week w ON w.week_key = g.week_key
      JOIN dim_store s ON s.store_key = g.store_key
      JOIN ref_store_comp r ON r.store_no = s.store_no),
p AS (SELECT DISTINCT fiscal_year, fiscal_period, fiscal_year*12 + fiscal_period AS pseq FROM dim_fiscal_week WHERE fiscal_year <= 2025),
e AS (SELECT 'COMPANY' AS level, 'ALL' AS entity_id, week_key, pseq, SUM(gm_c) AS gm_c, SUM(inv_cost_c) AS inv_c FROM b GROUP BY week_key, pseq
      UNION ALL SELECT 'DISTRICT', district_id, week_key, pseq, SUM(gm_c), SUM(inv_cost_c) FROM b GROUP BY district_id, week_key, pseq
      UNION ALL SELECT 'STORE', CAST(store_no AS TEXT), week_key, pseq, SUM(gm_c), SUM(inv_cost_c) FROM b GROUP BY store_no, week_key, pseq),
q AS (SELECT fiscal_year, fiscal_period, MAX(week_end) AS last_day FROM dim_fiscal_week
      WHERE fiscal_year >= 2026 AND week_key IN (SELECT week_key FROM fact_store_week) GROUP BY fiscal_year, fiscal_period),
h AS (SELECT q.fiscal_year, q.fiscal_period, r.comp_store_no, MAX(s.eff_from) AS eff_from
      FROM q JOIN dim_store s ON s.eff_from <= q.last_day JOIN ref_store_comp r ON r.store_no = s.store_no
      GROUP BY q.fiscal_year, q.fiscal_period, r.comp_store_no),
n AS (SELECT q.fiscal_year, q.fiscal_period, b.week_key, b.gm_c, b.inv_cost_c, s.store_no, s.district_id
      FROM q JOIN b ON b.week_end > date(q.last_day,'-364 days') AND b.week_end <= q.last_day
      JOIN h ON h.fiscal_year = q.fiscal_year AND h.fiscal_period = q.fiscal_period AND h.comp_store_no = b.comp_store_no
      JOIN ref_store_comp r ON r.comp_store_no = h.comp_store_no
      JOIN dim_store s ON s.store_no = r.store_no AND s.eff_from = h.eff_from),
m AS (SELECT fiscal_year, fiscal_period, 'COMPANY' AS level, 'ALL' AS entity_id, SUM(gm_c) AS gm_c, SUM(inv_cost_c) AS inv_c FROM n GROUP BY fiscal_year, fiscal_period, week_key
      UNION ALL SELECT fiscal_year, fiscal_period, 'DISTRICT', district_id, SUM(gm_c), SUM(inv_cost_c) FROM n GROUP BY fiscal_year, fiscal_period, district_id, week_key
      UNION ALL SELECT fiscal_year, fiscal_period, 'STORE', CAST(store_no AS TEXT), SUM(gm_c), SUM(inv_cost_c) FROM n GROUP BY fiscal_year, fiscal_period, store_no, week_key)
SELECT p.fiscal_year, p.fiscal_period, e.level, e.entity_id,
       CASE WHEN COUNT(*) >= 52 THEN ROUND(SUM(e.gm_c) * 1.0 / AVG(e.inv_c), 3) END AS gmroi
FROM p JOIN e ON e.pseq BETWEEN p.pseq - 11 AND p.pseq
GROUP BY p.fiscal_year, p.fiscal_period, e.level, e.entity_id
UNION ALL
SELECT fiscal_year, fiscal_period, level, entity_id, CASE WHEN COUNT(*) >= 52 THEN ROUND(SUM(gm_c) * 1.0 / AVG(inv_c), 3) END
FROM m GROUP BY fiscal_year, fiscal_period, level, entity_id"""

VIEWS["v_ly_walk"] = """CREATE VIEW v_ly_walk AS
-- BI-2291. From the net sales published for a period last year to the LY figure on this year's scorecard, by district.
-- Steps 1 to 4 add up to step 5 in every district. store_no is filled on step 4 only.
WITH pw AS (SELECT DISTINCT w.fiscal_year, w.fiscal_period FROM dim_fiscal_week w
            WHERE w.fiscal_year >= 2026 AND w.week_key IN (SELECT week_key FROM fact_store_week)),
cw AS (SELECT w.fiscal_year, w.fiscal_period, c.ly_week_key FROM dim_fiscal_week w JOIN ref_comparison_week c ON c.week_key = w.week_key
       WHERE w.week_key IN (SELECT week_key FROM fact_store_week)),
sw AS (SELECT f.store_key, f.week_key, s.district_id, SUM(f.net_sales_c) AS net_sales_c
       FROM fact_sales_week f JOIN dim_store s ON s.store_key = f.store_key GROUP BY f.store_key, f.week_key, s.district_id),
mv AS (SELECT k.fiscal_year, k.fiscal_period, n.store_no, o.district_id AS old_d, n.district_id AS new_d, SUM(sw.net_sales_c) AS amt
       FROM v_store_week_ly k JOIN dim_store n ON n.store_key = k.store_key JOIN dim_store o ON o.store_key = k.ly_store_key
       JOIN sw ON sw.store_key = k.ly_store_key AND sw.week_key = k.ly_week_key
       WHERE k.fiscal_year >= 2026 AND n.district_id <> o.district_id
       GROUP BY k.fiscal_year, k.fiscal_period, n.store_no, o.district_id, n.district_id)
SELECT pw.fiscal_year, pw.fiscal_period, 1 AS step, 'Published last year' AS step_name, a.entity_id AS district_id, NULL AS store_no, a.net_sales_c AS amount_c
FROM pw JOIN published_scorecard a ON a.fiscal_year = pw.fiscal_year - 1 AND a.fiscal_period = pw.fiscal_period AND a.level = 'DISTRICT'
UNION ALL
SELECT pw.fiscal_year, pw.fiscal_period, 2, 'Weeks published last year that are not comparison weeks', sw.district_id, NULL, -SUM(sw.net_sales_c)
FROM pw JOIN dim_fiscal_week w ON w.fiscal_year = pw.fiscal_year - 1 AND w.fiscal_period = pw.fiscal_period JOIN sw ON sw.week_key = w.week_key
WHERE NOT EXISTS (SELECT 1 FROM cw WHERE cw.fiscal_year = pw.fiscal_year AND cw.fiscal_period = pw.fiscal_period AND cw.ly_week_key = w.week_key)
GROUP BY pw.fiscal_year, pw.fiscal_period, sw.district_id
UNION ALL
SELECT cw.fiscal_year, cw.fiscal_period, 3, 'Comparison weeks published in another period', sw.district_id, NULL, SUM(sw.net_sales_c)
FROM cw JOIN dim_fiscal_week w ON w.week_key = cw.ly_week_key JOIN sw ON sw.week_key = w.week_key
WHERE cw.fiscal_year >= 2026 AND NOT (w.fiscal_year = cw.fiscal_year - 1 AND w.fiscal_period = cw.fiscal_period)
GROUP BY cw.fiscal_year, cw.fiscal_period, sw.district_id
UNION ALL SELECT fiscal_year, fiscal_period, 4, 'Store moved out', old_d, store_no, -amt FROM mv
UNION ALL SELECT fiscal_year, fiscal_period, 4, 'Store moved in', new_d, store_no, amt FROM mv
UNION ALL SELECT fiscal_year, fiscal_period, 5, 'LY on this scorecard', district_id, NULL, ly_sales_c FROM v_district_period WHERE fiscal_year >= 2026"""

SUPPLIED_VIEWS = ["v_comp_flag", "v_comp_week", "v_tickets_week", "v_gmroi", "v_store_period", "v_district_period", "v_dept_period", "v_scorecard"]


class Stop(Exception):
    pass


def check(ok, message):
    if not ok:
        raise Stop(message)


def cents(text):
    return int((Decimal(text) * 100).quantize(Decimal(1), ROUND_HALF_UP))


def iso(day):
    return day.isoformat()


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


# ---- proof that closed years do not move --------------------------------------------------------------------------
def closed_years(con):
    """One hash per object covering everything it returns for fiscal 2025 and earlier."""
    out = {}
    def digest(sql):
        h = hashlib.sha256()
        for row in sorted(map(repr, con.execute(sql))):
            h.update(row.encode())
        return h.hexdigest()
    for v in SUPPLIED_VIEWS:
        out[v] = digest(f"SELECT * FROM {v} WHERE fiscal_year <= 2025")
    out["published_scorecard"] = digest("SELECT * FROM published_scorecard")
    for t in ("fact_sales_week", "fact_store_week", "fact_plan_week", "dim_fiscal_week"):
        out[t] = digest(f"SELECT * FROM {t} WHERE week_key < 202601")
    for t in ("dim_dept", "ref_freight_rate"):
        out[t] = digest(f"SELECT * FROM {t}")
    return out


def published_differences(con):
    cols = "fiscal_year, fiscal_period, level, entity_id, net_sales_c, ly_sales_c, comp_sales_c, comp_ly_sales_c, gm_c, ly_gm_c, tickets, ly_tickets, plan_sales_c, gmroi"
    a = set(con.execute(f"SELECT {cols} FROM published_scorecard WHERE fiscal_year = 2025"))
    b = set(con.execute(f"SELECT {cols} FROM v_scorecard WHERE fiscal_year = 2025"))
    return len(a ^ b)


# ---- dimensions and reference -------------------------------------------------------------------------------------
def add_calendar(con):
    start, week = dt.date(2026, 1, 4), 0
    for period in range(1, 13):
        for _ in range(5 if period % 3 == 0 else 4):
            s = start + dt.timedelta(days=7 * week)
            week += 1
            con.execute("INSERT OR IGNORE INTO dim_fiscal_week VALUES (?,?,?,?,?,?,?)",
                        (202600 + week, 2026, (period - 1) // 3 + 1, period, week, iso(s), iso(s + dt.timedelta(days=6))))
    # Comparison week. Fiscal 2024 and 2025: same fiscal week number, as published (week 53 has none).
    # Fiscal 2026: the week that starts 364 days earlier, because fiscal 2025 had 53 weeks.
    con.execute("""INSERT OR IGNORE INTO ref_comparison_week
        SELECT w.week_key, l.week_key, 'Same fiscal week number, as published' FROM dim_fiscal_week w
        LEFT JOIN dim_fiscal_week l ON l.fiscal_year = w.fiscal_year - 1 AND l.fiscal_week = w.fiscal_week WHERE w.fiscal_year <= 2025""")
    con.execute("""INSERT OR IGNORE INTO ref_comparison_week
        SELECT w.week_key, l.week_key, '364 days earlier' FROM dim_fiscal_week w
        JOIN dim_fiscal_week l ON l.week_start = date(w.week_start,'-364 days') WHERE w.fiscal_year = 2026""")


def add_stores(con):
    cols = "store_no, store_name, city, state, district_id, district_name, sqft, open_date, close_date, eff_from, eff_to, is_current"
    def next_key():
        return con.execute("SELECT MAX(store_key)+1 FROM dim_store").fetchone()[0]
    def day_before(d):
        return iso(dt.date.fromisoformat(d) - dt.timedelta(days=1))
    for store, district, first_day in MOVES:
        row = con.execute(f"SELECT store_key, {cols} FROM dim_store WHERE store_no=? AND eff_to=?", (store, OPEN_END)).fetchone()
        check(row is not None, f"Store {store} has no open row")
        con.execute("UPDATE dim_store SET eff_to=?, is_current=0 WHERE store_key=?", (day_before(first_day), row[0]))
        con.execute(f"INSERT INTO dim_store(store_key,{cols}) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,1)",
                    (next_key(), *row[1:5], district, DISTRICT[district], *row[7:10], first_day, OPEN_END))
    r = RELOCATION
    old = con.execute(f"SELECT store_key, {cols} FROM dim_store WHERE store_no=? AND eff_to=?", (r["old"], OPEN_END)).fetchone()
    con.execute("UPDATE dim_store SET close_date=?, eff_to=?, is_current=0 WHERE store_key=?", (r["last_day"], r["last_day"], old[0]))
    con.execute(f"INSERT INTO dim_store(store_key,{cols}) VALUES (?,?,?,?,?,?,?,?,?,NULL,?,?,1)",
                (next_key(), r["new"], *old[2:7], r["sqft"], r["first_day"], r["first_day"], OPEN_END))
    con.execute("UPDATE dim_store SET close_date=?, eff_to=?, is_current=0 WHERE store_no=? AND eff_to=?",
                (CLOSURE["last_day"], CLOSURE["last_day"], CLOSURE["store"], OPEN_END))
    con.execute("INSERT OR IGNORE INTO ref_store_comp SELECT store_no, store_no, MIN(open_date), NULL FROM dim_store WHERE store_no<>? GROUP BY store_no", (r["new"],))
    con.execute("INSERT OR IGNORE INTO ref_store_comp SELECT ?, store_no, open_date, 'Monett moved 1.8 miles from Store 114 on 2026-01-04. Same store for every comparison (readme, section 3).' FROM dim_store WHERE store_no=?", (r["new"], r["old"]))


def add_plan(con, path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)["FY26 Plan"]
    starts = [ws.cell(4, c).value.date() for c in range(4, 56)]
    keys = dict(con.execute("SELECT week_start, week_key FROM dim_fiscal_week WHERE fiscal_year=2026"))
    periods = dict(con.execute("SELECT week_key, fiscal_period FROM dim_fiscal_week WHERE fiscal_year=2026"))
    total = 0
    for r in range(6, ws.max_row + 1):
        store = ws.cell(r, 1).value
        if not isinstance(store, int):
            continue
        # The plan was written on the December 1 store list, so Monett is there as 114. Same dollars, new number.
        store = RELOCATION["new"] if store == RELOCATION["old"] else store
        for c, start in enumerate(starts, 4):
            key = keys[iso(start)]
            check(ws.cell(3, c).value == f"P{periods[key]}", f"Plan period label disagrees with the calendar in column {c}")
            total += ws.cell(r, c).value
            con.execute("INSERT INTO fact_plan_week VALUES (?,?,?)", (store, key, int(ws.cell(r, c).value) * 100))
    company = next(ws.cell(r, 56).value for r in range(6, ws.max_row + 1) if ws.cell(r, 2).value == "Company")
    check(total == company, f"Plan rows add to {total}, the Company line says {company}")
    return total


# ---- Period 1 facts -----------------------------------------------------------------------------------------------
def build_period1(con, folder):
    weeks = {w: (dt.date.fromisoformat(s), dt.date.fromisoformat(e)) for w, s, e in
             con.execute("SELECT week_key, week_start, week_end FROM dim_fiscal_week WHERE week_key BETWEEN ? AND ?", (P1_WEEKS[0], P1_WEEKS[-1]))}
    def week_of(day):
        return P1_WEEKS[(day - P1_START).days // 7]
    klass = {c: (d, s) for c, d, s in con.execute("SELECT class_id, dept_no, in_net_sales FROM ref_pos_class")}
    freight = {d: Decimal(str(r)) for d, r in con.execute("SELECT dept_no, inbound_freight_rate FROM ref_freight_rate WHERE fiscal_year=2026")}
    depts = {d for d, in con.execute("SELECT dept_no FROM dim_dept")}
    parallel = [(s, dt.date.fromisoformat(a), dt.date.fromisoformat(b)) for s, a, b in con.execute("SELECT store_no, date_from, date_to FROM ref_pos_parallel")]
    def is_parallel(store, day):
        return any(s == store and a <= day <= b for s, a, b in parallel)

    net, cost = collections.Counter(), collections.defaultdict(Decimal)   # (store, week, dept)
    tickets, days = collections.Counter(), collections.defaultdict(set)   # (store, week)
    lanes = {"L": set(), "T": set()}                                      # (store, day, lane) seen on each system
    tie = {"L": collections.Counter(), "T": collections.Counter()}        # parallel-day net sales by lane
    exceptions, recon = [], collections.Counter()

    # Legacy: net sales and landed cost, as they come.
    late = collections.Counter()
    seen = set()
    for r in read_csv(os.path.join(folder, "pos_legacy_p01.csv")):
        day = dt.datetime.strptime(r["BUS_DATE"], "%m/%d/%Y").date()
        store, lane, dept = int(r["STORE"]), int(r["REG"]), int(r["DEPT"])
        key = (store, day, lane, dept)
        check(key not in seen, f"Legacy line repeated: {key}")
        seen.add(key)
        amount = cents(r["NET_SALES"])
        if day < P1_START:
            late[(store, day, lane, "n")] += amount
            late[(store, day, lane, "t")] += int(r["TICKETS"] or 0)
            continue
        if day > P1_END:
            recon["legacy, Feb 1 (Period 2)"] += amount
            continue
        lanes["L"].add((store, day, lane))
        if dept == 0:
            tickets[(store, week_of(day))] += int(r["TICKETS"])
            continue
        check(dept in depts, f"Unknown legacy department {dept}")
        k = (store, week_of(day), dept)
        net[k] += amount
        cost[k] += cents(r["COGS"])
        if amount:
            days[(store, week_of(day))].add(day)
        if is_parallel(store, day):
            tie["L"][(store, day, lane)] += amount
        recon["legacy, loaded"] += amount
    for (store, day, lane, what), v in sorted(late.items()):
        if what == "n":
            exceptions.append((store, iso(day), "LATE POLL, FISCAL 2025, NOT LOADED", "legacy", v, late[(store, day, lane, "t")],
                               f"Register {lane} polled January 6, after fiscal 2025 week 53 was loaded January 5. Not in the published figures."))

    # Tenderline: live tickets only; gross less returns, discounts and rewards; invoice cost plus freight.
    files = sorted(glob.glob(os.path.join(folder, "pos_tenderline_p01*.csv")))
    check(files, "No Tenderline extract found")
    seen, detail, control = set(), collections.Counter(), {}
    for path in files:
        for r in read_csv(path):
            day = dt.datetime.strptime(r["business_date"], "%Y%m%d").date()
            store, lane = int(r["site_id"]), int(r["terminal_id"][-2:])
            key = (store, day, lane, r["op_mode"], r["rec_type"], r["class_id"])
            check(key not in seen, f"Tenderline line repeated: {key}")
            seen.add(key)
            amount = cents(r["gross_amt"]) - cents(r["return_amt"]) - cents(r["disc_amt"]) - cents(r["reward_amt"])
            if r["rec_type"] == "Z":
                control[key[:4]] = amount
            else:
                detail[key[:4]] += amount
            if r["op_mode"] != "L":
                if r["rec_type"] == "D":
                    recon["tenderline, training (out)"] += amount
                continue
            if day > P1_END:
                if r["rec_type"] == "D":
                    recon["tenderline, Feb 1 (Period 2)"] += amount
                continue
            lanes["T"].add((store, day, lane))
            if r["rec_type"] == "Z":                      # one ticket count per terminal, never the sum over classes
                if not is_parallel(store, day):
                    tickets[(store, week_of(day))] += int(r["tickets"])
                continue
            check(r["class_id"] in klass, f"Class {r['class_id']} is not in ref_pos_class")
            dept, counts = klass[r["class_id"]]
            if not counts:
                recon["tenderline, gift card / donation / permit (out)"] += amount
                continue
            if is_parallel(store, day):
                tie["T"][(store, day, lane)] += amount
                recon["tenderline, second copy of parallel days (out)"] += amount
                continue
            k = (store, week_of(day), dept)
            net[k] += amount
            cost[k] += cents(r["ext_cost"]) * (1 + freight[dept])
            days[(store, week_of(day))].add(day)
            recon["tenderline, loaded"] += amount
    check(detail == control, "Tenderline terminal totals (Z) do not agree with their detail lines (D)")

    # Where both systems have the same lane on the same day, it must be a listed parallel day (and tie) or the switch day.
    for store, day, lane in sorted(lanes["L"] & lanes["T"]):
        if is_parallel(store, day):
            a, b = tie["L"][(store, day, lane)], tie["T"][(store, day, lane)]
            check(a == b, f"Parallel day does not tie: store {store}, {day}, lane {lane}: {a} against {b}")
        else:
            check((store, iso(day)) in SWITCH_DAY, f"Store {store}, {day}, lane {lane} is on both systems and is not a listed parallel day")
    for store, day, lane in sorted({x for x in lanes["L"] - lanes["T"] if is_parallel(x[0], x[1])}):
        exceptions.append((store, iso(day), "TERMINAL ABSENT", "tenderline", tie["L"][(store, day, lane)], None,
                           f"Lane {lane} had no connection. Sales are complete in the mart: the legacy copy of this parallel day is the one loaded."))

    # Every open store should have every day.
    open_rows = con.execute("SELECT store_no, store_key, eff_from, eff_to FROM dim_store WHERE eff_from<=? AND eff_to>=?", (iso(P1_END), iso(P1_START))).fetchall()
    for store, _, a, b in open_rows:
        d = max(P1_START, dt.date.fromisoformat(a))
        while d <= min(P1_END, dt.date.fromisoformat(b)):
            if d not in days[(store, week_of(d))]:
                if (store, iso(d)) in DARK:
                    exceptions.append((store, iso(d), "STORE DID NOT OPEN", "both", 0, 0, DARK[(store, iso(d))]))
                else:
                    exceptions.append((store, iso(d), "DAY MISSING FROM EXTRACT", "tenderline", None, None,
                                       "The store traded all day. The site poller was down and no file was written. Host detail is kept 45 days."))
            d += dt.timedelta(days=1)

    inventory = {}
    for r in read_csv(os.path.join(folder, "inventory_weekly_p01.csv")):
        end = dt.datetime.strptime(r["WEEK_ENDING"], "%m/%d/%Y").date()
        inventory[(int(r["STORE"]), week_of(end))] = cents(r["ON_HAND_AT_COST"])

    def store_key(store, week):                           # the row in force that week
        hit = [k for s, k, a, b in open_rows if s == store and a <= iso(weeks[week][0]) <= b]
        check(len(hit) == 1, f"Store {store}, week {week}: {len(hit)} rows in force")
        return hit[0]
    sales = sorted((store_key(s, w), w, d, n, int(cost[(s, w, d)].quantize(Decimal(1), ROUND_HALF_UP))) for (s, w, d), n in net.items())
    check(set(tickets) == set(days), "Tickets and sales do not cover the same store-weeks")
    check(set(tickets) <= set(inventory), "Inventory is missing for a store-week that traded")
    store_weeks = sorted((store_key(s, w), w, t, len(days[(s, w)]), inventory[(s, w)]) for (s, w), t in tickets.items())
    check(sum(r[3] for r in sales) == recon["legacy, loaded"] + recon["tenderline, loaded"], "Loaded sales do not agree with the extracts")
    return sales, store_weeks, sorted(exceptions), recon


def load_period1(con, built):
    sales, store_weeks, exceptions, _ = built
    marks = ",".join("?" * len(P1_WEEKS))
    con.execute(f"DELETE FROM fact_sales_week WHERE week_key IN ({marks})", P1_WEEKS)
    con.execute(f"DELETE FROM fact_store_week WHERE week_key IN ({marks})", P1_WEEKS)
    con.execute("DELETE FROM etl_exception WHERE bus_date BETWEEN '2025-12-28' AND ?", (iso(P1_END),))
    con.executemany("INSERT INTO fact_sales_week VALUES (?,?,?,?,?)", sales)
    con.executemany("INSERT INTO fact_store_week VALUES (?,?,?,?,?)", store_weeks)
    con.executemany("INSERT INTO etl_exception VALUES (?,?,?,?,?,?,?)", exceptions)
    missing = {P1_WEEKS[(dt.date.fromisoformat(e[1]) - P1_START).days // 7]: e for e in exceptions if e[2] == "DAY MISSING FROM EXTRACT"}
    for w in P1_WEEKS:
        status = f"OK, store {missing[w][0]} {missing[w][1]} missing" if w in missing else "OK"
        con.execute("INSERT INTO etl_log(run_at, job, week_key, rows_loaded, status) VALUES (?,?,?,?,?)",
                    (RELEASE + " 00:00", "wk_load", w, sum(1 for r in sales if r[1] == w), status))


def report(con, built=None):
    if built:
        print("\nExtracts to mart, dollars")
        for k, v in sorted(built[3].items()):
            print(f"  {k:<52}{v/100:>16,.2f}")
        print("\nExceptions (table etl_exception)")
        for e in con.execute("SELECT store_no, bus_date, kind, net_sales_c FROM etl_exception ORDER BY 2,1"):
            print(f"  {e[0]}  {e[1]}  {e[2]:<36}{'' if e[3] is None else format(e[3]/100, ',.2f'):>12}")
    print("\nFiscal 2026, Period 1")
    for r in con.execute("""SELECT entity_name, net_sales_c, ly_sales_c, comp_sales_c, comp_ly_sales_c, gmroi FROM v_scorecard
                            WHERE fiscal_year=2026 AND fiscal_period=1 AND level IN ('COMPANY','DISTRICT') ORDER BY level, entity_id"""):
        print(f"  {r[0]:<10} net sales {r[1]/100:>14,.0f}   LY {r[2]/100:>14,.0f}   comp {r[3]/r[4]-1:>7.2%}   GMROI {r[5]}")


def main():
    ap = argparse.ArgumentParser(description="BI-2291: roll salesmart.db to fiscal 2026 and load Period 1")
    ap.add_argument("--db", required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--reload", action="store_true", help="replace the Period 1 facts from the files in --inputs")
    a = ap.parse_args()
    check(os.path.isfile(a.db), f"{a.db} not found")
    con = sqlite3.connect(a.db, isolation_level=None)
    con.execute("PRAGMA journal_mode=DELETE")
    try:
        done = con.execute("SELECT 1 FROM sqlite_master WHERE name='schema_change'").fetchone() and \
               con.execute("SELECT 1 FROM schema_change WHERE change_id=?", (CHANGE_ID,)).fetchone()
        if done and not a.reload:
            check(published_differences(con) == 0, "Fiscal 2025 in v_scorecard no longer equals published_scorecard")
            print(f"{CHANGE_ID} is already in this database. Checked, nothing written.")
            report(con)
            return
        before = closed_years(con)
        con.execute("BEGIN IMMEDIATE")
        if not done:
            check(con.execute("SELECT MAX(week_key) FROM fact_store_week").fetchone()[0] == 202553, "Expected fiscal 2025 week 53 to be the last week loaded")
            check(con.execute("SELECT COUNT(*) FROM dim_fiscal_week WHERE fiscal_year=2026").fetchone()[0] == 0, "Fiscal 2026 is already in the calendar")
            for stmt in filter(str.strip, DDL.split(";")):
                con.execute(stmt)
            add_calendar(con)
            add_stores(con)
            con.executemany("INSERT OR IGNORE INTO ref_pos_class VALUES (?,?,?,?)", [(c, d, int(d is not None), n) for c, d, n in CLASS_MAP])
            con.executemany("INSERT OR IGNORE INTO ref_pos_parallel VALUES (?,?,?,'legacy')", PARALLEL)
            plan = add_plan(con, os.path.join(a.inputs, "FY26_Sales_Plan_Approved.xlsx"))
            print(f"Plan loaded: ${plan:,.0f} for the year")
            for name, sql in VIEWS.items():
                con.execute(f"DROP VIEW IF EXISTS {name}")
                con.execute(sql)
            con.execute("INSERT INTO schema_change VALUES (?,?,?)", (CHANGE_ID, RELEASE, "Roll forward to fiscal 2026, four districts, Tenderline load, Period 1"))
        built = build_period1(con, a.inputs)
        load_period1(con, built)
        after = closed_years(con)
        moved = [k for k in before if before[k] != after[k]]
        check(not moved, f"Closed years changed in: {', '.join(moved)}")
        check(published_differences(con) == 0, "Fiscal 2025 in v_scorecard does not equal published_scorecard")
        off = con.execute("""SELECT COUNT(*) FROM (SELECT district_id, SUM(CASE WHEN step<5 THEN amount_c ELSE -amount_c END) AS d
                             FROM v_ly_walk WHERE fiscal_year=2026 AND fiscal_period=1 GROUP BY district_id) WHERE d<>0""").fetchone()[0]
        check(off == 0, "The LY walk does not close")
        con.execute("COMMIT")
        print(f"{CHANGE_ID} applied. Fiscal 2024 and 2025 unchanged in {len(before)} tables and views; 2025 equals published_scorecard.")
        report(con, built)
    except BaseException:
        if con.in_transaction:
            con.execute("ROLLBACK")
        raise
    finally:
        con.close()


if __name__ == "__main__":
    try:
        main()
    except Stop as e:
        sys.exit(f"STOPPED, nothing written: {e}")
