-- ============================================================================
-- 09_PRE_temp_reading_partitions.sql
-- ============================================================================
-- Purpose      : Create the monthly partitions for December 2026 to June 2027.
--                The last one that exists is November 2026. There is no
--                default partition, so from 00:00 UTC on 1 December every
--                logger reading would be refused, in the middle of the freeze.
-- Objects      : coldchain.temp_reading
-- Rules        : None. Not a deviation; needed so that the cold chain goes on
--                working through the freeze.
-- Run          : Wednesday 21 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; the partitions are empty
-- Locks        : ACCESS EXCLUSIVE on coldchain.temp_reading and SHARE ROW
--                EXCLUSIVE on coldchain.logger, for milliseconds. Waits at
--                most 4 seconds, then fails without harm; run it again.
-- Back out     : backout/09_PRE_temp_reading_partitions_backout.sql
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 09_PRE_temp_reading_partitions.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE TABLE coldchain.temp_reading_2026_12 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2026-12-01 00:00:00') TO ('2027-01-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_01 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-01-01 00:00:00') TO ('2027-02-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_02 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-02-01 00:00:00') TO ('2027-03-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_03 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-03-01 00:00:00') TO ('2027-04-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_04 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-04-01 00:00:00') TO ('2027-05-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_05 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-05-01 00:00:00') TO ('2027-06-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_06 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-06-01 00:00:00') TO ('2027-07-01 00:00:00');

COMMIT;
