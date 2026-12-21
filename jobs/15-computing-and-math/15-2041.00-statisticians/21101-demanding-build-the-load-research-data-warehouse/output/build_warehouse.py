#!/usr/bin/env python3
"""
Build the load research warehouse (one SQLite file) from the District's source files.

    python build_warehouse.py --src inputs --out wrv_load_research.sqlite

Needs Python 3.9 or later and openpyxl. Nothing else.

WHAT IT READS, all from --src
    ami_hourly_archive_*.csv        every year found is loaded
    mv90_15min_archive_*.csv        every year found is loaded
    system_hourly_load_*.csv        every year found is loaded
    load_control_log_*.csv          every year found is loaded
    extract_batch_log*.csv          every file found is loaded
    cis_extract_*.xlsx              the latest by file name (its logs go back to the start)
    load_research_sample_*.xlsx     the latest by file name

TO ADD 2026 OR 2027
    Put the new year's files beside the 2025 files, add a line to SNAPSHOTS below, and run it again.
    The whole file is rebuilt every time. No table, column or view is specific to a year.
    --from and --to (first and last local day) cut a shorter file if the size limit matters.

IT STOPS, and writes no file, if something does not reconcile: a batch total, a batch missing from the
log, a meter with no known location, a tariff code not in Rate Codes, a rate or multiplier history that
does not replay to the present value, and so on. Every check that passed is left in table load_check.

CONFIDENTIALITY (Data Sharing Terms 2026-014, section 3)
    Names, addresses, account, service point, meter, recorder and switch numbers are read to make the
    joins and are never written to the database. Free-text remarks go through CLEARED_TEXT: a remark not
    on that list is replaced by WITHHELD. Read new remarks before adding them to the list.
"""
import argparse, csv, glob, hashlib, os, re, sqlite3, sys
from collections import defaultdict
from datetime import date, datetime, timedelta

import openpyxl

# ---------------------------------------------------------------- settings
SNAPSHOTS = [  # name, records as known at the end of this minute, what it is for
    ("CURRENT", "9999-12-31 00:00", "Latest records held. Moves when the file is rebuilt with newer records."),
    ("INTERIM_2025-10-15", "2025-10-15 23:59", "End of day of the District interim letter, 15 October 2025."),
    ("EXTRACT_2026-05-11", "2026-05-11 23:59", "Date of the first customer system extract. Use to repeat 2025 answers later."),
]
MIN_CUSTOMERS_FOR_DETAIL = 5   # terms 3.3: below this, town and business type are not given
WITHHELD = "withheld"
CLEARED_TEXT = {
    # rate log
    "CIS conversion", "Rate review", "New service", "2025 tariff filing - schedule renumbering",
    "Load control rider", "Load control rider. Switch in service 6/30, application found unposted",
    "VOID - rider keyed to wrong service point", "Load control rider, correct service point",
    "Left load control rider, letter dated 8/15 located",
    "Over 150 kW 3 of last 12 mo, LP availability clause. Rebill from Aug",
    # equipment log
    "phone line retired", "CTs replaced, motor upsize", "switch chattering", "CTs replaced, service upgrade",
    "weak signal", "prewire for 2026 rider", "see above",
    "Field check found 400:5 CTs on new panel, card said 200:5. Wrong since set.",
    "CTs hung 6/24 are 600:5 per nameplate photo",
    # meter history
    "VT 60:1 incl. in mult", "house razed, service retired", "no comm since 8/1, removed",
    "from stock, tested 8/1", "dead display", "from stock", "periodic exchange",
    "CTs to 400:5 with exchange", "new panel 5/20",
    # sample workbook
    "Service retired", "Owner withdrew, letter received 8/29", "Replaces LR-016", "Replaces LR-038", "Standby",
    # batch log and load control log
    "Cairo collector outage 8/5-8/7, registers re-interrogated", "register reads replace estimates 7/22-7/24",
    "register failing, readings withdrawn", "probe read, modem down 9/2-9/5",
    "storm cell over Cairo/Dannebrog, load fell off. No signal sent.",
    "same event, release moved 1930 to 2115", "CT at Alda sub hot, watch",
}
CLASS_ORDER = ["Residential", "General Service", "Irrigation Firm", "Irrigation Interruptible", "Large Power"]
OPEN = "9999-12-31 23:59"

