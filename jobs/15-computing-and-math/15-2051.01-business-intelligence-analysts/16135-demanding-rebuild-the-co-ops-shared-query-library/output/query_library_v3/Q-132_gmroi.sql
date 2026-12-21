-- ==========================================================================
-- ID:          Q-132
-- Name:        GMROI, trailing 52 weeks
-- Answers:     Gross margin dollars earned in a year for each dollar held in
--              our own stock.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 5
-- Change:      fiscal_year, fiscal_period (the 52 weeks end with that period)
-- Owner:       Brandon Dean
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-10
--
-- Notes:
--   Uses the same average inventory as Q-131; the two must agree on it.
--   Owned goods only, in both halves: fuel and consigned goods are out. In-transit is in.
--   saturdays should read 52. If it does not, the span runs past the loaded data.
--
-- History:
--   1.1  2024-03-11  BD  as carried in library v2.6
--   2.0  2026-06-11  v3  was one period times 12 over closing stock. Now 52 weeks of margin over
--                         average stock. Consigned goods, round-up and gift cards left out.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT date(MAX(d.date_key), '-363 days') AS first_day,   -- 52 weeks = 364 days
         MAX(d.date_key)                    AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
goods AS (
  SELECT SUM(l.ext_price - l.ext_cost) AS gm_dollars
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (60, 97, 98)
    AND i.consigned = 'N'
),
inventory AS (
  SELECT AVG(week_cost) AS avg_inventory,
         COUNT(*)       AS saturdays
  FROM (SELECT v.week_end_date, SUM(v.owned_cost) AS week_cost
        FROM fact_inv_week v
        JOIN span ON v.week_end_date BETWEEN span.first_day AND span.last_day
        GROUP BY v.week_end_date)
)
SELECT span.last_day                          AS weeks_ending,
       ROUND(g.gm_dollars, 2)                 AS gm_dollars_52_weeks,
       ROUND(v.avg_inventory, 2)              AS avg_inventory,
       v.saturdays,
       ROUND(g.gm_dollars / v.avg_inventory, 2) AS gmroi
FROM goods g, inventory v, span;
