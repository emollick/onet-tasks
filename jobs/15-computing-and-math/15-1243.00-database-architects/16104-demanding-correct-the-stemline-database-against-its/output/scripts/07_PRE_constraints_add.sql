-- ============================================================================
-- 07_PRE_constraints_add.sql
-- ============================================================================
-- Purpose      : Put the corrected constraints in place. New rows are checked
--                from this moment. Existing rows are checked by script 08,
--                which is separate so that no blocking lock is held while the
--                large tables are read.
-- Objects      : sales.invoice, sales.invoice_line, sales.order_line,
--                inbound.customs_entry
-- Rules        : KY-03, KY-04, KY-05, KY-06
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; no table is read
-- Locks        : ACCESS EXCLUSIVE on sales.invoice, sales.invoice_line and
--                sales.order_line, and SHARE ROW EXCLUSIVE on
--                inbound.customs_entry and inbound.shipment, for milliseconds.
--                Waits at most 4 seconds, then fails without harm; run it
--                again.
-- Back out     : backout/07_PRE_constraints_add_backout.sql
-- Note         : The old rule "quantity > 0" can never hold: cancelled lines
--                are kept with status CX and quantity 0 (318,406 in
--                production). The new rule says what the table comment says.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 07_PRE_constraints_add.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

-- KY-03: invoice number, using the index built by script 06.
ALTER TABLE sales.invoice ADD CONSTRAINT uq_invoice_no UNIQUE USING INDEX uq_invoice_no;

-- KY-05: invoice lines no longer disappear with their invoice. The rebuild tool that
-- needed the cascade was retired on 12 May 2026 and waiver W-016 ended on 30 June 2026.
ALTER TABLE sales.invoice_line DROP CONSTRAINT fk_invoice_line_invoice;
ALTER TABLE sales.invoice_line ADD CONSTRAINT fk_invoice_line_invoice
  FOREIGN KEY (invoice_id) REFERENCES sales.invoice (invoice_id) NOT VALID;

-- KY-06: a check that describes the data the business keeps.
ALTER TABLE sales.order_line DROP CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.order_line ADD CONSTRAINT ck_order_line_quantity
  CHECK (quantity > 0 OR (quantity = 0 AND line_status = 'CX')) NOT VALID;

-- KY-04: customs entries belong to a shipment.
ALTER TABLE inbound.customs_entry ADD CONSTRAINT fk_customs_entry_shipment
  FOREIGN KEY (shipment_id) REFERENCES inbound.shipment (shipment_id) NOT VALID;

COMMIT;
