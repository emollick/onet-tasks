-- ============================================================================
-- 02_PRE_access_and_ownership_backout.sql
-- ============================================================================
-- Purpose      : Give back the direct privileges and the ownership as they
--                were.
-- Objects      : ref.fx_rate, inbound.flight_arrival_tmp, sales.invoice,
--                sales.customer_contact
-- Rules        : SC-01, SC-02, SC-03
-- Run          : Only if script 02 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : As script 02.
-- Back out     : Run 02_PRE_access_and_ownership.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 02_PRE_access_and_ownership_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

ALTER TABLE inbound.flight_arrival_tmp OWNER TO jrichards;
GRANT ALL ON TABLE inbound.flight_arrival_tmp TO PUBLIC;
GRANT ALL ON TABLE ref.fx_rate TO PUBLIC;
GRANT UPDATE ON TABLE sales.invoice TO jrichards;
GRANT SELECT ON TABLE sales.customer_contact TO cgordon;
REVOKE SELECT ON TABLE sales.customer_contact FROM marketing_ro;
REVOKE marketing_ro FROM cgordon;
-- The empty role marketing_ro is left. Drop it by hand if no other database uses it.
COMMIT;
