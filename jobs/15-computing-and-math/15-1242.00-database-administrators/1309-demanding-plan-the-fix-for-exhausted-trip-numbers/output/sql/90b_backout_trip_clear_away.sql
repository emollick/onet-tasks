-- 90b  tollprod  BACKOUT, inside a window, after script 90 and with the applications out (script 08): remove the leftovers.
-- CHG0051877.  Afterwards the change can be started again from script 03.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';
DO $$ BEGIN
  IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'wrong script, the swap has been done'; END IF;
  IF EXISTS (SELECT 1 FROM chg_new.trip) THEN RAISE EXCEPTION 'run script 90 first'; END IF;
END $$;
DROP TRIGGER trg_zz_mirror ON toll.trip;
DROP TABLE chg_new.trip;
CREATE TEMP TABLE keep_limits AS SELECT * FROM chg_ctl.role_limit;
DROP SCHEMA chg_new;
DROP SCHEMA chg_old;
DO $$ DECLARE r record; BEGIN
  FOR r IN SELECT * FROM keep_limits LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT %s', r.rolname, r.rolconnlimit); END LOOP;
END $$;
DROP SCHEMA chg_ctl CASCADE;
COMMIT;
