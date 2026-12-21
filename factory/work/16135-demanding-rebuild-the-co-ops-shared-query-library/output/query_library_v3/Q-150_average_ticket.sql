-- ==========================================================================
-- ID:          Q-150
-- Name:        Average ticket
-- Answers:     What the average sale ticket is worth.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 7
-- Change:      fiscal_year, fiscal_period
-- Owner:       Dylan Johnson
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-15
--
-- Notes:
--   Sale tickets only. Returns are out of both halves, so net_sales here is higher than Q-101.
--   A ticket with nothing on it but round-up or a gift card load is not counted.
--
-- History:
--   1.0  2022-08-15  DJ  as carried in library v2.6
--   2.0  2026-06-11  v3  return tickets came out of both halves. Depts 97 and 98 left out.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT ROUND(SUM(l.ext_price), 2)  AS net_sales_on_sale_tickets,
       COUNT(DISTINCT t.ticket_id) AS sale_tickets,
       ROUND(SUM(l.ext_price) / COUNT(DISTINCT t.ticket_id), 2) AS avg_ticket
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year   = p.fiscal_year
                        AND d.fiscal_period = p.fiscal_period
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
WHERE t.ticket_type = 'SALE'
  AND i.dept_id NOT IN (97, 98);
