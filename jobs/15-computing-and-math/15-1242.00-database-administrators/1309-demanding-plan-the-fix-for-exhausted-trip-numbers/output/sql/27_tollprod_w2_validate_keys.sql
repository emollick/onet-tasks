-- 27  tollprod  Check the old credits against the foreign key re-added in window 2. Online, allow 15 minutes.
-- CHG0051877.  Run as postgres on tollprod-db1, Sun 8 Nov from 11:30.
\set ON_ERROR_STOP on
\timing on
ALTER TABLE billing.line_credit VALIDATE CONSTRAINT line_credit_line_fk;
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND conparentid = 0 AND NOT convalidated) THEN RAISE EXCEPTION 'a foreign key is still unvalidated'; END IF;
END $$;
INSERT INTO chg_ctl.milestone(name) VALUES ('change complete') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
\echo '== GATE for script 28: must be t. Everything written before window 2 ended has reached reporting.'
SELECT confirmed_flush_lsn > (SELECT lsn FROM chg_ctl.milestone WHERE name = 'change complete') AS reporting_has_passed_the_change FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
