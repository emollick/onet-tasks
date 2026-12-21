-- 59_old_nogo.sql                                                           THE NIGHT, after NO-GO, part 2 of 2
-- RUN ON: OLD. Puts the old database back to work, exactly as it was when it was closed. Then repoint the clients and restart FlowDeck.
--   psql -X -d flowdeck -v new_alive=1 -f 59_old_nogo.sql        (0 if the new server cannot be reached)
\ir 00_settings.sql
\if :{?new_alive} \else \set new_alive 1 \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_return') AS have_return \gset
\if :have_return
  \if :new_alive
  \else
    ALTER SUBSCRIPTION fd_return DISABLE;
    ALTER SUBSCRIPTION fd_return SET (slot_name = NONE);
  \endif
  DROP SUBSCRIPTION fd_return;
\endif
SELECT mig.open_doors();
SELECT rolname, rolcanlogin FROM pg_roles WHERE rolname IN (SELECT rolname FROM mig.client_role) ORDER BY 1;
\echo 'OLD DATABASE OPEN AGAIN. Take the comment marks off the postgres crontab here.'
