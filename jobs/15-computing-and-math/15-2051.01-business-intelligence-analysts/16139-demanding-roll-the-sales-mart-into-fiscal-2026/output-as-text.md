# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bi2291\_roll\_forward.py

[Open the file](output/bi2291_roll_forward.py) · Python code, 35 KB

```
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
```

## Change\_Note\_BI-2291.docx

[Open the file](output/Change_Note_BI-2291.docx) · Word document, 39 KB

To: Donald Tesfaye, Susan Garza, Carolyn Kealoha. From: Business Intelligence. February 6, 2026

**Period 1 comp sales for the company were −2.4%:** \$25,362,221 against \$25,994,907 last year. It compares January 4 to 31, 2026 with January 5 to February 1, 2025, the same weekdays at the same point in the season. A store-week counts when the store traded at least five days in both years and had been open 56 weeks. Left out, with their LY: Vinita (all weeks), Grove (week 1), El Dorado Springs (weeks 3 and 4) and Buffalo (week 4: two days traded in the LY week).

|             | **Net sales**    | **LY sales**     | **Change** | **Comp**  | **Read with**                                                           |
|-------------|------------------|------------------|------------|-----------|-------------------------------------------------------------------------|
| **Company** | **\$26,400,473** | **\$26,483,953** | **−0.3%**  | **−2.4%** | Ice closed two stores on Saturday, January 24: about 0.4 points of comp |
| Central     | \$9,808,028      | \$10,089,626     | −2.8%      | −2.6%     | Change carries the El Dorado Springs closure                            |
| West        | \$7,433,647      | \$6,937,541      | +7.2%      | −1.1%     | Change is lifted by Vinita, \$566,610, which has no LY                  |
| South       | \$6,212,928      | \$6,401,819      | −3.0%      | −3.0%     | One Berryville day is missing. With it, comp is about −2.7%             |
| Plains      | \$2,945,870      | \$3,054,968      | −3.6%      | −3.6%     | Includes the lost Saturday at Pittsburg, about \$49,000                 |

#### Donald: LY is \$26.5 million, not the Board's \$24.8 million

Both are right, for different weeks. Fiscal 2025 had 53 weeks, so this year starts a week later in the season. The Board's \$24,789,870 includes New Year's week (\$4,893,106), which this Period 1 does not have, and stops before January 26 to February 1 (\$6,587,190), which it does. Against \$24.8 million January would look 6.5% up; in comparable weeks it was down. I kept the like-for-like definition in the readme. The LY Walk tab takes each manager from last year's copy to the new line, in dollars.

#### What changed, and what I decided

- **Fiscal 2025 is as published.** published_scorecard is untouched. Every 2025 line from v_scorecard still equals it, on the 2025 districts. The script will not commit otherwise.

- **Calendar and plan.** Fiscal 2026 is 52 weeks, to January 2, 2027. LY is now matched by date, 52 weeks back, not by week number. The Board's plan is in at \$363,430,400, with Monett's moved to its new store number.

- **Stores.** Eight stores moved on January 4. Lamar and Houston are set to move February 1, so Period 1 has them in West and South. Monett (133) carries the history of 114, for LY and GMROI. El Dorado Springs is closed January 21 and keeps its LY in Central.

- **Double-keyed days are counted once.** Republic, Marshfield, Ava and Nevada (January 11 to 13) and Neosho (January 18 to 20) rang every ticket on both systems. I loaded the old-register copy, because Ava's new lane 3 was offline for two days. Loading both would have added \$337,545. Where both copies exist they agree to the cent.

- **Split days are added together.** Bolivar, Mount Vernon and Harrison ran different lanes on each system, and Fort Scott switched back at midday on January 20.

- **New-register sales and cost were put on mart terms.** Gift cards, Round-Up and permits (\$75,262) are not our sales and are out. LP cylinders (\$173,332) go to Seasonal & Heating, where the mart has always had them; the vendor set them to Services. Inbound freight (\$185,010) is added to cost.

- **Berryville, Sunday January 25, is missing.** The store traded but no file was written. It is worth about \$16,500. I left it out, not estimated, and marked the scorecard.

- **GMROI now covers 52 weeks, as defined,** with each store's history in its new district. The old view took 12 periods, which is 53 weeks this time.

#### Before you rely on a figure

- **vs Plan flatters Period 1.** The Board's plan is loaded unchanged, but week 1 was set on last year's New Year's week. The scorecard says +0.9%. With the same growth rates on the matching weeks, plan would be about \$27.90 million and the result about −5.4%.

- **Sales are not checked to the ledger.** January does not close until February 13. They are checked to both register extracts.

- **Managers' own spreadsheets.** Names and columns are unchanged. Ten stores now have two rows in dim_store, so a sheet that looks up that table by store number must add is_current = 1. Monett is 133 from this year.

- **GMROI of 1.84 is not a drop from Period 12's 1.88.** Period 12 covered 53 weeks (item 2 below).

#### Susan: three things in fiscal 2025. None corrected; your decision

| **What**                                                                                    | **Worth**                                                                                                                         |
|---------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 1\. Joplin register 3 for Friday, January 2 reached us January 6, after week 53 was loaded. | Net sales \$9,371, gross margin \$2,855 and 154 tickets missing from Joplin, West and company, Period 12 (0.02% of company sales) |
| 2\. Period 12 GMROI was figured on 53 weeks; the definition says 52.                        | Company 1.875 published, 1.847 on 52 weeks. Central 1.884 and 1.857. West 1.885 and 1.856. South 1.844 and 1.819                  |
| 3\. Vinita had sales but no plan in Periods 8 to 12, so vs Plan is overstated.              | \$2,976,091 of sales. Period 12 vs Plan without Vinita: company +0.6%, published +2.8%; West +0.2%, published +5.6%               |

#### What I need

| **From**        | **What**                                                                                                                                                         | **By**       |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Robert Coleman  | Have Corvane re-extract Store 125 for January 25. The host drops it after 45 days, about March 11. One reload then completes Period 1.                           | Feb 13       |
| Robert Coleman  | Confirm whether Joplin register 3 for Saturday, January 3 ever polled. I cannot tell from the weekly total.                                                      | Feb 13       |
| Susan Garza     | A decision on the three items above, and January revenue by store once the ledger closes, so I can tie it out.                                                   | After Feb 13 |
| Lori Fisher     | Re-spread the plan by date at the April reforecast. Period 2 has the same problem: Buffalo's week 5 is \$38,500, set on a two-day week.                          | April        |
| Carolyn Kealoha | Two approvals: add these lines to published_scorecard once the workbook is issued (not done yet), and use the new register rules in the weekly load from week 5. | Feb 9        |

## salesmart.db

[Open the file](output/salesmart.db) · SQLite database, 1.0 MB

**Table: dim\_fiscal\_week** (157 rows)

