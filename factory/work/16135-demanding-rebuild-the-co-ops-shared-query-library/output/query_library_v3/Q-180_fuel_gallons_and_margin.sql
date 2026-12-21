-- ==========================================================================
-- ID:          Q-180
-- Name:        Fuel gallons and margin per gallon
-- Answers:     Gallons sold, fuel sales and cents of margin per gallon.
-- One row per: fuel grade, plus one for all fuel (see the level column)
-- Definition:  FIN-014 item 11
-- Change:      fiscal_year, fiscal_period
-- Owner:       Brandon Dean
-- Version:     1.3
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-20
--
-- Notes:
--   Price and delivered cost both include excise, so it drops out of the margin.
--   Run in mid-period it gives the period to date.
--
-- History:
--   1.2  2025-06-16  BD  as carried in library v2.6
--   1.3  2026-06-11  v3  period moved to params. All-fuel row added. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
grades AS (
  SELECT i.description AS grade,
         SUM(l.qty)       AS gallons,
         SUM(l.ext_price) AS sales,
         SUM(l.ext_cost)  AS cost
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id = 60
  GROUP BY i.description
),
stacked AS (
  SELECT 1 AS sort, 'ALL FUEL' AS level, NULL AS grade, SUM(gallons) AS gallons, SUM(sales) AS sales, SUM(cost) AS cost
  FROM grades
  UNION ALL
  SELECT 2, 'GRADE', grade, gallons, sales, cost FROM grades
)
SELECT level, grade,
       ROUND(gallons, 1)                      AS gallons,
       ROUND(sales, 2)                        AS fuel_sales,
       ROUND(100.0 * (sales - cost) / gallons, 1) AS cents_per_gallon
FROM stacked
ORDER BY sort, grade;
