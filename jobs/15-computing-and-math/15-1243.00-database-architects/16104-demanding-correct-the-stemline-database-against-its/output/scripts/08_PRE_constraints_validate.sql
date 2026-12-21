-- ============================================================================
-- 08_PRE_constraints_validate.sql
-- ============================================================================
-- Purpose      : Check all existing rows against four constraints, so that
--                none is left NOT VALID.
-- Objects      : inbound.box (fk_box_grower), inbound.customs_entry,
--                sales.order_line, sales.invoice_line
-- Rules        : KY-04, KY-05, KY-06
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: about 10 minutes: reads 65.6 GB (box 4.9, order_line 24.5,
--                invoice_line 36.2) at 7 GB a minute
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : Nothing to reverse: a validated constraint does what it did
--                before. Script 07 has its own back-out.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 08_PRE_constraints_validate.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.customs_entry VALIDATE CONSTRAINT fk_customs_entry_shipment;
ALTER TABLE inbound.box           VALIDATE CONSTRAINT fk_box_grower;
ALTER TABLE sales.order_line      VALIDATE CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.invoice_line    VALIDATE CONSTRAINT fk_invoice_line_invoice;

DO $$
DECLARE v text;
BEGIN
  SELECT string_agg(conrelid::regclass || '.' || conname, ', ') INTO v FROM pg_constraint WHERE NOT convalidated;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'Still NOT VALID: %', v; END IF;
  RAISE NOTICE 'No constraint is NOT VALID';
END $$;

COMMIT;
