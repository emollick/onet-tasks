-- 26  tollprod  Let the applications back in. End of window 2. Service owners then restart their services.
-- CHG0051877.  Run as postgres on tollprod-db1. After this, going back needs its own outage: see script 93.
\set ON_ERROR_STOP on
BEGIN;
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'saved limits missing'; END IF;
  FOR r IN SELECT * FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT %s', r.rolname, r.rolconnlimit); END LOOP;
END $$;
DELETE FROM chg_ctl.role_limit;
INSERT INTO ops.change_log(change_no, applied_at, applied_by, summary)
VALUES ('CHG0051877', now(), session_user, 'Trip and invoice line numbers widened to 8 bytes. Window 2 done: every column is widened.')
ON CONFLICT (change_no) DO UPDATE SET applied_at = EXCLUDED.applied_at, summary = EXCLUDED.summary;
COMMIT;
SELECT rolname, rolconnlimit FROM pg_roles WHERE rolname LIKE 'app\_%' OR rolname = 'ro_support' ORDER BY 1;