# ---------------------------------------------------------------- tables
DDL = """
CREATE TABLE source_file (      -- one row per District file read
  file_id INTEGER PRIMARY KEY, file_name TEXT NOT NULL UNIQUE, sha256 TEXT NOT NULL);

CREATE TABLE batch (            -- one row per export batch in the District batch log
  batch_id INTEGER PRIMARY KEY, system TEXT NOT NULL, batch_type TEXT NOT NULL,
  posted_at TEXT NOT NULL,      -- when the readings became District records
  first_day TEXT, last_day TEXT,
  rows_logged INTEGER, rows_found INTEGER,
  ch1_sum_logged REAL, ch1_sum_found REAL,   -- plain sum as it sits in the file, before multiplier
  disposition TEXT, comment TEXT);

CREATE TABLE source_line (      -- one row per line of the two archives (batch x meter x channel x day)
  line_id INTEGER PRIMARY KEY, -- loaded in posting order, so later batches have higher numbers
  file_id INTEGER NOT NULL REFERENCES source_file, line_no INTEGER NOT NULL,   -- header is line 1
  batch_id INTEGER NOT NULL REFERENCES batch, channel INTEGER NOT NULL,
  read_date TEXT NOT NULL,      -- local day for AMI, Central Standard Time day for MV-90
  posted_at TEXT NOT NULL,
  superseded_at TEXT NOT NULL); -- when a later batch replaced this line; 9999-12-31 23:59 if none has

CREATE TABLE hour (             -- one row per clock hour
  hour_id INTEGER PRIMARY KEY, -- hours since 2025-01-01 00:00 Central Standard Time; never repeats
  start_local TEXT NOT NULL,    -- prevailing time
  end_local TEXT NOT NULL,      -- prevailing time; midnight shows as 00:00 of the next day
  date TEXT NOT NULL, month TEXT NOT NULL, hour_ending TEXT NOT NULL,  -- 01 to 24; 02* is the second pass in November
  start_cst TEXT NOT NULL,      -- recorder time
  system_mw REAL);              -- dispatch average MW; includes losses and wholesale towns

CREATE TABLE stratum (          -- one row per sample stratum
  stratum TEXT PRIMARY KEY, class_at_selection TEXT NOT NULL, size_range TEXT,
  frame_customers INTEGER NOT NULL, points_selected INTEGER NOT NULL, taken_with_certainty TEXT);

CREATE TABLE tariff_code (      -- one row per tariff code, old and new numbering
  rate_code TEXT PRIMARY KEY, schedule TEXT NOT NULL, rate_class TEXT NOT NULL, class_order INTEGER NOT NULL);

CREATE TABLE customer (         -- one row per sample customer, as the records stand now
  sample_no TEXT PRIMARY KEY, stratum TEXT NOT NULL REFERENCES stratum,
  class_at_selection TEXT NOT NULL, role TEXT NOT NULL,
  first_day_in_sample TEXT, last_day_in_sample TEXT,       -- both days count; null first day = never in
  rate_code_now TEXT REFERENCES tariff_code, rate_class_now TEXT NOT NULL,
  class_changed TEXT NOT NULL,       -- Y if the rate class has changed since the first hour in this file
  expansion_weight_as_drawn REAL,    -- frame count / points drawn. Not the weight for an hour: see point_hour
  metering TEXT NOT NULL, net_metered TEXT NOT NULL,
  town TEXT, business_type TEXT, connected_hp REAL,
  detail_withheld TEXT NOT NULL, note TEXT);

CREATE TABLE rate_change_log (  -- one row per line of the District rate log
  log_seq INTEGER PRIMARY KEY, sample_no TEXT NOT NULL REFERENCES customer,
  effective TEXT NOT NULL, entered TEXT NOT NULL, old_code TEXT, new_code TEXT NOT NULL, reason TEXT);

CREATE TABLE rate_history (     -- one row per customer, rate code, stretch of time it applied, and stretch of time we believed it
  sample_no TEXT NOT NULL REFERENCES customer, rate_code TEXT NOT NULL REFERENCES tariff_code, rate_class TEXT NOT NULL,
  valid_from TEXT NOT NULL, valid_to TEXT NOT NULL,     -- true in the field or on the tariff: from <= t < to
  known_from TEXT NOT NULL, known_to TEXT NOT NULL,     -- what the records said:              from <= t < to
  log_seq INTEGER NOT NULL REFERENCES rate_change_log,
  PRIMARY KEY (sample_no, valid_from, known_from)) WITHOUT ROWID;

CREATE TABLE sample_history (   -- one row per customer, stretch of days in the sample, and stretch of time we believed it
  sample_no TEXT NOT NULL REFERENCES customer, stratum TEXT NOT NULL REFERENCES stratum,
  valid_from TEXT NOT NULL, valid_to TEXT NOT NULL, known_from TEXT NOT NULL, known_to TEXT NOT NULL,
  PRIMARY KEY (sample_no, valid_from, known_from)) WITHOUT ROWID;

CREATE TABLE meter_set (        -- one row per meter installed at a sample customer. Stands in for the meter number
  meter_ref INTEGER PRIMARY KEY, -- sample number x 100 + order set: 1302 is the second meter at LR-013
  sample_no TEXT NOT NULL REFERENCES customer, metering TEXT NOT NULL,
  set_at TEXT NOT NULL, removed_at TEXT, set_entered TEXT NOT NULL,
  multiplier_on_record REAL NOT NULL,       -- as the customer system shows it now. For MV-90 it is for the record only
  same_meter_as INTEGER REFERENCES meter_set, -- the same meter at its previous sample customer, if it moved
  remark TEXT);

CREATE TABLE equipment_change_log (  -- one row per line of the District equipment log
  log_seq INTEGER PRIMARY KEY, meter_ref INTEGER NOT NULL REFERENCES meter_set,
  field TEXT NOT NULL, old_value TEXT, new_value TEXT, effective TEXT NOT NULL, entered TEXT NOT NULL, remark TEXT);

CREATE TABLE multiplier_history (    -- one row per meter, multiplier, stretch of time it applied, and stretch of time we believed it
  meter_ref INTEGER NOT NULL REFERENCES meter_set,
  multiplier REAL NOT NULL,          -- multiply the stored reading by this. Always 1 for MV-90
  valid_from TEXT NOT NULL, valid_to TEXT NOT NULL, known_from TEXT NOT NULL, known_to TEXT NOT NULL,
  log_seq INTEGER REFERENCES equipment_change_log,
  PRIMARY KEY (meter_ref, valid_from, known_from)) WITHOUT ROWID;

CREATE TABLE control_group_history ( -- one row per customer and stretch of days behind a load control switch
  sample_no TEXT NOT NULL REFERENCES customer, control_group TEXT NOT NULL,
  valid_from TEXT NOT NULL, valid_to TEXT NOT NULL,     -- the District does not log when this was entered
  PRIMARY KEY (sample_no, valid_from)) WITHOUT ROWID;

CREATE TABLE load_control_event (    -- one row per line of the dispatch log
  event_line INTEGER PRIMARY KEY, event TEXT NOT NULL, called TEXT, start_local TEXT NOT NULL, end_local TEXT NOT NULL,
  groups_logged TEXT NOT NULL, status TEXT NOT NULL,
  governs TEXT NOT NULL,             -- Y on the one line that says what was carried out; N if cancelled or replaced
  remark TEXT);

CREATE TABLE load_control_event_group (  -- one row per dispatch log line and group called. ALL is written out as A to D
  event_line INTEGER NOT NULL REFERENCES load_control_event, control_group TEXT NOT NULL,
  PRIMARY KEY (event_line, control_group)) WITHOUT ROWID;

CREATE TABLE reading_hourly (   -- one row per AMI meter, channel, hour and batch, as recorded
  hour_id INTEGER NOT NULL REFERENCES hour, meter_ref INTEGER NOT NULL REFERENCES meter_set,
  channel INTEGER NOT NULL,     -- 1 delivered to the customer, 2 received from the customer
  line_id INTEGER NOT NULL REFERENCES source_line,
  register_units REAL,          -- BEFORE the multiplier. Null when missing
  status TEXT NOT NULL,         -- A actual, E estimated, M missing, X withdrawn, P part hour
  PRIMARY KEY (hour_id, meter_ref, channel, line_id)) WITHOUT ROWID;

CREATE TABLE reading_15min (    -- one row per MV-90 recorder, channel, 15 minutes and batch, as recorded
  hour_id INTEGER NOT NULL REFERENCES hour, quarter INTEGER NOT NULL,   -- 1 ends at :15, 4 ends on the hour
  meter_ref INTEGER NOT NULL REFERENCES meter_set,
  channel INTEGER NOT NULL,     -- 1 kWh delivered, 2 kVARh lagging
  line_id INTEGER NOT NULL REFERENCES source_line,
  quantity REAL,                -- kWh or kVARh in the 15 minutes; transformer ratios already in
  status TEXT NOT NULL,
  PRIMARY KEY (hour_id, quarter, meter_ref, channel, line_id)) WITHOUT ROWID;

CREATE TABLE snapshot (         -- one row per date the records can be viewed at. Add a row to get another date
  snapshot TEXT PRIMARY KEY, known_at TEXT NOT NULL, purpose TEXT);

CREATE TABLE load_check (       -- one row per check made by the build
  check_no INTEGER PRIMARY KEY, check_name TEXT NOT NULL, expected TEXT, found TEXT, result TEXT NOT NULL);
"""

