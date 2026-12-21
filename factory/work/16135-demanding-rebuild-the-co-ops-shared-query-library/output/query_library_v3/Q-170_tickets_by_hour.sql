-- ==========================================================================
-- ID:          Q-170
-- Name:        Sale tickets by hour of day, store time
-- Answers:     Which hours are busiest. For staffing.
-- One row per: hour of the day (hours with no tickets have no row)
-- Definition:  FIN-014 item 10
-- Change:      fiscal_year, fiscal_period
-- Owner:       Lucas Abernathy
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-18, RPT-19
--
-- Notes:
--   11 means 11:00 to 11:59 store time. Same answer on a laptop and on the server.
--   Never use localtime (it depends on the machine) or a fixed offset (wrong in summer).
--
-- History:
--   1.0  2024-05-28  LA  as carried in library v2.6
--   2.0  2026-06-11  v3  was using the clock of whatever machine ran it: six hours out on the
--                         server. Now uses the Mountain offset for each date in dim_date.
--                         Takes over from Q-171.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT strftime('%H', t.sale_ts_utc, d.utc_offset_hours || ' hours') AS hour_of_day,
       COUNT(*) AS tickets
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
JOIN params p   ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
WHERE t.ticket_type = 'SALE'
GROUP BY hour_of_day
ORDER BY hour_of_day;
