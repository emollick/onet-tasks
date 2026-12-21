-- 02  tollrpt  Switch the reporting feed from binary to text for the length of the change.
-- CHG0051877.  Run as postgres on tollrpt-db1:  psql -X -d tollrpt -f 02_tollrpt_feed_to_text.sql
-- Why: sub_rpt was created with binary = true. In binary mode a 4-byte number cannot be received into an
-- 8-byte column, or the other way round, and the feed stops with an error. The two databases will not
-- have matching column types between 24 Oct and 8 Nov. In text mode the difference does not matter.
-- The apply worker restarts by itself; expect a pause of a few seconds. Script 28 switches back.
\set ON_ERROR_STOP on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
END $$;

ALTER SUBSCRIPTION sub_rpt SET (binary = false);

SELECT pg_sleep(10);
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'sub_rpt' AND subbinary) THEN RAISE EXCEPTION 'still binary'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL) THEN
    RAISE EXCEPTION 'apply worker has not come back, look at the tollrpt log';
  END IF;
END $$;
SELECT subname, pid, received_lsn, latest_end_time FROM pg_stat_subscription WHERE subname = 'sub_rpt';
