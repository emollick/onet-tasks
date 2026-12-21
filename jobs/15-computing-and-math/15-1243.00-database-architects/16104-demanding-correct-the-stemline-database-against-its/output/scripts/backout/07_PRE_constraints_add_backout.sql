-- ============================================================================
-- 07_PRE_constraints_add_backout.sql
-- ============================================================================
-- Purpose      : Put back the former constraints.
-- Objects      : As script 07.
-- Rules        : KY-03, KY-04, KY-05, KY-06
-- Run          : Only if script 07 has to be reversed.
-- Expected time: under 1 minute for the locks; the cascade key is added NOT
--                VALID and then checked, 5 minutes
-- Locks        : As script 07. The final check blocks nobody.
-- Back out     : Run 07_PRE_constraints_add.sql again.
-- Note         : This back-out uses two transactions so that the long check
--                does not hold the blocking lock.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 07_PRE_constraints_add_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.customs_entry DROP CONSTRAINT fk_customs_entry_shipment;
ALTER TABLE sales.order_line DROP CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.order_line ADD CONSTRAINT ck_order_line_quantity CHECK (quantity > 0) NOT VALID;
ALTER TABLE sales.invoice_line DROP CONSTRAINT fk_invoice_line_invoice;
ALTER TABLE sales.invoice_line ADD CONSTRAINT fk_invoice_line_invoice
  FOREIGN KEY (invoice_id) REFERENCES sales.invoice (invoice_id) ON DELETE CASCADE NOT VALID;
-- Dropping the constraint drops its index. Script 06 must be run again before script 07.
ALTER TABLE sales.invoice DROP CONSTRAINT uq_invoice_no;
COMMIT;

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL ROLE stemline_owner;
ALTER TABLE sales.invoice_line VALIDATE CONSTRAINT fk_invoice_line_invoice;
COMMIT;
