-- 29  tollprod  Release the superseded copy of billing.invoice_line (about 300 GB) and clear the change's working schemas.
-- CHG0051877.  Run as postgres on tollprod-db1, Tue 5 Jan 2027, the first day after the freeze. This cannot be undone.
-- By then the 14 days of manual 5.2 have passed, so no early-release record is needed.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v_swapped timestamptz := (SELECT at FROM chg_ctl.milestone WHERE name = 'line swapped');
BEGIN
  IF v_swapped IS NULL THEN RAISE EXCEPTION 'no swap on record'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'chg_old.invoice_line'::regclass AND attname = 'invoice_line_id') <> 'integer' THEN RAISE EXCEPTION 'chg_old.invoice_line is not the 4-byte copy'; END IF;
  IF now() < v_swapped + interval '14 days' AND (SELECT count(*) FROM chg_ctl.signoff WHERE tbl = 'billing.invoice_line') < 3 THEN RAISE EXCEPTION 'inside 14 days and not signed off'; END IF;
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND (conrelid = 'chg_old.invoice_line'::regclass OR confrelid = 'chg_old.invoice_line'::regclass)) THEN RAISE EXCEPTION 'the old copy still has foreign keys'; END IF;
  IF EXISTS (SELECT 1 FROM pg_class c WHERE c.relnamespace = 'chg_new'::regnamespace) THEN RAISE EXCEPTION 'chg_new is not empty'; END IF;
  IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'old toll.trip is still here, run script 15'; END IF;
END $$;
SET lock_timeout = '2s';
DROP TABLE chg_old.invoice_line;
\copy (SELECT * FROM chg_ctl.milestone ORDER BY at) TO 'CHG0051877_milestones.csv' CSV HEADER
\copy (SELECT * FROM chg_ctl.compare ORDER BY tbl, part) TO 'CHG0051877_compare.csv' CSV HEADER
\copy (SELECT * FROM chg_ctl.signoff) TO 'CHG0051877_signoff.csv' CSV HEADER
DROP SCHEMA chg_old;
DROP SCHEMA chg_new;
DROP SCHEMA chg_ctl CASCADE;
\! df -BGB /pgdata 2>/dev/null || true
