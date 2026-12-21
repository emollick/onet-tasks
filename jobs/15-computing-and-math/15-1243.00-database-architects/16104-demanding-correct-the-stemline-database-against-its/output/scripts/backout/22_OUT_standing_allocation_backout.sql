-- ============================================================================
-- 22_OUT_standing_allocation_backout.sql
-- ============================================================================
-- Purpose      : Put back the serial integer key and the plain Eastern
--                timestamp.
-- Objects      : As script 22.
-- Rules        : KY-02, DT-01
-- Run          : Only in an outage with 20 minutes to spare.
-- Expected time: about 17 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 22_OUT_standing_allocation.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 22_OUT_standing_allocation_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT last_value AS seq_last, is_called AS seq_called FROM sales.standing_allocation_standing_allocation_id_seq \gset
ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id DROP IDENTITY;
ALTER TABLE sales.standing_allocation
  ALTER COLUMN standing_allocation_id TYPE integer,
  ALTER COLUMN allocated_at DROP DEFAULT,
  ALTER COLUMN allocated_at TYPE timestamp USING allocated_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN allocated_at SET DEFAULT now();
CREATE SEQUENCE sales.standing_allocation_standing_allocation_id_seq AS integer OWNED BY sales.standing_allocation.standing_allocation_id;
SELECT setval('sales.standing_allocation_standing_allocation_id_seq', :seq_last, :'seq_called');
ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id SET DEFAULT nextval('sales.standing_allocation_standing_allocation_id_seq');
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO etl_rw;
COMMIT;
