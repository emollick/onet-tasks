-- =====================================================================
-- pace_views.sql            Rillito Lodging Partners  /  shared mart
-- One script for every property. Run top to bottom; it drops and rebuilds.
-- =====================================================================
-- 2025-03-04  JC   first version (v_res_clean, v_monthly_actuals)
-- 2025-03-11  JC   v_pace_export for the pace workbooks
-- 2025-06-19  JC   OCI moved to Cimarron. Use orig_booked_on where we have it
-- 2025-09-18  JC   group blocks added to pace from the blocks table (T-0231)
-- 2026-02-12  SW   SCL moved to Cimarron. No code change needed
-- =====================================================================

DROP VIEW IF EXISTS v_pace_export;
DROP VIEW IF EXISTS v_pace_long;
DROP VIEW IF EXISTS v_pace_window;
DROP VIEW IF EXISTS v_monthly_actuals;
DROP VIEW IF EXISTS v_channel_lead;
DROP VIEW IF EXISTS v_res_clean;

-- Live reservations with a segment. Everything below reads from this.
CREATE VIEW v_res_clean AS
SELECT r.res_id, r.property_id, r.source_system, r.conf_no, r.status,
       COALESCE(r.orig_booked_on, date(r.created_ts)) AS booked_on,
       r.arrive, r.depart, r.channel, r.rate_code, r.block_id, m.segment
FROM reservations r
JOIN rate_code_map m
  ON m.property_id = r.property_id AND m.rate_code = r.rate_code
WHERE r.status NOT IN ('CXL','NS')
  AND m.segment <> 'NonRev';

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

-- The next five full months after the as-of date, and the year-ago date.
CREATE VIEW v_pace_window AS
SELECT asof_date,
       date(asof_date,'-1 year')                   AS stly_asof,
       date(asof_date,'start of month','+1 month') AS win_from,
       date(asof_date,'start of month','+6 months','-1 day') AS win_to
FROM run_control;

-- One row per property / night / segment / source. LY nights are moved
-- forward a year so they line up with this year's calendar date.
CREATE VIEW v_pace_long AS
-- this year, reservations
SELECT c.property_id, n.stay_date, c.segment,
       1 AS ty_nights, n.room_amt AS ty_rev, 0 AS ly_nights, 0 AS ly_rev
FROM v_res_clean c
JOIN res_nights n ON n.res_id = c.res_id
JOIN v_pace_window w
WHERE c.booked_on <= w.asof_date
  AND n.stay_date BETWEEN w.win_from AND w.win_to
UNION ALL
-- last year, reservations
SELECT c.property_id, date(n.stay_date,'+1 year'), c.segment,
       0, 0, 1, n.room_amt
FROM v_res_clean c
JOIN res_nights n ON n.res_id = c.res_id
JOIN v_pace_window w
WHERE c.booked_on <= w.stly_asof
  AND n.stay_date BETWEEN date(w.win_from,'-1 year') AND date(w.win_to,'-1 year')
UNION ALL
-- this year, group blocks
SELECT b.property_id, bn.stay_date, 'Group',
       bn.rooms_contracted, 0, 0, 0
FROM blocks b
JOIN block_nights bn ON bn.block_id = b.block_id
JOIN v_pace_window w
WHERE b.status = 'DEF'
  AND bn.stay_date BETWEEN w.win_from AND w.win_to
UNION ALL
-- last year, group blocks
SELECT b.property_id, date(bn.stay_date,'+1 year'), 'Group',
       0, 0, bn.rooms_contracted, 0
FROM blocks b
JOIN block_nights bn ON bn.block_id = b.block_id
JOIN v_pace_window w
WHERE b.status = 'DEF'
  AND bn.stay_date BETWEEN date(w.win_from,'-1 year') AND date(w.win_to,'-1 year');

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
