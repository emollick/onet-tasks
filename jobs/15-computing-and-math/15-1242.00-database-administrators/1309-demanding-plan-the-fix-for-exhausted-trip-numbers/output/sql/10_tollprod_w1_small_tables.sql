-- 10  tollprod  Window 1. Widen trip_adjustment, trip_stage and away_trip in place (manual 7.2).
-- CHG0051877.  Run as postgres on tollprod-db1 after script 09. Planned 2 h 16 min in all.
-- Each table is its own transaction. Ctrl-C leaves the table being worked on as it was and keeps the ones before it.
-- STOP RULE: interop.away_trip must start by 02:00 (it needs 1 h 45 min, and the work has to end by 03:45) with 406 GB free on /pgdata.
-- If it cannot, press Ctrl-C (after 02:00 the script stops itself), go on to script 11, and use the fallback in plan section 6.
\set ON_ERROR_STOP on
\timing on
SET lock_timeout = '15s';
SET maintenance_work_mem = '8GB';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are connected'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'toll.trip'::regclass AND attname = 'trip_id') <> 'bigint' THEN RAISE EXCEPTION 'script 09 has not run'; END IF;
END $$;

\echo '== toll.trip_adjustment, planned 23 min 54 s'
BEGIN;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE toll.trip_adjustment ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE toll.trip_adjustment ADD CONSTRAINT trip_adjustment_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
COMMIT;
ANALYZE toll.trip_adjustment;

\echo '== roadside.trip_stage, allow 7 min 30 s (not in the rehearsal, estimated from its size)'
ALTER TABLE roadside.trip_stage ALTER COLUMN posted_trip_id TYPE bigint;
ANALYZE roadside.trip_stage;

\echo '== time check: away_trip must start by 02:00. Ctrl-C now if it is later, or if /pgdata has less than 406 GB free'
SELECT clock_timestamp()::timestamp(0) AS now;
\! df -BGB /pgdata 2>/dev/null || true
DO $$ BEGIN IF (clock_timestamp() AT TIME ZONE 'America/Chicago')::time BETWEEN '02:00' AND '05:00' THEN RAISE EXCEPTION 'after 02:00, too late to start away_trip'; END IF; END $$;
\echo '== interop.away_trip, planned 1 h 44 min 58 s'
ALTER TABLE interop.away_trip ALTER COLUMN home_ref TYPE bigint;
ANALYZE interop.away_trip;
