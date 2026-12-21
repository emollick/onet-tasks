-- ==========================================================================
-- ID:          Q-190
-- Name:        Patronage basis
-- Answers:     What Patron Members bought in a fiscal year, as Patron
--              Members. The basis for the allocation.
-- One row per: one row, co-op for the fiscal year
-- Definition:  Bylaws 9.1, 9.2, 3.4 and 3.5
-- Change:      fiscal_year (a whole, finished year)
-- Owner:       Doris Scott
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-21
--
-- Notes:
--   Membership class is the class on the day of the ticket, never the class today.
--   Out: excise and sales tax, consigned goods, round-up, gift cards sold. Fuel is in, less excise.
--   The bylaws control this one. Do not change it without member accounting.
--
-- History:
--   2.0  2024-04-15  DS  as carried in library v2.6
--   3.0  2026-06-11  v3  was using each member's class today. That counted Associate purchases by
--                         members who have since become Patrons, and dropped Patron purchases by
--                         members who have since become Associates.
-- ==========================================================================
WITH params AS (
  SELECT 2025 AS fiscal_year       -- change this: a finished fiscal year
)
SELECT COUNT(DISTINCT m.member_id)               AS patrons,
       ROUND(SUM(l.ext_price - l.excise_tax), 2) AS patronage_basis
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON p.fiscal_year = d.fiscal_year
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
JOIN dim_member m       ON m.member_sk = t.member_sk   -- the version in force on the day
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND m.member_class = 'PATRON'
  AND i.consigned = 'N'
  AND i.dept_id NOT IN (97, 98);
