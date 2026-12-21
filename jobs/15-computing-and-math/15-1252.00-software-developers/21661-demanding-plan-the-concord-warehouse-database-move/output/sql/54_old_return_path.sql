-- 54_old_return_path.sql                                                    THE NIGHT, step "Open the return path", part 2 of 3
-- RUN ON: OLD. Makes the new server keep every change from this moment, for the old one. Switched off until GO,
-- so that after a NO-GO the old database is exactly as it was when it was closed.
\ir 00_settings.sql
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'fd_move') THEN RAISE EXCEPTION 'STOP: the forward copy still exists, changes would go round in a circle. Run 53 first'; END IF;
END $$;
DELETE FROM mig.heartbeat;
CREATE SUBSCRIPTION fd_return CONNECTION :'new_conn' PUBLICATION fd_return
  WITH (copy_data = false, create_slot = true, slot_name = 'fd_return', enabled = false);
SELECT count(*) AS tables_in_return_copy FROM pg_subscription_rel;
\echo 'RETURN PATH READY. Now 55_new_open.sql on NEW.'
