-- ==========================================================================
-- ID:          Q-140
-- Name:        Active members, co-op and by store
-- Answers:     How many memberships bought something in the last 52 weeks,
--              and how many shopped at each store.
-- One row per: store, plus one for the co-op (see the level column)
-- Definition:  FIN-014 item 6
-- Change:      fiscal_year, fiscal_period (the 52 weeks end with that period)
-- Owner:       Lucas Abernathy
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-13, RPT-14, and the Missoula lobby screen once it is moved
--              from Q-142
--
-- Notes:
--   The member number to quote is the CO-OP row.
--   It does not move forward by itself. Anything that runs it unattended, such as the lobby
--   screen, needs the period set after each period closes, and must read only the CO-OP row.
--   Set it to a finished period. An unfinished one reads low, because the 52 weeks run past
--   the loaded data.
--   Never add up the stores. A member who shops at two stores is in both store rows.
--   Counts member_id. member_sk changes when someone changes class or home store.
--
-- History:
--   1.3  2025-02-10  LA  as carried in library v2.6
--   2.0  2026-06-11  v3  was counting member_sk, so anyone who changed class or home store was
--                         counted twice, over 53 weeks. Now memberships over 52 weeks. Store
--                         rows added. Takes over from Q-141 and Q-142.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT date(MAX(d.date_key), '-363 days') AS first_day,   -- 52 weeks = 364 days
         MAX(d.date_key)                    AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
buyers AS (
  SELECT DISTINCT t.store_id, m.member_id
  FROM fact_ticket t
  JOIN span         ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN dim_member m ON m.member_sk = t.member_sk
  WHERE t.ticket_type = 'SALE'
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS store_id, COUNT(DISTINCT member_id) AS n FROM buyers
  UNION ALL
  SELECT 2, 'STORE', store_id, COUNT(*) FROM buyers GROUP BY store_id
)
SELECT k.level, k.store_id, s.store_name, k.n AS active_members
FROM stacked k
LEFT JOIN dim_store s ON s.store_id = k.store_id
ORDER BY k.sort, k.store_id;
