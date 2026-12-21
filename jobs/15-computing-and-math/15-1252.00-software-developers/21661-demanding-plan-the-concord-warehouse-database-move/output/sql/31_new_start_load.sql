-- 31_new_start_load.sql
-- RUN ON: NEW, straight after 30_old_add_load.sql on OLD. Then keep 34_old_watch.sql (OLD) and 35_new_watch.sql (NEW) open.
\ir 00_settings.sql
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS have_sub \gset
\if :have_sub
  ALTER SUBSCRIPTION fd_move REFRESH PUBLICATION WITH (copy_data = true);
\else
  CREATE SUBSCRIPTION fd_move CONNECTION :'old_conn' PUBLICATION fd_move WITH (copy_data = true, create_slot = true, slot_name = 'fd_move');
\endif
SELECT srsubstate AS state, count(*) FROM pg_subscription_rel GROUP BY 1;
\echo 'i or d = waiting or copying, r = following live. The next load starts only when every table here is r.'