# ---------------------------------------------------------------- views
VIEWS = """
CREATE VIEW reading_hourly_kwh AS
-- One row per snapshot, AMI meter, channel and hour: the reading in force, in kWh, traced to its source line
SELECT s.snapshot, m.sample_no, r.meter_ref, r.channel, r.hour_id, h.date, h.hour_ending, r.status,
       r.register_units, x.multiplier, r.register_units * x.multiplier AS kwh,
       l.batch_id, f.file_name, l.line_no
FROM snapshot s CROSS JOIN reading_hourly r
JOIN source_line l ON l.line_id = r.line_id AND l.posted_at <= s.known_at AND l.superseded_at > s.known_at
JOIN hour h ON h.hour_id = r.hour_id
JOIN meter_set m ON m.meter_ref = r.meter_ref
JOIN source_file f ON f.file_id = l.file_id
JOIN multiplier_history x ON x.meter_ref = r.meter_ref
     AND x.valid_from <= h.start_local AND x.valid_to > h.start_local
     AND x.known_from <= s.known_at AND x.known_to > s.known_at;

CREATE VIEW reading_15min_kw AS
-- One row per snapshot, MV-90 recorder, channel and 15 minutes: the reading in force, traced to its source line
-- interval_ending is prevailing time; midnight is 24:00 of the day it closes; * marks the repeated hour in November
SELECT s.snapshot, m.sample_no, r.meter_ref, r.channel, r.hour_id, r.quarter, h.month, h.date,
       h.date || ' ' || CASE r.quarter WHEN 4 THEN substr(h.hour_ending, 1, 2) || ':00'
                        ELSE printf('%02d:%02d', substr(h.hour_ending, 1, 2) - 1, r.quarter * 15) END
              || substr(h.hour_ending, 3) AS interval_ending,
       r.status, r.quantity, r.quantity * 4 AS kw_or_kvar, l.batch_id, f.file_name, l.line_no
FROM snapshot s CROSS JOIN reading_15min r
JOIN source_line l ON l.line_id = r.line_id AND l.posted_at <= s.known_at AND l.superseded_at > s.known_at
JOIN hour h ON h.hour_id = r.hour_id
JOIN meter_set m ON m.meter_ref = r.meter_ref
JOIN source_file f ON f.file_id = l.file_id;

CREATE VIEW customer_hour AS
-- One row per snapshot, customer and hour with any reading: kWh delivered, in the sample or not
-- usable: AMI needs status A, or P from both the meter taken out and the meter put in; MV-90 needs four A quarters
SELECT snapshot, sample_no, hour_id, SUM(kwh) AS kwh_as_recorded, MAX(status) AS status,
       SUM(status NOT IN ('A', 'P')) = 0 AND SUM(status = 'P') <> 1 AS usable
FROM reading_hourly_kwh WHERE channel = 1 GROUP BY snapshot, hour_id, sample_no
UNION ALL
SELECT snapshot, sample_no, hour_id, SUM(quantity), MAX(status), SUM(status = 'A') = 4 AND COUNT(*) = 4
FROM reading_15min_kw WHERE channel = 1 GROUP BY snapshot, hour_id, sample_no;

CREATE VIEW point_hour AS
-- One row per snapshot, sample customer and hour it was in the sample. START HERE for class loads.
-- SUM(expanded_kwh) over any set of rows is the estimate for all customers in the frame.
WITH p AS (
  SELECT s.snapshot, sh.sample_no, sh.stratum, h.hour_id, rh.rate_code, rh.rate_class,
         CASE WHEN c.usable THEN c.kwh_as_recorded END AS kwh, c.status, COALESCE(c.usable, 0) AS usable
  FROM snapshot s
  JOIN sample_history sh ON sh.known_from <= s.known_at AND sh.known_to > s.known_at
  JOIN hour h ON h.start_local >= sh.valid_from AND h.start_local < sh.valid_to
  JOIN rate_history rh ON rh.sample_no = sh.sample_no
       AND rh.valid_from <= h.start_local AND rh.valid_to > h.start_local
       AND rh.known_from <= s.known_at AND rh.known_to > s.known_at
  LEFT JOIN customer_hour c ON c.snapshot = s.snapshot AND c.hour_id = h.hour_id AND c.sample_no = sh.sample_no),
n AS (
  SELECT p.*, SUM(usable) OVER (PARTITION BY snapshot, stratum, hour_id) AS points_usable FROM p)
SELECT n.snapshot, n.sample_no, n.stratum, n.hour_id, h.date, h.month, h.hour_ending, h.system_mw,
       n.rate_code, n.rate_class, n.status, n.usable, n.kwh, t.frame_customers, n.points_usable,
       CASE WHEN n.usable THEN 1.0 * t.frame_customers / n.points_usable END AS expansion_factor,
       n.kwh * t.frame_customers / n.points_usable AS expanded_kwh
FROM n JOIN hour h ON h.hour_id = n.hour_id JOIN stratum t ON t.stratum = n.stratum;

CREATE VIEW class_load_hour AS
-- One row per snapshot, hour and rate class: estimated load of all customers in the frame, at the meter, before losses.
-- variance_mw2 is the sampling variance; the standard error is its square root, 90 percent half-width 1.645 times that.
-- It treats the class as a domain of the strata as drawn and includes the finite population correction.
WITH c AS (
  SELECT snapshot, hour_id, date, month, hour_ending, system_mw, rate_class, stratum,
         1.0 * frame_customers AS f, points_usable AS n, COUNT(*) AS k, SUM(kwh) AS s1, SUM(kwh * kwh) AS s2
  FROM point_hour WHERE usable GROUP BY snapshot, hour_id, rate_class, stratum)
SELECT snapshot, hour_id, date, month, hour_ending, system_mw, rate_class, SUM(k) AS points_usable,
       SUM(f * s1 / n) / 1000 AS class_mw,
       SUM(f * f * (1 - n / f) / n * (s2 - s1 * s1 / n) / (n - 1)) / 1e6 AS variance_mw2
FROM c GROUP BY snapshot, hour_id, rate_class;

-- ---------------------------------------------------------------- acceptance questions
CREATE VIEW Q1 AS  -- Class load at the monthly system peak, records as they stand now
WITH peak AS (
  SELECT hour_id, ROW_NUMBER() OVER (PARTITION BY month ORDER BY system_mw DESC, hour_id) AS r
  FROM hour WHERE month BETWEEN '2025-06' AND '2025-11')
SELECT c.month, c.date, c.hour_ending, c.system_mw, c.rate_class AS reporting_class, ROUND(c.class_mw, 2) AS class_mw
FROM class_load_hour c JOIN (SELECT DISTINCT rate_class, class_order FROM tariff_code) t ON t.rate_class = c.rate_class
WHERE c.snapshot = 'CURRENT' AND c.hour_id IN (SELECT hour_id FROM peak WHERE r = 1)
ORDER BY c.month, t.class_order;

CREATE VIEW Q2 AS  -- The same for June to September, records as they stood at the end of 15 October 2025
WITH peak AS (
  SELECT hour_id, ROW_NUMBER() OVER (PARTITION BY month ORDER BY system_mw DESC, hour_id) AS r
  FROM hour WHERE month BETWEEN '2025-06' AND '2025-09')
SELECT c.month, c.date, c.hour_ending, c.system_mw, c.rate_class AS reporting_class, ROUND(c.class_mw, 2) AS class_mw
FROM class_load_hour c JOIN (SELECT DISTINCT rate_class, class_order FROM tariff_code) t ON t.rate_class = c.rate_class
WHERE c.snapshot = 'INTERIM_2025-10-15' AND c.hour_id IN (SELECT hour_id FROM peak WHERE r = 1)
ORDER BY c.month, t.class_order;

CREATE VIEW Q3 AS  -- Energy by sample point and month, not expanded. Null kwh: in the sample but no usable reading
SELECT sample_no, month, ROUND(SUM(kwh), 1) AS kwh
FROM point_hour WHERE snapshot = 'CURRENT' AND month BETWEEN '2025-06' AND '2025-11'
GROUP BY sample_no, month ORDER BY sample_no, month;

CREATE VIEW Q4 AS  -- Coverage by stratum and month
SELECT stratum, month, COUNT(*) AS point_hours_in_sample, SUM(usable) AS point_hours_usable
FROM point_hour WHERE snapshot = 'CURRENT' AND month BETWEEN '2025-06' AND '2025-11'
GROUP BY stratum, month
ORDER BY (SELECT MIN(sample_no) FROM customer c WHERE c.stratum = point_hour.stratum), month;

CREATE VIEW Q5 AS  -- Irrigation load control. Null estimated_kwh: no sample point in the groups called, so no estimate
WITH enrolled AS (
  SELECT e.event_line, g.sample_no
  FROM load_control_event e
  JOIN load_control_event_group eg ON eg.event_line = e.event_line
  JOIN control_group_history g ON g.control_group = eg.control_group
       AND g.valid_from <= e.start_local AND g.valid_to > e.start_local
  JOIN sample_history s ON s.sample_no = g.sample_no AND s.known_to = '9999-12-31 23:59'
       AND s.valid_from <= e.start_local AND s.valid_to > e.start_local
  WHERE e.governs = 'Y'),
whole AS (
  SELECT e.event_line, h.hour_id FROM load_control_event e JOIN hour h ON h.start_local >= e.start_local AND h.end_local <= e.end_local
  WHERE e.governs = 'Y'),
hit AS (
  SELECT sample_no, hour_id, expanded_kwh FROM point_hour
  WHERE snapshot = 'CURRENT' AND usable AND hour_id IN (SELECT hour_id FROM whole)),
used AS (
  SELECT w.event_line, SUM(p.expanded_kwh) AS kwh
  FROM hit p CROSS JOIN whole w CROSS JOIN enrolled n
  WHERE w.hour_id = p.hour_id AND n.event_line = w.event_line AND n.sample_no = p.sample_no GROUP BY w.event_line)
SELECT e.event,
       (SELECT group_concat(control_group, ',') FROM load_control_event_group g WHERE g.event_line = e.event_line) AS groups_called,
       e.start_local AS start, e.end_local AS "end",
       (SELECT COUNT(*) FROM enrolled n WHERE n.event_line = e.event_line) AS sample_points,
       (SELECT COUNT(*) FROM whole w WHERE w.event_line = e.event_line) AS whole_hours,
       ROUND(u.kwh, 1) AS estimated_kwh
FROM load_control_event e LEFT JOIN used u ON u.event_line = e.event_line
WHERE e.governs = 'Y' AND e.start_local >= '2025-06-01' AND e.start_local < '2025-12-01'
ORDER BY e.start_local;

CREATE VIEW Q6 AS  -- Highest 15-minute demand by MV-90 point and month; first interval if tied
WITH RECURSIVE top AS (
  SELECT *, ROW_NUMBER() OVER (PARTITION BY sample_no, month ORDER BY quantity DESC, hour_id, quarter) AS r
  FROM reading_15min_kw WHERE snapshot = 'CURRENT' AND channel = 1 AND status = 'A' AND month BETWEEN '2025-06' AND '2025-11'),
pair AS (
  SELECT t.sample_no, t.month, t.kw_or_kvar AS kw, t.interval_ending, t.quantity AS p,
         (SELECT q.quantity FROM reading_15min q JOIN source_line l ON l.line_id = q.line_id
          WHERE q.hour_id = t.hour_id AND q.quarter = t.quarter AND q.meter_ref = t.meter_ref AND q.channel = 2
            AND q.status = 'A' AND l.superseded_at = '9999-12-31 23:59') AS q
  FROM top t WHERE r = 1),
-- square root by Newton's method, because not every SQLite build has SQRT
root(sample_no, month, kw, interval_ending, p, s, g, i) AS (
  SELECT sample_no, month, kw, interval_ending, p, p * p + q * q, p + q, 0 FROM pair
  UNION ALL SELECT sample_no, month, kw, interval_ending, p, s, (g + s / g) / 2, i + 1 FROM root WHERE i < 8)
SELECT sample_no, month, kw, interval_ending, ROUND(p / g, 3) AS power_factor
FROM root WHERE i = 8 ORDER BY sample_no, month;
"""


