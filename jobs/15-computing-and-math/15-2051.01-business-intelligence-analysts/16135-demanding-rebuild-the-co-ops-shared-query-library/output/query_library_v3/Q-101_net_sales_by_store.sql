-- ==========================================================================
-- ID:          Q-101
-- Name:        Net sales by store, district and co-op
-- Answers:     Net sales for one fiscal period. The house net sales number.
-- One row per: store, plus one per district and one for the co-op (see the
--              level column)
-- Definition:  FIN-014 item 1
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-02, RPT-03 (sales), RPT-05 (sales)
--
-- Notes:
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--   Goods paid for with a gift card are in. Voided tickets are out. Sales tax is out.
--   Do not join fact_tender to ticket lines: a ticket paid two ways is counted twice.
--   Each store sits in the district it was in on the last day of the period.
--   Not for store manager incentive pay. That is Q-201 until the plan year ends.
--
-- History:
--   2.0  2021-04-12  LD  first version in shared library
--   2.1  2022-02-03  LD  leave out voided tickets
--   2.3  2023-05-30  LD  period comes from dim_date, not typed-in dates
--   2.4  2026-03-17  LD  added the tender_type line so gift cards stop being counted
--   3.0  2026-06-11  v3  tender join removed (it counted split payments twice and dropped
--                         goods bought with gift cards). Depts 97 and 98 left out. District
--                         and co-op rows added. Takes over from Q-102 and Q-104.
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
store_sales AS (
  SELECT t.store_id,
         SUM(l.ext_price) AS amt
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (97, 98)
  GROUP BY t.store_id
),
placed AS (
  SELECT s.store_id, s.store_name, sd.district, ss.amt
  FROM store_sales ss
  JOIN dim_store s           ON s.store_id = ss.store_id
  CROSS JOIN span
  JOIN dim_store_district sd ON  sd.store_id = s.store_id
                             AND span.last_day BETWEEN sd.valid_from AND sd.valid_to
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS district, NULL AS store_id, NULL AS store_name, SUM(amt) AS amt
  FROM placed
  UNION ALL
  SELECT 2, 'DISTRICT', district, NULL, NULL, SUM(amt) FROM placed GROUP BY district
  UNION ALL
  SELECT 3, 'STORE', district, store_id, store_name, amt FROM placed
)
SELECT level, district, store_id, store_name,
       ROUND(amt, 2) AS net_sales
FROM stacked
ORDER BY sort, CASE WHEN sort = 2 THEN district END, store_id;
