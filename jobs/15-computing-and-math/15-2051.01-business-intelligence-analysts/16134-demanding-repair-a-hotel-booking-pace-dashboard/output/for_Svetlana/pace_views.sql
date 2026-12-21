-- =====================================================================
-- pace_views.sql            Rillito Lodging Partners  /  shared mart
-- One script for every property. Run top to bottom; it drops and rebuilds.
-- =====================================================================
-- 2025-03-04  JC   first version (v_res_clean, v_monthly_actuals)
-- 2025-03-11  JC   v_pace_export for the pace workbooks
-- 2025-06-19  JC   OCI moved to Cimarron. Use orig_booked_on where we have it
-- 2025-09-18  JC   group blocks added to pace from the blocks table (T-0231)
-- 2026-02-12  SW   SCL moved to Cimarron. No code change needed
-- 2026-05-12       Pace rebuilt to match Metric_Definitions_v2.3:
--                  (1) five OCI rate codes added to rate_code_map
--                  (2) last year = what stood at that close, not what
--                      survived. Same test now used for both years
--                  (3) blocks: only rooms still held, at the group rate;
--                      signed + deposit; released after cut-off
--                  (4) Cimarron UTC times turned into property time
--                  (5) booking date for moved reservations falls back to
--                      the old PMS row when orig_booked_on is blank
--                  New: v_res_base, v_pace_point, v_pace_res, v_pace_block,
--                  v_check_rate_codes. Columns of v_pace_export,
--                  v_monthly_actuals, v_channel_lead, v_res_clean and
--                  v_pace_window have not changed.
-- =====================================================================

BEGIN;

DROP VIEW IF EXISTS v_check_rate_codes;
DROP VIEW IF EXISTS v_pace_export;
DROP VIEW IF EXISTS v_pace_long;
DROP VIEW IF EXISTS v_pace_block;
DROP VIEW IF EXISTS v_pace_res;
DROP VIEW IF EXISTS v_pace_point;
DROP VIEW IF EXISTS v_pace_window;
DROP VIEW IF EXISTS v_monthly_actuals;
DROP VIEW IF EXISTS v_channel_lead;
DROP VIEW IF EXISTS v_res_clean;
DROP VIEW IF EXISTS v_res_base;

-- ---------------------------------------------------------------------
-- Rows added to our tables
-- ---------------------------------------------------------------------
-- OCI changed its Cimarron rate codes on 2026-03-02 (T-0283). Segments are
-- the market_group in OCI_rate_codes_2026-03.csv. Safe to run again.
INSERT OR IGNORE INTO rate_code_map (property_id, rate_code, segment) VALUES
  (1, 'AZRES',  'Discount'),
  (1, 'SUMR26', 'Discount'),
  (1, 'TNPP',   'OTA'),
  (1, 'CMP',    'NonRev'),
  (1, 'HSE',    'NonRev');

-- NOT RUN. Borderlands Archaeology (OCI-2609) is signed, but no deposit is
-- recorded (due 2026-05-22), so it stays TEN. When OCI confirms the deposit
-- is posted, put the posting date in both places and run:
--   UPDATE blocks SET status = 'DEF', definite_on = 'YYYY-MM-DD',
--          deposit_on = 'YYYY-MM-DD' WHERE block_id = 'OCI-2609';

-- ---------------------------------------------------------------------
-- Reservations
-- ---------------------------------------------------------------------
-- Every reservation, whatever its status, with its segment and with dates in
-- property time. Roomlink is already local. Cimarron is UTC; all three
-- properties are in Arizona, UTC-7 all year, no daylight saving.
-- booked_on = when the guest first booked: the date carried over, else the
-- date on the old PMS row (ext_ref), else this row's own date.
CREATE VIEW v_res_base AS
SELECT r.res_id, r.property_id, r.source_system, r.conf_no, r.status,
       CASE r.source_system WHEN 'CM' THEN date(r.created_ts,'-7 hours')
                            ELSE date(r.created_ts) END AS row_from,
       CASE r.source_system WHEN 'CM' THEN date(r.cancel_ts,'-7 hours')
                            ELSE date(r.cancel_ts) END  AS row_to,
       COALESCE(r.orig_booked_on,
                date(o.created_ts),
                CASE r.source_system WHEN 'CM' THEN date(r.created_ts,'-7 hours')
                                     ELSE date(r.created_ts) END) AS booked_on,
       r.arrive, r.depart, r.channel, r.rate_code, r.block_id, m.segment
FROM reservations r
JOIN rate_code_map m
  ON m.property_id = r.property_id AND m.rate_code = r.rate_code
LEFT JOIN reservations o
  ON r.source_system = 'CM' AND o.source_system = 'RL'
 AND o.property_id = r.property_id AND o.conf_no = r.ext_ref;

-- Live reservations as they stand today. For nights already stayed
-- (month-end, channel review). Do not use it for a past position: status is
-- overwritten at each load.
CREATE VIEW v_res_clean AS
SELECT res_id, property_id, source_system, conf_no, status, booked_on,
       arrive, depart, channel, rate_code, block_id, segment
FROM v_res_base
WHERE status NOT IN ('CXL','NS')
  AND segment <> 'NonRev';

-- Month-end report: rooms sold and room revenue for nights already stayed.
CREATE VIEW v_monthly_actuals AS
SELECT c.property_id, substr(n.stay_date,1,7) AS stay_month,
       COUNT(*) AS rooms_sold, SUM(n.room_amt) AS room_revenue,
       ROUND(1.0*SUM(n.room_amt)/COUNT(*),2) AS adr
FROM v_res_clean c
JOIN res_nights n ON n.res_id = c.res_id
WHERE n.stay_date <= (SELECT asof_date FROM run_control)
GROUP BY c.property_id, substr(n.stay_date,1,7);

