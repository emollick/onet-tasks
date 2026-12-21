-- 63_old_reopen.sql                                                         RETURN TO THE OLD SERVER (fallback week), part 2 of 2
-- RUN ON: OLD. Stop the 61 cron line first.
--   psql -X -d flowdeck -v new_alive=1 -f 63_old_reopen.sql        (0 if the new server is dead)
\ir 00_settings.sql
\if :{?new_alive} \else \set new_alive 1 \endif
\if :new_alive
  CALL mig.pull_photos(:'new_conn', 0, 15);
  DO $$ DECLARE n bigint; BEGIN SELECT count(*) INTO n FROM mig.photo_missing; IF n > 0 THEN RAISE EXCEPTION 'STOP: % photos still missing here', n; END IF; END $$;
  SELECT count(*) AS sequences_set FROM mig.sync_sequences(:'new_conn', 1000);
  SELECT mig.copy_table_from(:'new_conn', 'rt.tote_position') AS tote_positions;
  SELECT mig.copy_table_from(:'new_conn', 'rt.plc_heartbeat') AS plc_rows;
  DROP SUBSCRIPTION fd_return;
\else
  ALTER SUBSCRIPTION fd_return DISABLE;
  ALTER SUBSCRIPTION fd_return SET (slot_name = NONE);
  DROP SUBSCRIPTION fd_return;
  -- Numbers handed out in the last minutes on the dead server may be printed on labels and paperwork. Jump well past them
  -- (the busiest sequence, scans, uses about 94,000 in 15 minutes), so no number is ever used twice.
  SELECT count(setval(format('%I.%I', schemaname, sequencename)::regclass, last_value + 200000, true)) AS sequences_jumped
    FROM pg_sequences WHERE schemaname <> 'mig' AND last_value IS NOT NULL;
  SELECT count(*) AS photos_lost FROM mig.photo_missing;
\endif
SELECT mig.open_doors();
\echo 'OLD DATABASE OPEN. Repoint clients, restart FlowDeck, uncomment the postgres crontab here.'
\echo 'When the floor is running: REFRESH MATERIALIZED VIEW for the three views in rpt (they are up to a week old).'
