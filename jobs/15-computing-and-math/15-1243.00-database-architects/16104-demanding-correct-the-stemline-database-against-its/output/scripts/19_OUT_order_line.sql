-- ============================================================================
-- 19_OUT_order_line.sql
-- ============================================================================
-- Purpose      : Store order prices and extended amounts as exact decimals.
-- Objects      : sales.order_line, sales."vwOpenOrders"
-- Rules        : DT-02
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15. DO NOT START IT AFTER 23:25. It can be left out
--                without harm to the others: DT-02 for this table then stays
--                open until 27 February 2027.
-- Expected time: about 40 minutes: rewrite 24.5 GB at 0.85 = 28.8; indexes 5.0
--                GB at 1.5 = 3.3; totals before and after 2 x 3.5. Needs 29.5
--                GB of disk while it runs.
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/19_OUT_order_line_backout.sql
-- Note         : PostgreSQL will not change the type of a column that a
--                generated column uses, so extended_amount is dropped and
--                added again in the same rewrite and becomes the last column.
--                It is now rounded to the cent on each line, as DT-02 asks.
--                The open orders report adds quantity times price before
--                rounding, so its figures stay what they were and match what
--                will be billed.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 19_OUT_order_line.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows',  count(*)::text, true) AS lines_before,
       set_config('chg.price', coalesce(sum(unit_price::numeric), 0)::text, true) AS price_sum_before
  FROM sales.order_line;

DROP VIEW sales."vwOpenOrders";
ALTER TABLE sales.order_line
  DROP COLUMN extended_amount,
  ALTER COLUMN unit_price TYPE numeric(12,4),
  ADD COLUMN extended_amount numeric(14,2) GENERATED ALWAYS AS (quantity * unit_price) STORED;
ANALYZE sales.order_line;
CREATE VIEW sales."vwOpenOrders" AS
 SELECT o.sales_order_id, o.order_no, o.customer_id, o.ship_on, count(*) AS lines,
        round(sum(ol.quantity * ol.unit_price), 2) AS open_amount
   FROM sales.sales_order o
   JOIN sales.order_line ol USING (sales_order_id)
  WHERE o.order_status = ANY (ARRAY['NEW'::text, 'PICK'::text]) AND ol.line_status <> 'CX'::text
  GROUP BY o.sales_order_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales."vwOpenOrders" TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales."vwOpenOrders" TO etl_rw;
GRANT SELECT ON TABLE sales."vwOpenOrders" TO bi_ro;

DO $$
DECLARE n bigint; p numeric; w bigint;
BEGIN
  SELECT count(*), coalesce(sum(unit_price), 0), count(*) FILTER (WHERE extended_amount IS NULL) INTO n, p, w FROM sales.order_line;
  RAISE NOTICE 'order lines after: %, price sum %', n, p;
  IF n <> current_setting('chg.rows')::bigint OR p <> current_setting('chg.price')::numeric OR w > 0 THEN
    RAISE EXCEPTION 'The order line count or a price changed';
  END IF;
END $$;

COMMIT;
