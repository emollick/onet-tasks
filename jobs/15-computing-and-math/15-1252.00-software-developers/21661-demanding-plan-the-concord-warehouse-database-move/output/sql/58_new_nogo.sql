-- 58_new_nogo.sql                                                           THE NIGHT, after NO-GO, part 1 of 2
-- RUN ON: NEW, after the client programs have been stopped. If the new server cannot be reached, go straight to 59 with new_alive=0.
\ir 00_settings.sql
SELECT mig.close_doors() AS sessions_ended;
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS still_following \gset
\if :still_following
  ALTER SUBSCRIPTION fd_move ENABLE;
  \echo 'Called off before step 53: the live copy carries on and the reserve weekend needs no new copy.'
\else
  \echo 'Called off after step 53: this database has test transactions in it. Before the reserve weekend, start again from 21_new_database.sql.'
\endif
