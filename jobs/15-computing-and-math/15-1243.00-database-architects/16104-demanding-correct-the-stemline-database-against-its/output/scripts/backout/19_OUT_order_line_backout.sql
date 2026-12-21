-- ============================================================================
-- 19_OUT_order_line_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types and view.
-- Objects      : As script 19.
-- Rules        : DT-02
-- Run          : Only in an outage with 35 minutes to spare.
-- Expected time: about 33 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 19_OUT_order_line.sql again.
-- Note         : extended_amount comes back as the last column of the table.
--                Before script 19 it stood before created_at.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 19_OUT_order_line_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW sales."vwOpenOrders";
ALTER TABLE sales.order_line
  DROP COLUMN extended_amount,
  ALTER COLUMN unit_price TYPE double precision,
  ADD COLUMN extended_amount double precision GENERATED ALWAYS AS (((quantity)::double precision * unit_price)) STORED;
CREATE VIEW sales."vwOpenOrders" AS
 SELECT o.sales_order_id, o.order_no, o.customer_id, o.ship_on, count(*) AS lines,
        sum(ol.extended_amount) AS open_amount
   FROM sales.sales_order o
   JOIN sales.order_line ol USING (sales_order_id)
  WHERE o.order_status = ANY (ARRAY['NEW'::text, 'PICK'::text]) AND ol.line_status <> 'CX'::text
  GROUP BY o.sales_order_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales."vwOpenOrders" TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales."vwOpenOrders" TO etl_rw;
GRANT SELECT ON TABLE sales."vwOpenOrders" TO bi_ro;
ANALYZE sales.order_line;
COMMIT;
