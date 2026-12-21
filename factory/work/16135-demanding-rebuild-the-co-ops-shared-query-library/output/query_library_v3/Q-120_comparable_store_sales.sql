-- ==========================================================================
-- ID:          Q-120
-- Name:        Comparable store sales
-- Answers:     How sales in a period compare with the same weeks a year
--              earlier, for the same stores, fuel left out.
-- One row per: store, plus one per district and one for the co-op (see the
--              level column)
-- Definition:  FIN-014 item 3
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-03 (comp), RPT-06, RPT-23
--
-- Notes:
--   The comp to quote is the CO-OP row.
--   Last year is the same weeks less 364 days, not the same fiscal period number.
--   A store counts once it has 13 full periods behind it on the first day of the period.
--   A store shut 7 or more days in a row in either span is out of both.
--   Stores left out are listed with the reason and are not in the district or co-op rows.
--   Both years use the district the store is in on the last day of the period.
--   Needs a year of sales behind it: in the training mart, fiscal 2026 onward.
--
-- History:
--   2.3  2023-02-06  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  last year was one week out after the 53-week fiscal 2025. New and
--                         closed stores were counted. Fuel, round-up and gift cards were
--                         counted. All now as FIN-014. Takes over from Q-121 and Q-122.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key)                    AS first_day,
         MAX(d.date_key)                    AS last_day,
         date(MIN(d.date_key), '-364 days') AS ly_first_day,
         date(MAX(d.date_key), '-364 days') AS ly_last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
periods AS (
  SELECT MIN(date_key) AS period_start, MAX(date_key) AS period_end
  FROM dim_date
  GROUP BY fiscal_year, fiscal_period
),
trading AS (                       -- full fiscal periods behind each store
  SELECT s.store_id,
         COUNT(pr.period_start) AS full_periods,
         s.open_date < (SELECT MIN(date_key) FROM dim_date) AS older_than_calendar
  FROM dim_store s
  CROSS JOIN span
  LEFT JOIN periods pr ON  pr.period_start >= s.open_date
                       AND pr.period_end   <  span.first_day
  GROUP BY s.store_id
),
shut AS (                          -- longest closure falling inside either span
  SELECT c.store_id,
         MAX(julianday(MIN(c.closed_to, span.last_day))
           - julianday(MAX(c.closed_from, span.first_day)) + 1,
             julianday(MIN(c.closed_to, span.ly_last_day))
           - julianday(MAX(c.closed_from, span.ly_first_day)) + 1) AS days_shut
  FROM dim_store_closure c
  CROSS JOIN span
),
left_out AS (
  SELECT store_id, 'Fewer than 13 full periods of trading' AS reason
  FROM trading
  WHERE full_periods < 13 AND NOT older_than_calendar
  UNION ALL
  SELECT store_id, 'Shut 7 or more days in a row'
  FROM shut
  WHERE days_shut >= 7
),
store_sales AS (
  SELECT t.store_id,
         SUM(CASE WHEN t.business_date >= span.first_day  THEN l.ext_price END) AS ty,
         SUM(CASE WHEN t.business_date <= span.ly_last_day THEN l.ext_price END) AS ly
  FROM fact_ticket t
  JOIN span ON t.business_date BETWEEN span.first_day    AND span.last_day
            OR t.business_date BETWEEN span.ly_first_day AND span.ly_last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (60, 97, 98)
  GROUP BY t.store_id
),
placed AS (
  SELECT s.store_id, s.store_name, sd.district, ss.ty, ss.ly,
         (SELECT GROUP_CONCAT(reason, '; ') FROM left_out x WHERE x.store_id = s.store_id) AS reason
  FROM store_sales ss
  JOIN dim_store s           ON s.store_id = ss.store_id
  CROSS JOIN span
  JOIN dim_store_district sd ON  sd.store_id = s.store_id
                             AND span.last_day BETWEEN sd.valid_from AND sd.valid_to
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS district, NULL AS store_id, NULL AS store_name,
         SUM(ty) AS ty, SUM(ly) AS ly, NULL AS reason
  FROM placed WHERE reason IS NULL
  UNION ALL
  SELECT 2, 'DISTRICT', district, NULL, NULL, SUM(ty), SUM(ly), NULL
  FROM placed WHERE reason IS NULL GROUP BY district
  UNION ALL
  SELECT 3, 'STORE', district, store_id, store_name, ty, ly, reason
  FROM placed
)
SELECT level, district, store_id, store_name,
       ROUND(ty, 2) AS this_year,
       ROUND(ly, 2) AS last_year,
       CASE WHEN reason IS NULL THEN ROUND(100.0 * (ty / ly - 1), 1) END AS comp_pct,
       reason AS left_out_because
FROM stacked
ORDER BY sort, CASE WHEN sort = 2 THEN district END, store_id;
