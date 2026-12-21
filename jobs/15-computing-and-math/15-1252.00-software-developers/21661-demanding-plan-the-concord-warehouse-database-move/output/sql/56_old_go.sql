-- 56_old_go.sql                                                             THE NIGHT, straight after GO is spoken
-- RUN ON: OLD. Switches on the flow of changes from new to old and proves it works. If this does not say RUNNING
-- by the latest decision time, it is a NO-GO: without it there is no way back during the week.
\ir 00_settings.sql
ALTER SUBSCRIPTION fd_return ENABLE;
DO $$ DECLARE v_to timestamptz := clock_timestamp() + interval '5 minutes'; v timestamptz;
BEGIN
  LOOP
    SELECT at INTO v FROM mig.heartbeat WHERE id = 1;
    EXIT WHEN v > clock_timestamp() - interval '90 seconds';
    IF clock_timestamp() > v_to THEN RAISE EXCEPTION 'STOP: last heartbeat %, return path not working. Read the PostgreSQL log on this server', v; END IF;
    PERFORM pg_sleep(1);
  END LOOP;
END $$;
INSERT INTO mig.mark(name) VALUES ('go') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp();
\ir 61_old_follow.sql
\echo 'RETURN PATH RUNNING. Put 61_old_follow.sql in cron here, every 2 minutes.'
