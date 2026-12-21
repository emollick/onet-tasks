-- 55_new_open.sql                                                           THE NIGHT, step "Open the return path", part 3 of 3
-- RUN ON: NEW. Lets the clients in. Then repoint them.
\ir 00_settings.sql
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_return') THEN RAISE EXCEPTION 'STOP: no return path. Run 54 on OLD first'; END IF;
END $$;
INSERT INTO mig.heartbeat VALUES (1, clock_timestamp()) ON CONFLICT (id) DO UPDATE SET at = excluded.at;
SELECT mig.open_doors();
SELECT rolname, rolcanlogin FROM pg_roles WHERE rolname IN (SELECT rolname FROM mig.client_role) ORDER BY 1;
\echo 'NEW DATABASE OPEN. Start 60_new_heartbeat.sql from cron now (every minute).'
