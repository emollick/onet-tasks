-- 01_create_database.sql
-- Run as postgres, once, after 00_swdprod.conf is in conf.d and PostgreSQL has been restarted:
--     psql -d postgres -f 01_create_database.sql
\set ON_ERROR_STOP on

-- Stop here if the settings file was not picked up.
DO $$
BEGIN
  IF current_setting('shared_preload_libraries') NOT LIKE '%pg_stat_statements%'
     OR current_setting('archive_timeout') = '0' THEN
    RAISE EXCEPTION 'Settings file not loaded. Put 00_swdprod.conf in conf.d and restart PostgreSQL, then run this again.';
  END IF;
END $$;

-- template1 on this server is SQL_ASCII / C. Building from template0 gives us
-- real UTF-8 and the same name sorting the pilot had.
CREATE DATABASE swdprod
  OWNER bist_owner
  TEMPLATE template0
  ENCODING 'UTF8'
  LC_COLLATE 'en_US.utf8'
  LC_CTYPE   'en_US.utf8';

ALTER DATABASE swdprod SET timezone = 'America/Chicago';

-- Office reports: give big ones memory, and stop any single one at 15 minutes.
ALTER ROLE rpt_office IN DATABASE swdprod SET work_mem = '64MB';
ALTER ROLE rpt_office IN DATABASE swdprod SET statement_timeout = '15min';

-- Lets the monitor in even when every ordinary connection is taken.
GRANT pg_use_reserved_connections TO monitor;

\connect swdprod
CREATE EXTENSION pg_stat_statements;
\echo '01 done: database swdprod created.'
