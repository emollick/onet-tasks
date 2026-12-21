-- ==========================================================================
-- ID:          Q-002
-- Name:        Last year's date for each day this year
-- Answers:     Which day last year to compare each day of a period with.
-- One row per: calendar day in the period
-- Definition:  FIN-014 item 3 (comparable weeks a year earlier)
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand. Q-120 uses the same rule.
--
-- Notes:
--   Goes back 364 days: 52 whole weeks, so weekdays always line up.
--   Holidays that move (Easter) can still fall in different periods.
--
-- History:
--   2.1  2023-02-06  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  was matching on fiscal week number. After the 53-week fiscal 2025
--                         that is one week out on every day of fiscal 2026.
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
)
SELECT d.date_key                    AS this_year_date,
       date(d.date_key, '-364 days') AS last_year_date
FROM dim_date d
JOIN span ON d.date_key BETWEEN span.first_day AND span.last_day
ORDER BY d.date_key;
