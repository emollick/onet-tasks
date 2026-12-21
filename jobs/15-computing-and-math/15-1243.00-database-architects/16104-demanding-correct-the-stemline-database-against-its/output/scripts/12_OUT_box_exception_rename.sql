-- ============================================================================
-- 12_OUT_box_exception_rename.sql
-- ============================================================================
-- Purpose      : Give the table its singular name, and keep the old name as a
--                view so that the application, the handhelds and Tableau go on
--                working.
-- Objects      : inbound.box_exceptions (becomes inbound.box_exception),
--                inbound.fn_open_exception
-- Rules        : NM-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; no data is moved
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/12_OUT_box_exception_rename_backout.sql
-- Note         : The view is simple, so PostgreSQL passes SELECT, INSERT,
--                UPDATE and DELETE through it. It stays until A-01 and R-01
--                use the new name, and at least one release (NM-01).
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 12_OUT_box_exception_rename.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.box_exceptions RENAME TO box_exception;
COMMENT ON TABLE inbound.box_exception IS 'One row per damaged, short or held box found at scan.';

CREATE VIEW inbound.box_exceptions AS
 SELECT box_exception_id, scan_event_id, reason_code, note, resolved_at, created_at FROM inbound.box_exception;
-- Same default as the table, so that an INSERT through the old name behaves the same.
ALTER VIEW inbound.box_exceptions ALTER COLUMN created_at SET DEFAULT now();
COMMENT ON VIEW inbound.box_exceptions IS 'Former name of inbound.box_exception, kept for A-01 and Tableau (NM-01). Remove once neither uses it.';
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.box_exceptions TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.box_exceptions TO etl_rw;
GRANT SELECT ON TABLE inbound.box_exceptions TO bi_ro;

CREATE OR REPLACE FUNCTION inbound.fn_open_exception(p_scan_event_id bigint, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exception (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;

COMMIT;
