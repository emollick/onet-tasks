-- ==========================================================================
-- ID:          Q-134
-- Name:        Inventory position at cost
-- Answers:     What stock we were holding on a given Saturday, owned and
--              consigned shown separately.
-- One row per: store, plus one for the co-op (see the level column)
-- Definition:  FIN-014 item 12
-- Change:      week_ending (a Saturday)
-- Owner:       Brandon Dean
-- Version:     2.1
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-11
--
-- Notes:
--   Owned includes goods in transit. Fuel tanks are not included.
--   Not for the bank: use Q-133. A date that is not a Saturday returns nothing.
--
-- History:
--   2.0  2023-10-02  BD  as carried in library v2.6
--   2.1  2026-06-11  v3  Saturday is now chosen in params (it always took the latest). Co-op row
--                         added. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT '2026-05-30' AS week_ending   -- change this: a Saturday
),
by_store AS (
  SELECT v.store_id,
         SUM(v.owned_cost)     AS owned,
         SUM(v.consigned_cost) AS consigned
  FROM fact_inv_week v
  JOIN params p ON v.week_end_date = p.week_ending
  GROUP BY v.store_id
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS store_id, SUM(owned) AS owned, SUM(consigned) AS consigned
  FROM by_store
  UNION ALL
  SELECT 2, 'STORE', store_id, owned, consigned FROM by_store
)
SELECT k.level, k.store_id, s.store_name,
       ROUND(k.owned, 2)     AS owned_cost,
       ROUND(k.consigned, 2) AS consigned_cost
FROM stacked k
LEFT JOIN dim_store s ON s.store_id = k.store_id
WHERE k.owned IS NOT NULL
ORDER BY k.sort, k.store_id;
