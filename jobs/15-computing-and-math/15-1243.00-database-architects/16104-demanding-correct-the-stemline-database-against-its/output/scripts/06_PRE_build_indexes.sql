-- ============================================================================
-- 06_PRE_build_indexes.sql
-- ============================================================================
-- Purpose      : Build three indexes while the applications run: one to
--                protect the invoice number, two for foreign keys that have
--                none.
-- Objects      : sales.invoice, sales.claim, sales.invoice_line
-- Rules        : KY-03, IX-01
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: about 6 minutes: 3.4 GB (0.36 + 0.01 + 3.0) at 0.6 GB a
--                minute
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : backout/06_PRE_build_indexes_backout.sql
-- Note         : CREATE INDEX CONCURRENTLY cannot run in a transaction
--                (CH-03). It waits for old queries to end and blocks nobody
--                while it waits, so lock_timeout is 30 minutes here. If the
--                script is interrupted, run it again: it first removes any
--                half-built index.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 06_PRE_build_indexes.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- Clear half-built indexes from an earlier attempt, if any.
SELECT format('DROP INDEX CONCURRENTLY %s', i.indexrelid::regclass)
  FROM pg_index i
 WHERE NOT i.indisvalid
   AND i.indexrelid IN (to_regclass('sales.uq_invoice_no'), to_regclass('sales.ix_claim_evidence_scan'), to_regclass('sales.ix_invoice_line_order_line'))
\gexec

CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS uq_invoice_no ON sales.invoice (invoice_no);
CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_claim_evidence_scan ON sales.claim (evidence_scan_id);
CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_invoice_line_order_line ON sales.invoice_line (order_line_id);

DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM pg_index
   WHERE indisvalid AND indexrelid IN (to_regclass('sales.uq_invoice_no'), to_regclass('sales.ix_claim_evidence_scan'), to_regclass('sales.ix_invoice_line_order_line'));
  IF n <> 3 THEN RAISE EXCEPTION 'Only % of 3 indexes are valid. Run this script again.', n; END IF;
  RAISE NOTICE 'Three indexes built and valid';
END $$;

RESET ROLE;
RESET lock_timeout;
