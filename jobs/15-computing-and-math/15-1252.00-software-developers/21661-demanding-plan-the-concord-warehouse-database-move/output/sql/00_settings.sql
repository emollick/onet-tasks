-- 00_settings.sql   Read by every other script (\ir 00_settings.sql). Change addresses here and nowhere else.
-- FlowDeck move, Concord. Case 41872.
--
-- OLD = cdc-wes-db1  (10.40.12.21, PostgreSQL 11.22)      NEW = cdc-wes-db1n (10.40.12.31, PostgreSQL 16.15)
-- For the rehearsal OLD is cdc-wes-tst1: edit old_conn on your copy, nothing else changes.
--
-- Who runs what: every script starts with "RUN ON: OLD" or "RUN ON: NEW". Log on to that machine, then
--   sudo -iu postgres;  cd /var/lib/pgsql/move;  psql -X -d flowdeck -f <script>
-- Scripts stop at the first error. Nothing after an error has been run.
--
-- No password appears in these files. On both machines ~postgres/.pgpass (mode 0600) holds one line per target:
--   10.40.12.21:5432:*:fd_move:<password>
--   10.40.12.31:5432:*:fd_move:<password>

\set ON_ERROR_STOP on
\set QUIET on
\pset pager off
\set old_conn 'host=10.40.12.21 port=5432 dbname=flowdeck user=fd_move sslmode=require connect_timeout=10 passfile=/var/lib/pgsql/.pgpass'
\set new_conn 'host=10.40.12.31 port=5432 dbname=flowdeck user=fd_move sslmode=require connect_timeout=10 passfile=/var/lib/pgsql/.pgpass'
\set pwfile   '/var/lib/pgsql/move/passwords.sql'
