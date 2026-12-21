-- ==========================================================================
-- ID:          Q-160
-- Name:        Return rate, by return date (Finance)
-- Answers:     Returns taken in the period as a share of sales made in the
--              period.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 8
-- Change:      fiscal_year, fiscal_period
-- Owner:       Doris Scott
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-16
--
-- Notes:
--   For Finance. Complete as soon as the period closes.
--   For buyers and vendors use Q-161, which follows the sale. The two are meant to differ.
--
-- History:
--   1.0  2023-03-20  DS  as carried in library v2.6
--   2.0  2026-06-11  v3  round-up and gift cards sold came out of sales.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT ROUND(-SUM(CASE WHEN t.ticket_type = 'RETURN' THEN l.ext_price ELSE 0 END), 2) AS returns_taken,
       ROUND( SUM(CASE WHEN t.ticket_type = 'SALE'   THEN l.ext_price ELSE 0 END), 2) AS sales_made,
       ROUND(100.0 * -SUM(CASE WHEN t.ticket_type = 'RETURN' THEN l.ext_price ELSE 0 END)
                   /  SUM(CASE WHEN t.ticket_type = 'SALE'   THEN l.ext_price ELSE 0 END), 2) AS return_pct
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year   = p.fiscal_year
                        AND d.fiscal_period = p.fiscal_period
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND i.dept_id NOT IN (97, 98);