| week\_key | fiscal\_year | fiscal\_qtr | fiscal\_period | fiscal\_week | week\_start | week\_end |
|---|---|---|---|---|---|---|
| 202401 | 2024 | 1 | 1 | 1 | 2023-12-31 | 2024-01-06 |
| 202402 | 2024 | 1 | 1 | 2 | 2024-01-07 | 2024-01-13 |
| 202403 | 2024 | 1 | 1 | 3 | 2024-01-14 | 2024-01-20 |
| 202404 | 2024 | 1 | 1 | 4 | 2024-01-21 | 2024-01-27 |
| 202405 | 2024 | 1 | 2 | 5 | 2024-01-28 | 2024-02-03 |
| 202406 | 2024 | 1 | 2 | 6 | 2024-02-04 | 2024-02-10 |
| 202407 | 2024 | 1 | 2 | 7 | 2024-02-11 | 2024-02-17 |
| 202408 | 2024 | 1 | 2 | 8 | 2024-02-18 | 2024-02-24 |
| 202409 | 2024 | 1 | 3 | 9 | 2024-02-25 | 2024-03-02 |
| 202410 | 2024 | 1 | 3 | 10 | 2024-03-03 | 2024-03-09 |
| 202411 | 2024 | 1 | 3 | 11 | 2024-03-10 | 2024-03-16 |
| 202412 | 2024 | 1 | 3 | 12 | 2024-03-17 | 2024-03-23 |
| 202413 | 2024 | 1 | 3 | 13 | 2024-03-24 | 2024-03-30 |
| 202414 | 2024 | 2 | 4 | 14 | 2024-03-31 | 2024-04-06 |
| 202415 | 2024 | 2 | 4 | 15 | 2024-04-07 | 2024-04-13 |

… (142 more rows in the original file)

**Table: dim\_dept** (10 rows)

| dept\_no | dept\_name | dept\_contents |
|---|---|---|
| 10 | Livestock &amp; Poultry Feed | Bagged and bulk feed, hay, mineral, salt |
| 20 | Animal Health | Vaccines, wormers, supplements, calving and lambing supplies |
| 30 | Pet | Pet food, treats, supplies |
| 40 | Fencing &amp; Farm Hardware | Fence, gates, posts, tanks, feeders |
| 50 | Tools &amp; Hardware | Hand and power tools, hardware, electrical, plumbing |
| 60 | Workwear &amp; Footwear | Workwear, boots, gloves, rainwear |
| 70 | Seasonal &amp; Heating | Stoves, pellets, heaters, LP gas (exchange and refill), fans, holiday goods |
| 80 | Lawn, Garden &amp; Tractor | Seed, fertilizer, mowers, tractor and trailer parts |
| 85 | Services | Equipment rental, repair, sharpening, delivery |
| 95 | Housewares, Toys &amp; Candy | Kitchen, canning, toys, candy, gifts |

**Table: dim\_store** (43 rows)

| store\_key | store\_no | store\_name | city | state | district\_id | district\_name | sqft | open\_date | close\_date | eff\_from | eff\_to | is\_current |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 101 | Springfield North | Springfield | MO | D1 | Central | 61000 | 1978-04-03 |   | 2023-12-31 | 9999-12-31 | 1 |
| 2 | 102 | Springfield South | Springfield | MO | D1 | Central | 58500 | 1991-09-16 |   | 2023-12-31 | 9999-12-31 | 1 |
| 3 | 103 | Republic | Republic | MO | D1 | Central | 44000 | 2003-03-10 |   | 2023-12-31 | 9999-12-31 | 1 |
| 4 | 104 | Bolivar | Bolivar | MO | D1 | Central | 47500 | 1984-06-04 |   | 2023-12-31 | 9999-12-31 | 1 |
| 5 | 105 | Buffalo | Buffalo | MO | D1 | Central | 31000 | 1996-10-07 |   | 2023-12-31 | 9999-12-31 | 1 |
| 6 | 106 | Marshfield | Marshfield | MO | D1 | Central | 38000 | 1999-04-12 |   | 2023-12-31 | 9999-12-31 | 1 |
| 7 | 107 | Lebanon | Lebanon | MO | D1 | Central | 46000 | 1988-08-22 |   | 2023-12-31 | 9999-12-31 | 1 |
| 8 | 108 | Aurora | Aurora | MO | D2 | West | 33500 | 1994-05-09 |   | 2023-12-31 | 2026-01-03 | 0 |
| 9 | 109 | El Dorado Springs | El Dorado Springs | MO | D1 | Central | 24000 | 1981-03-16 | 2026-01-21 | 2023-12-31 | 2026-01-21 | 0 |
| 10 | 110 | Mount Vernon | Mount Vernon | MO | D2 | West | 36000 | 2001-09-10 |   | 2023-12-31 | 2026-01-03 | 0 |
| 11 | 111 | Ozark | Ozark | MO | D1 | Central | 49000 | 2006-03-20 |   | 2023-12-31 | 9999-12-31 | 1 |
| 12 | 112 | Ava | Ava | MO | D3 | South | 29500 | 1992-04-06 |   | 2023-12-31 | 9999-12-31 | 1 |
| 13 | 113 | Mountain Grove | Mountain Grove | MO | D3 | South | 34000 | 1986-09-08 |   | 2023-12-31 | 9999-12-31 | 1 |
| 14 | 114 | Monett | Monett | MO | D2 | West | 27500 | 1983-05-02 | 2026-01-03 | 2023-12-31 | 2026-01-03 | 0 |
| 15 | 115 | Neosho | Neosho | MO | D2 | West | 42000 | 1997-03-17 |   | 2023-12-31 | 9999-12-31 | 1 |

… (28 more rows in the original file)

**Table: ref\_freight\_rate** (30 rows)

| dept\_no | fiscal\_year | inbound\_freight\_rate |
|---|---|---|
| 10 | 2024 | 0.061 |
| 10 | 2025 | 0.064 |
| 10 | 2026 | 0.068 |
| 20 | 2024 | 0.018 |
| 20 | 2025 | 0.018 |
| 20 | 2026 | 0.019 |
| 30 | 2024 | 0.047 |
| 30 | 2025 | 0.049 |
| 30 | 2026 | 0.052 |
| 40 | 2024 | 0.072 |
| 40 | 2025 | 0.075 |
| 40 | 2026 | 0.079 |
| 50 | 2024 | 0.031 |
| 50 | 2025 | 0.032 |
| 50 | 2026 | 0.034 |

… (15 more rows in the original file)

**Table: fact\_sales\_week** (33,530 rows)

| store\_key | week\_key | dept\_no | net\_sales\_c | cogs\_c |
|---|---|---|---|---|
| 1 | 202401 | 10 | 8102447 | 6339750 |
| 1 | 202401 | 20 | 2265203 | 1579652 |
| 1 | 202401 | 30 | 3585564 | 2582875 |
| 1 | 202401 | 40 | 3184197 | 2224649 |
| 1 | 202401 | 50 | 2288464 | 1477465 |
| 1 | 202401 | 60 | 2574162 | 1475092 |
| 1 | 202401 | 70 | 3506046 | 2409215 |
| 1 | 202401 | 80 | 922852 | 626077 |
| 1 | 202401 | 85 | 419396 | 156506 |
| 1 | 202401 | 95 | 1004812 | 600110 |
| 1 | 202402 | 10 | 10941584 | 8533920 |
| 1 | 202402 | 20 | 3006119 | 2089922 |
| 1 | 202402 | 30 | 4720722 | 3343467 |
| 1 | 202402 | 40 | 4373408 | 3012826 |
| 1 | 202402 | 50 | 2908999 | 1871757 |

… (33,515 more rows in the original file)

**Table: fact\_store\_week** (3,353 rows)

