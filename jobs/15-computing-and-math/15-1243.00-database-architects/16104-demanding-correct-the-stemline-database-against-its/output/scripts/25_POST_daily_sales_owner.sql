-- ============================================================================
-- 25_POST_daily_sales_owner.sql
-- ============================================================================
-- Purpose      : Move the daily sales summary from a personal login to
--                stemline_owner, and give job J-06 a function to refresh it
--                with.
-- Objects      : sales.mv_daily_sales, new function
--                sales.fn_refresh_daily_sales
-- Rules        : SC-02, PR-01
-- Run          : Wednesday 4 November 2026, after 21:00, applications up. Only
--                when Jacob Richards is back (2 November) and ready to change
--                J-06 the same evening.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on sales.mv_daily_sales for milliseconds.
-- Back out     : backout/25_POST_daily_sales_owner_backout.sql
-- Note         : PostgreSQL 16 lets only the owner refresh a materialized
--                view. From this script on, J-06 must run SELECT
--                sales.fn_refresh_daily_sales(); in place of the REFRESH
--                statement, before its next run at 05:10. J-06 can keep its
--                login.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 25_POST_daily_sales_owner.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

ALTER MATERIALIZED VIEW sales.mv_daily_sales OWNER TO stemline_owner;

SET LOCAL ROLE stemline_owner;
CREATE FUNCTION sales.fn_refresh_daily_sales() RETURNS void
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO pg_catalog, pg_temp
    AS $$
BEGIN
  REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_daily_sales;
END $$;
COMMENT ON FUNCTION sales.fn_refresh_daily_sales() IS 'Refreshes sales.mv_daily_sales for job J-06.';
REVOKE ALL ON FUNCTION sales.fn_refresh_daily_sales() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION sales.fn_refresh_daily_sales() TO app_rw;
GRANT EXECUTE ON FUNCTION sales.fn_refresh_daily_sales() TO etl_rw;
RESET ROLE;

DO $$ BEGIN
  IF NOT has_function_privilege('jrichards', 'sales.fn_refresh_daily_sales()', 'EXECUTE') THEN RAISE EXCEPTION 'J-06 (jrichards) cannot run the refresh function'; END IF;
  IF NOT has_table_privilege('bi_tableau', 'sales.mv_daily_sales', 'SELECT') THEN RAISE EXCEPTION 'Tableau lost sales.mv_daily_sales'; END IF;
END $$;

COMMIT;