# ---------------------------------------------------------------- small helpers
class Stop(Exception):
    pass


CHECKS, _open = [], []


def check(name, expected, found, ok=None):
    """Record a check. A failed check stops the build."""
    ok = (expected == found) if ok is None else ok
    say = lambda v: "none" if v in (set(), []) else str(v)
    CHECKS.append((len(CHECKS) + 1, name, say(expected), say(found), "pass" if ok else "FAIL"))
    if not ok:
        raise Stop(f"CHECK FAILED: {name}\n  expected {expected}\n  found    {found}")


def ts(v):
    """Any date or time as 'YYYY-MM-DD HH:MM'."""
    if v is None or v == "":
        return None
    if isinstance(v, datetime):
        return v.strftime("%Y-%m-%d %H:%M")
    for f in ("%m/%d/%Y %H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(v).strip(), f).strftime("%Y-%m-%d %H:%M")
        except ValueError:
            pass
    raise Stop(f"Cannot read date {v!r}")


def next_day(t):
    return (datetime.strptime(t[:10], "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d 00:00")


def safe(text):
    if text is None or str(text).strip() == "":
        return None
    return str(text).strip() if str(text).strip() in CLEARED_TEXT else WITHHELD


def code(v):
    return None if v is None or v == "" else str(v).strip()


# --- prevailing time. US rule: second Sunday in March to first Sunday in November, change at 02:00
EPOCH = datetime(2025, 1, 1)      # Central Standard Time


def nth_sunday(year, month, n):
    d = date(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def dst_window(year):
    """Start and end of daylight time, as Central Standard Time."""
    a, b = nth_sunday(year, 3, 2), nth_sunday(year, 11, 1)
    return datetime(a.year, a.month, a.day, 2), datetime(b.year, b.month, b.day, 1)


def to_local(cst):
    a, b = dst_window(cst.year)
    return cst + timedelta(hours=1) if a <= cst < b else cst


def midnight_hour_id(d):
    """hour_id of the hour that starts at local midnight of day d."""
    m = datetime(d.year, d.month, d.day)
    a, b = dst_window(d.year)
    cst = m - timedelta(hours=1) if a < m - timedelta(hours=1) < b else m
    return int((cst - EPOCH).total_seconds() // 3600)


def hours_in_day(d):
    return midnight_hour_id(d + timedelta(days=1)) - midnight_hour_id(d)


# --- history
def two_way_history(entries):
    """entries: (effective, entered, seq, value). Returns the stretches each value applied for, and the
    stretches of time the records said so. For equal effective dates the one entered later governs."""
    out, live = [], {}
    for k in sorted({e[1] for e in entries}):
        line = {}
        for eff, ent, seq, val in sorted((e for e in entries if e[1] <= k), key=lambda e: (e[0], e[1], e[2] or 0)):
            line[eff] = (val, seq)
        starts = sorted(line)
        now = {(s, starts[i + 1] if i + 1 < len(starts) else OPEN) + line[s] for i, s in enumerate(starts)}
        for seg in [s for s in live if s not in now]:
            out.append(seg + (live.pop(seg), k))
        for seg in now:
            live.setdefault(seg, k)
    out += [seg + (k, OPEN) for seg, k in live.items()]
    return out  # (valid_from, valid_to, value, seq, known_from, known_to)


# --- files
def files(src, pattern, need=True):
    f = sorted(glob.glob(os.path.join(src, pattern)))
    if need and not f:
        raise Stop(f"No file matches {pattern} in {src}")
    return f


def sheet(path, name, header_starts):
    """Rows of a sheet as dicts. The header row is the first whose first cell begins with header_starts."""
    ws = openpyxl.load_workbook(path, data_only=True)[name]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    at = next((i for i, r in enumerate(rows) if str(r[0]).startswith(header_starts)), None)
    if at is None:
        raise Stop(f"{os.path.basename(path)}, {name}: no header row starting {header_starts!r}")
    head, seen = [], defaultdict(int)
    for h in rows[at]:
        seen[h] += 1
        head.append(h if seen[h] == 1 else f"{h} {seen[h]}")   # 'Entered' is used twice on Sample Points
    return [dict(zip(head, r)) for r in rows[at + 1:] if r[0] is not None], rows[at]


# ---------------------------------------------------------------- build
def build(src, out, day_from, day_to):
    tmp = out + ".part"
    if os.path.exists(tmp):
        os.remove(tmp)
    db = sqlite3.connect(tmp)
    _open.append(db)
    db.execute("PRAGMA page_size=4096")
    db.executescript(DDL)

    cis = files(src, "cis_extract_*.xlsx")[-1]
    samp = files(src, "load_research_sample_*.xlsx")[-1]
    ami, mv90 = files(src, "ami_hourly_archive_*.csv"), files(src, "mv90_15min_archive_*.csv")
    sysf, lcf, logf = (files(src, p) for p in
                       ("system_hourly_load_*.csv", "load_control_log_*.csv", "extract_batch_log*.csv"))
    file_id = {}
    for p in [cis, samp] + logf + ami + mv90 + sysf + lcf:
        file_id[p] = len(file_id) + 1
        with open(p, "rb") as fh:
            db.execute("INSERT INTO source_file VALUES (?,?,?)",
                       (file_id[p], os.path.basename(p), hashlib.sha256(fh.read()).hexdigest()))

    # ---- sample design
    strata, _ = sheet(samp, "Strata", "Stratum")
    for r in strata:
        db.execute("INSERT INTO stratum VALUES (?,?,?,?,?,?)", (r["Stratum"], r["Class at selection"], r["Size range"],
                   r["Customers in frame"], r["Points selected"], r["Taken with certainty"]))
    frame = {r["Stratum"]: r["Customers in frame"] for r in strata}
    stratum_class = {r["Stratum"]: r["Class at selection"] for r in strata}

    codes, head = sheet(cis, "Rate Codes", "Code")
    class_of = {}
    for r in codes:
        for k in head[:2]:
            class_of[code(r[k])] = r["Reporting Class"]
            db.execute("INSERT INTO tariff_code VALUES (?,?,?,?)",
                       (code(r[k]), r["Schedule"], r["Reporting Class"], CLASS_ORDER.index(r["Reporting Class"]) + 1))

    points, _ = sheet(samp, "Sample Points", "Sample No")
    sample_of = {r["Service Point"]: r["Sample No"] for r in points}       # stays in memory; never written
    check("Each sample number has one service", len(points), len(sample_of))
    service = {r["Service Point"]: r for r in sheet(cis, "Service Points", "Service Point")[0]}
    check("Every sample point is in the customer system extract", 0, len(set(sample_of) - set(service)))
    drawn = defaultdict(int)
    for r in points:
        drawn[r["Stratum"]] += r["Role"] == "Primary"
    check("Primary points per stratum match the allocation", {r["Stratum"]: r["Points selected"] for r in strata}, dict(drawn))
    bad = [r["Sample No"] for r in points if r["Expansion weight"] is not None
           and abs(r["Expansion weight"] - frame[r["Stratum"]] / drawn[r["Stratum"]]) > 1e-6]
    check("Expansion weights listed equal frame count / points drawn", [], bad)

    # ---- rates
    rates = defaultdict(list)
    log, _ = sheet(cis, "Rate History", "Seq")
    log = [r for r in log if r["Service Point"] in sample_of]
    check("Every code in the rate log is in Rate Codes", set(), {code(r["New Code"]) for r in log} - set(class_of))
    for r in log:
        rates[r["Service Point"]].append((ts(r["Effective"]), ts(r["Entered"]), r["Seq"], code(r["New Code"])))
    rate_rows = {sp: two_way_history(e) for sp, e in rates.items()}
    replay = {sp: next(v for f, t, v, s, kf, kt in rate_rows[sp] if t == OPEN and kt == OPEN) for sp in rate_rows}
    check("Rate log replayed to its end gives the present rate code, every point",
          [], [sample_of[sp] for sp in sample_of if replay.get(sp) != code(service[sp]["Rate Code (present)"])])

    # ---- meters
    sets_by_sp, by_number, by_recorder, ref_of_row = defaultdict(list), defaultdict(list), defaultdict(list), {}
    meters = [r for r in sheet(cis, "Meter History", "Service Point")[0] if r["Service Point"] in sample_of]
    for r in sorted(meters, key=lambda r: ts(r["Set"])):
        sets_by_sp[r["Service Point"]].append(r)
    meter_rows, last_home = [], {}
    for r in sorted(meters, key=lambda r: ts(r["Set"])):
        sp = r["Service Point"]
        ref = int(re.sub(r"\D", "", sample_of[sp])) * 100 + sets_by_sp[sp].index(r) + 1
        r["ref"] = ref
        s = dict(ref=ref, frm=ts(r["Set"])[:13] + ":00", to=ts(r["Removed"]) or OPEN, kind="MV-90" if r["MV-90 Recorder"] else "AMI")
        by_number[int(r["Meter No"])].append(s)
        if r["MV-90 Recorder"]:
            by_recorder[r["MV-90 Recorder"]].append(s)
        meter_rows.append((ref, sample_of[sp], s["kind"], ts(r["Set"]), ts(r["Removed"]), ts(r["Set Entered"]),
                           r["Multiplier"], last_home.get(r["Meter No"]), safe(r["Remarks"])))
        last_home[r["Meter No"]] = ref
    overlap = [a["ref"] for v in by_number.values() for a in v for b in v if a is not b and a["frm"] < b["to"] and b["frm"] < a["to"]]
    check("No meter is at two services at once", [], overlap)
    metering = {r["Service Point"]: "MV-90" if r["MV-90 Recorder"] else "AMI" for r in meters}

    # ---- equipment changes and the multiplier history they give
    equip = [r for r in sheet(cis, "Equipment Changes", "Seq")[0] if r["Service Point"] in sample_of]
    equip_rows, mult_log = [], defaultdict(list)
    for r in equip:
        ref = next(m["ref"] for m in meters if m["Service Point"] == r["Service Point"] and m["Meter No"] == r["Meter No"]
                   and ts(m["Set"]) <= ts(r["Effective"]) < (ts(m["Removed"]) or OPEN))
        keep = r["Field"] in ("MULT", "CT_RATIO")          # other fields hold device numbers
        old, new = (code(r["Old"]), code(r["New"])) if keep else (r["Old"] and WITHHELD, r["New"] and WITHHELD)
        equip_rows.append((r["Seq"], ref, r["Field"], old, new, ts(r["Effective"]), ts(r["Entered"]), safe(r["Remarks"])))
        if r["Field"] == "MULT":
            mult_log[ref].append((ts(r["Effective"])[:13] + ":00", ts(r["Entered"]), r["Seq"], float(r["New"]), float(r["Old"])))
    mult_rows, wrong = [], []
    for m in meters:
        ref, entries = m["ref"], []
        start, entered = ts(m["Set"])[:13] + ":00", ts(m["Set Entered"])
        if m["MV-90 Recorder"]:                              # transformer ratios are already in the readings
            entries = [(start, entered, None, 1.0)]
        else:
            lines = sorted(mult_log[ref], key=lambda e: (e[1], e[2]))
            first = lines[0][4] if lines else float(m["Multiplier"])   # value before the first change logged
            entries = [(start, entered, None, first)] + [e[:4] for e in lines]
        h = two_way_history(entries)
        mult_rows += [(ref, v, f, t, kf, kt, s) for f, t, v, s, kf, kt in h]
        if not m["MV-90 Recorder"]:
            now = next(v for f, t, v, s, kf, kt in h if t == OPEN and kt == OPEN)
            if now != float(m["Multiplier"]):
                wrong.append(ref)
    check("Equipment log replayed to its end gives the present multiplier, every AMI meter", [], wrong)

    # ---- batches
    batches = {}
    for p in logf:
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                batches[int(r["BATCH_ID"])] = r
    posted = {b: ts(r["RUN_DATETIME"]) for b, r in batches.items()}

    # ---- archives: read every line, put in posting order, mark what replaced what
    lines, per_batch = [], defaultdict(lambda: [0, 0.0])
    first_hour = midnight_hour_id(day_from) if day_from else None
    end_hour = midnight_hour_id(day_to + timedelta(days=1)) if day_to else None
    for kind, paths, idcol in (("AMI", ami, "METER_NO"), ("MV90", mv90, "RECORDER_ID")):
        for p in paths:
            with open(p, newline="") as fh:
                rd = csv.reader(fh)
                hd = next(rd)
                c0 = hd.index("READ_DATE") + 1
                for n, row in enumerate(rd, start=2):
                    b = int(row[hd.index("BATCH_ID")])
                    if b not in posted:
                        raise Stop(f"{os.path.basename(p)} line {n}: batch {b} is not in the batch log")
                    d = datetime.strptime(ts(row[c0 - 1])[:10], "%Y-%m-%d").date()
                    vals, status, ch = row[c0:-1], row[-1], int(row[hd.index("CH")])
                    if kind == "MV90" and status == "A":
                        status = "A" * 96
                    size = 96 if kind == "MV90" else hours_in_day(d)
                    if len(status) != size or any(v != "" for v in vals[size:]):
                        raise Stop(f"{os.path.basename(p)} line {n}: {len(status)} status codes, expected {size}")
                    if set(status) - set("AEMXP."):
                        raise Stop(f"{os.path.basename(p)} line {n}: unknown status code")
                    for v, s in zip(vals, status):
                        if (v == "") != (s in "M."):
                            raise Stop(f"{os.path.basename(p)} line {n}: value and status disagree")
                    per_batch[b][0] += 1
                    if ch == 1:
                        per_batch[b][1] += sum(float(v) for v in vals if v != "")
                    device = row[hd.index(idcol)]
                    lines.append([posted[b], kind, n, p, b, ch, d, device, vals, status])
    check("Batches in the archives and in the batch log are the same set", sorted(batches), sorted(per_batch))
    for b, r in sorted(batches.items()):
        check(f"Batch {b} {r['SYSTEM']}: lines", int(r["ROWS"]), per_batch[b][0])
        check(f"Batch {b} {r['SYSTEM']}: channel 1 sum as stored", float(r["CH1_SUM_AS_STORED"]), round(per_batch[b][1], 3),
              abs(per_batch[b][1] - float(r["CH1_SUM_AS_STORED"])) < 0.05)
        db.execute("INSERT INTO batch VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
                   (b, r["SYSTEM"], r["TYPE"], posted[b], r["FIRST_DAY"], r["LAST_DAY"], int(r["ROWS"]), per_batch[b][0],
                    float(r["CH1_SUM_AS_STORED"]), round(per_batch[b][1], 3), r["DISPOSITION"], safe(r["COMMENT"])))
    lines.sort(key=lambda x: (x[0], x[1], x[3], x[2]))
    newest, replaced = {}, {}
    for i, x in enumerate(lines, start=1):
        key = (x[7], x[5], x[6])
        if key in newest:
            if x[4] == lines[newest[key] - 1][4]:
                raise Stop(f"{os.path.basename(x[3])} line {x[2]}: same meter, channel and day twice in one batch")
            replaced[newest[key]] = x[0]
        newest[key] = i

    # ---- hours
    lo = min(midnight_hour_id(x[6]) for x in lines if x[1] == "AMI") if first_hour is None else first_hour
    hi = max(midnight_hour_id(x[6] + timedelta(days=1)) for x in lines) if end_hour is None else end_hour
    mw, n_sys = {}, 0
    for p in sysf:
        with open(p, newline="") as fh:
            for r in csv.DictReader(fh):
                mw[(ts(r["DATE"])[:10], r["HE"])] = float(r["SYSTEM_MW"])
    hour_local, seen = {}, set()
    for i in range(lo, hi):
        cst = EPOCH + timedelta(hours=i)
        a, b = to_local(cst), to_local(cst + timedelta(hours=1))
        d, he = a.strftime("%Y-%m-%d"), f"{a.hour + 1:02d}"
        he += "*" if (d, he) in seen else ""
        seen.add((d, he))
        hour_local[i] = ts(a)
        n_sys += (d, he) in mw
        db.execute("INSERT INTO hour VALUES (?,?,?,?,?,?,?,?)", (i, ts(a), ts(b), d, d[:7], he, ts(cst), mw.get((d, he))))
    check("Every hour has a system load", hi - lo, n_sys)

    # ---- customers and their histories
    net = {by_number[int(x[7])][0]["ref"] // 100 for x in lines if x[1] == "AMI" and x[5] == 2}
    start_of_file = hour_local[lo]
    cust_rows, samp_rows = [], []
    for r in points:
        sp, no, st = r["Service Point"], r["Sample No"], r["Stratum"]
        v = service[sp]
        hide = frame[st] < MIN_CUSTOMERS_FOR_DETAIL
        first, last = ts(r["First day in sample"]), ts(r["Last day in sample"])
        classes = {class_of[c] for f, t, c, s, kf, kt in rate_rows[sp] if kt == OPEN and t > start_of_file}
        now = code(v["Rate Code (present)"])
        cust_rows.append((no, st, stratum_class[st], r["Role"], first and first[:10], last and last[:10], now, class_of[now],
                          "Y" if len(classes) > 1 else "N", r["Expansion weight"], metering[sp],
                          "Y" if int(re.sub(r"\D", "", no)) in net else "N", None if hide else v["Town"],
                          None if hide else v["Business Type"], None if hide else v["Connected HP"],
                          "Y" if hide else "N", safe(r["Note"])))
        if first:
            k1, k2 = ts(r["Entered"]), ts(r["Entered 2"])
            if last:
                samp_rows += [(no, st, first, OPEN, k1, k2), (no, st, first, next_day(last), k2, OPEN)]
            else:
                samp_rows.append((no, st, first, OPEN, k1, OPEN))
    ins = lambda table, rows: rows and db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    ins("customer", cust_rows)
    ins("sample_history", [r for r in samp_rows if r[4] < r[5]])
    ins("rate_change_log", sorted((r["Seq"], sample_of[r["Service Point"]], ts(r["Effective"]), ts(r["Entered"]),
                                   code(r["Old Code"]), code(r["New Code"]), safe(r["Reason"])) for r in log))
    ins("rate_history", sorted((sample_of[sp], c, class_of[c], f, t, kf, kt, s)
                               for sp, h in rate_rows.items() for f, t, c, s, kf, kt in h))
    ins("meter_set", sorted(meter_rows))
    ins("equipment_change_log", equip_rows)
    ins("multiplier_history", sorted(mult_rows, key=lambda r: (r[0], r[2], r[4])))
    groups, _ = sheet(samp, "Control Groups", "Sample No")
    ins("control_group_history", [(r["Sample No"], r["Group"], ts(r["From"]), next_day(ts(r["Through"])) if r["Through"] else OPEN)
                                  for r in groups])

    # ---- load control: the last line of an event governs unless it was cancelled
    ev = []
    for p in lcf:
        with open(p, newline="") as fh:
            ev += list(csv.DictReader(fh))
    final = {r["EVENT"]: i for i, r in enumerate(ev)}
    for i, r in enumerate(ev):
        db.execute("INSERT INTO load_control_event VALUES (?,?,?,?,?,?,?,?,?)",
                   (i + 1, r["EVENT"], ts(r["CALLED"]), ts(r["START"]), ts(r["END"]), r["GROUPS"], r["STATUS"],
                    "Y" if final[r["EVENT"]] == i and r["STATUS"] != "CANCELLED" else "N", safe(r["REMARKS"])))
        for g in "ABCD" if r["GROUPS"] == "ALL" else r["GROUPS"].split(","):
            db.execute("INSERT INTO load_control_event_group VALUES (?,?)", (i + 1, g.strip()))

    # ---- readings
    n_in = dict(AMI=0, MV90=0)
    n_out, n_idle, n_held, hourly, quarter, line_rows = 0, 0, 0, [], [], []
    for i, (post, kind, n, p, b, ch, d, device, vals, status) in enumerate(lines, start=1):
        used = False
        if kind == "AMI":
            base, homes = midnight_hour_id(d), by_number.get(int(device), [])
        else:
            base, homes = int((datetime(d.year, d.month, d.day) - EPOCH).total_seconds() // 3600), by_recorder.get(device, [])
        for j, s in enumerate(status):
            h = base + (j if kind == "AMI" else j // 4)
            if s == ".":
                n_idle += 1
                continue
            if not lo <= h < hi:
                n_out += 1
                continue
            t = hour_local[h]
            home = [m["ref"] for m in homes if m["frm"] <= t < m["to"]]
            if len(home) != 1:
                raise Stop(f"{os.path.basename(p)} line {n}: the meter is at {len(home)} sample customers at {t}")
            v = None if vals[j] == "" else float(vals[j])
            if kind == "AMI":
                hourly.append((h, home[0], ch, i, v, s))
            else:
                quarter.append((h, j % 4 + 1, home[0], ch, i, v, s))
            n_in[kind] += 1
            used = True
        if used:
            line_rows.append((i, file_id[p], n, b, ch, d.isoformat(), post, replaced.get(i, OPEN)))
        else:
            n_held += 1
    ins("source_line", line_rows)
    ins("reading_hourly", sorted(hourly))
    ins("reading_15min", sorted(quarter))
    total = sum(len(x[9]) for x in lines)
    check("Interval values in the files = loaded + meter not in service + outside the period",
          total, f"{n_in['AMI']} hourly + {n_in['MV90']} quarter-hourly + {n_idle} not in service + {n_out} outside",
          total == n_in["AMI"] + n_in["MV90"] + n_idle + n_out)

    ins("snapshot", SNAPSHOTS)
    db.executescript(VIEWS)
    after_load_checks(db)
    check("Columns holding a name, address, account, service point, meter, recorder or switch number", set(),
          scan_for_identifiers(db, identifiers(service, meters, equip)))
    ins("load_check", CHECKS)
    db.commit()
    db.execute("ANALYZE")
    db.commit()
    db.execute("VACUUM")
    db.close()
    os.replace(tmp, out)


def identifiers(service, meters, equip):
    """Everything the terms keep at the District: numbers as strings, and names, addresses and surnames."""
    ids = {str(v[k]) for v in service.values() for k in ("Service Point", "Account No", "Customer Name", "Service Address / Legal")}
    ids |= {w for v in service.values() if "," in v["Customer Name"] for w in [v["Customer Name"].split(",")[0]]}
    ids |= {str(m[k]) for m in meters for k in ("Meter No", "MV-90 Recorder") if m[k]}
    ids |= {str(r[k]) for r in equip if r["Field"] not in ("MULT", "CT_RATIO") for k in ("Old", "New") if r[k]}
    return ids


def scan_for_identifiers(db, ids):
    """Look for any of them in every column of every table except the two reading tables, which hold only
    small keys, quantities and status letters."""
    word = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(re.escape(i) for i in sorted(ids, key=len, reverse=True)) + r")(?![A-Za-z0-9])", re.I)
    found = set()
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'reading%'").fetchall():
        for col in [c[1] for c in db.execute(f"PRAGMA table_info({table})")]:
            if any(word.search(str(v)) for (v,) in db.execute(f"SELECT DISTINCT {col} FROM {table} WHERE {col} IS NOT NULL")):
                found.add(f"{table}.{col}")
    return found


def after_load_checks(db):
    one = lambda q: db.execute(q).fetchone()[0]
    check("Foreign keys", 0, len(db.execute("PRAGMA foreign_key_check").fetchall()))
    for table, key in (("rate_history", "sample_no"), ("sample_history", "sample_no"), ("multiplier_history", "meter_ref")):
        check(f"{table}: no two rows true at the same moment", 0, one(f"""SELECT COUNT(*) FROM {table} a JOIN {table} b
              ON a.{key} = b.{key} AND (a.valid_from, a.known_from) < (b.valid_from, b.known_from)
              AND a.valid_from < b.valid_to AND b.valid_from < a.valid_to
              AND a.known_from < b.known_to AND b.known_from < a.known_to"""))
    check("Customers behind a control switch are the customers on the interruptible rate, every day", 0, one("""
          WITH d AS (SELECT DISTINCT date || ' 00:00' AS t FROM hour), i AS (
            SELECT sample_no, t FROM d JOIN rate_history ON valid_from <= t AND valid_to > t AND known_to = '9999-12-31 23:59'
            WHERE rate_class = 'Irrigation Interruptible'), g AS (
            SELECT sample_no, t FROM d JOIN control_group_history ON valid_from <= t AND valid_to > t)
          SELECT (SELECT COUNT(*) FROM (SELECT * FROM i EXCEPT SELECT * FROM g))
               + (SELECT COUNT(*) FROM (SELECT * FROM g EXCEPT SELECT * FROM i))"""))
    check("Point-hours in point_hour = days in the sample x hours", one("""
          SELECT COUNT(*) FROM sample_history s JOIN hour h ON h.start_local >= s.valid_from AND h.start_local < s.valid_to
          WHERE s.known_to = '9999-12-31 23:59'"""), one("SELECT COUNT(*) FROM point_hour WHERE snapshot = 'CURRENT'"))
    check("Every stratum has a usable reading in every hour, records as they stand now", 0,
          one("SELECT COUNT(*) FROM point_hour WHERE snapshot = 'CURRENT' AND points_usable = 0"))
    check("Expansion factors add to the frame count, every stratum and hour", 0, one("""
          SELECT COUNT(*) FROM (SELECT SUM(expansion_factor) s, MAX(frame_customers) n FROM point_hour
          WHERE snapshot = 'CURRENT' GROUP BY stratum, hour_id HAVING ABS(s - n) > 0.001)"""))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build the load research warehouse.")
    ap.add_argument("--src", required=True, help="folder with the District source files")
    ap.add_argument("--out", required=True, help="SQLite file to write")
    ap.add_argument("--from", dest="day_from", type=date.fromisoformat, help="first local day, YYYY-MM-DD (default: first AMI day)")
    ap.add_argument("--to", dest="day_to", type=date.fromisoformat, help="last local day (default: last day in the archives)")
    a = ap.parse_args()
    try:
        build(a.src, a.out, a.day_from, a.day_to)
    except Stop as e:
        for c in _open:
            c.close()
        if os.path.exists(a.out + ".part"):
            os.remove(a.out + ".part")
        sys.exit(f"{e}\nNo file written.")
    print(f"{a.out}: {os.path.getsize(a.out) / 1e6:.1f} MB, {len(CHECKS)} checks passed")
