-- ============================================================================
-- 21_OUT_outbox_jsonb_backout.sql
-- ============================================================================
-- Purpose      : Put the body back to json. The former spacing and key order
--                are not restored.
-- Objects      : As script 21.
-- Rules        : DT-04
-- Run          : Only in an outage.
-- Expected time: about 4 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 21_OUT_outbox_jsonb.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 21_OUT_outbox_jsonb_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
ALTER TABLE notify.outbox ALTER COLUMN body TYPE json;
CREATE OR REPLACE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, json_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;
COMMIT;
