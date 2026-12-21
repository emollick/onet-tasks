-- ============================================================================
-- 12_OUT_box_exception_rename_backout.sql
-- ============================================================================
-- Purpose      : Give the table its former name again.
-- Objects      : As script 12.
-- Rules        : NM-01
-- Run          : Only if script 12 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 12_OUT_box_exception_rename.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 12_OUT_box_exception_rename_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW inbound.box_exceptions;
ALTER TABLE inbound.box_exception RENAME TO box_exceptions;
COMMENT ON TABLE inbound.box_exceptions IS 'Damaged, short or held boxes found at scan.';
CREATE OR REPLACE FUNCTION inbound.fn_open_exception(p_scan_event_id bigint, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;
COMMIT;
