-- ============================================================================
-- 18_OUT_portal_row_security_backout.sql
-- ============================================================================
-- Purpose      : Switch row security off for invoices and let the portal views
--                run with the rights of their owner again. The portal then
--                relies on its own filter, as it does today.
-- Objects      : As script 18.
-- Rules        : SC-04
-- Run          : If the portal cannot show orders or invoices after script 18.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on sales.invoice for milliseconds.
-- Back out     : Run 18_OUT_portal_row_security.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 18_OUT_portal_row_security_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER VIEW portal.v_invoice      RESET (security_invoker);
ALTER VIEW portal.v_order_status RESET (security_invoker);
REVOKE SELECT (invoice_id, invoice_no, customer_id, sales_order_id, invoice_date, currency_code, total_amount, invoice_status) ON sales.invoice FROM portal_ro;
REVOKE SELECT (sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at) ON sales.sales_order FROM portal_ro;
ALTER TABLE sales.invoice DISABLE ROW LEVEL SECURITY;
DROP POLICY pol_invoice_internal ON sales.invoice;
COMMIT;
