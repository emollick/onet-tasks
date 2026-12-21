-- ============================================================================
-- 09_PRE_temp_reading_partitions_backout.sql
-- ============================================================================
-- Purpose      : Drop the seven new partitions, if they are still empty.
-- Objects      : coldchain.temp_reading
-- Rules        : None
-- Run          : Only if script 09 has to be reversed, and before 1 December
--                2026.
-- Expected time: under 1 minute
-- Locks        : As script 09.
-- Back out     : Run 09_PRE_temp_reading_partitions.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 09_PRE_temp_reading_partitions_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM coldchain.temp_reading WHERE reading_at >= '2026-12-01') THEN
    RAISE EXCEPTION 'The new partitions hold readings. They are not dropped.';
  END IF;
END $$;
DROP TABLE coldchain.temp_reading_2026_12;
DROP TABLE coldchain.temp_reading_2027_01;
DROP TABLE coldchain.temp_reading_2027_02;
DROP TABLE coldchain.temp_reading_2027_03;
DROP TABLE coldchain.temp_reading_2027_04;
DROP TABLE coldchain.temp_reading_2027_05;
DROP TABLE coldchain.temp_reading_2027_06;
COMMIT;
