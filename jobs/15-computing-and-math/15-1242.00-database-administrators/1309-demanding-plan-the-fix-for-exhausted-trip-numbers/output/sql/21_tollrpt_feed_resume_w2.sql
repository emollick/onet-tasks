-- 21  tollrpt  Weekend 2. Restart the feed. Run straight after script 20, before window 2 opens.
-- CHG0051877.  Run as postgres on tollrpt-db1. Catch-up planned about 5 h; must be level before script 24 reaches audit.trip_change.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt ENABLE;
SELECT pg_sleep(5);
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN RAISE EXCEPTION 'apply worker is not running, look at the tollrpt log'; END IF;
END $$;
SELECT srsubstate AS state, count(*) AS tables FROM pg_subscription_rel GROUP BY 1;
SELECT now() AS at, received_lsn, latest_end_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
