-- 61_old_follow.sql
-- RUN ON: OLD, from cron every 2 minutes for the whole fallback week. Keeps the old server ready to take over:
-- table changes arrive by themselves; photos, sequences and tote positions are fetched here.
--   */2 * * * *  psql -X -q -d flowdeck -f /var/lib/pgsql/move/61_old_follow.sql >> /var/log/flowdeck/move_follow.log 2>&1
-- It ends with an error, and so a page, when the old server is more than 5 minutes behind. The agreement allows 15.
\ir 00_settings.sql
CALL mig.pull_photos(:'new_conn', 0, 10);
SELECT count(*) AS sequences_followed FROM mig.sync_sequences(:'new_conn', 0);
SELECT mig.copy_table_from(:'new_conn', 'rt.tote_position') AS tote_positions;
SELECT mig.copy_table_from(:'new_conn', 'rt.plc_heartbeat') AS plc_rows;
DO $$ DECLARE v interval := clock_timestamp() - (SELECT at FROM mig.heartbeat WHERE id = 1); n bigint := (SELECT count(*) FROM mig.photo_missing WHERE taken_at < now() - interval '5 minutes');
BEGIN
  IF v IS NULL OR v > interval '5 minutes' THEN RAISE EXCEPTION 'PAGE: old server is % behind', v; END IF;
  IF n > 0 THEN RAISE EXCEPTION 'PAGE: % photos older than 5 minutes are not on the old server', n; END IF;
  RAISE NOTICE 'old server is % behind', v;
END $$;