| store\_key | week\_key | tickets | days\_traded | inv\_cost\_c |
|---|---|---|---|---|
| 1 | 202401 | 4773 | 7 | 293018403 |
| 1 | 202402 | 6453 | 7 | 304772059 |
| 1 | 202403 | 6448 | 7 | 294109501 |
| 1 | 202404 | 6417 | 7 | 302431627 |
| 1 | 202405 | 6790 | 7 | 298163137 |
| 1 | 202406 | 6458 | 7 | 304764444 |
| 1 | 202407 | 6422 | 7 | 307570396 |
| 1 | 202408 | 6617 | 7 | 311732946 |
| 1 | 202409 | 6411 | 7 | 309763065 |
| 1 | 202410 | 6328 | 7 | 318229842 |
| 1 | 202411 | 6729 | 7 | 325665944 |
| 1 | 202412 | 7012 | 7 | 321663720 |
| 1 | 202413 | 7459 | 7 | 328599067 |
| 1 | 202414 | 7436 | 6 | 316291511 |
| 1 | 202415 | 7635 | 7 | 328493745 |

… (3,338 more rows in the original file)

**Table: fact\_plan\_week** (3,307 rows)

| store\_no | week\_key | plan\_sales\_c |
|---|---|---|
| 101 | 202501 | 28690000 |
| 101 | 202502 | 37980000 |
| 101 | 202503 | 38360000 |
| 101 | 202504 | 38650000 |
| 101 | 202505 | 40610000 |
| 101 | 202506 | 38310000 |
| 101 | 202507 | 38230000 |
| 101 | 202508 | 38730000 |
| 101 | 202509 | 38640000 |
| 101 | 202510 | 37810000 |
| 101 | 202511 | 40530000 |
| 101 | 202512 | 41640000 |
| 101 | 202513 | 43240000 |
| 101 | 202514 | 44020000 |
| 101 | 202515 | 45860000 |

… (3,292 more rows in the original file)

**Table: published\_scorecard** (545 rows)

| fiscal\_year | fiscal\_period | level | entity\_id | net\_sales\_c | ly\_sales\_c | comp\_sales\_c | comp\_ly\_sales\_c | gm\_c | ly\_gm\_c | tickets | ly\_tickets | plan\_sales\_c | gmroi | published\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025 | 1 | COMPANY | ALL | 2478986958 | 2346599228 | 2388078425 | 2327794182 | 759062444 | 718042482 | 410414 | 404040 | 2493680000 | 1.838 | 2025-01-31 |
| 2025 | 1 | DEPT | 10 | 635178917 | 604976435 | 613627637 | 600505153 | 136647410 | 129567729 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 20 | 208755557 | 198855329 | 201528595 | 197221707 | 62423427 | 59642267 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 30 | 315010168 | 298849694 | 301439124 | 296409422 | 90270445 | 85366776 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 40 | 281133289 | 266571226 | 271364084 | 264631477 | 81197738 | 77438936 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 50 | 227232299 | 213050716 | 218441501 | 211590522 | 81816137 | 76433779 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 60 | 261273220 | 247177270 | 252984621 | 245210325 | 112576593 | 106567360 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 70 | 342312000 | 321677049 | 328864853 | 318511255 | 110808881 | 104769468 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 80 | 89623809 | 86193757 | 86477649 | 85534239 | 28149921 | 27253246 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 85 | 35312568 | 33421630 | 33819510 | 33134344 | 21886348 | 20707551 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DEPT | 95 | 83155131 | 75826122 | 79530851 | 75045738 | 33285544 | 30295370 |   |   |   |   | 2025-01-31 |
| 2025 | 1 | DISTRICT | D1 | 910491050 | 890369114 | 910491050 | 890369114 | 278120554 | 272317496 | 147681 | 149075 | 917060000 | 1.837 | 2025-01-31 |
| 2025 | 1 | DISTRICT | D2 | 983579800 | 880935130 | 900210656 | 880935130 | 302025252 | 270304042 | 163312 | 153120 | 984070000 | 1.87 | 2025-01-31 |
| 2025 | 1 | DISTRICT | D3 | 584916108 | 575294984 | 577376719 | 556489938 | 178916638 | 175420944 | 99421 | 101845 | 592550000 | 1.79 | 2025-01-31 |
| 2025 | 1 | STORE | 101 | 146698590 | 139497744 | 146698590 | 139497744 | 44649321 | 42263331 | 24316 | 24091 | 143680000 | 1.96 | 2025-01-31 |

… (530 more rows in the original file)

**Table: etl\_log** (109 rows)

| run\_id | run\_at | job | week\_key | rows\_loaded | status |
|---|---|---|---|---|---|
| 1 | 2024-01-08 04:17 | wk\_load | 202401 | 300 | OK |
| 2 | 2024-01-15 03:34 | wk\_load | 202402 | 300 | OK |
| 3 | 2024-01-22 04:51 | wk\_load | 202403 | 300 | OK |
| 4 | 2024-01-29 03:08 | wk\_load | 202404 | 300 | OK |
| 5 | 2024-02-05 04:25 | wk\_load | 202405 | 300 | OK |
| 6 | 2024-02-12 03:42 | wk\_load | 202406 | 300 | OK |
| 7 | 2024-02-19 04:59 | wk\_load | 202407 | 300 | OK |
| 8 | 2024-02-26 03:16 | wk\_load | 202408 | 300 | OK |
| 9 | 2024-03-04 04:33 | wk\_load | 202409 | 300 | OK |
| 10 | 2024-03-11 03:50 | wk\_load | 202410 | 300 | OK |
| 11 | 2024-03-18 04:07 | wk\_load | 202411 | 300 | OK |
| 12 | 2024-03-25 03:24 | wk\_load | 202412 | 300 | OK |
| 13 | 2024-04-01 04:41 | wk\_load | 202413 | 300 | OK |
| 14 | 2024-04-08 03:58 | wk\_load | 202414 | 300 | OK |
| 15 | 2024-04-15 04:15 | wk\_load | 202415 | 300 | OK |

… (94 more rows in the original file)

**Table: schema\_change** (1 rows)

| change\_id | applied\_on | description |
|---|---|---|
| BI-2291 | 2026-02-06 | Roll forward to fiscal 2026, four districts, Tenderline load, Period 1 |

**Table: ref\_comparison\_week** (157 rows)

| week\_key | ly\_week\_key | basis |
|---|---|---|
| 202401 |   | Same fiscal week number, as published |
| 202402 |   | Same fiscal week number, as published |
| 202403 |   | Same fiscal week number, as published |
| 202404 |   | Same fiscal week number, as published |
| 202405 |   | Same fiscal week number, as published |
| 202406 |   | Same fiscal week number, as published |
| 202407 |   | Same fiscal week number, as published |
| 202408 |   | Same fiscal week number, as published |
| 202409 |   | Same fiscal week number, as published |
| 202410 |   | Same fiscal week number, as published |
| 202411 |   | Same fiscal week number, as published |
| 202412 |   | Same fiscal week number, as published |
| 202413 |   | Same fiscal week number, as published |
| 202414 |   | Same fiscal week number, as published |
| 202415 |   | Same fiscal week number, as published |

… (142 more rows in the original file)

**Table: ref\_store\_comp** (33 rows)

