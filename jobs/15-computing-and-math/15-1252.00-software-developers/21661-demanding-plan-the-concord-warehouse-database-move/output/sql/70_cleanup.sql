-- 70_cleanup.sql
-- RUN ON: OLD first, then NEW, on Monday 15 February when the fallback week has ended and Linh and Piotr have both said so.
-- After this there is no way back to the old server.
--   psql -X -d flowdeck -v sure=yes -f 70_cleanup.sql
\ir 00_settings.sql
\if :{?sure} \else \echo 'Add -v sure=yes' \quit \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_return') AS is_old \gset
\if :is_old
  DROP SUBSCRIPTION fd_return;
  DROP PUBLICATION IF EXISTS fd_move;
  \echo 'OLD is finished. Run this on NEW, then shut the old server down.'
\else
  DO $$ BEGIN IF EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_return') THEN RAISE EXCEPTION 'Run this on OLD first'; END IF;
              IF current_setting('server_version_num')::int < 160000 THEN RAISE EXCEPTION 'This is the old server and it has no return copy'; END IF; END $$;
  DROP PUBLICATION IF EXISTS fd_return;
  DROP SCHEMA mig CASCADE;
  DROP EXTENSION dblink;
  DROP OWNED BY fd_move;
  DROP ROLE fd_move;
  ALTER SYSTEM SET maintenance_work_mem = '2GB';
  SELECT pg_reload_conf();
  \echo 'NEW is finished. intf.host_ack.row_id stays: dropping it needs a moment without traffic. Do it in the 8.4 window if you want it gone:'
  \echo '   ALTER TABLE intf.host_ack DROP COLUMN row_id;   then   ALTER TABLE intf.host_ack REPLICA IDENTITY DEFAULT;'
\endif
