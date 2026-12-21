-- 71_new_forget_copy.sql
-- RUN ON: NEW, only to start the copy again from nothing (after a rehearsal, after the guard fired, or after a night called off late).
--   psql -X -d flowdeck -v old_alive=1 -f 71_new_forget_copy.sql      (0 if the slot on the old server is already gone)
--   then:  psql -X -d postgres -c 'DROP DATABASE flowdeck'   and   21_new_database.sql
-- If the guard fired on OLD, first run there:  ALTER ROLE fd_move LOGIN;
\ir 00_settings.sql
\if :{?old_alive} \else \set old_alive 1 \endif
SELECT EXISTS (SELECT 1 FROM pg_subscription WHERE subname = 'fd_move') AS have_sub \gset
\if :have_sub
  \if :old_alive
  \else
    ALTER SUBSCRIPTION fd_move DISABLE;
    ALTER SUBSCRIPTION fd_move SET (slot_name = NONE);
  \endif
  DROP SUBSCRIPTION fd_move;
\endif
DROP PUBLICATION IF EXISTS fd_return;
\echo 'On OLD, before loading again:  DROP PUBLICATION IF EXISTS fd_move;'