| store\_no | comp\_store\_no | comp\_open\_date | note |
|---|---|---|---|
| 101 | 101 | 1978-04-03 |   |
| 102 | 102 | 1991-09-16 |   |
| 103 | 103 | 2003-03-10 |   |
| 104 | 104 | 1984-06-04 |   |
| 105 | 105 | 1996-10-07 |   |
| 106 | 106 | 1999-04-12 |   |
| 107 | 107 | 1988-08-22 |   |
| 108 | 108 | 1994-05-09 |   |
| 109 | 109 | 1981-03-16 |   |
| 110 | 110 | 2001-09-10 |   |
| 111 | 111 | 2006-03-20 |   |
| 112 | 112 | 1992-04-06 |   |
| 113 | 113 | 1986-09-08 |   |
| 114 | 114 | 1983-05-02 |   |
| 115 | 115 | 1997-03-17 |   |

… (18 more rows in the original file)

**Table: ref\_pos\_class** (21 rows)

| class\_id | dept\_no | in\_net\_sales | note |
|---|---|---|---|
| 101 | 10 | 1 | Bagged feed and mineral |
| 102 | 10 | 1 | Hay and bulk feed |
| 201 | 20 | 1 | Animal health |
| 301 | 30 | 1 | Pet food |
| 302 | 30 | 1 | Pet supplies |
| 401 | 40 | 1 | Fence, posts and gates |
| 402 | 40 | 1 | Tanks, feeders and farm hardware |
| 501 | 50 | 1 | Tools and hardware |
| 601 | 60 | 1 | Workwear |
| 602 | 60 | 1 | Footwear |
| 701 | 70 | 1 | Stoves, heaters and pellets |
| 702 | 70 | 1 | Seasonal goods |
| 801 | 80 | 1 | Lawn, garden and seed |
| 802 | 80 | 1 | Tractor and trailer parts |
| 851 | 85 | 1 | Rental, repair and sharpening |

… (6 more rows in the original file)

**Table: ref\_pos\_parallel** (5 rows)

| store\_no | date\_from | date\_to | system\_kept |
|---|---|---|---|
| 103 | 2026-01-11 | 2026-01-13 | legacy |
| 106 | 2026-01-11 | 2026-01-13 | legacy |
| 112 | 2026-01-11 | 2026-01-13 | legacy |
| 119 | 2026-01-11 | 2026-01-13 | legacy |
| 115 | 2026-01-18 | 2026-01-20 | legacy |

**Table: etl\_exception** (6 rows)

| store\_no | bus\_date | kind | system | net\_sales\_c | tickets | detail |
|---|---|---|---|---|---|---|
| 112 | 2026-01-11 | TERMINAL ABSENT | tenderline | 277169 |   | Lane 3 had no connection. Sales are complete in the mart: the legacy copy of this parallel day is the one loaded. |
| 112 | 2026-01-12 | TERMINAL ABSENT | tenderline | 435574 |   | Lane 3 had no connection. Sales are complete in the mart: the legacy copy of this parallel day is the one loaded. |
| 117 | 2026-01-02 | LATE POLL, FISCAL 2025, NOT LOADED | legacy | 937095 | 154 | Register 3 polled January 6, after fiscal 2025 week 53 was loaded January 5. Not in the published figures. |
| 125 | 2026-01-25 | DAY MISSING FROM EXTRACT | tenderline |   |   | The store traded all day. The site poller was down and no file was written. Host detail is kept 45 days. |
| 126 | 2026-01-24 | STORE DID NOT OPEN | both | 0 | 0 | Ice. Store did not open. |
| 128 | 2026-01-24 | STORE DID NOT OPEN | both | 0 | 0 | Ice. Store did not open. |

## Store\_Scorecard\_FY26\_P01.xlsx

[Open the file](output/Store_Scorecard_FY26_P01.xlsx) · Excel workbook, 38 KB

**Sheet: Scorecard**

|   | Sac River Farm &amp; Home: Store Scorecard |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Fiscal 2026, Period 1: four weeks, January 4 to January 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Led by | Net sales | LY sales | Change | Comp sales | Gross margin % | LY margin % | Change (bps) | Tickets | Change | Average ticket | Change | Plan | vs Plan |
| COMPANY\|ALL | Company | Donald Tesfaye | 26,400,472.99 | 26,483,953.24 | -0.0032 | -0.0243 | 0.3065 | 0.3057 | 7.5588 | 425935 | -0.0297 | 61.9824 | 0.0274 | 26152300 | 0.0095 |
| DISTRICT\|D1 | D1 Central | Otis Hawkins | 9,808,027.80 | 10,089,625.56 | -0.0279 | -0.0262 | 0.3059 | 0.3047 | 12.9235 | 157667 | -0.0554 | 62.2072 | 0.0291 | 9848800 | -0.0041 |
| DISTRICT\|D2 | D2 West | Regina Payne | 7,433,647.38 | 6,937,540.65 | 0.0715 | -0.0114 | 0.3044 | 0.3037 | 6.5292 | 120538 | 0.0508 | 61.6706 | 0.0197 | 7304700 | 0.0177 |
| DISTRICT\|D3 | D3 South | Soo-ah Black | 6,212,927.93 | 6,401,819.29 | -0.0295 | -0.0295 | 0.3086 | 0.3079 | 6.4636 | 101207 | -0.063 | 61.3883 | 0.0357 | 6057300 | 0.0257 |
| DISTRICT\|D4 | D4 Plains | Donald Tesfaye (acting) | 2,945,869.88 | 3,054,967.74 | -0.0357 | -0.0357 | 0.3091 | 0.3091 | -0.3798 | 46523 | -0.0576 | 63.3207 | 0.0232 | 2941500 | 0.0015 |
|   | Comp sales cover comparable store-weeks only. See Notes for the basis of every column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | LY is the same four weeks of last January, January 5 to February 1, 2025, on the new districts. It is not the Period 1 figure issued last year. The LY Walk tab goes from one to the other. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | South: Berryville (125) is missing one day, Sunday January 25, about \$16,500. With it, South comp would be about -2.7% and Berryville about -1.8%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | vs Plan: the plan for week 1 was set on last year's New Year's week, so Period 1 plan is light by about \$1.75 million. Judge the period on comp sales. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Stores**

