-- ==========================================================================
-- ID:          Q-111
-- Name:        Net sales and gross margin by department
-- Answers:     Net sales, margin dollars and margin percent, by department
--              and for the co-op.
-- One row per: department, plus one for the co-op (see the level column)
-- Definition:  FIN-014 items 1 and 2
-- Change:      fiscal_year, fiscal_period
-- Owner:       Dylan Johnson
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-04, RPT-05 (margin), RPT-24
--
-- Notes:
--   The margin percent to quote is the CO-OP row: dollars over dollars.
--   Cost is cost at the time of sale (ext_cost), not the cost on the item card today.
--   Run in mid-period it gives the period to date.
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--
-- History:
--   2.1  2024-09-10  DJ  as carried in library v2.6
--   3.0  2026-06-11  v3  cost was today's item cost; now cost when sold. Depts 97 and 98 left
--                         out (they showed as 100% margin). Co-op row added. Takes over from
--                         Q-105 and Q-110.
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
dept AS (
  SELECT i.dept_id,
         SUM(l.ext_price) AS sales,
         SUM(l.ext_cost)  AS cost
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (97, 98)
  GROUP BY i.dept_id
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS dept_id, NULL AS dept_name, SUM(sales) AS sales, SUM(cost) AS cost
  FROM dept
  UNION ALL
  SELECT 2, 'DEPARTMENT', dept.dept_id, dp.dept_name, dept.sales, dept.cost
  FROM dept
  JOIN dim_dept dp ON dp.dept_id = dept.dept_id
)
SELECT level, dept_id, dept_name,
       ROUND(sales, 2)                         AS net_sales,
       ROUND(sales - cost, 2)                  AS gm_dollars,
       ROUND(100.0 * (sales - cost) / sales, 1) AS gm_pct
FROM stacked
ORDER BY sort, dept_id;
