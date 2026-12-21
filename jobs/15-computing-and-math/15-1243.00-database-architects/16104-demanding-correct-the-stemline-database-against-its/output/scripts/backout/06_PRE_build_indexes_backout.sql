-- ============================================================================
-- 06_PRE_build_indexes_backout.sql
-- ============================================================================
-- Purpose      : Drop the three indexes.
-- Objects      : As script 06.
-- Rules        : KY-03, IX-01
-- Run          : Only if script 06 has to be reversed. Run the back-out of
--                script 07 first.
-- Expected time: under 1 minute
-- Locks        : Reads and writes go on.
-- Back out     : Run 06_PRE_build_indexes.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 06_PRE_build_indexes_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET ROLE stemline_owner;
DROP INDEX CONCURRENTLY IF EXISTS sales.uq_invoice_no;
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_claim_evidence_scan;
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_line_order_line;
RESET ROLE;
RESET lock_timeout;
