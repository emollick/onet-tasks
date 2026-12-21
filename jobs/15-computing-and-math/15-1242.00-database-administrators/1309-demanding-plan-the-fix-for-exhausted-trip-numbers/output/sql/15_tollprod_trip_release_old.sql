-- 15  tollprod  Release the superseded copy of toll.trip (about 431 GB). This cannot be undone.
-- CHG0051877.  Run as postgres on tollprod-db1, Wed 28 Oct; must be done by Thu 5 Nov 12:00 or window 2 is lost.
-- Refuses to run until 14 days after the swap, or until the records for manual 5.2 are in. To record them:
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','backup restore check passed','<name>','<date>','<reference>');
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','data owner agreed in writing','<name>','<date>','<reference>');
--   INSERT INTO chg_ctl.signoff VALUES ('toll.trip','platform manager signed','<name>','<date>','<reference>');
-- The fourth condition, validated foreign keys, is read from the database.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v_swapped timestamptz := (SELECT at FROM chg_ctl.milestone WHERE name = 'trip swapped'); v text;
BEGIN
  IF v_swapped IS NULL THEN RAISE EXCEPTION 'no swap on record'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'chg_old.trip'::regclass AND attname = 'trip_id') <> 'integer' THEN
    RAISE EXCEPTION 'chg_old.trip is not the 4-byte copy'; END IF;
  SELECT string_agg(conname, ', ') INTO v FROM pg_constraint
   WHERE contype = 'f' AND (conrelid = 'toll.trip'::regclass OR confrelid = 'toll.trip'::regclass) AND NOT convalidated;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'not validated: %', v; END IF;
  IF now() < v_swapped + interval '14 days' AND (SELECT count(*) FROM chg_ctl.signoff WHERE tbl = 'toll.trip') < 3 THEN
    RAISE EXCEPTION 'inside 14 days and the three sign-offs are not all recorded'; END IF;
  IF EXISTS (SELECT 1 FROM pg_constraint WHERE contype = 'f' AND connamespace = 'chg_old'::regnamespace) THEN
    RAISE EXCEPTION 'the old copy still has foreign keys, dropping it would lock tables in use'; END IF;
END $$;
SET lock_timeout = '2s';
SELECT format('DROP TABLE chg_old.%I', c.relname) FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_old.trip'::regclass ORDER BY 1
\gexec
DROP TABLE chg_old.trip;
INSERT INTO chg_ctl.milestone(name) VALUES ('old trip released');
CHECKPOINT;
\! df -BGB /pgdata 2>/dev/null || true
