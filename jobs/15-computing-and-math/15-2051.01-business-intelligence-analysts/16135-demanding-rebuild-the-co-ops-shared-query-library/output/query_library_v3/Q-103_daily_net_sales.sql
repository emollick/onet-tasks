-- ==========================================================================
-- ID:          Q-103
-- Name:        Net sales by day and store, one week
-- Answers:     Net sales for each day of one fiscal week, by store. For the
--              weekly flash.
-- One row per: store per day (a store with no tickets that day has no row)
-- Definition:  FIN-014 item 1, by day
-- Change:      week_of
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-01
--
-- Notes:
--   Put any date in the week you want; the query finds its Sunday and Saturday.
--   Same rules as Q-101. The weeks of a period add up to the Q-101 co-op row.
--   The day is the store's business date, not the UTC date on the ticket.
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--   Goods paid for with a gift card are in. Voided tickets are out. Sales tax is out.
--
-- History:
--   2.2  2022-11-14  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  day was taken from the UTC clock, which puts evening sales on the
--                         next day. Now the business date. Depts 97 and 98 left out.
--                         One date to change instead of two.
-- ==========================================================================
WITH params AS (
  SELECT '2026-05-30' AS week_of   -- change this: any date in the week
),
week AS (
  SELECT d.date_key, d.day_name
  FROM dim_date d
  JOIN dim_date pick ON  pick.fiscal_year = d.fiscal_year
                     AND pick.fiscal_week = d.fiscal_week
  JOIN params p      ON  pick.date_key = p.week_of
)
SELECT w.date_key AS sales_day,
       w.day_name,
       s.store_id,
       s.store_name,
       ROUND(SUM(l.ext_price), 2) AS net_sales
FROM fact_ticket t
JOIN week w             ON w.date_key = t.business_date
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
JOIN dim_store s        ON s.store_id = t.store_id
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND i.dept_id NOT IN (97, 98)
GROUP BY w.date_key, w.day_name, s.store_id, s.store_name
ORDER BY w.date_key, s.store_id;
