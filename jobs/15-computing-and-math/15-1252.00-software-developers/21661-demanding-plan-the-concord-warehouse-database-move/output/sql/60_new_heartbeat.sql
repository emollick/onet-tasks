-- 60_new_heartbeat.sql
-- RUN ON: NEW, from cron every minute, from step 55 until the end of the fallback week:
--   * * * * *  psql -X -q -d flowdeck -f /var/lib/pgsql/move/60_new_heartbeat.sql
\ir 00_settings.sql
INSERT INTO mig.heartbeat VALUES (1, clock_timestamp()) ON CONFLICT (id) DO UPDATE SET at = excluded.at;
