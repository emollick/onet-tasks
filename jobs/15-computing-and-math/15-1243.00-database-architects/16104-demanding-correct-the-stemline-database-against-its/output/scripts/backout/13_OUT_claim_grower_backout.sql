-- ============================================================================
-- 13_OUT_claim_grower_backout.sql
-- ============================================================================
-- Purpose      : Give the corrected claims their former grower numbers and
--                take off the foreign key and the trigger.
-- Objects      : As script 13.
-- Rules        : KY-04, DT-01
-- Run          : Only if script 13 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 13_OUT_claim_grower.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 13_OUT_claim_grower_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE sales.claim DROP CONSTRAINT fk_claim_grower;
DROP TRIGGER trg_claim_resolve_grower ON sales.claim;
DROP FUNCTION sales.fn_claim_resolve_grower();
COMMENT ON COLUMN sales.claim.grower_id IS NULL;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_touch;
UPDATE sales.claim c SET grower_id = r.former_grower_id FROM util.claim_grower_repair r WHERE r.claim_no = c.claim_no;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_touch;
ALTER TABLE sales.claim
  ALTER COLUMN opened_at DROP DEFAULT,
  ALTER COLUMN opened_at TYPE timestamp USING opened_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN opened_at SET DEFAULT now();
DROP TABLE util.claim_grower_repair;
DROP FUNCTION ref.fn_current_grower(bigint);
COMMIT;
