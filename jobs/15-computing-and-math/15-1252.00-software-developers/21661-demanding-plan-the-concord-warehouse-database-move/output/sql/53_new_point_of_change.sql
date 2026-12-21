-- 53_new_point_of_change.sql                                                THE NIGHT, step "Open the return path", part 1 of 3
-- RUN ON: NEW, when the comparison report is empty.
-- Up to here an abandoned night costs nothing: the live copy carries on. After this, an abandoned night means copying again.
\ir 00_settings.sql
DO $$ DECLARE v text;
BEGIN
  SELECT string_agg(tab || ' ' || verdict, '; ') INTO v FROM mig.compare_open;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, comparison not clean: %', left(v, 2000); END IF;
  IF (SELECT count(*) FROM mig.compare_plan WHERE phase = 'night') = 0 THEN RAISE EXCEPTION 'STOP: nothing has been compared'; END IF;
  SELECT string_agg(tab || ' ' || verdict, '; ') INTO v FROM mig.table_check WHERE verdict <> 'ok';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP: %', v; END IF;
  IF current_setting('wal_level') <> 'logical' THEN RAISE EXCEPTION 'STOP: wal_level is not logical, there would be no way back'; END IF;
END $$;
DROP SUBSCRIPTION fd_move;             -- also removes its slot on the old server
SELECT 'CREATE PUBLICATION fd_return' WHERE NOT EXISTS (SELECT 1 FROM pg_publication WHERE pubname = 'fd_return') \gexec
SELECT 'ALTER PUBLICATION fd_return SET TABLE mig.heartbeat, ' || string_agg(tab, ', ' ORDER BY tab) FROM mig.move_table WHERE wave IS NOT NULL \gexec
GRANT SELECT ON mig.heartbeat TO fd_move;
SELECT count(*) AS tables_in_return_copy FROM pg_publication_tables WHERE pubname = 'fd_return';
\echo 'Now 54_old_return_path.sql on OLD. No client may connect to the new server until that is done.'
