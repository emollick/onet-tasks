-- ============================================================================
-- 17_OUT_sales_order_backout.sql
-- ============================================================================
-- Purpose      : Put the order time back to a plain Eastern timestamp.
-- Objects      : As script 17.
-- Rules        : DT-01
-- Run          : Only in the outage. Run the back-out of script 18 first if 18
--                has been run.
-- Expected time: about 4 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 17_OUT_sales_order.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 17_OUT_sales_order_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW portal.v_order_status;
ALTER TABLE sales.sales_order
  ALTER COLUMN ordered_at DROP DEFAULT,
  ALTER COLUMN ordered_at TYPE timestamp USING ordered_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN ordered_at SET DEFAULT now();
CREATE VIEW portal.v_order_status AS
 SELECT sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at
   FROM sales.sales_order o;
GRANT SELECT ON TABLE portal.v_order_status TO portal_ro;
ANALYZE sales.sales_order;
COMMIT;
