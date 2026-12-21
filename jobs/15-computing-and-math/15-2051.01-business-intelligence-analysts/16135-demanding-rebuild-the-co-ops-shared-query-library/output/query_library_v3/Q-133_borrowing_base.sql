-- ==========================================================================
-- ID:          Q-133
-- Name:        Borrowing base for the bank
-- Answers:     Eligible inventory and borrowing base at a fiscal period end,
--              with each exclusion shown.
-- One row per: one row, co-op at period end
-- Definition:  Credit agreement 23-0917-R, section 1.1, as amended 14
--              November 2025
-- Change:      fiscal_year, fiscal_period. The two bank terms only when the
--              agreement is amended.
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-12
--
-- Notes:
--   This is the bank's definition, not ours. It will never match Q-134 and should not.
--   Out: consigned goods, goods in transit, motor fuel, live animals, and any item not sold
--   at that store for more than 180 days (never sold there: counted from first receipt).
--   An item is taken out once, for the first of those reasons that applies.
--   Not in the mart, so check by hand: liens held by others, and that every store is on
--   Schedule 4. The loan limit ($8,000,000) is applied on the certificate, not here.
--   These terms start with period ends on or after 1 December 2025.
--   Read the agreement, or ask the CFO, before changing anything in this file.
--
-- History:
--   2.2  2023-10-09  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  Second Amendment applied: 55% (was 60%), 180 days (was 270), live
--                         animals out. Stock never sold at a store now ages from first receipt.
--                         Exclusions shown as columns.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period,
         0.55 AS advance_rate,     -- bank terms, Second Amendment
         180  AS slow_after_days
),
period_end AS (
  SELECT MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
stock AS (
  SELECT v.period_end_date,
         v.on_hand_cost,           -- in_transit_cost is a separate column and is not used
         CASE
           WHEN i.consigned = 'Y' THEN 'consigned'
           WHEN i.dept_id = 60    THEN 'fuel'
           WHEN i.dept_id = 55    THEN 'live'
           WHEN julianday(v.period_end_date)
              - julianday(COALESCE(v.last_sale_date, v.first_receipt_date)) > p.slow_after_days
                                  THEN 'slow'
           ELSE 'eligible'
         END AS bucket
  FROM fact_inv_item_pe v
  JOIN period_end e ON e.last_day = v.period_end_date
  JOIN dim_item i   ON i.item_id = v.item_id
  CROSS JOIN params p
)
SELECT s.period_end_date,
       ROUND(SUM(s.on_hand_cost), 2)                                              AS on_hand_at_cost,
       ROUND(SUM(CASE WHEN s.bucket = 'consigned' THEN s.on_hand_cost ELSE 0 END), 2) AS less_consigned,
       ROUND(SUM(CASE WHEN s.bucket = 'fuel'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_motor_fuel,
       ROUND(SUM(CASE WHEN s.bucket = 'live'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_live_animals,
       ROUND(SUM(CASE WHEN s.bucket = 'slow'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_slow_moving,
       ROUND(SUM(CASE WHEN s.bucket = 'eligible'  THEN s.on_hand_cost ELSE 0 END), 2) AS eligible_inventory,
       p.advance_rate,
       ROUND(SUM(CASE WHEN s.bucket = 'eligible'  THEN s.on_hand_cost ELSE 0 END) * p.advance_rate, 2) AS borrowing_base
FROM stock s
CROSS JOIN params p
GROUP BY s.period_end_date, p.advance_rate;
