-- ==========================================================================
-- ID:          Q-191
-- Name:        1099-PATR totals by member
-- Answers:     Box 1 amount for each member who needs a Form 1099-PATR for a
--              calendar year.
-- One row per: member with $10 or more
-- Definition:  Form 1099-PATR box 1: cash plus qualified notices
-- Change:      tax_year (a calendar year)
-- Owner:       Doris Scott
-- Version:     1.3
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand each January and loaded to the tax software.
--
-- Notes:
--   Nonqualified notices are left out on purpose: they are not box 1.
--   It runs once a year, so it looks unused in a run log that starts in February. Keep it.
--
-- History:
--   1.2  2025-01-08  DS  as carried in library v2.6
--   1.3  2026-06-11  v3  year and minimum moved to params. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2025 AS tax_year,         -- change this: calendar year paid
         10   AS minimum_amount    -- filing minimum, in dollars
)
SELECT f.member_id,
       ROUND(SUM(f.cash_paid + f.qualified_notice), 2) AS box_1_amount
FROM fact_patronage_paid f
JOIN params p ON p.tax_year = f.tax_year
GROUP BY f.member_id, p.minimum_amount
HAVING SUM(f.cash_paid + f.qualified_notice) >= p.minimum_amount
ORDER BY f.member_id;
