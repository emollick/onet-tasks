-- ==========================================================================
-- ID:          Q-106
-- Name:        Money taken by tender type and store
-- Answers:     How much was paid by card, cash, check, house account and gift
--              card. For matching deposits.
-- One row per: store and tender type
-- Definition:  No FIN-014 measure. Money taken at the register.
-- Change:      fiscal_year, fiscal_period
-- Owner:       Doris Scott
-- Version:     1.2
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-08
--
-- Notes:
--   This is not sales and will not match Q-101. It includes sales tax, round-up and
--   gift cards sold. A ticket paid two ways is counted once under each type.
--
-- History:
--   1.1  2024-01-22  DS  as carried in library v2.6
--   1.2  2026-06-11  v3  period moved to params. Renamed from "Sales by tender type".
--                         Numbers unchanged.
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
SELECT t.store_id,
       td.tender_type,
       COUNT(DISTINCT t.ticket_id) AS tickets,
       ROUND(SUM(td.amount), 2)    AS tendered
FROM fact_ticket t
JOIN span           ON t.business_date BETWEEN span.first_day AND span.last_day
JOIN fact_tender td ON td.ticket_id = t.ticket_id
WHERE t.ticket_type <> 'VOID'
GROUP BY t.store_id, td.tender_type
ORDER BY t.store_id, td.tender_type;
