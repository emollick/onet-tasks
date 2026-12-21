-- ============================================================================
-- 26_POST_yes_no_flags.sql
-- ============================================================================
-- Purpose      : Store two yes/no flags as true and false, never empty.
-- Objects      : sales.customer.on_credit_hold, ref.grower.is_active,
--                sales.fn_can_ship
-- Rules        : DT-05
-- Run          : Thursday 5 November 2026, after 21:00, applications up. Only
--                with the release of the Stemline application that reads and
--                writes these two columns as true/false (Patrick Ford).
-- Expected time: under 1 minute; 5,639 and 641 rows
-- Locks        : ACCESS EXCLUSIVE on sales.customer and ref.grower for well
--                under a second.
-- Back out     : backout/26_POST_yes_no_flags_backout.sql
-- Note         : Credit hold: Y and y become true. An empty flag becomes
--                false, because today it does not stop an order. A small y
--                does not stop an order today either, and after this script it
--                will: six customers in production. Finance confirms or clears
--                them in the application by 30 October (memorandum, decision
--                2). Grower: empty becomes active, the column default; the
--                growers concerned still have boxes arriving in the UAT copy.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 26_POST_yes_no_flags.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

\echo '--- Accounts whose orders will stop being released from now on'
SELECT account_no, customer_name FROM sales.customer WHERE on_credit_hold = 'y' ORDER BY 1;

SELECT set_config('chg.customers', count(*)::text, true) AS customers_before,
       set_config('chg.hold', count(*) FILTER (WHERE on_credit_hold IN ('Y','y'))::text, true) AS y_before,
       count(*) FILTER (WHERE on_credit_hold = 'y') AS of_which_small_y,
       count(*) FILTER (WHERE on_credit_hold IS NULL) AS empty_before
  FROM sales.customer;
SELECT set_config('chg.growers', count(*)::text, true) AS growers_before,
       set_config('chg.inactive', count(*) FILTER (WHERE is_active IN ('N','n'))::text, true) AS n_before,
       count(*) FILTER (WHERE is_active IS NULL) AS empty_before
  FROM ref.grower;

DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM sales.customer WHERE upper(on_credit_hold) NOT IN ('Y','N')) OR EXISTS (SELECT 1 FROM ref.grower WHERE upper(is_active) NOT IN ('Y','N')) THEN
    RAISE EXCEPTION 'A flag holds something other than Y, N or nothing';
  END IF;
END $$;

ALTER TABLE sales.customer
  ALTER COLUMN on_credit_hold TYPE boolean USING coalesce(upper(on_credit_hold) = 'Y', false),
  ALTER COLUMN on_credit_hold SET DEFAULT false,
  ALTER COLUMN on_credit_hold SET NOT NULL;
ALTER TABLE ref.grower
  ALTER COLUMN is_active DROP DEFAULT,
  ALTER COLUMN is_active TYPE boolean USING coalesce(upper(is_active) = 'Y', true),
  ALTER COLUMN is_active SET DEFAULT true,
  ALTER COLUMN is_active SET NOT NULL;
COMMENT ON COLUMN sales.customer.on_credit_hold IS 'True stops the release of orders (sales.fn_can_ship).';

CREATE OR REPLACE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold boolean;
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN NOT coalesce(v_hold, false);
END $$;

DO $$
DECLARE c bigint; h bigint; g bigint; i bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE on_credit_hold) INTO c, h FROM sales.customer;
  SELECT count(*), count(*) FILTER (WHERE NOT is_active) INTO g, i FROM ref.grower;
  RAISE NOTICE 'customers after: %, on hold %; growers %, not active %', c, h, g, i;
  IF c <> current_setting('chg.customers')::bigint OR h <> current_setting('chg.hold')::bigint
     OR g <> current_setting('chg.growers')::bigint OR i <> current_setting('chg.inactive')::bigint THEN
    RAISE EXCEPTION 'The counts after the change are not those expected';
  END IF;
END $$;

COMMIT;
