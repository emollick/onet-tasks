-- 90  tollprod  BACKOUT, any time from script 03 up to script 09: give up the copy of toll.trip.
-- CHG0051877.  Online, seconds. toll.trip itself has not been touched, so nothing is lost.
-- The mirror is switched off, not dropped, and the copy is emptied, not dropped: dropping either would take an
-- ACCESS EXCLUSIVE lock on a table in use. Script 90b clears them away in the next window.
\set ON_ERROR_STOP on
UPDATE chg_ctl.control SET stop_requested = true;
CALL chg_ctl.with_short_lock('ALTER TABLE toll.trip DISABLE TRIGGER trg_zz_mirror');
DO $$ BEGIN IF to_regclass('chg_old.trip') IS NOT NULL THEN RAISE EXCEPTION 'the swap has been done, this is the wrong script (see 91)'; END IF; END $$;
DROP MATERIALIZED VIEW IF EXISTS chg_new.mv_plaza_month;
TRUNCATE chg_new.trip;
\! df -BGB /pgdata 2>/dev/null || true
