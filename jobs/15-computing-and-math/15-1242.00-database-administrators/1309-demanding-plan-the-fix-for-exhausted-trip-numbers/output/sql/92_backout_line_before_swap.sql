-- 92  tollprod  BACKOUT, any time from script 16 up to script 23: give up the copy of billing.invoice_line.
-- CHG0051877.  Online, seconds. The original has not been touched. Same reasoning as script 90; the disabled trigger
-- and the empty copy are dropped in the next window.
\set ON_ERROR_STOP on
UPDATE chg_ctl.control SET stop_requested = true;
DO $$ BEGIN IF to_regclass('chg_old.invoice_line') IS NOT NULL THEN RAISE EXCEPTION 'the swap has been done, this is the wrong script (see 93)'; END IF; END $$;
CALL chg_ctl.with_short_lock('ALTER TABLE billing.invoice_line DISABLE TRIGGER trg_zz_mirror');
TRUNCATE chg_new.invoice_line;
\! df -BGB /pgdata 2>/dev/null || true
