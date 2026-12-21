-- ============================================================================
-- 17_OUT_sales_order.sql
-- ============================================================================
-- Purpose      : Store the order time as an instant.
-- Objects      : sales.sales_order, portal.v_order_status
-- Rules        : DT-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 4 minutes: rewrite 2.4 GB at 0.85 = 2.8; indexes 0.7 GB
--                at 1.5 = 0.5; counts before and after 2 x 0.35
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/17_OUT_sales_order_backout.sql
-- Note         : ordered_at was stamped in Eastern time. Where it shows the
--                same moment as created_at, created_at is used, which settles
--                the hour that repeats in autumn.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 17_OUT_sales_order.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS orders_before,
       set_config('chg.clock', coalesce(sum(extract(epoch FROM ordered_at)), 0)::text, true) AS clock_sum_before
  FROM sales.sales_order;

DROP VIEW portal.v_order_status;
ALTER TABLE sales.sales_order
  ALTER COLUMN ordered_at DROP DEFAULT,
  ALTER COLUMN ordered_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'America/New_York' = ordered_at THEN created_at
         ELSE ordered_at AT TIME ZONE 'America/New_York' END,
  ALTER COLUMN ordered_at SET DEFAULT now();
ANALYZE sales.sales_order;
CREATE VIEW portal.v_order_status AS
 SELECT sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at
   FROM sales.sales_order o;
GRANT SELECT ON TABLE portal.v_order_status TO portal_ro;

DO $$
DECLARE n bigint; c numeric;
BEGIN
  SELECT count(*), coalesce(sum(extract(epoch FROM ordered_at AT TIME ZONE 'America/New_York')), 0) INTO n, c FROM sales.sales_order;
  RAISE NOTICE 'orders after: %, clock sum %', n, c;
  IF n <> current_setting('chg.rows')::bigint OR c <> current_setting('chg.clock')::numeric THEN
    RAISE EXCEPTION 'The order count or an order time changed';
  END IF;
END $$;

COMMIT;
