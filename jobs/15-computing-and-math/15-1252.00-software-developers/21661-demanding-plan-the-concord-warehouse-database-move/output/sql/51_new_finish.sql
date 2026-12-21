-- 51_new_finish.sql                                                         THE NIGHT, step "Finish the copy"
-- RUN ON: NEW, after 50_old_close.sql has said CLOSED. Last photos, tote positions, sequences.
--   psql -X -d flowdeck -f 51_new_finish.sql
\ir 00_settings.sql
\timing on
DO $$ DECLARE v text;
BEGIN
  SELECT string_agg(m.tab, ', ') INTO v FROM mig.move_table m LEFT JOIN pg_subscription_rel r ON r.srrelid = to_regclass(m.tab)
   WHERE m.wave IS NOT NULL AND r.srsubstate IS DISTINCT FROM 'r';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, not in the live copy: %', v; END IF;
END $$;
-- Paused, not dropped. If the night is called off before step 53, 58_new_nogo.sql starts it again and nothing has to be copied twice.
ALTER SUBSCRIPTION fd_move DISABLE;

\echo '--- last photos'
CALL mig.pull_photos(:'old_conn', 0, 15);
DO $$ DECLARE n bigint; BEGIN SELECT count(*) INTO n FROM mig.photo_missing; IF n > 0 THEN RAISE EXCEPTION 'STOP: % photos still missing', n; END IF; END $$;
SELECT (SELECT count(*) FROM mig.photo_row) AS photo_rows, 0 AS missing, (SELECT count(*) FROM mig.photo_bad) AS were_already_missing_on_old;

\echo '--- tote positions and PLC heartbeat (unlogged tables: no copy method carries them)'
SELECT t AS tab, mig.copy_table_from(:'old_conn', t) AS row_count FROM unnest(ARRAY['rt.tote_position','rt.plc_heartbeat']) t;

\echo '--- sequences: old value + 1000, as at Greer'
CREATE TEMP TABLE s AS SELECT * FROM mig.sync_sequences(:'old_conn', 1000);
SELECT count(*) AS sequences_set, count(*) FILTER (WHERE set_to < other_side + 1000) AS wrong FROM s;

\echo '--- closed months touched since they were compared, added to tonight''s list'
SELECT mig.add_touched_months(:'old_conn') AS added;
\echo 'DONE. Now in parallel: 52_new_matviews.sql in one window, 37_new_compare.sql (step=night, four lanes) in others.'
