-- ============================================================================
-- 10_PRE_temp_reading_index.sql
-- ============================================================================
-- Purpose      : Index the logger key on the temperature readings, one
--                partition at a time, while the loggers go on reporting.
-- Objects      : coldchain.temp_reading
-- Rules        : IX-01
-- Run          : Wednesday 21 October 2026, after 21:00, applications up.
-- Expected time: about 11 minutes: 6.4 GB at 0.6 GB a minute. The size comes
--                from a trial on PostgreSQL 16 (7.05 bytes a row for 1,204
--                loggers, 902 million rows).
-- Locks        : SHARE UPDATE EXCLUSIVE on each partition. The first and last
--                steps take SHARE and ACCESS EXCLUSIVE locks on index or
--                parent for milliseconds.
-- Back out     : backout/10_PRE_temp_reading_index_backout.sql
-- Note         : CREATE INDEX CONCURRENTLY cannot run in a transaction
--                (CH-03). If the script is interrupted, run the back-out and
--                then this script again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 10_PRE_temp_reading_index.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '4s';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- The parent index is empty and not valid until every partition is attached.
CREATE INDEX ix_temp_reading_logger ON ONLY coldchain.temp_reading (logger_id);

-- A concurrent build waits for old queries and blocks nobody while it waits.
SET lock_timeout = '30min';
CREATE INDEX CONCURRENTLY temp_reading_2025_07_logger_id_idx ON coldchain.temp_reading_2025_07 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_08_logger_id_idx ON coldchain.temp_reading_2025_08 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_09_logger_id_idx ON coldchain.temp_reading_2025_09 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_10_logger_id_idx ON coldchain.temp_reading_2025_10 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_11_logger_id_idx ON coldchain.temp_reading_2025_11 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_12_logger_id_idx ON coldchain.temp_reading_2025_12 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_01_logger_id_idx ON coldchain.temp_reading_2026_01 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_02_logger_id_idx ON coldchain.temp_reading_2026_02 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_03_logger_id_idx ON coldchain.temp_reading_2026_03 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_04_logger_id_idx ON coldchain.temp_reading_2026_04 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_05_logger_id_idx ON coldchain.temp_reading_2026_05 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_06_logger_id_idx ON coldchain.temp_reading_2026_06 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_07_logger_id_idx ON coldchain.temp_reading_2026_07 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_08_logger_id_idx ON coldchain.temp_reading_2026_08 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_09_logger_id_idx ON coldchain.temp_reading_2026_09 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_10_logger_id_idx ON coldchain.temp_reading_2026_10 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_11_logger_id_idx ON coldchain.temp_reading_2026_11 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_12_logger_id_idx ON coldchain.temp_reading_2026_12 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_01_logger_id_idx ON coldchain.temp_reading_2027_01 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_02_logger_id_idx ON coldchain.temp_reading_2027_02 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_03_logger_id_idx ON coldchain.temp_reading_2027_03 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_04_logger_id_idx ON coldchain.temp_reading_2027_04 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_05_logger_id_idx ON coldchain.temp_reading_2027_05 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_06_logger_id_idx ON coldchain.temp_reading_2027_06 (logger_id);

SET lock_timeout = '4s';
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_07_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_08_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_09_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_10_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_11_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_12_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_01_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_02_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_03_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_04_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_05_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_06_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_07_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_08_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_09_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_10_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_11_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_12_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_01_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_02_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_03_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_04_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_05_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_06_logger_id_idx;

DO $$ BEGIN
  IF NOT (SELECT indisvalid FROM pg_index WHERE indexrelid = 'coldchain.ix_temp_reading_logger'::regclass) THEN
    RAISE EXCEPTION 'ix_temp_reading_logger is not valid: a partition is missing';
  END IF;
  RAISE NOTICE 'ix_temp_reading_logger is valid on every partition';
END $$;

RESET ROLE;
RESET lock_timeout;