-- Quarterly channel review: average days from booking to arrival.
CREATE VIEW v_channel_lead AS
SELECT property_id, substr(arrive,1,7) AS arrive_month, channel,
       COUNT(*) AS bookings,
       ROUND(AVG(julianday(arrive) - julianday(booked_on)),1) AS avg_lead_days
FROM v_res_clean
WHERE arrive <= (SELECT asof_date FROM run_control)
GROUP BY property_id, substr(arrive,1,7), channel;

-- ---------------------------------------------------------------------
-- Pace
-- ---------------------------------------------------------------------
-- The next five full months after the as-of date, and the year-ago date.
CREATE VIEW v_pace_window AS
SELECT asof_date,
       date(asof_date,'-1 year')                   AS stly_asof,
       date(asof_date,'start of month','+1 month') AS win_from,
       date(asof_date,'start of month','+6 months','-1 day') AS win_to
FROM run_control;

-- The two positions we compare, one row each. Everything below treats them
-- identically, so this year and last year cannot drift apart.
CREATE VIEW v_pace_point AS
SELECT 'TY' AS yr, asof_date AS pos_date, win_from AS stay_from,
       win_to AS stay_to, '+0 years' AS shift
FROM v_pace_window
UNION ALL
SELECT 'LY', stly_asof, date(win_from,'-1 year'), date(win_to,'-1 year'), '+1 year'
FROM v_pace_window;

-- Room nights standing at the close of each position date.
-- A row stood if it had been made by that close and had not been cancelled by
-- it. Today's status is not used, except that a no-show stops counting once
-- its arrival night has closed.
-- PMS changeover: the Roomlink row stands until it was closed (CONV) and the
-- Cimarron row from when it was made, so a moved booking counts once. That is
-- why this uses row_from and not booked_on.
-- NonRev is kept here only because a comp can use up a block room.
CREATE VIEW v_pace_res AS
SELECT p.yr, p.shift, b.property_id, n.stay_date, b.segment, b.block_id,
       n.room_amt
FROM v_pace_point p
JOIN v_res_base b
  ON b.row_from <= p.pos_date
 AND (b.row_to IS NULL OR b.row_to > p.pos_date)
 AND NOT (b.status = 'NS' AND b.arrive <= p.pos_date)
JOIN res_nights n ON n.res_id = b.res_id
WHERE n.stay_date BETWEEN p.stay_from AND p.stay_to;

-- Rooms still held for definite groups: contracted less already booked in.
-- Definite at the position date = signed and deposit posted by then, and not
-- cancelled by then. After the cut-off date unbooked rooms are released.
CREATE VIEW v_pace_block AS
SELECT p.yr, p.shift, b.property_id, b.block_id, bn.stay_date, b.group_rate,
       MAX(bn.rooms_contracted - COALESCE(k.booked,0), 0) AS rooms_held
FROM v_pace_point p
JOIN blocks b
  ON b.definite_on <= p.pos_date
 AND b.deposit_on  <= p.pos_date
 AND (b.cancelled_on IS NULL OR b.cancelled_on > p.pos_date)
 AND (b.cutoff_date  IS NULL OR b.cutoff_date >= p.pos_date)
JOIN block_nights bn
  ON bn.block_id = b.block_id
 AND bn.stay_date BETWEEN p.stay_from AND p.stay_to
LEFT JOIN (SELECT yr, block_id, stay_date, COUNT(*) AS booked
           FROM v_pace_res WHERE block_id IS NOT NULL
           GROUP BY yr, block_id, stay_date) k
  ON k.yr = p.yr AND k.block_id = bn.block_id AND k.stay_date = bn.stay_date;

-- One row per property / night / segment / source. LY nights are moved
-- forward a year so they line up with this year's calendar date.
CREATE VIEW v_pace_long AS
SELECT property_id, date(stay_date, shift) AS stay_date, segment,
       (yr = 'TY') AS ty_nights, (yr = 'TY') * room_amt AS ty_rev,
       (yr = 'LY') AS ly_nights, (yr = 'LY') * room_amt AS ly_rev
FROM v_pace_res
WHERE segment <> 'NonRev'
UNION ALL
SELECT property_id, date(stay_date, shift), 'Group',
       (yr = 'TY') * rooms_held, (yr = 'TY') * rooms_held * group_rate,
       (yr = 'LY') * rooms_held, (yr = 'LY') * rooms_held * group_rate
FROM v_pace_block
WHERE rooms_held > 0;

-- What gets pasted into the Data tab of each pace workbook.
CREATE VIEW v_pace_export AS
SELECT p.code AS property, l.stay_date, substr(l.stay_date,1,7) AS stay_month,
       l.segment,
       SUM(l.ty_nights) AS otb_nights, SUM(l.ty_rev) AS otb_rev,
       SUM(l.ly_nights) AS stly_nights, SUM(l.ly_rev) AS stly_rev
FROM v_pace_long l
JOIN properties p ON p.property_id = l.property_id
GROUP BY p.code, l.stay_date, l.segment
ORDER BY p.code, l.stay_date, l.segment;

-- ---------------------------------------------------------------------
-- Check before sending anything. Must come back empty.
-- A rate code missing from rate_code_map drops out of every view above.
-- ---------------------------------------------------------------------
CREATE VIEW v_check_rate_codes AS
SELECT p.code AS property, r.rate_code, COUNT(*) AS reservations,
       MIN(r.created_ts) AS first_created_raw
FROM reservations r
JOIN properties p ON p.property_id = r.property_id
LEFT JOIN rate_code_map m
  ON m.property_id = r.property_id AND m.rate_code = r.rate_code
WHERE m.rate_code IS NULL
GROUP BY p.code, r.rate_code;

COMMIT;
