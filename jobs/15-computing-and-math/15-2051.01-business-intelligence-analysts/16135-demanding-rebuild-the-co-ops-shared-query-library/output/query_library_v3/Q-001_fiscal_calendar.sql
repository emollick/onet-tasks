-- ==========================================================================
-- ID:          Q-001
-- Name:        Fiscal period start and end dates
-- Answers:     When each fiscal period starts and ends, and how many weeks it
--              has.
-- One row per: fiscal period (12 rows)
-- Definition:  dim_date
-- Change:      fiscal_year
-- Owner:       Liam Davis
-- Version:     2.1
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand.
--
-- Notes:
--   Fiscal May is period 4. Quarters run 4-5-4 weeks.
--   Fiscal 2025 had 53 weeks (period 12 had five). That is why last year is found by
--   going back 364 days and never by matching week numbers. See Q-002.
--
-- History:
--   2.0  2021-04-12  LD  as carried in library v2.6
--   2.1  2026-06-11  v3  year moved to params. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year       -- change this
)
SELECT d.fiscal_year,
       d.fiscal_period,
       MIN(d.date_key) AS period_start,
       MAX(d.date_key) AS period_end,
       COUNT(*) / 7    AS weeks_in_period
FROM dim_date d
JOIN params p ON d.fiscal_year = p.fiscal_year
GROUP BY d.fiscal_year, d.fiscal_period
ORDER BY d.fiscal_period;