|   | Stores |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | Fiscal 2026, Period 1: four weeks, January 4 to January 31, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Store | Name | District | Net sales | LY sales | Change | Comp sales | Gross margin % | LY margin % | Change (bps) | Tickets | Change | Average ticket | Change | Plan |
| STORE\|101 | 101 | Springfield North | D1 | 1,519,059.22 | 1,571,698.35 | -0.0335 | -0.0335 | 0.3035 | 0.3034 | 1.4857 | 24519 | -0.0637 | 61.9544 | 0.0323 | 1528600 |
| STORE\|102 | 102 | Springfield South | D1 | 1,360,598.88 | 1,382,789.58 | -0.016 | -0.016 | 0.3005 | 0.3001 | 3.5827 | 20682 | -0.0003 | 65.7866 | -0.0158 | 1351100 |
| STORE\|103 | 103 | Republic | D1 | 967794 | 963266 | 0.0047 | 0.0047 | 0.3061 | 0.3003 | 57.7421 | 16208 | -0.0411 | 59.7109 | 0.0478 | 922900 |
| STORE\|104 | 104 | Bolivar | D1 | 1,028,996.59 | 1,063,405.07 | -0.0324 | -0.0324 | 0.3061 | 0.3035 | 25.5194 | 16102 | -0.0426 | 63.9049 | 0.0107 | 1027200 |
| STORE\|105 | 105 | Buffalo | D1 | 598875 | 482483 | 0.2412 | -0.0052 | 0.3056 | 0.3019 | 36.8874 | 10339 | 0.159 | 57.9239 | 0.071 | 571000 |
| STORE\|106 | 106 | Marshfield | D1 | 718994 | 740540 | -0.0291 | -0.0291 | 0.3154 | 0.3152 | 1.5648 | 11600 | -0.0679 | 61.9823 | 0.0416 | 715200 |
| STORE\|107 | 107 | Lebanon | D1 | 938522 | 951842 | -0.014 | -0.014 | 0.3131 | 0.3117 | 14.1351 | 14184 | -0.0141 | 66.1677 | 0.0001 | 918600 |
| STORE\|108 | 108 | Aurora | D1 | 661612 | 686048 | -0.0356 | -0.0356 | 0.3095 | 0.3089 | 6.4625 | 10960 | -0.0836 | 60.3661 | 0.0524 | 659000 |
| STORE\|109 | 109 | El Dorado Springs | D1 | 203415 | 355447 | -0.4277 | -0.0576 | 0.3022 | 0.2989 | 33.2905 | 3166 | -0.4364 | 64.2498 | 0.0153 | 340800 |
| STORE\|110 | 110 | Mount Vernon | D1 | 698599 | 740476 | -0.0566 | -0.0566 | 0.3064 | 0.3058 | 6.0449 | 12008 | -0.1198 | 58.1778 | 0.0718 | 706300 |
| STORE\|111 | 111 | Ozark | D1 | 1,111,561.98 | 1,151,629.74 | -0.0348 | -0.0348 | 0.3021 | 0.3036 | -15.6401 | 17899 | -0.0745 | 62.1019 | 0.0429 | 1108100 |
| STORE\|115 | 115 | Neosho | D2 | 861873 | 874269 | -0.0142 | -0.0142 | 0.316 | 0.3147 | 13.3259 | 15011 | -0.0622 | 57.4161 | 0.0512 | 834700 |
| STORE\|116 | 116 | Carthage | D2 | 910976 | 929262 | -0.0197 | -0.0197 | 0.2968 | 0.2929 | 38.888 | 14787 | -0.0494 | 61.6066 | 0.0313 | 894500 |
| STORE\|117 | 117 | Joplin | D2 | 1,297,720.85 | 1,356,939.95 | -0.0436 | -0.0436 | 0.3055 | 0.3084 | -28.7578 | 20000 | -0.023 | 64.886 | -0.0212 | 1315500 |
| STORE\|118 | 118 | Lamar | D2 | 570851 | 552201 | 0.0338 | 0.0338 | 0.3059 | 0.3072 | -13.0031 | 9592 | -0.0003 | 59.5132 | 0.0341 | 532200 |
| STORE\|126 | 126 | Siloam Springs | D2 | 885674 | 978259 | -0.0946 | -0.0946 | 0.2944 | 0.2947 | -2.5487 | 14324 | -0.1101 | 61.8315 | 0.0174 | 942800 |
| STORE\|130 | 130 | Miami | D2 | 793433 | 755164 | 0.0507 | 0.0507 | 0.3125 | 0.3104 | 21.3843 | 13699 | -0.0212 | 57.9191 | 0.0735 | 728300 |
| STORE\|131 | 131 | Vinita | D2 | 566610 | n/a | n/a | n/a | 0.3046 | n/a | n/a | 9169 | n/a | 61.7962 | n/a | 534000 |
| STORE\|132 | 132 | Grove | D2 | 828674 | 802131 | 0.0331 | 0.0391 | 0.2969 | 0.2942 | 26.4438 | 12745 | 0.0633 | 65.0196 | -0.0284 | 860400 |
| STORE\|133 | 133 | Monett | D2 | 717835 | 689316 | 0.0414 | 0.0414 | 0.3086 | 0.3092 | -5.1154 | 11211 | 0.0191 | 64.0295 | 0.0219 | 662300 |
| STORE\|112 | 112 | Ava | D3 | 576165 | 599128 | -0.0383 | -0.0383 | 0.3127 | 0.3102 | 24.6231 | 8719 | -0.0345 | 66.0816 | -0.0039 | 580200 |
| STORE\|113 | 113 | Mountain Grove | D3 | 665122 | 683644 | -0.0271 | -0.0271 | 0.3149 | 0.3147 | 2.0336 | 11075 | -0.0811 | 60.0562 | 0.0587 | 666600 |
| STORE\|120 | 120 | West Plains | D3 | 1,018,992.80 | 1,033,552.03 | -0.0141 | -0.0141 | 0.3129 | 0.3104 | 25.7233 | 17722 | -0.0718 | 57.4987 | 0.0622 | 878900 |
| STORE\|121 | 121 | Houston | D3 | 487488 | 503503 | -0.0318 | -0.0318 | 0.2941 | 0.2945 | -4.2527 | 7870 | -0.0595 | 61.9425 | 0.0295 | 488100 |
| STORE\|122 | 122 | Rolla | D3 | 973825 | 993269 | -0.0196 | -0.0196 | 0.3112 | 0.3097 | 15.2748 | 14710 | -0.0327 | 66.2015 | 0.0135 | 950800 |
| STORE\|123 | 123 | Harrison | D3 | 984350 | 1,016,808.78 | -0.0319 | -0.0319 | 0.3064 | 0.3059 | 5.3163 | 16406 | -0.0701 | 59.9994 | 0.041 | 976100 |
| STORE\|124 | 124 | Mountain Home | D3 | 880609 | 917158 | -0.0398 | -0.0398 | 0.3025 | 0.3038 | -12.5422 | 13846 | -0.0391 | 63.6003 | -0.0008 | 888100 |
| STORE\|125 | 125 | Berryville | D3 | 626377 | 654758 | -0.0433 | -0.0433 | 0.3101 | 0.3116 | -15.0085 | 10859 | -0.1106 | 57.6827 | 0.0757 | 628500 |
| STORE\|119 | 119 | Nevada | D4 | 847486 | 859846 | -0.0144 | -0.0144 | 0.306 | 0.3072 | -12.0402 | 13244 | -0.0328 | 63.9902 | 0.019 | 840900 |
| STORE\|127 | 127 | Fort Scott | D4 | 681730 | 703274 | -0.0306 | -0.0306 | 0.3138 | 0.3128 | 10.3569 | 10296 | -0.0272 | 66.2131 | -0.0035 | 671700 |
| STORE\|128 | 128 | Pittsburg | D4 | 828177 | 865116 | -0.0427 | -0.0427 | 0.3071 | 0.3063 | 8.3803 | 13764 | -0.0897 | 60.1698 | 0.0517 | 831500 |
| STORE\|129 | 129 | Parsons | D4 | 588477 | 626732 | -0.061 | -0.061 | 0.3108 | 0.3116 | -7.6035 | 9219 | -0.075 | 63.8331 | 0.015 | 597400 |
|   | 109 El Dorado Springs closed January 21. Its LY sales, LY tickets and plan are for all four weeks.   125 Berryville is missing Sunday January 25, about \$16,500. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 126 Siloam Springs and 128 Pittsburg did not open Saturday January 24 (ice).   133 Monett: LY is the old building, Store 114.   131 Vinita opened August 2025 and has no LY. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Departments**

