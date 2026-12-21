-- ==========================================================================
-- ID:          Q-161
-- Name:        Return rate, by sale date (buyers)
-- Answers:     Of what we sold in a period, the share by value that came back
--              within 60 days of the sale.
-- One row per: one row, co-op or one department
-- Definition:  FIN-014 item 9
-- Change:      fiscal_year, fiscal_period. dept_id for one department; NULL
--              for all.
-- Owner:       Dylan Johnson
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-17
--
-- Notes:
--   Read the status column first. A period is not finished until 60 days after it ends.
--   Until then the rate is too low and will rise. Never compare an unfinished period
--   with a finished one, and never quote one to a vendor.
--   Returns with no original ticket on file are left out.
--
-- History:
--   1.1  2025-01-13  DJ  as carried in library v2.6
--   2.0  2026-06-11  v3  60-day limit added (older periods were still collecting returns at 100
--                         days). Status and final date added. Depts 97 and 98 left out.
--                         Department is a parameter.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period,
         NULL AS dept_id           -- one department number, or NULL for all
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
sold_lines AS (
  SELECT t.ticket_id, t.business_date, l.ext_price
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  CROSS JOIN params p
  WHERE t.ticket_type = 'SALE'
    AND i.dept_id NOT IN (97, 98)
    AND (p.dept_id IS NULL OR i.dept_id = p.dept_id)
),
came_back AS (
  SELECT -SUM(l.ext_price) AS amt
  FROM fact_ticket r
  JOIN (SELECT DISTINCT ticket_id, business_date FROM sold_lines) s ON s.ticket_id = r.orig_ticket_id
  JOIN fact_ticket_line l ON l.ticket_id = r.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  CROSS JOIN params p
  WHERE r.ticket_type = 'RETURN'
    AND i.dept_id NOT IN (97, 98)
    AND (p.dept_id IS NULL OR i.dept_id = p.dept_id)
    AND julianday(r.business_date) - julianday(s.business_date) <= 60
),
totals AS (
  SELECT (SELECT SUM(ext_price) FROM sold_lines)      AS sold,
         (SELECT COALESCE(amt, 0) FROM came_back)     AS back,
         (SELECT MAX(business_date) FROM fact_ticket) AS loaded_through,
         (SELECT date(last_day, '+60 days') FROM span) AS final_on
)
SELECT ROUND(sold, 2)                AS sold,
       ROUND(back, 2)                AS returned_within_60_days,
       ROUND(100.0 * back / sold, 2) AS return_pct,
       loaded_through,
       final_on,
       CASE WHEN loaded_through >= final_on THEN 'FINAL'
            ELSE 'NOT FINAL - rate will rise' END AS status
FROM totals;
