-- 13  tollrpt  Weekend 1. Restart the feed and register the January 2027 partition.
-- CHG0051877.  Run as postgres on tollrpt-db1 when script 07 has finished AND script 12 has run on tollprod.
-- This replaces the rpt-feed-refresh job of 25 Oct 04:30, which is held (it fails while the feed is stopped).
-- copy_data = false: January 2027 is empty, and everything already listed is up to date through the slot.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt ENABLE;
SELECT pg_sleep(5);
DO $$ BEGIN
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN RAISE EXCEPTION 'January 2027 partition missing on tollrpt'; END IF;
END $$;
ALTER SUBSCRIPTION sub_rpt REFRESH PUBLICATION WITH (copy_data = false);
SELECT srsubstate AS state, count(*) AS tables FROM pg_subscription_rel GROUP BY 1;
\echo '== repeat until it is level with production (by 20:00 Sunday at the latest)'
SELECT now() AS at, received_lsn, latest_end_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
SELECT max(last_modified) AS newest_trip_change_here FROM toll.trip WHERE trip_date >= current_date - 2;
