-- 35_new_watch.sql
-- RUN ON: NEW. State of the copy. Reads only.
\ir 00_settings.sql
SELECT m.wave, count(*) AS tables, count(*) FILTER (WHERE r.srsubstate = 'r') AS following, count(*) FILTER (WHERE r.srsubstate IN ('d','s','f')) AS copying,
       count(*) FILTER (WHERE r.srsubstate = 'i') AS waiting, count(*) FILTER (WHERE r.srsubstate IS NULL) AS not_started
  FROM mig.move_table m LEFT JOIN pg_subscription_rel r ON r.srrelid = to_regclass(m.tab) WHERE m.wave IS NOT NULL GROUP BY 1 ORDER BY 1;
SELECT relid::regclass AS copying_now, pg_size_pretty(bytes_processed) AS done FROM pg_stat_progress_copy;
SELECT subname, pid IS NOT NULL AS running, latest_end_time, now() - latest_end_time AS since FROM pg_stat_subscription WHERE relid IS NULL;
SELECT subname, apply_error_count, sync_error_count FROM pg_stat_subscription_stats;      -- both must stay 0; details are in the server log
SELECT count(*) AS photos_to_fetch FROM mig.photo_missing;
\echo '--- months that exist on one side only (must be empty after 3 February, once 24_new_drop_expired.sql has run)'
SELECT coalesce(o.t, n.t) AS month_table, CASE WHEN o.t IS NULL THEN 'only on new' ELSE 'ONLY ON OLD' END AS finding
  FROM dblink(:'old_conn', $$SELECT inhrelid::regclass::text FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r'$$) AS o(t text)
  FULL JOIN (SELECT inhrelid::regclass::text AS t FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r') n ON n.t = o.t
 WHERE o.t IS NULL OR n.t IS NULL;
