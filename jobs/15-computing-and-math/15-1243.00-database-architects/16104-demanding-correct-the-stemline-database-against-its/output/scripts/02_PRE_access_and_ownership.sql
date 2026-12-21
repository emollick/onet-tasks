-- ============================================================================
-- 02_PRE_access_and_ownership.sql
-- ============================================================================
-- Purpose      : Take away what PUBLIC and two personal logins hold directly,
--                and move the arrival board table from a personal login to
--                stemline_owner. Every present user keeps access through a
--                group role.
-- Objects      : ref.fx_rate, inbound.flight_arrival_tmp, sales.invoice,
--                sales.customer_contact, new group role marketing_ro
-- Rules        : SC-01, SC-02, SC-03
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; catalog changes only
-- Locks        : ACCESS EXCLUSIVE on inbound.flight_arrival_tmp for
--                milliseconds; waits at most 4 seconds for it.
-- Back out     : backout/02_PRE_access_and_ownership_backout.sql
-- Note         : Job B-02 writes to flight_arrival_tmp as jrichards. He is a
--                member of app_rw, which holds SELECT, INSERT, UPDATE and
--                DELETE on it, so the job runs unchanged. R-02 (cgordon) reads
--                customer_contact through marketing_ro. The contact list holds
--                personal data, so it is not opened to bi_ro.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 02_PRE_access_and_ownership.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

-- A group role for the marketing contact list (R-02). Roles belong to the whole
-- server, so the role may already exist if UAT shares a server with another copy.
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'marketing_ro') THEN
    CREATE ROLE marketing_ro NOLOGIN;
  END IF;
END $$;
COMMENT ON ROLE marketing_ro IS 'Reads sales.customer_contact for the monthly marketing list (interface R-02). Personal data.';

-- SC-02: the arrival board table leaves the personal login.
ALTER TABLE inbound.flight_arrival_tmp OWNER TO stemline_owner;

-- SC-01: PUBLIC.
REVOKE ALL ON TABLE ref.fx_rate FROM PUBLIC;
REVOKE ALL ON TABLE inbound.flight_arrival_tmp FROM PUBLIC;

-- SC-03: login roles. jrichards keeps UPDATE on sales.invoice through app_rw.
REVOKE UPDATE ON TABLE sales.invoice FROM jrichards;
GRANT SELECT ON TABLE sales.customer_contact TO marketing_ro;
GRANT marketing_ro TO cgordon WITH INHERIT TRUE;
REVOKE SELECT ON TABLE sales.customer_contact FROM cgordon;

-- Nobody in the interface inventory may have lost access.
DO $$
DECLARE missing text;
BEGIN
  SELECT string_agg(who || ' ' || priv || ' ' || obj, '; ') INTO missing
    FROM (VALUES ('jrichards','INSERT','inbound.flight_arrival_tmp'), ('jrichards','UPDATE','inbound.flight_arrival_tmp'),
                 ('jrichards','DELETE','inbound.flight_arrival_tmp'), ('jrichards','SELECT','inbound.flight_arrival_tmp'),
                 ('stemline_app','SELECT','inbound.flight_arrival_tmp'), ('jrichards','UPDATE','sales.invoice'),
                 ('cgordon','SELECT','sales.customer_contact'), ('etl_loader','INSERT','ref.fx_rate'),
                 ('bi_tableau','SELECT','ref.fx_rate'), ('stemline_app','SELECT','ref.fx_rate')) t(who, priv, obj)
   WHERE NOT has_table_privilege(who, obj, priv);
  IF missing IS NOT NULL THEN RAISE EXCEPTION 'Access lost: %', missing; END IF;
  IF has_table_privilege('bi_tableau', 'sales.customer_contact', 'SELECT') THEN
    RAISE EXCEPTION 'bi_tableau can read sales.customer_contact; it could not before';
  END IF;
  RAISE NOTICE 'Access check passed';
END $$;

COMMIT;
