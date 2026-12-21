-- 36_old_guard.sql
-- RUN ON: OLD, from cron every 5 minutes, from the first load until the night:
--   */5 * * * *  psql -X -d flowdeck -f /var/lib/pgsql/move/36_old_guard.sql >> /var/log/flowdeck/move_guard.log 2>&1
-- If the kept log files pass 80 GB this gives up the copy to save the warehouse. PostgreSQL 11 has no setting that does it for us,
-- and a full /pgwal stops FlowDeck. After it fires: start again from 21_new_database.sql.
\ir 00_settings.sql
SELECT sum(size) > 80*2^30 AS too_much FROM pg_ls_waldir() \gset
\if :too_much
  \echo 'GUARD: log files over 80 GB, dropping the copy slots'
  ALTER ROLE fd_move NOLOGIN;
  SELECT pg_terminate_backend(active_pid) FROM pg_replication_slots WHERE slot_type = 'logical' AND active;
  SELECT pg_sleep(3);
  SELECT slot_name, pg_drop_replication_slot(slot_name) FROM pg_replication_slots WHERE slot_type = 'logical' AND NOT active;
  CHECKPOINT;
\endif
