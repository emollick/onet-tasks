-- 28  tollrpt  Put the reporting feed back to binary, as it was. Only when the gate at the end of script 27 shows t:
-- WAL written before the swaps still describes 4-byte columns and would stop a binary feed.
-- CHG0051877.  Run as postgres on tollrpt-db1, Sun 8 Nov before 20:00. If it misbehaves, run script 02 again; text mode is harmless.
\set ON_ERROR_STOP on
ALTER SUBSCRIPTION sub_rpt SET (binary = true);
SELECT pg_sleep(15);
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN RAISE EXCEPTION 'apply worker is not running: run script 02 again and look at the tollrpt log'; END IF;
END $$;
SELECT s.subname, s.subbinary, st.pid, st.latest_end_time, e.apply_error_count FROM pg_subscription s JOIN pg_stat_subscription st ON st.subid = s.oid AND st.relid IS NULL LEFT JOIN pg_stat_subscription_stats e ON e.subid = s.oid;
