-- ============================================================================
-- 10_PRE_temp_reading_index_backout.sql
-- ============================================================================
-- Purpose      : Drop the logger index on every partition, also when the
--                script stopped half-way.
-- Objects      : coldchain.temp_reading
-- Rules        : IX-01
-- Run          : Only if script 10 has to be reversed or stopped half-way.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on coldchain.temp_reading for milliseconds.
-- Back out     : Run 10_PRE_temp_reading_index.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 10_PRE_temp_reading_index_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
DROP INDEX IF EXISTS coldchain.ix_temp_reading_logger;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_07_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_08_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_09_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_10_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_11_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_12_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_01_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_02_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_03_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_04_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_05_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_06_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_07_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_08_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_09_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_10_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_11_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_12_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_01_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_02_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_03_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_04_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_05_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_06_logger_id_idx;
COMMIT;
