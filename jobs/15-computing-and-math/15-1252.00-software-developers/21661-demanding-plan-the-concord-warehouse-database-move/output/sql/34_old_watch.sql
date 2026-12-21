-- 34_old_watch.sql
-- RUN ON: OLD, every few minutes while a load is running, then hourly. Reads only.
-- /pgwal is 112 GB with 41 GB in use. Monitoring pages at 95 GB. Finish no new load above 60 GB; 36_old_guard.sql acts at 80 GB.
\ir 00_settings.sql
SELECT pg_size_pretty(sum(size)) AS log_files_kept,
       CASE WHEN sum(size) > 80*2^30 THEN 'GUARD POINT' WHEN sum(size) > 60*2^30 THEN 'WARNING: start nothing new' ELSE 'ok' END AS verdict FROM pg_ls_waldir();
SELECT slot_name, active, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS held,
       pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), confirmed_flush_lsn)) AS behind FROM pg_replication_slots ORDER BY restart_lsn;
SELECT application_name, client_addr, state, replay_lag FROM pg_stat_replication;
SELECT pg_size_pretty(pg_database_size('flowdeck')) AS database_size;
\! df -h /pgdata /pgwal 2>/dev/null
