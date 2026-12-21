-- 62_new_close.sql                                                          RETURN TO THE OLD SERVER (fallback week), part 1 of 2
-- RUN ON: NEW, after the clients are stopped. If the new server is dead, skip this and run 63 with new_alive=0.
\ir 00_settings.sql
SELECT mig.close_doors() AS sessions_ended;
INSERT INTO mig.mark(name, lsn) VALUES ('new_closed', pg_current_wal_lsn()) ON CONFLICT (name) DO UPDATE SET lsn = excluded.lsn, at = clock_timestamp();
CHECKPOINT;
DO $$ DECLARE v_mark pg_lsn := (SELECT lsn FROM mig.mark WHERE name = 'new_closed'); v_to timestamptz := clock_timestamp() + interval '10 minutes'; v pg_lsn;
BEGIN
  LOOP
    SELECT confirmed_flush_lsn INTO v FROM pg_replication_slots WHERE slot_name = 'fd_return';
    EXIT WHEN v >= v_mark;
    IF v IS NULL OR clock_timestamp() > v_to THEN RAISE EXCEPTION 'The old server does not have everything. Decide whether to go on with new_alive=0 (loses what is missing, at most what 61 reported)'; END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
\echo 'THE OLD SERVER HAS EVERYTHING. Now 63_old_reopen.sql on OLD with new_alive=1.'