|   | Departments |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
|   | Fiscal 2026, Period 1: four weeks, January 4 to January 31, 2026 |   |   |   |   |   |   |   |   |
|   | Dept | Name | Net sales | LY sales | Change | Comp sales | Gross margin % | LY margin % | Change (bps) |
| DEPT\|10 | 10 | Livestock &amp; Poultry Feed | 6,862,732.08 | 6,844,111.41 | 0.0027 | -0.0173 | 0.2162 | 0.2158 | 3.9827 |
| DEPT\|20 | 20 | Animal Health | 2,307,836.34 | 2,264,528.76 | 0.0191 | -0.0043 | 0.3009 | 0.2992 | 16.7433 |
| DEPT\|30 | 30 | Pet | 3,481,195.36 | 3,383,571.62 | 0.0289 | 0.0062 | 0.2861 | 0.2869 | -8.3801 |
| DEPT\|40 | 40 | Fencing &amp; Farm Hardware | 2,970,562.76 | 3,022,214.59 | -0.0171 | -0.0391 | 0.2909 | 0.289 | 19.2064 |
| DEPT\|50 | 50 | Tools &amp; Hardware | 2,410,027.11 | 2,437,875.13 | -0.0114 | -0.0307 | 0.361 | 0.3594 | 15.6867 |
| DEPT\|60 | 60 | Workwear &amp; Footwear | 2,779,618.13 | 2,758,631.24 | 0.0076 | -0.0133 | 0.4308 | 0.4305 | 3.6683 |
| DEPT\|70 | 70 | Seasonal &amp; Heating | 3,422,912.93 | 3,585,691.89 | -0.0454 | -0.0668 | 0.3256 | 0.3238 | 18.0576 |
| DEPT\|80 | 80 | Lawn, Garden &amp; Tractor | 974885 | 985868 | -0.0111 | -0.0331 | 0.3157 | 0.313 | 27.7923 |
| DEPT\|85 | 85 | Services | 390746 | 380103 | 0.028 | 0.0066 | 0.6206 | 0.6203 | 2.7943 |
| DEPT\|95 | 95 | Housewares, Toys &amp; Candy | 799958 | 821357 | -0.0261 | -0.0461 | 0.4006 | 0.4003 | 3.4529 |

**Sheet: LY Walk**

