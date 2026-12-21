-- ============================================================================
-- 05_PRE_drop_indexes.sql
-- ============================================================================
-- Purpose      : Remove one invalid index, two indexes that repeat another,
--                and one index built on a function that was wrongly declared
--                IMMUTABLE.
-- Objects      : inbound.ix_box_packed_on_ccnew, inbound.ix_box_barcode,
--                sales.ix_invoice_line_invoice, sales.ix_invoice_usd
-- Rules        : IX-02, IX-03, PR-03
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 2 minutes; frees 5.4 GB (0.74 + 1.3 + 3.0 + 0.36)
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : backout/05_PRE_drop_indexes_backout.sql
-- Note         : DROP INDEX CONCURRENTLY cannot run in a transaction (CH-03).
--                It waits for old queries to end and blocks nobody while it
--                waits, so lock_timeout is 30 minutes here.
--                ix_box_packed_on_ccnew is in production but not in the UAT
--                copy, because pg_dump leaves out invalid indexes; there the
--                first statement only prints a notice. Kept on purpose:
--                ix_box_barcode_like (text_pattern_ops, serves LIKE searches,
--                188,204 scans this year) and ix_sales_order_open (partial).
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 05_PRE_drop_indexes.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- IX-03: left behind by a failed REINDEX CONCURRENTLY. No query has used it.
DROP INDEX CONCURRENTLY IF EXISTS inbound.ix_box_packed_on_ccnew;

-- IX-02: the same as uq_box_barcode.
DROP INDEX CONCURRENTLY IF EXISTS inbound.ix_box_barcode;

-- IX-02: the leading part of uq_invoice_line (invoice_id, line_no).
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_line_invoice;

-- PR-03: holds dollar values worked out from whatever rates were loaded at the time.
-- Used 12 times since January. Script 16 could not change total_amount while it exists.
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_usd;

DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM pg_class c JOIN pg_namespace s ON s.oid = c.relnamespace
   WHERE (s.nspname, c.relname) IN (('inbound','ix_box_packed_on_ccnew'), ('inbound','ix_box_barcode'), ('sales','ix_invoice_line_invoice'), ('sales','ix_invoice_usd'));
  IF n > 0 THEN RAISE EXCEPTION '% of the four indexes still exist', n; END IF;
  RAISE NOTICE 'The four indexes are gone';
END $$;

RESET ROLE;
RESET lock_timeout;
