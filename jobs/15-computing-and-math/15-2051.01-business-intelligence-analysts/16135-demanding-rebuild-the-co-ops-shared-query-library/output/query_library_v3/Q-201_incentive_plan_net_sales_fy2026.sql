-- ==========================================================================
-- ID:          Q-201
-- Name:        Incentive plan "Net Sales", fiscal 2026 (frozen)
-- Answers:     The Net Sales figure the FY2026 Store Manager Incentive Plan
--              pays on. For nothing else.
-- One row per: store, for one fiscal quarter
-- Definition:  Incentive plan section 4: Q-101 as it stood on 1 February 2026
--              (version 2.3)
-- Change:      fiscal_quarter. Not fiscal_year: the plan covers fiscal 2026
--              only.
-- Owner:       Liam Davis
-- Version:     1.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-07
--
-- Notes:
--   FROZEN. DO NOT CORRECT. This is not net sales. It counts a ticket paid two ways twice,
--   and counts round-up and gift cards sold. The store plans were built on the same basis
--   and the plan fixes it for all four quarters.
--   For net sales use Q-101.
--   Rebuilt from the Q-101 change history: version 2.4 less its one added line. Match it to
--   a saved copy of version 2.3 before it is used to pay anyone.
--   Mid-quarter it gives the quarter to date. Retire once the plan is settled: final statement
--   by 16 March 2027, then 60 days for recalculation requests.
--
-- History:
--   1.0  2026-06-11  v3  Q-101 version 2.3 given its own number so Q-101 can be corrected.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- fixed by the plan
         2    AS fiscal_quarter    -- change this: 1 to 4
)
SELECT t.store_id,
       s.store_name,
       ROUND(SUM(l.ext_price), 2) AS plan_net_sales
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN fact_tender td     ON td.ticket_id = t.ticket_id   -- part of the frozen form; leave it
JOIN dim_store s        ON s.store_id = t.store_id
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year    = p.fiscal_year
                        AND d.fiscal_quarter = p.fiscal_quarter
WHERE t.ticket_type <> 'VOID'
GROUP BY t.store_id, s.store_name
ORDER BY t.store_id;