|   | LY walk: Period 1 as issued last year, to LY on this scorecard |   |   |   |   |   |
|---|---|---|---|---|---|---|
|   | Net sales in dollars. Fiscal 2026, Period 1: four weeks, January 4 to January 31, 2026 |   |   |   |   |   |
|   |   | D1 | D2 | D3 | D4 |   |
|   |   | D1 Central | D2 West | D3 South | D4 Plains | Company |
|   | Period 1, fiscal 2025, as issued January 31, 2025 | 9,104,910.50 | 9835798 | 5,849,161.08 | 0 | 24,789,869.58 |
|   | Take out week 1, December 29, 2024 to January 4, 2025 (New Year's week) | -1,811,030.31 | -2,009,534.01 | -1,072,541.92 | 0 | -4,893,106.24 |
|   | Add week 5, January 26 to February 1, 2025 (issued in Period 2) | 2,362,489.65 | 2,614,509.65 | 1,610,190.60 | 0 | 6,587,189.90 |
|   | January 5 to February 1, 2025, on last year's districts | 9,656,369.84 | 10,440,773.64 | 6,386,809.76 | 0 | 26,483,953.24 |
| 108 | 108 Aurora, West to Central | 686048 | -686048 | 0 | 0 | 0 |
| 110 | 110 Mount Vernon, West to Central | 740476 | -740476 | 0 | 0 | 0 |
| 119 | 119 Nevada, West to Plains | 0 | -859846 | 0 | 859846 | 0 |
| 122 | 122 Rolla, Central to South | -993269 | 0 | 993269 | 0 | 0 |
| 126 | 126 Siloam Springs, South to West | 0 | 978259 | -978259 | 0 | 0 |
| 127 | 127 Fort Scott, West to Plains | 0 | -703274 | 0 | 703274 | 0 |
| 128 | 128 Pittsburg, West to Plains | 0 | -865116 | 0 | 865116 | 0 |
| 129 | 129 Parsons, West to Plains | 0 | -626732 | 0 | 626732 | 0 |
|   | LY sales on this scorecard, January 5 to February 1, 2025, on the new districts | 10,089,625.56 | 6,937,540.65 | 6,401,819.29 | 3,054,967.74 | 26,483,953.24 |
|   | Check: LY sales from the Data tab | 10,089,625.56 | 6,937,540.65 | 6,401,819.29 | 3,054,967.74 | 26,483,953.24 |
|   | Difference | 0 | 0 | 0 | 0 | 0 |
|   | Why the weeks differ. Fiscal 2025 had 53 weeks, so fiscal 2026 starts a week later in the season. January 4 to 31, 2026 lines up, day for day, with January 5 to February 1, 2025. |   |   |   |   |   |
|   | Plains is new this year, so nothing was issued for it in January 2025. |   |   |   |   |   |
|   | Monett stays in West. Its LY is the old building's (Store 114), so the new store number moves no dollars. |   |   |   |   |   |
|   | Lamar (118) is still in West and Houston (121) is still in South for Period 1. They move on February 1 and will be in the Period 2 walk. |   |   |   |   |   |
|   | El Dorado Springs (109) stays in Central. Its LY is kept for all four weeks, although it closed on January 21. |   |   |   |   |   |

**Sheet: Data**

| key | fiscal\_year | fiscal\_period | level | entity\_id | entity\_name | district\_id | net\_sales\_c | ly\_sales\_c | comp\_sales\_c | comp\_ly\_sales\_c | gm\_c | ly\_gm\_c | tickets | ly\_tickets | plan\_sales\_c |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COMPANY\|ALL | 2026 | 1 | COMPANY | ALL | Company |   | 2640047299 | 2648395324 | 2536222143 | 2599490748 | 809114800 | 809671405 | 425935 | 438992 | 2615230000 |
| DISTRICT\|D1 | 2026 | 1 | DISTRICT | D1 | Central | D1 | 980802780 | 1008962556 | 961367031 | 987204952 | 300075053 | 307386563 | 157667 | 166909 | 984880000 |
| DISTRICT\|D2 | 2026 | 1 | DISTRICT | D2 | West | D2 | 743364738 | 693754065 | 658975331 | 666607093 | 226267766 | 210714144 | 120538 | 114707 | 730470000 |
| DISTRICT\|D3 | 2026 | 1 | DISTRICT | D3 | South | D3 | 621292793 | 640181929 | 621292793 | 640181929 | 191718578 | 197133604 | 101207 | 108012 | 605730000 |
| DISTRICT\|D4 | 2026 | 1 | DISTRICT | D4 | Plains | D4 | 294586988 | 305496774 | 294586988 | 305496774 | 91053403 | 94437094 | 46523 | 49364 | 294150000 |
| STORE\|101 | 2026 | 1 | STORE | 101 | Springfield North | D1 | 151905922 | 157169835 | 151905922 | 157169835 | 46104609 | 47678896 | 24519 | 26188 | 152860000 |
| STORE\|102 | 2026 | 1 | STORE | 102 | Springfield South | D1 | 136059888 | 138278958 | 136059888 | 138278958 | 40881650 | 41498868 | 20682 | 20688 | 135110000 |
| STORE\|103 | 2026 | 1 | STORE | 103 | Republic | D1 | 96779372 | 96326587 | 96779372 | 96326587 | 29623890 | 28929084 | 16208 | 16903 | 92290000 |
| STORE\|104 | 2026 | 1 | STORE | 104 | Bolivar | D1 | 102899659 | 106340507 | 102899659 | 106340507 | 31495672 | 32277477 | 16102 | 16818 | 102720000 |
| STORE\|105 | 2026 | 1 | STORE | 105 | Buffalo | D1 | 59887522 | 48248290 | 44264748 | 44496417 | 18301093 | 14566272 | 10339 | 8921 | 57100000 |
| STORE\|106 | 2026 | 1 | STORE | 106 | Marshfield | D1 | 71899410 | 74054034 | 71899410 | 74054034 | 22675087 | 23343008 | 11600 | 12445 | 71520000 |
| STORE\|107 | 2026 | 1 | STORE | 107 | Lebanon | D1 | 93852195 | 95184204 | 93852195 | 95184204 | 29385236 | 29667746 | 14184 | 14387 | 91860000 |
| STORE\|108 | 2026 | 1 | STORE | 108 | Aurora | D1 | 66161231 | 68604827 | 66161231 | 68604827 | 20479476 | 21191528 | 10960 | 11960 | 65900000 |
| STORE\|109 | 2026 | 1 | STORE | 109 | El Dorado Springs | D1 | 20341472 | 35544741 | 16528497 | 17539010 | 6147909 | 10624542 | 3166 | 5617 | 34080000 |
| STORE\|110 | 2026 | 1 | STORE | 110 | Mount Vernon | D1 | 69859911 | 74047599 | 69859911 | 74047599 | 21404201 | 22642495 | 12008 | 13642 | 70630000 |
| STORE\|111 | 2026 | 1 | STORE | 111 | Ozark | D1 | 111156198 | 115162974 | 111156198 | 115162974 | 33576230 | 34966647 | 17899 | 19340 | 110810000 |
| STORE\|115 | 2026 | 1 | STORE | 115 | Neosho | D2 | 86187321 | 87426881 | 86187321 | 87426881 | 27239117 | 27514370 | 15011 | 16007 | 83470000 |
| STORE\|116 | 2026 | 1 | STORE | 116 | Carthage | D2 | 91097629 | 92926158 | 91097629 | 92926158 | 27036460 | 27217770 | 14787 | 15556 | 89450000 |
| STORE\|117 | 2026 | 1 | STORE | 117 | Joplin | D2 | 129772085 | 135693995 | 129772085 | 135693995 | 39643551 | 41842838 | 20000 | 20470 | 131550000 |
| STORE\|118 | 2026 | 1 | STORE | 118 | Lamar | D2 | 57085073 | 55220064 | 57085073 | 55220064 | 17462655 | 16963941 | 9592 | 9595 | 53220000 |
| STORE\|126 | 2026 | 1 | STORE | 126 | Siloam Springs | D2 | 88567399 | 97825901 | 88567399 | 97825901 | 26075581 | 28826357 | 14324 | 16096 | 94280000 |
| STORE\|130 | 2026 | 1 | STORE | 130 | Miami | D2 | 79343337 | 75516380 | 79343337 | 75516380 | 24796070 | 23438598 | 13699 | 13996 | 72830000 |
| STORE\|131 | 2026 | 1 | STORE | 131 | Vinita | D2 | 56660963 |   |   |   | 17259027 |   | 9169 |   | 53400000 |
| STORE\|132 | 2026 | 1 | STORE | 132 | Grove | D2 | 82867449 | 80213064 | 55139005 | 53066092 | 24599640 | 23599558 | 12745 | 11986 | 86040000 |
| STORE\|133 | 2026 | 1 | STORE | 133 | Monett | D2 | 71783482 | 68931622 | 71783482 | 68931622 | 22155665 | 21310712 | 11211 | 11001 | 66230000 |
| STORE\|112 | 2026 | 1 | STORE | 112 | Ava | D3 | 57616529 | 59912787 | 57616529 | 59912787 | 18016636 | 18587150 | 8719 | 9031 | 58020000 |
| STORE\|113 | 2026 | 1 | STORE | 113 | Mountain Grove | D3 | 66512190 | 68364420 | 66512190 | 68364420 | 20946667 | 21516087 | 11075 | 12052 | 66660000 |
| STORE\|120 | 2026 | 1 | STORE | 120 | West Plains | D3 | 101899280 | 103355203 | 101899280 | 103355203 | 31887024 | 32076758 | 17722 | 19093 | 87890000 |
| STORE\|121 | 2026 | 1 | STORE | 121 | Houston | D3 | 48748774 | 50350253 | 48748774 | 50350253 | 14335300 | 14827651 | 7870 | 8368 | 48810000 |
| STORE\|122 | 2026 | 1 | STORE | 122 | Rolla | D3 | 97382470 | 99326854 | 97382470 | 99326854 | 30305487 | 30758861 | 14710 | 15207 | 95080000 |
| STORE\|123 | 2026 | 1 | STORE | 123 | Harrison | D3 | 98434980 | 101680878 | 98434980 | 101680878 | 30164346 | 31104960 | 16406 | 17642 | 97610000 |
| STORE\|124 | 2026 | 1 | STORE | 124 | Mountain Home | D3 | 88060912 | 91715781 | 88060912 | 91715781 | 26640474 | 27861189 | 13846 | 14409 | 88810000 |
| STORE\|125 | 2026 | 1 | STORE | 125 | Berryville | D3 | 62637658 | 65475753 | 62637658 | 65475753 | 19422644 | 20400948 | 10859 | 12210 | 62850000 |
| STORE\|119 | 2026 | 1 | STORE | 119 | Nevada | D4 | 84748573 | 85984582 | 84748573 | 85984582 | 25933592 | 26415346 | 13244 | 13693 | 84090000 |
| STORE\|127 | 2026 | 1 | STORE | 127 | Fort Scott | D4 | 68172985 | 70327398 | 68172985 | 70327398 | 21393209 | 21996443 | 10296 | 10584 | 67170000 |
| STORE\|128 | 2026 | 1 | STORE | 128 | Pittsburg | D4 | 82817687 | 86511557 | 82817687 | 86511557 | 25434481 | 26496421 | 13764 | 15121 | 83150000 |
| STORE\|129 | 2026 | 1 | STORE | 129 | Parsons | D4 | 58847743 | 62673237 | 58847743 | 62673237 | 18292121 | 19528884 | 9219 | 9966 | 59740000 |
| DEPT\|10 | 2026 | 1 | DEPT | 10 | Livestock &amp; Poultry Feed |   | 686273208 | 684411141 | 660682510 | 672321757 | 148400402 | 147725169 |   |   |   |
| DEPT\|20 | 2026 | 1 | DEPT | 20 | Animal Health |   | 230783634 | 226452876 | 221521679 | 222482750 | 69437634 | 67755450 |   |   |   |
| DEPT\|30 | 2026 | 1 | DEPT | 30 | Pet |   | 348119536 | 338357162 | 333851968 | 331803397 | 99580270 | 97071272 |   |   |   |
| DEPT\|40 | 2026 | 1 | DEPT | 40 | Fencing &amp; Farm Hardware |   | 297056276 | 302221459 | 284919520 | 296523797 | 86413106 | 87335188 |   |   |   |
| DEPT\|50 | 2026 | 1 | DEPT | 50 | Tools &amp; Hardware |   | 241002711 | 243787513 | 231954039 | 239296432 | 86991179 | 87613945 |   |   |   |
| DEPT\|60 | 2026 | 1 | DEPT | 60 | Workwear &amp; Footwear |   | 277961813 | 275863124 | 267335348 | 270942775 | 119757924 | 118752523 |   |   |   |
| DEPT\|70 | 2026 | 1 | DEPT | 70 | Seasonal &amp; Heating |   | 342291293 | 358569189 | 328208196 | 351716276 | 111456211 | 116109099 |   |   |   |
| DEPT\|80 | 2026 | 1 | DEPT | 80 | Lawn, Garden &amp; Tractor |   | 97488467 | 98586794 | 93562489 | 96761430 | 30780884 | 30853673 |   |   |   |
| DEPT\|85 | 2026 | 1 | DEPT | 85 | Services |   | 39074608 | 38010332 | 37502210 | 37254731 | 24248605 | 23577524 |   |   |   |
| DEPT\|95 | 2026 | 1 | DEPT | 95 | Housewares, Toys &amp; Candy |   | 79995753 | 82135734 | 76684184 | 80387403 | 32048585 | 32877562 |   |   |   |

… (more columns in the original file)

**Sheet: Walk Data**

| fiscal\_year | fiscal\_period | step | step\_name | district\_id | store\_no | amount\_c |
|---|---|---|---|---|---|---|
| 2026 | 1 | 1 | Published last year | D1 |   | 910491050 |
| 2026 | 1 | 1 | Published last year | D2 |   | 983579800 |
| 2026 | 1 | 1 | Published last year | D3 |   | 584916108 |
| 2026 | 1 | 2 | Weeks published last year that are not comparison weeks | D1 |   | -181103031 |
| 2026 | 1 | 2 | Weeks published last year that are not comparison weeks | D2 |   | -200953401 |
| 2026 | 1 | 2 | Weeks published last year that are not comparison weeks | D3 |   | -107254192 |
| 2026 | 1 | 3 | Comparison weeks published in another period | D1 |   | 236248965 |
| 2026 | 1 | 3 | Comparison weeks published in another period | D2 |   | 261450965 |
| 2026 | 1 | 3 | Comparison weeks published in another period | D3 |   | 161019060 |
| 2026 | 1 | 4 | Store moved out | D2 | 108 | -68604827 |
| 2026 | 1 | 4 | Store moved in | D1 | 108 | 68604827 |
| 2026 | 1 | 4 | Store moved out | D2 | 110 | -74047599 |
| 2026 | 1 | 4 | Store moved in | D1 | 110 | 74047599 |
| 2026 | 1 | 4 | Store moved out | D2 | 119 | -85984582 |
| 2026 | 1 | 4 | Store moved in | D4 | 119 | 85984582 |
| 2026 | 1 | 4 | Store moved out | D1 | 122 | -99326854 |
| 2026 | 1 | 4 | Store moved in | D3 | 122 | 99326854 |
| 2026 | 1 | 4 | Store moved out | D3 | 126 | -97825901 |
| 2026 | 1 | 4 | Store moved in | D2 | 126 | 97825901 |
| 2026 | 1 | 4 | Store moved out | D2 | 127 | -70327398 |
| 2026 | 1 | 4 | Store moved in | D4 | 127 | 70327398 |
| 2026 | 1 | 4 | Store moved out | D2 | 128 | -86511557 |
| 2026 | 1 | 4 | Store moved in | D4 | 128 | 86511557 |
| 2026 | 1 | 4 | Store moved out | D2 | 129 | -62673237 |
| 2026 | 1 | 4 | Store moved in | D4 | 129 | 62673237 |
| 2026 | 1 | 5 | LY on this scorecard | D1 |   | 1008962556 |
| 2026 | 1 | 5 | LY on this scorecard | D2 |   | 693754065 |
| 2026 | 1 | 5 | LY on this scorecard | D3 |   | 640181929 |
| 2026 | 1 | 5 | LY on this scorecard | D4 |   | 305496774 |

**Sheet: Notes**

- Notes to Period 1, fiscal 2026
- Issued February 6, 2026 by Business Intelligence. Source: salesmart.db, v\_scorecard.
- LY (sales, margin, tickets, average ticket). LY is January 5 to February 1, 2025: the same weekdays at the same point in the season. Fiscal 2025 had 53 weeks, so LY is not the four weeks issued as Period 1 last year. The LY Walk tab goes from one to the other, district by district.
- Districts. Every line, this year and LY, is on the districts in force in Period 1. Aurora (108) and Mount Vernon (110) are in Central, Rolla (122) in South, Siloam Springs (126) in West, and Nevada (119), Fort Scott (127), Pittsburg (128) and Parsons (129) in Plains. Lamar (118) stays in West and Houston (121) in South until February 1.
- Comp sales. A store-week counts when the store traded at least five days both years and had been open 56 weeks. Left out, with their LY: Vinita (131), all four weeks; Grove (132), week 1; El Dorado Springs (109), weeks 3 and 4; Buffalo (105), week 4, because it traded only two days in the LY week.
- Berryville (125) is missing Sunday January 25. The store traded, but the file was never written. Nothing has been estimated into the figures. The day is worth about \$16,500: Berryville comp would be about -1.8% instead of -4.3%, South about -2.7% instead of -3.0%, the company still -2.4%.
- Siloam Springs (126) and Pittsburg (128) did not open on Saturday January 24 because of ice. A Saturday is worth about \$52,000 at Siloam Springs and \$49,000 at Pittsburg. Both stores traded six days that week, so the week stays in comp sales.
- Monett (133) is the same store as 114. Its LY and its GMROI history are from the Cleveland Avenue building.
- El Dorado Springs (109) closed January 21. Its LY sales, LY tickets and plan stay in Central for all four weeks, so total change and vs Plan carry the closure there. Comp sales does not.
- Vinita (131) opened August 10, 2025. It has sales and a plan but no LY, which lifts total change in West. It enters comp sales September 6, 2026.
- Plan is the Board's plan of December 18, 2025, unchanged, with Monett's plan shown under Store 133. It was spread by fiscal week number, so week 1 was set on last year's New Year's week and Period 1 plan is about \$1.75 million lighter than four ordinary January weeks would give.
- GMROI covers the 52 weeks to January 31, 2026, with each store's full history in its present district. Period 12 covered 53 weeks, so the two are not directly comparable.
- Net sales on the new registers. Gift card sales, Round-Up donations and hunting and fishing permits are not net sales and are left out. LP cylinder exchange is in Seasonal &amp; Heating (70), as before. Cost includes inbound freight at fiscal 2026 rates.
- Definitions are in the Sales Mart readme, version 1.4.
