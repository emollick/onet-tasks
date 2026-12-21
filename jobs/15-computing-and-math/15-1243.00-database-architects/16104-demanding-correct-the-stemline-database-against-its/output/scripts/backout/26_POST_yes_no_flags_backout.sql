-- ============================================================================
-- 26_POST_yes_no_flags_backout.sql
-- ============================================================================
-- Purpose      : Put the flags back to Y and N.
-- Objects      : As script 26.
-- Rules        : DT-05
-- Run          : If the application cannot work with the new flags.
-- Expected time: under 1 minute
-- Locks        : As script 26.
-- Back out     : Run 26_POST_yes_no_flags.sql again.
-- Note         : Flags that were empty come back as N (customer) or Y
--                (grower), and a small y comes back as Y. The output of script
--                26 lists the accounts that had a small y.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 26_POST_yes_no_flags_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE sales.customer
  ALTER COLUMN on_credit_hold DROP DEFAULT,
  ALTER COLUMN on_credit_hold DROP NOT NULL,
  ALTER COLUMN on_credit_hold TYPE character(1) USING CASE WHEN on_credit_hold THEN 'Y' ELSE 'N' END;
COMMENT ON COLUMN sales.customer.on_credit_hold IS NULL;
ALTER TABLE ref.grower
  ALTER COLUMN is_active DROP DEFAULT,
  ALTER COLUMN is_active DROP NOT NULL,
  ALTER COLUMN is_active TYPE character(1) USING CASE WHEN is_active THEN 'Y' ELSE 'N' END,
  ALTER COLUMN is_active SET DEFAULT 'Y'::bpchar;
CREATE OR REPLACE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold char(1);
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN coalesce(v_hold, 'N') <> 'Y';
END $$;
COMMIT;
