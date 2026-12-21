-- ============================================================================
-- 03_PRE_keys_and_comments_backout.sql
-- ============================================================================
-- Purpose      : Remove the two primary keys and the four comments.
-- Objects      : As script 03.
-- Rules        : KY-01, DC-01
-- Run          : Only if script 03 has to be reversed, for example if a vendor
--                file with repeated keys must be loaded at once.
-- Expected time: under 1 minute
-- Locks        : As script 03.
-- Back out     : Run 03_PRE_keys_and_comments.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 03_PRE_keys_and_comments_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE procure."GrowerForecast" DROP CONSTRAINT "GrowerForecast_pkey";
ALTER TABLE inbound.flight_arrival_tmp DROP CONSTRAINT flight_arrival_tmp_pkey;
ALTER TABLE inbound.flight_arrival_tmp ALTER COLUMN flight_no DROP NOT NULL, ALTER COLUMN flight_date DROP NOT NULL;
COMMENT ON TABLE inbound.flight_arrival_tmp IS NULL;
COMMENT ON TABLE coldchain.probe_check IS NULL;
COMMENT ON TABLE sales.claim_photo IS NULL;
COMMENT ON TABLE sales.price_list_item IS NULL;
COMMIT;
