-- 50_old_close.sql                                                          THE NIGHT, step "Close the old database"
-- RUN ON: OLD, once FlowDeck, RF gateways, voice, PLC bridge, ERP interface, labels, yard app, portal and reports are stopped
-- and the postgres crontab on this server is commented out (Sunday 02:00, 03:30 and 04:40 jobs would otherwise run here).
--   psql -X -d flowdeck -f 50_old_close.sql
\ir 00_settings.sql
\timing on
SELECT mig.close_doors() AS sessions_ended;
SELECT pg_sleep(2);
\echo '--- anyone still connected (only monitor may appear)'
SELECT usename, application_name, client_addr FROM pg_stat_activity
 WHERE backend_type = 'client backend' AND pid <> pg_backend_pid() AND usename NOT IN ('fd_move');
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM mig.client_role)) THEN RAISE EXCEPTION 'STOP: a client is still connected'; END IF;
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE query ILIKE 'COPY %' AND application_name LIKE 'pg_dump%') THEN RAISE EXCEPTION 'STOP: the nightly dump is running. Cancel it first'; END IF;
END $$;
INSERT INTO mig.mark(name, lsn) VALUES ('old_closed', pg_current_wal_lsn()) ON CONFLICT (name) DO UPDATE SET lsn = excluded.lsn, at = clock_timestamp();
CHECKPOINT;
\echo 'Waiting for the new server to have everything written up to this moment (at most 10 minutes)...'
DO $$ DECLARE v_mark pg_lsn := (SELECT lsn FROM mig.mark WHERE name = 'old_closed'); v_to timestamptz := clock_timestamp() + interval '10 minutes'; v pg_lsn;
BEGIN
  LOOP
    SELECT confirmed_flush_lsn INTO v FROM pg_replication_slots WHERE slot_name = 'fd_move';
    IF v IS NULL THEN RAISE EXCEPTION 'STOP: the copy slot fd_move does not exist'; END IF;
    EXIT WHEN v >= v_mark;
    IF clock_timestamp() > v_to THEN RAISE EXCEPTION 'STOP: the new server is still % bytes behind', pg_wal_lsn_diff(v_mark, v); END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
\echo 'OLD DATABASE CLOSED. THE NEW SERVER HAS EVERYTHING. Go to 51_new_finish.sql.'
