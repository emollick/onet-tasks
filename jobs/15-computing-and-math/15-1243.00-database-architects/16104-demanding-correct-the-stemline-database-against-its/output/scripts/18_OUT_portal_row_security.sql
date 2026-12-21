-- ============================================================================
-- 18_OUT_portal_row_security.sql
-- ============================================================================
-- Purpose      : Make the database itself confine each portal customer to its
--                own orders and invoices. Today only the portal program does
--                so.
-- Objects      : sales.invoice, portal.v_invoice, portal.v_order_status
-- Rules        : SC-04
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; catalog changes only
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/18_OUT_portal_row_security_backout.sql
-- Note         : Row security was switched on for sales_order but did nothing,
--                because the portal views ran with the rights of their owner.
--                It was written for invoice but never switched on. The views
--                now run with the rights of the portal login. portal_ro
--                receives SELECT on the columns the views show and no others,
--                and has no right to use the sales schema directly. Staff,
--                Tableau and the nightly jobs get a policy that lets them see
--                every row, as now; without it J-05 would find no invoices to
--                post.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 18_OUT_portal_row_security.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE POLICY pol_invoice_internal ON sales.invoice TO app_rw, bi_ro, etl_rw USING (true) WITH CHECK (true);
ALTER TABLE sales.invoice ENABLE ROW LEVEL SECURITY;

GRANT SELECT (invoice_id, invoice_no, customer_id, sales_order_id, invoice_date, currency_code, total_amount, invoice_status) ON sales.invoice TO portal_ro;
GRANT SELECT (sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at) ON sales.sales_order TO portal_ro;

ALTER VIEW portal.v_invoice      SET (security_invoker = true);
ALTER VIEW portal.v_order_status SET (security_invoker = true);

-- Try it as the portal for the customer with the most recent invoice, without the filter the portal adds.
SELECT customer_id AS try_customer FROM sales.invoice ORDER BY invoice_id DESC LIMIT 1 \gset
SELECT set_config('app.customer_id', :'try_customer', true) AS trying_customer;
RESET ROLE;
SET LOCAL ROLE portal_svc;
DO $$
DECLARE other bigint; own bigint;
BEGIN
  SELECT count(*) FILTER (WHERE customer_id <> current_setting('app.customer_id')::bigint), count(*) FILTER (WHERE customer_id = current_setting('app.customer_id')::bigint)
    INTO other, own FROM portal.v_invoice;
  IF other > 0 OR own = 0 THEN RAISE EXCEPTION 'portal.v_invoice shows % rows of other customers and % of its own', other, own; END IF;
  RAISE NOTICE 'portal.v_invoice: % own rows, none of other customers', own;
  SELECT count(*) FILTER (WHERE customer_id <> current_setting('app.customer_id')::bigint), count(*) INTO other, own FROM portal.v_order_status;
  IF other > 0 OR own = 0 THEN RAISE EXCEPTION 'portal.v_order_status shows % rows of other customers of % in all', other, own; END IF;
  RAISE NOTICE 'portal.v_order_status: % own rows, none of other customers', own;
END $$;
-- Try it as the ledger job.
RESET ROLE;
SET LOCAL ROLE etl_loader;
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM sales.invoice) THEN RAISE EXCEPTION 'etl_loader sees no invoices: J-05 would post nothing'; END IF;
END $$;
RESET ROLE;

COMMIT;
