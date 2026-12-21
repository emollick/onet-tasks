-- 08  tollprod  Window 1 (Sun 25 Oct, 01:00). Keep the applications out.
-- CHG0051877.  Run as postgres on tollprod-db1 after the service owners have stopped their services.
-- Sets each application login's connection limit to 0 (old values kept in chg_ctl.role_limit) and ends
-- whatever is still connected. rpt_repl is left alone. Script 12 puts the limits back.
\set ON_ERROR_STOP on
BEGIN;
INSERT INTO chg_ctl.role_limit
SELECT rolname, rolconnlimit FROM pg_roles
 WHERE rolname IN ('app_posting','app_billing','app_portal','app_interop','app_enforcement','ro_support')
ON CONFLICT (rolname) DO NOTHING;      -- a second run must not save the zeros
DO $$ DECLARE r record; BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'expected six application logins'; END IF;
  FOR r IN SELECT rolname FROM chg_ctl.role_limit LOOP EXECUTE format('ALTER ROLE %I CONNECTION LIMIT 0', r.rolname); END LOOP;
END $$;
COMMIT;

SELECT usename, count(*), min(xact_start) AS oldest_transaction FROM pg_stat_activity
 WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit) GROUP BY 1;
SELECT count(pg_terminate_backend(pid)) AS ended FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
SELECT pg_sleep(3);
DO $$ DECLARE n int; BEGIN
  PERFORM pg_stat_clear_snapshot();
  SELECT count(*) INTO n FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit);
  IF n > 0 THEN RAISE EXCEPTION '% application sessions still connected', n; END IF;
  SELECT count(*) INTO n FROM pg_prepared_xacts;
  IF n > 0 THEN RAISE EXCEPTION '% prepared transactions open', n; END IF;
  RAISE NOTICE 'applications are out';
END $$;
