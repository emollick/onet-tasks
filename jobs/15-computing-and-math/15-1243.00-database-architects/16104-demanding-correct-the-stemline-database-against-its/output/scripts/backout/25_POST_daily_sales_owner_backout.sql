-- ============================================================================
-- 25_POST_daily_sales_owner_backout.sql
-- ============================================================================
-- Purpose      : Give the summary back to the login of J-06.
-- Objects      : As script 25.
-- Rules        : SC-02
-- Run          : If J-06 cannot be changed in time for its 05:10 run.
-- Expected time: under 1 minute
-- Locks        : As script 25.
-- Back out     : Run 25_POST_daily_sales_owner.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 25_POST_daily_sales_owner_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
DROP FUNCTION sales.fn_refresh_daily_sales();
ALTER MATERIALIZED VIEW sales.mv_daily_sales OWNER TO jrichards;
COMMIT;
